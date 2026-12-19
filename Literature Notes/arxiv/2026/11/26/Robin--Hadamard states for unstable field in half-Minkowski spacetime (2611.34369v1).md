---
paper id: 2611.34369v1
title: Robin--Hadamard states for unstable field in half-Minkowski spacetime
authors: [Bruno S. Felipe, João P. M. Pitelli, Claudio Dappiaggi]
publication date: 2026-11-25T13:33
abstract: |-
  For attractive Robin data the scalar field has a band of unstable boundary-localized modes. Positive Cauchy covariances complete the CCR but are not stationary. The smooth completion leaves direct and reflected singularities, including a Robin logarithm, unchanged within the constructed family.
comments: "14 pages, 0 figures"
url: https://arxiv.org/abs/2611.34369v1
summary: "完整辛空间、正态和静态真空不是同一要求；半空间 Robin 负谱给出可显式计算的反例。"
tags: []
---

**对 AdS 模展开最有用的是一个前置检验：边界无辛通量不保证存在完备的正频基。** 在这个半空间，删掉不稳定模，留下的两点函数仍是正的、静态的，但不再量子化原来的场；补回它们，正性与 CCR 可以同时成立，失去的是平稳性。以下式号均指 [v1](https://arxiv.org/html/2611.34369v1)。

## Robin 条件先改变 Hamiltonian，再改变谱（§II）

在 $3+1$ 维半 Minkowski 空间 $z\ge0$ 上取实无质量场，$\pi=\dot\phi$，$\partial_z$ 是**向内**法向，$(\partial_z+\beta)\phi|_0=0,\ \beta>0$。能量不是单独的体积分：
$$H=\tfrac12\int_{z>0}(\pi^2+|\nabla\phi|^2)\,d^3x-\tfrac\beta2\int_{z=0}\phi^2\,d^2x .$$
波动方程给 $\dot H_{\rm bulk}=-\int_{z=0}\dot\phi\partial_z\phi$，恰与边界势导数相消。KG 辛流的法向分量含 $f\partial_z g-g\partial_z f$，同一实 Robin 条件使之为零。前者是能量守恒，后者是配对不依赖切片；两者都没有要求能量正定。

在半轴 $H^2$ Robin 定义域，$A_\beta=-\partial_z^2$ 的二次型等于 $\|f'+\beta f\|^2-\beta^2\|f\|^2$。饱和下界者为 $\psi_b=\sqrt{2\beta}\,e^{-\beta z}$。连续谱则是
$$\rho_q(z)=\sqrt{2/\pi}\,{q\cos(qz)-\beta\sin(qz)\over\sqrt{q^2+\beta^2}},\quad q>0.$$
这里的归一化是 $dq$ 而非 $d(q^2)$；Mathematica 积分核对了 $\|\psi_b\|=1,\ \langle\rho_q,\psi_b\rangle=0$ 及 Robin 边值。自伴谱分解 (19) 的恒等核为 $\int dq\,\rho_q(z)\rho_q(z')+\psi_b(z)\psi_b(z')$。沿边界 Fourier 变换后，连续支频率为 $\sqrt{k^2+q^2}$；束缚支的频率平方为 $k^2-\beta^2$。**束缚不等于不稳定**：$k>\beta$ 仍有正频模。$k<\beta$ 时令 $\gamma=\sqrt{\beta^2-k^2}$；归一化时间因子 $e^{\mp\gamma t}/\sqrt{2\gamma}$ 各自的 KG 范数为零，但交叉配对不为零。它们是共轭的相空间方向，不是规范零模。

## 等时对易子确切少了什么（§III.1）

约定 $W-W^T=iE$，$\partial_{t'}E|_{t=t'}=\delta^3$。每个稳定方向的时间核是 $-\sin(\omega(t-t'))/\omega$；不稳定方向解同样的 Cauchy 问题给 $-\sinh(\gamma(t-t'))/\gamma$。两者对 $t'$ 求导的等时值都是 $1$。若只取稳定真空两点函数，等时核就少了
$$\psi_b(z)\psi_b(z')\!\int_{k<\beta}\!\frac{d^2k}{(2\pi)^2}e^{i\mathbf k\cdot(\mathbf x_\perp-\mathbf x'_\perp)}=\psi_b(z)\psi_b(z')\frac{\beta J_1(\beta r)}{2\pi r}.$$
这里 $r=|\mathbf x_\perp-\mathbf x'_\perp|$；径向 Bessel 积分已复算，$r=0$ 的连续极限为 $\beta^2/(4\pi)$。漏掉的投影是光滑的，因此**仅看 UV 奇性查不出这个 CCR 错误**。

## 不引入虚频湮灭算符：直接传播 Cauchy 协方差

在 $k<\beta$ 的每个 Fourier 对上（实场配对 $\pm\mathbf k$），初始 $(\phi,\pi)$ 的非对称协方差写作
$$\Gamma_k=\begin{pmatrix}A_k&B_k+i/2\\B_k-i/2&C_k\end{pmatrix},\quad h(t)=\binom{\cosh\gamma t}{\sinh(\gamma t)/\gamma},\quad w_k(t,t')=h(t)^T\Gamma_k h(t').$$
固定的虚部提供 CCR，自由的实部给态。主子式要求 $A,C\ge0,\ AC-B^2\ge1/4$。作者要求实偶可测的 $A,B,C$ 对圆盘测度 $d^2k$ 可积。将测试函数按 $\psi_b h(t)e^{-i\mathbf k\cdot\mathbf x_\perp}$ 积分成二分量 $F_f$，则时空正性归结为 $\int F_f^\dagger\Gamma_k F_f\,d^2k/(2\pi)^2\ge0$。同时 $\sinh(\gamma t)/\gamma\to t$；有界动量、有限时间区间上任意阶导数都由可积协方差控制，故不稳定核光滑直至边界。这不是大时间一致界。

把上述 $h$ 及其导数作为两行排列成 $T$，复算给 $\det T=1$、$(w_k-w_k^T)/i=-\sinh(\gamma(t-t'))/\gamma$。若要求平稳，实对称协方差 $V=\Re\Gamma$ 须满足 $KV+VK^T=0$，其中 $K=\left(\begin{smallmatrix}0&1\\\gamma^2&0\end{smallmatrix}\right)$。对角元给 $B=0$，非对角元给 $C=-\gamma^2 A$，与正性冲突。另一方面直接求导给 $(\partial_t\partial_{t'}-\gamma^2)w_k|_{t'=t}=C-\gamma^2 A$；因此每单位切向面积的不稳定能量是这重积分的一半，守恒但无下界（取 $A=a,C=1/(4a),B=0$ 再令 $a\to\infty$）。这个障碍在作者给定的准自由协方差类内成立。

## 反射光锥上不仅有镜像极点（§IV）

令 $a=z+z',\ s=z-z',\ \zeta^2=r^2-(t-t'-i\epsilon)^2$，平方根从正 Euclidean 时间连续选支，$2\sigma_\epsilon=\zeta^2+s^2,\ 2\bar\sigma_\epsilon=\zeta^2+a^2$。谱求和的关键不是简单加镜像。作者先对连续模的切向动量积分，得到 Euclidean 核 $e^{-q\zeta}/(4\pi\zeta)$；再把 $\rho_q\rho_q'$ 分成直接、反射余弦项和含 $(q^2+\beta^2)^{-1}$ 的 Robin 项。后者积分的支路项与 $W_b+iE_{\rm un}/2$ 给出的 $\beta e^{-\beta a}\cos(\beta\zeta)/(2\pi\zeta)$ 抵消，留下 (92)–(94)：
$$W=\lim_{\epsilon\downarrow0}\left[\frac1{8\pi^2\sigma_\epsilon}+\frac1{8\pi^2\bar\sigma_\epsilon}+\mathcal R_\beta(\zeta,a)\right]+S_{\rm un},$$
$$\mathcal R_\beta=\frac{\beta e^{-\beta a}}{4\pi^2 i\zeta}\left[e^{-i\beta\zeta}\operatorname{Ei}(\beta(a+i\zeta))-e^{i\beta\zeta}\operatorname{Ei}(\beta(a-i\zeta))\right].$$
这一步的解析延拓按原文 (81)–(91)，不是独立证明的分布恒等式。对 $a,\zeta>0$ 独立微分闭式得到 $(\partial_a+\beta)\mathcal R_\beta=-\beta/[2\pi^2(\zeta^2+a^2)]$，恰抵消 $z=0$ 时两个极点的 Robin 值。由于 $(a+i\zeta)(a-i\zeta)=2\bar\sigma_\epsilon$，Ei 的对数在反射光锥奇异；在 $a>0$ 该对数的系数为 $-\beta e^{-\beta(a-d)}/(4\pi^2 d)$，$d=\sqrt{a^2-2\bar\sigma}$，锥上趋于 $-\beta/(4\pi^2a)$。不能将此展开一致地拿到 $a=0$。余下的 $S_{\rm un}$ 是光滑对称双解；方括号是共用减除核，并非正态本身。作者没有给出完整波前集分类。

用于 AdS 时应移植的是检验次序：在实际 Robin 定义域先求空间算子的负谱，再把完整因果核的等时导数与 CPS 恒等算子比较，最后才选复结构和真空。平直半空间的临界盘 $k<\beta$ 与反射对数系数不是 AdS 的谱数据。
