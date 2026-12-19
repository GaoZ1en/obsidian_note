---
paper id: 2612.23180v1
title: 'Near-horizon linearized gravity and soft graviton theorem in $D>3$'
authors:
  - Kai-Yu Zhang
publication date: 2026-12-14T19:02:38Z
abstract: |-
  We study linearized gravity near the black hole and cosmological horizons of Schwarzschild--de Sitter spacetime in generic dimensions $D>3$. We derive the near-horizon solution space in Newman--Unti gauge and construct the phase space and supertranslation charges under suitable fall-off conditions. Using the gauge-invariant master equations, we reconstruct the radiative data in the same gauge and show that, unlike at null infinity, the fall-off conditions admitting gravitational news near horizons are independent of the spacetime dimension. We derive the leading soft graviton theorem from the supertranslation Ward identity. When expressed in the same normalized spherical-mode basis, the near-horizon and flat-space soft factors agree up to an overall factor in $D=4$ but differ in their frequency and angular dependence for $D>4$.
comments: "33 pages, 1 figure"
url: https://arxiv.org/abs/2612.23180v1
summary: "同一条视界边界条件既消去超平移荷平衡式中多余的散度，也使角向约束变量退出辛形式；保留两端的平均无迹度量扰动及记忆后，软荷生成完整的非齐次平移。"
tags: []
---

# 视界超平移的生成元与球谐模软引力子

在 Schwarzschild–de Sitter 静态区的任一未来视界上，令 $N_{AB}^{(0)}$ 为角向度量扰动的无迹部分，$\mathcal N_{AB}=\partial_vN_{AB}^{(0)}$。Zhang 得到的软荷是

$$
 Q_f^{\rm S}=\frac{H r_{\rm H}^{D-5}}2\int_{S^{D-2}}d\Omega_{D-2}\, fD^AD^B\Delta N_{AB},\qquad
 \Delta N_{AB}=\int_{-\infty}^{+\infty}dv\,\mathcal N_{AB}.
$$

这个荷只看见记忆的标量型分量，生成的却是两个端点**同时**平移。若在去掉常模的辐射空间上先求逆再代入这个荷，平移量只有正确结果的一半。另一方面，允许该平移的边界条件在每个实非零 Killing 频率上都容许任意正则引力主模；标量型主模到 $N_{AB}^{(0)}$ 的映射含一个模长为一的相位。两件事分别涉及严格零模与非零频率，不能由后者取极限代替前者。

[arXiv:2612.23180v1](https://arxiv.org/abs/2612.23180v1) · [HTML 全文](https://arxiv.org/html/2612.23180v1) · [PDF](https://arxiv.org/pdf/2612.23180v1)。下文式号用 HTML 的连续编号；PDF 按节编号，页码写作文件页／印刷页。记 $n=D-2\ge2$，$R=r_{\rm H}$，$d\Omega=d\Omega_n$，角标用单位球度量 $q_{AB}$ 升降，点表示 $\partial_v$。

## NU 规范下的特征数据

[§2，(1)–(42)](https://arxiv.org/html/2612.23180v1#S2)，PDF 4–10／3–9。取 $8\pi G_D=1$，$h=g-\bar g$ 是物理度量扰动。背景为

$$
 d\bar s^2=-Fdv^2+2Hdv\,dr+r^2q_{AB}dx^Adx^B,\qquad
 F=1-\frac M{r^{n-1}}-\frac{2\Lambda r^2}{n(n+1)},\qquad v=t+Hr_*,\quad r_*'=1/F.
$$

$M,\Lambda>0$，取两个正单根 $r_{\rm S}<r_{\rm dS}$。在较小根取 $H=+1$，较大根取 $H=-1$，静态区内 $H\rho>0$，$\rho=r-R$。由 $F(R)=0$，

$$
 F'(R)=2H\kappa=\frac{n-1}R-\frac{2\Lambda R}n,\qquad \kappa>0.
$$

过去视界取 $u=t-Hr_*$，交叉项换号。$\Lambda\to0$ 时留下黑洞视界，$M\to0$ 时留下宇宙学视界。重根不在所取范围内。

(7)–(12) 从固定 Einstein 背景上的 Pauli–Fierz 作用量出发。下式中 $h$ 无指标时是背景迹：

$$\begin{aligned}
 S_{\rm PF}+S_{\rm M}=\frac12\int d^Dx\sqrt{-\bar g}\,\bigg[&
 \frac14\bar\nabla_\rho h\bar\nabla^\rho h-\frac14\bar\nabla_\rho h_{\mu\nu}\bar\nabla^\rho h^{\mu\nu}
 +\frac12\bar\nabla_\rho h_{\mu\nu}\bar\nabla^\mu h^{\nu\rho}
 -\frac12\bar\nabla^\nu h\bar\nabla^\mu h_{\mu\nu}\\
 &+\frac{\Lambda}{n}\left(h_{\mu\nu}h^{\mu\nu}-\frac12h^2\right)-\frac12 h_{\mu\nu}T^{\rm m\,\mu\nu}\bigg].
\end{aligned}$$

体变分为 $\frac14\int\sqrt{-\bar g}(E^{\mu\nu}-T^{\rm m\,\mu\nu})\delta h_{\mu\nu}$，其中 $E_{\mu\nu}=-2\delta(G_{\mu\nu}+\Lambda g_{\mu\nu})$，故 $T^{\rm m}=-2T^{\rm usual}$。源固定且背景守恒；$\delta_\zeta h=\mathcal L_\zeta\bar g$ 使耦合项变化为边界项。取

$$
 h_{r\mu}=0,\qquad h_{vv}=C,\quad h_{vA}=U_A,\quad h_{AB}=N_{AB}+\frac1nq_{AB}T,\quad q^{AB}N_{AB}=0.
$$

$T$ 是角迹，$h=T/r^2$。另取 $T^{\rm m}_{r\mu}=0$，这不是 NU 规范对物质的推论。守恒方程的 $r$ 分量于是给出 $q^{AB}T^{\rm m}_{AB}=0$。各场在正则坐标中作 $\sum_{j\ge0}\rho^j(\cdot)^{(j)}$ 的近视界展开，以下逐阶关系不要求 Taylor 级数收敛。

由 $E_{rr}=r^{-1}\partial_r^2(T/r)=0$ 和 $E_{rA}=0$ 得

$$\begin{aligned}
 T&=T^{(0)}+\rho T^{(1)}+\rho^2\left(\frac{T^{(1)}}R-\frac{T^{(0)}}{R^2}\right),\\
 r^{n+2}\partial_r(U_A/r^2)&=R^n\left(U_A^{(1)}-\frac2R U_A^{(0)}\right)
 -H\int_R^r ds\,s^n\partial_s\left[\frac{D^BN_{AB}-(n-1)D_AT/n}{s^2}\right].
\end{aligned}$$

再积一次给 $U_A$。$E_{rv}$ 中的 $C$ 项为 $n\partial_r(r^{n-1}C)/(Hr^n)$，故只多出一个积分函数 $C^{(0)}$。角迹方程由 $\bar\nabla^\mu E_{\mu r}=0$ 自动满足。无迹角方程 (34) 中对 $N_{AB}^{(j+1)}$ 有贡献的项为

$$
 [\rho^j]\left\{\partial_r(F\partial_rN_{AB})+2H\partial_r\dot N_{AB}\right\}
 =2H(j+1)\big[\partial_v+(j+1)\kappa\big]N_{AB}^{(j+1)}+\text{低阶项}.
$$

其余项至多用到 $U_A^{(j+1)}$，这个系数在 $j\ge1$ 时已由上式的径向积分确定。$vA,vv$ 补充方程在 $\rho=0$ 演化 $U_A^{(1)},C^{(0)}$；若记 $J_{\mu\nu}=E_{\mu\nu}-T^{\rm m}_{\mu\nu}$，则 $\partial_r(r^nJ_{vA})=0$，$\partial_r(r^nJ_{vv})=-Hr^{n-2}D^AJ_{vA}$，不必逐阶再施加。由此自由函数是 $T^{(0)},T^{(1)},U_A^{(0)},N_{AB}^{(0)}$，另需在一个 cut 给出 $C^{(0)},U_A^{(1)},N_{AB}^{(j\ge1)}$ 的初值。这是局部特征展开，不是两条视界之间的全局散射解。

## 从 cut 荷到一条视界上的通量

[§3.1，(43)–(57)](https://arxiv.org/html/2612.23180v1#S3.SS1)，PDF 11–12／10–11，(3.1)–(3.15)。由 $\mathcal L_\zeta\bar g_{r\mu}=0$ 积分得

$$
 \zeta^v=\mathcal X,\qquad \zeta^r=\mathcal Z-\rho\dot{\mathcal X},\qquad
 \zeta^A=\mathcal W^A+\frac Hr D^A\mathcal X,
$$

三个积分函数仅依赖 $(v,x)$。未约化时 Barnich–Brandt 荷 $Q_\zeta=2HR^n\int d\Omega\,k^{vr}_\zeta$ 为

$$\begin{aligned}
 \frac{Q_\zeta}{HR^n}=\int d\Omega\,\bigg[&\frac{n\mathcal X}{2R}C^{(0)}+\mathcal W^A\left(\frac{U_A^{(0)}}R-\frac{U_A^{(1)}}2\right)-\frac H{2R}U_A^{(1)}D^A\mathcal X\\
 &+\frac{\mathcal Z}{2HR^3}(RT^{(1)}-T^{(0)})+
 \frac{T^{(0)}\dot{\mathcal X}-\mathcal X\dot T^{(0)}+\kappa\mathcal X T^{(0)}}{2HR^2}\bigg].
\end{aligned}$$

线性化的变换相互交换，但 $\delta_{\zeta_2}Q_{\zeta_1}$ 可以有场无关的中心项 (47)。例如只取 $\mathcal Z_2$ 时 $\delta_2C^{(0)}=2H(\partial_v-\kappa)\mathcal Z_2$，$\delta_2 T^{(0)}=2nR\mathcal Z_2$，$\delta_2U_A^{(0)}=HD_A\mathcal Z_2$；含 $\mathcal X_1\dot{\mathcal Z}_2,\kappa\mathcal X_1\mathcal Z_2$ 的项逐项抵消，留下 $R^{n-1}\int d\Omega\,\mathcal Z_2(n\dot{\mathcal X}_1-D_A\mathcal W_1^A)$。

取 $T=O(\rho^2)$，由径向解即 $T\equiv0$。令

$$
 0=\delta_\zeta T/(2r)=n(\mathcal Z-\rho\dot{\mathcal X})+rD_A\mathcal W^A+HD^2\mathcal X
$$

给出 $D_A\mathcal W^A=n\dot{\mathcal X}$，$\mathcal Z=-R\dot{\mathcal X}-HD^2\mathcal X/n$。纯超平移 $\mathcal X=f(x),\mathcal W=0$ 一般有**非零径向分量**。记 $D_{\langle A}D_{B\rangle}f=D_AD_Bf-q_{AB}D^2f/n$，则

$$\begin{aligned}
 \delta_fN_{AB}^{(0)}&=2HRD_{\langle A}D_{B\rangle}f,\qquad
 \delta_fC^{(0)}=\frac{2H\kappa}{n}D^2 f,\\
 \delta_fU_A^{(0)}&=-\frac1nD_AD^2 f,\qquad \delta_fU_A^{(1)}=-2H\kappa D_A f.
\end{aligned}$$

在 (45) 对 $D^Af$ 分部积分，

$$
 Q_f(v)=\frac{HR^{n-1}}2\int d\Omega\,f\left(n C^{(0)}+HD^AU_A^{(1)}\right),\qquad \delta_g Q_f=0
$$

对任意另一超平移 $g$ 成立，因 $n\delta_g C^{(0)}$ 与 $HD^A\delta_g U_A^{(1)}$ 抵消。

以下记 $B=C^{(1)}+(n-1)C^{(0)}/R$，$A=2H\kappa/R+4\Lambda/n=(n-1)/R^2+2\Lambda/n>0$。$B$ 是 $r^{n-1}C$ 的归一化径向导数。用 (39)、(41) 而不先消去 $C^{(1)}$，有

$$\begin{aligned}
 n\dot C^{(0)}&=\frac HR\left[D^2C^{(0)}+2(\kappa-\partial_v)D^AU_A^{(0)}-R^2 T_{vv}^{\rm m(0)}\right],\\
 H\dot U_A^{(1)}&= T_{vA}^{\rm m(0)}+HD_A\left(B-\frac{C^{(0)}}R\right)+\frac{2H}R\dot U_A^{(0)}
 -\left(\frac{4H\kappa}R+\frac{4\Lambda}n-\frac{n-1}{R^2}\right)U_A^{(0)}\\
 &\quad+\frac1{R^2}\left(D^B\mathcal N_{AB}-D^2U_A^{(0)}+D_AD^BU_B^{(0)}\right).
\end{aligned}$$

对第二式取散度加第一式，$D^2 C^{(0)}$ 和 $D^A\dot U_A^{(0)}$ 消去。单位球上 $D^AD^2U_A=(D^2+n-1)D^AU_A$，故

$$
 \partial_v\left(n C^{(0)}+HD^AU_A^{(1)}\right)=
 \frac1{R^2}D^AD^B\mathcal N_{AB}+D^AT_{vA}^{\rm m(0)}-HR T_{vv}^{\rm m(0)}
 +D^A(H D_A B-AU_A^{(0)}).
$$

作者施加的是整个向量为零，强于只要求散度为零：

$$
 \boxed{H D_A B=A U_A^{(0)}.} \tag{52}
$$

因为 $F''(R)+(n-1)F'(R)/R=-A$，纯超平移下 $\delta_f B=A\mathcal Z$，$\delta_f U_A^{(0)}=HD_A\mathcal Z$，故 (52) 对所有 $f$ 保持。设未来远端 $Q_f(+\infty)=0$，$v\to-\infty$ 对应分岔球 $\mathcal B$，则

$$\begin{aligned}
 -Q_f|_{\mathcal B}&=Q_f^{\rm S}+Q_f^{\rm H},\\
 Q_f^{\rm S}&=\frac{HR^{n-3}}2\int_{\mathcal H^+}dv\,d\Omega\, fD^AD^B\mathcal N_{AB},\\
 Q_f^{\rm H}&=-\frac{R^n}2\int_{\mathcal H^+}dv\,d\Omega\, f\left(T_{vv}^{\rm m(0)}-\frac HR D^AT_{vA}^{\rm m(0)}\right).
\end{aligned}$$

若不固定远端，左边是两 cut 的荷差。线性化引力方程只给出线性 news 项和外源项，这里没有二阶引力能流。

## 角向约束变量和端点辛对

[§3.2，(58)–(71)](https://arxiv.org/html/2612.23180v1#S3.SS2)，PDF 13–14／12–13，(3.16)–(3.29)。在 $h=\delta h=0$ 的无迹扇区，Pauli–Fierz 作用量的一阶导数项分部积分给出

$$\begin{aligned}
 \Theta^\mu&=-\tfrac14\bar\nabla^\mu h^{\alpha\beta}\delta h_{\alpha\beta}+\tfrac12\bar\nabla^\alpha h^{\beta\mu}\delta h_{\alpha\beta},\\
 \Theta^r|_{R}&=-\frac H{4R^4}\mathcal N^{AB}\delta N_{AB}^{(0)}+\frac H{2R^4}D^AU^{B(0)}\delta N_{AB}^{(0)}
 +\frac1{2R^2}\left(U^{A(1)}-\frac2R U^{A(0)}\right)\delta U_A^{(0)}.
\end{aligned}$$

从静态区向外，黑洞侧朝减小的 $r$，宇宙学侧朝增大的 $r$，故取 $-HR^n\int dv\,d\Omega\,\delta\Theta^r$。球上分部积分得到

$$
 \Omega_{\mathcal H^+}=\frac{R^{n-4}}4\int dv\,d\Omega\bigg[
 \delta\mathcal N^{AB}\wedge\delta N_{AB}^{(0)}-2\delta\left(HR^2U^{A(1)}+D_BN^{AB(0)}\right)\wedge\delta U_A^{(0)}\bigg].
$$

写 $U_A^{(0)}=D_A\chi$，$\chi=HB/A$。由 $E_{rv}|_R=0$ 即 (32) 在 $T=0$ 的限制，

$$
 D_A\left(HR^2U^{A(1)}+D_BN^{AB(0)}\right)=-nR^3B-2H(n-1)R D^2\chi.
$$

于是第二项的球积分为

$$
 -2H\int d\Omega\,\big[nR^3 A\delta\chi+2(n-1)R D^2\delta\chi\big]\wedge\delta\chi=0.
$$

其中第二个零用到了闭球上 $D^2$ 的自伴性。仅消掉荷平衡式中的散度，不能排除 $U_A^{(0)}$ 的横向部分。用同一个 (52) 才有

$$
 \Omega^{\rm rad}_{\mathcal H^+}=\frac{R^{n-4}}4\int dv\,d\Omega\,\delta\dot N^{AB(0)}\wedge\delta N_{AB}^{(0)}. \tag{64}
$$

对端点变分为零的非零模，分部积分把两项合为 $R^{n-4}\int\delta_1\dot N^{AB(0)}\delta_2N_{AB}^{(0)}/2$。因此 (65) 的局部逆核为

$$
 \{\mathcal N_{AB}(v,x),N^{(0)}_{CD}(v',y)\}_{\rm rad}
 =-2R^{4-n}\left(q_{A(C}q_{D)B}-\frac1n q_{AB}q_{CD}\right)\delta(v-v')\delta_n(x,y).
$$

形式上代入 $Q_f^{\rm S}$ 只得 $HRD_{\langle A}D_{B\rangle}f$。实际上固定两端时 $\delta\int dv\,\mathcal N=0$；$Q_f^{\rm S}$ 的生成方向恰好不在求逆时的空间中。改取两端有有限极限、news 可积且变分容许端值变化的数据，令

$$
 N^{\rm av}=\tfrac12(N_++N_-),\quad \Delta N=N_+-N_-,\quad
 \bar N=N^{(0)}-N^{\rm av},\qquad \bar N(\pm\infty)=\pm\tfrac12\Delta N.
$$

把分解直接代回 (64)，不作时间分部积分：

$$
 \Omega^{\rm ext}_{\mathcal H^+}=\frac{R^{n-4}}4\left[
 \int dv\,d\Omega\,\delta\mathcal N^{AB}\wedge\delta\bar N_{AB}
 +\int d\Omega\,\delta\Delta N^{AB}\wedge\delta N^{\rm av}_{AB}\right]. \tag{68}
$$

这里 $\Delta N$ 仍是 $\bar N$ 的端点差。$\delta_f\bar N=\delta_f\Delta N=0$，$\delta_f N^{\rm av}_{AB}=2HRD_{\langle A}D_{B\rangle}f$。收缩第二项，

$$
 \Omega^{\rm ext}_{\mathcal H^+}(\delta,\delta_f)=\frac{HR^{n-3}}2\int d\Omega\,\delta\Delta N^{AB}D_AD_B f=\delta Q_f^{\rm S}.
$$

因而整个生成元来自端点配对，不能在完整的 (64) 上把同一项再加一次。

### 与有限区域的变分问题对照

按 Harlow–Wu 约定，$\delta L=E\delta h+d\Theta$，$(\Theta+\delta\ell)|_{\mathcal H}=dc+\beta$，$\Omega_\Sigma=\int_\Sigma\delta\Theta-\int_{\partial\Sigma}\delta c$，$\delta H_\xi=\Omega_\Sigma(\delta,\delta_\xi)$。上面的 (70) 与这个收缩顺序相同。对定向为 $\Sigma_2-\Sigma_1+\mathcal H$ 的区域，在其余边界无通量时，$\Omega_{\Sigma_2}-\Omega_{\Sigma_1}=-\int_{\mathcal H}\delta\beta$。原文 (60) 是 **Pauli–Fierz 体辛流穿过背景视界的量**。在该作用量代表下，若无额外 cut 曲率，它就是右边带负号前的通量。举例，固定外源取真空线性解，直接以 $(h,\mathcal L_{\partial_v}h)$ 配对可得一个有限段上的标尺：

$$
 \Omega_{\mathcal H[v_1,v_2]}(h,\partial_vh)=
 \frac{R^{n-4}}2\int_{v_1}^{v_2}dv\,d\Omega\,\mathcal N^{AB}\mathcal N_{AB}
 -\frac{R^{n-4}}4\left[\int d\Omega\,N^{AB(0)}\mathcal N_{AB}\right]_{v_1}^{v_2}.
$$

这是由 (64) 推出的二次通量，和线性的 $Q_1$ 不同。端点平稳时第二项消失。原文没有为可动 null 边界指定完整 Einstein 作用量的 $\ell,c$ 及嵌入变分；特别是 $\delta g^{rr}|_R=-C^{(0)}$，固定 $r=R$ 未必仍是扰动度量的零超曲面。把 (68) 解释为有限区域的独立 corner 自由度，或把 (50) 解释为固定边界的可积 Hamiltonian，都还需要相应的变分问题。(68) 的端点项来自辐射历史的分解，不是某个标量 joint 作用量的二次外微分。

## 硬荷所用的源

[附录 A，(129)–(136)](https://arxiv.org/html/2612.23180v1#A1)，PDF 23–24／22–23；[§3.2，(72)–(79)](https://arxiv.org/html/2612.23180v1#S3.E72)，PDF 14–15／13–14。作者从守恒的 $\widetilde T^{\rm m}$ 减去另一个对称守恒张量 $\Upsilon$，取 $\Upsilon_{r\mu}=\widetilde T^{\rm m}_{r\mu}$，其角迹也由守恒固定为原角迹。等价地，直接给修改后的 $T^{\rm m}$ 任意无迹 $T^{\rm m}_{AB}$，由其余两个守恒方程积分，

$$\begin{aligned}
 r^n T^{\rm m}_{vA}&=R^n T^{\rm m(0)}_{vA}-H\int_R^r ds\,s^{n-2}D^BT^{\rm m}_{BA},\\
 r^n T^{\rm m}_{vv}&=R^n T^{\rm m(0)}_{vv}-H\int_R^r ds\,s^{n-2}D^AT^{\rm m}_{vA}.
\end{aligned}$$

两个积分函数可选为 $T^{\rm m(0)}_{vA}=0$、$T^{\rm m(0)}_{vv}=\widetilde T^{\rm m(0)}_{vv}$。这保留视界能量密度，但一般改变非恒定 $f$ 的荷：原 (56) 的角动量通量项分部积分为 $-HR^{n-1}\int dv\,d\Omega\,D^Af\,T^{\rm m(0)}_{vA}/2$。局部守恒足以实现上述选择，不保证它与任意原物质理论的耦合等价。

对自由无质量复标量，$S_\phi=-\int\sqrt{-\bar g}\,\bar\nabla_\mu\phi^*\bar\nabla^\mu\phi$。下式 $\phi$ 表示视界值 $\phi^{(0)}$。由 $\bar g_{vv}|_R=0$ 和源归一化，$T_{vv}^{\rm m(0)}=-4|\dot\phi|^2$，于是

$$\begin{aligned}
 Q_f^{\rm H}&=2R^n\int dv\,d\Omega\, f|\dot\phi|^2,\\
 \Omega^\phi&=R^n\int dv\,d\Omega\left(\delta\dot\phi^*\wedge\delta\phi+\delta\dot\phi\wedge\delta\phi^*\right),\\
 \Omega^\phi(\delta,f\partial_v)&=\delta Q_f^{\rm H}-R^n\left[\int d\Omega\, f(\dot\phi^*\delta\phi+\dot\phi\delta\phi^*)\right]_{-\infty}^{+\infty}.
\end{aligned}$$

端点衰减使末项消失，故 $\{\phi,Q_f^{\rm H}\}=f\dot\phi$。这是由自由物质辛形式得到的硬扇区；前面 $S_{\rm M}$ 的变分则把 $T^{\rm m}$ 固定。文中没有从一个包含上述源修改的相互作用作用量同时导出两个扇区。

## 从主方程重建 NU 数据

[§4，(80)–(100)](https://arxiv.org/html/2612.23180v1#S4)，PDF 15–18／14–17；[附录 B，(137)–(150)](https://arxiv.org/html/2612.23180v1#A2)，PDF 24–26／23–25。以下是真空辐射模，$\ell\ge2$。对一个实正交归一球谐模，写

$$\begin{aligned}
 K=k_S^2&=\ell(\ell+n-1),\quad k_V^2=K-1,\quad k_T^2=K-2,\quad m_S=K-n,\quad m_V=k_V^2-(n-1),\\
 U_A&=U_SD_AY+U_VV_A,\\
 N_{AB}&=N_SD_{\langle A}D_{B\rangle}Y+2N_VD_{(A}V_{B)}+N_T\mathbb T_{AB}.
\end{aligned}$$

$V_A$ 横向，$\mathbb T_{AB}$ 横向无迹且只在 $n>2$ 存在。由 $[D^B,D_A]D_BY=(n-1)D_AY$，

$$\begin{aligned}
 D^BD_{\langle A}D_{B\rangle}Y&=-\frac{n-1}n m_SD_AY,\quad
 D^AD^BD_{\langle A}D_{B\rangle}Y=b_\ell Y,\quad b_\ell=\frac{n-1}n Km_S,\\
 2D^BD_{(A}V_{B)}&=-m_VV_A.
\end{aligned}$$

两次分部积分给 $\|D_{\langle A}D_{B\rangle}Y\|^2=b_\ell$，一次分部积分给 $\|2D_{(A}V_{B)}\|^2=2m_V$。因此单位张量谐函数为

$$
 \mathcal Y^S_{AB}=\frac1{\sqrt{b_\ell}}D_{\langle A}D_{B\rangle}Y,\quad
 \mathcal Y^V_{AB}=\sqrt{\frac2{m_V}}D_{(A}V_{B)},\quad \mathcal Y^T_{AB}=\mathbb T_{AB}.
$$

仅 $D^AD^B\mathcal Y^S_{AB}=\sqrt{b_\ell}Y$ 非零。这里的标量型指引力子的球谐表示，与硬物质取复标量无关。

取附录 B 的 Kodama–Ishibashi 主方程为输入，轨道度量为 $g_{ab}dx^adx^b=-Fdv^2+2Hdv\,dr$，$a,b=v,r$，

$$
 2H\partial_v\partial_r\Phi_I+\partial_r(F\partial_r\Phi_I)-\mathcal V_I\Phi_I=0,\quad I=S,V,T.
$$

令 $L=K+n(rF'/2-F)=m_S+n(n+1)M/(2r^{n-1})$，$\alpha_S=n/(2r)-L'/L$。按 (144)–(146)，

$$\begin{aligned}
 \mathcal V_S&=\frac{2K}{r^2}\left(1-\frac{r\alpha_S}n\right)+\frac{n-1}r\left(\frac{nF}r-F'-2F\alpha_S\right)+F(\alpha_S'+\alpha_S^2)+F'\alpha_S,\\
 \mathcal V_V&=\frac{m_V}{r^2}+\frac{n(n+2)F}{4r^2}-\frac{nF'}{2r},\qquad
 \mathcal V_T=\frac K{r^2}+\frac{n(n-2)F}{4r^2}+\frac{nF'}{2r}.
\end{aligned}$$

$L>0$，三个势在 $R>0$ 正则。$\Phi_I=\Phi_I^{(0)}+\rho\Phi_I^{(1)}+\cdots$ 给 $(\partial_v+\kappa)\Phi_I^{(1)}=H\mathcal V_I(R)\Phi_I^{(0)}/2$。对 $e^{-i\omega v}\mathcal R^I_{\omega\ell}$，指标方程为 $2Hs(\kappa s-i\omega)=0$；取正则支 $s=0$ 并归一化 $\mathcal R(R)=1$，得到

$$
 \mathcal R^I_{\omega\ell}=1+\frac{\mathcal V_I(R)}{2H(\kappa-i\omega)}\rho+O(\rho^2).
$$

在 Regge–Wheeler 规范，标量型扰动为 $h_{ab}=G_{ab}Y$，$h_{aA}=0$，$h_{AB}=2r^2P_Sq_{AB}Y$。记 $W=r^{n/2}L\Phi_S$，(148) 给

$$\begin{aligned}
 P_S&=\frac{2L-nrF'}{4n r^{n/2}}\Phi_S+\frac{(H\partial_v+F\partial_r)W}{2r^{n-1}L},\\
 G_{ab}&=\frac{r^{2-n}}L\left(\nabla_a\nabla_b-\tfrac12g_{ab}\nabla^2\right)W-(n-2)g_{ab}P_S.
\end{aligned}$$

加 $\mathcal L_\xi\bar g$，其中 $\xi^a=\xi_S^aY$，$\xi^A=\xi_SD^AY+\xi_VV^A$。标量部分的 NU 条件依次是

$$
 \partial_r\xi_S^v=-\frac H2G_{rr},\quad
 \partial_r\xi_S^r=-HG_{vr}+HF\partial_r\xi_S^v-\dot\xi_S^v,\quad
 \partial_r\xi_S=-\frac H{r^2}\xi_S^v.
$$

因 $G_{rr}=r^{2-n}W''/L$、$N_S=2r^2\xi_S$，取 $\xi|_R=0$ 的特解并交换两重积分次序，得到 (92) 的第一式。向量部分由 $h^{\rm RW}_{rA}=-H\partial_r(r^{n/2}\Phi_V)V_A/(m_Vr^{n-2})$ 消去 $rA$ 分量，张量部分无须变换：

$$\begin{aligned}
 \frac{N_S}{r^2}&=\int_R^r ds\left(\frac1s-\frac1r\right)\frac{s^{2-n}}{L(s)}\partial_s^2(s^{n/2}L\Phi_S),\\
 \frac{N_V}{r^2}&=\frac H{m_V}\int_R^r\frac{ds}{s^n}\partial_s(s^{n/2}\Phi_V),\qquad \frac{N_T}{r^2}=r^{-n/2}\Phi_T.
\end{aligned}$$

$R>0$ 时即便 $n$ 为奇数，这些幂也有整数阶 $\rho$ 展开。这个特解的 $N_S^{(0)},N_V^{(0)}$ 都为零，尚须加回剩余变换才能讨论 (52) 下的辐射。与此对照，$\Lambda=0$、$z=1/r\to0$ 时改用推迟时间 $u$，主方程变成

$$
 2\partial_u\partial_z\Phi_I+\partial_z(Fz^2\partial_z\Phi_I)-\frac{\mathcal V_I}{z^2}\Phi_I=0,
 \qquad \left.\frac{\mathcal V_I}{z^2}\right|_0=K+\frac{n(n-2)}4.
$$

若 $\Phi_I=\Phi_I^\infty(u)+O(z)$，令 $p=n/2>1$，标量积分中 $G_{rr}\sim p(p-1)r^{-p}\Phi_S^\infty$。由 $\partial_r[r^2\partial_r(N_S/r^2)]=G_{rr}$，去掉齐次项 $1,1/r$ 后恰得 $N_S/r^2\sim r^{-p}\Phi_S^\infty$。向量积分取推迟坐标的交叉项符号 $-1$ 得 $r^{-p}\Phi_V^\infty/m_V$，张量项已显式给出。故奇数 $D$ 时若强制角向相对扰动仅有整数次 $z$，会删掉首阶辐射。$n=2$ 的标量首项系数 $p(p-1)$ 为零，$1/r$ 本身是齐次项，原文在 (100) 后另要求渐近规范固定，不能由该除法得到。

### 非零频率下 (52) 给出的相位

[§5.1，(101)–(109)](https://arxiv.org/html/2612.23180v1#S5.SS1)，PDF 19–20／18–19，(5.1)–(5.9)。下面用视界约束独立消去 $U_S^{(1)}$，求出 (106)。令 $S=N_S^{(0)}$、$Z=R^{2-n/2}\Phi_S^{(0)}$，$U=U_S^{(0)}$；$C_S^{(0)}$、$B_S$ 是 $C^{(0)}$、$B$ 的球谐系数。由上面的 $P_S,G_{ab}$ 在 $R$ 的值，使用 $\Gamma^v_{vv}=\kappa$、$\Gamma^r_{vv}=0$，

$$
 P_S|_R=\frac1{2R^2}\left(\frac K n+HR\partial_v\right)Z,\qquad G_{vv}|_R=(\partial_v-\kappa)\partial_v Z.
$$

由 $T_S=2nr^2P_S+2nr\xi_S^r-2Kr^2\xi_S$，两条无迹条件固定

$$
 \xi_S^r|_R=\frac K{2nR}(S-Z)-\frac H2\dot Z,\qquad
 (HK-nR\partial_v)\xi_S^v|_R=n(\xi_S^r+HRG_{vr}-R^2\partial_rP_S)|_R.
$$

第二式在实频率下可解。第一式代入 $U=\dot S/2+H\xi_S^r|_R$ 和 $C_S^{(0)}=G_{vv}|_R+2H(\partial_v-\kappa)\xi_S^r|_R$ 得

$$
 U=\tfrac12\left(\partial_v+\frac{HK}{nR}\right)(S-Z),\qquad
 nC_S^{(0)}=\frac{HK}R(\partial_v-\kappa)(S-Z).
$$

在满足 (52) 的真空模上，$B_S=HAU$，(51) 只在非零频率上可直接消掉 $\partial_v$；结合 (62) 得

$$\begin{aligned}
 nC_S^{(0)}-HKU_S^{(1)}&=\frac{b_\ell}{R^2}S,\\
 -HKR^2 U_S^{(1)}+b_\ell S&=-nR^3HAU+2H(n-1)RKU,\\
 nC_S^{(0)}-H\left(nRA-\frac{2(n-1)K}R\right)U&=\frac{2b_\ell}{R^2}S.
\end{aligned}$$

代回并用 $H\kappa/R+A/2=(n-1)/R^2$，左边化为 $[Hn(2K-R^2 A)\partial_v/(2R)+b_\ell/R^2](S-Z)$，于是

$$
 \boxed{ S=\frac{iH\omega-\gamma_\ell}{iH\omega+\gamma_\ell}Z,\qquad
 \gamma_\ell=\frac{2b_\ell}{nR(2K-R^2A)}. } \tag{106–107}
$$

这里也可反向检验充分性：不先置 $B_S=HAU$，(51) 在右边多出 $-K(HB_S-AU)$，而 (62) 中保留 $B_S$。消去 $U_S^{(1)}$ 后与上式所用第三行的差正比于 $(nR-HK/\partial_v)(B_S-HAU)$，在 $\partial_v=-i\omega$、$\omega\in\mathbb R\setminus\{0\}$ 时，乘子 $nR-iHK/\omega$ 非零。由 $M\ge0$、$F(R)=0$ 知 $R^2A\le2n$，$K\ge2(n+1)$，故 $\gamma_\ell>0$，相位无实频极点。

横向部分 (52) 要求 $U_V^{(0)}=0$。由 (90) 得 $\partial_vN_V^{(0)}=-H\partial_v(R^{n/2}\Phi_V^{(0)})/(m_VR^{n-2})$，故

$$
 N_V^{(0)}=-\frac H{m_V}R^{2-n/2}\Phi_V^{(0)},\qquad N_T^{(0)}=R^{2-n/2}\Phi_T^{(0)}.
$$

因此局部正则、实非零频率的三个扇区均未被这些条件截掉；标量与向量推导中被除掉的 $\partial_v$ 则不能用来确定端点常模。

## 软极限的归一化和 Ward 恒等式

[§5.1–5.2，(110)–(128)](https://arxiv.org/html/2612.23180v1#S5.E110)，PDF 20–22／19–21。以 $\sigma=m,p,j$ 分别标记标量、向量、张量简并度。取实球谐基，若 $\mathcal A^I$ 是主场正频系数，角向度量的辐射部分为

$$\begin{aligned}
 N_{AB}^{(0)}&=R^{2-n/2}\int_0^\infty d\omega\sum_{I,\ell\ge2,\sigma}a^I_{\omega\ell\sigma}\mathcal Y_{AB}^{I,\ell\sigma}e^{-i\omega v}+\mathrm{c.c.},\\
 a^S&=\sqrt{b_\ell}\frac{iH\omega-\gamma_\ell}{iH\omega+\gamma_\ell}\mathcal A^S,\qquad
 a^V=-H\sqrt{2/m_V}\,\mathcal A^V,\qquad a^T=\mathcal A^T.
\end{aligned}$$

代回 (64)，$R^{n-4}R^{4-n}=1$。两个混频项各给 $2\pi i\omega\delta a^*\wedge\delta a$，等号频率由 $\delta(\omega-\omega')$ 固定；严格正频波包无 $\delta(\omega+\omega')$ 支持。因此

$$
 \Omega^{\rm rad}=i\pi\sum_{I,\ell,\sigma}\int_0^\infty d\omega\,\omega\,\delta a^{I*}_{\omega\ell\sigma}\wedge\delta a^I_{\omega\ell\sigma},\qquad
 [\hat a^I_{\omega\ell\sigma},\hat a^{J\dagger}_{\omega'\ell'\sigma'}]=\frac{\delta^{IJ}\delta_{\ell\ell'}\delta_{\sigma\sigma'}\delta(\omega-\omega')}{\pi\omega}.
$$

相对于正 Killing 频率真空，单粒子态为 $\sqrt{\pi\omega}\,\hat a^\dagger|0\rangle$。软定理写的是 $\hat a$ 插入，不是再乘上单粒子归一化的插入。

令 $f_{\ell m}=\int d\Omega\,fY_{\ell m}$。在 $[-T,T]$ 上先积分 news，再取 $T\to\infty$；对零点有单侧极限并在高频充分衰减的测试振幅，

$$
 \lim_{T\to\infty}\int_0^\infty d\omega\,\frac{2\sin(\omega T)}\omega g(\omega)=\pi g(0^+).
$$

因此在容许该软极限的矩阵元中，取 $g=\omega(a^S-a^{S\dagger})$，得到

$$
 \hat Q_f^{\rm S,out}=-\frac{i\pi H}2R^{(D-4)/2}\sum_{\ell\ge2,m}f_{\ell m}\sqrt{b_\ell}\lim_{\omega\to0^+}\omega(\hat a^{S,\rm out}_{\omega\ell m}-\hat a^{S,\rm out\dagger}_{\omega\ell m}). \tag{120}
$$

过去视界以 $u,-H$ 代替 $v,H$，取 $Q_f|_{u\to-\infty}=0$，故 in 荷的系数为 $+i\pi H R^{(D-4)/2}/2$。这里用零频极限表示 $\Delta N$；仅由正频 Fock 对易关系不能保证该极限作为普通算符存在。

对角位置和 Killing 能量确定的硬粒子，$f\partial_v$ 在频率 $E$ 模上给 $-iEf(x)$，取真空硬荷为零即得 (122) 的本征值 $\sum_i E_i f(x_i)$。写 $\eta_i=+1$ 为出射、$-1$ 为入射，$\mathcal M=\langle{\rm out}|\mathcal S|{\rm in}\rangle$。作者假设在选定视界的过去与未来支之间散射，**另一视界无荷通量、分岔球上荷匹配、散射算符保持同一个 $f$ 的超平移**。于是

$$
 \langle{\rm out}|(\hat Q_f^{\rm S,out}\mathcal S-\mathcal S\hat Q_f^{\rm S,in})|{\rm in}\rangle
 =-\sum_i\eta_i E_i f(x_i)\mathcal M.
$$

取 $f=Y_{\ell m}$，外态不带额外软量子，出态左侧的产生算符和入态右侧的湮灭算符不贡献。用 [式 (125)](https://arxiv.org/html/2612.23180v1#S5.E125) 的次序，

$$\begin{aligned}
 &\lim_{\omega\to0^+}\omega\langle{\rm out}|(\hat a^{S,\rm out}_{\omega\ell m}\mathcal S-\mathcal S\hat a^{S,\rm in\dagger}_{\omega\ell m})|{\rm in}\rangle\\
 &\qquad=-\frac{2iH}{\pi R^{(D-4)/2}\sqrt{b_\ell}}\sum_i\eta_i E_iY_{\ell m}(x_i)\mathcal M,\qquad \ell\ge2.
\end{aligned}$$

$\ell=0,1$ 的无迹 Hessian 为零，故若没有额外边界荷，Ward 恒等式要求 $\sum_i\eta_i E_i=\sum_i\eta_i E_iY_{1m}(x_i)=0$（非零振幅）。这时将上式乘 $\sqrt{b_\ell}Y_{\ell m}(x)$ 求和，核

$$
 \delta_n(x,y)-\frac{1+(n+1)\hat x\cdot\hat y}{\operatorname{vol}(S^n)}
$$

的减项才可丢掉，得到 (128) 的角向点源。偶极条件来自所假定的荷匹配，不是 SdS 的空间平移守恒律。若另一视界也交换荷，单支 Ward 恒等式右边还须计入该通量。

## 同一辐射模归一化下的平直时空结果

[附录 C，(151)–(175)](https://arxiv.org/html/2612.23180v1#A3)，PDF 26–29／25–28。平直时空取 $h_{0\mu}=0$、$\partial^ih_{ij}=h^i{}_i=0$，平面波展开用 $2\,d^{D-1}\mathbf q/[(2\pi)^{D-1}2\omega]$。将极化拉回动量球 $e_{AB}^{(\lambda)}=\partial_A\hat q^i\partial_B\hat q^j\epsilon_{ij}^{(\lambda)}$，其完备关系正是 (65) 中的无迹投影。固定 $\omega$ 作酉变换

$$
 \alpha^I_{\omega\ell\sigma}=\sum_\lambda\int d\Omega\,\mathcal Y^{AB,I,\ell\sigma}e_{AB}^{(\lambda)}\alpha_\lambda(\omega,x).
$$

$\delta^{D-1}(\mathbf q-\mathbf q')=\omega^{-n}\delta(\omega-\omega')\delta_n(x,x')$，故 $[\alpha^I,\alpha^{J\dagger}]$ 的系数为 $2(2\pi)^{D-1}\omega^{3-D}$。仅作角向变换还没有 (116) 的归一化。

在 $t=u+r$，$\mathbf X=r\hat x$，$h_{AB}$ 的角积分相位为 $\omega r(\hat q\cdot\hat x-1)$。对支撑避开零频的波包，先取 $r\to\infty$，反向驻点含 $e^{-2i\omega r}$，正向驻点的 Gaussian 积分给 $(2\pi/\omega r)^{n/2}e^{-i\pi n/4}$。乘上 $r^2\omega^{D-3}/(2\pi)^{D-1}$，分离 $r^{2-n/2}$ 后有

$$
 \mathcal B^{I,\rm out/in}=\frac{e^{\mp i\pi n/4}}{(2\pi)^{D/2}}\omega^{(D-4)/2}\alpha^{I,\rm out/in},\qquad
 \frac{\omega^{D-4}}{(2\pi)^D}2(2\pi)^{D-1}\omega^{3-D}=\frac1{\pi\omega}.
$$

入射方向作对径匹配，所以 $\mathcal B^{\rm in\dagger}$ 和 $\mathcal B^{\rm out}$ 携带相同相位。原平面波定理的 $\omega\alpha$ 变为 $\omega^{(6-D)/2}\mathcal B$，并非动量空间的 Weinberg 极点改变。这一比较先提取 null infinity 的辐射系数，再作软极限，不要求上述驻相展开在 $\omega r\lesssim1$ 一致成立。

对无质量硬粒子 $p=E(1,\hat y)$，$q=\omega(1,\hat x)$，令 $z=\hat x\cdot\hat y$。以附录 (170) 的 crossed Weinberg 公式为输入，单粒子极化求和给

$$
 \sum_\lambda e_{AB}^{(\lambda)}\frac{\omega p^ip^j\epsilon^{(\lambda)*}_{ij}}{p\cdot q}
 =-E\frac{D_{\langle A}zD_{B\rangle}z}{1-z}
 =-E D_{\langle A}D_{B\rangle}[(1-z)\log(1-z)].
$$

第二步用 $D_AD_Bz=-q_{AB}z$ 和 $[(1-z)\log(1-z)]''=1/(1-z)$。投影到 $\mathcal Y^S$ 后分部积分两次，得到 $-E\sqrt{b_\ell}$ 乘标量核的球谐矩。用 (173) 的 Funk–Hecke 公式，先合并分母的 Gamma 函数，

$$
 \int d\Omega_x\,Y_{\ell m}(x)(1-z)^s=\operatorname{vol}(S^n)
 \frac{2^s\Gamma(n)\Gamma(s+n/2)}{\Gamma(n/2)\Gamma(s+n+\ell)}(-s)_\ell\,Y_{\ell m}(y).
$$

$\ell\ge2$ 时 $(-s)_\ell=(-s)(1-s)\cdots(\ell-1-s)$ 在 $s=1$ 消失，导数为 $\Gamma(\ell-1)$。所以对数核的系数为 $\operatorname{vol}(S^n)\Gamma(n+1)\Gamma(\ell-1)/\Gamma(\ell+n+1)$。乘 (170) 的因子 $2$ 和出射模系数，使用 Gamma 倍角公式，即得 [式 (175)，PDF (C.25)](https://arxiv.org/html/2612.23180v1#A3.E175)：

$$\begin{aligned}
 &\lim_{\omega\to0^+}\omega^{(6-D)/2}\langle{\rm out}|(\mathcal B^{S,\rm out}_{\omega\ell m}\mathcal S_{\rm M}-\mathcal S_{\rm M}\mathcal B^{S,\rm in\dagger}_{\omega\ell m})|{\rm in}\rangle\\
 &\quad=-\frac{2^{D/2}e^{-i\pi(D-2)/4}\Gamma(D/2)}{\pi}\,
 \frac{\sqrt{b_\ell}\Gamma(\ell-1)}{\Gamma(\ell+D-1)}\sum_i\eta_i E_iY_{\ell m}(x_i)\mathcal M_{\rm M}.
\end{aligned}$$

在 $D=4$，$2b_\ell=(\ell-1)\ell(\ell+1)(\ell+2)=\Gamma(\ell+3)/\Gamma(\ell-1)$，平直时空系数为 $2i/(\pi\sqrt{b_\ell})$，视界系数为 $-2iH/(\pi\sqrt{b_\ell})$。在 $D>4$，视界荷通过双散度的逆给出 $b_\ell^{-1/2}\sim\ell^{-2}$，而平直时空还要投影传播方向核，给出 $\sqrt{b_\ell}\Gamma(\ell-1)/\Gamma(\ell+D-1)\sim\ell^{2-D}$。这两种角依赖的差别在对易关系已经对齐后仍然存在。该比较没有把两种散射算符等同，也不从局部视界主方程推导全局散射对称性。
