#!/usr/bin/env python3
"""机械写回：只应用 anchor 在目标文件中精确唯一匹配的 op。

安全门：
- anchor 必须在当前文件中恰好出现一次；否则跳过并记录。
- 写回前备份原文件到 resolutions/backups/。
- 写回后对 JSON 文件验证合法性；对 .lean 文件记录（不假设编译）。
- 全程留痕到 resolutions/applied.json。
"""
import json, shutil
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"
PDIR = FB / "resolutions" / "patches"
BAK = FB / "resolutions" / "backups"
BAK.mkdir(parents=True, exist_ok=True)


def main():
    applied = []
    skipped = []
    byfile = {}
    for p in sorted(PDIR.glob("*.json")):
        o = json.load(open(p, encoding="utf-8"))
        iid = o.get("id", p.stem)
        for idx, op in enumerate(o.get("ops", [])):
            f = (op.get("file") or "").strip()
            a = (op.get("anchor") or "")
            r = op.get("replacement")
            if not f or not a or r is None or not (REPO / f).exists():
                continue
            byfile.setdefault(f, []).append((iid, idx, a, r, op.get("note", "")))

    # 默认跳过 .lean（源码数学改动需单独重新编译验证）；--with-lean 时才纳入
    import sys
    with_lean = "--with-lean" in sys.argv

    for f, ops in byfile.items():
        if f.endswith(".lean") and not with_lean:
            for iid, idx, a, r, note in ops:
                if (REPO / f).read_text(encoding="utf-8").count(a) == 1:
                    skipped.append({"id": iid, "idx": idx, "file": f, "reason": "lean deferred (compile verify needed)"})
            continue
        fp = REPO / f
        text = fp.read_text(encoding="utf-8")
        orig = text
        # 备份
        bak = BAK / f.replace("/", "__")
        if not bak.exists():
            shutil.copy(fp, bak)
        n_ok = 0
        for iid, idx, a, r, note in ops:
            cnt = text.count(a)
            if cnt != 1:
                skipped.append({"id": iid, "idx": idx, "file": f, "reason": f"anchor count={cnt}"})
                continue
            text = text.replace(a, r, 1)
            applied.append({"id": iid, "idx": idx, "file": f, "anchor_len": len(a), "repl_len": len(r)})
            n_ok += 1
        if text != orig:
            fp.write_text(text, encoding="utf-8")
            # JSON 合法性检查
            if f.endswith(".json") or "answer" in f:
                try:
                    json.loads(text)
                except Exception as e:
                    print(f"  !! JSON INVALID after write {f}: {e}", flush=True)
            print(f"[{f}] 应用 {n_ok}/{len(ops)} 处", flush=True)

    (FB / "resolutions" / "applied.json").write_text(
        json.dumps({"applied": applied, "skipped": skipped}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n总计应用 {len(applied)} 处，跳过 {len(skipped)} 处", flush=True)
    # 按问题 id 汇总应用情况
    byid = {}
    for a in applied:
        byid[a["id"]] = byid.get(a["id"], 0) + 1
    print("按问题应用数:", json.dumps(byid, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
