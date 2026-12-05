#!/usr/bin/env python3
"""组装给 Gemini 的「论文潜力评估」简报。
Gemini 走 API 读不到本地文件，所有材料必须内嵌。
所有数学内容一律从磁盘文件逐字读取，绝不手写，避免注入错误。"""
from pathlib import Path

G = Path("/workspace/gpt")
O = Path("/workspace/oma")

def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8", errors="ignore").strip() if p.exists() else "[文件缺失]"

def block(path, label):
    return f"----- {label}（逐字，源文件 {path}）-----\n{read(path)}\n----- 结束 -----\n"

parts = []
A = parts.append

A("""# 任务：把这些经 Lean 验证的工具之一 / 组合，评估并写成一篇论文

## 0. 背景（重要，先读）

过去两天两个 AI 解题通道（GPT 和 Gemini）攻坚一道 OMA/FormalConjectures 上的 68 分题：
`volume_frontier_multibrotSet_eq_zero`（Multibrot 集边界零面积）。这是数学界的公开未解问题
（上游文件把 `volume_frontier_mandelbrotSet_eq_zero` 标为 `@[category research open] ... sorry`）。
三方独立判断该题无法在合理时间内闭合，已决定归档换题。

**但攻坚过程中产出了一批可复用的数学工具，其中不少已用 Lean 4.33.1 + Mathlib 编译验证、公理干净
（只有 `propext / Classical.choice / Quot.sound`，无 `sorry/axiom/admit/native_decide`）。**
用户的新目标是：**不要继续冲那道未解题，而是把这些工具单独拎出来，看看能不能写成一篇论文——
哪怕只够写其中一个工具，也算实实在在的进步。**

## 1. 你的角色与红线

- **你（Gemini）主导判断**：哪个工具最有论文潜力、够不够新颖、需要补什么查重、论文该怎么写。
- 我（runner）只做辅助：编译 Lean、抓取你点名的论文原文、归档。我不给数学指导、不替你选型。
- **学术诚信红线（必须遵守）**：没做的文献查重就说没做，绝不虚报「首创」；
  区分「项目内新工具」「已编译验证的引理」「数学界首次发现」三件事；
  论文若写，创新点表述必须与已知文献对照后给出，不能靠独立推导就声称 priority。
- 你读不到本地文件，本简报已把所有材料内嵌。若需要某篇论文原文，点名给我，我去抓后逐字回传。

## 2. 请交付什么

1. **筛选**：从下列工具中挑出 1 个（最多 2–3 个）最有论文潜力的，说明理由。
2. **新颖性评估**：它相对已知文献新在哪；哪些部分可能已被覆盖；最危险的「查重杀手」是哪篇工作。
3. **查重清单**：列出必须核对的具体论文/定理（作者、题目、要抄的定理陈述、判定标准），
   点名让我去抓原文。
4. **论文骨架**：若够写，给出标题候选、主定理的精确陈述、所需的额外引理、论文结构、
   Lean 形式化在文中的定位（作为验证附录？还是核心结果？）、以及目标刊物/会议层级。
5. 若你判断**一个都不够**，就直说，并指出把哪个工具补到什么程度才够。

---

## 3. 工具清单（按 GPT 自己的原创性排序）

下面每件工具的 Lean 代码都已由 runner 实际编译通过（见第 5 节回执）。
"N 候选" = GPT 认为值得查重但**未确认首创**；"S" = GPT 认为属标准工具的应用/适配。

""")

A("### 工具 A（核心）：R2/R12 预定阶标记卫星边判支 —— GPT 唯一认领的「项目内新工具，N 候选」\n\n")
A("一句话：给定已标记父中心 a（周期 p）、指定内角对应的本原 k 次单位根 ζ、以及一个候选根 r，"
  "用**按周期预先选定的有限截断阶 N**，一次性判定 r 是否为指定卫星子中心。"
  "它不追踪分岔路径、不需要预知分岔点、不需要沿路选「最近根」，截断阶对同周期同角度的所有候选共用。\n\n")
A("GPT 在原话里说：「这一天产生了一个值得保留的项目内新工具，即 R2/R12 的预定阶标记判支；"
  "目前没有一项可以确认是文献首创。」并说若通用连通分量算法 + 局部 Bézout 接触阶界能给同输入同输出的判据，"
  "它就降为 S。\n\n")
A(block(G / "auto_r002.answer.md", "R2 完整结论（含主线判据、十个视角、Lean）"))
A("\n")
A(block(O / "auto_r002.lean", "R2 Lean：oneFiber 间隔判别"))
A("\n")
A(block(G / "auto_r012.answer.md", "R12 完整结论（含有限阶定标、面积筛、Lean）"))
A("\n")
A(block(O / "auto_r012.lean", "R12 Lean：m12_endpoint_cert 端点证书"))
A("\n")

A("### 工具 B：有界次数外分量上的双纤维间距 + 扩大窗覆盖定理（GPT 标 proved_new）\n\n")
A("GPT 的 `attack3` 声称已证：直径尺度导数估计、内窗面积比较、局部 Jensen 次数检验，"
  "以及按首次损失记账的扩大窗覆盖定理。核心不等式 (7)："
  "`β_m/(2+L_n/κ_{D_m})² · μ(G_n(K)) ≤ μ(X_n(K))`，其中 `L_n=C_m√(n+1)`。\n\n")
A(block(G / "mandelbrot_attack3.answer.md", "attack3 全文（双纤维间距与扩大窗判据）"))
A("\n")

A("### 工具 C–H：其余已编译 Lean 工具（全文）\n\n")
for fname, note in [
    ("multibrot_tower_weight.lean", "卫星塔权重：10 槽相对周期 2/3/4，Σ(1/q²)=23/24<1，推出 limsup 零测"),
    ("short_return_cover.lean", "短返回覆盖：q=2,3,4 的周期多项式的显式因式分解与根定位"),
    ("failure_area_product.lean", "失败面积乘积：递降集列的条件命中率推出失败乘积上界"),
    ("multibrot_r1_h2_limb_tube.lean", "分组 limsup：直径有界 + 管状邻域预算有限 ⇒ 分组 limsup 零测"),
    ("multibrot_r1_neutral_window.lean", "中性周期根窗：乘积等式 + 残余界 ⇒ 某根落在指定盘内"),
    ("multibrot_gemini_porosity.lean", "多孔性零测（Gemini 独立产出）：Besicovitch 密度定理 ⇒ 多孔集零测"),
]:
    A(f"**{fname}** — {note}\n\n")
    A(block(O / fname, fname))
    A("\n")

A("### 工具 I：H1/H2 归约（把原题拆成子命题的形式化归约，非独立新工具）\n\n")
A("H1：`n≤1` 时 `volume (frontier (M n))=0`。H2：`vol(∂M_d ∩ I_d)=0` 的严格归约。"
  "这两件本身是原题拆分，但归约手法可能可复用。\n\n")
A(block(O / "multibrot_r1_h1.lean", "multibrot_r1_h1.lean"))
A("\n")
A(block(O / "multibrot_r1_h2_reduction.lean", "multibrot_r1_h2_reduction.lean"))
A("\n")

A("""## 4. GPT 自己的原创性判断与查重风险（务必读，这是诚信基准）

GPT 把所有工具分成六组，逐组给了 S / N 归类（S=标准工具应用，N=值得查重但未确认首创）。
下表和它的查重建议是它主动给出的，你要在此基础上独立判断，不要盲信也不要忽略。
""")
A(block(G / "mandelbrot_inventory.answer.md", "GPT 盘点：Q1 六组产出 / Q2 真实困难 / Q3 原创性表 / Q4 建议"))
A("\n")
A("GPT 明确列出的五个「必须限时核对」的查重点（原文见上）：\n\n")
A("1. **Avila–Lyubich–Shen**, *Parapuzzle of the Multibrot set and typical dynamics of unimodal maps* —— 复参数零面积定理。\n")
A("2. **Lyubich**, *Dynamics of quadratic polynomials, III: Parapuzzle and SBR measures* —— 相位到参数的比较估计。\n")
A("3. **Schleicher**, 带角内部地址刻画双曲分量的定理 —— 区分「已给地址求分量」与「已给代数候选判子支」。\n")
A("4. **Basu–Pollack–Roy**, *Algorithms in Real Algebraic Geometry*, roadmap 算法 —— **这是 R2/R12 的头号查重杀手**："
  "若通用半代数连通分量算法 + 局部 Bézout 接触阶界直接给出同输入同输出判据，A 就降为 S。\n")
A("5. **Lévy 条件 Borel–Cantelli 引理** —— R17/R23 缩窗转移是否只是标准引理的适配。\n\n")

A("""## 5. Lean 编译验收回执（runner 客观事实，非数学判断）

- 编译环境：Lean 4.33.1 + Mathlib，`LEAN_PATH` 拼接 `.lake/build/lib/lean`。
- 上述所有 lean 文件均由 runner 实际编译通过；`#print axioms` 显示公理仅
  `[propext, Classical.choice, Quot.sound]`（少数文件有 `exact?` 的 warning，但第一分支成功，不影响正确性）。
- 禁项检查：无 `sorry` / `axiom` / `admit` / `native_decide`。
- 注意：R2/R12 的 Lean 只形式化了**有限证书判别核心**（间隔判别 / 端点证书），
  把「乘数映射双全纯」「卫星分岔唯一性」等动力学事实作为前提，**并未形式化整个判支算法的动力学正确性**。
  论文里如何定位这一点（形式化附录 vs 核心），由你判断。

## 6. 最后强调

用户说：「哪怕其中有一种也行。因为之前 GPT 说过有一个新工具是之前没有的。这个做出来也算是一种进步。」
所以**门槛是「一篇诚实、可发表、以某个真实工具为核心的小论文 / note」，不是「解决 68 分题」。**
请开始你的独立评估。需要任何论文原文，点名给我；我抓来逐字回传。
""")

out = G / "gemini_paper_brief.prompt.md"
out.write_text("\n".join(parts), encoding="utf-8")
print("written:", out, "chars:", len(out.read_text(encoding="utf-8")))
