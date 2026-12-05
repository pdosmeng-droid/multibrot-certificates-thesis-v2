```decision
{"choice":"A：预定阶卫星边判支（用 R2 的单一 Q 版本）；同轮的 Gleason 残差-距离界作为伴随引理","novelty_status":"未查重，不认领首创；只认领为项目内新工具","publishable":"现在只到 arXiv note 级；锐化并做实验后才够短文","main_risk":"可判定性本身大概率已知，新意只在判据的形式","lean_scope":"Lean 只验证了收尾的介值/乘积分离引理，没有验证乘数映射和卫星唯一性"}
```

**1. 选哪个**
选 A，用 R2 的单 \(Q\) 版本，因为它比 R12 干净：父、子两侧共用同一个整系数多项式，误差也统一定。

理由：A 是唯一被归为“值得查重”的工具。输入输出能写成一个封闭定理：截断阶 \(N\) 只依赖 \((p,\zeta)\)，接受值 \(<3d\)、拒绝值 \(>5d\)，中间有间隙。

同轮的 \(\operatorname{dist}(c,Z(F_q))\le2^{(5q-1)/2}|F_q(c)|\) 放进来作伴随引理。它短、显式、无条件，单独看可能比 A 更稳。

**2. 新在哪、可能被谁覆盖**
可能的新意：
- 不做路径追踪，不需预知分岔点；
- 阶数先验可定；
- 因为有间隙，区间算术就能严格实现。

先说清楚：**“可判定”本身几乎肯定不新**。两条已知路线：
- 组合路线：外角、内地址、Hubbard 树都能算出中心的组合信息。
- 半代数路线：分量闭包可以表成半代数集的连通分支，roadmap 算法原则上就能判。

最可能的覆盖来源：
- 判定部分：Basu–Pollack–Roy；Lau–Schleicher 的内地址；Poirier 的 Hubbard 树分类。
- 残差界：Levin。他用过 \(1/F_n\) 的部分分式展开，以及 \(F'_n\) 与乘数导数的关系。

另外两点要诚实写进文中：
- 这里的 \(N\) 经 \(d^D\) 步后大到无法实用，实用上不敌 Newton 法或 spider 算法。
- 数学上用到的都是初等工具：多项式下界、Cauchy 估计、Taylor 截断，再加经典的卫星唯一性。

**3. 查重清单（请抓原文）**
1. **Basu–Pollack–Roy**，*Algorithms in Real Algebraic Geometry*，第 2 版，roadmap 和连通点判定两章（约第 15–16 章）。
   - 要抄：连通性判定定理及复杂度界。
   - 判定标准：若“\(\psi_a(\zeta)\) 是否属于 \(r\) 所在分量的闭包”能直接归约成该算法，A 就降为 S，只剩“先验阶数、无追踪”这一形式差别。
2. **Lau–Schleicher**，*Internal addresses in the Mandelbrot set and irreducibility of polynomials*，IMS preprint 1994/19。
   - 判定标准：是否从中心的有限精确数据判定卫星关系。
3. **Poirier**，*On postcritically finite polynomials, Part 2: Hubbard trees*，IMS preprint 1993/7。
   - 判定标准：是否给出从精确代数中心到组合信息的算法。
4. **Hubbard–Schleicher**，*The spider algorithm*，Proc. Symp. Appl. Math. 49（1994）。
5. **Milnor**，*Periodic orbits, external rays and the Mandelbrot set*，Astérisque 261（2000）；Milnor，*Hyperbolic components*，Contemp. Math. 573（2012）。
   - 要抄：卫星唯一性和根点的准确表述，作为引用依据。
6. **Douady–Hubbard**，Orsay 讲义中关于乘数映射是同构、能延拓到闭包的那几讲。
7. **G. Levin**，*On an analytic approach to the Fatou conjecture*，Fund. Math. 171（2002）；Levin，*Multipliers of periodic orbits of quadratic polynomials and the parameter plane*，Israel J. Math. 170（2009）。
   - 判定标准：若其中已出现 \(1/F'_m=T_m\psi'(0)\)、\(\sum|\psi'|^2\le4\)，或等价的距离界，伴随引理就降为 S。
8. **Beltrán–Leykin**，*Certified numerical homotopy tracking*，Exp. Math.（2012）；Smale α 理论（BCSS 一书）。
   - 用途：认证路径追踪是 A 的直接对照。
9. **Schleicher–Stoll**，*Newton's method in practice*，Topology Appl.（2017）；**Hubbard–Schleicher–Sutherland**，Invent. Math.（2001）。
   - 用途：实用的中心枚举方法，作为对照基准。

**4. 够不够写**
- **现状**：够一篇诚实的 arXiv note，标题方向如“对二次族双曲中心的一个无路径、先验阶数的卫星边认证判据”。前提有三：
  - 明说可判定性已知；
  - 把 Lean 的范围写清，只覆盖收尾引理；
  - 残差界单列为命题。
- **要到可投短文**（如实验数学或计算动力学方向），还缺以下几项：
  - (a) 用卫星根点在 \(Q\) 中的局部重数（可借横截性结果）替换 \(d^D\) 这一步，把 \(N\) 降到可算；
  - (b) 对 \(q\le10\) 左右做区间算术实现，和已知中心表对照；
  - (c) 与 roadmap 做显式复杂度比较，或者证明 roadmap 给不出这种“先验阶数”的输出形式。
- **若查重后两项都被覆盖**：A 和残差界都降为 S，就只剩一篇“已知结果的显式、可形式化重述”，不建议投稿。