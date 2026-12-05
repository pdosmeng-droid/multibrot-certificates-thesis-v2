我会从原定义证明 `n ≤ 1`，并把 Lean 结论写成能与上游定义直接匹配的形式。对 `n ≥ 2`，我会区分哪些集合确实可由 ALS 的几乎处处结论排除，哪些仍需新的面积估计。`n = 1` 的关键等式是第 `k` 次迭代恰好等于 `k * c`，所以可以直接用范数处理 `cobounded`。对高次数，我还得到一个不依赖文献的判据：临界轨道在指定时刻返回得足够近，就能构造一个对邻近参数仍有效的陷获圆盘。这个判据排除一部分返回行为，本身不是面积估计。陷获判据可以给出参数圆盘的显式半径，而不只是说邻域存在。对 ALS，按笔记中的复参数二分，主目标可以直接缩到“边界中的无限重整化参数”；只有要单独提交“非回归部分零面积”时，才需要再核对无限重整化与欧氏回归的关系。```decision
{"verdict":"PARTIAL","closes_problem":false,"framework_decision":"switch","best_next_step":"先验收 R1.H1；高次数部分直接考察边界中的无限重整化参数","need_from_runner":"编译下列文件并回传首错或公理清单；另取 ALS 复参数主定理原文","lean_artifacts":"MultibrotR1.zero_set、MultibrotR1.one_set、MultibrotR1.main；仅 import Mathlib，待编译"}
```
```lean
import Mathlib
open Filter Bornology MeasureTheory Set Function
namespace MultibrotR1

noncomputable def M (n : ℕ) : Set ℂ :=
  {c | ¬ Tendsto (fun k ↦ (fun z : ℂ ↦ z ^ n + c)^[k] 0) atTop (cobounded ℂ)}
private theorem escape (u : ℕ → ℂ) :
    Tendsto (fun k ↦ ‖u k‖) atTop atTop ↔ Tendsto u atTop (cobounded ℂ) := by
  first | apply tendsto_norm_atTop_iff_cobounded | exact?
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
    simpa using hN N le_rfl

theorem main (n : ℕ) (hn : n ≤ 1) : volume (frontier (M n)) = 0 := by
  rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
  · simp [zero_set, frontier]
  · rw [one_set]
    have h : frontier ({0} : Set ℂ) ⊆ closure ({0} : Set ℂ) := by apply frontier_subset_closure
    have hs : frontier ({0} : Set ℂ) ⊆ {0} := by simpa using h
    exact measure_mono_null hs (by simp)
end MultibrotR1
```

**取舍与交付。** 我选 `switch`。`B`、`K^h`、`V_b`、`D_b` 是我之前引入的对象，不是题目遗漏的输入。即便之前关于两纤维间距和扩大窗的每个条件估计都成立，把它们用于本题仍需要一个动力学定理：在真实的参数平面里，待处理的边界参数以估计所要求的频率遇到那些窗。我没有证明这个定理。给窗补上集合定义只能使这个命题变得可陈述，不能使它成立。因此不再让 runner 找这些符号，也不把之前的有限算例计作边界覆盖。本轮改用原定义中的临界轨道。上面的文件只针对 **R1.H1**：数学证明完整，Lean 尚未经本轮编译。`MultibrotR1.M` 与题中 `Mandelbrot.multibrotSet` 的定义体相同；在上游 H1 环境引入 `n hn` 后，接入项是 `exact MultibrotR1.main n hn`。这值得作为分步结果验收，但不能作为 `OMA.solution` 提交。

**退化次数。** `cobounded ℂ` 要求的是最终离开每个有界集，并不是曾有一次迭代很大。取 \(n=0\) 时，包括 \(z=0\) 在内都有 \(z^0=1\)，故在参数 \(c\) 处，轨道是 \(0,1+c,1+c,\ldots\)。即使 \(c\) 本身很大，固定这个 \(c\) 后，轨道也过不了范数门槛 \(\lVert1+c\rVert+1\)。于是 \(M_0=\mathbb C\)，边界为空。取 \(n=1\) 时，第 \(k\) 项严格等于 \(kc\)。若 \(c\ne0\)，对任意实数门槛 \(b\)，选自然数 \(N\ge b/\lVert c\rVert\)，则一切 \(k\ge N\) 都满足 \(\lVert kc\rVert=k\lVert c\rVert\ge b\)；若 \(c=0\)，门槛 \(1\) 就永远过不了。因此 \(M_1=\{0\}\)。最后只用其边界包含在闭单点集中，以及复平面单点的 `volume` 为零。这里把笔记中的两个集合等式证明到了**所有参数**，也没有在不适用的次数上调用 `multibrotSet_eq`。

**高次数的分解。** 固定 \(n\ge2\)，写 \(f_c(z)=z^n+c\)，\(q_0(c)=0\)，\(q_{j+1}(c)=q_j(c)^n+c\)。这样 \(q_j(c)=f_c^j(0)\)，而且每个 \(q_j\) 都是参数 \(c\) 的多项式。由上游的 `multibrotSet_eq`，\(M_n\) 是闭集 \(\{|q_j|\le 2^{1/(n-1)}\}\) 对所有 \(j\) 的交。因此 \(\partial M_n\subseteq M_n\)，每个边界参数的**整条**临界轨道都有模长上界 \(2\)。欧氏意义下的临界回归参数也有不依赖拼图的精确定义：\(R_n=\bigcap_{m,K\ge1}\bigcup_{j\ge K}\{c:|q_j(c)|<1/m\}\)。每个并集都是开集，所以 \(R_n\) 是 Borel 集。这里的 \(K\) 不能省：要的是在任意晚的时刻还能返回，而不是把初始点 \(q_0=0\) 算作返回。现在 \(\partial M_n\cap R_n\) 和 \(\partial M_n\setminus R_n\) 的划分是严格的；但可测性和划分本身不使任何一块成为零测集。

**ALS 到底能省哪一步。** 按笔记所引的**复参数、平面面积**版本，若 \(H_n\) 是 \(M_n\) 中的双曲参数，\(I_n\) 是无限重整化参数，则 \(M_n\setminus(H_n\cup I_n)\) 为零测集。为什么在边界上能删去 \(H_n\)？在连通性轨迹内的双曲情形，有限临界点趋于有限吸引周期。取周期一点附近的小闭盘，使周期次迭代把它送进其内部；再取临界轨道进入盘内部的一个有限时刻。前一条件由紧盘上的一致连续性对邻近参数保持，后一条件由有限轨道的连续性保持。邻近参数的临界轨道因而仍有界，故原参数在 \(M_n\) 内部。于是，**按上述 ALS 陈述，直接就有** \(\operatorname{vol}(\partial M_n)=\operatorname{vol}(\partial M_n\cap I_n)\)：右边的集合包含于左边的集合，两者之差包含于 ALS 的例外零集。这个推论不需要先证明所有无限重整化参数都回归，也不需要假定所有无限重整化参数都在边界上。

若要单独交付“非回归边界零面积”，从同一二分还需控制 \((\partial M_n\cap I_n)\setminus R_n\)。证明它为空当然足够，但“重整化周期无界”单独只给出时间信息，不是 \(|q_{j_\ell}(c)|\to0\) 的距离证明。例如，若已知包含 \(0,q_{j_\ell}(c)\) 的集合直径趋零且 \(j_\ell\to\infty\)，那就确实能推出回归；不能在没有相应定理时默认这些直径趋零。反过来，即使通过文献把非回归部分完全删掉，也没有得到回归的无限重整化部分零面积。这是我选择直接盯住 \(\partial M_n\cap I_n\) 的理由。它在数学上比双纤维相遇条件更短，但 ALS 不是给定的 Lean 引理；更重要的是，哪怕免费得到它，\(n=2\) 的剩余面积问题也还在。

**一个无条件的高次引理（纸面已证）。** 可以从有限轨道给出一个**参数圆盘**，并证明整盘都属于真实的 \(M_n\)。固定 \(k\ge1\)，令 \(L=n\,3^{n-1}\)，\(S_j=\sum_{i=0}^{j-1}L^i\)，\(r=(4L^{k-1})^{-1/(n-1)}\)，\(\eta=r/(4S_k)\)。判据是：若对 \(1\le j<k\) 有 \(|q_j(c)|\le2\)，且 \(|q_k(c)|\le r/2\)，则 \(\overline D(c,\eta)\subseteq M_n\)。这里 \(r\) 是动力平面半径，\(\eta\) 是参数平面半径。假设都是有限次多项式求值；不必先知道 \(c\in M_n\)，也没有任何“所取窗口覆盖边界”的隐含前提。

证明如下。任取 \(|c'-c|\le\eta\)、\(|w|\le r\)，记 \(e_j=|f_{c'}^j(w)-q_j(c)|\)。第一步的特殊之处是临界点在零：直接有 \(e_1\le r^n+\eta\)，而不是仅有一个与 \(r\) 同阶的误差。归纳证明 \(e_j\le L^{j-1}r^n+\eta S_j\le r/2\) 对 \(1\le j\le k\) 成立。第二个不等式来自 \(L^{k-1}r^n=r/4\) 和 \(\eta S_k=r/4\)。若已证到 \(j<k\)，则 \(|q_j(c)|\le2\)，而 \(|f_{c'}^j(w)|\le2+r/2\le3\)。在半径 \(3\) 的盘上，把 \(x^n-y^n\) 按 \(x-y\) 因式分解，得到 \(|x^n-y^n|\le L|x-y|\)。故 \(e_{j+1}\le Le_j+\eta\)，恰好给出下一步，因为 \(S_{j+1}=LS_j+1\)。到第 \(k\) 步，\(|f_{c'}^k(w)|\le |q_k(c)|+e_k\le r\)。这对整个 \(\overline D(0,r)\) 上的 \(w\) 成立，所以每隔 \(k\) 步轨道仍在此盘中；中间各步位于该紧盘的前 \(k-1\) 次像与盘本身的有限并里。临界轨道有界，按原定义 \(c'\in M_n\)，证毕。

这个引理有可核对的数值实例：\(n=2,c=-1,k=2\) 时，\(q_1=-1,q_2=0\)，得到 \(r=1/24,\ \eta=1/672\)，结论是整个半径 \(1/672\) 的参数开盘都与边界不交。对一般边界参数则有反向结论：每个 \(k\ge1\) 都必须满足 \(|q_k(c)|>\tfrac12(4L^{k-1})^{-1/(n-1)}\)，否则 \(c\) 是上述正半径参数盘的中心，必在内部。这排除了**过快**的有限返回，但下界随 \(k\) 指数下降，与沿子列趋零完全相容。它既没有证明邻近每个边界点都有相对尺度足够大的这种盘，也没有给出无限重整化参数的面积上界。因此这是一个与原定义直接相连的陷获判据，不是 R1.H2 的证明。

**验收。** 请先按给定命令编译上面的 `multibrot_r1_h1.lean`。若通过，回传 `#print axioms MultibrotR1.main` 的输出，并只对 R1.H1 做目标匹配；若不通过，回传首个报错及所在行。文献方面，只需 Avila、Lyubich、Shen，*Parapuzzle of the Multibrot set and typical dynamics of unimodal maps*，arXiv:0804.2197，引言中关于 **complex parameters in the Multibrot set** 的主定理整段及相邻的术语说明，以核实次数范围、参数域和参考测度；不要用实单峰族的一维几乎处处定理代替。H1 和有限陷获判据都不依赖这次取文。本轮没有整题的证明或反证。
```decision
{"verdict":"PARTIAL","closes_problem":false,"framework_decision":"switch","best_next_step":"先验收 R1.H1；高次数部分直接考察边界中的无限重整化参数","need_from_runner":"编译下列文件并回传首错或公理清单；另取 ALS 复参数主定理原文","lean_artifacts":"MultibrotR1.zero_set、MultibrotR1.one_set、MultibrotR1.main；仅 import Mathlib，待编译"}
```