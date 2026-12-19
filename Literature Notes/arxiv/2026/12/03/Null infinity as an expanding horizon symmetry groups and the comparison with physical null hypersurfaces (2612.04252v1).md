---
paper id: 2612.04252v1
title: "Null infinity as an expanding horizon: symmetry groups and the comparison with physical null hypersurfaces"
authors:
  - Antoine Rignon-Bret
  - Simone Speziale
publication date: 2026-12-02T17:59
abstract: |-
  在允许随时间改变共形完备化的四维渐近平坦时空中，作者由一系列普适边界结构统一导出 NU、BMSW、gBMS 和 BMS 群，比较其与有限距离零面的对称性，并引入由优选法向定义的 rest-frame Bondi spheres 群。对 Kerr 的一阶扰动，还把 Bondi 能量和角动量的变化联系到视界的动力学熵。
comments: "59 pages, 1 figure"
url: https://arxiv.org/abs/2612.04252v1
summary: "有限的拉回辛形式尚不保证协变；角向发散、法向归一化与场依赖生成元决定零面边界荷能否真正比较。"
tags: []
---

# 零无穷为什么可以膨胀，而它的辐射却不在这项膨胀中？

[原文 v1](https://arxiv.org/abs/2612.04252v1)。下文页码是 PDF 页码，也是正文页码。最适合当前 CPS／区域拼接工作的部分是 §§3–6 与附录 A：边界条件先决定允许哪些变换，辛结构再决定它们是否有物理生成元；两件事不能合并。§7 则给出一个无需在一般时空中猜测两侧生成元如何匹配的算例——用 Kerr 的背景 Killing 场同时固定无穷远和视界的归一化。

## 1. 共形完备化、两种 shear 与非仿射时间

原文取号差 $(-+++)$、$G=c=1$。物理度规为 $g_{\mu\nu}$，非物理度规为 $\hat g_{\mu\nu}=\Omega^2g_{\mu\nu}$，$\mathscr I$ 位于 $\Omega=0$，且 $d\Omega\ne0$。假设完备化光滑、截面拓扑为 $S^2$、$T_{\mu\nu}=O(\Omega^2)$。不包含一般多对数 peeling 破缺，也不自动保证零生成线仿射完备。

定义 $n_\mu=\partial_\mu\Omega$，用 $\hat g$ 升指标。Einstein 方程的共形形式为

$$
\hat S_{\mu\nu}:=\hat R_{\mu\nu}-\frac16\hat g_{\mu\nu}\hat R
=-2\Omega^{-1}\hat\nabla_\mu n_\nu
 +\Omega^{-2}n^2\hat g_{\mu\nu}+O(\Omega^2).
$$

要求左侧光滑，给出 $n^2|_{\mathscr I}=0$ 及无迹 Hessian 为零。设 $n^\nu\hat\nabla_\nu n^\mu=kn^\mu$；迹方程进一步给出（2.18–2.27）

$$
\theta=2k=\lim_{\Omega\to0}\frac{n^2}{\Omega},\qquad
\mathcal L_nq_{ab}=\theta q_{ab},\qquad
\sigma^{\mathscr I}_{ab}=0,\qquad\eta_a=0.
$$

这里已改正原文 p.10（2.20）最后一项多出的因子 2，而不是按印刷式逐字抄写。因为 $n=d\Omega$，有 $n^\nu\hat\nabla_\nu n_\mu=\tfrac12\partial_\mu n^2$；若 $n^2=\Omega N+O(\Omega^2)$，便有 $k=N/2$。再由（2.17）的首阶得 $\theta=N$，也与附录（A.7、A.10）的 $n^2=\Omega\theta+\cdots$ 一致。以局部度规 $2du\,d\Omega-N\Omega du^2+e^{Nu}q^{\rm unit}_{AB}dx^Adx^B$ 计算，确有 $n^2/\Omega=N$、$k=N/2$；分量复算也给同一结果。后文只用一致的 $\theta=2k$ 与上述展开。

这里 $q$ 是 $\mathscr I$ 的退化诱导度规，$\theta$ 是该零面的膨胀，$\eta$ 是 Hajicek 一形式。因此 $\theta\ne0$ 不是多出一份物理引力辐射，而是改变完备化的结果。真正的辐射数据在**横向** shear：取 $l=-du$、$l\cdot n=-1$，并令横向 expansion 为零，则 Bondi 展开

$$
\hat g_{AB}=q_{AB}+\Omega C_{AB}+O(\Omega^2),\qquad
q^{AB}C_{AB}=0,\qquad \sigma_{AB}=-\frac12C_{AB}.
$$

注意最后这个 $\sigma$ 不是前式恒为零的 $\sigma^{\mathscr I}$。这是将笔记转入常用 Bondi news 记号前必须保留的区别。

$\Omega\mapsto\omega\Omega$ 同时改变度规和法向，而非仅重标零生成元：

$$
q\mapsto\omega^2q,\quad n^\mu\mapsto\omega^{-1}n^\mu,\quad
k\mapsto\omega^{-1}(k+\mathcal L_n\ln\omega),\quad
\theta\mapsto\omega^{-1}(\theta+2\mathcal L_n\ln\omega).
$$

所以 $\theta=2k$ 在任意共形标架下成立。选 $k=0$ 也就选了 $\theta=0$，即 Bondi condition；这不是渐近平坦性的额外动力学限制。进一步将 $q$ 选成单位圆球，才是本文严格意义的 Bondi frame。

## 2. 把非仿射生成元真正变成仿射生成元

§2.2 的操作含两步，不能只写“换成仿射坐标”。先定义

$$
\omega(u,x)=\omega_0(x)\exp\!\int_{u_0}^u k(s,x)\,ds,
\qquad q^\circ=\omega^{-2}q,\qquad n^\circ=\omega n.
$$

这里用的是上一节变换因子的逆，所以 $k^\circ=0$。再令

$$
\partial_u\lambda=\omega^{-1},\qquad \partial_\lambda=\omega\partial_u.
$$

若 $\omega_0=1$，可取 $\lambda=\lambda_0+\int_{u_0}^u\exp[-\int_{u_0}^{s}k(t,x)dt]ds$。对向量 $\xi=f\partial_u+Y^A\partial_A$，角向基也改变：

$$
f^\circ=\omega^{-1}f+Y[\lambda],\qquad
f=\omega(f^\circ-Y[\lambda]),\qquad Y^{\circ A}=Y^A.
$$

角依赖的 $Y[\lambda]$ 项是一般标架公式不可少的部分。常数 $k\ne0$ 时可选 $\lambda=-e^{-ku}/k$，于是 $\partial_u=-k\lambda\partial_\lambda$。$u\in\mathbb R$ 只覆盖 $\lambda$ 的半轴；假设 $\mathscr I$ 仿射完备时还须另一片坐标。§2.3 的 inverted Rindler 类比说的是这个参数范围和符号，不能据此把整个 $\mathscr I$ 当成有光锥顶点的单一坐标片。

上面的微分关系已用 Mathematica 复算；也用角依赖例子 $k(u,x)=k_0+x$、$\omega=e^{(k_0+x)u}$ 检查了下面的 BMSW 方程，不仅检查常数 $k$。

## 3. 从边界条件逐步导出群，而不是先猜一个 BMS 名称

$\Omega$ 是场空间中的背景，$\delta\Omega=0$，但 $\mathcal L_\xi\Omega$ 不必为零。对切向变换写 $\xi^\Omega=\Omega\bar\xi^\Omega+O(\Omega^2)$，原文的 anomaly 是 $\Delta_\xi=\delta_\xi-\mathcal L_\xi$。例如

$$
\Delta_\xi n_\mu=-\bar\xi^\Omega n_\mu,\quad
\Delta_\xi n^\mu=+\bar\xi^\Omega n^\mu,\quad
\Delta_\xi k=-(\mathcal L_n-k)\bar\xi^\Omega.
$$

这里先限于场无关的向量；对场依赖向量作用在场空间形式上时还涉及 $I_{\delta\xi}$，不能照抄简化定义。

在 $n=\partial_u$、$\mathcal L_nl=0$ 的参数化中，逐级限制如下（§§3–4）：

- 只有 $\delta n_\mu=0$：所有切向 $\operatorname{Diff}(\mathscr I)$。
- 再令 $\delta n^\mu=0$：$\partial_uY^A=0$、$\bar\xi^\Omega=\partial_uf$。$f$ 仍任意，得到 NU 群 $\operatorname{Diff}(S)\ltimes\operatorname{Diff}(\mathbb R)^S$。
- 再固定 $k$ 的值于场空间，即 $\delta k=0$，但不要求这个值为零：

$$
\partial_u^2f-\partial_u(kf)-Y[k]=0.\tag{BMSW}
$$

利用上节坐标映射，

$$
\partial_\lambda f^\circ=\partial_uf-kf-Y[\ln\omega],\qquad
\partial_\lambda^2f^\circ=\omega\{\partial_u^2f-\partial_u(kf)-Y[k]\}.
$$

故 $f^\circ=T+\lambda W$，一般标架的实际解是

$$
f=\omega\{T+\lambda W-Y[\lambda]\},\qquad
\partial_uT=\partial_uW=\partial_uY=0.
$$

在仿射标架中 $f=T+uW$，直接取 Lie bracket 得

$$
T_{12}=Y_1[T_2]+T_1W_2-(1\leftrightarrow2),\quad
W_{12}=Y_1[W_2]-(1\leftrightarrow2),\quad
Y_{12}=[Y_1,Y_2].
$$

这组括号已用独立的分量展开复算。一般标架只是同一向量的不同坐标式，不能把非仿射的 $u$ 继续当成 $\lambda$。

再固定体积或面积形式就得到 gBMS。由

$$
0=\delta_\xi\epsilon_S=(\theta f+DY-2\partial_uf)\epsilon_S
$$

推出 $\partial_uf=kf+DY/2$；取时间导数并用 $\partial_u(DY)=2Y[k]$，自动得到 BMSW 方程，故 $\delta k=0$ 已冗余。仿射标架中 $W=D^\circ Y/2$；一般标架中

$$
W=\frac12DY-Y[\ln\omega],\qquad
f=\omega\left(T+\frac\lambda2DY\right)-Y[\lambda\omega].
$$

$D$ 与 $D^\circ$ 的散度相差 $2Y[\ln\omega]$，不可混同。最后要求 $\delta q_{ab}=0$，无迹部分给 $D_{\langle a}Y_{b\rangle}=0$，仅保留球面 CKV，得到 BMS。§4.8 中固定剩余外部度规分量只固定向量的一阶延拓，不再缩小边界群；§4.9 给出其有限作用，仿射标架中为 $u'=e^{W(x)}(u+T(x))$、$x'=\varphi(x)$，gBMS 的时间伸缩因子由 $\varphi$ 对面积形式的 Jacobian 决定。

## 4. RBS：用优选法向换取对角向发散的控制

RBS 的普适结构只保留 $(n_\mu,n^\mu)$，并把共形等价限制到**全局常数**。可由晚时趋于 stationary 的解选取优选时间平移来激励，但不是所有渐近平坦解都满足这种晚时条件。归一化时钟后得到 RBS$_0$。

现在 $\bar\xi^\Omega=C$ 是常数，故在任意 $k$ 下都有

$$
\xi=(T+uC)\partial_u+Y,\qquad
T_{12}=Y_1[T_2]+T_1C_2-(1\leftrightarrow2),\quad C_{12}=0.
$$

其与 BMSW 的关键区别不是少几个参数，而是一般标架中仍取 $T+uC$，因此 $\delta_\xi k=\mathcal L_\xi k+Ck$ 通常非零。只有 $k=0$ 时才直接成为 BMSW 的常数 Weyl 子群。RBS$_0$ 中 supertranslation 按普通球面标量变换；gBMS 中则有散度权重。同样多的生成函数不等于相同的代数。

在仿射圆球标架上，$\delta_\xi q_{ab}=2D_{(a}Y_{b)}-2Cq_{ab}$，所以 $\delta_\xi\mathcal R=2C\mathcal R$：圆度保留，只改变半径；$C=0$ 时半径也不变。**一般标架的原文式（5.18）有一个可定位的系数问题。** PDF p.31 以 $2(D^2+\mathcal R)(\bar\xi^\Omega-2kf)$ 表示曲率变化。取 $q_{AB}=e^{2ku}q^{\rm unit}_{AB}$、常数 $k\ne0$、$f=1$、$Y=\bar\xi^\Omega=0$，则（5.17）给 $\delta q=2kq$，实际 $\delta\mathcal R=\partial_u(2e^{-2ku})=-2k\mathcal R$，而（5.18）给 $-4k\mathcal R$。Mathematica 复算此反例，xAct 另从曲率线性变分式检查了 $h_{ab}=-2s q_{ab}\Rightarrow\delta\mathcal R=2s\mathcal R+2D^2s$。所以不使用（5.18）作一般 $k$ 的曲率公式；其 $k=0$ 的（5.19–5.20）及圆度结论不受这个问题影响。

对 CPS 更重要的是 §5.3。记辛势三形式为 $\boldsymbol\theta$，避免和膨胀 $\theta$ 混淆。即使拉回 $\boldsymbol\theta_{uAB}$ 已重整化，$\boldsymbol\theta_{\Omega uA}\sim\Omega^{-1}$ 仍可使

$$
\left.(\mathcal L_\xi\boldsymbol\theta)\right|_{\mathscr I}
-\mathcal L_\xi(\boldsymbol\theta|_{\mathscr I})
\sim\Omega\epsilon^{BC}\boldsymbol\theta_{\Omega uB}\partial_CW\,\epsilon_{\mathscr I}
$$

留下有限项。原因是 $\partial_C\xi^\Omega=\Omega\partial_CW+O(\Omega^2)$ 把未拉回的发散分量带回来。光滑有限形式的拉回定理并不适用于这一步带极限的奇异形式。RBS 的常数 $C$ 消掉这项，但本文没有完成所有 gBMS／BMSW 协变势的构造，也没有在正文给出 RBS 的最终荷；后者留给伴随工作。不能将这个障碍读成已证“不存在任何协变重整化”。

§5.4 进一步固定体积或度规：在常数 $k$、$C=0$ 下有 $kT=-DY/2$。$k=0$ 时分别得到 $\operatorname{SDiff}(S)\ltimes\mathrm{ST}$ 和圆球上的 $SO(3)\ltimes\mathrm{ST}$；$k\ne0$ 时则把 $T$ 绑到 $Y$，分别嵌入为 $\operatorname{Diff}(S)$、$SL(2,\mathbb C)$。因此不能只按参数个数猜测子群关系。

## 5. 有限零面：相同抽象群，不同法向权重和动力学

§6 的物理零面法向记为 $l$。重标 $l\mapsto Al$ 不改变物理诱导度规，故

$$
(l_a,l^a,k)\mapsto(Al_a,Al^a,A(k+\mathcal L_l\ln A)).
$$

上下法向现在同权，和 $\mathscr I$ 相反。于是 $\bar\xi^\Phi=-\mathcal L_lf$，固定 $k$ 给

$$
\mathcal L_l^2f+\mathcal L_l(kf)+Y[k]=0.
$$

与 BMSW 相差的符号可以用仿射重标映射解释，得到同构的 CFP 群；但绝不说明作用在场、辛势或荷上的方式相同。

有限处的膨胀是动力学数据，不再满足 $\theta=2k$。试图仿照 gBMS 固定 $\epsilon_N$，会得到 $\theta f+DY=0$。当 $\theta=0$ 时要求 $DY=0$，当 $\theta\ne0$ 时又让 $f$ 依赖实际解的膨胀；再与固定 $k$ 的方程联立甚至可能无解。这就是“没有有限距离的普适 gBMS”的精确范围，而不是禁止任意特殊背景的无限维对称。

一个有用的替代边界条件是 $\delta(\theta+2k)=0$。按原文 §6.2，在相应极化下

$$
\boldsymbol\theta_{\rm EH}|_N
=\frac1{16\pi}\sigma^{ab}\delta q_{ab}\,\epsilon_N
 +\frac1{16\pi}\delta(\theta\epsilon_N),\qquad
\boldsymbol\omega|_N=\frac1{16\pi}\delta(\sigma^{ab}\epsilon_N)\curlywedge\delta q_{ab}.
$$

第二项是场空间全变分，不贡献 $\delta\boldsymbol\theta$；取第一项为势便显式只剩 spin-2 辐射。此式是原文边界变分结果，本次没有独立从完整 Einstein–Hilbert 作用量重做它的全部 corner 分解。

§6.3 的 NEH 情形则额外施加 $\sigma=\theta=0$，并选仿射法向。由 $q=e^{2\psi}q^\circ$ 与 Hajicek 一形式的 Hodge 分解，可以选出仅差常数缩放的一类法向，使电／磁 multipole 可区分。保持这一结构要求 $Y$ 为球面 CKV，且

$$
\xi=\left[T^\circ+v^\circ\left(\tfrac12D^\circ Y+C\right)\right]l^\circ+Y.
$$

这是 AKKL 群 $(SL(2,\mathbb C)\ltimes\mathbb R)\ltimes\mathrm{ST}$ 的来源；其无限维部分不是任意 $\operatorname{Diff}(S)$。若把该结构拿来做区域拼接，匹配的还包括这组法向／multipole 选择，而不只是同构的抽象代数。

## 6. Kerr 上把 Bondi 荷与动力学面积接起来

§7 取非极端 Kerr 背景，$r_H=M+\sqrt{M^2-a^2}$、$J=aM$，

$$
\Omega_H=\frac{a}{2Mr_H},\quad
\kappa=\frac{\sqrt{M^2-a^2}}{2Mr_H},\quad A=8\pi Mr_H,
\qquad\chi=\partial_u+\Omega_H\partial_\phi=\kappa V\partial_V\big|_H.
$$

$V$ 是视界仿射参数。无穷远的时间平移与视界的 dilation 被**同一个背景 Killing 场**联系起来；一般时空没有这种自然识别。

Komar 在无穷远给 $Q_\chi=M/2-\Omega_HJ$，在视界给 $\kappa A/(8\pi)$，故得到 Smarr 关系。代入以上 Kerr 参数的残差已复算为零。不要把这里的 $M/2$ 误抄成 Bondi Hamilton 荷；后者包含辛势／corner 改善，给 $M-\Omega_HJ$。

扰动按 $h_{\mu\nu},T_{\mu\nu}=O(\varepsilon)$ 计；背景为真空且 $\chi$ Killing，因此 $\nabla_\mu(T^{\mu\nu}\chi_\nu)=O(\varepsilon^2)$。引力辐射通量是二阶，但一阶物质通量仍保留。CFP 的视界荷为（7.5）

$$
Q_\xi[S]= -\frac1{8\pi}\int_S\{T\theta+W(V\theta-1)+Y^A\eta_A\}\epsilon_S.
$$

取 $T=Y=0$、$W=\kappa$，利用 $A'=\int_S\theta\epsilon_S$，立即得到

$$
Q_\chi[S]=\frac\kappa{8\pi}(A-VA'),\qquad
A_D:=A-VA',\qquad S_D=\frac{A_D}{4}.
$$

为什么不是单纯 $A/4$？在仿射参数下 Raychaudhuri 的一阶式为 $A''=-8\pi\int_ST_{VV}\epsilon_S+O(\varepsilon^2)$，于是

$$
A_D'=-VA''=8\pi V\int_ST_{VV}\epsilon_S+O(\varepsilon^2),
$$

正好使 $\kappa A_D'/(8\pi)$ 等于 $\chi=\kappa V\partial_V$ 的物质能流。这里的微分抵消及系数已复算；完整扰动解和全局视界的存在性没有因这个局部检验而获得证明。

合并连接两侧的两张 spacelike slice 与两段零边界，采用原文边界定向，得到过程第一定律（7.19）：

$$
\Delta E_{\rm matter}-\Omega_H\Delta J_{\rm matter}
=\Delta M_B-\Omega_H\Delta J_B-\frac\kappa{8\pi}\Delta A_D+O(\varepsilon^2).
$$

$\Delta$ 是同一过程两张切片／截面之间的差，不是场空间 $\delta$。在不旋转背景与 NEC 下，原文进一步给 $\Delta(M_B-\kappa A_D/8\pi)\le0$；旋转时 $\chi$ 在远处可类空，不能照搬同一经典单调性论证。

被动的场空间版本需保留场依赖生成元项：

$$
\int_C(\delta q_\chi-q_{\delta\chi}-i_\chi\boldsymbol\theta)
=\int_S(\delta q_\chi-q_{\delta\chi}-i_\chi\boldsymbol\theta)
 +\int_\Sigma\delta T_{\mu\nu}\chi^\mu d\Sigma^\nu.
$$

在 $C$ 上，$\delta\Omega_H$ 在 $\delta Q_\chi-Q_{\delta\chi}$ 中抵消；$-i_\chi\boldsymbol\theta$ 再补回 $\delta M_B/2$。在 $S$ 上，同样抵消 $A\delta\kappa/(8\pi)$，而势项减去 $\kappa V\delta A'/(8\pi)$，留下 $\kappa\delta A_D/(8\pi)$。这给出（7.29），说明不能先把 $\chi$ 当成场无关向量再“补”温度变化。

## 7. 附录 A：有限化所做的事及其边界

附录把 EH 辛流改写为非物理度规的展开。使用 $n^2=\Omega\theta+\Omega^2\mathcal R/2+\cdots$、$\sqrt{-\hat g}=\sqrt q+O(\Omega^2)$ 后，$\Omega^{-2}$ 项系数按（A.11–A.16）相加为 $2+1-4+1=0$。剩余项是

$$
\boldsymbol\omega^D=\frac1{2\Omega}\delta(q^{ab}\epsilon_{\mathscr I})\curlywedge\delta\hat S_{\langle ab\rangle}.
$$

用原文的 $\hat S_{\langle ab\rangle}=2\mathcal L_n\sigma_{ab}$，再用 $\mathcal L_n(q^{ab}\epsilon_{\mathscr I})=0$，时间分部积分给

$$
\boldsymbol\omega^D=\frac1\Omega d\{\delta(q^{ab}\epsilon_S)\curlywedge\delta\sigma_{ab}\}.
$$

因此可由 $\vartheta_R=\Omega^{-1}\sigma^{ab}\delta q_{ab}\epsilon_S$ 的 corner 改善移除。这条链解释了为什么有限化是可行的；它**没有**使先前未拉回分量的协变性自动成立。本次复核了展开系数的抵消与后半段分部积分的条件，未独立重建（A.5）的全部六指标张量表达式。

最值得在当前工作中复用的是三件具体东西：非仿射标架的生成元映射；有限零面法向 boost 与无穷远共形重标的不同权重；以及 $\delta q_\xi-q_{\delta\xi}-i_\xi\boldsymbol\theta$ 在两侧边界的实际抵消。一般 gBMS 协变重整化和一般时空跨边界生成元识别仍是开放输入，不应把本文的群分类当成这两项已完成。
