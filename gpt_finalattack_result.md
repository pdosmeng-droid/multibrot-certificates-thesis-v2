我先核对两条路线的量词：面积估计控制的是哪一批参数、能否把逐层结论用于几乎每条路径。尤其值得检查的是，逃逸时间能否分组，从而不必对每个单层分别付出平方根损失。全局条件 \(\sum_m\sqrt{|E_m|}<\infty\) 只看各时间层的总面积，会把沿不同方向逃逸的参数混在一起。我在检查能否保留参数位置，得到一个更弱的判据，并用真实轨道递推或等势线来验证它与逃逸时间的关系。保留测试集的位置后，有一个可核验的改进：先在同一个坏参数集上把一整块时间的损失相加，再用 Cauchy–Schwarz，可以消掉第 4 轮指数里的 \(\varepsilon\)。我也在检查这个端点估计对真实迭代多项式意味着什么，以及它是否足以排除边界密度点。现在得到的具体结论是：在几乎每个有界轨道参数处，\(\log(1/r_N)=o(\sqrt N)\)。用 Cauchy 系数估计，它还同时约束 \(P_N\) 的所有阶参数导数。这个结论能排除一类实际边界参数；我在核对有限块引理和最后一步，尤其是避免把次根号增长误读成半径有正下界。两条路线之间找到了一条精确等式。若 \(h\) 是周期 \(p\) 的二次中心，连续两次 \(p\)-返回之差在 \(c=h\) 有高阶零点，其首项系数含有 \((2A_hv_p)^{k-1}\)。这使逃逸半径能直接约束第 2 轮的中心面积权重，不必先假设该中心通过第 3 轮证书。高阶零点给出了具体的排除尺度：结合第 2 轮的中心面积公式，可以证明，对每个固定 \(a>0\)，无穷多次落入半径 \(e^{-a p^{2/3}}\) 的精确周期 \(p\) 中心盘的参数集为零测。这里不要求返回块通过证书；但较慢接近中心的路径仍未被排除。Lean 文件将验证产生这个尺度的有限轨道乘积恒等式。同一估计还有一个不取极限的版本：对每个 \(p\ge2\) 的二次中心，观察到第 \(p^2\) 次迭代，中心到逃逸集的距离已不超过 \(10/|2A_hv_p|\)。这个上界只用轨道乘积和 Cauchy 估计；反向的可比下界才使用经典乘子坐标与 Koebe 定理。```decision
{"verdict":"ADVANCED","advance":"建立了对每个二次中心都成立的有限逃逸估计：若 h 的精确周期为 p≥2，L_h=|2A_hv_p|，则 h 到 p² 步逃逸集的距离介于 1/(4L_h) 与 10/L_h 之间。结合逃逸半径的新端点估计，排除了对某个 a>0 无穷多次进入 B(h,exp(-a·p^(2/3))) 的路径，不要求返回块通过第 3 轮证书。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"MultibrotCenterJet.lean，独立部分证明文件：验证实际二次迭代的两条精确乘积恒等式。本轮未运行编译，不是主定理提交文件。","reason":"有限逃逸与中心面积权重之间现在有了定量联系，但尚不能排除接近中心较慢、又最终不通过面积证书的边界路径。"}
```

```lean
import Mathlib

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
    simp only [Nat.add_succ, P] <;> ring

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
```

**中心与逃逸**
记 \(P_j(c)=f_c^j(0)\)，\(T(w)=\inf\{j:|P_j(w)|>3\}\)，\(\rho_N(c)=\operatorname{dist}(c,\{T\le N\})\)。设 \(h\) 是精确周期 \(p\ge2\) 的二次中心，\(v=P_p'(h)\)，\(A=\prod_{j=1}^{p-1}2P_j(h)\)，\(L_h=|2Av|\)。两条路线之间的关键不等式是：对 \(k\ge2\)，若 \(s=\rho_{kp}(c)-|c-h|>0\)，则
\[
                              (sL_h)^k\le 24\cdot4^{p-1}. \tag{1}
\]

证明从文件里的 `return_prod` 出发。写 \(Z_i(t)=P_{ip}(h+t)\)。对每个 \(i\ge1\)，有 \(Z_i(t)=vt+O(t^2)\)：因为 \(f_w^p(z)-P_p(w)\) 被 \(z^2\) 整除，且 \(Z_i(0)=0\)。在 \(Z_k-Z_{k-1}\) 的乘积中，每一组 \(j>0\) 的因子的常数项之积都是 \(A\)；\(j=0\) 的因子第一次为 \(vt+O(t^2)\)，其后都是 \(2vt+O(t^2)\)。连同最前面的 \(P_p(h+t)\)，得到
\[
                 Z_k(t)-Z_{k-1}(t)=\tfrac v2(2Av)^{k-1}t^k+O(t^{k+1}).
\]
在 \(|t|<s\) 上，两项轨道模长都不超过 \(3\)。Cauchy 系数估计给出 \(|v|L_h^{k-1}s^k/2\le6\)；乘以 \(4|A|\)，再用 \(|A|\le4^{p-1}\)，即得 (1)。特别地，取 **\(c=h,\ k=p\)**，就有 \(\rho_{p^2}(h)L_h\le4\cdot6^{1/p}<10\)。这个上界不依赖乘子坐标。

**逃逸端点**
令 \(r_m=\min(1,\rho_m)\)，沿用第 4 轮的 \(x_m,E_m,K\)，从 \(m=1\) 开始。该轮的 \(5r\) 估计给出 \(|\{c\in M:x_m>t\}|\le25K|E_m|/t^2\)。关键是对**任意同一个测试集** \(B\subset M\) 积分：积分 \(\min(|B|,25K|E_m|/t^2)\) 得 \(\int_B x_m\le10\sqrt{K|B||E_m|}\)。对有限时间块 \(I\)，取 \(B=\{\sum_{m\in I}x_m>u\sqrt{\#I}\}\cap M\)，相加并用 Cauchy–Schwarz 得
\[
                             |B|\le100K u^{-2}\sum_{m\in I}|E_m|.
\]
取互不相交的块 \(I_j=[2^j,2^{j+1})\cap\mathbb N\)。由 \(\sum_m|E_m|<\infty\) 和 Borel–Cantelli，块损失为 \(o(2^{j/2})\) a.e.；按几何级数累加，\(\sum_{m<N}x_m=o(\sqrt N)\) a.e.。单层超水平估计也给出 \(x_m\to0\) a.e.，故最终 \(-\log(1-x_m)\le2x_m\)。望远镜求和得到 **\(\log(1/r_N)=o(\sqrt N)\) a.e.**，没有指数上的 \(\varepsilon\) 损失。

**排除的路径**
固定 \(a>0\)，令 \(b_p=e^{-a p^{2/3}}\)。先看 \(L_h>1/b_p\) 的中心。若一个满足上述端点估计的 \(c\in M\) 无穷多次落入 \(B(h,b_p)\)，取固定 \(D>(\log4)/a\)、\(k=\lceil Dp^{1/3}\rceil\)。则 \(\log(1/r_{kp})=o(p^{2/3})\)，所以最终 \(s\ge r_{kp}/2\)。(1) 给出 \(\limsup p^{-2/3}\log L_h\le(\log4)/D<a\)，矛盾。

剩下 \(L_h\le1/b_p\) 的中心。**这里使用外部经典定理**：二次双曲分支的乘子坐标单叶，且在中心的导数为 \(2Av\)。Koebe 四分之一定理给出 \(B(h,1/(4L_h))\subset H_h\)，这也证明了所报的 \(\rho_{p^2}(h)\) 下界。各中心的这些内盘互斥且都在 \(|w|\le2\) 中，故 \(\sum_h L_h^{-2}<\infty\)。于是这一类中心的盘面积和 \(\sum_h\pi b_p^2\) 有限。两类合并，因中心极限属于闭集 \(M\)，得到
\[
             \left|\limsup_{p\to\infty}\ \bigcup_{p(h)=p} B(h,e^{-a p^{2/3}})\right|=0 .
\]

**未闭合处**：例如，沿一条路径若 \(-\log|c-h_p|=O(\log p)\)，它不在上述快速接近判据内，也不与逃逸端点估计矛盾。没有证明这种路径在最终不通过第 3 轮证书时为零测。文件只处理 Mathlib 中的有限乘积恒等式；以上测度推导、Cauchy 估计和外部乘子定理没有冒充已编译代码。即使 \(d=2\)，本轮也不能提交 68 分主证明。