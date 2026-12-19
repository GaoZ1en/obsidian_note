---
paper id: 2612.25311v1
title: Holographic correlators, contact terms and the pole expansion
authors:
  - E. Kiritsis
  - F. Nitti
  - J.L. Raymond
publication date: 2026-12-15T19:00:04Z
abstract: |-
  We present a method for expressing holographic momentum-space two-point functions in terms of a finite number of contact terms plus a convergent series over poles. UV divergences appear only in the contact terms, and are absorbed by the usual holographic renormalization. The series over poles is convergent, unambiguous, and scheme-independent. It gives the complete non-local part of the correlator, and can be computed independently of the contact terms. It can be easily continued to Minkowski signature and transformed to coordinate space. This method has a strong advantage over the standard one in the numerical computation of the correlator in holographic theories with a discrete spectrum. By expanding the correlator around zero-momentum we obtain an infinite number of sum rules that relate spectral data to integrals of the functions entering the background solution. We carry out this programme in the paradigmatic case of the correlation function of the topological density operator in five-dimensional (phenomenological) holographic duals of 4d Yang-Mills theory.
comments: "46 pages + appendix"
url: https://arxiv.org/abs/2612.25311v1
summary: "由正规模的边界通量重建三次减除后的轴子响应；在 global AdS₃ 的两种标量量子化之间，同一方法给出以 fast 模为极点、slow 模为零点的收敛方程。"
tags: []
---

# 哪些边界响应由正规模决定？

在四维 Yang–Mills 的五维对偶模型里，固定轴子的边界值 $\alpha$，令 $z=k^2$ 为 Euclidean 动量平方。用 $G_a$ 表示 $\log Z$ 对 $\alpha$ 的二阶导数。本文的答案是 [v1, (1.9), (4.83), (4.136)](https://arxiv.org/html/2612.25311v1#S4.E136)

$$\begin{align}
G_a(z)&=C_0+C_2^{\rm ren}z+C_4^{\rm ren}z^2+G_{\rm nl}(z),\\
G_{\rm nl}(z)&=-z^3\sum_{n=0}^\infty\frac{f_n^2}{m_n^6(z+m_n^2)},&
\langle q(k)q(-k)\rangle_E&=-\frac{G_a(z)}{N^2}.
\end{align}$$

$-m_n^2$ 是无源正规模的位置，$f_n^2$ 由归一化后的径向通量决定。每一项在 $z=-m_n^2$ 的留数仍是 $f_n^2$，但在 $z=0$ 连同前两阶导数一起为零。特别地，拓扑磁化率 $\chi=-C_0/N^2$ 不由形式上的和 $-N^{-2}\sum_n f_n^2/m_n^2$ 给出。后者发散，连符号也不对。

这里的减除点是零，所允许的局域二次项至多含四阶导数，并保持轴子平移对称性。换减除点一般会在 $G_{\rm nl}$ 和多项式之间重新分配局域项；固定边界条件时，极点、留数和非重合点关联函数不变。若让源也参与变分，局域项就进入谱方程。最后一节在 global $\mathrm{AdS}_3$ 的标量上具体算这个差别。

# 轴子的源、响应和零动量解

## Euclidean 赝标量的符号

按 (1.1), (2.19)–(2.30), (2.51)–(2.52)，

$$\begin{align}
q(x)&=\frac{1}{32\pi^2}\epsilon^{\mu\nu\rho\sigma}\operatorname{tr} F_{\mu\nu}F_{\rho\sigma},&
\theta&=N\alpha\pmod{2\pi}.
\end{align}$$

在 $\theta=0$ 附近取同一支。原文用 $e^{-iS}$、$t\to it_E$，此时 $q_L\to-iq_E$，故 $\mathrm dt\,q_L\to\mathrm dt_E\,q_E$。边界生成泛函及其二阶变分为

$$\begin{align}
Z[\alpha]&=\left\langle\exp\left(-iN\int\mathrm d^4x\,\alpha q_E\right)\right\rangle,\\
\frac{\delta^2\log Z}{\delta\alpha(x)\delta\alpha(y)}\bigg|_0
&=(-iN)^2\langle q_E(x)q_E(y)\rangle_c=G_a(x,y).
\end{align}$$

因此 $G_a$ 中正的单粒子留数和非重合点负的 $\langle qq\rangle_E$ 相容。另一方面，$-\log Z[\theta]+\log Z[0]=\frac12\operatorname{Vol}_4\chi\theta^2+O(\theta^4)$，积分时必须把原点包括在内。

## 径向边值问题

在大 $N$、两导数、探针近似下，先由 $M_p^3\int\sqrt{-g}[R-\frac12(\nabla\varphi)^2-V(\varphi)]$ 确定背景。由 (2.14), (2.32)–(2.47)，

$$\begin{align}
\mathrm ds^2&=e^{2A(r)}(\mathrm dr^2+\eta_{\mu\nu}\mathrm dx^\mu\mathrm dx^\nu),&\eta&=\operatorname{diag}(-1,1,1,1),\\
S_a&=-\frac1{2\ell^3}\int\mathrm d^4x\int_0^\infty\mathrm dr\,\mathcal Z\big[(a')^2+\partial_\mu a\partial^\mu a\big],&
\mathcal Z&=(M_p\ell)^3 e^{3A}Y(\varphi)>0.
\end{align}$$

UV 端 $e^A\sim\ell/r$、$Y\to Y_0$，故 $\mathcal Z\sim\mathcal Z_0\ell^3/r^3$，$\mathcal Z_0=(M_p\ell)^3Y_0$。§2.2 先取 $\varphi\sim\varphi_-r^{\Delta_-}$、$\Delta_-=2-\sqrt{4+m^2\ell^2}>0$ 的相关形变；§6 改用边际相关耦合。IR 端选 $V\sim-V_\infty\varphi^{1/2}e^{\sqrt{2/3}\varphi}$、$Y\sim Y_\infty e^{\sqrt6\varphi}$，用文中背景 $A\sim-\Lambda^2r^2$、$\varphi\sim\sqrt6\Lambda^2r^2$ 得 $\log\mathcal Z\sim3\Lambda^2r^2$。轴子的 IR 条件为正则且趋于零，特别排除非零常数解；(2.50) 将它与高维提升中收缩圆上的形式场联系起来。

在 UV 先截到 $r=\epsilon$，固定 $a_k(\epsilon)=\alpha_k$。取 $\int_k=\int\mathrm d^4k/(2\pi)^4$，则

$$\begin{align}
S_E&=\frac1{2\ell^3}\int_k\int_\epsilon^\infty\mathrm dr\,\mathcal Z\big[|a_k'|^2+z|a_k|^2\big],\\
\delta S_E&=\ell^{-3}\int_k\left\{\int_\epsilon^\infty\mathrm dr\,\big[-(\mathcal Za_k')'+z\mathcal Za_k\big]\delta a_{-k}
+\left[\mathcal Za_k'\delta a_{-k}\right]_\epsilon^\infty\right\}.
\end{align}$$

令 $a_k=\alpha_k\mathcal K_k$，$\mathcal K_k(\epsilon)=1$。IR 正则支的端项为零，UV 是下限，故 [§3, (3.53)–(3.59)](https://arxiv.org/html/2612.25311v1#S3.E59) 给出

$$\begin{align}
(\mathcal Z\mathcal K_k')'&=z\mathcal Z\mathcal K_k,\\
S_E^{\rm os}&=-\frac12\int_k\alpha_{-k}\alpha_k G_a^{(\epsilon)}(z),&
G_a^{(\epsilon)}(z)&=\ell^{-3}\mathcal Z(\epsilon)\mathcal K_k'(\epsilon).
\end{align}$$

最后一个正号还用到了 $\log Z=-S_E^{\rm os}$。有局域反项时应再加 $-\delta^2 S_{\rm ct}/\delta\alpha^2$。下文无上标时把截面移回 $0$，发散的系数单独保留调节。

零动量时 $\mathcal Za'=\ell^3 Q$，故 $a=\alpha+Qr^4/(4\mathcal Z_0)+\cdots$，$Q=-iN\langle q\rangle_E$。记

$$\begin{align}
I(r)&=\int_0^r\frac{\mathrm du}{\mathcal Z(u)},& J(r)&=\int_r^\infty\frac{\mathrm du}{\mathcal Z(u)},& I_\infty&=I(\infty).
\end{align}$$

由两端渐近式 $0<I_\infty<\infty$。满足两端条件的解和零动量响应为 (3.60)–(3.62)

$$\begin{align}
\mathcal K_0(r)&=\frac{J(r)}{I_\infty},& C_0&=-\frac1{\ell^3 I_\infty},&
\chi&=\frac1{N^2\ell^3 I_\infty}>0.
\end{align}$$

常数源不产生导数反项，有限的 $\alpha^2$ 反项又违反所要求的平移对称性。$C_0$ 的非零值来自 IR 边值条件；单凭轴子无质量并不能推出这个值。

# 正规模与极点留数

取加权空间 $L^2(\mathcal Z\mathrm dr)$ 中的径向算符和实正规模

$$\begin{align}
T u&=-\mathcal Z^{-1}(\mathcal Zu')',& T a_n&=m_n^2 a_n,&
\int_0^\infty\mathrm dr\,\mathcal Z a_n a_j&=\delta_{nj}.
\end{align}$$

令 $\psi_n=\sqrt{\mathcal Z}a_n$，则 §3.2 的 Schrödinger 问题是

$$\begin{align}
-\psi_n''+V_{\rm Sch}\psi_n&=m_n^2\psi_n,\\
V_{\rm Sch}&=\frac{(\sqrt{\mathcal Z})''}{\sqrt{\mathcal Z}}=\frac{\mathcal Z''}{2\mathcal Z}-\frac{(\mathcal Z')^2}{4\mathcal Z^2}
\sim\begin{cases}15/(4r^2),&r\to0,\\9\Lambda^4r^2,&r\to\infty.\end{cases}
\end{align}$$

UV 端 $\psi\sim r^{-3/2},r^{5/2}$，只留 $r^{5/2}$，即 $a_n\sim r^4$；IR 端取衰减支。两端均为 limit point，势在 IR 禁闭，谱离散。分部积分得到 $m_n^2=\int\mathrm dr\,\mathcal Z(a_n')^2$，因为 $[\mathcal Za_na_n']_0^\infty=0$；零本征值只允许常数，故 $m_0^2>0$。在 (2.43) 中代 $a=\ell^{3/2}\sum_n a_n(r)\phi_n(x)$，径向积分给出标准归一的 $-\frac12\sum_n\int\mathrm d^4x[(\partial\phi_n)^2+m_n^2\phi_n^2]$。这比 (3.71)–(3.72) 的四维场多吸收了 $\ell^{3/2}$。

[附录 A, (A.178)–(A.187)](https://arxiv.org/html/2612.25311v1#A1.E186) 中最有用的等式是

$$\begin{align}
(z+m_n^2)\int_0^\infty\mathrm dr\,\mathcal Z a_n\mathcal K_k
&=\left[\mathcal Z(a_n\mathcal K_k'-a_n'\mathcal K_k)\right]_0^\infty
=\Pi_n,\\
\Pi_n&=\lim_{r\to0}\mathcal Z a_n'.
\end{align}$$

UV 的第一项为 $O(r^2)$，第二项在下限给 $+\Pi_n$。在简单本征值处 $\mathcal K_k$ 的极部满足齐次无源条件，必为 $c_n a_n/(z+m_n^2)$。投影等式给出 $c_n=\Pi_n$，再取一次边界通量即

$$\begin{align}
f_n^2&=\ell^{-3}\Pi_n^2=\ell^{-3}\lim_{r\to0}\mathcal Z\left|\psi_n'-\frac{\mathcal Z'}{2\mathcal Z}\psi_n\right|^2.
\end{align}$$

这也正是标准四维场 $\phi_n$ 在边界响应中系数 $\ell^{-3/2}\Pi_n$ 的平方。投影积分存在并不表示 $\mathcal K_k$ 自身可在这个 Hilbert 空间中展开：它的范数含 $\int_0\mathrm dr\,r^{-3}$。

# 三次减除

## 背景积分和局域项

按 (4.89)–[(4.104)](https://arxiv.org/html/2612.25311v1#S4.E104) 写 $\mathcal K_k=\sum_{p\ge0} z^p\mathcal K_{2p}$。$p\ge1$ 时两端值为零，且 $T\mathcal K_{2p}=-\mathcal K_{2p-2}$。这里 $\mathcal K_{2p}$ 是展开系数，不是把动量取成 $2p$。用 $I,J$ 直接构造零能 Green 函数：

$$\begin{align}
D(r,u)&=\frac{I(\min(r,u))J(\max(r,u))}{I_\infty},&
[\mathcal Z\partial_rD]_{u^-}^{u^+}&=-\frac{I(u)+J(u)}{I_\infty}=-1,\\
\mathcal K_{2p}(r)&=-\int_0^\infty\mathrm du\,D(r,u)\mathcal Z(u)\mathcal K_{2p-2}(u).
\end{align}$$

这把 (4.93), (4.97) 中分别需要 IR 调节的两项合并了。对有限截面，把 $I$ 的下限改成 $\epsilon$，并在同一截面归一化 $\mathcal K_0$；由 $\mathcal Z(\epsilon)\partial_rD(\epsilon,u)=\mathcal K_0(u)$ 得

$$\begin{align}
C_{2p}^{(\epsilon)}&=-\ell^{-3}\int_\epsilon^\infty\mathrm du\,\mathcal Z\mathcal K_0\mathcal K_{2p-2},\\
C_2^{(\epsilon)}&=-\ell^{-3}\int_\epsilon^\infty\mathrm du\,\mathcal Z\mathcal K_0^2,&
C_4^{(\epsilon)}&=-\ell^{-3}\int_\epsilon^\infty\mathrm du\,\mathcal Z\mathcal K_0\mathcal K_2.
\end{align}$$

这是 (4.105)–(4.107) 的低重数积分写法。由 $\mathcal K_0=1+O(r^4)$，主导 AdS 方程给 $\mathcal K_2\sim-r^2/4$、$\mathcal K_4\sim-r^4\log r/16$。于是两项的主发散分别是 $-\mathcal Z_0/(2\epsilon^2)$ 和 $-(\mathcal Z_0/4)\log(\mu\epsilon)$。一般背景还要随 $Y, A$ 的次领阶展开减去局域修正。$p=3$ 时被积函数为 $O(r\log r)$，已可积。

§4.2 的 (4.115) 中无导数反项正比于 $4-\Delta$，对轴子 $\Delta=4$ 消失。相关形变背景下，(4.116) 给出的有限项例如

$$\begin{align}
\int_{r=\epsilon}\mathrm d^4x\sqrt\gamma\,\varphi^{2/\Delta_-}\gamma^{\mu\nu}\partial_\mu a\partial_\nu a,\qquad
\int_{r=\epsilon}\mathrm d^4x\sqrt\gamma\,(\Box_\gamma a)^2
\end{align}$$

分别平移 $C_2,C_4$。前一项的三个尺度因子为 $\epsilon^{-4}\epsilon^2\epsilon^2$。以下取重整化后的系数，省略上标。

## 从解中分离可求和的部分

§4.3, (4.118)–(4.137) 令 $\Xi_{2j}=\sqrt{\mathcal Z}\mathcal K_{2j}$。在原径向变量下等价地写

$$\begin{align}
u_z&=\mathcal K_k-\mathcal K_0-z\mathcal K_2-z^2\mathcal K_4,\\
(T+z)u_z&=-z^3\mathcal K_4,& u_z&=-z^3(T+z)^{-1}\mathcal K_4.
\end{align}$$

(4.125) 后将 $r^{1/2}$ 和 $r^{5/2}\log r$ 也称作 non-normalizable terms；按 (3.70) 的 $L^2(\mathrm dr)$ 范数这两项其实都可积。它们属于由源固定的渐近项，取边界导数后才给出发散。只要求余项平方可积与要求其边界响应已经减尽局域发散是两个不同条件。

用 $\langle u,v\rangle_{\mathcal Z}=\int\mathrm dr\,\mathcal Z\bar u v$。把附录 A 的投影式在零点逐阶匹配，或按附录 D (D.207)–(D.213) 分部积分，有

$$\begin{align}
\langle a_n,\mathcal K_0\rangle_{\mathcal Z}&=\frac{\Pi_n}{m_n^2},&
\langle a_n,\mathcal K_2\rangle_{\mathcal Z}&=-\frac{\Pi_n}{m_n^4},&
\langle a_n,\mathcal K_4\rangle_{\mathcal Z}&=\frac{\Pi_n}{m_n^6}.
\end{align}$$

只有第一式的 Wronskian 有非零端项。于是 $u_z=-z^3\sum_n a_n\Pi_n/[m_n^6(z+m_n^2)]$，再取边界通量便是 (4.136)。

**对边界极限的补充推导。** $L^2$ 收敛本身不允许逐项取边界导数。可以先把通量改成两个平方可积函数的配对。令 $v=(T+z)^{-1}\mathcal K_2$，则 $\mathcal K_4=-T^{-1}\mathcal K_2$，$Tu_z=z^3v$。由于 $v$ 在 UV 为 $O(r^4)$，它与 $\mathcal K_2$ 的边界双线性式消失；$\mathcal K_0$ 与 $u_z$ 的双线性式则留下所求通量：

$$\begin{align}
\lim_{r\to0}\mathcal Zu_z'
&=\langle\mathcal K_0,Tu_z\rangle_{\mathcal Z}
=z^3\langle\mathcal K_0,v\rangle_{\mathcal Z}\\
&=-z^3\langle\mathcal K_2,Tv\rangle_{\mathcal Z}
=-z^3\sum_n\frac{m_n^2}{m_n^2+z}|\langle a_n,\mathcal K_2\rangle_{\mathcal Z}|^2.
\end{align}$$

前两处涉及 $\mathcal K_0$ 的配对按收敛的广义积分理解。对避开极点的紧集，$m_n^2/(m_n^2+z)$ 一致有界，且 $\sum_n|\langle a_n,\mathcal K_2\rangle|^2=\|\mathcal K_2\|^2_{\mathcal Z}<\infty$。这给出局部一致绝对收敛，不需先知道 WKB 渐近式。

附录 C (C.198)–(C.201) 从 $[G_a(z)-C_0-zC_2]/z^2$ 作 Mittag-Leffler 展开。只知道 Euclidean 正实轴的大动量行为并不足以控制绕开无限多个极点的复平面大围道；上述自伴算符推导不需要把正实轴估计提升成这样的界。

# 谱矩、短距离行为与数值截断

## 零动量展开

在 $|z|<m_0^2$ 内展开分母，得到 [(4.109)–(4.111)](https://arxiv.org/html/2612.25311v1#S4.E110)

$$\begin{align}
C_{2p}&=(-1)^p\sum_n\frac{f_n^2}{m_n^{2p+2}},\qquad p\ge3,\\
C_6&=-\ell^{-3}\int_0^\infty\mathrm dr\,\mathcal Z\mathcal K_2^2=-\sum_n\frac{f_n^2}{m_n^8}.
\end{align}$$

第二行的单积分可由上节的配对在 $z=0$ 直接得到，也可在 $\int\mathcal Z\mathcal K_0\mathcal K_4$ 中用 $\mathcal K_0=-T\mathcal K_2$ 把 $T$ 移到 $\mathcal K_4$ 上。这替代了 (4.108) 的多重积分。若数值上只知前 $L$ 个模，定义

$$\begin{align}
D_L&=-C_6-\sum_{n<L}\frac{f_n^2}{m_n^8}.
\end{align}$$

对精确谱数据 $D_L\ge0$，而且 $z\ge0$ 时由 $0<m_n^2/(m_n^2+z)\le1$ 得

$$\begin{align}
0\le G_{\rm nl}^{(L)}(z)-G_{\rm nl}(z)\le z^3 D_L.
\end{align}$$

这给出用背景解检验谱截断的绝对误差界，不必假定已经进入大 $n$ 区域。

四维有 $\partial_k^2 (k^2)^j=4j(j+1)(k^2)^{j-1}$。依 (3.53) 的 Fourier 约定，以 $(-\partial_k^2)^p$ 作用后在 $k=0$ 取值，得到 (4.86)–(4.88), (4.146)–(4.149)

$$\begin{align}
\int\mathrm d^4x\,(x^2)^p\langle q(x)q(0)\rangle_E
&=\frac{(-1)^{p+1}4^p p!(p+1)!}{N^2}C_{2p}.
\end{align}$$

$p=0,1,2$ 时依次是 $-C_0/N^2,8C_2/N^2,-192C_4/N^2$。$p=3$ 才得到第一条有限谱和 $-9216\sum_n f_n^2/(N^2m_n^8)$。

## 大量子数和 UV 对照

按附录 E (E.218)–(E.228)，大 $n$ 时两转折点约在 $\sqrt{15}/(2m_n)$ 与 $m_n/(3\Lambda^2)$。主阶有

$$\begin{align}
\int_{r_1}^{r_2}\frac{\mathrm dr}{\sqrt{m_n^2-V_{\rm Sch}}}
&\simeq\frac1{3\Lambda^2}\int_0^1\frac{\mathrm dx}{\sqrt{1-x^2}}=\frac\pi{6\Lambda^2},&
\frac{\mathrm d m_n^2}{\mathrm dn}&\simeq 12\Lambda^2.
\end{align}$$

把 WKB 余弦平方平均为 $1/2$，振幅常数为 $c_\psi\simeq\sqrt{12/\pi}\Lambda$。在 $m_n^{-1}\ll r\ll\Lambda^{-1}$ 匹配 $c_{\rm uv}\sqrt r J_2(m_nr)$，得 $|c_{\rm uv}|\simeq\sqrt{\pi/2}c_\psi$。保留 (E.227)–(E.228) 量级估计中略去的数值因子，$J_2(x)\sim x^2/8$ 及 (4.137) 给出

$$\begin{align}
|\psi_n|&\sim\frac{|c_{\rm uv}|m_n^2}8 r^{5/2},&
f_n^2&\simeq\frac{\mathcal Z_0}4|c_{\rm uv}|^2m_n^4\simeq\frac32\mathcal Z_0\Lambda^2m_n^4.
\end{align}$$

因此在 $s=m_n^2$ 上粗粒化后的谱密度为 $f_n^2/(\mathrm ds/\mathrm dn)\simeq (\mathcal Z_0/8)s^2$。未经减除的单项为 $O(n)$，减去常数和一次项后仍有 $O(n^{-1})$，再减去二次项才是 $O(n^{-2})$。若 $a=\mathcal Z_0/8$、$s_*$ 是高能尾的起点，

$$\begin{align}
-z^3\int_{s_*}^\infty\frac{a\,\mathrm ds}{s(s+z)}=-az^2\log(1+z/s_*).
\end{align}$$

这既给出 (6.171) 的尾估计，也与 [附录 B, (B.189)–(B.197)](https://arxiv.org/html/2612.25311v1#A2.E197) 一致：UV 解正比于 $r^2[K_2(kr)+c(k)I_2(kr)]$，在 $\epsilon$ 归一化。由 $K_2(x)=2/x^2-1/2-x^2\log(x/2)/8+O(x^2)$，通量含 $-\mathcal Z_0 z^2\log(z/\mu^2)/8$。Euclidean $z>0$ 时径向方程排除正极大、负极小，$0<\mathcal K_k<1$，故在 UV 的 Bessel 近似内增长的 $I_2$ 支在大 $k$ 受到抑制。固定任意有限模数再令 $z\to\infty$，$G_{\rm nl}^{(L)}/z^2$ 则只趋于常数。

## 位置空间与实时间

由 §5 (5.151)–(5.165)，令 $D_m(x)=mK_1(m|x|)/(4\pi^2|x|)$，满足 $(-\Box+m^2)D_m=\delta^{(4)}$。作为分布，

$$\begin{align}
G_a(x)&=(C_0-C_2\Box+C_4\Box^2)\delta^{(4)}(x)
+\Box^3\sum_n\frac{f_n^2}{m_n^6}D_{m_n}(x).
\end{align}$$

由于 $D_m\ge0$ 且 $\int D_m=1/m^2$，求导前的和在 $L^1$ 中收敛，范数为 $-C_6$。对次数低于六的多项式，六阶导数给零，故这个分布项不贡献前三个径向矩。只有在 $x\ne0$ 才可令 $\Box D_m=m^2D_m$，得到 $G_a(x)=\sum_n f_n^2 D_{m_n}(x)$。用上面的连续近似，$y=\sqrt s|x|$，

$$\begin{align}
G_a(x)&\sim\frac{a}{2\pi^2|x|^8}\int_0^\infty\mathrm dy\,y^6K_1(y)
=\frac{192a}{\pi^2|x|^8}.
\end{align}$$

此处积分为 $2^5\Gamma(4)\Gamma(3)=384$，与 (6.174), (F.253)–(F.254) 相符。任意有限和在更短距离只能给出 $|x|^{-2}$。

空间积分 $G(\tau)=-N^2\int\mathrm d^3x\langle q(\vec x,\tau)q(0)\rangle_E$ 在 $\tau\ne0$ 时为 $\sum_n f_n^2 e^{-m_n|\tau|}/(2m_n)$。禁闭相中对时间作周期镜像求和，$0<\tau<\beta$ 时

$$\begin{align}
G_\beta(\tau)&=\sum_n\frac{f_n^2}{2m_n}\frac{e^{-m_n\tau}+e^{-m_n(\beta-\tau)}}{1-e^{-\beta m_n}}.
\end{align}$$

在周期端点应恢复 (5.164) 的分布导数和周期接触项。按 (1.13) 与 (4.143) 后的处方，延迟边界值取 $z=|\vec k|^2-(\omega+i0)^2$，Feynman 分母取 $k^2+m_n^2-i0$。这里用的是稳定粒子的离散谱；不能直接把黑洞背景的耗散准正规模代入同一正谱和。

## §6 的检验和附录 F 的无隙情形

(6.166)–(6.168) 取 $\lambda=e^{\sqrt{3/8}\varphi}$，$Y=Y_0(1+c_a\lambda^4)$，

$$\begin{align}
V&=-\frac{12}{\ell^2}\left[1+\lambda+V_1\lambda^{4/3}\sqrt{\log(1+V_2\lambda^{4/3}+V_3\lambda^2)}\right].
\end{align}$$

作者在同一 UV 截面上直接算通量并减去前三项，与先解 $200$ 个正规模、再用最后 $20$ 个拟合 $m_n^2,f_n$ 的线性尾作比较。图 1–3 取 $\mathcal Z_0=M_p\ell=1$、以 $m_0$ 为单位；图 3–6 标的 $k\lesssim m_{N_{\max}}/5$、$|x|,|\tau|\gtrsim5/m_{N_{\max}}$ 是经验范围。作者报告 [(6.177)](https://arxiv.org/html/2612.25311v1#S6.E177) 背景积分与前 100 模分别给 $m_0^2 C_6=-0.1590,-0.1568$；尾部外推到无穷后相对误差约 $0.05\%$。这些是原文数值，未独立重算该 IHQCD 背景。

若谱延伸到 $s=0$，即使 UV 幂次不变，零点也未必可作 Taylor 展开。[附录 F, (F.229)–(F.251)](https://arxiv.org/html/2612.25311v1#A6.E231) 改在 $b=m_{\rm IR}^2>0$ 减除。对 $1/(s+z)$ 在 $b$ 展开到二次，保留精确余项：

$$\begin{align}
G_{\rm nl}(z;b)&=-(z-b)^3\int_0^\infty\frac{\rho(s)\,\mathrm ds}{(s+b)^3(s+z)}.
\end{align}$$

$b$ 不是给谱加质量；其依赖由前三项补偿。例如 $\rho(s)=cs^2$，直接以 $s\le L^2$ 截断可得 $c[L^4/2-zL^2+z^2\log((L^2+z)/z)]$。减去多项式发散后余 $-cz^2\log(z/\mu^2)$，没有有限的零点二阶导数。不能把有隙模型的 $C_6$ 求和规则照搬过来。

# 应用：从 global AdS₃ 的 fast 模求 slow 谱

以下是把 §4 的构造用于本地 `Articles/Quantization in AdS/scalar/Scalar mode expansions and boundary conditions.md` 的独立计算，不是本文的 IHQCD 结论。采用 `scalar/Slow representatives and Galerkin convergence.md` 的径向变量和 `perturbation/formalism.md` 的 $\omega=\delta\theta$。此处 $r\to\infty$ 才是 UV，AdS 半径置一，$\ell=|m|$ 表示角动量。

## 边界响应与两套谱

选单位归一的实角谐波，$0<\Delta<1$，$\nu=1-\Delta$。固定背景与离壳作用量为

$$\begin{align}
\mathrm ds^2&=-(1+r^2)\mathrm dt^2+\frac{\mathrm dr^2}{1+r^2}+r^2\mathrm d\phi^2,\\
S_R&=-\frac12\int_{r\le R}\mathrm d^3x\sqrt{-g}\left[(\nabla\Phi)^2+\Delta(\Delta-2)\Phi^2\right]
-\frac\Delta2\int_{r=R}\mathrm d^2x\sqrt{-\gamma}\,\Phi^2.
\end{align}$$

令 $u(t,r)$ 为径向系数，$p=r(1+r^2)$，$w=r/(1+r^2)$，$V_m=m^2/r+\Delta(\Delta-2)r$。中心正则，取余项有额外正幂衰减且可逐项求导的 $u=\alpha r^{-\Delta}+\beta r^{\Delta-2}+o(r^{\Delta-2})$。作用量中的径向动能与质量项合计的主发散在 $S_R$ 的时间被积函数中为 $+\frac\Delta2 R^{2-2\Delta}\alpha^2$，由边界项抵消；两支交叉的 $r^{-1}$ 项因 $(-\Delta)(\Delta-2)+\Delta(\Delta-2)=0$ 消失。变分给出

$$\begin{align}
\delta S_R&=\int\mathrm dt\int_0^R\mathrm dr\,[-w\ddot u+(pu')'-V_m u]\delta u
+\left[\int_0^R\mathrm dr\,w\dot u\,\delta u\right]_{t_i}^{t_f}\\
&\quad-\int\mathrm dt\,[pu'+\Delta R\sqrt{1+R^2}\,u]_{r=R}\delta u(R),\\
\delta S|_\Gamma&=2\nu\int\mathrm dt\,\beta\delta\alpha,&
\omega_\Sigma&=\int_0^\infty\mathrm dr\,w\,\delta\dot u\wedge\delta u.
\end{align}$$

边界拉氏量不含切向导数，角点势为零。固定 $\alpha$ 或取 $\beta=0$ 均令侧边界变分与通量 $2\nu\delta\beta\wedge\delta\alpha$ 消失。对频率 $\omega>0$，$i\omega_\Sigma[u e^{-i\omega t},\bar u e^{i\omega t}]=2\omega\int w|u|^2\mathrm dr$；以下径向模只按 $w$ 归一化，正频模还需除以 $\sqrt{2\omega}$。

取 $\lambda=\omega^2$，令 $u_\lambda$ 为中心正则、$\alpha=1$ 的 $-(pu')'+V_m u=\lambda wu$ 解，定义 $B(\lambda)=2\nu\beta[u_\lambda]$。这与前文 $z$ 的符号相反。令 $e_n$ 是 $\alpha=0$ 的单位 fast 模，$\lambda_n=(\ell+2-\Delta+2n)^2$，$b_n=2\nu\beta[e_n]$。两次 Green 恒等式分别给出

$$\begin{align}
(\lambda-\lambda_n)\langle e_n,u_\lambda\rangle_w
&=[p(u_\lambda e_n'-e_nu_\lambda')]_0^\infty=-b_n,\\
(\lambda-\lambda_*)\langle u_{\lambda_*},u_\lambda\rangle_w
&=B(\lambda)-B(\lambda_*).
\end{align}$$

取实 $\lambda_*=(\ell+\Delta)^2$，此时 $u_{\lambda_*}=s_\ell=r^\ell(1+r^2)^{-(\ell+\Delta)/2}$ 且 $B(\lambda_*)=0$。与五维轴子不同，慢支在 $L^2(w\mathrm dr)$ 中，故可直接用 fast 基的 Parseval 等式：

$$\begin{align}
B(\lambda)&=(\lambda-\lambda_*)\sum_{n\ge0}\frac{b_n^2}{(\lambda_n-\lambda_*)(\lambda_n-\lambda)},\\
B'(\lambda_*)&=\sum_{n\ge0}\frac{b_n^2}{(\lambda_n-\lambda_*)^2}
=\int_0^\infty\mathrm dr\,w s_\ell^2=\frac12\mathrm B(\Delta,\ell+1).
\end{align}$$

$B$ 的极点是标准量子化频率平方，零点是另一量子化的频率平方。后一组可由 $s_\ell P_j^{(\Delta-1,\ell)}((r^2-1)/(r^2+1))$ 代回径向方程得 $(\ell+\Delta+2j)^2$。若另加 $-\frac\kappa2\int\mathrm dt\,\alpha^2$，固定源时仅平移响应；自由变分时则应解 $B(\lambda)=\kappa$，极点表本身不变却不足以确定新谱。

## 多减一次与有限模 Schur 补

未归一的 fast 模为 $f_{n\ell}=r^\ell(1+r^2)^{-(\ell+2-\Delta)/2}P_n^{(1-\Delta,\ell)}((r^2-1)/(r^2+1))$。用 Jacobi 正交关系及 $P_n^{(1-\Delta,\ell)}(1)$ 可取

$$\begin{align}
G_{nn}&=\frac{(n+1)_\ell}{2(n+2-\Delta)_\ell(2n+2+\ell-\Delta)},&
b_n&=\frac{2\nu(2-\Delta)_n}{n!\sqrt{G_{nn}}},&
d_n&=\frac{b_n^2}{(\lambda_n-\lambda_*)^2}.
\end{align}$$

记 $h=\lambda-\lambda_*$。对上式再减一次，用已知的 $B'(\lambda_*)$ 替换一次项，得到

$$\begin{align}
B(\lambda)&=h\left[\tfrac12\mathrm B(\Delta,\ell+1)+h\sum_n\frac{d_n}{\lambda_n-\lambda}\right].
\end{align}$$

这正好对应在 $\{s_\ell,e_0,\ldots,e_{L-1}\}$ 上先做离壳截断。由 $s_\ell$ 的方程及 $\beta[s_\ell]=0$，$K_{si}=\lambda_*G_{si}$；另有 $G_{sn}^2=d_n$。消去 $K-\lambda G$ 的 fast 对角块后剩 $-hG_{ss}-h^2\sum_{n<L}d_n/(\lambda_n-\lambda)$。因此有限维变分问题保留的是精确的 $G_{ss}$，而非截断的 $\sum_{n<L}d_n$。

下表为本笔记独立数值检验。取 $\Delta=3/5,\ell=0$，在 $1.4<\omega<3.4$ 内求 $t+(\omega^2-0.36)\sum_{n<L}d_n/(\lambda_n-\omega^2)=0$，从 $2.6$ 起迭代，工作精度 35 位。目标是第一激发态 $\omega=2.6$。

| fast 模数 $L$ | 一次减除，$t=\sum_{n<L}d_n$ | 再减一次，$t=5/6$ |
|---:|---:|---:|
| 4 | 2.671831302 | 2.602461835 |
| 16 | 2.613829065 | 2.600031626 |
| 64 | 2.602644457 | 2.600000385 |
| 256 | 2.600502372 | 2.600000005 |

固定角动量时 $d_n=O(n^{-1-2\Delta})$，保留精确斜率后尾项多一个 $1/(\lambda_n-\lambda)=O(n^{-2})$。故在远离极点的固定紧区间内，截断误差从 $O(L^{-2\Delta})$ 降至 $O(L^{-2-2\Delta})$。由同一 Green 恒等式 $B'(\lambda)=\|u_\lambda\|_w^2>0$，固定简单零点也有相应的误差阶。这里选了恰好是最低 slow 模的代表；一般 slow 代表的有限矩阵并不与此式相同。
