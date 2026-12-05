#!/usr/bin/env python3
"""把昨天到今天所有 GPT/runner 成果组装成一份给 Gemini 的完整交接简报。
Gemini 走 API，读不到本地文件，所有内容必须内嵌。"""
import glob, re, os
from pathlib import Path

G = Path("/workspace/gpt")
O = Path("/workspace/oma")
S = G / "sources"

def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""

def decisions():
    out = []
    for f in sorted(glob.glob(str(G / "*.answer.md"))):
        s = read(f)
        m = re.search(r"```decision\s*(.*?)```", s, re.S)
        if not m:
            continue
        j = re.sub(r"\s+", " ", m.group(1)).strip()
        base = os.path.basename(f)
        # 聚焦 Mandelbrot / 自动迭代；跳过其它题目
        if base.startswith("auto_r") or base.startswith("mandelbrot"):
            out.append(f"- **{base}**: {j}")
    return "\n".join(out)

parts = []
A = parts.append

A("""# 完整交接简报：Mandelbrot 边界零面积问题（68 分）

> 这是一份**完整历史交接**。你是被拉进来的第二解题通道（Gemini），另一通道（GPT）已攻坚两天。
> 你读不到本地文件系统——本简报已把所有必要的题目、文献、工具、结论、失败尝试**全部内嵌**。
> 你的任务：用**你自己的角度**尝试解决；若认为现有框架已到瓶颈，直说并换真正不同的机制。
> 学术诚信红线：没闭合就说没闭合，绝不虚报，绝不伪造 Lean 代码。

---

## 0. 分工与硬约束

- 分工：你负责分析、判断能否得分、写数学与 Lean；runner（我）只跑 `lake build` / `oma.sh check`、推文件、抓原文，**不做题**。
- Lean 4.33.1 + Mathlib；文件只用 `import Mathlib`。
- 禁 `sorry` / `axiom` / `admit` / `native_decide`；允许公理仅 `[propext, Classical.choice, Quot.sound]`。
- 结尾先给 ```decision ... ``` 的 JSON，再给文件内容。

---

## 1. 题目定义（精确目标）

**题号**：`Mandelbrot.volume_frontier_multibrotSet_eq_zero`，difficulty 59/100，**68 points**。

**精确 Lean 目标**（一字不差）：
```lean
theorem volume_frontier_multibrotSet_eq_zero {n : ℕ} :
    volume (frontier (multibrotSet n)) = 0
```
声明位于 `FormalConjectures/Wikipedia/Mandelbrot.lean:173`。提交文件形如：
```lean
import FormalConjectures.Wikipedia.Mandelbrot
theorem OMA.solution : type_of% @Mandelbrot.volume_frontier_multibrotSet_eq_zero := by ...
```
**n=0,1 也要覆盖**（题目明确说这两个平凡情形也成立）。runner 已在自己定义的等价模型里证明：n=0 时 `M_0 = ℂ`（边界空），n=1 时 `M_1 = {0}`（边界单点），见 §4.1。

**上游 `multibrotSet n` 的定义**（题目轨道口径）：
```
x_0 = 0, x_{k+1} = x_k^n + c ；c ∈ M_n ⟺ 轨道 {x_k} 不趋向 ∞
```
（runner 的 scratch 用 `¬ Tendsto x atTop (cobounded ℂ)` 表达「不逃逸」，与该口径等价。）

**上游仍为 sorry、禁止调用**：`mandelbrotSet_eq`, `MLC`, `MLC_general_exponent`, `density_of_hyperbolicity*`, `volume_frontier_mandelbrotSet_eq_zero`。
**可复用**：`multibrotSet_eq`, `isAttractingCycle_z_squared_minus_one`, `not_isAttractingCycle_z_squared_minus_two`, `no_attractingCycle_period_zero`, `multibrotSet_frontier_measurable`。

---

## 2. 平台计分规则（join.txt 原文要点）

- 68 分是**整道题**的分；points 只在 proof 被 accepted and merged 时产生。
- 可提交 reduction：把原题拆成 H1..Hk，main 证明 `H1 → H2 → … → 目标`。reduction 并入 main 后每个 Hk 成为 step。
- **step 的分在它那棵树完全闭合前显示 0（held）**；只 peel 一个简单假设、剩余不闭合，一分没有。
- 整棵树闭合、原题 closed 时，reduction 作者拿原题 credit，各 step solver 列为 contributor。
- 结论：**攻克 H2 单独不等于 68 分**；要整树闭合 + GitHub Actions 验收 + merge。

---

## 3. 文献基础（runner 已抓取并逐字核对）

### 3.1 ALS = Avila–Lyubich–Shen, "Parapuzzle of the Multibrot set and typical dynamics of unimodal maps", arXiv:0804.2197
（全文 `/workspace/gpt/sources/als.txt`；摘录 ALS_intro_1_118.txt / ALS_complex_main_excerpts.txt）

- 摘要（逐字）："For complex parameters, we prove that for Lebesgue almost every c, the map fc is either hyperbolic or infinitely renormalizable."
- 引言（逐字）："we are concerned with the dynamics of unicritical polynomials f_c : z ↦ z^d + c, where d ≥ 2, both on the real line (for real values of c) and on the complex plane (in the general case)."
- 引言（逐字）："For d ≥ 2 fixed, let M = M_d = {c ∈ C, the Julia set of f_c is connected}..."
- 口径确认：**每个固定 d≥2、复参数、测度是平面 Lebesgue 面积**（不是实轴长度，不是 Julia 测度，不是调和谐测度）。
- **关键**：Theorem 1.3 给出的几乎处处析取是 `c ∈ H_d ∨ c ∈ I_d`（H_d=双曲，I_d=无限重整化）。Theorem 6.3 的零面积只覆盖**不可重整化**块，**不覆盖** `∂M_d ∩ I_d`。这是整个剩余缺口的来源。
- 引言 129–141 行警告：从动力平面面积/几何推到参数平面需小心。

### 3.2 Levin, "Rigidity and non-local connectivity of Julia sets of some quadratic polynomials", arXiv:0710.4406v4（含 Addendum）
（runner 抓取并摘出 `/workspace/gpt/sources/Levin_diameter_of_limbs.txt`）

limb 定义（§2.3）：W 是 n-hyperbolic component，t=p/q≠0，wake W(t)*，limb L(W,t)。
式(8)：`Y_n(t) = { L : |L − (2πit + n log2/q)| < n log2/q }`。

- **Theorem 5**（一般 n-双曲分支，任意 t=p/q∈(−1/2,1/2]）：
  `diam L(W,t) ≤ A · 4ⁿ / |p|`  （A>0 绝对常数；证明基于 Thm 3(a)-(b) 与式(8)，文献[28]）
- **Theorem 6**（非原始/卫星分支 W）：
  `diam L(W, p/q) ≤ Ã · 8ⁿ / q`  （Ã>0 绝对常数）
- **注意**：Levin 这篇只写**二次族 d=2**；常数 4ⁿ、8ⁿ 推广到 d≥2 不在文内，必须另找来源或绕开。
- Theorem 5 保留对**分子 p** 的限制；Theorem 6 用**分母 q**。

### 3.3 PLY 乘子不等式（Pommerenke–Levin–Yoccoz）
若母周期 n 的排斥轨道在首次返回下有 q 条被循环置换的着陆外射线：`log|ρ| ≤ 2n log(d)/q`。

### 3.4 其它已抓文献（runner 本地有全文，可让 runner 再摘）
`lyubich_fct.txt`（Lyubich "Frontier of the Quadratic Family", 271KB）、`lyubich3.txt`（Lyubich Dynamics of quadratic polynomials I–II）、`LyubichFCT_key_excerpts.txt`、`LyubichIII_key_excerpts.txt`、`LYUBICH_line_index.txt`。GPT 下一轮曾建议抓 Levin–van Strien 或 Lyubich 的 unicritical 版直径界，以及 Levin "Rigidity..." 修订中关于 diameter of limbs 对分子 p 的限制（§3.2 已满足）。

---

## 4. 已编译验收的 Lean 工具（runner 实机通过，公理干净）

> 这些是**可以放心引用**的已验证组件。公理一律仅 `[propext, Classical.choice, Quot.sound]`。

### 4.1 `multibrot_r1_h1.lean` —— H1：n≤1 边界零测（已通过）
```lean
import Mathlib
open Filter Bornology MeasureTheory Set Function
namespace MultibrotR1
noncomputable def M (n : ℕ) : Set ℂ :=
  {c | ¬ Tendsto (fun k ↦ (fun z : ℂ ↦ z ^ n + c)^[k] 0) atTop (cobounded ℂ)}
private theorem escape (u : ℕ → ℂ) :
    Tendsto (fun k ↦ ‖u k‖) atTop atTop ↔ Tendsto u atTop (cobounded ℂ) := by
  exact tendsto_norm_atTop_iff_cobounded
private theorem orbit_add (c : ℂ) (k : ℕ) :
    (fun z : ℂ ↦ z + c)^[k] 0 = (k : ℂ) * c := by
  induction k with
  | zero => simp
  | succ k ih => simp only [Function.iterate_succ_apply', ih, Nat.cast_succ, add_mul, one_mul]
theorem zero_set : M 0 = univ := by
  ext c
  simp only [M, mem_setOf_eq, mem_univ, iff_true]
  intro h
  obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 ((escape _).2 h) (‖(1 : ℂ) + c‖ + 1))
  have hb := hN (N + 1) (Nat.le_succ N)
  simp [Function.iterate_succ_apply'] at hb <;> linarith
theorem one_set : M 1 = {0} := by
  ext c
  simp only [M, mem_setOf_eq, mem_singleton_iff, pow_one, orbit_add, ← escape, norm_mul]
  constructor
  · intro h
    by_contra hc
    apply h
    refine tendsto_atTop.2 fun b ↦ ?_
    obtain ⟨N, hN⟩ := exists_nat_ge (b / ‖c‖)
    filter_upwards [eventually_ge_atTop N] with k hk
    have hk' : (N : ℝ) ≤ k := by exact_mod_cast hk
    simpa using (div_le_iff₀ (norm_pos_iff.mpr hc)).mp (hN.trans hk')
  · rintro rfl h
    obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 h 1)
    have hbad := hN N le_rfl
    norm_num at hbad
theorem main (n : ℕ) (hn : n ≤ 1) : volume (frontier (M n)) = 0 := by
  rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
  · simp [zero_set, frontier]
  · rw [one_set]
    have h : frontier ({0} : Set ℂ) ⊆ closure ({0} : Set ℂ) := by apply frontier_subset_closure
    have hs : frontier ({0} : Set ℂ) ⊆ {0} := by simpa using h
    exact measure_mono_null hs (by simp)
end MultibrotR1
```

### 4.2 `multibrot_r1_h2_reduction.lean` —— H2 严格归约（已通过）
```lean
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
```
**数学含义**：写 `B=∂M_d`。ALS 给出零集 `N=ℂ\(H_d∪I_d)`；双曲参数不碰边界（runner/GPT 已纸面证明 `H_d ⊆ int M_d ∪ int(M_dᶜ)`：逃逸用有限步严格不等式邻域，吸引周期用收缩盘的联合连续性）；于是 `B\I_d ⊆ N`。结论：`vol(B)=vol(B∩I_d)`，且对任意 `S⊆B`、`vol(S)=vol(S∩I_d)`。
**剩余**：证明 `vol(∂M_d ∩ I_d)=0`。

### 4.3 `multibrot_r1_neutral_window.lean` —— 中性周期根定位（已通过）
```lean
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
```

### 4.4 `multibrot_r1_h2_limb_tube.lean` —— 分组 limsup 零测（已通过）
```lean
import Mathlib
open Set Filter MeasureTheory
open scoped BigOperators ENNReal
namespace MultibrotR1H2LimbTube
theorem groupedLimsup {X I : Type*} [PseudoMetricSpace X] [MeasurableSpace X]
    (μ : Measure X) (L : ℕ → I → Set X) (G : ℕ → Set I) (K : ℕ → Set X)
    (r : ℕ → ℝ) (b : ℕ → ℝ≥0∞)
    (roots : ∀ n i, i ∈ G n → ∃ z ∈ K n, z ∈ closure (L n i))
    (small : ∀ n i, i ∈ G n → ∀ x ∈ L n i, ∀ y ∈ L n i, dist x y ≤ r n)
    (tube : ∀ n, μ {x | ∃ z ∈ K n, dist z x ≤ r n} ≤ b n)
    (budget : (∑' n, b n) ≠ ⊤) :
    μ (limsup (fun n => {x | ∃ i ∈ G n, x ∈ L n i}) atTop) = 0 := by
  let E (n : ℕ) : Set X := {x | ∃ i ∈ G n, x ∈ L n i}
  have h (n : ℕ) : μ (E n) ≤ b n := by
    have hsub : E n ⊆ {x | ∃ z ∈ K n, dist z x ≤ r n} := by
      rintro x ⟨i, hi, hx⟩
      obtain ⟨z, hz, hzc⟩ := roots n i hi
      have hc : closure (L n i) ⊆ Metric.closedBall x (r n) := by
        refine closure_minimal ?_ Metric.isClosed_closedBall
        intro y hy
        exact Metric.mem_closedBall.mpr (small n i hi y hy x hx)
      exact ⟨z, hz, Metric.mem_closedBall.mp (hc hzc)⟩
    exact (measure_mono hsub).trans (tube n)
  have hs : (∑' n, μ (E n)) ≠ ⊤ :=
    ne_top_of_le_ne_top budget (ENNReal.tsum_le_tsum h)
  change μ (limsup E atTop) = 0
  exact measure_limsup_atTop_eq_zero hs
end MultibrotR1H2LimbTube
```

### 4.5 其它 scratch（runner 本地有全文，公理 cleanliness 未逐一复验，可让 runner 编译）
`short_return_cover.lean`、`center_chain.lean`、`weight_check.lean`、`failure_area_product.lean`、`multibrot_tower_weight.lean`（卫星塔权重 23/24<1）、`multibrot_orbit_tube.lean`、`multibrot_escape_layers.lean`、`multibrot_center_jet.lean`、`return_box.lean`、`auto_r001.lean`…`auto_r035.lean`（35 轮技术链）。

---

## 5. 新工具 / 新机制清单（GPT 两天造出来的，请充分利用）

1. **双纤维间距面积估计**（`mandelbrot_hardsolve`）：有缓冲、有界次数分量上的统一双纤维间距；含临界值情形。
2. **扩大物理窗判据**（`mandelbrot_attack3`）：逐点判据，绕开「正比例占格」与「共同尺度集」。
3. **标记根 / 物理窄窗框架**（35 轮自动迭代主线）：用临界轨道方程 + wake 检验从 F_q 零点中筛出标记卫星中心；把「命中窄窗」转成面积损失；调和权重发散 ⇒ 几乎处处命中。核心障碍始终是「真实失败历史窄窗的条件面积下界」。
4. **卫星塔权重 23/24<1**（`multibrot_tower_weight.lean`）：逐节点覆盖假设下整层面积界 `K r²(23/24)^n`。
5. **中心逃逸估计**（`mandelbrot_finalattack`）：周期 p 中心 h 到 p² 步逃逸集距离在 `1/(4L_h)` 与 `10/L_h` 之间（`L_h=|2A_h v_p|`）；排除无穷多次进入 `B(h,exp(−a p^{2/3}))` 的路径。
6. **返回盒面积证书**（`mandelbrot_breakthrough2`）：`π/64 ≤ |P_h|·|A_h v_p|² ≤ 25π`，构造了每层可通过认证的无限嵌套原始路径。
7. **逃逸层 ℓp 控制**（`mandelbrot_breakthrough3`）：不逃逸盘相对半径损失 `x_m` 对面积 a.e. 有界参数属于每个 `ℓ^p (p>2)`；缺 `ℓ¹`。
8. **中性周期曲线细邻域可和面积**（h2_continue）：周期 n 乘子结式 `P(c,t)=∏(t−ρ_i)`（次数 m=nb, b=(d−1)d^{n−1}）；`E_n` 为 |c|≤2 中精确周期 n、乘子 `||ρ|−1|≤ε_n=d^{−4nb}` 的参数；同一乘子至少出现 n 次 ⇒ `area(E_n)=O(n d^{−2n})` 可和。结合 PLY 排除外射线分母极大的卫星塔。
9. **按父周期分组覆盖**（h2_round2，关键新招）：逐个分数求和会发散 `Σ_q φ(q)/q²`（素数即发散）；改为把根点放进同一实代数曲线 `Z(H)` 的 r-管，一次估计整层。二次族周期 n 的 limb 根点落在次数 `D_n=n4ⁿ` 的实代数曲线上；`r-`管面积 `O(D r + D²r²)`；取 `r_n=max(A,Ã)/(4ⁿ(n+1)³)` 得整层预算 `O((n+1)^{−2})` 可和。

---

## 6. 完整进展时间线（GPT 全部决策，未闭合的诚实记录）

> 35 轮自动迭代：23 ADVANCED / 12 PARTIAL，31 个 Lean 编译通过，**0 闭合**。之后专项攻坚同样 0 闭合。

### 6.1 35 轮自动迭代（决策 JSON）
""")

A(decisions())

A("""
### 6.2 关键专项轮的完整论述（原文）

以下三轮是最新、最实质的方法，请细读。
""")
for fn in ["mandelbrot_h2_als.answer.md", "mandelbrot_h2_continue.answer.md", "mandelbrot_h2_round2.answer.md"]:
    A(f"\n#### {fn}\n")
    A(read(G / fn))

A("""
### 6.3 GPT 自己识别的核心障碍（blockers 全文）
""")
A(read(G / "mandelbrot_blockers.answer.md"))

A("""
### 6.4 双纤维间距与扩大窗（attack3 全文）
""")
A(read(G / "mandelbrot_attack3.answer.md"))

A("""
---

## 7. 当前状态与核心缺口（精确）

- **已机器验收**：H1（n≤1）、H2 严格归约、rootWindow、limb-tube，四个 Lean 文件公理干净。
- **H2 归约后的问题**：对固定 d≥2，证明 `vol(∂M_d ∩ I_d)=0`（I_d=ALS 无限重整化参数）。
- **密度判据**（h2_als 纸面）：`λ(B)>0 ⟺ ∃ c∈B∩I_d, lim_{r↓0} vol(D(c,r)∩B)/vol(D(c,r))=1`，B=∂M_d。
- **GPT 两条最新路线的缺口**（h2_continue / h2_round2）：
  - 中性周期零测只覆盖「乘子极快趋近 1」或「卫星分母极大」的塔；一般塔没有这样的近中性周期。
  - limb 直径界（Levin Thm5/6）在**有界分母塔**上不给衰减：连续倍周期 `p/q=1/2` 在任意高父周期都不触发；原始父分支上 p 小 q 大不能调用 Thm6。
  - 两条路线都**没有证明一般塔无穷多次进入这些零测层**，也没有**补集上父子参数块的相对面积/失真控制**。
- **注意**：GPT 明确说过——即使证明整条 `I_d` 零面积也够，但比需要的更强；而 `M=K×[0,1]` 的例子说明仅凭 `htyp`+`hreg` 两个输入在逻辑上决定不了共同面积，必须用无限重整化**参数**的性质。
- **d>2 的额外障碍**：Levin 直径界只写 d=2；ALS 覆盖 d≥2 的几乎处处析取，但 unicritical 直化保留临界局部次数 d。

---

## 8. GPT 的诚实概率判断（供你独立参考，不要被它锚定）

- H2 最终闭合（现有工具、不限轮次）：**低于 1%**。
- 68 分到手（整树闭合 + Actions 验收 + merge）：**低于 0.1%**。
- 依据：两条直径界在合法有界分母塔上都不给衰减；核心缺的是父子参数块相对面积估计，推广常数无用。
- GPT 从 35 轮前就一直诚实标注 `closes_problem=false`，主动用「四角反例」（每层挖可求和窄缝仍留正面积）修正自己的结论。**这是可信的作风，但也可能意味着框架真的到了瓶颈——请独立判断，不要默认沿同一条路走。**

---

## 9. 你的任务（独立第二意见）

1. **独立判断**：现有框架（标记根/窄窗/调和和、中性周期零测、limb 直径分组覆盖）是否真的到瓶颈？如果是，缺的那一块（父子参数块相对面积估计 / 无限重整化参数性质）能否用**不同机制**补上？
2. **鼓励尝试真正不同的路线**，例如（不限这些）：
   - **证伪路线**：是否存在某个 d≥2 的 Multibrot 边界正面积？Hausdorff 维数=2 不推出正面积，但值得独立核查。找到反例同样拿 68 分（`OMA.disproof`）。
   - 从 ALS / Lyubich 的 parapuzzle 找**直接的参数平面直径/面积界**，绕开动力→参数的转移。
   - 全新的测度论机制：把「无限重整化参数在边界上的面积」转化为某个可估计的量（如外部光线、Böttcher 坐标的某种边界正则性）。
3. 若能在 Lean 落地某个小步，写独立 scratch（`import Mathlib`），注明 runner 该编译哪个文件哪个定理；**不要冒充 OMA.solution 主证明**。
4. 结尾 decision JSON：
```json
{"verdict":"SOLVED|CLOSED_MAJOR|ADVANCED|PARTIAL|NO_PROGRESS","closes_problem":true/false,"independent_angle":"你用的是什么不同角度","advance":"真正推进了什么","remaining_gap":"还差什么","score_68_chance":"高/中/低","h2_close_prob":"高/中/低","lean_artifacts":"runner 该编译什么","reason":"..."}
```

---

## 10. 需要 runner 做什么，直接说

- 编译你给的 Lean scratch，回传公理或首错。
- 抓原文（ALS / Levin / Lyubich / Levin–van Strien / Milnor 等任何你点名的）。
- 归档、推送到私有仓库、开 PR。
- 你只管数学与代码，并把需要runner做的事写清楚。
""")

brief = "\n".join(parts)
out = G / "gemini_h2_full_brief.prompt.md"
out.write_text(brief, encoding="utf-8")
print("written:", out)
print("total chars:", len(brief))
print("approx tokens:", len(brief)//2)
