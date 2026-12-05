```fixes
[
  {
    "id":"A",
    "verdict":"审稿意见成立",
    "analysis":"[独立复核通过] 记 δ=dist(c,Z(F_q))、K=2^{(5q−1)/2}>0。δ≤K|F_q(c)| 与 |F_q(c)|≥δ/K 是同一个不等式。原文末句否认的恰是后者。不能把 δ 换成到指定根的距离：例如 F₂(0)=0，但 0 到指定的周期二中心 −1 的距离是 1。以下仅替换 Remark 3.10 的末句。",
    "replacement":"Equivalently, the theorem gives the residual lower bound $|F_q(c)|\\ge 2^{-(5q-1)/2}\\operatorname{dist}(c,Z(F_q))$. This inequality alone gives no positive lower bound on the distance in terms of a nonzero residual, nor does it give a linear upper bound on the residual in terms of the distance. The distance in the estimate is to the full zero set, not to a designated root.",
    "residual":"[本文证明(待复核)] 此处以题引定理 B(2) 为前提；复核的是不等式的等价改写及其作用范围，不是定理 B 的证明。"
  },
  {
    "id":"B",
    "verdict":"审稿意见成立",
    "analysis":"[独立复核通过] 若 y<3d，则 ŷ<y+d<4d；若 y>5d，则 ŷ>y−d>4d。点估计不会打平。但包含 y 的区间未必以 y 为中心：取 d=1、y=2.9、I=[2.75,4.25]，中点 3.5 给出正确判决，半径 0.75<d，区间却跨过 4。对整个区间起作用的是直径：若直径小于 d，则其中每一点距 y 都小于 d。以下替换 §6.1 的最终数值判决段。",
    "replacement":"Let $y$ denote the exact value of the truncated discrepancy. The gap estimate gives $y<3d$ in the acceptance case and $y>5d$ in the rejection case. Given an approximation $\\widehat y$ with $|\\widehat y-y|<d$, accept if $\\widehat y<4d$ and reject if $\\widehat y>4d$; equality cannot occur. To decide from an entire certified interval $I=[\\ell,u]$ containing $y$, accept if $u<4d$ and reject if $\\ell>4d$. If neither test succeeds, refine the enclosure. A width $u-\\ell<d$ (radius less than $d/2$) suffices, since every point of $I$ is then less than $d$ from $y$. The interval need not lie wholly below $3d$ or wholly above $5d$.",
    "residual":"[失败阻塞] 所给节选没有 §6.1 的原判决段或数值误差预算。需核对实现认证的是对最终实数 y 的总误差；若分别近似两个量再求差，各自误差小于 d 并不足以得到所需保证。"
  },
  {
    "id":"C",
    "verdict":"审稿意见成立",
    "analysis":"[独立复核通过] 对逐点、未约化的结式，令 P_n(c,z)=f_c^{∘n}(z)−z。在每个父周期点处，∂_zP_p=ζ−1≠0；应对 P_p 而非 P_q 用隐函数定理。所得 p 个互异解析分支也都是 P_q 的根，故可从 P_q 中除去它们的首一线性因子，商的系数仍全纯。每个分支上 ∂_zP_q=λ_p(c)^k−1。结式的乘法性遂给出同一因子的 p 次方，余结式全纯，不能抵消零阶。因此 μ≥p·ord_{c₀}(λ_p^k−1)≥p，不需假设 λ′_p(c₀)≠0，也不能据此断言 μ=p。在本文采用的卫星存在性前提下，反复取 1/2 卫星给出固定 k=2、父周期 p=1,2,4,…，故对原始 Q 应撤回仅依赖 k 的统一上界猜想。以下替换 Local multiplicity 项的正文，保留该项标题。",
    "replacement":"Let $\\mu=\\operatorname{ord}_{c_0}Q$. Since the parent multiplier at $c_0$ is $\\zeta\\ne1$, the $p$ points of the parent cycle continue as distinct holomorphic roots of $f_c^{\\circ p}(z)-z$. Their monic linear factors divide $f_c^{\\circ q}(z)-z$ locally, and at each of these points $(f_c^{\\circ q})'(z)-1=\\lambda_p(c)^k-1$. Multiplicativity of the unreduced resultant therefore gives $Q(c)=(\\lambda_p(c)^k-1)^p H(c)$ with $H$ holomorphic at $c_0$. As $\\zeta^k=1$, it follows that $\\mu\\ge p$. Successive period doublings have $k=2$ and unbounded parent periods, so there is no upper bound on $\\mu$ in terms of $k$ alone for this $Q$. A local estimate is still possible: let $b>0$ be a lower bound for $|Q^{(\\mu)}(c_0)|/\\mu!$, and let $s>0$ be a lower bound on the distance from $c_0$ to every other distinct zero. For $|c-c_0|\\le s/2$, each factor from another zero retains at least half its modulus at $c_0$, giving $|Q(c)|\\ge b\\,2^{-(D-\\mu)}|c-c_0|^\\mu$. Use of this estimate requires localizing $c$ to that neighborhood.",
    "residual":"[失败阻塞] 节选只给出 Q(c)=M(c,1)，须核对 M 的定义确为对 P_q 与乘子方程按点取原始结式，而未提取幂或剔除低周期因子。卫星存在性在此作为论文引用的前提，未作全文比对。[独立复核通过] 若改用按轨道计数的多项式，其重数是另一个问题；上述分解既不确定余因子 H 的零阶，也不支持后文据此宣称截断阶具有与父周期无关的多项式次数。"
  }
]
```