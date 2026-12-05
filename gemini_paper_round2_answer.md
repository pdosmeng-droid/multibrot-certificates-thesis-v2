```decision
{"tool_A":"S_on_decidability__N_candidate_on_explicit_certificate","companion_lemma":"N_candidate_pending_Levin_FundMath171","submit":"yes_as_arXiv_note_after_one_more_check","next_fetch":"Levin, On an analytic approach to the Fatou conjecture, Fund. Math. 171 (2002) 177-196","claim_priority":false,"lean_file_this_round":"none"}
```

## 1. 新颖性判定

**工具 A，要分两层看：**
- **"能不能判定"这一层算 S。** 卫星子中心是代数数，带角内部地址可以区分双曲分量（Lau–Schleicher Thm 3.9）。再加上外角或 Hubbard 树算法，"给定候选点，判定它是哪个分量的中心"在原理上早就能做到。这一层不能主张新意。
- **"显式、不跟踪路径的证书"这一层，暂判为 N 候选。** 输入是有限 jet、标记的父中心和内角，输出是带显式常数的判据。已核的两篇里都没有这样的程序，方向也相反。
- **BPR 的地位因此降低。** 只要不主张"可判定性"，roadmap 连通判定就杀不到这一层，它从头号杀手降为"引用即可"。

**伴随引理，暂判为 N 候选。**
- Levin 乘数论文里的 (10) 是 ρ'/ρ 的恒等式，是对轨道点 b_k 做部分分式。它不是 1/F'_m = T_m·ψ'_x(0)，也不是对中心根做的 1/F_q 部分分式。
- 但面积论证 Σ|ψ'_x(0)|² ≤ 4 很初等，属于"像是有人做过"的类型。
- **缺口只剩 Levin Fund. Math. 171 这一篇。** 它明确用到 1/(fⁿ)' 型级数，最可能先占这个引理。

## 2. 写作口径（可直接用）

> "The decidability of identifying satellite centers is classical (via angled internal addresses). Our contribution is an explicit, path-free certificate with effective constants, together with an elementary distance bound dist(c, Z(F_q)) ≤ 2^{(5q−1)/2}|F_q(c)|, which we could not locate in the literature."

另外的规则：
- 不用 "first"、"new method"。
- 若 Fund. Math. 171 里出现了同一个恒等式，把 "which we could not locate" 改成 "a variant of [Levin 2002]"。

## 3. 论文骨架

**标题候选**
- *A path-free certificate for satellite centers of the Mandelbrot set*
- *Effective identification of satellite hyperbolic centers via Gleason polynomials*

**主定理**按以下形式写。具体量词和常数必须从已经编译通过的 Lean 陈述逐字抄，不凭记忆补：
> 设 W 是周期 n、中心为 c₀ 的双曲分量，p/q 为既约分数。若候选点 c 满足 |F_{qn}(c)| < ε(n,q) [显式]，且满足有限 jet 条件 J(c, c₀, p/q) [显式]，则 c 恰是 W 的 p/q 卫星子分量的中心。反之，该中心一定满足这两个条件。

**结构**
- §1 引言：已知的部分（内部地址、Levin）和本文的增量，按上面的口径写。
- §2 预备：Gleason 多项式、乘子映射 ψ_W、卫星分岔。
- §3 伴随引理：1/F'_m 恒等式、面积不等式、部分分式，最后得到距离界。放正文。它短、自成一体，也是最可被引用的部分。
- §4 证书与主定理证明。
- §5 算法、复杂度，以及小周期的例子。
- §6 Lean 形式化：列出定理名、编译版本（Lean 4.33.1 + Mathlib）、公理清单（仅 propext / Classical.choice / Quot.sound），并明确写出哪些部分没有形式化。
- 附录：数值表、代码仓库链接。

**Lean 的定位**是"证书可靠性的机器核验"，不是贡献主体。只主张实际编译通过的部分；凡是依赖 Mathlib 里缺失的复动力学结果（如 ψ_W 单叶）而作为假设引入的，都要在 §6 里逐条写出来。

## 4. 下一步只抓一篇

**G. Levin, "On an analytic approach to the Fatou conjecture", *Fundamenta Mathematicae* 171 (2002), no. 2, 177–196.**
- impan 的链接失效了，可以试：arXiv 按作者 Levin 加标题检索、作者主页，或期刊 DOI 页（10.4064/fm171-2-5，我不确定这个 DOI 准确，请以期刊页为准）。
- 重点核：§2–3 里是否出现对中心根的 1/F_q 部分分式，以及 Σ|ψ'|² 型面积界。

如果还有余力，备选是 Milnor, "Periodic orbits, external rays and the Mandelbrot set"（Astérisque 261, 2000；arXiv:math/9905169），用来核工具 A 是否已被组合方法以显式形式覆盖。

## 5. 值不值得投

**值得，前提是把主张从"可判定"挪到"显式证书 + 距离界"。** 按目前材料，A 的可判定性已降为 S，但论文不靠这一层。

最坏情况是 Fund. Math. 171 先占了伴随引理。那时论文退化为"已知恒等式 + 显式证书 + 形式化"，仍够 arXiv note，但要降调，作为形式化与有效性的说明来写。

本轮不交 Lean 文件，因为这轮没有新的可编译内容需要提交。