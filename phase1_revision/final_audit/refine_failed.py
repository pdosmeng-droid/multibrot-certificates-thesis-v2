#!/usr/bin/env python3
"""二次精确化：对首次 anchor 匹配失败的 op，基于当前文件全文重新给 anchor。

只处理非 Lean 文件（Lean 源码单独处理）。交回原作者重新定位。
"""
import os, sys, json, time
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"
PDIR = FB / "resolutions" / "patches"
OUT = FB / "resolutions" / "refined"
OUT.mkdir(parents=True, exist_ok=True)


def load_cfg(envfile):
    cfg = {}
    for line in (W / "oma_secrets" / envfile).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            cfg[k.strip()] = v.strip()
    return cfg


def setup(kind):
    for k in list(os.environ):
        if k.startswith("GPT_"):
            del os.environ[k]
    if kind == "math":
        c = load_cfg("env.gpt_new")
        os.environ.update(GPT_BASE_URL=c["GPT_BASE_URL"], GPT_API_KEY=c["GPT_API_KEY"],
                          GPT_MODEL="gpt-6.2-astra", GPT_REASONING_EFFORT="xhigh")
    else:
        c = load_cfg("gemini_env")
        base = c["GEMINI_BASE_URL"].rstrip("/")
        if not base.endswith("/v1"):
            base += "/v1"
        os.environ.update(GPT_BASE_URL=base, GPT_API_KEY=c["GEMINI_API_KEY"],
                          GPT_MODEL=c["GEMINI_MODEL"], GPT_REASONING_EFFORT=c["GEMINI_REASONING"])
    os.environ["GPT_STREAM"] = "true"
    os.environ["GPT_TIMEOUT_SEC"] = "900"


def extract_json(text):
    import re
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and "ops" in o:
                return o
        except Exception:
            pass
    return None


def process(kind):
    setup(kind)
    sys.path.insert(0, "/workspace/goldbach-solver")
    from solver.llm import chat
    sub = "gpt_math" if kind == "math" else "gemini_repo"
    applied = json.loads((FB / "resolutions" / "applied.json").read_text(encoding="utf-8"))
    failed = [s for s in applied["skipped"] if ".lean" not in s["file"] and s["reason"].startswith("anchor count=0")]
    if not failed:
        print("无失败项", flush=True)
        return
    byid = {}
    for s in failed:
        byid.setdefault(s["id"], []).append(s["idx"])
    print(f"待二次精确化: {len(failed)} op, {len(byid)} 问题", flush=True)
    effort = os.environ["GPT_REASONING_EFFORT"]
    stats = {}
    for iid, idxs in byid.items():
        rp = OUT / f"{iid}.json"
        if rp.exists():
            try:
                o = json.loads(rp.read_text(encoding="utf-8"))
                if "ops" in o:
                    print(f"[skip {iid}]", flush=True)
                    continue
            except Exception:
                pass
        patch = json.loads((PDIR / f"{iid}.json").read_text(encoding="utf-8"))
        ops = [patch["ops"][i] for i in idxs]
        # 收集涉及的文件当前全文
        files = sorted(set(op["file"] for op in ops))
        cur = "\n\n".join(f"========== 当前文件 {f} ==========\n" + (REPO / f).read_text(encoding="utf-8")
                          for f in files)
        prompt = (
            "# 任务：修正补丁定位（数学/仓库作者）\n"
            "下面的替换补丁此前因 anchor 与当前文件不匹配而失败。请基于**当前文件全文**重新给出 anchor，"
            "使每个 op 的 anchor 在当前文件中**逐字且唯一**出现。replacement 保持你要落实的修正文本不变（可微调以衔接上下文）。\n\n"
            "## 失败的 op（含原 anchor 与 replacement）\n"
            + json.dumps(ops, ensure_ascii=False, indent=2) + "\n\n"
            "## 当前文件全文\n" + cur + "\n\n"
            "## 输出格式\n"
            "只输出一个 ```refined ... ``` fenced block，内含 JSON：\n"
            '{"id":"' + iid + '","ops":[{"file":"<路径>","anchor":"<当前文件逐字唯一片段>","replacement":"<替换文本>","note":"<说明>"}]}\n'
            "anchor 必须逐字复制自上面的当前文件全文。务必收尾。"
        )
        ok = False
        for attempt in range(1, 3):
            t0 = time.time()
            try:
                r = chat([{"role": "user", "content": prompt}], effort=effort, max_tokens=None, log=True)
                obj = extract_json(r.text)
                (OUT / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
                good = bool(obj and isinstance(obj.get("ops"), list))
                print(f"[{iid}] try{attempt} {round(time.time()-t0,1)}s parsed={good} ops={len(obj['ops']) if obj else 0}", flush=True)
                if good:
                    rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                    stats[iid] = len(obj["ops"])
                    ok = True
                    break
            except Exception as e:
                print(f"[{iid}] try{attempt} EXC {type(e).__name__}: {e}", flush=True)
        if not ok:
            stats[iid] = -1
    print("\nSTATS:", json.dumps(stats, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    process(sys.argv[1] if len(sys.argv) > 1 else "math")
