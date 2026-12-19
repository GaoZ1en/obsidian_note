---
paper id: 2612.00205v1
title: "Classical proof of the black hole soft photon theorem"
authors:
  - Nava Gaddam
publication date: 2026-11-30T19:07
abstract: |-
  在 Schwarzschild 近视界区从带源 Maxwell 方程求迟滞场。硬粒子按角度与径向支加权的电荷差决定两支软辐射；反射给出软频窗的红外下界。在这一局部问题中修正无低频对数，辐射记忆与 Coulomb 记忆的变化相消。
comments: "35 pages"
url: https://arxiv.org/abs/2612.00205v1
summary: "可在一张有限半径管面上直接检验软荷平衡，并区分迟滞通量的暂态台阶与 in/out 记忆。"
tags: []
---

# 一个散射事件，两个不同的记忆测量

在 Schwarzschild 视界外让几条带电世界线进入、离开一个小菱形区。只知道每条腿的电荷、角位置以及它向内还是向外走，能否预言辐射？能预言的是**反射到来前**每一径向支的低频电通量跃变：都是 $-\Delta Q_{\ell m}/2$。若等到反射通过再量同一管面的迟滞电通量，净跃变却是零。两个数并不矛盾。对 koishi 的有限边界荷而言，这篇文章的价值在于可以把切面、测量时段和自由场的延拓逐一指定，而不用先假定未来和过去视界的荷相匹配。

## 先分开 Gauss 台阶和能传播的电通量（§§2–3）

背景固定，不计引力反作用。取 $x=r_*$、$dx/dr=1/f$、$f=1-R/r$，$ds^2=f(-dt^2+dx^2)+r^2d\Omega^2$；二维指标用 $\eta=\mathrm{diag}(-1,1)$ 升降，$\epsilon_{tx}=+1$，故 $\epsilon^{tx}=-1$。只取实球谐 $Y_{\ell m}$ 的偶宇称，记 $k=\ell(\ell+1)>0$；$\ell=0$ 只有 Gauss 约束，不把单极除以 $k$。$u=t-x$ 向外，$v=t+x$ 向内。以下省略模标。

角向偶分量写成 $A_A=A^+\partial_A Y$。减去梯度后 $\chi_a=A_a-\partial_a A^+=\epsilon_{ab}\partial^b\Psi+\partial_a\rho$ 不随 Maxwell 规范变换而变；$\Box_\eta\rho=-fJ^+$。作者的两个变量不是两个独立振子，而是
$$
\mathcal E=-\frac{r^2}{f}F_{tx}=\frac{r^2}{f}\Box_\eta\Psi,\qquad G=\mathcal E-k\Psi .
$$
纵向方程为 $r^2J_a=\epsilon_a{}^b\partial_b\mathcal E-k\chi_a$。乘 $\epsilon_c{}^a$ 给出 $\partial_cG=\epsilon_c{}^b(r^2J_b+k\partial_b\rho)$；改取旋度，$\rho$ 的 Hessian 对称，因而消失，得到精确方程 (2.9)：
$$
(\Box_\eta-\mu_\ell^2)\mathcal E=S,\qquad \mu_\ell^2=\frac{fk}{r^2},\qquad S=-\partial_t(r^2J_x)+\partial_x(r^2J_t).
$$
这一步在近视界近似**之前**成立。我用 xAct 在二维 Lorentz 度规上收缩两个体积张量，令无挠导数对标量可交换，两条约化方程的收缩残差均为零。

对径向腿 $x=X(t)$，$r^2(J_t,J_x)=\kappa(-1,\dot X)\delta(x-X)$。这里 $\kappa=eY(\Omega)$；作者振幅约定的硬电荷是 $q=-e$，因为穿管的荷定义为 $Q=-\Delta G$。径向运动且无独立齐次纵向源时可取 $\rho=0$，故 $G=\kappa\theta(X-x)+\mathrm{const}$。直接对上述电流微分得到
$$
S=-\kappa\big[\ddot X\,\delta(x-X)+(1-\dot X^2)\delta'(x-X)\big].
$$
一条始终自由的零质量径向腿不源激 $\mathcal E$，但仍给 $\Psi=-G/k$ 留下 Coulomb 台阶。近视界有质量的测地线也趋近这个极限：若 Killing 能量、角动量为 $E_n,L_n$，则 $1-\dot X^2=f(m^2+L_n^2/r^2)/E_n^2$，角速度也正比于 $f$。

在过程区 $D:|u-u_0|,|v-v_0|<L$ 内不指定相互作用。由于 $S$ 是旋度，其面积分只需沿 $\partial D$ 积分 $r^2J_a dx^a$（原图 1 的 $x$ 向右、$t$ 向上，逆时针）。在向外腿上这个一形式是 $-\kappa\delta(u-u_n)du$，向内腿上是 $-\kappa\delta(v-v_n)dv$。沿边界计方向，**离开过程**的腿给 $-\sigma_n\kappa_n$，**进入过程**的给 $+\sigma_n\kappa_n$，$\sigma_n=\mathrm{sgn}\,\dot X_n$。所以
$$
\int_D dt\,dx\,S=\Delta Q=Q^{\rm out}-Q^{\rm in},\qquad Q^{\rm out}=\sum_{n\in\rm out}\sigma_n q_nY_{\ell m}(\Omega_n).
$$
“out”不是 $\sigma=+1$：离开碰撞区的腿完全可以落入视界。这个方向区别正是普通总电荷守恒不能代替上式的原因。

## 为什么每支只有一半（§§4–5）

选定 $x$ 的加法常数使 $f\simeq e^{x/R}$。在指数势近似 $\mu_\ell^2=k e^{x/R}/R^2$ 中，换到 $U=-2R e^{-u/(2R)},\ V=2R e^{v/(2R)}$：$-4\partial_u\partial_v$ 和势有公共因子 $e^{x/R}$，源的 Jacobian 正好抵消它。新方程为 $(-4\partial_U\partial_V-M^2)G_{\rm ret}=2\delta(U-U')\delta(V-V')$，$M=\sqrt{k}/R$。令 $a=U-U', b=V-V'$，$G_{\rm ret}=\theta(a)\theta(b)F(ab)$。在锥顶 $-4F(0)=2$；在锥内 $sF''+F'+M^2F/4=0$。正则解为 $F(s)=-J_0(M\sqrt{s})/2$。Mathematica 代回此方程并取 $s\to0^+$，得到 $0,-1/2$。这是**指数势**的精确核，不是整个 Schwarzschild 外区的核。

在 $M\sqrt{ab}\ll1$ 的因果菱形中可把核取为 $-1/2$；对不能分辨 $L$ 的观察者，迟滞场是 $-\Delta Q\,\theta(u-u_0)\theta(v-v_0)/2$。振幅所需的却是两自由解之差：从同一场分别减去迟滞和超前特解来定义 in 与 out，因而
$$
\mathcal E^{\rm out}-\mathcal E^{\rm in}=(G_{\rm ret}-G_{\rm adv})*S
=-\frac{\Delta Q}{4}\,[\mathrm{sgn}(u-u_0)+\mathrm{sgn}(v-v_0)].
$$
两个符号函数各跳 2。用 $e^{+i\omega w}$ 作变换，$w_+=u,w_-=v$，每支各有 $\int dw\,e^{i\omega w}\partial_w\mathcal E^{(\sigma)}=-\tfrac12\Delta Q e^{i\omega w_{\sigma,0}}$。按 (5.9) 的正频振子归一化，还需除以 $\sqrt{\omega k/2}$，故 $b^{(\sigma)}=-\Delta Q e^{i\omega w_{\sigma,0}}/\sqrt{2\omega k}$。这就是作者与先前量子振幅的比较；这里复算的是经典系数，没有重算量子散射图。

## 固定半径不等于可以先取零频（§§4.4、6–7）

令 $\xi=2R\mu_\ell,\ \nu=2i\omega R$，频域径向齐次方程化为修正 Bessel 方程。内侧取纯入射 $I_{-\nu}$，外侧在指数壁内取衰减的 $K_\nu$；$x$ 导数的 Wronskian 为 $-1/(2R)$，单位导数跳跃固定核为 $-2R I_{-\nu}(\xi_<)K_\nu(\xi_>)$。在小 $\xi$ 处，$K_\nu$ 的两支幂变成径向行波，反射系数为
$$
\mathcal R(\omega)=\frac{\Gamma(2i\omega R)}{\Gamma(-2i\omega R)}k^{-2i\omega R}
\simeq-\exp[-2i\omega R\log(e^{2\gamma}k)] .
$$
分子与分母互为共轭；低频负号意味着返回的是**相反**台阶。把比值改写为 $-\Gamma(1+\nu)/\Gamma(1-\nu)$ 后，Mathematica 给出一阶系数 $2\gamma+\log k$。在过程内侧探测，直达光线是 $v_0$，反射的是 $v_1=u_0-2R\log(e^{2\gamma}k)$。两脉冲的变换正比于 $e^{i\omega v_0}(1-e^{i\omega(v_1-v_0)})$：固定 $x_0$ 取零频会相消。要分辨第一步，应截取返回之前的波包，满足
$$
T_{\rm first}^{-1}\ll\omega\ll L^{-1}\sim E_p .
$$
没有更早返回的腿且 $|x_0|\gg R\log(e^{2\gamma}k)$ 时，$T_{\rm first}\simeq2|x_0|$。这是近视界极限将红外端推到零的意义，而非固定半径的全时间 Fourier 谱中反射项很小。小 $\ell$ 时势在反射点可能已非指数形，反射时刻的常数不精确；完整势垒以上亦不全反射。

硬粒子也可能先折返。指数质量势下 $X=x_{\rm tp}-2R\log\cosh[(t-t_{\rm tp})/(2R)]$。对向外相位，(3.16) 的变换等于 $-\kappa\int dt\,\partial_t[(1+\dot X)e^{i\omega(t-X)}]$；向内支用 $+\kappa(1-\dot X)e^{i\omega(t+X)}$ 的端点差。因此在折点处光子势仍可忽略时，一个平滑折返等效于在两条零渐近线的交点施加 $-2qY$ 的点源，若它先到就要缩短 $T_{\rm first}$。我用 Mathematica 对一般 $X(t)$ 检查了源的分布导数、这个向外全导数及折返解的速度平方。

有限质量的入落腿落后直达光线。因为 $m_{\rm eff}^2=f(m^2+L_n^2/r^2)$ 指数衰减，深处延迟 $\delta v\simeq Rm_{\rm eff}^2(x_0)/(2E_n^2)$ 有限。于是 (7.14) 的额外信号含 $e^{i\omega\delta v}-1$，不是 $\log\omega$。角漂移同样指数衰减，跨到对支的尾项给 $1/(1-2i\omega R)$（亦可直接积分指数尾得到）；局域过程的有限尺寸只给源矩的幂级数。§7.4 将论证推广到 Kruskal 分量有界、且入落动量在视界保持非零的力：$dV/dU=m^2/(p^U)^2$ 的积分有限。此结论不是对远区长程散射、逃向无穷远的腿或任意自力奇点的无对数定理。

## 管面上的 Ward 恒等式（§8）

在同一 $r_*$ 上作早晚差，$N=\Delta\Psi=(\Delta\mathcal E+Q)/k$。若量迟滞场，只含未来光锥，直达后、返回前有 $\Delta\mathcal E=-\Delta Q/2$；返回后该辐射项消失。若比较自由延拓的 out 与 in，则两支跃变都要加，$N^{\rm rad,out}-N^{\rm rad,in}=-\Delta Q/k$，Coulomb 部分恰为 $+\Delta Q/k$。更强地，若过程角处电荷守恒，令 $d_\pm$ 为各支 $\kappa^{\rm out}_\pm-\kappa^{\rm in}_\pm$，则 $d_-=-d_+$、$d_+=-\Delta Q/2$。(8.5) 的 $d_+\theta(u-u_0)+d_-\theta(v_0-v)$ 恰是上面的自由辐射场；两种 $\Psi$ 只差常数。这段端点代数亦已独立核对。

所以对大规范参数 $\lambda_{\ell m}$，相应的 $-k\lambda_{\ell m}\Delta\Psi_{\ell m}$ 在此意义下守恒。移到区域拼接问题时，值得复用的是同一管面上**带取向的穿越荷**与**辐射的零模**的和，而不是把每一侧的迟滞台阶各当作一个守恒荷。本文给出平衡律，不给出含角点反项的完整辛形式，更没有证明任意两区域的荷代数等价。

[arXiv 原文](https://arxiv.org/abs/2612.00205v1) · [当日总览](2026_12_02_overview.md)
