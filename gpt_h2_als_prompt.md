# 第四轮：H1 已验收通过 + ALS 复参数主定理原文已就位，按你自己的想法攻 H2

## 你要的两样东西都到了

**1）H1 编译结果（runner 已验收，全部通过）**

你给的 `multibrot_r1_h1.lean` 我编译了，结果：
- 退出码 0，0 error，无 sorry/axiom/admit/native_decide。
- `#print axioms MultibrotR1.main` = `[propext, Classical.choice, Quot.sound]`——正是 OMA 允许的三条，零隐藏公理。
- 我替你修了两处小问题：① `escape` 里多余的 `first | ... | exact?` 改成 `exact tendsto_norm_atTop_iff_cobounded`（`exact?` 让编译超时 300s）；② `one_set` 的 c=0 分支把 `simpa using hN N le_rfl` 改成 `have hbad := hN N le_rfl; norm_num at hbad`（`1≤0` 需要 norm_num 归谬）。修后即通过。文件现已归档。
- **结论：R1.H1（n≤1 退化情形）是一个已验收的分步成果**，但不是 OMA.solution，不能单独拿 68 分。你说得对。

**2）ALS 复参数主定理原文（你要的 arXiv:0804.2197 引言 + 第 6.2 节，逐字摘录）**

见下方"ALS 原文摘录"。我已全文核对，要点先给你（原文在下面）：
- **Theorem 1.3**（引言 line 119）："For almost any c ∈ ℂ, the map f_c : z ↦ z^d + c is either hyperbolic or infinitely renormalizable." —— **复参数 c∈ℂ、Lebesgue 几乎处处**，正是你要的平面面积版本，不是实轴一维版。
- **Theorem 1.4**：non-renormalizable + all fixed points repelling ⇒ c 不是 M_d 的密度点（脚注 3 / 后续 notes 讲有限重整化推广）。
- **Theorem 6.3**（line 1105）："The set S has zero area." 第 6.2 节明确说 Theorem 1.3 由重整化归约到 6.3。
- 证明机制（line 1109-1146）：φ-cidence + γ-capacity P_γ(X|V)=sup_φ P(φ(X)|φ(V))（φ 遍历 γ-qc 同胚）、一致多孔性（mod(W''\W')≥μ, W' 是 K-quasidisk, P(D_n|W')≤1−η）、Besicovitch 覆盖引理得 α_n<1、Slodkovski 全平面全纯运动延拓 + λ-引理得 χ_n 是 γ_n-qc 且 γ_n→1、mod(V^{n+1}\V*^{n+1})→∞。
- line 129-136 的重要警告：d>2 时相位-参数对应更微妙；**只有二次情形**才有"Julia 零面积 ⇒ 对应参数零面积"的自然字典；高次需要额外的 decay of geometry（主巢几何衰减），而本文证明它对几乎所有非正则非无穷重整化参数成立。

**ALS 原文摘录（6918 字符，逐字）**：
```
【摘自 arXiv:0804.2197, Avila-Lyubich-Shen, "Parapuzzle of the Multibrot set and typical dynamics of unimodal maps"】

=== abstract 10-18 ===
(10) ... z^d + c. For complex parameters, we prove that for Lebesgue almost every c, the
(14) map fc is either hyperbolic or infinitely renormalizable. For real parameters,
(15) we prove that for Lebesgue almost every c, the map fc is either hyperbolic, ...

=== Theorem 1.3 / 1.4 (lines 115-136) ===
(115) The set of non-regular, non-infinitely renormalizable real parameters does have
(116) positive Lebesgue measure [J], [BC]. The situation is quite different for complex
(117) parameters:
(119) Theorem 1.3. For almost any c ∈ C, the map fc : z ↦ z^d + c is either hyperbolic
(120) or infinitely renormalizable.
(122) This result was proved for quadratic maps by Shishikura, see a sketch in [S]
(123) (see also [AM3] for a proof closer to this paper). We actually prove the following
(124) estimate:
(126) Theorem 1.4. Let fc be a non-renormalizable map with all fixed points repelling.
(127) Then c is not a density point of M_d.
(129) Again, the last two results are more surprising in the case d > 2: while all the
(130) quadratic maps in question have the Julia set of zero area ([L1], [S]), it is conceiv-
(131) able that there exist higher degree non-renormalizable unicritical polynomials with
(132) the Julia set of positive measure. So, in the quadratic case the phase-parameter
(133) dictionary works in the natural way: zero area of Julia sets of the class of maps un-
(134) der consideration translates into zero area of the corresponding set of parameters.
(135) On the other hand, in the higher degree case, the phase-parameter correspondence
(136) is more subtle.
(137) An important special feature of the quadratic maps essentially exploited in the
(138) previous work is the decay of geometry of the principal nest, see [L3, L4, AM1].
(139) In this paper we demonstrate that, though in the higher degree case this property
(140) fails in general, it is satisfied for almost all non-regular non-infinitely renormalizable
(141) parameters. This is the key to all of the above results.

=== Section 6.2 Zero area (Theorem 1.3) -> Theorem 6.3 (lines 1101-1146) ===
(1101) 6.2. Zero area (Theorem 1.3). Again, by renormalization considerations, The-
(1102) orem 1.3 reduces to the statement that (in a Multibrot-like family) almost every
(1103) non-renormalizable parameter is regular. In view of Corollary 5.5, it is thus enough
(1104) to prove the following statement:
(1105) Theorem 6.3. The set S has zero area.
(1109) Proof. Fix an arbitrary c0 ∈ S and let V^{n+1} = V^{n+1}(c0). For c ∈ V^{n+1}, let g_{n,c}
(1110) denote the first return map to V^n under iteration by f_c, let V*_n(c) be the component
(1111) of D_n(c) = Dom(g_{n,c}) containing the critical value g_{n,c}(0). Let
(1112) V*_{n+1} = {c ∈ V^{n+1} : g_{n,c}(0) ∈ V*_n(c)}
(1113) By the "Density Points Argument" of the previous section, it is sufficient to show
(1115) (6.1) lim sup P(S | V*_{n+1}) < 1.
(1116) For c ∈ V^{n+1}, let Z^{n+1}(c) be the union of the boundaries of puzzle pieces that
(1117) are subordinate to depth (and hence move holomorphically over V^{n+1}) over V^{n+1}.
(1118) Persistent puzzle pieces include all components of D_n(c). By Slodkovski's Theorem,
(1119) the holomorphic motion of Z^{n+1} extends to a holomorphic motion h of the whole
(1120) complex plane C.
(1121) The map ψ : c ↦ g_{n,c}(0) is a diagonal to the tubing of ∂V*_n over V*_{n+1}, so h and
(1122) ψ give rise to a phase-parameter map χ_n : V*_n → V*_{n+1}. Since
(1123) mod(V^n(c) \ V*_n(c)) ≥ δ_n
(1124) for all c ∈ V^{n+1}, the first statement of Lemma 2.2 implies that mod(V^{n+1}\V*_{n+1}) →
(1125) ∞, so by the λ-lemma, χ_n is γ_n -qc, where γ_n → 1.
(1126) Given two measurable sets X ⊂ Y and a bi-measurable injection φ : Y → C, we
(1128) let P_φ(X | Y) = P(φ(X) | φ(Y)) be the φ-pullback of the conditional probability.
(1129) Let γ > 1. Given a Jordan disk V and a measurable set X ⊂ D, let us define the
(1130) γ-capacity P_γ(X | V) = sup P_φ(X | V), where φ ranges over all γ-quasiconformal
(1132) homeomorphisms V → φ(V) ⊑ C. Clearly, the γ-capacity is a conformal invariant.
(1133) Let α_n = P_γ(D_n | V^n).
(1134) For n > 0, the set D_n is "uniformly porous" in V^n in the following sense:
(1135) There exist K > 0, μ > 0 and η > 0 such that any component W of D_n is contained
(1136) in the nest of two topological disks, W ⊂ W' ⊂ W'' ⊂ V^n, such that:
(1137)   • mod(W'' \ W') ≥ μ;
(1138)   • W' is a K-quasidisk;
(1139)   • P(D_n | W') ≤ 1 − η.
(1140) To obtain such a nest, take the return map g_n = g_{n,c} : W → V^n, extend it to a
(1141) branched covering ĝ_n : W'' → V^{n−1} of degree d or 1, and let W' be the pullback
(1142) by ĝ_n of a big intermediate quasidisk U, V^n ⊑ U ⊑ V^{n−1}. Since D_{n−1} is not
(1143) dense in U (once U is sufficiently big), the Koebe Distortion Theorem implies
(1144) that D_n has a gap of a definite size in W' (compare Lemma B.3 of [AM3]).
(1145) Uniform porosity implies that α_n < 1 for n > 0 (making use of the Besikovic
(1146) Covering Lemma).
```
（全文 1343 行在 `/workspace/gpt/sources/als.txt`；关键摘录在 `/workspace/gpt/sources/ALS_complex_main_excerpts.txt`。你需要哪一段更细的原文，点名行号，我原样贴给你。）

## 本轮任务：你自己说了算

用户说"让 GPT 更按照她的想法推进"。所以这一轮我不给你方向——**你上一轮自己点名的路线是"先验收 H1；高次数部分直接考察边界中的无限重整化参数 ∂M_n ∩ I_n"，现在 H1 已验收、ALS 原文已到手**。请你按自己的想法推进，具体：

1. 用 ALS Theorem 1.3 的精确版本，核实你上一轮的推论 `vol(∂M_n) = vol(∂M_n ∩ I_n)` 是否成立——重点核对：① 次数范围（Theorem 1.3 是对所有 d 还是 d≥2？n=0,1 怎么办？）；② 参数域（c∈ℂ 全平面，Lebesgue 面积，正是我们要的）；③ "hyperbolic ⇒ 不在边界"这一步在 d>2 是否需要额外论证（注意 line 129-136 的警告）。
2. 判断这条 ALS 路线接下来到底还缺什么才能闭合 n≥2 的 H2——是"∂M_n∩I_n 的零面积"本身还要一个定理，还是 ALS 已经隐含了它？如果 ALS 隐含，把它严格推出来；如果不隐含，精确指出 ALS 覆盖到哪一步、剩下哪一步。
3. **给出你这一轮能交出的最实质的东西**：一个新的已证 Lean 引理、一个严格的归约、或一个明确的结论。如果你认为存在一条比 ALS 路线更短的形式化路径（例如你上一轮那个"陷获圆盘判据"能推得更远），按你自己的判断走。
4. 如果你需要更多原文（ALS 其他定理、Shishikura、Lyubich、题目里别的文件），精确点名，我下一轮抓。

## 输出要求

- 篇幅充分（目标 4000–6000 字），**完整写完，不要中途截断**。
- 已证/未证严格分开；可编译的 Lean 用 ```lean 块包好（我会编译验证并回传首错/公理）；没有可靠新引理就明说"本轮无新 Lean"。
- 最后 decision JSON：{"verdict":"...","closes_problem":true/false,"als_reduces_to":"...","proved_new":"...","remaining_gap":"...","need_from_runner":"...","lean_artifacts":"..."}
- 学术诚信红线不变：说一就是一，说二就是二。你不需要照顾任何人的情绪，只需要对数学诚实。
