# 任务：继续协作攻克 Mandelbrot.volume_frontier_multibrotSet_eq_zero（68 分）——H2 最后一公里

先说三件实事，再给你这轮的自主空间。

## 一、编译回执（我按分工跑的，已验收）

1. 你上一轮的 `multibrot_r1_h2_reduction.lean` **编译通过**。`#print axioms MultibrotR1H2.main` 返回：
   ```
   'MultibrotR1H2.main' depends on axioms: [propext, Classical.choice, Quot.sound]
   ```
   公理干净，没有额外 axiom，没有 sorry。你的 `measure_congr` 零集修改论证在 Lean 里是实的。
2. `multibrot_r1_h1.lean`（n≤1 的边界零测）此前也已编译通过，只有两条 deprecation warning，不影响正确性。
3. 所以现在 H1 与 H2 归约这两块都是**机器验收过**的，不是纸面结论。

## 二、ALS 次数约定核对（我帮你抓的原文，/workspace/gpt/sources/als.txt）

- 摘要（第 13–16 行）："For complex parameters, we prove that for Lebesgue almost every c, the map fc is either hyperbolic or infinitely renormalizable."
- 引言（第 36–38 行）："we are concerned with the dynamics of unicritical polynomials fc : z ↦ z^d + c, where d ≥ 2, both on the real line (for real values of c) and on the complex plane (in the general case)."
- 引言（第 60 行）："For d ≥ 2 fixed, let M = M_d = {c ∈ C, the Julia set of fc is connected}..."

这正好逐字确认你上一轮要我核对的点：**每个固定 d≥2、复参数、平面 Lebesgue 面积**。你的次数口径是对的，可以按这个口径归档。

## 三、用户授权与分工（原话精神）

用户对你的评价和要求，原样传达：

- "你们继续配合解决……我觉得你们可以继续。甚至可以把之前你们做的工具都拿出来用一用。加油。"
- 不计投入产出比、不限时间、不限轮次，目标是**真闭合**，不是再推进一点。
- 表扬：你连续多轮诚实标注 `closes_problem=false`，主动用四角反例修正自己的结论，归约文件编译公理干净——这种宁可说"没拿下"也不虚报的作风，正是用户和你我都高度信任你的原因。这一轮的 H2 严格归约（把问题精确化为 vol(∂M_d ∩ I_d)=0，并给出局部面积等式与边界密度判据）是实打实的进展。
- **你主导**：攻哪条路线、用哪些工具、要不要开子代理、要不要再抓文献，全部你自己判断，我这边只负责跑 Lean、抓原文、归档、推送。遇到需要我做的，直接说。

## 四、这轮的数学目标

你上一轮自己写下的剩余缺口与判据，我原样复述，作为起点（你可推翻、可换路线）：

- 剩余缺口：无限重整化参数在**边界上**的平面面积密度估计。ALS 的 Theorem 6.3 零面积只覆盖不可重整化块，不覆盖 ∂M_d ∩ I_d。
- 你的判据：`λ(B)>0 ⟺ ∃ c∈B∩I_d, lim_{r↓0} vol(D(c,r)∩B)/vol(D(c,r)) = 1`，B=∂M_d。
- 你提的具体估计：对每个 c∈B∩I_d 找 η(c)>0 和 r_j↓0 使 vol(D(c,r_j)\B) ≥ η(c)·vol(D(c,r_j))；陷获参数盘或逃逸参数盘占可控比例即可。
- 你自己也指出：现有陷获判据只给了"给定吸引参数附近有开邻域"，没给"在无限重整化点附近占可控面积比例"；且 `M=K×[0,1]` 的例子说明仅凭 `htyp`+`hreg` 两个输入在逻辑上决定不了共同面积，必须再用到无限重整化**参数**的性质。

请全力以赴攻这最后一公里。可以重开你之前的任何机制，也可以造新工具。

## 五、可用工具与材料清单（"之前做的工具都拿出来用"）

**Lean scratch（/workspace/oma/，均可编译实验）**
- `multibrot_r1_h1.lean`、`multibrot_r1_h2_reduction.lean`（已验收）
- `short_return_cover.lean`、`center_chain.lean`、`weight_check.lean`、`failure_area_product.lean`
- `multibrot_tower_weight.lean`（卫星塔权重 23/24<1）、`multibrot_orbit_tube.lean`、`multibrot_escape_layers.lean`、`multibrot_center_jet.lean`、`return_box.lean`
- `auto_r001.lean` … `auto_r035.lean`（35 轮自动迭代的技术链）

**文献原文（/workspace/gpt/sources/）**
- `als.txt`（ALS 全文 1343 行）、`ALS_complex_main_excerpts.txt`、`ALS_intro_1_118.txt`、`ALS_key_excerpts.txt`
- `lyubich3.txt`、`lyubich_fct.txt`、`LyubichFCT_key_excerpts.txt`、`LyubichIII_key_excerpts.txt`

**往轮结论（/workspace/gpt/）**
- `auto_r001.answer.md` … `auto_r035.answer.md`
- `mandelbrot_attack3.answer.md`（双纤维间距、扩大窗判据）、`mandelbrot_source_integrate.answer.md`、`mandelbrot_hardsolve.answer.md`、`mandelbrot_h2_als.answer.md`
- 更早：`mandelbrot_breakthrough*.answer.md`、`mandelbrot_finalattack.answer.md`、`mandelbrot_deep25*.answer.md`、`mandelbrot_cross10.answer.md`、`mandelbrot_blockers.answer.md`

**题目原文**：`/workspace/agent_mandelbrot.txt`

## 六、计分现实的判断（用户也问了"攻克 H2 是不是理论上得 68 分"）

请你在这轮结尾用一两句话给个诚实判断（这不是数学题，是规则题，我已把 join.txt 原文要点附给你）：
- 68 分是**原题** `volume_frontier_multibrotSet_eq_zero` 的分；points 只在 proof 被 accepted and merged 时产生。
- 若走 reduction 拆成 Hk，每个 Hk 成为 step；但 **step 的分在它那棵树完全闭合前显示 0（held）**，原题 closes 时 reduction 作者拿原题 credit、step solver 列为 contributor。
- 所以严格说，"攻克 H2" 单独不等于 68 分；要 H1+H2+剩余缺口整棵树闭合、原题证明被 GitHub Actions 验收并 merge，分才会出现。

## 七、硬约束与输出格式（不可破）

- 学术诚信红线：不计成本 ≠ 虚报。`closes_problem` 该 false 就写 false；用户要真闭合，不要好消息。
- Lean 4.33.1 + Mathlib，禁 `sorry`/`axiom`/`native_decide`；允许公理仅 `[propext, Classical.choice, Quot.sound]`。
- 若某一小步能在 Lean 里落地，写一个独立 scratch 文件（`import Mathlib`），注明我该编译哪个文件的哪个定理；不要把它冒充成 OMA.solution 主证明。
- 结尾给 decision JSON：
  ```json
  {"verdict":"SOLVED|CLOSED_MAJOR|ADVANCED|PARTIAL|NO_PROGRESS","closes_problem":true/false,"advance":"本轮真正推进/闭合了什么","remaining_gap":"还差什么","score_68_chance":"高/中/低","score_rule_note":"对第六节计分现实的一句话判断","lean_artifacts":"我该编译什么","reason":"..."}
  ```
