#!/usr/bin/env python3
"""汇总 Claude 五块终审的 issues，按 category 分流，生成待处理清单。"""
import json, re
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
CB = FB / "claude_blocks"
ORDER = ["A_paper_4_5", "B_paper_6_7", "C_phase0_audit", "D_lean_formalization", "E_readme_repo"]

BLOCK_META = {
    "A_paper_4_5": "论文§4-§5",
    "B_paper_6_7": "论文§6-§7",
    "C_phase0_audit": "Phase0定理审计",
    "D_lean_formalization": "Lean形式化",
    "E_readme_repo": "README与仓库",
}


def main():
    all_issues = []
    verdicts = {}
    missing = []
    seen_ids = {}
    for bkey in ORDER:
        p = CB / f"{bkey}.json"
        if not p.exists():
            missing.append(bkey)
            continue
        o = json.loads(p.read_text(encoding="utf-8"))
        verdicts[bkey] = o.get("verdict")
        for it in o.get("issues", []):
            iid = str(it.get("id", "")).strip()
            if not iid:
                iid = f"{bkey[0]}{len(all_issues)+1}"
            # 保证 id 全局唯一
            if iid in seen_ids:
                iid = iid + "_" + bkey[0]
            seen_ids[iid] = True
            cat = str(it.get("category", "")).strip().upper()
            if cat not in ("MATH", "REPO"):
                cat = "REPO"  # 兜底，但记录
            all_issues.append({
                "id": iid,
                "block": bkey,
                "block_desc": BLOCK_META[bkey],
                "category": cat,
                "severity": str(it.get("severity", "MINOR")).strip().upper(),
                "location": str(it.get("location", "")),
                "problem": str(it.get("problem", "")),
                "suggestion": str(it.get("suggestion", "")),
            })
    math = [i for i in all_issues if i["category"] == "MATH"]
    repo = [i for i in all_issues if i["category"] == "REPO"]
    summary = {
        "verdicts": verdicts,
        "missing_blocks": missing,
        "total": len(all_issues),
        "math_count": len(math),
        "repo_count": len(repo),
        "severity_breakdown": {
            s: sum(1 for i in all_issues if i["severity"] == s)
            for s in ["CRITICAL", "MAJOR", "MINOR"]
        },
    }
    (FB / "issues_all.json").write_text(
        json.dumps({"summary": summary, "issues": all_issues}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    (FB / "gpt_math" / "todo.json").write_text(json.dumps(math, ensure_ascii=False, indent=2), encoding="utf-8")
    (FB / "gemini_repo" / "todo.json").write_text(json.dumps(repo, ensure_ascii=False, indent=2), encoding="utf-8")
    print("SUMMARY:", json.dumps(summary, ensure_ascii=False), flush=True)
    print("\nMATH issues:", flush=True)
    for i in math:
        print(f"  [{i['id']}] {i['severity']:8s} {i['location'][:40]:40s} {i['problem'][:60]}", flush=True)
    print("\nREPO issues:", flush=True)
    for i in repo:
        print(f"  [{i['id']}] {i['severity']:8s} {i['location'][:40]:40s} {i['problem'][:60]}", flush=True)


if __name__ == "__main__":
    main()
