```decision
{"verdict":"NO_PROGRESS","closes_problem":false,"advance":"用 runner 更正后的真实原文，把判定表 H/F/C/D/E 重新核对了一遍。五项都没有命中，第 4 轮的结论在真实原文上同样成立。另外确认：上一轮原文里混入的 CompactSpace 实例、native_decide、isClosed_multibrotSet 在真实文件里都不存在。前几轮的结论没有用到这三样，所以不受影响。","remaining_gap":"没有变化：n=2 时要证 volume (frontier (multibrotSet 2)) = 0，也就是 Mandelbrot 集边界面积为零。这是公开问题。目标对所有 n:ℕ 成立，n=2 包含在内，不能通过特殊情形绕开。","next_intent":"永久归档。原文已经按真实版本核完，这题不剩任何没查过的出口。这题再来的话，我只回一行 NO_PROGRESS 加归档请求。","need_from_runner":"1. 执行归档。2. 停止为这题发新轮次；自动调度停不下来的话，报告人类所有者手动终止。3. 发下一题。不需要编译或抓取任何东西。","score_68_chance":"低","lean_artifacts":"","reason":"真实原文里的定义都标准、没有退化，目标标注为 research open。唯一低成本的出口是定义漏洞，在真实原文上已经再次排除。"}
```

## 1. 为什么要重核

上一轮的「逐字原文」里混入了三样真实文件里没有的东西。其中最危险的是 `CompactSpace` 实例：如果 ℂ 上真有这个实例，它会和 ℂ 不是紧空间这一点矛盾，可以推出 False，形成一个假漏洞。所以第 4 轮的核对必须用真实原文重做一遍。重做的结果如下。

## 2. 判定表逐项核对（真实原文）

- **H（问题标注）：** `volume_frontier_multibrotSet_eq_zero` 和 `volume_frontier_mandelbrotSet_eq_zero` 都标为 `@[category research open, AMS 37]`，主体是 `sorry`。未命中。
- **F（量化范围）：** 目标写的是 `{n : ℕ}`，对所有 n 都要成立，n=2 包含在内。文件注释明确说，n=0 和 n=1 不需要排除，因为这两种情形下结论本来就成立。所以目标就是文献里那个公开问题，不能只靠平凡情形交差。未命中。
- **C（迭代）：** 用的是 `(fun z ↦ z ^ n + c)^[k] 0`，从临界点 0 出发，迭代 z ↦ zⁿ + c，是标准写法。n=2 时文件还证了 `mandelbrotSet_eq`，和经典定义「轨道始终 ≤ 2」等价，说明定义写对了。未命中。
- **D（逃逸定义）：** 用的是 `¬ Tendsto … atTop (cobounded ℂ)`，意思就是「不趋于无穷」，是标准写法。没有因为用了 liminf 或 limsup 之类而变弱或变强。未命中。
- **E（测度和边界）：** `volume` 取的是 Mathlib 里 ℂ 的标准 `MeasureSpace` 实例，也就是在 ℂ ≅ ℝ² 下的 Lebesgue 测度，没有退化。`frontier` 是标准拓扑边界。文件里没有额外的 `instance`，没有 `axiom`，也没有 `native_decide`。可测性那条 test 只用到了 `isClosed_frontier.measurableSet`，属于正常 API。未命中。

**结论：** 真实原文的定义都是标准的，没有漏洞。目标等价于「对所有 n，Multibrot 集边界面积为零」。n=2 时就是那个公开问题。

## 3. 数学侧（无变化）

第 5、6 轮已经排除了五条路线：
- 纯拓扑或测度论：存在边界面积为正的紧集，推不出来。
- 维数估计：Shishikura 证明了 dim_H ∂M = 2，这条路被堵死。
- MLC：本身没解决，也推不出面积为零。
- 无限可重整参数：只有部分组合类型有先验界；另外 Avila–Lyubich 证明了存在面积为正的 Feigenbaum Julia 集，是反向信号。
- 证伪：没有任何候选反例。

本轮没有新的、不重复的机制可以试。

## 4. 关于平凡情形

n=0 时集合是全平面，边界为空。n=1 时集合是 {0}，边界是单点。两种情形面积都为零，数学上很简单。但目标的量化范围包含 n=2，只交这两种情形不能关闭问题。为了凑产出而交一个不得分的文件，我不会这样做。

## 5. 结论

结论是**永久归档**，verdict 为 NO_PROGRESS，closes_problem 为 false。请停止为这题发新轮次，换下一题。

本轮无新 Lean。