```litreview
[
  {
    "claim": "定理A",
    "prior": "利用内部地址（internal addresses / angled internal addresses）与揉捏序列描述 Mandelbrot 集组合结构、区分双曲分支并给出组合可实现性判定",
    "source": "Lau–Schleicher《Internal Addresses of the Mandelbrot Set and Galois Groups of Polynomials》（摘录引言、目录 Sections 3–7、pp. 2–3）",
    "same": "均涉及对 Mandelbrot 集双曲分支及其组合/归属关系的识别与区分",
    "new": "定理A针对精确周期 p 的父中心与候选中心，采用有限阶泰勒截断直接判定卫星身份且无需路径追踪；摘录中未见此类局部解析截断判定法",
    "verdict": "无法判定",
    "basis": "摘录仅包含导言、目录及第3页开头片段，未呈现 Sections 3–7 的具体定理与判定细节；虽可看出其主线为组合内部地址而非泰勒截断，但依据有限摘录不足以排除正文中存在相关解析判据",
    "confidence": "中"
  },
  {
    "claim": "定理A",
    "prior": "双曲分支乘子映射 ρ_W 的逆函数 ψ_W（及 log ρ_{W_m} 的逆 ψ_m）在单位圆盘与 wake/limb L(W,t) 相关区域内的单叶/全纯延拓与半径估计，以及逐步连续追踪分岔外角",
    "source": "Levin《Multipliers of periodic orbits of quadratic polynomials and the parameter plane》(2007, arXiv:math/0702011v1，不等式(2)段落及 ψ_W 延拓陈述(b))",
    "same": "均以双曲分支乘子逆映射 ψ_W 的全纯性质与延拓半径为工具刻画父分支向分岔/卫星分支的过渡",
    "new": "定理A主张用有限阶泰勒截断直接判定卫星身份而无需路径追踪；摘录中 Levin 采用的是沿分岔逐步连续性（step by step, by continuity）及单叶延拓域刻画，未见有限阶泰勒截断判定定理",
    "verdict": "无法判定",
    "basis": "摘录仅为零散片段，缺少不等式(2)及主要定理的完整陈述，无法核验其显式定量延拓界是否直接蕴含或接近有限阶泰勒截断判定",
    "confidence": "中"
  },
  {
    "claim": "定理A",
    "prior": "全文未取得，不做比对",
    "source": "Milnor；Douady–Hubbard；Basu–Pollack–Roy（全文未取得，不做比对）",
    "same": "全文未取得，不做比对",
    "new": "全文未取得，不做比对",
    "verdict": "无法判定",
    "basis": "上述三篇/套参考文献未取得全文，按审计规则不做比对与推测",
    "confidence": "低"
  },
  {
    "claim": "伴随恒等式",
    "prior": "乘子映射逆函数 ψ_W 的导数（乘子导数）与 Ruelle 算子的联系（文中引用文献 [11] 的 Theorem 2）",
    "source": "Levin《Multipliers of periodic orbits of quadratic polynomials and the parameter plane》(2007, arXiv:math/0702011v1，Section 3.1 'Derivative of multiplier and Ruelle operator')",
    "same": "均将双曲分支乘子（或其逆映射 ψ）的导数与 Ruelle/转移算子方法相联系",
    "new": "本文给出显式恒等式 1/F_m'(x) = T_m(x) ψ_x'(0) 并与距离界结合；摘录中未出现该具体公式与距离界",
    "verdict": "无法判定",
    "basis": "摘录中 Section 3.1 仅保留标题及一句'see Theorem 2 of [11]'，缺失核心公式与推导，无法判断该文献或其所引 [11] 是否已含等价恒等式",
    "confidence": "中"
  },
  {
    "claim": "伴随恒等式",
    "prior": "运用积分与转移（Ruelle 型）算子研究级数 ∑_{n≥0} 1/(f^n)'(c) 的绝对收敛性与非零和，以及不变线场不存在性条件",
    "source": "Levin《On an Analytic Approach to the Fatou Conjecture》(2002，摘要、Theorem 1、Corollary 1、Theorem 2、Theorem 1'、Corollary 1')",
    "same": "均使用 Ruelle/转移算子工具并处理迭代导数倒数 1/(f^n)'(c) 型表达式",
    "new": "摘录聚焦于动力平面 Julia 集上的不变线场与 Fatou 猜想，未见参数平面双曲中心处的恒等式 1/F_m'(x) = T_m(x) ψ_x'(0) 及配套距离界",
    "verdict": "无法判定",
    "basis": "摘录止于 Proposition 1 开头，未包含后文转移算子具体恒等式的构造与证明，不足以完全排除其中出现相同代数/伴随恒等式的可能",
    "confidence": "中"
  },
  {
    "claim": "伴随恒等式",
    "prior": "全文未取得，不做比对",
    "source": "Milnor；Douady–Hubbard；Basu–Pollack–Roy（全文未取得，不做比对）",
    "same": "全文未取得，不做比对",
    "new": "全文未取得，不做比对",
    "verdict": "无法判定",
    "basis": "上述参考文献未取得全文，按审计规则不做比对与推测",
    "confidence": "低"
  },
  {
    "claim": "定理B",
    "prior": "参数 |c| 的估计（J_c 连通时 |c| ≤ 2，否则借助 Böttcher 坐标逆函数 Ψ_c 单叶延拓估计）及 ψ_m 的全纯延拓圆盘半径估计",
    "source": "Levin《Multipliers of periodic orbits of quadratic polynomials and the parameter plane》(2007, arXiv:math/0702011v1，Comment 1(a) 所在段落及不等式(2)段落)",
    "same": "均涉及二次多项式族参数平面上的定量估计",
    "new": "定理B给出参数 c 到周期 q 中心零点集 Z(F_q) 距离的显式上界 dist(c, Z(F_q)) ≤ 2^((5q-1)/2)|F_q(c)|；摘录中未出现此类关于 Z(F_q) 的距离-函数值定量上界",
    "verdict": "无法判定",
    "basis": "在已提供的摘录片段中未见类似零点距离上界，但摘录非全文，且多项式根距界可能落于未取得全文的文献范围内，故仅据摘录不能做出最终原创性定论",
    "confidence": "中"
  },
  {
    "claim": "定理B",
    "prior": "摘录中未见与 Z(F_q) 零点距离上界相关的定量估计",
    "source": "Lau–Schleicher（摘录 pp. 2–3）与 Levin (2002)（摘录摘要至 Proposition 1 开头）",
    "same": "均以二次多项式族/Mandelbrot 集为研究对象",
    "new": "定理B的显式距离界 dist(c, Z(F_q)) ≤ 2^((5q-1)/2)|F_q(c)| 在两篇摘录中均无对应内容",
    "verdict": "无法判定",
    "basis": "两篇摘录的主题分别为组合内部地址/Galois 群与 Fatou 猜想/不变线场，摘录内容与定理B无直接重合，但均仅为全文节选，不足以单独支撑全局原创性结论",
    "confidence": "中"
  },
  {
    "claim": "定理B",
    "prior": "全文未取得，不做比对",
    "source": "Basu–Pollack–Roy；Milnor；Douady–Hubbard（全文未取得，不做比对）",
    "same": "全文未取得，不做比对",
    "new": "全文未取得，不做比对",
    "verdict": "无法判定",
    "basis": "特别是涉及多项式根距与有效代数几何界的 Basu–Pollack–Roy 以及 Milnor、Douady–Hubbard 均未取得全文，按审计规则不做比对",
    "confidence": "低"
  }
]
```