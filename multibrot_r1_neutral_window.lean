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
