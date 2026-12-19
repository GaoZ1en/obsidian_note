---
paper id: 2612.02377v1
title: Memory at the Horizon
authors:
  - Andrea Cipriani
  - Laura Donnay
  - Carlo Heissenberg
  - Lorenzo Herres
publication date: 2026-12-01T18:28
abstract: |-
  在极端质量比并合的 Schwarzschild 背景上，将轻物体视为落入视界的探针，以低频 Teukolsky 方程求视界引力场。所得视界记忆分解为电、磁 superrotation 真空之间的跃迁，以及对应面积增加的角度无关模式。
comments: "Letter: 5 pages + Appendices + References"
url: https://arxiv.org/abs/2612.02377v1
summary: "给出探针真正穿过视界时的记忆张量，并用 NU/Bondi 对照与磁 superrotation 荷平衡区分几何记忆、坐标分量和面积变化。"
tags: []
---

# 落入的粒子在视界留下什么？

[原文 v1](https://arxiv.org/abs/2612.02377v1)，9 页，PDF 页码与正文页码一致。今天它交叉列入 gr-qc，主类为 hep-th；并非旧版更新。它对当前边界荷工作的直接价值是：不只凭对称性命名“软毛”，而是从一个有源解得到记忆，再核对哪一部分真由残余变换产生、哪一部分进入荷的 hard/soft 平衡。

## 1. 先固定质量、坐标与末态条件

取 $(-+++)$、$c=1$，但保留 $G$。背景

$$
ds^2=-f(r)dv^2+2dvdr+r^2\gamma_{AB}dx^Adx^B,\quad
f=1-\frac{2M}{r},\quad v=t+r_*,\quad
r_*=r+2M\log(r/2M-1).
$$

$M=GM_{\rm BH}$ 是长度参数，探针质量为 $\mu\ll M/G$，$E=\mu\sigma$、$L=\mu j$ 是物理能量与角动量。轨道位于赤道，选择入射支

$$
\dot r=-\sqrt{\sigma^2-f(1+j^2/r^2)},\quad
\dot v=\frac{\sigma+\dot r}{f},\quad \dot\phi=\frac j{r^2}.
$$

把穿越时刻设为 $v=\phi=0$，则 $x=r-2M\to0^+$ 时

$$
\tau=-\frac{x}{\sigma}+\cdots,\quad
v=-\frac{j^2+4M^2}{8M^2\sigma^2}x+\cdots,\quad
\phi=-\frac{j}{4M^2\sigma}x+\cdots.
$$

这三个系数已在 $M,\sigma>0$ 下复算。计算 $\dot v$ 时先有理化为 $(1+j^2/r^2)/(\sigma-\dot r)$，避免把视界处的 $0/0$ 误判成发散。

场 $g+h$ 只保留 $O(\mu)$。NU 条件为 $h_{r\mu}=0$，并在 $r=2M$ 令 $h_{vv}=h_{vA}=0$，把视界锁在同一坐标位置，角坐标跟随同一批生成线。还要求未来不出现 $e^{v/(4M)}$ 增长；这是事件视界的 teleological 条件，而非普通过去端的迟滞初值条件。

## 2. 软极点来自径向积分的哪一端？

§III 使用背景 tetrad

$$
\ell=\frac2f\partial_v+\partial_r,\quad
n=-\frac f2\partial_r,\quad
m=\frac1{\sqrt2r}(\partial_\theta+i\csc\theta\partial_\phi),
$$

及 $\Psi_0=\delta C_{\mu\nu\rho\sigma}\ell^\mu m^\nu\ell^\rho m^\sigma$。这个奇异 tetrad 的 $\Psi_0$ 可以发散；后面用 $\Delta(r)^2\Psi_0$，其中 $\Delta(r)=r(r-2M)$，不要与记忆的时间差 $\Delta h$ 混淆。

取 $\psi=\Psi_0$、spin $s=+2$，按 $e^{-i\omega t}{}_sY_{\ell m}$ 展开。径向迟滞 Green 函数使用视界入射解 $R_{\rm in}$、无穷远出射解 $R_{\rm up}$，Wronskian 为

$$
\mathcal W=\Delta^{s+1}(R_{\rm in}\partial_rR_{\rm up}-R_{\rm up}\partial_rR_{\rm in}).
$$

视界振幅由

$$
Z^H_{\ell m,s}=\int_{2M}^\infty R_{\rm up}(r)\Delta^sT_{\ell m}(r)dr
$$

决定。先取 $r\to2M$，再取 $M\omega\ll1$；若先把所有径向振荡设成 $\omega=0$，会丢掉端点的软增强。

作者引入 $2M\ll\lambda\ll\omega^{-1}$ 与 $\delta r\ll2M$，将积分分为外区 $r>\lambda$、中间区 $2M+\delta r<r<\lambda$、近视界区 $2M<r<2M+\delta r$，分别得到 $O(\omega^{\ell+1})$、$O(\omega)$、$O(1)$。最后一项来自

$$
\int_0^{\delta r}x^{-k-1-4iM\omega}dx
=\frac{(\delta r)^{-k-4iM\omega}}{-k-4iM\omega}.
$$

先在收敛的复频域定义，再解析延拓。$k=0$ 给 $1/\omega$，乘上 $R_{\rm up}$ 入射分支系数 $D_-^{\rm up}=O(\omega)$ 后留下有限 $Z^H$。这不是将实频发散积分当作通常积分；本次复算了 $\operatorname{Im}\omega>0$ 的收敛表达式与其极点。

附录 A 把源写为 $T_{\ell m}=\sum_i b^i_{\ell m}\mathcal M_i[r^{-2}\epsilon^s|d\tau/dr|^{1-|s|}e^{i\omega t-im\phi}]$，$\epsilon=-\mathrm{sign}\dot r$，并明确列出微分算符的右作用顺序。对 $s=+2$，$\mathcal M_0=4G\mu(\ell\cdot x')^2$，其余两项含 $m\cdot x'$ 与一、二阶径向算符；不能只保留源的点值。

一个可完整复算的子例是 $j=0$。此时后两项为零，$b^0=\pi\sqrt{(\ell-1)\ell(\ell+1)(\ell+2)}Y_{0}^{\ell m}(\pi/2,0)$。设 $R=2M$，$s_r=\sqrt{\sigma^2-f}$，则 $\ell\cdot x'=2/f+1/[s_r(\sigma+s_r)]$。在 $\omega\to0$ 下，将近视界 $R_H^-$ 的 $1+c_1f$ 修正也保留，$c_1=-\ell^2-\ell-2$，得到积分简单极点的系数

$$
\operatorname{coeff}_{x^{-1}}\left[4G\mu r^2s_r(\ell\cdot x')^2(1+c_1f)\right]
=-16GE R^3(\ell-1)(\ell+2).
$$

再乘 $b^0$、$D_-^{\rm up}/2=-4iM\omega/[(\ell-1)\ell(\ell+1)(\ell+2)]$ 与端点极点 $1/(-4iM\omega)$，恰好得到（16）的电部分。Mathematica 对任意整数 $\ell\ge2$ 的残差为零。这也说明不能丢掉 $c_1$：它改变最后的角动量多项式。

一般 $j\ne0$ 的原文结果为

$$
\begin{aligned}
Z^H_{\ell m,+2}\sim{}&-16\pi GE(2M)^3Y_0^{\ell m}(\pi/2,0)
 \sqrt{\frac{(\ell-1)(\ell+2)}{\ell(\ell+1)}}\\
&+\frac{16i\pi GL(2M)^2\partial_\theta Y_0^{\ell m}(\pi/2,0)}
 {\sqrt{\ell(\ell^2-1)(\ell+2)}}.
\end{aligned}
$$

第一项只含 $\ell+m$ 偶数模，第二项为奇数模。一般轨道所有源项的组合与全区域匹配未独立重做；它们在这里仍是明确引用的源结果，而非由径向子例证明。

## 3. 从 Weyl 振幅积分回度规，补上 Teukolsky 不见的 trace

在已固定的 NU／锁视界条件下，原文的运动学重建式是

$$
\Delta(r)^2\Psi_0\sim(2M)^3(1-4M\partial_v)\partial_v\bar h,
\qquad \bar h=m^Ah_{AB}m^B.
$$

若 $\bar h=(4G/2M)\int(d\omega/2\pi)e^{-i\omega v}\sum W^H_{\ell m,+2}{}_2Y_{\ell m}$，则

$$
Z^H_{\ell m,+2}=-4iG\omega(2M)^3(1+4iM\omega)W^H_{\ell m,+2}.
$$

有限非零的 $Z^H(0)$ 因此产生 $W^H\sim iZ^H(0)/[4G\omega(2M)^3]$。这个传递系数已复算；$1/\omega$ 是早晚之差的信号，但其单独 Fourier 反变换仍须指定零频处方／常数模式。作者结合未来正则条件完成重建，而不是仅靠符号 $1/\omega$ 决定全部时间演化。

对单位圆球 $\gamma$ 取 $\epsilon_{\theta\phi}=+\sin\theta$，定义入射点 $\hat x=(1,0,0)$、$\vec L=(0,0,L)$。角向求和后（26–27）

$$
\Delta h^{\rm TT}_{AB}=D_AY_B+D_BY_A-\gamma_{AB}D\cdot Y,
\quad Y_A=D_Ay+\epsilon_A{}^BD_Bz,
$$

$$
y=8GME\log(1-\hat x\cdot\hat n),\qquad
z=-2G(\vec L\cdot\hat n)\log(1-\hat x\cdot\hat n).
$$

这里 TT 只是球面无迹部分。$\ell=0,1$ 不由 spin-2 Teukolsky 数据独立恢复；尤其面积必须另解约束。$vv$ Einstein 方程给

$$
(1-4M\partial_v)\partial_v H=256\pi GM^3T_{vv},\quad
H=\gamma^{AB}h_{AB},\quad
T_{vv}|_H=\frac E{(2M)^2}\delta(v)\delta^{(2)}(\hat x,\hat n).
$$

排除未来指数增长、过去取零，得到

$$
H=64\pi GME\delta^{(2)}(\hat x,\hat n)
 [\Theta(-v)e^{v/(4M)}+\Theta(v)].
$$

它在 $v=0$ 连续，$H'$ 从过去的 $16\pi GE\delta^{(2)}$ 跳到零，故 $-4MH''$ 恰给所需的 $64\pi GME\delta(v)\delta^{(2)}$。分段解及跳跃系数已复算。提前响应是事件视界定义的结果，不是物质源违反因果性。

还要保留球面 Green 函数的零模扣除：

$$
D^2\log(1-\hat x\cdot\hat n)=4\pi\delta^{(2)}(\hat x,\hat n)-1.
$$

在 $q=\hat x\cdot\hat n\ne1$ 处计算 $\partial_q[(1-q^2)\partial_q\log(1-q)]=-1$；小帽边界通量为 $4\pi$。两者合起来才有零积分。于是 $D\cdot Y=32\pi GME\delta^{(2)}-8GME$，把 trace 加回去后得到主结论

$$
\boxed{\Delta h_{AB}=8GME\gamma_{AB}+D_AY_B+D_BY_A.}
$$

$\Delta A=\frac12\int\gamma^{AB}\Delta h_{AB}d\Omega=32\pi GME$。发散的梯度向量要按分布理解；若粗暴抹去入射点，面积和荷都会算错。结合 $\kappa=1/(4M)$，$\kappa\Delta A/(8\pi G)=E$，第一定律系数已复算。

## 4. 为何是 superrotation，换成 Bondi gauge 又为何变样？

NU 残余向量的三个函数为 $T(v,x)$、$\mathcal Y^A(v,x)$、$\mathcal X(v,x)$。锁视界和未来正则要求 $\mathcal X=0$、$\partial_v\mathcal Y=0$，但不要求 $T$ 时间无关。在视界上

$$
\delta_\chi h_{AB}=(2M)^2(D_A\mathcal Y_B+D_B\mathcal Y_A).
$$

故取 $\mathcal Y_A=Y_A/(2M)^2$ 就产生主结论的导数项；supertranslation $T$ 对该诱导度规作用为零。面积增量仍是独立的常数模式。面积重标后的度规变化 $\Delta[(16\pi M^2)g_{AB}/A]$ 仅剩 $D_AY_B+D_BY_A$。

共同施加一次时间无关 superrotation 会同时移动早晚真空，不改变二者差；“记忆可解释为两个真空之间的 superrotation”与“记忆对共同作用不变”不矛盾。这里的 $Y$ 在穿入点有 Green 函数奇性，也不能不加说明地把它视为处处光滑的小规范变换。

§VI 改用 Bondi gauge：$h_{rr}=h_{rA}=\gamma^{AB}h_{AB}=0$。$r$ 是面积半径，不能再同时锁定 $h_{vv}=0$；视界移到 $2M+\delta r_H$，角标签沿生成线漂移。因此几何记忆张量不是单纯 $\Delta h_{AB}/2$，而是

$$
\Delta_{AB}=\frac12\Delta h_{AB}
 -2M\int dv\,D_AD_Bh_{vv}+(2M)^2\gamma_{AB}\Delta h_{vv}.
$$

其中 $4M\partial_vh_{vv}-D^2h_{vv}=64\pi GM^2T_{vv}$。原文给出按 Legendre 模衰减的迟滞解；每个 $\ell$ 模衰减率为 $\ell(\ell+1)/(4M)$，$\ell=0$ 则保留常数。度规分量 $\Delta h_{AB}$ 在此 gauge 只剩磁部分；电和 trace 进入上式的 $h_{vv}$ 项。比较两种 gauge 时，必须比较同一批生成线定义的 $\Delta_{AB}$，不能比较两张坐标球上同名的 $h_{AB}$。

## 5. 磁荷平衡：高 multipole 记忆不等于角动量增量

对散度为零的测试向量 $\widetilde{\mathcal Y}_A=\epsilon_A{}^BD_B\widetilde z$，§VII 的 surface charge 为

$$
Q_{\widetilde{\mathcal Y}}=\frac{(2M)^2}{16\pi G}
 \int d\Omega\,\widetilde{\mathcal Y}^A\partial_rh_{vA},
$$

$$
\partial_v Q_{\widetilde{\mathcal Y}}=
\int d\Omega\,\widetilde{\mathcal Y}^A
\left[-(2M)^2T_{vA}+\frac{\partial_vD^Bh_{AB}}{16\pi G}\right].
$$

第一项是 hard 物质通量，第二项积分后是 soft 记忆。对 $\widetilde z$ 的 $\ell\ge2$ 模，作者的有源解给 $\Delta Q=0$，于是

$$
\int d\Omega\,D^A\widetilde{\mathcal Y}^B\Delta h_{AB}
=-16\pi G(2M)^2\int d\Omega dv\,\widetilde{\mathcal Y}^AT_{vA}.
$$

这个等式含有两次不同操作：先积分通量平衡，再对球面导数分部积分，所以符号不能凭“soft=hard”猜。

本次用单位球面的精确分量计算，在光滑区复算了

$$
D^B(D_AY_B+D_BY_A)=\epsilon_A{}^BD_B(D^2+2)z,
\qquad Y_A=\epsilon_A{}^BD_Bz,
$$

以及 trace 为零。另作一个含奇点贡献的投影检验：取 $\widetilde z=n_xn_z$，它是 $\ell=2$ 模。在入射点，$\widetilde{\mathcal Y}\cdot(\vec L\times\hat n)=L$；左侧通过 $D^2\widetilde z=-6\widetilde z$ 化为 $24\int\widetilde z z\,d\Omega$。围绕 $x$ 轴积分时

$$
\int\widetilde z z\,d\Omega=-2\pi GL\int_{-1}^1q(1-q^2)\log(1-q)dq
=\frac{2\pi GL}{3},
$$

故左右均为 $16\pi GL$。这个检查同时固定了磁势、$\epsilon_{\theta\phi}$ 与 hard 源的相对符号；不只是检查张量形式。

$\ell=1$ 的测试向量是 Killing，soft 项反而为零，hard 项给真正的 $\Delta J=L$。不要把“$\ell\ge2$ 荷差为零”读成没有记忆，也不要把面积模式混入 spin-2 模。

## 6. 电磁对照、可用范围与尚未复算的输入

附录 B 用同一 Green 函数求 $s=+1$ Maxwell 模，约定 $\nabla_\mu F^{\mu\nu}=-4\pi J^\nu$，得到

$$
\Delta A_A=-q_eD_A\log(1-\hat x\cdot\hat n),\qquad
\Delta A_A=\int dv\,F_{vA}
$$

（视界取 $A_v=0$）。与使用 $q$ 的另一种电荷归一化比较时 $q=4\pi q_e$。它只有电部分；$s=0$ 标量却不是简单换自旋的同一故事：近视界端贡献消失，主导项来自 $\ell=0$ 的 $\log\omega$，不能机械套用 $1/\omega$ 记忆重建。

本笔记独立复现了近视界轨道、径向入射的任意 $\ell$ 电振幅、trace 分布解与面积第一定律、球面磁张量恒等式及一个高 multipole 荷平衡。一般非零 $j$ 的全 Teukolsky 源组合、两 helicity 的完整求和、从完整 Barnich–Brandt 二形式到（46）的全部边界化简，仍采用原文结果；未刊的补充计算不能算已读证据。

这是一阶、点粒子、Schwarzschild、真正穿越事件视界的结果，不是一般双黑洞并合或非线性 gravitational-wave memory 的证明。对当前工作最可移用的对象是带零模扣除的球面 Green 函数、NU／Bondi 间几何记忆的映射，以及磁荷的 hard/soft 分解；若要用于有限区域拼接，须保留视界生成线的识别与未来边界条件，不能仅匹配两个坐标度规。
