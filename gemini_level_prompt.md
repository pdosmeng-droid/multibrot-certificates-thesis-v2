# 新问题：成果级别 + 能否写完整论文 + 署名

这是你（Gemini）在上一轮任务里对一批工具的评估的续问。你没有跨调用记忆，
所以下面把你自己在前三轮里的结论**原样内嵌**，作为你自己的判断基础。请基于它们回答，不要推翻重来。

----- 你第 1 轮评估（原样）-----

```decision
{"choice":"A：预定阶卫星边判支（用 R2 的单一 Q 版本）；同轮的 Gleason 残差-距离界作为伴随引理","novelty_status":"未查重，不认领首创；只认领为项目内新工具","publishable":"现在只到 arXiv note 级；锐化并做实验后才够短文","main_risk":"可判定性本身大概率已知，新意只在判据的形式","lean_scope":"Lean 只验证了收尾的介值/乘积分离引理，没有验证乘数映射和卫星唯一性"}
```

**1. 选哪个**
选 A，用 R2 的单 \(Q\) 版本，因为它比 R12 干净：父、子两侧共用同一个整系数多项式，误差也统一定。

理由：A 是唯一被归为“值得查重”的工具。输入输出能写成一个封闭定理：截断阶 \(N\) 只依赖 \((p,\zeta)\)，接受值 \(<3d\)、拒绝值 \(>5d\)，中间有间隙。

同轮的 \(\operatorname{dist}(c,Z(F_q))\le2^{(5q-1)/2}|F_q(c)|\) 放进来作伴随引理。它短、显式、无条件，单独看可能比 A 更稳。

**2. 新在哪、可能被谁覆盖**
可能的新意：
- 不做路径追踪，不需预知分岔点；
- 阶数先验可定；
- 因为有间隙，区间算术就能严格实现。

先说清楚：**“可判定”本身几乎肯定不新**。两条已知路线：
- 组合路线：外角、内地址、Hubbard 树都能算出中心的组合信息。
- 半代数路线：分量闭包可以表成半代数集的连通分支，roadmap 算法原则上就能判。

最可能的覆盖来源：
- 判定部分：Basu–Pollack–Roy；Lau–Schleicher 的内地址；Poirier 的 Hubbard 树分类。
- 残差界：Levin。他用过 \(1/F_n\) 的部分分式展开，以及 \(F'_n\) 与乘数导数的关系。

另外两点要诚实写进文中：
- 这里的 \(N\) 经 \(d^D\) 步后大到无法实用，实用上不敌 Newton 法或 spider 算法。
- 数学上用到的都是初等工具：多项式下界、Cauchy 估计、Taylor 截断，再加经典的卫星唯一性。

**3. 查重清单（请抓原文）**
1. **Basu–Pollack–Roy**，*Algorithms in Real Algebraic Geometry*，第 2 版，roadmap 和连通点判定两章（约第 15–16 章）。
   - 要抄：连通性判定定理及复杂度界。
   - 判定标准：若“\(\psi_a(\zeta)\) 是否属于 \(r\) 所在分量的闭包”能直接归约成该算法，A 就降为 S，只剩“先验阶数、无追踪”这一形式差别。
2. **Lau–Schleicher**，*Internal addresses in the Mandelbrot set and irreducibility of polynomials*，IMS preprint 1994/19。
   - 判定标准：是否从中心的有限精确数据判定卫星关系。
3. **Poirier**，*On postcritically finite polynomials, Part 2: Hubbard trees*，IMS preprint 1993/7。
   - 判定标准：是否给出从精确代数中心到组合信息的算法。
4. **Hubbard–Schleicher**，*The spider algorithm*，Proc. Symp. Appl. Math. 49（1994）。
5. **Milnor**，*Periodic orbits, external rays and the Mandelbrot set*，Astérisque 261（2000）；Milnor，*Hyperbolic components*，Contemp. Math. 573（2012）。
   - 要抄：卫星唯一性和根点的准确表述，作为引用依据。
6. **Douady–Hubbard**，Orsay 讲义中关于乘数映射是同构、能延拓到闭包的那几讲。
7. **G. Levin**，*On an analytic approach to the Fatou conjecture*，Fund. Math. 171（2002）；Levin，*Multipliers of periodic orbits of quadratic polynomials and the parameter plane*，Israel J. Math. 170（2009）。
   - 判定标准：若其中已出现 \(1/F'_m=T_m\psi'(0)\)、\(\sum|\psi'|^2\le4\)，或等价的距离界，伴随引理就降为 S。
8. **Beltrán–Leykin**，*Certified numerical homotopy tracking*，Exp. Math.（2012）；Smale α 理论（BCSS 一书）。
   - 用途：认证路径追踪是 A 的直接对照。
9. **Schleicher–Stoll**，*Newton's method in practice*，Topology Appl.（2017）；**Hubbard–Schleicher–Sutherland**，Invent. Math.（2001）。
   - 用途：实用的中心枚举方法，作为对照基准。

**4. 够不够写**
- **现状**：够一篇诚实的 arXiv note，标题方向如“对二次族双曲中心的一个无路径、先验阶数的卫星边认证判据”。前提有三：
  - 明说可判定性已知；
  - 把 Lean 的范围写清，只覆盖收尾引理；
  - 残差界单列为命题。
- **要到可投短文**（如实验数学或计算动力学方向），还缺以下几项：
  - (a) 用卫星根点在 \(Q\) 中的局部重数（可借横截性结果）替换 \(d^D\) 这一步，把 \(N\) 降到可算；
  - (b) 对 \(q\le10\) 左右做区间算术实现，和已知中心表对照；
  - (c) 与 roadmap 做显式复杂度比较，或者证明 roadmap 给不出这种“先验阶数”的输出形式。
- **若查重后两项都被覆盖**：A 和残差界都降为 S，就只剩一篇“已知结果的显式、可形式化重述”，不建议投稿。


----- 你第 2 轮评估 / 查重后判定（原样）-----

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


----- 你第 3 轮最终定稿口径（原样）-----

```decision
{"verdict":"START_WRITING","priority_claim":"downgrade_to_no_claim","blocking_for_submission":["Levin 2002 full text via institutional/ILL access","verbatim Lean statements pasted into template"],"lean_status":"unchanged; no new code in this reply"}
```

**1. 措辞要改。** 在没读过 Levin 2002 全文的情况下，"could not locate" 实际上是在暗示自己有优先权，这一点我们支撑不了。建议改为：

> *"We have not found this identity stated in this form. Series of the type $\sum_n 1/(f^n)'(c)$ are studied by Levin [Le02], and closely related statements may be implicit there; we make no claim of priority and include a self-contained proof (also formalized) for completeness."*

这样写说清了事实，指明了最可能的先行工作，同时没有贬低自己：贡献落在"自包含证明加形式化"上。

**2. 论文大纲**

- **§1 Introduction**：先说问题，再说主张。主张只到"显式证书加距离界"，不说"可判定"。
- **§2 Preliminaries**：记号，以及双曲分量和乘数映射的基本事实。Lau–Schleicher 的地址定理（Thm 3.9）只作背景引用，并说明它不给路径判据。
- **§3 The adjoint lemma**：陈述并证明伴随引理。证明要和 Levin 乘数论文 §3.2 式(10) 的 ρ'/ρ 恒等式分开写，说明二者不同。
- **§4 Explicit certificates**：定义证书数据 𝒞，它是一组有限、可机器检验的不等式。证明主定理。
- **§5 Distance bound**：给出 r(𝒞) 的显式表达式和推导，并配一个小例子。
- **§6 Formalization**：说明 Lean 4.33.1 + Mathlib 的文件结构；`#print axioms` 只出现 propext、Classical.choice、Quot.sound；没有 sorry 或 native_decide；附仓库链接和 commit hash。
- **§7 Limitations**：可判定性是开放的（等级 S）；与 Levin 2002 的关系待核。

**主定理模板。** 本对话里没有 Lean 源码，所以我不能编造量词。⟨…⟩ 的地方必须从 Lean 文件逐字复制：

> **Theorem A.** For all ⟨binders, verbatim⟩, if ⟨certificate predicate on 𝒞, verbatim⟩, then ⟨membership conclusion, verbatim⟩ and ⟨dist(c, ∂W) ≥ r(𝒞), verbatim⟩.
>
> **Lemma B (adjoint).** For all ⟨binders⟩, ⟨hypotheses⟩ → ⟨identity⟩.

正文中每个定理后面都要标出对应的 Lean 名字（`theorem foo`）。

**3. 标题候选**（按推荐度排序）

1. *Explicit Certificates and Distance Bounds for Hyperbolic Components, with a Lean Formalization*
2. *A Certified Distance Bound for Hyperbolic Components via an Adjoint Identity*
3. *Formally Verified Certificates for Hyperbolic Components of Polynomial Families*

**4. 结论**

现在就可以开始写。要真正投出去还差两件事：

- 通过机构访问或馆际互借拿到 Levin 2002 全文。如果伴随引理已经在里面，§3 就改成"新证明加形式化"，主张由证书和距离界撑起，论文仍然成立。
- 把 Lean 的精确 statement 逐字填进模板，再在定稿 commit 上重跑一次 `lake build` 和 axioms 检查。


----- 核心工具一句话回顾 -----
工具 A（R2/R12 预定阶标记卫星边判支）+ 伴随引理（残差-距离界）。
经查重：可判定性 = S（已知），显式无路径证书 + 距离界 = N 候选（未确认首创，主动放弃优先权主张）。
Lean 已编译验证，公理仅 propext/Classical.choice/Quot.sound。你的结论是 START_WRITING。

## 请你回答三个新问题（这次可以给长一点，但请分点清晰）

### 问题 1：这个成果大概是什么学术级别？
请从下面这个梯度里定位，并说明理由（可落在两档之间，但要给出最贴切的一档）：
- 本科课程作业
- 本科毕业论文
- 硕士课程作业
- 硕士毕业论文
- 博士课程作业
- 博士毕业论文

判据请具体：按"数学内容的新颖度 + 证明的技术深度 + 篇幅/完整度 + 是否需要导师级指导 + 在论文评价体系中的位置"
逐项给判断。特别注意：这里的贡献是"显式证书 + 距离界 + Lean 形式化"，且**不主张数学首创**——
请诚实评估它在真实学位评价体系里能站到哪一档，不要为了鼓励而拔高，也不要过度自贬。

### 问题 2：能不能写一份完整的论文？
- 以目前的材料，写一份**结构完整、可投稿**的论文现实吗？还缺哪些硬内容（实验、锐化、查重、定理证明补全）？
- 如果马上动手，你能交付到什么程度（完整 LaTeX 初稿 / 大纲 + 关键引理 / 只能大纲）？
- 给出一份"完整论文"应达到的页数/字数/章节规模估计。

### 问题 3：署名
用户要求在论文上署名三方：**GPT、Gemini、以及 DiSi Zhu（用户本人）**。
请就署名给出你的专业意见：
- 三方各自适合用什么署名形式/贡献声明（AI 作为合著者在当前期刊/arXiv 惯例下怎么写？用户作为人类作者如何标注？）
- 给出一段可直接用的 Author Contributions / Acknowledgments 措辞。
- 如果署名 AI 有学术出版规范上的风险，如实说明，并给出规避方案（如放 Acknowledgments 而非 author list）。
