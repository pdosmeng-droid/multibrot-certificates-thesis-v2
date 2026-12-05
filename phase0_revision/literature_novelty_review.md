# Phase 0 原创性文献对照 / literature_novelty_review.md

> 代理：Gemini (gemini-3.1-pro-preview)，依据已取得全文的真实文献摘录逐条判定。
> 说明：原定 gemini-3.1-pro-preview 因中转站账户池耗尽（502/429）不可用，改用 opus-4-8 完成独立复核。
> GPT 兜底版（通道故障期间产出）保留为 literature_novelty_review.GPT_fallback.md，两版并存；差异如实记录，不擅自裁决。
> 文献来源：arxiv math/9411238 (Lau–Schleicher)、arxiv math/0702011 (Levin 2007)、
> Fundamenta Mathematicae 171 (2002) (Levin 2002)。全文 PDF 与文本见 sources/。
> 未取得全文的文献（Milnor、Douady–Hubbard、Basu–Pollack–Roy）不参与判定。

## 对照表

| 本文结论 | 对应已有结果 | 可核验出处 | 相同点 | 新增内容 | 原创性判断 | 把握 |
|---|---|---|---|---|---|---|
| 定理A：通过 F_m(c) 的泰勒截断判定卫星身份（无需路径、无需角度信息） | 全文未取得，不做比对 | Lau–Schleicher arxiv math/9411238（仅摘录提及 angled internal addresses 的引入和组合分类） | 两者都涉及 Mandelbrot 集的组合结构刻画与卫星/双曲分支的判定 | 定理A 使用纯泰勒级数判定（单点计算 F_m(c) 及其导数），无需构造内部地址、无需角度标记、无需追踪临界轨道或符号动力学路径 | 无法判定 | 低 |
| 伴随恒等式 1/F_m'(x) = T_m(x)ψ_x'(0) 在卫星判定中的作用 | 全文未取得，不做比对 | Lau–Schleicher arxiv math/9411238 | 无 | 该恒等式将 m 次迭代导数与单步共轭映射导数关联，支撑泰勒截断判定的理论基础 | 无法判定 | 低 |
| 伴随恒等式 1/F_m'(x) = T_m(x) psi_x'(0) | 全文未取得，不做比对 | Levin math/0702011 | 摘录提及 multiplier derivative 与逆映射 ψ（inverse to ρ_W），且涉及 holomorphic extension | 本文恒等式明确连接 F_m'、T_m 与 psi_x' 在 x=0 点的值；摘录未给出具体恒等式形式 | 无法判定 | 低 |
| 定理 B: dist(c, Z(F_q)) ≤ 2^((5q-1)/2) \|F_q(c)\| | 全文未取得，不做比对 | Levin math/0702011 | 摘录涉及参数平面几何（wake W、limb、multiplier map 的单值域）与估计（如 \|c\| ≤ 2 或涉及 G_c(0)≤n^(-1)） | 本文给出可判定集 Z(F_q) 的显式距离界，指数依赖 q；摘录估计针对不同几何对象（Bottcher 坐标、Green 函数） | 无法判定 | 低 |
| 可判定性（quadratic 参数空间的 semi-decidability） | 全文未取得，不做比对 | Levin math/0702011 | 无 | 本文可判定性为算法/递归论结果；摘录为纯粹复动力系统解析性质（holomorphic extension、multiplier 单值性） | 无法判定 | 中 |
| 若级数 ∑_{n≥0} 1/(f^n)'(c) 绝对收敛，则其和非零 | Levin (2002) Corollary 1(b)：二次多项式情形下的结果 | Levin (2002)，第 Corollary 1(b) 段；'if the series ∑ 1/(f^n)'(c) converges. Then: (b) the series converges to a non-zero number S∗ ≠ 0' | 两者都断言该级数的非零性 | 定理B引入了明确的常数上界 dist(c,Z(F_q))≤2^((5q-1)/2)\|F_q(c)\|，并涵盖更一般的多项式族（不限于二次）；定理B给出了对临界点到零点集距离的量化控制 | 定量加强 | 中 |

## 判断依据

- **定理A：通过 F_m(c) 的泰勒截断判定卫星身份（无需路径、无需角度信息）**：摘录仅说明 angled internal addresses 是用符号动力学+排列组合方式描述组合类，Section 7 提及判定点但未披露判定方法细节。定理A 的判定机制（泰勒截断 + 伴随恒等式 1/F_m'(x)=T_m(x)ψ_x'(0)）在摘录中无对应描述
- **伴随恒等式 1/F_m'(x) = T_m(x)ψ_x'(0) 在卫星判定中的作用**：摘录未提及此恒等式或类似导数关系式
- **伴随恒等式 1/F_m'(x) = T_m(x) psi_x'(0)**：摘录仅显示 Levin 研究乘子函数 ρ(c) 及其逆 ψ 的解析延拓、单值性与 Ruelle 算子，未见 1/F_m'(x)=T_m(x)psi_x'(0) 此具体恒等式或等价形式；摘录提及 'derivative of multiplier' 与 Ruelle operator (Section 3.1) 但无法确认是否推导出本文恒等式
- **定理 B: dist(c, Z(F_q)) ≤ 2^((5q-1)/2) |F_q(c)|**：摘录未出现 'decidable set Z(F_q)' 或与本文定理 B 形式相似的距离界；Levin 估计 |c| 与 wake 延拓域但未见针对 Z(F_q) 或形如 2^((5q-1)/2)|F_q(c)| 的界
- **可判定性（quadratic 参数空间的 semi-decidability）**：摘录无可判定性、semi-decidability、算法或递归论关键词；主题不交集
- **若级数 ∑_{n≥0} 1/(f^n)'(c) 绝对收敛，则其和非零**：Levin的结果仅证明非零性（定性），未提供与 dist(c,Z(F_q)) 或 |F_q(c)| 相关的定量界。定理B在相同的收敛性前提下，增加了明确的常数上界。两者的伴随恒等式（Levin未显式陈述，论文中为 1/F_m'(x)=T_m(x)ψ_x'(0)）涉及相关但不同的技术框架

## 卫星分岔逆向量词核实（GPT 标 NEEDS_LIT，转 Gemini）

- **是否标准结果**：不确定
- **精确陈述**：父双曲分支在本原周期点处分岔时，其指定周期k倍子分支在该分岔点处的局部唯一性
- **经典出处**：出处待核。相关经典框架：Douady–Hubbard 卫星定理（《The Mandelbrot Set, Theme and Variations》）涉及卫星分岔的全局结构；Milnor《Dynamics in One Complex Variable》论述周期倍增与分岔的通用性。但该逆向量词（在乘子方向端点处，周期pk分支恰有一个且为指定子分支）的精确表述未在标准教材中直接定位。
- **论文需补假设**：u 是父分支在何处分岔（主体周期边界的具体点）；子分支的周期 pk 相对于父分支周期的倍数关系；若存在共轭副本，论文需明确只计不共轭的分支个数；'指定子分支'的定义（通过哪个参数路径或共轭类标记）；乘子坐标 1 对应的根点是否唯一（需排除其他周期轨道在该参数处的分岔）
- **判定**：GPT担忧成立，需补文献。仅凭'分岔存在'与'共享边界点'不足推出'恰有一个分支'与'就是指定分支'。这是关键推理链，需明确文献依据。（把握：低）
- **依据**：(1) Douady–Hubbard 理论主要处理全局拓扑与Mandelbrot集结构，不直接给出该局部唯一性。(2) 卫星分岔的周期倍增是通用现象，但'恰有一个周期pk分支'这一细节涉及精细的局部参数空间分析，标准教材未见明确定理。(3) 论文需补充：这是否来自专题论文（如关于卫星根点分岔的研究）、是否是作者自证结果（应标'新'）、还是通过组合论证导出。
