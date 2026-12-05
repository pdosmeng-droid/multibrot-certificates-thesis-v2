我先核对两个接口：动力系统里的双曲性怎样排除参数边界，以及 ALS 的几乎处处析取在测度上究竟给出什么。Lean 部分会把尚未形式化的动力学输入留在定理签名里，避免把条件归约误报成 H2。归约已经明确：双曲参数要按临界轨道趋向有限吸引周期或趋向无穷远分开，两种情况都给出不碰边界的参数邻域。还可以把剩余问题再说准一点：只需排除无限重整化参数是**边界本身**的面积密度一点；不必证明它不是整个 Multibrot 集的密度点。文件里我用了局部版本：对任意边界子集 \(S\)，都有 \(\mathrm{vol}(S)=\mathrm{vol}(S\cap I)\)。这让密度点论证可以直接取 \(S\) 为边界与小圆盘的交，不需要先证明 \(I\) 在 Lean 里是 Borel 集。```decision
{"verdict":"H2 严格归约，未闭合","closes_problem":false,"als_reduces_to":"对每个固定 d≥2，证明 vol(∂M_d ∩ I_d)=0","proved_new":"边界子集的局部面积归约；边界密度为 1 的点的等价判据（纸面）","remaining_gap":"无限重整化参数在边界上的平面面积估计","need_from_runner":"编译归约文件并回传公理或首错；补 ALS 第 1–118 行的次数设定","lean_artifacts":"multibrot_r1_h2_reduction.lean，待编译验收"}
```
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

**结论**
等式 **\(\operatorname{vol}(\partial M_d)=\operatorname{vol}(\partial M_d\cap I_d)\) 成立；ALS 没有给出右边是零。** 文件比这个等式多保留了一点：取 `S := frontier M` 得到全边界等式，取 `S := frontier M ∩ D` 则得到每个圆盘内的等式。后者能把下一步要找的几何估计说得更准。`htyp` 是 ALS 输入，`hreg` 是下文证明的动力学输入，两者在 Lean 中都是显式前提。我没有运行本轮文件；已通过机器验收的仍是 H1，不是 H2。

**次数与参数**
固定整数 \(d\ge2\)，记 \(f_c(z)=z^d+c\)，\(x_k(c)=f_c^{\circ k}(0)\)，\(H_d\) 为双曲参数集，\(I_d\) 为 **ALS 意义下**的无限重整化参数集。Theorem 1.3 的复参数版本是：对固定的 unicritical 次数，除去一个二维 Lebesgue 零集，\(c\in\mathbb C\) 满足 \(c\in H_d\lor c\in I_d\)。这里先固定次数，再对参数取几乎处处；不同次数不必使用同一个例外集。测度既不是实轴长度，也不是 Julia 集上的动力学测度或参数边界上的调和测度。它正是题目所需的平面面积。次数口径是非退化的复多项式次数 \(d\ge2\)，不把实单峰族的偶次条件搬过来。就**逐字核验**而言，第 119–120 行只重述了 \(c\) 的量词，没有重述 \(d\) 的全篇约定；归档“每个 \(d\ge2\)”时应把引言首次规定次数的句子一同收录。
\(n=0,1\) 不调用 ALS，也不必为这两次定义“无限重整化”。在题目的轨道定义下，\(n=0\) 时第一步以后恒为 \(1+c\)，故 \(M_0=\mathbb C\)，边界为空。\(n=1\) 时 \(x_k(c)=kc\)，故 \(M_1=\{0\}\)，边界是单点而不是空集。这两个边界的面积均为零，直接使用已验收的 H1。

**双曲参数**
首先处理逃逸，这同时核对了“临界轨道有界”和题目中“不趋向无穷远”的接口。给定 \(c_0\)，取 \(C=|c_0|+1\)、\(R=C+2\)。对 \(|c-c_0|<1\) 和 \(r=|z|\ge R\)，有 \(|f_c(z)|\ge r^d-C\ge r^2-C\ge r+1\)。所以只要某步超过 \(R\)，此后模长至少逐步增加 \(1\)，不可能再返回。特别地，不存在“轨道无界但不逃逸”的第三种情形。若 \(c_0\) 处轨道逃逸，选有限的 \(N\) 使 \(|x_N(c_0)|>R\)；\(x_N(c)\) 是参数的多项式，这个严格不等式在 \(c_0\) 的某邻域内仍成立。邻域中的参数因此全在 \(M_d\) 外。这里需要的是**邻近参数共用**的逃逸半径，单说 \(c_0\notin M_d\) 还不足以排除它属于边界。
对双曲多项式，用“临界点均被吸引周期吸引”的等价刻画，在黎曼球面上把无穷远也算作可能的吸引点。此族只有一个有限临界点 \(0\)，重数 \(d-1\) 不增加要控制的轨道数。若它趋向无穷远，已由上一段排除边界。若它趋向有限吸引周期，设周期为 \(p\)，取该轨道子列趋近的周期点 \(a\)，记 \(F_c=f_c^{\circ p}\)。因为 \(F_{c_0}(a)=a\) 且 \(|F_{c_0}'(a)|<1\)，可选 \(|F_{c_0}'(a)|<q<1\) 和 \(r>0\)，使闭盘 \(K=\overline D(a,r)\) 上有 \(|F_{c_0}(z)-a|\le q|z-a|\)。这直接来自 \(a\) 处的导数定义。于是 \(F_{c_0}(K)\) 距盘外至少有 \((1-q)r\) 的余量。
由 \((c,z)\mapsto F_c(z)\) 联合连续和 \(K\) 紧，稍改参数仍有 \(F_c(K)\subset D(a,r)\)。另选有限的 \(k\) 使 \(x_k(c_0)\in D(a,r)\)，再缩小参数邻域，便对整个邻域有 \(x_k(c)\in K\)。此后第 \(k+mp\) 步都留在 \(K\)；中间各步留在有限个紧集 \(f_c^{\circ j}(K)\)、\(0\le j<p\) 的并中。因此整个轨道有界，\(c_0\in\operatorname{int}M_d\)。得到的准确结论是 \(H_d\subset\operatorname{int}M_d\cup\operatorname{int}(M_d^c)\)，**不是** \(H_d\subset\operatorname{int}M_d\)，更没有用到“每个内部参数均双曲”。这段证明对 \(d>2\) 不变。ALS 第 129–141 行警告的是从动力平面的面积和几何推到参数平面的步骤；这里用的是有限次迭代对参数的连续性，没有作那种转移。

**面积归约**
写 \(B=\partial M_d\)，\(\lambda=\operatorname{vol}_{\mathbb C}\)。ALS 给出 \(\lambda(N)=0\)，其中 \(N=\mathbb C\setminus(H_d\cup I_d)\)。上面的动力学论证给出逐点的 \(B\cap H_d=\varnothing\)。两者合起来恰好是 **\(B\setminus I_d\subset N\)**：一个边界点若不无限重整化，就只能落在 ALS 的例外集中。不能固定任意一个边界点后对它直接使用“几乎处处”，也不能把包含号改成 \(B\subset I_d\)。对任意 \(S\subset B\)，因 \(S\setminus I_d\) 为零集，单调性与次可加性给出 \(\lambda(S\cap I_d)\le\lambda(S)\le\lambda(S\cap I_d)+0\)。既不用做无穷测度的减法，也不需要先给 \(I_d\) 证明一个 Borel 性质。文件中的 `measure_congr` 实现的就是这个零集修改论证。

**未证部分**
第 1101–1105 行说明了第 6.3 定理在证明中的用途：重整化归约后，处理几乎每个**不可重整化**参数的正则性。有限次重整化有最后一次，可以归约到不可重整化情形；无限塔没有这样一层。第 1109 行从 \(c_0\in S\) 出发，第 1115 行要压低的是 \(S\) 在相应参数块中的相对面积。没有一行把这个估计的适用对象换成了 \(B\cap I_d\)。同样，第 1.4 定理的“不可重整化且所有不动点排斥”也不是无限重整化参数满足的前提。因而不能把某些返回域的孔隙、\(\gamma_n\to1\) 或模数趋于无穷直接记作无限塔参数的面积损失。即使在一个嵌套模型中证明每层保留比例都严格小于 \(1\)，若没有损失量的控制，层层保留比例的乘积也未必为零。
有一个简单检验，能看清这个缺口不是措辞问题。在平面取 \(M=K\times[0,1]\)，其中 \(K\subset[0,1]\) 是正长度的闭无处稠密集。则 \(B=M\) 且 \(\lambda(B)>0\)。令 \(H=\mathbb C\setminus M,\ I=M\)，此时每一点都属于 \(H\cup I\)，\(H\) 甚至开且稠密，并完全避开边界；但是 \(\lambda(B)=\lambda(B\cap I)>0\)。这不是多项式反例，只说明文件的两个输入在逻辑上不能决定共同面积的值。若要闭合 H2，必须再使用无限重整化**参数**的性质。证明整个 \(I_d\) 零面积当然够，但比这里需要的更强。

**下一步判据**
我会把接下来的目标定为**排除边界的面积密度为 \(1\) 的点**，而不是照搬第 1.4 定理去排除 \(M_d\) 的密度点。具体地，置 \(q_B(c,r)=\lambda(D(c,r)\cap B)/\lambda(D(c,r))\)。有严格等价式：\(\lambda(B)>0\ \Longleftrightarrow\ \exists c\in B\cap I_d,\ \lim_{r\downarrow0}q_B(c,r)=1\)。正向：\(B\) 闭，Lebesgue 密度定理说明它的非密度点在 \(B\) 中仅占零面积；再删去零集 \(B\setminus I_d\)，正面积集合不会被删空。反向：若有这样一个点，某个正半径圆盘内 \(B\) 已占正面积。由局部面积等式，每个圆盘内把分子中的 \(B\) 换成 \(B\cap I_d\)，数值也不变。这一判据是纸面结论，未声称上述 Lean 文件已形式化密度定理。
因此，一个足够具体的估计是：对每个 \(c\in B\cap I_d\)，找到 \(\eta(c)>0\) 和 \(r_j\downarrow0\)，使 \(\lambda(D(c,r_j)\setminus B)\ge\eta(c)\lambda(D(c,r_j))\)。不必所有参数共用一个 \(\eta\)，也不必在每个尺度都成立。关键区别在于：**缺掉的是边界，不必缺掉整个 \(M_d\)**。例如，若能在这些参数圆盘内找到半径至少为 \(\varepsilon(c)r_j\) 的陷获参数盘，那么即使那些盘全在 \(M_d\) 内，也已给出 \(\eta(c)=\varepsilon(c)^2\)。逃逸参数盘同样有效。上面的陷获判据只证明了给定吸引参数附近有一个开邻域，没有证明这样的邻域在无限重整化点附近占可控的面积比例。这就是它能帮助 H2 的位置，也是它目前停下的位置。
H2 包含 \(d=2\)，闭合它就会回答通常的 Mandelbrot 集边界平面面积问题；满 Hausdorff 维数不决定这个面积。本轮不提交 `OMA.solution`。请编译上面的文件并回传 `#print axioms MultibrotR1H2.main` 或首错；文字归档只需再取 [als.txt](/workspace/gpt/sources/als.txt) 第 1–118 行以核对次数约定，暂不需要继续抓第 6.3 定理的证明后半段。

```decision
{"verdict":"H2 严格归约，未闭合","closes_problem":false,"als_reduces_to":"对每个固定 d≥2，证明 vol(∂M_d ∩ I_d)=0","proved_new":"边界子集的局部面积归约；边界密度为 1 的点的等价判据（纸面）","remaining_gap":"无限重整化参数在边界上的平面面积估计","need_from_runner":"编译归约文件并回传公理或首错；补 ALS 第 1–118 行的次数设定","lean_artifacts":"multibrot_r1_h2_reduction.lean，待编译验收"}
```