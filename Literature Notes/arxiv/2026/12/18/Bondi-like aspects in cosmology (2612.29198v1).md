---
paper id: 2612.29198v1
title: Bondi-like aspects in cosmology
authors:
  - Andrea Campoleoni
  - Arnaud Delfante
  - Nicolas Maindiaux
publication date: 2026-12-17T17:24:40Z
abstract: |-
  We revisit the characterisation of asymptotically FLRW spacetimes supporting BMS-like symmetries at null infinity, whose backgrounds are conformal to Minkowski spacetime. Analysing Einstein's equations in an analogue of the Bondi gauge, in arbitrary spacetime dimension and in the presence of generic matter fluctuations, we show that an expansion in powers of the radial coordinate generically captures neither gravitational radiation reaching null infinity nor the counterparts of the Bondi aspects of asymptotically flat spacetimes: both require supplementing it with an expansion in powers of the conformal factor. We then show that, in the absence of gravitational radiation, the resulting Bondi-like aspects allow one to define asymptotic charges generating the BMS-like symmetries. We illustrate these features in three and four spacetime dimensions with a number of examples, including a minimally coupled massless scalar field and perfect fluids.
comments: "65 pages + appendices"
url: https://arxiv.org/abs/2612.29198v1
summary: "在无引力辐射的三、四维非共振分支，Einstein–Hilbert 表面荷的有限项与 Coulomb 数据配对，物质势在微分同胚方向上的 Ricci 项恰好补足荷代数与通量律，但一般变分上的 Hamiltonian 可积性仍取决于物质及边界处方。"
tags: []
---

# 零无穷远处的两个径向尺度

四维空间平坦的减速膨胀宇宙中，固定推迟时间 $u$，球面的面积半径是 $\mathsf R=ar$，$a=(u+r)^k$。角度量除去 $\mathsf R^2$ 后，$r^{-1}C_{AB}$ 的时间导数由物质源决定，自由的引力辐射在 $\mathsf R^{-1}\mathscr C_{AB}$。质量项在 $V/r$ 中却是 $2r\mathsf R^{-2}\mathcal M$。若只在 $r^{-1}$ 的整数幂中找 Bondi 数据，通常会同时漏掉后两项；若只用面积半径的整数幂，也不能同时容纳这三项。

[原文 v1](https://arxiv.org/html/2612.29198v1) §3 在一般 $D$ 维找出这些齐次解。§§4–5 在三、四维去掉引力辐射分支后算荷。物质仍可带走能量、角动量。下文式号均指 v1；用 $d=D-2$，$F=V/r$，点表示 $\partial_u$，三维的撇表示 $\partial_\phi$。取 $8\pi G=1$。

## Bondi 规范与残余向量

[§2，(2.1)–(2.15)、(2.30)–(2.36)](https://arxiv.org/html/2612.29198v1#S2)。背景 $p=w\rho$，$a(t)\propto t^{2/[(D-1)(1+w)]}$。取 $d\tau=dt/a$，$u=\tau-r$，吸收尺度常数后

$$
k=\frac{2}{D-3+(D-1)w}>0,\qquad \tau=u+r>0,\qquad
\alpha=\partial_r\ln a=\partial_u\ln a=\frac{k}{u+r}.
$$

未来边界为 null。令 $q_{AB}$ 为单位圆球度量，$\mathcal D$ 为其联络，

$$
 ds^2=a^2\left[e^{2\beta}(Fdu^2-2du\,dr)
 +r^2\gamma_{AB}(dx^A-U^Adu)(dx^B-U^Bdu)\right],\qquad \det\gamma=\det q.
$$

背景 $(F,\beta,U^A,\gamma_{AB})=(-1,0,0,q_{AB})$。保持 $a,q$ 固定，要求 $F=O(1)$、$\beta,U^A,\gamma_{AB}-q_{AB}=O(r^{-1})$，径向微分使阶数降一；三维 $\gamma_{\phi\phi}=1$ 严格成立。写 $T=\bar T+\Delta T$，其中

$$
\bar T_{uu}=\bar T_{ur}=\tfrac12 d(d+1)\alpha^2,\quad
\bar T_{rr}=d(\alpha^2-\partial_r\alpha),\quad
\bar T_{AB}=-\tfrac d2[2\partial_r\alpha+(d-1)\alpha^2]r^2q_{AB}.
$$

按 $(rr,rA,ur,AB,uA,uu)$ 排列，$\Delta T$ 的上界依次是 $O(r^{-3},r^{-1},r^{-2},1,r^{-1},r^{-2})$。特别是 $T_{rr}$ 的首项不能变。

由 $\mathscr L_\xi g_{rr}=\mathscr L_\xi g_{rA}=0$ 得 $\partial_r\xi^u=0$、$\partial_r\xi^A=r^{-2}e^{2\beta}\gamma^{AB}\mathcal D_B\xi^u$。行列式条件给出

$$
\begin{aligned}
\xi^u&=f,\qquad \xi^A=Y^A-\mathcal D_B f\int_r^\infty\frac{e^{2\beta}\gamma^{AB}}{\tilde r^2}\,d\tilde r,\\
\xi^r&=-\frac{r}{d(1+r\alpha)}(\mathcal D_A\xi^A-U^A\mathcal D_A f+d\alpha f).
\end{aligned}
$$

$g_{uA},g_{ur},g_{AB}$ 的首阶条件分别要求 $\dot Y=0$、$\dot f=w_k\psi_Y/d$、$\mathscr L_Yq_{AB}=2\psi_Yq_{AB}/d$，其中

$$
\psi_Y=\mathcal D_AY^A,\qquad w_k=\frac{1+2k}{1+k},\qquad f=T(x)+\frac{w_k}{d}u\psi_Y.
$$

此处 $T(x)$ 是超平移参数。背景上 $a^{-2}\mathscr L_\xi\bar g_{uA}=-2kr\mathcal D_A\psi_Y/[d(1+k)]+O(1)$，若加强到 $O(1)$ 就会失去 boost。$d>1$ 时取全局光滑的 Lorentz 生成元，$d=1$ 时 $Y$ 为任意光滑周期函数。边界 Lie 括号为

$$
Y_{12}=[Y_1,Y_2],\qquad f_{12}=Y_1^A\mathcal D_A f_2+\frac{w_k}{d} f_1\psi_{Y_2}-(1\leftrightarrow2).
$$

所以 $\mathfrak{bms}_D^k$ 的超平移理想是权重随 $k$ 变化的模；(2.42)–(2.44) 给出的 Lorentz 二次 Casimir 为 $w_k(w_k+d)$。体内延拓依赖场，需用 $[\xi_1,\xi_2]_*=[\xi_1,\xi_2]+\delta_2\xi_1-\delta_1\xi_2$，相应地 $[\delta_1,\delta_2]=-\delta_{[\xi_1,\xi_2]_*}$（D.7–D.8）。

## 径向积分常数与物质源

[§§3.1–3.2](https://arxiv.org/html/2612.29198v1#S3.SS2)，附录 A。令 $h_{AB}=r^2\gamma_{AB}$，$\mathscr D$ 为 $h$ 的联络，在径向方程中以 $h$ 升降指标。定义

$$
K^A{}_B=\tfrac12r^2\gamma^{AC}\partial_r\gamma_{CB},\quad
L^A{}_B=\tfrac12r\gamma^{AC}\partial_u\gamma_{CB},\quad
n_A=\tfrac12e^{-2\beta}h_{AB}\partial_r U^B.
$$

$K,L$ 均无迹。写 $E_{\mu\nu}=G_{\mu\nu}-T_{\mu\nu}$。共形变换给 $R_{rr}$ 加上的 $d(\alpha^2-\partial_r\alpha)$ 抵消 $\bar T_{rr}$，(3.13)–(3.16) 给出

$$
\begin{aligned}
2d\,\partial_r\ln\mathsf R\,\partial_r\beta&=r^{-4}\operatorname{tr}K^2+\Delta T_{rr},\\
\mathsf R^{-d}\partial_r(\mathsf R^d n_A)&=\mathsf R^d\partial_r(\mathsf R^{-d}\partial_A\beta)-r^{-2}\mathscr D_BK^B{}_A+\Delta T_{rA}.
\end{aligned}
$$

排除 $\beta,U^A$ 的常数项。记 $\Delta T_{rr}^{(3)},\Delta T_{rA}^{(1)}$ 为 $r^{-3},r^{-1}$ 的系数。由 $n_A=-U_{(1)A}/2+\cdots$ 得

$$
\beta_{(1)}=-\frac{\Delta T_{rr}^{(3)}}{2d(1+k)},\qquad U_{(1)A}=-\frac{2\Delta T_{rA}^{(1)}}{d(1+k)}.
$$

第二式的齐次解 $n_A=\mathsf R^{-d}\mathcal N_A$ 给出

$$
 U^A\big|_{\mathcal N}=-2\mathcal N^A\int_r^\infty\frac{d\tilde r}{\tilde r^2(a\tilde r)^d}(1+O(\tilde r^{-1}))
 =-\frac{2\mathcal N^A}{[d(1+k)+1]r\mathsf R^d}(1+O(r^{-1})).
$$

这里及以下展开系数以 $q$ 升降。若右端有 $r^{-1-p}$ 的源，积分给出的分母是 $d(1+k)-p$；共振时必须消掉该阶总源或允许对数。

最后 $E_{ur}=\frac12 e^{2\beta}(h^{AB}R_{AB}-S)-FE_{rr}/2-U^AE_{rA}$，其中

$$
 S=e^{-2\beta}(2T_{ur}+F T_{rr}+2U^AT_{rA}).
$$

(3.20) 的左端为 $d\mathsf R^{-d}\partial_r[\mathsf R^{d-1}\partial_r\mathsf R(1+F)]$，右端除了已知的几何量，只有 $e^{2\beta}S-\bar S$。若固定 $S$ 而非 $T_{ur}$，则

$$
 F\big|_{\mathcal M}=\frac{2(1+k)\mathcal M}{\mathsf R^{d-1}\partial_r\mathsf R}
 =\frac{2r\mathcal M}{\mathsf R^d}(1+O(r^{-1})),\qquad
 \Delta T_{ur}\big|_{\mathcal M}=-\tfrac12 T_{rr}F\big|_{\mathcal M}.
$$

这就是 (3.28)、(3.34) 的一个耦合数据。反过来，若直接指定独立的 $\Delta T_{ur}$，$F\bar T_{rr}$ 要移到左端，(3.35) 的积分因子改为 $\mathsf R^{d-1}(\partial_r\mathsf R)^2/a^2$，齐次项 $Za^2/[\mathsf R^{d-1}(\partial_r\mathsf R)^2]$ 比质量项大一个 $a$ 的量级。三维它进入受其余方程约束的 $V_{(-1)}$；更高维作者取 $Z=0$。因而仅凭度量的衰减条件并不能唯一选出质量分支。

对 $\mathcal L_{\rm mat}=-(\nabla\Phi)^2/4$，代入 $T_{\mu\nu}=\partial_\mu\Phi\partial_\nu\Phi/2-g_{\mu\nu}(\nabla\Phi)^2/4$ 得 $S=h^{AB}\partial_A\Phi\partial_B\Phi/2$。对理想流体，以 $u_r,u_A$ 为独立速度分量，归一化给出

$$
u_u=-\tfrac12 F u_r-U^Au_A+\frac{e^{2\beta}}{2u_r}(a^2+h^{AB}u_Au_B).
$$

于是 $T_{rr}=\mu u_r^2,\ T_{rA}=\mu u_ru_A,\ S=\mu h^{AB}u_Au_B+a^2(\rho-p)$，$\mu=\rho+p$。这三个源都不含 $F$。若本构关系涉及速度的协变导数，径向方程的这个次序需重查。

### 质量项所需的物质扰动

[§3.3，(3.37)–(3.58)](https://arxiv.org/html/2612.29198v1#S3.SS3)。固定 $T_{rr},T_{rA},S,T_{\langle AB\rangle}$ 的独立部分。$\nabla^\mu T_{\mu r}=0$ 中显含 $F$ 的项是 $-F\mathsf R^{-d}\partial_r(\mathsf R^d T_{rr})/2-T_{rr}\partial_rF$。代入上面的质量解，除以 $e^{2\beta}\partial_r\ln\mathsf R$，得

$$
\begin{aligned}
 h^{AB}T_{AB}\big|_{\mathcal M}
 & =-(1+k)\mathcal M e^{-2\beta}\partial_r\left[\frac{\mathsf R^{2-d}T_{rr}}{(\partial_r\mathsf R)^2}\right]\\
 &\sim -(1+k)\mathcal M\partial_r\left[\frac{dk}{1+k}\mathsf R^{-d}\right]
 \sim\frac{d^2k(1+k)\mathcal M}{r\mathsf R^d}.
\end{aligned}
$$

由 $T_{AB}=T_{rA}T_{rB}/T_{rr}+a^2ph_{AB}$ 及固定 $S$ 得

$$
 \delta p=\delta\rho\sim\frac{dk(1+k)\mathcal M}{a^{D}r^{D-1}},\qquad
 \delta u_i\sim-\frac{\delta p}{\mu}u_i,\qquad i=r,A.
$$

背景上这等于 $\delta p\sim (\bar\rho+\bar p)F|_{\mathcal M}/2$。静态质量扰动相对背景趋零，严格满足的能量不等式不能由此限制 $\mathcal M$ 的符号。若再要求 $\delta p=w\delta\rho$ 且 $w\ne1$，这个分支上只能有 $\mathcal M=0$。推导排除了 $T_{rr}$ 中 $a^{-d}r^{1-D},a^{-d}r^{-D}$ 阶的额外源；其时间导数可能改变迹方程。$dk\in\mathbb N$ 时还要合并同阶项，故不能据此排除四维辐射或尘埃背景（分别 $k=1,2$）上的质量扰动。

### 自由辐射与补充方程

[§3.4，(3.59)–(3.71)](https://arxiv.org/html/2612.29198v1#S3.SS4)。令 $\mathcal L=\mathsf R^{d/2}L/r$。无迹角方程为

$$
 \partial_r\mathcal L+r^{-2}[K,\mathcal L]=\mathcal J,
 \quad \mathcal J^A{}_B=\tfrac12\mathsf R^{d/2}h^{AC}(e^{2\beta}T_{\langle CB\rangle}-\mathscr S_{CB}),
$$

$\mathscr S$ 是不含角度量时间导数的几何源。以 $\ell_{(n)},j_{(n)},K_{(p)}$ 分别表示 $\mathcal L,\mathcal J,K$ 中 $r^n,r^{n-1},r^{-p}$ 的系数，则

$$
n\ell_{(n)}=j_{(n)}-\sum_{p\ge0}[K_{(p)},\ell_{(n+p+1)}].
$$

从大幂次向下解，$n=0$ 的方程只约束源；无对数时右边必须为零。故 $2\ell_{(0)}=N$ 自由，$N_{AB}=\partial_u\mathscr C_{AB}$ 有 $D(D-3)/2$ 个分量，

$$
\gamma_{AB}=q_{AB}+r^{-1}C_{AB}+\cdots+\mathsf R^{-d/2}(\mathscr C_{AB}+O(r^{-1}))+\cdots.
$$

(4.1) 用 $a^{-md/2}r^{-n}$ 排列各项。$m=0,1,2$ 分别是普通、辐射、Coulomb 分支；共振看实际幂次，辐射与普通分支相遇的条件是 $d(1+k)/2\in\mathbb N$。高阶分支在有理 $k$ 处也可相遇，如三维 $k=1/2$ 时 $a^{-3}=a^{-1}/(u+r)$；幂次重合本身不等于必有对数。

附录 A (A.46)–(A.53) 用 $\mathcal P_\nu[X]=X_{u\nu}+FX_{r\nu}+U^BX_{B\nu}$ 写散度。对于物质，角向和时间守恒方程的径向算子都是 $\mathsf R^{-d}\partial_r(\mathsf R^d\mathcal P_\nu[T])$，留下 $\mathsf R^{-d}\mathcal T_{uA},\mathsf R^{-d}\mathcal T_{uu}$ 两类积分函数。要求 (3.49) 中不出现 $O(1)$ 的 $\Delta T_{uA}$ 和 $O(r^{-1})$ 的 $\Delta T_{uu}$，得 $\dot U^A_{(1)}=\dot V_{(-1)}=0$。对 $X=E$，在三个径向方程与无迹角方程成立后，径向 Bianchi 恒等式给 $\partial_r\ln\mathsf R\, h^{AB}E_{AB}=0$；继而依次得到

$$
 \partial_r(\mathsf R^d E_{uA})=0,\qquad
 E_{uA}=0\ \Longrightarrow\ \partial_r(\mathsf R^d E_{uu})=0.
$$

所以只需再解 $\mathsf R^{-d}$ 这一阶。两份辐射场恰好能乘到此阶；(3.67)–(3.68) 将这部分记为 $\mathcal F_{uu},\mathcal F_{uA}$，没有算出一般 $k$ 下的 news 平方项或证明其符号。

## 无引力辐射的三、四维解空间

[§4.1.3](https://arxiv.org/html/2612.29198v1#S4.SS1.SSS3)、[§4.2](https://arxiv.org/html/2612.29198v1#S4.SS2)，附录 B.3、C。取 $dk\notin\mathbb N$，删去所有奇数 $m$，即不但 $N_{AB}=0$，也令 $\mathscr C_{AB}=0$。设 $\mathbb D_h=f\partial_u+\mathscr L_Y+h\psi_Y$，则 (4.3) 的 $\delta_\xi\mathscr C_{AB}=\mathbb D_{(D-6)/(2d)}\mathscr C_{AB}$ 保持这个条件。三维本来就没有引力辐射，删去奇数分支仍是对物质的限制。

用下标 $\mathrm C$ 表示含 $a^{-d}$ 的整个首个 Coulomb 分支，$(2,n)$ 表示剥去 $a^{-d}r^{-n}$ 后的系数。(B.12)–(B.13)、(C.1)–(C.3) 要求

$$
\begin{aligned}
 (\beta,U^A,\gamma_{AB}-q_{AB})_{\mathrm C}&=O(\mathsf R^{-d}/r),\qquad F_{\mathrm C}=O(r\mathsf R^{-d}),\\
 (\Delta T_{rr},\Delta T_{rA},\Delta T_{ur},\Delta T_{AB},\Delta T_{uA},\Delta T_{uu})_{\mathrm C}
 &=\mathsf R^{-d}O(r^{-3},r^{-2},r^{-1},r,1,1).
\end{aligned}
$$

例如三维 $\delta_\xi\beta_{(2,2)}=\mathbb D_{(2+k)/(1+k)}\beta_{(2,2)}-2kf'\mathcal N/[(1+k)(2+k)]$，故不能将这个系数一并删掉。四维 $\gamma=q+C/r+D/r^2+\cdots$ 时 $q^{AB}C_{AB}=0$，$q^{AB}D_{AB}=C_{AB}C^{AB}/2$；在普通分支上 (4.66a) 给

$$
 k\dot C_{AB}=\Delta T_{\langle AB\rangle}^{(0)}-(1+2k)\mathcal D_{\langle A}U_{(1)B\rangle}
 +\tfrac12 U_{(1)\langle A}U_{(1)B\rangle}.
$$

$k\to0$ 时此式不再决定 $\dot C$，各分支也合并，不能将此处求出的 $\dot C$ 直接取平直极限。

### 补充方程的系数

以下用 $[X]$ 表示 $\mathsf R^{-d}$ 的系数，$\mathcal T_{u\nu}=\Delta T_{u\nu}^{(2,d)}$（$\nu=u,A$）。从 (A.32)–(A.40)、(A.54) 可把 (4.48)、(4.68) 一起算出。只需保留

$$
 F_{\mathrm C}\sim2r\mathsf R^{-d}\mathcal M,\qquad
 \partial_r F_{\mathrm C}\sim(1-d-dk)F_{\mathrm C}/r,\qquad
 n_A=-U_{(1)A}/2+\cdots+\mathsf R^{-d}\mathcal N_A+\cdots.
$$

$\hat g=a^{-2}g$。$\hat R_{uu}$ 中 $\partial_u\hat\Gamma^u_{uu}$ 与 $\partial_r\hat\Gamma^r_{uu}$ 的 $\partial_r\dot F/2$ 相消，剩下 $-d\dot F_{\mathrm C}/(2r)$；(A.39) 再给 $-d\alpha\dot F_{\mathrm C}/2$。迹反转项在这一阶不贡献，故 $[G_{uu}]=-d(1+k)\dot{\mathcal M}$。

在 $\hat R_{uA}$ 中取 $k_{AB}=\partial_r h_{AB}/2\sim rq_{AB}$。除 $-\dot n_A$ 外，含 $\mathcal D_A F$ 的两项给

$$
 \left[-\frac{\partial_r(r^d\mathcal D_A F)}{2r^d}+\frac{\mathcal D_A F}{r}\right]=(1+dk)\mathcal D_A\mathcal M.
$$

正比于 $\mathcal M U_{(1)A}$ 的系数由下列三组给出：

$$
\begin{aligned}
 &\left[-Fr^{-d}\partial_r(r^d n_A)+2Fn_A/r
 -r^{-d}\partial_r(r^d U^BF k_{AB})+2U^BF k^C{}_A k_{BC}\right]\\
 &\quad=\big[(d-2)-2(1-dk)+4\big]\mathcal M U_{(1)A}.
\end{aligned}
$$

(A.40) 的 $\Lambda$ 中 $F_{\mathrm C}/r^2$ 的系数 $-k+dk^2+k(1-d-dk)+dk=0$。(A.13)、(A.38) 的联络修正给 $-dk(\mathcal D_A\mathcal M+\mathcal M U_{(1)A})$；由 $a^2e^{2\beta}T^\mu{}_\mu=e^{2\beta}(h^{AB}T_{AB}-S)$，迹反转再给 $-dk(1+k)\mathcal M U_{(1)A}$。合并即

$$
\boxed{\begin{aligned}
 d(1+k)\dot{\mathcal M}&=-\mathcal T_{uu},\\
 \dot{\mathcal N}_A&=\mathcal D_A\mathcal M+d(1-k^2)U_{(1)A}\mathcal M-\mathcal T_{uA}.
\end{aligned}}
$$

这也给出附录 C (C.10)–(C.11) 两行相加的结果。三维 $0<k<1$ 时 $\mathsf R^{-1}\sim r^{-1-k}$ 比 $r^{-2}$ 慢，总衰减条件强制 $\mathcal T_{uu}=0$。四维没有这个限制。即使背景满足能量条件，次领先的 $\mathcal T_{uu}$ 也未必为正。

### 真空轨道、理想流体与共振标量

三维所谓真空指 FLRW 连同背景物质的微分同胚轨道。附录 B.4 (B.24)–(B.33) 取保向圆周映射 $F_{\rm ang}'=e^{\mathcal W}$，$\tilde r\sim r e^{-\mathcal W/(1+k)}$，$\tau-\tilde r=e^{w_k\mathcal W}(u+\mathscr T)+o(1)$。于是

$$
 \delta\mathcal W=Y\mathcal W'+Y',\quad
 \delta\mathscr T=Y\mathscr T'-w_kY'\mathscr T+T,\qquad
 U_{(1)}^{\rm vac}=\frac{2k}{1+k}\mathcal W'.
$$

把给定 $U_{(1)}$ 写成真空值需要 $\oint U_{(1)}d\phi=0$，积分常数还要满足 $\oint e^{\mathcal W}d\phi=2\pi$。局部写成导数不保证全局在轨道上。由 (4.44)–(4.46) 得 $V_{(-1)}=-1+3U_{(1)}^2/(4k)+\mathcal B(\phi)$，减去同一 $\mathcal W$ 下的 $\mathcal B_{\rm vac}$ 后差值按权重 2 齐次变换。四维 (4.70)–(4.74) 则有

$$
 U_{(1)A}=\frac{k}{1+k}(\mathcal D_A\mathcal W_U+\epsilon_A{}^B\mathcal D_B\Psi_U),\quad
 \delta\mathcal W_U=Y^A\partial_A\mathcal W_U+\psi_Y,\quad
 \delta\Psi_U=Y^A\partial_A\Psi_U
$$

（势相差常数）。只有梯度部分有非齐次项；全局 Lorentz 变换也不能提供任意函数的平移。

[三维流体，(4.26)–(4.40)](https://arxiv.org/html/2612.29198v1#S4.SS1.SSS2)。取 $u_r/a\sim-e^{-\mathcal W}$、$u_\phi/a\sim re^{-\mathcal W}\mathcal W'/(1+k)$、$a^2\mu\sim k(1+k)e^{2\mathcal W}/r^2$。则 $\Delta T_{r\phi}^{(1)}=-k\mathcal W'$，而 $a^2p$ 的 $r^{-2}$ 系数仍可独立变化，

$$
 \Pi=p^{(2)}-ke^{2\mathcal W},\qquad \mathcal B-\mathcal B_{\rm vac}=-\frac{2\Pi}{k(1+k)}.
$$

(B.6) 固定速度的首个 Coulomb 修正后，$S$ 中 $a^{-1}r^{-2}$ 的系数是 $\mu^{(2,2)}-2p^{(2,2)}$；非零会产生 $F\sim a^{-1}\ln r$。无对数条件及径向守恒给 $\mu^{(2,2)}=2p^{(2,2)}=2k(1+k)\mathcal M$。物质通量 $\mathcal T_{uu}=0,\ \mathcal T_{u\phi}=-2k^2\mathcal M\mathcal W'$，故

$$
 \mathcal M=\mathcal M(\phi),\qquad \mathcal N=\mathcal N_0(\phi)+u(\mathcal M'+2k\mathcal M\mathcal W').
$$

若指定 $p=\rho/k$ 也适用于涨落，非整数 $k$ 下 $\mathcal M$ 消失。保留它时 (4.40) 只是已解阶数的数据，尚无闭合的本构方程。

[三维标量，(4.8)–(4.25)](https://arxiv.org/html/2612.29198v1#S4.SS1.SSS1)、(B.1)–(B.3)。类时梯度的无质量标量对应 $p=\rho$，$k=1$，普通与 Coulomb 分支重合。$\Box\Phi=0$ 给 $\dot\psi=0,\ 2\dot\Phi_2=-(C+u\dot C)$；取无额外对数的子类，置 $\Phi_2$ 的角向积分常数为零，得

$$
\begin{aligned}
 \Phi&=2\ln(u+r)+\psi+C/r-uC/(2r^2)+\cdots,\qquad N=\dot C,\\
 \beta&=C/(2r)+\cdots,\quad U=-\psi'/r+(C'+u\psi')/(2r^2)+P/r^3+\cdots,\\
 V&=r[-1+(\psi')^2/2+3\psi''/2]+2M+\cdots.
\end{aligned}
$$

$C$ 是自由标量数据，不是引力剪切。例如 $\psi=0$ 时 (4.14a) 给 $4\dot M=-(N^2+2N+N'')$。一般 $\delta\psi=Y\psi'-Y'$，$\delta N=\mathbb D_2N+2Y'-3Y''\psi'+3Y'''/2$。真空轨道上 $N$ 本身不为零；取 $\mathcal W=-\psi$，减去 (4.20) 后

$$
 \widehat N=N+\tfrac32\psi''-\tfrac34(\psi')^2+1-e^{-2\psi},\qquad \delta\widehat N=\mathbb D_2\widehat N.
$$

确实 $\delta\psi''=Y\psi'''+2Y'\psi''+Y''\psi'-Y'''$，与 $\delta(\psi')^2$ 的非齐次项合起来正好抵消 $N$ 的异常项。将 (B.3) 中 $C_{\rm vac}$ 换成 $C$，定义 $\widehat M=M-M_{\rm vac}[-\psi,C]+(C+u)\widehat N/4$、$\widehat P=-3(P-P_{\rm vac}[-\psi,C])/2$，则 $\delta\widehat P=\mathbb D_2\widehat P+3f'\widehat M$，$\delta\widehat M=\mathbb D_{5/2}\widehat M-f'(\widehat N'+2\psi'\widehat N)/2$。这里只能在减去轨道值后比较权重，不能把裸 $M,P$ 代进下面的非共振公式。

## Einstein–Hilbert 荷的有限部分

[§5.1，(5.1)–(5.11)](https://arxiv.org/html/2612.29198v1#S5.SS1)。取 $L_{\rm tot}=\epsilon(R/2+\mathcal L_{\rm mat})$，$\epsilon=\sqrt{-g}\,d^Dx$，$\delta L=E_i\delta\phi^i+d\Theta$。固定 $u,r$ 的闭球面 $S$ 上

$$
 \not\delta K_\xi=\oint_S(\delta Q_\xi-Q_{\delta\xi}-\iota_\xi\Theta[\delta]).
$$

按 (D.3)–(D.5) 取 $\varepsilon_{ur1\cdots d}=1$，反对称的 $Q^{\mu\nu}$ 配 $(d^{D-2}x)_{\mu\nu}$ 已含 $1/2!$，故拉回为 $Q^{ur}d^dx$。记 $s_{\mu\nu}=\delta g_{\mu\nu}$，$s^{\mu\nu}=-\delta g^{\mu\nu}$，$s=4\delta\beta$。则

$$
 Q^{ur}_\xi=\tfrac12\sqrt{-g}(\nabla^r\xi^u-\nabla^u\xi^r),\quad
 \theta^\mu=\tfrac12\sqrt{-g}(\nabla_\nu s^{\mu\nu}-\nabla^\mu s),\quad
 (-\iota_\xi\Theta)|_S=(f\theta^r-\xi^r\theta^u)d^dx.
$$

$\sqrt{-g}=a^2e^{2\beta}\mathsf R^d\sqrt q$，逆度量抵消一个 $a^2$，故普通分支在表面形式中给 $a^d\sum_n r^{-n}b_n$。$dk\notin\mathbb N$ 时展开 $(1+u/r)^{dk}$ 不会出现常数项；首个 $a^{-d}$ 分支恰好抵消该因子，更高分支在所取衰减下不贡献。以下 $\operatorname{FP}$ 取 $r^0$ 系数。**这是处方的一部分**：(5.8) 后脚注 19 假定减发散的 $\Theta\mapsto\Theta+dB$ 不含 Coulomb 数据。若准许混合分支的非线性 corner 项，$U^A_{(1)}\mathcal N_A$ 或 $V_{(-1)}\mathcal M$ 就能改动有限项。

以下直接从 (5.5) 展开以核对 (5.9)。利用 $\xi_r=-a^2e^{2\beta}f$、$\xi_u=a^2e^{2\beta}(Ff-\xi^r)-U^A\xi_A$、$\xi_A=a^2h_{AB}(\xi^B-U^Bf)$，

$$
\begin{aligned}
\frac{2Q^{ur}_\xi}{\sqrt q\,\mathsf R^d}
 &=\frac{\partial_u\xi_r-\partial_r\xi_u+U^A(\partial_A\xi_r-\partial_r\xi_A)}{a^2e^{2\beta}}\\
 &=-\dot f-2f(\alpha+\dot\beta)-f\partial_rF-2(Ff-\xi^r)(\alpha+\partial_r\beta)+\partial_r\xi^r\\
 &\quad-U^A(\partial_A f+2f\partial_A\beta)+2n_A(\xi^A-U^Af).
\end{aligned}
$$

$\delta Q_\xi-Q_{\delta\xi}$ 只变分右边的显式场，不变分逆变的 $\xi^\mu$。$\beta_{\mathrm C},U^A_{\mathrm C}=O(\mathsf R^{-d}/r)$，而 $\xi^r=O(r)$ 乘的是 $\partial_r\delta\beta$，故

$$
 \operatorname{FP}\frac{\delta Q^{ur}_\xi-Q^{ur}_{\delta\xi}}{\sqrt q}
 =Y^A\delta\mathcal N_A-\frac f2\operatorname{FP}\left[\mathsf R^d(\partial_r+2\alpha)\delta F_{\mathrm C}\right].
$$

在 $\theta^r$ 中 $\sqrt{-g}s^{rr}=\sqrt q\mathsf R^d(\delta F-2F\delta\beta)$，$\Gamma^r_{rr}=2(\alpha+\partial_r\beta)$。$\partial_\nu(\sqrt{-g}s^{r\nu})$ 的 $u,A$ 项含 $\delta\beta,\delta U$，在该分支至少低一阶；$\Gamma^r_{AB}s^{AB}$ 中 $F_{\mathrm C}k_{AB}$ 的首项为纯迹，收缩 $\delta\gamma$ 后为零。$\theta^u$ 中 $\Gamma^u_{rr}=\Gamma^u_{rA}=0$，径向导数作用于 $\delta\beta_{\mathrm C}$，故乘 $\xi^r$ 仍无有限项。于是

$$
 \operatorname{FP}\frac{f\theta^r-\xi^r\theta^u}{\sqrt q}
 =\frac f2\operatorname{FP}\big[\partial_r(\mathsf R^d\delta F_{\mathrm C})+2\alpha\mathsf R^d\delta F_{\mathrm C}\big].
$$

两式相加只余 $f(\partial_r\mathsf R^d)\delta F_{\mathrm C}/2\to d(1+k)f\delta\mathcal M$ 和角动量项。固定边界标签 $T,Y$，取背景荷为零，得

$$
\boxed{\mathcal H_\xi=\oint d^d\Omega\,[d(1+k)f\mathcal M+Y^A\mathcal N_A]},\qquad d^d\Omega=\sqrt q\,d^dx.
$$

这一步积分的是 $\operatorname{FP}\not\delta K_\xi^{\rm EH}$。恢复通常 Einstein–Hilbert 归一化时该式整体乘 $1/(8\pi G)$，方程中的 $T$ 同时解释为 $8\pi G T_{\rm phys}$。

## 物质势在微分同胚方向上的值

[§5.2，(5.12)–(5.31)](https://arxiv.org/html/2612.29198v1#S5.SS2)。选 $\not\delta K_\xi=\delta\mathcal H_\xi+\Xi_\xi[\delta]$，把全部物质贡献放入 $\Xi$，即便其中某些项可积。取 Barnich–Troessaert 括号

$$
 \{\mathcal H_1,\mathcal H_2\}_{\rm BT}=\delta_2\mathcal H_1+\Xi_2[\delta_1].
$$

物质 Lagrangian 协变，仅用物质方程就有

$$
 d(\iota_\xi L_{\rm mat}-\Theta_{\rm mat}[\delta_\xi])
 \simeq \epsilon T^{\mu\nu}\nabla_\mu\xi_\nu
 =d\big(\sqrt{-g}T^\mu{}_\nu\xi^\nu(d^{D-1}x)_\mu\big).
$$

(D.14)–(D.16) 对 $\xi$ 及其导数取局部同伦，消掉不含参数导数的两项，给出

$$
 \Theta_{\rm mat}[\delta_\xi]\simeq\iota_\xi L_{\rm mat}-\sqrt{-g}T^\mu{}_\nu\xi^\nu(d^{D-1}x)_\mu+dQ^{\rm mat}_\xi.
$$

代进 $-\iota_2\Theta_{\rm mat}[\delta_1]$ 时 $-\iota_2\iota_1=\iota_1\iota_2$，再写 $L_{\rm mat}=L_{\rm tot}-L_{\rm EH}$，得到

$$
\begin{aligned}
 \Xi_2[\delta_1]&\simeq\Xi_2^{\rm FLRW}[\delta_1]+\mathcal K^{\rm L}_{12}+\mathcal K^{\rm Q}_{12},\\
 \Xi_2^{\rm FLRW}[\delta_1]&=\oint\iota_2\big[\sqrt{-g}(T^\mu{}_\nu+\tfrac12R\delta^\mu_\nu)\xi_1^\nu(d^{D-1}x)_\mu\big],\\
 \mathcal K^{\rm L}_{12}&=\oint\iota_1\iota_2L_{\rm tot},\\
 \mathcal K^{\rm Q}_{12}&=\oint(\delta_1 Q^{\rm mat}_2-Q^{\rm mat}_{\delta_1\xi_2}-\iota_2dQ^{\rm mat}_1).
\end{aligned}
$$

现在才用 Einstein 方程，把 $T^\mu{}_\nu+R\delta^\mu_\nu/2$ 换成 $R^\mu{}_\nu$。一般方向 $\delta$ 的 $\Theta_{\rm mat}[\delta]$ 不能从应力张量重建。

附录 D.2 中，协变顶形式满足

$$
 \sum_{\rm cyc}(\mathcal K^{\rm L}_{[1,2]_*,3}+\delta_3\mathcal K^{\rm L}_{12})
 =\oint\sum_{\rm cyc}(\iota_{[1,2]}\iota_3 L+\iota_1\iota_2\mathscr L_3L)
 =\oint d(\iota_1\iota_2\iota_3 L)=0.
$$

第一步中 $\delta_3\xi_i$ 与调整括号的参数变分逐对相消，不用场方程。若物质势的选择和减发散也保持 (D.11) 的协变性，则在闭截面上 $\oint\iota_2dQ_1=\oint(\delta_2Q_1-Q_{[1,2]}-Q_{\delta_2\xi_1})$，故

$$
 \mathcal K^{\rm Q}_{12}=\delta_2 N_1-\delta_1 N_2-N_{[1,2]_*},\qquad N_\xi=-\oint Q^{\rm mat}_\xi.
$$

把 $\mathcal H$ 改成 $\mathcal H-N$、$\Xi$ 改成 $\Xi+\delta N$ 即可去掉这个余边界。$\mathcal K^{\rm L}$ 则未必平凡。若流体作用量在壳上取 $\mathcal L_{\rm mat}=p$，则 $L_{\rm tot}\simeq(\rho-p)\epsilon/d$，不能普遍删去。自由无质量标量满足 $R=(\nabla\Phi)^2/2$，故 $L_{\rm tot}=0$；又 $\theta_\Phi^\mu=-\sqrt{-g}\nabla^\mu\Phi\,\delta\Phi/2$ 不生 $\partial\xi$，所以 $Q^{\rm mat}_\xi=0$。此时 (5.31) 的 FLRW 修正就是 $-\oint\iota_2\Theta_\Phi[\delta_1]$，两种括号一致。这个恒等式不要求分支非共振。

## 计算 FLRW 修正、括号与演化

(5.32)–(5.39) 分两维数计算。这里用同一组系数复算。由逆度量和 $R_{\mu\nu}=T_{\mu\nu}-g_{\mu\nu}T^\lambda{}_\lambda/d$，令 $I=a^2e^{2\beta}T^\lambda{}_\lambda/d$，有

$$
 \frac{\sqrt{-g}}{\sqrt q}R^u{}_\nu=-\mathsf R^d(T_{r\nu}+I\delta^u_\nu),\qquad
 \frac{\sqrt{-g}}{\sqrt q}R^r{}_\nu=-\mathsf R^d(\mathcal P_\nu[T]+I\delta^r_\nu).
$$

因此 (5.28) 在球面上的密度除以 $\sqrt q$ 为

$$
 \mathsf R^d\{f_2(\mathcal P_\nu[T]\xi_1^\nu+I\xi_1^r)-\xi_2^r(T_{r\nu}\xi_1^\nu+If_1)\}.
$$

由 (4.43b)、(4.44b)、(4.67)，$I_{\mathrm C}\sim dk(1+k)\mathcal M/(r\mathsf R^d)\sim-(T_{ru})_{\mathrm C}$，故 $\xi_2^r$ 所乘的括号无贡献。另一方面

$$
\begin{aligned}
 (\mathcal P_r[T]+I)_{\mathrm C}&\sim\frac{2dk(1+k)\mathcal M}{r\mathsf R^d},\qquad [\mathcal P_u[T]]=\mathcal T_{uu},\\
 [\mathcal P_A[T]]&=\mathcal T_{uA}+2\mathcal M\Delta T_{rA}^{(1)}+dk(1+k)U_{(1)A}\mathcal M\\
 &=\mathcal T_{uA}-d(1-k^2)U_{(1)A}\mathcal M.
\end{aligned}
$$

其中第二行的后两项分别来自 $F_{\mathrm C}T_{rA}$ 与 $U^B(T_{BA})_{\mathrm C}$。取 $\xi_1^r\sim-r\psi_{Y_1}/[d(1+k)]$，即得 (5.33)、(5.37)：

$$
 \Xi_2^{\rm FLRW}[\delta_1]=\oint d^d\Omega\, f_2\big\{f_1\mathcal T_{uu}+Y_1^A[\mathcal T_{uA}-d(1-k^2)U_{(1)A}\mathcal M]-2k\psi_{Y_1}\mathcal M\big\}.
$$

最后一项来自径向延拓。若一开始就用内禀的边界向量取代体内向量，就会失去这一项。

由 (4.49)、(4.69)（三维把 $\mathcal N_\phi$ 视为一形式分量），

$$
 \delta_2\mathcal M=\mathbb D_{1+w_k/d}^{(2)}\mathcal M,\qquad
 \delta_2\mathcal N_A=\mathbb D_1^{(2)}\mathcal N_A+[d(1+k)+1]\mathcal M\mathcal D_A f_2.
$$

例如 $g_{uA}|_{\mathcal N}\sim2a^2r\mathsf R^{-d}\mathcal N_A/[d(1+k)+1]$，而 $g_{uu}|_{\mathcal M}\mathcal D_Af_2\sim2a^2r\mathsf R^{-d}\mathcal M\mathcal D_Af_2$，故出现上式的混合系数。用平衡律把 $\Xi_2^{\rm FLRW}$ 内前两项改写为 $-d(1+k)f_1\dot{\mathcal M}+Y_1^A(\mathcal D_A\mathcal M-\dot{\mathcal N}_A)$，乘上 $f_2$ 后所有时间导数恰与 $\delta_2\mathcal H_1$ 相消。分部积分时

$$
\begin{aligned}
 \oint Y_1^A(\mathscr L_{Y_2}\mathcal N_A+\psi_{Y_2}\mathcal N_A)&=\oint\mathcal N_A[Y_1,Y_2]^A,\\
 \oint f_2 Y_1^A\mathcal D_A\mathcal M&=-\oint\mathcal M(Y_1^A\mathcal D_A f_2+f_2\psi_{Y_1}).
\end{aligned}
$$

省略了同一球面测度。于是 $Y_1\cdot\mathcal D f_2$ 的系数从 $d(1+k)+1$ 降至 $d(1+k)$，$f_2\psi_{Y_1}$ 的系数是 $-1-2k=-d(1+k)w_k/d$。$f_1Y_2\cdot\mathcal D\mathcal M$ 分部积分给出另一半，故

$$
 \boxed{\{\mathcal H_1,\mathcal H_2\}_{\rm FLRW}:=\delta_2\mathcal H_1+\Xi_2^{\rm FLRW}[\delta_1]
 =\oint d^d\Omega\,[d(1+k)f_{12}\mathcal M+Y_{12}^A\mathcal N_A]=\mathcal H_{[1,2]_*}}.
$$

无中心项说的是这个括号。BT 括号还含 $\mathcal K^{\rm L}+\mathcal K^{\rm Q}$，一般依赖场，并非两个常数中心荷。

[§5.3，(5.40)–(5.46)](https://arxiv.org/html/2612.29198v1#S5.SS3)。取 $\xi_2|_{\mathscr I^+}=\partial_u$。$\mathcal H_\xi$ 通过 $f$ 显含 $u$，$\partial_u^{\rm explicit}\mathcal H_\xi=-\mathcal H_{[\xi,\partial_u]}$，于是

$$
 \frac{d\mathcal H_\xi}{du}=-\Xi^{\rm FLRW}_{\partial_u}[\delta_\xi]
 =-\oint d^d\Omega\,\big[f\mathcal T_{uu}+Y^A(\mathcal T_{uA}-d(1-k^2)U_{(1)A}\mathcal M)-2k\psi_Y\mathcal M\big].
$$

$T=1,Y=0$ 时 $d(1+k)\partial_u\oint\mathcal M=-\oint\mathcal T_{uu}$。纯旋转有 $f=\psi_Y=0$，测到的是 $[\mathcal P_A[T]]$ 而非单独的 $\mathcal T_{uA}$。

## 与完整边界变分问题的区别

按 Harlow–Wu 约定，若要把这个 cut 荷认作相空间 Hamiltonian，须先对含调节壁 $\mathcal B$ 的区域给出离壳作用量 $S_R=\int_R L_{\rm tot}+\int_{\mathcal B}\ell+S_J$，指定允许的度量和物质变分及端点处方。令

$$
 (\Theta+\delta\ell)|_{\mathcal B}=dc+\beta_{\mathcal B},\qquad
 \Omega_\Sigma=\int_\Sigma\delta\Theta-\oint_{\partial\Sigma}\delta c.
$$

这里 $\beta_{\mathcal B}$ 是剩余边界变分，非度量函数 $\beta$。将必要的 joint 势计入 $c$，在固定嵌入、对称变换保持边界问题且解及切向变分满足方程时，需检查

$$
 \delta H_\xi=\Omega_\Sigma(\delta,\delta_\xi)
 =\oint_{\partial\Sigma}\big(\delta Q_\xi-Q_{\delta\xi}-\iota_\xi\Theta[\delta]-\delta c(\delta,\delta_\xi)\big).
$$

若 $\partial R=\Sigma_2-\Sigma_1+\mathcal B$，则 $\Omega_2-\Omega_1=-\int_{\mathcal B}\delta\beta_{\mathcal B}$。这条式子评估在两个任意切向变分上，不能由一个荷的 $u$ 演化反推。即使标量例子中两个余循环都为零，$\delta\theta_\Phi^\mu=-\delta(\sqrt{-g}\nabla^\mu\Phi)\wedge\delta\Phi/2$ 也不恒为零，仍须检验所选边界条件下的辛通量。若同时改 $\Theta\to\Theta+dB$、$c\to c+B$，完整 $\Omega$ 不变；只抽取裸表面形式的有限部分则要另行控制有限 corner 项。

原文给出了体 Lagrangian、渐近解及在两个残余变换方向上的通量修正，未为一般物质构造上述 $\ell,c,S_J$ 及其共同的零无穷远极限。故可直接使用的是非共振、无引力辐射扇区的有限荷和带通量的代数表示，尚不能据此在完整约化相空间上取 Poisson 括号。§6 留下的辐射分支、共振宇宙学背景与协变减发散，会分别改变通量、同阶数据和有限荷的选取。
