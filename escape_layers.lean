import Mathlib
open scoped BigOperators
namespace MultibrotEscapeLayers

def P (d : ℕ) (w : ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => (P d w n) ^ d + w

theorem next_two (d m : ℕ) (hd : 2 ≤ d) (w : ℂ) (hw : ‖w‖ ≤ 3)
    (hm : ‖P d w m‖ ≤ 3) :
    ‖P d w (m + 1)‖ ≤ (3 : ℝ) ^ d + 3 ∧
    ((5 : ℝ) / 2 < ‖P d w (m + 1)‖ → 3 < ‖P d w (m + 2)‖) := by
  constructor
  · calc
      ‖P d w (m + 1)‖ ≤ ‖(P d w m) ^ d‖ + ‖w‖ := norm_add_le _ _
      _ ≤ _ := by rw [norm_pow]; exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) hm d) hw
  · intro hb
    have he : P d w (m + 2) - w = (P d w (m + 1)) ^ d := by
      change ((P d w (m + 1)) ^ d + w) - w = _
      abel
    have hn := norm_sub_le (P d w (m + 2)) w
    rw [he, norm_pow] at hn
    have hp : ‖P d w (m + 1)‖ ^ 2 ≤ ‖P d w (m + 1)‖ ^ d :=
      pow_le_pow_right₀ (by linarith : 1 ≤ ‖P d w (m + 1)‖) hd
    nlinarith only [hp, hn, hw, hb, sq_nonneg (‖P d w (m + 1)‖ - 5 / 2)]

theorem tail_bound (r x : ℕ → ℝ) (hr : Antitone r) (hx : ∀ j, 0 ≤ x j)
    (h : ∀ j, r j - r (j + 1) = r j * x j) (m k : ℕ) :
    r m - r (m + k) ≤ r m * ∑ j ∈ Finset.range k, x (m + j) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add]
    have ht := mul_le_mul_of_nonneg_right (hr (show m ≤ m + k by omega)) (hx (m + k))
    change r m - r ((m + k) + 1) ≤ _
    linarith only [ih, h (m + k), ht]

end MultibrotEscapeLayers
