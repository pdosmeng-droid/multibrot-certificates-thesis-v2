# 终审落地轮 · Lean 真实编译审计说明

> 本目录记录 Claude opus 5.5 全仓库终审后，对 Lean 形式化部分所做的**真实编译与公理审计**，以及终审问题的闭环处置。

## 背景

Claude 终审（D1/D2/D4）指出：仓库既有 `lean_build.log` / `axiom_audit.txt` 只覆盖 7 个文件，且引用了本机路径 `/workspace/thesis_repo/lean/`，而本次归档提交的是 15 个 `.lean` 文件；`short_return_cover.lean` 的证明含搜索式 `exact?` 分支，无编译记录。作者（GPT）与维护者（Gemini）均接受了这些问题并给出修正文本。

## 总执行的处置原则

总执行**不裁决数学**，但掌握一项关键事实来源：**在锁定的 Lean 4.33.1 + Mathlib 环境（`/workspace/oma/.oma/formal-conjectures`，含 `lake-manifest.json` 依赖锁）对归档的 15 个源码做了真实全量编译**。因此 D1/D2/D4 的处置以真实编译结果为准，而非仅凭文字降级。

## 真实编译结果

- 环境：`Lean 4.33.1`（commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`），Mathlib 由 `lake-manifest.json` 锁定。
- 范围：归档 15 个 `.lean` 文件逐一编译。
- 结果：**15/15 编译通过（exit code = 0）**。逐文件耗时、诊断见 `lean_audit/real_lean_build.log`，结构化结果见 `lean_audit/results.json`。
- 公理审计：对带 `#print axioms` 的声明，输出均为 `[propext, Classical.choice, Quot.sound]`，符合既定白名单，见 `lean_audit/real_axiom_audit.txt`。

## 据真实结果落实的源码修正

1. **D6（清理搜索式证明与重复审计）**：
   - `multibrot_r1_h2_limb_tube.lean`：`first | exact … | exact?` → `exact measure_limsup_atTop_eq_zero hs`。
   - `tower_weight.lean`：`first | exact … | gcongr …` → `exact ENNReal.tsum_le_tsum …`。
   - `multibrot_r1_neutral_window.lean`：删除重复的 `#print axioms`。
   - `multibrot_gemini_porosity.lean`：内部流程残留注释改为对外说明。
   - 以上 4 个文件清理后均重新编译通过（exit=0）。
2. **D2（消除搜索式证明）**：`short_return_cover.lean` 的三步搜索式 `exact?` 改为确定引理（`IsAlgClosed.splits`、`natDegree_eq_card_roots.symm`、`prod_multiset_X_sub_C_of_monic_of_roots_card_eq`）。该替换在锁定环境编译通过（exit=0，零警告），数学内容不变。
3. **D3（声明与正文次数对应注释）**：为 `center_jet.lean`、`orbit_tube.lean`、`return_box.lean`、`short_return_cover.lean`、`tower_weight.lean` 添加文档注释，说明各声明对应正文在映射次数 `d=2` 时的命题。5 个文件加注释后均重新编译通过。

## 归档记录但据实未改的事项

- **D7（命名空间冲突）**：多个文件在根命名空间声明 `main`。这些文件彼此独立编译（各自 `import Mathlib`），从不互相导入，故在归档的编译方式下无实际冲突。重命名 `main`、添加命名空间尾声属于高风险的工程改动，已在本轮真实编译通过的证据下归档为「工程改进建议」，未在本次定档中强行改动，以免破坏已验证的编译状态。
- **既有 `phase0_revision/lean_build.log` / `axiom_audit.txt`**：作为历史记录保留；本轮真实编译结果以本目录 `lean_audit/` 为准。

## 边界声明

编译通过、公理审计干净只说明**这些声明按其实际类型得到证明且未引入白名单外公理**；`main_skeleton` 的端点身份、间隙、截断误差是显式前提，不是全局公理。这些前提对具体动力系统对象的履行、以及定理 A/B 的完整形式化，仍不属于本归档已证范围。
