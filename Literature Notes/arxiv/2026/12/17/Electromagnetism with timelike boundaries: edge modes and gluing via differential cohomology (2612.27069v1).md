---
paper id: 2612.27069v1
title: "Electromagnetism with timelike boundaries: edge modes and gluing via differential cohomology"
authors:
  - Daan W. Janssen
  - Filippo Nava
  - Kasia Rejzner
publication date: 2026-12-16T17:56:14Z
abstract: |-
  We study electromagnetism and higher $U(1)$ gauge theories on spacetimes with timelike boundary, focusing on the problem of cutting and gluing of configurations and observables, using a formulation where the edge modes naturally occur on the boundary. We describe gauge equivalence classes of fields by relative Cheeger-Simons differential characters, i.e. principal $U(1)$-bundles with connection together with a trivialisation over a gluing interface. On our field configurations, we impose Robin-type dynamical boundary condition (rDEM) interpolating between perfectly magnetic and electric conducting boundary conditions and quantise the resulting theory. Among the symmetries of the action, we identify an important class (which we call flat symmetries), generalizing electric higher-form symmetries. Flat observables are central and give superselection sectors labelled by relative magnetic fluxes. We prove an off-shell gluing theorem, both classically and in algebraic quantum field theory setting. Finally, thickening the interface gives an action of Stueckelberg type, which is a limiting case of scalar electrodynamics. At a technical level, we further develop the theory of relative differential characters.
comments: "70 pages, 1 figure"
url: https://arxiv.org/abs/2612.27069v1
summary: "相对平凡化的共同变换构成拼接核；两侧可观测量的乘积须在核上平凡，且反射壁的 Peierls 括号不能由这一离壳条件拼出。"
tags: []
---

# 两侧都选了平凡化，拼接时还要除掉什么？

[原文 v1](https://arxiv.org/html/2612.27069v1) 的 Theorem 3.15 先拼出一个**仍带界面平凡化**的整体场，再忘掉平凡化。Theorem 4.11 在对偶方向要求两侧可观测量的乘积在遗忘映射的核上为一。这两个定理都不使用场方程。尤其不能从它们推出两套有反射壁的 Maxwell 传播子拼成没有内壁的传播子。这个区别可以直接从 (3.15) 的外法向检验。

## 相对 holonomy

[§2.2，(2.16)–(2.30)](https://arxiv.org/html/2612.27069v1#S2.SS2)。$i:\mathcal X\hookrightarrow\mathcal M$，$k\ge2$。在相对链与相对形式上分别取

$$
\partial_i(s,t)=(\partial s+i_*t,-\partial t),\qquad
 d(A,\varphi)=(dA,i^*A-d\varphi).
$$

这是对偶的：$\int_{\partial s+i_*t}A-\int_{\partial t}\varphi=\int_s dA+\int_t(i^*A-d\varphi)$。场 $h\in\widehat H^k(\mathcal M,\mathcal X;\mathbb Z)$ 是相对 $(k-1)$-cycle 到 $U(1)$ 的同态，满足

$$
h(\partial_i(s,t))=\exp 2\pi i\left(\int_s F+\int_t\eta\right),\qquad
 F=\operatorname{curv}h,\quad\eta=\operatorname{cov}h.
$$

相对闭链的周期为整数；在无穷小边界上再用 $\partial_i^2=0$ 得 $dF=0,\ i^*F=d\eta$。特别地 $\eta$ 不必为零。$k=2$ 时这是带联络的线丛连同在 $\mathcal X$ 上的平凡化，不要求所选截面平行。相对类平凡时 $h=\iota[A,\varphi]$，$A$ 是一形式，$\varphi$ 是实函数；从 $p$ 到 $q$ 的路径 $\gamma$ 给

$$
h(\gamma,p-q)=\exp 2\pi i\left(\int_\gamma A+\varphi(p)-\varphi(q)\right).
$$

故 $(d\Lambda,i^*\Lambda)$ 平移不改变任何读数，$(d\Lambda,0)$ 却改变 $\eta$，除非 $d i^*\Lambda=0$。对一般 $k$，以下两个正合列分别固定拓扑扇区和固定曲率资料（省略相对空间对）：

$$
\begin{aligned}
0&\to\Omega^{k-1}/\Omega_{\mathbb Z}^{k-1}\xrightarrow{\iota}\widehat H^k\xrightarrow{\operatorname{char}}H^k(\mathbb Z)\to0,\\
0&\to H^{k-1}(U(1))\xrightarrow{\kappa}\widehat H^k\xrightarrow{(\operatorname{curv},\operatorname{cov})}\Omega_{\mathbb Z}^k\to0.
\end{aligned}
$$

$\Omega_{\mathbb Z}$ 是相对整周期闭形式。第一列中整数格离散，所以切空间只商去 $d\Omega^{k-2}$；第二列中的平坦平移保持 $(F,\eta)$，但可改变 holonomy，甚至由 Bockstein 改变 torsion 类。它的边界部分为 $H^{k-2}(\mathcal X;U(1))/\operatorname{im}i^*$，商掉这部分才得到体内 $i^*$ 的核，直和写法另需劈裂。见 Definitions 3.3–3.5。

## 时壁上的变分与角项

[§§3.3–3.4](https://arxiv.org/html/2612.27069v1#S3.SS3)。取有限型、整体双曲的 $n$ 维时空，号差 $(-,+,\ldots,+)$。$\Gamma$ 是类时壁，$\mathcal X\subseteq\Gamma$，$\mathcal X'=\Gamma\setminus\mathcal X$。以下 $\delta$ 留给场空间微分，原文余微分写作 $d^\dagger$，$\mathsf n=i^*\iota_\nu$ 用外单位法向，$i^**F=*_{\mathcal X}\mathsf n F$。沿用 (3.12) 的**正号**，$c_\partial$ 的量纲为逆长度：

$$
S=\frac12\int_{\mathcal M}F\wedge *F+
\frac{c_\partial}{2}\int_{\mathcal X}\eta\wedge *_{\mathcal X}\eta .
$$

非紧区域先取紧支变分。固定度规，$\delta F=d\alpha,\ \delta\eta=i^*\alpha-d\psi$。在有限 slab 上，$\alpha$ 次数 $k-1$，$\psi$ 次数 $k-2$，两次分部积分给

$$
\begin{aligned}
\delta L&=(-1)^k\alpha\wedge d*F+d\Theta,\qquad \Theta=\alpha\wedge *F,\\
 i^*\Theta+\delta\ell&=i^*\alpha\wedge(i^**F+c_\partial *_{\mathcal X}\eta)
 +(-1)^k c_\partial\psi\wedge d*_{\mathcal X}\eta+d c,\\
 c&=-c_\partial\psi\wedge *_{\mathcal X}\eta .
\end{aligned}
$$

在 $\mathcal X'$ 只余 $i^*\Theta$。因而除 $d*F=0$，自由壁变分给

$$
\mathsf n_{\mathcal X}F+c_\partial\eta=0,\quad c_\partial d^\dagger_{\mathcal X}\eta=0,\quad
\mathsf n_{\mathcal X'}F=0,\quad c_\partial\mathsf n_{\partial\mathcal X}\eta=0.
$$

最后一式来自 $\mathcal X$ 的侧缘，不能用来删去时间端点。区分 (3.18) 只加 Robin 和侧缘限制的离壳场与满足全部方程的解。$c_\partial=0$ 是 PMC；作者以 $\eta=0$ 规定无限耦合端，从而 $i^*F=0$（PEC），反向只知 $d\eta=0$。有限非零耦合下只平移 $A\to A+d\Lambda$ 一般改了 Robin 数据，不能当作同一相空间的对称性。

设 $\mathcal X_\Sigma=\mathcal X\cap\partial\Sigma$，定向取自 $\partial\Sigma$，与时壁的端面相反。壁上 $c=\psi\wedge i^**F$。于是按本地 Harlow–Wu 约定，(3.29)–(3.30) 为

$$
\begin{aligned}
\theta_\Sigma(\alpha,\psi)&=\int_\Sigma\alpha\wedge *F-\int_{\mathcal X_\Sigma}\psi\wedge *F,\\
\Omega_\Sigma(1,2)&=\int_\Sigma(\alpha_2\wedge *d\alpha_1-\alpha_1\wedge *d\alpha_2)\\
&\quad-\int_{\mathcal X_\Sigma}(\psi_2\wedge *d\alpha_1-\psi_1\wedge *d\alpha_2).
\end{aligned}
$$

这里省略拉回。壁上 $\omega=d\delta c$，故两截面的 $\Omega_\Sigma=\delta\theta_\Sigma$ 相等，假设无额外无穷远通量。若整体换成常用 $-F\wedge *F/(2e^2)$ 并等比例改变壁项，势、辛形式和固定向量场的荷同时乘 $-1/e^2$。原文 (4.34) 用 $\Omega(\Xi_W,\cdot)=\delta W$，与本地 $\Omega(\cdot,X_W)=\delta W$ 的向量场差一负号，勿再交换 (3.30) 的两个变分。

对闭相对形式 $dA_\xi=0,\ i^*A_\xi=d\varphi_\xi$，平移不变性给 $\mathcal L_\xi\theta=0$，故

$$
\delta Q_\xi=\Omega(\delta,\xi),\qquad
Q_\xi=\int_\Sigma A_\xi\wedge *F+c_\partial\int_{\mathcal X_\Sigma}\varphi_\xi\wedge *_{\mathcal X}\eta .
$$

若代表元增加 $(d\Lambda,i^*\Lambda-d\nu')$，体项只留下 $\int_{\partial\Sigma}\Lambda\wedge *F$。$\mathcal X'$ 上为零，余项与角上的 $i^*\Lambda$ 消去；$d\nu'$ 分部积分后由 $d*F=0$ 与侧缘条件消去。这也检验了角项的符号。$Q_\xi$ 标记在实上同调上，整数类的单位时间流虽为恒等，生成元仍可非零。两个平坦方向的 $\Omega$ 为零。$c_\partial=0$ 时额外的边界平移也退化；$c_\partial\ne0$ 时作者没有证明弱非退化。

紧 $\Sigma$ 上按 (3.35) 的 Lefschetz 对偶，电荷用 $H_{n-k}(\Sigma,\mathcal X'_\Sigma;\mathbb R)$ 的代表 $S-\mathcal R$ 表示，$\mathcal R$ 在 $\mathcal X_\Sigma$，故

$$
 Q^{(e)}_h=\int_S *F+c_\partial\int_{\mathcal R}*_{\mathcal X}\eta,
\qquad Q^{(m)}_h(s,t)=\int_s F+\int_t\eta\in\mathbb Z.
$$

后式用的是 $(\mathcal M,\mathcal X)$ 的相对整 $k$-cycle，无需场方程；前式需要 Maxwell 方程和互补壁上的 PMC。两种荷的相对空间不同。

## 忘掉共同平凡化

[§3.5，(3.38)–(3.47)](https://arxiv.org/html/2612.27069v1#S3.SS5)。令 $\mathcal M=\mathcal M_1\cup_{\mathcal X}\mathcal M_2$。相对场可拼的条件是

$$
\eta_1=\eta_2,\qquad j^\infty_{\mathcal X}F_1=j^\infty_{\mathcal X}F_2
$$

（同一 collar 坐标，不是用两个外法向比较法向导数）。切开相对链，新增切口以反定向抵消，故光滑拼出的 $(F,\eta)$ 仍有整周期。取一个具有这些曲率资料的 $h_0$。每侧差值 $h_j-i_j^*h_0=\kappa(a_j)$ 平坦；因交叠的相对对收缩到 $(\mathcal X,\mathcal X)$，Mayer–Vietoris 给

$$
H^{k-1}(\mathcal M,\mathcal X;U(1))\simeq\bigoplus_j H^{k-1}(\mathcal M_j,\mathcal X;U(1)).
$$

所以 $r(h_1,h_2)=h_0+\kappa(a_1\oplus a_2)$ 唯一，换 $h_0$ 的平坦差在第二项中抵消。这一步是同构。第二步 $\breve p(h)(z)=h(z,0)$ 忘掉平凡化。由 (3.42) 得

$$
\ker(\breve p\circ r)\simeq
\frac{\widehat H^{k-1}(\mathcal X;\mathbb Z)}{\kappa i^*H^{k-2}(\mathcal M;U(1))}.
$$

$k=2$ 时分子是所有 $\mathcal X\to U(1)$ 的光滑映射，分母只是从整体延来的局部常数。$H^k(\mathcal X;\mathbb Z)=0$ 是满射的充分条件；逐场的障碍是整体特征类在界面上的限制。不能因界面可平凡化就宣布核为零。

两个例子检验哪一步丢资料。两盘拼球且两侧均有全局实 $\varphi_j$ 时，$\int_{S^2}F=\oint d(\varphi_1-\varphi_2)=0$，非零磁数要求非平凡的**相对**类，不要求盘上绝对丛非平凡。两个圆柱沿两端拼环面，$H^1(S^1\times I,S^1\times\partial I;U(1))=U(1)$。固定 $F=\eta=0$，给两条横穿路径指定相位 $e^{2\pi i\theta_j}$，拼出的横向圈仍测到 $e^{2\pi i(\theta_1+\theta_2)}$。只匹配曲率便会漏掉这个自由度。

**在壳的反例（另算）。** 同一光滑场的两侧外法向相反，故 $\mathsf n_1 F_1+\mathsf n_2 F_2=0$。若分别保留两份 rDEM 壁，代入得到 $(c_{\partial,1}+c_{\partial,2})\eta=0$。两耦合均正便同时强迫 $\eta=0$ 和 $\mathsf n_j F_j=0$。例如平直时空以 $x=0$ 切开，$A=E x\,dt$、$\varphi_j=0$，在体内解 Maxwell 方程且满足全部离壳匹配条件，但 $\mathsf n_j F_j=\pm E\,dt$，不满足任一侧 Robin 条件。此为局部例子，不要求常场有有限总能量。透明拼接需先撤掉人工壁动力学，或另证两边响应抵消；即使取相反耦合也不能直接使用附录 B 的双侧正耦合定理。

## 哪些乘积是整体可观测量？

[§4.1–4.3](https://arxiv.org/html/2612.27069v1#S4.SS2)，[附录 A](https://arxiv.org/html/2612.27069v1#A1)。以紧支微分特征 $W\in\widehat H^{n-k+1}_{c,\mathcal X}(\mathcal M;\mathbb Z)$ 配对。支撑 $K$ 可碰到 $\mathcal X^\circ$，不碰时壁余部和侧缘。在 $\mathcal M\setminus K$ 上选平行相对代表 $\bar W$，$f=\operatorname{curv}\bar W$。取实上链提升 $\tilde h,\widetilde W$，$I$ 表示积分上链，$c_h=I(F,\eta)-d_{\rm cochain}\tilde h$ 为整上链。定义 A.5 的乘积由

$$
 T_{h,W}=\tilde h\smile If+(-1)^k c_h\smile\widetilde W+\bar B((F,\eta),f)
$$

给出。对前两项取上边缘，$c_h\smile If$ 消去，余下 $I(F,\eta)\smile If-c_h\smile c_W$；同伦 $\bar B$ 将第一个杯积改为楔积的积分。这使模整数取值只依赖微分特征。把 $h\odot\bar W$ 作用在包住 $K$ 的混合基本类上，即 (A.34)；在 $\mathcal X$ 上该链分量是诱导边界链的**负**。因此 (4.14)、(4.16) 的两种平凡化分别给

$$
\begin{aligned}
 \iota[w](h)&=\exp\left[2\pi i(-1)^k\left(\int_{\mathcal M}F\wedge w-\int_{\mathcal X}\eta\wedge i^*w\right)\right],\\
 W(\iota[A,\varphi])&=\exp\left[2\pi i\left(\int_{\mathcal M}A\wedge f-\int_{\mathcal X}\varphi\wedge i^*f\right)\right].
\end{aligned}
$$

第二式加 $(d\Lambda,i^*\Lambda)$，因 $df=0$ 两项恰消。一般 $h$ 没有全局势，不能用第二式替代整个配对。例如 $W(\kappa\Phi)$ 读出 $\Phi\smile\operatorname{char}W$；反过来平坦探针 $\kappa\Delta$ 读出 $(-1)^k\operatorname{char}h\smile\Delta$，还包括实曲率看不到的挠信息。

在 $H^k(\mathcal X;\mathbb Z)=0$ 下取 $h$ 的任一对提升。要使

$$
 W(h)=W_1(h_1)W_2(h_2)
$$

与提升无关，充要条件是 $W_1(i_1^*\breve i\phi)W_2(i_2^*\breve i\phi)=1$ 对所有 $\phi\in\widehat H^{k-1}(\mathcal X;\mathbb Z)$ 成立。还要 $j^\infty f_1=j^\infty f_2$，才能在 $h=\iota[A]$ 上将两侧指数合成 $2\pi i\int_{\mathcal M}A\wedge f$，从而得到光滑特征，应用文中引用的光滑 Pontryagin 对偶。反过来从整体紧支代表限制到两侧，Lemma A.13 把混合基本链切成两块，新增的 $\mathcal X$ 链反向抵消。乘积与拉回相容，故 (4.23) 成立，给出满射。**保光滑和在核上平凡是两条条件**，后者还要检查不连通的平凡化变换。

拼接满射也不等于加性。对任意开覆盖，$\iota[w]=\prod_j\iota[\rho_j w]$ 由单位分解成立；反向选小球和半球覆盖，$2\le k\le n$ 时这些片上的 $H_c^{n-k+1}$ 为零，局部生成元都无特征类。故 (4.27) 的加性代数正是平凡类代数。同类的 $W_1W_2^{-1}$ 在其中，每一类选一个代表即可恢复其余生成元，但没有由此指定自然劈裂。

## 从壁问题到 Peierls 括号

[§4.4](https://arxiv.org/html/2612.27069v1#S4.SS4)。将上式在 $h$ 处求导得

$$
\frac{\delta W(\alpha,\psi)}{2\pi iW(h)}=\int_{\mathcal M}\alpha\wedge f-\int_{\mathcal X}\psi\wedge i^*f,
\qquad j_W=-*^{-1}f,\quad d^\dagger j_W=0.
$$

在 $\Omega$ 上用 Stokes 比较源支撑前后的两截面。取齐次线性解 $(\alpha,\psi)$、有源解 $(\xi,\zeta)$，后者 $d^\dagger d\xi=j_W$。壁的双线性项中 $\mathsf n d\xi+c_\partial(i^*\xi-d\zeta)=0$ 消去与 $\mathsf n d\alpha$ 配对的一项；剩下

$$
 -\int_{\mathcal M}\alpha\wedge *j_W+\int_{\mathcal X}\psi\wedge i^**j_W,
$$

正是上式。Lorenz 与壁上 unitary 规范 $d^\dagger\xi=0,\ \zeta=0$ 把问题化为 (4.40)。$G^+$ 为迟滞，$G^-$ 为超前。在未来截面迟滞解给全部响应，过去截面超前解给其负；差 $G_\Gamma=G^+-G^-$ 是齐次解，故 $\Xi_W=2\pi iW(h)[G_\Gamma j_W,0]$。置零的是某个代表的 $\zeta$，不是删去 $\psi$ 的耦合。

**[附录 B，Theorem B.1](https://arxiv.org/html/2612.27069v1#A2) 的范围。** $k=2$，整个光滑类时边界 $\mathcal X=\partial\mathcal M$，常数 $c_\partial>0$，光滑紧支守恒一形式 $j$，$\Box=dd^\dagger+d^\dagger d$。没有固定初末类空壁。记 $\mathsf t=i^*$。Lorenz 解的 Robin 条件给

$$
c_\partial d^\dagger_\partial\mathsf t A=-d^\dagger_\partial\mathsf n dA=\mathsf n j,
$$

不是可独立指定的第二个边界源。要传播 Lorenz 约束，先按 Lemma B.2 解 $\Box C=j,\ b=\mathsf n C$，

$$
\begin{aligned}
 \mathsf n dC+c_\partial\mathsf t C+d_\partial b&=0,\\
 \Box_\partial b+c_\partial(d^\dagger_\partial\mathsf t C-\mathsf t d^\dagger C)&=\mathsf n j.
\end{aligned}
$$

设 $u=d^\dagger C$。对体方程取法向得 $\mathsf n j=\partial_\nu u+c_\partial d^\dagger_\partial\mathsf t C+\Box_\partial b$，相减即 $(\partial_\nu+c_\partial)u=0$。又 $\Box u=0$，迟滞唯一性给 $u=0$。解 $\Box\phi=0,\ \mathsf t\phi=b/c_\partial$，便有 $A=C+d\phi$，$c_\partial\mathsf t d\phi=d_\partial b$ 恰补回所需 Robin 项。反向从 $A$ 解 $(\partial_\nu+c_\partial)\phi=\mathsf n A$ 的齐次波动问题，恢复相同的 $C$，给出唯一性。

Lemma B.2 的正性可由 (B.6) 看出。外向坐标 $r\le0$ 下 $\mathsf n dC=\partial_r C_T-d_\partial b$，切分量满足 Robin，法分量给 $\Box_\partial b+c_\partial\partial_r C_r=h+\Pi(C)$，$\Pi$ 零阶。忽略低阶项，在平直 collar 将体波方程乘 $\dot C$，法分量的能量通量是 $\dot b\,\partial_r C_r$；将壁方程乘 $\dot b/c_\partial$ 正好抵消，储存的能量含

$$
\frac1{2c_\partial}\int_{\partial\Sigma}(|\dot b|^2+|\nabla_{\partial\Sigma}b|^2)
+\frac{c_\partial}2\int_{\partial\Sigma}|C_T|^2 .
$$

这里是对辅助系统用正定纤维范数的估计，不是电磁应力张量。论文在 $H^1(\Sigma)\oplus H^1(\partial\Sigma)$ 的迹匹配子空间作 Galerkin 估计，(B.9)–(B.14) 用边界椭圆方程先提高 $b$ 的正则性再回代体方程；(B.15)–(B.23) 合并两个因果能流，在过去锥用 Grönwall 得有限传播，再由唯一性粘合紧 slab。上面重算了约束与主部抵消，变系数估计沿用该引理；部分壁、高阶形式和非正耦合均不在证明内。

Green 恒等式中两解 Robin 项反对称相消，所以 $(G^+)^*=G^-$。从 $\delta W_1(\Xi_{W_2})$ 得 $(2\pi i)^2W_1W_2\int G_\Gamma j_2\wedge f_1$，利用 $f_1=-*j_1$ 和 $G_\Gamma^*=-G_\Gamma$，

$$
\begin{aligned}
\{W_1,W_2\}&=-4\pi^2 W_1W_2\langle G_\Gamma j_1,j_2\rangle,\\
 W_1\star W_2&=W_1W_2\exp[-2\pi^2 i\langle G_\Gamma j_1,j_2\rangle].
\end{aligned}
$$

这是 (4.43)–(4.45) 的号数。若要把两侧普通张量积的乘法传给整体，至少要对任意两组相容探针比较整体的 $\langle G j,j'\rangle$ 和两侧的 $\sum_a\langle G_a j_a,j'_a\rangle$。Weyl 相位相等对可连续缩放的平凡探针要求这两个数相同。取两探针分别紧支在接缝两侧内部，分侧之和恒零，而整体允许跨缝因果传播。故 Theorem 4.11 所证的乘法不能径直换成 $\star$；[§6](https://arxiv.org/html/2612.27069v1#S6) 明列此为未解问题。

平坦**探针**有 $j_W=0$，故中心包含 $\kappa H^{n-k}_{c,\mathcal X}(\mathcal M;U(1))$，不保证恰等。没有加入能改变磁通的 ’t Hooft 算符。磁通态要求在这些中心元上取 $(-1)^k B\smile\Delta$ 对基本类的值，$B\in H^k(\mathcal M,\mathcal X;\mathbb Z)$。反之平坦**场平移**可作用在带荷 Wilson 算符上：取 $dw=0,\ i^*w=0$ 且 $(G_\Gamma d^\dagger w,0)$ 相对闭，(4.53)–(4.55) 以 $U^{(e)}_{t,w}=\iota[t*w]$ 共轭 $W$，两次 Weyl 相位相乘，得到

$$
 W\big(\iota[2\pi(-1)^{k+1}t G_\Gamma d^\dagger w,0]\big)\,W .
$$

这只到达恒等分支。定电通态规定 $\langle U^{(e)}_{t,w}\rangle=e^{2\pi it\langle E,[w]\rangle}$，$E\in H^{n-k}(\mathcal M,\partial\mathcal M\setminus\mathcal X;\mathbb R)$。Definitions 4.18–4.19 是态的条件，不是正线性泛函的存在性或 Hadamard 拼接定理。

## 把平凡化延进 collar

[§5，(5.1)–(5.10)](https://arxiv.org/html/2612.27069v1#S5)。取 $\widetilde{\mathcal X}\simeq\mathcal X\times[0,1)$，固定支撑在其内且壁上为一的 $\chi$。$k=2$，$\Psi=\chi e^{-2\pi i\varphi}$，则

$$
 (d+2\pi i A)\Psi=e^{-2\pi i\varphi}(d\chi+2\pi i\chi\eta),\qquad \eta=A-d\varphi.
$$

模平方交叉项消失，去掉固定的 $|d\chi|^2$ 项，标量动能系数 $c/2$ 产生 $\frac12\int m_\chi^2\eta\wedge *\eta$，$m_\chi^2=4\pi^2 c\chi^2$，另保留薄壁作用量。变分为 $(\alpha-d\psi)\wedge j_\chi$，$j_\chi=m_\chi^2*\eta$，所以 $d*F=-j_\chi,\ dj_\chi=0$，壁的 $c_\partial d*_{\mathcal X}i^*\eta=i^*j_\chi$。新增端点势 $-\int_\Sigma\psi j_\chi$，荷相应多出 $-\int_\Sigma\varphi_\xi j_\chi$。这正补偿了 $\int_\Sigma d\Lambda\wedge *F$ 分部积分产生的 $+\int_\Sigma\Lambda j_\chi$。裸电通量只在绕开带电层的同调变形下不变。壁上可取 $\varphi=0$ 不等于整个 collar 内都能同时取 unitary 与 Lorenz 规范；(5.8) 的体方程仍有源。作者给出厚界面的配对 (A.39)，没有构造其动力学可观测量代数。
