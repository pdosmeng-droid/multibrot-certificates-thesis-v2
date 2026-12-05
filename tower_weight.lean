import Mathlib

open Filter MeasureTheory
open scoped BigOperators NNReal ENNReal

-- Slots 0, 1..3, 4..9 have relative periods 2, 3, 4 respectively.
-- `main` 的数值权重估计使用 `towerQ` 给定的子块数和覆盖假设中的半径比。
-- 在正文的动力学应用中，子块数 1、3、6 分别取自二次族精确周期 2、3、4 的中心数，故该应用标为 d = 2。
-- 将权重估计用于其他次数时，须验证该次数的子块数和半径比满足所用估计。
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
  exact ENNReal.tsum_le_tsum (fun n => B n v r)
