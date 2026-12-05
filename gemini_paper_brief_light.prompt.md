# 任务：从下列经 Lean 验证的工具中挑 1 个，判断能否写成论文（简短回答）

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


---- R2 主线（逐字，截到「十个视角」前）----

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

---- R2 Lean（逐字）----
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


---- R12 主线（逐字，截到「十个视角」前）----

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

---- R12 Lean（逐字）----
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
