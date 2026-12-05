```new_readme
# oma-research-artifacts

本仓库（`pdosmeng-droid/oma-research-artifacts`）归档了复动力系统与 Mandelbrot 集研究相关的**两条并行工作线**的全部数学推导、审稿修订、文献对照、计算验证与 Lean 4 形式化产物。本文件是全仓库唯一权威入口。

---

## 一、两条工作线总览（最终状态）

| 工作线 | 所在目录 | 目标 | 最终状态 | 关键产出 |
|---|---|---|---|---|
| **工作线 A：68 分开放题攻坚** | 仓库根目录 | `Mandelbrot.volume_frontier_multibrotSet_eq_zero`（$n \ge 2$ 时 Multibrot 集边界零面积） | **已归档，未提交，不继续投入** | 方向评估 + 6 轮攻坚 + 复盘；6 个局部引理经 Lean 4.33.1 + Mathlib 编译通过（`RC=0`，公理干净）；核心开放缺口未闭合 |
| **工作线 B：Major Revision 执行** | `phase0_revision/`、`phase1_revision/` | 执行审稿修订计划 `Mandelbrot_Research_Revision_Plan.md` 的 Phase 0 与 Phase 1 | **Phase 0 & Phase 1 全部完成 ✅** | Phase 0：定理 A/B 审计、问题 A/B/C 勘误、文献对照、7 份 Lean 编译与公理审计；Phase 1：§3.1–§7 共 8 块数学/方案/映射产出，经 GPT + sympy + Gemini 三方验证，终审 `must_fix` 全部修正落盘 |

---

## 二、协作分工、署名规范与基础设施变更

### 1. 角色分工（严格固定）
- **GPT**：主导数学推导、定理证明、审稿问题回应与 Phase 1 核心研究推进（主要模型：`gpt-6.2-astra`）。
- **Gemini**：负责独立数学复核、盲审、文献查新与对照、漏洞/勘误修正（主要模型：`gemini-4-hydrogen`、`gemini-3.1-pro-preview`、`gemini-4-neon` 等；早期故障排查日志中曾出现中转站别名，均属 Gemini 复核通道）。
- **runner**：纯执行者，仅负责运行 Lean 编译、sympy 脚本计算、抓取原始文献 PDF/HTML 与 git 归档上传，**不做任何数学判断，不修改数学结论**。

### 2. 文献专名与 AI 署名区分
- 仓库中可能出现的 `ClaudesCycles`、`claudeAlpogeHowell31` 等标识为**数学文献专名，按原样保留，并非 AI 署名或角色标注**。

### 3. API 通道变更与抗截断方案（2026-12-05）
- **通道故障与切换**：原中转站 `kx-api.top` 账户池耗尽（截至 2026-12-05 14:05，`models` 接口返回 200 但所有推理请求全 503）。现已切换至新通道 `https://api.blanka.cc`（配置见 `phase1_revision/gemini_env.config`）。
- **Gemini 选型**：在新通道经 45 个变体真实盲测，选用 `[抗截断][特价纯血]gemini-4-hydrogen`（自由推理，Max 思考）、`[vertex]gemini-3.1-pro-preview`（结构化输出，Max 思考）及 `gemini-4-neon`（`xhigh` + 不限 tokens，用于 Phase 1 §4–§7 终审）。
- **GPT 抗截断方案**：新通道对单请求长思考存在约 126 秒静默硬截断（`ttfb≈126s, completion_tokens=0`），且新 base 不支持 `max` 思考档。为此在 §4–§7 改为**按 JSON 字段拆分为独立请求**，保持最高可用思考档 `xhigh` + `max_tokens=None` + 流式消费 `reasoning_content`（900s 读超时）+ 自动重试，全部字段完整产出并合并（日志见 `phase1_revision/gpt_p1_split_run.log`）。

---

## 三、仓库目录结构

```text
.
├── README.md                              # 本文件（全仓库唯一权威入口）
├── gpt_direction_assessment.md            # [工作线 A] 初始方向可行性评估（SKIP）
├── gpt_breakthrough_result.md             # [工作线 A] 第 2 轮攻坚
├── gpt_breakthrough2_result.md            # [工作线 A] 第 3 轮攻坚
├── gpt_breakthrough3_result.md            # [工作线 A] 第 4 轮攻坚
├── gpt_finalattack_result.md              # [工作线 A] 第 5 轮总攻
├── gpt_five_round_review.md               # [工作线 A] 五轮诚实复盘（SKIP）
├── gpt_iterate_partial.md                 # [工作线 A] 第 6 轮自主迭代（首轮截断部分）
├── gpt_iterate_result.md                  # [工作线 A] 第 6 轮自主迭代（完整版）
├── *.lean                                 # [工作线 A] 6 个已编译通过的局部 Lean 引理
├── gemini_paper_final_answer.md           # [工作线 A→B 衔接] 独立论文潜力评估与优先权降级建议
├── paper_novelty_check_excerpts.md        # [工作线 A→B 衔接] 前期文献查重摘录
├── phase0_revision/                       # [工作线 B] Phase 0 审稿审计、勘误、文献对照与 Lean 公理审计
└── phase1_revision/                       # [工作线 B] Phase 1 核心研究推进（§3.1–§7）与三方验证
```

---

## 四、工作线 A：68 分题攻坚档案（已归档）

### 1. 问题与最终结论
- **目标**：证明 `volume (frontier (multibrotSet n)) = 0`。$n=2$ 即包含复动力系统著名开放猜想“Mandelbrot 集边界二维勒贝格测度为零”。
- **最终判定**：**归档，未提交，不继续投入**。现有全部产出属于“局部条件成立的引理与技术性重组”，不是原题证明。按现有工具、库与流程，在数月内拿到整题 68 分的主观概率评估**远低于 1%**。

### 2. 方向评估与六轮攻坚记录

| 阶段 | 源文件 | 核心数学进展与判定 |
|---|---|---|
| 方向评估 | `gpt_direction_assessment.md` | 判定 **SKIP（0 分）**。勒贝格密度定理给出反证框架但不提供面积损失；“处处有洞”不推零测（胖 Cantor 集 $\times$ 自身为反例）；无限乘积需 $\sum \delta_k = \infty$ 的整层定量面积损失；引入 Avila–Lyubich–Shen (ALS) 仅得 $\mu(E_n \setminus R_n)=0$，无限可重整化部分 $R_n$ 的正测度无法排除。 |
| 第 2 轮 | `gpt_breakthrough_result.md` | 由有限周期轨道数据认证参数圆盘半径 $s = 1/(4B^2)$（$h=-1$ 时 $s=1/36$）在 $M_2$ 内部；用 Tonelli + 乘子坐标得逐路径发散判据 $\sum (|P_h|\cdot |A_h v_p|^2)^{-1}=\infty$；配合 PLY 乘子不等式无条件排除极端卫星分母爆炸子类。 |
| 第 3 轮 | `gpt_breakthrough2_result.md` | 攻克关键权重，对认证二次样返回块用 Rouché 与最大模证得**双侧面积证书** $\pi/64 \le |P_h|\cdot |A_h v_p|^2 \le 25\pi$（上界保证每层贡献 $\ge 1/(25\pi)$）；构造出每层均过证书的无限嵌套原始路径。 |
| 第 4 轮 | `gpt_breakthrough3_result.md` | 有限逃逸层面积不等式：圆盘均值 + $5r$ 覆盖给出相对半径损失对 a.e. 参数属于 $\ell^q$（$q>2$），附带逃逸速度 $\log(1/r_N)=o(N^{1/2+\varepsilon})$；指出 $\sum \sqrt{|E_m|}<\infty$ 为未证充分条件，$\ell^q(q>2)$ 不能替代 $\ell^1$。 |
| 第 5 轮 | `gpt_finalattack_result.md` | 连接中心与逃逸尺度：对周期 $p \ge 2$ 中心 $h$，纸面证得 $1/4 \le \rho_{p^2}(h)\cdot |2A_h v_p| \le 10$；消去第 4 轮 $\varepsilon$ 得 a.e. $\log(1/r_N)=o(\sqrt{N})$；排除无穷多次落入 $B(h, e^{-a p^{2/3}})$ 的快速接近中心路径。 |
| 五轮复盘 | `gpt_five_round_review.md` | 判定 **SKIP**。诚实定性为“有价值的技术性重组，无依据宣称开创性突破”。核心缺口为 $\mu((E \cap R)\setminus G)=0$（典型未处理情形如 $-\log|c-h_p|=O(\log p)$），判断很可能需要研究级新结果；Lean 形式化 ALS/PLY/乘子坐标/Koebe 等属多个人年量级。 |
| 第 6 轮 | `gpt_iterate_partial.md`、`gpt_iterate_result.md` | 卫星塔面积衰减**条件定理**：相对周期 2/3/4 对应 1/3/6 槽位，权重和 $1/2+3/9+6/16=23/24<1$，在动力学覆盖假设下整层面积按 $(23/24)^n$ 衰减；同时构造四角窄缝反检验，表明仅靠多项式尺度“慢接近”本身推不出零测。核心缺口仍未无条件缩小。 |

### 3. 已编译验证的 6 个 Lean 局部引理（Lean 4.33.1 + Mathlib）
以下 6 份文件均经 runner 编译通过（`RC=0`，无 `sorry`/`axiom`/`admit`/`native_decide`），但均仅为**局部条件成立下的独立引理**，不是主定理证明：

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
| 独立数学正确性审计 | ✅ 完成 | `proof_audit.md`（原始记录 `p0_thm_audit.*`） | **定理 A：`MINOR_GAP`**（卫星分岔逆向量词转文献核实；端点变体补证“非零结式仍可能为常数”）；**定理 B：`PASS`**（首一性、单根、周期约化、伴随恒等式、面积求和与留数估计全部 `VERIFIED`）。 |
| 审稿问题 A/B/C 勘误 | ✅ 完成 | `errata.md`（原始记录 `p0_issues_ABC.*`） | 审稿意见全部成立，均已给出可直接替换的英文修订文本；问题 C 证得 $\mu \ge p \cdot \operatorname{ord}_{c_0}(\lambda_p^k - 1) \ge p$，**正式撤回“$\mu$ 仅依赖 $k$”的原猜想**。 |
| 原创性文献对照 | ✅ 完成（两版并存） | `literature_novelty_review.md`（Gemini 正式复核版）、`literature_novelty_review.GPT_fallback.md`（GPT 通道故障期兜底历史版） | 已从 impan.pl 重抓 Levin 2002 全文（20 页 PDF）、从 arXiv 重抓 Lau–Schleicher (math/9411238) 与 Levin 2007 (math/0702011) 存入 `sources/`。Gemini 复核在 Levin 2002 定位到 Corollary 1(b) 原文，判定理 B 为“定量加强”（把握中），其余多数诚实标“无法判定”；未取得全文的 Milnor、Douady–Hubbard、Basu–Pollack–Roy 按纪律不参与比对。 |
| Gemini 独立交叉复核与逆向唯一性 | ✅ 完成 | `gemini_crosscheck.answer.md`、`gemini_inverse_unique.answer.md`、`gemini_lit_ls/lev07/lev02.answer.md` | Phase 0 核心结论交叉复核 **8/8 同意**；完成逆向唯一性核实与 4 份文献对照。 |
| Lean 编译复现与公理审计 | ✅ 完成 | `lean_build.log`、`axiom_audit.txt` | **7 份 Lean 全部 `exit_code=0`**，全部声明公理干净（仅 `propext`、`Classical.choice`、`Quot.sound`），含补审计 `SatelliteFiberGate.oneFiber` 与 `m12_endpoint_cert`。边界：代码为前提化骨架，非定理 A/B 完整形式化。 |

*(注：Phase 0 表格中原列待生成的论文定理—Lean 声明映射表 `formalization_matrix.md`，已于 Phase 1 §7 完成并归档至 `phase1_revision/formalization_matrix.md`。)*

### 2. Phase 1：`phase1_revision/`（全部完成 ✅）

| 章节 / 任务 | 状态 | 核心产出文件 | 主要数学结果与验证摘要 |
|---|---|---|---|
| **§3.1** 未约化结式的周期重数障碍 | ✅ 完成 | `multiplicity_obstruction.md`、`compute_dynatomic.out` | 证得**精确重数定理**（强于 Phase 0 下界）：真实卫星 $q=pk$（$\operatorname{ord}(\zeta)=k \ge 2$）处，未约化 $Q$ 的零点重数恰为 **$p+q$**（利用 Leau–Fatou 花瓣定理 + 唯一临界点 + 横截性 $\lambda'_e(b) \ne 0$）；因子结构 $M_q(c,T)=\prod_{d \mid q} U_{d,q/d}(c,T)^d$；约化方程 $R = U_{p,k}\Delta_q$ 在真实卫星处端点重数恰为 2。**sympy 机器验证命中**：$Q_4$ 含因子 $(4c+5)^6$，对应 $p=2,k=2$ 预测 $p+q=6$ ✓。 |
| **§3.2** 局部根分离与误差控制 | ✅ 完成 | `root_separation.md`、`compute_task2_check.log` | 给出严格无路径阈值 $T_0(d) = A(\Delta/2)^{D-M} d^M$，较原 $A d^D$ 提升 $(\Delta/2d)^{D-M}$ 倍且无需端点坐标（sympy 校验 $T_0=2^{-14}$ vs $d^5=2^{-20}$，64x 改进命中）；用最大模原理构造非循环论证；同端点 $<2d$、异端点 $>6d$，误差预算闭合。 |
| **§3.3** 乘子映射的定量横截性 | ✅ 完成 | `transversality.md` | 父乘子导数下界、抛物分岔分析、端点连续性与无路径区分条件。 |
| **§3.4** 复杂度分析 | ✅ 完成 | `complexity_analysis.md` | 给出无路径代数认证流程的复杂度分解与条件性界。 |
| **§4** 残量-距离界改进 | ✅ 完成 | `residue_distance_improvement.md` | 证得严格无路径界 $\operatorname{dist}(c, Z(F_q)) \le 4^{q+1}|F_q(c)|$（指数斜率由 $5/2$ 降至 $2$，$q \ge 6$ 严格优于原常数）；逐点定位 $C_q^* \le S_q \le C_q$ 的两处放大并在 $q \ge 3$ 证明严格不等式；加权面积估计 $\beta_q \le \sqrt{3/(q-1)}$；精确值 $C_1^*=1, C_2^*=2$，$q=3$ 给出夹界 $1.42 < C_3^* < 1.43$（**见下方未运行声明**）。多项式/周期无关界仍未判定。 |
| **§5** 统一定理 | ✅ 完成 | `unified_certificate.md` | 建立 A/B 端到端三值认证（`ACCEPT` / `REJECT` / `INCONCLUSIVE`）的隔离—周期—身份—误差流程与停机条件；条件性唯一性要求见证盘半径 $R < \min\{d_2, \rho - e\}$；明确指出无路径版本无法区分分岔角的诚实障碍。 |
| **§6** 实验方案 | ✅ 完成 | `experiment_report.md` | 面向 $q=3$（兔形/共轭兔形/airplane）及 $q=4,5,6$ 的代数标签、独立 ground truth 构建、严格误差接受/拒绝判据、20 字段记录清单与 runner 可执行清单。**注：本文件为实验方案，非实测数据。** |
| **§7** 形式化映射 | ✅ 完成 | `formalization_matrix.md` | 完整的“论文定理—Lean 声明—数学对象—未验证前提”映射表，逐一审计 6 个声明的实际覆盖与公理政策；如实引用 7 份 Lean 编译通过记录，不谎报完整形式化。 |

### 3. 三方验证与终审闭环
- **机器计算证据（runner sympy）**：`compute_dynatomic.out`（$Q_2, Q_4$ 精确因式分解命中 $p+q=6$）、`compute_task2_check.log`（§3.2 阈值 64x 改进数值校验）。
- **Gemini 盲审与终审**（汇总见 `phase1_revision/gemini_review_summary.md`）：
  - Phase 0 交叉复核：**8/8 同意**（`phase1_revision/crosscheck_gemini.md` / `phase0_revision/gemini_crosscheck.answer.md`）；
  - Phase 1 前段定理盲审：**5/5 正确**（`phase1_revision/gemini_p1_review.answer.md`）；
  - Phase 1 §4–§7 独立终审（`gemini-4-neon` / `xhigh` + 不限 tokens）：task5（§4）、task6（§5）、task8（§7）初判 `MINOR_ISSUES`，task7（§6）判 `PASS`；**全部 `must_fix` 项均已由 Gemini 修正并落盘**，7/7 复核闭环完成。

---

## 六、关键诚实边界与未运行项声明

为确保零误导，阅读或引用本仓库任何结论时须严格遵守以下边界：

1. **已证 vs 开放（工作线 A）**：
   - 68 分题 `volume(frontier(multibrotSet n)) = 0` **未解决、未提交**；6 个编译通过的 `.lean` 文件仅为局部引理，不包含主定理；核心缺口 $\mu((E \cap R)\setminus G)=0$ 与 $n>2$ 推广均为开放问题。
2. **无路径判定的固有边界（工作线 B）**：
   - §3.1–§5 的构造**未跟踪分岔路径、未预先识别正确卫星**；当两个候选共享同一端点时，纯根分离阈值无法区分其动力学身份；无路径版本亦不区分分岔角（需额外动力学输入）。
3. **条件性结论与未判定问题（工作线 B）**：
   - §3.4 复杂度分析与 §5 唯一性结论含显式前提条件（如见证盘半径 $R < \min\{d_2, \rho - e\}$）；§4 尚未判定是否存在多项式或周期无关的残量-距离常数界。
4. **仅方案 / 未运行项（切勿将预计当作实测）**：
   - `phase1_revision/experiment_report.md`（§6）是**可执行实验方案，不含实测实验数据**；目前仅运行了 $q \le 4$ 的少量 sympy 校验，未跑完整 CAS 基准或端到端数值实验。
   - §4 中给出的 $q=3$ 数值夹界 $1.42 < C_3^* < 1.43$ **依赖文内所附 SageMath 脚本独立运行后方可定案**（脚本已内嵌落盘，runner 尚未运行）。
5. **Lean 形式化边界**：
   - 全部通过编译的 Lean 文件（工作线 A 的 6 份 + 工作线 B 的 7 份）均公理干净（无 `sorry`/`axiom`/`admit`/`native_decide`），但均将部分底层复动力系统定理或端点/截断条件作为前提假设；`formalization_matrix.md` 是覆盖审计映射，不构成定理 A/B 或 68 分题的端到端完整形式化。
6. **文献查重边界**：
   - 已核对全文的文献仅限于 `phase0_revision/sources/` 中实际抓取的 Levin 2002、Levin 2007 与 Lau–Schleicher (math/9411238)；Milnor、Douady–Hubbard、Basu–Pollack–Roy 未取得全文，相关优先权与对比保留开放声明。
```