# Phase 1 — 核心研究推进归档

对应任务书 `Mandelbrot_Research_Revision_Plan.md` 的 Phase 1（P1）。分工：GPT 主导数学推进，Gemini 兜底/交叉验证，runner 只归档、抓材料、跑计算、上传，不做数学判断。

## 本轮完成

### 任务1 §3.1 未约化结式的周期重数障碍（P1 第一优先）

| 项 | 状态 | 文件 |
|---|---|---|
| GPT 核心产出（因子结构+精确重数定理+约化相容性+对比） | ✅ 完成 | `multiplicity_obstruction.md` |
| runner sympy 低周期精确计算 | ✅ 完成 | `compute_dynatomic.out` |
| Phase 0 结论 Gemini 交叉验证 | ✅ 8/8 同意 | `crosscheck_gemini.md` |
| Phase 1 定理 Gemini 盲审 | ✅ 5/5 正确（新通道 api.blanka.cc / max 思考） | `gemini_p1_review.answer.md`、`gemini_review_summary.md` |

### 任务2 §3.2 局部根分离与误差控制

| 项 | 状态 | 文件 |
|---|---|---|
| GPT 核心产出（余因子下界/阈值改进/无循环论证/统一判决/成本拆分） | ✅ 完成 | `root_separation.md` |
| runner sympy 手算尺度校验 | ✅ 完成（T0=2⁻¹⁴ vs d⁵=2⁻²⁰，改进 64x 命中） | `compute_task2_check.log` |

**关键结果**：严格无路径阈值 `T₀(d)=A(Δ/2)^{D−M}d^M`，比原 `Ad^D` 大 `(Δ/2d)^{D−M}` 倍，且**不需要端点坐标**；用最大模原理证明整条尾迹逼近自己的极限（非循环）；同端点 <2d、异端点 >6d，误差预算闭合（τ≤d/4、区间宽≤d/2、4d 分割）。诚实边界：两个候选共享端点时根分离无法区分身份——这需动力学依据，不属本阈值结论。

### 任务3 §3.3 乘子映射的定量横截性
| 项 | 状态 | 文件 |
|---|---|---|
| GPT 核心产出（父乘子导数下界/抛物分岔/端点连续性/无路径区分） | ✅ 完成 | `transversality.md` |

## 关键结果（GPT，经机器证据部分验证）
- **精确重数定理（强于 Phase 0 的下界）**：真实卫星 q=pk、ord(ζ)=k≥2 处，未约化 Q 的零点重数恰为 **p+q**（r=1 时为 e）；不再是"至少 p"。推导用 Leau–Fatou 花瓣定理 + 唯一临界点得 m=r，加推前反证的横截性 λ'_e(b)≠0。
- **因子结构**：M_q(c,T)=∏_{d|q} U_{d,q/d}(c,T)^d，指数 d 来自轨道的点数。
- **约化方程**：R=U_{p,k}Δ_q 对父/子曲线仍成立，真实卫星处端点重数恰为 2（与 p,k 无关），且这是公共方程的下限。
- **残量接口新界**：给出独立于原 L 的严格常数，全局指数改进（但方向 B 的 F_q 残量常数未被调用/改善）。

## 机器交叉验证（runner sympy，非数学判断）
- Q_2=(4c−1)(4c+3)^3（与 Phase 0 手算反例一致）
- Q_4=(4c−1)(4c+3)^3(4c+5)^6(16c²−8c+5)^5(64c³+144c²+108c+135)^4
- **GPT 预测命中**：p=2,k=2 卫星 b=−5/4 处重数预测 p+q=6，sympy 实测 6 阶 ✓

## 诚实边界
构造未跟踪路径、未预先识别正确卫星；只给 q≤4 精确手算，未跑 CAS 基准/编译/数值实验；未证明有效导数下界、局部 κ、总泰勒阶数或端到端位复杂度。Gemini 盲审已于 2026-12-05 用新通道完成：5/5 正确（见 gemini_review_summary.md）。

## Phase 1 进度（2026-12-05 最终状态：全部完成 ✅）
- §3.1 重数障碍 ✅、§3.2 根分离 ✅、§3.3 横截性 ✅（旧 GPT 通道）
- §3.4 复杂度 ✅（`complexity_analysis.md`）
- §4 残量-距离界 ✅（`residue_distance_improvement.md`）、§5 统一定理 ✅（`unified_certificate.md`）、§6 实验方案 ✅（`experiment_report.md`）、§7 形式化映射 ✅（`formalization_matrix.md`）——均 GPT `[官key]gpt-6.2-astra` 产出。
- Gemini 复核（xhigh + 不限 tokens，gemini-4-neon）7/7 全部完成（见 `gemini_review_summary.md`）。
- **§4–§7 独立终审闭环（2026-12-05 完成）**：Gemini 用 neon/xhigh 对 GPT 的 §4–§7 四块产出逐项终审（`gemini_finalcheck_task5..8.md`）：task5/6/8 = MINOR_ISSUES、task7 = PASS；全部 must_fix（含 §5 两处阈值不自洽：`U≤6d/L≥2d` 判据、REJECT 条件 `≥ρ+e`）已由 Gemini 修正并落盘（见 `gemini_applied_fixes.log`、`task*.pre_fix.json` 在 `/workspace/gemini_rest/`）。终审原文与修正记录均在 `gemini_finalcheck_task*.md`。
- **双向复核与裁决闭环（2026-12-05 完成，见 `bicheck/`）**：把 Gemini 的 12 条终审意见交回 GPT 作者逐条回应——**10 ACCEPT / 2 CONTEST**（`bicheck/gpt_responses/`，对账表 `bicheck/gpt_vs_gemini_reconciliation.md`）。两条 CONTEST 均指出 Gemini 上轮落盘修正文本引入的新残留错误：① §5 REJECT 分支残留「排除闭盘 D(c,ρ) 一切根」与 ≥ρ+e 非严格阈值冲突；② §7 断言 `native_decide`「必然同时引入两项公理」为过度断言。再交回 Gemini 独立裁决（`bicheck/gemini_adjudication/`），**两条均 ACCEPT_ANTI（接受作者改正）**，其建议文本已精确替换争议句并回写 `gpt_p1_task6/8.answer.md` 与对应交付文件。三方闭环完全收敛，无遗留数学冲突。
- **低周期数值夹界独立复核（2026-12-05 完成）**：SageMath 不可安装，用 mpmath 90 位精度等价实现 §4 内嵌脚本（`low_period_verify_mpmath.py`），6/6 断言 PASS（`low_period_verify_result.log`）：C₃*=1.4231122…∈(1.42,1.43)、q=3 根对中点商 1.365<1.4、q=4 min|z+½|=0.5 且 S₄=3.371<4、q=5 min|z+½|=0.5 且 S₅=2.484<6。GPT 与 Gemini 一致确认：此为高精度数值复核，**非 QQbar/AA 严格证书**，正文保留「待严格认证」措辞。
- **Claude opus 5.5 专家终审轮（2026-12-05 完成，见 `claude_review/`）**：新通道 `[高价稳定次kiro]claude-opus-5-5-thinking` / `xhigh`，以复动力分析专家、研究生毕业论文标准独立终审。
  - 分块终审 §4–§7 四块均 `MINOR_REVISION`、共 25 条意见（`claude_review{5..8}.answer.md`），发回 GPT 后 **25 条全 IMPROVE、0 抗辩**（`claude_vs_gpt_reconciliation.md`）。
  - 全文终审判 `MINOR_REVISION`、`public_repo_ready=false`、8 条 must_fix + 全局/诚信/结构问题（`fulltext/fulltext_review.md`），发回 GPT 后 **19 条全 IMPROVE、0 抗辩**（`fulltext/gpt_improve/`）。编辑指出 README 权重等式首项笔误、补丁仅归档未并入、"三方验证"失实、符号漂移、密钥泄露等。
  - 确定性修正已并入定稿（见 `gpt_p1_task5/6.answer.md`）：README 权重等式订正为 1/4+3/9+6/16=23/24（runner 核对 `tower_weight.lean` 的 `towerQ`）、§5「等价地→特别地」与「R=min 恒为 b」、算例标题规范化、§4 写入 mpmath 复核状态；其余 44 条补丁完整归档于 `improvement_dossier.md`（含补丁→定稿位置对账），作为体例增强稿。`gemini_env.config` 密钥已从工作树脱敏并从 git 历史清理。
- **GPT §4-§7 抗截断方案**：新中转站对单请求长思考有 ~126s 静默硬截断（`ttfb≈126s, completion_tokens=0`）。改为**每个 JSON 字段单独一个请求**（拆 prompt 降难度），保持最高思考档 **xhigh**（新 base 硬性不支持 `max`，`xhigh` 为其最高档）+ 不限 tokens + 流式；失败请求自动重试。全部字段完整产出并合并为 `phase1_resultN` fenced block。实测单字段思考 12–130s，少数触顶请求经 1 次重试后成功。运行日志见 `gpt_p1_split_run.log`。
- 流式修复：llm.py 支持 `max_tokens=None`（不发该字段，思考自然收尾）、消费 `reasoning_content` 刷新读计时器、默认读超时 900s、`on_progress` 回调。拆分 runner 见 `/workspace/split_prompt_run2.py`。

### §4-§7 四块交付摘要（GPT，诚实边界）
- **§4 残量-距离界**：证得严格无路径界 `dist(c,Z(F_q)) ≤ 4^{q+1}|F_q(c)|`（指数斜率由 5/2 降到 2，q≥6 优于原常数）；`C_q^*≤S_q≤C_q` 两处放大逐点定位；q≥3 时 `C_q^*<S_q<C_q` 严格；给出更强单根有限可算下界与加权面积估计 `β_q`（`β_q≤√(3/(q−1))`）；`C₁*=1,C₂*=2`，q=3 夹界 1.42–1.43。多项式/周期无关界未判定。
- **§5 统一定理**：给出 A/B 端到端三值认证（ACCEPT/REJECT/INCONCLUSIVE）的隔离—周期—身份—误差流程与停机条件；条件性唯一性需见证盘半径 `R<min{d₂,ρ−e}`；指出无路径版本不区分分岔角的诚实障碍。
- **§6 实验方案**：q=3 兔形/共轭兔形/airplane 的代数标签与独立 ground truth 构建、q=4,5,6 扩展、严格误差控制下的接受/拒绝、20 字段记录清单与 runner 可执行计算清单；未把预计写成实测。
- **§7 形式化映射**：论文定理—Lean 声明—数学对象—未验证前提映射表，审计六个声明的实际覆盖，原创优先与公理政策；如实引用 runner 7 份 Lean 编译通过（公理干净），不谎报完整形式化。

## 通道变更（2026-12-05）
原 kx-api.top 中转站全池耗尽（GPT/Gemini/Claude 全 503）。用户指定新 Gemini 通道 `https://api.blanka.cc`，经 45 个变体盲测选最强数学模型中 `[抗截断][特价纯血]gemini-4-hydrogen`（自由推理）+ `[vertex]gemini-3.1-pro-preview`（结构化输出），思考模式 Max。Phase 1 盲审 5/5 正确、Phase 0 交叉复核 8/8 同意，三方（GPT/sympy/Gemini）一致。配置见 `gemini_env.config`。
