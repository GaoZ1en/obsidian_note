---
paper id: 2612.25875v1
title: Boundary terms, momenta, and the decoherence of the primordial curvature perturbation
authors:
  - Yizhou Lu
  - Zhu Yi
  - Fengge Zhang
publication date: 2026-12-16T04:32:58Z
abstract: |-
  单场暴胀作用量的三次时间边界项将其他 Fourier 模混入指定模的正则动量，改变以这个动量定义的子系统。作者解引力约束到二阶，改算曲率扰动与其时间导数的 Gaussian 有效纯度，发现边界贡献抵消。慢滚下一圈退相干参数按 $\mathcal P_\zeta(aH/k)^3$ 增长，在视界附近截断时约于出视界后五至六个 e-fold 达到一。没有额外慢滚压低的贡献来自共动曲率扰动与空间平坦规范下暴胀子涨落的非线性关系。对与环境场对易的共轭动量，等时挤压极限双谱给出退相干参数下界。
comments: "47 pages, 4 figures, 2 tables; comments are welcome"
url: https://arxiv.org/abs/2612.25875v1
summary: "在同一约化相空间内显式区分端点相位、长模子代数及短模参考系；二阶约束给出不能由场的端点泛函消去的动量修正，决定一圈纯度。"
tags: []
---

# 端点相位与长模的子代数

取共动规范下的非零模 $\pm\mathbf k$。单给出 $\zeta_{\mathbf k}$ 的等时分布，甚至给出全体场的等时关联函数，仍未指定要对哪个子系统计算纯度。这里有三个不同的动量：

$$
\pi_o=-2\sqrt h K,\qquad
\pi_o-\frac{\delta B}{\delta\zeta},\qquad
2a^3\epsilon\dot\zeta.
$$

前两者相差一个局域 Hamilton–Jacobi 泛函的变分；后两者相差含有其他模动量的二次项 $\epsilon Q$。三者在同一个态上给出的长模纯度不同。[原文 v1](https://arxiv.org/html/2612.25875v1) §2.1、§3、§5 表 1 比较的正是这些不同的限制态。以下式号均指该版本。

## 同一个相空间上的两种比较

在 §2 式 (1)–(2) 的约定下，$M_{\rm Pl}=1$，初末类空面取外法向的 GHY 项，固定诱导度量和标量场：

$$
S=\frac12\int_M d^4x\sqrt{-g}\,[R^{(4)}-(\nabla\phi)^2-2V]
-\int_{\partial M}d^3x\sqrt h\,K.
$$

以下空间积分可先在周期盒上做，再取连续极限，齐次模并入背景。没有空间侧壁。取未来法向定义切片上的 $K_{ij}=(\dot h_{ij}-D_iN_j-D_jN_i)/(2N)$，则初末面定向差已包含在 $[\ ]_i^f$ 中。GHY 消去度量法向导数的变分后，off shell 有

$$
\begin{aligned}
\delta S&=\int_M E\cdot\delta\Phi+[\theta_\Sigma]_i^f,\\
\theta_\Sigma&=\int_\Sigma d^3x\left[\frac{\sqrt h}{2}(K^{ij}-Kh^{ij})\delta h_{ij}
+\frac{\sqrt h}{N}(\dot\phi-N^i\partial_i\phi)\delta\phi\right].
\end{aligned}
$$

取 $\delta\phi=0$ 的共动切片，忽略张量扰动，$h_{ij}=a^2e^{2\zeta}\delta_{ij}$，在固定背景上 $\delta h_{ij}=2h_{ij}\delta\zeta$，故 $\theta_\Sigma=\int\pi_o\delta\zeta$。这是本地 Harlow–Wu 约定 $\theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c$、$\Omega_\Sigma=\delta\theta_\Sigma$ 在 $\partial\Sigma=\varnothing$ 时的结果。这里的 $\ell[\zeta,t]$ 是时间端点泛函，不是空间侧壁 Lagrangian。若有侧壁，以下空间分部积分须另处理边界条件和 corner。

加 $[\ell]_i^f$ 不改 Dirichlet 变分问题。由 $\delta^2\ell=0$，总辛形式不变，而 Legendre 变换和同一初态的 Schrödinger 表示给出式 (11)–(12)：

$$
\begin{aligned}
\tilde\pi&=\pi+\ell_{,\zeta},&
\tilde H(\zeta,\tilde\pi,t)&=H(\zeta,\tilde\pi-\ell_{,\zeta},t)-\partial_t\ell,\\
\tilde\Psi&=e^{i\ell}\Psi,&
(-i\delta_\zeta-\ell_{,\zeta})\tilde\Psi&=e^{i\ell}(-i\delta_\zeta)\Psi .
\end{aligned}
$$

固定原来的相空间函数，须在新表象中用 $\tilde\pi-\ell_{,\zeta}$ 表示它；若两次都用各自作用量的正则动量，就换了函数。例如 $\ell=c(t)\int d^3x\,\zeta^3$ 给出

$$
\tilde\pi_{\mathbf k}-\pi_{\mathbf k}
=3c\int_{\mathbf q}\zeta_{\mathbf q}\zeta_{\mathbf k-\mathbf q},\qquad
[\tilde\pi_{\mathbf k},\pi_{\mathbf l}]=6ic\,\zeta_{\mathbf k+\mathbf l},
\qquad \int_{\mathbf q}=\int\frac{d^3q}{(2\pi)^3}.
$$

旧环境的场仍同新系统动量对易，旧环境的动量一般不再对易。把场构型分成 $s,e$，若保持旧的场基张量积分解，对乘了相位的波函数做偏迹，积分中出现 $e^{i[\ell(s,e)-\ell(s',e)]}$。只有能把相位分成系统和环境两部分时，才能直接把这个因子提出成为系统上的幺正共轭。另一方面，若态、系统代数和它的对易代数一起输运，纯度不变。对固定切片的 $\zeta,\dot\zeta$，这种输运由上式的动量替换和 Hamiltonian 中的 $-\partial_t\ell$ 自动实现。

# 二阶引力约束给出的动量

[§3 式 (13)–(17)](https://arxiv.org/html/2612.25875v1#S3.E14)、[附录 C 式 (84)–(93)](https://arxiv.org/html/2612.25875v1#A3) 采用先解约束再量子化的次序。以 $R$ 表示 $h$ 的标量曲率，$\sigma^i{}_j=K^i{}_j-\delta^i_j K/3$，$H=\dot a/a$，$\epsilon=-\dot H/H^2$。由 lapse 和 shift 的变分，

$$
\frac23K^2=2V+\frac{\dot\phi^2}{N^2}-R+\sigma^i{}_j\sigma^j{}_i,
\qquad D_j(K^j{}_i-\delta^j_i K)=0.
$$

用 $V=(3-\epsilon)H^2$、$\dot\phi^2=2\epsilon H^2$。记 $u=\dot\zeta$，$\partial^2=\delta^{ij}\partial_i\partial_j$，其逆只作用在非零模。线性动量约束给 $\partial_i(H\delta N-u)=0$；代回第一式，$K^{(1)}=-a^{-2}\partial_iN_i$，故

$$
\delta N=\frac uH,\qquad N_i=\partial_i\left(-\frac\zeta H+\chi\right),\qquad
\partial^2\chi=a^2\epsilon u.
$$

## 不含 $\epsilon$ 的部分

取膨胀支。$\epsilon^0$ 阶的 Hamiltonian 约束右侧不含 lapse，剪切平方只需线性 shift：

$$
R=-a^{-2}e^{-2\zeta}[4\partial^2\zeta+2(\partial\zeta)^2],\qquad
\sigma^i{}_j=\frac{1}{a^2H}\left(\partial_i\partial_j\zeta-\frac{\delta^i_j}{3}\partial^2\zeta\right)+O(\epsilon\zeta,\zeta^2).
$$

展开 $-6H\sqrt h\sqrt{1+(-R+\sigma^2)/(6H^2)}$ 至扰动二阶，得到

$$
\begin{aligned}
\pi_o\big|_{\epsilon^0}
&=\sqrt h\left[-6H+\frac R{2H}+\frac{R^2}{48H^3}-\frac{\sigma^i{}_j\sigma^j{}_i}{2H}\right]\\
&=-6Ha^3e^{3\zeta}+\frac{\sqrt h R}{2H}
-\frac{(\partial_i\partial_j\zeta)^2-(\partial^2\zeta)^2}{2aH^3}.
\end{aligned}
$$

最后一项用 $\delta\int(\partial\zeta)^2\partial^2\zeta/\delta\zeta=2[(\partial_i\partial_j\zeta)^2-(\partial^2\zeta)^2]$ 积回去。曲率项用 $\delta_\zeta(\sqrt h R)=\sqrt h(R\delta\zeta-4D^2\delta\zeta)$。从而 $\pi_o|_{\epsilon^0}=\delta B/\delta\zeta$，其中至三次

$$
\begin{aligned}
B&=\int d^3x\left[-2a^3He^{3\zeta}+\frac aH e^\zeta(\partial\zeta)^2
-\frac{(\partial\zeta)^2\partial^2\zeta}{4aH^3}\right]\\
&=\int d^3x\sqrt h\left[-2H+\frac R{2H}+\frac1{2H^3}\left(R_{ij}R^{ij}-\frac38R^2\right)\right].
\end{aligned}
$$

这与式 (16) 的局域 Hamilton–Jacobi 相位一致。这里至多出现四个空间导数是扰动阶数和约束的结果，并未要求环境模 $q\ll aH$，也未把 Wheeler–DeWitt 方程当作量子态的输入。

## 保留 $\epsilon Q$

下面直接从约束补出式 (93) 的中间步骤。令 $N=1+u/H+\alpha_2$，$\alpha_2$ 为二阶项，不带 $1/2$。在 $2\epsilon H^2(N^{-2}-1)$ 中只需 $\alpha_2|_{\epsilon^0}$。置 $S_{ij}=D_{(i}N_{j)}$，$S=h^{ij}S_{ij}$，则动量约束为

$$
-2\partial_i\frac{H+u}{N}+\partial_i\frac S N-D_j\frac{S^j{}_i}N=0.
$$

一阶纵向 shift 使 $\partial_i S-D_jS^j{}_i=-R_{ij}N^j$，二阶横向 shift 的散度在再取 $\partial_i$ 后消失。用 $R^{(1)}_{ij}=-\partial_i\partial_j\zeta-\delta_{ij}\partial^2\zeta$，记 $\zeta_{ij}=\partial_i\partial_j\zeta$，$u_{ij}$ 同理。对上式取平直散度得

$$
2H\partial^2\alpha_2=
\frac{\partial_i\partial_j(\partial_i\zeta\,\partial_j\zeta)}{a^2H}
+\frac{\zeta_{ij}u_{ij}-(\partial^2\zeta)\partial^2u}{a^2H^2}
\quad(\epsilon^0).
$$

在根式中恢复 $2\epsilon H^2(N^{-2}-1)=\epsilon(-4Hu-4H^2\alpha_2+6u^2)$。线性剪切还要加上 $-\epsilon(\partial_i\partial_j\partial^{-2}u-\delta_{ij}u/3)$。根式的曲率与动能交叉项给 $-2\epsilon a(\partial^2\zeta)u/(3H^2)$，剪切交叉项给 $\epsilon a[\zeta_{ij}\partial_i\partial_j\partial^{-2}u-(\partial^2\zeta)u/3]/H^2$。相加即

$$
\boxed{\pi_o=\frac{\delta B}{\delta\zeta}+2a^3\epsilon u+\epsilon Q+O(\epsilon^2,\zeta^3)}
$$

$$
\begin{aligned}
Q={}&6a^3\zeta u-\frac{3a^3}H u^2
+\frac aH\partial^{-2}\partial_i\partial_j(\partial_i\zeta\,\partial_j\zeta)\\
&+\frac a{H^2}\left[\zeta_{ij}\partial_i\partial_j\partial^{-2}u-(\partial^2\zeta)u\right]
+\frac a{H^2}\partial^{-2}\left[\zeta_{ij}u_{ij}-(\partial^2\zeta)\partial^2u\right].
\end{aligned}
$$

其中两项外置的 $\partial^{-2}$ 来自 $2a^3H\alpha_2$。$Q$ 依赖速度，不能由 $\ell[\zeta,t]$ 的变分消去。原文另以只代入一阶 lapse、shift 的三次约化 Lagrangian 对 $u$ 求导检验；二阶乘子所乘的是一阶约束，此时不能随意丢弃时间全导数。

这个关系对任意动量三角形成立，不用长模冻结或 $\eta=\dot\epsilon/(H\epsilon)\ll1$。约化后提升为算符，二次乘积的排序差正比于零动量的接触项。$[\hat\zeta_{\mathbf k},\hat Q_{-\mathbf k}]$ 在此阶只留下齐次模，故式 (17) 的 $[\hat\zeta_{\mathbf k},2a^3\epsilon\dot{\hat\zeta}_{-\mathbf k}]'=i$；换成一般环境动量 $\mathbf q$，对易子不再只取齐次模。这个区别在双谱下界中是必要的。

# 从一对算符到一圈积分

[§2 式 (3)–(10)](https://arxiv.org/html/2612.25875v1#S2)、[附录 A](https://arxiv.org/html/2612.25875v1#A1) 取 $\Psi\propto\exp[-\psi_2\zeta^2/2-\psi_3\zeta^3/3!+\cdots]$，每一项对各动量积分并乘 $(2\pi)^3\delta^3(\sum\mathbf k_i)$，关联函数上的撇号去掉这个因子。$d\tau=dt/a$，$z^2=2a^2\epsilon$，二次 bulk 作用量为 $\frac12\int d\tau d^3x\,z^2[(\zeta')^2-(\partial\zeta)^2]$。在 Bunch–Davies 轮廓上用末端归一化的 $g_q(\tau)/g_q(\tau_0)$，$(z^2g_q')'+z^2q^2g_q=0$，在壳作用量只剩 $z^2g_q'\zeta_{\mathbf q}\zeta_{-\mathbf q}/(2g_q)$ 的末端积分。因而

$$
\begin{aligned}
\psi_2(q)&=A_q+18ia^3H-2iaq^2/H,\qquad A_q=-iz^2g'_q/g_q,\\
P_q&=\frac1{2\operatorname{Re} A_q},\qquad
\langle\hat\zeta_{-\mathbf k}\hat\zeta_{\mathbf q}\hat\zeta_{\mathbf p}\rangle'
=-2\operatorname{Re}\psi_3(-\mathbf k,\mathbf q,\mathbf p)P_kP_qP_p,\qquad \mathbf p=\mathbf k-\mathbf q.
\end{aligned}
$$

两个纯虚项来自 $iB^{(2)}$。取 $O=(X,Y)$，$M_{ab}=\langle\{O_{a,\mathbf k},O_{b,-\mathbf k}\}\rangle'/2$，定义

$$
\mathscr P_{\rm eff}=\frac{|\langle[X_{\mathbf k},Y_{-\mathbf k}]\rangle'|^2}{4\det M}.
$$

平移和宇称使 $\pm\mathbf k$ 的实、虚两个 Hermitian 分量的协方差相同且互不混合，故取的是两个分量 Gaussian 纯度之积。实可逆线性变换 $O\mapsto LO$ 使分子、分母都乘 $(\det L)^2$，可先去掉 $B^{(2)}$ 引起的线性剪切。固定时刻可把 $\dot\zeta$ 乘上 $2a^3\epsilon$，但先作时间平均就不能随意交换这两步。

## 有效三次顶角

[附录 B 式 (57)–(83)](https://arxiv.org/html/2612.25875v1#A2) 对一个 Hermitian 分量写 $X=\hat\zeta+\kappa\hat F$，$Y=\hat\pi+\kappa\hat G$，$\kappa$ 数三次耦合的阶。$F,G$ 是只含环境模的二次算符；在连续极限下，卷积中再取一个指定系统模的孤立点不贡献。对乘积 Gaussian 态 $\Psi_0=\chi_S\otimes\chi_E$，规定

$$
\hat F_{\mathbf k}\Psi_0=\int_{\mathbf q}\mathscr F(\mathbf q,\mathbf p)\hat\zeta_{\mathbf q}\hat\zeta_{\mathbf p}\Psi_0,
\qquad \hat\pi_{\mathbf q}\Psi_0=iA_q\hat\zeta_{\mathbf q}\Psi_0,
$$

$\mathscr G$ 同理，核对 $\mathbf q,\mathbf p$ 对称。置 $U=\exp[i\kappa(\hat G\hat\zeta-\hat F\hat\pi)]$，$D=i[\hat F,\hat G]/2$。BCH 展开为

$$
U^\dagger(\hat\zeta,\hat\pi)U=(X,Y)+\kappa^2D(\hat\zeta,\hat\pi)+O(\kappa^3).
$$

在旋转态 $\Phi=U\Psi$ 中，公共因子 $1-\kappa^2 D$ 使 $M$ 和对易子期望同时乘 $1-2\kappa^2\langle D\rangle_0$，在纯度中消去。算符定义中更高一阶的三次项在这阶仅通过 Gaussian 收缩变成线性变换。$\Phi_1$ 中线性于系统的部分为 $\hat\zeta\hat{\mathcal M}^{\rm eff}\Psi_0$。三次波函数选一条系统腿给 $-3/3!=-1/2$，旋转给 $i\hat G+A_k\hat F$，所以

$$
\begin{aligned}
\hat{\mathcal M}^{\rm eff}_{\mathbf k}\Psi_0&=-\frac12\int_{\mathbf q}\psi_3^{\rm eff}\hat\zeta_{\mathbf q}\hat\zeta_{\mathbf p}\Psi_0,\\
\psi_3^{\rm eff}&=\psi_3-2A_k\mathscr F-2i\mathscr G.
\end{aligned}
$$

令 $\beta=\|\mathcal M^{\rm eff}\chi_E\|^2$。$\Phi_1$ 的这部分范数平方为 $P_k\beta$，系统因子是相对于 Gaussian 真空的一粒子态，协方差为 $3M_0$。扣除归一化后 $\delta M=2\kappa^2 P_k\beta M_0$，另有 $\Phi_2$ 中与系统真空正交的交叉项；把 $M_0$ 辛变换到 $\mathbf1/2$ 后，该项对行列式的贡献正比于 $\langle0|(2\hat a^\dagger\hat a+1)|\chi_S^\perp\rangle=0$。两个 Wick 配对给 $\beta=\frac12\int_{\mathbf q}P_qP_p|\psi_3^{\rm eff}|^2$。令 $\kappa=1$，即得式 (8)：

$$
\mathscr P_{\rm eff}\simeq\frac1{1+\Delta_k},\qquad
\boxed{\Delta_k=2P_k\int_{\mathbf q}P_qP_p|\psi_3^{\rm eff}(-\mathbf k,\mathbf q,\mathbf p)|^2}.
$$

若态为 Gaussian 且 $F=0$，则 $\Delta_k=\langle G_{\mathbf k}G_{-\mathbf k}\rangle'/[1/(4P_k)]$，分母是固定场值的动量条件方差。即使场的二点函数只受很小修正，噪声也可能与这个窄方向的宽度相当。这里由协方差重建的是 **Gaussian 有效纯度**；附录 B 的旋转只在这一圈阶把它联系到正则子系统的纯度，并未构造任意非线性算符对的全阶张量分解。

# 慢滚：两种计算给出同一个核

[§4.1 式 (18)–(21)](https://arxiv.org/html/2612.25875v1#S4.SS1)、附录 C 式 (94)–(99)。取 $k\ll q\simeq p$，保持 $x=q/(aH)\simeq-q\tau$ 任意，$\mu=\hat{\mathbf k}\cdot\hat{\mathbf q}$。慢滚最低阶 $g_q=(1-iq\tau)e^{iq\tau}$，故

$$
A_q=\frac{2i\epsilon a^3Hx^2}{1+ix},\qquad
P_q=\frac{H^2(1+x^2)}{4\epsilon q^3},\qquad
l_q\equiv\frac{iA_q}{2a^3\epsilon}=-\frac{Hx^2}{1+ix}.
$$

**以 $\pi_o$ 为起点。** 冻结的长模相当于空间膨胀。短模二次核变为 $e^{3\zeta_L}\psi_2(e^{-\zeta_L}q)$，线性项即 Ward 恒等式 $\psi_3=(3-q\partial_q)\psi_2$。取 $F=0$，$G=-\delta B^{(3)}/\delta\zeta-\epsilon Q$。体积与曲率项分别给

$$
\begin{aligned}
(3-q\partial_q)\psi_2^{\rm bdy}&=54ia^3H-2iaq^2/H,\\
2i\left[\frac{\delta B^{(3)}}{\delta\zeta}\right]_{\mathbf q,\mathbf p}&=2i(-27a^3H+aq^2/H).
\end{aligned}
$$

四导数项每条腿都带导数，在此极限不贡献。两行相消，特别是会在 $|\psi_3|^2$ 中产生 $a^6$ 的项消失。将 $u_{\mathbf q}$ 在 Gaussian 态上换成 $l_q\zeta_{\mathbf q}$，式 (93) 的最后一项要先用 $[(\mathbf q\cdot\mathbf p)^2-q^2p^2]/(-k^2)=q^2(1-\mu^2)$，不能先令 $\mathbf p=-\mathbf q$。于是

$$
\begin{aligned}
\frac{\mathscr Q}{a^3H}&=6\frac{l_q}H-3\frac{l_q^2}{H^2}+x^2\mu^2+x^2(1-\mu^2)\frac{l_q}H,\\
\psi_3^{\rm eff}&=(3-q\partial_q)A_q+2i\epsilon\mathscr Q.
\end{aligned}
$$

**以空间平坦规范的 $\zeta_n=-(H/\dot\phi)\delta\phi$ 为起点。** 在这一阶其 bulk 三次作用量为 $O(\epsilon^2)$，而共动规范的场算符为 $\zeta=\zeta_n+f$，其中式 (19) 保留

$$
f=\frac\eta4\zeta_n^2+\frac{\zeta_n\dot\zeta_n}H-
\frac{(\partial\zeta_n)^2-\partial^{-2}\partial_i\partial_j(\partial_i\zeta_n\partial_j\zeta_n)}{4a^2H^2}.
$$

忽略慢滚压低的首项，$L_q=g_q'/g_q$，则 $\mathscr F=-\tau(L_q+L_p)/2-\tau^2q^2(1-\mu^2)/4$。$Y=\pi_n+z^2f'$ 对核和两个短模都求导，故 $\mathscr G=z^2[\mathscr F'+(L_q+L_p)\mathscr F]$。式 (8) 中保留 $k/q$ 最低阶，$A_k$ 相对于近视界的 $A_q$ 可略：

$$
\psi_3^{\rm eff}=4A_q\mathscr F-2iz^2\mathscr F',\qquad
\mathscr F=\frac{l_q}H-\frac{x^2}4(1-\mu^2).
$$

用 $\partial_\tau=-q\partial_x$，两条途径分别通分，均得

$$
\begin{aligned}
\psi_3^{\rm eff}&=-\frac{2\epsilon a^3Hx^2}{(1+ix)^2}n(x,\mu),\\
n&=-(1-\mu^2)x^3+4ix^2-(4-2\mu^2)x+(5-\mu^2)i.
\end{aligned}
$$

特别地 $x\ll1$ 时 $\mathscr F\simeq-(5-\mu^2)x^2/4$。每个固定短模对 $\dot\zeta$ 的贡献按 $a^{-2}$ 衰减，慢于自由场固定 $\zeta$ 时 $\dot\zeta$ 的宽度 $\propto a^{-3}$。不带额外慢滚因子的噪声仅由非线性换场就能产生，无需假定 $\zeta_n$ 有同样强的三次相互作用。

## 积分范围与一圈系数

[§4.2–4.3 式 (22)–(30)](https://arxiv.org/html/2612.25875v1#S4.SS2)。先对全场求导，随后限制环境 $k<q,p<\lambda aH$；若先截断场，时间导数还会作用在移动的截面上。设 $\mathcal P_\zeta=k^3P_k/(2\pi^2)\simeq H^2/(8\pi^2\epsilon)$，$y=k/(aH)\ll\lambda$。领先阶 $P_p=P_q$，故

$$
P_q^2|\psi_3^{\rm eff}|^2=\frac{|n|^2}{4x^2},\qquad
\int_{\mathbf q}=\frac{(aH)^3}{4\pi^2}\int x^2dx\,d\mu.
$$

下限延至零仅用于提取 $y^{-3}$ 的系数。由 $\int_{-1}^1d\mu\,\mu^{2j}=2/(2j+1)$ 得

$$
\begin{aligned}
\Delta_k&=\mathcal P_\zeta\left[I(\lambda)y^{-3}+O(y^{-2})\right],\\
I(\lambda)&=\frac14\int_0^\lambda dx\int_{-1}^1d\mu\,|n|^2
=\frac{4\lambda^7}{105}+\frac{52\lambda^5}{25}+\frac{122\lambda^3}{15}+\frac{164\lambda}{15}.
\end{aligned}
$$

$\lambda=1$ 给 $I=11122/525$。对 $\mathcal P_\zeta=2.1\times10^{-9}$，以 $\Delta_k$ 首次等于一为准，$\mathsf N_{\rm dec}=\ln(aH/k)=-\ln(I\mathcal P_\zeta)/3=5.64$。这是比较一圈噪声的标尺，不能由此断言精确约化态的纯度已知。固定共动 $k\ll q_{\max}\ll aH$ 时，代入 $\lambda=q_{\max}/(aH)$ 得 $\Delta_k\simeq(164/15)\mathcal P_\zeta(q_{\max}/k)y^{-2}$，少了一次增长幂。

对固定 $q$，权重 $x^{-2}I'(x)$ 的导数为 $8(x^2-1)(2x^4+41x^2+41)/(15x^3)$，故在过视界时最小。取 $\lambda=1$ 有此物理依据，却不是消去截断后的普适预测。$\Delta_k/P_k$ 领先项在空间是接触项；复合算符的短距定义使 $I$ 对大 $\lambda$ 按 $\lambda^7$ 发散。若以归一化时间窗 $W$ 平均 $\zeta,2a^3\epsilon\dot\zeta$，则式 (27)–(28) 把 $n$ 换为

$$
\bar n=x_c\left\langle e^{-2i(x-x_c)}n(x,\mu)/x\right\rangle_W,\qquad x_c=-q\tau_c,
$$

积分上限改为无穷，若以 $\langle a\rangle_W$ 计时则系数另乘 $(a_c/\langle a\rangle_W)^3$。窄 Gaussian 窗 $s=\delta\tau/|\tau_c|\ll1$ 给 $\bar I\sim(4/15)\int_0^\infty dx\,x^6e^{-4s^2x^2}=\sqrt\pi/(512s^7)$，并无分辨率无关的平台。图 2 的 e-fold Gaussian 窗和光滑紧支撑窗在各自系数最小处给出约 $5.8,5.2$ 个 e-fold，是作者的数值估计。

## 包含更长模时的匹配

[§4.4–4.5 式 (31)–(38)](https://arxiv.org/html/2612.25875v1#S4.SS4)。在有限观测区域内把比区域更长的背景吸收到坐标中，记区域逆尺度为 $k_L$。其余 $k_L<q\ll k$ 模以 $a\to ae^{\zeta_L}$ 进入 $\dot\zeta_{\mathbf k}\simeq-Hy^2\zeta_{\mathbf k}$。固定 $\zeta_{\mathbf k}$ 后有

$$
G_{\mathbf k}^{\rm IR}=\frac{4\epsilon ak^2}{H}\zeta_L\zeta_{\mathbf k},\qquad
\Delta_k^{\rm IR}\simeq4P_k^2\left(\frac{4\epsilon ak^2}{H}\right)^2\langle\zeta_L^2\rangle
=4y^{-2}\int_{k_L}^k\frac{dq}q\mathcal P_\zeta(q).
$$

取 $|1-n_s|\ln(k/k_L)\ll1$ 才能把积分近似为 $\mathcal P_\zeta\ln(k/k_L)$。直接算式 (8) 时 $q\ll k$ 和 $p\ll k$ 两角各给一半；在这一区域不能丢掉 $-2A_k\mathscr F$。

下面补算尖锐双边截断 $k_L<q,p<\lambda aH$ 的有限项。记 $r=q/k$，$b=p/k$，$t=r+b$，$v=r-b$，$d=k_L/k$。固定 $r,b$ 取 $y\to0$，由式 (97) 有 $\mathscr F=-y^2[(r^2+b^2)/2+r^2(1-\mu^2)/4]+O(y^3)$。将方括号记作 $D$，则 $\psi_3^{\rm eff}\simeq-8i\epsilon ak^2D/H$。在 $\Delta_k/(\mathcal P_\zeta y^{-2})$ 中积分测度连同核为

$$
\frac{4D^2}{r^2b^2}dr\,db=
\frac18\left[\frac{(5-v^2)t^2+5v^2-1}{t^2-v^2}\right]^2dt\,dv,\qquad t\ge1,\quad |v|\le1.
$$

在 $1+2d<t<T$ 全部 $v$ 都允许。对 $v$ 积完再对 $t$ 积分的一个原函数为

$$
\frac{t(3+549t^2-59t^4+3t^6)-3(1+44t^2+102t^4-20t^6+t^8)\operatorname{arccoth}t}{48t^2}.
$$

在匹配区 $1\ll T\ll1/y$ 上端给 $82T/15+o(1)$，正是硬区 $x<yT/2$ 已计入的部分；下端给 $31/3+4\ln d+o(1)$。在 $0<t-1<2d$，两角的主项各为 $2/(t-|v|)^2$，$|v|<t-2d$，积分合计补回 $4$，故有限项为 $4\ln(1/d)-19/3$。再由 $p<\lambda aH$ 切去 $\mu<0$ 侧厚度 $-y\mu$ 的薄壳，得到

$$
\begin{aligned}
\Delta_k&=\mathcal P_\zeta\left\{\frac{I(\lambda)}{y^3}+\frac{4\ln(k/k_L)+c(\lambda)+O(d^2)}{y^2}+O(y^{-1})\right\},\\
c(\lambda)&=-\frac{19}3-\frac14\int_0^1d\mu\,\mu|n(\lambda,\mu)|^2
=-\frac{19}3-\frac{\lambda^6}{24}-\frac{29\lambda^4}{12}-\frac{17\lambda^2}3-\frac{61}{24}.
\end{aligned}
$$

$c(1)=-17$。增长项中只有 IR 对数的系数与短距定义和空间窗形状无关，仍依赖算符对。形式上从关联函数减去幂发散和接触项会去掉 $I$ 和薄壳；余项无须非负，不能再解释为对指定物理频带作偏迹。

# 动量、场与短模参考系

[§5 表 1、式 (39)–(44)](https://arxiv.org/html/2612.25875v1#S5)。只计标量环境时，保留 $\pi_o$ 的体积项给 $\Delta_k\propto\mathcal P_\zeta y^{-6}/\epsilon^2$；这一项的积分权重偏向 $q\sim k$，不能套用上面 $q\gg k$ 的系数。其余选择在挤压极限下可直接比较 $\mathcal P_\zeta y^{-3}$ 的系数：

| 系统 | 式 (21) 中的 $n$ | $I(1)$ |
|---|---|---:|
| $\zeta,\pi_o-\delta B/\delta\zeta$ | $2x-i$ | $7/6$ |
| $\zeta,\pi_o-\delta S_{\rm ct}/\delta\zeta$ | $-ix^2$ | $1/10$ |
| $\zeta,2a^3\epsilon\dot\zeta$ | 式 (99) | $11122/525$ |
| $\zeta_n,\pi_n$ | $i\epsilon$ | $\epsilon^2/2$ |
| $\zeta_n,\pi_n-J$，频带也随短模变换 | $0$（常 $\epsilon$ 的领先阶） | $0$ |

这里 $S_{\rm ct}=\int\sqrt h[-2H+(1-\epsilon)R/(2H)]d^3x$ 只减去固定共动动量下晚时发散的局域相位。它仍定义一个带截断的正纯度，$I_{\rm ren}=\lambda^5/10$；固定共动频带时反而按 $a^{-2}$ 衰减。改变场的非线性延拓也会改变系数：$X_\alpha=\zeta+\alpha\zeta^2$、$Y_\alpha=2a^3\epsilon\dot X_\alpha$ 使 $\mathscr F\mapsto\mathscr F+\alpha$，即 $n\mapsto n-4i\alpha(1+ix)$。角积分给 $I(1;\alpha)=11122/525-1304\alpha/45+32\alpha^2/3$，在 $\alpha=163/120$ 降至约 $1.50$。即便线性场和时钟相同，一圈系数也不由线性理论决定。

## 双谱下界的假设

若固定 $\zeta_{\mathbf k}$，要求它的共轭动量还与全部共动环境**场**对易，则在这里的 Schrödinger 表示中动量差与所有场对易，是场的乘法算符。在本文平移、宇称不变的实相位约定下，这只调整 $\psi_3^{\rm eff}$ 的虚部。等时双谱固定的实部为

$$
(3-q\partial_q)\operatorname{Re} A_q=\frac{4\epsilon a^3Hx^5}{(1+x^2)^2}.
$$

将模平方下界取为实部平方，即得 [式 (42)](https://arxiv.org/html/2612.25875v1#S5.E42)、式 (103) 的领先阶下界

$$
\frac{\Delta_k}{\mathcal P_\zeta y^{-3}}\ \ge\ I_{\rm Re}(\lambda)
=2\int_0^\lambda\frac{x^6dx}{(1+x^2)^2}
=\frac{2\lambda^3}3-4\lambda+5\arctan\lambda-\frac\lambda{1+\lambda^2}.
$$

$I_{\rm Re}(1)=5\pi/4-23/6\simeq0.094$。式 (106) 的剩余虚部除以 $x^4$ 是 $x^2$ 的连续函数，在有限频带上用多项式一致逼近，可由局域减项逼近下界；在零点逐阶 Taylor 减除却只保证 $\lambda<1$ 时收敛。$Q$ 含环境动量，故速度对不满足假设；$\zeta_n$ 换了场，也不受这个下界约束。

## 以长模作钟和尺

[附录 D 式 (109)–(114)](https://arxiv.org/html/2612.25875v1#A4) 令冻结长模在短模区域内近似均匀。以长波暴胀子定时、以物理距离定位，短场变为 $\zeta_n(e^{-\zeta_{n,L}}\mathbf x,t+\zeta_{n,L}/H)$。取短模生成元 $i[J,\zeta_n]=(H^{-1}\partial_t-x^i\partial_i)\zeta_n$，则

$$
W=e^{i\hat\zeta_{n,L}\hat J},\qquad W\hat\pi_{n,L}W^\dagger=\hat\pi_{n,L}-\hat J,
\qquad [\hat\pi_{n,L}-\hat J,W\hat O_EW^\dagger]=0.
$$

因此这不是在固定偏迹中重命名环境变量。用 §5.3 的 $n_n=i\epsilon$ 为输入，短模 Hamiltonian 和膨胀生成元在 Gaussian 态上给

$$
\psi_3^{\rm eff}=\psi_3^{(n)}+\left[H^{-1}\partial_t-(3-q\partial_q)\right]A_q.
$$

固定 $q$、常 $\epsilon$ 时 $H^{-1}\dot x=-(1-\epsilon)x$，方括号给 $2i\epsilon^2a^3Hx^2/(1+ix)^2=-\psi_3^{(n)}$ 至此阶。频带须按参考时钟切片上 dressed 短模的物理波数定义；固定全局 $x$ 的窗 $\mathcal C(x)$ 仍留下 $\epsilon x\mathcal C'(x)A_q$。零结果只针对这一子代数和领先挤压阶，不是所有局域测量都无退相干。

附录 C 式 (107)–(108) 还检验了速度对的张量环境。极化归一化 $e^s_{ij}e^{s'}_{ij}=2\delta_{ss'}$，每个 helicity 有 $A_q^{(\gamma)}=A_q/(4\epsilon)$。约束中的曲率和剪切给 $\mathscr G^{(\gamma)}=aq^2/(4H)-(A_q^{(\gamma)})^2/(a^3H)$，代入即有 $(3-q\partial_q)A_q^{(\gamma)}-2i\mathscr G^{(\gamma)}=0$。作者给出的双张量和标量–张量修正分别再压低 $\epsilon^2$ 和 $\epsilon$，故不修改式 (23) 的领先系数。

# 长模不冻结时

[§6 式 (46)–(49)、图 4](https://arxiv.org/html/2612.25875v1#S6)。超慢滚 $\eta\simeq-6$ 时 $\dot\zeta\simeq3H\zeta$，软腿 $A_k$ 不再趋零。约束恒等式仍成立，静态膨胀 Ward 恒等式不足以求三次核。此时恢复 $\mathscr F$ 中的 $\eta/4$ 以及 $a^3\epsilon\dot\eta\,\zeta_n^2\dot\zeta_n/2$ 顶角，原文在小 $\epsilon$ 下对任意三角形用

$$
\begin{aligned}
( g_kg_qg_p\psi_3^{(n)} )'&=g_kg_qg_p\frac{\eta'}2(A_k+A_q+A_p),\\
\psi_3^{\rm eff}&=\psi_3^{(n)}+2(A_q+A_p-A_k)\mathscr F-2iz^2(\mathscr F'-\eta'/4).
\end{aligned}
$$

顶角给正则动量增加 $z^2\eta'\zeta_n^2/4$，解回速度时正好抵消 $\mathscr F'$ 中显式的 $\eta'/4$，但第一式的历史积分仍在。增长模的局域换场系数为 $-6/4+3=3/2$，对应 $\zeta=\zeta_g+(3/5)f_{\rm NL}\zeta_g^2$ 的 $f_{\rm NL}=5/2$。

作者在 $\bar{\mathsf N}=0,2.4,9.6$ 处用宽度 $w$ 的 $(1+\tanh[(\bar{\mathsf N}-\bar{\mathsf N}_j)/w])/2$ 连接 $\eta=0,-6,2,0$，从早期真空积分到 $k<q,p<aH$，取 $\Delta_k=1$ 的首次交点。图 4 报告比超慢滚开始早一个 e-fold 出视界的模约经 $2.8$ 个 e-fold 达标；早六个以上的模在转变前已达标。峰附近有些模不到 $1.5$ 个 e-fold 就过阈值，此时系统与环境尺度并未充分分离；谱谷处峰诱导的一圈功率还可能超过所用树图功率。这些为原文数值结果，不能把慢滚的 $5.64$ 直接外推。

这个例子对正则引力的直接用途是：在解约束后给出系统生成元，还须检查它与指定环境生成元的对易关系，并在更换参考系时一起变换频带。$\delta^2 B=0$ 确保的是总辛形式不变，不能单独固定一组模的对易代数。文中既未在未约化的 Dirac 态空间证明因子化，也未由暴胀后的测量或再加热过程选择实际记录的算符对；§7 将后一个问题留给后续动力学。
