import Mathlib

theorem main {X : Type*} [PseudoMetricSpace X] (a : ℕ → X) (r : ℕ → ℝ)
    (c : X) (hr : ∀ j, 0 ≤ r j)
    (he : ∀ j, dist (a j) (a (j + 1)) + r (j + 1) ≤ r j)
    (hc : ∀ (j : ℕ) (e : ℝ), 0 < e → ∃ k : ℕ, dist (a (j + k)) c < e)
    (n : ℕ) : dist (a n) c ≤ r n := by
  have H (k : ℕ) : dist (a n) (a (n + k)) + r (n + k) ≤ r n := by
    induction k with
    | zero => simp
    | succ k ih =>
      change dist (a n) (a (n + k + 1)) + r (n + k + 1) ≤ r n
      linarith [he (n + k), dist_triangle (a n) (a (n + k)) (a (n + k + 1))]
  by_contra! h
  obtain ⟨k, hk⟩ := hc n _ (sub_pos.mpr h)
  linarith [H k, hr (n + k), dist_triangle (a n) (a (n + k)) c]
