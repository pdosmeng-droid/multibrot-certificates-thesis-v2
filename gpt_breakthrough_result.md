我先把面积损失写成能用临界轨道检验的不等式，再看它在重整化序列上是否能反复成立。重点是区分两件事：单个参数附近确实存在洞，以及这个洞在参数平面里究竟有多大。二次族里有一个可直接验算的量：沿超吸引周期传播临界轨道的误差，可以从有限条轨道数据算出一个参数圆盘，并证明整盘都在 Mandelbrot 集内部。现在要做的是把这个半径和每条重整化路径的面积损失接起来；这一步不必假设所有路径在同一层有相同损失。面积求和这一步有了更弱的判据：只要每个中心使用不同的双曲分支，包住后继参数的区域可以互相重叠。把各分支可认证的面积除以对应区域的面积后积分，Tonelli 等式直接给出几乎处处的可和性，无需先建立整棵拼图树的统一失面积率。卫星重整化还有一条可量化的限制：把周期乘子消元成参数的实多项式后，可以估计“某个乘子的模极接近 1”的参数面积。再用 Pommerenke–Levin–Yoccoz 乘子不等式，就能排除一类卫星分母增长极快的无穷路径。这个估计不适用于一般的原始重整化。两个估计现在各有一个明确的检验量：二次族看中心轨道导数与参数块面积的乘积；卫星层看父周期 \(m\) 和射线循环长度 \(q\)。前者给出一般路径的充分条件，后者能无条件排除一个很窄的增长区间。我会把有限轨道的 Lean 引理和仍依赖经典复动力学定理的部分分开标明。```decision
{"verdict":"ADVANCED","advance":"对每个 d≥2，得到极近中性周期参数的可求和面积上界，从而排除无穷多次出现极大卫星分母的一类重整化路径。对二次族，还把一般路径的面积缺口化成了中心轨道导数与参数块面积之间的具体不等式。","closes_problem":false,"lean_feasible_next":"对独立 scratch 模块运行 lake build，验证下方 orbit_tube。它证明参数扰动的轨道估计，不是 main 的证明；我未在本轮运行编译。","reason":"极端卫星路径的零测结论不需要假设参数拼图有好几何；但其分母阈值很高。其余卫星路径和原始重整化路径尚未证明满足面积发散判据。"}
```

```lean
import Mathlib

namespace MultibrotProbe

noncomputable def z (c : ℂ) : ℕ → ℂ
  | 0 => 0
  | k + 1 => (z c k)^2 + c

theorem orbit_tube (c h : ℂ) (s : ℝ) (b : ℕ → ℝ)
    (hs : 0 ≤ s) (hd : ‖c - h‖ ≤ s) (hb : ∀ k, 0 ≤ b k)
    (hn : ∀ k, b (k+1) = 2 * ‖z h k‖ * b k + 1)
    (hq : ∀ k, 4*s*(b k)^2 ≤ 1) :
    ∀ k, ‖z c k - z h k‖ ≤ 2*s*b k := by
  intro k
  induction k with
  | zero => simpa [z] using mul_nonneg (show 0 ≤ 2*s by positivity) (hb 0)
  | succ k ih =>
    let u := z c k - z h k
    have hu : ‖u‖ ≤ 2*s*b k := ih
    have hk := hb k
    have H : ‖u + z h k + z h k‖ ≤ 2*s*b k + ‖z h k‖ + ‖z h k‖ := by
      linarith [norm_add_le u (z h k), norm_add_le (u + z h k) (z h k)]
    have E : z c (k+1) - z h (k+1) = (u + z h k + z h k)*u + (c-h) := by
      simp only [z, u]; ring
    rw [E]
    calc
      _ ≤ ‖(u + z h k + z h k)*u‖ + ‖c-h‖ := norm_add_le _ _
      _ ≤ (2*s*b k + ‖z h k‖ + ‖z h k‖)*(2*s*b k)+s := by
        rw [norm_mul]
        exact add_le_add (mul_le_mul H hu (norm_nonneg u) (by positivity)) hd
      _ ≤ _ := by rw [hn k]; nlinarith [mul_le_mul_of_nonneg_left (hq k) hs]

end MultibrotProbe
```

**从轨道算出洞**
设 \(h\) 是二次族周期 \(p\) 的中心，\(a_j=f_h^j(0)\)。取 \(b_0=0,\ b_{j+1}=2|a_j|b_j+1\)，令 \(B=\max_{1\le j\le p}b_j\)。关键是这个**有限最大值**管住了无限轨道：\(a_p=0\) 给出 \(b_{p+1}=1=b_1\)，以后递推重复。取 \(s=1/(4B^2)\)，上面引理给出
\[
|c-h|\le s\quad\Longrightarrow\quad |f_c^j(0)|\le\max_{i<p}|a_i|+2sB\qquad(\forall j).
\]
所以闭圆盘在 \(M_2\) 内，开圆盘与 \(\partial M_2\) 不交。这是由有限轨道认证的**面积**，不只是洞的存在性。例如 \(h=-1\) 时 \(b_1=1,b_2=3\)，认证半径为 \(1/36\)。

**逐路径面积损失**
二次族还有更精确的估计。记 \(H_h\) 为中心 \(h\) 的双曲分支，\(A_h=\prod_{j=1}^{p-1}2a_j\)，\(v_0=0,\ v_{j+1}=2a_jv_j+1\)。周期点延拓 \(\xi(c)\) 满足 \(\xi(h)=0,\ f_c^p(\xi(c))=\xi(c)\)；微分得 \(\xi'(h)=v_p\)，因为 \((f_h^p)'(0)=0\)。再微分周期乘子的乘积，仅含 \(\xi'(h)\) 的项不消失，故 \(\lambda'(h)=2A_hv_p\)。用经典的二次族乘子坐标 \(g=\lambda^{-1}:\mathbb D\to H_h\)，得到 \(|H_h|=\int_{\mathbb D}|g'|^2\,dA\ge\pi|g'(0)|^2=\pi/(4|A_hv_p|^2)\)。这里 \(|P|\) 表示平面面积。
现在给每个中心**事先固定**一个有限正面积的可测参数块 \(P_h\)。这些块不必互不相交。互不相交的是用来计面积的 \(H_h\)，因此 Tonelli 直接给出
\[
\int_{\mathbb C}\sum_h {\bf1}_{P_h}(c)\frac{\pi}{4|P_h|\,|A_hv_p|^2}\,dA(c)
=\sum_h\frac{\pi}{4|A_hv_p|^2}\le\sum_h|H_h|\le4\pi .
\]
这就把缺口缩小了：若一条重整化路径上有不同中心 \(h_k\)、\(c\in P_{h_k}\)，只须证明 \(\sum_k (|P_{h_k}|\,|A_{h_k}v_{p_k}|^2)^{-1}=\infty\)，**所有这种路径对应的参数合起来就是零测集**。例如最终有 \(|P_{h_k}|\,|A_{h_k}v_{p_k}|^2\le C(c)k\) 已足够。无需对同层所有块取最坏损失率，也无需证明每一层都有固定比例的洞。

**极端卫星层**
对所有 \(d\ge2\)，可以无条件排除一个具体区间。令 \(N=d^m,\ \epsilon_m=\exp(-m^3N^2)\)，令 \(E_m\) 为 \(|c|\le2\) 中那些满足 \(f_c^m(z)=z,\ \big|| (f_c^m)'(z)|-1\big|\le\epsilon_m\) 对某个 \(z\) 成立的参数。**有 \(\sum_{m\ge1}|E_m|<\infty\)。** 证明如下。
1. 按重数列出 \(f_c^m(z)-z\) 的 \(N\) 个根及其乘子 \(\lambda_i\)。设 \(S(c)=\prod_{i,j}(1-\lambda_i\overline{\lambda_j})\)。这是 \(c,\bar c\) 的多项式：乘子多项式是 \(\operatorname{Res}_z(f_c^m(z)-z,T-(f_c^m)'(z))\)，而上述乘积对两列根分别对称。在 \(c=0\)，乘子是一个 \(0\) 和 \(N-1\) 个 \(N\)，故 \(|S(0)|=|1-N^2|^{(N-1)^2}\ge1\)。
2. 周期轨道最大模 \(M\) 满足 \(M^d\le M+|c|\)，故 \(M\le2+|c|\)。于是每条射线上的多项式 \(S(te^{i\theta})\) 由增长率知次数至多 \(D=2m(d-1)N^2\)。在 \(|c|\le2\) 还有 \(M\le2\)，故 \(|\lambda_i|\le L=(d2^{d-1})^m\)。在 \(E_m\) 上至少一个对角因子至多 \(3\epsilon_m\)，所以 \(|S(c)|\le3\epsilon_m(1+L^2)^{N^2}\le e^{-m^3N^2/2}\) 对充分大 \(m\) 成立。
3. 固定射线，把 \(S(te^{i\theta})/S(0)\) 分解为至多 \(D\) 个 \(1-t/\alpha\) 的乘积。达到上述小值时，必有一个因子的模至多 \(\eta=e^{-m^2/(4(d-1))}\)，因为 \(\eta^D=e^{-m^3N^2/2}\)。由 \(0\le t\le2\) 得 \(|\alpha|\le2/(1-\eta)\le4\)，故这个根只贡献长度至多 \(8\eta\) 的径向区间。极坐标积分给 \(|E_m|\le32\pi D\eta\)，右侧关于 \(m\) 可求和。
4. 对连通情形，若父周期 \(m\) 的排斥点有一个长度 \(q\) 的着陆外射线循环，经典 Pommerenke–Levin–Yoccoz 乘子不等式给 \(q\log|\lambda|\le2m\log d\)。所以 \(q\ge 2m\log d/\log(1+\epsilon_m)\) 就迫使 \(c\in E_m\)。有无穷多个不同父周期满足这个阈值的卫星重整化参数，属于 \(\limsup_m E_m\)，故为零测。这里的 \(q\) 是卫星射线循环长度，不能换成任意原始重整化的周期比。

这也澄清了双曲分支路线：有中性周期的参数属于无穷多个 \(E_m\)（取周期的倍数），故为零测；每个 \(\partial H_h\) 上都有中性周期，因为吸引周期取极限后若仍严格吸引，参数就仍在双曲开集内。但这些边界并不穷尽 \(\partial M_2\)。例如 \(-2\in\partial M_2\)，而 \(f_{-2}(w+w^{-1})=w^2+w^{-2}\) 给出其周期点乘子为 \(\pm2^m\)（固定点 \(2\) 为 \(4^m\)），没有中性周期。

**剩余缺口**
Lean 文件只覆盖轨道扰动引理。Tonelli、极坐标积分和可求和集列是 Mathlib 层面的工具；上述乘子消元估计仍需组装，乘子坐标和 PLY 是另外使用的复动力学定理，并非该文件已形式化的结论。本轮确实排除了极端卫星子类，但没有证明一般 \(R_d\) 零测。对二次族，下一步最具体的目标是给实际小拷贝或参数拼图 \(P_h\) 估计 **\(|P_h|\,|A_hv_p|^2\)**；仅有动力平面上的重整化收缩，还没有给出这个参数平面估计。