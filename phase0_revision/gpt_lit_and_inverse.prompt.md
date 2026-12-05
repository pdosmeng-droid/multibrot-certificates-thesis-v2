# 兜底任务（Gemini 通道阻塞转 GPT）：文献对照 + 逆向量词定位

你在 Phase 0 审计中把"卫星分岔逆向量词"标为 NEEDS_LIT。Gemini 通道现故障（账户池耗尽），转由你基于下面**已取得的真实文献摘录**给出判断。纪律不变：只依据摘录，不得编造文献编号/DOI/页码；摘录不足以判定的写"无法判定/出处待核"。未取得全文的文献（Milnor、Douady–Hubbard、Basu–Pollack–Roy）不参与比对。

## 任务 1：原创性文献对照（基于摘录）
论文定位：可判定性=已知(S)；定理A(无路径卫星认证)=候选新(N)；伴随恒等式 1/F_m'(x)=T_m(x)psi_x'(0)；定理B dist(c,Z(F_q))<=2^((5q-1)/2)|F_q(c)|=候选新(N)。

### Lau–Schleicher《Internal Addresses...》(arxiv math/9411238) 摘录
```
                                                      INTERNAL ADDRESSES OF THE MANDELBROT SET
                                                          AND GALOIS GROUPS OF POLYNOMIALS
                                                    continuation, and Galois groups of certain polynomials.
                                                       Internal addresses are a convenient and efficient way of describing the combinatorial
                                                    structure of the Mandelbrot set, and of giving geometric meaning to the ubiquitous
                                                    kneading sequences in human-readable form (Sections 3 and 4). A simple extension,
                                                    angled internal addresses, distinguishes combinatorial classes of the Mandelbrot set
                                                    and in particular distinguishes hyperbolic components in a concise and dynamically
                                                       This combinatorial description of the Mandelbrot set makes it possible to derive
                                                    existence theorems for certain kneading sequences and internal addresses in the Man-
                                                    delbrot set (Section 6) and to give an explicit description of the associated parameters.
                                                    points and to determine Galois groups of certain polynomials (Section 7).
                                                       Through internal addresses, various areas of mathematics are thus related in this
                                                    manuscript, including symbolic dynamics and permutations, combinatorics of the
                                                            2. Background                                                             2
                                                            3. Internal Addresses of the Mandelbrot Set                               4
                                                            4. The Geometry of Internal Addresses                                    12
                                                            5. Proofs about Internal Addresses                                       15
                                                            6. Narrow Components and Admissibility                                   22
                                                2010 Mathematics Subject Classification. 37F20; — 30D05, 37E15, 37F10, 37F45, 12F10.
                                                Key words and phrases. Internal address, Mandelbrot set, symbolic dynamics, kneading sequence,
                                             admissibility,
```
### Levin《Multipliers of Periodic Orbits...》(arxiv math/0702011) 摘录
```
                                            Multipliers of periodic orbits of quadratic polynomials
                                                           and the parameter plane
arXiv:math/0702011v1 [math.DS] 1 Feb 2007
ternal arguments tm of successive bifurcations step by step, by continuity in the
corresponding dynamical planes and in the parameter plane (with help of Yoc-
coz’s bound). Next statement makes explicit the two sides of Douady-Hubbard’s
multiplier of the periodic orbit of fc , which is attracting for c ∈ W m , and ψm
denotes an inverse to log ρW m , then the first inequality in ( 2) ensures that ψm ex-
tends as a holomorphic function to a disk of radius proportional to nm /qm around
3       Proof of Theorem 3
3.1      Derivative of multiplier and Ruelle operator
The proof is based on the following result, see Theorem 2 of [11]. Consider the
                                  ′
be the inverse map. Note that φ has a singularity at the vertex p of every needle
(i.e. the image by B of a critical point of Gc ), but it is of the type |w − p|−1/2 , i.e.
    Let us estimate |c|. By Comment 1, (a), Gc (0) ≤ n−1 . If Jc is connected, then
|c| ≤ 2. Otherwise the function Ψc which is inverse to the Bottcher coordinate
Bc of fc extends in a univalent fashion to the disk {|w| > exp(Gc (0))}. Besides,

The map ρW from W onto the unit disk c 7→ ρW (c) has an inverse, which we
denote by c = ψW (ρ). It is defined so far in the unit disk.
    (b) ψ is univalent in some domain if it takes values in a simply connected
domain in the c-plane where the function ρ(c) (local inverse to ψ) is well-defined.
Let us choose as such a domain in the c-plane the wake of W . The choice is correct
the limb L(W, t),
    (b) the inverse ψW to the map ρW extends to a univalent function defined in
the union of the unit disk and the domain exp(B(2πit, d)).
extend to holomorphic functions in c near c0 (in fact, in the whole wake of W ).
As we know the multiplier ρ(c) is injective near c0 . Denote the inverse function
by ψ(ρ), ψ(exp(2πt0 )) = c0 . ψ is well defined in Ω̃n , that includes the unit disk
```
### Levin《On an Analytic Approach to the Fatou Conjecture》(2002) 摘录
```
complex plane. We give sufficient conditions for f toP
                                                     have no measurable invariant linefields
                                                               n 0
on its Julia set. We also prove that if the series     n≥0 1/(f ) (c) converges absolutely,
then its sum is non-zero. In the proof we use analytic tools, such as integral and transfer
(Ruelle-type) operators and approximation theorems.
that a quadratic polynomial f can be approximated by hyperbolic quadratic
polynomials if and only if f has no (measurable) invariant linefield on its
Julia set. Thus the Fatou conjecture is reduced to the problem whether f
can carry such a linefield. For the quadratic family, the Fatou conjecture is
also equivalent to the following conjectural picture: every component of the
          c0 = 0,     c1 = f (0) = c,     c2 = f 2 (0) , . . . , cn = f n (0), . . .
the forward iterates of the critical point c0 = 0. By the assumptions, all cn
are in J.
so that the total variation of the measure νn is 1.
    Theorem 1. Assume that f admits an invariant linefield on its Julia
set J. Assume that
(∗)                               (f ni −1 )0 (c)∆ni → ∞
in the weak topology.
    If cni → c0 then νni → 0 without the assumption (∗) (which holds auto-
matically in this case).
same method as in the proof of Theorem 1 works (in the case cni → c0 ) to
prove that if (∗) does not hold then f has no linefields (see Remark 3 and
Theorem 2).
                (c)| converges to a finite limit ∆) then (f n )0 (c) → ∞, and, by
Theorem 1, if f has an invariant linefield, then the sequence νn converges
to the zero measure. On the other hand, in this case νn converges to the

which is non-zero (it is purely atomic). Therefore, we have the first part of
the following
   Corollary 1. Assume that the series
                         X         1
converges. Then:
   (a) f has no invariant linefields on its Julia set.
   (b) the series
converges to a non-zero number S∗ 6= 0.
    Remark 2. Corollary 1(a) is not new: in [BS] and in [R-L] stronger
    See also Section 4, Remark 13.
    Remark 3. Having Corollary 1, we can assume in Theorem 1 that ∆n →
∞. In particular, condition (∗) holds if the sequence (f ni −1 )0 (c) stays away
from zero. Moreover, the following statement shows that if cni → c0 and
condition (∗) does not hold then f has no invariant linefields. (This implies,
for example, that if cni → c0 then (∗) can be dropped in the statement of
point c0 for any sequence ni (i.e. c0 is not recurrent) then it is well known
that f has no invariant linefields.
   Theorem 2. (a) If cni → c0 and the sequence (f ni −1 )0 (c)∆ni does not
tend to infinity, then f has no invariant linefields.
   (b) Let (c−n )n≥1 be a sequence of pre-images of the crit
```

## 任务 2：卫星分岔逆向量词定位
所需结论：设 u 是父双曲分支在乘子 ζ(本原 k 次单位根)方向的端点，"以 u 为乘子坐标 1 的根点的精确周期 pk 分支恰有一个且就是指定子分支"。判断这是否是标准结果，给出你可能知道的经典出处（作者+定理大意；不能确认编号则写"出处待核"），以及论文需补写的假设。

## 输出格式（严格，两个 fenced block）

```lit
[{"claim":"定理A|伴随恒等式|定理B","prior":"对应已有结果或'全文未取得'","source":"文献+可核验位置(来自摘录)","same":"相同点","new":"本文新增","verdict":"全新|定量加强|已知工具新组合|直接推论|疑似重复|无法判定","basis":"依据","confidence":"高|中|低"}]
```

```inverse
{"is_standard":"是|否|不确定","statement":"精确陈述","source":"经典出处(作者+章节/定理大意)，不能确认编号写'出处待核'","extra_assumptions":["需补假设1"],"verdict":"担忧成立需补文献|担忧不成立现有引用足够|无法判定","confidence":"高|中|低","basis":"依据"}
```
控制输出 5000 tokens 内。
