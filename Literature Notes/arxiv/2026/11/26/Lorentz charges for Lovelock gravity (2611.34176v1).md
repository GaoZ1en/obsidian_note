---
paper id: 2611.34176v1
title: Lorentz charges for Lovelock gravity
authors: [Ayan Chatterjee, Sahil Devdutt, Amit Ghosh, Avirup Ghosh]
publication date: 2026-11-25T11:06
abstract: |-
  On a weak isolated horizon in first-order Lovelock gravity the surviving internal normal boost has a Hamiltonian variation supported on the cut. Its density is the intrinsic Lovelock density entering Wald entropy.
comments: "23 pages, 2 figures"
url: https://arxiv.org/abs/2611.34176v1
summary: "弱孤立视界的内部 boost 选出 Wald 密度；用作区域生成元前须区分半 boost、单位快度和熵的归一化。"
tags: []
---

**值得借用的是一个 corner 动量，而不是一个计数熵的论证。** 切开一阶引力系统，内部 Lorentz 变换可以不再是预辛形式的零方向。在这里与法平面 boost 共轭的量不是普遍的截面面积：每一阶曲率作用量贡献一个低一阶的**截面内禀**曲率密度。下面的式号指 [v1 正文](https://arxiv.org/html/2611.34176v1)。读 (124)–(125) 时要保留作用量系数，不能把几何面积、单位快度生成元和无量纲熵直接画等号。

## 从 BTZ 周长到截面曲率

§2 的练习说明这里变的是谁。三维 BTZ 的视界截面是圆；取内部零标架 $\ell\cdot n=-1,\ m^2=1$，度规号差 $(-++)$。在适配视界的标架中，把 triad 拉回圆，仅切向 $m$ 对长度有贡献。Lorentz 变换为 $\delta_\epsilon e^I=\epsilon^I{}_Je^J,\ \delta_\epsilon A=-D\epsilon$；选法平面向量而非时空 Killing 向量收缩预辛形式，(29) 的几何部分就是 $\oint\delta m=\delta(2\pi r_+)$。这里该式把变换放在 $\Omega$ 第一槽；高维 (118) 放在第二槽，内边界取向及参数符号不能逐字照搬。

§3 的 $N$ 维推广需要比“不膨胀”更多的条件。$\Delta\simeq S\times\mathbb R$，$S$ 紧致连通，解和线性化变分满足视界条件；作者对 $-R^a{}_b\ell^b$ 直接加未来零向条件，而不是把 Einstein 方程里的能量条件沿用到高曲率理论。无旋零生成线的 Raychaudhuri 方程在 $\theta=0$ 时给出 $0=-\sigma_{ij}\sigma^{ij}-R_{\ell\ell}$；因两项同号，剪切也消失。于是切向的 $\nabla_a\ell^b=\omega^{(\ell)}_a\ell^b$，再要求弱孤立性使 $\pounds_\ell\omega^{(\ell)}=0$。这排除了沿 $\ell$ 的第二基本形式；Gauss 方程中含另一零法向第二基本形式的交叉项也随之消失。因而投影到 $S$ 的全切向曲率就是 $\mathcal R_{ij}{}^{kl}[q]$，不是要求整个时空为常曲率。

§§3.3–3.5、附录 6.1 的零标架分解在此处有实际用途：拉回的连接只剩法平面的 $\omega$、沿 $\ell\wedge m_i$ 的 $\mathcal V^i$ 和截面旋转 $\mathcal W^{ij}$；(75)–(77) 的纯旋转曲率正是上述内禀曲率。固定的是**零射线**：boost、空间旋转以及固定 $\ell$ 的 null rotation 保持这种连接形式；固定 $n$ 的一般 null rotation 会再生被置零的连接分量。这只筛出允许的变换，至此还未证明哪个方向有荷。

## 为什么 $p$ 阶作用量给 $p-1$ 阶动量

令 $F=dA+A\wedge A$。按 (96)–(102)，$16\pi G L=\sum_p\alpha_p\epsilon F^p e^{N-2p}/(N-2p)!$，此处相邻因子表示按顺序楔乘、内部指标以 $\epsilon$ 全反对称缩并。变一个 $F$ 得 $D\delta A$；$p$ 个曲率二形式交换不产生负号，因此分部积分前系数是 $p\alpha_p$。与 $\delta A^{IJ}$ 配对的 $(N-2)$ 形式为
$$
\widetilde\Sigma_{IJ}=\sum_{p=1}^{\lfloor(N-1)/2\rfloor}\frac{p\alpha_p}{(N-2p)!}\epsilon_{IJ K_1\ldots K_{N-2}}(F^{p-1}e^{N-2p})^{K_1\ldots K_{N-2}} .
$$
连接方程是 $D\widetilde\Sigma=0$。宇宙项无连接动量，作者在一般维数段取其为零；偶维最高 Euler 项另行排除，不意味它对不同拓扑扇区的绝对熵一概无影响。

把 $I,J$ 选为两个法向，反对称性迫使余下所有指标切向；每个 $F^{ij}|_S=\mathcal R_{kl}{}^{ij}m^k\wedge m^l/2$。因此 (104) 中 $B_{IJ}=2\ell_{[I}n_{J]}$ 的系数是 $P=\epsilon_S\mathcal L$，其中
$$
\mathcal L=\sum_p p\alpha_p\,\mathcal L_{p-1}(q),\quad
\mathcal L_s(q)=2^{-s}\delta^{i_1\ldots i_{2s}}_{j_1\ldots j_{2s}}
\mathcal R_{i_1i_2}{}^{j_1j_2}\cdots\mathcal R_{i_{2s-1}i_{2s}}{}^{j_{2s-1}j_{2s}},\quad \mathcal L_0=1.
$$
这一步是将 bulk 动量变成可缝合的 cut 数据的关键；其余 $m_i\wedge m_j$、$\ell\wedge m_i$ 内部方向与 $B$ 正交，但不能从整个势中删掉。以行列式定义广义 delta，独立用 xAct 在五维 Riemannian 截面展开并收缩，得到 $\delta^{ij}_{kl}\mathcal R_{ij}{}^{kl}=2\mathcal R$，以及 $\mathcal L_2=\mathcal R^2-4\mathcal R_{ij}\mathcal R^{ij}+\mathcal R_{ijkl}\mathcal R^{ijkl}$。这重现 (126)–(131)：$N=3,4$ 只剩 $\alpha_1$；$N=5,6$ 增加 $2\alpha_2\mathcal R$；$N=7$ 再增加 $3\alpha_3\mathcal L_2$。

## 有 corner 辛形式，为什么 boost 荷仍从 bulk 项出来？

对易变分下，(110) 给 $16\pi G J=(-1)^N(\delta_1\widetilde\Sigma_{IJ}\wedge\delta_2 A^{IJ}-1\leftrightarrow2)$。在 $\Delta$，空间顶形式只探测连接沿生成线的分量。选 $\pounds_\ell m^{(i)}=0$，使 (112) 的旋转项无纵向分量；法向项则探测 $\kappa=\ell\cdot\omega$。取 $\pounds_\ell\psi=\kappa,\ \psi|_{S_-}=0$。$d\psi$ 可以有横向分量（比较 (120)），但与横向顶形式楔乘时它不贡献。$P$ 沿生成线不变，故 (115) 给
$$
8\pi G J|_\Delta=d[\delta_1P\,\delta_2\psi-\delta_2P\,\delta_1\psi].
$$
无穷远取无通量衰减条件。两个切片间的辛通量由两个 cut 的差吸收，故 (117) 的守恒辛形式是体积分**减去**该原函数的截面积分；正是区域 CPS 中不能预先丢掉的 corner 项。

对沿生成线恒定、场无关的法向 boost，$q$ 不变故 $\delta_\epsilon P=0$；$\ell,\kappa$ 同权重缩放，变分 $\ell\cdot d\psi=\kappa$ 给 $\ell\cdot d(\delta_\epsilon\psi)=0$，初始截面条件给 $\delta_\epsilon\psi=0$。所以 corner 项**对这个向量**的收缩为零。体项则含 $-\delta\widetilde\Sigma\wedge D\epsilon$。将 $D$ 移到 $\delta\widetilde\Sigma$ 上，由线性化约束 $D\delta\widetilde\Sigma=-[\delta A,\widetilde\Sigma]$，余下的体项恰抵消 $\delta_\epsilon\widetilde\Sigma=[\epsilon,\widetilde\Sigma]$ 那一项。这就是附录 6.2 长分量推导所用的不变配对。按作者内边界取向，结果 (119) 是 $16\pi G\,\Omega(\delta,\delta_\epsilon)=-\oint_S\epsilon^{IJ}\delta\widetilde\Sigma_{IJ}$。若参数在 cut 消失才又成为纯规范。

## 用于区域生成元时如何定标

固定内部零标架，取 $B^{IJ}=\ell^In^J-n^I\ell^J$。在零基中度规只有 $g_{\ell n}=g_{n\ell}=-1$；Mathematica 直接降指标给 $B^{IJ}B_{IJ}=-2$，且 $B^I{}_J$ 在法平面的本征值为 $(-1,1)$。因此同一取向下，$\epsilon=B/2$（(120) 后的写法）给 $16\pi G\,\delta H=\delta\int_S P$，吻合 (124)，但其权重是半单位，并非 (121) 的单位权重；(125) 又只写出几何积分。若用单位快度 $\epsilon=B$，则
$$
\delta H_B=\frac{1}{8\pi G}\delta\!\int_S P,\qquad S_{\rm Wald}=\frac{1}{4G}\int_S P=2\pi H_B+\text{常数}\quad(\hbar=1).
$$
这里最后的等式以同一固定拓扑扇区、通常的 Lovelock 作用量归一化为前提，反转 boost 或边界取向翻转荷。§4 作者也指出变分不固定拓扑常数。故结论应读作**相同的熵密度由内部 boost 选出**，并非任意归一化的 boost Hamiltonian 数值等于熵。与本地 $\omega=\delta\theta,\ \delta H=\omega(\delta,X)$ 对齐后，两侧取相反诱导取向、同一内部标架时，测试对角 boost 是否为零模应比较两侧的 $P$，不仅仅比较面积。后一句是使用建议，不是本文证明的完整 gluing theorem；以上也没有把 WIH 的零通量论证延伸到一般动态 null 面或有挠率分支。
