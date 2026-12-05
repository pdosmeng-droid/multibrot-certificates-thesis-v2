import Mathlib
open scoped BigOperators
namespace ReturnBox

/-- `orbit_error` 对应正文在映射次数为二时的返回估计。参数 `d : ℕ → ℂ` 表示沿轨道的切向量序列，
假设 `hs` 给出递推 \(d_{j+1}=2a_jd_j\)，其中 \(2a_j\) 是二次映射在 \(a_j\) 处对动力变量的导数。
若映射次数记为 \(d\)，推广时相应的导数因子为 \(d a_j^{d-1}\)。 -/
theorem orbit_error {n : ℕ} (a d w b : ℕ → ℂ) (A δ : ℂ) (L R : ℝ)
    (hA : A ≠ 0) (hd : ∀ j ≤ n, d j ≠ 0)
    (hs : ∀ j < n, d (j+1) = 2 * a j * d j)
    (hw : ∀ j < n, w (j+1) = 2 * a j * w j + δ + w j ^ 2)
    (h0 : A^2 * w 0 / d 0 = b 0)
    (hb : ∀ j < n, b (j+1) = b j + A^2 * δ / d (j+1))
    (hL : ∀ j < n, ‖b j‖ ≤ L)
    (hE : (∑ j ∈ Finset.range n, ‖d j ^ 2 / (A^2 * d (j+1))‖ * (L+R)^2) ≤ R) :
    ‖A^2 * w n / d n - b n‖ ≤ R := by
  let x (j : ℕ) := A^2 * w j / d j
  let q (j : ℕ) := d j ^ 2 / (A^2 * d (j+1))
  let E (j : ℕ) := ∑ k ∈ Finset.range j, ‖q k‖ * (L+R)^2
  have cap (j : ℕ) (hj : j ≤ n) : E j ≤ R := by
    refine le_trans (b := E n) ?_ hE
    apply Finset.sum_le_sum_of_subset_of_nonneg
    · intro k hk
      exact Finset.mem_range.mpr (lt_of_lt_of_le (Finset.mem_range.mp hk) hj)
    · intro k _ _; exact mul_nonneg (norm_nonneg _) (sq_nonneg _)
  have B (j : ℕ) : j ≤ n → ‖x j - b j‖ ≤ E j := by
    induction j with
    | zero => simp [x, h0, E]
    | succ j ih =>
      intro hj
      have h : j < n := hj
      have he := ih h.le
      have hx : ‖x j‖ ≤ L+R := calc
        ‖x j‖ = ‖x j - b j + b j‖ := by rw [sub_add_cancel]
        _ ≤ _ := norm_add_le _ _
        _ ≤ _ := by linarith only [he, cap j h.le, hL j h]
      have step : x (j+1) - b (j+1) = x j - b j + q j * x j^2 := by
        dsimp only [x, q]
        rw [hw j h, hb j h]
        field_simp [hA, hd j h.le, hd (j+1) hj] <;> rw [hs j h] <;> ring
      calc
        ‖x (j+1) - b (j+1)‖ ≤ ‖x j - b j‖ + ‖q j * x j^2‖ := by
          rw [step]; exact norm_add_le _ _
        _ ≤ E j + ‖q j‖ * (L+R)^2 := by
          rw [norm_mul, norm_pow]
          exact add_le_add he (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hx 2) (norm_nonneg _))
        _ = E (j+1) := by simp [E, Finset.sum_range_succ]
  exact (B n le_rfl).trans (cap n le_rfl)
end ReturnBox
