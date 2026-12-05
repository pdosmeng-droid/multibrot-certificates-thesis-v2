# Phase 0 任务 1/2：定理 A、B 独立正确性审计

你是数学研究代理。下面是一份针对我们论文的 Major Revision 审稿意见，以及论文中定理 A/B 的真实证明段落，以及 runner 实测的 Lean 构建证据。

## 你的角色与纪律（必须遵守）
1. 你是**对抗式独立审计者**，不是复述论文。找出错误的价值远高于附和。
2. 每条结论打标签：`已知文献结果` / `本文证明(待复核)` / `独立复核通过` / `已形式化且编译通过` / `猜想` / `失败阻塞`。
3. 不得虚构文献、定理编号、DOI、页码、编译结果。未取得全文的文献不得声称完成比对。
4. 发现缺口就单独明确记录，不用“显然/标准/类似可得”掩盖。先保正确性，不为突破扩大主张。
5. 保留失败与反例记录。你只做数学判断与审计，不修改原文件，不改 LaTeX。

## 审稿意见对定理 A/B 的审计要求（逐项）
### 定理 A
- 周期与精确周期区别，候选根过滤条件。
- 乘子逆映射 psi_x 的全纯性、单射性、边界径向极限；避免无必要地用强于需求的边界延拓。
- 卫星分岔唯一性与逆向识别逻辑；不同双曲分支共享边界点时的处理。
- 公共结式 M(c,t)=Res_z(f_c^q(z)-z, d/dz f_c^q(z)-t), Q(c)=M(c,1)；证明 Q 不恒为0，检查常数多项式、额外因子、重根、低周期贡献。
- D,L,d,sigma,N 的定义与有效构造；平方自由部分根分离是否足够；有无隐藏循环依赖。
- 中心处 Jacobian 非零、泰勒系数逐阶线性方程、Cauchy 系数界与截断尾项界。
- 连通性、根盘分离、端点收敛、3d/5d 间隙；端点变体。
- 边界情形：p=1,k=2,共轭角、原始型候选、低周期根、重分岔根。

### 定理 B
- F_q 首一性、次数 2^(q-1)、模2导数论证、根单纯性。
- 周期约化 F_q'(x)=F_m'(x) (m|q)、部分分式展开、距离估计。
- 从隐函数定理独立重证 1/F_m'(x)=T_m(x) psi_x'(0)，T_m(x)=2^m * prod_{j=1}^{m-1} F_j(x)。
- 双曲分支面积公式、不交性、总面积界、Cauchy-Schwarz、最终指数计算 (5q-1)/2。
- 全局量词 c in C，c 本身为根的情形。

## runner 实测 Lean 证据（真实，供你判断形式化覆盖范围）
构建（7 份全部 exit_code=0）：
date_utc: 2026-12-04T21:16:42Z
lean: Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
===== gemini_porosity.lean =====
exit_code=0
===== m12_endpoint_cert.lean =====
exit_code=0
===== MainTheoremCertificate.lean =====
exit_code=0
===== MainTheoremSkeleton.lean =====
exit_code=0
===== multibrot_r1_h2_limb_tube.lean =====
exit_code=0
===== multibrot_r1_neutral_window.lean =====
exit_code=0
===== SatelliteFiberGate.lean =====
exit_code=0
公理审计（#print axioms，全部仅依赖三个标准公理）：
'MultibrotGeminiPorosity.null_of_porous' depends on axioms: [propext, Classical.choice, Quot.sound]
'MultibrotGeminiPorosity.frontier_null_of_porous' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.oneFiberBands' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.truncPairTransfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.enclosureDecides' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.main_certificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.main_skeleton' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.main_certificate_enclosure' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.truncPairTransfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'SatelliteFiberGate.main_skeleton' depends on axioms: [propext, Classical.choice, Quot.sound]
'MultibrotR1H2LimbTube.groupedLimsup' depends on axioms: [propext, Classical.choice, Quot.sound]
'MultibrotR1Neutral.rootWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
'MultibrotR1Neutral.rootWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
注意：形式上骨架把端点身份/间隙/截断误差作为假设，并非二次多项式动力系统主定理的完整证明。

## 论文原文：定理 A 陈述与证明
```
We ask whether $r$ is the center of the satellite component attached to the component of $a$
at the internal angle of $\zeta$.
That this question is decidable is classical: the angled internal address of an algebraic center is computable from combinatorial data, and by the completeness of angled internal addresses
(Lau--Schleicher), two hyperbolic parameters have the same address exactly when they lie in the
same hyperbolic component.
We record an explicit, path-free certificate for the question.
The parent's inverse multiplier map is evaluated at $\zeta\sigma$, and the candidate's at
$\sigma^k$. The two values are compared through the single integer polynomial
$Q(c)=\Res_z\bigl(f_c^q(z)-z,\ \partial_z f_c^q(z)-1\bigr)$.
This gives rational constants $d,\sigma$ and a truncation order $N$, depending only on $q$,
with the following property: $r$ is the designated satellite center if and only if the order-$N$
Taylor truncations at the two centers differ by less than $4d$. Accepted values are below $3d$
and rejected values exceed $5d$.
No bifurcation point is located, and no root is tracked along a path.
As a companion result we give an elementary proof that
$\dist(c,Z(F_q))\le 2^{(5q-1)/2}\lvert F_q(c)\rvert$ for all $q\ge1$ and $c\in\C$.
The closing interval and product-separation lemmas are formalized in Lean~4 with Mathlib.
The univalence of the multiplier map and the uniqueness of satellite bifurcation are cited,
not formalized.
The truncation order obtained is far too large for practical use.
We make no claim of priority.
\subsection{Proof of Theorem A}\label{subsec:proofA}

\emph{Step 1 (common equation).} By Lemma~\ref{lem:samecurve}, the parameters $c=A(s)$ and $c=B_r(s)$ both satisfy $M(c,s^k)=0$ and $|c|\le 2$ for $0\le s<1$.

\emph{Step 2 (error fixed by $q$).} Let $\sigma\le s<1$ and let $c\in\{A(s),B_r(s)\}$. Since $M(c,s^k)=0$, $|c|\le2$, and $1-x^j\le j(1-x)$ for $x\in[0,1]$,
\[
|Q(c)|=|M(c,1)-M(c,s^k)|\le\sum_{i,j}|m_{ij}|\,2^i\,(1-s^{kj})\le L(1-s^k)\le kL(1-s)\le qL(1-\sigma)<d^{D}.
\]
Write $Q=\ell\prod_{i=1}^{D}(c-\rho_i)$, listing roots with multiplicity. The leading coefficient $\ell$ is a nonzero integer, so $|\ell|\ge1$ and
\[
\Big(\min_i|c-\rho_i|\Big)^{D}\le|Q(c)|<d^{D}.
\]
Hence $c$ lies within distance $d$ of some root of $Q$. No simplicity of roots is used.

\emph{Step 3 (one comparison).} The open disks of radius $d$ around the distinct roots of $Q$ are pairwise disjoint, since the roots are more than $8d$ apart. The curves $A$ and $B_r$ are continuous on $[\sigma,1)$ and, by Step~2, lie in the union of these disks. Being connected, each curve stays in a single disk, centered at $\rho_A$ and at $\rho_B$ respectively. As $s\uparrow1$, $|Q(A(s))|\le L(1-s^k)\to0$, so every accumulation point of $A(s)$ is a root of $Q$ in the closed disk $\overline{\D(\rho_A,d)}$. That disk contains no root other than $\rho_A$, so $A(s)\to\rho_A$. In the same way, $B_r(s)\to\rho_B$.

By Fact~\ref{fact:sat}, $\rho_A$ is the satellite bifurcation point of $H_a$ at angle $\theta$, and $\rho_B$ is the multiplier-$(+1)$ root point of $H_r$. Since $r$ has exact period $q$, the uniqueness in Fact~\ref{fact:sat} gives
\[
\rho_A=\rho_B\iff r=z_u.
\]

Define $g(t)=|A(t)-B_r(t)|$ for $t\in[\sigma,1)$ and $g(1)=|\rho_A-\rho_B|$. Then $g$ is continuous on $[\sigma,1]$. For $t<1$:
\begin{itemize}
\item if $\rho_A=\rho_B$, then $g(t)<2d$;
\item if $\rho_A\ne\rho_B$, then $g(t)\ge|\rho_A-\rho_B|-2d>6d$.
\end{itemize}
Also $g(1)\in\{0\}\cup(8d,\infty)$. So hypotheses \lean{(hc)}, \lean{(gap)} and \lean{(endpoint)} of Lemma~\ref{lem:onefiber} hold with $\tau=\sigma$.

\emph{Step 4 (Taylor truncation).} The Taylor coefficients of $\psi_a$ and $\psi_r$ have modulus at most $2$, and $|\zeta\sigma|=\sigma$, $|\sigma^k|\le\sigma$. Hence each truncation error is at most
\[
\sum_{n>N}2\sigma^n=\frac{2\sigma^{N+1}}{1-\sigma}<\frac d2.
\]
Therefore
\[
|y-g(\sigma)|\le|S_a^N(\zeta\sigma)-A(\sigma)|+|S_r^N(\sigma^k)-B_r(\sigma)|<d,
\]
which is hypothesis \lean{(err)}. Lemma~\ref{lem:onefiber} gives $y<4d\iff g(1)=0\iff r=z_u$, together with the margins $3d$ and $5d$.
\qed

\subsection{The endpoint variant}\label{subsec:endpoint}

A second form of the certificate computes the endpoint of each center separately and then compares the endpoints exactly. Its advantage is that all candidates of the same period and the same angle use one finite jet order. We only sketch it.

Fix $m\ge1$ and a root of unity $\xi$. Put
\[
R_m(c,X)=\Res_z\!\big(f_c^{m}(z)-z,\ (f_c^{m})'(z)-X\big)=\sum_{j,l}R_{jl}\,c^jX^l .
\]
Factor $R_m(c,\xi)=\alpha\prod_{i=1}^{\delta}(c-\rho_i)$, keeping multiplicities. This polynomial is not identically zero. At $c=10$, every point of modulus at most $1$ escapes, so every periodic multiplier has modulus greater than $1$, and $R_m(10,\xi)\ne0$.

Choose a rational $e>0$ such that distinct root values are more than $4e$ apart. Put $L_m=\sum_{j,l}l\,|R_{jl}|\,2^j$, and choose a rational $0<s<1$ and an integer $N$ with
\[
L_m(1-s)<|\alpha|\,e^{\delta},\qquad \frac{2s^{N+1}}{1-s}<e .
\]
These constants depend only on $(m,\xi)$.

\begin{proposition}[Finite-order endpoint]\label{prop:endpoint}
Let $r$ be a center of exact period $m$, and let
\[
U=\{X:\ |X|<1,\ |X-\xi|\le1-s\}.
\]
Then the limit $\omega(r,\xi)=\lim_{X\to\xi,\,X\in U}\psi_r(X)$ exists and is a root of $R_m(\cdot,\xi)$. It is the unique distinct root value within distance $<2e$ of $S_r^N(s\xi)$.
\end{proposition}

\begin{proof}[Sketch]
Let $X\in U$ and $C=\psi_r(X)$. Then $R_m(C,X)=0$ and $|C|\le2$, so
\[
\min_i|C-\rho_i|^{\delta}\le\Big|\frac{R_m(C,\xi)}{\alpha}\Big|\le\frac{L_m|X-\xi|}{|\alpha|}<e^{\delta}.
\]
The set $U$ is connected, so $\psi_r(U)$ lies in a single $e$-disk. As $X\to\xi$, $\psi_r(X)$ tends to the center $\omega(r,\xi)$ of that disk, by the accumulation argument of Step~3.

Since $|S_r^N(s\xi)-\psi_r(s\xi)|<e$, the endpoint lies within $2e$ of the truncation. Conversely, suppose $b$ is a root value within $2e$ of $S_r^N(s\xi)$. Lemma~\ref{lem:m12} below, applied with $x=\psi_r(s\xi)$ and $j=S_r^N(s\xi)$, shows $|\psi_r(s\xi)-b|<e$. Then $b$ is the center of the unique $e$-disk containing $\psi_r(U)$, so $b=\omega(r,\xi)$.
\end{proof}

By Fact~\ref{fact:sat}, the center $z_u$ of the child of $a$ at internal angle $\theta=j/k$ (with $k>1$ and $\zeta=e^{2\pi i\theta}$) is exactly the root $r$ of $F_q$, $q=pk$, of exact period $q$ that satisfies
\[
\omega(r,1)=\omega(a,\zeta).
\]
All candidates of exact period $q$ use the same order $N=N(q,1)$, and the parent uses $N(p,\zeta)$. Applying the test edge by edge identifies any finite suffix of a satellite word. It is not assumed beforehand that a candidate is a satellite.

\begin{lemma}[\lean{m12\_endpoint\_cert}]\label{lem:m12}
Let $X$ be a metric space, $s$ a finite index set, $a:s\to X$, $x,j,b\in X$ and $e\in\mathbb R$ satisfy:
\begin{itemize}
\item[\lean{(he)}] $0\le e$;
\item[\lean{(hj)}] $\dist(x,j)<e$;
\item[\lean{(hb)}] $\dist(j,b)<2e$;
\item[\lean{(sep)}] for all $i\in s$ with $a_i\ne b$, $4e\le\dist(a_i,b)$;
\item[\lean{(h)}] $\prod_{i\in s}\dist(x,a_i)<e^{\#s}$.
\end{itemize}
Then $\dist(x,b)<e$.
\end{lemma}

\begin{proof}
Suppose $\dist(x,b)\ge e$. If $a_i=b$, then $\dist(x,a_i)\ge e$. If $a_i\ne b$, then
\[
\dist(x,a_i)\ge\dist(a_i,b)-\dist(j,b)-\dist(x,j)>4e-2e-e=e.
\]
Hence $\prod_{i\in s}\dist(x,a_i)\ge e^{\#s}$, contradicting \lean{(h)}.
\end{proof}

In the application, $a_i$ runs over the roots $\rho_i$ with multiplicity, so $\#s=\delta$. Hypothesis \lean{(h)} is the resultant estimate above.

\subsection{The formalized closing lemmas}\label{subsec:formal}

Lemmas~\ref{lem:onefiber} and~\ref{lem:m12} are the only parts of this section that are formalized in Lean~4 with Mathlib.

\begin{center}
\begin{tabular}{@{}lll@{}}
\toprule
Lean theorem & File & Role \\
\midrule
\lean{SatelliteFiberGate.oneFiber} & \lean{SatelliteFiberGate.lean} & intermediate-value gate (Theorem A, Step 4)\\
\lean{m12\_endpoint\_cert} & \lean{M12Endpoint.lean} & product separation (Proposition~\ref{prop:endpoint})\\
\bottomrule
\end{tabular}
\end{center}

\noindent\emph{Formal requirements.} The files are required to need only \lean{import Mathlib}, to contain no \lean{sorry}, \lean{axiom}, \lean{native\_decide} or \lean{admit}, and to depend at most on the axioms \lean{propext}, \lean{Classical.choice} and \lean{Quot.sound}.

\noindent\emph{Audit status.} The build and the \lean{\#print axioms} audit on the release commit are still to be done. We do not claim them here; they belong to the formalization section.

\noindent\emph{Not formalized.} The following are proved on paper or cited:
\begin{itemize}
\item Facts~\ref{fact:mult} and~\ref{fact:sat};
\item Lemma~\ref{lem:Qnonzero};
\item the resultant and coefficient estimates of Step~2 and Proposition~\ref{prop:endpoint};
\item root separation;
\item existence of the endpoints;
\item the Taylor tail bounds;
\item the jet computation of Lemma~\ref{lem:jets};
\item checking that the hypotheses of the two Lean lemmas hold for the concrete functions $g$ and the points $x$, $j$, $b$.
\end{itemize}

\subsection{Scope and relation to the residue--distance bound}\label{subsec:cert-scope}

Theorem~A decides the identity of a center. It is not a lower bound $\dist(c,\cdot)\ge r(\mathcal C)$.


```

## 论文原文：定理 B 与伴随恒等式证明
```
(Fact~\ref{fact:DH}), used in two ways:
\begin{itemize}
\item locally at a center, to compute $\psi_x'(0)$ (Proposition~\ref{prop:adjoint});
\item globally, through injectivity of $\psi_x$ on $\D$, in the area estimate
(Lemma~\ref{lem:area}).
\end{itemize}

\begin{theorem}[Residue--distance bound]\label{thm:adjoint}
For every integer $q\ge1$:
\begin{enumerate}
\item $\displaystyle\sum_{x\in Z(F_q)}\Bigl|\Res_{c=x}\frac{1}{F_q(c)}\Bigr|
=\sum_{x\in Z(F_q)}\frac{1}{|F_q'(x)|}\le 2^{(5q-1)/2}$;
\item for every $c\in\C$,
\[
\dist\bigl(c,Z(F_q)\bigr)\le 2^{(5q-1)/2}\,|F_q(c)| .
\]
\end{enumerate}
\end{theorem}

The bound in (2) is an \emph{upper} bound on the distance. Its scope is discussed in
Remark~\ref{rem:scope}. We refer to Proposition~\ref{prop:adjoint} below as the
\emph{adjoint identity} and to Theorem~\ref{thm:adjoint} as the \emph{adjoint lemma}. The
name records that the parameter derivative of a Gleason polynomial at a center is,
up to an explicit orbit factor, the reciprocal of the derivative of the inverse multiplier
map at~$0$.

\subsection{Simple roots and partial fractions}

\begin{lemma}[Gleason]\label{lem:simple}
For $n\ge1$, $F_n'=1+2G_n$ with $G_n\in\Z[c]$. Consequently every root of $F_n$ is simple,
and $\#Z(F_n)=\deg F_n=2^{n-1}$.
\end{lemma}

\begin{proof}
We have $F_1'=1$ and $F_{n+1}'=2F_nF_n'+1$. By induction, $F_n'\equiv1\pmod 2$ in
$\Z[c]$, i.e.\ $F_n'=1+2G_n$ with $G_n\in\Z[c]$.

Suppose $F_n(x)=F_n'(x)=0$. Then $x$ is an algebraic integer, since $F_n$ is monic with
integer coefficients. Hence $G_n(x)$ is an algebraic integer. But $G_n(x)=-1/2$, which is
not an algebraic integer, a contradiction. So the roots of $F_n$ are simple. Finally,
$\deg F_n=2^{n-1}$ because $F_{n+1}=F_n^2+c$ and $F_1=c$.
\end{proof}

\begin{lemma}[Partial fractions and reduction]\label{lem:reduction}
Let $q\ge1$ and $Z=Z(F_q)$. For every $c\in\C\setminus Z$,
\begin{equation}\label{eq:pf}
\frac{1}{F_q(c)}=\sum_{x\in Z}\frac{1}{F_q'(x)\,(c-x)} .
\end{equation}
Consequently, for every $c\in\C$,
\begin{equation}\label{eq:reduction}
\dist(c,Z)\le |F_q(c)|\;S_q,\qquad S_q:=\sum_{x\in Z}\frac{1}{|F_q'(x)|}.
\end{equation}
\end{lemma}

\begin{proof}
By Lemma~\ref{lem:simple}, $F_q$ is monic with $2^{q-1}$ simple roots, and $1/F_q$ has a
simple pole at each $x\in Z$ with residue $1/F_q'(x)$. Consider the difference of the two
sides of \eqref{eq:pf}. It is a rational function with no poles in $\C$, and it tends to
$0$ at infinity because $\deg F_q\ge1$. Hence it vanishes identically.

For \eqref{eq:reduction}, the case $c\in Z$ is trivial. Otherwise put
$\delta=\dist(c,Z)>0$. Taking absolute values in \eqref{eq:pf} and using
$|c-x|\ge\delta$ gives $1/|F_q(c)|\le\delta^{-1}S_q$. This is \eqref{eq:reduction}.
\end{proof}

It remains to bound $S_q$. We do so root by root, through the multiplier map of the
component that each root is the center of.

\subsection{The adjoint identity}

\begin{lemma}[Period reduction]\label{lem:period}
Let $x\in Z(F_q)$ have exact period $m$ (so $m\mid q$). Then $F_q'(x)=F_m'(x)$.
\end{lemma}

\begin{proof}
Write $q=m+n$ with $n\ge0$ a multiple of $m$. Then $F_q(c)=f_c^{\,m}(f_c^{\,n}(0))=\Phi_m(c,F_n(c))$,
so
\[
F_q'(c)=(\partial_c\Phi_m)(c,F_n(c))+(\partial_z\Phi_m)(c,F_n(c))\,F_n'(c).
\]
At $c=x$ we have $F_n(x)=0$, because $m\mid n$ (for $n=0$ use $F_0=0$). Moreover
$(\partial_z\Phi_m)(x,0)=2^m\prod_{j=0}^{m-1}f_x^{\,j}(0)=0$, because the factor $j=0$
is $0$: the critical point has zero spatial derivative. Finally
$(\partial_c\Phi_m)(c,0)=\frac{d}{dc}\Phi_m(c,0)=F_m'(c)$. Hence $F_q'(x)=F_m'(x)$.
\end{proof}

\subsection{Proof of Theorem B}\label{subsec:proofB}

If $c\in Z(F_q)$ there is nothing to prove, so assume $F_q(c)\neq 0$. Put $\delta=\dist(c,Z(F_q))>0$.

\emph{Step 1: partial fractions.} The polynomial $F_q$ is monic of degree $2^{q-1}$ with integer coefficients. Its derivative satisfies $F_q'\equiv 1\pmod 2$, so $F_q$ has only simple zeros (Section~\ref{sec:adjoint}) and $\#Z(F_q)=2^{q-1}$. Partial fractions give
\[
\frac{1}{F_q(c)}=\sum_{x\in Z(F_q)}\frac{1}{F_q'(x)\,(c-x)} .
\]
Taking absolute values and using $\lvert c-x\rvert\ge\delta$, we obtain
\begin{equation}\label{eq:distB-step1}
\delta\;\le\;\lvert F_q(c)\rvert\sum_{x\in Z(F_q)}\frac{1}{\lvert F_q'(x)\rvert}.
\end{equation}

\emph{Step 2: the adjoint identity.} Let $x\in Z(F_q)$ have exact period $m=m(x)\mid q$. Lemmas~\ref{lem:deriv-stab} and~\ref{lem:adjoint-recall} give
\[
\frac{1}{\lvert F_q'(x)\rvert}=\frac{1}{\lvert F_m'(x)\rvert}=\lvert T_m(x)\rvert\,\lvert\psi_x'(0)\rvert .
\]
Since $x$ lies in the Mandelbrot set, its critical orbit satisfies $\lvert F_j(x)\rvert\le 2$ for all $j$. Hence
\[
\lvert T_m(x)\rvert\le 2^m\cdot 2^{m-1}=2^{2m-1}\le 2^{2q-1}.
\]

\emph{Step 3: Cauchy--Schwarz and area.} By Cauchy--Schwarz and Lemma~\ref{lem:area-recall},
\[
\sum_{x\in Z(F_q)}\frac{1}{\lvert F_q'(x)\rvert}
\le 2^{2q-1}\sum_{x}\lvert\psi_x'(0)\rvert
\le 2^{2q-1}\bigl(\#Z(F_q)\bigr)^{1/2}\Bigl(\sum_x\lvert\psi_x'(0)\rvert^2\Bigr)^{1/2}
\le 2^{2q-1}\cdot 2^{(q-1)/2}\cdot 2 .
\]
The exponent is $2q-1+\tfrac{q-1}{2}+1=\tfrac{5q-1}{2}$. Inserting this into \eqref{eq:distB-step1} proves Theorem~B. \qed

\begin{remark}[Formal status]
This proof is on paper only. The Lean development of \S\ref{subsec:formal} covers only the closing lemmas of the certificate. Those are the intermediate-value gate of \S\ref{subsec:onefiber} and the product-separation lemma of \S\ref{subsec:endpoint}. Lemmas~\ref{lem:deriv-stab}--\ref{lem:area-recall} and Theorem~B are not formalised. Their formalisation would need, among other things, the univalence of the multiplier map, which is cited, not proved, in this thesis.
\end{remark}

\begin{remark}[Priority]
We have not found Theorem~B, or the chain \eqref{eq:distB-step1}--Step~3, stated in this form. Sums of the type $\sum 1/(f^n)'(c)$ are studied by Levin, and we were unable to consult that work in full. We make no claim of priority.
\end{remark}

\subsection{What the bound does and does not say}\label{subsec:distance-scope}

Theorem~B guarantees that a small critical-return residual $\lvert F_q(c)\rvert$ places $c$ near \emph{some} zero of $F_q$. It does not say which one. In particular:
\begin{enumerate}
\item the zero it finds need not be the center designated by a given internal angle;
\item the zero need not have exact period $q$: every center of period $m\mid q$ is a zero of $F_q$;
\item the bound carries no information about the size of the set of parameters $c$ for which the nearby zero also passes the satellite gate of Theorem~A.
\end{enumerate}

So Theorem~B is a \emph{localisation} statement. Identification is a separate task. To use the two together, one first isolates the zero near $c$, which needs root separation for $F_q$. One then applies the exact-period filter and the one-fiber gate of \S\ref{subsec:onefiber} to that zero. Any statement that counts ``good'' parameters must count only zeros in the disc that pass the gate. We have no area lower bound for such events, and nothing in this section supplies one.

\subsection{Where the constant is lost}\label{subsec:distance-loss}

Three estimates in the proof are crude:
\begin{itemize}
\item bounding $\lvert T_m(x)\rvert$ by $2^{2q-1}$ uniformly, instead of by $2^{2m(x)-1}$;
\item bounding the total area of the hyperbolic components of period dividing $q$ by the area of the disc of radius $2$;
\item applying Cauchy--Schwarz to a sum that the case $q=2$ in \S\ref{subsec:q2} shows to be very unevenly distributed.
\end{itemize}

The first loss is mild. The second and third are structural. A per-period weighted version of Step~3 does not change the exponent $(5q-1)/2$, because the dominant contribution comes from the centers of exact period $q$. We do not pursue the constant further. The application in Section~\ref{sec:cert} needs only an explicit, a priori bound.

\subsection{Sharpening the truncation order (future work)}\label{subsec:sharpen}

The truncation order $N$ of the certificate (\S\ref{subsec:data}) is fixed a priori in two steps. First, one chooses a rational $\sigma<1$ such that
\[
qL(1-\sigma)<d^{D},
\]

```

## 输出格式（严格）
输出两个 fenced block：

```verdict
定理A: PASS | MINOR_GAP | MAJOR_GAP | FAIL
定理B: PASS | MINOR_GAP | MAJOR_GAP | FAIL
一句总评
```

```audit
[
  {"thm":"A|B", "item":"审计项(如 Q不恒零)", "status":"VERIFIED|GAP|ERROR|NEEDS_LIT", "severity":"error|warn|info",
   "finding":"你独立复核后的结论，具体", "evidence":"推导依据/反例/所缺文献"},
  ...
]
```
只列真正需要处理的项，逐项给 finding。控制输出在 6000 tokens 内，宁可少而准。不要重写论文。
