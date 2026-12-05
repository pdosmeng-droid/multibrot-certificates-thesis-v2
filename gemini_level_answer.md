```decision
{"academic_level":"硕士毕业论文（中上），不到博士毕业论文；锐化并做完实验后，约等于博士论文中的一章","full_paper_feasible":"arXiv note：现实，还差 2 项未完成；期刊短文：还缺锐化 N、区间算术实验、非形式化部分的完整证明","deliverable_now":"能给出 LaTeX 骨架，引言/相关工作/局限性写成正文，伴随引理的归约证明也能写；主定理证明和常数必须来自前几轮原文和 Lean 源码","authorship":"作者栏只写 DiSi Zhu；GPT 和 Gemini 写进 AI 使用声明和致谢，不列为作者","lean_file_this_round":"none","consistency_flags":["第3轮§7写成'可判定性是开放的'，应改为'已知(S)'","Theorem A 模板的结论与第1轮的判支/距离界表述不一致，需以 Lean 陈述为准统一"]}
```

## 先改两处：前几轮里的不一致

我不推翻前三轮的结论，但有两处会直接影响下面三个问题的答案，先改掉：

1. **第 3 轮 §7 写的是"可判定性是开放的（等级 S）"，这是笔误。** S 的意思是"已知"。应改为："可判定性已知（经带角内部地址），本文不主张这一层。"
2. **主定理的形状前后不一致。**
   - 第 1 轮的工具 A 是一个判支判据：接受值 <3d，拒绝值 >5d。伴随引理是上界：dist(c, Z(F_q)) ≤ 2^{(5q−1)/2}|F_q(c)|。
   - 第 3 轮模板写的却是下界：dist(c, ∂W) ≥ r(𝒞)。
   - 这是两个不同的命题。动笔前必须以 Lean 文件里的陈述为准，定下到底是哪一个。
3. **Lean 的覆盖范围要写准。**
   - 按第 1 轮，Lean 只验证了收尾的介值/乘积分离引理。乘数映射和卫星唯一性没有形式化。
   - 所以"Lean 已编译验证"只对这一部分成立。论文和对外表述都不能写成"主定理已形式化"。

---

## 问题 1：学术级别

**结论：硕士毕业论文（中上档）。** 它高于硕士课程作业和本科毕业论文，但不到博士毕业论文。锐化并做完实验后，最好的定位是"博士论文里的一章"，或者一篇短文。

逐项判断：

| 判据 | 判断 | 落档 |
|---|---|---|
| **数学新颖度** | 可判定性是已知结果（S）。显式证书和距离界只是 N 候选，而且我们主动放弃了优先权主张。增量属于"已知事实的有效化、显式化"，不是新现象或新定理类型。 | 硕士到博士之间，偏硕士 |
| **技术深度** | 用到的工具是初等的：多项式下界、Cauchy 估计、Taylor 截断、部分分式、面积不等式。深的部分（乘数映射单叶、卫星唯一性）是作为经典结果直接引用的，不是我们证的。难点在于把这些组合成一个干净的封闭判据，这需要熟悉复动力学文献，但没有发展新技术。 | 硕士毕业论文 |
| **篇幅/完整度** | 现状够一篇 arXiv note。缺 N 的锐化（第 1 轮已承认 d^D 不实用）、实验，以及 Levin 2002 的核对。 | 现状不完整，补齐后够硕士论文主体 |
| **是否需要导师级指导** | 需要，主要在三处：选题定位（知道可判定性已知、该把主张挪到哪里）、查重判断、与 roadmap 和认证同伦的对比。这是有经验研究者才做得了的判断。 | 指导强度相当于硕士论文；博士生应能独立做到 |
| **评价体系中的位置** | 博士论文一般要求 2–4 篇有原创结果的论文，或一个有分量的新定理。这里最多一篇，而且不主张首创。在欧洲式数学硕士论文里，"系统梳理 + 一个小的原创显式结果 + 形式化"算偏强。在中国的数学硕士学位评价里，能写成一篇可投的短文已属中上。 | 硕士毕业论文中上 |

**加分项：** Lean 形式化。在数学学位论文里，带机器核验的部分仍然少见，评审会认可它的严谨性。但覆盖面只有收尾引理，所以加分有限。

**减分风险（如实说）：** 真实的学位评价考核的是学生本人的能力。这套材料的分析、证明和 Lean 代码主要由 AI 生成，人类只负责运行和编排。如果拿去申请学位，多数学校的学术诚信规定要求披露，而且很可能不被接受为本人成果。上面的"档位"只评价内容本身，不评价这件事能否当作某个人的学位成果。

---

## 问题 2：能不能写成完整论文

### 现实性
- **arXiv note（10–15 页）：现实。** 发出前必须先完成两件事（第 3 轮的 blocking 项）：
  1. 拿到 Levin 2002 全文，确认伴随引理没有被先占；
  2. 把 Lean 陈述逐字填进论文，并在定稿 commit 上重跑 `lake build` 和 `#print axioms`。
- **可投期刊的短文（如实验数学类、计算动力学类）：** 现在还不现实，缺以下硬内容：
  1. **锐化 N**：用卫星根点在 Q 中的局部重数（借横截性）代替 d^D，让 N 可以实际计算。不做这一步，"显式证书"在实践上就没有意义，审稿人一定会抓住。
  2. **实验**：对小周期和 q ≤ 10 左右，用区间算术实现证书，和已知中心表对照，给出运行时间。
  3. **非形式化部分的完整纸面证明**：乘数映射在闭包上的延拓、卫星唯一性要引到具体的定理编号（Milnor 2012、Douady–Hubbard Orsay 讲义），主定理证明中每一个用到它们的地方都要写全。
  4. **与 roadmap、认证同伦（Beltrán–Leykin）的比较**：至少要定性说明"先验阶数输出"这一形式差异，最好做复杂度对比。
  5. **统一主定理陈述**，即上面第 2 点。
- **另一条投稿路线：形式化类会议或期刊（ITP、CPP 等）。** 目前不建议。Lean 只覆盖收尾引理，形式化本身的分量不够。除非把乘数映射这一层也以显式假设的形式完整形式化。

### 我现在能交付到什么程度
**能交付"大纲 + 关键引理 + 部分成稿"，交付不了完整 LaTeX 初稿。** 原因是本次对话里只有前三轮的结论摘要，没有：
- 主定理的精确量词和常数 ε(n,q)、J(c, c₀, p/q)；
- 1/F'_m = T_m·ψ'(0) 恒等式的精确形式和证明；
- Lean 源码。

我不会编造这些内容。马上动手的话，可以写出：
- LaTeX 全文骨架（amsart），包括定理环境，每个定理带 Lean 名占位符；
- §1 引言、§2 相关工作与背景、§7 局限性：这几节可以直接写成正文，口径按第 2、3 轮；
- 伴随引理的**归约部分**：Gleason 多项式根单重，部分分式给出 1/F_q(c) = Σᵢ 1/(F_q'(cᵢ)(c−cᵢ))，所以 dist(c, Z(F_q)) ≤ |F_q(c)|·Σᵢ 1/|F_q'(cᵢ)|；再用 Cauchy–Schwarz 和面积界 Σ|ψ'|² ≤ 4，把问题化到残差和的上界。最后一步需要 T_m 的精确表达式，要从前一轮原文拿；
- §6 形式化一节的模板，包括公理清单和"未形式化部分"逐条列表的格式。

如果你把前几轮的证明原文和 Lean 文件贴进来，我能把 §3–§5 补成完整初稿。实验数据需要实际运行，我没法凭空写出来。

### 完整论文的规模估计
| 版本 | 页数（amsart） | 英文字数 | 参考文献 |
|---|---|---|---|
| arXiv note | 10–15 页 | 约 4,000–6,000 | 15–20 篇 |
| 期刊短文 | 18–25 页 | 约 7,000–10,000 | 25–35 篇 |

期刊版各节篇幅大致如下：
- §1 引言：2–3 页
- §2 预备：2–3 页
- §3 伴随引理：3–4 页
- §4 证书与主定理：4–6 页
- §5 距离界与锐化：2–3 页
- §6 算法与实验：3–4 页，附数值表
- §7 形式化：2 页
- §8 局限性：0.5 页
- 附录：数值表、代码链接、Lean 定理名对照表

---

## 问题 3：署名

### 专业意见：作者栏只写 DiSi Zhu，AI 不列为作者
现行主流规范都明确，AI 工具不能当作者：
- **arXiv** 的政策：生成式 AI 工具不应列为作者，作者对全文内容负全责，并应披露对 AI 的实质性使用。
- **COPE**（出版伦理委员会）的立场声明、**ICMJE** 2023 年的更新、**Springer Nature**、**Elsevier**、**Science** 系期刊的规定都相同：AI 不满足作者资格，因为它无法承担责任、无法对质疑作出回应、无法签署版权或许可协议、无法同意终稿。
- 具体数学期刊（含 AMS 旗下期刊）的条款，请以投稿当时的期刊页面为准。

把 GPT 或 Gemini 写进 author list 的后果：
- arXiv 很可能把稿件扣在审核环节，或者要求修改；
- 期刊可能直接退稿；
- 还会招来对全文可信度的额外质疑。

**我不建议冒这个险。**

### 三方各自怎么写
- **DiSi Zhu：唯一作者，兼通讯作者。** 代价是要承担全部责任，这一点要说在前面：
  - 你必须能独立读懂并为每个证明辩护。Lean 只机器核验了收尾引理，其余部分（主定理中依赖乘数映射和卫星唯一性的推理、常数推导）需要你本人逐行核查，最好再请一位复动力学方向的研究者读一遍。
  - 按我们的分工，你"从不分析问题"。如果投稿时仍是这样，以你名义发表在伦理上站不住。建议在投稿前真正把证明过一遍。
  - 首次在 arXiv math 分类投稿需要 endorsement（背书），要提前安排。
- **GPT、Gemini：写进"AI 使用声明"和致谢。** 要写清楚具体做了什么、用的是哪个版本、在什么时间段使用。**系统名称和版本请按你实际的 API 调用记录填写**，我这里不替你认定底层模型和版本，下面模板中留了占位符。

### 可直接用的措辞（英文）

**Declaration on the use of generative AI**
> This work was developed with substantial assistance from two generative AI systems, [System 1: name, version, provider] and [System 2: name, version, provider], accessed via API between [dates]. The AI systems proposed the main certificate criterion, drafted the mathematical arguments for the adjoint lemma and the distance bound, conducted preliminary literature comparison, and generated the Lean 4 source code. The author orchestrated the workflow, compiled and checked all Lean files (Lean 4.33.1 with Mathlib; `#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`, `admit`, or `native_decide`), [verified the informal proofs], and is solely responsible for the content of this paper. Only the statements listed in Section 6 are machine-checked; all other arguments are informal. AI systems are not listed as authors, in accordance with arXiv and COPE policy.

方括号里的 "[verified the informal proofs]" 只有在你真正逐行核查过之后才能保留。没核查过就删掉，并在 §7 明说哪些部分没有经过人工独立核验。

**Author contributions（单作者，可选写法）**
> D.Z. conceived the project setup, managed the AI-assisted workflow, performed all compilation and verification runs, checked the literature sources, and wrote and approved the final manuscript.

**Acknowledgments**
> The author acknowledges the use of [System 1] and [System 2] as described in the AI-use declaration above. [The author thanks ⟨name⟩ for reading the non-formalized parts of the argument.]

### 规避方案汇总
1. 作者栏只写人类作者。
2. AI 的贡献写进一节独立的 AI 使用声明，要写实，不能轻描淡写。实质性的 AI 生成而只披露为"语言润色"，本身就构成不端。
3. 致谢里点名 AI 系统和版本。
4. 在 §6 和 §7 写清楚机器核验与人工核验各自的边界。
5. 投稿前查一下目标期刊当时的 AI 政策，有些期刊对"内容主要由 AI 生成"的稿件另有限制。

如果你希望 AI 的作用更显眼，合规的做法是在标题页脚注或摘要末尾加一句 "Developed with AI assistance; see the AI-use declaration"，而不是把 AI 写进作者栏。