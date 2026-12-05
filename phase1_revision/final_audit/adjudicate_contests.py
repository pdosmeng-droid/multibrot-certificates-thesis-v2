#!/usr/bin/env python3
"""把 GPT/Gemini 的 CONTEST 抗辩交回 Claude 终审者复核裁决。

裁决：upheld=抗辩成立(撤销该问题) / overruled=抗辩不成立(维持原问题,须改)。
runner 不裁决数学，只把抗辩与原始问题连同上下文交回 Claude。
"""
import os, sys, re, json, time
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"

for line in (W / "oma_secrets" / "env.claude").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ[k] = v
os.environ["GPT_BASE_URL"] = os.environ["CLAUDE_BASE_URL"]
os.environ["GPT_API_KEY"] = os.environ["CLAUDE_API_KEY"]
os.environ["GPT_MODEL"] = os.environ["CLAUDE_MODEL"]
os.environ["GPT_REASONING_EFFORT"] = os.environ["CLAUDE_REASONING_EFFORT"]
os.environ["GPT_STREAM"] = "true"
os.environ["GPT_TIMEOUT_SEC"] = "900"
sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

SYSTEM = (
    "你是提出这些终审问题的答辩委员（复动力方向资深教授）。作者/维护者对部分问题提出了抗辩（CONTEST）。"
    "请独立复核每条抗辩：\n"
    "- 若抗辩的数学/工程理由成立、原问题确属误读或过度要求：ruling=upheld（撤销该问题）。\n"
    "- 若抗辩不成立、原问题仍然有效：ruling=overruled（维持原问题，作者须按原建议修改）。\n"
    "纪律：以事实为准，不偏袒任何一方；不编造文献/定理/编译结果；给出明确裁决理由。"
)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and "ruling" in o:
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
                        if isinstance(o, dict) and "ruling" in o:
                            return o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return None


def main():
    issues = json.loads((FB / "issues_all.json").read_text(encoding="utf-8"))["issues"]
    by_id = {i["id"]: i for i in issues}
    contests = []
    for kind, sub in [("MATH", "gpt_math"), ("REPO", "gemini_repo")]:
        rp = FB / sub / "responses.json"
        if not rp.exists():
            continue
        for r in json.loads(rp.read_text(encoding="utf-8")):
            if r.get("decision") == "CONTEST":
                contests.append((kind, sub, r))
    outdir = FB / "contest_claude"
    results = []
    for kind, sub, r in contests:
        iid = r["id"]
        rp = outdir / f"{iid}.json"
        if rp.exists():
            try:
                o = json.loads(rp.read_text(encoding="utf-8"))
                if "ruling" in o:
                    print(f"[skip {iid}]", flush=True)
                    results.append(o); continue
            except Exception:
                pass
        orig = by_id.get(iid, {})
        prompt = (
            SYSTEM + "\n\n"
            "## 原终审问题\n" + json.dumps(orig, ensure_ascii=False, indent=2) + "\n\n"
            "## 作者/维护者的抗辩（CONTEST）\n" + json.dumps(r, ensure_ascii=False, indent=2) + "\n\n"
            "## 输出格式\n"
            "只输出一个 ```ruling ... ``` fenced block，内含 JSON：\n"
            '{"id":"' + iid + '","ruling":"upheld|overruled","reason":"<裁决理由>"}\n'
            "用中文，务必收尾。"
        )
        ok = False
        for attempt in range(1, 3):
            t0 = time.time()
            try:
                resp = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
                dt = round(time.time() - t0, 1)
                tok = int((resp.usage or {}).get("completion_tokens") or 0)
                obj = extract_json(resp.text)
                (outdir / f"{iid}.raw.md").write_text(resp.text, encoding="utf-8")
                good = bool(obj and obj.get("ruling") in ("upheld", "overruled"))
                print(f"[{iid}] try{attempt} {dt}s tok={tok} parsed={good} ruling={obj.get('ruling') if obj else '?'}", flush=True)
                if good:
                    obj["id"] = iid; obj["category"] = kind
                    rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                    results.append(obj); ok = True; break
            except Exception as e:
                print(f"[{iid}] try{attempt} EXC {type(e).__name__}: {e}", flush=True)
        if not ok:
            results.append({"id": iid, "ruling": "overruled", "category": kind, "reason": "裁决调用失败，默认维持原问题"})
    (outdir / "rulings.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    rc = {}
    for r in results:
        rc[r.get("ruling")] = rc.get(r.get("ruling"), 0) + 1
    print("\nDONE contests:", json.dumps(rc, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
