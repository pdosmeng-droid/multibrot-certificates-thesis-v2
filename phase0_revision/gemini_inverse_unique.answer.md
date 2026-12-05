```inverse
{
  "is_standard": "是",
  "statement": "在二次族 f_c(z)=z^2+c（Mandelbrot 集 M）中，设 H_0 为精确周期 p>=1 的双曲分支，其乘子映射 \\rho_{H_0}: \\overline{H_0} -> \\overline{\\mathbb{D}} 为同胚。设 \\zeta = e^{2\\pi i q/k} 为本原 k 次单位根且 k>=2（即 \\zeta != 1），u = \\rho_{H_0}^{-1}(\\zeta) \\in \\partial H_0。则以 u 为边界点（特别地，以 u 为乘子坐标 1 的根点 \\rho_H^{-1}(1)=u）的精确周期 pk 双曲分支 H 在 M 中存在且唯一（即为在 u 处从 H_0 分岔出的卫星子分支）。结合每个双曲分支中心（\\rho_H^{-1}(0)）的唯一性，若精确周期 pk 分支 B 的根点满足 \\rho_B^{-1}(1)=u，则必有 B=H 且其中心相等。",
  "source": "Douady & Hubbard, Étude dynamique des polynômes complexes (Orsay Notes, 1984–1985) 中关于 Mandelbrot 集双曲分支乘子映射、抛物分岔横截性及卫星分支局部结构的标准结果；Milnor, Periodic Orbits, External Rays and the Mandelbrot Set: An Expository Account (Astérisque 261, 2000) 中关于抛物参数分类（primitive vs. satellite）、卫星分岔与双曲分支根点唯一性的论述；亦见 Carleson & Gamelin, Complex Dynamics (1993) 第 VIII 章。精确章节与定理编号：出处待核。",
  "extra_assumptions": [
    "明确限定在二次多项式族 f_c(z)=z^2+c（或单临界点族，保证 Fatou–Shishikura 至多一个非排斥周期轨及抛物点非退化/横截性）",
    "明确要求 k>=2（即 \\zeta != 1，u 为父分支 H_0 的非根抛物边界点；k=1 时 u 为 H_0 自身根点，不产生新的周期 p 卫星分支）",
    "明确固定具体的本原 k 次单位根 \\zeta 及对应端点 u=\\rho_{H_0}^{-1}(\\zeta)，而非仅指定周期倍增阶数 k（当 k>=3 时，\\zeta 与共轭根 \\bar{\\zeta} 等 \\varphi(k) 个不同单位根对应 \\partial H_0 上不同端点，各自带有不同的周期 pk 卫星分支）",
    "明确候选分支 B 的精确周期为 pk（避免与父分支 H_0 自身在 u 处相接混淆；实际上 u 处仅 H_0 与唯一卫星分支 H 相接，但按周期 pk 区分最直接）",
    "补全从分支相等 B=H 到中心相等 r=z_u 的一步：引用双曲分支上乘子映射 \\rho_H: H -> \\mathbb{D} 为双全纯（故中心 \\rho_H^{-1}(0) 唯一）"
  ],
  "verdict": "GPT担忧成立，需补文献",
  "confidence": "高",
  "basis": "数学上该逆向量词（卫星分岔处的局部唯一性）确为 Mandelbrot 集理论的标准结论：由 Fatou–Shishikura 不等式，f_u 仅有唯一的非排斥周期轨 O（精确周期 p、乘子 \\zeta）；在 u 的小邻域 U 内，O(c) 全纯延拓且满足 Douady–Hubbard 横截性 \\lambda'(u)!=0；因单临界点保证抛物点非退化（重数 k+1），U\\setminus{u} 中从 O 分岔出的精确周期 pk 轨道 O'(c) 唯一，其乘子满足 \\mu(c)=1-k(\\lambda(c)^k-1)+O((c-u)^2)，从而 \\mu'(u)!=0，使 {c\\in U: |\\mu(c)|<1} 为单个连通开区域，故仅有唯一一个精确周期 pk 双曲分支以 u 为边界点/根点。但逻辑上仅引用卫星分支的“存在性”确实不足以推出唯一性，论文必须明确陈述并引用该唯一性结论（或给出上述数行局部论证）并写清 k>=2 与端点 \\zeta 的指定，因此 GPT 要求补全文献与论证的担忧成立。"
}
```