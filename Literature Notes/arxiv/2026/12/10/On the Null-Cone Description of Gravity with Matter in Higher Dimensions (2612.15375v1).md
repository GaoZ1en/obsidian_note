---
paper id: 2612.15375v1
title: On the Null-Cone Description of Gravity with Matter in Higher Dimensions
authors:
  - Dmitry S. Ageev
publication date: 2026-12-09T17:50:19Z
abstract: |-
  The paper extends the characteristic and reduced phase-space formulation of finite null regions to Einstein gravity coupled to a nonlinear sigma model in arbitrary dimension. It studies the resulting dressed observables and the information lost by a geometric clock, then specializes to vacuum for a conditional Lorentzian replica and state-counting construction.
comments: "90 pages + appendices (116 PDF pages)"
url: https://arxiv.org/abs/2612.15375v1
summary: "Finite-cut canonical data and matter-coupled matching give a concrete sewing model; the clock, corner generator, and quantum trace impose logically different conditions."
tags: []
---

# 从 null profile 重建仿射距离

[v1](https://arxiv.org/pdf/2612.15375v1)，下引 PDF 页码等于印刷页码。先读 pp. 32–44 与附录 B、C：已有的区域缝合计算可直接拿三件东西作对照——场依赖切面坐标的变分、角点的相对法标架、标量通量的可积性障碍。§4 的一圈结果另有量子测度假设，且只含真空引力涨落，不能用来补经典推导中任何未给定的边界条件。

§2 pp. 7–13：号差 $(-+\cdots+)$，$D=n+2$，作用量为 Einstein–Hilbert 加 $-\tfrac12 H_{IJ}\partial_a\Phi^I\partial^a\Phi^J-V(\Phi)$，$H$ 正定。固定生成元空间的参考测度 $d\mu_0$，$q_{AB}=r^2h_{AB}$ 且 $d\mu_h=d\mu_0$。仿射导数记 $'$，$B_{AB}=q'_{AB}/2$，则 $q^{AC}B_{CB}=(r'/r)\delta^A_B+(h^{-1}h')^A{}_B/2$，后项无迹。将 $\theta=nr'/r$ 代入 $\theta'+\theta^2/n=-\sigma^A{}_B\sigma^B{}_A-8\pi G H_{IJ}\Phi^{I\prime}\Phi^{J\prime}$，$(r'/r)^2$ 抵消得 $r''=-(r/n)Q_\lambda$；$\Lambda,V$ 的应力迹项因 $k^2=0$ 不进入此式。xAct 核对了光学分解的缩并，Mathematica 核对了径向消项及坐标转换。

要在 $r_i=\epsilon R$ 到 $R$ 的两截面之间使用 $v=r/R$，须有 $p=r'>0$，不是只要无焦散。以 $Q_v=\tfrac14\operatorname{tr}[(h^{-1}h_v)^2]+8\pi G|\Phi_v|_H^2$，$\partial_\lambda=(p/R)\partial_v$ 给 $p\partial_v p/R=-vp^2Q_v/(nR)$。于是 (14)–(18) 为

$$\Xi(v)=\frac{1}{n}\int_\epsilon^v t Q_v(t)dt,\qquad p=p_i e^{-\Xi},\qquad \lambda_v=(R/p_i)e^{\Xi},\qquad u_*=p_i[\lambda(1)-\lambda(\epsilon)]=R\int_\epsilon^1 e^{\Xi}dv.$$

仿射伸缩的因子在 $p_i$ 与间隔相消；但 $d\mu_0$ 与几何选切仍是定义的一部分。规则顶点用观察者的天球测度时 $p_i=1$；各方向的标量极限须为同一点值，一阶导数须来自同一个时空梯度。$\Xi\ge0$ 给 $u_*\ge(1-\epsilon)R$，用 $R^{n-1}$ 加权后分子下界是 $(1-\epsilon)A$，分母由 Hölder 至多 $A^{(n-1)/n}\mu_0(S)^{1/n}$，故 $\bar u_*\le L$ 给 $A\le\mu_0(S)[L/(1-\epsilon)]^n$。这不控制最终切面附近的点态 $p$：把固定总焦聚压入宽 $\delta$ 的末端层，$p/p_i$ 的变化不小但 $\int(e^\Xi-1)dv=O(\delta)$；亦无角导数进入 $Q_v$。§2 的最小加权幂与集中反例是在单叶数据上，不自动延拓到规则双锥。

光学约束之外，§2 pp. 14–17 用 $k=\partial_\lambda,\ell=\partial_w,k\cdot\ell=-1$ 的 affine Gaussian null 坐标。给初值后，先以面积密度 $a=r^n$ 作积分因子解 $(\partial_\lambda+\theta)\omega_A=D_A\theta-D_B B^B{}_A+8\pi G\langle\Phi',D_A\Phi\rangle_H$。再解另一第二基本形式 $C_{AB}$ 的线性运输；对 (35) 取迹时 $\partial_\lambda q^{AB}=-2B^{AB}$，其 $-2B^{AB}C_{AB}$ 抵消右端取迹后除以 2 所得的同类项，从而

$$\partial_\lambda(a\bar\theta)=a[-\tfrac12 R[q]+D_A\omega^A+\omega_A\omega^A+\Lambda+8\pi G(\tfrac12|D\Phi|_H^2+V)].$$

这一步的缩并已用 xAct 核对。另一侧标量导数 $\Pi=d\Phi(\ell)$ 用 $2D_\lambda+\theta=2a^{-1/2}D_\lambda a^{1/2}$ 及目标空间平行输运，源为 $D^AD_A\Phi+2\omega^AD_A\Phi-\bar\theta\Phi'-\operatorname{grad}_H V$。$F$ 再由混合 Einstein 方程 (42) 求得，含 $\langle\Phi',\Pi\rangle_H$。三种标量信息不可互换：$T_{kk}=|\Phi'|^2$，$T_{kA}=\langle\Phi',D_A\Phi\rangle$，$T_{k\ell}=|D\Phi|^2/2+V$；最后一个消掉两 null 导数的混合项。此序列使用由相交另一叶或 cap 提供的初值，不是从一个时钟复原两叶。

 pp. 20–31 的逆问题可由两例抓住：$V=\Lambda=0$ 的 Rosen 平面波中，任意 $X(v)$ 沿同一 null 参数，波算符与目标空间联络项都因梯度成 null 而为零。$T_{vv}=|\dot X|^2$，所以 $R''+8\pi G|\dot X|^2R/n=0$。取等速直线与圆，两者同应力与度规却不能由目标空间等距相联系。另一方面测量所有 null 方向 $k=(1,e)$ 给 $M_{00}+2M_{0i}e_i+M_{ij}e_ie_j$，$M=\Phi^*H$；球面一、二阶矩分别取出 $M_{0i}$ 与空间无迹部，常数只给 $M_{00}+M_{ii}/(D-1)$，一般只识别 $M$ 模掉 $g$。若两个正半定候选差为非零倍 $g$，至少一个在 $D-1$ 维空间子空间上正定（交换候选以使倍数为正），所以目标维数小于 $D-1$ 时差只能为零；这仍不反演场值。附带的目标路径长度界只在有限内段有效：焦聚乘 $v$，再以 $e^{-t\Xi}$ 作加权 Cauchy–Schwarz，可界远离 $v=0$ 且远离末切面的位置；不能推出所有角 Sobolev 范数有界。

# 有限切面的辛形式、逆与区域匹配

§3 (115)–(120)：取 $\Omega=\delta\Theta$、$\iota_{X_F}\Omega=-\delta F$，标量取 $\Theta_\Phi=\int a\langle\Phi',\delta_\lambda\Phi\rangle_H\,d\lambda d\mu_0$。$aH_{IJ}\Phi^{J\prime}$ 是受约束动量，不是独立 null 数据。变分用目标空间 Levi-Civita 联络，因其保度规且无挠，标量项给 $a(\langle D_\lambda X\Phi,Y\Phi\rangle-\langle D_\lambda Y\Phi,X\Phi\rangle)$ 加上 $X(a)\langle\Phi',Y\Phi\rangle-(X\leftrightarrow Y)$。固定面积时分部积分的算子是 $2aD_\lambda+a'$，齐次解乘 $\sqrt a$ 后平行；直线上逆给 $-\operatorname{sgn}(\lambda-\lambda')/4$（对 $\sqrt a\,\phi$），有限段还要选切面变分。常数平移即使保持焦聚，也有 $J_{\rm sh}=\int a\phi'$，不是自动的辛退化方向。

在有规则顶点且 $p_i$ 固定的坐标中，定义 $f=\delta_v\lambda/\lambda_v$。代入 $\delta_\lambda Z=\delta_v Z-fZ_v$，$\delta_\lambda\log a=\delta\log R^n-nf/v$，$f_v=\delta\log\lambda_v-\Xi_v f$。剪切与标量的位移项合为 $-K v^nQ_v f$；面积项的位移是 $n(n-1)Kv^{n-2}f$，用 $\Xi_v=vQ_v/n$ 相加写成 $nK\partial_v(v^{n-1}f)-nKv^{n-1}\delta\log\lambda_v$，其中 $K=R^n/(8\pi G)$。顶点 $f=O(v)$ 不给端点项；终面位移以同一处方抵消 $nKf(1)$。$\delta\log\lambda_v=\delta\log R+\delta\Xi$ 的面积项只差一个全变分，故得到 (124)（p. 35）：

$$
\begin{aligned}
\Theta_{\rm red}&\simeq\int d\mu_0\,K(\alpha_n-\delta J_n+\delta\Gamma+\Upsilon_{\rm fr}),\\
\alpha_n&=\int_0^1 dv\,v^n[\tfrac14\operatorname{tr}(h^{-1}h_vh^{-1}\delta_v h)+8\pi G\langle\Phi_v,\delta_v\Phi\rangle_H],\\
J_n&=n\int_0^1v^{n-1}\Xi(v)dv=\frac1n\int_0^1v(1-v^n)Q_v(v)dv,\qquad
\Upsilon_{\rm fr}=\frac{k\cdot\delta\ell-\ell\cdot\delta k}{2(-k\cdot\ell)}.
\end{aligned}
$$

Mathematica 核对 $J_n$ 的换序权。$J_n$ 不是指数时钟；$-K\delta J_n$ 贡献 $-\delta K\wedge\delta J_n$，只在逐点固定 $K$ 时成为全变分，固定总 $A$ 不够。固定 $k\cdot\ell$ 只限制两个法向变分的和，不能去掉 $\Upsilon_{\rm fr}$。附录 B.1 (B.4)–(B.7) 解释有限 cap 的差别：在 $v=b$ 处 $\Delta a=b^n\delta a_S+na_Sb^{n-1}\delta b$，固定面积和固定分数半径是不同的变分空间。仿射到 areal frame 的势差含 $nK[v^{n-1}f]^1_b+[\log|\lambda_v|\,\Delta(Kv^n)]^1_b$；前者移动切面，后者换 joint 归一化。换积分下限但不保留这两项不是有限 cap 的 CPS。

(130)–(137) 与 B.2 给不要求正膨胀的逆法。令 $Z=(h,\Phi)$，$\gamma_Z(X,Y)=\tfrac12\operatorname{tr}(h^{-1}Xh h^{-1}Yh)+16\pi G\langle X\Phi,Y\Phi\rangle_H$。取 $(\log V')'=\kappa+(n-1)\theta/n$ 后，$a''-(\kappa+(n-1)\theta/n)a'$ 变成 $(V')^2\ddot a$；势的位移项正比于 Raychaudhuri 约束，约束面上剩下辐射势与端点。把该坐标归一到 $s\in[0,1]$，$T=Z_s$，记 $L=\partial_s^2+|T|_\gamma^2/2$，有 $La=0$。在 $a>0$ 时两个 Dirichlet 端解 $aJ(s),a[J(1)-J(s)]$（$J(s)=\int_0^s a^{-2}$）的 Wronskian 为 $-J(1)$；故 (B.12) 的核取负号且一阶导数跳跃为 $+1$，与 $a'=0$ 无冲突。它只解面积响应 $L A_U=-a\gamma(T,D_sU)$。将 $Lb=\gamma(T,U)$ 且 $b|_{0,1}=0$ 代入辛形式，$\int A_Y\gamma(T,U)=\int bL A_Y-[b'A_Y]_0^1$，再分部积分得到

$$D_ZU=(2aD_s+a')U+T A_U-D_s(abT),\qquad [ -a\gamma(U,Y)-b'A_Y]_0^1$$

作为体算子和端点配对。以 $w=U-bT/2,y=A_U-a'b/2$，$D_ZU=j$ 给 $y''=-\gamma(T,j)/2$、$(2aD_s+a')w=j-Ty$、$b''=\gamma(T,w)$；Mathematica 在沿曲线的平行基中核对了这三步的代数。依次解 $y$ 的端值问题、$\sqrt a\,w$ 的平行输运、$b$ 的 Dirichlet 问题；还须满足 (B.16) 的 cap 与共同角点切向条件。这是弱辛形式 Hamiltonian 值域内的逆，不是对任意点态函数的 Poisson 核。

若需要显式成对坐标而非求逆，B.3 (B.17)–(B.24) 将两支数据放在辅助三角形的两轴，$w=1-(1-b_L)r-(1-b_R)l>0$，用 $I=\int (Kw^n/2)\gamma(Z_r,Z_l)drdl$。轴的体方程是 $D_l Z_r=D_r Z_l=n[(1-b_R)Z_r+(1-b_L)Z_l]/(2w)$；斜边的场 $Q=Z(r,1-r)$ 与法向动量 $(Kw^n/2)\gamma(Z_r+Z_l,\cdot)$ 给正则配对。变分 $I$ 同时产生轴势和 $\gamma(Z_r,Z_l)\delta(Kw^n/2)$，换角标和 cap 位置另有 (B.20)；因此角/cap 动量须按 (B.21) 平移，不能只替换两支的辐射坐标。辅助问题要求有限正 $b_j$ 及完全目标或解留在紧子集，不能用它证明物理双锥发展。总面积从局部面积密度分离后仍有均值零的形状动量 (B.23)。

# 荷的可积性、接口与 dressed 插入

固定参考法向且 $\delta_a\Gamma=a(y)$，辛配对给 $H_a=\int aK\,d\mu_0$；$H_Y=\int K\omega_AY^A d\mu_0$，闭 $S$ 上 $\{H_a,H_Y\}=-H_{Y^A\partial_Aa}$。对场依赖 $a(K)$，Iyer–Wald 调整中扣去 $Q_{\delta\xi}$，所以积分的是 $\int^K a(x)dx$，不是 $K a(K)$。对法向移动 $fk$，$h^\Phi_{fk}=-\int fa\phi'\delta\phi$，其外微分保留 $-\int f(a\delta\phi'\wedge\delta\phi+\phi'\delta a\wedge\delta\phi)$；固定面积仍不能令其为零。附录 A 以 Palatini 变分先得到 $D_\omega\Sigma_{ab}=0$ 的无挠分支，再保留边界洛伦兹标架、cap 和 joint；C.1 (C.8)–(C.11) 在其边界处方下利用 cross focusing 把含 $|D\Phi|^2,V$ 的 Legendre 体项写为径向导数加角散度。闭等坐标切面可去角散度，斜切不可。移动域还要用 $\chi=\delta X\circ X^{-1}$ 的 $\theta+\iota_\chi L$ 和 $Q_\chi$ (C.12)。具体而言，若 $\iota_t^*\Theta=p\delta q+\delta\chi_t$，则 $\Theta(d\iota_t/dt)=p\dot q+d\chi_t/dt-\partial_t\chi_t+\Theta(\partial_t\iota_t)$，故 (149) 为 $H_{\rm red}=B_\xi\circ\iota_t-\Theta(\partial_t\iota_t)+\partial_t\chi_t$。把角/cap 位移已计入的势再加一遍 (C.13) 会重复计数。该式还假定 $B_\xi$ 在相应域可微，不会替你消掉上面的标量通量。

C.3 pp. 102–103 是最适合移植的缝合公式。令 $Y$ 识别切面，$k_+=e^\gamma Y^*k_-$、$\ell_+=e^{-\gamma}Y^*\ell_-$。把它代入 $-\ell_b\nabla_A k^b$，交叉正规化给 $+\partial_A\gamma$，于是若 $J_A=K\omega_A$，

$$K_+=Y^*K_-,\quad J_+=Y^*J_-+(Y^*K_-)d\gamma,\quad \Theta_{\rm rel}=\int_S d\mu_0\big[(Y^*J_-)_A((DY)^{-1}\delta Y)^A+K_+\delta\gamma\big].$$

密度拉回包括 Jacobian。把两侧拉回同一通量取向，$\Pi_{\Phi,+}=\Pi_{\Phi,-}$、$\widehat\delta\Phi_+=\widehat\delta\Phi_-$（$\widehat\delta\Phi=X^*(\delta\Phi+\chi\Phi)$），相减后标量面势为零；在同一 Lorentz frame 的 Palatini 面势也相消。先匹配整个重叠面并商去**共同**界面变换，若有外参考系才保留相对变换。只在一张切面上配 $K,J$ 不能恢复横向导数、cap 内的辛结构或共同发展。

pp. 41–44 固定面积、规则顶点的球对称标量例提供一项直接可复算的混合效应。$\Omega=A\int v^n\delta\phi'\wedge\delta\phi$；对紧支撑 $f$，$B_f=A\int v^n(f\phi'-f'\phi)$ 的变分为 $-A\int(2v^nf'+nv^{n-1}f)\delta\phi$，故 $X_f\phi=f$。固定仿射标签的 $O_\lambda=\phi(v(\lambda))$ 还须 $0=X_f\lambda(v)+Re^{\Xi(v)}X_fv$。以 $c_n=8\pi G/n$ 和 $X_f\Xi(s)=2c_n\int_0^s t\phi'(t)f'(t)dt$ 换序得 (160)：

$$\{O_\lambda,B_f\}=f(v)-2c_n\phi'(v)e^{-\Xi(v)}\int_0^v dt\,t\phi'(t)f'(t)\int_t^v ds\,e^{\Xi(s)}.$$

当 $\phi'=b\neq0$，$f\ge0$ 非零且支撑于 $(0,v/2)$ 时，$[t\int_t^v e^\Xi ds]'\ge(v-2t)e^{\Xi(t)}>0$；分部积分给正括号，即使 $f(v)=0$。在固定 $K$ 的四维 patch 取 $h=\operatorname{diag}(e^s,e^{-s}),s=\sqrt{16\pi G}Z$，则 $\operatorname{tr}(h^{-1}h')^2/4=8\pi G Z'^2$。以剪切平移代入同一位移式，第一项为零、第二项以 $Z'$ 替换积分内的 $\phi'$，仍非零；在弱焦聚中核导数是 $v-2t$。这是选点机制而非辐射辛矩阵的交叉项，亦非完整理论的 spacelike 交换子。

# 有界时钟并不等于有限态数

§3 pp. 45–49 限制 $\phi=q+bv$，固定 $A$。拉回辛势给 $P=Ab/(n+1)$、$\Omega=\delta P\wedge\delta q$，第二项 $A b\delta b/(n+2)$ 为全变分。$U(P)=R\int_0^1 e^{c_n b(P)^2v^2/2}dv$ 自 $R$ 起随 $|P|$ 单调。实目标的 $L^2(\mathbb R,dP)$ 中 $U$ 是自伴乘法算子，$L>R$ 给非零且无限秩的 $L^2([-P_L,P_L])$；目标改为周期 $2\pi\ell$，untwisted $P_j=\hbar j/\ell$，维数才是 $2\lfloor\ell P_L/\hbar\rfloor+1$。压缩 $e^{iq/\ell}$ 为有限移位，最高动量被杀掉，利用动量投影可从相邻移位生成矩阵单位，而不是保留 Weyl 算符。实线上的 dressed $\hat O_\lambda=i\hbar\partial_P+g_\lambda(P)$，$g_\lambda=b(P)v(\lambda;P)$，由 $\int_0^{g_\lambda}e^{c_n w^2/2}dw=b(P)\lambda/R$ 得 $g'_\lambda=\lambda e^{-c_n g_\lambda^2/2}/(RA/(n+1))$；两算符在共同紧支撑核上的括号为 $i\hbar(g'_{\lambda'}-g'_\lambda)$。乘法相位 $e^{i\int g_\lambda dP/\hbar}$ 共轭实线导数给自伴域，但并不选择压缩到区间后的端点条件。类似地正 $K$ 不允许酉谱平移：谱对两向平移不变与下有界矛盾，半线只能用单边等距移位或改成尺度生成元 $i\hbar(K\partial_K+1/2)$。

§4.1 改为真空 $\Lambda=0$、$m=D-2$、$\ell_P^m=G_D\hbar$、$s=A/(4\ell_P^m)$。论文取 $P_L=1_{[0,L]}(\hat U)$，需有适当的共同谱实现。corner charge $A/(8\pi G_D)$ 的 $2\pi$ 虚 boost 给权 $e^{-s}$，不是微观简并度。若 $s\le s_*$，带严格正 area window 的反射准备权 $W$ 满足 $c_*P_L\le W\le P_L$。若有无限维，小面积区间 $I$ 可容纳无限多向量；可用每组至少 $r$ 个、至多一个在 $I$ 外的基底穷尽。任一阶段的归一化准备态满足 $\langle(s-s_0)^2\rangle\le\delta s^2+s_*^2/(rc_*)$；$|e^{ix}-1|\le|x|$ 令 norm-one 两侧探针的 boost 响应至多 $|\eta|\sqrt{\langle(s-s_0)^2\rangle}/\pi$。从探针差减去一个比未切几何响应更小的正数，所有部分和非正而未切答案正。故只有**假定**全态、与排序无关的闭缝收敛，且未切态有非零 boost 响应时，才排除无限秩。另一个直接判断是 $\operatorname{Tr}(PWP)\ge c_*\operatorname{rank}P$：若未切的 identity closure 本身已被证明为有限正迹，即已足够。附录 D 的短距自由剪切 Gaussian 和 smeared 正频界支持局部响应，不给这个收敛定理。§5 的实标量 shift 阻碍也值得保留：若非零有限秩投影与所有平移对易，压缩协变且归一的实线 POVM 再取归一迹会得到平移不变概率测度，单位区间分割立刻矛盾。

# 固定面积的一圈密度与改变系综

§4.2、附录 E–F：仍只对大 Schwarzschild–Tangherlini 真空鞍点。记 $d\mu_L=e^{-s}dN_L\simeq W_L(s)ds$；窄滤波与每单位面积的密度不同。复制同一切面、令 replica 数 $N$ 的平滑法平面为 $d\rho^2+a_N(\rho)^2d\vartheta^2$，$a_N'(0)=1,a_N'({\rm outside})=N$，则 $\int R_\perp dA=-4\pi\int a_N''=4\pi(1-N)$，Einstein 相对作用量为 $(N-1)s$。在固定面积 Hessian 中这项的二次变分以面积乘子的 $(1-N)\delta^2s$ 抵消（E.1），不能另外插入一次面积接触项。先由 Palatini 的 $\Sigma_0ww+\Sigma_1D_\omega w+\Sigma_2F$ 解线性无挠并确定 bulk Hessian；若要比较物理约化高斯与惯用协变规范固定高斯，还须对齐测度、边界域与约束 Jacobian。

采用作者的 de Donder graviton/ghost Laplace 型算子 (270)，$k_N(t)=\operatorname{Tr}_2 e^{-tD_{2,N}}-2\operatorname{Tr}_1e^{-tD_{1,N}}$。$K_D^{\rm cone}=-\partial_N[k_N-Nk_1]_{t^0}|_1$，来自 $dt/(2t)$ 从固定微观尺度积到 $b^2$，$b$ 为黑洞半径。在 smooth regulator 上先取线性 deficit 再去平滑；局域级数为 $(4\pi t)^{-m/2}\sum b_j t^j$，所以奇 $D$ 在同样的 matched-cap、无额外尺度模式处方下无 $t^0$。偶 $D$ 对热核局域不变量取 $k_{01}$ 的欧拉变分，乘 $2\pi\Omega_m b^m/(4\pi)^{D/2}$。$D=4$ 用 $F_4=(D^2-33D+540)R_{abcd}R^{abcd}/360$ 在 Ricci-flat 上的首变分，$\partial_{01}R_{abcd}R^{abcd}=8/b^2$，给 $212/45$。$D=6$ 则不能预先丢 Ricci 一次项：例 (279) 的不变量在 Einstein 上为零，而其 $k_{01}$ 导数为 $(180-2\cdot240/6)b^{-4}=100b^{-4}$，单项给 $25/3$。实际计算以 $X=b^3/r^5$、截面曲率 $(6X,-3X/2,X)$（重数 $1,8,6$）构造向量与对称张量表示的 $E,\Omega_{ab}$；先变 $k_{01}$ 再代回。Mathematica 由 (E.8) 复算 $C_2,C_3,J=(240,1560,510)$（$b=1$）及 Table 3 中 $E^3$、$RE^2+C_2E$ 两行的加权导数 $-252,224/3$。另核对 (E.10) 的法平面 Laplacian 为 $-90/b^4$，给导数不变量贡献 $-720(317/1680)b^{-4}$；与其余表列代数项相加为 $K_6^{\rm cone}=-2279/1260$。未逐项重算完整 off-shell $a_3$ 或验证权重中的全部热核输入。

归一化的 radius 零模方向 $\partial_s g=2g/(ms)$ 给 DeWitt Jacobian $J_N\propto(b/\ell_P)^{D/2}/s$。固定共用面积的积分 $\int dz\,\delta(z/J_N+L_\perp\gamma_\perp)=J_N$，不是对正交涨落另加一次 $\delta(L_\perp\gamma_\perp)$。从每个热迹去一个 radius mode 给 replica $+N-1$，熵中是 $-\log(b/\ell_P)$；和 $\log J_1$ 相加恰为 $-\tfrac12\log s+O(1)$。角识别用归一 Haar 测度，假定无额外有尺度的集体坐标。故每单位 $ds$ 有 $\log W_L=(K_D^{\rm cone}/m-1/2)\log s+O(1)$，反解 $dN_L\simeq e^sW_L ds$。若按 $\sigma\propto s^\alpha$ 的窄窗制备，积分再给 $\alpha\log s$。**这些是指定协变处方下的系数**：论文另假定 (281) 的 reduced/covariant replica log 差 $\Delta K_D=0$；仅由经典辛势或同一个 on-shell bulk Hessian 不足以认定。

§4.3：对同一表示的一族 nested 截断，令 $X=U/L,Y=s/s_*$，$Y^{1/m}\le X\le1$。额外平衡假设是 $\langle X\rangle\to q\in(0,1)$，且多出的仿射间隔为 $o(L)$。$F(L)=\int_0^L Z(t)dt=L Z(L)(1-\langle X\rangle)$，因为每一态的权不随 cutoff 改变。于是 $d\log(F/L)/d\log L\to q/(1-q)$，$Z(xL)/Z(L)\to x^{q/(1-q)}$；$\langle X-Y^{1/m}\rangle\to0$ 给极限分布 $Y=X^m$。内部宏观 band 的宽度为 $O(s_*)$，与固定面积密度比较得 $c_D=1/2+K_D^{\rm cone}/m>0$，$\Pr(Y\le y)\to y^{c_D}$，$S_L=\langle s\rangle+c_D\log\langle s\rangle+O(1)$。幂律给均值 $c_D/(1+c_D)$（Mathematica 复核矩）。均匀数态会被 $e^s$ 推向上端，不能替换为反射态；最小保留概率 $p$ 的秩按从小 $s$ 开始截，$\log r_p\sim s_*p^{1/c_D}$。固定 replica $N\ne1$ 时 $e^{(1-N)s_*Y}$ 选上下端；$N-1=\tau/s_*$ 才保留 $c_D\int_0^1y^{c_D-1}e^{-\tau y}dy$ 的过渡。结论用区间内均匀的 semiclassical 密度，不承诺端点附近的逐级谱。

§4.4：经典小旋转转换用 $d s_M/dM\propto b\propto s_M^{1/m}$，旋转在固定面积中已计数；按面积差指数重权 Gaussian 会改协方差而在协方差无尺度时不添 log。因此每单位质量 log 系数先是 $K_D^{\rm cone}/m-1/2+1/m$。物理 ADM 质量还需外部同一重整化理论：附录 F 用变耦合第一律把 $K_D^{\rm ext}$ 与局部 Wald/cone 项相减，$\delta s|_M=(K_D^{\rm ext}-K_D^{\rm cone})\log(b/\ell_P)$。$D=6$ 的切面与 exterior 分别为 $-2279/1260,-739/1260$，差 $11/9$，所以系数从 $-3539/5040$ 转为 $-1999/5040$；Mathematica 核对了系数组合以及 (F.1) 的导数项径向积分等式，不把这种一致性当作测度匹配证明。§5 和 D 的另一条估计只是在有固定 cap、端点约束的辅助圆平锥上：正二次形式结合球面与径向谱给 $N_{\rm rad}(\nu)\lesssim(s\nu)^{m+1}$，从 $\log d\le\beta Q_*+O((s/\beta)^{m+1})$ 优化得指数 $(m+1)/(m+2)$。不适用于直接替换成黑洞视界，也未解决薄 null 面上的复合算符或非线性时钟的连续域。

最实用的回读顺序是 (124) → (B.4)、(B.7) → (C.17)–(C.19)，然后用 (144)–(146) 测试移动缝是否还有通量。若要量子化，先指定完整匹配变量上的态与算符域，再谈闭缝迹；即使有一个可自伴的正时钟，条件式的真空计数也不能移给有 sigma-model 涨落的理论。
