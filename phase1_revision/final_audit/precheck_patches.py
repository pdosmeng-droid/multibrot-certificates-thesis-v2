#!/usr/bin/env python3
"""预检所有补丁的 anchor 是否能在目标文件中精确匹配，量化落地可行性。"""
import json
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"
PDIR = FB / "resolutions" / "patches"

# id -> 来源
MATH = set(i["id"] for i in json.loads((FB / "gpt_math" / "todo.json").read_text(encoding="utf-8")))

stats = {"total_ops": 0, "match": 0, "no_anchor": 0, "no_file": 0, "not_found": 0, "ambiguous": 0}
details = []
for p in sorted(PDIR.glob("*.json")):
    o = json.load(open(p, encoding="utf-8"))
    iid = o.get("id", p.stem)
    for idx, op in enumerate(o.get("ops", [])):
        stats["total_ops"] += 1
        f = (op.get("file") or "").strip()
        a = (op.get("anchor") or "").strip()
        if not f:
            stats["no_file"] += 1
            details.append((iid, idx, "NO_FILE", a[:40]))
            continue
        if not a:
            stats["no_anchor"] += 1
            details.append((iid, idx, "NO_ANCHOR", f))
            continue
        fp = REPO / f
        if not fp.exists():
            stats["not_found"] += 1
            details.append((iid, idx, "FILE_MISSING", f))
            continue
        text = fp.read_text(encoding="utf-8")
        cnt = text.count(a)
        if cnt == 1:
            stats["match"] += 1
        elif cnt == 0:
            stats["not_found"] += 1
            details.append((iid, idx, "ANCHOR_NOT_FOUND", f + " | " + a[:50].replace("\n", "\\n")))
        else:
            stats["ambiguous"] += 1
            details.append((iid, idx, f"AMBIGUOUS({cnt})", f + " | " + a[:50].replace("\n", "\\n")))

print("STATS:", json.dumps(stats, ensure_ascii=False), flush=True)
print("\n=== 失败明细 ===", flush=True)
for d in details:
    print(f"  [{d[0]}#{d[1]}] {d[2]:18s} {d[3]}", flush=True)
(FB / "resolutions" / "precheck.json").write_text(
    json.dumps({"stats": stats, "details": details}, ensure_ascii=False, indent=2), encoding="utf-8")
