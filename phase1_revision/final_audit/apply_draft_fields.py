#!/usr/bin/env python3
"""把定稿字段统稿结果写回 answer.md JSON + 同步交付文件，全面校验。"""
import json, shutil, re
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
G = W / "gpt_review" / "phase1"
REPO = W / "artifacts_repo" / "mandelbrot"
PH = REPO / "phase1_revision"
DF = FB / "resolutions" / "draft_fields"
BAK = FB / "resolutions" / "backups"
TAG = {5: "phase1_result5", 6: "phase1_result6", 7: "phase1_result7", 8: "phase1_result8"}
REPOFILE = {5: "residue_distance_improvement.md", 6: "unified_certificate.md",
            7: "experiment_report.md", 8: "formalization_matrix.md"}

# 关键数学常量守卫（字段落地不得丢失/改值）
GUARD = {
    "weighted_estimate": ["4^{q+1}"],
    "smaller_exponent": ["4^{q+1}"],
    "axiom_policy": ["propext", "Classical.choice", "Quot.sound", "sorryAx"],
    "strict_decision": ["INCONCLUSIVE"],
}
BAD = ["【以", "【插入", "```landed", "题面", "题给材料", "所给任务书引文", "将…改为", "替换为…"]


def load(n):
    p = G / f"gpt_p1_task{n}.answer.md"
    t = p.read_text(encoding="utf-8")
    return p, json.loads(re.search(r"```" + TAG[n] + r"\n(.*?)\n```", t, re.S).group(1))


def save(p, n, d):
    p.write_text("```" + TAG[n] + "\n" + json.dumps(d, ensure_ascii=False, indent=2) + "\n```\n", encoding="utf-8")


def main():
    bytask = {n: {} for n in [5, 6, 7, 8]}
    for p in sorted(DF.glob("*.json")):
        o = json.loads(p.read_text(encoding="utf-8"))
        if not o.get("ok"):
            continue
        bytask[o["task"]][o["field"]] = o["text"]
    errors = []
    for n in [5, 6, 7, 8]:
        if not bytask[n]:
            continue
        p, d = load(n)
        bk = BAK / f"gpt_p1_task{n}.answer.md.pre_finalaudit"
        if not bk.exists():
            shutil.copy(p, bk)
        for f, txt in bytask[n].items():
            if f not in d:
                errors.append(f"task{n}: 字段 {f} 不存在")
                continue
            for pat in BAD:
                if pat in txt:
                    errors.append(f"{f}: 残留编辑指令「{pat}」")
            for g in GUARD.get(f, []):
                if g not in txt:
                    errors.append(f"{f}: 丢失关键串「{g}」")
            d[f] = txt
        save(p, n, d)
        shutil.copy(p, PH / REPOFILE[n])
        print(f"task{n}: 写回 {len(bytask[n])} 字段 -> {REPOFILE[n]}", flush=True)
    print("\n=== 校验 ===", flush=True)
    if errors:
        for e in errors:
            print("  ERR:", e, flush=True)
    else:
        print("ALL CHECKS PASS", flush=True)


if __name__ == "__main__":
    main()
