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

#print axioms MultibrotR1H2LimbTube.groupedLimsup
