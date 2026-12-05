#!/usr/bin/env python3
"""精简版：让 Gemini 先做筛选与新颖性判断，避免长输出触发网关 5 分钟超时。
所有数学内容从磁盘逐字读取。"""
from pathlib import Path

G = Path("/workspace/gpt")
O = Path("/workspace/oma")

def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8", errors="ignore").strip() if p.exists() else "[文件缺失]"

def upto(s, marker):
    i = s.find(marker)
    return s[:i].strip() if i > 0 else s

parts = []
A = parts.append

A("""# 任务：从下列经 Lean 验证的工具中挑 1 个，判断能否写成论文（简短回答）

## 背景
两个 AI 通道攻坚一道公开未解题（Multibrot 集边界零面积，68 分）失败，决定归档。
但过程中产出一批可复用数学工具，多数已用 Lean 4.33.1 + Mathlib 编译验证、公理干净
（仅 propext/Classical.choice/Quot.sound，无 sorry/axiom/admit/native_decide）。
用户新目标：**不冲原题，把这些工具之一写成一篇诚实可发表的小论文/note，哪怕只够一个工具。**

## 红线
没查重就说没查重，绝不虚报「首创」。区分「项目内新工具」「已编译引理」「数学界首次发现」。
你读不到本地文件，材料已内嵌；需要论文原文点名给我，我抓来逐字回传。

## 核心工具 A（GPT 唯一认领的「项目内新工具」）：预定阶标记卫星边判支
给定已标记父中心 a（周期 p）、指定内角对应的本原 k 次单位根 ζ、候选根 r，
用**按周期预定的有限截断阶 N** 一次性判定 r 是否为指定卫星子中心。
不追踪分岔路径、不需预知分岔点、不需沿路选「最近根」；截断阶对同周期同角度候选共用。
""")
A("\n---- R2 主线（逐字，截到「十个视角」前）----\n")
A(upto(read(G / "auto_r002.answer.md"), "**十个视角**"))
A("\n---- R2 Lean（逐字）----\n" + read(O / "auto_r002.lean") + "\n")
A("\n---- R12 主线（逐字，截到「十个视角」前）----\n")
A(upto(read(G / "auto_r012.answer.md"), "**十个视角**"))
A("\n---- R12 Lean（逐字）----\n" + read(O / "auto_r012.lean") + "\n")

A("""
## 其余已验证工具（一句话；Lean 全文在上一份简报，此处省略）
- B 双纤维间距 + 扩大窗覆盖定理（β/(2+L/κ)²·μ(G) ≤ μ(X)，L=C√(n+1)）
- C 分组 limsup 零测（直径有界 + 管状预算有限）
- D 短返回根定位（q=2,3,4 显式因式分解）
- E 失败面积乘积（递降集条件命中率 ⇒ 乘积上界）
- F 卫星塔权重（Σ1/q²=23/24<1 ⇒ limsup 零测）
- G 中性周期根窗（乘积等式 + 残余界 ⇒ 某根入指定盘）
- H 多孔性零测（Besicovitch 密度定理，Gemini 独立产出）
- I H1/H2 归约（原题拆分，非独立新工具）

## GPT 自己的原创性判断（诚信基准，纳入考量）
六组工具里**只有 A 被归为 N（值得查重，未确认首创），其余全 S（标准工具的应用/适配）**。
GPT 原话：认领 A 为「项目内可复用新工具」，10 分满分接 6 分；「学界首创的肯定现在不领」。
头号查重杀手：**Basu–Pollack–Roy《Algorithms in Real Algebraic Geometry》的 roadmap 算法**
——若通用半代数连通分量算法 + 局部 Bézout 接触阶界直接给出同输入同输出判据，A 就降为 S。

## 请简短回答（总共不超过 1500 字，这一步不要写完整论文骨架）
1. 选哪个工具？一句话理由。
2. 它相对已知文献新在哪？最可能被哪篇工作覆盖？
3. 必须查重的清单（作者/题目/要抄的定理/判定标准），点名让我抓原文。
4. 够不够写一篇小论文/note？若够，是什么层级；若不够，补到什么程度才够。
""")

out = G / "gemini_paper_brief_light.prompt.md"
out.write_text("\n".join(parts), encoding="utf-8")
print("written:", out, "chars:", len(out.read_text(encoding="utf-8")))
