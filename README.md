# multibrot-certificates-thesis-v2

> **署名 / Authorship**：作者 **DiSi Zhu**（项目负责人，对全部内容负责）；数学研究与论文撰写 **GPT**；独立终审 **Claude**（复动力方向专家 / 研究生论文答辩标准）；独立复核、盲审与仓库维护 **Gemini**。四方具体贡献见 [§二.1 署名与贡献声明](#二协作分工署名规范与基础设施变更)。

> **仓库由来**：本仓库是复动力系统与 Mandelbrot 集研究成果的**完整权威公开档案**，由原研究仓库 `oma-research-artifacts`（含 Phase 0/1 全部深化结果、三轮终审闭环）完整打包迁出而成；因原论文仓库 `multibrot-certificates-thesis` 正文未同步这些深化结果，故以本仓库作为最终定稿入口，原论文仓库已归档只读。

本仓库（`pdosmeng-droid/multibrot-certificates-thesis-v2`）归档了复动力系统与 Mandelbrot 集研究相关的**两条并行工作线**的全部数学推导、审稿修订、文献对照、计算验证与 Lean 4 形式化产物。本文件是全仓库唯一权威入口。本仓库另附两份便于阅读的 PDF 全文档案：[中文版 `README.zh.pdf`](README.zh.pdf) 与 [英文版 `README.en.pdf`](README.en.pdf)；英文源文见 `README.en.md`，由 Gemini 依据本文件翻译，两版内容逐节对应。


## 主要结果一览

**记号。** 令 $f_c(z)=z^2+c$，$F_0(c)=0$，$F_{n+1}(c)=F_n(c)^2+c$。对 $q\ge1$，记 $Z_q$ 为 $F_q$ 的不同根之集，$N_q=\deg F_q=2^{q-1}$。首一精确周期中心因子 $Q_q$ 由 $F_q=\prod_{d\mid q}Q_d$ 确定，其中 $d$ 遍历 $q$ 的正因子。特别地，$Q_1(c)=c$，$Q_2(c)=c+1$，$Q_3(c)=c^3+2c^2+c+1$。§3.1 另用未约化结式 $\operatorname{Res}_q(c)=\operatorname{Res}_z(f_c^{\circ q}(z)-z,\,\partial_z(f_c^{\circ q}(z)-z))$，消元变量为动力平面坐标 $z$。定理 B 的显式常数为 $C_q=2^{(5q-1)/2}$。§4 的 $C_q^*$ 是使 $\operatorname{dist}(c,Z_q)\le K|F_q(c)|$ 对所有 $c\in\mathbb C$ 成立的最小非负常数 $K$。下表区分 $C_q^*$ 与 $C_q$，不将关于一个常数的不等式直接改写为关于另一个常数的不等式。$\beta_q$ 的定义见 [§4 的加权估计证明](phase1_revision/residue_distance_improvement.md)。下表所用的 $S_q$（§4 中用于夹逼 $C_q^*$ 与 $C_q$ 的中间常数）与 $\beta_q$（§4 加权估计中的参数），其具体定义见 §4 定稿（`phase1_revision/residue_distance_improvement.md`）。

**定理 A（指定内角的卫星身份判据）。** 设 $a$ 是精确周期为 $p$ 的父中心，$\theta=j/k$ 是既约有向内角，$k>1$，并令 $\zeta_\theta=\exp(2\pi i\theta)$。待检验的直接卫星关系要求候选中心 $\alpha$ 的精确周期为 $q=pk$。记 $\lambda_p$ 为父分量上吸引 $p$ 周期的乘子。指定的父端点 $\beta_{\rm par}(a,\theta)$ 由该分量的乘子内射线选定，并满足 $\lambda_p(\beta_{\rm par}(a,\theta))=\zeta_\theta$。角度选择发生在这一步。应用主判据时，截断阶须满足定理 A 原陈述的阶数条件，截断余项须在所用求值域上有已证上界，且须满足原陈述的分离假设。将余项及舍入误差计入距离区间后，若整个区间落入原距离判据的判定范围，即可直接作出相应判决，无需路径追踪。区间跨越判定边界时，本次检验未决。[定理 A 原陈述](phase0_revision/Mandelbrot_Research_Revision_Plan.md)

**定理 B。** 对所有整数 $q\ge 1$ 及所有 $c\in\mathbb C$，均有 $\operatorname{dist}(c,Z(F_q))\le 2^{(5q-1)/2}|F_q(c)|$，其中 $F_q(c)=f_c^{\circ q}(0)$，$Z(F_q)$ 为其根集。

**状态读法。** **已证**：正文给出证明或可由所列严格证书推出结论；**条件性**：已证的是蕴含，应用仍依赖列明的条件；**数值复核**：日志支持所列算例，不构成严格证明；**方案**：给出验证步骤，尚不声称步骤已成功执行；**开放**：所述命题尚未解决。**计数核对**：由经典计数公式与组合枚举得到的确定性基准值（用于区分精确周期中心计数与验收基准）；**组合标签**只涉及射线角，不等同于近似根的身份证书。状态属于每行的具体结论，不属于整份文件。

| 结论 | 位置 | 状态 | 证据文件（定位到陈述、证明、证书或记录） |
|---|---|---|---|
| 定理 A 主陈述（指定内角的截断距离判据） | [定理 A 原陈述](phase0_revision/Mandelbrot_Research_Revision_Plan.md) | 已证（在原假设下，限 Phase 0 审计中 `MINOR_GAP` 所涉端点变体以外的部分） | [Phase 0 证明审计](phase0_revision/proof_audit.md) |
| 定理 A 的端点变体 | [定理 A 原陈述](phase0_revision/Mandelbrot_Research_Revision_Plan.md) | 证明缺口未补 | [Phase 0 证明审计，`MINOR_GAP`](phase0_revision/proof_audit.md) |
| 定理 B（残量-距离界） | [定理 B 原陈述](phase0_revision/Mandelbrot_Research_Revision_Plan.md) | 已证（定理B：独立审计 PASS） | [phase0_revision/Mandelbrot_Research_Revision_Plan.md](phase0_revision/Mandelbrot_Research_Revision_Plan.md)（定理 B 证明对应小节，核实后填入具体节号；另参见 §4 定稿 `phase1_revision/residue_distance_improvement.md` 更紧界证明）；审计记录：[phase0_revision/proof_audit.md](phase0_revision/proof_audit.md)（定理 B 独立审计 PASS） |
| $C_q^*\le 4^{q+1}$ | [§4](phase1_revision/residue_distance_improvement.md) | 已证，无条件 | §4 定稿：上界证明 |
| 两段严格不等式：$q\ge 3$ 时 $C_q^*<S_q<C_q$；$q=1,2$ 第一段取等（值 1、2） | [§4](phase1_revision/residue_distance_improvement.md) | 已证 | §4 定稿：分段证明 |
| 对每个整数 $q\ge 2$，加权估计 $\beta_q\le\sqrt{3/(q-1)}$ 成立 | [§4](phase1_revision/residue_distance_improvement.md) | 已证 | §4 定稿：加权估计证明 |
| 精确周期分解界；两类下界 | [§4](phase1_revision/residue_distance_improvement.md) | 已证 | §4 定稿：分解界证明、两个下界构造 |
| 闭盘差商隔离、素因子周期过滤与三值判定的正确性，附周期三隔离算例 | [§5](phase1_revision/unified_certificate.md) | 已证（判据及所列算例） | §5 判据证明及周期三算例的有理界；输入距离按给定的 \\(e,\\rho\\) 判定 |
| 周期三乘子闭盘 \\(\\lvert\\mu\\rvert\\le1\\) 上三个中心分支与端点的对应 | [§6](phase1_revision/experiment_report.md) | 已证（解析证书） | §6 在三个指定圆周上逐项推出 \\(95/256<100/256\\)，并在 \\(\\mu=1\\) 精确分解端点多项式 |
| 按 $q=1,\ldots,6$ 排列的中心计数 1,1,3,6,15,27；按 $q=4,5,6$ 排列的验收值（真卫星三元组数，其余三元组数）(3,15)、(4,56)、(7,182) | [§6](phase1_revision/experiment_report.md) | 计数核对 | §6 定稿：计数段 |
| 周期 6 卫星分量根点的外参数射线角对（周期 2 或 3 的父分量） | [§6](phase1_revision/experiment_report.md) | 组合标签 | §6 定稿：由 basilica 调谐兔形、共轭兔形所得的角对依次为 $(22/63,25/63)$、$(38/63,41/63)$；由兔形、共轭兔形、airplane 分别调谐 basilica 所得的角对依次为 $(10/63,17/63)$、$(46/63,53/63)$、$(28/63,35/63)$。其余两个周期 6 卫星分量直接附着于主心形，有向内角分别为 $1/6$、$5/6$。 |
| mpmath 低周期算例复核：6/6 PASS，90 位精度，非 QQbar/AA 严格证书 | 低周期复核记录 | 数值复核 | [phase1_revision/low_period_verify_result.log](phase1_revision/low_period_verify_result.log) |


## 一、两条工作线总览（最终状态）

| 工作线 | 所在目录 | 目标 | 最终状态 | 关键产出 |
|---|---|---|---|---|
| **工作线 A：68 分开放题攻坚** | 仓库根目录 | `Mandelbrot.volume_frontier_multibrotSet_eq_zero`（$n \ge 2$ 时 Multibrot 集边界零面积） | **已归档，未提交，不继续投入** | 方向评估（第 1 轮）+ 第 2–6 轮攻坚 + 复盘；6 份 `.lean` 文件（含若干具名局部引理）经 Lean 4.33.1 + Mathlib（工具链与 Mathlib 提交号见 `lean-toolchain`、`lake-manifest.json`）编译通过（`RC=0`），`#print axioms` 公理干净（仅含 `propext`、`Classical.choice`、`Quot.sound`，不含 `sorryAx`、自定义 `axiom` 或 `Lean.ofReduceBool`；日志见 `workstream_a_lean_build.log`、`workstream_a_axiom_audit.txt`）；核心开放缺口未闭合 |
| **工作线 B：Major Revision 执行** | `phase0_revision/`、`phase1_revision/` | 执行审稿修订计划 `Mandelbrot_Research_Revision_Plan.md` 的 Phase 0 与 Phase 1 | **Phase 0 & Phase 1 全部完成 ✅** | Phase 0：定理 A/B 审计、问题 A/B/C 勘误、文献对照、7 份 Lean 编译与公理审计；Phase 1：§3.1–§7 共 8 块数学/方案/映射产出；每块经 GPT 与 Gemini 模型复核（意见一致不等于证明），实际机器计算仅覆盖 §3.1/§3.2（sympy 符号）与 §4 低周期断言（mpmath 数值）；经 Gemini 终审 + GPT↔Gemini 双向裁决闭环，再经 Claude opus 5.5 专家分块 + 全文终审（44 条改善全部由 GPT 接受），44 条改善（含 5 条确定性修正与 39 条统稿补丁，涉及数学严谨性、诚信边界与体例）已全部统稿落地并入定稿 |

---

## 二、协作分工、署名规范与基础设施变更

### 1. 署名与贡献声明（四分工，严格固定）

本仓库的全部数学内容与文档由下列四方分工完成。**人类作者 DiSi Zhu 是唯一对内容承担责任的作者**，负责研究问题的提出、结论的取舍与最终定稿；GPT、Claude、Gemini 为参与研究与审校的 AI 系统，按下列贡献据实列明，其贡献不构成著作权意义上的作者身份。`runner` 为纯执行工具，不署名。

| 署名方 | 角色 | 具体贡献 | 主要模型 / 思考档 |
|---|---|---|---|
| **DiSi Zhu（作者、项目负责人）** | 问题提出、方向决策、最终裁决与发布 | 提出两条工作线的研究目标与验收标准；审定 `Mandelbrot_Research_Revision_Plan.md`；决策模型选型、API 通道切换与抗截断策略；对终审问题作最终分流（MATH → GPT、REPO → Gemini）与接受/抗辩取舍；统稿定稿、仓库安全处置（密钥脱敏与 git 历史清理）并公开发布；对全部数学结论与诚实边界声明承担作者责任。 | — |
| **GPT** | 数学研究与论文作者助手 | 主导 Phase 0 定理 A/B 审计与审稿问题 A/B/C 勘误，以及 Phase 1 §3.1–§7 全部数学推导（精确重数定理、局部根分离、定量横截性、残量–距离界、统一定理、实验方案、形式化映射）；完成工作线 A 六轮攻坚与方向评估；对审稿及 Claude 终审的 25+19 条意见全部给出 IMPROVE 文本、0 抗辩；将 44 条补丁按统一符号表逐字段统稿落地并入定稿。 | `gpt-6.2-astra`（`xhigh`） |
| **Claude** | 独立终审者（复动力方向专家 / 研究生毕业论文答辩标准） | 以专家标准对定稿作三阶段终审：§4–§7 分块终审（25 条意见）、全文终审（8 条 must_fix + 全局/诚信/结构问题，19 条）、整个 public 仓库终审定稿（5 块共 44 条：19 MATH / 25 REPO，含 4 条 MAJOR）；对 GPT/Gemini 的抗辩作 upheld/overruled 裁决。终审原文与逐条记录见 `phase1_revision/claude_review/` 与 `phase1_revision/final_audit/`。 | `claude-opus-5-5-thinking`（`xhigh`） |
| **Gemini** | 独立数学复核、盲审与仓库维护 | Phase 0 核心结论交叉复核 8/8、逆向唯一性核实；文献查新与对照（Levin 2002/2007、Lau–Schleicher）；Phase 1 §4–§7 独立终审与 GPT↔Gemini 双向裁决闭环；整体通读 public 仓库并承接全部 25 条 REPO 问题的修正与抗辩；翻译并维护英文版 README，保证中英逐节一致。 | `gemini-4-neon` / `gemini-4-hydrogen` / `gemini-3.1-pro-preview`（Max / `xhigh`） |

早期故障排查日志中出现的中转站别名，均属上述对应模型的复核/研究通道。**`runner`（纯执行工具）**仅负责运行 Lean 编译、sympy 脚本计算、抓取原始文献 PDF/HTML 与 git 归档上传，**不做任何数学判断，不修改数学结论，不参与署名**。

### 2. 文献专名与 AI 署名区分
- 仓库中可能出现的 `ClaudesCycles`、`claudeAlpogeHowell31` 等标识为**数学文献专名，按原样保留，并非 AI 署名或角色标注**。

### 3. API 通道变更与抗截断方案（2026-12-05）
- **通道故障与切换**：原中转站 `kx-api.top` 账户池耗尽（截至 2026-12-05 14:05，`models` 接口返回 200 但所有推理请求全 503）。现已切换至新通道 `https://api.blanka.cc`（通道参数为 `GEMINI_BASE_URL` / `GEMINI_API_KEY` / `GEMINI_MODEL` / `GEMINI_REASONING`；真实密钥从不入库，由运行时环境变量注入，并已通过 `.gitignore` 排除）。
- **Gemini 选型**：在新通道经 45 个变体真实盲测，选用 `[抗截断][特价纯血]gemini-4-hydrogen`（自由推理，Max 思考）、`[vertex]gemini-3.1-pro-preview`（结构化输出，Max 思考）及 `gemini-4-neon`（`xhigh` + 不限 tokens，用于 Phase 1 §4–§7 终审）。
- **GPT 抗截断方案**：新通道对单请求长思考存在约 126 秒静默硬截断（`ttfb≈126s, completion_tokens=0`），且新 base 不支持 `max` 思考档。为此在 §4–§7 改为**按 JSON 字段拆分为独立请求**，保持最高可用思考档 `xhigh` + `max_tokens=None` + 流式消费 `reasoning_content`（900s 读超时）+ 自动重试，全部字段完整产出并合并（日志见 `phase1_revision/gpt_p1_split_run.log`）。

---

## 三、随文文件索引

本表列出工作线 B 全仓库随文文件（覆盖 Phase 0、Phase 1 §3.1–§7 及复核统稿目录）。正文按节号或阶段引用本表。

| 所属节/阶段 | 仓库根目录相对路径 | 用途 |
|---|---|---|
| Phase 0 | `phase0_revision/Mandelbrot_Research_Revision_Plan.md` | 审稿修订总体执行计划与定理 A/B 原陈述。 |
| Phase 0 | `phase0_revision/proof_audit.md` | 定理 A/B 独立数学正确性审计结论。 |
| Phase 0 | `phase0_revision/errata.md` | 审稿问题 A/B/C 勘误与可替换英文修订文本。 |
| Phase 0 | `phase0_revision/literature_novelty_review.md` | Gemini 正式复核版原创性文献对照。 |
| Phase 0 | `phase0_revision/lean_build.log` | 7 份 Phase 0 Lean 文件的编译日志。 |
| Phase 0 | `phase0_revision/axiom_audit.txt` | 7 份 Phase 0 Lean 文件的公理审计记录。 |
| Phase 0 | `phase0_revision/sources/` | 重抓的原始文献 PDF 目录（Levin 2002/2007、Lau–Schleicher）。 |
| §3.1 | `phase1_revision/multiplicity_obstruction.md` | 证得未约化结式在真实卫星处的精确重数定理（$p+q$）。 |
| §3.1 | `phase1_revision/compute_dynatomic.out` | sympy 符号计算验证 $Q_4$ 因子重数的输出日志。 |
| §3.2 | `phase1_revision/root_separation.md` | 局部根分离、无路径阈值 $T_0(d)$ 与误差预算闭合证明。 |
| §3.2 | `phase1_revision/compute_task2_check.log` | sympy 校验 $T_0$ 改进倍数的计算日志。 |
| §3.3 | `phase1_revision/transversality.md` | 乘子映射定量横截性与无路径区分条件证明。 |
| §3.4 | `phase1_revision/complexity_analysis.md` | 无路径代数认证流程的复杂度分解与条件性界。 |
| §4 | `phase1_revision/residue_distance_improvement.md` | 证明由残量到根集距离的无条件上界，给出加权估计与低周期分析。 |
| §4 | `phase1_revision/gemini_finalcheck_task5.md` | 记录 Gemini 对残量–距离界的终审意见。 |
| §4（§6 引用） | `phase1_revision/low_period_verify_mpmath.py` | 用 mpmath 以 90 位精度独立复核 §4 中周期 3、4、5 的低周期数值断言。 |
| §4（§6 引用） | `phase1_revision/low_period_verify_result.log` | 记录上述脚本的运行结果（6/6 PASS）；这是高精度数值核对，不是 QQbar/AA 严格证书。 |
| §5 | `phase1_revision/unified_certificate.md` | 陈述统一认证定理，列明根隔离、精确周期、身份与距离误差检验的三值判定条件。 |
| §5 | `phase1_revision/gemini_finalcheck_task6.md` | 记录 Gemini 对统一认证定理的终审意见。 |
| §6 | `phase1_revision/experiment_report.md` | 给出周期 3 至 6 的实验方案、标签、判据与记录字段，不含端到端实测数据；另含 $q=3$ 全盘 Rouché 身份证书（纸面论证）、中心计数核对与外射线角标签推导。 |
| §6 | `phase1_revision/gemini_finalcheck_task7.md` | 记录 Gemini 对实验方案的终审意见。 |
| §7 | `phase1_revision/formalization_matrix.md` | 将论文定理与 6 个 Lean 目标声明逐项对照，列明相应的数学对象及待核前提。 |
| §7 | `phase1_revision/gemini_finalcheck_task8.md` | 记录 Gemini 对形式化映射与验证范围的终审意见。 |
| §4–§7 | `phase1_revision/bicheck/` | 双向裁决目录（含 `phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md`，逐条对照 Gemini 12 条终审意见、GPT 回应及两项争议裁决）。 |
| §4–§7 | `phase1_revision/claude_review/` | Claude 终审与统稿目录（含 `improvement_dossier.md`、`claude_vs_gpt_reconciliation.md`、`fulltext/`、`landing/` 等子目录与文件）。 |
| §4–§7 | `phase1_revision/claude_review/improvement_dossier.md` | 汇集 Claude 终审后作者给出的 44 条改善文本、各补丁对应的定稿位置，以及 2026-12-05 逐字段统稿落地的并入状态（全部已并入）。 |
| §4–§7 | `phase1_revision/claude_review/claude_vs_gpt_reconciliation.md` | Claude 终审意见与 GPT 接受/统稿对照记录。 |
| §4–§7 | `phase1_revision/claude_review/fulltext/` | Claude 全文终审报告及 GPT 逐条改进文本目录。 |
| §4–§7 | `phase1_revision/claude_review/landing/` | 44 条改善文本统稿落地过程与校验记录目录。 |

---

## 四、工作线 A：68 分题攻坚档案（已归档）

### 1. 问题与最终结论
- **目标**：证明 `volume (frontier (multibrotSet n)) = 0`。$n=2$ 即包含复动力系统著名开放猜想“Mandelbrot 集边界二维勒贝格测度为零”。
- **最终判定**：**归档，未提交，不继续投入**。现有全部产出属于“局部条件成立的引理与技术性重组”，不是原题证明。按现有工具、库与流程，在数月内拿到整题 68 分的主观概率评估**远低于 1%**。

### 2. 方向评估与六轮攻坚记录

| 阶段 | 源文件 | 核心数学进展与判定 |
|---|---|---|
| 方向评估（第 1 轮） | `gpt_direction_assessment.md` | 判定 **SKIP（0 分）**。勒贝格密度定理给出反证框架但不提供面积损失；“处处有洞”不推零测（胖 Cantor 集 $\times$ 自身为反例）；无限乘积需 $\sum \delta_k = \infty$ 的整层定量面积损失；引入 Avila–Lyubich–Shen (ALS) 仅得 $\mu(E_n \setminus R_n)=0$，无限可重整化部分 $R_n$ 的正测度无法排除。 |
| 第 2 轮 | `gpt_breakthrough_result.md` | 由有限周期轨道数据认证参数圆盘半径 $s = 1/(4B^2)$（$h=-1$ 时 $s=1/36$）在 $M_2$ 内部；用 Tonelli + 乘子坐标得逐路径发散判据 $\sum (|P_h|\cdot |A_h v_p|^2)^{-1}=\infty$；配合 PLY 乘子不等式无条件排除极端卫星分母爆炸子类。 |
| 第 3 轮 | `gpt_breakthrough2_result.md` | 攻克关键权重，对认证二次样返回块用 Rouché 与最大模证得**双侧面积证书** $\pi/64 \le |P_h|\cdot |A_h v_p|^2 \le 25\pi$（上界保证每层贡献 $\ge 1/(25\pi)$）；构造出每层均过证书的无限嵌套原始路径。 |
| 第 4 轮 | `gpt_breakthrough3_result.md` | 有限逃逸层面积不等式：圆盘均值 + $5r$ 覆盖给出相对半径损失对 a.e. 参数属于 $\ell^q$（$q>2$），附带逃逸速度 $\log(1/r_N)=o(N^{1/2+\varepsilon})$；指出 $\sum \sqrt{|E_m|}<\infty$ 为未证充分条件，$\ell^q(q>2)$ 不能替代 $\ell^1$。 |
| 第 5 轮 | `gpt_finalattack_result.md` | 连接中心与逃逸尺度：对周期 $p \ge 2$ 中心 $h$，纸面证得 $1/4 \le \rho_{p^2}(h)\cdot |2A_h v_p| \le 10$；消去第 4 轮 $\varepsilon$ 得 a.e. $\log(1/r_N)=o(\sqrt{N})$；排除无穷多次落入 $B(h, e^{-a p^{2/3}})$ 的快速接近中心路径。 |
| 五轮复盘 | `gpt_five_round_review.md` | 判定 **SKIP**。诚实定性为“有价值的技术性重组，无依据宣称开创性突破”。核心缺口为 $\mu((E \cap R)\setminus G)=0$（典型未处理情形如 $-\log|c-h_p|=O(\log p)$），判断很可能需要研究级新结果；Lean 形式化 ALS/PLY/乘子坐标/Koebe 等属多个人年量级。 |
| 第 6 轮 | `gpt_iterate_partial.md`、`gpt_iterate_result.md` | 卫星塔面积衰减**条件定理**：相对周期 2/3/4 对应 1/3/6 槽位，权重和 $1/4+3/9+6/16=23/24<1$，在动力学覆盖假设下整层面积按 $(23/24)^n$ 衰减；同时构造四角窄缝反检验，表明仅靠多项式尺度“慢接近”本身推不出零测。核心缺口仍未无条件缩小。 |

### 3. 已编译验证的 6 份 `.lean` 文件（含若干具名局部引理，Lean 4.33.1 + Mathlib）
以下 6 份文件均经 runner 编译通过（`RC=0`；工具链与 Mathlib 提交号见根目录 `lean-toolchain` 与 `lake-manifest.json`），且经 `#print axioms` 审计为公理干净（仅依赖标准公理 `propext`、`Classical.choice`、`Quot.sound`，不含 `sorryAx`、自定义 `axiom` 或 `Lean.ofReduceBool`；编译与公理审计输出见 `workstream_a_lean_build.log` 与 `workstream_a_axiom_audit.txt`，可通过 `lake build` 与 `#print axioms` 复现）。以下产出均仅为**局部条件成立下的独立引理**，不是主定理证明：

| 文件 | 已验证内容 | 未覆盖部分（诚实边界） |
|---|---|---|
| `area_decrease_scratch.lean` | 通用测度论引理：逐层面积按 $q_k$ 衰减且下确界为 0 则 $S$ 零测 | 未证明实际参数块满足衰减假设 |
| `orbit_tube.lean` | 给定中心轨道与半径控制下的有限步扰动界 $\|z_c(k)-z_h(k)\| \le 2 s b_k$ | 非“任意边界点附近存在固定比例洞” |
| `return_box.lean` | `orbit_error`：小量条件下的返回误差递推控制 | 不保证一般参数出现此类返回段 |
| `escape_layers.lean` | `next_two`（$>5/2$ 两步逃出半径 3）与 `tail_bound`（单调半径望远镜界） | 面积积分与 $5r$ 覆盖不在此文件内 |
| `center_jet.lean` | `step_prod`、`return_prod`（交换环上的纯代数乘积恒等式） | 复参数平面逃逸半径估计未形式化 |
| `tower_weight.lean` | 卫星塔覆盖假设下权重和 $23/24<1$ 导出的零测条件定理 | 缺少把实际动力学参数纳入覆盖假设的证明 |

### 4. 衍生论文潜力评估（衔接工作线 B）
- `gemini_paper_final_answer.md` 与 `paper_novelty_check_excerpts.md` 对从上述研究中独立提炼出的“双曲分量显式证书、伴随引理与残量-距离界”进行了查重与投稿可行性评估：
  - 明确将伴随引理的优先权主张降级为**无优先权声明**（`downgrade_to_no_claim`），贡献定位于“自包含证明 + 显式证书与距离界 + Lean 形式化”；
  - 指出 Lau–Schleicher (math/9411238) 的内部地址算法方向（参数 $\to$ 地址）与无路径代数证书方向（代数候选 $\to$ 身份判定）不同，Levin 2007 (math/0702011) 的恒等式针对 $\rho'/\rho$ 而非 $1/F_q$ 部分分式，并锁定需核查 Levin 2002 (Fund. Math. 171) 全文（该核查已在 Phase 0 完成）。

---

## 五、工作线 B：Major Revision 审稿意见执行归档（全部完成 ✅）

本工作线严格按照 `phase0_revision/Mandelbrot_Research_Revision_Plan.md` 执行，覆盖 **Phase 0**（审稿审计与基线清理）与 **Phase 1**（核心研究推进 §3.1–§7）。

### 1. Phase 0：`phase0_revision/`（全部完成 ✅）

| 交付物 | 状态 | 文件 | 核心结论 |
|---|---|---|---|
| 独立数学正确性审计 | ✅ 完成 | `proof_audit.md`（原始记录 `p0_thm_audit.*`） | **定理 A：`MINOR_GAP`**（卫星分岔逆向量词转文献核实；端点变体尚待补证（非零结式仍可能为非零常数，不足以推出非常数））；**定理 B：`PASS`**（首一性、单根、周期约化、伴随恒等式、面积求和与留数估计全部 `VERIFIED`）。 |
| 审稿问题 A/B/C 勘误 | ✅ 完成 | `errata.md`（原始记录 `p0_issues_ABC.*`） | 审稿意见全部成立，均已给出可直接替换的英文修订文本；问题 C 证得 $\mu \ge p \cdot \operatorname{ord}_{c_0}(\lambda_p^k - 1) \ge p$，**正式撤回“$\mu$ 仅依赖 $k$”的原猜想**。 |
| 原创性文献对照 | ✅ 完成（两版并存） | `literature_novelty_review.md`（Gemini 正式复核版）、`literature_novelty_review.GPT_fallback.md`（GPT 通道故障期兜底历史版） | 已从 impan.pl 重抓 Levin 2002 全文（20 页 PDF）、从 arXiv 重抓 Lau–Schleicher (math/9411238) 与 Levin 2007 (math/0702011) 存入 `sources/`。Gemini 复核在 Levin 2002 定位到 Corollary 1(b) 原文，判定定理 B 为“定量加强”（把握中），其余多数诚实标“无法判定”；未取得全文的 Milnor、Douady–Hubbard、Basu–Pollack–Roy 按纪律不参与比对。 |
| Gemini 独立交叉复核与逆向唯一性 | ✅ 完成 | `phase0_revision/gemini_crosscheck.answer.md`、`phase0_revision/gemini_inverse_unique.answer.md`、`phase0_revision/gemini_lit_ls.answer.md`、`phase0_revision/gemini_lit_lev07.answer.md`、`phase0_revision/gemini_lit_lev02.answer.md` | Phase 0 核心结论交叉复核 **8/8 同意**（`phase0_revision/gemini_crosscheck.answer.md` 为 Phase 0 原始交叉复核记录，Phase 1 阶段对应记录见 `phase1_revision/crosscheck_gemini.md`，各按所属阶段作为依据）；完成逆向唯一性核实，以及 1 份总对照报告（`phase0_revision/literature_novelty_review.md`）与 3 份 Gemini 分文献对照（`gemini_lit_ls` / `gemini_lit_lev07` / `gemini_lit_lev02`）。 |
| Lean 编译复现与公理审计 | ✅ 完成 | `lean_build.log`、`axiom_audit.txt` | 基于 **Lean 4.33.1**（commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`）+ Mathlib（版本与提交号见 `lean-toolchain`、`lake-manifest.json`，可用 `lake build` 与 `#print axioms` 复现），对 Phase 0 全部 **7 份 Lean 源文件**（`gemini_porosity.lean`、`m12_endpoint_cert.lean`、`MainTheoremCertificate.lean`、`MainTheoremSkeleton.lean`、`multibrot_r1_h2_limb_tube.lean`、`multibrot_r1_neutral_window.lean`、`SatelliteFiberGate.lean`）完成编译与审计：**7 份全部 `exit_code=0`**，全部声明公理干净（`#print axioms` 仅含 `propext`、`Classical.choice`、`Quot.sound`，不含 `sorryAx`、自定义 `axiom` 或 `Lean.ofReduceBool`），含补审计 `SatelliteFiberGate.oneFiber` 与 `m12_endpoint_cert`。边界：代码为前提化骨架，非定理 A/B 完整形式化。 |

*(注：Phase 0 表格中原列待生成的论文定理—Lean 声明映射表 `formalization_matrix.md`，已于 Phase 1 §7 完成并归档至 `phase1_revision/formalization_matrix.md`。)*

### 2. Phase 1：`phase1_revision/`（全部完成 ✅）

| 章节 / 任务 | 状态 | 核心产出文件 | 主要数学结果与验证摘要 |
|---|---|---|---|
| **§3.1** 未约化结式的周期重数障碍 | ✅ 完成 | `multiplicity_obstruction.md`、`compute_dynatomic.out` | 未约化结式 $\operatorname{Res}_q$ 的低周期精确分解与重数障碍。证得**精确重数定理**（强于 Phase 0 下界）：真实卫星 $q=pk$（$\operatorname{ord}(\zeta)=k \ge 2$）处，$\operatorname{Res}_q$ 的零点重数恰为 **$p+q$**（利用 Leau–Fatou 花瓣定理 + 唯一临界点 + 横截性 $\lambda'_e(b) \ne 0$）；因子结构 $M_q(c,T)=\prod_{d \mid q} U_{d,q/d}(c,T)^d$。约化方程沿用 §3.1 的记号 $R=U_{p,k}\Delta_q$，在真实卫星处端点重数恰为 2。**sympy 机器验证命中**：$4c+5$ 在 $\operatorname{Res}_4$ 中的重数为 $6$，对应 $p=2,k=2$ 预测 $p+q=6$ ✓。 |
| **§3.2** 局部根分离与误差控制 | ✅ 完成 | `root_separation.md`、`compute_task2_check.log` | 对分离尺度 $d_{\rm sep}$，给出严格无路径阈值 $T_0(d_{\rm sep}) = A(\Delta/2)^{D-M} d_{\rm sep}^M$，较原 $A d_{\rm sep}^D$ 提升 $(\Delta/(2d_{\rm sep}))^{D-M}$ 倍且无需端点坐标（sympy 校验 $T_0=2^{-14}$ vs $d_{\rm sep}^5=2^{-20}$，64x 改进命中）；用最大模原理构造非循环论证；同端点 $<2d_{\rm sep}$、异端点 $>6d_{\rm sep}$，误差预算闭合。 |
| **§3.3** 乘子映射的定量横截性 | ✅ 完成 | `transversality.md` | 父乘子导数下界、抛物分岔分析、端点连续性与无路径区分条件。 |
| **§3.4** 复杂度分析 | ✅ 完成 | `complexity_analysis.md` | 给出无路径代数认证流程的复杂度分解与条件性界。 |
| **§4** 残量-距离界改进 | ✅ 完成 | `residue_distance_improvement.md` | 证得严格无路径界 $\operatorname{dist}(c, Z(F_q)) \le 4^{q+1}|F_q(c)|$（指数斜率由 $5/2$ 降至 $2$，$q \ge 6$ 严格优于原常数）；逐点定位 $C_q^* \le S_q \le C_q$ 的两处放大并在 $q \ge 3$ 证明严格不等式；加权估计 $\beta_q\le\sqrt{3/(q-1)}$（整数 $q\ge 2$）；精确值 $C_1^*=1, C_2^*=2$，$q=3$ 给出夹界 $1.42 < C_3^* < 1.43$（**已获独立高精度数值复核，待严格认证，见第六节**）。多项式/周期无关界仍未判定。 |
| **§5** 统一定理 | ✅ 完成 | `unified_certificate.md` | 建立 A/B 端到端三值认证（`ACCEPT` / `REJECT` / `INCONCLUSIVE`）的隔离—周期—身份—误差流程与停机条件；条件性唯一性要求见证盘 $H_w=\overline D(y_w,r_w)$ 的半径满足 $r_w < \min\{d_2, \rho - e\}$；明确指出无路径版本无法区分分岔角的诚实障碍。 |
| **§6** 实验方案 | ✅ 完成 | `experiment_report.md` | 面向 $q=3$（兔形/共轭兔形/airplane）及 $q=4,5,6$ 的代数标签、独立 ground truth 构建、严格误差接受/拒绝判据、`strict_decision` 的 20 字段记录清单（字段名称及顺序以[任务书原表](phase0_revision/Mandelbrot_Research_Revision_Plan.md)为准）与 runner 可执行清单。**注：本文件为实验方案，非实测数据。** |
| **§7** 形式化映射 | ✅ 完成 | `formalization_matrix.md` | §7 对照六个 Lean 目标与相应论文命题。Phase 0 的编译、公理审计结果按原记录列示，本轮终审另以锁定环境对归档源码做了真实全量编译（13/13 通过，见 `phase1_revision/final_audit/lean_audit/`）。每项目标在归档源码中的实现状态，以及已实现声明对论文命题的覆盖范围，见 §7 逐项对照表。编译/公理审计通过不构成定理 A/B 的完整形式化。 |

### 3. 三方验证与终审闭环
- **机器计算证据（runner sympy）**：`compute_dynatomic.out`（$Q_2, Q_4$ 精确因式分解命中 $p+q=6$）、`compute_task2_check.log`（§3.2 阈值 64x 改进数值校验）。
- **Gemini 盲审与终审**（汇总见 `phase1_revision/gemini_review_summary.md`）：
  - Phase 0 交叉复核：**8/8 同意**（`phase1_revision/crosscheck_gemini.md` / `phase0_revision/gemini_crosscheck.answer.md`）；
  - Phase 1 前段定理盲审：**5/5 正确**（`phase1_revision/gemini_p1_review.answer.md`）；
  - Phase 1 §4–§7 独立终审（`gemini-4-neon` / `xhigh` + 不限 tokens）：task5（§4）、task6（§5）、task8（§7）初判 `MINOR_ISSUES`，task7（§6）判 `PASS`；**全部 `must_fix` 项均已由 Gemini 修正并落盘**，7/7 复核闭环完成。
  - **双向复核闭环（GPT↔Gemini→裁决，见 `phase1_revision/bicheck/`）**：把 Gemini 的 12 条终审意见交回 GPT 作者逐条回应，结果 **10 ACCEPT / 2 CONTEST**；两条 CONTEST 均指出 Gemini 修正文本引入的新残留错误（§5 REJECT 闭盘/开盘边界、§7 `native_decide` 公理过度断言），再交回 Gemini 独立裁决，**两条均 ACCEPT_ANTI（接受作者改正）**并精确回写定稿。该三方闭环内无遗留数学冲突（注：此后 Claude 专家终审另提出体例增强项，见下）。逐条对账表：`phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md`。
  - **低周期数值夹界独立复核**：用 mpmath 90 位精度等价实现 §4 内嵌 SageMath 脚本，6 项断言全部 PASS——$C_3^*=1.4231122...\in(1.42,1.43)$、$q=3$ 根对中点商 $1.365<1.4$、$q=4,5$ 的 $\min|z+\tfrac12|=0.5$ 与 $S_4=3.371<4,\ S_5=2.484<6$（脚本/日志：`low_period_verify_mpmath.py` / `low_period_verify_result.log`）。此为高精度数值复核，**不等同于 QQbar/AA 严格证书**。
- **Claude 专家终审轮（2026-12-05，见 `phase1_revision/claude_review/`）**：新通道 `[高价稳定次kiro]claude-opus-5-5-thinking` / `xhigh`，以**复动力分析方向专家、研究生毕业论文标准**独立终审。
  - **分块终审**：§4–§7 四块均判 `MINOR_REVISION`，共提 25 条意见（含数学严谨性、论文体例、诚信边界）；全部发回 GPT 作者，**25 条全部给出 IMPROVE 文本、0 抗辩**（`claude_vs_gpt_reconciliation.md`、`claude_review{5..8}.answer.md`）。
  - **全文终审**：对整份定稿通读后判 `MINOR_REVISION`、`public_repo_ready=false`，提出 8 条 must_fix + 全局/诚信/结构问题（`fulltext/fulltext_review.md`），核心指出：README 第 6 轮权重等式首项笔误、25 条补丁仅归档未并入定稿、README 把八块统称"三方验证"失实、符号漂移、密钥泄露风险。全部发回 GPT，**19 条全部 IMPROVE、0 抗辩**（`fulltext/gpt_improve/`）。
  - **并入与安全处置**：已确定性并入定稿的纯文本修正——README 权重等式订正为 $1/4+3/9+6/16=23/24$（runner 核对 `tower_weight.lean` 的 `towerQ` 权重确为 $1/2^2,1/3^2,1/4^2$）、§5「等价地→特别地」「$R=\min$ 恒为 $b$」、算例标题规范化、§4 正文写入 mpmath 复核状态；其余 39 条补丁于 2026-12-05 由 GPT 作者以统一符号表逐字段**统稿落地并入定稿**（新通道 `gpt-6.2-astra`/`xhigh`，单字段抗截断），44 条补丁现全部并入；逐条原文、统一符号表与「补丁→定稿位置」对账见 `improvement_dossier.md` 与 `landing/`。仓库内 API key 已从工作树脱敏，并从 git 历史清理后强制推送。终审原文、改善文本、补丁全集均在 `phase1_revision/claude_review/`。
  - **统稿落地完成（2026-12-05）**：全部 44 条补丁已并入 §4–§7 定稿与中英 README，新增主要结果一览、参考文献与随文文件索引，全局记号按唯一符号表统一；中英 PDF 已重渲染。全文终审所列 `must_fix` 的合并项、README 校正项均已落实，具备复审转为 PASS 的条件。

---

## 六、关键诚实边界与未运行项声明

为确保零误导，阅读或引用本仓库任何结论时须严格遵守以下边界：

1. **已证 vs 开放（工作线 A）**：
   - 68 分题 `volume(frontier(multibrotSet n)) = 0` **未解决、未提交**；6 个编译通过的 `.lean` 文件仅为局部引理，不包含主定理；核心缺口 $\mu((E \cap R)\setminus G)=0$ 与 $n>2$ 推广均为开放问题。
2. **无路径判定的固有边界（工作线 B）**：
   - §3.1–§5 的构造**未跟踪分岔路径、未预先识别正确卫星**；当两个候选共享同一端点时，纯根分离阈值无法区分其动力学身份；无路径版本亦不区分分岔角（需额外动力学输入）。
3. **条件性结论与未判定问题（工作线 B）**：
   - §5 是对 Phase 0 接口 A、B 的条件性组合，不是 A、B 的独立证明。凡调用其中一项，均以该项的原陈述成立为前提；对具体输入，只有核实原陈述的全部适用条件，才能引用其结论。§5 中关于闭盘差商隔离和素因子周期过滤的论证仍按各自列明的假设成立。若某次调用所需的条件尚未核实，则该调用不给出判定；在没有独立判据给出结论时，结果保持未定（`INCONCLUSIVE`），不能据此排除候选。
   - §3.4 复杂度分析与 §5 唯一性结论含显式前提条件（如见证盘半径 $R < \min\{d_2, \rho - e\}$）；§4 尚未判定是否存在多项式或周期无关的残量-距离常数界。
4. **仅方案 / 未运行项（切勿将预计当作实测）**：
   - `phase1_revision/experiment_report.md`（§6）是**可执行实验方案，不含实测实验数据**；§5、§6 的内嵌代码（sympy 消元、Python 精确前端自检）均自述未运行。 Phase 1 实际机器计算仅：§3.1/§3.2 的 sympy 符号计算（`compute_dynatomic.out`、`compute_task2_check.log`）与 §4 低周期断言的 mpmath 数值复核（$q=3,4,5$）；未跑完整 CAS 基准或端到端数值实验。GPT 与 Gemini 的文本/推导审阅属**模型复核**，意见一致不构成机器验证或认证。
   - §4 中 $q=3$ 夹界 $1.42<C_3^*<1.43$、$q=3$ 根对中点商 $<1.4$、$q=4,5$ 的 $\min|z+\tfrac12|=1/2$ 与 $S_4<4,S_5<6$ 已用 mpmath 90 位精度**独立数值复核通过**（见 `low_period_verify_result.log`，6/6 PASS）。但这**不是 QQbar/AA 精确代数数的严格认证**：浮点复核未给出根与候选值的严格误差包围，故 GPT 与 Gemini 一致主张，在这些断言取得精确比较证书前，不应在正文中称其为已证结论，正文相应保留「已获独立高精度数值复核、待严格认证」的措辞。
5. **Lean 形式化边界**：
   - 全部通过编译的 Lean 文件（工作线 A 的 6 份 + 工作线 B 的 7 份）均公理干净（无 `sorry`/`axiom`/`admit`/`native_decide`），但均将部分底层复动力系统定理或端点/截断条件作为前提假设；`formalization_matrix.md` 是**6 个目标声明的映射与待核清单，仅 `main_skeleton` 的依赖结构已确认**，其余五项因缺完整类型签名不能凭名称认定义务已消去；不构成定理 A/B 或 68 分题的端到端完整形式化。
6. **文献查重边界**：
   - 已核对全文的文献仅限于 `phase0_revision/sources/` 中实际抓取的 Levin 2002、Levin 2007 与 Lau–Schleicher (math/9411238)；Milnor、Douady–Hubbard、Basu–Pollack–Roy 未取得全文，相关优先权与对比保留开放声明。
```

---

## 参考文献

- [Levin 2002] G. Levin，*On an analytic approach to the Fatou conjecture*，*Fundamenta Mathematicae* **171** (2002)（起止页码未从所存 PDF 确证，不填）。
- [Levin 2007] G. Levin，*Multipliers of periodic orbits of quadratic polynomials and the parameter plane*，[arXiv:math/0702011](https://arxiv.org/abs/math/0702011) (2007)。
- [Lau–Schleicher] E. Lau、D. Schleicher，*Internal addresses of the Mandelbrot set and Galois groups of polynomials*，[arXiv:math/9411238](https://arxiv.org/abs/math/9411238) (1994/2012)。
- [Douady–Hubbard，二次族的外坐标与射线] A. Douady、J. H. Hubbard，*Étude dynamique des polynômes complexes*, parties I–II，Publications Mathématiques d’Orsay 84-02、85-04 (1984–1985)。
- [Douady–Hubbard，直化定理] A. Douady、J. H. Hubbard，*On the dynamics of polynomial-like mappings*，Ann. Sci. École Norm. Sup. (4) **18** (1985), 287–343。
- [Leau–Fatou 花瓣定理] 抛物点局部动力学的经典结果，见上述 Levin 2002 及 Douady–Hubbard 文献中的引用；本文仅用其标准陈述，未独立核对原始手稿。
- [PLY 乘子不等式] Pommerenke–Levin–Yoccoz 关于乘子与参数位置的不等式，经 Levin 2002/2007 引用；本文按这些来源所述使用。
- [Avila–Lyubich–Shen] 关于二次族刚性/唯一性的结果，作为背景引用；未取得全文独立核对。
- [Milnor] J. Milnor，*Dynamics in One Complex Variable*，作为二次族动力学的标准教材引用；未取得全文独立核对。
- [Basu–Pollack–Roy] S. Basu、R. Pollack、M.-F. Roy，*Algorithms in Real Algebraic Geometry*，作为实半代数分解/量词消去算法的经典出处引用；未取得全文独立核对。

正文使用经典结果处已注明所用命题及其适用对象。文献给出的射线或直化结果与本文算例的具体标签核验分别引证；对未取得全文独立核对的条目，仅作背景引用，不作为本文结论的依据。
