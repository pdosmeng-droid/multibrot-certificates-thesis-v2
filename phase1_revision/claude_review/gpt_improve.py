#!/usr/bin/env python3
"""把 Claude 专家终审意见发回 GPT 作者，逐条改善或抗辩（xhigh + 单条请求）。
Claude 的 must_fix/math_errors 多为论文体例严谨性（补定义、出处、符号统一、恒等式、边界）。
GPT 对每条：IMPROVE（给出改进后的文本）/ CONTEST（数学理由抗辩）。runner 不裁决。
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
for line in (W / "oma_secrets" / "env.gpt_new").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1); os.environ[k] = v
os.environ["GPT_STREAM"] = "true"
os.environ["GPT_TIMEOUT_SEC"] = "900"
sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

CR = W / "claude_review"
G = W / "gpt_review" / "phase1"
OUT = CR / "gpt_improve"
OUT.mkdir(exist_ok=True)

TAGS = {5: "phase1_result5", 6: "phase1_result6", 7: "phase1_result7", 8: "phase1_result8"}
SEC = {5: "4", 6: "5", 7: "6", 8: "7"}

# 从四份终审里抽取每条 (math_errors + must_fix) 作为待改善项
def load_review(n):
    t = (CR / f"claude_review{n}.answer.md").read_text(encoding="utf-8")
    m = re.search(r"```claude_review" + str(n) + r"\n(.*?)\n```", t, re.S)
    return json.loads(m.group(1))


def load_answer(n):
    t = (G / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    m = re.search(r"```" + TAGS[n] + r"\n(.*?)\n```", t, re.S)
    return json.loads(m.group(1))


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict): return o
        except Exception: pass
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
                    except Exception: pass
                    break
        s = text.find("{", s + 1)
    return None


def build_items():
    items = []
    for n in [5, 6, 7, 8]:
        rv = load_review(n)
        for kind in ["math_errors", "must_fix"]:
            prefix = "e" if kind == "math_errors" else "f"  # 避免两者都取 'm' 导致 id 冲突
            for i, txt in enumerate(rv.get(kind, [])):
                items.append({
                    "id": f"imp_{n}_{prefix}{i}", "n": n, "kind": kind, "idx": i,
                    "issue": txt, "verdict": rv["verdict"], "summary": rv.get("summary", "")[:400],
                })
    return items


def build_prompt(item):
    n = item["n"]
    answer = load_answer(n)
    # 只附与意见最相关的字段全文；用意见里出现的字段名做粗匹配
    blob = json.dumps(answer, ensure_ascii=False)
    if len(blob) > 14000: blob = blob[:14000] + "\n...(截断)"
    return (
        f"# 任务：作者对 Claude 专家终审意见的改善或抗辩（§{SEC[n]}）\n\n"
        "你是数学作者代理（GPT）。一位复动力系统方向的资深教授以「研究生毕业论文」标准对本节做了终审，"
        "提出下列意见。请对**这一条**明确选择：\n"
        "- **IMPROVE**：接受意见，给出改进后的具体文本（字段值或拟补入的段落），改动要落到可直接使用。\n"
        "- **CONTEST**：若该意见在数学上不成立或是误解，给出严格理由抗辩。\n"
        "纪律：以数学为准，不为抗辩而抗辩；不虚构出处/编译结果/文献。不修改任何文件。\n\n"
        f"## 终审总体结论：{item['verdict']}\n"
        f"## 终审总评：{item['summary']}\n\n"
        f"## 本条意见（{item['kind']}[{item['idx']}]）\n{item['issue']}\n\n"
        "## 本节当前全文（JSON，供定位上下文）\n" + blob + "\n\n"
        "## 输出格式\n"
        f"只输出一个 ```improve ... ``` fenced block，内含 JSON：\n"
        f'{{"id":"{item["id"]}","stance":"IMPROVE|CONTEST","reason":"<理由>",'
        '"improved_text":"<若 IMPROVE，给出改进后的具体文本；CONTEST 则留空>"}\n'
        "务必收尾，控制 2200 tokens 内。"
    )


def call(item):
    iid = item["id"]
    rp = OUT / f"{iid}.json"
    if rp.exists():
        try:
            json.loads(rp.read_text(encoding="utf-8"))
            print(f"  [skip {iid}]", flush=True); return True
        except Exception: pass
    prompt = build_prompt(item)
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time() - t0, 1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("stance") in ("IMPROVE", "CONTEST"))
            print(f"  [{iid}] try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                return True
        except Exception as e:
            print(f"  [{iid}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    items = build_items()
    if only != "all":
        items = [x for x in items if x["n"] == int(only)]
    print(f"total items: {len(items)}", flush=True)
    res = {}
    for it in items:
        try: res[it["id"]] = call(it)
        except Exception: traceback.print_exc(); res[it["id"]] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
