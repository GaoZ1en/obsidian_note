---
paper id: 2612.06194v1
title: BMS Charges from the AdS4 Boundary Stress Tensor
authors:
  - David A. Lowe
  - Yiru Wang
  - Juanyi Yang
publication date: 2026-12-03T18:14:35Z
abstract: |-
  从 AdS4 边界应力张量重建中心正则的引力波包，并在平直极限的第一次出射脉冲上计算 BMS 荷。边界能量密度决定电剪切，横向动量决定磁 news。磁四极在剪切为零的截面上仍可有非零光滑 superrotation 荷；电四极的低频制备可以在保持极限波形、记忆和辐射能量不变时改变有限 superboost 荷。有限 AdS 半径下，正则波包的边界平均零能量在线性阶为零，在 Einstein 引力的二阶为正。
comments: "33 pages"
url: https://arxiv.org/abs/2612.06194v1
summary: "可直接使用的边界应力—Bondi 荷字典，以及能量范数不控制单截面角荷的低频构造。"
tags: []
---

# BMS Charges from the AdS₄ Boundary Stress Tensor

## 为什么值得先读：荷比出射波形多记住什么

本文最贴近当前 CPS／边界荷工作的结果，不只是把 AdS 数据换成 BMS 记号，而是明确区分三个对象：有限半径 AdS 的完整边界制备、平直极限中的出射 news、某个 Bondi 截面上的角荷。它们之间的映射不是同样强的收敛映射。作者构造了极限 news 在能量范数中相同、位移记忆相同、总能量相同的正则波包族，而同一规范和同一荷处方下的 superboost 荷不同。差别藏在宽度趋零的低频带中，角荷的时间原函数仍能看见它。

这为区域相空间的比较提供一个具体测试：若以辐射范数完成相空间，边界 Hamiltonian 是否在这个完成上连续？若不连续，仅匹配波形或有限能量不足以识别荷。本文没有完成整个光滑 generalized BMS 的量子荷代数；不要把这里的显式单荷构造理解为已经验证交换子闭合。

以下依次重建正文 II–VI 及两个附录。定位均为 [arXiv v1](https://arxiv.org/pdf/2612.06194v1)，PDF 页码与印刷页码一致。式 (12)、(13)、(15)–(17)、(29)–(31)、(35)–(38)、(42)、(47)–(49) 已看实际渲染页核对。

## 1. 固定的是边界度规，不是物理频率格点

全局 AdS 的无量纲坐标为 $(t,r,x^A)$，$L$ 是半径，$G$ 固定：

$$
ds^2=L^2\left[-(1+r^2)dt^2+\frac{dr^2}{1+r^2}+r^2q_{AB}dx^Adx^B\right],
\qquad ds^2_{(0)}=-dt^2+q_{AB}dx^Adx^B.
$$

保持圆柱边界度规不变，以 $\tau_{ij}=\delta g_{(3)ij}$ 表示无量纲 FG 响应；实际应力变化是

$$
\delta\langle T_{ij}\rangle=\frac{3L^2}{16\pi G}\tau_{ij}.
$$

不能把下文关于 $\tau$ 的 $L$ 标度直接当作 $T$ 的标度。物理坐标 $T=Lt,R=Lr$，出射光线的时间为

$$
u=L(t-\arctan r),\qquad t_L=\frac\pi2+\frac uL.
$$

这里公式中的 $u$ 是 retarded time。先在固定 $(T,R)$ 下令 $L\to\infty$，再固定 $u=T-R$ 令 $R\to\infty$；这只保留第一次出射，反射需物理时间 $O(L)$ 才返回。本文的字典不是有限 $L$ 的散射边界条件。

取实球谐 $Y=Y_{\ell m}$，$\int Y^2d\Omega=1$，$\lambda=\ell(\ell+1)$，$\ell\ge2$，定义

$$
U_A=\frac{D_AY}{\sqrt\lambda},\qquad
V_A=\frac{\epsilon_A{}^BD_BY}{\sqrt\lambda},\qquad
H_{AB}=D_AD_BY+\frac\lambda2q_{AB}Y,\qquad
S_{AB}=D_AV_B+D_BV_A.
$$

$U$ 是梯度谐，$V$ 无散；$H,S$ 分别承载电、磁宇称的无迹剪切。边界守恒与无迹条件只留下密度系数 $a(t)$ 和横向动量系数 $b(t)$（式 (4)，PDF 4）：

$$
\tau_{tt}=aY,\qquad
\tau_{tA}=-\frac{\dot a}{\lambda}D_AY+bV_A,
$$
$$
\tau_{AB}=\frac a2q_{AB}Y+
\frac{a+2\ddot a/\lambda}{\lambda-2}H_{AB}
-\frac{\dot b}{\lambda-2}S_{AB}.
$$

例如 $D^BH_{AB}=-(\lambda-2)D_AY/2$、$D^BS_{AB}=-(\lambda-2)V_A$，所以 $D^B\tau_{AB}=\partial_t\tau_{tA}$；$D^A\tau_{At}=\dot aY$，也给时间分量的守恒。这不是任意三个应力分量的独立制备。

本次在 xAct/xCoba 中设单位正曲率球面，随后用该度规的显式分量、Christoffel 和协变导数对归一化 $Y_{20}$ 计算，得到 $R[q]=2$，上述两个散度残差为零，$\int H^2=12$、$\int S^2=8$。这是四极的独立分量检验；一般 $\ell$ 的关系仍由球谐恒等式推导。

## 2. 从离散正则驻波得到指定的出射剪切

### 正则性决定频率，边界应力决定归一化

中心正则且固定边界度规的正常模频率为

$$
\omega_{S,n}=2n+\ell+1,\qquad
\omega_{V,n}=2n+\ell+2,\qquad k_{p,n}=\omega_{p,n}/L,\quad\Delta k=2/L.
$$

要保留一个固定物理频带，$n$ 必须随 $L$ 增长。对支撑在 $0<k_{\min}<k<k_{\max}$ 的光滑复函数 $B_S,B_V$，选正频应力系数

$$
a_{n,L}=(-1)^n\frac{\Delta k}{L}B_S(k_n),\qquad
b_{n,L}=(-1)^nk_n\Delta k B_V(k_n),
$$

乘 $e^{-i\omega_nt}$、求和并加 c.c.。$(-1)^n$ 和两种不同的 $L,k$ 权重都不可省去。

令 $s=\arctan r$、$\alpha=\ell+1/2$，单位边界应力对应的径向主场是（式 (8)，PDF 6）

$$
\Phi^{(1)}_{Sn}=c_S(\sin s)^{\ell+1}
\frac{P_n^{(\alpha,-1/2)}(\cos2s)}{P_n^{(\alpha,-1/2)}(-1)},\qquad c_S=\frac6{\lambda(\lambda-2)},
$$
$$
\Phi^{(1)}_{Vn}=c_V(\sin s)^{\ell+1}\cos s
\frac{P_n^{(\alpha,1/2)}(\cos2s)}{P_n^{(\alpha,1/2)}(-1)},\qquad c_V=-\frac3{\lambda-2}.
$$

利用 $P_n^{(\alpha,\beta)}(-1)=(-1)^n\Gamma(n+\beta+1)/[\Gamma(n+1)\Gamma(\beta+1)]$ 和 Mehler–Heine 极限，在 $r=R/L$ 得

$$
(-1)^n\Phi^{(1)}_{Sn}\to c_S\mathcal J_\ell(kR),\qquad
(-1)^nkL\Phi^{(1)}_{Vn}\to c_V\mathcal J_\ell(kR),\quad
\mathcal J_\ell(z)=zj_\ell(z).
$$

物理主场 $\psi_p=L\Phi_p$ 因而成为

$$
\psi_p(T,R)=c_p\int B_p(k)\mathcal J_\ell(kR)e^{-ikT}dk+\mathrm{c.c.}
$$

原点 $\mathcal J_\ell(kR)=O(R^{\ell+1})$，故这是真正正则的驻波，而非仅有外部多极场的奇异分支。在 $R\to\infty$ 时，$\mathcal J_\ell(kR)=\sin(kR-\pi\ell/2)+O(R^{-1})$。入射项含 $e^{-ik(u+2R)}$；因频谱光滑且远离零，多次对 $k$ 分部积分可压掉它。出射主场为

$$
F_p(u)=\frac{c_pe^{-i\pi\ell/2}}{2i}\int B_p(k)e^{-iku}dk+\mathrm{c.c.}
$$

本次 Mathematica 直接计算 Jacobi 有限和及 Bessel 积分，对论文的实波包（必须加 c.c.）复现了 PDF 7 的收敛测试：$\ell=2,R=2,T=0.75$、$B=e^{-1/[1-(2k-3)^2]}$ 支撑于 $(1,2)$。$L=80,160,320$ 时，电宇称相对误差为 $5.05784\times10^{-4},1.25910\times10^{-4},3.14787\times10^{-5}$；磁宇称为 $2.75261\times10^{-4},6.93576\times10^{-5},1.73388\times10^{-5}$。这检验的是边界—主场归一化，不是完整非线性重建。

### 为什么主场确实是 Bondi 剪切

写出出射渐近级数 $\psi=F+F_1/R+F_2/R^2+\cdots$，径向波动方程给

$$
\partial_uF_1=\lambda F/2,\qquad \partial_uF_2=(\lambda-2)F_1/4.
$$

磁宇称的 $h_{RA}=\partial_R(R\psi)V_A$，通过 $\xi^A=(F/R-F_2/(3R^3))V^A+\cdots$ 去掉；于是

$$
C_{AB}=F_VS_{AB},\qquad N_A=-\frac{\lambda-2}{2}F_1V_A.
$$

电宇称还需面积半径和时间的调整：$\xi^u=-FY/2+O(R^{-2})$、$\xi^A=FD^AY/(2R)+O(R^{-3})$、$\xi^R=(R\dot F/2+\lambda F/4)Y+O(R^{-1})$。其无迹角分量给 $C_{AB}=F_SH_{AB}$；取早期质量多极为零，约束给 $m=\lambda(\lambda-2)F_SY/8$。这是作者的线性 Bondi 规范重建（PDF 7–8），本次未独立对一般 $\ell$ 重做全部度规分量。

该构造在 news 的能量范数中稠密：有限球谐截断后，用远离 $k=0$ 的光滑紧支撑谱逼近各 $L^2$ 频谱，再用 Plancherel。这里证明的是 news 的完成，不包括其时间原函数或端点剪切的连续控制。

## 3. 从圆柱密度／横向动量到三种荷

Bondi 约定为

$$
g_{AB}=R^2q_{AB}+RC_{AB}+O(1),\quad
g_{uu}=-1+2m/R+\cdots,\quad
g_{uA}=D^BC_{AB}/2+2N_A/(3R)+\cdots.
$$

采用论文选定的 CFR 处方，线性角动量修正为 $\widehat N_A=N_A-u\partial_uN_A$，且

$$
Q[f,Z]=\frac1{4\pi G}\int fm\,d\Omega+
\frac1{8\pi G}\int Z^A\widehat N_A\,d\Omega,
$$
$$
\partial_um=\frac14D_AD_B\partial_uC^{AB},\qquad
\partial_uN_A=D_Am+K_A[C],
$$
$$
K_A[C]=\frac14(D_BD_AW^B-D^2W_A),\quad W_A=D^BC_{AB}.
$$

$K[F_SH]=0$，$K[F_VS]=-\lambda(\lambda-2)F_VV_A/4$；本次的四极分量核验也复现了这两个关系。一般光滑 $Z^A$ 会改变领先球面度规，因此其完整正则作用须在允许这些度规变化的相空间上讨论；不能把固定 $q_{AB}$ 上写出的单荷配对当作完整 CPS 代数证明。

在 $t_L=\pi/2+u/L$ 处定义

$$
d(u)=\lim_{L\to\infty}La(t_L),\qquad v(u)=\lim_{L\to\infty}b(t_L).
$$

时间相位 $e^{-i\pi n}$ 抵消应力系数的 $(-1)^n$，留下

$$
F_S=\frac3{\lambda(\lambda-2)}d,\qquad
\partial_uF_V=-\frac3{2(\lambda-2)}v.
$$

所以密度给电剪切，横向动量给磁 **news**，不是直接给磁剪切。令 $Ih(u)=\int_{-\infty}^uh(s)ds$，固定早期所有 Coulomb 积分常数为零，平衡式逐次积分成为

$$
m=\frac38dY,\qquad
N_A^{S}=\frac38Id\,D_AY,\qquad
N_A^{V}=\frac{3\lambda}{8}I^2v\,V_A.
$$

再减去 $u\partial_uN_A$、以单位范数的 $Y,U,V$ 配对，就得到式 (13)：

$$
Q[Y,0]=\frac3{32\pi G}d,\quad
Q[0,U]=\frac{3\sqrt\lambda}{64\pi G}(Id-ud),\quad
Q[0,V]=\frac{3\lambda}{64\pi G}(I^2v-uIv).
$$

若另加初始质量或角动量多极，这些公式还须加齐次解；“从 news 得荷”的唯一性完全依赖早期数据的这个选择。

### 剪切为零，角荷仍可不为零

取实光滑 $A(k)$ 支撑于正频带且 $\int A\,dk=1$，$w(u)=\int A(k)\cos ku\,dk$。选磁谱 $B_V=-J_0ke^{i\pi(\ell+2)/2}A/2$，便有

$$
v=J_0w'',\quad F_V=-\frac{3J_0}{2(\lambda-2)}w',\quad
Q[0,V]=\frac{3\lambda J_0}{64\pi G}(w-uw').
$$

四极在 $u=0$ 有 $F_V=0$，却有 $Q[0,V]=9J_0/(32\pi G)$。角荷保存的是此前剪切的积分，不是当下剪切值。早、晚两端仍都回到零。

作者还在有限 AdS 中直接提取该荷（III C，PDF 9–11）。设 $p=1/R,\eta=L^{-2},x=L\arctan(R/L),f_L=1+R^2/L^2$，四极径向多项式为

$$
P_k=\frac i2(k^2-\eta)-\frac{3k}2p-\frac{3i}2p^2,\quad E_k=e^{-2ikx},
\qquad
\psi=2\Re\sum_n\frac{c_V\Delta k B_V(k)e^{-iku}}{k^2-4\eta}
(P_k+E_k\overline P_k).
$$

用保持边界角坐标的变换

$$
\beta(p,u)=-p\psi+2\int_0^p\psi(p',u)dp',\quad C_R=R\beta,
$$
$$
H_R=f_L\partial_R(R\psi)-R\partial_u\psi+R^2\partial_u\beta,\quad
N_R=\frac{3R}2(H_R+2C_R),\quad 8\pi GQ_{R,L}=N_R+6uC_R
$$

提取角荷。下端点不可扔：$E_k\overline P_k$ 的原函数是 $E_k(p)(p^2+\eta)(-k/4+ip/2)$。本次以 $dx/dp=-(p^2+\eta)^{-1}$ 对它求导，残差为零。保留此端点才能得到 $R/L\to0$ 波区内的正确 $9J_0/(32\pi G)$；固定 $R/L=c>0$ 会保留 $1+c^2/2$ 的曲率因子。未重跑论文完整的大 $L$ 有限管数值表。

## 4. 低频记忆：同一极限波形为什么不定单截面荷

先固定红外截止 $\epsilon>0$ 取平直极限。令 $g$ 为实偶光滑紧支撑函数，$g(0)=1$；$h(x)=0$ 于 $|x|<1$、$h(x)=1$ 于 $|x|>2$，定义

$$
F_{S,\epsilon}(u)=\frac{A_0}{\pi}\int_0^\infty g(k)h(k/\epsilon)\frac{\sin ku}{k}dk.
$$

每个有隙波包两端剪切都为零。但先 $\epsilon\to0$ 再观察 $u\to\pm\infty$，得到 $F_\pm=\pm A_0/2$，位移记忆 $A_0$；倒转次序则记忆为零。同时 news 的平方通量误差仅为 $O(\epsilon)$。因此有限能量收敛不控制端点记忆。

更敏感的是 $u=0$ 的原函数：

$$
IF_{S,\epsilon}(0)=-\frac{A_0}{\pi}\int_0^\infty\frac{g(k)h(k/\epsilon)}{k^2}dk
=-\frac{A_0C_h}{\pi\epsilon}+O(1),\quad
C_h=\int_0^\infty\frac{h(x)}{x^2}dx.
$$

这里 $g(k)-1=O(k^2)$ 使余项有界。$Q_U(0)=\lambda^{3/2}(\lambda-2)IF_S(0)/(64\pi G)$，故有限记忆和有限能量并不防止角荷发散。相反，两有限时间之间的荷差由

$$
\partial_u(IF-uF)=-u\partial_uF
$$

控制，可以有良好极限。

### 不靠事后减法的有限荷族

对四极，作者在有限 AdS 度规上同时取

$$
\epsilon=\tfrac14L^{-1/4},\qquad R=L^{2/3},\qquad U=2L^{1/8}.
$$

于是 $L\epsilon\to\infty$ 保证格点分辨低频带，$R\epsilon\to\infty$ 保证最低频也在波区，$\epsilon U\to0$ 保证尚未看到截止引入的慢尾。谱和分母 $k^2-L^{-2}$ 换成 $k^2$ 的误差为 $O(L^{-2}\epsilon^{-3})$，有限管曲率误差为 $O(R^2/(L^2\epsilon))$；沿此序列皆消失，入射相位可由光滑性估计压掉（IV A，PDF 13–15）。结果 $\Delta C_R\to A_0$，$\Delta m_{2m}=3A_0$，符合 $\Delta m_{\ell m}=\lambda(\lambda-2)\Delta F_S/8$。

接着只改 $2\epsilon<k<3\epsilon$ 的谱：

$$
a_\epsilon(k)=g(k)h(k/\epsilon)\ \mapsto\
a_\epsilon(k)+b_\epsilon\gamma(k/\epsilon),\qquad
\int_2^3\frac{\gamma(x)}{x^2}dx=1.
$$

变量代换 $k=\epsilon x$ 给出关键权重，而非仅说“软模不耗能”：

$$
\delta IF_S(0)=-\frac{A_0b_\epsilon}{\pi\epsilon},\qquad
\delta F_S(u)=O(|b_\epsilon|\epsilon|u|),\qquad
\|\delta\dot F_S\|_2^2=O(b_\epsilon^2\epsilon).
$$

取 $b_\epsilon=-C_h+\epsilon b$，是在**制备应力中**取消极点，不是对算出的荷任选有限 counterterm。作者从度规直接得到（式 (31)，PDF 16）

$$
Q_U(0)=\frac{3\sqrt6A_0}{8\pi^2G}
\left[\int_0^\infty\frac{1-g(k)}{k^2}dk-b\right].
$$

这里的有限积分必须包含 $g$ 支撑之外的尾部。记 $J=\int_0^\infty(1-g(k))dk/k^2$，则

$$
\int_0^\infty\frac{g(k)h(k/\epsilon)}{k^2}dk
=\frac{C_h}{\epsilon}-\int_0^\infty\frac{(1-g(k))h(k/\epsilon)}{k^2}dk
=\frac{C_h}{\epsilon}-J+O(\epsilon).
$$

最后一步利用 $1-g(k)=O(k^2)$，而 $h(k/\epsilon)-1$ 只在 $k<2\epsilon$ 非零。对原文的 $g(k)=e^{-k^2/(4-k^2)}$（$0\le k<2$，其余为零），本次数值积分得 $J_{[0,2]}=0.5637797735$，但 $J_{[2,\infty)}=1/2$，故 **$J=1.0637797735$、$J/\pi=0.338611619$**，与文中 $0.338612$ 一致；不能在全区间 $J$ 之外再加一个 $1/2$。

因此不同 $b$ 给同样的极限波形、记忆和辐射能量，却使荷相差 $-3\sqrt6A_0\delta b/(8\pi^2G)$。上述低频权重和误差阶是本次沿原式做的变量代换与估计；没有把一个有限频带数值测试当成此极限的证明。

每个固定截止的散射解都可满足空间无穷处相同的 antipodal matching，因为其端点角动量 aspect 都为零。要把 matching 传到去截止后的极限，需要对空间无穷衰减作**一致**控制；本文没有这个额外结论。另一种次序是在固定体半径先去截止，保留入射尾再取 $R\to\infty$，会选出晚期真空参考 $F_*=F-F_+$，并对应 $b=0$ 的有限项（式 (32)，PDF 17）。这与“所有制备都有唯一单截面荷”是两回事。

## 5. 二阶能量：线性磁质量为零不等于波不带能量

写 $g=g_{\mathrm{AdS}}+\alpha h^{[1]}+\alpha^2h^{[2]}+\cdots$。这里 $E_L$ 是 $\alpha^2$ 的系数，Hamiltonian 的二阶变分是 $2E_L$。磁四极在 $T=0$ 的一阶空间度规扰动为零，初始数据通过无迹外曲率进入：

$$
K^{[1]}_{RA}=\frac{d_2\psi}{2R\sqrt{f_L}}V_A,\qquad
K^{[1]}_{AB}=\frac{\sqrt{f_L}}2\partial_R(R\psi)S_{AB},\quad
f_L=1+R^2/L^2,\quad d_2=\lambda-2=4.
$$

定义球对称二阶径向度规 $[f_L-2G\alpha^2\mathcal M(R)/R]^{-1}$，Hamilton 约束和谐范数给（式 (35)，PDF 19）

$$
\mathcal M'(R)=\frac{d_2}{32\pi GR^2}
\left[f_L\{\partial_R(R\psi)\}^2+d_2\psi^2\right],\qquad \mathcal M(0)=0.
$$

正则中心固定积分常数；外部解则可另加 Schwarzschild–AdS 质量。分部积分的实际恒等式是

$$
\frac{f_L}{R^2}\{\partial_R(R\psi)\}^2+
\frac{d_2}{R^2}\psi^2
=f_L(\psi')^2+\frac\lambda{R^2}\psi^2+
\partial_R\left(\frac{f_L\psi^2}{R}\right).
$$

本次 Mathematica 对此恒等式求差得零。原点 $\psi=O(R^3)$、边界 $\psi=O(R^{-1})$ 使最后的端点项消失；用 $dx=dR/f_L$，得到

$$
E_{L,V}=\frac{d_2}{32\pi G}\int_0^{\pi L/2}
\left[(\partial_x\psi)^2+\lambda(R^{-2}+L^{-2})\psi^2\right]dx.
$$

任意时间还须加 $(\partial_T\psi)^2$。径向因子分解 $D_j=\partial_x-j/R$ 导出

$$
\int_0^{\pi L/2}[D_2D_1\sin(k_nx)]^2dx
=\frac{\pi L}4(k_n^2-L^{-2})(k_n^2-4L^{-2}).
$$

本次对 $L=1,n=0,1,2,3$ 精确积分均相符；一般模式的公式由作者的伴随算符论证给出。正交性继而给

$$
E_{L,V}=\frac{9J_0^2}{256G}\sum_n\Delta k\,k_n^4A(k_n)^2
\frac{k_n^2-L^{-2}}{k_n^2-4L^{-2}}
\longrightarrow\frac{9J_0^2}{256G}\int_0^\infty k^4A(k)^2dk.
$$

右边也是 Bondi news 的通量：$\int S^2=8$，$F_V=-3J_0w'/8$，故

$$
-\partial_uM_B^{[2]}=\frac{9J_0^2}{256\pi G}(w'')^2,\qquad
M_B^{[2]}(u)=\frac{9J_0^2}{256\pi G}\int_u^\infty(w''(s))^2ds.
$$

末式还用了早期 ADM 质量等于正则波包总能量、没有额外内部质量的条件。本次以论文归一化 bump、$G=J_0=1$ 重算谱和：$L=64,128,256$ 分别为 $0.258892472584,0.258833266067,0.258818409578$；连续积分为 $0.258813457840$，与 PDF 21 报告相符。未独立求解全部二阶非球对称度规。

电四极的能量归一化另由边界密度两点函数取得。设 $T_{2m}=\int Y_{2m}T_{tt}d\Omega$，$q=e^{-t_E}$，则其谱系数（式 (42)）为

$$
\langle T_{2m}(t_E)T_{2m}(0)\rangle=\sum_{n\ge0}R_nq^{\omega_n},\quad
R_n=\pi C_T\frac{\omega_n^2-1}{\omega_n(\omega_n^2-4)},\quad
\omega_n=2n+3,\quad C_T=\frac{3L^2}{\pi^3G}.
$$

本次直接积分论文的 $P_2(z)$ 投影核并展开至 $q^{11}$，得到 $\pi C_T(8q^3/15+8q^5/35+16q^7/105+80q^9/693+40q^{11}/429)$，与上述 $R_n$ 前五项逐项相同。由 $t_n=3L(-1)^n\Delta kB_S/(16\pi G)$、单引力子能量 $k_n$，

$$
E_{L,S}=\sum_nk_n\frac{|t_n|^2}{R_n}
=\frac3{128G}\sum_n\Delta k\,k_n^2|B_S(k_n)|^2
\frac{k_n^2-4/L^2}{k_n^2-1/L^2}.
$$

本次代入 $C_T,\Delta k=2/L$ 检验此归一化，差为零。记忆谱 $B_S=4A_0a_\epsilon/(\pi k)$ 使 $k^2$ 抵消 $1/k^2$，故

$$
\lim E_{L,S}=\frac{3A_0^2}{8\pi^2G}\int_0^\infty g(k)^2dk.
$$

缩窄低频带的改动能量趋零，但前一节的 $k^{-2}$ 荷权重不趋零，这才是“同能量而不同角荷”的机制。

## 6. 边界 ANEC：线性消失和二阶严格为正是不同论证

点态负零能量不是中心奇异性的判据。无迹应力在单位空间方向平均后有 $\langle\tau_{ij}k^ik^j\rangle_n=3\tau_{tt}/2$；无能量单极而非零的光滑高阶谐必有某个点、某方向负值。正则波同样如此。

完整平直边界 null line 映到圆柱的大半圆后，ANEC 与下式成正比，比例取决于共形框架和仿射归一化且为正：

$$
\mathcal I_\gamma^{[p]}=\int_{-\pi/2}^{\pi/2}\cos^3s\,
T_{ij}^{[p]}K^iK^jds,\qquad K=\partial_t+\partial_\phi.
$$

正则模式在赤道上仅留下 $q=\omega-m$ 为正奇数的谐。由 $4\cos^3s=3\cos s+\cos3s$，积分只可能看见 $q=1,3$。但应力守恒给出的收缩系数为

$$
A_S=\frac32-\frac{2\omega m}\lambda+
\left(1-\frac{2\omega^2}\lambda\right)\frac{\lambda/2-m^2}{\lambda-2},\qquad
A_V=2\left(1-\frac{\omega m}{\lambda-2}\right).
$$

标量仅有 $(n,m)=(0,\ell),(0,\ell-2),(1,\ell)$ 可能共振，三者 $A_S$ 都为零；向量仅有 $(0,\ell-1)$，$A_V=0$。本次 Mathematica 对一般整数 $\ell\ge2$ 代入，四个残差均精确为零。这在有限 $L$ 就证明任意有限正则波包的线性完整线积分为零，不需要取平直极限。

二阶先作旋转平均：各向同性应力有 $T_{tt}=LE_L/(4\pi)$、压力为其一半，且 $\int\cos^3s\,ds=4/3$，所以

$$
\overline{\mathcal I^{[2]}_\gamma}=\frac{LE_L}{2\pi}>0.
$$

这只证明平均为正。逐条线的严格正性另用边界 CFT 的能量探测器：$\mathcal E_\gamma|0\rangle=0$，一阶态 $|g\rangle$ 给二阶值 $\langle g|\mathcal E_\gamma|g\rangle$；两导数 Einstein 对偶的静止系探测器在两极化上正比于恒等，boost 后核为

$$
\frac{M^3}{2\pi(p^0-\mathbf p\cdot\mathbf n)^2},\qquad M=\sqrt{-p^2}>0.
$$

以非零正动量测度积分即严格为正。这一段依赖作者引入的 CFT 正性和 Einstein 三点函数输入，本次未从 CFT 重新推导；不能只凭旋转平均把它替代掉。

非零记忆的去截止极限还有 $\int_\epsilon^{k_*}dk/k$ 的一引力子范数发散。有限能量不等于存在同一 Fock 空间内的归一化极限态；指定 null line 上的极限 ANEC 还需独立收敛和仿射归一化控制。本文所证明的物理态必要测试在每个有限 $L$、有截止的波包上成立。

## 7. 两个奇异对照，以及当前工作可直接借用的对象

附录 A（PDF 28–29）的外部多极场以 $P_\ell(\chi)$、$\chi=\sqrt{1+r^2}\sin t/r$ 构造，中心按 $r^{-\ell}$ 发散，频率却落在 $|\omega|\le\ell$，不在正则正常模谱上。其四极沿两条旋转相关的 null line 得 $\pm\mu/(2L)$ 的线性 ANEC（省略共同正的物理归一化）。本次直接积分该多项式核得到 $1/2$，一般外部多极的收缩系数也复现为 $3/[(\ell+1)(\ell+2)]$ 和 $6/(\ell+2)$。这排除它作为真空附近普通态的首阶扰动；并不说明所有有内部奇点的正质量黑洞都违反 ANEC。

附录 B（PDF 29–31）的冲击解则由局部全纯映射的 Schwarzian $F(z)=\{h,z\}$ 控制：$T_{zz}=-2L^2F\delta(t_{\mathrm{dS}})/(\pi G)$。穿越规则点的两条正交 null line 使 $\Re[F(K^z)^2]$ 变号，故即使避开角缺陷也能出现负平均。平直冲击剪切 $C_{zz}=-4U_+F$ 连续，二阶导数是 delta，给有限潮汐冲量；奇异不等于“每次穿越都有无穷冲量”。边界轮廓矩线性测量该冲量，而圆球角荷是二次量。把二者认作同一 Hamiltonian 尚需缺陷小圆和冲击面的辛通量处方，本文明确没有完成。

对当前 CPS／AdS 项目，最可复用的是三件具体对象：一是带归一化的 $d,v\mapsto(F_S,\dot F_V)\mapsto(m,\widehat N_A)$ 字典；二是 $I^2v-uIv$ 和 $Id-ud$ 对早期积分常数的依赖；三是对 $a_\epsilon$ 的缩频带变形，用于测试某个荷在拟采用的辐射拓扑上是否连续。迁移时须保留实球谐单位范数、$1/(8\pi G)$ 的角荷归一化及 CFR 的剪切修正，并明确相空间是否允许 $q_{AB}$ 变化。

**Verified:** 本次复现了四极球面散度、$K_A$ 和范数，Jacobi—Bessel 实波包收敛数值，有限管积分中的入射原函数，能量分部积分、四个径向模范数、磁谱能量值，电两点投影前五项及能量归一化，以及一般 $\ell$ 的线性 ANEC 共振抵消；低频荷偏移的变量代换已在正文展开。

**Assumptions:** 线性引力辐射、固定圆柱源度规、中心正则、早期 Coulomb 数据归零；普通波包频谱光滑紧支撑且有隙，记忆族严格采用所述极限次序；二阶正性使用两导数 Einstein／相应 CFT 输入。

**Not verified:** 全部二阶非球对称场、所有有限管数值表及一致余项估计未独立重做；量子荷交换子、去截止后的一致空间无穷匹配、单条线的极限 ANEC 不由本文现有计算确定。
