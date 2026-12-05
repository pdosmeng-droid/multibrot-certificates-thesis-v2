先核对上一轮权重里的算术，再区分两种计数：原族中精确周期的中心数，以及重整化父节点中的相对中心数。前者可以直接从临界轨道方程下手，但不能自动代替后者。权重的首项应是 \(1/2^2=1/4\)，所以 \(23/24\) 的结论成立。对覆盖还能多走一步：把短周期回归方程除去低周期因子后，剩下的多项式不只给出中心数上界，还能把小回归量转成到中心的距离估计。这个覆盖有一个不需要直化定理的版本：在标准二次族里，若 \(\lvert F_q(c)\rvert<\lvert F_b(c)\rvert r^d\)，就必有一个精确周期 \(q\) 的中心距 \(c\) 小于 \(r\)。这里 \(b=1,1,2\) 分别剔除低周期，\(d=1,3,6\)。还需分清的是，这个 \(r\) 属于标准参数平面，不是任意父塔的物理半径。还有一个可用的改进：这三个去低周期因子的根都是单根，所以在标准参数平面，距离实际上受回归比值的**一次方**控制。下面把 Lean 证明的有限盘覆盖和这个一次估计的数学证明分开标明；两者都不预设父塔直化坐标有统一的失真界。```decision
{"verdict":"ADVANCED","advance":"从标准二次族的临界轨道方程推出周期 2、3、4 的中心槽数和小回归盘覆盖；在该参数坐标中，到中心的距离还可由去低周期回归量线性控制。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"short_return_cover.lean，证明文件；本轮未在 runner 环境编译","reason":"模型中的覆盖不再是假设，但尚不能把它按 1/P_n 的物理半径搬回无穷多个父层，也没有目标集上的几乎处处命中结论。"}
```

```lean
import Mathlib
open Polynomial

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
  first | have hs : (srH q).Splits := by exact?
        | have hs : Splits (RingHom.id ℂ) (srH q) := by exact?
  have hc : (srH q).roots.card = (srH q).natDegree := by
    first | exact hs.natDegree_eq_card_roots.symm | exact? | symm; exact?
  have hp : ((srH q).roots.map (fun a => X - C a)).prod = srH q := by
    first | exact (hs.eq_prod_roots_of_monic hm).symm
          | exact prod_multiset_X_sub_C_of_monic_of_roots_card_eq hm hc
          | exact? | symm; exact?
  refine ⟨fac, hc.trans hd, ?_⟩
  intro c r hr h
  by_contra! hfar
  have h' := srFar (srH q).roots c r hr hfar
  rw [hc, hd, hp] at h'
  rw [fac c, norm_mul] at h
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left h' (norm_nonneg _))) h
```

1. **Lean 证明的覆盖。** 写 \(F_n(c)=f_c^n(0)\)。对 \(q=2,3,4\)，文件给出 \(F_q=F_bH_q\)，其中 \(b=1,1,2\)，\(H_q\) 首一、次数 \(d=1,3,6\)。只要 \(|F_q(c)|<|F_b(c)|r^d\)，就命中某个 \(H_q\) 根的半径 \(r\) 盘。这些根确是精确周期中心：周期必须整除 \(q\)，而在所有低周期候选点（\(F_b=0\)）直接代入均得 \(H_q=1\)。上一轮权重首项应为 **\(1/4\)**，故总和仍是 \(23/24\)。
2. **纸面上可把距离估计提高到一次。** \(F_q\) 是首一整系数多项式，故其根 \(a\) 是代数整数。若 \(F'_q(a)=0\)，由 \(F'_q=1+2F_{q-1}F'_{q-1}\) 得 \(-1/2\) 是代数整数，矛盾。因此 \(H_q\) 的根全是单根，Lean 中按重数的计数也就是不同中心数。选离 \(c\) 最近的根 \(a\)，对每个其他根 \(z\) 有 \(|c-z|\ge |a-z|/2\)。逐项相乘即得 \(\displaystyle |c-a|\le \frac{2^{d-1}}{|H'_q(a)|}\left|\frac{F_q(c)}{F_b(c)}\right|\)（\(F_b(c)\ne0\)）。前因子在这三个有限根集上有统一上界。
3. **就核心的几乎处处包含而言，没有实质变化。** 缩小的是模型端的缺口：现在有可检查的回归量，而不必直接假设靠近中心。对物理参数仍缺两件事：几乎每个目标参数有无穷多个适用的短相对周期层；在这些层上，逆直化坐标把上述命中距离送到至多 \(1/P_n\) 的物理距离。单射可以搬运中心数，却不给这个尺度估计。四角反例说明，仅用无速率的接近替代它，不足以推出零测。