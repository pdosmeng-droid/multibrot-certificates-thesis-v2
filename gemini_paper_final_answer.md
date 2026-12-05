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