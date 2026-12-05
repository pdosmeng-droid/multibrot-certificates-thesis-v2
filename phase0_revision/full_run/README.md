# Phase 0 完整运行（GPT 独立通读任务书全文）

分工：GPT (gpt-6.2-astra) 通读 383 行审稿任务书全文 + runner 实测证据，独立产出全套 Phase 0 交付物。
这是对分段运行（proof_audit.md / errata.md / literature_novelty_review.md 在上一级目录）的**完整重跑与交叉验证**。

- 输入：`gpt_full_phase0.prompt.md`（任务书全文 14167 字符 + runner 证据）
- 输出：`gpt_full_phase0.answer.md`（11515 字符，六块）
- 六份交付物：proof_audit / errata / literature_novelty_review / lean_reproduction / writing_audit / phase0_summary

## 与分段版的交叉验证
两次独立运行结论一致：定理 B PASS、定理 A MINOR_GAP（逆向量词 NEEDS_LIT）、问题 A/B/C 全部成立、
未约化结式 mu>=p 须撤回 k-only 猜想。完整版额外补出 §10 写作规范审计（writing_audit）
与三处手算反例（Q=(4c-1)(4c+3)^3、q=2 最近根不唯一、周期3原始型候选排除）。

## 诚实边界（完整版自我声明）
- 球算术/浮点/TeX 编译/代理侧 Lean 重跑均 NOT RUN；唯一机器证据是 runner 的七个 exit_code=0。
- 三份文献全文项目已取得但本轮未逐页比对，文献表只给入口与数学对照对象，不冒充页码。
- L0 指定范围通过；发布提交绑定、完整声明类型、truncPairError 单独公理审计、L1-L5 均开放。
