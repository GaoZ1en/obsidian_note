---
paper id: 2612.22171v1
title: "The Clock Remembers What the Horizon Forgets: Displacement Memory of Two Nearly-AdS$_2$ Black Holes"
authors:
  - Ali Vahedi
publication date: 2026-12-14T12:54:34Z
abstract: |-
  Two independently disordered SYK systems are coupled by a bilinear that is switched on and off. The proposed dual consists of two disconnected JT black holes with a time-dependent double-trace boundary condition on their matter fields. The work is shared between the horizons and a cloud of correlated fermions. For a free bulk fermion of dimension 1/4 the matter fraction of the Clausius heat is Γ(3/4)^4/π; the remainder is a static dilaton dressing. At equal final energy different protocols leave a relative boundary clock shift growing linearly with plateau duration, and different Rényi-2 mutual information. The paper compares the clock predictions with equilibrium and real-time large-N solutions, and studies the gapped strong junction without a Maldacena–Qi wormhole.
comments: "44 pages, 8 figures. Code: https://github.com/vahedii/junction-holography-memory"
url: https://arxiv.org/abs/2612.22171v1
summary: "等功的两条历史有相同的末态 Schwarzian 能量，却给跨越开关的双时关联函数留下不同的归一化；用 Wilson 积分和圆盘中心的 Dirac 核还可直接检验并推广文中的热流分解。"
tags: []
---

# 相同末态质量下，哪两只钟不同？

$L,R$ 是两份独立抽取耦合常数的 SYK，$A,B$ 是对同一个初态实行的两种开关过程。在交换对称的平均解上，**同一过程中的 $L,R$ 两只钟同步**。有记忆的是固定早期读数 $t'$，在晚期 $t$ 比较 $A,B$ 两条历史所得的时间间隔。若只保留关断后的平衡解，恰好丢掉了比较所需的一个端点。

以下式号按 [v1 PDF](https://arxiv.org/pdf/2612.22171v1)，印刷页码比文件页码小一；[v1 源稿](https://arxiv.org/src/2612.22171v1) 为 `junction_holography_v33.tex`。下文用双时核的初值问题重写 §9，并在 §7 的探针模型中另算一次一般 $\Delta$ 的积分。后一个计算用到了作者随文发布的核归一化，与附录 A 的字面公式有别。

## 两个边界的物质条件（§§2–5，PDF 6–9 页）

取 $\{\chi_i^a,\chi_j^b\}=\delta^{ab}\delta_{ij}$，$q=4$，两侧独立无序的方差均为 $3!J^2/N^3$。初态是同温热态的直积，

$$
 H(t)=H_L+H_R+g(t)\mathcal O,\qquad \mathcal O=i\sum_i\chi_i^L\chi_i^R.
$$

低能模型在每个分支上取 Lorentzian JT 作用量（半径为一）

$$\begin{aligned}
16\pi G I_a={}&\phi_0\left(\int\sqrt{-g}\,R+2\int_\partial\sqrt{-h}\,K\right)
+\int\sqrt{-g}\,\phi_a(R+2)\\
&+2\int_\partial\sqrt{-h}\,\phi_a(K-1)+16\pi G I_{\rm m}[\psi_a,g_a].
\end{aligned}$$

在调节面上固定 $h_{tt}=-\epsilon_c^{-2}$、$\phi_a=\phi_r/\epsilon_c$，$C_{\rm Sch}=\phi_r/(8\pi G)=\alpha_SN/J$，$\alpha_S\simeq0.0071$。物质不耦合 $\phi_a$，所以 $R=-2$，但度量变分给出

$$
 \nabla_\mu\nabla_\nu\phi-g_{\mu\nu}\nabla^2\phi+g_{\mu\nu}\phi=-8\pi G T_{\mu\nu}.
$$

$N$ 个 $|m|=1/4$ 的 Majorana 场采用 $\Delta=1/2-|m|=1/4$ 的量子化。略去味指标，$\psi\sim z^{1-\Delta}\mathcal J e_++z^\Delta\mathcal V e_-$；$\mathcal J$ 是源，$\mathcal V$ 是响应。对边界泛函 $ig\sum_i\mathcal V_L^i\mathcal V_R^i$ 作左导数，$\delta\mathcal V_R$ 移过 $\mathcal V_L$ 给出负号。计入算符归一化后 (3.3) 为

$$
 \mathcal J_L=i c_\Delta g\mathcal V_R,\qquad \mathcal J_R=-i c_\Delta g\mathcal V_L.
$$

这只把两端的费米子源与响应交叉配对。一次迭代给 (4.1) 的边界极限

$$
 \delta G^R_{LR}(t_x,t_y)=i\int_{t_y}^{t_x}ds\,G_L^R(t_x-s)g(s)G_R^R(s-t_y).
$$

在体内两因子换成 $K_L^{\rm ret}(x;s),\bar K_R^{\rm adv}(y;s)$，还须 $y$ 能在 $s$ 以前抵达右边界，$x$ 在左边界事件 $s$ 的因果未来。两侧无共同无序顶角，也没有穿过内部喉道的传播子。

写 $O(t)=\langle\mathcal O(t)\rangle$。由 $[g\mathcal O,\mathcal O]=0$ 及对称性，$\dot O=2i\langle[H_L,\mathcal O]\rangle$，故

$$\begin{aligned}
 \frac{d}{dt}\langle H_L\rangle&=ig\langle[\mathcal O,H_L]\rangle=-\frac g2\dot O=\frac{d}{dt}\langle H_R\rangle,\\
 \frac{d}{dt}\langle H\rangle&=-g\dot O+\partial_t(gO)=\dot g O.
\end{aligned}$$

第一行是无序平均后的 (5.1)，不要求大 $N$；第二行不需要左右对称。骤开时 $O(0)=0$，外界做功为零，但随后两份 $\langle H_a\rangle$ 都会增加，差额由负的相互作用能补足。

## 开启后平台上的能量（§§5–6、8，PDF 9–12、18–19 页）

在 $g^2/J\ll T\ll J$、$g\ll T$、$N\gg\beta J$ 的小温升区，定义

$$
 u=\frac{g^2N}{4\sqrt\pi J},\quad \chi_s=-\frac{N}{\sqrt\pi J}\ell,\quad
 \ell=\ln(\beta J)+c_0,\quad C_v=\partial_T E_0=4\pi^2C_{\rm Sch}T,
 \quad E_0=E_{\rm gs}+2\pi^2C_{\rm Sch}T^2.
$$

$C_v$ 是单侧热容。两份独立系统给 $\langle\mathcal O(\tau)\mathcal O(0)\rangle_0=NG_\beta(\tau)^2$，其中 $G_\beta=b[\pi/(\beta J\sin(\pi\tau/\beta))]^{1/2}$，$0<\tau<\beta$，$b=(4\pi)^{-1/4}$。在热圆两端各去掉 $\tau_c\sim J^{-1}$，

$$
 \chi_s=-N\int_{\tau_c}^{\beta-\tau_c}G_\beta^2d\tau
 =-\frac{2Nb^2}J\ln\cot\frac{\pi\tau_c}{2\beta}.
$$

只有对数系数在这个计算中固定。实时核 $\chi^R(t)=-\theta(t)\sqrt\pi N/[\beta J\sinh(\pi t/\beta)]$ 使阶跃开启后的 $\dot O=g\chi^R$。从 $t_c$ 积分 (5.1) 得

$$
 \delta\langle H_L\rangle=2u\ln\frac{\coth(\pi t_c/2\beta)}{\coth(\pi t/2\beta)}\longrightarrow 2\ell u,
$$

尾项按 $e^{-\pi t/\beta}$ 衰减。§5 图中的 $1-e^{-Jt}$ 调节在 $\beta J=50$ 给 $\ell=4.04$，完整大 $N$ 解给 $3.603$，不能混用。

以下 $F_2,S_2,E_2$ 是**两侧合计**的二阶热力学校正。$H$ 中耦合取正号，所以 $\partial_g F=O=\chi_sg$，

$$\begin{aligned}
 F_2&=\tfrac12\chi_sg^2=-2\ell u,& TS_2&=-T\partial_TF_2=-2u,& E_2&=-2(\ell+1)u,\\
 \langle H_L\rangle-E_0(T)&=\tfrac12(E_2-gO)=(\ell-1)u.&&
\end{aligned}$$

后一行在同温下定义边界所计的云能量。若比较初态与开启后的平台，另有 $\delta M_L=C_v\delta T$。慢开时 $2C_v\delta T/T+S_2=0$，骤开后热化则 $2C_v\delta T+E_2=0$。于是

$$
 \delta T_{\rm ad}=\frac u{C_v}=\frac{g^2}{16\pi^{5/2}\alpha_ST},\qquad
 \rho\equiv\frac{\delta T_{\rm sud}}{\delta T_{\rm ad}}=\frac{E_2}{TS_2}=\ell+1.
$$

| 开启过程 | 外功（两侧） | $\delta\langle H_L\rangle$ | $\delta M_L$ | $\langle H_L\rangle-E_0(T_{\rm plateau})$ |
|---|---:|---:|---:|---:|
| 慢开 | $-2\ell u$ | $\ell u$ | $u$ | $(\ell-1)u$ |
| 骤开 | $0$ | $2\ell u$ | $(\ell+1)u$ | $(\ell-1)u$ |

小温升还要求 $g^2(\ell+1)\ll16\pi^{5/2}\alpha_ST^2$。独立无序使 $\Sigma_{LR}=0$，故 (8.1) 为

$$
 G(i\omega_n)=\begin{pmatrix}-i\omega_n-\Sigma&ig\\-ig&-i\omega_n-\Sigma\end{pmatrix}^{-1},\qquad
 \Sigma(\tau)=J^2G_{LL}(\tau)^3.
$$

以 $O/N=iG_{LR}(0^+)$、$\langle H_L\rangle/N=-\frac{J^2}4\int_0^\beta G_{LL}^4d\tau$ 计算热力学量。作者在 $150\le\beta J\le500$ 拟合对数斜率 $0.9997$、$c_0=-0.32$。$\beta J=50$ 的二阶系数给 $\rho=4.68$，而直接解有限温升的等能、等熵条件，$g/J=0.01,0.014,0.02$ 时比值已经降至 $4.08,3.80,3.50$。即使比值接近共形值，绝对温升仍要用实际热容，$30\le\beta J\le80$ 时对应的 $\alpha_S^{\rm eff}\simeq0.0090$–$0.0094$。

## 边界粒子的受力与等功条件（§9.2–9.3，PDF 21–23 页）

使 $f_L=t+\epsilon(t)$，则 $\delta\chi_L=\epsilon\dot\chi_L+\frac14\dot\epsilon\chi_L$。在 Lorentzian 作用量 $-\int g\mathcal O\,dt$ 中保留显式变分，

$$\begin{aligned}
 \delta I_{\rm link}&=-\int dt\,g\left(\tfrac12\epsilon\dot O+\tfrac14\dot\epsilon O\right)\\
 &=-\left[\tfrac14gO\epsilon\right]_i^f+\int dt\,\epsilon F_L,\qquad F_L=\tfrac14(\dot gO-g\dot O).
\end{aligned}$$

端点取在开关外。二次 Schwarzian 拉氏量为 $C_{\rm Sch}[(2\pi T)^2\dot\epsilon^2+\ddot\epsilon^2]/2$，对应的显式力给 $\partial_t\{C_{\rm Sch}[(2\pi T)^2\dot\epsilon-\epsilon^{(3)}]\}=F_L$。与 (5.1) 相减可直接积分：

$$
 \int_i^fF_Ldt=\delta\langle H_L\rangle+\tfrac14[gO]_i^f.
$$

骤开到平台给 $\ell u$，慢开给零。两者均比 $\delta M_L$ 少 $u$。在 (12.2) 积掉物质所得的 Euclidean 双时作用量中，

$$
 I_{\rm eff}^{(2)}=-\frac N2\iint d\tau d\tau'\,g(\tau)g(\tau')G_{f_L}(\tau,\tau')G_{f_R}(\tau,\tau'),
$$

热圆重标度还改变两点函数。平台上 $\frac12g^2T\partial_T\chi_s=-TS_2=2u$，每侧的 Clausius 热为 $Q=u$。这是平台热力学对缺项的确定；任意快速历史中把这一项写成瞬时 $u(t)\propto g(t)^2$ 是附录 C 所检验的模型，并非从这个非局域作用量推出的精确实时方程。

两过程都在充分热化后骤关，关断功为 $-gO=-\chi_sg^2$。云消失时每侧 $\langle H_a\rangle$ 不跳变，$M_a$ 最终增加 $(\ell-1)u$，即关断的推力 $+\ell u$ 和返还的热 $-u$。因此

$$
 W_A=-\chi_sg_A^2,\qquad W_B=\tfrac12\chi_sg_B^2-\chi_sg_B^2,\qquad W_A=W_B\ \Longrightarrow\ g_B^2=2g_A^2.
$$

末态两侧各增能 $W_A/2$，但平台质量差为

$$
 M_A-M_B=(\ell u_A-0)+(u_A-2u_A)=(\ell-1)u_A.
$$

(9.8) 的负一来自慢开过程收到**两倍**的热，非热本身取负。下文的 $A,B$ 均比较同一侧。

## 跨越开关的双时核与因果响应（§9.1、9.4，PDF 19–20、23 页）

写 $F=\tanh(\varphi/2)$，则 $E=-C_{\rm Sch}\{F,t\}=C_{\rm Sch}[\dot\varphi^2/2-\{\varphi,t\}]$。单独的 $\varphi$ 依赖所选 Rindler 标架。在同一条轨迹上取

$$
 D(t,t')=\frac{F(t)-F(t')}{\sqrt{F'(t)F'(t')}},\quad
 n(t,t')=\sum_{a=L,R}\left|\frac1N\sum_i\langle\chi_i^a(t)\chi_i^L(t')\rangle\right|^2.
$$

在同一单调坐标片内，$F\mapsto(aF+b)/(cF+d)$ 使分子和分母同时除以 $(cF(t)+d)(cF(t')+d)$。故两端共同的 $\mathrm{PSL}(2,\mathbb R)$ 变换不改变 $D^2$。只取共形钟的贡献，$n\propto D^{-4\Delta_\chi}=D^{-1}$。物质混合时 $G_{LL}=(G_++G_-)/2$，$G_{RL}$ 正比于 $(G_+-G_-)/2$，模方相加给 $(|G_+|^2+|G_-|^2)/2$，消掉两通道相对相位造成的转化效应，保留谱极点自身的移动。

可直接从 $D$ 求 (9.2)，无需给事件视界选一个未来锚点。对 $y=(F')^{-1/2}$ 有 $y''/y=-\{F,t\}/2$，又 $2F'y'+F''y=0$，所以 $Fy$ 也满足同一个方程。因而

$$
 \partial_t^2 D=\frac{E(t)}{2C_{\rm Sch}}D,\qquad D(t',t')=0,\quad \partial_tD(t',t')=1.
$$

令 $k=\pi T$，常温时 $D=\sinh k(t-t')/k$。$t'$ 在扰动前足够远，$R=\partial_t\ln D$ 初值趋于 $k_i$。若 $t=0$ 能量阶跃，连续匹配 $D,D'$，给

$$
 \frac{D(t,t')}{D(0,t')}\simeq\cosh k_ft+\frac{k_i}{k_f}\sinh k_ft,\qquad
 R(t)=k_i+\pi\delta T(1-e^{-2k_it})+O(\delta T^2).
$$

这等价于原文在零时连续匹配 $F,F',F''$，从 $\tanh k_it$ 接到 $(k_i/k_f)\tanh k_ft$。一般情形由 $\dot R+R^2=E/(2C_{\rm Sch})$ 线性化，取 $\delta E=C_v\delta T$，

$$
 \delta R(t)=\pi\int_{-\infty}^t ds\,2k_i e^{-2k_i(t-s)}\delta T(s).
$$

在瞬态这里的温度是用 Schwarzian 能量定义的有效温度。若两条历史的初、末温度分别相同且差可积，差分方程中的 $[R_A-R_B]_{-\infty}^{+\infty}$ 为零，遂有

$$
 \boxed{\ln\frac{n_A}{n_B}\longrightarrow-\pi\int dt\,(T_A-T_B)=-\frac{\Theta_A-\Theta_B}{2}.}
$$

这是 (9.3)、(9.9) 在共形钟线性响应中的含义。振幅比的指数还要再除以二。有限温变时 $R_A^2-R_B^2=(R_A+R_B)(R_A-R_B)$ 中第一因子不再是常数；单位权重的线性核不能证明任意振幅下同一积分式精确成立。末态若有微小温差，$\ln(n_A/n_B)$ 仍会线性漂移。

于是对长平台（$L$ 从开启中心算起），

$$
 \Theta_A-\Theta_B=2\pi\delta T_{\rm ad}(g_A)(\ell-1)L+O(L^0)
 =\frac{g_A^2\beta L}{8\pi^{3/2}\alpha_S}[\ln(\beta J)+c_0-1]+O(L^0).
$$

若 B 的标称峰值为 $\sqrt2g_A$，用 $s=W_A/W_B$ 重标其二阶响应，平台温升为相应绝热值的 $r_B$ 倍。在斜坡上假设温升跟随归一化的 $h(t)^2=g_B(t)^2/g_B^2$，(9.6) 把 $(\ell-1)L$ 换为

$$
 (\rho-2sr_B)L+2sr_B\Lambda,\qquad \Lambda=\int dt\,[\theta(t)-h(t)^2].
$$

中心对称时 $\int(\theta-h)=0$。$h=(1+\tanh(t/\tau))/2$ 给 $\Lambda=\int h(1-h)dt=\tau/2$；长度 $T_r$ 的 $\sin^2$ 上升给 $\Lambda=T_r(1/2-3/8)=T_r/8$。两次均缓慢的 $\tanh$ 开关则相对从未开启的参考过程有 $W=0$、$\Delta\Theta=2\pi\delta T_{\rm ad}(L-\tau)$，两斜坡须充分分开。改变等待时间即可改变读数，故它记录的是累计钟速差，不是仅由总辐射通量决定的真空跃迁。

## 视界实际收到多少热（§§6–7、附录 A，PDF 11–18、35–36 页）

静态 Dirac 探针代表一对 Majorana。记 $C_\Delta=\Gamma(\Delta+1/2)/(\sqrt\pi\Gamma(\Delta))$，$u_D=g^2C_{1/4}^2$；与 SYK 比较的是分别以 $u_D,u$ 归一化的比值。Euclidean 传播子的二阶项 (6.7) 是 $g^2K_L G_\beta^{R}\bar K_L$ 对两个边界时间的卷积，这里的 $R$ 指右侧。对称点分裂并减去 $g=0$ 项，$T_{tt}=-T^E_{\tau\tau}$，给 (6.8) 的负 Killing 能 $-u_D[\ln(1/z_c)+c_b]$。在 (6.9) 所用的总 Killing 荷等于含相互作用的总能量的处方下，对称性给

$$
 B_a=\langle H_a\rangle-E_a^K=-\tfrac12gO=2\ell u.
$$

故正的 $(\ell-1)u$ 不能解释为处处正的体物质能。附录 A 实时扣除静态部分后拟合 $-gO$ 的系数为 $0.5003$–$0.5136$。总荷的这个认同是对边界项有要求的输入，不能只凭 (5.1) 认定任意体积分就是完整 Hamiltonian。

取 $f=r^2-r_h^2$，$ds^2=-fdt^2+dr^2/f$，$r=r_h\cosh\rho$，$r_h=2\pi T$。令 $p=T^r{}_r$，$\varepsilon=-T^t{}_t$，$dE=\varepsilon dr$。静态方程和视界正则性给

$$\begin{aligned}
 \phi-r\phi'&=-8\pi Gp,& \delta\phi(r)&=-8\pi G r\int_r^\infty\frac{p(s)}{s^2}ds,\\
 (\sqrt f\,p)'&=-\frac r{\sqrt f}\varepsilon,&
 \sqrt f\,p&=-\int_0^\rho\coth v\,\frac{dE}{dv}dv.
\end{aligned}$$

第一行固定 $\phi/r\to\phi_r$。将第二行代入并交换积分次序，

$$\begin{aligned}
 T\delta S_{\rm hor}|_T&=-r_h^2\int_{r_h}^\infty\frac p{r^2}dr
 =\int_0^\infty dv\,\coth v\,\frac{dE}{dv}\int_v^\infty\frac{d\rho}{\cosh^2\rho}\\
 &=\int_0^\infty(\coth\rho-1)\frac{dE}{d\rho}d\rho.
\end{aligned}$$

这给 (7.2) 的正权重和负的熵变；远端常数能量密度的对数发散不进入视界。作者积分得 $-0.28223u_D$。纯入射 Vaidya 形式 $ds^2=-(r^2-\mu(v))dv^2+2dvdr$、$\phi=\phi_r r$ 只适用于 $T_{rr}=T_{vr}=0$，不能同时描述平台压力。事件视界上 $\phi''-2\pi T\phi'=-8\pi GT_{vv}$ 取未来静止条件，给

$$
 T\Delta S_{\rm EH}(v)=\int_{-\infty}^v T_{vv}(s)ds+\int_v^\infty e^{-2\pi T(s-v)}T_{vv}(s)ds.
$$

第二项有预响应，和上面由早期端点固定的因果钟核方向相反。静态正则云在视界 $T_{vv}=0$，不能把其 dressing 另加为一股入射流。

### 固定谱的热与圆盘中心（7.1）、（7.4）–（7.9）

在 $\beta=2\pi$ 的单位下，固定谱热浴的单侧能量校正为 $\ell u_D+X$。$(7.1)$ 给

$$
 X=-\frac{g^2}{2\pi}\int_{\mathbb R}d\nu\, n_F'(\nu)\,\operatorname{Im}[\nu G^R(\nu)^2],\qquad n_F=(1+e^{2\pi\nu})^{-1}.
$$

这里 $R$ 表示 retarded。对 $\Delta=1/4$，原文取 $q(w)=w\Gamma(w+1/4)^2/\Gamma(w+3/4)^2$，半整数 Abel–Plana 求和给 $X/u_D=-1+\sum_{n\ge0}q'(n+1/2)$，其中 $1=q(\infty)-q(0)$。Dougall 求和时乘 $f_n=(2w)_n(d)_n/[(1+2w-d)_n n!]$，先在 $\Re d<1/2$ 求和再延拓。$q-1=O(w^{-2})$ 使 $\sum(q-1)f_n$ 在 $d=1$ 附近可逐项求导；不能对未减的级数这样做。Gauss 和 $\sum f_n$ 延拓到 $d=1$ 为 $-(2w-1)/2$，导数为 $-1$，因而

$$
 \sum_{n\ge0}q'(n+w)=1-\partial_w\left[\frac{\Gamma(w+1/4)}{\Gamma(w-1/4)}\right]^2.
$$

取 $w=1/2$，用 $\psi(3/4)-\psi(1/4)=\pi$ 得 $X/u_D=-2\pi\Gamma(3/4)^2/\Gamma(1/4)^2=-\Gamma(3/4)^4/\pi$。

**补算：一般 $0<\Delta<1/2$。** 原文将 $X=\varepsilon_h/(2\Delta)$ 列为数值猜想，因为一般 $q_\Delta$ 在无穷远不趋于一。直接算实频积分可以避开这个减法。下文固定 [作者 v1.1.0 的 `gx.py`](https://github.com/vahedii/junction-holography-memory/blob/v1.1.0/bulk/gx.py#L3-L7) 和 [`gen.py`](https://github.com/vahedii/junction-holography-memory/blob/v1.1.0/bulk/gen.py#L5-L23) 中两支核的归一化。写

$$
 A_\Delta=2\cos(\pi\Delta)\Gamma(1-2\Delta)C_\Delta,\qquad
 G^R(\nu)=-iA_\Delta\frac{\Gamma(\Delta-i\nu)}{\Gamma(1-\Delta-i\nu)}.
$$

Gamma 比由反射公式等于 $|\Gamma(\Delta+i\nu)|^2\sin\pi(\Delta+i\nu)/\pi$，故 $\operatorname{Im}\sin^2\pi(\Delta+i\nu)=\sin(2\pi\Delta)\sinh(2\pi\nu)/2$。与 $n_F'=-\pi\operatorname{sech}^2(\pi\nu)/2$ 相乘得

$$
 X=-\frac{g^2A_\Delta^2\sin(2\pi\Delta)}{4\pi^2}
 \int_{\mathbb R}d\nu\,\nu\tanh(\pi\nu)|\Gamma(\Delta+i\nu)|^4.
$$

[Wilson 正交积分，DLMF 18.25.2–5](https://dlmf.nist.gov/18.25#ii) 取 $n=0$、$a=(\Delta,\Delta,1/2,1/2)$：

$$
 \frac1{2\pi}\int_0^\infty d\nu\left|\frac{\prod_j\Gamma(a_j+i\nu)}{\Gamma(2i\nu)}\right|^2
 =\frac{\prod_{j<k}\Gamma(a_j+a_k)}{\Gamma(\sum_j a_j)}.
$$

由于 $|\Gamma(1/2+i\nu)^2/\Gamma(2i\nu)|^2=4\pi\nu\tanh(\pi\nu)$，左边正是上面的全实轴积分，右边为 $\Gamma(\Delta+1/2)^4/(2\Delta)$。令 $m=1/2-\Delta$，$\eta=iG^R(i/2)=A_\Delta\Gamma(1/2+\Delta)/\Gamma(3/2-\Delta)>0$，再用 $\Gamma(1/2+\Delta)\Gamma(3/2-\Delta)=m\pi/\cos\pi\Delta$，得到

$$
 X=-\frac{g^2A_\Delta^2\sin(2\pi\Delta)\Gamma(\Delta+1/2)^4}{8\pi^2\Delta}
 =-\frac{g^2m^2\tan(\pi\Delta)}{4\Delta}\eta^2.
$$

还需独立算 $\varepsilon_h$。附录 A (A.1) 印作核前因子 $C^{1/2}$，代码两条外腿均用 $C_\Delta$。以源的接触项归一到一，确有

$$
 C_\Delta\int_{\mathbb R}dx\,\frac{z^{\Delta+1}}{(z^2+x^2)^{\Delta+1/2}}=z^{1-\Delta}.
$$

若保持 (6.7) 中间的 $G_\beta$ 不变而两外腿均照印刷式代入，结果将多出 $1/C_\Delta$。另在 $x=0$ 的半平面静态切片，中心 $z=1$ 到边界方向的固有距离是 $\rho=-\ln z$，与 [`dil.py` 第 5–6 行](https://github.com/vahedii/junction-holography-memory/blob/v1.1.0/bulk/dil.py#L5-L6) 一致；附录写的 $\tanh(\rho/2)$ 是圆盘半径，不是这个 $z$。

令边界插入在 $x'=\tan(\theta/2)$，$c=\cos(\theta/2)$，$s=\sin(\theta/2)$，$P=2^{-\Delta}C_\Delta$，$a=\Delta+1/2$。去掉手征投影的空列后，两条腿分别正比于 $(z,x-x')$ 和 $(-(x-x'),z)$，公共因子为 $C_\Delta z^\Delta[(1+x'^2)/2]^\Delta/[z^2+(x-x')^2]^a$。在 $(z,x)=(1,0)$ 取值并对体点 $x$ 求导得

$$\begin{aligned}
 A&=P(c,-s),& A_x&=P(2asc^2,c-2as^2c),\\
 B&=P(s,c),& B_x&=P(-c+2as^2c,2asc^2).
\end{aligned}$$

热圆反周期卷积 $\mathcal G$ 的核为 $C_\Delta[2\sin(\theta/2)]^{-2\Delta}$（$0<\theta<2\pi$）。对 $e^{-i\theta/2}$ 的本征值为 $i\eta$，其中

$$
 \eta=2^{1-2\Delta}C_\Delta\int_0^\pi\sin^{1-2\Delta}v\,dv
 =\frac{2^{1-2\Delta}\sqrt\pi C_\Delta\Gamma(1-\Delta)}{\Gamma(3/2-\Delta)}.
$$

故 $\mathcal Gc=\eta s$，$\mathcal Gs=-\eta c$，即 $\mathcal GA=\eta B$、$\mathcal GB=-\eta A$。点分裂时间分量中联络项因 $\{\gamma_{\hat x},\Sigma_{\hat x\hat z}\}=0$ 消去。记 $\sigma_x$ 交换两个分量，利用 $\mathcal G^T=-\mathcal G$ 把卷积移到未求导的一条腿，

$$\begin{aligned}
 T^E_{xx}(1,0)&=\frac{g^2}2\int_{-\pi}^\pi d\theta\,[-A_x^T\sigma_x\mathcal GB+A^T\sigma_x\mathcal GB_x]\\
 &=g^2\eta P^2\int_{-\pi}^\pi d\theta\,(c^2-4as^2c^2)=\pi g^2\eta P^2m.
\end{aligned}$$

由反射公式 $2\pi P^2=m\tan(\pi\Delta)\eta$，因此

$$
 \boxed{\varepsilon_h=-T^E_{xx}(1,0)=-\tfrac12g^2m^2\tan(\pi\Delta)\eta^2=2\Delta X.}
$$

这在上述自由探针和核约定下给出 (7.9) 的解析推导，不要求存在一个普适的引力 Ward 恒等式。作为数值检查，直接积分 (7.1)，$\Delta=0.10,0.25,0.30,0.45$ 依次给 $X/(g^2C_\Delta^2)=-1.795486,-0.717770,-0.501572,-0.087214$。一般 $\Delta$ 的这个比值并非 SYK 总热的份额。

回到 $\Delta=1/4$，记 $b_h=\Gamma(3/4)^4/\pi=0.717770\ldots$。固定谱单侧自由能修正为 $-\ell u$，能量含半份相互作用后为 $(\ell u+X)-2\ell u$，故 $T\delta S_{\rm matter}=X=-b_hu$（这里按原文把探针单位换回 $u$）。固定温度的总熵差 $TS_2/2=-u$ 留给视界 $-(1-b_h)u$，吻合压力积分。慢开升温又给 $+u$，净 $T\delta S_{\rm hor}=+b_hu$，$\delta S_{\rm gen}=0$。**$b_h$ 乘的是 $Q=u$，不是全部注入能，也不是含推力的总入射能。** §7 表 1 的 $\tau_{\rm on}=0.048\beta$ 例子中，推力约 $3.03u$，实测视界流 $3.738u$，Schwarzian 增能 $4.03u$；差额约 $0.29u$。实时 SYK 钟只读到合计的温升。

## 实时比较实际检验了什么（§10、附录 B–C，PDF 23–26、36–40 页）

Kadanoff–Baym 演化用 $G_{ab}^>=-i\sum_i\langle\chi_i^a(t_1)\chi_i^b(t_2)\rangle/N$，$\Sigma_{aa}^>=-J^2(G_{aa}^>)^3$，单体项 $-g\sigma_y$。以从未开启的 C 为参照，(10.1) 测

$$
 M(t)=\ln(n_A/n_C)-s\ln(n_B/n_C).
$$

有限斜坡下两次原始运行并不等功。乘 $s$ 只在二阶响应内等价于把 B 的振幅改为 $\sqrt{s}g_B$。有限 $\beta J$ 时局域平衡预言应积分实测的 $-2\kappa(T,g)$，不直接用 $-\pi T$。

- $\beta J=10$，$g_A/J=0.01$，B 取 $\tau=2\beta$ 的 $\tanh$，$LJ=80$，$s=0.898$。作者报 $M=-0.1236$，对应振幅比 $e^{M/2}=0.940$，按共形钟换算 $\Delta\Theta=0.247$。局域平衡积分 $-0.1269$，纯共形积分 $-0.133$；只看 $G_{LL}$ 反得 $+0.106$。$LJ=40,80,120$ 分别给 $-0.0653,-0.1235,-0.1781$，斜率约 $-1.41\times10^{-3}J$。
- $\beta J=50$，$g_A/J=0.005$，B 取 $T_r=4\beta$ 的 $\sin^2$，$LJ=220$。由 $r_B=1.51,s=0.896$ 得 $\rho-2sr_B=1.97$，$2sr_B\Lambda\simeq67.6/J$。不能用理想慢开的 $2.68$。作者截断记忆积分到 $120/J$，单独传播 $t'=-20/J$ 的列。$J\delta t=0.07,0.05$ 分别测得 $-0.580,-0.625$，按步长平方外推 $(0.07^2(-0.625)-0.05^2(-0.580))/(0.07^2-0.05^2)\simeq-0.672$，按能量漂移外推为 $-0.650$。局域平衡积分为 $-0.705$，斜坡修正给 $-0.709$。

附录 C 用 A 标定响应时间再预测 B，推力加 $g(t)^2$ 阶跃、瞬时热化、边界能减静态云三种模型在 B 的钟速均方根误差分别为平台改变量的 $1.5\%,8.3\%,9.0\%$，积分后的记忆却都在约 $1\%$ 内。$\beta J=5,10,20$ 的拟合为 $\tau_c\simeq\beta/(2\pi)+0.70/J$。热和直接谱修正同乘 $g(t)^2$，这组数据不能分开二者；平台温度又从 Euclidean 状态方程反推，不能独立检验 $\ell+1$。以上为作者的数值结果，未重跑两时演化。

## 哪些末态数据仍能区分历史（§§11–14、附录 B、D，PDF 27–34、36–40 页）

这里 $S_2(X)=-\ln\operatorname{Tr}\rho_X^2$ 改指 Rényi 熵。初态为混态直积，$I_2=S_2(L)+S_2(R)-S_2(LR)$ 测左右相关，不是纯态纠缠熵。总纯度在整个演化中不变，关断后 $U=U_L\otimes U_R$，两个约化态的谱各自不变；所以 $I_2$ **立即且严格**冻结，钟的比值则要等到共同指数尾部。

一阶约化态因 $\operatorname{Tr}\rho_R\chi_R=0$ 消失。二阶将 $-\int_{t_1>t_2}g_1g_2[\mathcal O_1,[\mathcal O_2,\rho_0]]$ 代入 $-2\operatorname{Tr}(\rho_L\delta\rho_L)/\operatorname{Tr}\rho_L^2$。同侧插入相邻时权重为 $\rho_L^2\propto e^{-2\beta H_L}$，被一份 $\rho_L$ 隔开的交叉项沿热圆平移 $-i\beta$；合并两种时间排序得 (11.2)

$$
 \frac{\delta S_2(L)}N=2\iint dt_1dt_2\,g_1g_2\,[G_{2\beta}(t_{12})-G_{2\beta}(t_{12}-i\beta)]G_\beta(t_{12}),
$$

此处 $G$ 为不含 $-i$ 的 Wightman 函数。功的核则为 $W=\int\frac{d\Omega}{2\pi}|\hat g(\Omega)|^2\Omega\widetilde{(NG_\beta^2)}(\Omega)$。$L$ 的 swap 接成一张 $2\beta$ 圆盘，$R$ 仍是两张 $\beta$ 圆盘。共形极限令 $x=\pi(t-i0)/(2\beta)$，方括号乘 $G_\beta$ 化成

$$
 \frac{\pi b^2}{\beta J}\frac{\sqrt{\cosh x}-\sqrt{i\sinh x}}{i\sinh 2x}.
$$

$w=\tanh x$ 把两项分别化成 (11.5) 中 $(iw+0)^{-1}$ 与 $(iw+0)^{-1/2}$ 的 Euler 积分。对实驱动合并正负频率后，每单位功的互信息为 $\beta r(\beta\Omega)$，$r(0)=1.19497$，高频 $T\ll\Omega\ll J$ 时趋于 $I_2/W=4/\Omega$。零频功核本身为零，长平台不产生与 $L$ 成正比的互信息。$\beta J=50$、$4\beta$ 斜坡给 $JI_2/W=31.6$，骤开为 $28.2$，相差 $12\%$。窗外双副本计算两过程的标定相差约 $5\%$，大振幅排序反转还不可靠。不同纯度也排除了“所有单副本算符期望完全相同”的强读法：若对完整矩阵代数都相同，密度矩阵本身便相同。这里相同的是末态黑洞参数及局域平衡所描述的简单观测量。

当 $g/\sqrt{JE}\sim1$，弱耦合钟公式失效。(12.2) 在直积态无一次项，而 $\Sigma_{LR}=0$ 的大 $N$ 方程给与质量形变模型相同的低能标度

$$
 E_{\rm gap}=\frac{\sqrt\pi}4\frac{\Gamma(1/4)^2}{\Gamma(3/4)^2}\frac{g^2}J\simeq3.879\frac{g^2}J.
$$

附录 D 从 $\tau<\beta/2$ 的 $\ln G_{LL}$ 斜率得 $g/J=0.018$ 时 $JE_{\rm gap}/g^2=3.826$。中间局部指数约 $1.5$ 不是渐近 $4/3$。独立无序在三个耦合、十三个温度上双初值迭代未见滞回，共享无序的对照却在 $50\le\beta J\le75$ 出现两支。这支持没有诱导的 Maldacena–Qi 支；有限次搜索不排除所有其他鞍点，也未构造强耦合态的体几何。

最后，若把每侧分别纯化，且把钟的记录单独近似为 $\Delta t=\beta\Delta\Theta/(2\pi)$ 的平移，Schwarzian 的 $Z(\beta)\propto\beta^{-3/2}\exp(2\pi^2C_{\rm Sch}/\beta)$ 给 (14.1)

$$
 \left|\frac{Z(\beta+i\Delta t)}{Z(\beta)}\right|^2
 =(1+x^2)^{-3/2}\exp\left[-C_v\frac{x^2}{1+x^2}\right],\qquad x=\Delta\Theta/(2\pi).
$$

这里的桥连向各自的纯化系统，而非 $L,R$ 之间。真正的控制比特相干性涉及 $\operatorname{Tr}(\rho_0U_B^\dagger U_A)$，其分解为钟与物质回波的乘积仍是假设。

## 与区域关系钟的对照

`Drafts/Gravitational sewing and relational time/relative-boundary-clock.md` 固定内壁 cut 后平移外壁，要求 $X_o\mathcal T=1$。这里固定的是同一边界的早期插入，时间 $t$ 已是给定的边界固有时；$-2\ln(n_A/n_B)$ 读出的是两次演化累积的相对相位。它没有构造与某一壁荷共轭的独立钟变量。

与 `regional-clock-transport.md` 可直接比较的是中间截面要传什么。对上述 $D$，常温区间长度 $l$ 的传输为

$$
 \binom{D}{\dot D}_{t+l}=\begin{pmatrix}\cosh kl&k^{-1}\sinh kl\\k\sinh kl&\cosh kl\end{pmatrix}\binom{D}{\dot D}_t.
$$

行列式为一。连续两段的矩阵按时间相乘；只把后一段的 $k_f$ 传下去，或在接点重设 $(D,\dot D)=(0,1)$，会删去决定晚期振幅的 $[D+\dot D/k_f]_{\rm close}/2$。这给了一个显式的时间分段例子：末态能量决定指数，不能决定系数。该 Wronskian 的保持本身不是引力预辛形式的拼接证明。

按 `Drafts/Sewing-compatible gravitational energy/formalism.md` 的约定，$(\Theta+\delta\ell_{\partial})|_{\mathcal B}=dc+\beta_{\mathcal B}$，$\Omega_\Sigma=\int_\Sigma\delta\Theta-\int_{\partial\Sigma}\delta c$。若在已选好的费米子极化中把边界配对写成 $\sum_a\delta\mathcal V_a\mathcal J_a/c_\Delta$，加上 $-\delta(ig\mathcal V_L\mathcal V_R)$ 后，(3.3) 使两项 $\delta\mathcal V$ 抵消，只余 $-i\mathcal V_L\mathcal V_R\delta g$。故固定驱动时这个物质配对的总辛通量为零，放开驱动则有 $-\delta(i\mathcal V_L\mathcal V_R)\wedge\delta g$；显式时间依赖的 Hamiltonian 功率仍为 $+\dot g O$。跨过程改变 $g(t)$ 不等于在同一固定源问题中作 proper gauge 变换。这里未施加两侧引力度量和外向响应的透明匹配，也没有从 (3.1) 导出含全部费米子边界项、端点和 corner 的区域生成元。双时插入的传输、两个物理边界的相互作用、人工空间界面的消去是三个不同的操作。
