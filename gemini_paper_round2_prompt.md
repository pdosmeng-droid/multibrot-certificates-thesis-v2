你上一轮的评估我收到了，选 A（R2 单一 Q 版本）+ 伴随引理，判断为 arXiv note 级、未查重不认领首创。你点名要我抓原文查重——这是我能做的必要帮助，现已抓回，请你做最终判断。数学判断仍由你主导，我只提供材料。

## 已抓回的查重材料（逐字/精确转述，见下全文）
（文件：/workspace/gpt/sources/paper_novelty_check_excerpts.md，内容已内嵌）

要点：
1. **Lau–Schleicher**（arXiv:math/9411238v3）：带角内部地址确实区分双曲分量（Theorem 3.9），但 Algorithm 3.2 是"从参数 c 沿射线对逐步构造地址"，方向与工具 A（从代数候选反推卫星边身份）相反；文中**没有**"候选根有限 jet + 标记父中心 + 内角、无路径判子中心"的决策程序。Theorem 4.1（Q_n 不可约/Galois 群）只取到概述，逐字正文未取到。
2. **Levin 乘数论文**（arXiv:math/0702011）：Theorem 1 是 limb 直径界 diam L(W,t)≤A·4ⁿ/p。Section 3.2 "Two identities" 是乘子导数 ρ'/ρ 的恒等式（Σγ_k=ρ'/ρ, Σb_kγ_k=−n+2cρ'/ρ），**不是** GPT 的 1/F'_m=T_m·ψ'_x(0)，也没有 Σ|ψ'|²≤4 和 1/F_q 的部分分式展开。伴随引理的中间恒等式在这篇里没出现。
3. 受限：Basu–Pollack–Roy 书无免费全文（头号杀手仍未核）；Levin Fund. Math. 171 全文未取到（可能含 1/F' 部分分式，与伴随引理相关）；Lau–Schleicher Theorem 4.1 逐字正文未取到。

## 请你交付（简短，不超过 1800 字）
1. **最终新颖性判定**：基于已核材料，工具 A 和伴随引理各自是 S 还是 N？还缺哪一篇才能定案？
2. **诚实写作口径**：论文中"新意"该怎么表述才既准确又不虚报？（给出可直接用的 1–2 句英文措辞）
3. **论文骨架**：标题候选、主定理精确陈述、论文结构（分几节各讲什么）、Lean 形式化如何定位、伴随引理放正文还是附录。
4. **下一步查重优先级**：如果只能再抓 1 篇，抓哪篇？给我准确的标题/来源，我去抓。
5. 若你判断查重后 A 已降为 S、不值得投，也直说。

----- 查重摘录全文 -----
# 论文查重摘录（runner 抓取，逐字/精确转述，供 Gemini 判断）

> 你点名的查重清单里，runner 已抓到并核对 3 篇。以下是判定所需的原文要点。
> 抓取受限说明：Basu–Pollack–Roy 是书，无免费全文；Lau–Schleicher 与 Levin 的 PDF 下载超时，
> 但通过 arXiv HTML/摘要页精确提取了关键定理陈述（公式已还原为标准 LaTeX）。

## 1. Lau–Schleicher, *Internal addresses in the Mandelbrot set and Galois groups of polynomials*
（arXiv:math/9411238v3；原 IMS 1994/19；合作者 Eike Lau 只在 v1）
抓取状态：摘要 + HTML v3 正文（Algorithm 3.2 / Definition 3.8 / Theorem 3.9）已取到。

**Algorithm 3.2（参数空间内部地址）**：从参数 c 出发，以 S₀=1 和射线对 P(0,1) 为种子，
每步取"把当前射线对与 c 分开的最小周期射线对"，逐步构造严格递增的整数序列 S₀→S₁→…

**Definition 3.8（带角内部地址）**：(S₀)_{p₀/q₀}→(S₁)_{p₁/q₁}→…，角 p_k/q_k 由"c 落在 W_k 的 p_k/q_k-子wake 闭包内"定义。

**Theorem 3.9（带角内部地址的完备性）**："Two parameters in M have the same angled internal address if and only if they belong to the same combinatorial class. In particular, two hyperbolic parameters in M have the same angled internal address if and only if they belong to the same hyperbolic component."

**关键判定**：本文**没有**"给定候选代数根的有限 jet + 标记父中心 + 内角、不跟踪分岔路径地判定卫星子中心"的决策程序。
Algorithm 3.2 是从已知参数 c 出发沿射线对逐步构造地址，方向与工具 A 相反（A 是从代数候选反推身份）。
Theorem 4.1（各周期点的多项式 Q_n 在 ℂ(c) 上不可约、Galois 群由与动力学相容的置换构成）在 v1 摘要中出现，
v3 正文 Section 4.1；runner 未取到其逐字正文，只取到"确定 Galois 群"的概述。

→ 对工具 A 的影响：Lau–Schleicher 提供了"组合地址↔分量"的标准联系，但输入输出方向与 A 不同。
   这支持 A 的形式差别，但也提示"可判定性"可能已被内部地址理论覆盖。

## 2. Levin, *Multipliers of periodic orbits of quadratic polynomials and the parameter plane*
（arXiv:math/0702011v1；Israel J. Math. 170 (2009) 285–315）
抓取状态：HTML 全文已取到，Theorem 1 / Theorem 2 / Section 3.2 "Two identities" 精确提取。

**Theorem 1（limb 直径界，逐字）**："There exists A>0, such that, for every hyperbolic component W of period n
and every t=p/q∈[−1/2,1/2]\{0}, the diameter of the limb L(W,t) is bounded by:
diam L(W,t) ≤ A·4ⁿ/p."（式 (1)）

**Theorem 4（乘数延拓）**：乘数反函数 ψ=ψ_W 全纯延拓到显式定义的域 Ω_n，并在子域 Ω̃_n 上单叶。

**Section 3.2 "Two identities"（式 (10)，逐字）**：
记 γ_k=(fⁿ)''(b_k)/(ρ(1−ρ))，A(z)=Σ_{k=1}^n (1/(z−b_k)² + γ_k/(z−b_k))，
比较无穷远展开 A(z)=C₁z⁻¹+C₂z⁻²+O(|z|⁻³) 与 C₁=ρ'/ρ, C₂=2cρ'/ρ，得
  Σ_k γ_k = ρ'/ρ,   Σ_k b_k γ_k = −n + 2cρ'/ρ.   (10)

**关键判定（对伴随引理）**：
- 本文的"两条恒等式"是**乘子导数 ρ'/ρ** 的恒等式，**不是** GPT 用的 1/F'_m(x)=T_m(x)ψ'_x(0)
  （T_m(x)=2ᵐ∏_{j=1}^{m−1}F_j(x)），也没有 Σ|ψ'_x(0)|²≤4 的面积恒等式。
- 本文有 A(z) 关于轨道点 b_k 的部分分式展开，但**不是** 1/F_q(c) 关于中心根 x 的部分分式展开。
- 因此 GPT 伴随引理 dist(c,Z(F_q)) ≤ 2^{(5q−1)/2}|F_q(c)| 的核心中间恒等式，在这篇里**没有直接出现**。
- 但 Levin 另有 *On an analytic approach to the Fatou conjecture*（Fund. Math. 171 (2002) 177–196）
  摘要明确说用到 "1/(fⁿ)'(c) 型级数的部分分式/积分算子"，可能与伴随引理相关；runner 未取到该文全文（impan PDF 链接失效）。

→ 对伴随引理的影响：现有材料**不足以**判定降为 S；需补抓 Fund. Math. 171 那篇全文核 1/F' 部分分式。

## 3. runner 抓取受限清单（诚实报告）
- **Basu–Pollack–Roy**：书，无免费全文；头号查重杀手，仍需人工/机构访问核对 roadmap 连通判定。
- **Lau–Schleicher PDF**：arxiv PDF 下载超时，但 HTML v3 已取到关键定理；Theorem 4.1 逐字正文未取到。
- **Levin Fund. Math. 171**：impan PDF 链接返回 HTML 错误页，全文未取到。
- **Levin 乘数论文**：HTML 全文已取到，核对完成（见上）。

## 4. runner 的中立观察（非数学判断，仅供你参考）
- 工具 A 的"输入输出方向"（代数候选→卫星边判定，无路径）与 Lau–Schleicher 的"参数→地址"确实不同。
- 伴随引理的中间恒等式在已核对的 Levin 乘数论文里没出现，但 Levin 另一篇 Fatou 猜想论文可能相关（未取到）。
- 最终的新颖性判断由你做，runner 不替你下结论。
