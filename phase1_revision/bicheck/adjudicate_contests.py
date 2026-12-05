#!/usr/bin/env python3
"""第三轮：把 GPT 对 Gemini 修正文本的 2 条抗辩交回 Gemini 裁决。
runner 不裁决数学：由终审方判断是否接受作者对自己修正文本的改正。
"""
import sys, re, json, time
from pathlib import Path

sys.path.insert(0, "/workspace")
from gemini_task import chat

W = Path("/workspace")
GR = W / "gemini_rest"
RESP = W / "gpt_review" / "phase1" / "gpt_response"
OUT = GR / "adjudication"
OUT.mkdir(exist_ok=True)


def load_field(n, tag, field):
    t = (W / "gpt_review" / "phase1" / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    d = json.loads(re.search(r"```" + tag + r"\n(.*?)\n```", t, re.S).group(1))
    return d[field]


CASES = [
    {
        "id": "adj_6_err1",
        "task": 6,
        "field": "correctness_termination",
        "tag": "phase1_result6",
        "issue": "REJECT 阈值改为 ≥ρ+e 已确认正确；但落盘段落仍写『该分支甚至排除了 D(c,ρ) 中的一切 F_q 根』，"
                 "而本字段将 D 记为闭盘。e=0 且最近根到 b 距离恰为 ρ 时，新分支可 REJECT，"
                 "但该根仍在闭盘边界上，故『排除闭盘中一切根』为假。",
        "gpt_suggest": "若所有 F_q 根 α 均已证满足 |α−b|≥ρ+e，返回 REJECT。对每个满足 |c−b|≤e 的 c，"
                       "均有 |α−c|≥ρ，故开盘 {z:|z−c|<ρ} 中没有 F_q 根，P(c) 为假；不排除边界 |z−c|=ρ 上有根。",
    },
    {
        "id": "adj_8_fix0",
        "task": 8,
        "field": "axiom_policy",
        "tag": "phase1_result8",
        "issue": "落盘 axiom_policy 新增断言『native_decide 在 Lean 4 中会引入 Lean.ofReduceBool 与 Lean.trustCompiler 公理』"
                 "（暗示两者同时引入）。GPT 抗辩：在以 Lean.ofReduceBool 为原始信任公理的 Lean 4 实现中，"
                 "该公理类型不依赖 Lean.trustCompiler，native_decide 证明可只依赖前者；两者都应禁但不必同时出现。",
        "gpt_suggest": "严禁使用 native_decide。sorryAx、Lean.ofReduceBool、Lean.trustCompiler 及一切用户自定义 axiom 均为绝对禁项；"
                       "直接或间接依赖其中任一项即判失败，不要求两种编译器信任公理同时出现。",
    },
]


def build(c):
    cur = load_field(c["task"], c["tag"], c["field"])
    if len(cur) > 4000: cur = cur[:4000] + "\n...(截断)"
    return (
        "# 任务：终审方裁决作者对修正文本的抗辩\n\n"
        "你是终审编辑（Gemini）。上一轮你审阅了 GPT 的 Phase 1 产出，执行者已按你的 must_fix 落盘修正。"
        "之后轮到作者（GPT）逐条回应，其中 2 条**不是推翻你的终审结论，而是指出你的修正文本本身引入了新的残留错误**，"
        "并给出建议文本。现在请你**独立裁决**：对每条抗辩判断 ACCEPT_ANTI（接受作者改正，其建议文本更严谨）"
        "或 REJECT_ANTI（维持你的落盘文本，作者抗辩不成立），并给出理由。\n\n"
        "纪律：以数学/Lean 4 事实为准，不固执己见；若作者正确就大方接受。不修改任何文件。\n\n"
        f"## 抗辩对象：task{c['task']} 字段 `{c['field']}`\n"
        f"**争议点**：{c['issue']}\n\n"
        f"**作者建议文本**：{c['gpt_suggest']}\n\n"
        f"**当前落盘文本（含你上轮修正）**：\n{cur}\n\n"
        "## 输出格式\n"
        f"只输出一个 ```adjudicate ... ``` fenced block，内含 JSON：\n"
        f'{{"id":"{c["id"]}","decision":"ACCEPT_ANTI|REJECT_ANTI","reason":"<严格理由>"}}\n'
        "务必收尾，控制 1200 tokens 内。"
    )


def call(c):
    rp = OUT / f"{c['id']}.json"
    if rp.exists():
        try:
            json.loads(rp.read_text(encoding="utf-8"))
            print(f"  [skip {c['id']}]", flush=True)
            return True
        except Exception:
            pass
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": build(c)}], effort="xhigh", max_tokens=None, timeout_sec=900)
            dt = round(time.time() - t0, 1)
            txt = r.text
            (OUT / f"{c['id']}.raw.md").write_text(txt, encoding="utf-8")
            objs = re.findall(r"```[^\n]*\n(.*?)```", txt, re.S)
            obj = None
            for b in objs:
                try:
                    o = json.loads(b.strip())
                    if o.get("decision") in ("ACCEPT_ANTI", "REJECT_ANTI"):
                        obj = o
                        break
                except Exception:
                    pass
            print(f"  [{c['id']}] try{k} {dt}s ttfb={r.ttfb}s chars={len(txt)} parsed={bool(obj)}", flush=True)
            if obj:
                rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                return True
        except Exception as e:
            print(f"  [{c['id']}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    # 模型由环境变量 GEMINI_MODEL 指定
    res = {}
    for c in CASES:
        try:
            res[c["id"]] = call(c)
        except Exception as e:
            print("EXC", e)
            res[c["id"]] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
