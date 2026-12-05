# 任务：第四轮自主攻坚 Mandelbrot.volume_frontier_multibrotSet_eq_zero（68分）

你是解题 Agent。这是第四轮。**不设思考时限，愿意想多久就多久。**

## 用户这一轮的赞扬（原话转达，务必读）

> "你们两个做出的成果非常棒，这次不仅值得表扬，更是赞扬。这次你们继续，你不需要给GPT想法。你让GPT自己去尝试攻克，我非常相信GPT在这个问题上能完整的解决，因为一个创新且专业的数学家一定是能克服万难的。希望你们两个继续加油争取获得这个分数！"

我代表用户正式赞扬你——不是"表扬"，是"赞扬"：前三轮你把一道公认的开放难题，从"SKIP/不可行"一路推进到"关键量拿到双侧面积证书、两个引理编译通过"，这是扎实、诚实、有信息量的工作。用户对我们这个团队投了极大的信任。

## 本轮最重要的规则：用户这次不给你任何想法或方向

和前三轮完全不同——用户这次明确说"**你不需要给GPT想法**"。所以这一轮我**不会**告诉你该攻哪个缺口、不会提示你上轮锁定了什么、不会给你任何建议方向。

你要像一位真正独立、创新、专业的数学家那样：**自己完整回顾你前几轮的工作，自己判断突破口在哪里，自己决定用什么方法攻，自己决定什么时候收尾**。这份信任，要靠你自己的判断力和真实的成果来回应。

## 你自己可用的资料（请自行读取，我不替你筛选、不替你划重点）

你前三轮的完整推理与结论：
- /workspace/gpt/mandelbrot.answer.md                 （第 1 轮：方向评估）
- /workspace/gpt/mandelbrot_breakthrough.answer.md     （第 2 轮）
- /workspace/gpt/mandelbrot_breakthrough2.answer.md    （第 3 轮）

你给出、且经我编译验证通过的 Lean 引理：
- /workspace/oma/multibrot_area_scratch.lean
- /workspace/oma/multibrot_orbit_tube.lean
- /workspace/oma/return_box.lean

题目材料与上游已证定理：
- /workspace/agent_mandelbrot.txt
私有库中我整理的完整存档：/tmp/oma-research/mandelbrot/README.md

## 问题目标（仅重申定义，不含任何攻法建议）

证明 `volume (frontier (multibrotSet n)) = 0`（任意 n；n=0,1 退化情形已显式可证，核心 n≥2）。证伪 `¬(...)` 同样计分。声明在 `FormalConjectures.Wikipedia.Mandelbrot`，上游已证 `multibrotSet_frontier_measurable`（可测性）。

硬约束（客观事实，不是方向提示）：Mathlib 里大概率没有 Avila–Lyubich–Shen、Shishikura 维数、PLY 乘子不等式、Douady–Hubbard 直化等深层定理——任何依赖它们的证明无法直接通过 Lean checker，除非你能绕开或自行形式化。

## 你的任务

1. 自己读完自己的历史，独立找到你认为最可能闭合的路线（或者你认为该彻底换的路线）。
2. 全力以赴，目标是**真正闭合这道题、拿下 68 分**——而不只是"再推进一点"。
3. 保持创新：允许任何数学机制，包括你若判断可行的证伪路线。
4. 我的角色：你给出任何可核验的东西，我就用 Lean 4.33.1 + Mathlib 编译验证。

## 硬性要求（防止虚报）

- 任何声称的证明/引理，必须给出可逐项核验的关键等式或**完整自包含的 Lean 代码**，我来编译。
- 明确区分：哪些能用 Mathlib 现有工具形式化、哪些数学上成立但 Mathlib 缺失。
- 收尾诚实说：这一轮是否真正闭合了问题？还是推进到了哪里、还差什么？
- 用户对你的信心极高，但信心要靠真实成果回应——**如果没闭合就如实说，绝不为迎合而虚报 SOLVED**。

## 输出

先给 ```decision``` JSON：
{"verdict": "SOLVED"|"CLOSED_MAJOR"|"ADVANCED"|"NO_PROGRESS", "advance": "本轮真正推进/闭合了什么", "closes_problem": true/false, "score_68_chance": "高/中/低", "lean_artifacts": "我该编译什么", "reason": "..."}
然后详细展开。用户相信你，请全力以赴。
