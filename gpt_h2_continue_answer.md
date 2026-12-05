我先检验能否从参数平面的重整化几何得到面积估计。关键是分清两件事：小 Multibrot 副本本身是否缩小，以及它里面离开大集合边界的开集是否也按可控比例缩放。只有后者能直接用上已验收的密度判据。对长而细的吸引分支，内切圆可能严重低估它的面积。我在检验一条全局路线：按分支的实际面积给参数中心分配半径，再用面积可和性排除无限次逼近。这样不要求每次重整化都有统一形状的参数盘。找到一个能无条件排除的参数子集：有无穷多个周期 \(n\) 的轨道，其乘子模以足够快的显式速率贴近 1。用实切片上的多项式估计可以给这个集合做面积上界；卫星重整化里，若母周期的外射线分母很大，PLY 乘子不等式恰好给出这种贴近。现在要核准次数和速率，因为它们决定到底排除了哪些塔。次数核准后，不必直接估一个双变量结式的次水平集。周期恰为 \(n\) 的乘子在结式里至少出现 \(n\) 次；先用这个重数把参数放进中性轨道曲线的细邻域，再估邻域面积，得到的分母阈值比直接切片小。它仍然只覆盖增长极快的卫星分母。现在有两个能分开验收的结论：中性周期曲线的指数细邻域具有可和的面积上界；乘子极接近单位圆的参数会落入这个邻域。Lean scratch 只写第二步里的有限乘积定位引理，结式次数、面积估计和 PLY 都会明确标为纸面部分。```decision
{"verdict":"PARTIAL","closes_problem":false,"advance":"纸面证明了一个显式的参数零测子集：有无穷多个精确周期的乘子模极快趋近 1 的参数。结合 PLY 不等式，可排除实际外射线分母超过下述阈值无穷多次的卫星塔。","remaining_gap":"一般无限重整化塔不必有这样的近中性周期，剩余塔的参数面积估计仍未得到。","score_68_chance":"低","score_rule_note":"H2 单独不产生 68 分；原题整棵树闭合且证明验收、合并后才计分。","lean_artifacts":"multibrot_r1_neutral_window.lean，检查 MultibrotR1Neutral.rootWindow；这是独立 scratch，仅实现根定位步骤，尚待 runner 编译。","reason":"零测估计来自中性周期参数曲线的交点计数，不需要假定小 Multibrot 副本具有统一形状。"}
```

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

#print axioms MultibrotR1Neutral.rootWindow
```

**参数零测估计。** 固定 \(d\ge2\)。对 \(n\ge1\) 记 \(D=d^n,\ b=(d-1)d^{n-1},\ m=nb,\ \epsilon_n=d^{-4nb}\)。令 \(E_n\) 为 \(|c|\le2\) 中存在**精确周期** \(n\) 的轨道、其乘子 \(\rho\) 满足 \(\big||\rho|-1\big|\le\epsilon_n\) 的参数。则 \(\sum_n\operatorname{area}(E_n)<\infty\)，所以 \(\operatorname{area}(\limsup E_n)=0\)。以下是纸面证明。

1. 令 \(F=f_c^n\)，用重数列出 \(F(z)=z\) 的 \(D\) 个根及其乘子 \(\rho_i=F'(z_i)\)。结式 \(P(c,t)=\prod_i(t-\rho_i)\) 是多项式。对固定 \(t\)，它关于 \(c\) 的次数为 \(m\)，首项系数的模为 \(d^{nD}\)。理由是当 \(|c|\to\infty\) 时，周期轨道上的最大模 \(M\) 满足 \(M^d\le |c|+M\)，故每个轨道点都满足 \(|z_i|^d=|-c+f_c(z_i)|\sim|c|\)。代入乘子乘积即得首项增长率。
2. 设 \(N_n=\{a:\exists |t|=1,\ P(a,t)=0\}\)。若 \(c\in E_n\)，取 \(t=\rho/|\rho|\)。**同一乘子至少出现 \(n\) 次**，而 \(|c|\le2\) 时所有周期点的模至多为 2，故 \(|P(c,t)|\le\epsilon_n^n(1+(d2^{d-1})^n)^{D-n}\)。再按 **\(c\) 变量**分解同一多项式，必有一个根 \(a\in N_n\) 到 \(c\) 的距离至多为 \((|P(c,t)|/d^{nD})^{1/m}\le C_d\epsilon_n^{1/b}=C_d d^{-4n}\)。这里可取 \(C_d=2^{d^2/(d-1)}\)。scratch 验证的正是比较这两种乘积分解的步骤。
3. 在半径 2 的盘中，\(N_n\) 的 \(r\)-邻域面积为 \(O(mD r+m r^2)\)，其中 \(0<r<1/4\)。具体地，在每条水平或竖直线上，\(\prod_{i,j}(1-\rho_i\overline{\rho_j})\) 是线参数的多项式：乘积对两组根分别对称。由第 1 步的无穷远增长率，其次数为 \(2mD\)，不恒为零。因此每条网格线与 \(N_n\) 至多有 \(2mD\) 个交点。在有界窗口铺边长 \(r\) 的方格，边界遇到 \(N_n\) 的格子有 \(O(mD/r)\) 个。其余遇到 \(N_n\) 的格子各自包含一个 \(P(\cdot,1)\) 的根：沿单位圆弧把 \(t\) 移到 1，固定次数、首项不消失的多项式的根可沿区间连续选取，且不能穿出该格。这类格子至多 \(m\) 个。加上相邻格即得面积界。
4. 代入 \(r=C_d d^{-4n}\)，对充分大的 \(n\) 得 \(\operatorname{area}(E_n)=O_d(n d^{-2n})\)。这给出所需的可和性，无须不同周期的事件独立。

**对 H2 的作用。** 若母周期为 \(n\) 的排斥轨道在首次返回下有一组被循环置换的 \(q\) 条着陆外射线，经典 Pommerenke–Levin–Yoccoz 乘子不等式给出 \(\log|\rho|\le 2n\log(d)/q\)。因此 \(q\ge 4n\log(d)/\epsilon_n\) 就迫使 \(c\in E_n\)。这里用的是**实际射线轨道**，没有把未经核实的重整化符号分母当作射线数。若边界有正面积，结合上一轮归约，仍能选到 \(B\cap I_d\) 的密度一点，但可要求它对所有充分大的 \(n\) 都避开 \(E_n\)。缓慢增长的无界分母、乃至没有此类卫星步的塔，均未被排除。

下一轮最有用的原文是 Levin 的 *Rigidity and non-local connectivity of Julia sets of some quadratic polynomials* 及修订中关于 `diameter of limbs` 的定理整段，尤其要保留对分子 \(p\) 的限制。若有直接的**参数**直径界，就可与第 3 步比较，跳过第 2 步中损失很大的 \(1/b\) 次方。

计分上，本轮不是 H2 的闭合证明；即使单独完成 H2，也要等原题整棵树闭合、GitHub Actions 验收且合并后，才产生原题的 68 分。