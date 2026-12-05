```decision
{
  "verdict": "PARTIAL",
  "advance": "从每轮退出失败集的真实参数面积下界，推出同一初始域上尾部失败面积的有限乘积上界，不要求各轮独立。",
  "closes_problem": false,
  "score_68_chance": "低",
  "lean_artifacts": "theorem main：对有限初始测度的递减可测失败集列，证明从第 N 轮起的失败集并集满足乘积界。",
  "reason": "计入长返回后，尚未证明真实参数面积满足所需的命中下界；成功批次的临界方程根也尚未被确认为逆直化选定中心，并满足距离界 1/P_n。"
}
```

```lean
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
```

取 \(D=F(0)\)。`hhit` 直接比较面积，不除以 \(\nu(F_j)\)，因此也覆盖零测失败集。由 \(1-p_j\le e^{-p_j}\)，若另证 \(\sum_j p_j=\infty\)，乘积上界便趋于零。这里形式化的是有限乘积界；`hhit` 仍须在具体参数族中证明。本轮未运行 `lake build`。