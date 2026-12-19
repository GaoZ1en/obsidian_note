---
paper id: 2612.22356v1
title: "Scalar and Spinor Realizations of Conformal Krylov Dynamics in AdS$_2$"
authors:
  - Mohsen Alishahiha
  - Souvik Banerjee
publication date: 2026-12-14T14:34:50Z
abstract: |-
  A free scalar and a free neutral spinor on fixed AdS$_2$ have different responses, yet once each is converted to its thermal midpoint form, we show, both give exactly the same normalized spectral measure. This fixes the same Krylov chain for the two fields at every common conformal weight. We then build explicit unitary maps from the operator Krylov space to the abstract chain and from the chain to the global bulk modes. Under these maps, Krylov evolution becomes an AdS$_2$ boost and Krylov depth becomes the excess global energy, giving a complete operator-chain-bulk realization for both fields within the free-probe setting. The shared chain does not, however, fix where the excitation sits. On a common global-time slice the spinor has heavier tails and larger radial quantiles, and at the Breitenlohner-Freedman/massless point its mean radius diverges while the scalar's stays finite. The Noether charge that governs complexity growth reinforces this: its integrated value is the same for both fields, but its local profile reverses the norm ordering, and the spinor's charge-weighted mean radius remains finite at every weight. Shared Krylov dynamics, and even shared complexity growth, leave bulk localization undetermined.
comments: "16 pages + Appendices, 2 figures"
url: https://arxiv.org/abs/2612.22356v1
summary: "同一热中点谱把两种探针的循环空间分别映到全局正频模；BF 标量最低模的能量在极小应力张量约定下全来自端点，而换用本地改进张量甚至会反转局域荷的集中次序。"
tags: []
---

# 同一条 Krylov 链决定了哪些 AdS$_2$ 可观测量？

固定 AdS$_2$ 的万有覆盖空间。给定 $k>0$，取 $m_{\rm S}^2\ell^2=k(k-1)$ 的标量和 $m_{\rm F}^2\ell^2=(k-1/2)^2$ 的中性旋量。两者的吸收谱一奇一偶，**相同的是热中点内积下归一化种子的 Liouvillian 谱测度**。它决定了同一个 boost 在两组全局正频模上的矩阵，以及波包的全局能量分布。即使逐个模的复振幅都相同，沿全局切片积分到一半范数所需的半径也不同。

页码和式号据 [arXiv:2612.22356v1 PDF](https://arxiv.org/pdf/2612.22356v1)（文件页与正文页一致；[TeX](https://arxiv.org/src/2612.22356v1)）。下面补出附录 A 的旋量连接系数和全局模的归一化；最后用 `Articles/Quantization in AdS/scalar/Noether's trick.md` 的改进项重算局域荷，这部分不是原文结论。

## 右楔的入射解与两种吸收谱

§II A，pp. 2–4，附录 A，pp. 16–17。取 Hartle–Hawking 态，

$$\begin{align}
 ds^2&=-f\,dt_B^2+dr^2/f, & f&=(r^2-r_h^2)/\ell^2, & \alpha&=\pi T=r_h/(2\ell^2)>0,\\
 r_*&=\frac{\ell^2}{2r_h}\log\frac{r-r_h}{r+r_h}, & \zeta&=\frac{z}{2\alpha}, & \Omega&=\frac{\omega}{2\alpha}.
\end{align}$$

取 $e^{-izt_B}$，$\operatorname{Im}z>0$，入射相位为 $e^{-izr_*}$。对 Hermitian 标量 $\mathcal O$ 和电荷共轭对称通道的 $F=F^\dagger$，推迟函数分别是 $-i\theta(t_B)$ 乘对易子和反对易子的热平均。用 $\int dt_B\,e^{izt_B}$ 变换，$\rho_s=-\operatorname{Im}\chi^R_{k,s}(\omega+i0)/\pi$。

实标量作用量为 $-\mathcal A\int\sqrt{-g}[(\nabla\Phi)^2+m_{\rm S}^2\Phi^2]/2$。令 $R=r/r_h$，方程与入射解为

$$\begin{align}
 0&=\partial_R[(R^2-1)\partial_R\phi_z]+\left(\frac{\zeta^2}{R^2-1}-k(k-1)\right)\phi_z,\\
 \phi_z&=\frac{e^{-izr_*}}{\Gamma(1-i\zeta)}\,{}_2F_1(1-k,k;1-i\zeta;(1-R)/2).
\end{align}$$

在无穷远展开成 $J_k r^{k-1}+V_k r^{-k}+\cdots$。超几何函数的 $(-x)^{k-1},(-x)^{-k}$ 两项分别给出

$$\begin{align}
 J_k&=(2r_h)^{1-k}\frac{\Gamma(2k-1)}{\Gamma(k)\Gamma(k-i\zeta)},&
 V_k&=(2r_h)^k\frac{\Gamma(1-2k)}{\Gamma(1-k)\Gamma(1-k-i\zeta)},\\
 \frac{V_k}{J_k}&=\left(\frac{r_h}{2}\right)^{2k-1}\frac{\Gamma(1/2-k)}{\Gamma(k-1/2)}\mathcal R_k(z),&
 \mathcal R_k(z)&=\frac{\Gamma(k-i\zeta)}{\Gamma(1-k-i\zeta)}.
\end{align}$$

这里先避开共振权。标准量子化中径向动量 $-\mathcal A f\partial_r\Phi$ 减去源支贡献后，乘 $r^{k-1}$ 的有限响应为 $\mathcal A(2k-1)V_k/\ell^2$。$0<k<1/2$ 时源是快支，交换源与响应并作 Legendre 变换，$2k-1$ 也变号。按 $H_{\rm src}=-J\mathcal O$，$\delta\langle\mathcal O\rangle=-\chi^R\delta J$，所以 (A.8) 的非接触部分是 $-\mathcal A(2k-1)V_k/(\ell^2J_k)$。用

$$
 \mathcal R_k(\omega)=\frac{|\Gamma(k+i\Omega)|^2}{\pi}
 [\sin(\pi k)\cosh(\pi\Omega)+i\cos(\pi k)\sinh(\pi\Omega)]
$$

得到

$$
 \rho_{\rm S}=D_{\rm S}\sinh(\pi\Omega)|\Gamma(k+i\Omega)|^2,\qquad
 D_{\rm S}=\frac{2\mathcal A(r_h/2)^{2k-1}}{\pi\ell^2\Gamma(k-1/2)^2}.
$$

BF 点不能直接代入这个 $D_{\rm S}$。令 $k=1/2+\nu$，把两支合成 $r^{-1/2}[J_{\rm BF}\log(r/\ell)+V_{\rm BF}]$。$\ell^\nu J_k,\ell^{-\nu}V_k$ 的极点为 $\pm\sqrt{2r_h/\pi}/[2\nu\Gamma(1/2-i\zeta)]$，故

$$\begin{align}
 J_{\rm BF}&=\lim_{\nu\to0}\nu(\ell^\nu J_k-\ell^{-\nu}V_k)=\frac{\sqrt{2r_h/\pi}}{\Gamma(1/2-i\zeta)},\\
 \chi^R_{1/2,\rm S}(z)-\chi^R_{1/2,\rm S}(0)
 &=\lim_{\nu\to0}\frac{\chi^R_{k,\rm S}(z)-\chi^R_{k,\rm S}(0)}{(2\nu)^2}
 =\frac{\mathcal A}{\ell^2}[\psi(1/2-i\zeta)-\psi(1/2)].
\end{align}$$

第二行取 (A.14) 的接触项约定；固定对数源时二次核有两份源的重标度。于是 $\rho_{\rm S}=\mathcal A\tanh(\pi\Omega)/(2\ell^2)$，$D_{\rm S,BF}=\mathcal A/(2\pi\ell^2)$。

### 从一阶 Dirac 系统到 (A.22)

取 $\gamma^{\hat0}=i\sigma_1,\ \gamma^{\hat1}=-\sigma_3$，$e^{\hat0}=\sqrt f\,dt_B,\ e^{\hat1}=dr/\sqrt f$，先取 $\mu=m_{\rm F}\ell=k-1/2>0$。令 $\xi=-2\alpha r_*$，$r=r_h\coth\xi$，物理旋量写成 $v=e^{-izt_B}\sqrt{\sinh\xi}\,(u,w)^T$。平方根消去 (A.20) 的 $\frac12\coth\xi$：

$$
 u'=\mu\operatorname{csch}\xi\,u-\zeta w,\qquad
 w'=\zeta u-\mu\operatorname{csch}\xi\,w.
$$

设 $g=\tanh^\mu(\xi/2)$，$u=gU$，则 $w=-g\partial_\xi U/\zeta$。用 $x=-\sinh^2(\xi/2)$ 得到

$$\begin{align}
 0&=\partial_\xi^2U+2\mu\operatorname{csch}\xi\,\partial_\xi U+\zeta^2 U
 =-x(1-x)U_{xx}-(k-x)U_x+\zeta^2 U,\\
 U&=a\,{}_2F_1(-i\zeta,i\zeta;k;x)
 +b(-x)^{1-k}{}_2F_1(1-k-i\zeta,1-k+i\zeta;2-k;x).
\end{align}$$

视界处 $-x\sim e^\xi/4$，保留 $e^{i\zeta\xi}(1,-i)^T$。令出射项 $(-x)^{-i\zeta}$ 系数为零，消去公共的 $\Gamma(-2i\zeta)$：

$$
 \frac{a\Gamma(k)}{\Gamma(-i\zeta)\Gamma(k-i\zeta)}+
 \frac{b\Gamma(2-k)}{\Gamma(1-k-i\zeta)\Gamma(1-i\zeta)}=0.
$$

边界处两项的独立数据是 $u\supset a(\xi/2)^\mu$ 和 $w\supset-b(1-k)(\xi/2)^{-\mu}/\zeta$。恢复平方根后，$v_1$ 的 $r^{-k}$ 系数与 $v_2$ 的 $r^{k-1}$ 系数之比为

$$
 \frac{V_r}{J_r}=-\frac{\zeta a}{(1-k)b}\left(\frac{r_h}2\right)^{2\mu}
 =i\left(\frac{r_h}2\right)^{2k-1}\frac{\Gamma(1-k)}{\Gamma(k)}\mathcal R_k(z).
$$

(A.23) 取 $G^R_k=-c_F V_r/J_r+P_{\rm F,loc}$，$c_F>0$ 未由中点谱固定。实轴上取实的奇接触多项式。因此旋量取的是 $\mathcal R_k$ 的实部，

$$
 \rho_{\rm F}=D_{\rm F}\cosh(\pi\Omega)|\Gamma(k+i\Omega)|^2,\qquad
 D_{\rm F}=\frac{c_F(r_h/2)^{2k-1}}{\pi\Gamma(k)^2}.
$$

$\mu=0$ 时直接有 $w=-iu$，$G^R=-ic_F$（略去接触项）。$0<|\mu|<1/2$ 时标准支的比值记为 $R_+$，交换极化后的比值为 $-1/R_+$，恰是把 $k$ 换成 $1-k$。其他共振点应先合并两支、减去局域发散再取极限；以上吸收谱不指定一般有源问题的全部有限反项。

## 热中点内积与 Jacobi 算子

§II，(II.7)–(II.36)，pp. 3–5；附录 B，p. 18。令 $\mathcal O_s=\mathcal O,F$，$H$ 生成 $t_B$ 平移。两种算子的 $\mathcal L A=[H,A]$ 都用普通对易子。若热迹存在，或用相应的正规化 KMS 关联函数，

$$\begin{align}
 (A,B)_\beta&=Z_\beta^{-1}\operatorname{Tr}(e^{-\beta H/2}A^\dagger e^{-\beta H/2}B),\\
 (\mathcal O_s,\delta(\omega-\mathcal L)\mathcal O_s)_\beta
 &=\frac1{Z_\beta}\sum_{a,b}e^{-\beta(E_a+E_b)/2}|(\mathcal O_s)_{ab}|^2\delta(\omega-E_a+E_b)
 =e^{-\beta\omega/2}W_s^>(\omega).
\end{align}$$

这里 $W^>$ 的 Fourier 变换带 $1/(2\pi)$，$W^<$ 只交换算子、没有预置费米负号。由 $W^<=e^{-\beta\omega}W^>$ 和 $\rho_{\rm S,F}=W^>\mp W^<$，中点谱分别为 $\rho_{\rm S}/(2\sinh\pi\Omega)$ 和 $\rho_{\rm F}/(2\cosh\pi\Omega)$，都等于各自的 $D_s|\Gamma(k+i\Omega)|^2/2$。这里默认标量没有额外的静态 $\delta(\omega)$ 谱重；对易子看不见这样的项。

Beta 积分中令两端变量之比为 $e^{2u}$，有

$$
 |\Gamma(k+i\Omega)|^2=2^{1-2k}\Gamma(2k)\int_{\mathbb R}du\,e^{2i\Omega u}\operatorname{sech}^{2k}u .
$$

所以种子范数平方、单位种子谱和自相关函数为

$$\begin{align}
 \mathcal N^s_{\beta,k}&=D_s2^{1-2k}\pi\alpha\Gamma(2k),&
 \rho_k(\omega)&=\frac{2^{2k-2}|\Gamma(k+i\Omega)|^2}{\pi\alpha\Gamma(2k)},\\
 \widehat{\mathcal O}_s&=\mathcal O_s/\sqrt{\mathcal N^s_{\beta,k}},&
 C_k(t)&=\int d\omega\,\rho_k(\omega)e^{-i\omega t}=\operatorname{sech}^{2k}(\alpha t).
\end{align}$$

可直接从 $C_k$ 构造 (B.8) 的 Meixner–Pollaczek 多项式。取实的充分小的 $u,v$，展开

$$
 G(u,\omega)=(1+u^2)^{-k}e^{2\Omega\arctan u}
 =\sum_{n\ge0}\sqrt{\frac{(2k)_n}{n!}}P_n(\omega)u^n .
$$

将 $C_k$ 延拓到虚时间，得到 $\int\rho_k G(u)G(v)d\omega=(1-uv)^{-2k}$，故 $P_n$ 正交归一。对 $u$ 求导，

$$\begin{align}
 \omega G&=\alpha[(1+u^2)\partial_u+2ku]G,\\
 \omega P_n&=b_{n+1}P_{n+1}+b_n P_{n-1},& b_n&=\alpha\sqrt{n(n+2k-1)},\quad b_0=0.
\end{align}$$

以此三对角矩阵定义 $K$。$\sum_{n\ge1}1/b_n=\infty$ 保证有限支撑序列上本质自伴。$\mathcal V_s|n\rangle=P_n(\mathcal L)\widehat{\mathcal O}_s$ 等距且像在种子生成的循环空间稠密，故闭包给出该空间上的酉等价 $\mathcal L\mathcal V_s=\mathcal V_s K$。谱是整条实轴上的绝对连续谱。两种循环空间的费米宇称依然不同。

同样，$\int\rho_k G(u)e^{-i\omega t}d\omega=(\cosh\alpha t+iu\sinh\alpha t)^{-2k}$，故

$$\begin{align}
 \psi_n(t)&=\langle n|e^{-iKt}|0\rangle=(-i)^n\sqrt{\frac{(2k)_n}{n!}}\tanh^n(\alpha t)\operatorname{sech}^{2k}(\alpha t),\\
 \sum_n s^n|\psi_n|^2&=\left(\frac{1-\tanh^2\alpha t}{1-s\tanh^2\alpha t}\right)^{2k},&
 C_K&=\sum_n n|\psi_n|^2=2k\sinh^2(\alpha t).
\end{align}$$

这里 $e^{-it\mathcal L}A=e^{-iHt}Ae^{iHt}$，与通常 Heisenberg 时间反向。直接将 $x=(1+e^{2\alpha t})^{-1}$ 代入 $-i\int_0^\infty e^{izt}C_k(t)dt$ 得种子 resolvent $m_k^+(z)=-i2^{2k-1}B_{1/2}(k-i\zeta,k+i\zeta)/\alpha$。要恢复物理推迟函数，应把 $-\operatorname{Im}m_k^+/\pi$ 乘回 $2\mathcal N^s_{\beta,k}$ 和相应双曲函数再作减除色散积分。直接乘在 $m_k^+(z)$ 上不对。固定 $t$ 取 $T\to0$，$C_k(t)\to1$ 对应中点谱弱收敛到零频点质量，此时制备间隔 $\beta/2$ 也在趋于无穷。

## 两端的变分问题与全局正频基

§III A–B，pp. 6–8；附录 C、D，pp. 18–21。令 $c=\cos\sigma,\ y=\sin\sigma$，$ds^2=\ell^2 c^{-2}(-d\tau^2+d\sigma^2)$，$|\sigma|<\pi/2$，$\tau\in\mathbb R$。在 $c=\epsilon$ 截断，端点以 $\eta=\pm1$ 标记，$n=\eta(c/\ell)\partial_\sigma$。以下把原文的无源定义域写成 `Articles/Quantization in AdS/perturbation/formalism.md` 的变分形式，固定背景与切片。热响应的源归一化不带入单位模。

实标量 $\phi$ 取 $\mathcal A=1$，两端取 $\phi=c^k B_\eta(\tau)+O(c^{k+2})$，排除独立的 $c^{1-k}$，BF 点排除 $c^{1/2}\log c$。对保持这一渐近式的场离壳变分，

$$\begin{align}
 I_{\rm S}&=-\tfrac12\int_M\sqrt{-g}[(\nabla\phi)^2+m_{\rm S}^2\phi^2]-\frac{k}{2\ell}\int_\Gamma\sqrt{-\gamma}\,\phi^2,\\
 \delta I_{\rm S}&=\int_M\sqrt{-g}(\Box-m_{\rm S}^2)\phi\,\delta\phi+
 \left[\int d\sigma\,\partial_\tau\phi\,\delta\phi\right]_i^f
 -\int_\Gamma\sqrt{-\gamma}(n\cdot\partial+k/\ell)\phi\,\delta\phi .
\end{align}$$

最后的密度是 $O(c^{2k+1})$。径向梯度和质量项合计的作用量密度为 $-k(2k-1)c^{2k-2}B_\eta^2/2+O(c^{2k})$，积分下端与边界项抵消；BF 点首项为零而边界项有限。单粒子矩阵元用 $\langle:\!\phi^2\!:\rangle=2|\Phi|^2$，故 (D.2)、(D.30) 的复波函数公式没有 $1/2$。

旋量用 (D.8)–(D.11) 的 $\bar v=v^\dagger\sigma_1$，$\nabla_\tau=\partial_\tau+\tfrac12\tan\sigma\,\sigma_2$，$\nabla_\sigma=\partial_\sigma$。令 $P_\pm=(1\pm\gamma^n)/2$，$\gamma^n=-\eta\sigma_3$。用有符号质量 $\mu=k-1/2$，保留 $P_-v=O(c^k)$，令 $P_+v=O(c^{k+1})$。即右端留第一分量，左端留第二分量。补支的范数含 $\int dc\,c^{1-2k}$，仅在 $0<k<1$ 时也有限。此时 (C.2) 要求 $\lim c^{k-1}P_+v=0$，无质量时也必须指定投影。

用独立奇变量变分，取与此极化相容的一个作用量：

$$\begin{align}
 I_{\rm F}&=\int_M\sqrt{-g}\left(\tfrac12\bar v\gamma^\mu\overleftrightarrow\nabla_\mu v-m_{\rm F}\bar v v\right)+\tfrac12\int_\Gamma\sqrt{-\gamma}\,\bar v v,\\
 \delta I_{\rm F}&=\int_M\sqrt{-g}\left[\delta\bar v(\not\nabla-m_{\rm F})v-((\nabla_\mu\bar v)\gamma^\mu+m_{\rm F}\bar v)\delta v\right]
 +[\theta_{\rm F}]_i^f+\int_\Gamma\sqrt{-\gamma}\,(\bar v P_+\delta v+\delta\bar v P_-v),\\
 \theta_{\rm F}&=\frac i2\int\frac{\ell\,d\sigma}{c}(v^\dagger\delta v-\delta v^\dagger v).
\end{align}$$

共轭翻转投影，径向变分是 $O(c^{2k})$，体作用量最坏为 $O(c^{2k-1})dc$。这是固定 $P_+$ 数据的写法；负质量下该数据为快支。固定正质量改变量子化则换投影和边界项符号。对照 `fermion/01-geometry-spinor-conventions.md`、`03-regulated-actions-and-polarizations.md` 时，按本文矩阵 $\bar v_{\rm local}=v^\dagger\gamma^{\hat0}=i\bar v$，故这里的 $\bar v$ 要换成 $-i\bar v_{\rm local}$；时间端点符号以上式直接对 $\tau$ 分部积分为准。不能只抄作用量前的 $i$。

两种边界项都无需沿 $\Gamma$ 分部积分，故固定背景下场变分的 corner 一形式为零。再变分，允许变分上的辛流通量消失，

$$\begin{align}
 \omega_{\rm S}&=\int d\sigma\,\delta\partial_\tau\phi\wedge\delta\phi,&
 (u,w)_{\rm KG}&=i\int d\sigma\,u^*\overleftrightarrow{\partial_\tau}w,\\
 \omega_{\rm F}&=i\int\frac{\ell\,d\sigma}{c}\,\delta v^\dagger\widehat\wedge\delta v,&
 (v,w)_D&=\int\frac{\ell\,d\sigma}{c}\,v^\dagger w .
\end{align}$$

第二行是偶分次辛形式，在奇方向对称。无规范退化。单位正频模分别给 $[a_n,a_m^\dagger]=\delta_{nm}$ 和 $\{b_n,b_m^\dagger\}=\delta_{nm}$（这里 $b_n$ 表示湮灭算符）；单粒子模的酉对应并不交换这两种代数。

### 模与升降算符

记 $E=n+k$。标量方程 $[-\partial_\sigma^2+k(k-1)/c^2]u=E^2u$ 抽出 $c^k$ 后为 $(1-y^2)P''-(2k+1)yP'+(E^2-k^2)P=0$，故

$$\begin{align}
 u_n&=A_{n,k}e^{-iE\tau}c^k C_n^{(k)}(y),\\
 A_{n,k}^{-2}&=2E\int_{-1}^1(1-y^2)^{k-1/2}[C_n^{(k)}(y)]^2dy
 =\frac{2^{2-2k}\pi\Gamma(n+2k)}{n!\Gamma(k)^2}.
\end{align}$$

旋量的 $\mathscr D_\sigma=\partial_\sigma+\tfrac12\tan\sigma$ 给出

$$
 H_G^{\rm F}=\begin{pmatrix}0&-\mathscr D_\sigma+\mu/c\\ \mathscr D_\sigma+\mu/c&0\end{pmatrix},\qquad
 (v,H_G^{\rm F}w)_D-(H_G^{\rm F}v,w)_D=
 \left[\frac\ell c v^\dagger(-i\sigma_2)w\right]_-^+=O(\epsilon^{2k}).
$$

写 $v=N e^{-iE\tau}c^k(\sqrt{1+y}\,P,\sqrt{1-y}\,Q)^T$，两行化成

$$
 EP=kQ-(1-y)Q',\qquad EQ=kP+(1+y)P'.
$$

消去 $Q$ 得 $(1-y^2)P''+[1-(2k+1)y]P'+(E^2-k^2)P=0$。于是

$$\begin{align}
 v_n&=N_{n,k}e^{-iE\tau}c^k\begin{pmatrix}\sqrt{1+y}\,P_n^{(k-1,k)}(y)\\ \sqrt{1-y}\,P_n^{(k,k-1)}(y)\end{pmatrix},\\
 N_{n,k}^{-2}&=2\ell\int_{-1}^1dy\,(1-y)^{k-1}(1+y)^k[P_n^{(k-1,k)}(y)]^2
 =\frac{2^{2k}\ell\,\Gamma(n+k)^2}{n!\Gamma(n+2k)}.
\end{align}$$

两个分量的积分由反射相等。负能解在初始切片上翻转下分量；和、差分别张成两套 Jacobi 基。权指数都大于 $-1$，由多项式稠密性得完整初值基，选正谱后每级只留一个模。标量同理由 Gegenbauer 完备性选取正频。

两者 $L_0=i\partial_\tau$。将 Killing 场代入 $\mathscr L_\xi=\xi^\mu\nabla_\mu+\tfrac14(\nabla_\mu\xi_\nu)\gamma^\mu\gamma^\nu$，得

$$
 L_\pm^s=e^{\mp i\tau}\left(iy\partial_\tau\mp c\partial_\sigma+i c\Sigma^{01}_s\right),\qquad
 \Sigma^{01}_{\rm S}=0,\quad \Sigma^{01}_{\rm F}=-\sigma_2/2 .
$$

例如 $L_-^{\rm F}v_0$ 上分量除去公共因子后为 $ky-ky+(1-y)/2-(1-y)/2=0$，最后一项来自自旋。$[L_-,L_+]=2L_0$ 及 $L_+^\dagger=L_-$ 给出升阶系数平方之差 $2(n+k)$；两组模在右端保留分量的首项均为正，$L_+$ 将该项乘 $n+2k$，故升阶系数为正的 $\sqrt{(n+1)(n+2k)}$。

定义 $\mathcal U_{\rm S}|n\rangle=u_n,\ \mathcal U_{\rm F}|n\rangle=v_n$，则 $\mathcal W_s=\mathcal U_s\mathcal V_s^{-1}$ 从循环空间酉映到正全局频率单粒子空间，

$$\begin{align}
 \mathcal W_s\mathcal L\mathcal W_s^{-1}&=\alpha(L_+^s+L_-^s)=2i\alpha\mathscr L_B,&
 B&=\cos\tau\,y\partial_\tau+\sin\tau\,c\partial_\sigma,\\
 \mathcal U_s\widehat N\mathcal U_s^{-1}&=L_0^s-k,&
 C_K&=\ell\langle E_G^s\rangle-k.
\end{align}$$

右楔 $r/r_h=\cos\tau/c,\ \tanh(2\alpha t_B)=\sin\tau/y$，故 $\partial_{t_B}=2\alpha B$。按 `formalism.md` 的 wedge 约定，单位表面引力的流为 $B$，$\beta\partial_{t_B}=2\pi B$。全局 boost 左半切片指向过去，谱不受正全局频率限制；不可把它当作单楔的正 Hamiltonian。种子对应最低单粒子模而非真空。入射解用来算响应，不是全局正交基，也没有由此推出两楔 Hilbert 空间的因子化。

## 固定切片上的波包与 Noether 荷

§III C，p. 9；§§IV–V，pp. 10–15；附录 D，pp. 19–21。$t$ 是 boost 参数，$\tau$ 是全局取值切片。令 $C=\cosh(2\alpha t),\ S=\sinh(2\alpha t)$，$q=-i\tanh(\alpha t)e^{-i\tau}$。$\sqrt{(2k)_n/n!}$ 乘 $A_{n,k}$ 得 $A_{0,k}$，乘 $N_{n,k}$ 得 $N_{0,k}(2k)_n/(k)_n$。据 (III.35)，后者乘上两种 Jacobi 多项式恰给 $N_{0,k}(C_n^{(h)}\mp C_{n-1}^{(h)})$，$h=k+1/2$。因此标量求和用 $(1-2yq+q^2)^{-k}$，旋量用 $(1\mp q)(1-2yq+q^2)^{-h}$。写成

$$\begin{align}
 D_t&=e^{i\tau}\cosh^2(\alpha t)(1-2yq+q^2)=\cos\tau+iC\sin\tau+iSy,\\
 \Phi_t&=A_{0,k}c^k D_t^{-k},\qquad
 \Psi_t=N_{0,k}c^k D_t^{-h}\begin{pmatrix}\sqrt{1+y}\,A_+\\ \sqrt{1-y}\,A_-\end{pmatrix},\\
 A_\pm&=\cosh(\alpha t)e^{i\tau/2}\pm i\sinh(\alpha t)e^{-i\tau/2}.
\end{align}$$

幂的分支由 $t=0$ 的最低模延拓。以下在 $\Sigma_0:\tau=0$ 比较不同 $t$ 的波包。记 $D=1+iSy,\ R=|D|^2$，则

$$\begin{align}
 \partial_\tau\Phi_t&=-ikC\Phi_t/D,&\partial_\sigma\Phi_t&=-k(y+iS)\Phi_t/(cD),\\
 \varrho_{\rm S}&=2kC|\Phi_t|^2/R,&\varrho_{\rm F}&=\ell\Psi_t^\dagger\Psi_t/c=2\ell N_{0,k}^2 C c^{2k-1}R^{-h}.
\end{align}$$

令 $X=C\tan\sigma$，$1+X^2=R/c^2$，$dX=C\,d\sigma/c^2$。相对于 $dX$ 的范数密度为

$$
 p_{\rm S}=\frac{(1+X^2)^{-k-1}}{\mathrm B(1/2,k+1/2)},\qquad
 p_{\rm F}=\frac{(1+X^2)^{-k-1/2}}{\mathrm B(1/2,k)}.
$$

此处 KG 密度为正是波包的性质；一般正频叠加态不保证局域正性。

### 无辛角项时仍有能量端点项

用 (D.2) 的复波函数约定。$\xi$ 为 Killing 场，$\xi^\sigma=-\eta c\partial_\tau\xi^\tau_\eta+O(c^3)$。可直接检查 `formalism.md` 的离壳对称条件：令 $\Phi=c^kB_\eta+O(c^{k+2})$，$X_\xi B_\eta=\xi^\tau_\eta\dot B_\eta+k\dot\xi^\tau_\eta B_\eta$。在每一端，体密度的 Lie 导数给出的径向通量和边界作用量变分之和为

$$\begin{align}
 &\eta\xi^\sigma\sqrt{-g}\,\mathcal L_{\rm S}-k\epsilon^{-1}X_\xi|\Phi|^2\\
 &=k\epsilon^{2k-1}\big[(2k-1)\dot\xi^\tau_\eta|B_\eta|^2-\xi^\tau_\eta\partial_\tau|B_\eta|^2-2k\dot\xi^\tau_\eta|B_\eta|^2\big]+O(\epsilon^{2k+1})\\
 &=-k\epsilon^{2k-1}\partial_\tau(\xi^\tau_\eta|B_\eta|^2)+O(\epsilon^{2k+1}).
\end{align}$$

于是 $X_\xi\cdot\delta I=[\alpha_\xi]_i^f$ 在移去截断后成立，$\alpha_\xi$ 在 $\int d\sigma\,\xi^\tau\sqrt{-g}\mathcal L_{\rm S}$ 之外还含上式全导数的原函数。$G_\xi=X_\xi\cdot\theta-\alpha_\xi$ 给出

$$
 G^{\rm S}_\xi=\lim_{\epsilon\to0}\left\{\int_{\sigma_-}^{\sigma_+}d\sigma\,(\xi^\tau T_{\tau\tau}+\xi^\sigma T_{\tau\sigma})+k\epsilon^{2k-1}\sum_\eta\xi^\tau_\eta|B_\eta|^2\right\}.
$$

在壳上将 $\partial_\tau^2\Phi=(\partial_\sigma^2-m_{\rm S}^2\ell^2/c^2)\Phi$ 代入 $\operatorname{Re}(\Phi,i\mathcal L_\xi\Phi)_{\rm KG}$，空间分部积分留下 $-[\operatorname{Re}\Phi^*(\xi^\tau\partial_\sigma\Phi+\xi^\sigma\partial_\tau\Phi)]_-^+$，正是这个补项。体荷的时间导数为 $[\xi^\tau T_{\tau\sigma}+\xi^\sigma T_{\sigma\sigma}]_-^+$，由 $T_{\tau\sigma}\sim-\eta k c^{2k-1}\partial_\tau|B_\eta|^2$、$T_{\sigma\sigma}\sim k c^{2k-2}|B_\eta|^2$ 看出它被端点荷导数抵消。旋量的径向作用量通量及边界项变分均为 $O(c^{2k})$，没有相应的有限补项。

取 $\xi=\partial_\tau$。标量端点项在 $k>1/2$ 消失，在 $0<k<1/2$ 抵消体积分的发散。BF 点 $A_{0,1/2}^2=1/2$，两端 $|B_\eta|^2=1/(2C)$，

$$\begin{align}
 T_{\tau\tau}^{\rm S}&=|\partial_\tau\Phi_t|^2+|\partial_\sigma\Phi_t|^2-\frac{|\Phi_t|^2}{4c^2}=\frac{S^2 c}{4R^{3/2}},\\
 \ell\langle E_G^{\rm S}\rangle&=\frac{S^2}{4}\left[\frac{y}{\sqrt{1+S^2 y^2}}\right]_{-1}^1+\frac1{2C}=\frac C2 .
\end{align}$$

故 $t=0$ 时极小张量体能量逐点为零，最低能量 $1/2$ 全在端点。此时 KG 范数密度仍为 $c/2$。

### 有向动量与两种集中次序

取 $J=\cos\tau\,c\partial_\sigma-\sin\tau\,y\partial_\tau$。在 $\Sigma_0$ 上 $J=\partial_\rho$，$\rho=\operatorname{arsinh}(\tan\sigma)$ 是有向的无量纲固有距离。$J^\tau=0$，标量剩余端点项仅 $O(c^{2k+1})$；旋量的自旋项 $\frac12\sin\tau\,c\sigma_2$ 为零，$-i\ell\int\Psi^\dagger\partial_\sigma\Psi\,d\sigma$ 的虚部端点为 $-\ell[\Psi^\dagger\Psi]_-^+/2\to0$。因此

$$\begin{align}
 P_\rho^s&=-G_J^s=-\int d\sigma\,cT^s_{\tau\sigma},&
 \widehat P_\rho&=\mathcal U_s^{-1}(-i\mathscr L_J)\mathcal U_s=\tfrac i2(L_+-L_-),\\
 \frac{dC_K}{dt}&=i\langle[K,L_0-k]\rangle=-2\alpha\langle\widehat P_\rho\rangle,&
 \langle\widehat P_\rho\rangle&=-kS .
\end{align}$$

$P_\rho/\ell$ 取从左向右的单一方向，不是两边各自向内的动量。固定 $t$ 时完整 Killing 荷与 $\tau$ 无关；上式在改变波包。算符等式先在有限模的公共核上成立，取期望及求导还需相应定义域。

标量直接有 $-2c\operatorname{Re}(\partial_\tau\Phi^*\partial_\sigma\Phi)=-kS\varrho_{\rm S}$。旋量用 (D.9) 的 Hilbert–Belinfante 张量

$$
 T^{\rm F}_{\mu\nu}=-\tfrac14\bar\Psi(\gamma_\mu\overleftrightarrow\nabla_\nu+\gamma_\nu\overleftrightarrow\nabla_\mu)\Psi .
$$

连接项在混合分量中抵消。由 $\sigma_2\partial_\tau\Psi=-\mathscr D_\sigma\Psi-\mu\sigma_3\Psi/c$，左乘 $\Psi^\dagger$ 取虚部去掉两个实期望，得 $T^{\rm F}_{\tau\sigma}=-(\ell/c)\operatorname{Im}(\Psi^\dagger\partial_\sigma\Psi)$。两分量的空间相位导数均为 $-h\partial_\sigma\arg D=-hSc/R$，故

$$
 -cT^{\rm F}_{\tau\sigma}=-hS\frac{\varrho_{\rm F}}{1+X^2},\qquad
 \int\frac{p_{\rm F}}{1+X^2}dX=\frac{\mathrm B(1/2,k+1)}{\mathrm B(1/2,k)}=\frac{k}{h}.
$$

两种积分都给 $-kS$。以 $P_\rho^s q_s dX=-cT^s_{\tau\sigma}d\sigma$ 定义的荷份额满足

$$
 q_{\rm S}=p_{\rm S},\qquad q_{\rm F}=\frac{h}{k}\frac{p_{\rm F}}{1+X^2} .
$$

这是位置上的荷密度，非动量本征值分布；$t=0$ 只取连续极限。$p_{\rm F}/p_{\rm S}\propto\sqrt{1+X^2}$，而 $q_{\rm F}/q_{\rm S}\propto1/\sqrt{1+X^2}$，均因归一化而在正半轴恰交一次。记 $F_s,Q_s$ 为相应密度在 $[-x,x]$ 上的积分，则对一切 $0<x<\infty$，

$$
 F_{\rm F}(x)<F_{\rm S}(x)=Q_{\rm S}(x)<Q_{\rm F}(x).
$$

例如 $k=1/2,\ x=1$ 时三项依次是 $1/2,\ 1/\sqrt2,\ 1/2+1/\pi$。

## 分位数与尾部矩

(IV.8)–(IV.30)，pp. 11–13；(V.18)–(V.22)，pp. 14–15；(D.37)–(D.41)，p. 21。三种密度均形如 $(1+X^2)^{-\lambda-1/2}/\mathrm B(1/2,\lambda)$，对 $p_{\rm F},p_{\rm S}=q_{\rm S},q_{\rm F}$ 分别取 $\lambda=k,k+1/2,k+1$。换元 $u=X^2/(1+X^2)$，对给定中心份额 $p$，

$$\begin{align}
 p&=I_{X_p^2/(1+X_p^2)}(1/2,\lambda),&
 \langle |X|^a\rangle&=\frac{\mathrm B((1+a)/2,\lambda-a/2)}{\mathrm B(1/2,\lambda)},\quad 0\le a<2\lambda,\\
 \frac{r_p-r_h}{r_h}&=\sqrt{1+X_p^2/C^2}-1\sim\frac{X_p^2}{2C^2},&
 d_p&=\ell\operatorname{arsinh}(X_p/C)\sim\ell X_p/C .
\end{align}$$

$C=(C_K+k)/k$。固定分位数的径向偏移和固有距离因而有不同的衰减幂次。$k=1/2$ 时标量和旋量的范数中位 $X_p$ 分别为 $1/\sqrt3,1$，大复杂度下后者的半径偏移是前者三倍。

平均半径有限当且仅当 $\lambda>1/2$。若 $\lambda>1$，由 $0\le C^2(\sqrt{1+X^2/C^2}-1)\le X^2/2$ 得平均相对偏移 $\sim[4(\lambda-1)C^2]^{-1}$；$\lambda=1$ 时截到 $|X|=C$ 的二阶矩为 $\log C+O(1)$，Taylor 余项及外侧尾部对相对偏移均为 $O(C^{-2})$，首项为 $\log C/(2C^2)$。若 $1/2<\lambda<1$，令 $X=Cu$ 并对尾积分分部积分，

$$
 \lim_{C\to\infty}C^{2\lambda}\frac{\langle r\rangle-r_h}{r_h}
 =\frac{2\int_0^\infty u^{-2\lambda-1}(\sqrt{1+u^2}-1)du}{\mathrm B(1/2,\lambda)}
 =\frac{\mathrm B(1-\lambda,\lambda-1/2)}{2\lambda\,\mathrm B(1/2,\lambda)} .
$$

所以 $0<k\le1/2$ 时旋量的范数平均半径在任意有限 $t$ 发散，荷平均相对偏移却对所有 $k>0$ 都渐近于 $1/(4kC^2)$。固有距离只按对数增长，均值都有限。以上比较不描述沿时间演化的粒子轨迹或穿越未来视界的概率流。

## 换成本地标量改进张量会怎样？

以下为另算。`Articles/Quantization in AdS/scalar/Noether's trick.md` 在 $d=1,\ \Delta=k$ 给实标量增加

$$
 \lambda\int_M\sqrt{-g}(\mathcal R+2/\ell^2)\phi^2+2\lambda\int_\Gamma\sqrt{-\gamma}(K_{\rm ext}-1/\ell)\phi^2,\qquad
 \lambda=-\frac{k}{4(2k+1)} .
$$

这里 $\lambda$ 改指改进系数。固定 AdS 上体项为零，$K_{\rm ext}=\sqrt{1-\epsilon^2}/\ell$，边界项为 $O(\epsilon^{2k+1})$，不改自由场的辛形式和模。对度规变分后再放回 AdS，二维 Einstein 张量恒为零；在上述单粒子矩阵元中令 $U=|\Phi_t|^2$，

$$
 \Delta T_{\mu\nu}=4\lambda\left(\nabla_\mu\nabla_\nu-g_{\mu\nu}\Box+g_{\mu\nu}/\ell^2\right)U .
$$

于是 $\Delta T_{\tau\tau}=4\lambda\partial_\sigma(\partial_\sigma U-\tan\sigma\,U)$，积分得 $-4\lambda(2k+1)\epsilon^{2k-1}\sum_\eta|B_\eta|^2+o(1)$，恰好把极小张量的全局能量端点项移入体积分，不能再加第二次。混合分量也只差全导数，但局域份额改变。在 $\Sigma_0$，$\partial_\tau U=-Sy\varrho_{\rm S}$，$cy\varrho_{\rm S}=Xp_{\rm S}$，故

$$\begin{align}
 -c\Delta T_{\tau\sigma}\,d\sigma&=-4\lambda\,d(c\partial_\tau U)=4\lambda S\,d(Xp_{\rm S}),\\
 q_{\rm S}^{\rm imp}&=p_{\rm S}+\frac{1}{2k+1}\partial_X(Xp_{\rm S})
 =\frac{2k+2}{2k+1}\frac{p_{\rm S}}{1+X^2} .
\end{align}$$

$Xp_{\rm S}\to0$，故总荷与 $dC_K/dt$ 不变。但 $q_{\rm S}^{\rm imp}/q_{\rm F}\propto(1+X^2)^{-1/2}$，同一交点论证给出 **$Q_{\rm S}^{\rm imp}(x)>Q_{\rm F}(x)$**。这与 (V.16) 的极小张量排序相反。对接本地计算时，全局能量与有向荷可以直接比较，局域张量及端点分解须先统一。

§VI（pp. 15–16）的等价只涉及固定背景、所选不变反射域和热种子。混合条件会改变响应分母，带电不对称通道未必有偶谱；只知道某个黑洞的 AdS$_2$ 红外区也不足以固定全部谱矩。这里没有推出微观多体混沌、引力反作用或耦合 JT 边界时钟后的对应。
