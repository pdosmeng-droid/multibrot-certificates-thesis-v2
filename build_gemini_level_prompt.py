#!/usr/bin/env python3
"""组装给 Gemini 的『成果级别 + 能否写完整论文 + 署名』提问。
Gemini 每次调用独立，读不到历史，必须把它自己前三轮的结论内嵌。"""
from pathlib import Path

G = Path("/workspace/gpt")

def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8", errors="ignore").strip() if p.exists() else "[缺失]"

parts = []
A = parts.append

A("""# 新问题：成果级别 + 能否写完整论文 + 署名

这是你（Gemini）在上一轮任务里对一批工具的评估的续问。你没有跨调用记忆，
所以下面把你自己在前三轮里的结论**原样内嵌**，作为你自己的判断基础。请基于它们回答，不要推翻重来。

----- 你第 1 轮评估（原样）-----
""")
A(read(G / "gemini_paper_light.answer.md"))
A("\n\n----- 你第 2 轮评估 / 查重后判定（原样）-----\n")
A(read(G / "gemini_paper_round2.answer.md"))
A("\n\n----- 你第 3 轮最终定稿口径（原样）-----\n")
A(read(G / "gemini_paper_final.answer.md"))
A("""

----- 核心工具一句话回顾 -----
工具 A（R2/R12 预定阶标记卫星边判支）+ 伴随引理（残差-距离界）。
经查重：可判定性 = S（已知），显式无路径证书 + 距离界 = N 候选（未确认首创，主动放弃优先权主张）。
Lean 已编译验证，公理仅 propext/Classical.choice/Quot.sound。你的结论是 START_WRITING。

## 请你回答三个新问题（这次可以给长一点，但请分点清晰）

### 问题 1：这个成果大概是什么学术级别？
请从下面这个梯度里定位，并说明理由（可落在两档之间，但要给出最贴切的一档）：
- 本科课程作业
- 本科毕业论文
- 硕士课程作业
- 硕士毕业论文
- 博士课程作业
- 博士毕业论文

判据请具体：按"数学内容的新颖度 + 证明的技术深度 + 篇幅/完整度 + 是否需要导师级指导 + 在论文评价体系中的位置"
逐项给判断。特别注意：这里的贡献是"显式证书 + 距离界 + Lean 形式化"，且**不主张数学首创**——
请诚实评估它在真实学位评价体系里能站到哪一档，不要为了鼓励而拔高，也不要过度自贬。

### 问题 2：能不能写一份完整的论文？
- 以目前的材料，写一份**结构完整、可投稿**的论文现实吗？还缺哪些硬内容（实验、锐化、查重、定理证明补全）？
- 如果马上动手，你能交付到什么程度（完整 LaTeX 初稿 / 大纲 + 关键引理 / 只能大纲）？
- 给出一份"完整论文"应达到的页数/字数/章节规模估计。

### 问题 3：署名
用户要求在论文上署名三方：**GPT、Gemini、以及 DiSi Zhu（用户本人）**。
请就署名给出你的专业意见：
- 三方各自适合用什么署名形式/贡献声明（AI 作为合著者在当前期刊/arXiv 惯例下怎么写？用户作为人类作者如何标注？）
- 给出一段可直接用的 Author Contributions / Acknowledgments 措辞。
- 如果署名 AI 有学术出版规范上的风险，如实说明，并给出规避方案（如放 Acknowledgments 而非 author list）。
""")

out = G / "gemini_level.prompt.md"
out.write_text("\n".join(parts), encoding="utf-8")
print("written:", out, "chars:", len(out.read_text(encoding="utf-8")))
