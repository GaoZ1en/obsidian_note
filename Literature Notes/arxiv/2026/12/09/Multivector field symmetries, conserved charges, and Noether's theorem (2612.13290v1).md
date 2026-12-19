---
paper id: 2612.13290v1
title: "Multivector field symmetries, conserved charges, and Noether's theorem"
authors:
  - Manuel de León
  - Marco D. Maceda
  - Jordi Gaset
  - Rubén Izquierdo-López
publication date: 2026-12-08T14:38
abstract: |-
  The paper uses special Dirac–Hamiltonian forms on first jet bundles to describe classical charges integrated over submanifolds of codimension greater than one, compare their graded bracket with the covariant phase-space bracket, and establish a multivector Noether theorem. Maxwell, Abelian Chern–Simons and four-dimensional BF theory illustrate the formulas.
comments: "56 PDF pages"
url: https://arxiv.org/abs/2612.13290v1
summary: "把闭支撑上的 CPS 括号化成有向交集上的局域括号，给 BF/CS 区域缝合提供可计算的基准。"
tags: []
---

# 截面交集上的 Poisson 括号

普通 Noether 流对 Cauchy 面积分。本文问的是：能否直接处理 Wilson 环、通量面乃至它们相交后留下的曲线？关键结果 (127)–(132) 不是把维数较低的积分直接宣布为 Hamiltonian，而是把**支撑的横截相交**与**线性化方程容许的 Hamiltonian 向量**分别处理。下面取 [v1](https://arxiv.org/pdf/2612.13290v1)，PDF 页与印刷页相同。初始应用应当是无边闭支撑的 CS/BF，而不是带端点的区域角。

## 一阶 jet 上的形式及其通量方程（§§2–3.2，pp. 5–20）

设 $\pi:E\to\mathcal M$，$\dim\mathcal M=n$，$J^1\pi$ 的坐标为 $(x^\mu,y^i,y_\mu^i)$。$C^i=dy^i-y^i_\mu dx^\mu$ 在 $j^1\phi$ 的拉回下消失。若 $L=\mathcal L d^nx$，Poincaré–Cartan 形式及其微分为

$$\Theta_L=L+\frac{\partial\mathcal L}{\partial y_\mu^i} C^i\wedge d^{n-1}x_\mu,\qquad \Omega_L=-d\Theta_L.$$

解满足 $(j^1\phi)^*\iota_V\Omega_L=0$（$V$ 垂直）；截面上把 $\Omega_L$ 缩并两次再拉回积分得到 $\omega_L$。本文取 $dF=\omega_L(X_F,\cdot)$、$\{F,G\}=\omega_L(X_F,X_G)=-dG(X_F)$。若笔记中采用由 $\delta\theta$ 得到的场空间二形式，要对照这里的 $-d\Theta_L$，不能只比最终括号的正负。

对普通流，先把 Legendre 数据里的纯体积坐标商掉：简化 Legendre 映射只取 $p_i^\mu=\partial\mathcal L/\partial y^i_\mu$，不取能量坐标；拉回 canonical graded Dirac 结构给 (27)–(32)。对 $\alpha\in\Omega^{a-1}(J^1\pi)$，其推广是

$$d\alpha+\epsilon_\alpha=\iota_{X_\alpha}\Omega_L,
\qquad X_\alpha\in\Gamma(\wedge^{n+1-a}TJ^1\pi)\text{ 至少一腿垂直},$$

$\epsilon_\alpha$ 为 semi-basic（有水平腿但系数可依赖场/jet）；basic 则是从底流形拉回，两者不能互换。缩并为 $\iota_{U\wedge V}=\iota_V\iota_U$。$\Omega_L$ 至多含两条垂直一形式；双垂直部分缩并只给 semi-basic 项，三垂直缩并为零。graded bracket 是 $\{\alpha,\beta\}=(-1)^{n-b}\iota_{X_\alpha\wedge X_\beta}\Omega_L$（(44)），度数为 $a+b-n-1$；两个 $X$ 至少各有一条垂直腿，故用于括号的正是两个一次垂直部分。

对闭 $(a-1)$ 维支撑 $\mathcal A$，定义 $F_{\alpha,i}[\phi]=\int_{\mathcal A}(j^1\phi\circ i)^*\alpha$。把 $i$ 变成 $i_\lambda$，差等于 $\int_{\mathcal A\times[0,1]}(j^1\phi\circ i)^*d\alpha$。要使变形通量由一阶而非二阶 jet 决定，需 $(j^1\phi)^*d\alpha$ 等于给定 semi-basic $a$ 形式沿图的值。Theorem 1 在两个条件下把它等价成“所有闭 basic $(n-a)$ 形式 $\varepsilon$ 都使 $\varepsilon\wedge\alpha$ 为 Dirac–Hamiltonian 模接触项”：拉回 $d\alpha$ 仿射依赖二阶 jet，且每个满足逐点 EOM 的 holonomic 二阶 jet 都可由局域解实现。证明先乘 $\varepsilon$ 把通量条件升到顶阶；顶阶在允许二阶 jet 的仿射空间上为零，故是 EOM 的线性组合，剩余拉回为零的项入接触理想。可选接触项为零才叫 *special*。这一步不是一般 PDE 的解存在定理。

## 从 special 条件取得 Hamiltonian 向量与阶乘（§§3.3–3.4，pp. 20–28）

Theorem 2 把一族 $\varepsilon$ 得到的顶阶 Dirac 向量合成一个 $X_\alpha$。若把 $\iota_{V_A}\Omega_L$ 的非水平部分写成 $\gamma_A$，逐点重建为 $d\alpha=\iota_{U^A}\gamma_A$ 模 semi-basic，$X_\alpha=V_A\wedge U^A$。在适配基中，$\varepsilon\wedge d\alpha$ 的分量只保留与 $\varepsilon$ 所选多重指标互补的槽；重建 $U^A$ 要除以 $n+1-a$，因为 $d\alpha$ 的同一个斜对称分量可由那 $n+1-a$ 个位置选出。于是 (79)–(84) 给

$$d(\varepsilon\wedge\alpha)=(n+1-a)\iota_{\iota_\varepsilon X_\alpha}\Omega_L\pmod{\text{semi-basic}}.$$

还有一个用于把支撑推到交集的系数。设 $s=n-a,t=n-b>0$，$A=\{\alpha,\varepsilon_0\wedge\beta\}$，$B=\{\varepsilon_0\wedge\alpha,\beta\}$，$Z=\varepsilon_0\wedge\{\alpha,\beta\}$，$\varepsilon_0$ 为闭 basic 一形式。(91)–(92) 利用缩并的 Leibniz 法则和 graded skew 得 $t A/(t+1)+(-1)^t B=Z$、$A+(-1)^t s B/(s+1)=Z$。消 $B$ 即 $A=(t+1)Z/(s+t+1)$。反复外乘 basic 一形式，每次升高一度，先把 $\beta$ 升到 $n-1$ 再换阶，最终将 $\varepsilon_1,\varepsilon_2$ 按顺序提出，得

$$\{\varepsilon_1\wedge\alpha,\varepsilon_2\wedge\beta\}
=\frac{(n+1-a)!(n+1-b)!}{(2n+1-a-b)!}\,\varepsilon_1\wedge\varepsilon_2\wedge\{\alpha,\beta\}.$$

用有向 Poincaré 对偶 $\delta_A$，约定 $\int_A i_A^*\eta=\int_\Sigma\delta_A\wedge\eta$。对闭支撑，Cartan 公式中 $d\iota_V\alpha$ 不贡献，$dF_{\alpha,A}(V)=\int_\Sigma(j^1\phi)^*[\delta_A\wedge\iota_V d\alpha]$。上式的顶阶缩并给截面 Hamiltonian 数据 $(n+1-a)\iota_{\delta_A}X_\alpha$。但正式的 $X_F$ 需解**线性化**场方程，且在 $\Sigma$ 给出相同辛配对 (111)–(112)。Proposition 4 的充分条件是：对任意闭 basic $\varepsilon$，$(n+1-a)\iota_{\iota_\varepsilon X_\alpha}\Omega_L-d(\varepsilon\wedge\alpha)$ 不仅 semi-basic，而是 basic。它是顶阶故闭，蕴含缩并所得向量保持 $\Omega_L$；其投到 $E$ 后作 jet prolongation，差只在 $\partial_{y_\mu^i}$。把这个差作用于 $\iota_{\partial_{y_\mu^i}}\Omega_L$ 中的 contact 一形式，得到速度 Hessian 乘差为零 (124)，故差不改变辛配对。一般情况下不能用“规范不变”代替具体域上的 Hamiltonian 存在证明。

若两支撑闭、紧、同一空间截面且横截，Theorem 3 取 $\delta_{A\cap B}=\delta_A\wedge\delta_B$。一边可用上述平滑闭形式规约后取电流极限，另一边要求 admissible。代入 $-dF_{\beta,B}(X_{F_{\alpha,A}})$ 得 $\int_\Sigma (j^1\phi)^*\{\delta_A\wedge\alpha,\delta_B\wedge\beta\}$；代入阶乘式才变成 $A\cap B$ 上的积分。普通平滑 CPS 并不自动包含这个分布向量；论文的取极限论证须有可接受的电流域（或另行给出同样括号的平滑代表）。横截性控制两个支撑电流相乘，不单独提供双曲演化的正则性。重合支撑、带边支撑、通量和非横截交没有被这个定理处理。

## 高阶 Noether 对称与闭形式（§§4–6，pp. 28–44）

这里“$(p-1)$-symmetry”是用任意闭 basic $(p-1)$ 形式 $\varepsilon$ 缩并 $p$-向量 $X$ 后得到普通的垂直对称；只看恰有一条垂直腿的分量。用闭 $\varepsilon$ 使 Schouten 括号与缩并满足 (144) 的带号 Leibniz 式，反复缩并给成对普通对称的交换子；小矩形的交换流是这个解释的几何版本，不要求为多向量定义一条通常的流。§5 的守恒是解上 $d\alpha=0$ 的拉回意义，故荷对同调类不变，不表示每个 special 形式都已守恒。

提升到 jet 的方程是 $\iota_{(\iota_\varepsilon X)^{(1)}}\Omega_L=\iota_{\iota_\varepsilon X^{(1)}}\Omega_L$，不是两个向量严格相同。若用常系数 $\varepsilon$ 固定升举，再令 $\varepsilon=d(f dx^{\mu_2}\wedge\cdots)$，两边差为 $\partial_\mu\partial_\alpha f\,X^{i\alpha\mu_2\cdots}\partial_{y_\mu^i}$。$f$ 的对称 Hessian 任意，故它落在 $\ker\Omega_L$ 当且仅当 (170) 中 $X^{i\beta\cdots}\partial^2\mathcal L/(\partial y_\alpha^i\partial y_\mu^j)$ 对 $\alpha,\beta$ 反对称。非零的一垂直分量在 $p\ge2$ 时由此要求退化 Lagrangian。对 Maxwell 的 $X=\partial_{A_\mu}\wedge\partial_{x^\mu}$，$\delta A=df$ 产生 $\partial_\mu\partial_\nu f$，其反对称组合为零；xAct 分量中在 $(-+++)$ 重算 Maxwell jet Hessian，秩为 6，整块对称方向确在核中。

若 $(\iota_\varepsilon X)^{(1)}$ 的拉氏变分为 $d(\varepsilon\wedge\gamma)$ 模接触项，且 $\gamma$ 为同一个 semi-basic $(n-p)$ 形式，Theorem 4 构造 $\alpha=p^{-1}\iota_{X^{(1)}}\Theta_L-\gamma$。以论文 p. 38 的右缩并把楔积的号排列后，动量反对称条件 (183) 给 $p$ 个相同贡献，即 $p\iota_{(\jmath_\varepsilon X)^{(1)}}\Theta_L=\varepsilon\wedge\iota_{X^{(1)}}\Theta_L$。再用 Cartan 公式：

$$\iota_{(\jmath_\varepsilon X)^{(1)}}\Omega_L
=-\mathcal L_{(\jmath_\varepsilon X)^{(1)}}\Theta_L
  +d\iota_{(\jmath_\varepsilon X)^{(1)}}\Theta_L
=d(\varepsilon\wedge\alpha).$$

拉回到解左边为零；对所有 $\varepsilon$ 成立才推出 $d\alpha$ 的拉回为零。$p=1$ 时恢复通常 Noether。§6.3 用组成 $X$ 的流生成的小盒子上的面环流解释这个命题：荷差测壁上的总散度，不能把 $X$ 的收缩当成沿一根方向求 Lie 导数。

## Maxwell、CS 与 BF：用 CPS 直接复算（§7，pp. 44–50）

**Maxwell。** 固定背景，$L=-F\wedge *F/2$，局域输入 (215) 为 $\{A,*F\}=-n/2$，$a=2,b=n-1$ 时阶乘为 $2/n$。用 $\theta=-\delta A\wedge *F$，$\omega_L(1,2)=\int_\Sigma(\delta_2 A\wedge\delta_1 *F-\delta_1 A\wedge\delta_2 *F)$。因此闭面的通量 $F_S=\int_S *F$ 的向量在截面移 $A$ 为 $-\delta_S$，不移电通量；$d\delta_S=0$，平滑闭代表下这个移位不改 $F$。$dA_\gamma(X_{F_S})=-\int_\Sigma\delta_\gamma\wedge\delta_S$，故是 $-\mathrm{Int}(\gamma,S)$，与 (218) 同号。若 $S$ 在同一截面内界一个区域，则闭环穿入穿出抵消；非零括号需要非平凡相交类，不是闭面的局域电荷漏失。论文的 Noether 多向量给 $-*F$；移轴方向的归一化不等同于选择 $+F_S$ 作观测量。

**Abelian CS。** $L=\kappa A\wedge dA/(4\pi)$，$\kappa\ne0$，$\theta=-\kappa A\wedge\delta A/(4\pi)$。$\omega_L(1,2)=\kappa\int_\Sigma\delta_1 A\wedge\delta_2 A/(2\pi)$，所以环的 Hamiltonian 向量为 $2\pi\delta_\gamma/\kappa$，并给 $\{A_\gamma,A_{\gamma'}\}=2\pi\mathrm{Int}(\gamma,\gamma')/\kappa$。局域括号 $3\pi/\kappa$ 乘 $2!2!/3!=2/3$ 正好得到这个系数；对 $W=e^{iA_\gamma}$，多一个 $i^2=-1$。取 $\delta A=df$，$\delta L=d[-\kappa df\wedge A/(4\pi)]$，$p=2$ 的 Noether 构造给 $\kappa A/(2\pi)$。在有大规范变换的紧 $U(1)$，$A_\gamma$ 只局域是实值函数，指数化才给全局 Wilson 环。

**两份 Abelian BF。** $L=dA_1\wedge B_1+dA_2\wedge B_2$，$\theta=\sum_i B_i\wedge\delta A_i$，约束 $dA_i=dB_i=0$。在第二个闭面上积 $B_1$，其向量只移 $A_1$ 为 $+\delta_{S_2}$，因为 $\omega_L$ 中含 $+\delta_2 B_1\wedge\delta_1 A_1$。作用到第一个闭面上的 $\int_{S_1} A_1\wedge A_2$，给

$$\int_\Sigma\delta_{S_1}\wedge\delta_{S_2}\wedge A_2=\int_{S_1\cap S_2}A_2.$$

非平凡的是右边仍依赖场，而不是中心数。论文 (244) 的 jet 局域括号为 $3A_2/2$，阶乘 $2/3$ 消去。Sage 检验了上述阶乘与 $T^3$ 上 $dx\wedge dy\wedge dz$ 的交集定向；xAct 分量也复核了 CS 的反对称 jet 动量收缩。取有向三环面单位周期，$\delta_{S_1},\delta_{S_2}$ 的平滑代表 $dx,dy$，$A_2=a_2 dz$，结果正为 $a_2$，不需乘奇异电流。这里取全局实形式或紧规范群的局部坐标。

**用于区域缝合。** 先把上述结果作闭缝基准，再切开。开环的 $\delta_f\int_\gamma A=f(\partial\gamma)$；开面 $\delta_{\Lambda}\int_S B=\int_{\partial S}\Lambda$。在 $dF$ 中 (104)→(105) 原来丢掉的 $\int_{\partial A}\iota_V\alpha$ 必须恢复，Poincaré 对偶也不再闭。可先在 Abelian BF 中加入边自由度或指定相对边界条件，再核对缝合腿的辛结构是否重现闭面括号。原文没有证明加了这些边条件后的广义 Theorem 3；也没有把多向量对称与一般量子高形式全局对称等同。
