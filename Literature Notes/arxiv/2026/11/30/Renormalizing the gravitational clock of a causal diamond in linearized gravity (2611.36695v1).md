---
paper id: 2611.36695v1
title: "Renormalizing the gravitational clock of a causal diamond in linearized gravity"
authors:
  - "A. M. Silva"
publication date: 2026-11-26T22:28:53Z
abstract: |-
  在 Minkowski 真空表示中，单锥聚焦的裸真空项发散，正规序后仍无下界；对顶点时间作紧支撑采样则给出二阶时钟的量子不等式、自伴实现和面积上限。指数时钟的真空矩仍然发散。
comments: "14 pages"
url: https://arxiv.org/abs/2611.36695v1
summary: "为双零锥量子化区分可重整化的二阶时钟、形式指数时钟与尚未证明的态数上界。"
tags: []
---

**结论。** 经典剪切平方给因果钻石的时钟下界，不能直接搬到无截断 Fock 空间：不减真空项读数趋于无穷，单锥 Wick 减法又会丢掉任何统一下界。§4–5 的修复是把顶点时间作为额外采样方向，得到 $T_b\ge L(b-a/b)$，而不是证明指数算符存在。适合和 11 月 26 日刊 Chandrasekaran 的因果钻石量子化对读，尤其是“限制时钟谱”和“限制自由度”之间的差别。

## 正则顶点的 Sachs 核与切向 UV

令 $b$ 为圆对称参考钻石的面积半径，$A=4\pi b^2$；$r$ 是背景仿射径向参数，$\epsilon b$ 是 cap，$v=r_{\rm end}/b\in[\epsilon,1]$，$L=1-\epsilon$。四维平直时空，$\ell_P^2=G\hbar$；生成线 $x=(\tau+r,r\mathbf n)$，$k=(1,\mathbf n)$，$E_A$ 是正交屏幕标架。Sachs 线性方程 $(r^2\sigma_{AB})'=-r^2 C^{(1)}_{AkBk}$，正则顶点使积分常数为零。这会把 cap 上的剪切也固定为 $[0,\epsilon b]$ 内曲率的积分，不是原 capped phase space 的独立角点初值。经典聚焦 $\Xi_{v,\mathbf n}=\frac12\int_{\epsilon b}^{vb}r\sigma_{AB}\sigma_{AB}dr$，时钟 $b\int_\epsilon^1dv\int d\Omega_{\mathbf n}\,e^{\Xi}/4\pi$；$\Xi=O(h^2)$，所以本文的一致二阶时钟只留 $1+\Xi$，不能将 $\Xi^2/2$ 从其它四阶效应中单独升级为非线性结论。

§2 的横向无迹平面波幅带 $\sqrt{16\pi G\hbar}/\sqrt{2\omega(2\pi)^3}$，$\omega=|p|$，偏振 $e^\lambda:e^{\lambda'}=2\delta_{\lambda\lambda'}$。设 $q=\omega-p\cdot\mathbf n$，$V_A=q E_A+(p\cdot E_A)\mathbf n$，则原文线性 Weyl 振幅 $R^\lambda_{AB}=V_A^iV_B^j e^\lambda_{ij}/2$，剪切幅 $S^\lambda_{AB}=-rH(qr)R^\lambda_{AB}$，$H(z)=\int_0^1u^2e^{-izu}du$。取 $\widehat p$ 在 $E_1,\mathbf n$ 平面，横向单位轴 $u=\cos\theta E_1-\sin\theta\mathbf n$ 和 $E_2$，则 $V_1\cdot u=q\cos\theta-\omega\sin^2\theta=-q$，$V_2\cdot E_2=q$。用 $e^+=u^2-E_2^2$ 和 $e^\times=u\otimes E_2+E_2\otimes u$，每个偏振贡献 $q^4/2$，合为 $q^4$。$H(0)=1/3$，分部积分得 $H=e^{-iz}(i/z+2/z^2-2i/z^3)+2i/z^3$；$|zH|\le 1+\int_0^1 2u\,du=2$，所以 $\sum|S|^2\le4q^2$。

把 $d^3p/\omega=\omega\,d\omega\,d\Omega_p$ 用 $d\cos\theta=-dq/\omega$ 换元，真空剪切协方差的时间谱为

$$\rho_r(\omega)=\frac{2\ell_P^2}{\pi r^3}J(2\omega r),\quad J(Z)=\int_0^Z z^4|H(z)|^2dz.$$

$J\le 4Z^3/3$ 且首项 $Z^3/3$，故 $\rho_r\le(64/3\pi)\ell_P^2\omega^3$（一致于 $r,\mathbf n$），大 $\omega r$ 的首项是其四分之一。取 $|p|\le\Lambda$，在 $\epsilon>0$、$\Lambda\epsilon b\gg1$ 下，未减真空项的累计聚焦增量为 $\ell_P^2\Lambda^4 b^2(v^2-\epsilon^2)/(3\pi)$；时间采样不消去平移不变的真空常数。§3 的“全部低读数消失”是先固定时间 sampler，再移除 cutoff，利用正规序部分有一致下界。

另一个问题在 Wick 减法后依旧存在。固定一个生成线，$d^3p/(2\omega)=d\omega dq d\phi/2$；固定 $q>0$ 让 $\omega\to\infty$，入射角 $\theta\sim\sqrt{2q/\omega}$，沿锥径向的相位与 $S$ 不随能量衰减。取归一化包络 $\chi_\Omega(\omega)=\Omega^{-1/2}\chi(\omega/\Omega)$，真空和两粒子态之间的 pair 元素 $k$ 与两粒子 number 元素 $n$ 都因两个 $\int\chi_\Omega d\omega$ 因子正比于 $\Omega$。$\begin{pmatrix}0&k\\\bar k&n\end{pmatrix}$ 的最小值 $n/2-\sqrt{n^2/4+|k|^2}$ 在 $k/\Omega\ne0$ 时为 $-O(\Omega)$。附录 A 对角平均的关键是 $O(\Omega)$ 个互不相交的动量 cell，每个角宽 $O(\Omega^{-1/2})$；每个 cell 的角平均贡献在极限下是非零常量，跨 cell 的交叉二次元因各 cell 粒数偶性消失。远角积分靠两次分部积分控制；pair 对角非零通过 Abel 积分 $\int_0^\infty z^4H(z)^2dz=-5i/4$（按文中的 Abel/径向平滑规则），不是 $\int z^4|H|^2$。

## 顶点时间采样给什么下界？

取实 $g\in C_0^\infty(\mathbb R)$、$\int g^2=1$，$0\le f_v\le 1$ 支撑于 $[\epsilon b,b]$。先用 Minkowski 真空 Wick 减法，再令 $:Q_{v,\mathbf n}[g]:=\tfrac12\int r f_v\,dr\int g^2:\sigma^2:\,d\tau$。在 null 坐标 $x^+=\tau+2r$、$x^-=\tau$，$(r,\tau)$ 是两个独立采样方向。频域上 $\widehat{g^2}(\omega+\omega')$ 令 pair 核 Hilbert–Schmidt，number 核有差频 $\widehat{g^2}(\omega-\omega')$，仍非有界算符。对 $O_\alpha=\int d\tau\,g(\tau)e^{i\alpha\tau}\sigma(\tau)$，附录 B 写二次型为正项 $O_\alpha^*O_\alpha$ 减去真空期望。取 $\alpha\ge0$，Fourier 约定 $\widehat g(\nu)=\int e^{i\nu\tau}g(\tau)d\tau$，由谱界依次得到

$$\begin{aligned}
\int g^2:\sigma^2:d\tau &\ge-\frac1\pi\int_0^\infty d\alpha\int_0^\infty d\omega\,\rho_r(\omega)|\widehat g(\omega+\alpha)|^2\\
&\ge-\frac{16}{3\pi^2}\ell_P^2\int_0^\infty\nu^4|\widehat g(\nu)|^2d\nu
=-\frac{16}{3\pi}\ell_P^2\|g''\|_2^2.
\end{aligned}$$

内层 $\int_0^\nu\omega^3d\omega=\nu^4/4$，末行用实 $g$ 的双侧 Plancherel 除以 2。径向积分再乘至多 $b^2(1-\epsilon^2)/4$。取 $g_\delta(\tau)=\delta^{-1/2}g_0(\tau/\delta)$，$\delta=\eta b$、$g_0$ 归一化实偶且支撑 $[-1,1]$，便有 $Q\ge-a/b^2$，$a=4(1-\epsilon^2)\ell_P^2\|g_0''\|_2^2/(3\pi\eta^4)$。这不是 renormalization-group 不变量；缩小时间分辨率会以 $\eta^{-4}$ 放大代价。

从有限粒子光滑紧动量域开始，$T_b=Lb+b\int dv\,d\Omega/(4\pi):Q:$ 是对称半有界的；§5 和附录 B 取 Friedrichs 扩张，得真空期望 $Lb$，紧动量相干态期望为经典的采样值（Weyl 平移后线性项真空为零）。在 $b$ 的直积分中由共同稠密测试集的 form resolvent 得可测性，$T$ 与乘法 $A$ 强对易。对 $P_\ell=1_{(-\infty,\ell]}(T)$，纤维 $b>\frac12(\ell/L+\sqrt{(\ell/L)^2+4a})$ 无谱，于是 $P_\ell A P_\ell\le A_{\max} P_\ell$，$A_{\max}=4\pi\ell^2/L^2+8\pi a+O(a^2L^2/\ell^2)$。反向，$Lb<\ell$ 时真空均值保证纤维投影非零；直积分还要求这些半径有正测度。中间带未知，cap 不是已达到的最大值，投影也不等于有限秩。适用的小修正区是 $b\gg\sqrt a$；更小的 $b$ 上这个二阶下界并不排除负读数。

## 局域性与指数矩是两件事

$g_0$ 紧支撑令所有被采样的光线段落在紧集合 $K_b$ 内。附录 C 把 $T_b$ 的闭 form（加有限常数）写为 $\int\|O_\zeta\psi\|^2d\mu$；线性场由光滑化后的线性化曲率得到，故局域代数的 commutant 保持该 form。作者用粒子数与能量截断辨认此 form 的关联算符就是 Friedrichs 扩张；于是谱投影属于包含 $K_b$ 的双锥局域代数。Reeh–Schlieder 循环性给 $\mathrm{Ran}P=\overline{\{X'P\Omega:X'\in\mathcal M(O_b)'\}}$，其中仅用因果补的代数就已经稠密；分离性保证非零 $P$ 时 $P\Omega\ne0$。这是闭线性生成结论，不是局部操作能无条件制备任意态，也不是态数有限。

§6 的反证：若 $\Omega\in D(e^{tQ})$，半有界性令其为解析向量，且 $Q$ 每次最多改两粒子，推出 $e^{sQ}\Omega$ 有粒子数矩（$0<s<t$）。与对置 wedge 的 Weyl 算符通勤，把 $e^{sQ}$ 的一粒子作用估计为 Tomita 图范数，$\Delta=e^{2\pi K}$。设 $J$ 是一粒子嵌入，$X=e^{2s(Q+c)}\ge1$，$U$ 是压缩 form；由 resolvent 压缩不等式积分得 $J^*\log XJ\le\log U$，再以 $U\lesssim1+\Delta$ 得 $A_{\rm num}\le c_0+c_1|K|$。但能量 $\Lambda$、$q\sim\gamma\Lambda$ 的固定宽度包有 $S=-iqe^{-iqr}+O(1)$，附录给 $\langle A_{\rm num}\rangle\gtrsim\ell_P^2\Lambda^2$，boost 一阶微分算符只给 $\|K\psi_\Lambda\|=O(\Lambda)$，矛盾。Weyl 平移只加线性场及常数，故作者也排除相干态的有限指数读数。没有证明任意状态均不在指数 form 域；这些超高频反例也是自由场外推，不是非线性 QG 预言。

Verified: Mathematica 用两显式 TT 偏振核对 $\sum|R|^2=q^4$、Sachs 响应原函数和 $z=0$ 极限、附录 A 的 Abel 化简（将单位方形按两三角形拆开）、频率积分及面积修正 $8\pi a$；采样常数由上式独立追踪并对照 PDF 第 5 页。Assumptions: 4D Minkowski 自由 graviton、正则顶点、圆面积纤维、紧时间采样、二阶近似。Not verified: 未独立证明附录 C 的 form core 与模块域估计；非圆/非线性拼接、独立 cap 数据与完整指数的稠密定义域均不可由本文推出。
