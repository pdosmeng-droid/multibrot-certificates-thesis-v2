#!/usr/bin/env python3
"""把 Claude 全文终审意见发回 GPT 改善（xhigh + 单条请求）。
全文终审 must_fix 8 条 + 关键 global/integrity/structure 条目。
GPT 每条：IMPROVE（给具体改善文本）/ CONTEST（数学理由抗辩）。runner 不裁决。
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
for line in (W / "oma_secrets" / "env.gpt_new").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1); os.environ[k] = v
os.environ["GPT_STREAM"] = "true"; os.environ["GPT_TIMEOUT_SEC"] = "900"
sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

CR = W / "claude_review"
OUT = CR / "fulltext" / "gpt_improve"
OUT.mkdir(exist_ok=True)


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
        s = text.find("{", s+1)
    return None


def load_review():
    t = (CR / "fulltext" / "fulltext_review.md").read_text(encoding="utf-8")
    m = re.search(r"```fulltext_review\n(.*?)\n```", t, re.S)
    return json.loads(m.group(1))


def build_items():
    rv = load_review()
    items = []
    # 全部 must_fix + global_issues 前 4 条（记号/合并/衔接/一元特化）+ integrity 前 4 条
    for kind, limit in [("must_fix", 99), ("global_issues", 4), ("integrity_issues", 4), ("structure_issues", 3)]:
        for i, txt in enumerate(rv.get(kind, [])[:limit]):
            items.append({"id": f"ft_{kind[0]}{i}", "kind": kind, "idx": i, "issue": txt,
                          "summary": rv.get("summary", "")[:300]})
    return items


def build_prompt(item):
    return (
        "# 任务：作者对全文终审意见的改善或抗辩（全文定稿）\n\n"
        "你是数学作者代理（GPT）。答辩委员会主席（复动力方向资深教授）对整份论文定稿做了全文终审，"
        "提出下列意见。请对**这一条**明确选择 IMPROVE（接受并给出可落地的具体改善文本/替换段落/统一方案）"
        "或 CONTEST（数学上不成立，给严格理由抗辩）。\n"
        "纪律：以数学与事实为准；不编造出处/编译结果/日志；不修改任何文件。\n"
        f"## 主席总评（摘要）\n{item['summary']}\n\n"
        f"## 本条意见（{item['kind']}[{item['idx']}]）\n{item['issue']}\n\n"
        "## 输出格式\n"
        f"只输出一个 ```improve ... ``` fenced block，内含 JSON：\n"
        f'{{"id":"{item["id"]}","stance":"IMPROVE|CONTEST","reason":"<理由>",'
        '"improved_text":"<若 IMPROVE，给出可直接使用的改善文本；CONTEST 则留空>"}\n'
        "务必收尾，控制 2200 tokens 内。"
    )


def call(item):
    iid = item["id"]
    rp = OUT / f"{iid}.json"
    if rp.exists():
        try: json.loads(rp.read_text(encoding="utf-8")); print(f"  [skip {iid}]", flush=True); return True
        except Exception: pass
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": build_prompt(item)}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time()-t0,1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("stance") in ("IMPROVE", "CONTEST"))
            print(f"  [{iid}] try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8"); return True
        except Exception as e:
            print(f"  [{iid}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    items = build_items()
    print(f"total items: {len(items)}", flush=True)
    res = {}
    for it in items:
        try: res[it["id"]] = call(it)
        except Exception: traceback.print_exc(); res[it["id"]] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
