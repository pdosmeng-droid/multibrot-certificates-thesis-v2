import Mathlib

namespace MultibrotProbe

noncomputable def z (c : ℂ) : ℕ → ℂ
  | 0 => 0
  | k + 1 => (z c k)^2 + c

/-- `orbit_tube` 对应正文在映射次数 `d = 2` 时的轨道管估计。`z` 按
\(z\mapsto z^2+c\) 迭代。推广到一般次数时，须按 \(z\mapsto z^d+c\) 重新核验轨道管估计。 -/
theorem orbit_tube (c h : ℂ) (s : ℝ) (b : ℕ → ℝ)
    (hs : 0 ≤ s) (hd : ‖c - h‖ ≤ s) (hb : ∀ k, 0 ≤ b k)
    (hn : ∀ k, b (k+1) = 2 * ‖z h k‖ * b k + 1)
    (hq : ∀ k, 4*s*(b k)^2 ≤ 1) :
    ∀ k, ‖z c k - z h k‖ ≤ 2*s*b k := by
  intro k
  induction k with
  | zero => simpa [z] using mul_nonneg (show 0 ≤ 2*s by positivity) (hb 0)
  | succ k ih =>
    let u := z c k - z h k
    have hu : ‖u‖ ≤ 2*s*b k := ih
    have hk := hb k
    have H : ‖u + z h k + z h k‖ ≤ 2*s*b k + ‖z h k‖ + ‖z h k‖ := by
      linarith [norm_add_le u (z h k), norm_add_le (u + z h k) (z h k)]
    have E : z c (k+1) - z h (k+1) = (u + z h k + z h k)*u + (c-h) := by
      simp only [z, u]; ring
    rw [E]
    calc
      _ ≤ ‖(u + z h k + z h k)*u‖ + ‖c-h‖ := norm_add_le _ _
      _ ≤ (2*s*b k + ‖z h k‖ + ‖z h k‖)*(2*s*b k)+s := by
        rw [norm_mul]
        exact add_le_add (mul_le_mul H hu (norm_nonneg u) (by positivity)) hd
      _ ≤ _ := by rw [hn k]; nlinarith [mul_le_mul_of_nonneg_left (hq k) hs]

end MultibrotProbe
