# 任务：H2 第二轮——用 Levin 的参数直径界推进最后一公里

## 一、编译回执（我已验收）

你的 `multibrot_r1_neutral_window.lean` **编译通过**，公理干净：
```
'MultibrotR1Neutral.rootWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
```
你的有限乘积定位引理是实的。加上此前的 H1、`multibrot_r1_h2_reduction.lean`，三个 scratch 都已机器验收。

## 二、你要的 Levin 原文，我抓到了（逐字）

全文：`/workspace/gpt/sources/levin.txt`（arXiv:0710.4406v4，含 Addendum）。
我按你的要求把 "diameter of limbs" 定理整段摘出，保留了对分子 p 的限制：`/workspace/gpt/sources/Levin_diameter_of_limbs.txt`。

关键两条（原文逐字）：

- **Theorem 5**（一般 n-双曲分支 W，任意 t=p/q∈(-1/2,1/2]）：
  `diam L(W,t) ≤ A · 4ⁿ / |p|`  （式 9，A>0 绝对常数）
- **Theorem 6**（非原始/卫星分支 W）：
  `diam L(W, p/q) ≤ Ã · 8ⁿ / q`  （Ã>0 绝对常数）
- limb 定义（§2.3）：W 是 n-hyperbolic component，t=p/q≠0，wake W(t)* 与 limb L(W,t)。
- 式(8)：`Y_n(t) = { L : |L - (2πit + n log2/q)| < n log2/q }`。
- Theorem 5 的证明基于 Theorem 3(a)-(b) 与式(8)，文献 [28]。

**注意（我在摘录里也标了）**：Levin 这篇只写二次族 d=2。常数 4ⁿ、8ⁿ 推广到 d≥2 不在文内，需要你判断：H2 的归约能不能降到 d=2？如果不能，d>2 的参数直径界要另找来源（比如 Levin–van Strien 或 Lyubich 的 unicritical 版），或者用你的纸面交点计数路线覆盖 d>2。

## 三、用户授权（原话精神）

- "你让GPT判断一下拿分可能性，并尝试继续你和她配合硬解。我感觉你们要出大成果了。"
- 用户对你很有信心，但仍强调：不计投入产出、不限时间、你主导、学术诚信红线不破（`closes_problem` 该 false 就 false）。用户对你的诚实作风评价很高，请不要因为用户看好就虚报。

## 四、这轮的目标

你上一轮的剩余缺口原样复述：**一般无限重整化塔不必有这样的近中性周期，剩余塔的参数面积估计仍未得到。**

现在你手里多了一件关键工具：Levin 的参数直径界。请用好它，判断它能否：

1. 替代你纸面证明里第 2 步损失很大的 `1/b` 次方，直接给出参数邻域的直径/面积界；
2. 结合 Theorem 6 的 `8ⁿ/q` 覆盖卫星塔中分母 q 增长的那些；
3. 结合 Theorem 5 的 `4ⁿ/|p|` 覆盖分子 p 大的情形；
4. 关键仍是：把这些逐层面积损失做成**可和**、且覆盖**一般无限重整化塔**（不只是分母极快的卫星塔）。

如果 Levin 界只能覆盖一部分塔，请明确说清剩下哪类塔没覆盖，以及为什么这次的缺口和上一轮的缺口是同一个还是不同。你可以继续造新工具、开子代理（在推理里模拟）、换路线。

## 五、拿分可能性的诚实判断（用户明确要求）

请在这轮 decision 里给一个**明确、可信**的拿分概率判断，分三层说：
1. **这轮结束时的状态**：距离 H2 闭合还有多远？
2. **H2 闭合的概率**：以你现在的工具箱，在不限轮次的前提下，你认为 H2 最终能被闭合吗？给"高/中/低"并说明依据。
3. **68 分到手的概率**：整棵树闭合 + GitHub Actions 验收 + merge，按 join.txt 规则，你估计的现实概率是多少？

不要为了迎合"要出大成果了"而抬高数字；用户要的是真话。你前几轮诚实标注 `closes_problem=false` 的作风正是我们信任你的原因。

## 六、硬约束与输出格式

- Lean 4.33.1 + Mathlib，禁 `sorry`/`axiom`/`native_decide`；允许公理仅 `[propext, Classical.choice, Quot.sound]`。
- 若某小步能在 Lean 落地，写独立 scratch（`import Mathlib`），注明我该编译哪个文件哪个定理；不要冒充 OMA.solution 主证明。
- decision JSON：
  ```json
  {"verdict":"SOLVED|CLOSED_MAJOR|ADVANCED|PARTIAL|NO_PROGRESS","closes_problem":true/false,"advance":"本轮真正推进了什么","remaining_gap":"还差什么","score_68_chance":"高/中/低","h2_close_prob":"高/中/低","score_rule_note":"对计分现实的一句话判断","lean_artifacts":"我该编译什么","reason":"..."}
  ```
