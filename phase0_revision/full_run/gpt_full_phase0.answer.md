我先核对当前可见材料，再分别重建 A 的端点判别和 B 的常数推导。报告会区分三件事：能在这里独立证明的结论、runner 已验证的声明，以及必须回到原文或仓库才能核实的事项。两处可以用手算定下来：B 的指数来自轨道乘积、根数和面积和三个因子；A 的尾段收敛可由公共结式推出，不必假设整个分支边界连续延拓。还需要单独核实的是，共同端点为何能唯一识别指定卫星，这一步不是根分离的推论。未约化结式的重数问题也有了明确判定：父轨道的 \(p\) 个点各贡献同一个因子，不能把它们按一条轨道只算一次。Lean 方面，runner 的输出足以判定指定 L0 构建通过；其中没有 `truncPairError` 的单独公理输出，也没有把发布提交绑定到这次构建的信息。六份报告会把材料缺口落到具体核对项：文献需要能定位的定理或公式，Lean 需要声明类型和提交信息，§4.7 需要原文才能核对其变体。现有材料已足够给出三处勘误的替换文本，以及 A、B 在明确假设下的证明审计。```proof_audit
# proof_audit.md | 判定：B 的推导在经典乘子映射输入 H 下通过；A 的判别在 H 和卫星识别输入 I 下通过。尚不能签署原稿逐行无误。
六份报告通用标签：[核] 独立复核通过；[待] 本文证明（待复核）；[文] 已知文献结果；[形] 已形式化且编译通过；[阻] 失败阻塞。以下手算是精确推导，不是数值证据。[核] 标记条件命题时，不连带认证其外部前提。章节号据任务书，不冒充源码行号。
[阻] 外部依赖分两层。H：每个中心 x 所在的有限吸引周期双曲分支 H_x 包含于 Mandelbrot 集，其周期乘子是 H_x 到单位圆盘的双全纯映射，逆映射 ψ_x 满足 ψ_x(0)=x。I：对精确周期 p 的父中心 a、本原 k 次单位根 ζ、k≥2，父乘子内射线 ζ 的落点 b 是指定分岔点；在所有精确周期 pk 的分支中，以 b 为乘子 1 的根点者恰为指定子分支。I 包含存在性和反向唯一性，不能换成“两分支的闭包相交”。Fact 2.4、2.6、4.1、4.2 的原句与支撑这些断言的原始出处未在本轮逐条核实。下文将径向极限的存在从这笔引用债中剥离出来。
[核] 周期与单根（A、B 共用）。令 F_0=0，F_{n+1}=F_n²+c，则 n≥1 时 F_n 首一、次数 2^{n-1}，且 F_n'≡1 mod 2。在自由整数模 Z[c]/(F_n) 上，乘 F_n' 的矩阵模 2 为单位阵，故其行列式为奇数；复化后可逆，F_n 与 F_n' 无公共根。这补足了从模 2 到复单根的逻辑。F_q(x)=0 等价于 0 的最小正返回时间 m 整除 q；精确周期 q 可用 F_q(x)=0 且每个素数 ℓ|q 均有 F_{q/ℓ}(x)≠0 检验，因为 m<q 时可取 ℓ|(q/m)。浮点近零不算等式检验；a、r、ζ 均须固定代数嵌入。
[核] 中心 Jacobian、伴随恒等式、系数构造（Prop. 3.5、§4）。记 P_m(c,z)=f_c^m(z)，P_0=z。解 P_m−z=0、∂_zP_m=u。在精确周期 m 的 (x,0,0)，按变量 (c,z) 排列，Jacobian 为 [[F_m'(x),−1],[0,T_m(x)]]，其中 T_m=2^m∏_{j=1}^{m-1}F_j。理由是 ∂_zP_m=2^m∏_{j=0}^{m-1}P_j，其在 z=0 恒为零，对 z 再求导只留下去掉 P_0 的乘积。精确周期和单根性使两对角元非零，m=1 用空积。隐函数给出 c(u),z(u)；在 H 下 c(u)=ψ_x(u)，因该轨道在 |u|<1 的局部支上吸引。一次求导得 T_m z'=1、F_m'ψ_x'=z'，故 1/F_m'(x)=T_m(x)ψ_x'(0)。对第 n≥1 阶普通幂级数系数，未知的两个 n 阶系数只经同一 Jacobian 线性出现，其余项仅含低阶系数，故可在指定代数数域逐阶求解。若误把低周期根当精确周期根，T_m 可能为零。
[核] 公共方程（§4）。令 q=pk，A(s)=ψ_a(ζs)，B_r(s)=ψ_r(s^k)。在父周期点，q 次迭代的乘子为 (ζs)^k=s^k；在子周期点就是 s^k。因此两条曲线均满足 M_q(c,s^k)=0，其中 M_q=Res_z(P_q−z,∂_zP_q−t)∈Z[c,t]。设 Q=M_q(c,1)，n=2^q。在 c=0，P_q=z^n，固定点的乘子分别为 0 及 n（后者 n−1 次），故 Q(0)=−(n−1)^{n−1}≠0。在 c=1/4，固定点 1/2 的乘子为 1，故 Q(1/4)=0。由此 D=deg Q≥1；Q 不是“恰好列出指定卫星端点”的多项式。
[核] 有效常数与尾段（§4.6；给出充分构造，不宣称逐字同稿）。对 |c|>2，临界轨道从 |F_1|=|c| 起按至少 |c|−1>1 的因子增长；对 |c|≤2，任一点一旦 |z|>2 即由 |f_c(z)|≥|z|²−2 逃逸。故在 H 下 |ψ_x|≤2。若 M_q=Σm_ij c^i t^j，取 L=max(1,Σ j|m_ij|2^i)，控制 |c|≤2、|t|≤1 上的 |∂_t M_q|。对 rad(Q) 隔离全部不同复根，细化至得到根间距的严格正下界，取有理 0<d<1 使不同根距离 ≥8d；仅一个不同根时任选 0<d<1。再取有理 0<σ<1 使 qL(1−σ)<d^D。以上均不使用待判的端点身份。
[核] 对 w=A(s) 或 B_r(s)，σ≤s<1，有 |Q(w)|≤L(1−s^k)≤qL(1−s)<d^D。若 w 离每个根均 ≥d，按重数分解原 Q 且 |lc(Q)|≥1 会给出 |Q(w)|≥d^D，矛盾。于是每条连续尾段落在互不相交的开 d-根盘之并中；由连通性，各自只占一个盘。又 |Q(w)|→0，所有聚点均为该闭盘中唯一的根，故尾段收敛到该根。它不在分支内部，否则乘子连续性将给出模为 1 的内部乘子。父端点的周期不会悄然降阶：沿趋于端点的序列取 p 个有界周期点的共同收敛子列，极限的 p 次乘子为 ζ；两点若合并，则 P_p−z 在极限有重根，与其 z 导数 ζ−1≠0 矛盾。对子端点不能照搬这最后一步，因为乘子趋于 1。
[核] 截断与判别。两条复变量 s 曲线在单位盘全纯且模 ≤2，半径 R<1 的 Cauchy 界令 R↑1 得每个系数的模 ≤2。取 N 使 2σ^{N+1}/(1−σ)<d/2，则在 σ 的每条截断误差 <d/2；若截断的是 ψ_r 本身后代入 σ^k，尾界也不增大，但须注明截断对象。令 y 为两个精确截断值之差的模。同端点时真曲线值相距 <2d，故 y<3d；异端点时相距 >8d−2d=6d，故 y>5d。用 I 才得到“y<4d 当且仅当 r 是指定卫星”。结论对每个合法候选成立；没有先选正确候选再证明分离的循环。
[核/阻] §4.7 可验证的单端点版本：一个截断值离本端点 <3d/2，离任何其他 Q 根 >13d/2，故可唯一匹配隔离根，再比较端点身份。若隔离根也只用球表示，必须再计入该球误差。径向极限存在本身不许可把上面的几何尾界代入 σ=1。此版本通过；原稿 §4.7 的准确输入、常数与是否采用此版本，因段落未附而未签核。
[核] 未约化重数（§5.6）。在精确 p 轨道、λ_p(b)=ζ≠1 处，对 P_p−z 用隐函数得到 p 条互异解析周期点支 z_i(c)。在局部全纯系数环中，P_q−z 可除以 ∏(z−z_i(c))，余下因子仍首一且全纯。结式乘法性遂给出 Q(c)=(λ_p(c)^k−1)^p U(c)，U 全纯；分岔时别的点合并也不会产生抵消。因 Q 非零多项式，ord_b Q≥p·ord_b(λ_p−ζ)≥p，并不需要假设 λ_p'(b)≠0。固定 k 时父周期无界：对任意素数 p，F_p 的不同根除 0 外均为精确 p 中心，再用 H 和上述父尾段得到这样的端点（其卫星命名用 I）。故原始 Q 不存在仅依赖 k 的统一重数上界。
[核] 边界与反例检查。p=1 有 ψ_0(u)=u/2−u²/4；周期 2 有 ψ_{−1}(u)=u/4−1，两者在父角 1/2、子乘子 1 处同落 −3/4。由 P_2−z=(z²−z+c)(z²+z+c+1) 取判别式得 Q=(4c−1)(4c+3)^3：同时见到多余端点和重根，且重数不必等于 p。周期 3 主心形共轭角的父端点为 (−1±3i√3)/8，不可合并标签；F_3/c=c³+2c²+c+1 在 (−2,−1) 有实根，精确周期为 3，而实中心的子尾段由共轭对称性为实，不可能匹配这两个端点。这是对原始型候选的手算排除，不是执行了 q=3 的数值认证。k=1 不属上述卫星定理；q=1 仍属 B。
[核] B 的周期约化与部分分式。若 x 最小周期为 m|q，写 F_{(h+1)m}(c)=P_m(c,F_{hm}(c))；在 x 有 F_{hm}=0、∂_zP_m(x,0)=0，故 F_q'(x)=F_m'(x)。由单根性，1/F_q(c)=Σ_x[1/F_q'(x)]/(c−x)：乘回 F_q 后两侧在全部根取相同值，差的次数小于根数。对任意非根 c，以 δ=dist(c,Z(F_q))≤|c−x| 逐项估计，得 δ≤S_q|F_q(c)|，S_q=Σ_x|1/F_q'(x)|。在根上原不等式为 0≤0，无须除法。
[核] B 的面积与指数。不同中心的 H_x 不交，因为每个分支的乘子 0 由 H 只有一个原像。写 ψ_x(u)=Σ a_n u^n，对 R<1 用单射换元与圆周正交性得 area(ψ_x(D_R))=πΣ_{n≥1}n|a_n|²R^{2n}。令 R↑1 并对中心求和，所有分支在半径 2 盘内，故 Σ_x|ψ_x'(0)|²≤4。临界周期点满足 |F_j(x)|≤2，故 |T_m(x)|≤2^{2m−1}≤2^{2q−1}。由伴随恒等式与 Cauchy–Schwarz，S_q≤2^{2q−1}·√(2^{q−1})·2=2^{(5q−1)/2}。这证明 H ⇒ B，对测试参数 c∈C 没有有界性要求，也不用 I。q=1 最优常数为 1；q=2 的比值为 1/max(|c|,|c+1|)，在 −1/2 达到 2，同时最近根不唯一。
```

```errata
# errata.md | 三项均需修改；以下英文可直接用于英文稿。
[核] A，§3.5 Remark 3.10，方向写反。替换：“The estimate is an upper bound on the distance to the zero set, or equivalently the residual lower bound |F_q(c)| ≥ 2^{−(5q−1)/2} dist(c,Z(F_q)). It gives neither a lower bound on that distance in terms of the residual nor the reverse linear estimate. Without isolation, the nearby zero need not be a prescribed zero.”
[核] B，§6.1，区分点估计和整区间判决。替换：“Let y denote the exact distance between the two truncated values. For valid inputs, either y<3d or y>5d. If |ŷ−y|<d, accept for ŷ<4d and reject for ŷ>4d; equality is impossible under these hypotheses. Alternatively, given a certified interval J containing y, accept if sup J<4d, reject if inf J>4d, and otherwise refine J. A diameter less than d suffices for this whole-interval test.” 反例：d=1，y=2.9，J=[2.8,4.2] 半径仅 0.7 却跨越 4。直径条件保证区间落在 4d 一侧，不保证落在 3d 以下或 5d 以上。两截断值各自的计算误差须合计到 y 的误差。
[核] C，§5.6，应撤回原始结式的 k-only 猜想，而非仅标“尚待证明”。替换：“At a satellite parameter b with parent period p and multiplier ζ of order k≥2, the unreduced specialization M_q(c,1) has the local holomorphic factor (λ_p(c)^k−1)^p, one copy for each point of the parent cycle. Its order of vanishing at b is therefore at least p. Since p is unbounded for fixed k, no multiplicity bound depending only on k holds for this specialization. We make no multiplicity claim for an orbit-reduced equation.”
[核] §5.5 建议替换：“The endpoint test uses separation of the distinct zeros of M_q(c,1). The residual estimate concerns F_q and is not used for this separation.” 二者可共用中心单根性引理，不等于 A 调用 B。平方自由化可用于计算 d，不可把 D 直接换成平方自由次数继续使用同一残量估计：在重根附近 |rad(Q)|/|Q| 可无界。
[核/阻] §§4、6 的算法规格应明列 k≥2、精确周期筛选、嵌入与共轭角、仅一个端点根时的 d 约定，以及最终比较的总误差。输入尚未认证或精度不足不是数学拒绝。§7 所有“已验证”措辞按下列 Lean 报告限定。本轮提供替换文本，未修改或编译双语源码，不能标作已合并勘误。
```

```literature_novelty_review
# literature_novelty_review.md | 原创性结论：保留“不主张优先权”。
[核/阻] 获取状态与比对状态分列。项目已取得下列三份全文；本轮可见的是题给书目及获取说明，不含这三份正文、标注摘录或版本散列。因此下表给出可核验入口、数学对照对象和未决问题，不将入口冒充定理页码，也不宣称完成全文查重。
来源键：LS，任务书所列 Lau–Schleicher，Internal Addresses in the Mandelbrot Set and Irreducibility of Polynomials，https://arxiv.org/abs/math/9411238 ；L07，Levin，Multipliers of Periodic Orbits of Quadratic Polynomials and the Parameter Plane，https://arxiv.org/abs/math/0702011 （按预印本标识，不推断期刊刊年）；L02，Levin，On an Analytic Approach to the Fatou Conjecture，Fund. Math. 171(2)，https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/171/2/88318/on-an-analytic-approach-to-the-fatou-conjecture 。
| 本文结论 | 对应已有结果或待查对象 | 出处状态 | 相同点 | 本文需比较的具体增量 | 原创性判断 |
|---|---|---|---|---|---|
| A | [文] 带角内部地址区分带分岔标记的双曲分支；已有组合标记时可读出卫星关系 | LS；定位主题为 angled internal address、limb、bifurcation；版本内定理位置待核 | 回答的是同一父子身份问题，单有周期不足 | 输入是带嵌入的代数候选中心，用共同乘子方程、有限阶和距离阈值作判决；还要比较从代数根到组合地址的转换成本 | [核/阻] 可判定性不是增量；有限证书可能是已知工具的新组合，未确认首创或更快 |
| 伴随恒等式 | 周期乘子对参数求导、临界轨道横截性公式 | L07、L02；须取具体公式，核对是否允许乘子为 0 | 都可能涉及参数导数与动力导数的换算 | 精确比较式是 λ_m'(x)=T_m(x)F_m'(x)，等价于文中逆导数式；若旧式除以 λ，须先证明可取中心极限 | [核/阻] 本式直接来自中心处二元隐式微分，不宜单独主张重大原创；是否与 Levin 原式等价待核 |
| B | 导数倒数和、乘子估计、可能的参数距离推论 | L02、L07；未取得可逐式引用的位置 | 参数灵敏度与残量控制有关，但求和对象未必相同 | 对全部 F_q 根取绝对倒数之和，对全部 c 给出显式常数 2^{(5q−1)/2} | [核/阻] 在 H 下是部分分式、中心恒等式和面积界的定量推论；是否已有同式、更强界或直接上位定理未决 |
[核] Levin 比对有一个可实际执行的等价检验：令 D_i=(f_x^i)'(x)，D_0=1。精确周期 m 时 D_i≠0（0≤i<m），由 F_{j+1}'=2F_jF_j'+1 展开得 F_m'=D_{m−1}Σ_{i=0}^{m−1}D_i^{-1}，且 T_m=2D_{m−1}。这是沿一个临界值轨道求和；B 的 S_q 则跨不同参数取绝对值求和。即使核到前式，也不能据此认定后者及全局距离界已在文献中证明。
[阻] Douady–Hubbard、Milnor、Basu–Pollack–Roy：全文未取得，不参与比对。前两者要核的是 H、乘子 1 根点、ζ 分岔存在性及同周期子分支唯一性，尤其是反向识别；后者要核的是代数曲线连通分支/roadmap 的输入输出，而非仅引用“可判定”。动力分圆、按轨道的乘子多项式、抛物横截性、代数分支认证、Beltrán–Leykin 认证同伦、Spider 算法：本轮材料集中全文未取得，未作定理级比对。分别要查形式周期的低周期贡献、沿路径认证与无路径认证的差别、由组合标记求参数与识别已有参数的差别。
[阻] 检索范围仅为题给条目，无新增数据库检索或排除性结果。放行条件：对每一项取得实际版本、定理/公式位置、原假设和到本文输入的推导；明确区分求中心、代数根隔离、追踪指定支、认证已有候选。不以“没有找到”判定新颖性。
```

```lean_reproduction
# Lean 复现检查 | L0 对指定 runner 构建通过；发布提交的可复现性仍开放。
[形] runner 时间 2026-12-04T21:16:42Z；Lean 4.33.1，x86_64-unknown-linux-gnu，Release，编译器 commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6。gemini_porosity.lean、m12_endpoint_cert.lean、MainTheoremCertificate.lean、MainTheoremSkeleton.lean、multibrot_r1_h2_limb_tube.lean、multibrot_r1_neutral_window.lean、SatelliteFiberGate.lean 七份各 exit_code=0。证据来源为题给实测，不是本代理另行重跑。
[形] 公理输出 15 行、12 个不同声明，每个所列声明的传递公理集均为 [propext, Classical.choice, Quot.sound]。重复打印的是 truncPairTransfer、main_skeleton、rootWindow。由此可排除所列声明依赖 sorryAx 或额外用户公理，不能据此证明仓库其他声明不存在 sorry/admit。
[形/阻] 声明映射：SatelliteFiberGate.oneFiber、m12_endpoint_cert 有具名审计；SatelliteFiberGate.oneFiberBands、truncPairTransfer、enclosureDecides、main_certificate、main_certificate_enclosure（后五项同命名空间）也有具名审计。摘要未给其完整类型，不能由名称推断已实例化为 f_c、M_q、ψ_x。任务书所列 truncPairError 没有单独的公理输出，不将它计入上述 12 项，也不据此断言源码中没有它。
[形] SatelliteFiberGate.main_skeleton 是条件式收尾：端点身份、间隙、截断误差是前提。它不证明这些前提对二次族成立。[形/阻] MultibrotGeminiPorosity.null_of_porous、frontier_null_of_porous（同命名空间）、MultibrotR1H2LimbTube.groupedLimsup、MultibrotR1Neutral.rootWindow 均有输出；没有证据把它们接到 A/B，也不能据条件性孔隙引理宣称 Mandelbrot 边界零测。
[阻] L1：未提供关于 F_q 递推、次数、首一、单根、周期约化的具名构建链，本轮未完成。L2–L3：未验证具体结式、分离、Cauchy、Jacobian、部分分式与面积链；L4：未验证动力学对象与骨架前提的连接；L5：A/B 完整形式化未完成。已有逻辑引理不按整层完成计数。
[阻] 实际 shell 命令、工作目录、原始 stdout/stderr、项目 commit、Mathlib 锁定版本未附；编译器 commit 不是项目 commit。发布复现须归档原 runner 命令与日志、lean-toolchain 和依赖锁，在干净检出上重放七项，导出声明类型及 #print axioms（补 truncPairError），核对与论文的逐项映射。本轮不生成冒充原始输出的 lean_build.log 或 axiom_audit.txt。
```

```writing_audit
# writing_audit.md | 编辑放行条件
[核/阻] 结构：按任务书定位，§3 保留一次完整 B 证明，§5 改为常数的松弛来源、低周期验算与限制，删除重复推导后同步更新双语引用。将 H、I 与内部代数引理分列，写清 B 不用 I，A 不用 B 的距离不等式。
[核] 符号：建议 E_q(c)=M_q(c,1) 专指端点结式，F_q 专指临界轨道返回多项式，另取 G_q^{exact} 表示精确中心周期因子；三者与 z 变量的动力分圆多项式不得混称。D 是原 E_q 的次数；不同根分离在 rad(E_q) 上算。区分乘子 λ、径向参数 s、距离 y、计算值 ŷ 及其包围区间。
[核] 摘要与结论应限于“认证给定精确周期候选”“到零点集合的距离上界”“若干收尾引理有 Lean 构建证据”。“无路径”指判决不作数值路径追踪，并非证明不用连续性或算法不用全局预处理。不得写成从近似点唯一找出指定卫星、已获实用位复杂度、已跑多周期基准、A/B 全形式化或首创可判定性。
[阻] 编号与书目：需在 en/main.tex、zh/main_zh.tex 逐项核对 Fact 2.4/2.6/4.1/4.2、Prop. 3.5、Remark 3.10 及 §§4、5、6、7 的 label/ref/cite，编译检查悬空、重号与双语错位；对重复条目、版本差异及 “to be checked” 做逐项处置。未提供编译日志或书目文件，不能报告错误数量或声称已修净。无法核实的出处保留在内部缺口清单，不以猜测补页码或 DOI。
[阻] AI 与发布：目标期刊及现行政策未指定，不能判定署名合规。人类负责人须核对投稿时政策、承担全部责任，披露实际模型/版本、用途、人工核查范围和缺失日志；政策不允许时不列 AI 为作者。发布包应绑定论文、源码、Lean/Mathlib 锁、原始日志、命令、数据与许可证，区分手算、严格球算术和浮点探索。原稿只报告的工作文件状态、runner 七文件构建、发布提交重放须用三种不同措辞。
```

```phase0_summary
# phase0_summary.md | 决策：有条件进入纠错工作，不签署 P0 全量验收或投稿放行
[核] 范围与材料：任务书 §§1、2、7、10–12；所指英文 PDF（25 页），runner 侧 en/main.tex（1592 行）、zh/main_zh.tex（668 行）；三份项目已取得的文献条目；题给七文件 Lean 构建及公理摘要。本轮可直接检查的是任务书和 runner 摘要，没有将既往 AI 评语当作证明，也没有以未展示的文件内容作逐行引用。
[核] 数学轮 P0-2：重建了 H ⇒ B 及 H+I ⇒ A 的证明，独立核清指数、周期筛选、共同方程、尾段收敛和双阈值；给出 §4.7 可核版本。最重要的反例证据是原始结式的 p 重轨道贡献、跨阈值区间，以及 q=2 最近根不唯一。[阻] 仍缺 H、I 的逐条来源、§4.7 原句和全文常数逐项对应；这是审计缺口，不是宣判 A/B 为假。
[核/阻] 文献轮 P0-1：给出三个主张的对照与导数公式换算，明确 LS 的组合输入和 Levin 待核的求和对象。缺具体版本内引文及扩展检索，不能给优先权结论。[形/阻] 形式化轮 P0-L0：指定 runner 范围 L0 通过；缺发布提交绑定、完整类型及原始日志，L1–L5 无整层完成证据。
[核/阻] 编辑轮 P0-10：三项可替换勘误已交付；编号、双语源文件应用、参考文献、期刊 AI 政策、发布许可尚待实物核验。交付形式为本答复的六份报告内容；未改动 runner 文件或创建新提交，未生成修订 PDF。
[核] 执行记录：本轮精确手算见 proof_audit；球算术、浮点实验、TeX 编译、本代理 Lean 重跑均 NOT RUN，无退出码或结果文件。唯一机器退出码证据是所给 runner 的七个 0；不把手算周期 3 排除例登记成实验通过。
[阻] 阶段门槛：对可见材料，依赖、错误和未知项已登记，可立即应用勘误并准备低周期交叉检查；未能证明清单覆盖未展示全文，故不能无条件宣布 Phase 0 验收完成。下一步依次为：归档 PDF、双语源、文献版本和项目提交；优先核实 I 的反向唯一性及 H 的准确出处，对照 §4.7；应用勘误、双语编译并重放发布构建；由独立审查者签署依赖表。此前不升级新颖性、复杂度或完整形式化主张。
```