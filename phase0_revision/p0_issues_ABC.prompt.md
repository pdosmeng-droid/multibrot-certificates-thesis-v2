# Phase 0 任务 2/2：审稿已发现的具体问题 A/B/C 处理

## 你的角色与纪律（必须遵守）
1. 你是**对抗式独立审计者**，不是复述论文。找出错误的价值远高于附和。
2. 每条结论打标签：`已知文献结果` / `本文证明(待复核)` / `独立复核通过` / `已形式化且编译通过` / `猜想` / `失败阻塞`。
3. 不得虚构文献、定理编号、DOI、页码、编译结果。未取得全文的文献不得声称完成比对。
4. 发现缺口就单独明确记录，不用“显然/标准/类似可得”掩盖。先保正确性，不为突破扩大主张。
5. 保留失败与反例记录。你只做数学判断与审计，不修改原文件，不改 LaTeX。

## 审稿意见指出的三个具体问题（原文引用）

**问题 A：§3.5 Remark 3.10 的文字与公式不一致。** 原文否认残量关于距离的下界，但定理 B 可直接等价改写为 |F_q(c)| >= 2^{-(5q-1)/2} dist(c,Z(F_q))。应更正文字：它不提供距离的正下界（也不提供残量的相应线性上界），但确实给出了上述残量下界。不应误解为指定根的距离界。

**问题 B：§6.1 的最终判决与严格误差带。** 令真实截断差为 y。原定理给出 y<3d 或 y>5d，而核心判决阈值是 4d。若计算得到 |yhat-y|<d，则用 yhat<4d 接受、yhat>4d 拒绝即可。若要求整个认证区间都位于 4d 的一侧，应明确区间定义；例如使用包含真实值且半径小于 d/2 的区间，或自适应缩小区间。不能声称任意半径小于 d 的区间必然整体落入 y<3d 或 y>5d。

**问题 C：§5.6 原始结式重数猜想。** 原文猜测局部重数 mu 可能仅依赖 k。但一个精确周期为 p 的父轨道有 p 个不同周期点；在该轨道可解析延拓的邻域，原始结式的局部因子包含 (lambda_p(c)^k - 1)^p，其中 lambda_p 为父周期乘子。在卫星分岔点 lambda_p=zeta，此因子已带来至少 p 重贡献。因此对未经约化的 Q，不能直接期待仅依赖 k 的统一重数界。需撤回、修正或严格证明适用范围。

## 论文原文：Remark 3.10 与复杂度/重数段落
```
Let $q\ge1$, $c\in\C$ and $\varrho>0$. If $|F_q(c)|\le2^{-(5q-1)/2}\,\varrho$, then the
closed disc $\overline D(c,\varrho)$ contains a root of $F_q$.
\end{proposition}

\begin{proof}
Immediate from Theorem~\ref{thm:adjoint}(2).
\end{proof}

\subsection{Scope, constants, and relation to the literature}

\begin{remark}[What the bound does not say]\label{rem:scope}
Theorem~\ref{thm:adjoint}(2) bounds the distance from \emph{above}. It guarantees that
some root of $F_q$ lies within $2^{(5q-1)/2}|F_q(c)|$ of $c$. That root need not have exact
period $q$: it may be a root of $F_m$ for a proper divisor $m$ of $q$. Even when it has
exact period $q$, it need not be a designated center such as the satellite center $x_t$
of Fact~\ref{fact:satellite}. The identity of a nearby root has to be certified separately.
This is the role of the one-fibre certificate of Section~4. The theorem provides no lower
bound on $|F_q(c)|$ in terms of the distance, and none is claimed.
\end{remark}

\begin{remark}[Constants]\label{rem:constants}
The constant $2^{(5q-1)/2}$ is crude. It loses in three places:
\begin{itemize}
\item the uniform orbit bound $|F_j(x)|\le2$ in Lemma~\ref{lem:orbit};
\item the Cauchy--Schwarz step, which is sharp only if all $|\psi_x'(0)|$ are equal;
\item the comparison of $\sum_x\mathrm{Area}(W_x)$ with the area $4\pi$ of
$\overline D(0,2)$.
\end{itemize}
Replacing $4\pi$ by the area of $\M$ improves the constant only by a bounded factor. We
do not optimise the constant here; sharpening is discussed in Section~5.
\end{remark}

\begin{remark}[Relation to the literature]\label{rem:literature}
Levin's work on multipliers of periodic orbits \cite{Lev-mult} (arXiv:math/0702011)
contains, in \S3.2, an identity (eq.~(10) there) for the logarithmic derivative
$\rho'/\rho$ of the multiplier. As far as we can tell, it is not the intermediate
identity \eqref{eq:adjoint}, which expresses $1/F_m'(x)$ at a center through $\psi_x'(0)$
and the explicit orbit factor $T_m(x)$.

Levin's earlier paper in Fund.\ Math.\ 171 (2002) \cite{Lev-FM02} studies sums of the
form $\sum1/(f^n)'(c)$. It may well contain \eqref{eq:adjoint} or
Theorem~\ref{thm:adjoint}, or a closely related statement. We were not able to consult
its full text and have not checked it. We have not found this identity, or the resulting
residue--distance bound, stated in this form in the literature we could consult, and we
make no claim of priority.
\end{remark}

\begin{remark}[Formalization status]\label{rem:formal3}
Nothing in this section is formalized. Lemma~\ref{lem:simple},
Proposition~\ref{prop:adjoint} and Theorem~\ref{thm:adjoint} are proved on paper only.
They rely on Facts~\ref{fact:radius} and~\ref{fact:DH}, which are cited, not proved. The
Lean development described in Section~7 covers only the closing lemmas of Section~4
(an intermediate-value gap lemma and a product-separation lemma).
\end{remark}

\section{Explicit certificates and the main theorem}\label{sec:cert}

This section contains the main result. For a marked parent center, a marked internal angle and an algebraic candidate root, we give a finite certificate that decides whether the candidate is the center of the designated satellite child. The certificate uses only finitely many Taylor coefficients of two multiplier inverse maps at their centers. It needs no path along which a root is tracked, no prior knowledge of the bifurcation point, and no previously marked sample of the child branch. The truncation order is fixed in advance from the period and the angle.

where $D=\deg Q$, $L=\sum_{i,j}j\lvert m_{ij}\rvert 2^i$, and $d$ is a rational root-separation parameter for $Q(c)=M(c,1)$. Second, one chooses $N$ with $2\sigma^{N+1}/(1-\sigma)<d/2$. Up to logarithmic factors, $N$ is therefore at least of order
\[
\frac{1}{1-\sigma}\;\gtrsim\;\frac{qL}{d^{D}} .
\]

The factor $d^D$ comes from a global worst-case argument. The integer leading coefficient of $Q$ is at least $1$ in modulus, and $d<1$. So if $c$ were at distance at least $d$ from every zero of $Q$, we would have $\lvert Q(c)\rvert\ge d^D$. This argument treats every zero of $Q$ as if it could have multiplicity up to $D$. It never uses the local geometry at the satellite root point.

The degree $D$ is large. The $2^{q-1}$ hyperbolic components of period dividing $q$ have pairwise distinct root points, and each root point is a zero of $Q$, so $D\ge 2^{q-1}$. Moreover $d$ is a root-separation quantity for a polynomial of that degree. In consequence, the a priori $N$ is astronomically large even for moderate $q$. The certificate is \emph{not} competitive with Newton-type center finding or with the spider algorithm. We state this plainly: its value lies in its form, a single comparison at an order fixed in advance, not in its efficiency.

The sharpening we propose, but have not carried out, replaces the global factor $d^D$ by local data at the satellite root point $c_0$:
\begin{enumerate}
\item \emph{Local multiplicity.} Let $\mu$ be the multiplicity of $c_0$ as a zero of $Q$. Suppose one has an explicit lower bound for $\lvert Q^{(\mu)}(c_0)\rvert/\mu!$ and for the distance from $c_0$ to the other zeros of $Q$. Then the condition $\lvert Q(c)\rvert<d^D$ can be replaced by a condition of the form $\lvert Q(c)\rvert<\kappa\,d^{\mu}$ with explicit $\kappa>0$. We expect $\mu$ to be bounded in terms of $k$ alone, but we have not proved this.
\item \emph{Transversality.} More directly, one can avoid $Q$ altogether. One then needs quantitative continuity of $s\mapsto\psi_a(\zeta s)$ and $s\mapsto\psi_r(s^k)$ at $s=1$. For the parent, the period-$p$ cycle has multiplier $\zeta\ne 1$ at $c_0$, so it continues analytically near $c_0$. A quantitative lower bound for the derivative of the parent multiplier near $c_0$ would make $1-\sigma$ linear in $d$. The child side, where the multiplier tends to $1$, needs a separate argument.
\end{enumerate}
Either route would make $N$ polynomial in $1/d$ rather than in $d^{-D}$. It would not, by itself, make $d$ large, and so it would not make the certificate fast. Subsection~\ref{subsec:q2} shows that the worst case can be pessimistic even when $q=2$.

\subsection{The case $q=2$}\label{subsec:q2}

% The parent-disc/window example from an earlier draft (with its specific radii and
% return data) is not reproduced: its numerical data are not part of the source material
% for this chapter. The q = 2 discussion below uses only elementary exact computations.

We illustrate Theorem~B and the certificate in the smallest satellite case: $p=1$, $a=0$, $k=2$, $\zeta=-1$, and $q=2$. All quantities below follow from elementary exact computations, which we record so that they can be checked by hand.

\emph{The zero set and Theorem~B.} We have $F_2(c)=c^2+c=c(c+1)$, so $Z(F_2)=\{0,-1\}$. The center $0$ has exact period $1$ and the center $-1$ has exact period $2$. Since $F_2'(c)=2c+1$, we get $F_2'(0)=1$ and $F_2'(-1)=-1$. Partial fractions give
\[
\frac{1}{F_2(c)}=\frac1c-\frac1{c+1},
\]
so \eqref{eq:distB-step1} yields
\[

```

## 你的任务
对 A/B/C 每一项，判定审稿意见是否成立；若成立，给出可直接替换的修正文本（英文，逐字）；若不成立，给出反驳理由。特别地，问题 C 需判断：对未约化 Q 是否确实存在至少 p 重的因子贡献；原文“mu 仅依赖 k”的猜想要撤回还是限定。

## 输出格式（严格）
```fixes
[
  {"id":"A|B|C", "verdict":"审稿意见成立|部分成立|不成立", "analysis":"你的独立判断，具体",
   "replacement":"若需改，给出可直接替换的英文文本；否则留空", "residual":"仍需人工/文献核对的残留点"}
]
```
控制输出在 5000 tokens 内。
