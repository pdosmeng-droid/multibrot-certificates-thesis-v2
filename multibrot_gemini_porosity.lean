import Mathlib

/-!
Workstream A 独立局部引理（仅作方法归档，非 OMA 主问题完整证明）。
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
