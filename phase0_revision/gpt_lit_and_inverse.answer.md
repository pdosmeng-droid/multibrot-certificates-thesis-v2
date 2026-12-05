```lit
[
  {
    "claim":"定理A",
    "prior":"Lau–Schleicher 用带角内地址区分双曲分支；Levin 摘录描述了用连续性逐步跟踪分岔内角。",
    "source":"Lau–Schleicher，math/9411238，概述中 ‘angled internal addresses ... distinguishes hyperbolic components’ 一句；Levin，math/0702011，‘successive bifurcations step by step, by continuity’ 一段。",
    "same":"都涉及如何辨认双曲分支及其分岔方向。",
    "new":"候选增量是：给定父分支、内角和候选子分支，不跟踪参数路径即可认证三者构成指定的直接卫星关系。一般可判定性按题设为已知，不计入增量。",
    "verdict":"无法判定",
    "basis":"带角内地址能区分分支，不等于已给出从定理A的输入核验该地址或父子关系的判据。Levin 采用连续性也不能反证此前没有无路径判据。摘录不足以认定重复或首创。",
    "confidence":"低"
  },
  {
    "claim":"伴随恒等式",
    "prior":"Levin 明示 ψ_W 是乘子映射 ρ_W 的逆。因此在中心 x=ψ_W(0) 有 ρ_W'(x)ψ_W'(0)=1。Levin（2002）的非零性结论则针对动力导数倒数的级数，不是参数导数 F_m'(x) 的倒数。",
    "source":"Levin，math/0702011，‘The map ρW ... has an inverse ... c = ψW(ρ)’ 一段及 §3.1 标题 ‘Derivative of multiplier and Ruelle operator’；Levin（2002），摘录开头 ‘converges absolutely, then its sum is non-zero’ 一段。",
    "same":"可直接匹配的是对乘子坐标取逆再求导；在 0 处使用的是 ρ_W 的逆，不是摘录另一处 log ρ_W 的逆。",
    "new":"待核对的因子是 ρ_W'(x)=T_m(x)F_m'(x)。摘录未明载这一分解。",
    "verdict":"无法判定",
    "basis":"可作条件核对：若 f_c(z)=z²+c、F_j(c)=f_c^j(0)，x 是精确周期 m 的中心，令 z(c) 为满足 z(x)=0 的周期点延拓。对 f_c^m(z(c))=z(c) 求导得 z'(x)=F_m'(x)；再对乘子乘积求导，得 ρ_W'(x)=2^m(∏_{j=1}^{m−1}F_j(x))F_m'(x)。若本文 T_m(x) 正是此前因子且 ψ_x=ψ_W，则目标式是直接推论。题面未给 T_m 的定义，也不能据 §3.1 的标题认定 Levin 已发表同式。",
    "confidence":"中"
  },
  {
    "claim":"定理B",
    "prior":"最接近的摘录是 Levin 对乘子逆映射延拓域的估计，以及在相应假设下对 |c| 的估计；两者均非零点距离估计。",
    "source":"Levin，math/0702011，‘extends as a holomorphic function to a disk of radius proportional to ...’ 段及 ‘Let us estimate |c|’ 段。",
    "same":"都给出定量控制，但所控制的量不同。",
    "new":"候选增量是用残差 |F_q(c)| 线性控制到 Z(F_q) 的距离，并给出显式因子 2^((5q-1)/2)。",
    "verdict":"无法判定",
    "basis":"摘录没有针对同一 F_q、同一零点集及同一参数范围的残差界可供比较，故不能判为‘定量加强’；未见此界也不足以判为‘全新’。",
    "confidence":"低"
  }
]
```

```inverse
{
  "is_standard":"不确定",
  "statement":"在复二次族 f_c(z)=z²+c 中，记 ψ_H 为双曲分支 H 的吸引环乘子坐标之逆，root(H)=lim_{r↑1}ψ_H(r)。设父分支 W 的精确周期为 p，ζ=exp(2πia/k)，0<a<k，gcd(a,k)=1，且 u=lim_{r↑1}ψ_W(rζ)。所需命题分两句：W 在内角 a/k 的正向分岔产生分支 V_*，其精确周期为 pk 且 root(V_*)=u；对任意双曲分支 V，若其精确周期为 pk 且 root(V)=u，则 V=V_*。",
  "source":"经典核查线索，不作为已核引用：Douady–Hubbard 关于二次族非零有理内角端点的卫星分岔描述，查正向分支的周期及根；Milnor《Periodic Orbits, External Rays and the Mandelbrot Set》关于卫星型抛物轨道肖像与双曲分支根的对应，查一个抛物参数是否至多作一个分支的根。两处均为出处待核。",
  "extra_assumptions":[
    "限定在二次族的参数平面，计数对象是双曲分支，不是带周期点标记的局部解析分支。p 是父吸引环的最小周期，ζ 是其一次 p 返回的乘子；k≥2，排除内角 0。",
    "用有理内射线的着陆值定义父端点和子根，并说明或引用相应着陆结论。父坐标取 ζ，子坐标取 1，二者对应同一个参数 u。",
    "精确周期 pk 指子分支内部吸引环的周期。在 u 处相关抛物环的精确周期是 p；其 pk 返回乘子为 ζ^k=1，不等于 u 处有精确周期 pk、乘子 1 的环。",
    "若指定子分支另由中心或组合标签给出，须独立核验它是该角正向产生的分支，或核验它满足精确周期 pk 且根为 u；仅周期相同不足以识别。"
  ],
  "verdict":"担忧成立需补文献",
  "confidence":"高",
  "basis":"数学上应定位为‘有理内角卫星分岔存在’与‘固定抛物参数的作根唯一性’的合论；只要补足后者的至多一个方向，就不需要另引名为‘逆向分岔’的定理。Levin 摘录的单叶性针对固定 W 的乘子逆映射，不量化其他分支 V；带角内地址能区分分支，也未说明同一根 u 强制同一地址。因此按摘录无法核实标准出处，可以确定的是现有引用不足。"
}
```