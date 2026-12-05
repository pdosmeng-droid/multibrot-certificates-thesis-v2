当前会话没有读取工作区的工具，我看不到所列文件的正文；前三轮的结果只能按你转述的编译状态引用。我会从临界轨道定义独立推导，并把新结论和仍缺的面积估计分开。请 runner 在方便时贴出 `agent_mandelbrot.txt` 和三个已编译文件的原文，这是核对 Lean 接口所需的原始数据，不需要分析或筛选。我先检查一个不依赖这些接口的子问题：有限次迭代能否给出带显式半径的内部参数证书。我得到了一条直接用面积密度的路线。把第 \(m\) 次临界迭代超过半径 \(2\) 的量写成非负次调和函数，圆盘平均不等式就能用“盘内逃逸参数的面积比例”控制它在半径减半后的上界。现在要核对的是：这个控制连续用多少次，能抵消迭代次数带来的增长。这个估计能排除一整类参数：在 Multibrot 集的面积密度一点，半径 \(2^{-k}\) 的盘内，首次能找到逃到半径 \(3\) 以外的参数，所需迭代次数与 \(k\) 的比值趋于无穷。它还不能排除更慢的逃逸；二次族的 \(c=1/4\) 就能用初等递推检验这种情形确实发生。有限逃逸时间还能给出更强的估计。若“前 \(m\) 步都没逃出”的最大圆盘在下一步缩短了 \(s\)，圆盘均值公式能检出面积至少为常数乘 \(s^2\) 的参数，而且这些参数只可能在第 \(m+1\) 或 \(m+2\) 步首次逃逸。这样可以跨 \(m\) 求和，而不反复计算同一片外部面积。两步逃逸层每个参数至多落入两次。用平面覆盖引理把局部面积不等式积分后，我得到一个充分条件：若这些层的面积平方根可求和，则目标成立。现有论证无条件给出的是面积本身可求和，两者之间仍有实质缺口。下面的 Lean 独立文件会把轨道常数和半径递推单独列出，面积论证则给出逐项可核的公式。```decision
{"verdict":"ADVANCED","advance":"得到有限逃逸层的面积不等式：不逃逸圆盘的相对半径损失 x_m，对面积几乎处处的有界参数属于每个 ℓ^p（p>2）。若两步逃逸层的面积平方根可求和，则目标成立。","closes_problem":false,"score_68_chance":"低","lean_artifacts":"下方独立 scratch 文件 multibrot_escape_layers.lean，编译 next_two 与 tail_bound；不是 main 提交文件，尚未实机验证。","reason":"闭合需要几乎处处的 ℓ¹ 控制。逃逸层面积可求和不蕴含其平方根可求和，二次族的这个缺口仍在。"}
```

```lean
import Mathlib
open scoped BigOperators
namespace MultibrotEscapeLayers

def P (d : ℕ) (w : ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => (P d w n) ^ d + w

theorem next_two (d m : ℕ) (hd : 2 ≤ d) (w : ℂ) (hw : ‖w‖ ≤ 3)
    (hm : ‖P d w m‖ ≤ 3) :
    ‖P d w (m + 1)‖ ≤ (3 : ℝ) ^ d + 3 ∧
    ((5 : ℝ) / 2 < ‖P d w (m + 1)‖ → 3 < ‖P d w (m + 2)‖) := by
  constructor
  · calc
      ‖P d w (m + 1)‖ ≤ ‖(P d w m) ^ d‖ + ‖w‖ := norm_add_le _ _
      _ ≤ _ := by rw [norm_pow]; exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) hm d) hw
  · intro hb
    have he : P d w (m + 2) - w = (P d w (m + 1)) ^ d := by
      change ((P d w (m + 1)) ^ d + w) - w = _
      abel
    have hn := norm_sub_le (P d w (m + 2)) w
    rw [he, norm_pow] at hn
    have hp : ‖P d w (m + 1)‖ ^ 2 ≤ ‖P d w (m + 1)‖ ^ d :=
      pow_le_pow_right₀ (by linarith : 1 ≤ ‖P d w (m + 1)‖) hd
    nlinarith only [hp, hn, hw, hb, sq_nonneg (‖P d w (m + 1)‖ - 5 / 2)]

theorem tail_bound (r x : ℕ → ℝ) (hr : Antitone r) (hx : ∀ j, 0 ≤ x j)
    (h : ∀ j, r j - r (j + 1) = r j * x j) (m k : ℕ) :
    r m - r (m + k) ≤ r m * ∑ j ∈ Finset.range k, x (m + j) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add]
    have ht := mul_le_mul_of_nonneg_right (hr (show m ≤ m + k by omega)) (hx (m + k))
    change r m - r ((m + k) + 1) ≤ _
    linarith only [ih, h (m + k), ht]

end MultibrotEscapeLayers
```

**局部面积估计**
固定 \(d\ge2\)，写 \(M=\mathrm{multibrotSet}(d)\)，\(P_t(w)\) 如代码。令 \(T(w)=\min\{t:|P_t(w)|\ge3\}\)，未命中取 \(\infty\)。则 \(M=\{T=\infty\}\)，且在 \(M\) 上所有迭代的模都不超过 \(2\)：一旦模达到 \(a>2\) 且 \(a\ge|w|\)，往后每步至少乘 \(a-1>1\)；若 \(|w|>2\)，第一步就满足此条件。

对 \(c\in M\)，定义 \(r_m=\min(1,\operatorname{dist}(c,\{T\le m\}))\)，空集距离取 \(\infty\)，并记 \(x_m=(r_m-r_{m+1})/r_m\)。有限逃逸集 \(\{T\le m\}\) 闭，故 \(0<r_m\le1\)。令 \(D=B(c,r_m)\)，\(E_m=\{w:|w|\le3,\ T(w)\in\{m+1,m+2\}\}\)。关键不等式是
\[
                 |D|\,x_m^2\ \le\ K\,|D\cap E_m|,\qquad K=2\cdot3^d+1 .
\]
这里 \(|D|\) 表示面积。证明：若 \(s=r_m-r_{m+1}>0\)，取距离 \(c\) 最近的 \(z\in\{T\le m+1\}\)。则 \(|z-c|=r_{m+1}\)、\(T(z)=m+1\)，且 \(B=B(z,s)\subset D\)。在 \(B\) 上有 \(T>m\)、\(|w|\le3\)，故 \(|P_{m+1}|\le3^d+3\)；在 \(B\setminus E_m\) 上更有 \(|P_{m+1}|\le5/2\)，否则下一步的模大于 \((5/2)^2-3>3\)。对多项式 \(P_{m+1}\) 用圆盘均值公式：
\[
  3|B|\le |P_{m+1}(z)|\,|B|\le\int_B |P_{m+1}|
  \le \tfrac52|B|+(3^d+\tfrac12)|B\cap E_m|.
\]
用 \(|B|=\pi s^2=|D|x_m^2\) 即得结论；\(s=0\) 时不等式直接成立。

**求和与缺口**
对满足 \(x_m(c)>a>0\) 的中心，用 \(5r\) 覆盖引理选取不交的 \(D_i\)，其五倍盘覆盖这些中心。因此
\[
 |\{c\in M:x_m(c)>a\}|\le\min\bigl(|M|,\ 25K\,|E_m|/a^2\bigr).
\]
每个参数至多属于两个 \(E_m\)，故 \(\sum_m|E_m|\le18\pi\)。对上式按 \(p a^{p-1}\,da\) 在 \((0,1)\) 积分，得到 \(\int_M\sum_m x_m^p\le 25K\,p/(p-2)\sum_m|E_m|<\infty\)（\(p>2\)）。这也给出逃逸速度限制：几乎处处有 \(\log(1/r_N)=o(N^{1/2+\varepsilon})\) 对每个 \(\varepsilon>0\) 成立，因为最终 \(-\log(1-x_m)\le2x_m\)，再对前 \(N\) 项用 Hölder，取可数的 \(p\downarrow2\)。

**真正需要的是 \(\ell^1\)。** 若 \(\sum x_m<\infty\)，取尾和小于 \(1/2\)，则 `tail_bound` 给出所有 \(r_{m+k}\ge r_m/2\)，于是 \(B(c,r_m/2)\subset M\)。反之，内点有 \(\inf r_m>0\)，由半径差的望远镜求和即得 \(\sum x_m<\infty\)。对分布上界中的最小值按 \(da\) 积分，有 \(\int_M x_m\le10\sqrt{K|M|\,|E_m|}\)。所以 **\(\sum_m\sqrt{|E_m|}<\infty\)** 是一个只涉及有限迭代层的充分条件，但本轮没有证明它。已有的 \(\ell^p\) 结论也不能替代 \(\ell^1\)：数列 \(1/(m+2)\) 就区分二者。

Lean 文件只处理轨道常数与半径递推；均值、覆盖、积分部分是上面的数学证明，没有声称已在 Lean 中拼接。当前会话不能读取所列历史文件或运行编译。最后缺的是实际逃逸层的面积估计，不是一个待查的 Mathlib 引理；**未闭合，不能提交 68 分证明。**