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
