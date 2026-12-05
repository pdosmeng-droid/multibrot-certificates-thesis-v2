import Mathlib
open Polynomial

/-- `srF` 按 \(z\mapsto z^2+c\) 迭代。使用 `srF` 的 `main` 对应正文在映射次数 `d = 2` 时的
短返回覆盖结论，其中 `q` 取 2、3 或 4。推广到一般次数时，须按 \(z\mapsto z^d+c\) 重新核验覆盖结论。 -/
noncomputable def srF (c : ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => srF c n ^ 2 + c

def srB (q : ℕ) := if q = 4 then 2 else 1
def srD (q : ℕ) := if q = 2 then 1 else if q = 3 then 3 else 6
noncomputable def srH (q : ℕ) : ℂ[X] :=
  let A : ℂ[X] := X^5 + X^4 + X^3
  if q = 2 then X + 1 else if q = 3 then X^3 + X^2 + X^2 + X + 1
  else X^6 + A + A + A + X^2 + X^2 + 1

private theorem srFar (s : Multiset ℂ) (c : ℂ) (r : ℝ) (hr : 0 ≤ r) :
    (∀ a ∈ s, r ≤ ‖c - a‖) →
      r ^ s.card ≤ ‖eval c ((s.map fun a => X - C a).prod)‖ := by
  induction s using Multiset.induction_on
  · simp
  · rename_i a t ih
    intro h
    simp only [Multiset.card_cons, pow_succ', Multiset.map_cons, Multiset.prod_cons,
      eval_mul, eval_sub, eval_X, eval_C, norm_mul]
    exact mul_le_mul (h a (by simp)) (ih (fun z hz => h z (by simp [hz])))
      (pow_nonneg hr _) (norm_nonneg _)

set_option maxHeartbeats 1200000 in
theorem main {q : ℕ} (hq : q = 2 ∨ q = 3 ∨ q = 4) :
    (∀ c, srF c q = srF c (srB q) * (srH q).eval c) ∧
    (srH q).roots.card = srD q ∧
    ∀ (c : ℂ) (r : ℝ), 0 ≤ r → ‖srF c q‖ < ‖srF c (srB q)‖ * r ^ srD q →
      ∃ a ∈ (srH q).roots, ‖c - a‖ < r := by
  classical
  have fac (c : ℂ) : srF c q = srF c (srB q) * (srH q).eval c := by
    rcases hq with rfl | rfl | rfl <;> norm_num [srF, srB, srH] <;> ring
  have hd : (srH q).natDegree = srD q := by
    rcases hq with rfl | rfl | rfl <;> norm_num [srH, srD] <;> compute_degree <;> norm_num
  have hm : (srH q).Monic := by
    change (srH q).coeff (srH q).natDegree = 1
    rw [hd]
    rcases hq with rfl | rfl | rfl <;>
      norm_num [srH, srD, coeff_add, coeff_X_pow, coeff_X, coeff_one]
  have hs : (srH q).Splits := by
    apply IsAlgClosed.splits
  have hc : (srH q).roots.card = (srH q).natDegree :=
    hs.natDegree_eq_card_roots.symm
  have hp : ((srH q).roots.map (fun a => X - C a)).prod = srH q :=
    prod_multiset_X_sub_C_of_monic_of_roots_card_eq hm hc
  refine ⟨fac, hc.trans hd, ?_⟩
  intro c r hr h
  by_contra! hfar
  have h' := srFar (srH q).roots c r hr hfar
  rw [hc, hd, hp] at h'
  rw [fac c, norm_mul] at h
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left h' (norm_nonneg _))) h
