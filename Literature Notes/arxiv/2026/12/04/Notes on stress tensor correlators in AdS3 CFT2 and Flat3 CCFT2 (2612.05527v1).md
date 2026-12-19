---
paper id: 2612.05527v1
title: "Notes on stress tensor correlators in AdS3/CFT2 and Flat3/CCFT2"
authors:
  - Boyang Yu
publication date: 2026-12-03T11:45:49Z
abstract: |-
  比较 CFT2 的通常最高权与 flipped 表示中的应力张量关联函数及其超相对论收缩，用 Virasoro 和 BMS3 coadjoint orbit 量子化复现。不同边界引力子极化等价于 Lorentz 二次核不同的极点处方；normal orbit 和 vacuum orbit 的量子中心荷修正必须分别处理。经典 holographic renormalization 说明不同传播子满足相同 Ward 方程；含标量的平直引力则在未来零无穷出现非闭合的局部辛势。
comments: "33 pages"
url: https://arxiv.org/abs/2612.05527v1
summary: "在同一经典边界相空间上追踪量子极化、i0 处方、中心荷修正，并用标量通量明确未来零无穷不能单独充当完整变分边界。"
tags: []
---

# Stress tensor correlators: representation, polarization, and null-boundary flux

## 对当前研究最直接的三件事

这篇可直接用于当前 AdS 量子化：经典轨道／边界条件没有唯一决定关联函数，Lorentz 核还要选极点处方，也就是量子态和极化。它也适合 CPS：Ward 恒等式相同不意味着传播子或表示相同。最后的 Einstein–scalar 例子则给区域拼接一个非常具体的边界：$\mathscr I^+$ 上的局部辛势不闭合，不能先称它为完整 on-shell action 的全变分，再用二阶变分交换推出全局结论。

全文读至两个附录。来源为 [arXiv v1](https://arxiv.org/pdf/2612.05527v1)，共 33 PDF 页；从 PDF 2 起 **PDF 页码 = 印刷页码 + 1**。PDF 6、12、14、18、21、27、30 的关键式已看渲染页核对。以下 $C=3\ell/(2G)$ 是经典 Brown–Henneaux 中心荷，$c,\bar c$ 才是所选量子化方案中的总中心荷，二者不混用。

## 1. 同一 Virasoro 代数，两种右动真空

在 Euclidean 圆柱 $w=\tau+i\phi$、$\phi\sim\phi+2\pi$ 上，采用

$$
T(w)+\frac c{24}=\sum_ne^{-nw}L_n,\qquad
\bar T(\bar w)+\frac{\bar c}{24}=\sum_ne^{-n\bar w}\bar L_n,
$$
$$
[L_m,L_n]=(m-n)L_{m+n}+\frac c{12}(m^3-m)\delta_{m,-n},
$$

barred sector 同样。以下关联函数均为 connected，省略一点评价的乘积。

通常最高权真空被两份 $n\ge-1$ 的生成元湮灭，故

$$
\langle TT\rangle_{\mathrm{HW}}=\frac c{12}\sum_{n>1}(n^3-n)e^{-nw_{12}}
=\frac c{32\sinh^4(w_{12}/2)}.
$$

本次 Mathematica 对该模和求和验证相等，收敛条件 $\Re w_{12}>0$。两手征部分共同收敛于 $\Re\tau_{12}>|\Im\phi_{12}|$。令 $x^\pm=t\pm\phi$，从 $\tau=0^++it$ 取边界值，就有 $c/[32\sin^4((x^+_{12}-i0)/2)]$ 及 barred 的同号 $-i0$。

flipped 表示改用 $\widetilde{\bar L}_n=-\bar L_{-n}$，其中心荷为 $-\bar c$。左动不变，右动则相对于原始 $\bar L$ 是最低权。标准 adjoint 下该模块**不正定**；这不是同一个正定 Hilbert 空间中的无害重标记。

右动模和变成 $-\bar c\sum_{n>1}(n^3-n)e^{n\bar w_{12}}/12$。它与左动的共同收敛域是

$$
\Im\phi_{12}<-|\Re\tau_{12}|,
$$

与通常 Euclidean 域不相交。不能在同一个实 Euclidean 切片上直接把两个和相加。将 $w,\bar w$ 独立复化后取 Lorentz 边界值，得到

$$
\langle\bar T_1\bar T_2\rangle_{\mathrm F}
=-\frac{\bar c}{32\sin^4((x^-_{12}+i0)/2)}.
$$

**整体负号和相反 $i0$ 必须一起保留。** 例如 Feynman 函数为

$$
\bar G_{\mathrm{HW}}^{\mathrm{Feyn}}=
\frac{\bar c}{32\sin^4[(x^-_{12}-i0\,\operatorname{sgn}t_{12})/2]},
\qquad
\bar G_{\mathrm F}^{\mathrm{Feyn}}=
-\frac{\bar c}{32\sin^4[(x^-_{12}+i0\,\operatorname{sgn}t_{12})/2]}.
$$

### 为什么两者仍满足同一 Ward 方程

从 $G_F=\theta(t)G_++\theta(-t)G_-$ 出发，$\partial_{x^+}$ 只作用于 theta，给 $\delta(t)(G_+-G_-)/2$。周期分布恒等式

$$
\cot\frac{x-i0}2-\cot\frac{x+i0}2=4\pi i\delta_{2\pi}(x),\qquad
\csc^4\frac x2=-\frac43(\partial_x^3+\partial_x)\cot\frac x2
$$

把 Wightman 的跳跃变成 delta 的导数。第二条已用 Mathematica 直接微分核验；第一条是按光滑测试函数理解的 Sokhotski 边界值，不是普通函数等式。在 $t=0$ 有 $x^-=-\phi$，奇阶导数再反号，故最终两种处方都给（式 (2.14)，PDF 6）

$$
\partial_{x^+_1}\bar G^{\mathrm{Feyn}}=
\frac{i\pi\bar c}{12}\delta(t_{12})
(\partial_{\phi_1}^3+\partial_{\phi_1})\delta_{2\pi}(\phi_{12}).
$$

flipped 的相反 pole jump 被其整体负号抵消。这里展示的是同一个局域 Ward 源允许不同齐次／态解；它正是“方程不能独自选态”的实例。

## 2. UR 收缩：为什么光滑几何极限不自动给最高权 CCFT

Carroll 圆柱坐标为 $(u,\phi)$，定义

$$
\mathcal M=\frac{c_M}{24}-\sum_ne^{-in\phi}M_n,\qquad
\mathcal N=\mathcal L+u\partial_\phi\mathcal M,
\qquad \mathcal L=\frac{c_L}{24}-\sum_ne^{-in\phi}L_n.
$$

这里用花体区分应力算符与下文度规系数。BMS₃ 代数为

$$
[L_m,L_n]=(m-n)L_{m+n}+\frac{c_L}{12}(m^3-m)\delta_{m,-n},
$$
$$
[L_m,M_n]=(m-n)M_{m+n}+\frac{c_M}{12}(m^3-m)\delta_{m,-n},\qquad [M_m,M_n]=0.
$$

超相对论收缩取 $t=u/\ell$，

$$
\mathcal M=-\lim_{\ell\to\infty}\frac{T+\bar T}{\ell},\qquad
\mathcal N=-\lim_{\ell\to\infty}(T-\bar T),
\quad c_M=\lim\frac{c+\bar c}{\ell},\quad c_L=\lim(c-\bar c).
$$

对应 $M_n=(L_n+\bar L_{-n})/\ell$、$L_n^{\mathrm{BMS}}=L_n-\bar L_{-n}$。在最高权 CCFT 真空中，对 $n\ge-1$ 的两类模同时湮灭，模和给

$$
\langle\mathcal M_1\mathcal M_2\rangle=0,\qquad
\langle\mathcal M_1\mathcal N_2\rangle=\frac{c_M}{32\sin^4((\phi_{12}-i0)/2)},
$$
$$
\langle\mathcal N_1\mathcal N_2\rangle=
\frac{c_L-2c_Mu_{12}\cot((\phi_{12}-i0)/2)}
{32\sin^4((\phi_{12}-i0)/2)}.
$$

时间项不是新的自由函数：它由 $\mathcal N=\mathcal L+u\partial_\phi\mathcal M$ 和交叉两点函数固定。本次令 $c=(\ell c_M+c_L)/2$、$\bar c=(\ell c_M-c_L)/2$，对 flipped 左右动核在非接触区域展开至需要的 $1/\ell$ 阶，独立得到上述 $\mathcal M\mathcal N$ 和 $\mathcal N\mathcal N$。分布延拓仍需保留原有共同 $\phi-i0$，不能只算掉 $i0$ 后宣称验证了所有接触项。

ordinary HW CFT 自然收缩到 induced BMS 模块，不是以上最高权模块。induced 参考态条件 $M_n|0\rangle=0$、$L_{0,\pm1}|0\rangle=0$ 不决定所有 $|n|>1$ 的 $L_n$ 行为，所以代数本身不固定全部交叉／角应力两点函数。作者没有补选微观模型，因而不声称一个通用 induced correlator。

直接收缩 ordinary HW 两点函数还会同时留下 finite-part 核与周期 delta 导数。若要求文中这些未另行重定义的核都有限，$c\pm\bar c$ 必须保持有界，于是 $c_M=0$；有限的 $c+\bar c$ 仍进入 $\mathcal N\mathcal N$，但并不是 BMS 代数内在的 $c_L,c_M$ 数据。Einstein 的 $c+\bar c\sim\ell/G$ 不满足这个朴素有限性要求。问题不是经典度规不能取极限，而是带过来的态／分布处方不对。

## 3. AdS₃ 轨道量子化：极化变了，真空收缩才会变

局域 AdS₃ 的 Bondi 度规为

$$
ds^2=\left(-r^2/\ell^2+M\right)du^2-2du\,dr+2Ndu\,d\phi+r^2d\phi^2,
$$
$$
M=2(L(x^+)+\bar L(x^-)),\quad N=\ell(L-\bar L),\quad
x^\pm=u/\ell\pm\phi,\quad T=\frac C6L,\quad\bar T=\frac C6\bar L.
$$

在常代表元 $L_0,\bar L_0$ 的 coadjoint orbit 上，$L=f'^2L_0-\{f,x^+\}/2$。令 $\nu^2=-4L_0$，实代表元范围 $L_0\ge-1/4$；$L_0>-1/4$ 是 $U(1)$ stabilizer 的 normal orbit，$L_0=-1/4$ 是 $PSL(2,\mathbb R)$ stabilizer 的 vacuum orbit。

轨道几何作用量（式 (3.10)）经

$$
F=\log f'+i\nu f,\qquad F=i\nu\phi+\epsilon
$$

在 normal orbit 化为自由一阶作用量。加 barred sector 后，其涨落部分是

$$
S=\frac C{48\pi}\int dtd\phi\,
(\dot\epsilon\epsilon'-\dot{\bar\epsilon}\bar\epsilon'
-\epsilon'^2-\bar\epsilon'^2).
$$

$\epsilon$ 的零模由 $U(1)$ 商去掉，正则模对易关系和演化为

$$
[\epsilon_n,\epsilon_{-m}]=\frac{12}{Cn}\delta_{nm},\quad
[\bar\epsilon_n,\bar\epsilon_{-m}]=-\frac{12}{Cn}\delta_{nm},\qquad
\dot\epsilon_n=-in\epsilon_n,\quad\dot{\bar\epsilon}_n=in\bar\epsilon_n.
$$

普通极化选 $\epsilon_{n>0}|\nu\rangle=\bar\epsilon_{-n}|\nu\rangle=0$；flipped 改为 $\epsilon_{n>0}|\nu\rangle_F=\bar\epsilon_{n>0}|\nu\rangle_F=0$。同一辛结构和 Hamiltonian，没有改变经典方程，却改变了哪一半模被视作 annihilator。

普通 Wightman 核为 $-12\log(1-e^{-i(x^--i0)})/C$，flipped barred 核为 $+12\log(1-e^{i(x^-+i0)})/C$。Lorentz Fourier 逆核因而是

$$
-\frac{12i}{Cn}\frac1{\omega+n-i\operatorname{sgn}(n)0}
\quad\hbox{或}\quad
-\frac{12i}{Cn}\frac1{\omega+n+i\operatorname{sgn}(n)0}.
$$

这个 $i0$ 是态数据，不是从实微分算符 $n(\omega+n)$ 自动读出的唯一逆。对当前量子化工作的实际提醒是：只给边界辛形式和频谱不足以指定二点函数，必须同时给参考态／极化。

### 从 Wick 收缩读出 normal-orbit 的 $+1$ 与 $-1$

应力张量为

$$
T=-\frac{C\nu^2}{24}+\frac C{12}(i\nu\epsilon'-\epsilon'')
+\frac C{24}:\epsilon'^2:.
$$

normal ordering 随极化选定；一点评价中的有限常数不影响下列 connected 结果。令 $s=w_{12}$、$g(s)=-12\log(1-e^{-s})/C$，两次线性收缩给

$$
\frac{C^2}{144}(\partial_s^4-\nu^2\partial_s^2)g,
$$

二次项双收缩给 $C^2[g''(s)]^2/288$。逐项相加（本次 Mathematica 微分、化简得到零残差）即

$$
\langle TT\rangle=\frac{C+1}{32\sinh^4(s/2)}+
\frac{C(1-\nu^2)}{48\sinh^2(s/2)}.
$$

与附录 A 的 primary-state 公式 $c/[32\sinh^4(s/2)]+h/[2\sinh^2(s/2)]$ 比较，得到

$$
c=C+1,\qquad h_\nu=\frac{C(1-\nu^2)}{24}.
$$

flipped 则使用 $g_F(s)=12\log(1-e^s)/C$，线性收缩反号、双收缩不反号，Euclidean 复域中得到 $-(C-1)/(32\sinh^4(s/2))-C(1-\bar\nu^2)/(48\sinh^2(s/2))$；延拓后（式 (3.36)，PDF 14）

$$
\langle\bar T\bar T\rangle_F=
-\frac{C-1}{32\sin^4[(x^-+i0)/2]}+
\frac{C(1-\bar\nu^2)}{48\sin^2[(x^-+i0)/2]}.
$$

本次也复算了这组 Wick 导数。于是 normal orbit 的总中心荷为 ordinary $(C+1,C+1)$、flipped $(C+1,C-1)$。这些是本文采用的 canonical free-field／normal-ordering 方案中的结果，不是任意引力量子化方案都必须加减一个单位的断言。

第三节还直接计算振子正规序后的 Virasoro 代数。中心项中的有限和

$$
\frac12\sum_{p=1}^{n-1}p(n-p)=\frac{n^3-n}{12}
$$

已独立核验；反转极化将其符号反转，与关联函数中的 $\pm1$ 一致。不能只用 character 固定 $h-c/24$ 就分别声称知道 $h$ 和 $c$，两点函数在这里才分辨了它们。

## 4. 真空轨道要另外量子化：不能把 $\nu^2=1$ 塞进自由答案

vacuum orbit 的 $PSL(2,\mathbb R)$ 商在 $F$ 上非线性，故 normal orbit 的 Gaussian 模型不能直接取 $\nu^2\to1$。本文接受 vacuum orbit 的 one-loop-exact torus character 输入，再在附录 B（PDF 29–31）明确其正则化和 flipped 解释。

去掉 $n=-1,0,1$ 的 stabilizer 模后，barred 行列式满足

$$
\partial_{\bar\sigma}\log Z_{\mathrm{det}}=-\pi\sum_{n=2}^\infty n\cot(\pi n\bar\sigma).
$$

令 $\iota=\operatorname{sgn}\Im\bar\sigma$，先把和式分成收敛的 $\cot+\iota i$ 部分及常数和，再用 $\sum_{n=2}^\infty n=\zeta(-1)-1=-13/12$。本次核算这个 zeta 值，并由逐项积分得到作者使用的

$$
Z_{\mathrm{det},\bar{}}\propto
\bar q^{13\iota/24}\prod_{n=2}^\infty(1-\bar q^{-\iota n})^{-1},
\qquad\bar q=e^{-2\pi i\bar\sigma}.
$$

$\iota=-1$ 与 highest-weight character 比较给 $\Delta\bar c=+13$；$\iota=+1$ 与 lowest-weight character 比较给 $\Delta\bar c=-13$。后者收敛于相反的 barred chemical-potential 域，不是普通 Euclidean torus 的正定热迹。

所以 vacuum orbit 的结果是 ordinary $(C+13,C+13)$、flipped $(C+13,C-13)$。UR 收缩后分别不能混为同一种 BMS 表示；用于最高权 BMS₃ 的 flipped 分支给 $c_M=3/G$、$c_L=26$。本次复算的是行列式正规化中的和式与 character 指数比较，**没有独立证明 vacuum path integral 的 one-loop exactness**。

## 5. 直接 BMS₃ 轨道计算：时间积分常数应在 $u=0$ 定义

在平直极限，$k=1/(4G)$，度规与边界应力的对应为

$$
M_{\mathrm{flat}}=-\frac2k\mathcal M,\qquad
N_{\mathrm{flat}}=-\frac1k\mathcal N,
\qquad N_{\mathrm{flat}}=L_{\mathrm{flat}}+\frac u2\partial_\phi M_{\mathrm{flat}}.
$$

常代表元记 $(M_0,L_0)$。BMS 轨道场是 superrotation $h$ 和写成 $h$ 函数的 supertranslation $\alpha$，几何作用量为（式 (3.47)）

$$
S_{\mathrm{flat}}=\frac{k}{2\pi}\int dud\phi\left[
(L_0+M_0\partial_h\alpha-\partial_h^3\alpha)(\dot h-\mu_Lh')h'
-\frac{\mu_M}{2}(M_0h'^2-2\{h,\phi\})\right].
$$

物理 Bondi 演化选 $\mu_L=0,\mu_M=1$。normal massive orbit 为 $M_0>-1$，vacuum 为 $(-1,0)$。变量替换

$$
\Phi=-\log(e^{-\sqrt{M_0}h})',\qquad
\Theta=\frac{L_0h}{\sqrt{M_0}}+\sqrt{M_0}\alpha-\frac{\alpha'}{h'}
$$

使作用量化为 $k\int(\dot\Theta\Phi'-\Phi'^2/2)/(2\pi)$，差一个总导数。该变量式在 $M_0\ne0$ 使用；零值结果用连续延拓，负 $M_0$ 时中间变量须按复分支处理而最终关联函数保持原代表元参数。

以 $\Phi=\sqrt{M_0}\phi+\varepsilon$、$\Theta=L_0\phi/\sqrt{M_0}+\zeta$ 展开，得到

$$
S^{(2)}=\frac{k}{2\pi}\int dud\phi\left(\dot\zeta\varepsilon'-\frac12\varepsilon'^2\right),
\quad[\zeta_n,\varepsilon_{-m}]=\frac1{kn}\delta_{nm},
$$
$$
\varepsilon_n(u)=\varepsilon_n(0),\qquad
\zeta_n(u)=\zeta_n(0)-inu\varepsilon_n(0).
$$

选两种 $n>0$ 模都湮灭参考态的最高权极化，则 $\langle\varepsilon\varepsilon\rangle=0$、$\langle\varepsilon\zeta\rangle=-\log(1-e^{-i(\phi-i0)})/k$，$\zeta\zeta$ 核的线性 $u_{12}$ 来自上述演化。

关键是 $L_{\mathrm{flat}}$ 是解 $\partial_uN_{\mathrm{flat}}=\partial_\phi M_{\mathrm{flat}}/2$ 后的**时间独立积分常数**，须用轨道场在 $u=0$ 的值计算，不能用演化后的 $\zeta(u)$ 再加一次显式 $u\partial M/2$。其复合式为

$$
M_{\mathrm{flat}}=2\Phi''+:\Phi'^2:,
\qquad L_{\mathrm{flat}}=(:\Phi'\Theta':+\Theta'')\big|_{u=0}.
$$

Wick 收缩给（式 (3.62)，PDF 18）

$$
\langle M_{\mathrm{flat}}L_{\mathrm{flat}}\rangle=
\frac3{4k\sin^4(\chi/2)}-\frac{M_0+1}{2k\sin^2(\chi/2)},
$$
$$
\langle L_{\mathrm{flat}}L_{\mathrm{flat}}\rangle=
\frac1{16k^2\sin^4(\chi/2)}-\frac{L_0}{2k\sin^2(\chi/2)},\quad\chi=\phi_{12}-i0.
$$

本次从 $g(\chi)=-\log(1-e^{-i\chi})/k$ 重算：第一式来自 $2g''''-2M_0g''$，第二式来自 $-2L_0g''+(g'')^2$；两个残差为零。再用上述度规—算符归一化，得到 primary weights 和中心荷

$$
\Delta=kL_0,\qquad\xi=\frac k2(M_0+1),\qquad c_M=12k=\frac3G,\qquad c_L=2.
$$

这与 normal orbit 的 flipped AdS 收缩相符；vacuum orbit 的 $26$ 仍须用上一节的独立 character 计算，不是把 $M_0=-1,L_0=0$ 代进 normal-orbit Gaussian 式子。

## 6. 经典 holographic renormalization：源—响应与态处方分开

第四节取 bulk action $\int\sqrt{-g}(R+2\Lambda)/(16\pi G)$，这里 $\Lambda=\ell^{-2}>0$，物理宇宙学常数为负。Bondi 展开以边界 coframe $(\tau_\mu,e_\mu)$ 表示领先度规

$$
h^{(-2)}_{\mu\nu}=e_\mu e_\nu-\Lambda\tau_\mu\tau_\nu,
\quad v^\mu\tau_\mu=-1,\ e^\mu e_\mu=1,\quad
v^\mu e_\mu=e^\mu\tau_\mu=0.
$$

记 $e=\tau_ue_\phi-\tau_\phi e_u$、$K=-e^\mu\mathcal L_ve_\mu$、$K_\tau=e^\mu\mathcal L_v\tau_\mu$、$A=\mathcal L_vK_\tau+\mathcal L_eK$；响应系数为 $M_0=v^\mu v^\nu h^{(0)}_{\mu\nu}$、$N_0=v^\mu e^\nu h^{(0)}_{\mu\nu}$。此处 $M_0,N_0$ 是随边界坐标变化的响应，不是第五节的常轨道代表元；这是源文符号复用，迁移时须分清。

所用 $S_{\mathrm{ren}}$ 包括式 (4.11) 的三类边界作用量：$S_{\mathrm{ext}}$ 去掉变分的法向导数，$\widetilde S_{\mathrm{ext}}$ 去掉响应变分及发散，有限 $S_{\mathrm{finite}}$ 选择简洁的应力代表。它们是得到下列 Dirichlet 源—响应形式的指定处方，不是只加一个未指定的 Gibbons–Hawking 项：

$$
\delta S_{\mathrm{ren}}=\frac1{16\pi G}\int d^2x\,e
(T_\tau^\mu\delta\tau_\mu+T_e^\mu\delta e_\mu),
$$
$$
T_\tau^\mu=M_0v^\mu+2(A-\Lambda N_0)e^\mu,
\qquad T_e^\mu=M_0e^\mu-2N_0v^\mu.
$$

Einstein 方程的剩余约束 $W_1=W_2=0$ 是源依赖的 Ward 恒等式。在线性化圆柱源 $\tau_u=e_\phi=1,\tau_\phi=e_u=0$、响应真空 $M_0=-1,N_0=0$ 周围，$M^{(1)}=2(L^{(1)}+\bar L^{(1)})$、$N^{(1)}=-\ell(L^{(1)}-\bar L^{(1)})$ 使两个约束变成 $\partial_u\mp\ell^{-1}\partial_\phi$ 的手征响应方程（式 (4.23)–(4.25)，PDF 22–23）。

Euclidean 内部正则性选 $G_E=2\log|2\sinh(w_{12}/2)|/(\pi\ell)$，经源微分得到

$$
\langle L_1L_2\rangle=\frac{3G}{4\ell\sinh^4(w_{12}/2)}.
$$

乘 $(C/6)^2$ 后正好是经典 $C/[32\sinh^4(w/2)]$。Lorentz 则可选 $G_-=-i\cot[(x^--i0u)/2]/(4\pi)$ 或 flipped 的 $G_-^{\mathrm{flip}}=+i\cot[(x^-+i0u)/2]/(4\pi)$，都解同一个带 delta 源的 Ward 方程，分别恢复第一节的两种 Feynman 核。有限局域 counterterm 会改接触项，不改这些非局域核；这一经典检查不包括轨道量子化得到的 $\pm1,\pm13$。

本文方案把 anomaly 放在局部 Lorentz boost 上。有限 $\Lambda$ 时可加

$$
S_{\mathrm{shift}}=\frac1{16\pi G}\int e\left(K_\tau^2-\frac{K^2}{\Lambda}\right)d^2x
$$

换到 Weyl anomaly 的代表。相关曲率关系为

$$
R[h^{(-2)}]=-2\left(\mathcal L_eK_\tau+K_\tau^2+
\frac{\mathcal L_vK-K^2}{\Lambda}\right).
$$

本次用 xAct/xCoba 在 $\tau=e^{a(u,\phi)}du$、$e=e^{b(u,\phi)}d\phi$ 的非平凡一般对角 coframe 中计算 Ricci scalar，与该式残差为零。它检查了曲率号差和 $\Lambda^{-1}$ 的系数，不是重做全部 Bondi Einstein 展开。$S_{\mathrm{shift}}$ 在平直极限有 $1/\Lambda$，不能直接把有限 $\Lambda$ 的 anomaly 换代表操作当成一个良好的 flat counterterm。

## 7. Einstein–scalar：未来零无穷的辛通量不是可交换的二阶 action 响应

纯平直引力已经要分清

$$
\delta S_{\mathrm{ren}}^{\mathrm{flat}}
=\Theta_{\mathscr I^+}+\Theta_{\mathscr I^-}+\Theta_{\mathrm{corner}},\qquad
\lim_{\Lambda\to0}\delta S_{\mathrm{ren}}^{\mathrm{AdS}}=\Theta_{\mathscr I^+}.
$$

第二式只给当前 Bondi chart 覆盖的 $\mathscr I^+$ 贡献，不是已经指定过去边界与角匹配的完整作用量。纯三维引力没有体传播模，固定态处方后可从该局部响应读未来边界关联函数；加入物质后 flux 使这一点更尖锐。

取

$$
S=\frac1{16\pi G}\int\sqrt{-g}\,[R-8\pi G(\partial\Psi)^2]d^3x,
\qquad\Psi=r^{-1/2}(\psi_0+r^{-1}\psi_1+\cdots).
$$

$\psi_0(u,\phi)$ 是自由辐射数据。Einstein 方程使径向系数改为 $v^\mu h^{(1)}_{r\mu}=-4\pi G\psi_0^2$，并给带平方通量的 $W'_1,W'_2$（式 (4.49)–(4.50)，PDF 26）。使用含回馈的边界项后，有限势为

$$
\Theta_{\mathscr I^+}=\frac1{16\pi G}\int_{\mathscr I^+}e
(\widetilde T_\tau^\mu\delta\tau_\mu+\widetilde T_e^\mu\delta e_\mu+J_\psi\delta\psi_0)d^2x,
$$
$$
J_\psi=8\pi G(K\psi_0-2\mathcal L_v\psi_0),
$$
$$
\widetilde T_\tau^\mu=(M_0-4\pi GK\psi_0^2)v^\mu+2Ae^\mu,
$$
$$
\widetilde T_e^\mu=(M_0-8\pi G\psi_0\mathcal L_v\psi_0)e^\mu
-2(N_0+\pi G\psi_0^2K_\tau-2\pi G\psi_0\mathcal L_e\psi_0)v^\mu.
$$

作者用混合源导数不对易解释 $\delta\Theta_{\mathscr I^+}\ne0$：$eJ_\psi$ 不依赖 $\tau$，但通过 Ward 约束确定的 $\widetilde T_\tau$ 对 $\psi_0$ 有非平凡依赖。它没有提供加入 $\mathscr I^-$ 和 corner 后闭合的实际匹配构造，结尾说的是预期，不能当成已经证明。

本次还做了一个更直接的固定 coframe 检查。圆柱源下 $v=-\partial_u,K=0,e=1$，标量部分就是

$$
\Theta_\psi=\int du\,d\phi\,\dot\psi_0\,\delta\psi_0,
\quad
\delta\Theta_\psi(\delta_1,\delta_2)=\int
(\delta_1\dot\psi_0\,\delta_2\psi_0-\delta_2\dot\psi_0\,\delta_1\psi_0)du\,d\phi.
$$

取 $\delta_1\psi_0=e^{-u^2}$、$\delta_2\psi_0=ue^{-u^2}$，端点快速衰减而每单位角积分为 $-\sqrt{\pi/2}\ne0$，Mathematica 精确积分相符。引力响应要随约束调整，但在 $\delta\tau=\delta e=0$ 的这对切向变分上，势中的引力项不抵消上述项。这是辐射辛通量的具体表现，不是单纯一个坏的局部接触项。

对当前区域 sewing，最可借用的不是“补一个 corner 即完成”的口号，而是这份明确的 $\Theta_{\mathscr I^+}$、它的非零场空间外微分以及尚待指定的过去／未来匹配。若要把局部响应用于 Hessian 对称性、量子态重建或界面 Hamiltonian，必须先给出使通量消失或被配对抵消的实际条件。

**Verified:** 圆柱模和、cot 微分恒等式、normal／flipped 两组 Wick 收缩和振子中心有限和；flipped 非接触核的 UR 展开；BMS normal orbit 两个复合应力 Wick 核及其归一化；真空行列式的 zeta 和式；非平凡对角 coframe 的曲率式；固定源下标量辛通量的非零积分。

**Assumptions:** 通常与 flipped 核分别在各自复收敛域定义，再作带 $i0$ 的分布边界值；normal orbit 使用所述 canonical Gaussian／正规序方案；vacuum orbit 单独商去 stabilizer 并使用所引 one-loop-exact character 结果；纯引力经典源响应与量子中心荷分开。

**Not verified:** 未重做全部非线性 Bondi Einstein–scalar 径向求解、完整三项边界 action 的变分和任意 coframe 曲率；vacuum one-loop exactness 属外部输入。带物质时全边界／corner 的闭合构造和 induced 表示的通用两点函数，本文均未建立。
