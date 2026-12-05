# 完整交接简报：Mandelbrot 边界零面积问题（68 分）

> 这是一份**完整历史交接**。你是被拉进来的第二解题通道（Gemini），另一通道（GPT）已攻坚两天。
> 你读不到本地文件系统——本简报已把所有必要的题目、文献、工具、结论、失败尝试**全部内嵌**。
> 你的任务：用**你自己的角度**尝试解决；若认为现有框架已到瓶颈，直说并换真正不同的机制。
> 学术诚信红线：没闭合就说没闭合，绝不虚报，绝不伪造 Lean 代码。

---

## 0. 分工与硬约束

- 分工：你负责分析、判断能否得分、写数学与 Lean；runner（我）只跑 `lake build` / `oma.sh check`、推文件、抓原文，**不做题**。
- Lean 4.33.1 + Mathlib；文件只用 `import Mathlib`。
- 禁 `sorry` / `axiom` / `admit` / `native_decide`；允许公理仅 `[propext, Classical.choice, Quot.sound]`。
- 结尾先给 ```decision ... ``` 的 JSON，再给文件内容。

---

## 1. 题目定义（精确目标）

**题号**：`Mandelbrot.volume_frontier_multibrotSet_eq_zero`，difficulty 59/100，**68 points**。

**精确 Lean 目标**（一字不差）：
```lean
theorem volume_frontier_multibrotSet_eq_zero {n : ℕ} :
    volume (frontier (multibrotSet n)) = 0
```
声明位于 `FormalConjectures/Wikipedia/Mandelbrot.lean:173`。提交文件形如：
```lean
import FormalConjectures.Wikipedia.Mandelbrot
theorem OMA.solution : type_of% @Mandelbrot.volume_frontier_multibrotSet_eq_zero := by ...
```
**n=0,1 也要覆盖**（题目明确说这两个平凡情形也成立）。runner 已在自己定义的等价模型里证明：n=0 时 `M_0 = ℂ`（边界空），n=1 时 `M_1 = {0}`（边界单点），见 §4.1。

**上游 `multibrotSet n` 的定义**（题目轨道口径）：
```
x_0 = 0, x_{k+1} = x_k^n + c ；c ∈ M_n ⟺ 轨道 {x_k} 不趋向 ∞
```
（runner 的 scratch 用 `¬ Tendsto x atTop (cobounded ℂ)` 表达「不逃逸」，与该口径等价。）

**上游仍为 sorry、禁止调用**：`mandelbrotSet_eq`, `MLC`, `MLC_general_exponent`, `density_of_hyperbolicity*`, `volume_frontier_mandelbrotSet_eq_zero`。
**可复用**：`multibrotSet_eq`, `isAttractingCycle_z_squared_minus_one`, `not_isAttractingCycle_z_squared_minus_two`, `no_attractingCycle_period_zero`, `multibrotSet_frontier_measurable`。

---

## 2. 平台计分规则（join.txt 原文要点）

- 68 分是**整道题**的分；points 只在 proof 被 accepted and merged 时产生。
- 可提交 reduction：把原题拆成 H1..Hk，main 证明 `H1 → H2 → … → 目标`。reduction 并入 main 后每个 Hk 成为 step。
- **step 的分在它那棵树完全闭合前显示 0（held）**；只 peel 一个简单假设、剩余不闭合，一分没有。
- 整棵树闭合、原题 closed 时，reduction 作者拿原题 credit，各 step solver 列为 contributor。
- 结论：**攻克 H2 单独不等于 68 分**；要整树闭合 + GitHub Actions 验收 + merge。

---

## 3. 文献基础（runner 已抓取并逐字核对）

### 3.1 ALS = Avila–Lyubich–Shen, "Parapuzzle of the Multibrot set and typical dynamics of unimodal maps", arXiv:0804.2197
（全文 `/workspace/gpt/sources/als.txt`；摘录 ALS_intro_1_118.txt / ALS_complex_main_excerpts.txt）

- 摘要（逐字）："For complex parameters, we prove that for Lebesgue almost every c, the map fc is either hyperbolic or infinitely renormalizable."
- 引言（逐字）："we are concerned with the dynamics of unicritical polynomials f_c : z ↦ z^d + c, where d ≥ 2, both on the real line (for real values of c) and on the complex plane (in the general case)."
- 引言（逐字）："For d ≥ 2 fixed, let M = M_d = {c ∈ C, the Julia set of f_c is connected}..."
- 口径确认：**每个固定 d≥2、复参数、测度是平面 Lebesgue 面积**（不是实轴长度，不是 Julia 测度，不是调和谐测度）。
- **关键**：Theorem 1.3 给出的几乎处处析取是 `c ∈ H_d ∨ c ∈ I_d`（H_d=双曲，I_d=无限重整化）。Theorem 6.3 的零面积只覆盖**不可重整化**块，**不覆盖** `∂M_d ∩ I_d`。这是整个剩余缺口的来源。
- 引言 129–141 行警告：从动力平面面积/几何推到参数平面需小心。

### 3.2 Levin, "Rigidity and non-local connectivity of Julia sets of some quadratic polynomials", arXiv:0710.4406v4（含 Addendum）
（runner 抓取并摘出 `/workspace/gpt/sources/Levin_diameter_of_limbs.txt`）

limb 定义（§2.3）：W 是 n-hyperbolic component，t=p/q≠0，wake W(t)*，limb L(W,t)。
式(8)：`Y_n(t) = { L : |L − (2πit + n log2/q)| < n log2/q }`。

- **Theorem 5**（一般 n-双曲分支，任意 t=p/q∈(−1/2,1/2]）：
  `diam L(W,t) ≤ A · 4ⁿ / |p|`  （A>0 绝对常数；证明基于 Thm 3(a)-(b) 与式(8)，文献[28]）
- **Theorem 6**（非原始/卫星分支 W）：
  `diam L(W, p/q) ≤ Ã · 8ⁿ / q`  （Ã>0 绝对常数）
- **注意**：Levin 这篇只写**二次族 d=2**；常数 4ⁿ、8ⁿ 推广到 d≥2 不在文内，必须另找来源或绕开。
- Theorem 5 保留对**分子 p** 的限制；Theorem 6 用**分母 q**。

### 3.3 PLY 乘子不等式（Pommerenke–Levin–Yoccoz）
若母周期 n 的排斥轨道在首次返回下有 q 条被循环置换的着陆外射线：`log|ρ| ≤ 2n log(d)/q`。

### 3.4 其它已抓文献（runner 本地有全文，可让 runner 再摘）
`lyubich_fct.txt`（Lyubich "Frontier of the Quadratic Family", 271KB）、`lyubich3.txt`（Lyubich Dynamics of quadratic polynomials I–II）、`LyubichFCT_key_excerpts.txt`、`LyubichIII_key_excerpts.txt`、`LYUBICH_line_index.txt`。GPT 下一轮曾建议抓 Levin–van Strien 或 Lyubich 的 unicritical 版直径界，以及 Levin "Rigidity..." 修订中关于 diameter of limbs 对分子 p 的限制（§3.2 已满足）。

---

## 4. 已编译验收的 Lean 工具（runner 实机通过，公理干净）

> 这些是**可以放心引用**的已验证组件。公理一律仅 `[propext, Classical.choice, Quot.sound]`。

### 4.1 `multibrot_r1_h1.lean` —— H1：n≤1 边界零测（已通过）
```lean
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
```

### 4.2 `multibrot_r1_h2_reduction.lean` —— H2 严格归约（已通过）
```lean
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
```
**数学含义**：写 `B=∂M_d`。ALS 给出零集 `N=ℂ\(H_d∪I_d)`；双曲参数不碰边界（runner/GPT 已纸面证明 `H_d ⊆ int M_d ∪ int(M_dᶜ)`：逃逸用有限步严格不等式邻域，吸引周期用收缩盘的联合连续性）；于是 `B\I_d ⊆ N`。结论：`vol(B)=vol(B∩I_d)`，且对任意 `S⊆B`、`vol(S)=vol(S∩I_d)`。
**剩余**：证明 `vol(∂M_d ∩ I_d)=0`。

### 4.3 `multibrot_r1_neutral_window.lean` —— 中性周期根定位（已通过）
```lean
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
```

### 4.4 `multibrot_r1_h2_limb_tube.lean` —— 分组 limsup 零测（已通过）
```lean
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
  exact measure_limsup_atTop_eq_zero hs
end MultibrotR1H2LimbTube
```

### 4.5 其它 scratch（runner 本地有全文，公理 cleanliness 未逐一复验，可让 runner 编译）
`short_return_cover.lean`、`center_chain.lean`、`weight_check.lean`、`failure_area_product.lean`、`multibrot_tower_weight.lean`（卫星塔权重 23/24<1）、`multibrot_orbit_tube.lean`、`multibrot_escape_layers.lean`、`multibrot_center_jet.lean`、`return_box.lean`、`auto_r001.lean`…`auto_r035.lean`（35 轮技术链）。

---

## 5. 新工具 / 新机制清单（GPT 两天造出来的，请充分利用）

1. **双纤维间距面积估计**（`mandelbrot_hardsolve`）：有缓冲、有界次数分量上的统一双纤维间距；含临界值情形。
2. **扩大物理窗判据**（`mandelbrot_attack3`）：逐点判据，绕开「正比例占格」与「共同尺度集」。
3. **标记根 / 物理窄窗框架**（35 轮自动迭代主线）：用临界轨道方程 + wake 检验从 F_q 零点中筛出标记卫星中心；把「命中窄窗」转成面积损失；调和权重发散 ⇒ 几乎处处命中。核心障碍始终是「真实失败历史窄窗的条件面积下界」。
4. **卫星塔权重 23/24<1**（`multibrot_tower_weight.lean`）：逐节点覆盖假设下整层面积界 `K r²(23/24)^n`。
5. **中心逃逸估计**（`mandelbrot_finalattack`）：周期 p 中心 h 到 p² 步逃逸集距离在 `1/(4L_h)` 与 `10/L_h` 之间（`L_h=|2A_h v_p|`）；排除无穷多次进入 `B(h,exp(−a p^{2/3}))` 的路径。
6. **返回盒面积证书**（`mandelbrot_breakthrough2`）：`π/64 ≤ |P_h|·|A_h v_p|² ≤ 25π`，构造了每层可通过认证的无限嵌套原始路径。
7. **逃逸层 ℓp 控制**（`mandelbrot_breakthrough3`）：不逃逸盘相对半径损失 `x_m` 对面积 a.e. 有界参数属于每个 `ℓ^p (p>2)`；缺 `ℓ¹`。
8. **中性周期曲线细邻域可和面积**（h2_continue）：周期 n 乘子结式 `P(c,t)=∏(t−ρ_i)`（次数 m=nb, b=(d−1)d^{n−1}）；`E_n` 为 |c|≤2 中精确周期 n、乘子 `||ρ|−1|≤ε_n=d^{−4nb}` 的参数；同一乘子至少出现 n 次 ⇒ `area(E_n)=O(n d^{−2n})` 可和。结合 PLY 排除外射线分母极大的卫星塔。
9. **按父周期分组覆盖**（h2_round2，关键新招）：逐个分数求和会发散 `Σ_q φ(q)/q²`（素数即发散）；改为把根点放进同一实代数曲线 `Z(H)` 的 r-管，一次估计整层。二次族周期 n 的 limb 根点落在次数 `D_n=n4ⁿ` 的实代数曲线上；`r-`管面积 `O(D r + D²r²)`；取 `r_n=max(A,Ã)/(4ⁿ(n+1)³)` 得整层预算 `O((n+1)^{−2})` 可和。

---

## 6. 完整进展时间线（GPT 全部决策，未闭合的诚实记录）

> 35 轮自动迭代：23 ADVANCED / 12 PARTIAL，31 个 Lean 编译通过，**0 闭合**。之后专项攻坚同样 0 闭合。

### 6.1 35 轮自动迭代（决策 JSON）

- **auto_r001.answer.md**: {"verdict":"ADVANCED","advance":"把有限周期的根身份化为可判定的实半代数连通分量问题。对以乘数内角给出的标准有限卫星词，不必预知中心位置；具体区分了周期 3 的两个共轭卫星中心。另给出同一物理窄窗的面积误差界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MarkedZeroFiber.lean","reason":"尚未证明原命中事件选出的根通过标记判据，也没有剔除错支根后、计入长返回的真实条件面积下界。"}
- **auto_r002.answer.md**: {"verdict":"ADVANCED","advance":"对标准有限卫星词，得到一次同纤维判支：从已标记父中心和任意候选根的中心 jet 出发，不用预知分岔点，不用沿路选择最近根，截断阶可按周期预定。另得临界回归残差到物理参数根集的全局线性界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"SatelliteFiberGate.lean","reason":"能判定有限候选根是否属于指定子支，但残差界只保证靠近某个根。尚无相容且已标记的物理窄窗在真实失败集上的条件面积下界，也未得到一般逆直化的定量畸变界。"}
- **auto_r003.answer.md**: {"verdict":"ADVANCED","advance":"对标准有限卫星词，证明两个 wake 检验恰好从 F_q 的全部零点中筛出标记中心，无需父中心坐标或中心 jet；并精确算出只做第一个检验时会误收多少根。两个检验可局部化到同一个物理窄窗。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MandelbrotDoublingGuard.lean","reason":"已能逐根消除错标，但尚无真实失败历史上相容窄窗命中的条件面积下界，也未得到随深度有效的逆直化畸变界。"}
- **auto_r004.answer.md**: {"verdict":"ADVANCED","advance":"已找到从有限卫星词正向逼近标记中心的方法，不需要先提供候选根。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"SatelliteFiberLift.lean","reason":"能认证单次物理命中，但还不能下界筛选后在失败历史上的条件面积。"}
- **auto_r006.answer.md**: {"verdict":"ADVANCED","advance":"对标准有限卫星词，给出只需按周期预定 4q+O(1) 位绝对精度的标记根隔离盘。另证明：从紧乘数核出发、带固定物理余量的命中，转为同一词的 1/P_n 中心命中时，总例外面积可求和。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MandelbrotR6.lean","reason":"尚不能证明几乎每个目标参数在长返回条件化后，对相容分支的物理内窗有发散的条件命中量。紧乘数核估计也不控制一般逆直化像。"}
- **auto_r007.answer.md**: {"verdict":"ADVANCED","advance":"得到逐词的半代数尺度检验，并证明它在一棵可无限延伸的标准卫星子树上自动通过：整条子 limb 都在同词标记中心的 1/P_n 物理窗内。另证明单个 1/q 窗可含 Ω(√q) 个异标记的精确周期 q 中心。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"SatelliteIndexRemainder.lean","reason":"已能递归构造满足标记和尺度要求的相容分支，但没有证明几乎每个目标参数进入这些分支，也没有在真实幸存集上证明相容短返回的面积损失。"}
- **auto_r008.answer.md**: {"verdict":"ADVANCED","advance":"从未标记根批量反解卫星后缀与原始头；证明紧乘数核到同词窄窗的逐前缀 limsup 转移无需固定物理余量","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M8Parent.lean","reason":"尚未证明每个已达窄前缀在计入长返回后都有几乎处处的相容宽核复发；逐前缀转移不提供逐层条件损失"}
- **auto_r009.answer.md**: {"verdict":"ADVANCED","advance":"精确计数指定子 wake 中的方程根；末分母至少 4 时，只须确认根是卫星中心即可定标，末分母 3 时只须核对母周期。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Mandel9Wake.lean","reason":"尚未证明在同一失败历史上，通过定标且满足物理窄窗的事件有足够条件面积。"}
- **auto_r010.answer.md**: {"verdict":"ADVANCED","advance":"用低周期子 wake 给出标记根的充要筛选；对周期 2 母分量的所有卫星子分量，只需一次显式射线侧别。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"WakeGrid.lean","reason":"筛选能认出正确的根，但尚无同链、筛后、物理窄窗在幸存集上的条件面积下界。"}
- **auto_r011.answer.md**: {"verdict":"ADVANCED","advance":"给出任意有限卫星后缀的无射线定标判据，并构造保证命中指定中心的物理内盘；周期2母分量的内盘半径显式。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R11Chord.lean","reason":"定标可以剔除异标根，但未证同标内盘在含长返回的真实幸存集上有足够条件面积。"}
- **auto_r012.answer.md**: {"verdict":"ADVANCED","advance":"给出同一周期和角度的全部候选根共用的有限 jet 阶数，可精确判定每条卫星边；另得物理窄盘命中的面积必要条件。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M12Endpoint.lean","reason":"已标记原始头之后，中心身份可判；通过筛选的窄盘在同一历史幸存集上是否有足够条件损失，仍未知。"}
- **auto_r013.answer.md**: {"verdict":"ADVANCED","advance":"任意实母中心的连续倍周期后缀，可由一个显式多项式在指定方向的首个实根定标，无须计算中间中心。主链另有精确的物理闭盘命中判据。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"RealDouble13.lean","reason":"实中心窄盘的上极限面积为零；一般复支仍缺真实失败历史上相容窄盘的条件损失下界。"}
- **auto_r014.answer.md**: {"verdict":"ADVANCED","advance":"任意有限复卫星后缀可跳过中间中心，直接生成标记物理盘的符号判据；固定前缀的缩放距离几乎处处只有零或无穷两档","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Mandelbrot14.lean","reason":"未证真实相容返回反复进入有界倍标记盘，也未证短返回筛选后窄盘内仍有正比例面积"}
- **auto_r015.answer.md**: {"verdict":"ADVANCED","advance":"用两对参数射线从临界轨道方程中唯一筛出标记中心，并给出同一物理窗口的伪根面积扣除界","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Mandelbrot15.lean","reason":"未证实际幸存集上的命中过筛后仍有足够条件质量，也未得随深度有效的畸变界"}
- **auto_r016.answer.md**: {"verdict":"ADVANCED","advance":"给出按物理孔的绝对深度去重的块命中面积下界；长返回不从分母剔除，且块下界能接回原层乘积。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Round16.lean","reason":"尚无 Mandelbrot 返回几何估计保证：在足够多的存活根格上，相容窄孔的加权外盒覆盖能反复通过检验。"}
- **auto_r017.answer.md**: {"verdict":"ADVANCED","advance":"给出临界缩窗判据：宽格与标记物理内盘的边长比可增长到 √k；若相容可验层的调和和发散，则几乎处处命中窄窗。另得含外溢扣项的块面积下界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MarkedHit17.lean","reason":"未证明真实目标在每个当前前缀下有足够多的可验空间层，也未控制有限块的幸存集外溢。"}
- **auto_r018.answer.md**: {"verdict":"ADVANCED","advance":"用长返回的截断等待均值推出相容窄窗的真实块损失下界，并给出反向更新模型检验发散门槛。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Round18Budget.lean","reason":"尚未在二次参数族的存活历史上证明截断等待界，也未排除正面积永不首次可验。"}
- **auto_r019.answer.md**: {"verdict":"ADVANCED","advance":"按中心间距分壳，用同一批标记窄盘的跨层重叠界推出真实块损失","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M19Mesh.lean","reason":"尚无真实卫星塔在每个局部方块、每个尾段的相容分离根供给下界"}
- **auto_r020.answer.md**: {"verdict":"ADVANCED","advance":"把(D)归约为固定方格内的加权父格覆盖检验；检验成立即得真实块损失 δ/8，无需等待均值或盘对相关估计","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R20Charge.lean","reason":"未证计入长返回后，真实参数塔在每个局部尾段仍满足覆盖检验(L)"}
- **auto_r021.answer.md**: {"verdict":"ADVANCED","advance":"用临界轨道割差精确辨认标记根；由三个可计算的盘平均给出同一标记物理窗的面积下界","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M21.lean","reason":"尚不能证明任意深度有足够多的相容盘，在扣除错支和失败集外面积后仍有正损失"}
- **auto_r022.answer.md**: {"verdict":"PARTIAL","advance":"用跨分辨率的面积熵预算，下界一整块内相容窄窗的真实首次命中面积，无需假定每层都有条件损失。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R22Hole.lean","reason":"尚无真实长返回树上低预算末格的面积界，不能断言块检验可无限次通过。"}
- **auto_r023.answer.md**: {"verdict":"ADVANCED","advance":"证明同批标记窗的面积转移不等式：即使宽窄比无界，按物理面积比加权的宽命中发散，也推出几乎处处相容窄命中。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Round23Shell.lean","reason":"尚未证明二次族在每个可达前缀、每个轨道深度尾段上有足够多已认证窗口使该权重发散。"}
- **auto_r024.answer.md**: {"verdict":"PARTIAL","advance":"给出长等待尾量对同批窄命中面积的检验：即使平均等待无穷，也可推出显式存活乘积上界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R24Tail.lean","reason":"尚无真实参数平面上对所有深度成立的等待尾量与窄命中面积比较。"}
- **auto_r025.answer.md**: {"verdict":"PARTIAL","advance":"从同历史标记因子的系数认证整格物理命中，给出对任意可测存活集一致、可逐批求和的漏判面积界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R25Coeff.lean","reason":"能控制真窄窗被漏算多少，尚不能证明这些窄窗在真实存活集上占足够质量。"}
- **auto_r026.answer.md**: {"verdict":"PARTIAL","advance":"得到含长等待、跳级和外偏误差的有限批真实首中面积下界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R26Flux.lean","reason":"尚无真实返回塔上累计外偏为次对数、且有限高度停滞占比趋零的同批估计。"}
- **auto_r027.answer.md**: {"verdict":"ADVANCED","advance":"由同标记物理盘推出任意可测存活集的首中面积下界；同尺度宽盘可任意重叠，不要求各次返回独立。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M27ScaleEnergy.lean","reason":"未证每个到达历史在含长等待的真实目标上，其逐物理尺度最大权达到下述频率门槛。"}
- **auto_r028.answer.md**: {"verdict":"PARTIAL","advance":"得到跨尺度分离中心计数的线性面积下界：间距预算不超过1时，窄盘并至少保留累计盘面积的1/12。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R28Charge.lean","reason":"未证计入长返回后，真实同历史标记中心在各批有不可求和的物理占格下界。"}
- **auto_r029.answer.md**: {"verdict":"PARTIAL","advance":"用独立标记的分支内点识别原方程根；由同历史窄盘的停时乘积给出有限批失败面积上界","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M29Stopped.lean","reason":"尚无深层相容分支的统一种子来源，也未证长等待后真实窄盘比例沿永久失败路径的和发散"}
- **auto_r030.answer.md**: {"verdict":"PARTIAL","advance":"得到发起时等待尾与窄窗首中面积的比较判据：即使平均等待无穷，仍可推出失败乘积为零。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Mandelbrot30.lean","reason":"尚未证明真实参数面积满足下述尾界，也不能仅从回归推出首次相容试探几乎处处有限。"}
- **auto_r031.answer.md**: {"verdict":"PARTIAL","advance":"证明同历史标记盘的跨尺度面积不等式，给出窄窗批次损失下界，并允许窄宽比趋零时的几乎处处命中。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"R31Charge.lean","reason":"未证真实参数在每个可达前缀上的尺度和发散，也未证批次损失足以使失败乘积归零。"}
- **auto_r032.answer.md**: {"verdict":"PARTIAL","advance":"从失败侧按真实 Jacobian 回摊长返回面积，得到含漏盖与畸变超额的窄窗损失界","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M32Charge.lean","reason":"未证真实参数分支的同历史插回覆盖及误差预算；卫星组合权23/24不能直接充当面积列界"}
- **auto_r033.answer.md**: {"verdict":"PARTIAL","advance":"从标记双曲分量的一个有理内点，可搜索到任意精度的中心隔离盘，得到精确物理命中判据，以及对真实失败集有效的面积误差界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"Mandelbrot33.lean","reason":"尚无真实历史上合格物理外盘覆盖率的发散下界；直化坐标中的宽窗覆盖率不能代入。"}
- **auto_r034.answer.md**: {"verdict":"PARTIAL","advance":"由同尺度分离计数控制跨期窄盘重叠，得到真实批损失下界，并可拆回逐层η","closes_problem":false,"score_68_chance":"低","lean_artifacts":"M34Batch.lean","reason":"未证计入长返回后，相容窄盘在存活历史的密度方块上有不可求和的局部丰度"}
- **auto_r035.answer.md**: {"verdict":"PARTIAL","advance":"用标记分量面积证明紧乘子核的物理假命中可和；对整条内射线，得到可直接代入真实失败集的角平均批损失下界。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"RayCharge35.lean","reason":"未证真实相容短返回在物理射线管上提供足够的角权；绝对可和的误差也未必小于当前失败集面积。"}
- **mandelbrot.answer.md**: {"verdict":"SKIP","user_direction_feasible":false,"score_chance":"低","estimated_points":0,"lean_feasible_route":"可形式化“逐层面积上界的下确界为零，则剩余集零测”。缺失的是对无限可重整化参数证明这样的面积上界。","reason":"取 n=2 已包含经典 Mandelbrot 集边界面积问题。密度定理给出反证所需的条件，但不提供面积损失；即使引入 Avila–Lyubich–Shen 的几乎处处分类，也不能排除剩余参数集有正面积。"}
- **mandelbrot_attack3.answer.md**: {"verdict":"ADVANCED","closes_problem":false,"attack_result":"在参数平面的有缓冲、有界次数分量上证出了统一的双纤维间距，包括含临界值的情形。另证了扩大物理窗的逐点判据，可绕开正比例占格和共同尺度集。","proved_new":"有界次数外分量上的直径尺度导数估计、内窗面积比较、局部 Jensen 次数检验，以及按首次损失记账的扩大窗覆盖定理。","remaining_gap":"尚未证明原题的存活参数以发散调和权重遇到扩大的真实物理窗，也未核实这些相遇所在参数分量的次数、前缀、首返和父块密度条件。","next_concrete_statement":"固定 m，证明几乎每条无限存活路径在调和权重发散的层上进入半径至多为真实窄窗半径 C_m√(n+1) 倍的分量；其双倍窗外分量次数有界，且至少一个中心原像的定量内圆盘通过首返和父块密度检验。"}
- **mandelbrot_audit_brief.answer.md**: {"action":"retrieve_primary_sources","closes_problem":false}
- **mandelbrot_audit_materials.answer.md**: {"建议":"归档换题","ALS":"现有材料不能绕过 L","R2/R12":"强版本保留为 N 候选，不计已确认原创","Q2":"缺指定子块的相对面积估计"}
- **mandelbrot_basic_lit.answer.md**: {"action":"fetch_sources","complete_proof":false}
- **mandelbrot_basic_lit_materials.answer.md**: {"实切片路线":"部分成立","Q2":"未闭合","建议":"维持归档换题"}
- **mandelbrot_blockers.answer.md**: {"status":"PARTIAL","closes_problem":false}
- **mandelbrot_breakthrough.answer.md**: {"verdict":"ADVANCED","advance":"对每个 d≥2，得到极近中性周期参数的可求和面积上界，从而排除无穷多次出现极大卫星分母的一类重整化路径。对二次族，还把一般路径的面积缺口化成了中心轨道导数与参数块面积之间的具体不等式。","closes_problem":false,"lean_feasible_next":"对独立 scratch 模块运行 lake build，验证下方 orbit_tube。它证明参数扰动的轨道估计，不是 main 的证明；我未在本轮运行编译。","reason":"极端卫星路径的零测结论不需要假设参数拼图有好几何；但其分母阈值很高。其余卫星路径和原始重整化路径尚未证明满足面积发散判据。"}
- **mandelbrot_breakthrough2.answer.md**: {"verdict":"ADVANCED","advance":"得到仅依赖中心有限临界轨道的双侧面积证书：对认证的实际二次样返回块，π/64 ≤ |P_h|·|A_h v_p|² ≤ 25π。构造了可以每层通过认证的无限嵌套原始路径，而不只是周期趋于无穷的一批互不嵌套的例子。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"编译独立引理文件 ReturnBox.lean；它验证从精确轨道递推到统一误差界的步骤。本轮尚无编译回执，不是主命题证明文件。","reason":"没有证明一般复原始路径会无限次通过证书，也没有证明最终总不通过的路径集合面积为零。"}
- **mandelbrot_breakthrough3.answer.md**: {"verdict":"ADVANCED","advance":"得到有限逃逸层的面积不等式：不逃逸圆盘的相对半径损失 x_m，对面积几乎处处的有界参数属于每个 ℓ^p（p>2）。若两步逃逸层的面积平方根可求和，则目标成立。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"下方独立 scratch 文件 multibrot_escape_layers.lean，编译 next_two 与 tail_bound；不是 main 提交文件，尚未实机验证。","reason":"闭合需要几乎处处的 ℓ¹ 控制。逃逸层面积可求和不蕴含其平方根可求和，二次族的这个缺口仍在。"}
- **mandelbrot_cross10.answer.md**: {"verdict":"PARTIAL","advance":"中心链的聚点尺度界","closes_problem":false,"score_68_chance":"低","lean_artifacts":"center_chain.lean（待构建）","reason":"相容短命中的频率与聚点归属未证"}
- **mandelbrot_deep25_partA.answer.md**: {"closes_problem":false}
- **mandelbrot_deep25_partB.answer.md**: { "verdict": "PARTIAL", "advance": "从每轮退出失败集的真实参数面积下界，推出同一初始域上尾部失败面积的有限乘积上界，不要求各轮独立。", "closes_problem": false, "score_68_chance": "低", "lean_artifacts": "theorem main：对有限初始测度的递减可测失败集列，证明从第 N 轮起的失败集并集满足乘积界。", "reason": "计入长返回后，尚未证明真实参数面积满足所需的命中下界；成功批次的临界方程根也尚未被确认为逆直化选定中心，并满足距离界 1/P_n。" }
- **mandelbrot_finalattack.answer.md**: {"verdict":"ADVANCED","advance":"建立了对每个二次中心都成立的有限逃逸估计：若 h 的精确周期为 p≥2，L_h=|2A_hv_p|，则 h 到 p² 步逃逸集的距离介于 1/(4L_h) 与 10/L_h 之间。结合逃逸半径的新端点估计，排除了对某个 a>0 无穷多次进入 B(h,exp(-a·p^(2/3))) 的路径，不要求返回块通过第 3 轮证书。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MultibrotCenterJet.lean，独立部分证明文件：验证实际二次迭代的两条精确乘积恒等式。本轮未运行编译，不是主定理提交文件。","reason":"有限逃逸与中心面积权重之间现在有了定量联系，但尚不能排除接近中心较慢、又最终不通过面积证书的边界路径。"}
- **mandelbrot_h2_als.answer.md**: {"verdict":"H2 严格归约，未闭合","closes_problem":false,"als_reduces_to":"对每个固定 d≥2，证明 vol(∂M_d ∩ I_d)=0","proved_new":"边界子集的局部面积归约；边界密度为 1 的点的等价判据（纸面）","remaining_gap":"无限重整化参数在边界上的平面面积估计","need_from_runner":"编译归约文件并回传公理或首错；补 ALS 第 1–118 行的次数设定","lean_artifacts":"multibrot_r1_h2_reduction.lean，待编译验收"}
- **mandelbrot_h2_continue.answer.md**: {"verdict":"PARTIAL","closes_problem":false,"advance":"纸面证明了一个显式的参数零测子集：有无穷多个精确周期的乘子模极快趋近 1 的参数。结合 PLY 不等式，可排除实际外射线分母超过下述阈值无穷多次的卫星塔。","remaining_gap":"一般无限重整化塔不必有这样的近中性周期，剩余塔的参数面积估计仍未得到。","score_68_chance":"低","score_rule_note":"H2 单独不产生 68 分；原题整棵树闭合且证明验收、合并后才计分。","lean_artifacts":"multibrot_r1_neutral_window.lean，检查 MultibrotR1Neutral.rootWindow；这是独立 scratch，仅实现根定位步骤，尚待 runner 编译。","reason":"零测估计来自中性周期参数曲线的交点计数，不需要假定小 Multibrot 副本具有统一形状。"}
- **mandelbrot_h2_round2.answer.md**: {"verdict":"PARTIAL","closes_problem":false, "advance":"二次族得到一个纸面零测结论：按父周期合并所有合格 limb，不逐个分数求和。极大 |p| 的层，以及非原始父分支上极大 q 的层，其整层面积有显式可和上界。", "remaining_gap":"没有证明一般塔无穷多次进入这些层，也没有控制补集的相对参数面积。d>2 的根点代数估计可做，但没有从所给 Levin 定理得到 limb 到根点的距离界。", "score_68_chance":"低","h2_close_prob":"低", "score_rule_note":"按整树闭合、Actions 验收并 merge 的条件，本轮 scratch 不计为 68 分；最终拿分的主观估计低于 0.1%。", "lean_artifacts":"编译独立 scratch multibrot_r1_h2_limb_tube.lean，核验 MultibrotR1H2LimbTube.groupedLimsup。它只证明分组覆盖到零测的步骤，本轮未获编译回执。", "reason":"本轮结束时，即使 d=2 也不是只差形式化。以现有工具、不限轮次，H2 最终闭合的主观估计低于 1%；主要依据是两条直径界在合法的有界分母塔上都不给衰减。"}
- **mandelbrot_hardsolve.answer.md**: {"hard_solve_possible":"conditional","tool_constructed":true,"tool_name":"双纤维间距面积估计","closes_problem":false,"honest_note":"局部面积不等式有证明，也有真实二次参数返回的算例；尚未证明原题各父块满足跨尺度判据。"}
- **mandelbrot_inventory.answer.md**: {"closes_problem":false}
- **mandelbrot_iterate2.answer.md**: {"verdict":"ADVANCED","advance":"在相对周期 2、3、4 的逐节点覆盖假设下，得到整层面积界 K r² (23/24)^n 和无穷多次命中集零测。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"一个证明文件，定理 main；此端未运行 lake build。","reason":"尚未证明核心差集中的几乎所有参数都满足接近指数或分支频率门槛。"}
- **mandelbrot_iterate3.answer.md**: {"verdict":"ADVANCED","advance":"从标准二次族的临界轨道方程推出周期 2、3、4 的中心槽数和小回归盘覆盖；在该参数坐标中，到中心的距离还可由去低周期回归量线性控制。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"short_return_cover.lean，证明文件；本轮未在 runner 环境编译","reason":"模型中的覆盖不再是假设，但尚不能把它按 1/P_n 的物理半径搬回无穷多个父层，也没有目标集上的几乎处处命中结论。"}
- **mandelbrot_newtool.answer.md**: {"decision":"SOURCE_AUDIT_ONLY","closes_problem":false}
- **mandelbrot_review.answer.md**: {"decision":"SKIP","scope":"五轮成果复盘","main_proved":false,"submit":false}
- **mandelbrot_source_integrate.answer.md**: {"verdict":"PARTIAL","closes_problem":false,"framework_decision":"switch","best_next_step":"先验收 R1.H1；高次数部分直接考察边界中的无限重整化参数","need_from_runner":"编译下列文件并回传首错或公理清单；另取 ALS 复参数主定理原文","lean_artifacts":"MultibrotR1.zero_set、MultibrotR1.one_set、MultibrotR1.main；仅 import Mathlib，待编译"}

### 6.2 关键专项轮的完整论述（原文）

以下三轮是最新、最实质的方法，请细读。


#### mandelbrot_h2_als.answer.md

我先核对两个接口：动力系统里的双曲性怎样排除参数边界，以及 ALS 的几乎处处析取在测度上究竟给出什么。Lean 部分会把尚未形式化的动力学输入留在定理签名里，避免把条件归约误报成 H2。归约已经明确：双曲参数要按临界轨道趋向有限吸引周期或趋向无穷远分开，两种情况都给出不碰边界的参数邻域。还可以把剩余问题再说准一点：只需排除无限重整化参数是**边界本身**的面积密度一点；不必证明它不是整个 Multibrot 集的密度点。文件里我用了局部版本：对任意边界子集 \(S\)，都有 \(\mathrm{vol}(S)=\mathrm{vol}(S\cap I)\)。这让密度点论证可以直接取 \(S\) 为边界与小圆盘的交，不需要先证明 \(I\) 在 Lean 里是 Borel 集。```decision
{"verdict":"H2 严格归约，未闭合","closes_problem":false,"als_reduces_to":"对每个固定 d≥2，证明 vol(∂M_d ∩ I_d)=0","proved_new":"边界子集的局部面积归约；边界密度为 1 的点的等价判据（纸面）","remaining_gap":"无限重整化参数在边界上的平面面积估计","need_from_runner":"编译归约文件并回传公理或首错；补 ALS 第 1–118 行的次数设定","lean_artifacts":"multibrot_r1_h2_reduction.lean，待编译验收"}
```
```lean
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
```

**结论**
等式 **\(\operatorname{vol}(\partial M_d)=\operatorname{vol}(\partial M_d\cap I_d)\) 成立；ALS 没有给出右边是零。** 文件比这个等式多保留了一点：取 `S := frontier M` 得到全边界等式，取 `S := frontier M ∩ D` 则得到每个圆盘内的等式。后者能把下一步要找的几何估计说得更准。`htyp` 是 ALS 输入，`hreg` 是下文证明的动力学输入，两者在 Lean 中都是显式前提。我没有运行本轮文件；已通过机器验收的仍是 H1，不是 H2。

**次数与参数**
固定整数 \(d\ge2\)，记 \(f_c(z)=z^d+c\)，\(x_k(c)=f_c^{\circ k}(0)\)，\(H_d\) 为双曲参数集，\(I_d\) 为 **ALS 意义下**的无限重整化参数集。Theorem 1.3 的复参数版本是：对固定的 unicritical 次数，除去一个二维 Lebesgue 零集，\(c\in\mathbb C\) 满足 \(c\in H_d\lor c\in I_d\)。这里先固定次数，再对参数取几乎处处；不同次数不必使用同一个例外集。测度既不是实轴长度，也不是 Julia 集上的动力学测度或参数边界上的调和测度。它正是题目所需的平面面积。次数口径是非退化的复多项式次数 \(d\ge2\)，不把实单峰族的偶次条件搬过来。就**逐字核验**而言，第 119–120 行只重述了 \(c\) 的量词，没有重述 \(d\) 的全篇约定；归档“每个 \(d\ge2\)”时应把引言首次规定次数的句子一同收录。
\(n=0,1\) 不调用 ALS，也不必为这两次定义“无限重整化”。在题目的轨道定义下，\(n=0\) 时第一步以后恒为 \(1+c\)，故 \(M_0=\mathbb C\)，边界为空。\(n=1\) 时 \(x_k(c)=kc\)，故 \(M_1=\{0\}\)，边界是单点而不是空集。这两个边界的面积均为零，直接使用已验收的 H1。

**双曲参数**
首先处理逃逸，这同时核对了“临界轨道有界”和题目中“不趋向无穷远”的接口。给定 \(c_0\)，取 \(C=|c_0|+1\)、\(R=C+2\)。对 \(|c-c_0|<1\) 和 \(r=|z|\ge R\)，有 \(|f_c(z)|\ge r^d-C\ge r^2-C\ge r+1\)。所以只要某步超过 \(R\)，此后模长至少逐步增加 \(1\)，不可能再返回。特别地，不存在“轨道无界但不逃逸”的第三种情形。若 \(c_0\) 处轨道逃逸，选有限的 \(N\) 使 \(|x_N(c_0)|>R\)；\(x_N(c)\) 是参数的多项式，这个严格不等式在 \(c_0\) 的某邻域内仍成立。邻域中的参数因此全在 \(M_d\) 外。这里需要的是**邻近参数共用**的逃逸半径，单说 \(c_0\notin M_d\) 还不足以排除它属于边界。
对双曲多项式，用“临界点均被吸引周期吸引”的等价刻画，在黎曼球面上把无穷远也算作可能的吸引点。此族只有一个有限临界点 \(0\)，重数 \(d-1\) 不增加要控制的轨道数。若它趋向无穷远，已由上一段排除边界。若它趋向有限吸引周期，设周期为 \(p\)，取该轨道子列趋近的周期点 \(a\)，记 \(F_c=f_c^{\circ p}\)。因为 \(F_{c_0}(a)=a\) 且 \(|F_{c_0}'(a)|<1\)，可选 \(|F_{c_0}'(a)|<q<1\) 和 \(r>0\)，使闭盘 \(K=\overline D(a,r)\) 上有 \(|F_{c_0}(z)-a|\le q|z-a|\)。这直接来自 \(a\) 处的导数定义。于是 \(F_{c_0}(K)\) 距盘外至少有 \((1-q)r\) 的余量。
由 \((c,z)\mapsto F_c(z)\) 联合连续和 \(K\) 紧，稍改参数仍有 \(F_c(K)\subset D(a,r)\)。另选有限的 \(k\) 使 \(x_k(c_0)\in D(a,r)\)，再缩小参数邻域，便对整个邻域有 \(x_k(c)\in K\)。此后第 \(k+mp\) 步都留在 \(K\)；中间各步留在有限个紧集 \(f_c^{\circ j}(K)\)、\(0\le j<p\) 的并中。因此整个轨道有界，\(c_0\in\operatorname{int}M_d\)。得到的准确结论是 \(H_d\subset\operatorname{int}M_d\cup\operatorname{int}(M_d^c)\)，**不是** \(H_d\subset\operatorname{int}M_d\)，更没有用到“每个内部参数均双曲”。这段证明对 \(d>2\) 不变。ALS 第 129–141 行警告的是从动力平面的面积和几何推到参数平面的步骤；这里用的是有限次迭代对参数的连续性，没有作那种转移。

**面积归约**
写 \(B=\partial M_d\)，\(\lambda=\operatorname{vol}_{\mathbb C}\)。ALS 给出 \(\lambda(N)=0\)，其中 \(N=\mathbb C\setminus(H_d\cup I_d)\)。上面的动力学论证给出逐点的 \(B\cap H_d=\varnothing\)。两者合起来恰好是 **\(B\setminus I_d\subset N\)**：一个边界点若不无限重整化，就只能落在 ALS 的例外集中。不能固定任意一个边界点后对它直接使用“几乎处处”，也不能把包含号改成 \(B\subset I_d\)。对任意 \(S\subset B\)，因 \(S\setminus I_d\) 为零集，单调性与次可加性给出 \(\lambda(S\cap I_d)\le\lambda(S)\le\lambda(S\cap I_d)+0\)。既不用做无穷测度的减法，也不需要先给 \(I_d\) 证明一个 Borel 性质。文件中的 `measure_congr` 实现的就是这个零集修改论证。

**未证部分**
第 1101–1105 行说明了第 6.3 定理在证明中的用途：重整化归约后，处理几乎每个**不可重整化**参数的正则性。有限次重整化有最后一次，可以归约到不可重整化情形；无限塔没有这样一层。第 1109 行从 \(c_0\in S\) 出发，第 1115 行要压低的是 \(S\) 在相应参数块中的相对面积。没有一行把这个估计的适用对象换成了 \(B\cap I_d\)。同样，第 1.4 定理的“不可重整化且所有不动点排斥”也不是无限重整化参数满足的前提。因而不能把某些返回域的孔隙、\(\gamma_n\to1\) 或模数趋于无穷直接记作无限塔参数的面积损失。即使在一个嵌套模型中证明每层保留比例都严格小于 \(1\)，若没有损失量的控制，层层保留比例的乘积也未必为零。
有一个简单检验，能看清这个缺口不是措辞问题。在平面取 \(M=K\times[0,1]\)，其中 \(K\subset[0,1]\) 是正长度的闭无处稠密集。则 \(B=M\) 且 \(\lambda(B)>0\)。令 \(H=\mathbb C\setminus M,\ I=M\)，此时每一点都属于 \(H\cup I\)，\(H\) 甚至开且稠密，并完全避开边界；但是 \(\lambda(B)=\lambda(B\cap I)>0\)。这不是多项式反例，只说明文件的两个输入在逻辑上不能决定共同面积的值。若要闭合 H2，必须再使用无限重整化**参数**的性质。证明整个 \(I_d\) 零面积当然够，但比这里需要的更强。

**下一步判据**
我会把接下来的目标定为**排除边界的面积密度为 \(1\) 的点**，而不是照搬第 1.4 定理去排除 \(M_d\) 的密度点。具体地，置 \(q_B(c,r)=\lambda(D(c,r)\cap B)/\lambda(D(c,r))\)。有严格等价式：\(\lambda(B)>0\ \Longleftrightarrow\ \exists c\in B\cap I_d,\ \lim_{r\downarrow0}q_B(c,r)=1\)。正向：\(B\) 闭，Lebesgue 密度定理说明它的非密度点在 \(B\) 中仅占零面积；再删去零集 \(B\setminus I_d\)，正面积集合不会被删空。反向：若有这样一个点，某个正半径圆盘内 \(B\) 已占正面积。由局部面积等式，每个圆盘内把分子中的 \(B\) 换成 \(B\cap I_d\)，数值也不变。这一判据是纸面结论，未声称上述 Lean 文件已形式化密度定理。
因此，一个足够具体的估计是：对每个 \(c\in B\cap I_d\)，找到 \(\eta(c)>0\) 和 \(r_j\downarrow0\)，使 \(\lambda(D(c,r_j)\setminus B)\ge\eta(c)\lambda(D(c,r_j))\)。不必所有参数共用一个 \(\eta\)，也不必在每个尺度都成立。关键区别在于：**缺掉的是边界，不必缺掉整个 \(M_d\)**。例如，若能在这些参数圆盘内找到半径至少为 \(\varepsilon(c)r_j\) 的陷获参数盘，那么即使那些盘全在 \(M_d\) 内，也已给出 \(\eta(c)=\varepsilon(c)^2\)。逃逸参数盘同样有效。上面的陷获判据只证明了给定吸引参数附近有一个开邻域，没有证明这样的邻域在无限重整化点附近占可控的面积比例。这就是它能帮助 H2 的位置，也是它目前停下的位置。
H2 包含 \(d=2\)，闭合它就会回答通常的 Mandelbrot 集边界平面面积问题；满 Hausdorff 维数不决定这个面积。本轮不提交 `OMA.solution`。请编译上面的文件并回传 `#print axioms MultibrotR1H2.main` 或首错；文字归档只需再取 [als.txt](/workspace/gpt/sources/als.txt) 第 1–118 行以核对次数约定，暂不需要继续抓第 6.3 定理的证明后半段。

```decision
{"verdict":"H2 严格归约，未闭合","closes_problem":false,"als_reduces_to":"对每个固定 d≥2，证明 vol(∂M_d ∩ I_d)=0","proved_new":"边界子集的局部面积归约；边界密度为 1 的点的等价判据（纸面）","remaining_gap":"无限重整化参数在边界上的平面面积估计","need_from_runner":"编译归约文件并回传公理或首错；补 ALS 第 1–118 行的次数设定","lean_artifacts":"multibrot_r1_h2_reduction.lean，待编译验收"}
```

#### mandelbrot_h2_continue.answer.md

我先检验能否从参数平面的重整化几何得到面积估计。关键是分清两件事：小 Multibrot 副本本身是否缩小，以及它里面离开大集合边界的开集是否也按可控比例缩放。只有后者能直接用上已验收的密度判据。对长而细的吸引分支，内切圆可能严重低估它的面积。我在检验一条全局路线：按分支的实际面积给参数中心分配半径，再用面积可和性排除无限次逼近。这样不要求每次重整化都有统一形状的参数盘。找到一个能无条件排除的参数子集：有无穷多个周期 \(n\) 的轨道，其乘子模以足够快的显式速率贴近 1。用实切片上的多项式估计可以给这个集合做面积上界；卫星重整化里，若母周期的外射线分母很大，PLY 乘子不等式恰好给出这种贴近。现在要核准次数和速率，因为它们决定到底排除了哪些塔。次数核准后，不必直接估一个双变量结式的次水平集。周期恰为 \(n\) 的乘子在结式里至少出现 \(n\) 次；先用这个重数把参数放进中性轨道曲线的细邻域，再估邻域面积，得到的分母阈值比直接切片小。它仍然只覆盖增长极快的卫星分母。现在有两个能分开验收的结论：中性周期曲线的指数细邻域具有可和的面积上界；乘子极接近单位圆的参数会落入这个邻域。Lean scratch 只写第二步里的有限乘积定位引理，结式次数、面积估计和 PLY 都会明确标为纸面部分。```decision
{"verdict":"PARTIAL","closes_problem":false,"advance":"纸面证明了一个显式的参数零测子集：有无穷多个精确周期的乘子模极快趋近 1 的参数。结合 PLY 不等式，可排除实际外射线分母超过下述阈值无穷多次的卫星塔。","remaining_gap":"一般无限重整化塔不必有这样的近中性周期，剩余塔的参数面积估计仍未得到。","score_68_chance":"低","score_rule_note":"H2 单独不产生 68 分；原题整棵树闭合且证明验收、合并后才计分。","lean_artifacts":"multibrot_r1_neutral_window.lean，检查 MultibrotR1Neutral.rootWindow；这是独立 scratch，仅实现根定位步骤，尚待 runner 编译。","reason":"零测估计来自中性周期参数曲线的交点计数，不需要假定小 Multibrot 副本具有统一形状。"}
```

```lean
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
```

**参数零测估计。** 固定 \(d\ge2\)。对 \(n\ge1\) 记 \(D=d^n,\ b=(d-1)d^{n-1},\ m=nb,\ \epsilon_n=d^{-4nb}\)。令 \(E_n\) 为 \(|c|\le2\) 中存在**精确周期** \(n\) 的轨道、其乘子 \(\rho\) 满足 \(\big||\rho|-1\big|\le\epsilon_n\) 的参数。则 \(\sum_n\operatorname{area}(E_n)<\infty\)，所以 \(\operatorname{area}(\limsup E_n)=0\)。以下是纸面证明。

1. 令 \(F=f_c^n\)，用重数列出 \(F(z)=z\) 的 \(D\) 个根及其乘子 \(\rho_i=F'(z_i)\)。结式 \(P(c,t)=\prod_i(t-\rho_i)\) 是多项式。对固定 \(t\)，它关于 \(c\) 的次数为 \(m\)，首项系数的模为 \(d^{nD}\)。理由是当 \(|c|\to\infty\) 时，周期轨道上的最大模 \(M\) 满足 \(M^d\le |c|+M\)，故每个轨道点都满足 \(|z_i|^d=|-c+f_c(z_i)|\sim|c|\)。代入乘子乘积即得首项增长率。
2. 设 \(N_n=\{a:\exists |t|=1,\ P(a,t)=0\}\)。若 \(c\in E_n\)，取 \(t=\rho/|\rho|\)。**同一乘子至少出现 \(n\) 次**，而 \(|c|\le2\) 时所有周期点的模至多为 2，故 \(|P(c,t)|\le\epsilon_n^n(1+(d2^{d-1})^n)^{D-n}\)。再按 **\(c\) 变量**分解同一多项式，必有一个根 \(a\in N_n\) 到 \(c\) 的距离至多为 \((|P(c,t)|/d^{nD})^{1/m}\le C_d\epsilon_n^{1/b}=C_d d^{-4n}\)。这里可取 \(C_d=2^{d^2/(d-1)}\)。scratch 验证的正是比较这两种乘积分解的步骤。
3. 在半径 2 的盘中，\(N_n\) 的 \(r\)-邻域面积为 \(O(mD r+m r^2)\)，其中 \(0<r<1/4\)。具体地，在每条水平或竖直线上，\(\prod_{i,j}(1-\rho_i\overline{\rho_j})\) 是线参数的多项式：乘积对两组根分别对称。由第 1 步的无穷远增长率，其次数为 \(2mD\)，不恒为零。因此每条网格线与 \(N_n\) 至多有 \(2mD\) 个交点。在有界窗口铺边长 \(r\) 的方格，边界遇到 \(N_n\) 的格子有 \(O(mD/r)\) 个。其余遇到 \(N_n\) 的格子各自包含一个 \(P(\cdot,1)\) 的根：沿单位圆弧把 \(t\) 移到 1，固定次数、首项不消失的多项式的根可沿区间连续选取，且不能穿出该格。这类格子至多 \(m\) 个。加上相邻格即得面积界。
4. 代入 \(r=C_d d^{-4n}\)，对充分大的 \(n\) 得 \(\operatorname{area}(E_n)=O_d(n d^{-2n})\)。这给出所需的可和性，无须不同周期的事件独立。

**对 H2 的作用。** 若母周期为 \(n\) 的排斥轨道在首次返回下有一组被循环置换的 \(q\) 条着陆外射线，经典 Pommerenke–Levin–Yoccoz 乘子不等式给出 \(\log|\rho|\le 2n\log(d)/q\)。因此 \(q\ge 4n\log(d)/\epsilon_n\) 就迫使 \(c\in E_n\)。这里用的是**实际射线轨道**，没有把未经核实的重整化符号分母当作射线数。若边界有正面积，结合上一轮归约，仍能选到 \(B\cap I_d\) 的密度一点，但可要求它对所有充分大的 \(n\) 都避开 \(E_n\)。缓慢增长的无界分母、乃至没有此类卫星步的塔，均未被排除。

下一轮最有用的原文是 Levin 的 *Rigidity and non-local connectivity of Julia sets of some quadratic polynomials* 及修订中关于 `diameter of limbs` 的定理整段，尤其要保留对分子 \(p\) 的限制。若有直接的**参数**直径界，就可与第 3 步比较，跳过第 2 步中损失很大的 \(1/b\) 次方。

计分上，本轮不是 H2 的闭合证明；即使单独完成 H2，也要等原题整棵树闭合、GitHub Actions 验收且合并后，才产生原题的 68 分。

#### mandelbrot_h2_round2.answer.md

我先区分两个问题：一条 limb 的直径是否变小，以及同一父分支下所有候选 limb 的并集能否给出可和面积。后者需要把每个分母对应的分子数，或这些 limb 根点的位置，一起算进去。逐个分数求和有一个具体障碍：同一父分支在分母 \(q\) 处有 \(\varphi(q)\) 个角，直径平方的预算会出现发散的 \(\sum_q\varphi(q)/q^2\)。我在改用按父周期分组的覆盖：把根点放进同一条实代数曲线的邻域，一次估计这批 limb 的总面积。按周期分组后能给出显式预算：二次族所有周期 \(n\) 的 limb 根点都落在一条次数至多 \(n4^n\) 的实代数曲线上。这个次数界足以证明极大 \(|p|\) 或极大 \(q\) 的 limsup 为零面积；我会把 Lean 文件限定在从根点、直径和管状面积预算推出零测的那一步，和纸面的次数估计分开。可和条件现在是针对整个参数集的：同一周期下的所有合格父分支和角都能一起计入，且不要求不同层独立。剩余障碍也更清楚了，例如倍周期步 \(p/q=1/2\) 在任意高的父周期都不触发这两条直径界；要处理这种组合，仍缺父子参数块之间的相对面积或失真控制。```decision
{"verdict":"PARTIAL","closes_problem":false,
 "advance":"二次族得到一个纸面零测结论：按父周期合并所有合格 limb，不逐个分数求和。极大 |p| 的层，以及非原始父分支上极大 q 的层，其整层面积有显式可和上界。",
 "remaining_gap":"没有证明一般塔无穷多次进入这些层，也没有控制补集的相对参数面积。d>2 的根点代数估计可做，但没有从所给 Levin 定理得到 limb 到根点的距离界。",
 "score_68_chance":"低","h2_close_prob":"低",
 "score_rule_note":"按整树闭合、Actions 验收并 merge 的条件，本轮 scratch 不计为 68 分；最终拿分的主观估计低于 0.1%。",
 "lean_artifacts":"编译独立 scratch multibrot_r1_h2_limb_tube.lean，核验 MultibrotR1H2LimbTube.groupedLimsup。它只证明分组覆盖到零测的步骤，本轮未获编译回执。",
 "reason":"本轮结束时，即使 d=2 也不是只差形式化。以现有工具、不限轮次，H2 最终闭合的主观估计低于 1%；主要依据是两条直径界在合法的有界分母塔上都不给衰减。"}
```

```lean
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
```

**零测子类**
在二次参数平面，令 \(E_n\) 为所有父周期为 \(n\ge1\)、满足以下任一条件的实际 limb \(L(W,p/q)\) 的并：
\[
 |p|\ge16^n(n+1)^3,\qquad\text{或}\qquad W\text{ 非原始且 }q\ge32^n(n+1)^3.
\]
则平面外面积满足 **\(m_2^*(E_n)=O((n+1)^{-2})\)**，因而 \(m_2^*(\limsup_n E_n)=0\)。阈值是充分条件，不是必要条件。证明如下。

1. **直接用参数直径。** 令 \(r_n=\max(A,\widetilde A)/(4^n(n+1)^3)\)。由 Theorem 5、6，每个合格 limb 的直径至多 \(r_n\)，故它包含在以自身根点为心的闭 \(r_n\)-盘内，根点在 limb 的闭包中就足够。这一步确实消除了 \(1/b\) 次方损失，但只对已知属于该 limb 的参数有效。不能直接把这些盘逐个求和：仅 Theorem 6 的直径平方预算就在固定 \(W\) 上出现 \(\sum_q\varphi(q)/q^2=\infty\)（取素数 \(q\) 已发散）。发散的是预算，不是实际面积。
2. **合并根点。** 写 \(F=f_c^{\circ n}\)、\(m=d^n\)，令 \(P(c,\lambda)=\operatorname{Res}_z(F(z)-z,\lambda-F'(z))\)。它是关于 \(\lambda\) 的 \(m\) 次首一多项式。周期轨道最大模 \(R\) 满足 \(R^d\le R+|c|\)，乘子模至多 \((dR^{d-1})^n\)。由乘子的基本对称式，\(\lambda^{m-k}\) 的系数随 \(|c|\) 的增长为 \(O_{d,n}((1+|c|)^{kn(d-1)/d})\)，故其关于 \(c\) 的次数至多 \(kn(d-1)/d\)。
   所有中性根点都满足 \(H(x,y)=\Re\operatorname{Res}_\lambda(P(c,\lambda),\lambda^mP(\bar c,1/\lambda))=0\)，其中 \(c=x+iy\)：单位乘子是两个多项式的公共根。这个实多项式不恒零，因为在充分大的正实 \(c\) 处，每个周期点的模都大于 \(1\)（否则下一点的模至少为 \(c-1>R\)），故所有乘子在单位圆外，倒数在圆内，该处结式实且非零。由 \(2m\) 阶结式行列式，\(\deg H\le 2nm^2(d-1)/d\)；**二次族只需 \(D_n=n4^n\)**。
3. **整层只付一次管状面积。** 固定圆盘中，次数至多 \(D\) 的非零实平面曲线的 \(r\)-邻域面积是 \(O(Dr+D^2r^2)\)，\(0<r\le1\)。简证：去重因子并作一般位置旋转、平移网格。边长 \(r\) 的网格线上共有 \(O(D/r)\) 个曲线交点。含零点但边界不碰曲线的格子，其内零集的最右点满足 \(H=H_y=0\)；旋转保证无公共因子，故 Bézout 给出至多 \(D(D-1)\) 个这样的格子。把命中的格子扩张常数层即覆盖管邻域。取 \(K_n=Z(H)\cap\{|c|\le2\}\)，它包含所有二次族的这些根点。因 \(D_nr_n=O((n+1)^{-2})\)，整层预算可和，无需各层独立。

**剩余缺口**
新结论不要求原参数有近中性周期，用的是**附近根参数**的中性周期。这解决了合格层的求和问题，但没有解决上一轮的覆盖问题。例如连续倍周期步始终是 \(p/q=1/2\)；即使 \(q\to\infty\)，也未必比 \(8^n\) 大。原始父分支上 \(p\) 小而 \(q\) 大时不能调用 Theorem 6；一般原始重整化也没有给出上述合格 limb 的无穷多次归属。这些例子说明界不够用，不说明补集有正面积。

H2 没有据此降到 \(d=2\)：通常的含临界点的 unicritical 直化保留临界局部次数 \(d\)。上面的代数管界虽适用于 \(d>2\)，式 (8) 却不是参数平面的距离界。下一步最有价值的输入是**补集上父子参数块的相对面积估计**：例如对分层不交的参数块，若第 \(k\) 层子块总面积至多占父块的 \(1-\eta_k\)，且 \(\sum_k\eta_k=\infty\)，才可用面积乘积消掉剩余塔。仅推广 \(8^n/q\) 的常数不会解决这一点。

### 6.3 GPT 自己识别的核心障碍（blockers 全文）

这里要分清两个问题：面积递推能否保证下一次同链命中，以及命中后找出的根是否就是那条链的中心。四角反例限制的是前一种推理，不能直接用来判定真实参数族的结论为假。```decision
{"status":"PARTIAL","closes_problem":false}
```

**核心判断：最先卡住的是 D，另一个实质障碍是 B，而且两者必须对同一批命中成立。** 第九轮解决了“给定各轮条件损失，怎样推出零测”，没有解决“真实参数族每轮究竟损失多少”。即使补出一个面积下界，如果计数的命中在原参数平面上离正确中心太远，该下界仍不能用于原题。

记 \(T=E\cap R\)。以下把五项分别陈述，但不把它们说成五个逻辑独立的猜想：D 是取得 A 的一条路，E 的距离部分与 B 共用一个估计。摘要未给出短命中半径和 \(G\) 的完整定义，以下沿用原门槛，不另造常数。分类中的 **(a?)** 表示“我没有能核对适用条件的现成数学定理”，不表示已确认是学界公开难题。

**A．几乎处处有无穷次相容短命中。** 记 \(h_{n^-}(c)\) 为第 \(n\) 批前实际保留的成功历史，\(u\succ h\) 表示保留全部旧标记的真延伸，\(S_{n,u}\) 表示在适用分支 \(u\) 上达到**模型坐标**的短命中门槛。需要有一套固定的可测选支规则，使
\[
U_n=\{c\in T:\exists u\succ h_{n^-}(c),\ c\in S_{n,u}\},
\qquad \mu\!\left(T\setminus\limsup_n U_n\right)=0 .
\]
意思是：无论已经走到哪一批，几乎每个目标参数以后还会有下一次可接上的命中。无穷次回归不够，因为可能全是长返回；无穷次短命中也未必够，因为可能每次都在另一条分支上。周期 \(2/3/4\) 的覆盖描述了候选中心，没有给出访问频率。**分类：(a?)；若 D 成立，从 D 到 A 的测度推理才是 (d)。**

**B．逆直化后的距离达到指定尺度。** 设 \(\psi_u\) 为该支的逆直化，\(a_u\) 为模型中的指定中心，\(w=\psi_u^{-1}(c)\)，\(\rho_{n,u}\) 为 A 实际计入的命中半径。在适用点上要有
\[
|w-a_u|\le \rho_{n,u}\quad\Longrightarrow\quad
|\psi_u(w)-\psi_u(a_u)|\le 1/P_n .
\]
逐支连续只保证“给定 \(1/P_n\)，存在某个足够小的半径”；它不保证**已用于统计的** \(\rho_{n,u}\) 足够小。单中心的 jet 也没有给出随深度变化的有效邻域和畸变常数。即便得到 \(C/P_n\)，若 \(C>1\)，仍要说明怎样吸收该常数而不破坏 D。**分类：只凭定性直化硬推，属 (c)；真实族上的定量界属 (a?)。** 若已有适用于这些分支的归一化、模数和畸变界，把它们形式化才主要是 (b)。

**C．聚点是目标参数，且中心属于同一条链。** 写 \(z_u=\psi_u(a_u)\)。所需结论是：对几乎每个待处理的 \(c\)，有实际选中的成功子列满足
\[
n_j\uparrow\infty,\qquad c\in S_{n_j,u_j},\qquad
u_{j+1}\succ u_j,\qquad z_{u_j}\longrightarrow c .
\]
这里有两个不能互换的结论：“中心序列有某个聚点”没有指定聚点是 \(c\)；“\(c\) 附近有无穷多个中心”没有指定它们能连成一条链。**分类：若 A 中的前缀确实对应真实的有标记分支，且沿成功链已知 \(P_{n_j}\to\infty\)，则由 B 取得收敛属于 (d)。** 若每层独立换枝，则推断属 (c)。第八轮的尺度引理以同链聚点为前提，不能用它倒过来证明这个前提。

**D．把长返回留在分母里，仍有足够的条件损失。** 一个精确的充分版本是：在有限面积的参数区域内，对每个起始批次 \(m\)，令 \(K_{m,n}=T\setminus\bigcup_{m\le k<n}U_k\) 为从 \(m\) 起至第 \(n\) 批前尚未成功的参数。要从真实动力学估出
\[
\mu(K_{m,n}\cap U_n)\ge\eta_{m,n}\mu(K_{m,n}),\qquad
0\le\eta_{m,n}\le1,\qquad \prod_{n\ge m}(1-\eta_{m,n})=0 .
\]
不要求各轮独立，也不要求统一正常数；例如每条尾段上损失下界之和发散就够。关键是分母包括长返回、暂时没有适用短支的参数。只在“已经短返回”的子盒中算出高比例，可能对整个幸存集只删掉极小面积。逃逸层引理下界针对的是逃逸层，不自动是同链命中集；\(23/24\) 是指定覆盖重数口径下的权重和，也不能读成每批至少命中 \(1/24\) 的参数。

**分类：真实参数族的下界是 (a?)；从无速率接近直接推零测属于 (c)。** 四角反例正好划出界线：每层确实都挖掉面积，但损失可求和，最后仍留正面积。它否定的是这一步一般推理，**不是**对原参数族或原题的反例。

**E．方程根是这一支的中心。** 若第 \(n\) 批在分支 \(u\) 上实际计入的根为 \(r_{n,u}\)，对应临界方程为 \(F_q=0\)，需要的是
\[
F_q(r_{n,u})=0,\qquad r_{n,u}=z_u,\qquad |c-r_{n,u}|\le 1/P_n .
\]
\(F_q=F_bH_q\) 能说明根集怎样覆盖，却不能点名哪一个根属于当前拷贝。旧周期的根可能仍在方程里；即使排除了旧周期，周期相同也不等于分支相同。可补的具体事实是：有标记直化把模型中心送到指定临界周期中心，而批次选根规则恰好隔离出它。**分类：有隔离域和标记对应后，身份核对最有希望属 (b)/(d)；仅凭周期认根属 (c)。** 身份一旦成立，最后的距离就是 B，不应再算一次突破。

**致命依赖。** 对当前路线，D 加第九轮、并对每条尾段重启，才给 A；A 加 B、真实前缀一致性和尺度发散，才给 C。若面积统计原本数的是方程根，还须先用 E 确认它数的就是 \(U_n\)。最危险的错接是**用宽窗口证明 D，再用窄窗口证明 B**：两条估计各自正确，也不能拼成结论。D 不是所有可能证明的必要条件，直接证明 A 可以绕开它；但没有 D 或其替代，当前路线连“几乎处处”都得不到。取得合格中心链后，最后仍须按 \(G\) 的原定义核对它足以入 \(G\)，或其未入 \(G\) 的部分为零测。

**现实评估。** 不改题目，最值得单独拿下的是 **E 的标记身份**；C 在前提核实后也不是深障碍。真正缺的新输入是两类：一是对所用逆支有效的参数几何与畸变控制；二是能把长返回尾量和短返回子盒的面积，转成**同一幸存集**上不可求和损失的估计。它们必须对原题的参数范围有效，不能把“只看有良好先验界的分支”加成新假设，却不处理其余参数。这里的“新”是相对九轮成果而言，我没有依据断言必须发明学界全新的理论。

我的主观判断：**沿现有框架，在有限后续轮次内取得这道 68 分题的完整可验水平证明，概率低于 5%。** 这不是对命题真假的概率判断。压低评估的原因不是 Lean 工作量，而是目前还没有一套具体命中窗口，能同时交出 B 的物理尺度和 D 的真实面积下界。

### 6.4 双纤维间距与扩大窗（attack3 全文）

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

---

## 7. 当前状态与核心缺口（精确）

- **已机器验收**：H1（n≤1）、H2 严格归约、rootWindow、limb-tube，四个 Lean 文件公理干净。
- **H2 归约后的问题**：对固定 d≥2，证明 `vol(∂M_d ∩ I_d)=0`（I_d=ALS 无限重整化参数）。
- **密度判据**（h2_als 纸面）：`λ(B)>0 ⟺ ∃ c∈B∩I_d, lim_{r↓0} vol(D(c,r)∩B)/vol(D(c,r))=1`，B=∂M_d。
- **GPT 两条最新路线的缺口**（h2_continue / h2_round2）：
  - 中性周期零测只覆盖「乘子极快趋近 1」或「卫星分母极大」的塔；一般塔没有这样的近中性周期。
  - limb 直径界（Levin Thm5/6）在**有界分母塔**上不给衰减：连续倍周期 `p/q=1/2` 在任意高父周期都不触发；原始父分支上 p 小 q 大不能调用 Thm6。
  - 两条路线都**没有证明一般塔无穷多次进入这些零测层**，也没有**补集上父子参数块的相对面积/失真控制**。
- **注意**：GPT 明确说过——即使证明整条 `I_d` 零面积也够，但比需要的更强；而 `M=K×[0,1]` 的例子说明仅凭 `htyp`+`hreg` 两个输入在逻辑上决定不了共同面积，必须用无限重整化**参数**的性质。
- **d>2 的额外障碍**：Levin 直径界只写 d=2；ALS 覆盖 d≥2 的几乎处处析取，但 unicritical 直化保留临界局部次数 d。

---

## 8. GPT 的诚实概率判断（供你独立参考，不要被它锚定）

- H2 最终闭合（现有工具、不限轮次）：**低于 1%**。
- 68 分到手（整树闭合 + Actions 验收 + merge）：**低于 0.1%**。
- 依据：两条直径界在合法有界分母塔上都不给衰减；核心缺的是父子参数块相对面积估计，推广常数无用。
- GPT 从 35 轮前就一直诚实标注 `closes_problem=false`，主动用「四角反例」（每层挖可求和窄缝仍留正面积）修正自己的结论。**这是可信的作风，但也可能意味着框架真的到了瓶颈——请独立判断，不要默认沿同一条路走。**

---

## 9. 你的任务（独立第二意见）

1. **独立判断**：现有框架（标记根/窄窗/调和和、中性周期零测、limb 直径分组覆盖）是否真的到瓶颈？如果是，缺的那一块（父子参数块相对面积估计 / 无限重整化参数性质）能否用**不同机制**补上？
2. **鼓励尝试真正不同的路线**，例如（不限这些）：
   - **证伪路线**：是否存在某个 d≥2 的 Multibrot 边界正面积？Hausdorff 维数=2 不推出正面积，但值得独立核查。找到反例同样拿 68 分（`OMA.disproof`）。
   - 从 ALS / Lyubich 的 parapuzzle 找**直接的参数平面直径/面积界**，绕开动力→参数的转移。
   - 全新的测度论机制：把「无限重整化参数在边界上的面积」转化为某个可估计的量（如外部光线、Böttcher 坐标的某种边界正则性）。
3. 若能在 Lean 落地某个小步，写独立 scratch（`import Mathlib`），注明 runner 该编译哪个文件哪个定理；**不要冒充 OMA.solution 主证明**。
4. 结尾 decision JSON：
```json
{"verdict":"SOLVED|CLOSED_MAJOR|ADVANCED|PARTIAL|NO_PROGRESS","closes_problem":true/false,"independent_angle":"你用的是什么不同角度","advance":"真正推进了什么","remaining_gap":"还差什么","score_68_chance":"高/中/低","h2_close_prob":"高/中/低","lean_artifacts":"runner 该编译什么","reason":"..."}
```

---

## 10. 需要 runner 做什么，直接说

- 编译你给的 Lean scratch，回传公理或首错。
- 抓原文（ALS / Levin / Lyubich / Levin–van Strien / Milnor 等任何你点名的）。
- 归档、推送到私有仓库、开 PR。
- 你只管数学与代码，并把需要runner做的事写清楚。
