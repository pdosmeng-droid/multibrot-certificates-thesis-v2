代码会把动力学输入限定为单盘面积界和每步 `1、3、6` 个槽位的覆盖。整层面积界与无穷多次命中集的零测性都放在结论里，不要求不同地址的盘互不相交。```decision
{"verdict":"ADVANCED","advance":"在相对周期 2、3、4 的逐节点覆盖假设下，得到整层面积界 K r² (23/24)^n 和无穷多次命中集零测。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"一个证明文件，定理 main；此端未运行 lake build。","reason":"尚未证明核心差集中的几乎所有参数都满足接近指数或分支频率门槛。"}
```

```lean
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
          rw [← tsum_fintype]
          exact measure_iUnion_le _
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
```

1. **排除的是无穷多次命中指定半径盘的参数。** 固定根，令 \(P_n=\prod_{j=1}^n q_j\)。在 `cover` 下，对 \(q_j\in\{2,3,4\}\) 的全部地址，无穷多层落入某个半径 \(C/P_n\) 中心盘的参数构成零测集；各层不必选同一条地址。实际盘族对 \(C\) 单调，取正整数 \(C\) 的可数并即可允许任意有限常数。`cover` **假设**每个父节点用 \(1,3,6\) 个相应槽位就足够，并未从动力学证明中心数；`disk` 是单盘面积假设，平面面积取 \(K=\pi\)。引文中放宽到任意固定指数 \(s>0\) 的 \(C/P_n^s\) 是另一条频率判据：它用到命中层前缀中 \(\sum_{j:q_j\ne2}q_j=o(n)\)，若允许更大周期还要控制其分支数，不是这份 Lean 定理单凭 \(23/24\) 推出的。
2. **四角反例在定理之外。** 它在近乎折半的尺度上有四个子块，而非一个倍周期槽位。若缝的相对宽度为 \(\varepsilon_n\)，整层面积比是 \((1-\varepsilon_n)^2\to1\)；可求和窄缝使这些比值的乘积为正。它没有统一的 \(23/24\) 收缩，因而推翻的是“只要接近就零测”，不是带门槛的结论。
3. **子类有条件地缩小了，核心缺口没有无条件缩小。** 还缺的是把 \((E\cap R)\setminus G\) 中几乎所有参数纳入某个受控命中集的动力学证明。四角构造确认了仅靠慢接近不足，但它也不是该动力学差集正测的反例。