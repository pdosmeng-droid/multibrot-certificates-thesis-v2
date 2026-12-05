#!/usr/bin/env python3
"""Phase1 §4-§7 双向复核闭环：把 Gemini 终审意见 + 已落盘修正交回 GPT 作者，
逐条让 GPT 选择 ACCEPT（接受修改）或 CONTEST（抗辩并给数学理由/正确文本）。

xhigh + 不限 tokens + 流式；每条意见单独一个请求（避免 ~126s 长思考截断）。
runner 不裁决冲突：只如实收集两方立场并归档。支持 resume（已有 response 跳过）。
"""
import sys, os, re, json, time, traceback
from pathlib import Path

sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

W = Path("/workspace")
G = W / "gpt_review" / "phase1"
GR = W / "gemini_rest"
OUT = G / "gpt_response"
OUT.mkdir(exist_ok=True)

TAGS = {5: "phase1_result5", 6: "phase1_result6", 7: "phase1_result7", 8: "phase1_result8"}
SEC = {5: "4", 6: "5", 7: "6", 8: "7"}

# 每条：(id, task, 意见来源键, 意见索引, 相关字段列表, 附加说明)
ITEMS = [
    ("5_fix0", 5, "must_fix", 0, ["low_period_check", "boundary"], "NUM"),
    ("5_fix1", 5, "must_fix", 1, ["artifacts", "boundary"], ""),
    ("5_om0", 5, "omissions", 0, ["weighted_estimate", "exact_period_split"], ""),
    ("5_om1", 5, "omissions", 1, ["low_period_check"], "NUM"),
    ("6_err0", 6, "math_errors", 0, ["identity", "correctness_termination"], ""),
    ("6_err1", 6, "math_errors", 1, ["correctness_termination", "decision_semantics"], ""),
    ("6_int0", 6, "integrity_issues", 0, ["artifacts", "boundary"], ""),
    ("7_pass", 7, "__pass__", 0, ["q3_design"], ""),
    ("8_fix0", 8, "must_fix", 0, ["axiom_policy"], ""),
    ("8_fix1", 8, "must_fix", 1, ["formalization_matrix", "coverage_audit"], ""),
    ("8_fix2", 8, "must_fix", 2, ["artifacts"], ""),
    ("8_fix3", 8, "must_fix", 3, ["original_first", "boundary"], ""),
]

NUM_NOTE = (
    "【新增辅助证据】执行者已用 mpmath 90 位精度独立运行 §4 内嵌 SageMath 脚本的等价认证逻辑，"
    "结果：C_3*=1.42311224418959…∈(1.42,1.43) PASS；q=3 所有根对中点商最大 1.36543<1.4 PASS；"
    "q=4 min|z+1/2|=0.5、S_4=3.37109375<4 PASS；q=5 min|z+1/2|=0.5、S_5=2.484375<6 PASS。"
    "若此意见主张'数值界只是待认证声称'，请结合该证据判断是否应把 q=3/4/5 夹界升级为已数值验证。"
)


def load_verdict(n):
    t = (GR / f"cross{n}.answer.md").read_text(encoding="utf-8")
    m = re.search(r"```gemini_check" + str(n) + r"\n(.*?)\n```", t, re.S)
    return json.loads(m.group(1))


def load_answer(n):
    t = (G / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    m = re.search(r"```" + TAGS[n] + r"\n(.*?)\n```", t, re.S)
    return json.loads(m.group(1))


def load_pre(n):
    p = GR / f"task{n}.pre_fix.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict):
                return o
        except Exception:
            pass
    s = text.find("{")
    while s != -1:
        d = 0
        for i in range(s, len(text)):
            if text[i] == "{": d += 1
            elif text[i] == "}":
                d -= 1
                if d == 0:
                    try:
                        o = json.loads(text[s:i+1])
                        if isinstance(o, dict): return o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return None


def build_prompt(item):
    iid, n, src, idx, fields, flag = item
    v = load_verdict(n)
    cur = load_answer(n)
    pre = load_pre(n)
    if src == "__pass__":
        opinion = ("终审总体结论 VERDICT = PASS；终审未列任何 must_fix / math_errors / integrity / omissions，"
                   "仅给一条非必须建议：q3_design 由 b_±∈D_± 推出目标分量不能占别盘时，可显式补一句"
                   "'三盘之闭包两两不交（因盘心间距 ≥3/2>1/2）'使链条更完整。")
        opinion_label = "终审 PASS 结论 + 非必须建议"
    else:
        lst = v.get(src, [])
        opinion = lst[idx] if idx < len(lst) else "（索引越界）"
        opinion_label = f"终审 {src}[{idx}]"
    parts = []
    for f in fields:
        before = str(pre.get(f, "（原文未提供）"))
        after = str(cur.get(f, "（字段不存在）"))
        if len(before) > 3500: before = before[:3500] + "\n...(截断)"
        if len(after) > 3500: after = after[:3500] + "\n...(截断)"
        parts.append(
            f"### 字段 `{f}`\n**修正前（你的原文）**：\n{before}\n\n"
            f"**已落盘修正文本（按终审意见改后）**：\n{after}"
        )
    numnote = NUM_NOTE if flag == "NUM" else ""
    return (
        f"# 任务：作者对终审意见的回应——接受修改 或 抗辩（§{SEC[n]} 任务{n}）\n\n"
        "你是数学作者代理（GPT）。你的 Phase 1 产出已由独立终审编辑（Gemini）审阅，终审列出意见，"
        "执行者已按终审把修正落盘。现在轮到你**逐条回应**：对这条意见明确选择 ACCEPT 或 CONTEST。\n\n"
        "## 抗辩纪律\n"
        "- 若该终审意见在数学上**不成立**、或落盘修正**引入了新错误**、或你的原文本就正确 → 选 **CONTEST**，"
        "给出**严格数学理由**，并在 counter_text 给出你认为应采用的正确表述。\n"
        "- 若该意见成立 → 选 **ACCEPT**，简要确认理由（counter_text 留空）。\n"
        "- 不得为抗辩而抗辩，也不得无脑接受；以数学为准。\n"
        "- 不修改任何文件，只输出回应。\n\n"
        f"## 终审总体结论 VERDICT：{v.get('verdict')}\n"
        f"## 终审总结：{v.get('summary','')[:600]}\n\n"
        f"## 本轮要回应的意见（{opinion_label}）\n{opinion}\n\n"
        f"{numnote}\n\n"
        "## 相关字段：修正前原文 vs 已落盘修正\n" + "\n\n".join(parts) + "\n\n"
        "## 输出格式\n"
        f"只输出一个 ```response ... ``` fenced block，内含 JSON：\n"
        '{"item":"' + iid + '","stance":"ACCEPT|CONTEST","reason":"<严格理由>",'
        '"counter_text":"<若 CONTEST 给出正确表述；ACCEPT 则留空>"}\n'
        "务必收尾，控制 1800 tokens 内。"
    )


def call(item):
    iid = item[0]
    rp = OUT / f"{iid}.response.json"
    if rp.exists():
        try:
            json.loads(rp.read_text(encoding="utf-8"))
            print(f"  [skip {iid}] already responded", flush=True)
            return True
        except Exception:
            pass
    prompt = build_prompt(item)
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time() - t0, 1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("stance") in ("ACCEPT", "CONTEST"))
            print(f"  [{iid}] try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                return True
        except Exception as e:
            print(f"  [{iid}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    todo = [it for it in ITEMS if only == "all" or it[0] == only]
    res = {}
    for it in todo:
        try:
            res[it[0]] = call(it)
        except Exception:
            traceback.print_exc()
            res[it[0]] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
