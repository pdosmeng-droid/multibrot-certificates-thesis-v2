# Phase 1 任务 1/批：未约化结式的周期重数障碍（§3.1，P1 第一优先）

你是数学研究代理，主导推进 Phase 1。任务书纪律：先交可验证的定量定理/反例，不在文稿里空称"更快"；无法改善就给可证明的障碍、失败原因和实际可运行范围；区分严格无路径版本与放宽版本，不混用主张；不虚构文献、定理、编译结果。

## 本轮聚焦（任务书 §3.1 + §3.2）
任务书原文（逐字）：
```
## 3. P1 — 核心研究方向 A：改善无路径认证的复杂度

**现状：** 原文 §5.6、§6.3 明确指出算法的先验泰勒阶数不实用，且没有位复杂度分析。当前约束为

$$qL(1-\sigma)<d^D,\qquad \frac{2\sigma^{N+1}}{1-\sigma}<\frac d2,$$

其中 $D=\deg Q$。当 $d$ 很小时，$d^D$ 的全局最坏情况估计使 $\sigma$ 极接近 1。若取 $1-\sigma$ 在允许量级附近，则 $N$ 大致涉及 $qL d^{-D}$ 及对数因子；这是当前方案的量级问题，并非所有可能算法的复杂度下界。

### 3.1 优先解决未约化结式的重数障碍

原文猜测局部重数 $\mu$ 可能仅依赖 $k$。然而，一个精确周期为 $p$ 的父轨道有 $p$ 个不同周期点；在该轨道可解析延拓的邻域，原始结式的局部因子包含 $(\lambda_p(c)^k-1)^p$，其中 $\lambda_p$ 为父周期乘子。在卫星分岔点 $\lambda_p=\zeta$，此因子已带来至少 $p$ 重贡献。因此，对未经约化的 $Q$，不能直接期待仅依赖 $k$ 的统一重数界。这个障碍还应在正式证明中核查并写明。

- [ ] 研究原始结式的因子结构，按精确周期、周期轨道而非周期点分析重复贡献。
- [ ] 研究动力分圆多项式（dynatomic polynomials）、周期轨道乘子多项式和平方自由化。注意平方自由化只保证端点根不重复，并不会自动保持整个 $M(c,t)$ 的公共方程及定量误差估计。
- [ ] 证明约化后的方程仍对父曲线 $A(s)=\psi_a(\zeta s)$ 与子曲线 $B_r(s)=\psi_r(s^k)$ 成立，并正确处理低周期形式周期与分岔处的重根。
- [ ] 给出局部重数定理或明确反例；比较原始与约化结式的次数、系数高度、根分离、构造成本。

### 3.2 局部根分离与误差控制

- [ ] 用局部因子分解研究 $Q(c)=(c-c_0)^\mu H(c)$，给出可认证的 $|H(c)|$ 下界和适用邻域。
- [ ] 尝试将全局阈值 $d^D$ 替换为 $\kappa d^\mu$；必须明确 $\kappa$、$\mu$ 的依赖、计算方式和适用范围。
- [ ] 避免循环论证：不能在尚不知道指定卫星端点或分支身份时，直接使用只有已知该端点才能获得的局部信息。若需要预先隔离所有端点，应计入预处理成本并说明与“无路径”的区别。
- [ ] 对每个候选中心证明足以区分接受与拒绝的统一控制，而不是只证明正确卫星的局部收敛。

### 3.3 乘子映射的定量横截性

- [ ] 研究父周期乘子在 $\zeta\ne1$ 的分岔点附近的解析延拓、导数非退化及有效下界。
- [ ] 单独处理子周期乘子趋于 $1$ 时的抛物分岔局部正规形、周期点合并及乘子映射行为。
- [ ] 尝试证明有效的端点连续性估计，例如 $|\psi_a(\zeta s)-c_0|\le C_A(1-s)^\alpha$；对子曲线建立对应估计。$C_A,\alpha$ 等须证明，不预设一定为线性。
- [ ] 如果改用自适应精度、解析延拓或其他方法，区分严格无路径版本与放宽无路径要求的新算法，不可混用主张。

### 3.4 复杂度定理与基准

- [ ] 为结式构造、平方自由化、代数根隔离、数域运算、泰勒系数计算和最终区间求值分别建立成本模型。
- [ ] 明确输入规模：$p,k,q$、代数根表示、系数高度、目标精度；区分关于 $q$、$2^q$ 与输入位长度的复杂度。
- [ ] 分开统计一次性预处理和每个候选根的边际认证成本；比较同任务的经典组合方法及认证路径跟踪。
- [ ] 尽可能建立新的有效阶数上界；若无法改善，给出可证明的障碍、失败原因和实际可运行范围。

### 验收产物

`certificate_optimization.md`、`complexity_analysis.md`、相关算法实现及证明。核心目标是得到一个可验证、严格且确有改善的定量定理，而不是仅在文稿中宣称更快。若仅有条件性定理，须完整列出未解决假设。

---


```

（附）方向 B 残量—距离界原文，供你判断重数约化与残量估计的相互作用：
```
## 4. P1 — 核心研究方向 B：强化残量—距离界

原文定理 B 的显式常数为 $C_q=2^{(5q-1)/2}$，且原文 §3.5、§5.5 承认估计粗糙。建议定义最优全局常数：

$$C_q^*=\sup_{c\notin Z(F_q)}\frac{\operatorname{dist}(c,Z(F_q))}{|F_q(c)|}.$$

### 任务

- [ ] 从原文的部分分式界 $S_q=\sum_{x\in Z(F_q)}1/|F_q'(x)|$ 出发，分析 $C_q^*\le S_q\le C_q$ 的松弛来源。
- [ ] 研究 $C_q^*$ 的严格上下界；由趋近单根可得 $C_q^*\ge\max_x 1/|F_q'(x)|$，应给出证明并探索更强下界。
- [ ] 针对轨道因子 $T_m(x)$、乘子逆映射导数及面积和的相关性，研究加权估计，避免简单地逐项用统一最坏常数放大。
- [ ] 区分精确周期 $q$ 与周期整除 $q$ 的根；研究动力分圆因子 $Q_q$ 的单独误差界（注意不要与原文端点结式 $Q$ 混淆）。
- [ ] 研究是否存在更小指数的全局界、多项式界或与周期无关的界；以上均为开放研究目标，不能预设成立。
- [ ] 探索指定根、指定周期或指定卫星的局部距离界；列出必要的隔离与身份假设。
- [ ] 用低周期精确计算检验公式并寻找反例，再用高精度数值探索渐近行为；若只能证明上界而不能确定最优值，明确说明。

### 基础验算

| q | 原文常数 $C_q$ | 已知可供检查的低周期事实 |
|---:|---:|---|
| 1 | 4 | $F_1(c)=c$，故 $C_1^*=1$ |
| 2 | $2^{9/2}\approx22.6274$ | $F_2=c(c+1)$，最优全局常数为 2 |
| 3 | 128 | 待严格计算 |
| 4 | $2^{19/2}\approx724.0773$ | 待严格计算 |
| 5 | 4096 | 待严格计算 |

对于 $q=2$，可利用 $\operatorname{dist}(c,\{0,-1\})/|c(c+1)|=1/\max(|c|,|c+1|)\le2$，在 $c=-1/2$ 取等号。

### 验收产物

`residue_distance_improvement.md`：原界的独立证明、最优常数的定义与低周期结果、改进定理或条件性结论、反例与失败尝试、可复现计算。若未取得实质性改进，保留原界并准确说明其局限。

---


```

## Phase 0 已由双代理交叉验证通过的结论（作为起点，不必重复证明）
- 问题 C 结论（GPT 提、Gemini 独立交叉验证同意）：在父中心 b、乘子 ζ（order k≥2）处，未约化 Q(c)=M_q(c,1) 局部含因子 (λ_p(c)^k−1)^p，故在 b 处消失阶 ≥p；p 对固定 k 无界，因此"仅依赖 k 的统一重数上界"必须撤回。
- 手算反例（双代理独立重算一致）：p=2,k=1 时 Q=(4c−1)(4c+3)^3，同时含多余端点 (c=1/4) 与重根 (重数 3≠p=2)。
- Phase 0 勘误 §5.5：平方自由化只保证端点根不重复，不自动保持公共方程 M(c,t) 与定量误差估计；不能把 D 换成平方自由次数仍沿用同一残量估计（重根附近 |rad(Q)|/|Q| 可无界）。
（errata 原文）
```
# errata.md | 三项均需修改；以下英文可直接用于英文稿。
[核] A，§3.5 Remark 3.10，方向写反。替换：“The estimate is an upper bound on the distance to the zero set, or equivalently the residual lower bound |F_q(c)| ≥ 2^{−(5q−1)/2} dist(c,Z(F_q)). It gives neither a lower bound on that distance in terms of the residual nor the reverse linear estimate. Without isolation, the nearby zero need not be a prescribed zero.”
[核] B，§6.1，区分点估计和整区间判决。替换：“Let y denote the exact distance between the two truncated values. For valid inputs, either y<3d or y>5d. If |ŷ−y|<d, accept for ŷ<4d and reject for ŷ>4d; equality is impossible under these hypotheses. Alternatively, given a certified interval J containing y, accept if sup J<4d, reject if inf J>4d, and otherwise refine J. A diameter less than d suffices for this whole-interval test.” 反例：d=1，y=2.9，J=[2.8,4.2] 半径仅 0.7 却跨越 4。直径条件保证区间落在 4d 一侧，不保证落在 3d 以下或 5d 以上。两截断值各自的计算误差须合计到 y 的误差。
[核] C，§5.6，应撤回原始结式的 k-only 猜想，而非仅标“尚待证明”。替换：“At a satellite parameter b with parent period p and multiplier ζ of order k≥2, the unreduced specialization M_q(c,1) has the local holomorphic factor (λ_p(c)^k−1)^p, one copy for each point of the parent cycle. Its order of vanishing at b is therefore at least p. Since p is unbounded for fixed k, no multiplicity bound depending only on k holds for this specialization. We make no multiplicity claim for an orbit-reduced equation.”
[核] §5.5 建议替换：“The endpoint test uses separation of the distinct zeros of M_q(c,1). The residual estimate concerns F_q and is not used for this separation.” 二者可共用中心单根性引理，不等于 A 调用 B。平方自由化可用于计算 d，不可把 D 直接换成平方自由次数继续使用同一残量估计：在重根附近 |rad(Q)|/|Q| 可无界。
[核/阻] §§4、6 的算法规格应明列 k≥2、精确周期筛选、嵌入与共轭角、仅一个端点根时的 d 约定，以及最终比较的总误差。输入尚未认证或精度不足不是数学拒绝。§7 所有“已验证”措辞按下列 Lean 报告限定。本轮提供替换文本，未修改或编译双语源码，不能标作已合并勘误。

```

## 你要产出的东西（本轮只做 §3.1 的"因子结构 + 重数定理/反例"核心，不要一次做完整个 Phase 1）
1. **因子结构定理**：对原始结式 M(c,t) 与 Q(c)=M(c,1)，按精确周期/周期轨道而非周期点分析重复贡献。给出（或严格陈述）局部因子分解，说明 (λ_p^k−1)^p 型因子从何而来、轨道数 vs 点数的精确对应。
2. **局部重数定理或明确反例**：给出 μ 的精确表达（或可计算上界），明确它依赖哪些量；若不存在仅依赖 k 的界，给出严格论证 + 已验证的低周期实例支撑。
3. **约化方程的相容性**：用动力分圆多项式（dynatomic）/轨道乘子多项式定义约化方程，核查它是否仍对父曲线 A(s)=ψ_a(ζs)、子曲线 B_r(s)=ψ_r(s^k) 成立；正确处理低周期形式周期与分岔重根；明确平方自由化丢了什么。
4. **原始 vs 约化对比表**：次数、系数高度、根分离、构造成本、能否接残量估计——逐项标注"已证/估计/开放"。
5. **诚实边界清单**：哪些是严格证明、哪些依赖输入 H/I、哪些是手算/待数值实验、哪些开放；不虚构、不升级主张。

## 输出格式
一个 ```phase1_result ... ``` fenced block，内含 JSON：
{"factorization":"...", "multiplicity_theorem":"...", "reduction_compatibility":"...", "comparison":{...}, "boundary":"...", "artifacts":["certificate_optimization.md 等"], "next_steps":["..."]}
字段值可含 LaTeX 与简短证明要点。控制 6000 tokens 内，宁可少而准。不修改任何原文件、不写 LaTeX 到仓库。
