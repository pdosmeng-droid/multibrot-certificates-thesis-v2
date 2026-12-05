# 仓库全局认知档案（pdosmeng-droid/oma-research-artifacts）

## 仓库定位与入口

- **仓库定位**：归档复动力系统与 Mandelbrot 集研究相关的**两条并行工作线**的全部数学推导、审稿修订、文献对照、计算验证与 Lean 4 形式化产物：
  - **工作线 A（68 分开放题攻坚）**：攻关 `Mandelbrot.volume_frontier_multibrotSet_eq_zero`（$n \ge 2$ 时 Multibrot 集边界零面积），目前**已归档、未提交、不继续投入**。
  - **工作线 B（Major Revision 执行）**：按 `phase0_revision/Mandelbrot_Research_Revision_Plan.md` 执行 Phase 0（审稿审计与基线清理）与 Phase 1（核心研究推进 §3.1–§7），**Phase 0 与 Phase 1 全部完成**。
- **唯一权威入口**：根目录 `README.md`（中文）。
- **衍生阅读版本**：`README.en.md`（由 Gemini 依据 `README.md` 翻译的英文版，逐节对应），以及依据统稿后 README 渲染的全文档案 PDF `README.zh.pdf` 与 `README.en.pdf`。
- **仓库当前 git 状态**：材料未记录具体 `HEAD` 提交哈希及工作区是否干净（`git status`）；材料明确说明 `gemini_env.config` 中的 API key 已从工作树脱敏，并从 git 历史清理后强制推送。

## 目录职责表

| 目录 | 职责说明 |
|---|---|
| `./`（仓库根目录） | 存放唯一权威入口 `README.md`、英文版 `README.en.md`、渲染 PDF（`README.zh.pdf`/`README.en.pdf`）；工作线 A 的方向评估、6 轮攻坚记录/复盘、提示词与日志；以及 6 份经 Lean 4.33.1 + Mathlib 编译通过的局部引理 `.lean` 文件与相关辅助脚本/文献摘录。 |
| `phase0_revision/` | Workstream B 的 Phase 0 归档目录。包含修订计划书 `Mandelbrot_Research_Revision_Plan.md`、定理 A/B 独立审计 `proof_audit.md`、审稿问题 A/B/C 勘误 `errata.md`、原创性文献对照（`literature_novelty_review.md` 及历史兜底版 `GPT_fallback.md`）、原始文献 `sources/`（Levin 2002/2007、Lau–Schleicher）、Gemini 交叉复核与逆向唯一性报告、7 份 Lean 编译日志与公理审计（`lean_build.log`、`axiom_audit.txt`）及 `full_run/` 子目录。 |
| `phase1_revision/` | Workstream B 的 Phase 1 核心研究与交付目录。包含 §3.1–§3.4 与 §4–§7 共 8 份产出文档、sympy 计算日志（`compute_dynatomic.out`、`compute_task2_check.log`）、mpmath 低周期数值复核脚本与日志、GPT 分字段抗截断运行日志（`gpt_p1_split_run.log`）、Gemini 盲审与 §4–§7 终审记录（`gemini_finalcheck_task5..8.md`、`gemini_review_summary.md`、`gemini_applied_fixes.log`）、API 通道配置 `gemini_env.config` 及交付目录说明 `phase1_revision/README.md`。 |
| `phase1_revision/bicheck/` | GPT↔Gemini 双向复核与裁决闭环目录。存放逐条对账表 `gpt_vs_gemini_reconciliation.md`、GPT 对 12 条终审意见的回应（`gpt_responses/`）、Gemini 对 2 条 CONTEST 的独立裁决（`gemini_adjudication/`）以及裁决与 PDF 制作脚本（`adjudicate_contests.py`、`gpt_response_review.py`、`make_pdfs.py`）。 |
| `phase1_revision/claude_review/` | Claude opus 5.5 专家终审轮归档目录。包含 §4–§7 分块终审（`claude_review5..8.answer.md`）、分块对账 `claude_vs_gpt_reconciliation.md`、GPT 分块改善（`gpt_improve/`）、全文终审与改善（`fulltext/`）、44 条改善补丁全集与统稿对账 `improvement_dossier.md` 及相关脚本。 |
| `phase1_revision/claude_review/landing/` | 44 条补丁统稿落地执行目录。包含唯一符号表 `notation.md`、统稿替换与中英同步脚本（`land_readme.py`、`sync_en.py`、`apply_landing.py` 等）、运行日志（`landing_run.log`、`en_sync.log`）及逐字段落地输出（`out/*.json`）。 |

## 关键文件及状态表

| 路径 | 作用 | 当前状态/边界 |
|---|---|---|
| `README.md` | 全仓库唯一权威入口，汇总主要结果、参考文献、双工作线状态、随文索引与诚实边界 | 已完成 44 条补丁统稿更新（含订正第 6 轮权重等式为 $1/4+3/9+6/16=23/24$） |
| `README.en.md` | 权威入口的英文翻译版（Gemini 翻译） | 已同步更新（`en_sync.log`），与中文版逐节对应 |
| `README.zh.pdf` / `README.en.pdf` | 中英 README 的全文档案 PDF | 已据统稿落地后的 README 重新渲染 |
| `phase0_revision/Mandelbrot_Research_Revision_Plan.md` | Workstream B 的任务书与 §6 20 字段原表依据 | 已完成执行；含定理 A/B 原陈述 |
| `phase0_revision/proof_audit.md` | 定理 A/B 独立数学正确性审计 | 已完成；定理 A 判 `MINOR_GAP`（条件性），定理 B 判 `PASS` |
| `phase0_revision/errata.md` | 审稿问题 A/B/C 勘误及英文修订文本 | 已完成；正式撤回“$\mu$ 仅依赖 $k$”原猜想 |
| `phase0_revision/literature_novelty_review.md` | 原创性文献对照（Levin 2002/2007、Lau–Schleicher） | 已完成（另有 `GPT_fallback.md` 历史兜底版）；未取全文的文献保留开放声明 |
| `phase0_revision/lean_build.log` / `axiom_audit.txt` | Phase 0 的 7 份 Lean 编译与公理审计记录 | 7/7 `exit_code=0`，公理干净；属前提化骨架，非定理 A/B 完整形式化 |
| `phase1_revision/multiplicity_obstruction.md` | §3.1 未约化结式周期重数障碍（精确重数 $p+q$） | 已完成；sympy（`compute_dynatomic.out`）命中 $Q_4$ 含 $(4c+5)^6$ |
| `phase1_revision/root_separation.md` | §3.2 局部根分离与误差控制（阈值 $T_0(d)$） | 已完成；sympy（`compute_task2_check.log`）校验 64x 改进命中 |
| `phase1_revision/transversality.md` | §3.3 乘子映射定量横截性 | 已完成；未跑完整 CAS 基准 |
| `phase1_revision/complexity_analysis.md` | §3.4 复杂度分析 | 已完成；含显式前提条件 |
| `phase1_revision/residue_distance_improvement.md` | §4 定稿：残量-距离界改进（$C_q^* \le 4^{q+1}$、加权估计、低周期夹界） | 已统稿落地；多项式/周期无关界未判定，低周期夹界仅获数值复核 |
| `phase1_revision/unified_certificate.md` | §5 定稿：统一认证定理（三值判定 `ACCEPT`/`REJECT`/`INCONCLUSIVE`） | 已统稿落地；条件性组合 Phase 0 接口 A/B，内嵌代码未运行 |
| `phase1_revision/experiment_report.md` | §6 定稿：周期 3–6 实验方案、标签、判据与 20 字段清单 | 已统稿落地；**仅为可执行方案，不含实测数据**，内嵌代码未运行 |
| `phase1_revision/formalization_matrix.md` | §7 定稿：论文定理与 6 个 Lean 目标声明映射表 | 已统稿落地；仅 `main_skeleton` 依赖结构已确认，其余 5 项缺完整类型签名待核实 |
| `phase1_revision/low_period_verify_mpmath.py` / `.log` | §4 低周期断言（$q=3,4,5$）90 位精度 mpmath 复核脚本与结果 | 6/6 PASS；**属高精度数值核对，非 QQbar/AA 严格证书** |
| `phase1_revision/gemini_finalcheck_task5..8.md` | Gemini 对 §4–§7 的独立终审意见 | 已完成（task5/6/8 初判 `MINOR_ISSUES`，task7 判 `PASS`），`must_fix` 已修正落盘 |
| `phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md` | GPT↔Gemini 双向复核逐条对账 | 已闭环（10 ACCEPT / 2 CONTEST → 2 ACCEPT_ANTI），无遗留数学冲突 |
| `phase1_revision/claude_review/improvement_dossier.md` | Claude 分块（25 条）+ 全文（19 条）共 44 条改善补丁全集与落地对账 | 44 条全由 GPT IMPROVE，已全部并入定稿与中英 README |
| `phase1_revision/claude_review/landing/notation.md` | §4–§7 唯一统一符号表（四方案裁决产物） | 已作为统稿替换基准并落地 |
| `phase1_revision/gemini_env.config` | 新 API 通道 `https://api.blanka.cc` 配置 | 密钥已从工作树脱敏 |
| 根目录 6 份 `.lean`（`area_decrease_scratch.lean` 等） | 工作线 A 的 6 个局部引理 | Lean 4.33.1 + Mathlib 编译通过（`RC=0`，公理干净），非 68 分主定理证明 |

## 已完成处置清单

1. **密钥脱敏与 git 历史清理**：`phase1_revision/gemini_env.config` 中的 API key 已从工作树脱敏，并从 git 历史清理后强制推送。
2. **Gemini 终审与双向复核闭环**：§4–§7 经 Gemini（`gemini-4-neon`/`xhigh`）独立终审并修正 `must_fix` 后，交回 GPT 逐条回应（10 ACCEPT / 2 CONTEST），两条 CONTEST（涉及 §5 REJECT 闭/开盘边界与 §7 `native_decide` 公理断言）再经 Gemini 裁决均获 `ACCEPT_ANTI` 并回写定稿，三方闭环收敛。
3. **44 条补丁统稿落地**：Claude opus 5.5 专家分块终审（25 条）与全文终审（19 条）共 44 条意见全部由 GPT 给出 `IMPROVE` 文本、0 抗辩。阶段 A 先行并入确定性文本修正（含订正 README 第 6 轮权重等式、§5 文本修正、算例标题规范化、§4 写入 mpmath 复核状态）；其余 39 条由 GPT 于 2026-12-05 按字段拆分统稿并入 §4–§7 定稿（38 个 JSON 字段）及中英 README，按 `landing/notation.md` 统一全章记号并清理过程性措辞。
4. **中英 PDF 重渲染**：已依据统稿落地后的 `README.md` 与 `README.en.md` 重新渲染 `README.zh.pdf` 与 `README.en.pdf`。

## 中英 README 对应情况

- `README.en.md` 由 Gemini 依据 `README.md` 翻译，声明“两版内容逐节对应”。
- 两者共享完全一致的章节结构：开头说明 → 主要结果一览（记号、定理 A/B、状态读法、结论表）→ 参考文献 → 一/I 两条工作线总览 → 二/II 协作分工、署名规范与基础设施变更 → 三/III 随文文件索引 → 四/IV 工作线 A 档案 → 五/V 工作线 B 归档 → 六/VI 关键诚实边界与未运行项声明。
- 统稿落地的 README 更新项（结果一览、参考文献、随文文件索引、§5–§7 状态与边界校正、Claude 轮与统稿落地说明）已在中英两版同步生效。
- 细节差异：`README.en.md` 的 Results at a Glance 表格中，定理 A 与定理 B 的 Location 列链接锚文本仍保留中文 `[定理 A 原陈述]` 与 `[定理 B 原陈述]`（英文版 §6 链接已译为 `[original task sheet]`）。

## 已知敏感/边界事项

- **已证 vs 开放与条件性边界**：工作线 A（68 分题）未解决、未提交；定理 A 为条件性（`MINOR_GAP`）；§5 是对 Phase 0 接口 A/B 的条件性组合而非独立证明；§3.4 复杂度与 §5 唯一性含显式前提；§4 多项式/周期无关界仍未判定；无路径判据不跟踪路径，无法区分共享端点的候选及分岔角。
- **未运行项与数值/严格证书区分**：`experiment_report.md`（§6）仅为可执行方案，不含实测数据；§5、§6 内嵌代码自述未运行。Phase 1 实际机器计算仅包括 §3.1/§3.2 的 sympy 符号计算与 §4 低周期（$q=3,4,5$）mpmath 90 位数值复核（6/6 PASS）；该数值复核**不是 QQbar/AA 严格证书**，正文保留「待严格认证」措辞；模型复核一致不构成机器验证或证明。
- **Lean 形式化边界**：工作线 A（6 份）与工作线 B（7 份）Lean 文件均公理干净（无 `sorry`/`axiom`/`admit`/`native_decide`），但均为前提化局部引理或骨架；`formalization_matrix.md` 中仅 `main_skeleton` 依赖结构已确认，其余 5 项缺完整类型签名待核实。
- **文献查重边界**：仅对实际抓取到 `phase0_revision/sources/` 的 Levin 2002、Levin 2007、Lau–Schleicher 做了全文比对；Milnor、Douady–Hubbard、Basu–Pollack–Roy 未取得全文，相关优先权对比保留开放。
- **交付目录 README 滞后与过程文件残留**：`phase1_revision/README.md` 仍保留统稿前的旧表述（称“其余 44 条补丁完整归档于 `improvement_dossier.md`……作为体例增强稿”）及 `/workspace/...` 本机路径引用；同时根目录与子目录保留了大量过程性文件（`*.prompt.md`、`*.answer.md`、`*.log`、临时脚本等）。

## 我对仓库的整体判断

仓库的主入口中英 README、§4–§7 定稿、三方/双向复核与 44 条补丁统稿落地在核心数学表述和诚实边界上整体自洽、严谨；最可能被终审质疑的地方在于 `phase1_revision/README.md` 未随统稿同步更新（仍称 44 条补丁仅作“体例增强稿”归档且含 `/workspace/` 本机路径）、`README.en.md` 表格中残留两处中文链接锚文本，以及仓库根目录大量未归档的中间过程文件缺乏清理或统一说明。