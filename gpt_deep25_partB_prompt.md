# 第九轮 · 第二段：把第一段的分析收口为决策与 Lean 引理

（你已经完成 10 子代理深度分析并做了交叉辩论，主线是「同址停止盒的失败面积递推 + 同块验根证书」，卡点是两条：计入长返回后真实参数面积的条件损失、成功批次的临界方程根是否就是逆直化选定中心且距离≤1/P_n。）

现在请收口，只输出两样东西：

1. **decision JSON**：{"verdict":"SOLVED"|"CLOSED_MAJOR"|"ADVANCED"|"PARTIAL"|"NO_PROGRESS","advance":"...","closes_problem":true/false,"score_68_chance":"高/中/低","lean_artifacts":"...","reason":"..."}

2. **一个可编译的 Lean 引理**：从第一段主线里挑一个能在 Mathlib 严格落地的核心环节写成 theorem main。优先考虑「同址停止盒失败面积递推」这一可形式化环节：给定测度 ν、递减的失败盒列、条件命中比例下界 p_j，证明尾部失败集并集测度 ≤ ν(D)·∏(1-p_j)，或证明"关键在 Σp_j 发散 ⇒ 尾部失败测度→0"。若这个环节也需未证假设，请把它们列为 theorem 的假设参数（不要写 sorry）。import Mathlib，无 sorry/axiom/admit/native_decide。

篇幅适中，务必完整写完（decision JSON + 一个 Lean 代码块 + 简短说明），不要中途截断。
