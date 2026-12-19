---
paper id: 2612.15062v1
title: "Entanglement Entropy in Bosonic BCFT₂"
authors:
  - Yongbin Du
publication date: 2026-12-09T14:27:41Z
abstract: |-
  For a noncompact massless scalar BCFT, replica Fourier decomposition and doubling express the two-interval Rényi moments in terms of period determinants for Dirichlet and Neumann boundaries. The single-interval case gives distinct late-time matter entropy gains on a fixed two-sided JT background. The paper compares the two-interval result with a harmonic chain.
comments: "38 PDF pages"
url: https://arxiv.org/abs/2612.15062v1
summary: "A free-field sewing benchmark in which the local twist OPE stays fixed but admissible cycles and the Neumann infrared mode change the trace."
tags: []
---

# 相同局域 OPE，两套缝合周期

[v1](https://arxiv.org/pdf/2612.15062v1)：正文 p. 1 是 PDF p. 2；下文两种页码相差 1。可用作区域量子化的自由标量基准：在同一个体算子、同一个 twist OPE 下，只换物理边界条件，两个不相交区间的 replica 权就改变。原因不在局部缝端的 twist 权重，而在允许施加零积分的全局路径和 Neumann 的 IR 模。此计算不涉及动力学引力的边缘 Hilbert 空间。

§2 在 $X>0$ 取实非紧致无质量标量，Lorentzian 作用量 $-\int\sqrt{-g}(\nabla\phi)^2/(8\pi)$；欧氏坐标 $\zeta=X+iY$，$\phi|_{X=0}=0$（D）或 $\partial_X\phi|_{X=0}=0$（N）。比较时固定同一 $\epsilon$ UV cutoff 与每端点 $C_n$。切开正实轴 $[u_1,v_1]\cup[u_2,v_2]$，$0<u_1<v_1<u_2<v_2$，跨割缝 $j\to j+1$，于是 $\widetilde\phi_k=n^{-1/2}\sum_j e^{2\pi ikj/n}\phi_j$ 得 $e^{-2\pi ik/n}$，反向同理。为先将 $k$ 与 $n-k$ 当作独立场，临时取两套实场组成的 complex theory，最终对因子化后的 replica moment 开平方；$k=n$ 无 twist，在有 IR 处方的归一化中消去。单个复扇区 $a=k/n$ 的 $h_a=\bar h_a=a(1-a)/2$，$\sum_{k=1}^{n-1}h_{k/n}=(n-1/n)/12=\Delta_n$（Mathematica 核对）。开平方后一个实 replica twist 的全维数正是 $\Delta_n$。

## 八个端点上的局部 Green 函数

§2.2 与附录 A：$G_a(z,w)=\langle\partial_z\Phi(z)\partial_w\bar\Phi(w)\rangle_a$ 已除 twist 相关函数；近对角 $-2/(z-w)^2$。在虚轴上 $\partial\Phi=s\bar\partial\Phi$，$s=+1$ 为 D（切向导数为零），$s=-1$ 为 N（法向导数为零）。因此镜像点 $-\bar z$ 的全纯导数用 $s$ 倍物理反全纯导数，两个参数同时反射时 $s^2=1$。扩到整平面后的交替 twist/anti-twist 端点为

$$t=(-v_2,-u_2,-v_1,-u_1,u_1,v_1,u_2,v_2),\qquad \lambda_i=\begin{cases}a&i\text{ odd},\\1-a&i\text{ even}.\end{cases}$$

记 $Q_\pm(z)=\prod_{i\in\pm}(z-t_i)$，$Q=Q_+Q_-$，$f_a(z)=\prod_i(z-t_i)^{-\lambda_i}$（主值延拓）。除去 $f_a(z)f_{1-a}(w)$ 后端点不再分支；这个因子的局部幂是单值条件容许且高于 $-1$ 的最奇异幂，更低者不符合 twisted ground state 的 OPE。无穷远的导数权要求 $G_a=O(z^{-2})$，除去 $f_a\sim z^{-4}$ 只剩二次增长。取

$$G_a=-2f_a(z)f_{1-a}(w)\left[\frac{aQ_+(z)Q_-(w)+(1-a)Q_+(w)Q_-(z)}{(z-w)^2}+A_a(z,w)\right],$$

$A_a$ 对两个自变量分别至多二次。用 $X=Q_+(z)Q_-(w)/(Q_+(w)Q_-(z))$，分子乘分支因子变成 $aX^{1-a}+(1-a)X^{-a}=1+a(1-a)(\log X)^2/2+\cdots$，线性项确实没有（已用 Mathematica 展开）。所以 $-\tfrac12\lim_{w\to z}(G_a+2/(z-w)^2)$ 给

$$\langle T(z)\rangle_a=h_a(Q_+'/Q_+-Q_-'/Q_-)^2+A_a(z,z)/Q(z).$$

这解释双极点的权重为何不依赖 D/N；简单极点才需全局输入。物理端点 $x$ 移动时镜像 $-x$ 反向移动，须取 $\partial_{t(x)}-\partial_{t(-x)}$，不能仅取右半平面的 residue。

## 哪些 period 消失，以及为何给行列式

附录 A.2–3（正文 pp. 28–35，PDF pp. 29–36，尤其 Fig. 8 与 (A.33)、(A.45)–(A.46)）：实非紧致场在原 replica 面单值，闭圈上 $\oint d\Phi=0$，无 winding。D 还给两端落在不同物理边界分量上的相对路径 $\int d\Phi=0$。对物理路径 $L$，镜像 $\sigma(L)$ 上 $dz=-d\bar\zeta$，所以倍增圈取 D 的 $L-\sigma(L)$、N 的 $L+\sigma(L)$。标七个连续实区间的片间圈 $\delta_1,\ldots,\delta_7$，$\delta_1+\delta_3+\delta_5+\delta_7=0$，$\sigma(\delta_j)=-\delta_{8-j}$。绕第一段与跨两段的路径分别给 D 的 $\delta_3+\delta_5,\delta_2+\delta_6$ 和 N 的 $\delta_3-\delta_5,\delta_2-\delta_6$。第三行不同：D 从边界到边界的相对路径给 $\delta_4$；N 绕两段合起来得 $\delta_5+\delta_7$。

基微分 $z^p f_a(z)dz$，$p=0,1,2$：分支处 $z-t_i=\xi^n$，它含 $\xi^{n-1-n\lambda_i}d\xi$，对 $a=k/n$ 无极点；无穷处是 $O(\xi^{2-p})d\xi$。用同一权 $x^p\prod_i|x-t_i|^{-\lambda_i}$ 分别在 $I_m=(t_{2m-1},t_{2m})$ 和 $g_m=(t_{2m},t_{2m+1})$ 积分得行向量 $K_m,L_m$。主支从上侧行进时相位 $e^{-i\pi\sum_{t_i>x}\lambda_i}$；每个片间圈的返回支比前行支多 $e^{-2\pi ia}$，即使 gap 上的两支在平面图上没有跳跃。将 (A.33) 的圈组合、(A.42) 的上侧相位及行归一化合并为

$$W^{(D)}=\frac{\sin\pi a}{\pi}\begin{pmatrix}K_2-K_3\\L_1+L_3\\L_2\end{pmatrix},\qquad W^{(N)}=\frac{\sin\pi a}{\pi}\begin{pmatrix}K_2+K_3\\L_1-L_3\\K_4-K_3\end{pmatrix}.$$

去掉 $w$ 依赖的共同因子后，约束为 $W\mathbf A(w)=-\mathbf J(w)$，$J_r$ 是同一圈上的 $f_a(z)P(z,w)/(z-w)^2$（$P$ 是 $G_a$ 的显示分子）。将 $Q_\pm(w)$ 在 $z$ 展至线性，极部恰合成 $\partial_z[Q(z)f_a(z)/(w-z)]$，余下是 quartic 的二阶 Taylor remainder 除以 $(w-z)^2$，故 $\mathbf J$ 对 $w$ 至多二次。整数 replica 上倍增属为 $3(n-1)$；作者以镜像同奇偶周期子空间为 Lagrangian，用 Riemann 双线性关系证明若 $W\mathbf b=0$，扇区微分所有同奇偶周期（由这些圈及其各片移位给出）为零，故 $i\int \omega\wedge\overline\omega/2=0$，只能 $\omega=0$。

要算 residue 只需 $\mathbf J(t_i)$。把 $P(z,t_i)/[(z-t_i)^2Q'(t_i)]$ 除开为 $\lambda_i[(z-t_i)^{-1}+\varpi_i(z)]$，其中 $\varpi_i$ 是二次多项式且 $\varpi_i(t_i)=\sum_{j\ne i,\;s_j=s_i}(t_i-t_j)^{-1}$。记 $\mathbf c_i$ 为 $f_a(z)/(z-t_i)$ 的带同行归一化周期，绕开分支点而不直接在实段作发散积分。对 $W$ 求端点导数，$\partial_{t_i} f_a=\lambda_i f_a/(z-t_i)$，再用 $z^p/(z-t_i)=t_i^p/(z-t_i)+\sum_{q<p}t_i^{p-1-q}z^q$，得到

$$\partial_{t_i}W=\lambda_i[\mathbf c_i(1,t_i,t_i^2)+WU_i],\qquad \partial_{t_i}\log|\det W|=\lambda_i(1,t_i,t_i^2)W^{-1}\mathbf c_i$$

（实 $a$，$\operatorname{tr}U_i=0$）。于是 $A_a(t_i,t_i)/Q'(t_i)$ 是这个导数与 $\lambda_i\varpi_i(t_i)$ 之和取负。局部平方的简单极点为同类 $+a(1-a)$、异类 $-a(1-a)$，加 period 的多项式贡献后同类 $a(1-a)-\lambda_i=-\lambda_i^2$，异类不变。Ward 方程积成 (2.81)–(2.82)：

$$\mathcal Z^{(\alpha)}(a;t)=\frac{\prod_{i<j}|t_i-t_j|^{-\lambda_i\lambda_j}}{|\det W^{(\alpha)}(a;t)|},\qquad \operatorname{Tr}\rho_A^n\big|_{\rm geom}=C_n^4\epsilon^{4\Delta_n}\left[\prod_{k=1}^{n-1}\mathcal Z^{(\alpha)}(k/n;t)\right]^{1/2}.$$

使用作者按单区间匹配选的常数 $c_a=1$；Ward 微分本身不固定这类常数。尺度核对：$t\mapsto\ell t$ 令三列按 $\ell^{p-3}$ 缩放，$\det W$ 按 $\ell^{-6}$；分子按 $\ell^{-6-4a(1-a)}$，所以整个平方根按 $\ell^{-4\Delta_n}$，恰与四个 UV 因子配合。Mathematica 在 $[2,4]\cup[6,9]$ 用 $x=l+(r-l)\sin^2\theta$ 计算端点可积周期，$a=1/2$ 时 $\det W_D\simeq-1.6610856\,10^{-5}$、$\det W_N\simeq-1.6275254\,10^{-5}$，验证四割线关系（残差 $<10^{-23}$）和 $a=1/3,2/3$ 的交换对称；另测 $a=1/2+i/4$ 时两行列式实且非零。这些样点不证明复条带的无零点。

# 从 Rényi 到 von Neumann：UV 归一化与 IR 模

单区间 $[u,v]$ 的圆盘变量 $x=(v-u)/(v+u)$、$r=x^2$；倍增四端点 $(-v,-u,u,v)$。取正文 p. 14（PDF p. 15）的 Möbius 坐标 $(\xi+u)(u+v)/[2u(\xi+v)]$ 将中央 gap 送到 $[0,1]$，变换后的积分是 $\int_0^1 y^{a-1}(1-y)^{-a}(1-(1-r)y)^{-(1-a)}dy$ 乘相应常数（可交换 $a\leftrightarrow1-a$）；N 的 cut 给同类 Euler 积分而自变量 $r$。用 $B(a,1-a)=\pi/\sin\pi a$ 得 $W_D=F_a(1-r)/(u+v),W_N=F_a(r)/(u+v)$，$F_a={}_2F_1(a,1-a;1;\cdot)$。与距离分子相除给 $\mathcal P^{-2h_a}/F_a(y_\alpha)$，其中 $\mathcal P=4uv(v-u)^2/(u+v)^2$；加 UV 后用 $P=\mathcal P/\epsilon^2$。Mathematica 对 $u=2,v=5,a=1/3$ 直接积分，两侧同超几何式的绝对差小于 $10^{-13}$。

Neumann 的全局 shift 未被固定。先给 IR 处方才有态；导数 $G_a$ 看不到 IR 模。按原文小质量谐链的处方，Rényi 要另加 $\log n/[2(n-1)]+\tfrac12\log 2+\tfrac12\log\Lambda$。其中 $\Lambda=\pi^{-1}\int_0^\pi[m^2+4\sin^2(k/2)]^{-1/2}dk=2K(4/(m^2+4))/(\pi\sqrt{m^2+4})\sim\pi^{-1}\log(8/m)$（$K$ 用 parameter 约定）；$n\to1$ 后首项为 $1/2$。所以把 $m$ 送零后仍称绝对熵有限是不对的。可在同一处方下比较几何熵差；不同区域并集未必使每个熵组合都消掉该常数，例如 $S_A+S_B-S_{A\cup B}$ 中三个常数的符号是 $+,+,-$。

两区间的 (2.94)–(2.95) 以 $f(a)=\log\mathcal Z(a)$ 走 $a=1/2+is$：$S=4C'_1-\frac\pi2\int_0^\infty f(1/2+is;t/\epsilon)\operatorname{sech}^2(\pi s)ds+S_{\rm zero}$。实 $a$ 公式中的模要先选行列式的恒号（样点两行列式都负）和实轴上对应的对数支，续的是该解析表达式，不能把复模擅当全纯函数。镜像交换 $a\leftrightarrow1-a$ 与实轴反射帮助选支，但整数 replica 的 Riemann 双线性证明不控制整个复条带的零点与增长。原文积分依赖所引的轮廓延拓假设；这里复核了权函数对 $a(1-a)$ 的积分为 $1/3$，未证明这些解析条件对所有区间成立，也未独立重算表中整条 von Neumann 曲线。做缝合基准时整数 Rényi 公式可不依赖这一步。

# JT 的晚时极限和谐链对照

§3.1（正文 pp. 16–19，PDF pp. 17–20）：忽略反作用，JT 中 $f(r)=(r^2-r_h^2)/L^2$、$\kappa=r_h/L^2$、$\sigma=(2\kappa)^{-1}\log[(r-r_h)/(r+r_h)]$。欧氏 $w=e^{\kappa(\sigma+i\tau)}$ 把两外区制备变成同一圆盘；左右物理时钟同向，但 Killing 时间相反。$p=e^{\kappa\sigma(r_0)}$；继续到 $w_+=pe^{\kappa t},\bar w_+=pe^{-\kappa t}$，$w_-=-pe^{-\kappa t},\bar w_-=-pe^{\kappa t}$，故

$$\eta=\frac{4p^2\cosh^2\kappa t}{(1+p^2e^{2\kappa t})(1+p^2e^{-2\kappa t})}=\frac{(r_0^2-r_h^2)\cosh^2\kappa t}{r_h^2+(r_0^2-r_h^2)\cosh^2\kappa t}.$$

$\rho$ 为同一 IR 处方下的两侧纯态，取两外区的补集即两切点间单区间。圆盘 Weyl 因子给坐标 cutoff $(1-p^2)\epsilon/(2L)$，代入带 $1-\eta$ 的几何因子得到 $P_{\rm JT}=4L^2\eta/\epsilon^2$；Mathematica 核对了这两个代数变换。正文 (3.8) 的几何项是 $\log P_{\rm JT}/6$，另有 $-D'_1(y_\alpha)/2$ 和归一化常数，$y_D=1-\eta,y_N=\eta$。

设 $\delta=1-\eta$。D 的 $F_{is}(\delta)$ 级数给 $\operatorname{Im}\log F_{is}(\delta)=s\delta+(s-s^3)\delta^2/2+O(\delta^3)$。代入 $-D'_1/2=\pi\int ds\,s\operatorname{Im}\log F_{is}/\sinh^2\pi s$；Mathematica 给 $\pi\int s^2\operatorname{csch}^2\pi s=1/6$、四次矩 $1/30$，因此加项为 $\delta/6+\delta^2/15$。和 $\log(1-\delta)/6=-\delta/6-\delta^2/12+\cdots$ 相加，平台从下方以 $\delta^2/60$ 接近（$\delta\sim e^{-2\kappa t}$），不是 $e^{-2\kappa t}$ 的一阶尾。N 用 $F_a(1-\delta)\sim(\sin\pi a/\pi)\log(1/\delta)$（固定实 $0<a<1$ 的 zero-balanced 超几何函数）；每个扇区在 replica moment 有 $-1/2$ 幂，全部给 $[\log(1/\delta)]^{-(n-1)/2}$。原文延拓得减 IR 常数的增量有 $\tfrac12\log\log(1/\delta)\sim\tfrac12\log(\kappa t)$；连续的低维边界谱说明为什么 N 不同于 D 的 identity 平台，这个几何依赖不是被减掉的零模常数。和双侧 $2S_{\rm BH}$ 比较形式上需要 $\kappa t_\times\sim e^{4S_{\rm BH}}$，已超出原文估计的 $\kappa t_H\sim e^{S_{\rm BH}}$；这是固定背景、严格非紧致极限的外推，不是非微扰熵或 island 判定。

§3.2 的独立比对用 $H=(p^Tp+q^TVq)/2$，截取 $Q_A=(V^{-1/2})_A/2$、$P_A=(V^{1/2})_A/2$（$\hbar=1$），$\nu_i=\sqrt{\operatorname{eig}(Q_AP_A)}$ 后求和 $ (\nu_i+1/2)\log(\nu_i+1/2)-(\nu_i-1/2)\log(\nu_i-1/2)$。D 固定 $q_0=0$，N 用 ghost $q_0=q_1$，因而相同站点的 continuum cell 端点差半格；N 比对先减 $S_{\rm zero}$。两段各 80 站、$d=2\ldots1024$，论文 Tables 1–2 的差约 $10^{-5}$ 到 $3.2\times10^{-4}$，还配平了每端的 $C'_1$。对 koishi 的用途是先保持同一 UV 网格与 IR 处方，用 $W_D,W_N$ 测试区域 sewing code 的 D/N 和反射取向，再单独讨论没有公共 IR 处方的熵或动力学引力的接口；不能用去零模后的数值比对为后者背书。
