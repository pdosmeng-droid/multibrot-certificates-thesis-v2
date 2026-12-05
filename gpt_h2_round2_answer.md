我先区分两个问题：一条 limb 的直径是否变小，以及同一父分支下所有候选 limb 的并集能否给出可和面积。后者需要把每个分母对应的分子数，或这些 limb 根点的位置，一起算进去。逐个分数求和有一个具体障碍：同一父分支在分母 \(q\) 处有 \(\varphi(q)\) 个角，直径平方的预算会出现发散的 \(\sum_q\varphi(q)/q^2\)。我在改用按父周期分组的覆盖：把根点放进同一条实代数曲线的邻域，一次估计这批 limb 的总面积。按周期分组后能给出显式预算：二次族所有周期 \(n\) 的 limb 根点都落在一条次数至多 \(n4^n\) 的实代数曲线上。这个次数界足以证明极大 \(|p|\) 或极大 \(q\) 的 limsup 为零面积；我会把 Lean 文件限定在从根点、直径和管状面积预算推出零测的那一步，和纸面的次数估计分开。可和条件现在是针对整个参数集的：同一周期下的所有合格父分支和角都能一起计入，且不要求不同层独立。剩余障碍也更清楚了，例如倍周期步 \(p/q=1/2\) 在任意高的父周期都不触发这两条直径界；要处理这种组合，仍缺父子参数块之间的相对面积或失真控制。```decision
{"verdict":"PARTIAL","closes_problem":false,
 "advance":"二次族得到一个纸面零测结论：按父周期合并所有合格 limb，不逐个分数求和。极大 |p| 的层，以及非原始父分支上极大 q 的层，其整层面积有显式可和上界。",
 "remaining_gap":"没有证明一般塔无穷多次进入这些层，也没有控制补集的相对参数面积。d>2 的根点代数估计可做，但没有从所给 Levin 定理得到 limb 到根点的距离界。",
 "score_68_chance":"低","h2_close_prob":"低",
 "score_rule_note":"按整树闭合、Actions 验收并 merge 的条件，本轮 scratch 不计为 68 分；最终拿分的主观估计低于 0.1%。",
 "lean_artifacts":"编译独立 scratch multibrot_r1_h2_limb_tube.lean，核验 MultibrotR1H2LimbTube.groupedLimsup。它只证明分组覆盖到零测的步骤，本轮未获编译回执。",
 "reason":"本轮结束时，即使 d=2 也不是只差形式化。以现有工具、不限轮次，H2 最终闭合的主观估计低于 1%；主要依据是两条直径界在合法的有界分母塔上都不给衰减。"}
```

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
  first | exact measure_limsup_atTop_eq_zero hs | exact?

end MultibrotR1H2LimbTube

#print axioms MultibrotR1H2LimbTube.groupedLimsup
```

**零测子类**
在二次参数平面，令 \(E_n\) 为所有父周期为 \(n\ge1\)、满足以下任一条件的实际 limb \(L(W,p/q)\) 的并：
\[
 |p|\ge16^n(n+1)^3,\qquad\text{或}\qquad W\text{ 非原始且 }q\ge32^n(n+1)^3.
\]
则平面外面积满足 **\(m_2^*(E_n)=O((n+1)^{-2})\)**，因而 \(m_2^*(\limsup_n E_n)=0\)。阈值是充分条件，不是必要条件。证明如下。

1. **直接用参数直径。** 令 \(r_n=\max(A,\widetilde A)/(4^n(n+1)^3)\)。由 Theorem 5、6，每个合格 limb 的直径至多 \(r_n\)，故它包含在以自身根点为心的闭 \(r_n\)-盘内，根点在 limb 的闭包中就足够。这一步确实消除了 \(1/b\) 次方损失，但只对已知属于该 limb 的参数有效。不能直接把这些盘逐个求和：仅 Theorem 6 的直径平方预算就在固定 \(W\) 上出现 \(\sum_q\varphi(q)/q^2=\infty\)（取素数 \(q\) 已发散）。发散的是预算，不是实际面积。
2. **合并根点。** 写 \(F=f_c^{\circ n}\)、\(m=d^n\)，令 \(P(c,\lambda)=\operatorname{Res}_z(F(z)-z,\lambda-F'(z))\)。它是关于 \(\lambda\) 的 \(m\) 次首一多项式。周期轨道最大模 \(R\) 满足 \(R^d\le R+|c|\)，乘子模至多 \((dR^{d-1})^n\)。由乘子的基本对称式，\(\lambda^{m-k}\) 的系数随 \(|c|\) 的增长为 \(O_{d,n}((1+|c|)^{kn(d-1)/d})\)，故其关于 \(c\) 的次数至多 \(kn(d-1)/d\)。
   所有中性根点都满足 \(H(x,y)=\Re\operatorname{Res}_\lambda(P(c,\lambda),\lambda^mP(\bar c,1/\lambda))=0\)，其中 \(c=x+iy\)：单位乘子是两个多项式的公共根。这个实多项式不恒零，因为在充分大的正实 \(c\) 处，每个周期点的模都大于 \(1\)（否则下一点的模至少为 \(c-1>R\)），故所有乘子在单位圆外，倒数在圆内，该处结式实且非零。由 \(2m\) 阶结式行列式，\(\deg H\le 2nm^2(d-1)/d\)；**二次族只需 \(D_n=n4^n\)**。
3. **整层只付一次管状面积。** 固定圆盘中，次数至多 \(D\) 的非零实平面曲线的 \(r\)-邻域面积是 \(O(Dr+D^2r^2)\)，\(0<r\le1\)。简证：去重因子并作一般位置旋转、平移网格。边长 \(r\) 的网格线上共有 \(O(D/r)\) 个曲线交点。含零点但边界不碰曲线的格子，其内零集的最右点满足 \(H=H_y=0\)；旋转保证无公共因子，故 Bézout 给出至多 \(D(D-1)\) 个这样的格子。把命中的格子扩张常数层即覆盖管邻域。取 \(K_n=Z(H)\cap\{|c|\le2\}\)，它包含所有二次族的这些根点。因 \(D_nr_n=O((n+1)^{-2})\)，整层预算可和，无需各层独立。

**剩余缺口**
新结论不要求原参数有近中性周期，用的是**附近根参数**的中性周期。这解决了合格层的求和问题，但没有解决上一轮的覆盖问题。例如连续倍周期步始终是 \(p/q=1/2\)；即使 \(q\to\infty\)，也未必比 \(8^n\) 大。原始父分支上 \(p\) 小而 \(q\) 大时不能调用 Theorem 6；一般原始重整化也没有给出上述合格 limb 的无穷多次归属。这些例子说明界不够用，不说明补集有正面积。

H2 没有据此降到 \(d=2\)：通常的含临界点的 unicritical 直化保留临界局部次数 \(d\)。上面的代数管界虽适用于 \(d>2\)，式 (8) 却不是参数平面的距离界。下一步最有价值的输入是**补集上父子参数块的相对面积估计**：例如对分层不交的参数块，若第 \(k\) 层子块总面积至多占父块的 \(1-\eta_k\)，且 \(\sum_k\eta_k=\infty\)，才可用面积乘积消掉剩余塔。仅推广 \(8^n/q\) 的常数不会解决这一点。