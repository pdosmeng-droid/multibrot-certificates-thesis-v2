# 任务：把这些经 Lean 验证的工具之一 / 组合，评估并写成一篇论文

## 0. 背景（重要，先读）

过去两天两个 AI 解题通道（GPT 和 Gemini）攻坚一道 OMA/FormalConjectures 上的 68 分题：
`volume_frontier_multibrotSet_eq_zero`（Multibrot 集边界零面积）。这是数学界的公开未解问题
（上游文件把 `volume_frontier_mandelbrotSet_eq_zero` 标为 `@[category research open] ... sorry`）。
三方独立判断该题无法在合理时间内闭合，已决定归档换题。

**但攻坚过程中产出了一批可复用的数学工具，其中不少已用 Lean 4.33.1 + Mathlib 编译验证、公理干净
（只有 `propext / Classical.choice / Quot.sound`，无 `sorry/axiom/admit/native_decide`）。**
用户的新目标是：**不要继续冲那道未解题，而是把这些工具单独拎出来，看看能不能写成一篇论文——
哪怕只够写其中一个工具，也算实实在在的进步。**

## 1. 你的角色与红线

- **你（Gemini）主导判断**：哪个工具最有论文潜力、够不够新颖、需要补什么查重、论文该怎么写。
- 我（runner）只做辅助：编译 Lean、抓取你点名的论文原文、归档。我不给数学指导、不替你选型。
- **学术诚信红线（必须遵守）**：没做的文献查重就说没做，绝不虚报「首创」；
  区分「项目内新工具」「已编译验证的引理」「数学界首次发现」三件事；
  论文若写，创新点表述必须与已知文献对照后给出，不能靠独立推导就声称 priority。
- 你读不到本地文件，本简报已把所有材料内嵌。若需要某篇论文原文，点名给我，我去抓后逐字回传。

## 2. 请交付什么

1. **筛选**：从下列工具中挑出 1 个（最多 2–3 个）最有论文潜力的，说明理由。
2. **新颖性评估**：它相对已知文献新在哪；哪些部分可能已被覆盖；最危险的「查重杀手」是哪篇工作。
3. **查重清单**：列出必须核对的具体论文/定理（作者、题目、要抄的定理陈述、判定标准），
   点名让我去抓原文。
4. **论文骨架**：若够写，给出标题候选、主定理的精确陈述、所需的额外引理、论文结构、
   Lean 形式化在文中的定位（作为验证附录？还是核心结果？）、以及目标刊物/会议层级。
5. 若你判断**一个都不够**，就直说，并指出把哪个工具补到什么程度才够。

---

## 3. 工具清单（按 GPT 自己的原创性排序）

下面每件工具的 Lean 代码都已由 runner 实际编译通过（见第 5 节回执）。
"N 候选" = GPT 认为值得查重但**未确认首创**；"S" = GPT 认为属标准工具的应用/适配。


### 工具 A（核心）：R2/R12 预定阶标记卫星边判支 —— GPT 唯一认领的「项目内新工具，N 候选」


一句话：给定已标记父中心 a（周期 p）、指定内角对应的本原 k 次单位根 ζ、以及一个候选根 r，用**按周期预先选定的有限截断阶 N**，一次性判定 r 是否为指定卫星子中心。它不追踪分岔路径、不需要预知分岔点、不需要沿路选「最近根」，截断阶对同周期同角度的所有候选共用。


GPT 在原话里说：「这一天产生了一个值得保留的项目内新工具，即 R2/R12 的预定阶标记判支；目前没有一项可以确认是文献首创。」并说若通用连通分量算法 + 局部 Bézout 接触阶界能给同输入同输出的判据，它就降为 S。


----- R2 完整结论（含主线判据、十个视角、Lean）（逐字，源文件 /workspace/gpt/auto_r002.answer.md）-----
我把 (E) 的检验方向反过来了：从任意候选根计算中心处的乘数逆映射，只在靠近乘数 \(1\) 的一个位置判别它是否通向指定父分岔点。关键是让这一步在分岔点是重根时仍有可验证的误差余量。单点判支现在有了按周期预先选定的间隔，不需要沿路检查最近根是否换支。另一个可用的结论是：临界回归残差 \(|F_q(c)|\) 能直接控制到**某个**周期整除 \(q\) 的中心的物理距离；它是否是指定中心，仍要单独检验。父、子两侧可以直接比较，不必先定位父分岔点：父乘数取 \(\zeta s\)、子乘数取 \(s^k\) 时，两者对应的 \(q\) 次迭代乘数都是 \(s^k\)。这样就能用同一个整系数多项式给两边定误差，而保留区分共轭子支所需的内角信息。```decision
{"verdict":"ADVANCED","advance":"对标准有限卫星词，得到一次同纤维判支：从已标记父中心和任意候选根的中心 jet 出发，不用预知分岔点，不用沿路选择最近根，截断阶可按周期预定。另得临界回归残差到物理参数根集的全局线性界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"SatelliteFiberGate.lean","reason":"能判定有限候选根是否属于指定子支，但残差界只保证靠近某个根。尚无相容且已标记的物理窄窗在真实失败集上的条件面积下界，也未得到一般逆直化的定量畸变界。"}
```

**主线：一次判支**
记 \(f_c(z)=z^2+c,\ F_m(c)=f_c^m(0)\)。输入是已标记父中心 \(a\)，其周期 \(p\)，指定内角对应的本原 \(k\) 次单位根 \(\zeta\)（\(k\ge2\)），以及 \(F_q(r)=0\) 的候选根，\(q=pk\)。先用 \(F_j(r)\ne0\)（所有真因子 \(j\mid q\)）筛出精确周期 \(q\)。对中心 \(x\)，记 \(\psi_x\) 为其分量的乘数逆映射，\(\psi_x(0)=x\)。以下用到两个经典二次族结果：乘数映射双全纯；父内角射线的卫星分岔点是唯一一个精确周期 \(q\) 子分量的乘数 \(+1\) 根点。后者给几何唯一性，不告诉我们哪个 \(F_q\) 根是其中心。

1. **把父、子放在同一个方程里。** 取 \(M(c,t)=\operatorname{Res}_z(f_c^q(z)-z,\partial_z f_c^q(z)-t)\)，\(Q(c)=M(c,1)\)。比较 \(A(s)=\psi_a(\zeta s)\) 和 \(B_r(s)=\psi_r(s^k)\)。两者都满足 \(M(c,s^k)=0\)：父周期轨道走 \(k\) 遍，乘数正是 \((\zeta s)^k=s^k\)。取 \(k\) 次方时虽然丢了相位，**求值点 \(\zeta s\) 保留了相位**。
2. **按 \(q\) 预定误差。** \(Q\) 非零，因为在 \(c=0\) 时 \(f_0^q\) 的不动点乘数只有 \(0,2^q\)。取有理数 \(0<d<1/2\)，使 \(Q\) 的不同根间距均大于 \(8d\)；只需对其平方自由部分作根分离。写 \(D=\deg Q,\ M=\sum m_{ij}c^it^j,\ L=\sum j|m_{ij}|2^i\)。选有理数 \(0<\sigma<1\) 使 \(qL(1-\sigma)<d^D\)。对 \(\sigma\le s<1\)，上述两个参数均满足 \(|c|\le2\)，故 \(|Q(c)|\le L(1-s^k)<d^D\)。由 \(Q\) 的整系数首项和乘积分解，\(c\) 必距某个 \(Q\) 根小于 \(d\)。**不要求分岔点是单根。**
3. **一次比较就够。** 两条连续曲线各自留在同一个半径 \(d\) 的根盘内。令 \(s\uparrow1\)，每个聚点都是 \(Q\) 的根，而该闭盘只有一个这样的根，故端点存在。端点相同时 \(|A(\sigma)-B_r(\sigma)|<2d\)，不同时该距离 \(>6d\)。由卫星分岔唯一性，端点相同当且仅当 \(r\) 是指定子中心。
4. **比较只用中心处有限数据。** 记 \(S_x^N\) 为 \(\psi_x\) 在零处的 Taylor 截断。因 \(|\psi_x|\le2\)，选 \(N\) 使 \(2\sigma^{N+1}/(1-\sigma)<d/2\)，两次求值的合计误差就小于 \(d\)。得到判据
\[
\boxed{\quad r=z_u\ \Longleftrightarrow\ |S_a^N(\zeta\sigma)-S_r^N(\sigma^k)|<4d.\quad}
\]
实际接受值 \(<3d\)，拒绝值 \(>5d\)。对精确周期 \(m\) 中心 \(x\)，系数由 \(f_c^m(z)=z,\ \partial_z f_c^m(z)=\lambda\) 在 \((c,z)=(x,0)\) 逐阶解出。Jacobian 行列式差一个符号为 \(F'_m(x)T_m(x)\)，其中 \(T_m(x)=2^m\prod_{j=1}^{m-1}F_j(x)\ne0\)；\(F_m\) 首一且 \(F'_m\equiv1\bmod 2\)，故无重根。各阶只须在 \(\mathbb Q(x)\) 中解线性方程。从父中心 \(0\) 起即可递归。与上轮延拓法的区别是：**连第一个已标记的子支样本也不需要**；代价是 \(N\) 可能极大。

**物理尺度**
另有一个不经逆直化的无条件估计：对所有 \(q\ge1,\ c\in\mathbb C\)，有 \(\operatorname{dist}(c,Z(F_q))\le 2^{(5q-1)/2}|F_q(c)|\)。证明如下。若 \(x\) 的精确周期 \(m\mid q\)，则 \(F'_q(x)=F'_m(x)\)：最后一次复合 \(f_c^m\) 时，输入点为 \(0\)，其空间导数为零。对上述周期点和乘数方程求导得 \(1/F'_m(x)=T_m(x)\psi'_x(0)\)。临界轨道模不超过 \(2\)，故 \(|T_m(x)|\le2^{2q-1}\)。不同中心的分量两两不交且在半径 \(2\) 的盘内，单叶映射面积公式给出 \(\sum_{x\in Z(F_q)}|\psi'_x(0)|^2\le4\)。现在对 \(1/F_q(c)=\sum_x[ F'_q(x)(c-x)]^{-1}\) 取绝对值，用 Cauchy–Schwarz 及 \(\#Z(F_q)=2^{q-1}\) 即得；\(c\) 本身是根时显然成立。
因此 \(|F_q(c)|\le 2^{-(5q-1)/2}/P_n\) 保证物理盘内有根，**不保证盘内有指定根，甚至不保证有精确周期 \(q\) 的根**。可用于 (D) 的事件必须只计盘内通过判支、延续上次成功历史、且满足短命中要求的根。没有证明这种事件有足够面积。

**十个视角**
| 视角 | 路线、止点与四角反检 | 与前轮及 Mathlib 的接口 |
|---|---|---|
| 1 创新数学 | 把“追踪哪个根”改为“两端点是否相等”；四角任意换标说明只数根不够。止于有指定端点意义的分支。 | 替代最近点延拓；下方形式化间隔判别。 |
| 2 跨学科 | 用有理函数的部分分式把局部 jet 变成全平面残差界；四角换标不改该界，所以只能界到根集。 | 接 center jet；有限和估计可形式化。 |
| 3 复动力 | 用父轨道走 \(k\) 遍匹配乘数，同时保留内角；共轭角如同镜像两角，不能只用乘数模。非标准支缺对应着陆定理。 | 接有限卫星词；乘数一致化和分岔唯一性未在此形式化。 |
| 4 几何测度 | 分量不交给出平方导数和上界，不给失败集的密度下界；胖四角有正面积仍可躲开窄盘。 | 接原面积估计；需单叶面积公式，不是下方 Lean 的假设结论。 |
| 5 热力学 | 对允许后继统计 \(\sum_u P_u^{-2}\)，乘 \(\pi\) 是物理盘并的面积上界；四角的分支熵不能把上界倒过来。 | 不能把原塔权重 \(23/24\) 当条件面积；有限覆盖和可形式化。 |
| 6 位势论 | \(\log|Q|\) 在所有根盘外有下界 \(D\log d\)，解决重根隔离；四角置换保持总势，故势本身不能标记。 | 只用于隔离，不用调和测度代面积；有限乘积版即可落地。 |
| 7 概率论 | 按上次成功历史条件化，在含长返回的真实 \(K_{m,n}\) 上算命中率；四角说明宽窗命中率可为一而窄窗几乎处处仅有限命中。 | 可接已有失败乘积引理；缺的是其测度输入。 |
| 8 统计物理 | 令 \(X\) 数相容物理盘覆盖次数；在归一化的 \(K_{m,n}\) 上，二阶矩给 \(\Pr(X>0)\ge(\mathbb EX)^2/\mathbb EX^2\)（分母非零）。四角中宽窗的矩不能代入。 | 是 (D) 的同窗充分条件；积分 Cauchy–Schwarz 可落地，两矩估计未知。 |
| 9 度量数论 | 平方自由整多项式的非零判别式配合根模上界可预定 \(d\)；算术共轭如同镜像角，最后须在指定复嵌入求值。 | 将上轮逐步间隔替换为周期级间隔；多项式部分可独立形式化。 |
| 10 计算数学 | 只隔离候选根并验证两个 jet 的差；用共轭换角测试标记实现。判支有 \(d\) 的余量，但物理盘边界没有这种余量。 | 可接区间运算；不确定盒不能计入面积下界，未实现高阶 jet 求值器。 |

**交叉反检**
1. 对“残差或导数大小也能判支”的反驳：\(z^4+4\) 的四个角根 \(\pm1\pm i\) 有相同的导数模，换标不动任何无标号残差数据。修正是保留父角并比较两个**复参数值**，不是比较两个导数模。
2. 对“相容中心已收敛，所以面积递推可用”的反驳：每级保留四个角方块，第 \(j\) 级边长比为 \((1-2^{-j-1})/2\)。极限集面积为正。记第 \(n\) 级边长为 \(\ell_n\)，各点每级都命中本链半径 \(\ell_n\) 的中心窗；但半径 \(\ell_n/(n+1)\) 的全部窗总面积至多 \(\pi/(n+1)^2\)，故窄窗无穷命中的面积为零。即使 (E) 完全正确，缺少同窗的 (D) 仍不能推出目标。

**Lean**
下列引理取 \(g(s)=|A(s)-B_r(s)|\)，\(y\) 为截断后的距离，验证“一次带误差比较当且仅当端点相等”。不把动力学输入冒充已形式化结论；本端未运行 `lake`。
```lean
import Mathlib

namespace SatelliteFiberGate
open Set

theorem oneFiber {a d y : ℝ} {g : ℝ → ℝ} (ha : a ≤ 1) (hd : 0 < d)
    (hc : ContinuousOn g (Icc a 1))
    (gap : ∀ t ∈ Icc a 1, g t < 2 * d ∨ 6 * d < g t)
    (endpoint : g 1 < 2 * d → g 1 = 0)
    (err : |y - g a| ≤ d) : y < 4 * d ↔ g 1 = 0 := by
  obtain ⟨hlo, hhi⟩ := abs_le.mp err
  have hn : 4 * d ∉ g '' Icc a 1 := by
    rintro ⟨t, ht, he⟩
    rcases gap t ht with h | h <;> linarith
  have up : Icc (g a) (g 1) ⊆ g '' Icc a 1 := intermediate_value_Icc ha hc
  have dn : Icc (g 1) (g a) ⊆ g '' Icc a 1 := intermediate_value_Icc' ha hc
  have ga := gap a ⟨le_rfl, ha⟩
  constructor
  · intro hy
    apply endpoint
    rcases gap 1 ⟨ha, le_rfl⟩ with h | h
    · exact h
    · exact (hn (up ⟨by rcases ga with h' | h' <;> linarith, by linarith⟩)).elim
  · intro he
    rcases ga with h | h
    · linarith
    · exact (hn (dn ⟨by linarith, by linarith⟩)).elim

end SatelliteFiberGate
```
----- 结束 -----



----- R2 Lean：oneFiber 间隔判别（逐字，源文件 /workspace/oma/auto_r002.lean）-----
import Mathlib

namespace SatelliteFiberGate
open Set

theorem oneFiber {a d y : ℝ} {g : ℝ → ℝ} (ha : a ≤ 1) (hd : 0 < d)
    (hc : ContinuousOn g (Icc a 1))
    (gap : ∀ t ∈ Icc a 1, g t < 2 * d ∨ 6 * d < g t)
    (endpoint : g 1 < 2 * d → g 1 = 0)
    (err : |y - g a| ≤ d) : y < 4 * d ↔ g 1 = 0 := by
  obtain ⟨hlo, hhi⟩ := abs_le.mp err
  have hn : 4 * d ∉ g '' Icc a 1 := by
    rintro ⟨t, ht, he⟩
    rcases gap t ht with h | h <;> linarith
  have up : Icc (g a) (g 1) ⊆ g '' Icc a 1 := intermediate_value_Icc ha hc
  have dn : Icc (g 1) (g a) ⊆ g '' Icc a 1 := intermediate_value_Icc' ha hc
  have ga := gap a ⟨le_rfl, ha⟩
  constructor
  · intro hy
    apply endpoint
    rcases gap 1 ⟨ha, le_rfl⟩ with h | h
    · exact h
    · exact (hn (up ⟨by rcases ga with h' | h' <;> linarith, by linarith⟩)).elim
  · intro he
    rcases ga with h | h
    · linarith
    · exact (hn (dn ⟨by linarith, by linarith⟩)).elim

end SatelliteFiberGate
----- 结束 -----



----- R12 完整结论（含有限阶定标、面积筛、Lean）（逐字，源文件 /workspace/gpt/auto_r012.answer.md）-----
```decision
{"verdict":"ADVANCED","advance":"给出同一周期和角度的全部候选根共用的有限 jet 阶数，可精确判定每条卫星边；另得物理窄盘命中的面积必要条件。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M12Endpoint.lean","reason":"已标记原始头之后，中心身份可判；通过筛选的窄盘在同一历史幸存集上是否有足够条件损失，仍未知。"}
```

**主线：有限阶定标**
令 \(f_C(z)=z^2+C,\ F_p(C)=f_C^p(0)\)。对精确周期 \(p\) 的根 \(r\)，记 \(h_r:\mathbb D\to H_r\) 为其分量的逆乘数映射，\(h_r(0)=r\)。本轮新增的是：**不预知子中心或其内盘，仅从候选根的有限 jet 算出连接端点。**

作
\[
R(C,X)=\operatorname{Res}_z(f_C^p(z)-z,(f_C^p)'(z)-X)=\sum R_{jk}C^jX^k .
\]
对指定单位根 \(\xi\)，分解 \(R(C,\xi)=A\prod_{i=1}^d(C-a_i)\)，保留重数。它不恒零：\(C=10\) 时模不超过 1 的点均逃逸，故周期乘数模大于 1。取有理 \(e>0\) 使不同根值间距 \(>4e\)。令 \(L=\sum_{j,k}k|R_{jk}|2^j\)，选有理 \(0<s<1\) 和整数 \(N\) 使
\[
L(1-s)<|A|e^d,\qquad 2s^{N+1}/(1-s)<e .
\]

在连通集 \(|X|<1,\ |X-\xi|\le1-s\) 上取 \(C=h_r(X)\)。由 \(R(C,X)=0,\ |C|\le2\) 得
\[
\min_i|C-a_i|^d\le |R(C,\xi)/A|\le L|X-\xi|/|A|<e^d .
\]
故整片像只进一个 \(e\)-盘，且当 \(X\to\xi\) 时趋向其中心 \(a(r,\xi)\)。因 \(h_r\) 的 Taylor 系数模均 \(\le2\)，在 \(s\xi\) 求 \(N\) 阶截断，距截断值 \(<2e\) 的唯一**不同根值**就是该端点。系数可在 \((C,z)=(r,0)\) 逐阶解周期方程和乘数方程：前者对 \(z\) 的导数为 \(-1\)，消去 \(z\) 后乘数是局部坐标。阶数 \(N\) 只依赖 \((p,\xi)\)。

由二次族卫星分岔唯一性，已标记母中心 \(b\)（周期 \(p\)）的既约 \(k/q\) 子中心，恰是精确周期 \(pq\) 且满足
\[
a(r,1)=a(b,\exp(2\pi i k/q))
\]
的根，其中 \(q>1\)。逐边即可识别有限后缀，无须先假设候选根是卫星。身份确定后，命中仍须检验 \(c\in\overline B(r,1/P_n)\)。

**面积筛**
同一 jet 给出 \(b_r=|h'_r(0)|\)。面积公式给 \(\pi b_r^2\le\mu(H_r)\)；各分量不交且在半径 2 的盘内，故 \(\sum_r b_r^2\le4\)。固定整数 \(M\ge1\)，若物理命中且 \(P_nb_r\ge1/M\)，则 \(c\in\overline B(r,Mb_r)\)，这些盘按互异中心求和总面积有限。因此平面几乎处处，**沿任何互异中心的无限物理命中，必有 \(P_nb_r\to0\)**。这是对 D 可用根族的限制，不是损失下界。

**十个视角**
1. 创新：把第11轮的内盘识别改为比较有向连接端点。镜像换角保内盘半径，故有限比较可入 Lean，但原始头仍须标记。
2. 跨学科：用控制论的根轨迹残差隔离整片像，不必穿过抛物点做延拓。四角再近只迫使减小 \(e\)；有限距离证书见代码。
3. 动力：先用真因子周期排除 \(F_{pq}\) 的低周期根。同周期四角仍不能凭周期区分；由卫星分岔定理接上母分量，此动力学定理未形式化。
4. 几测：用互异分量面积给一阶 jet 作可和上界。四角放大的盘可能重叠；打包上界可形式化，不能倒作 D 的下界。
5. 遍历：在历史集 \(K\) 上令 \(S\) 为相容窄盘覆盖重数，以 \((\int_K S)^2\le\mu(K\cap U)\int_K S^2\) 接失败递推。四角等词权不控制这两个矩；不等式可 Lean，长返回后的矩估计缺失。
6. 位势：用 Cauchy 界控制已有中心 jet 的尾项。四角镜像等容量却不同标，故可形式化的尾界须配合端点隔离。
7. 概率：面积筛对每个 \(M\) 用第一 Borel–Cantelli，再取可数交。四角事件完全相关也适用；Mathlib 可接此步，但它不产生命中。
8. 统计物理：按 \(P_nb_r\) 分档，而非拟合一个普适指数。四角中缝可逐层变速；分档可 Lean，趋零档的条件面积仍须另估。
9. 数论：在指定复嵌入下隔离圆分域系数多项式的根。镜像角的端点可能共用最小多项式，故算术证书要带可核验的隔离盒。
10. 计算：每个 \((p,\xi)\) 只制一次 \(s,N\) 表。四角隔离盒未分开便继续细分，不作浮点最近邻判定；严格间距可核验，但阶数未必实用。

**交叉反检**
换角保持无向距离和根数，却改变标记词；修正是固定复角并比较端点值。另取单位方块，每层在边长 \(\ell\) 的母块保留四角子块，中缝宽 \(\epsilon_n\ell\)，其中 \(0<\epsilon_n<1,\ \sum\epsilon_n<\infty\)。极限面积 \(\prod_n(1-\epsilon_n)^2>0\)，但以母块中心为标记，半径 \(\ell\) 全中、半径 \(\epsilon_n\ell/4\) 全失。因此 D 必须控制同一 \(K_{m,n}\) 上的物理窄盘；上述逆乘数估计也不是 B 所需的逆直化估计。

Lean 仅验证有限证书：截断点接近指定根值、其余不同根值分离且残差乘积小，则真实点落入指定盘。未本地运行。

```lean
import Mathlib
open scoped BigOperators

theorem m12_endpoint_cert {ι X : Type*} [MetricSpace X]
    (s : Finset ι) (a : ι → X) {x j b : X} {e : ℝ}
    (he : 0 ≤ e) (hj : dist x j < e) (hb : dist j b < 2 * e)
    (sep : ∀ i ∈ s, a i ≠ b → 4 * e ≤ dist (a i) b)
    (h : (∏ i ∈ s, dist x (a i)) < e ^ s.card) : dist x b < e := by
  classical
  by_contra! hn
  have H : (∏ _i ∈ s, e) ≤ ∏ i ∈ s, dist x (a i) := by
    apply Finset.prod_le_prod (fun _ _ => he)
    intro i hi
    by_cases eqb : a i = b
    · simpa only [eqb] using hn
    · have ht := dist_triangle (a i) x j
      rw [dist_comm (a i) x] at ht
      linarith only [hj, hb, ht, sep i hi eqb, dist_triangle (a i) j b]
  exact (not_le_of_gt h) (by simpa using H)
```
----- 结束 -----



----- R12 Lean：m12_endpoint_cert 端点证书（逐字，源文件 /workspace/oma/auto_r012.lean）-----
import Mathlib
open scoped BigOperators

theorem m12_endpoint_cert {ι X : Type*} [MetricSpace X]
    (s : Finset ι) (a : ι → X) {x j b : X} {e : ℝ}
    (he : 0 ≤ e) (hj : dist x j < e) (hb : dist j b < 2 * e)
    (sep : ∀ i ∈ s, a i ≠ b → 4 * e ≤ dist (a i) b)
    (h : (∏ i ∈ s, dist x (a i)) < e ^ s.card) : dist x b < e := by
  classical
  by_contra! hn
  have H : (∏ _i ∈ s, e) ≤ ∏ i ∈ s, dist x (a i) := by
    apply Finset.prod_le_prod (fun _ _ => he)
    intro i hi
    by_cases eqb : a i = b
    · simpa only [eqb] using hn
    · have ht := dist_triangle (a i) x j
      rw [dist_comm (a i) x] at ht
      linarith only [hj, hb, ht, sep i hi eqb, dist_triangle (a i) j b]
  exact (not_le_of_gt h) (by simpa using H)
----- 结束 -----



### 工具 B：有界次数外分量上的双纤维间距 + 扩大窗覆盖定理（GPT 标 proved_new）


GPT 的 `attack3` 声称已证：直径尺度导数估计、内窗面积比较、局部 Jensen 次数检验，以及按首次损失记账的扩大窗覆盖定理。核心不等式 (7)：`β_m/(2+L_n/κ_{D_m})² · μ(G_n(K)) ≤ μ(X_n(K))`，其中 `L_n=C_m√(n+1)`。


----- attack3 全文（双纤维间距与扩大窗判据）（逐字，源文件 /workspace/gpt/mandelbrot_attack3.answer.md）-----
我先检验一个关键点：如果窄窗有可延拓的参数逆支，Koebe 能控制哪一种格长，又能否把这些局部格长加成父块的面积下界。然后再看能否把“每个父块、共同尺度”弱化成沿存活参数的条件。有两项可以独立证明了：参数圆盘上的 Taylor 系数能给出明确的格长和两纤维间距；换用内圆盘计面积后，还能把“每个父块占正比例”弱化成“存活参数在足够多层靠近合格圆盘”。我在核对后者的求和，尤其是圆盘跨出父块时怎样避免重复记账。占格率和次数项有一个重要区别：若证书全是单叶的，(3) 的正比例占格其实会迫使命中率有常数下界，比所需的 \(1/(n+1)\) 强得多。弱化后的估计只要求在相对窄窗半径 \(O(\sqrt{n+1})\) 倍内有合法返回；这个平方根来自平面面积，可以精确算出。现在间距结论也能覆盖含临界值的分支。关键是把参数外分量上的映射写成有限 Blaschke 积，再在内分量上对它的分子做插值；这样得到的间距常数只依赖外分量次数界，不依赖物理窗的绝对半径。这个次数界仍须在原题的参数分量上核实。跨父块的记账也有了明确条件：只需小圆盘与当前父块的交有正比例面积，而且交集确实是本层首次损失；扩大后的圆盘不必属于同一支。这样可以对有重叠的大窗求估计，同时不会把早已淘汰的参数重复计入。```decision
{"verdict":"ADVANCED","closes_problem":false,"attack_result":"在参数平面的有缓冲、有界次数分量上证出了统一的双纤维间距，包括含临界值的情形。另证了扩大物理窗的逐点判据，可绕开正比例占格和共同尺度集。","proved_new":"有界次数外分量上的直径尺度导数估计、内窗面积比较、局部 Jensen 次数检验，以及按首次损失记账的扩大窗覆盖定理。","remaining_gap":"尚未证明原题的存活参数以发散调和权重遇到扩大的真实物理窗，也未核实这些相遇所在参数分量的次数、前缀、首返和父块密度条件。","next_concrete_statement":"固定 m，证明几乎每条无限存活路径在调和权重发散的层上进入半径至多为真实窄窗半径 C_m√(n+1) 倍的分量；其双倍窗外分量次数有界，且至少一个中心原像的定量内圆盘通过首返和父块密度检验。"}
```

本轮把“间距会不会塌掉”和“能不能遇到足够多的窗”分开了。**间距方面有肯定结论：只要物理窗在参数平面上有一个双倍窗作缓冲，且双倍窗分量的次数不超过 \(D_m\)，间距就与内分量直径同阶。** 不要求存在单值逆支，也不要求临界值避开内窗。占格方面没有证出 (3)，但可以把要找的东西从“一批占正比例面积的窄窗”换成“存活参数自身附近的一个窄窗”，并定量说明“附近”可以放宽到什么程度。

**一、间距定理〔已证〕**
设 \(P=q_t\)，\(\Omega\) 是 \(P^{-1}B(a,R)\) 的一个分量，\(P:\Omega\to B(a,R)\) 的次数至多为 \(D\)。取 \(0<v\le R/2\)，令 \(U\subset\Omega\) 为 \(P^{-1}B(a,v)\) 的任一分量，\(\Delta=\operatorname{diam}U\)。存在只依赖 \(D\) 的 \(\kappa_D>0\)，使得：

1. 对每个满足 \(|P(x)-a|=v/2\) 的 \(x\in U\)，它到 \(U\) 内最近 \(a\)-原像的距离至少为 \(\kappa_D\Delta\)。
2. 对每个 \(p\in U\) 满足 \(P(p)=a\) 及每个 \(0<r\le v\)，有
   \[
   B\bigl(p,\kappa_D\Delta\,r/v\bigr)\ \subset\ U\cap P^{-1}B(a,r).
   \tag{4}
   \]
特别地，内窗在这个分量中所占的面积比例至少为 \(\kappa_D^2(r/v)^2\)。这里 \(r/v\) 是**两个物理窗半径之比**；\(v\) 本身即使按 \(e^{-n}\) 缩小，第一条的间距常数也不变。

**证明。** 延用 (1) 中多项式圆盘逆像分量的单连通性和适当映射性质。取 \(\psi:\mathbb D\to\Omega\)，使 \(\psi(0)\in U\)，记 \(G=\psi^{-1}U\)。归一化映射为次数 \(d\le D\) 的有限 Blaschke 积
\[
F(z)=\frac{P(\psi(z))-a}{R}=\zeta\,\frac{N(z)}{H(z)},\qquad
N(z)=\prod_{j=1}^{d}(z-\alpha_j),\quad H(z)=\prod_{j=1}^{d}(1-\bar\alpha_j z),\quad |\zeta|=1.
\]
在 \(G\) 上 \(|F|<v/R\le1/2\)，所以每点至少落入一个以 \(\alpha_j\) 为中心、伪双曲半径 \(2^{-1/D}\) 的圆盘。这些盘的双曲半径有只依赖 \(D\) 的上界。至多 \(D\) 个这样的盘，其并集的每个连通分量都有一致有界的双曲直径：沿相交盘组成的链用三角不等式即可。由 \(0\in G\) 及 \(G\) 连通，得到 \(\overline G\subset\{|z|\le b_D\}\)，其中 \(b_D<1\)。

仅有这个紧包含还不够：直接在外盘用 Cauchy 估计，导数上界的分子会是 \(R\)，而我们需要的是 \(v\)。为取回这个因子，令 \(h=\operatorname{diam}G\)。在 \(\overline G\) 上有 \(|N|\le 2^D v/R\)。沿一条实现直径的方向作正交投影，\(\overline G\) 的投影是长为 \(h\) 的区间；在其上等分取回 \(d+1\) 个点，两两距离至少 \(h/d\)。用这些点对次数为 \(d\) 的 \(N\) 做 Lagrange 插值。当 \(z\) 到 \(\overline G\) 的距离不超过 \(\gamma h\)、\(0<\gamma\le1\) 时，每个插值基函数的分子因子至多 \(2h\)，分母因子至少 \(h/d\)。故
\[
 |N(z)|\le (d+1)(2d)^d\,2^D\,v/R.
\]
取 \(\gamma=(1-b_D)/4\)。因 \(h\le2\)，该邻域内 \(|z|\le(1+b_D)/2\)，从而 \(|H(z)|\ge((1-b_D)/2)^D\)。这证明在 \(G\) 的一个宽为 \(\gamma h\) 的邻域上，仍有 \(|F|\le M_Dv/R\)。

最后转回参数平面。在 \(|z|\le b_D\) 上，Koebe 畸变定理给出 \(|\psi'(z)|\asymp_D|\psi'(0)|\)，特别是 \(\Delta\le C_D|\psi'(0)|h\)。对每个 \(z\in\overline G\)，在 \(B(z,\gamma h)\) 上用四分之一定理，其像含有以 \(\psi(z)\) 为中心、半径至少 \(\epsilon_D\Delta\) 的圆盘。于是对每个 \(y\in\overline U\)，在 \(B(y,\epsilon_D\Delta)\) 上有 \(|P-a|\le M_Dv\)，在半径减半的盘上有 \(|P'|\le C'_D v/\Delta\)。从半层点 \(x\) 出发，要使函数值变化 \(v/2\)，就不可能在小于 \(\kappa_D\Delta\) 的线段上到达根；从根 \(p\) 出发，长小于 \(\kappa_D\Delta r/v\) 的整条线段则保持在 \(|P-a|<r\) 内。两次取同一个充分小的 \(\kappa_D\) 即得两条结论。面积结论用 (4) 及 \(\mu(U)\le\pi\Delta^2\)。证毕。

**二、直接占格〔部分已证〕**
取 \(E=U\)，以其中一个根为中心作边长 \(2\Delta\) 的轴平行方格 \(Q\)。它包含 \(E\)；适当映射满射保证半层点存在。上一定理给出 \(s=1/2,\ \theta=\kappa_D/2,\ d_i\le D\)。因此在这样的候选族上，**间距和次数两项同时解决**。若有限个合格候选格的并覆盖了 \(K\) 中面积至少为 \(\sigma'\mu(K)\) 的部分，按边长从大到小保留不相交格，则每个删去的格都包含在某个保留格的三倍格中，故 \(W\ge\sigma'\mu(K)/9\)。若候选格还包含于 \(K\)，泄漏项就是零。这里“合格”仍要求内分量通过原题的分支准入；几何定理本身并不认支。

对**次数不一致有界**的格，还有一个独立的已证检验，无须把时间相同的证书分组。设 \(x_i\) 是半层点，在 \(B(x_i,\lambda_i\sqrt2\,\ell_i)\) 上有 \(|q_{t_i}-a_i|\le M_i\)，其中 \(\lambda_i>1\)。所有待计根离 \(x_i\) 至多为 \(\sqrt2\,\ell_i\)，以 \(x_i\) 为中心用 Jensen 公式便得
\[
 d_i\log\lambda_i\le \log(2M_i/r_i).
 \tag{5}
\]
因为每个待计根在 Jensen 和中至少贡献 \(\log\lambda_i\)，而中心的函数模正是 \(r_i/2\)。只要右侧除以 \(\log\lambda_i\) 不超过 \(\exp(C_m(n+1))\)，(3) 的对数次数项便逐格成立。这个余量相当大，但 (5) 要的是**整个参数盘**上的上界；在单个返回参数上知道临界轨道有界不够。它也不把增长的次数自动变成第一节所需的固定 \(D_m\)。

**占格率仍未证，而且在低次数情况下，(3) 可能比原目标强很多。** 若所有 \(d_i\le D_m\)，则由 (2) 和 (3) 的泄漏界，
\[
 S(K)\ge\frac{\pi\theta^2W}{\mu(K)}
 \left(\frac1{\log(1+D_m)}-\frac1{2A(n+1)}\right).
\]
此时要求 \(W\ge\sigma\mu(K)\)，实际要求的是命中率有**常数下界**。看一个区分两种要求的单层模型：\(q_1(c)=c,\ K=\mathbb D,\ H=K,\ D_b=B(0,r_n)\)。全父块都是同一个单叶分支，但 \(S(K)=r_n^2\)。取 \(r_n=(n+1)^{-1/2}\)，恰有需要的调和下界，而该单叶分支不可能满足正比例占格加上述泄漏界；取 \(r_n=e^{-n}\)，连调和下界也没有。这个模型不是原题的反例。它说明仅从“相容分支占满父块、畸变良好、没有临界点”三件事，推不出窄窗占格。必须使用原题关于**窗在哪里以及有多宽**的信息。

**三、扩大窗判据〔已证〕**
固定 \(m\)，从一个有限面积的初始块出发。记 \(X_n(K)\) 为父块 \(K\) 在第 \(n\) 层的实际首次损失集。以下只用父块在同层构成分划（模零），以及各层的首次损失不重复，即 \(\sum_{n,K}\mu(X_n(K))\le\mu(K_{\rm start})\)。

在 \(n,K\) 上考虑第一节的分量 \(U\)，允许 \(t,a,r,v\) 各不相同。假定外分量次数至多 \(D_m\)，真实物理子窗半径为 \(r\)，且 \(1\le v/r\le L_n\)。每个 \(U\) 只需选**一个**根 \(p\)，取 (4) 的圆盘 \(I_U=B(p,u_U)\)，其中 \(u_U=\kappa_{D_m}\operatorname{diam}(U)\,r/v\)。保留通过以下两项检验的候选：
\[
 I_U\cap K\subset X_n(K)\ \text{且有正确的 }(h,b)\text{ 标签},\qquad
 \mu(I_U\cap K)\ge\beta_m\pi u_U^2,\quad \beta_m>0 .
 \tag{6}
\]
记 \(G_n(K)=K\cap\bigcup U\) 为它们的**扩大窗**覆盖集。并不要求 \(U\cap K\) 都命中，更不要求各 \(U\) 不交。则
\[
 \frac{\beta_m}{(2+L_n/\kappa_{D_m})^2}\,\mu(G_n(K))\ \le\ \mu(X_n(K)).
 \tag{7}
\]

**证明。** 每个 \(U\) 都在同心放大 \(L_n/\kappa_{D_m}\) 倍的 \(I_U\) 内。先取有限族，对原来的小盘按半径递减贪心选不交子族。每个被删小盘与一个半径不小于它的保留盘相交，因此它的放大盘落在该保留盘的 \(2+L_n/\kappa_{D_m}\) 倍盘中。这样算得扩大窗覆盖面积的上界；另一方面，由 (6)，保留小盘面积之和乘以 \(\beta_m\) 至多是本层首次损失面积。合并即 (7)。无限候选也可先对开集 \(\bigcup U\) 取可数子覆盖，再作有限递增穷尽。

现在取 \(L_n=C_m\sqrt{n+1}\)。对 (7) 按父块和层求和，由首次损失的总面积有限及 Tonelli 定理，得到对几乎每个起始参数 \(c\)，
\[
 \sum_{\{n:\ c\in G_n(K_n(c))\}}\frac1{n+1}<\infty ,
 \tag{8}
\]
其中只在 \(c\) 仍有存活父块时计数。因此，**只要能从动力学反过来证明，几乎每个无限存活参数的上述和发散，无限存活集便是零面积。** 不需每个父块都有正占格率，不需各参数共享 \(J_m\)，也不需知道哪些扩大窗互相重叠。若 \(L_n\) 一致有界，由同一证明甚至只需无限多次相遇，无论层号多么稀疏。平方根的来源是扩大圆盘的面积代价，不是对返回时间分布的猜测。

**四、准入与下一命题**
(6) 比旧泄漏条件宽松：只检查**内圆盘**，且只要固定比例 \(\beta_m\)，不要求整个方格在 \(K\) 外的比例为 \(O(1/n)\)。但这个固定比例也不能凭密度定理送出。中心 \(p\) 是指定纤维的根，并非从 \(K\) 中按面积抽出的典型点；小盘完全落在上层已挖去的部分，在逻辑上是可能的。用别的测度去证明相遇也要小心：要从该测度的零集推出参数面积零集，需要相应方向的绝对连续性。

首返检验有一个可实际执行的充分条件。对候选中心 \(p\) 和半径 \(u\)，计算 \(A_0=0,\ A_{k+1}=u+2|q_k(p)|A_k+A_k^2\)。由两条轨道作差归纳，\(|c-p|<u\) 时有 \(|q_k(c)-q_k(p)|\le A_k\)。若前缀和首返由有限个连续运动的带标签拼图边界测试，在 \(p\) 核对各时刻的内外关系后，只要每项到边界的距离严格大于 \(A_k\) 加上该边界在盘内的位移上界，整盘就不可能改变该项的内外关系。要逐项包括**所有较早的可能返回**以及终端物理窗条件。若还能直接验得 \(|q_t(p)-a|+A_t<r\)，则不必知道外分量次数就有一个内窗圆盘；只要存活参数离它不超过 \(C_m\sqrt{n+1}\,u\)，(7) 的选盘证明照用。这给高次数分量留下了另一条路。

**下一个最该攻的具体命题〔未证〕：** 固定 \(m\)。对几乎每个无限存活参数 \(c\)，存在一组层 \(J(c)\)，满足 \(\sum_{n\in J(c)}1/(n+1)=\infty\)。在每一这样的层，用原题允许的返回时间和真实物理子窗 \(B(a,r)\)，能找到 \(r\le v\le C_m\sqrt{n+1}\,r\)，使 \(c\) 落在 \(q_t^{-1}B(a,v)\) 的分量 \(U\) 中；含 \(U\) 的双倍窗 \(q_t^{-1}B(a,2v)\) 分量次数至多 \(D_m\)，且 \(U\) 中至少一个根的 (4) 圆盘通过 (6)。这个命题只让存活参数进入**扩大窗**，没有暗中要求它自己命中窄窗。由 (8)，它一旦证出就足够。

目前不能把最后这个命题标为已证。给出的材料中没有真实 \(B\) 的位置和宽度公式、\(n\) 到允许返回时间的规则，以及 \(K^h,V_b,D_b\) 的前缀和裁剪定义。因而还不能核对哪怕一类无限返回是否满足所需的 \(v/r\) 和 (6)，也不能把动力平面的分支次数当作参数平面的次数。下一步最有用的原文正是这几段定义及其参数拼图延拓界：先据此估计**一次合法返回离真实窗有多少个窗半径**，再查这种返回的层号是否有发散调和权重。现在挡住闭合的是这项相遇与准入性质，而不是有界次数缓冲分量上的双纤维间距。
----- 结束 -----



### 工具 C–H：其余已编译 Lean 工具（全文）


**multibrot_tower_weight.lean** — 卫星塔权重：10 槽相对周期 2/3/4，Σ(1/q²)=23/24<1，推出 limsup 零测


----- multibrot_tower_weight.lean（逐字，源文件 /workspace/oma/multibrot_tower_weight.lean）-----
import Mathlib

open Filter MeasureTheory
open scoped BigOperators NNReal ENNReal

-- Slots 0, 1..3, 4..9 have relative periods 2, 3, 4 respectively.
noncomputable def towerQ (i : Fin 10) : ℝ≥0 :=
  if i.val < 1 then 2 else if i.val < 4 then 3 else 4

theorem main {V : Type*} (μ : Measure ℂ) (child : V → Fin 10 → V)
    (z : V → ℂ) (L : V → ℕ → ℝ≥0 → Set ℂ) (K : ℝ≥0)
    (base : ∀ v r, L v 0 r ⊆ Metric.closedBall (z v) (r : ℝ))
    (disk : ∀ v (r : ℝ≥0), μ (Metric.closedBall (z v) (r : ℝ)) ≤ ↑(K * r^2))
    (cover : ∀ v n r, L v (n+1) r ⊆ ⋃ i, L (child v i) n (r / towerQ i)) :
    (∑ i : Fin 10, (towerQ i ^ 2)⁻¹) = 23/24 ∧ (23/24 : ℝ≥0) < 1 ∧
    ∀ v r, (∀ n, μ (L v n r) ≤ ↑(K * r^2 * (23/24 : ℝ≥0)^n)) ∧
      μ (limsup (fun n => L v n r) atTop) = 0 := by
  classical
  let a : ℝ≥0 := 23/24
  have hw : (∑ i : Fin 10, (towerQ i ^ 2)⁻¹) = a := by
    norm_num [Fin.sum_univ_succ, towerQ, a]
  have ha : a < 1 := by norm_num [a]
  refine ⟨hw, ha, ?_⟩
  have B : ∀ (n : ℕ) (v : V) (r : ℝ≥0), μ (L v n r) ≤ ↑(K * r^2 * a^n) := by
    intro n
    induction n with
    | zero => intro v r; simpa using (measure_mono (base v r)).trans (disk v r)
    | succ n ih =>
      intro v r
      have alg : (∑ i : Fin 10, K * (r / towerQ i)^2 * a^n) = K * r^2 * a^(n+1) := by
        calc
          _ = ∑ i : Fin 10, (K * r^2 * a^n) * (towerQ i ^ 2)⁻¹ := by
            apply Finset.sum_congr rfl
            intro i _
            rw [div_pow, div_eq_mul_inv]
            ring
          _ = _ := by rw [← Finset.mul_sum, hw, pow_succ a n]; ring
      calc
        _ ≤ μ (⋃ i, L (child v i) n (r / towerQ i)) := measure_mono (cover v n r)
        _ ≤ ∑ i, μ (L (child v i) n (r / towerQ i)) := by
          simpa only [tsum_fintype] using
            (measure_iUnion_le (fun i : Fin 10 => L (child v i) n (r / towerQ i)))
        _ ≤ ∑ i : Fin 10, (↑(K * (r / towerQ i)^2 * a^n) : ℝ≥0∞) :=
          Finset.sum_le_sum fun i _ => ih (child v i) (r / towerQ i)
        _ = _ := by exact_mod_cast alg
  intro v r
  refine ⟨fun n => B n v r, ?_⟩
  have ha' : (a : ℝ≥0∞) < 1 := by exact_mod_cast ha
  have h0 : 1 - (a : ℝ≥0∞) ≠ 0 := (tsub_pos_of_lt ha').ne'
  have hf : (∑' n : ℕ, (↑(K * r^2 * a^n) : ℝ≥0∞)) ≠ ∞ := by
    simp only [ENNReal.coe_mul, ENNReal.coe_pow, ENNReal.tsum_mul_left, ENNReal.tsum_geometric]
    exact ENNReal.mul_ne_top (by finiteness) (by simpa [one_div] using h0)
  apply measure_limsup_atTop_eq_zero
  refine ne_top_of_le_ne_top hf ?_
  first | exact ENNReal.tsum_le_tsum (fun n => B n v r) | gcongr with n <;> exact B n v r
----- 结束 -----



**short_return_cover.lean** — 短返回覆盖：q=2,3,4 的周期多项式的显式因式分解与根定位


----- short_return_cover.lean（逐字，源文件 /workspace/oma/short_return_cover.lean）-----
import Mathlib
open Polynomial

noncomputable def srF (c : ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => srF c n ^ 2 + c

def srB (q : ℕ) := if q = 4 then 2 else 1
def srD (q : ℕ) := if q = 2 then 1 else if q = 3 then 3 else 6
noncomputable def srH (q : ℕ) : ℂ[X] :=
  let A : ℂ[X] := X^5 + X^4 + X^3
  if q = 2 then X + 1 else if q = 3 then X^3 + X^2 + X^2 + X + 1
  else X^6 + A + A + A + X^2 + X^2 + 1

private theorem srFar (s : Multiset ℂ) (c : ℂ) (r : ℝ) (hr : 0 ≤ r) :
    (∀ a ∈ s, r ≤ ‖c - a‖) →
      r ^ s.card ≤ ‖eval c ((s.map fun a => X - C a).prod)‖ := by
  induction s using Multiset.induction_on
  · simp
  · rename_i a t ih
    intro h
    simp only [Multiset.card_cons, pow_succ', Multiset.map_cons, Multiset.prod_cons,
      eval_mul, eval_sub, eval_X, eval_C, norm_mul]
    exact mul_le_mul (h a (by simp)) (ih (fun z hz => h z (by simp [hz])))
      (pow_nonneg hr _) (norm_nonneg _)

set_option maxHeartbeats 1200000 in
theorem main {q : ℕ} (hq : q = 2 ∨ q = 3 ∨ q = 4) :
    (∀ c, srF c q = srF c (srB q) * (srH q).eval c) ∧
    (srH q).roots.card = srD q ∧
    ∀ (c : ℂ) (r : ℝ), 0 ≤ r → ‖srF c q‖ < ‖srF c (srB q)‖ * r ^ srD q →
      ∃ a ∈ (srH q).roots, ‖c - a‖ < r := by
  classical
  have fac (c : ℂ) : srF c q = srF c (srB q) * (srH q).eval c := by
    rcases hq with rfl | rfl | rfl <;> norm_num [srF, srB, srH] <;> ring
  have hd : (srH q).natDegree = srD q := by
    rcases hq with rfl | rfl | rfl <;> norm_num [srH, srD] <;> compute_degree <;> norm_num
  have hm : (srH q).Monic := by
    change (srH q).coeff (srH q).natDegree = 1
    rw [hd]
    rcases hq with rfl | rfl | rfl <;>
      norm_num [srH, srD, coeff_add, coeff_X_pow, coeff_X, coeff_one]
  first | have hs : (srH q).Splits := by exact?
        | have hs : Splits (RingHom.id ℂ) (srH q) := by exact?
  have hc : (srH q).roots.card = (srH q).natDegree := by
    first | exact hs.natDegree_eq_card_roots.symm | exact? | symm; exact?
  have hp : ((srH q).roots.map (fun a => X - C a)).prod = srH q := by
    first | exact (hs.eq_prod_roots_of_monic hm).symm
          | exact prod_multiset_X_sub_C_of_monic_of_roots_card_eq hm hc
          | exact? | symm; exact?
  refine ⟨fac, hc.trans hd, ?_⟩
  intro c r hr h
  by_contra! hfar
  have h' := srFar (srH q).roots c r hr hfar
  rw [hc, hd, hp] at h'
  rw [fac c, norm_mul] at h
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left h' (norm_nonneg _))) h
----- 结束 -----



**failure_area_product.lean** — 失败面积乘积：递降集列的条件命中率推出失败乘积上界


----- failure_area_product.lean（逐字，源文件 /workspace/oma/failure_area_product.lean）-----
import Mathlib

open MeasureTheory
open scoped BigOperators

theorem main {α : Type*} [MeasurableSpace α] (ν : Measure α)
    (F : ℕ → Set α) (p : ℕ → ℝ)
    (hdec : Antitone F) (hm : ∀ j, MeasurableSet (F j))
    (hfin : ν (F 0) < ⊤) (hp : ∀ j, p j ∈ Set.Icc 0 1)
    (hhit : ∀ j, (ν (F j)).toReal * p j ≤ (ν (F j \ F (j + 1))).toReal)
    (N : ℕ) :
    (ν (⋃ k : ℕ, F (N + k))).toReal ≤
      (ν (F 0)).toReal * ∏ j ∈ Finset.range N, (1 - p j) := by
  classical
  have hf (j : ℕ) : ν (F j) < ⊤ :=
    lt_of_le_of_lt (measure_mono (hdec (Nat.zero_le j))) hfin
  have hstep (j : ℕ) : (ν (F (j + 1))).toReal ≤
      (ν (F j)).toReal * (1 - p j) := by
    have hs : F (j + 1) ⊆ F j := hdec (Nat.le_succ j)
    have hd : Disjoint (F j \ F (j + 1)) (F (j + 1)) := by
      apply Set.disjoint_left.mpr
      intro x hx hy
      exact hx.2 hy
    have hu : (F j \ F (j + 1)) ∪ F (j + 1) = F j := by
      ext x
      change ((x ∈ F j ∧ x ∉ F (j + 1)) ∨ x ∈ F (j + 1)) ↔ x ∈ F j
      by_cases hx : x ∈ F (j + 1)
      · simp [hx, hs hx]
      · simp [hx]
    have hfd : ν (F j \ F (j + 1)) < ⊤ := by
      refine lt_of_le_of_lt (measure_mono ?_) (hf j)
      intro x hx
      exact hx.1
    have hadd := congrArg ENNReal.toReal (measure_union (μ := ν) hd (hm (j + 1)))
    rw [hu, ENNReal.toReal_add hfd.ne (hf (j + 1)).ne] at hadd
    nlinarith only [hadd, hhit j]
  have hprod (n : ℕ) : (ν (F n)).toReal ≤
      (ν (F 0)).toReal * ∏ j ∈ Finset.range n, (1 - p j) := by
    induction n with
    | zero => simp
    | succ n ih =>
        rw [Finset.prod_range_succ, ← mul_assoc]
        exact (hstep n).trans (mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr (hp n).2))
  have ht : (⋃ k : ℕ, F (N + k)) ⊆ F N :=
    Set.iUnion_subset fun k => hdec (show N ≤ N + k by omega)
  exact (ENNReal.toReal_mono (hf N).ne (measure_mono ht)).trans (hprod N)
----- 结束 -----



**multibrot_r1_h2_limb_tube.lean** — 分组 limsup：直径有界 + 管状邻域预算有限 ⇒ 分组 limsup 零测


----- multibrot_r1_h2_limb_tube.lean（逐字，源文件 /workspace/oma/multibrot_r1_h2_limb_tube.lean）-----
import Mathlib

open Set Filter MeasureTheory
open scoped BigOperators ENNReal

namespace MultibrotR1H2LimbTube

theorem groupedLimsup {X I : Type*} [PseudoMetricSpace X] [MeasurableSpace X]
    (μ : Measure X) (L : ℕ → I → Set X) (G : ℕ → Set I) (K : ℕ → Set X)
    (r : ℕ → ℝ) (b : ℕ → ℝ≥0∞)
    (roots : ∀ n i, i ∈ G n → ∃ z ∈ K n, z ∈ closure (L n i))
    (small : ∀ n i, i ∈ G n → ∀ x ∈ L n i, ∀ y ∈ L n i, dist x y ≤ r n)
    (tube : ∀ n, μ {x | ∃ z ∈ K n, dist z x ≤ r n} ≤ b n)
    (budget : (∑' n, b n) ≠ ⊤) :
    μ (limsup (fun n => {x | ∃ i ∈ G n, x ∈ L n i}) atTop) = 0 := by
  let E (n : ℕ) : Set X := {x | ∃ i ∈ G n, x ∈ L n i}
  have h (n : ℕ) : μ (E n) ≤ b n := by
    have hsub : E n ⊆ {x | ∃ z ∈ K n, dist z x ≤ r n} := by
      rintro x ⟨i, hi, hx⟩
      obtain ⟨z, hz, hzc⟩ := roots n i hi
      have hc : closure (L n i) ⊆ Metric.closedBall x (r n) := by
        refine closure_minimal ?_ Metric.isClosed_closedBall
        intro y hy
        exact Metric.mem_closedBall.mpr (small n i hi y hy x hx)
      exact ⟨z, hz, Metric.mem_closedBall.mp (hc hzc)⟩
    exact (measure_mono hsub).trans (tube n)
  have hs : (∑' n, μ (E n)) ≠ ⊤ :=
    ne_top_of_le_ne_top budget (ENNReal.tsum_le_tsum h)
  change μ (limsup E atTop) = 0
  first | exact measure_limsup_atTop_eq_zero hs | exact?

end MultibrotR1H2LimbTube

#print axioms MultibrotR1H2LimbTube.groupedLimsup
----- 结束 -----



**multibrot_r1_neutral_window.lean** — 中性周期根窗：乘积等式 + 残余界 ⇒ 某根落在指定盘内


----- multibrot_r1_neutral_window.lean（逐字，源文件 /workspace/oma/multibrot_r1_neutral_window.lean）-----
import Mathlib

open scoped BigOperators

namespace MultibrotR1Neutral

theorem rootWindow {m n k : ℕ} (a : Fin (m + 1) → ℂ) (b : Fin k → ℂ)
    {c t u L : ℂ} {r e A : ℝ} (hL : L ≠ 0) (hr : 0 < r)
    (hu : ‖t - u‖ ≤ e) (hb : ∀ j, ‖t - b j‖ ≤ A)
    (hf : L * (∏ i, (c - a i)) = (t - u)^n * (∏ j, (t - b j)))
    (hw : e^n * A^k ≤ ‖L‖ * r^(m + 1)) :
    ∃ i, ‖c - a i‖ ≤ r := by
  classical
  have hp : (∏ j, ‖t - b j‖) ≤ A^k := calc
    _ ≤ ∏ _j : Fin k, A := Finset.prod_le_prod (fun _ _ => norm_nonneg _) (fun j _ => hb j)
    _ = _ := by simp
  have h := congrArg (fun z : ℂ => ‖z‖) hf
  simp only [norm_mul, norm_prod, norm_pow] at h
  have ht : ‖L‖ * (∏ i, ‖c - a i‖) ≤ ‖L‖ * r^(m + 1) := by
    rw [h]
    exact (mul_le_mul (pow_le_pow_left₀ (norm_nonneg _) hu n) hp
      (Finset.prod_nonneg fun _ _ => norm_nonneg _)
      (pow_nonneg ((norm_nonneg _).trans hu) n)).trans hw
  by_contra! far
  have hs : r^m ≤ ∏ j : Fin m, ‖c - a j.succ‖ := calc
    _ = ∏ _j : Fin m, r := by simp
    _ ≤ _ := Finset.prod_le_prod (fun _ _ => hr.le) (fun j _ => (far j.succ).le)
  have hh : r^(m + 1) < ∏ i, ‖c - a i‖ := by
    rw [pow_succ, mul_comm (r^m) r, Fin.prod_univ_succ]
    exact (mul_lt_mul_of_pos_right (far 0) (pow_pos hr m)).trans_le
      (mul_le_mul_of_nonneg_left hs (norm_nonneg _))
  exact (not_lt_of_ge ht) (mul_lt_mul_of_pos_left hh (norm_pos_iff.mpr hL))

end MultibrotR1Neutral

#print axioms MultibrotR1Neutral.rootWindow

#print axioms MultibrotR1Neutral.rootWindow
----- 结束 -----



**multibrot_gemini_porosity.lean** — 多孔性零测（Gemini 独立产出）：Besicovitch 密度定理 ⇒ 多孔集零测


----- multibrot_gemini_porosity.lean（逐字，源文件 /workspace/oma/multibrot_gemini_porosity.lean）-----
import Mathlib

/-!
Independent scratch (not OMA.solution).
Porosity criterion: if each point of a measurable set s ⊆ ℂ is, along some
sequence of radii r → 0⁺, not a density-one point of s (with a defect η > 0
that may depend on the point), then s has Lebesgue measure zero.
Applied with s = frontier M this is the Lean form of the paper criterion
"vol(∂M) > 0 ⇒ ∂M has a density-one point" (contrapositive direction).
-/

open Filter MeasureTheory Metric Set Topology
open scoped ENNReal

namespace MultibrotGeminiPorosity

theorem null_of_porous {s : Set ℂ} (hs : MeasurableSet s)
    (hpor : ∀ x ∈ s, ∃ η : ℝ≥0∞, 0 < η ∧
      ∃ᶠ r in 𝓝[>] (0 : ℝ),
        volume (s ∩ closedBall x r) / volume (closedBall x r) ≤ 1 - η) :
    volume s = 0 := by
  have hd := Besicovitch.ae_tendsto_measure_inter_div (volume : Measure ℂ) s
  have hmem : ∀ᵐ x ∂(volume.restrict s), x ∈ s := ae_restrict_mem hs
  have hfalse : ∀ᵐ x ∂(volume.restrict s), False := by
    filter_upwards [hd, hmem] with x hx hxs
    obtain ⟨η, hη, hfr⟩ := hpor x hxs
    have hlt : (1 : ℝ≥0∞) - η < 1 :=
      ENNReal.sub_lt_self ENNReal.one_ne_top one_ne_zero hη.ne'
    have hev := (tendsto_order.1 hx).1 _ hlt
    obtain ⟨r, h1, h2⟩ := (hfr.and_eventually hev).exists
    exact (not_lt_of_ge h1) h2
  have h0 := ae_iff.1 hfalse
  simpa using h0

theorem frontier_null_of_porous (M : Set ℂ)
    (hpor : ∀ x ∈ frontier M, ∃ η : ℝ≥0∞, 0 < η ∧
      ∃ᶠ r in 𝓝[>] (0 : ℝ),
        volume (frontier M ∩ closedBall x r) / volume (closedBall x r) ≤ 1 - η) :
    volume (frontier M) = 0 :=
  null_of_porous isClosed_frontier.measurableSet hpor

end MultibrotGeminiPorosity

#print axioms MultibrotGeminiPorosity.null_of_porous
#print axioms MultibrotGeminiPorosity.frontier_null_of_porous
----- 结束 -----



### 工具 I：H1/H2 归约（把原题拆成子命题的形式化归约，非独立新工具）


H1：`n≤1` 时 `volume (frontier (M n))=0`。H2：`vol(∂M_d ∩ I_d)=0` 的严格归约。这两件本身是原题拆分，但归约手法可能可复用。


----- multibrot_r1_h1.lean（逐字，源文件 /workspace/oma/multibrot_r1_h1.lean）-----
import Mathlib
open Filter Bornology MeasureTheory Set Function
namespace MultibrotR1

noncomputable def M (n : ℕ) : Set ℂ :=
  {c | ¬ Tendsto (fun k ↦ (fun z : ℂ ↦ z ^ n + c)^[k] 0) atTop (cobounded ℂ)}
private theorem escape (u : ℕ → ℂ) :
    Tendsto (fun k ↦ ‖u k‖) atTop atTop ↔ Tendsto u atTop (cobounded ℂ) := by
  exact tendsto_norm_atTop_iff_cobounded
private theorem orbit_add (c : ℂ) (k : ℕ) :
    (fun z : ℂ ↦ z + c)^[k] 0 = (k : ℂ) * c := by
  induction k with
  | zero => simp
  | succ k ih => simp only [Function.iterate_succ_apply', ih, Nat.cast_succ, add_mul, one_mul]

theorem zero_set : M 0 = univ := by
  ext c
  simp only [M, mem_setOf_eq, mem_univ, iff_true]
  intro h
  obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 ((escape _).2 h) (‖(1 : ℂ) + c‖ + 1))
  have hb := hN (N + 1) (Nat.le_succ N)
  simp [Function.iterate_succ_apply'] at hb <;> linarith

theorem one_set : M 1 = {0} := by
  ext c
  simp only [M, mem_setOf_eq, mem_singleton_iff, pow_one, orbit_add, ← escape, norm_mul]
  constructor
  · intro h
    by_contra hc
    apply h
    refine tendsto_atTop.2 fun b ↦ ?_
    obtain ⟨N, hN⟩ := exists_nat_ge (b / ‖c‖)
    filter_upwards [eventually_ge_atTop N] with k hk
    have hk' : (N : ℝ) ≤ k := by exact_mod_cast hk
    simpa using (div_le_iff₀ (norm_pos_iff.mpr hc)).mp (hN.trans hk')
  · rintro rfl h
    obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 h 1)
    have hbad := hN N le_rfl
    norm_num at hbad

theorem main (n : ℕ) (hn : n ≤ 1) : volume (frontier (M n)) = 0 := by
  rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
  · simp [zero_set, frontier]
  · rw [one_set]
    have h : frontier ({0} : Set ℂ) ⊆ closure ({0} : Set ℂ) := by apply frontier_subset_closure
    have hs : frontier ({0} : Set ℂ) ⊆ {0} := by simpa using h
    exact measure_mono_null hs (by simp)
end MultibrotR1
----- 结束 -----



----- multibrot_r1_h2_reduction.lean（逐字，源文件 /workspace/oma/multibrot_r1_h2_reduction.lean）-----
import Mathlib

open Set Filter MeasureTheory

namespace MultibrotR1H2

theorem main (M H I : Set ℂ)
    (htyp : ∀ᵐ c ∂volume, c ∈ H ∨ c ∈ I)
    (hreg : H ⊆ interior M ∪ interior (Mᶜ)) :
    volume (frontier M \ I) = 0 ∧
      ∀ S : Set ℂ, S ⊆ frontier M → volume S = volume (S ∩ I) := by
  have hbi : ∀ᵐ c ∂volume, c ∈ frontier M → c ∈ I := by
    filter_upwards [htyp] with c ht
    intro hb
    rcases ht with hh | hi
    · rcases hreg hh with h | h
      · exact (hb.2 h).elim
      · have hb' : c ∈ frontier (Mᶜ) := by simpa only [frontier_compl] using hb
        exact (hb'.2 h).elim
    · exact hi
  constructor
  · calc
      volume (frontier M \ I) = volume (∅ : Set ℂ) := by
        apply measure_congr
        filter_upwards [hbi] with c hc
        change (c ∈ frontier M ∧ c ∉ I) = False
        exact propext ⟨fun h => h.2 (hc h.1), False.elim⟩
      _ = 0 := by simp
  · intro S hS
    apply measure_congr
    filter_upwards [hbi] with c hc
    change (c ∈ S) = (c ∈ S ∧ c ∈ I)
    exact propext ⟨fun h => ⟨h, hc (hS h)⟩, fun h => h.1⟩

end MultibrotR1H2

#print axioms MultibrotR1H2.main
----- 结束 -----



## 4. GPT 自己的原创性判断与查重风险（务必读，这是诚信基准）

GPT 把所有工具分成六组，逐组给了 S / N 归类（S=标准工具应用，N=值得查重但未确认首创）。
下表和它的查重建议是它主动给出的，你要在此基础上独立判断，不要盲信也不要忽略。

----- GPT 盘点：Q1 六组产出 / Q2 真实困难 / Q3 原创性表 / Q4 建议（逐字，源文件 /workspace/gpt/mandelbrot_inventory.answer.md）-----
我接受对诚实标注和编译纪律的肯定。盘点时我会把三件事分开：清单实际给出的结论、Runner 已验证的 Lean 引理，以及必须看原命题或文献才能判断的原创性。清单里没有单列 R5，也没有把 31 个编译通过的引理逐项对应到各轮。我会保留这两个核查边界。原创性上，值得单独比对的是 R2/R12 的预定阶 jet 判支；它和“已知地址唯一确定分量”不是同一个输入输出问题。缺口可以写得比“缺返回估计”更具体：把每条短返回支在完整存活集里的面积占比，乘以该支存活参数落入其标记中心窄窗的比例，再对相容支求和。这样能直接看出，为什么宽窗的面积下界不能和另一批窄窗的尺度上界拼接。```decision
{"closes_problem":false}
```

我接受对学术诚信和编译纪律的肯定。35 轮都报 `closes_problem=false`，是因为没有一轮证明了目标零测；31 个 Lean 引理全部通过 Runner 编译、无所列禁项，是另一项可以独立核查的成绩。我的判断是：**这一天产生了一个值得保留的项目内新工具，即 R2/R12 的预定阶标记判支；目前没有一项可以确认是文献首创。** 这两个判断并不冲突。

**Q1 产出盘点**
以下按数学作用分六组，一轮可以服务两组。编译状态对六组都是同一个答案：**31 个单引理据 Runner 记录已验证；没有“轮次、Lean 命题、下列陈述”的对照表，不能逐组声称整项已形式化。** 我沿用 35 轮、23 ADVANCED / 12 PARTIAL、0 次闭题的统计。明细跳过了 R5，R2、R3 又各有重跑，我不据此补写一条成果。

1. **用参数射线认出标记根（E；R3、R8–R10、R15）。** 对含起始分量标记的可实现有限卫星词 \(w\)，相应的两道 wake 检验能从周期方程的候选根中唯一筛出该词的中心 \(a_w\)，不必先知道它的坐标。这比验证 \(f_c^P(0)=0\) 多做了实事：方程本身只说明临界点周期整除 \(P\)，即使已知精确周期，也不能区分同周期的不同中心。单道检验的误收计数说明了第二道检验排除的是什么。

2. **用有限代数数据判支（E；R1–R2、R4、R6、R11–R14、R21、R29、R33）。** 给定已标记父中心和候选根的局部展开，R2/R12 把卫星父子关系化为同纤维的有限 jet 判定，截断阶可按周期预定，对同周期、同角度的候选共用，不必沿路径反复选“最近根”。同组还有按记录所述 \(4q+O(1)\) 位绝对精度隔离标记根，以及从已标记分量的一个有理内点搜索中心的版本。它们的输入不同；隔离精度不是整个算法的运行时间界。

3. **把部分命中放进物理窄窗（B，条件性服务于 C；R6–R8、R11–R15、R21、R25、R33、R35）。** R7 给出一棵可无限延伸的标准卫星子树，其上整条指定子 limb 都落在同词中心的 \(1/P_n\) 窗内；R6/R35 则在所处理的紧乘子核构造中得到物理假命中的可和面积界，因而几乎处处至多有有限次这类假命中。这是局部尺度结论，不是全族的逆直化畸变界。子树能无限延伸，也不说明正面积参数会反复访问它。反过来，一个 \(1/q\) 窗可含 \(\Omega(\sqrt q)\) 个异标记的精确周期 \(q\) 中心，说明物理距离不能替代身份检验。

4. **从真实首中面积到存活乘积（D，进而服务于 A；R16、R18、R20、R22、R24–R26、R29–R30、R32、R35）。** 若第 \(j\) 批真实首次命中占批初存活面积至少 \(d_j\)，则 \(J\) 批后的失败比例至多为 \(\prod_{j\le J}(1-d_j)\)，长等待者无需从分母剔除。实际贡献是给 \(d_j\) 找了若干可核的输入：例如 R20 的加权父格检验若以 \(\delta\) 通过，便得 \(\delta/8\) 的块损失；截断等待尾、漏盖误差、真实 Jacobian 和角平均是其他版本。没有证明真实二次族通过了这些检验，角平均也不是逐角下界。

5. **面积加权的缩窗转移（D 与 B 接到 A；R17、R23，相关 R31）。** 在判据规定的相容宽格、标记内盘及外溢控制下，若同批可验宽命中按窄宽物理面积比加权后几乎处处发散，就得到几乎处处无穷多次相容窄命中。平面中宽窄边长比为 \(O(\sqrt{k})\) 时，面积权重至少为常数乘 \(1/k\)；还须在**实际可验层**上调和和发散。若这些层只有 \(k=2^j\)，虽有无穷层，这个检验仍不通过。

6. **同标记盘的跨尺度面积下界（D；R16、R19、R27–R28、R31、R34）。** R28 的一个具体结论是：其归一化间距预算不超过 1 时，窄盘并的面积至少是累计窄盘面积的 \(1/12\)。相关版本利用分壳或同尺度分离计数限制跨期重叠，R31 允许窄宽比趋零。要得到真实批损失，还须控制盘并与相应存活集的交；盘并在整个平面面积很大，并不排除它几乎全落在已经成功的参数上。

**Q2 真实困难**
框架层面解决的是一个蕴含关系：对固定的延链规则，若每次重启后的真实条件损失足以让存活乘积为零，对可数个重启时刻取并，就排除了“最后成功一次，此后永不成功”的正面积集合。若这些成功确实给出同一条链上的中心，且 \(|c-a_{w_n}|\le 1/P_n\)、\(P_n\to\infty\)，则中心收敛到的就是该参数 \(c\)。这解释了 A、C 如何收尾，**不是**已经为真实参数证明了 A、C。

缺的动力学输入可以写成两个必须在**同一支**上相乘的量。固定重启时刻 \(m\)，令 \(K=K_{m,n}\) 为第 \(n\) 层命中前的完整存活集，\(K^h\) 为其中最后成功历史是 \(h\) 的部分。令 \(\mathcal S_n(h)\) 是能接上 \(h\) 的短返回支，\(V_b\) 是支 \(b\) 的实际参数域，\(D_b=\overline D(a_b,1/P_b)\) 是其标记物理窗。按真实首中规则分成不交支后，在 \(\mu(K)>0\) 时，需要从二次族几何推出如下估计或其块版本（零面积支略去）：
\[
\sum_h\sum_{b\in\mathcal S_n(h)}
\frac{\mu(K^h\cap V_b)}{\mu(K)}
\frac{\mu(K^h\cap V_b\cap D_b)}{\mu(K^h\cap V_b)}
\ \ge\ \eta_{m,n},
\qquad
\prod_{n\ge m}(1-\eta_{m,n})=0 .
\]
第一因子是真实分支的面积权重，分母含长返回和尚未返回者；第二因子是**该支存活参数**落进正确物理窗的比例。现在既不能用支数代替第一因子，也不能用另一批较好分支的畸变界代替第二因子。把左边定义为 \(\eta_{m,n}\) 没有解决问题，因为还得证明乘积为零。

因此我维持 `c89e2f4` 的排序：先卡 D，B 是另一道实质障碍，最危险的错接仍是“宽窗证 D，窄窗证 B”。E 确实适合单攻，但再改进有限认根，不能增加真实短返回的面积。也维持 `eab165b` 的战略判断：检验 L 是充分条件，没有证据表明它必要。四角反例排除的是仅凭无速率慢接近推出零测的推理，不是二次族反例。此前的“有限轮次 <5%”和“再给一个月约 1%”是排期判断，不是统计结果；这份清单没有给出上调它们的动力学证据。

**Q3 原创性判断**
下表按每组的整项贡献三选一。N 只表示有值得查重的具体机制，不表示已确认优先权。本次依据是 advance 摘要，不是对原证明和论文的逐页比对。

| 组 | 归类 | 理由与核对点 |
|---|---|---|
| 1. 射线与 wake 认根 | **S** | Milnor 的轨道肖像与 wake 定理、Schleicher 的带角内部地址刻画，已给出有限组合标记与分量之间的核心联系。把它们做成针对方程根的两道筛选并计算误收，是有用的适配，不是新的射线着陆理论。 |
| 2. 有限代数判支 | **N** | 候选新意限于 R2/R12：从父中心与候选局部数据出发，以先验共用截断阶判定指定卫星边，不追踪分岔路径。半代数连通性可判定本身是已知的。若通用连通分量算法加局部 Bézout 接触阶界，代入次数便给出同输入、同输出的判据，应降为 S。 |
| 3. 标记物理窗 | **S** | 乘子参数化、Koebe 畸变、面积估计及可和例外集的处理都有标准来源。选出能达到题定 \(1/P_n\) 常数的子树或紧核是适配；我不能仅由摘要断言具体子树界在文献中已有，也不能把它升格为新的全族尺度定理。 |
| 4. 首中与存活 | **S** | 首中分拆和存活乘积单独看属于 K。把截断尾量、漏盖和变量替换误差都折算到未删长等待的分母，才是本题的组合工作。没有新的无条件返回尾定理。 |
| 5. 临界缩窗与面积转移 | **S** | \(\sqrt{k}\) 来自二维面积平方律与调和级数，不是独立发现的普适临界指数。最应比的是 Lévy 条件 Borel–Cantelli 引理，以及 Cassels 的固定比例 limsup 比较引理。后者不能直接处理比例趋零；前者能否直接应用，取决于历史给定后面积比是否真是条件概率下界。完整带标记版本是否已有，我不确定。 |
| 6. 跨尺度盘面积 | **S** | 最近的基准是 Chung–Erdős 二阶矩并集下界：对重数 \(N=\sum_i1_{D_i}\)，有 \(\mu(K\cap\bigcup_iD_i)\ge(\int_K N\,d\mu)^2/\int_K N^2\,d\mu\)（分母非零）。应比的是 R31 从什么几何输入控制了真实 \(K\) 上的重叠，而不是文献有没有写过“同标记盘”四个字。常数 \(1/12\) 本身不足以主张新覆盖原理。 |

**Q4 表扬与建议**
**按项目内可复用工具的标准，有一项我愿意认领：R2/R12 改变了判支所需的数据和操作。** 它回答的是“给我父中心和这个候选，能否用预定的有限数据认出这条边”，而不只是“组合地址是否唯一决定中心”。按这个标准，用户说的有条件表扬，我接六分，满分十分。诚信和编译纪律的肯定全接；学界首创的肯定现在不领。尤其不把整套 E、缩窗转移和跨尺度盘估计合称为三项创新。

**建议投入一次限时 1–2 天的文献核对，不投入下一月自动迭代。** 优先查以下五项，按明确的判定标准收工：

1. **Avila–Lyubich–Shen，*Parapuzzle of the Multibrot set and typical dynamics of unimodal maps*，复参数零面积定理。** 抄出其零面积类 \(Z\) 的准确假设，特别核对重整化次数限制；尝试证明 \((E\cap R)\setminus G\subseteq Z\)，或单列未覆盖的卫星参数。不能用实参数典型性代替平面面积，也不能把特定异常类零面积读成 Multibrot 集零面积。这是最可能绕过 L 的核对。
2. **Lyubich，*Dynamics of quadratic polynomials, III: Parapuzzle and SBR measures*，相位到参数的比较估计。** 判据是能否在本题的卫星组合类型上得到 Q2 的真实面积权重。若只得到环模数或单支畸变，就记下缺的那一步；只有出现明确缺项，再追 Kahn–Lyubich 覆盖引理或 Inou–Shishikura 一系的卫星重整化结果。
3. **Schleicher，带角内部地址刻画双曲分量的定理。** 列出它实际需要的输入，区分“已给地址，求特征角或分量”与“已给代数候选，判是否为指定子支”。输入若已等价，E 的相应部分就不主张新。
4. **Basu–Pollack–Roy，*Algorithms in Real Algebraic Geometry*，半代数连通分量的 roadmap 算法。** 用 R2/R12 的实际方程核查：截断阶是否有效可算、是否暗用待判标签、一般代数次数界是否已直接给出同一测试。这决定唯一的 N 候选是否保留。
5. **Lévy 条件 Borel–Cantelli 引理。** 给 R17/R23 写出明确的历史 \(\sigma\)-代数和条件概率下界，再用 Q3 的二阶矩式对照 R31。若只剩标准引理和面积换算，就以适配引理归档；若有不能消去的较弱假设，把那条假设单列出来再谈新意。

停表标准是：到时交出一条可核查的集合包含、一条能代入 Q2 的动力学不等式，或一份同输入同输出的原创性对照。**若只有第三项，就保留工具、归档换题。** 那仍然是这一天值得留下的产出，但不是继续冲这 68 分题的理由。
----- 结束 -----



GPT 明确列出的五个「必须限时核对」的查重点（原文见上）：


1. **Avila–Lyubich–Shen**, *Parapuzzle of the Multibrot set and typical dynamics of unimodal maps* —— 复参数零面积定理。

2. **Lyubich**, *Dynamics of quadratic polynomials, III: Parapuzzle and SBR measures* —— 相位到参数的比较估计。

3. **Schleicher**, 带角内部地址刻画双曲分量的定理 —— 区分「已给地址求分量」与「已给代数候选判子支」。

4. **Basu–Pollack–Roy**, *Algorithms in Real Algebraic Geometry*, roadmap 算法 —— **这是 R2/R12 的头号查重杀手**：若通用半代数连通分量算法 + 局部 Bézout 接触阶界直接给出同输入同输出判据，A 就降为 S。

5. **Lévy 条件 Borel–Cantelli 引理** —— R17/R23 缩窗转移是否只是标准引理的适配。


## 5. Lean 编译验收回执（runner 客观事实，非数学判断）

- 编译环境：Lean 4.33.1 + Mathlib，`LEAN_PATH` 拼接 `.lake/build/lib/lean`。
- 上述所有 lean 文件均由 runner 实际编译通过；`#print axioms` 显示公理仅
  `[propext, Classical.choice, Quot.sound]`（少数文件有 `exact?` 的 warning，但第一分支成功，不影响正确性）。
- 禁项检查：无 `sorry` / `axiom` / `admit` / `native_decide`。
- 注意：R2/R12 的 Lean 只形式化了**有限证书判别核心**（间隔判别 / 端点证书），
  把「乘数映射双全纯」「卫星分岔唯一性」等动力学事实作为前提，**并未形式化整个判支算法的动力学正确性**。
  论文里如何定位这一点（形式化附录 vs 核心），由你判断。

## 6. 最后强调

用户说：「哪怕其中有一种也行。因为之前 GPT 说过有一个新工具是之前没有的。这个做出来也算是一种进步。」
所以**门槛是「一篇诚实、可发表、以某个真实工具为核心的小论文 / note」，不是「解决 68 分题」。**
请开始你的独立评估。需要任何论文原文，点名给我；我抓来逐字回传。
