---
paper id: 2612.24893v1
title: A Noether-Theorem Formulation of the Holographic Gravitational Anomaly
authors:
  - Zhe Feng
  - Weizhen Jia
  - Jie-qiang Wu
publication date: 2026-12-15T17:06:20Z
abstract: |-
  In asymptotically AdS three-dimensional topologically massive gravity, the authors derive the finite Noether charge from the renormalized action including its boundary Lagrangian. A boundary two-form depending on the prescribed metric and symmetry data governs its nonconservation and gives the consistent diffeomorphism and Weyl anomalies. The finite charge agrees with the stress-tensor charge and its variation with the covariant phase space result for source-preserving symmetries.
comments: "16 pages; published version"
url: https://arxiv.org/abs/2612.24893v1
summary: "固定源下反常改变有限荷而不改变荷差；开放切口须保留 gCS 端点项，离壳径向约束的符号需修正。"
tags: []
---

# 有限荷不守恒时，哪一个 Hamiltonian 与切片无关？

在同一个边界度规 $q=g^{(0)}$ 上取两个 TMG 解 $g,\bar g$，用同一场无关的渐近向量 $\xi$ 保持 $q$。Feng、Jia、Wu 的 [§III (12)–(18)](https://arxiv.org/html/2612.24893v1#S3) 给出

$$
 H_\xi[g;\Sigma_f]-H_\xi[g;\Sigma_i]=\int_{\Gamma_{if}}\boldsymbol\nu_\xi[q].
$$

所以 $H_\xi[g;\Sigma]-H_\xi[\bar g;\Sigma]$ 守恒。它与 $H_\xi[g;\Sigma]$ 在每一片上生成同一运动，但相差的数可以依赖切片。这里固定的是整个源历史、边界作用量和截面的识别。若只沿一条解的演化把 $q$ 也当成可变数据，就不能在场空间中令 $\delta\boldsymbol\nu_\xi=0$。

下文附录公式按 [v1 HTML](https://arxiv.org/html/2612.24893v1) 连续编号；[PDF v1](https://arxiv.org/pdf/2612.24893v1) 正文页码与文件页码相同，附录另编号。式 (8)、(19)–(20) 的离壳比较见末节。

## 作用量及其时间端点

AdS 半径取一，$a,b=0,1$。在 $z\ge z_c$ 一侧取外法向，FG 规范中 $n=-z\partial_z$，$K_{ab}=\tfrac12\mathcal L_n\gamma_{ab}$。用 $D,\epsilon,R[q]$ 表示 $q$ 的导数、体积张量和标量曲率，波浪号表示截断壁的内禀量。按 [附录 A (25)–(28)](https://arxiv.org/html/2612.24893v1#A1)，写

$$
 g_{zz}=z^{-2}+u+o(1),\qquad zg_{za}=w_a+o(1),\qquad
 g_{ab}=z^{-2}q_{ab}+h_{ab}+o(1),\qquad h=q^{ab}h_{ab}.
$$

计算用到余项至少按某正幂衰减且可逐阶径向微分，比 (1) 的有界性强；例如 $\sin(\log z)$ 有界却不能取系数。这里没有打开独立的慢降 massive source 或对数源。

以 $\boldsymbol\Gamma^\mu{}_\nu=\Gamma^\mu{}_{\rho\nu}dx^\rho$ 记联络矩阵，(2)–(4) 的 $S=\int_M L+\int_\Gamma\ell$ 为二者合取截断极限，

$$
\begin{aligned}
 L&=\frac{R[g]+2}{16\pi G}\boldsymbol\epsilon^M+
 \frac{\operatorname{tr}(\boldsymbol\Gamma\wedge d\boldsymbol\Gamma+\frac23\boldsymbol\Gamma^3)}{32\pi G\mu},\\
 \ell_{z_c}&=\frac{2K-2+\log z\,\widetilde R-2z\log z\,\gamma^{ab}\widetilde D_a g_{zb}}{16\pi G}\boldsymbol\epsilon^{\Gamma_z}\\
 &\quad+\frac{z\gamma_{ac}\widetilde\Gamma^c{}_{bd}\gamma^{de}g_{ze}-z\log z\,\widetilde D_a g_{zb}}{32\pi G\mu}dx^a\wedge dx^b .
\end{aligned}
$$

即使最终置 $g_{za}=0$，若允许其变分，在变分前删掉第二行的 $g_{za}$ 项及最后一行会丢掉端点贡献。由

$$
 \delta\operatorname{CS}=2\operatorname{tr}(\delta\boldsymbol\Gamma\wedge\boldsymbol R)
 -d\operatorname{tr}(\boldsymbol\Gamma\wedge\delta\boldsymbol\Gamma),\qquad
 \delta\Gamma^\rho{}_{\mu\nu}=\tfrac12g^{\rho\lambda}(\nabla_\mu\delta g_{\nu\lambda}+\nabla_\nu\delta g_{\mu\lambda}-\nabla_\lambda\delta g_{\mu\nu}),
$$

第一项分部积分给 Cotton 张量和一个曲率端点。令 $P_{\mu\nu}=R_{\mu\nu}-Rg_{\mu\nu}/4$，$C_{\mu\nu}=\epsilon_{\mu\rho\sigma}\nabla^\rho P^\sigma{}_\nu$，则 (5)、(7)、(40) 按原文写为（$C$ 的相对号见末节）

$$
\begin{aligned}
 \delta L&=-\frac{E^{\mu\nu}\delta g_{\mu\nu}}{16\pi G}\boldsymbol\epsilon^M+d\Theta,\quad E_{\mu\nu}=G_{\mu\nu}-g_{\mu\nu}+\mu^{-1}C_{\mu\nu},\\
 \Theta&=\frac{g^{\rho\mu}\nabla^\nu\delta g_{\mu\nu}-\nabla^\rho(g^{\mu\nu}\delta g_{\mu\nu})}{16\pi G}\iota_{\partial_\rho}\boldsymbol\epsilon^M\\
 &\quad+\frac{2R_{\mu\rho}g^{\rho\sigma}\delta g_{\nu\sigma}-\Gamma^\rho{}_{\mu\sigma}\delta\Gamma^\sigma{}_{\nu\rho}}{32\pi G\mu}dx^\mu\wedge dx^\nu .
\end{aligned}
$$

在壁上 (6) 给出 Harlow–Wu 分解

$$
 (\Theta+\delta\ell)|_\Gamma=dc+\beta,\qquad
 \beta=-\frac{T^{ab}}{4\pi}\delta q_{ab}\boldsymbol\epsilon^{(0)},\qquad
 \theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c,\qquad \Omega_\Sigma=\delta\theta_\Sigma .
$$

$\partial\Gamma_{if}=-\partial\Sigma_f+\partial\Sigma_i$ 决定负号。$c$ 是原文粗体 $\mathbf C$，不是 Cotton 张量。本地对协变源的动量密度是 $-\sqrt{-q}\,T^{ab}/(4\pi)$。允许源变化时 $\Omega_f-\Omega_i=-\int_\Gamma\delta\beta$，不是下文的反常积分。

[附录 B (41)](https://arxiv.org/html/2612.24893v1#A2) 在固定 $q$ 时留下

$$
 c=\frac{1-2\log z}{16\pi G}\delta w^a\epsilon_{ab}dx^b+
 \frac{1-\log z}{32\pi G\mu}\delta w_a dx^a+o(1).
$$

这里保留截断面直至与体势相加。两项在此切片上均为场空间恰当形式，故 $\delta c=0$，但 $I_{X_\xi}c$ 未必为零。若允许 $\delta q$，还须保留式 (41) 的 $D\delta q$、$w\delta q$ 及联络项。后一项可直接从 $-\operatorname{tr}(\boldsymbol\Gamma[q]\wedge\delta\boldsymbol\Gamma[q])$ 算出。省略联络上的 $[q]$，令

$$
 \mathcal T^{abc}=\epsilon_d{}^b(\Gamma^{cda}-\Gamma^{adc})+
 \epsilon_d{}^c\Gamma^{abd}+(a\leftrightarrow b),\qquad
 \Gamma^{abc}=q^{be}q^{cf}\Gamma^a{}_{ef}.
$$

将上面的 $\delta\Gamma$ 代入，利用 $dx^a\wedge dx^b=-\epsilon^{ab}\boldsymbol\epsilon^{(0)}$，所得 $\tfrac14\mathcal T^{abc}D_c\delta q_{ab}$ 乘体积形式等于

$$
 -\tfrac14 D_c\mathcal T^{abc}\delta q_{ab}\boldsymbol\epsilon^{(0)}+
 d\left(\tfrac14\mathcal T^{abc}\delta q_{ab}\epsilon_{cd}dx^d\right).
$$

所以该项对 $T^{ab}$ 的贡献是 $D_c\mathcal T^{abc}/(32G\mu)$，对 $c$ 的贡献则是括号内的一形式除以 $32\pi G\mu$。这里按 (46)、(62) 取 $\delta q_{ab}$，不能把 (41) 末项的 $\delta g_{ab}$ 读成未重标度的壁度规变分。

## 次领阶数据与应力张量

以下是对 (8) 的一个独立整理。先从 FG 坐标 $(Z,X)$ 及其次领阶系数 $k_{ab}$ 出发，作

$$
 Z=z+\alpha z^3,\qquad X^a=x^a+\tfrac12z^2 w^a.
$$

由 $Z^{-2}dZ^2$ 与 $Z^{-2}q_{ab}dX^adX^b$ 的 $zz$ 分量得 $u=4\alpha+w^2$；切向分量给 $h_{ab}=k_{ab}+D_{(a}w_{b)}-2\alpha q_{ab}$。因而

$$
 k_{ab}=h_{ab}-D_{(a}w_{b)}+\tfrac12(u-w^2)q_{ab},\qquad k=h-D_aw^a+u-w^2 .
$$

在 FG 中 $K_{ab}=Z^{-2}q_{ab}+o(1)$、$K=2-Z^2 k+o(Z^2)$，故 $K\gamma_{ab}-K_{ab}-\gamma_{ab}\to k_{ab}-q_{ab}k$。按上述动量符号换成 $T$，再把 (8) 的奇宇称项对称化，利用 $\epsilon_{(ab)}=0$，得

$$
 T^{ab}=\frac{q^{ab}k-k^{ab}}{4G}+
 \frac{\epsilon^a{}_c k^{bc}+\epsilon^b{}_c k^{ac}}{8G\mu}
 +\frac{D_c\mathcal T^{abc}}{32G\mu}.
$$

这只是将 (8) 重组，没有假设 consistent 应力张量在任意边界重参数化下协变。迹方程 $R[g]=-6$ 给 $k=-R[q]/2$，即 (36) 的 $h=-R[q]/2-u+D_aw^a+w^2$。奇宇称的 $k$ 项无迹；不能由此删掉最后的纯源项。

## 从作用量变换求有限荷

记 $Y^a=\xi^{(0)a}$、$\sigma=\xi^{(1)z}$，$\xi^a=Y^a+O(z^2)$，$\xi^z=z\sigma+O(z^3)$。$I_{X_\xi}\delta g=\mathcal L_\xi g$，于是

$$
 I_{X_\xi}\delta q_{ab}=D_aY_b+D_bY_a-2\sigma q_{ab}.
$$

保源要求 $Y$ 是共形 Killing 向量且 $\sigma=D_aY^a/2$。对于一般变源变换，联络的非张量部分 $\partial_\mu\partial_\nu\xi^\rho$ 在 CS 拉氏量中给出全导数：以 $U^\rho{}_\sigma=\partial_\sigma\xi^\rho$ 记，

$$
 I_{X_\xi}\delta L=d(\iota_\xi L+\Xi_\xi),\qquad
 \Xi_\xi=\frac{\operatorname{tr}(U d\boldsymbol\Gamma)}{32\pi G\mu},\qquad
 (\iota_\xi L+\Xi_\xi+I_{X_\xi}\delta\ell)|_\Gamma=d\boldsymbol\mu_\xi+\boldsymbol\nu_\xi .
$$

(43) 的 $\boldsymbol\mu_\xi$ 是一形式。余下的 (44) 为

$$
 \boldsymbol\nu_\xi=\frac{\boldsymbol\epsilon^{(0)}}{32\pi G}\left[
 \mu^{-1}\epsilon^{cd}\partial_b\partial_c\Gamma^b{}_{da}Y^a+
 \left(-2R[q]+\mu^{-1}\epsilon_a{}^bD^c\Gamma^a{}_{bc}\right)\sigma\right].
$$

偶宇称系数可直接看出：$K^a{}_b=\delta^a_b+z^2 A^a{}_b+o(z^2)$ 时 $-\operatorname{tr}K^2+(\operatorname{tr}K)^2-2\operatorname{tr}K+2$ 的常数项与 $z^2\operatorname{tr}A$ 系数都为零。$\widetilde R\sim z^2R[q]$，$n\cdot\xi\sim-\sigma$，壁面积元给 $z^{-2}$。奇宇称项的 $Y$ 系数来自将 $\partial_bY^a$ 从联络导数上分离；例如 $\epsilon^{cd}\partial_bY^a\partial_d\Gamma^b{}_{ac}$ 去掉散度后正是 $\epsilon^{cd}Y^a\partial_b\partial_c\Gamma^b{}_{ad}$。

令 $B_\xi[\Sigma]=\int_\Sigma(\iota_\xi L+\Xi_\xi)-\int_{\partial\Sigma}\boldsymbol\mu_\xi$。比较同一个 $I_{X_\xi}\delta S$ 的两种展开（[附录 D (53)–(60)、(64)](https://arxiv.org/html/2612.24893v1#A4)），得

$$
\begin{aligned}
 H_\xi&=I_{X_\xi}\theta_\Sigma-B_\xi[\Sigma],\\
 H_\xi[f]-H_\xi[i]&=\int_\Gamma\boldsymbol\nu_\xi+\frac1{4\pi}\int_\Gamma T^{ab}\delta_\xi q_{ab}\boldsymbol\epsilon^{(0)}+
 \frac1{16\pi G}\int_M E^{\mu\nu}\mathcal L_\xi g_{\mu\nu}\boldsymbol\epsilon^M.
\end{aligned}
$$

在保源解空间上，$\mathcal L_{X_\xi}\theta_\Sigma=\delta B_\xi[\Sigma]$，故 $\delta H_\xi=-I_{X_\xi}\Omega_\Sigma=\Omega_\Sigma(\delta,X_\xi)$。这里需 $\delta\xi=0$，且 $\mathcal L_\xi E=0$ 在解上成立。若采用随解补偿的 FG 向量，必须另外处理 $\delta\xi$。

用 $\nabla_\mu E^{\mu\nu}=0$ 把体项写成散度，$E^{\mu\nu}\mathcal L_\xi g_{\mu\nu}=2\nabla_\mu(E^{\mu\nu}\xi_\nu)$。同样，壁上

$$
 -\frac1{4\pi}T^{ab}\delta_\xi q_{ab}=\frac1{2\pi}\left[(D_aT^{ab})Y_b+\sigma T^a{}_a-D_a(T^{ab}Y_b)\right].
$$

在 (53)、(54) 中分离端面与壁，按原文 $\boldsymbol\epsilon_\mu=2\iota_{\partial_\mu}\boldsymbol\epsilon^M$，得到 (68)–(70)：

$$
\begin{aligned}
 H_\xi&=\frac1{16\pi G}\int_\Sigma E^{\mu\nu}\xi_\nu\boldsymbol\epsilon_\mu-
 \frac1{2\pi}\int_{\partial\Sigma}T^{ab}Y_b\epsilon_{ac}dx^c,\\
 \int_\Gamma\boldsymbol\nu_\xi&=-\frac1{16\pi G}\int_\Gamma E^{\mu\nu}\xi_\nu\boldsymbol\epsilon_\mu+
 \frac1{2\pi}\int_\Gamma\left[(D_aT^{ab})Y_b+\sigma T^a{}_a\right]\boldsymbol\epsilon^{(0)}.
\end{aligned}
$$

取壁内紧支撑、独立的 $Y,\sigma$ 才能分别读出两条 Ward 恒等式。只代保源参数不足以分离迹和散度。$Y=0$ 时闭截面上没有独立 Weyl 荷；在严格 Dirichlet 空间上此时还要求 $\sigma=0$。改变源的纯 Weyl 变换并不因此成为该空间上的零方向。

## 闭截面等式与开区间端点

按 (59)–(60)，去掉体约束后的被积式为 $Q_\xi-I_{X_\xi}c+\boldsymbol\mu_\xi$。其中

$$
 Q^{\rm CS}_\xi=\frac{(-4R_{\mu\nu}+Rg_{\mu\nu})\xi^\nu+
 \nabla_\rho\xi^\sigma\Gamma^\rho{}_{\mu\sigma}}{32\pi G\mu}dx^\mu .
$$

把 (61)–(62) 代入。设 $b_a=\lim z^{-1}q_{ab}\partial_z(\xi^b-Y^b)$，则 $\delta_\xi w_a=b_a+D_a\sigma+\mathcal L_Yw_a$。$Q_\xi$ 中的 $b_a$ 被 $-I_{X_\xi}c$ 抵消，$\log z\,\delta_\xi w_a$ 被 $\boldsymbol\mu_\xi$ 抵消。抽出 $1/(32\pi G\mu)$ 后，三项中 $w_a\sigma$ 的系数为 $2-4+2=0$，$D_a\sigma$ 却留下 $-2$。这里按 (62) 第一行取 $4zg_{za}\sigma$，末行若照排印漏去 $z$ 则不相消。余下的 $w$ 导数为

$$
\begin{aligned}
 &-Y^bD_aw_b-2Y^bD_bw_a+2Y_aD_bw^b+w_bD_aY^b\\
 &\qquad=2(Y_aD_bw^b-Y^bD_bw_a-Y^bD_aw_b)+D_a(w_bY^b).
\end{aligned}
$$

用 [附录 C (51)–(52)](https://arxiv.org/html/2612.24893v1#A3) 收集仅含联络和 $Y,\sigma$ 的项，及 $\epsilon^a{}_c\epsilon_{ad}=-q_{cd}$，得到 (63) 倒数第二行。对有向区间 $I=[p_-,p_+]$，在作者的代表元下为

$$
 \int_I(Q_\xi-I_{X_\xi}c+\boldsymbol\mu_\xi)_{\rm CS}
 =-\frac1{2\pi}\int_I T^{ab}_{\rm CS}Y_b\epsilon_{ac}dx^c
 +\frac{[w_bY^b-2\sigma]_{p_-}^{p_+}}{32\pi G\mu}.
$$

原文在光滑闭曲线上丢掉最后一项。将同一曲线拆成两段时，只要端点方向相反且 $w,Y,\sigma$ 有相同的单侧值，它们仍相消。单独给每段加独立参考系或换一个恰当形式代表元，端点指派会变。这一式没有构造任意开区间的可微 Hamiltonian。

[附录 E (73)–(80)](https://arxiv.org/html/2612.24893v1#A5) 从体辛流出发。场空间 Lie 导数和形式的时空 Lie 导数相差

$$
 \Pi_\xi=-\frac{\operatorname{tr}(dU\wedge\delta\boldsymbol\Gamma)}{32\pi G\mu},\qquad
 \Pi_\xi-\delta\Xi_\xi=d\boldsymbol\Sigma_\xi,\qquad
 \boldsymbol\Sigma_\xi=-\frac{\operatorname{tr}(U\delta\boldsymbol\Gamma)}{32\pi G\mu} .
$$

所以在解及线性化解上，$\delta J_\xi=d\delta Q_\xi=-I_{X_\xi}\delta\Theta+d(\iota_\xi\Theta+\boldsymbol\Sigma_\xi)$。取 (77) 减 (78)，以固定 $q$ 的 $\delta w$ 表示 (79)，有

$$
\begin{aligned}
 (\delta Q_\xi-\iota_\xi\Theta-\boldsymbol\Sigma_\xi)_{\rm CS}
 &=-\frac1{2\pi}\delta T_{\rm CS}^{ab}Y_b\epsilon_{ac}dx^c\\
 &\quad+\frac{d(Y^b\delta w_b)-\delta w^b(\mathcal L_Yq_{ab}-2\sigma q_{ab})dx^a}{16\pi G\mu} .
\end{aligned}
$$

第二行分别用闭截面和保源条件消去。这也显示，**积分后的变分相等并不表示局部代表元相等**：与上式 Noether 一形式的变分相比，保源后仍差 $d(Y^b\delta w_b)/(32\pi G\mu)$。在允许变源的空间更不能预设 (76) 右边存在原函数。

## 一致反常与离壳约束的符号

[附录 C (47)–(50)](https://arxiv.org/html/2612.24893v1#A3) 将纯源联络项以 $\delta q=\mathcal L_Yq-2\sigma q$ 变分。将 $D_bY_a$ 分部积分，$Y^a$ 与 $\sigma$ 系数分别是 $\tfrac12 q_{ad}D_bD_c\mathcal T^{dbc}$ 与 $\tfrac12 q_{ab}D_c\mathcal T^{abc}$。直接变联络则分别为 $\epsilon_a{}^bD_bR[q]+\epsilon^{cd}\partial_b\partial_c\Gamma^b{}_{ad}$ 和 $\epsilon_a{}^bD^c\Gamma^a{}_{bc}$。在 FG 中用 (33) 的 Cotton 展开可核对前者如何进入总散度：

$$
\begin{aligned}
 \lim_{z\to0}\frac{C_{za}}z&=\epsilon_a{}^c\left(\tfrac14 D_c R[q]+D^b k_{bc}-\tfrac12 D_c k\right),\\
 8G\mu\,D^bT^{\rm CS}_{ab}
 &=\epsilon_a{}^c(2D^b k_{bc}-D_c k)+\tfrac12\left(\epsilon_a{}^cD_cR[q]+\epsilon^{cd}\partial_b\partial_c\Gamma^b{}_{ad}\right).
\end{aligned}
$$

因此奇宇称部分给 $+C_{za}/(4G\mu z)$ 的极限及 consistent 反常。壳上按 (12)、(23) 读出的结果是

$$
 D^bT_{ab}=\frac{\epsilon^{cd}\partial_b\partial_c\Gamma^b{}_{da}}{16G\mu},\qquad
 T^a{}_a=-\frac{R[q]}{8G}+\frac{\epsilon_a{}^bD^c\Gamma^a{}_{bc}}{16G\mu} .
$$

按 $\tau^{ab}=-T^{ab}/(2\pi)$ 定义通常的 $\delta S=\tfrac12\int\tau^{ab}\delta q_{ab}\boldsymbol\epsilon^{(0)}$，偶宇称迹系数变为 $1/(16\pi G)$，与 $c/(24\pi)$、$c=3/(2G)$ 相符。§IV 的 (24) 是在 consistent 方案间搬移混合反常的局域反项；改用 Bardeen–Zumino 改进的协变流是另一种操作。

**离壳检查。** [PDF pp. 2–4，(7)–(8)、(19)–(20)](https://arxiv.org/pdf/2612.24893v1#page=2) 中 (19)、(20) 两个径向 $E$ 项都印为正。至少在 $\mu^{-1}=0$ 的 FG 子类，这与 (7)、(8) 不相容。取 $r=-\log z$，$\gamma=e^{2r}q+k_{ab}dx^adx^b$，不施加场方程。由 $K^a{}_b=\delta^a_b-z^2 k^a{}_b+O(z^4)$ 得

$$
\begin{aligned}
 E_{ra}&=\widetilde D_bK^b{}_a-\widetilde D_a K
 =z^2(D_a k-D^b k_{ab})+O(z^4),\\
 E_{rr}&=\tfrac12(K^2-K^a{}_bK^b{}_a-\widetilde R)-1
 =-z^2(k+R[q]/2)+O(z^4).
\end{aligned}
$$

由于 $E_{za}=-E_{ra}/z$、$E_{zz}=E_{rr}/z^2$，(8) 直接给

$$
 D^b T^{\rm EH}_{ab}=-\lim\frac{E^{\rm EH}_{za}}{4Gz},\qquad
 T^{{\rm EH}\,a}{}_a=\frac{k}{4G}=-\lim\frac{E^{\rm EH}_{zz}}{4G}-\frac{R[q]}{8G}.
$$

例如平直 $q$、$k_{ab}=f(x)q_{ab}$ 时左右应为 $\partial_a f/(4G)$ 与 $f/(2G)$，原文两式给相反数。该例不动用 Cotton 或任何奇宇称定向选择。对完整 TMG，按 (33) 的有号展开，上面奇宇称项却以正号进入散度；不能只把 (19) 整个 $E_{za}$ 反号就声称核对了有限 $\mu$ 的式子。具体地，若沿用 (33) 且 $E^{\rm EH}_{za}+C_{za}/\mu=0$，上述两部分相加会比 (23) 多 $\lim C_{za}/(2G\mu z)$。在 $\lim C_{za}/z=0$ 的支（特别是 Einstein 解）这一差别消失。一般支还须统一从 CS 变分、诱导定向到 Cotton 展开的符号，不能按排印的全部符号推出一般非 Einstein 解上的逐分量等价。固定源的两种作用量变分给出的平衡式不需代入 (19)–(20) 的离壳延拓。

**换成本地 Lorentzian 体积张量的做法（另算）。** 固定 $\epsilon_{\alpha\beta\gamma}$ 为积分体积形式的分量，上指标用度规升起，$[\nabla_\nu,\nabla_\rho]V^\beta=R^\beta{}_{\alpha\nu\rho}V^\alpha$。此时 $dx^\mu\wedge dx^\nu\wedge dx^\rho=-\epsilon^{\mu\nu\rho}\boldsymbol\epsilon^M$，而三维恒等式给

$$
 R^\beta{}_{\alpha\nu\rho}=\delta^\beta_\nu P_{\alpha\rho}-g_{\alpha\nu}P^\beta{}_\rho-(\nu\leftrightarrow\rho).
$$

$\delta\Gamma^\alpha{}_{\mu\nu}$ 对称，故

$$
\begin{aligned}
 \frac{2\operatorname{tr}(\delta\boldsymbol\Gamma\wedge\boldsymbol R)}{\boldsymbol\epsilon^M}
 &=-\epsilon^{\mu\nu\rho}\delta\Gamma^\alpha{}_{\mu\beta} R^\beta{}_{\alpha\nu\rho}
 =2\epsilon^{\mu\nu\rho}g_{\alpha\nu}\delta\Gamma^\alpha{}_{\mu\beta}P^\beta{}_\rho\\
 &=2\epsilon^{\mu\nu\rho}(\nabla_\mu\delta g_{\nu\beta})P^\beta{}_\rho\\
 &=2\nabla_\mu(\epsilon^{\mu\nu\rho}\delta g_{\nu\beta}P^\beta{}_\rho)+2 C^{\nu\beta}\delta g_{\nu\beta} .
\end{aligned}
$$

最后一步交换了 $\mu,\nu$。散度正给 (40) 的曲率项，因 $P$ 的纯迹部分对反对称化无贡献。因而若保留 (3) 的正 CS 作用量与 (29) 的 Cotton 定义，在这一整套约定下应在 $\delta L=-E^{\mu\nu}\delta g_{\mu\nu}\boldsymbol\epsilon^M/(16\pi G)+d\Theta$ 中用 $E=G-g-C/\mu$。取 $\epsilon^{(0)}$ 由外法向诱导，即 $\epsilon^M_{zab}\sim-z^{-3}\epsilon^{(0)}_{ab}$，则在 FG 规范中令 $V_a=D^bk_{ab}-D_ak$，$A=R[q]/4+k/2$，有

$$
 (P+g/2)_{zz}\sim-A,\quad (P+g/2)_{ab}\sim A q_{ab},\quad (P+g/2)_{az}\sim z V_a .
$$

在 $C_{az}$ 中两项 $\nabla_z(P+g/2)_{bz}$ 和 $\nabla_b(P+g/2)_{zz}$ 分别趋于 $3V_b$ 和 $2V_b-D_bA$，恢复 (33) 的 $\epsilon_a{}^b(V_b+D_bA)$。于是总散度中的径向项正是 $-\lim E_{za}/(4Gz)$，迹中是 $-\lim E_{zz}/(4G)$，壳上都消失。这给出可自洽使用的一套符号；若保留 (7) 的加号就要相应改变 Cotton 的定义，不能只翻转一个边界异常系数。
