import Mathlib

open MeasureTheory
open scoped ENNReal BigOperators

namespace MultibrotAreaScratch

theorem main (S : Set ℂ) (P : ℕ → Set ℂ) (q : ℕ → ℝ≥0∞)
    (cover : ∀ k, S ⊆ P k)
    (step : ∀ k, volume (P (k + 1)) ≤ volume (P k) * q k)
    (small : (⨅ k : ℕ, volume (P 0) * ∏ i ∈ Finset.range k, q i) = 0) :
    volume S = 0 := by
  have bound (k : ℕ) :
      volume (P k) ≤ volume (P 0) * ∏ i ∈ Finset.range k, q i := by
    induction k with
    | zero => simp
    | succ k ih =>
      refine (step k).trans ?_
      rw [Finset.prod_range_succ, ← mul_assoc]
      gcongr <;> exact ih
  refine le_antisymm ?_ bot_le
  rw [← small]
  exact le_iInf fun k => (measure_mono (cover k)).trans (bound k)

end MultibrotAreaScratch
