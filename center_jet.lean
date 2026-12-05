import Mathlib

/-!
## Lean 声明与正文命题的次数对应

正文中的命题只有在 Lean 声明覆盖相应映射次数且其余假设均满足时，才记为已形式化。
对所有 `d ≥ 2` 陈述的命题，若引用 `center_jet.lean`、`orbit_tube.lean`、
`return_box.lean`、`short_return_cover.lean` 的相应声明或 `tower_weight.lean` 的动力学应用，
形式化范围注明为“Lean 已核验 `d = 2` 的相应情形”。
`escape_layers.lean` 中对 `d ≥ 2` 量化的声明覆盖其逃逸层结论，
`multibrot_r1_h1.lean` 中对 `d ≥ 2` 量化的声明覆盖其 `r = 1, h = 1` 情形。

本文件的 `P c n` 对应正文的 \(F_n(c)\)。迭代次数 `n` 可变，映射次数固定为二。
`step_prod` 逐步使用平方差公式，`return_prod` 将所得乘积按长度 `p` 分块，两式对任意交换环成立。
推广到一般次数时，单步差分因子应由恒等式
\(x^d-y^d=(x-y)\sum_{i=0}^{d-1}x^{d-1-i}y^i\) 给出。
-/

open scoped BigOperators
namespace MultibrotCenterJet

variable {R : Type*} [CommRing R]

def P (c : R) : ℕ → R
  | 0 => 0
  | n + 1 => (P c n) ^ 2 + c

theorem step_prod (c : R) (a b m : ℕ) :
    P c (a + m) - P c (b + m) = (P c a - P c b) *
      ∏ j ∈ Finset.range m, (P c (a + j) + P c (b + j)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.prod_range_succ, ← mul_assoc, ← ih]
    change P c (a + m) ^ 2 + c - (P c (b + m) ^ 2 + c) =
      (P c (a + m) - P c (b + m)) * (P c (a + m) + P c (b + m))
    ring

theorem return_prod (c : R) (p k : ℕ) :
    P c ((k + 1) * p) - P c (k * p) = P c p *
      ∏ i ∈ Finset.range k, ∏ j ∈ Finset.range p,
        (P c ((i + 1) * p + j) + P c (i * p + j)) := by
  induction k with
  | zero => simp [P]
  | succ k ih =>
    rw [Finset.prod_range_succ, ← mul_assoc, ← ih]
    simpa only [Nat.succ_eq_add_one, Nat.add_mul, one_mul] using
      (step_prod c ((k + 1) * p) (k * p) p)

end MultibrotCenterJet
