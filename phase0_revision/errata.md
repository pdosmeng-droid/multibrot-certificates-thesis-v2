# Phase 0 已发现问题勘误 / errata.md

> 处理代理：GPT (gpt-6.2-astra)。runner 只汇编，未擅自修改论文正文。
> 每条给出可直接替换的英文文本；替换属后续执行动作，需人工确认后落地。

## 问题 A — 成立
- **独立判断**：[独立复核通过] 记 δ=dist(c,Z(F_q))、K=2^{(5q−1)/2}>0。δ≤K|F_q(c)| 与 |F_q(c)|≥δ/K 是同一个不等式。原文末句否认的恰是后者。不能把 δ 换成到指定根的距离：例如 F₂(0)=0，但 0 到指定的周期二中心 −1 的距离是 1。以下仅替换 Remark 3.10 的末句。
- **残留/待核**：[独立复核通过]（见 proof_audit.md：定理 B 总判定 PASS） 此处以题引定理 B(2) 为前提；复核的是不等式的等价改写及其作用范围，不是定理 B 的证明。

**建议替换文本（逐字）：**

```tex
Equivalently, the theorem gives the residual lower bound $|F_q(c)|\ge 2^{-(5q-1)/2}\operatorname{dist}(c,Z(F_q))$. This inequality alone gives no positive lower bound on the distance in terms of a nonzero residual, nor does it give a linear upper bound on the residual in terms of the distance. The distance in the estimate is to the full zero set, not to a designated root.
```

## 问题 B — 成立
- **独立判断**：[独立复核通过] 若 y<3d，则 ŷ<y+d<4d；若 y>5d，则 ŷ>y−d>4d。点估计不会打平。但包含 y 的区间未必以 y 为中心：取 d=1、y=2.9、I=[2.75,4.25]，中点 3.5 给出正确判决，半径 0.75<d，区间却跨过 4。对整个区间起作用的是直径：若直径小于 d，则其中每一点距 y 都小于 d。以下替换 §6.1 的最终数值判决段。
- **残留/待核**：[失败/阻塞] 所给节选没有 §6.1 的原判决段或数值误差预算。需核对实现认证的是对最终实数 y 的总误差；若分别近似两个量再求差，各自误差小于 d 并不足以得到所需保证。

**建议替换文本（逐字）：**

```tex
Let $y$ denote the exact value of the truncated discrepancy. The gap estimate gives $y<3d$ in the acceptance case and $y>5d$ in the rejection case. Given an approximation $\widehat y$ with $|\widehat y-y|<d$, accept if $\widehat y<4d$ and reject if $\widehat y>4d$; equality cannot occur. To decide from an entire certified interval $I=[\ell,u]$ containing $y$, accept if $u<4d$ and reject if $\ell>4d$. If neither test succeeds, refine the enclosure. A width $u-\ell<d$ (radius less than $d/2$) suffices, since every point of $I$ is then less than $d$ from $y$. The interval need not lie wholly below $3d$ or wholly above $5d$.
```

## 问题 C — 成立
- **独立判断**：[独立复核通过] 对逐点、未约化的结式，令 P_n(c,z)=f_c^{∘n}(z)−z。在每个父周期点处，∂_zP_p=ζ−1≠0；应对 P_p 而非 P_q 用隐函数定理。所得 p 个互异解析分支也都是 P_q 的根，故可从 P_q 中除去它们的首一线性因子，商的系数仍全纯。每个分支上 ∂_zP_q=λ_p(c)^k−1。结式的乘法性遂给出同一因子的 p 次方，余结式全纯，不能抵消零阶。因此 μ≥p·ord_{c₀}(λ_p^k−1)≥p，不需假设 λ′_p(c₀)≠0，也不能据此断言 μ=p。在本文采用的卫星存在性前提下，反复取 1/2 卫星给出固定 k=2、父周期 p=1,2,4,…，故对原始 Q 应撤回仅依赖 k 的统一上界猜想。以下替换 Local multiplicity 项的正文，保留该项标题。
- **残留/待核**：[失败/阻塞]（正文一致性） 修订计划 §2.1 将 \(M(c,t)\) 定义为按周期点计数的未约化结式 \(\operatorname{Res}_z\!\left(f_c^{\circ q}(z)-z,\,\partial_z f_c^{\circ q}(z)-t\right)\)。proof_audit 中‘\(Q\) 非零’条目采用同一定义。待逐字核对论文对应节对 \(M\) 的定义及其在问题 C 中的调用，确认二者均使用该结式后，将本条改标为 [独立复核通过]。

**建议替换文本（逐字）：**

```tex
Let $m_0=\operatorname{ord}_{c_0}Q$. Choose $\beta_Q>0$ so that every zero $\gamma$ of $Q$ distinct from $c_0$ satisfies $|\gamma-c_0|\ge\beta_Q$. If $c_0$ is the only zero of $Q$, any $\beta_Q>0$ may be used. Then choose $\eta_Q$ satisfying $0<\eta_Q\le |Q^{(m_0)}(c_0)|/m_0!$. Since the parent multiplier at $c_0$ is $\zeta\ne1$, the $p$ points of the parent cycle continue as distinct holomorphic roots of $f_c^{\circ p}(z)-z$. Their monic linear factors divide $f_c^{\circ q}(z)-z$ locally, and at each of these points $(f_c^{\circ q})'(z)-1=\lambda_p(c)^k-1$. Multiplicativity of the unreduced resultant therefore gives $Q(c)=(\lambda_p(c)^k-1)^p H(c)$ with $H$ holomorphic at $c_0$. As $\zeta^k=1$, it follows that $m_0\ge p$. Successive period doublings have $k=2$ and unbounded parent periods, so there is no upper bound on $m_0$ in terms of $k$ alone for this $Q$. For $|c-c_0|\le\beta_Q/2$, each factor from another zero retains at least half its modulus at $c_0$, giving $|Q(c)|\ge\eta_Q\,2^{-(D-m_0)}|c-c_0|^{m_0}$. Use of this estimate requires localizing $c$ to that neighborhood.
```
