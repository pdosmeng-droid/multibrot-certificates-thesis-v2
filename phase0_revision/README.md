# Phase 0 — Major Revision 审稿意见执行归档

本目录对应任务书 `Mandelbrot_Research_Revision_Plan.md`（原始审稿意见，见本目录根）的第 11 节 Phase 0。
分工：GPT (gpt-6.2-astra) 主导数学审计与问题处理；Gemini 兜底 GPT 无法完成项（文献全文比对、逆向量词核实）；runner 只做归档、抓材料、跑 Lean、编译验收，不做数学判断。

**通道变更记录（2026-12-05）**：原 `kx-api.top` 中转站全模型账户池耗尽（GPT/Gemini/Claude 全 503）。用户指定新 Gemini 通道 `https://api.blanka.cc`，经 45 个 Gemini 变体真实盲测选出最强数学模型 `[抗截断][特价纯血]gemini-4-hydrogen`（自由推理）与 `[vertex]gemini-3.1-pro-preview`（结构化输出），思考模式 **Max**。本轮重跑完成：Phase 0 核心结论交叉复核 **8/8 同意**（gemini_crosscheck.answer.md）、逆向唯一性核实、文献对照 4 份（多数诚实标"无法判定"，未虚构出处）。配置见 `/workspace/oma_secrets/gemini_env`。

## 任务书要求的 Phase 0 交付物状态

| 交付物 | 状态 | 文件 |
|---|---|---|
| 独立数学正确性审计 | ✅ 完成 | `proof_audit.md` |
| 已发现问题勘误 | ✅ 完成 | `errata.md` |
| 原创性文献对照 | ✅ 完成 + ✅ 已由 Gemini (opus-4-8) 独立复核（此前 opus-5-5 通道故障期间由 GPT 兜底；两版并存） | `literature_novelty_review.md`（Gemini 复核版）、`literature_novelty_review.GPT_fallback.md`（GPT 兜底版） |
| Lean 编译复现日志 | ✅ 完成 | `lean_build.log` |
| 公理审计 | ✅ 完成 | `axiom_audit.txt` |
| 论文定理—Lean 声明映射表 | ⏳ Phase 4 | `formalization_matrix.md`（待生成） |

## 核心结论（GPT 独立复核）

- **定理 A：MINOR_GAP**。多数审计项 `VERIFIED`；两处 GAP：
  - 卫星分岔**逆向量词**需核对文献（NEEDS_LIT，已转 Gemini）；
  - 端点变体漏写一个"非零结式仍可能为常数"的补证，GPT 给出具体补法。
- **定理 B：PASS**。首一性、单根、周期约化、隐函数定理重证伴随恒等式、面积求和与指数计算全部 `VERIFIED`；留数和估计闭合，只需分支内部不交。
- **问题 A/B/C**：审稿意见全部成立，GPT 各给出可直接替换的英文文本（见 `errata.md`）。
  - 问题 C 关键：`μ ≥ p·ord_{c₀}(λ_p^k−1) ≥ p`，"μ 仅依赖 k"的猜想须撤回。

## runner 证据（真实）

- 7 份 Lean 全部 `exit_code=0`；全部实际声明公理干净（仅 `propext / Classical.choice / Quot.sound`）。
- 补审计 `SatelliteFiberGate.oneFiber`、`m12_endpoint_cert` 亦干净。
- 边界：骨架把端点身份/间隙/截断误差作为前提，不是 A/B 的完整形式化。

## 材料获取记录

- Levin 2002 (Fatou conjecture)：原本地文件为 404 坏文件，从 impan.pl 重抓成功（20 页 PDF）。
- Lau–Schleicher (math/9411238)、Levin 2007 (math/0702011)：原本地 PDF xref 损坏，从 arxiv 重抓成功。
- 全文见 `sources/`（PDF + 提取文本）。
- 未取得全文：Milnor、Douady–Hubbard、Basu–Pollack–Roy —— 按纪律不参与比对。

## 原始产出（prompt / answer / run log）

- `p0_thm_audit.*`：定理 A/B 审计。
- `p0_issues_ABC.*`：问题 A/B/C 处理。
- `gemini_*.prompt.md` / `.answer.md`：Gemini 任务。opus-5-5 时期的 `gemini_lit_review`/`gemini_inverse_unique` 曾因通道故障失败；切换 opus-4-8 后 `gemini_inverse_unique.answer.md`、`gemini_lit_ls/lev07/lev02.answer.md` 全部一次成功完成复核。
- `gpt_lit_and_inverse.prompt.md` / `.answer.md`：GPT 兜底文献对照 + 逆向量词（Gemini opus-5-5 通道故障期间代跑）；Gemini 通道恢复并复核后，该兜底版作为历史并存记录保留，不再承担"唯一正式结论"角色。
- `literature_novelty_review.GPT_fallback.md`：GPT 兜底版（历史）；`literature_novelty_review.md`：Gemini (opus-4-8) 复核版（正式）。**最终状态**：Gemini 复核已完成，两版如实并存；差异——Gemini 在 Levin 2002 一条定位到 Corollary 1(b) 原文，判"定理 B 为定量加强"（把握中），GPT 兜底版三条全判"无法判定"。以 Gemini 复核版为正式结论，兜底版仅供对照，不擅自裁决冲突。
