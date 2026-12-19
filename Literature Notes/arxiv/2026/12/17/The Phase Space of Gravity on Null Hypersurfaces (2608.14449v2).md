---
paper id: 2608.14449v2
title: The Phase Space of Gravity on Null Hypersurfaces
authors:
  - Luca Ciambelli
  - Laurent Freidel
  - Robert G. Leigh
publication date: 2026-12-16T10:29:49Z
abstract: |-
  We construct the bulk kinematical Poisson structure of general relativity on a caustic-free null segment, prior to imposing the Raychaudhuri and Damour constraints. We first show that shifts of the Ehresmann connection, also known as Carroll boosts, are pure gauge in gravity. This allows the Ehresmann connection to be fixed as a background structure and leads to the prime phase space of null gravitational data. The resulting phase space comprises of a spin-0 pair that includes the area and its conjugate, a spin-1 pair including the null direction and its conjugate, and the spin-2 sector encoded in the unimodular transverse metric. We then construct the brackets through a three-stage Dirac reduction implementing a normalization, horizontality, and shear constraints. We find that the spin-2 bracket is non-local and involves an antisymmetric Green kernel for a first-order transport operator along the null generators. The self-brackets of the spin-0 and spin-1 momenta involve, respectively, the vertical and horizontal derivatives of the transverse metric contracted with the spin-2 propagator. We finally provide an independent derivation of the brackets from the explicit realization of the Hamiltonian vector fields of the symplectic form. These results provide the classical canonical arena for studying the null constraint algebra, observables, and quantization.
comments: "v2, added discussion on field-dependent vector fields and on the propagator and its zero modes"
url: https://arxiv.org/abs/2608.14449v2
summary: "固定 smearing 而允许零方向变化时，Raychaudhuri 生成元须补一个由 Damour 约束决定的动量平移；固定两端 cut 后，剪切的反对称逆只作用于沿每条母线满足积分条件的源。"
tags: []
---

# 在施加零面 Einstein 约束以前取括号

[2608.14449v1](https://arxiv.org/html/2608.14449v1) → [2608.14449v2](https://arxiv.org/html/2608.14449v2)，旧笔记：`Literature Notes/arxiv/2026/08/17/The Phase Space of Gravity on Null Hypersurfaces (2608.14449v1).md`。以下式号指 v2，另标 v1 的地方按两版正文对照。

在同一张无焦散的零面上，令零母线的方向也参与变分，则 $f$ 固定不等于 $f\ell$ 固定。[v2 (105)–(107)](https://arxiv.org/html/2608.14449v2#S3.E105) 表明，即便所有 cut 项消失，沿 $f\ell$ 的几何变换也未必由 Raychaudhuri 荷生成。另一处限制来自剪切：给定两端横向度量后，沿母线的一阶方程只能反演一部分源。[v2 (174)](https://arxiv.org/html/2608.14449v2#S4.E174) 给出了这部分源，[式 (248)](https://arxiv.org/html/2608.14449v2#S5.E248) 把条件加到了三个自旋扇区的生成元上。两件事都发生在施加 $C=J_a=0$ **以前**。

## 零面数据及尚未施加的约束

四维时空中取 $\mathcal N\simeq S\times I$。$a,b$ 是零面上的三维指标，$A,B$ 是二维截面的指标。$q_{ab}\ell^b=0$，$\operatorname{rank}q=2$，$k_a\ell^a=1$。选定 Ehresmann 联络 $k$ 后，

$$
q^{ab}k_b=0,\quad q_{ac}q^{cb}=q_a{}^b=\delta_a{}^b-k_a\ell^b,\qquad
dk=\varphi\wedge k-\varpi,\quad \mathcal L_\ell k=-\varphi .
$$

$\varpi=0$ 才能以 $\ker k$ 为 cut 的切丛；此时局部 $k=e^b dV$，并不要求 $\varphi_A=\partial_A b=0$。取 $\varepsilon_{\mathcal N}=k\wedge\varepsilon_{\mathcal C}=\Omega\varepsilon_{\mathcal N}^{(0)}$，$\varepsilon_{\mathcal C}=\iota_\ell\varepsilon_{\mathcal N}$，$q_{ab}=\Omega\bar q_{ab}$，横向 $\det\bar q=1$。$\Omega>0$ 是面积密度，以下的 $\Omega^{\rm can}$ 才是辛形式。无挠联络 $D$ 及水平投影 $\bar D$ 取 §§2.1–2.2 的 (8)–(13), (23)：

$$
\begin{aligned}
\theta_{ab}&=\tfrac12\mathcal L_\ell q_{ab}=\tfrac12\theta q_{ab}+\sigma_{ab},\qquad q^{ab}\sigma_{ab}=0,\\
D_a q_{bc}&=-\theta_{ab}k_c-\theta_{ac}k_b,\qquad D_a\ell^b=\theta_a{}^b+\omega_a\ell^b,\\
D_a\varepsilon_{\mathcal N}&=-\omega_a\varepsilon_{\mathcal N},\qquad D_\ell k_a=-\omega_a-\varphi_a,\qquad
\omega_a=\kappa k_a+\pi_a,\quad \mu=\kappa+\theta/2 .
\end{aligned}
$$

$\bar D$ 投影导数及所有自由指标。$D_a\ell^a=\theta+\kappa$，故 (17)–(19) 的零面 Brown–York 张量为

$$
8\pi G T_a{}^b=D_a\ell^b-\delta_a{}^bD_c\ell^c
=(\pi_a-\theta k_a)\ell^b+\sigma_a{}^b-\mu q_a{}^b
=8\pi G(\tau_a\ell^b+\tau_a{}^b).
$$

定义 $C=8\pi G\Omega\ell^aD_bT_a{}^b$，$J_a=8\pi G\Omega q_a{}^cD_bT_c{}^b$。用 $8\pi G\ell^aT_a{}^b=-\theta\ell^b$，乘积求导给出

$$
\begin{aligned}
C/\Omega&=-D_b(\theta\ell^b)-8\pi G T_a{}^bD_b\ell^a\\
&=-\ell(\theta)-(\theta+\kappa)\theta
-(-\kappa\theta+\sigma_a{}^b\sigma_b{}^a-\mu\theta)\\
&=-(\mathcal L_\ell+\theta)\theta+\mu\theta-\sigma_a{}^b\sigma_b{}^a .
\end{aligned}
$$

水平分量中，$q_a{}^bD_\ell\pi_b=\mathcal L_\ell\pi_a-\theta_a{}^c\pi_c$，而 $\tau_a{}^dD_c q_d{}^c=\tau_a{}^d(\pi_d+\varphi_d)$。代入附录 A (261)–(274)，

$$
\begin{aligned}
J_a/\Omega&=\mathcal L_\ell\pi_a-\sigma_a{}^b\pi_b+(\mu+\theta)\pi_a+\theta\varphi_a
+(\bar D_b+\pi_b+\varphi_b)(\sigma_a{}^b-\mu q_a{}^b)\\
&=(\mathcal L_\ell+\theta)\pi_a-\bar D_a\mu+(\theta-\mu)\varphi_a+(\bar D_b+\varphi_b)\sigma_a{}^b .
\end{aligned}
$$

这里 v2 (21)–(22) 删除了 v1 同号两式右边的 $-R_{\ell\ell}$、$-q_a{}^bR_{b\ell}$。上式直接展开的是散度本身；若再用 (20)，右边的物质源分别为 $8\pi G\,T^{\rm mat}_{\ell\ell}$、$8\pi G\,q_a{}^bT^{\rm mat}_{b\ell}$。真空时令两式为零是下一步的动力学约化。

## 哪个变换在辛形式的核中

§3.1 (61) 及脚注 5 取已选定 corner 极化的引力势为输入。依 `Drafts/Sewing-compatible gravitational energy/formalism.md` (2)–(5) 的 Harlow–Wu 号数，若从有限区域出发，应先有

$$
\begin{aligned}
S&=\int_R L_{\rm EH}+\int_{\mathcal B}\ell_{\mathcal B}+S_J,
\qquad L_{\rm EH}=\frac{R[g]-2\Lambda}{16\pi G}\varepsilon_g,\\
\delta L_{\rm EH}&=E\cdot\delta g+d\Theta_{\rm EH},\qquad
(\Theta_{\rm EH}+\delta\ell_{\mathcal B})|_{\mathcal B}=dc+\beta_{\mathcal B},\\
\delta S&=\int_R E\cdot\delta g+\theta_{\Sigma_f}-\theta_{\Sigma_i}+\int_{\mathcal B}\beta_{\mathcal B},\qquad
\theta_\Sigma=\int_\Sigma\Theta_{\rm EH}-\int_{\partial\Sigma}c .
\end{aligned}
$$

这里 joint 的变分计入相应端点，$\ell_{\mathcal B}$ 是边界拉氏量，不是母线。可微的闭合变分问题要求容许变分上剩余 $\beta_{\mathcal B}=0$；开放时在解空间上有 $\Omega_f-\Omega_i=-\int_{\mathcal B}\delta\beta_{\mathcal B}$。本文没有重建一般零边界的 $\ell_{\mathcal B},S_J,c$，也没有把单张 $\mathcal N$ 证明为整个区域的 Cauchy 面。实际用于反演的是

$$
\Theta^{\rm can}=\int_{\mathcal N}\varepsilon_{\mathcal N}
\left(\tfrac12\tau^{ab}\delta q_{ab}-\tau_a\delta\ell^a\right),\quad
\Omega^{\rm can}=\delta\Theta^{\rm can},\qquad
I_{X_H}\Omega^{\rm can}=-\delta H,\quad X_H F=\{H,F\} .
$$

最后的次序见 (249)。沿用 $\delta H=\Omega^{\rm can}(\delta,X_H)$ 时，若另记 $X_H F=\{F,H\}_{\rm std}$，就须交换括号的两项。

令 $\delta_\zeta k_a=-\zeta_a$，$\zeta_a\ell^a=0$，$q,\ell$ 不动。内禀描述还要指定 (45) 的 $\delta_\zeta\Gamma^c{}_{ab}=-\theta_{ab}\zeta^c$，对应固定 ambient 联络只改变 rigging。于是 $\delta_\zeta D_a\ell^b=-\theta_{ac}\ell^c\zeta^b=0$，$T_a{}^b$ 不变。散度的变分为

$$
-\theta_{ac}\zeta^aT_b{}^c+\theta_{ab}\zeta^cT_c{}^a=0,
$$

因为横向的 $\theta_a{}^b,\sigma_a{}^b-\mu q_a{}^b$ 是同一自伴矩阵的一次多项式。变化的是分解：$\delta_\zeta J_a=\zeta_a C$。由 (50)，$\delta_\zeta\tau^{ab}=2\ell^{(a}\tau^{b)c}\zeta_c$，$\delta_\zeta\tau_a=-\tau_a{}^b\zeta_b$。$\zeta\wedge\varepsilon_{\mathcal C}=0$ 且 $\ell^a\delta q_{ab}=-q_{ab}\delta\ell^a$，故

$$
\mathfrak L_{\hat\zeta}\Theta^{\rm can}
=\int_{\mathcal N}\varepsilon_{\mathcal N}
(-\zeta_c\tau^{bc}q_{ab}+\tau_a{}^b\zeta_b)\delta\ell^a=0,
\qquad I_{\hat\zeta}\Theta^{\rm can}=0 .
$$

这就得到 (77) 的 $I_{\hat\zeta}\Omega^{\rm can}=0$。相反，$\delta_\lambda(\ell,k)=(\lambda\ell,-\lambda k)$ 保持 $D$，$\delta_\lambda\omega=d\lambda$。用 $\varepsilon_{\mathcal N}(\ell+\theta)\lambda=d(\lambda\varepsilon_{\mathcal C})$，(67)–(75) 给出

$$
I_{\hat\lambda}\Omega^{\rm can}=-\delta Q_\lambda+Q_{\delta\lambda},\qquad
Q_\lambda=\frac1{8\pi G}\int_{\partial\mathcal N}\lambda\ell^a\varepsilon_a,\quad
\varepsilon_a=(\iota_{\partial_a}\varepsilon_{\mathcal N})|_{\partial\mathcal N} .
$$

因此固定 $k$ 的水平平移与固定其归一化在有 cut 时有区别。以下 $\partial\mathcal N=\mathcal C_+-\mathcal C_-$，全部 cut 积分带诱导取向。

## 固定 $f,Y$ 的 prime 变换（v2 §§3.1–3.2）

prime 条件 $\delta k=0$ 只推出 $k_a\delta\ell^a=0$。写 $\xi=f\ell+Y$，$k(Y)=0$，由 Cartan 公式

$$
\mathcal L_\xi k=df+\varphi(Y)k-f\varphi-\iota_Y\varpi=\lambda k+\zeta,
\quad
\lambda=\ell(f)+\varphi(Y),\qquad
\zeta_a=(\bar D_a-\varphi_a)f-Y^b\varpi_{ba} .
$$

补入上述 rescaling 和 shift，得 $\hat\xi'\ell=[\xi,\ell]+\lambda\ell$；特别 $\widehat{f\ell}'\ell=0$。对场依赖的 $\xi$，变分 $\delta(\mathcal L_\xi q)=\mathcal L_\xi\delta q+\mathcal L_{\delta\xi}q$，$\ell$ 同理。故势的场空间 Lie 导数中，第一类项是 $\mathcal F^{\rm can}_\xi=\int_{\partial\mathcal N}\iota_\xi\theta^{\rm can}$，第二类项正是 $Q_{\delta\xi}$。由 (64)–(65), (75), [式 (91)](https://arxiv.org/html/2608.14449v2#S3.E91)，

$$
\begin{aligned}
Q_\xi&=I_{\hat\xi}\Theta^{\rm can}
=-\int_{\mathcal N}\varepsilon_{\mathcal N}\xi^a D_bT_a{}^b
+\int_{\partial\mathcal N}\xi^aT_a{}^b\varepsilon_b,\\
I_{\hat\xi'}\Omega^{\rm can}&=-\delta(Q_\xi+Q_\lambda)
+\mathcal F^{\rm can}_\xi+Q_{\delta\lambda}+Q_{\delta\xi} .
\end{aligned}
$$

第一式的分部积分用 $\operatorname{div}_{\varepsilon_{\mathcal N}}V=(D_b-\omega_b)V^b$；其中 $\omega_bT_a{}^b=\tau_b D_a\ell^b$，正好消去势中 $-\tau_b\xi^aD_a\ell^b$。令 $\int_0=\int_{\mathcal N}\varepsilon_{\mathcal N}^{(0)}$，代入 $T$ 和 $\lambda$ 得 (93), (104)：

$$
\begin{aligned}
8\pi G M'_f&=-\int_0 f C+\int_{\partial\mathcal N}(\ell(f)-\theta f)\ell^a\varepsilon_a,\\
8\pi G P'_Y&=-\int_0 Y^a J_a+\int_{\partial\mathcal N}Y^a[(\pi_a+\varphi_a)\ell^b+\sigma_a{}^b-\mu q_a{}^b]\varepsilon_b .
\end{aligned}
$$

v1 (107) 后取 $\delta\xi=0$，因而 $\delta Y=-f\delta\ell$。现在固定的是 $\delta f=\delta Y=0$。由 $\delta\xi=f\delta\ell$ 水平，立刻有

$$
8\pi G Q_{\delta\xi}=-\int_0 fJ_a\delta\ell^a+8\pi G\int_{\partial\mathcal N} f\delta\ell^a T_a{}^b\varepsilon_b .
$$

在 $\varpi=0$ 的适配 cut 上 $\varepsilon_a=k_a\varepsilon_{\mathcal C}$，$Y^a\delta\varphi_a=-dk(\delta\ell,Y)=0$，从而 $\delta\lambda=\delta\ell^a\bar D_a f$。最后一项为 $\int_{\partial\mathcal N}\varepsilon_{\mathcal C} f\pi_a\delta\ell^a$，抵消 (110) 中的 $-f\pi_a\delta\ell^a$。**总 corner 项** (113) 是

$$
\frac1{8\pi G}\int_{\partial\mathcal N}\varepsilon_{\mathcal C}
\left[\frac f2(\sigma^{ab}-\mu q^{ab})\delta q_{ab}+\delta\ell^a\bar D_a f\right] .
$$

$f$ 在整张 cut 上为零就令此式为零，但 $\ell(f)$ 可不为零，故 $M'_f$ 的端点荷未必消失。更重要的是，即使此项为零，(106) 仍有

$$
I_{\hat\xi'}\Omega^{\rm can}=-\delta(M'_f+P'_Y)-\frac1{8\pi G}\int_0 fJ_a\delta\ell^a .
$$

由于 $\Omega^{\rm can}$ 含 $(8\pi G)^{-1}\int_0\delta\ell^a\wedge\delta\widetilde\pi_a$，$\widetilde\pi_a=\Omega\pi_a$，只移动此动量的 $Z_f$ 收缩给出 $-\int_0 (Z_f\widetilde\pi_a)\delta\ell^a/(8\pi G)$。于是

$$
X_{M'_f}=\widehat{f\ell}'+Z_f,\qquad Z_f\widetilde\pi_a=-fJ_a,\qquad X_{P'_Y}=\hat Y' .
$$

平移保持 $\ell^a\widetilde\pi_a=0$；它在 $J_a=0$ 上消失，且在整个运动学空间上都不动 $C$。

例如取内支撑的 $f,g,Y,Y'$，免去端点荷的变分。由 (39)–(40), (58)–(60)，$\varepsilon_{\mathcal N}^{(0)} C$ 在几何 prime 变换下的变化是 $\mathcal L_\xi(\varepsilon_{\mathcal N}^{(0)} C)+\lambda\varepsilon_{\mathcal N}^{(0)} C$：$\ell^a D_bT_a{}^b$ 权重为二，$\varepsilon_{\mathcal N}$ 权重为负一。因此

$$
8\pi G\,X_{P'_Y}M'_f=\int_0 C\,[Y(f)-fY^a\varphi_a],\qquad
8\pi G\,X_{M'_f}M'_g=\int_0 C\,[f\ell(g)-g\ell(f)] .
$$

水平 $Y$ 的补偿 shift 为零，$\varepsilon_{\mathcal N}D_bT_a{}^b$ 的 rescaling 权重为零，对 $Y'$ 分部积分只留下 $[Y,Y']$。这给出 (114)–(116)：

$$
\{M'_f,M'_g\}=-M'_{f\ell(g)-g\ell(f)},\qquad
\{P'_Y,M'_f\}=-M'_{Y(f)-fY^a\varphi_a},\qquad
\{P'_Y,P'_{Y'}\}=-P'_{[Y,Y']} .
$$

v1 (111) 少了 $-fY^a\varphi_a$。$k=e^b dV$ 时横向作用为 $e^bY(e^{-b}f)$，只有在 $Y(b)=0$ 等条件下才退回 $Y(f)$。作者在零涡量、(113) 消失且生成元可容许时陈述此代数。这里的验证限于内支撑；连 $f\ell(g)-g\ell(f)$ 都可能依赖场，迭代取括号不能将其当成固定参数。

## 三步 Dirac 约化与剪切的逆

从 §4 起设 $8\pi G=1$。对未吸收耦合的几何场，恢复单位时括号右边乘 $8\pi G$。$\widetilde\delta_{12}$ 相对于裸测度，$\delta_{12}=\widetilde\delta_{12}/\Omega_2$ 相对于 $\varepsilon_{\mathcal N}$，下标 $1,2$ 表示点。先把两个动量都当作独立变量：

$$
\Theta^{\rm can}=\int_0\left(\tfrac12\widetilde\tau^{ab}\delta q_{ab}-\widetilde\tau_a\delta\ell^a\right),\quad
\{\widetilde\tau^{ab}_1,q_{cd,2}\}_0=2\delta^a_{(c}\delta^b_{d)}\widetilde\delta_{12},\quad
\{\widetilde\tau_{a,1},\ell_2^b\}_0=-\delta_a^b\widetilde\delta_{12} .
$$

**归一化与水平性。** 附录 B (275)–(306) 取 $K=k_a\ell^a-1$，$L=\ell^a\widetilde\tau_a+\Omega\theta$。$\{K_1,L_2\}_0=(1+K_1)\widetilde\delta_{12}$，约束面上的非对角块可逆。$\widetilde\pi_a=q_a{}^b\widetilde\tau_b$ 与 $K$ 弱对易，故两个水平动量的括号只须对投影求导；例如 $\{\widetilde\pi_a,\ell^b\}_1=-q_a{}^b\widetilde\delta$，$\{\widetilde\pi_a,\widetilde\pi_b\}_1=(\widetilde\pi_a k_b-k_a\widetilde\pi_b)\widetilde\delta$。

再取 $Q_a=\ell^b q_{ba}$，$T^a=\widetilde\tau^{ab}k_b$（附录 B (307)–(331)）。$\{Q_a,T^b\}_1=-(q_a{}^b+2k_a\ell^b)\widetilde\delta$，去掉负号的矩阵之逆为 $q_a{}^b+\tfrac12 k_a\ell^b$，因水平和竖直是互补投影。以 $\{\widetilde\pi_a,Q_d\}_1=-q_{ad}\widetilde\delta$、$\{T^e,q_{bc}\}_1=2k_{(b}\delta^e_{c)}\widetilde\delta$ 代入 Dirac 修正，得

$$
\begin{aligned}
\{\widetilde\pi_a,q_{bc}\}_2&=q_{ad}(q_e{}^d+\tfrac12 k_e\ell^d)2k_{(b}\delta^e_{c)}\widetilde\delta=2k_{(b}q_{c)a}\widetilde\delta,\\
\{\widetilde\tau^{ab},q_{cd}\}_2&=2q_{(c}{}^a q_{d)}{}^b\widetilde\delta .
\end{aligned}
$$

由 $\delta\Omega=\tfrac12\Omega q^{ab}\delta q_{ab}$，$\{\widetilde\tau^{ab},\Omega\}_2=\Omega q^{ab}\widetilde\delta$。令 $\tau_{ab}=q_{ac}q_{bd}\widetilde\tau^{cd}/\Omega=-\mu q_{ab}+\hat\tau_{ab}$，$q^{ab}\hat\tau_{ab}=0$。取迹给出 $\{\Omega,\mu\}_2=\widetilde\delta$，而去迹给出 (161)–(162)：

$$
\begin{aligned}
\Pi_{ab}{}^{cd}&=q_{(a}{}^c q_{b)}{}^d-\tfrac12 q_{ab}q^{cd},\qquad
\bar\Pi_{abcd}=\Pi_{ab}{}^{ef}\bar q_{ec}\bar q_{fd},\\
\{\bar q_{ab},\hat\tau_{cd}\}_2&=-2\bar\Pi_{abcd}\widetilde\delta,\qquad
\{\hat\tau_{ab},\hat\tau_{cd}\}_2=(\hat\tau_{ab}\bar q_{cd}-\bar q_{ab}\hat\tau_{cd})\widetilde\delta .
\end{aligned}
$$

**剪切。** $\hat\tau$ 到这一步还是独立的。施加 $\chi_{ab}=\hat\tau_{ab}-\sigma_{ab}=0$，其中 $\sigma_{ab}=\tfrac12\Pi_{ab}{}^{cd}\mathcal L_\ell q_{cd}$。在沿母线输运的坐标 $\ell=\partial_v$，$\partial_v\log\Omega=\theta$，故 $\sigma=\tfrac\Omega2\partial_v\bar q$；非共动坐标下须保留面积密度的 Lie 导数或显式取无迹部分。两项交叉括号分别对两点求导，得到 (166)

$$
\Upsilon_{abcd}(1,2)=\{\chi_{ab,1},\chi_{cd,2}\}_2
=(\sigma_{ab}\bar q_{cd}-\bar q_{ab}\sigma_{cd})_1\widetilde\delta_{12}
+(\Omega_1\mathcal L_{\ell_1}-\Omega_2\mathcal L_{\ell_2})(\bar\Pi_{abcd,1}\widetilde\delta_{12}) .
$$

令逆为 $\tfrac12\Omega_2\Omega_3 P^{cdef}(2,3)$。把第二点的导数移到测试张量，略去满足下述边界条件的端点项。按附录 C.1 (332)–(354)，用 $\Omega^2\bar\Pi=\Pi$（四个下指标）并除以 $\Omega_3$，省略末对指标，得

$$
2\delta_{13}\Pi_{ab}{}^{ef}=-q_{ab}(\sigma:P)+(2\mathcal L_\ell-\theta)P_{ab}
-\Omega^2(\mathcal L_\ell\bar\Pi_{abcd})P^{cd} .
$$

最后一个乘积为 $2(\sigma_a{}^cP_{cb}+\sigma_b{}^cP_{ac})-q_{ab}(\sigma:P)$，迹项消去。对 $P_{ab}[S](1)=\int_{\mathcal N}\varepsilon_{\mathcal N,2} P_{ab}{}^{cd}(1,2)S_{cd,2}$，(169), (205)–(206) 遂化为

$$
\mathcal D X_{ab}:=(\mathcal L_\ell-\theta/2)X_{ab}-\sigma_a{}^cX_{cb}-\sigma_b{}^cX_{ac}=\widehat S_{ab},\qquad
X=P[S],\quad\widehat S=\Pi S .
$$

二维横向平面上两个对称无迹矩阵的反对易子为其乘积的迹乘单位阵，故最后两项也可写成 $-q_{ab}(\sigma:X)$。这个简写不能直接搬到高维。

### 固定两端后的相容源（v2 新增）

在一条母线上，$U(w,w)=1$，$\partial_v U=(\theta\mathbf1/2+\sigma)U$，其中 $\sigma$ 取一上一下。于是

$$
U(v,w)=\sqrt{\frac{\Omega(v)}{\Omega(w)}}\,\overleftarrow{\mathrm P}\exp\int_w^v\sigma(t)dt,
\qquad
\mathcal T(v,w)=\sqrt{\frac{\Omega(w)}{\Omega(v)}}\,U(v,w)^{\otimes2} .
$$

第二个式子作用于协变二张量。两只 $U$ 提供 $\theta$，根号扣回 $\theta/2$，所以 $\mathcal D_v\mathcal T=0$。由 $\partial_v q=\theta q+2\sigma$ 得 $Uq(w)U^t=q(v)$，从而 $U^{\otimes4}\Pi(w)=\Pi(v)$。这与 $U(w,v)=U(v,w)^{-1}$ 保证 (173) 的核在交换两点和两对指标时反对称：

$$
P_{abcd}(1,2)=\frac{\tfrac12\operatorname{sgn}(v_1-v_2)\,\delta^{(2)}(\theta_1,\theta_2)}{\sqrt{\Omega_1\Omega_2}}
U_a{}^e(1,2)U_b{}^f(1,2)\Pi_{efcd}(2) .
$$

$\partial_v(\operatorname{sgn}/2)=\delta$ 给正确的跳跃。乘上第二点的 $\Omega_2$ 后，逐母线有

$$
\begin{aligned}
P[S](v)&=\tfrac12\left(\int_{v_-}^v-\int_v^{v_+}\right)dw\,\mathcal T(v,w)\widehat S(w),\\
P[S](v_-)&=-\tfrac12\int_{v_-}^{v_+}dw\,\mathcal T(v_-,w)\widehat S(w),\quad
P[S](v_+)=-\mathcal T(v_+,v_-)P[S](v_-) .
\end{aligned}
$$

固定两端 $(q,\ell)$，要求两端 $X=0$。初端已排除 $X_{\rm hom}=\mathcal T(v,v_-)X_-$；末端再要求

$$
\boxed{\int_{v_-}^{v_+}dw\,\mathcal T(v_-,w)\widehat S(w)=0.}
$$

这就是 (174)。等价地，$P[\mathcal D X]=X-\tfrac12\sum_{\pm}\mathcal T(v,v_\pm)X(v_\pm)$。在此域上左右逆成立；若 $\sigma=\theta=0$，条件就是每条母线上的无迹源积分为零。一只内支撑的非负 bump 乘非零常无迹矩阵已经不满足。**固定端点消除齐次核，不保证满射。**

这还给出分段拼接的直接检验。设中间 cut 在 $v_0$，整段源相容，则

$$
X(v_0)=\int_{v_-}^{v_0}dw\,\mathcal T(v_0,w)\widehat S(w)
=-\int_{v_0}^{v_+}dw\,\mathcal T(v_0,w)\widehat S(w) .
$$

两边共同的值一般不为零。把左右两段各自按 (174) 固定两端会丢掉这类变分。例如平直情形取左右各一只等积分、异号的 bump，整段相容而两段分别不相容。此处只推得必须匹配的横向数据，未构造中间 cut 的完整引力辛商。

## v2 改号的混合括号

记 $A_{F,ab}(z)=\{F,\chi_{ab}(z)\}_2$。利用反对称性把附录 C.3 (365) 写成

$$
\{F,G\}_3=\{F,G\}_2+\tfrac12\int_{\mathcal N^2}\varepsilon_z\varepsilon_w\, A_{F,ab}(z)P^{abcd}(z,w)A_{G,cd}(w) .
$$

这里 $\varepsilon_z$ 表示 $\varepsilon_{\mathcal N}(z)$。$A_\Omega=A_\ell=0$，$A_{\mu_1}=\sigma(z)\delta_{1z}$，$A_{q_{ab,1},cd}=-2\Pi_{abcd}(z)\delta_{1z}$。两个 $-2$ 和前面的 $1/2$ 给出 $2P$，一个 $-2$ 给出混合项的负号，故 (182)–(188), (375)–(383), (423)–(427) 为

$$
\begin{aligned}
\{\Omega_1,\mu_2\}_3&=\widetilde\delta_{12},\qquad
\{\ell_1^a,\widetilde\pi_{b,2}\}_3=q_b{}^a(1)\widetilde\delta_{12},\\
\{q_{ab,1},q_{cd,2}\}_3&=2P_{abcd}(1,2),\\
\{\mu_1,q_{ab,2}\}_3&=-q_{ab,2}\delta_{12}-\sigma_{cd,1}P^{cd}{}_{ab}(1,2),\\
\{\mu_1,\mu_2\}_3&=\tfrac12\sigma_{ab,1}P^{abcd}(1,2)\sigma_{cd,2} .
\end{aligned}
$$

单个点源通常不相容；这些式子在固定端点处方下按容许涂抹后的积分核理解。

为核对附录 C.2 的符号，先用固定水平 $B^a$ 涂抹，$p_B=-\int_0 B^a\widetilde\pi_a$。第二步给 $X^{(2)}_{p_B}\ell=B$，$X^{(2)}_{p_B}q_{ab}=-2k_{(a}B_{b)}$，$X^{(2)}_{p_B}\Omega=0$。$X^{(2)}_{p_B}\hat\tau$ 只有带 $k$ 的项。对 $\sigma$ 求变分时，$\mathcal L_B q$ 给 $2\bar D_{(a}B_{b)}$，$\mathcal L_\ell(-2k_{(a}B_{b)})$ 的水平部分给 $2\varphi_{(a}B_{b)}$。因此

$$
\Pi A_{p_B}=-\Pi W[B],\qquad W[B]_{ab}=(\bar D_{(a}+\varphi_{(a})B_{b)} .
$$

从而 $\{p_B,q\}_3=-2k_{(a}B_{b)}-P_{ab}[W[B]]$，$\{p_B,\mu\}_3=\tfrac12\sigma:P[W[B]]$，并且对水平 $B,B'$，

$$
\{p_B,p_{B'}\}_3=\tfrac12\int_{\mathcal N}\varepsilon_{\mathcal N}\, W[B]^{ab}P_{ab}[W[B']] .
$$

未投影的动量自括号另有第二步的局域项。展开 $W[B]$ 后，其与无迹水平张量 $X$ 的收缩为

$$
W[B]:X=\tfrac12 B^a(\mathcal L_{\bar\partial_a}q_{cd})X^{cd}+X^d{}_a(\partial_d+\varphi_d)B^a,
\quad \bar\partial_a=q_a{}^b\partial_b .
$$

在裸测度为坐标体积的图中，导数移到密度上得到 $-(\partial_d-\varphi_d)$。这样 (391), (422) 给出，略去 $P$ 的共同自变量 $(1,2)$，

$$
\begin{aligned}
\{\mu_1,\widetilde\pi_{a,2}\}_3
&=\tfrac14\sigma_{cd,1}P^{cdef}\Omega_2\mathcal L_{\bar\partial_a^2}q_{ef,2}
-\tfrac12(\partial_e^2-\varphi_{e,2})(\sigma_{cd,1}P^{cde}{}_a\Omega_2),\\
\{\widetilde\pi_{a,1},q_{bc,2}\}_3
&=2k_{(b}q_{c)a}(1)\widetilde\delta_{12}
-\tfrac{\Omega_1}{2}(\mathcal L_{\bar\partial_a^1}q_{de,1})P^{de}{}_{bc}
+(\partial_d^1-\varphi_{d,1})(\Omega_1P^d{}_{abc}) .
\end{aligned}
$$

这两行的非局域项与 v1 (178) 后的无编号式、(182) **正好反号**。变化始于 v1 (173) → v2 (178), (364) 的 $\{\widetilde\pi,\chi\}_2$；自括号含两次插入故不变。附录 C.3 (393), (395) 展开的两只单插入仍各用旧号，合乘后 (411) 不受影响。使用单插入时应从 (364) 重算。

## 从辛形式反演：成立的范围

§5 的另一条推导直接代入 $\hat\tau=\sigma$，得 (119)

$$
\Theta^{\rm can}=\int_0(\tfrac12\Omega\sigma^{ab}\delta q_{ab}-\mu\delta\Omega-\widetilde\pi_a\delta\ell^a) .
$$

记 $\widehat\Delta=\Pi\delta q$，则 $\delta q_{ab}=\widehat\Delta_{ab}+q_{ab}\delta\Omega/\Omega-2k_{(a}q_{b)c}\delta\ell^c$。附录 D (428)–(435) 用二维无迹矩阵恒等式得到

$$
\delta\Pi^{abcd}=-\tfrac12(\widehat\Delta^{ab}q^{cd}+q^{ab}\widehat\Delta^{cd})-2\Pi^{abcd}\delta\Omega/\Omega .
$$

代入 $\delta(\Omega\Pi^{abcd}\theta_{cd})$，$\delta\Omega$ 的显式项与 $\delta\theta_{cd}$ 中的迹变分合并，给出 (202)

$$
\delta\widetilde\sigma^{ab}=-\tfrac\Omega2(\sigma:\widehat\Delta)q^{ab}
+\Omega\Pi^{abcd}\left[\tfrac12(\mathcal L_\ell-\theta)\widehat\Delta_{cd}+(\bar D_c+\varphi_c)\delta\ell_d\right],\qquad \delta\ell_d:=q_{de}\delta\ell^e .
$$

先取 $k=dv$、闭 cut 及端点变分为零。与 $\delta q$ 楔乘，$\Pi^{abcd}\widehat\Delta_{ab}\wedge\widehat\Delta_{cd}=0$，在 cut 上分部积分，得 (204) 的这一特例

$$
\begin{aligned}
\Omega^{\rm can}=\int_0\big[&\delta\Omega\wedge(\delta\mu+\tfrac12\sigma:\widehat\Delta)
+\delta\ell^a\wedge(\delta\widetilde\pi_a-\tfrac\Omega2\bar D^b\widehat\Delta_{ab})\\
&+\tfrac\Omega4\Pi^{abcd}\mathcal L_\ell\widehat\Delta_{ab}\wedge\widehat\Delta_{cd}\big] .
\end{aligned}
$$

令 $X\ell=X\Omega=0$，$Xq=P[S]$，$X\mu=-\sigma:P[S]/2$，$X\widetilde\pi_a=\Omega\bar D^bP_{ab}[S]/2$。前两项收缩为零。最后一项沿母线分部积分，$\mathcal L_\ell\varepsilon_{\mathcal N}=\theta\varepsilon_{\mathcal N}$，而 (215) 的 $\mathcal L_\ell\Pi$ 在两无迹张量间给 $-2\theta\Pi$。因此

$$
I_X\Omega^{\rm can}=\tfrac12\int_0\Omega\widehat\Delta^{ab}(\mathcal D P[S])_{ab}
=\tfrac12\int_0\Omega\widehat\Delta^{ab}S_{ab}
=-\delta\left(\tfrac12\int_0 S_{ab}\bar q^{ab}\right),
$$

最后用 $\delta\bar q^{ab}=-\Omega\Pi^{abcd}\delta q_{cd}$、$\delta S=0$。这验证了 (219)–(224) 的 $Q_S$。另外四族为

$$
\Omega_\alpha=\int_0\alpha\Omega,\qquad m_\beta=-\int_0\beta\Omega\mu,\qquad
L_A=\int_0A_a\ell^a,\qquad p_B=-\int_0B^a\widetilde\pi_a .
$$

v2 (236) 前修正了 v1 (231) 前 $m_\beta$ 定义的负号；$p_B$ 的负号在两版 (242)/(247) 都由括号次序确定。$X_{m_\beta}\Omega=\beta\Omega$ 使第一项多出 $\tfrac12\int_0\beta\Omega\sigma:\widehat\Delta$，故需 $\Pi X_{m_\beta}q=-P[\beta\sigma]$ 才由末项抵消。这也解释了 (248) 为何同时限制 $S,\beta\sigma,W[B]$ 的源，而单靠涂抹函数远离端点不够。

还有三处复用时要区分：

1. **指标。** $X_{L_A}\widetilde\pi_b=q_b{}^a A_a$，故 (185), (373) 的 $q_b{}^a$ 正确；[v2 (252)](https://arxiv.org/html/2608.14449v2#S5.E252) 仍沿用 v1 (246) 中转置的 $q_a{}^b$。例如 $k=dv,\ \ell=\partial_v+U^A\partial_A$ 时 $q_v{}^A=-U^A$ 而 $q_A{}^v=0$。
2. **非零加速度时的分部积分。** 按 (9), (13), (71)，水平向量满足 $(D_a-\omega_a)V^a=(\bar D_a+\varphi_a)V^a$。故忽略边界时，取 $V^a=\delta\ell_b\wedge\widehat\Delta^{ab}$，(203) 中的 $\int_{\mathcal N}\varepsilon_{\mathcal N}[(\bar D_a+\varphi_a)\delta\ell_b]\wedge\widehat\Delta^{ab}$ 应为 $-\int_{\mathcal N}\varepsilon_{\mathcal N}\delta\ell_b\wedge\bar D_a\widehat\Delta^{ab}$，而 (204) 写作 $\bar D_a-\varphi_a$。例如 $q_{AB}=\delta_{AB}$、$k=e^b dV$、$\ell=e^{-b}\partial_V$ 时，$e^b(\partial_A+\partial_A b)\delta\ell_B=\partial_A(e^b\delta\ell_B)$，确实不剩额外的 $-\partial_A b$。这里按 (23) 将 $\bar D$ 作用在普通水平张量上；坐标密度的 $ (\partial-\varphi)(\Omega P)$ 不能直接读成 $\Omega(\bar D-\varphi)P$。因此一般 $\varphi\ne0$ 时 (204), (210), (256) 的协变改写尚有此差异，上面独立反演限于 $k=dv$。
3. **定义域。** (174) 随 $q,\ell$ 改变，(219) 却用 $\delta S=0$。某一点相容的固定 $S$ 不必在邻域内处处相容；若随场投影，$\delta Q_S$ 多出 $\tfrac12\int_0\bar q^{ab}\delta S_{ab}$。在受限测试空间上相等也不唯一决定任意点源上的延拓。因此这里得到的是给定逆和容许生成元上的核，不是所有局域函数上都已证明闭合的 Poisson 代数。

最后，附录 E (436)–(443) 的坐标字典是 $ds^2=2e^\alpha dv(dr-Fdv)+q_{AB}(d\theta^A-U^Adv)(d\theta^B-U^Bdv)$，$F|_{r=0}=0$。在 $r=0$，$k=dv$，$\ell=\partial_v+U^A\partial_A$，故 $\theta_{AB}=\tfrac12\partial_v q_{AB}+D_{(A}U_{B)}$，$\theta=\ell(\ln\sqrt{\det q_{AB}})+\partial_AU^A$。原文给出 $\kappa=\ell(\alpha)+\partial_r F$，$\pi_A=(\partial_A\alpha+e^{-\alpha}q_{AB}\partial_rU^B)/2$。若一开始就在整个场空间固定 $U^A=0$，便丢掉 $-\widetilde\pi_A\delta U^A$，也看不见 (106) 的差项。§5.4 末与共转解空间及双零面自由数据的比较只说明约化阶段不同。§6 留下的 Einstein 约束约化、非零 corner 通量下的扩展、跨焦散延拓和量子反常都还不由这些运动学括号决定。
