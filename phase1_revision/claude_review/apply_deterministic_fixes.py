#!/usr/bin/env python3
"""阶段 A：应用 Claude 全文终审 + GPT IMPROVE 中确定无疑的文本修正。
只做纯文本、无数学争议的残留修复；不裁决数学。先备份再替换，精确匹配必须==1。
覆盖：§5 identity「等价地→特别地」、error_bound「R=min」、end_to_end_example 标题；
      §4 low_period_check/boundary 写入 mpmath 复核状态；同步到仓库交付文件。
"""
import json, re, shutil
from pathlib import Path

W = Path("/workspace")
G = W / "gpt_review" / "phase1"
REPO = W / "artifacts_repo" / "mandelbrot" / "phase1_revision"
TAG = {5:"phase1_result5", 6:"phase1_result6"}

# (task, field, repo_file, old, new)
FIXES = [
    (6, "identity", "unified_certificate.md",
     "上端 U≤6d 证同端点，下端 L≥2d 证异端点（等价地，当距离估计总误差 <2d 时可以 4d 为分界）",
     "上端 U≤6d 证同端点，下端 L≥2d 证异端点（特别地，当距离估计总误差 <2d 时可以 4d 为分界）"),
    (6, "error_bound", "unified_certificate.md",
     "且验证了 $d+b\\le s$，则可改取 $R=\\min\\{d+s,b\\}$。",
     "且验证了 $d+b\\le s$，则由 $d\\ge0,\\,d+b\\le s$ 得 $b\\le s-d\\le s+d$，故 $R=\\min\\{d+s,b\\}=b$（此时该最小值恒为 $b$，包含检验通过即取 B 的含根半径）。"),
    (6, "end_to_end_example", "unified_certificate.md",
     "**认证结论：ACCEPT。**",
     "**本例的存在性、唯一性、周期与身份证明（未调用 A、B 原式）：**"),
]

LOGPATH = "phase1_revision/low_period_verify_result.log"


def load(n):
    p = G / f"gpt_p1_task{n}.answer.md"
    t = p.read_text(encoding="utf-8")
    m = re.search(r"```"+TAG[n]+r"\n(.*?)\n```", t, re.S)
    return p, json.loads(m.group(1))


def save(p, n, d):
    p.write_text(f"```{TAG[n]}\n"+json.dumps(d, ensure_ascii=False, indent=2)+"\n```\n", encoding="utf-8")


def main():
    # 先做 §5 三处精确替换
    touched = {}
    for n, fld, repo_f, old, new in FIXES:
        p, d = load(n)
        val = d[fld]
        c = val.count(old)
        assert c == 1, f"{fld}: 出现 {c} 次"
        if n not in touched:
            shutil.copy(p, str(p)+".pre_fulltext.bak"); touched[n] = True
        d[fld] = val.replace(old, new, 1)
        save(p, n, d)
        print(f"task{n} {fld}: replaced", flush=True)

    # §4 low_period_check / boundary 写入 mpmath 复核状态（GPT ft_i2 给出措辞）
    p, d = load(5)
    shutil.copy(p, str(p)+".pre_fulltext.bak")
    lp = d["low_period_check"]
    # 在首处「待脚本认证的声称界」声明后补记 mpmath 复核
    marker = "以下 q=3,4,5 的数值界与相关断言均为待脚本认证的声称界，需运行所附 SageMath 脚本独立认证后方可定案）"
    add = "以下 q=3,4,5 的数值界与相关断言已用 mpmath 在 90 位十进制工作精度下独立作过数值复核，结果与所列界相符（复核日志："+LOGPATH+"）；90 位为工作精度而非严格误差保证，这些界仍待 QQbar/AA 严格认证）"
    if marker in lp:
        d["low_period_check"] = lp.replace(marker, add, 1)
        print("task5 low_period_check: mpmath status added", flush=True)
    else:
        print("task5 low_period_check: marker NOT FOUND (skip)", flush=True)
    bd = d["boundary"]
    m2 = "本次交付仅有题内公式与内联脚本，未生成文件、未修改原文件，也未独立运行 SageMath。"
    a2 = ("本次交付未独立运行 SageMath 认证脚本；上述低周期声称界已完成 mpmath 90 位十进制工作精度独立数值复核"
          "（复核日志："+LOGPATH+"），该日志不是 QQbar/AA 严格证书，故不据此将声称界列为已证结论。"
          "本次仅交付文本，未生成新文件、未修改原始研究文件。")
    if m2 in bd:
        d["boundary"] = bd.replace(m2, a2, 1)
        print("task5 boundary: mpmath status added", flush=True)
    else:
        print("task5 boundary: marker NOT FOUND (skip)", flush=True)
    save(p, 5, d)

    # 同步到仓库交付文件
    for n, repo_f in [(5,"residue_distance_improvement.md"),(6,"unified_certificate.md")]:
        shutil.copy(G/f"gpt_p1_task{n}.answer.md", REPO/repo_f)
        print(f"synced task{n} -> {repo_f}", flush=True)

    # 校验
    for n, fld, _, old, new in FIXES:
        _, d = load(n)
        assert old not in d[fld], f"{fld}: 旧串残留"
        assert new in d[fld], f"{fld}: 新串缺失"
    print("ALL VERIFIED", flush=True)


if __name__ == "__main__":
    main()
