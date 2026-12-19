---
paper id: 2612.25059v1
title: On dynamical boundaries in 3D gravity and holography
authors:
  - Nele Callebaut
  - Matteo Selle
publication date: 2026-12-15T18:32:14Z
abstract: |-
  We study 3D Einstein gravity with Dirichlet, Neumann or conformal boundary conditions (DBC, NBC or CBC) imposed on timelike or spacelike end-of-the-world branes at finite cutoff, allowing for arbitrary cosmological constant. Rewriting the bulk Hamiltonian constraint as a generalized $T\bar{T}$-like trace flow, we derive brane effective actions with closed-form potential and curvature coupling. For a variety of examples, we demonstrate that the semiclassical NBC and CBC amplitudes are obtained by setting the corresponding DBC theory free. Evaluating the bulk action up to a fluctuating cutoff, we match the potential and curvature coupling of the effective action and show emergent JT and Liouville descriptions in appropriate asymptotic or small-fluctuation limits. Assuming suitable holographic dictionaries for the DBC theories reveals a common holographic interpretation in terms of a $T\bar T$-like deformed CFT set free, or equivalently as (deformed) conformal matter coupled to dilaton gravity. We argue that the gravitational sector originates from the anomalous Weyl behaviour of the seed theory, with related Liouville and JT-like descriptions. Our holographic proposal reproduces known conformal thermodynamics and central charges associated to non-umbilic CBC branes. For umbilic NBC branes, we establish a boundary--brane--bulk triality relating entanglement or pseudo-entropies of $T\bar{T}$-like deformed CFT$_2$, brane Wald entropies and the lengths of bulk geodesic segments. Finally, we propose an island rule for pseudo-entropy and demonstrate its agreement with the corresponding bulk geodesic result in a dS$_3$/CFT$_2$ braneworld setup.
comments: "66 pages, 9 figures"
url: https://arxiv.org/abs/2612.25059v1
summary: "在三维有限边界上把面积元换成平均曲率只消去 Brown–York 响应的迹；保留下来的无迹响应决定非脐形 CBC 热鞍点，而脐形鞍点的曲率耦合同时给出膜上的 Wald 熵和法向测地线段长度。"
tags: []
---

# 有限边界上对哪些度量分量积分？

给定三维 Einstein 引力的 Dirichlet 振幅 $\mathcal A_D(g)=e^{iW[g]}$，写二维诱导度量为 $g_{\mu\nu}=e^\Phi\gamma_{\mu\nu}$。只对 $\Phi$ 做驻相，固定 $[\gamma]$ 及与面积元共轭的平均曲率 $K$，得到 conformal boundary conditions（CBC）；连共形类也一起变分，才得到本文的零响应 Neumann boundary conditions（NBC）。在无整体商的最大对称态上，两种变分给出同一个脐形膜。换成圆柱后，即使 $\Phi$ 仍是常数，两者也不同：固定环面的长宽比允许非零的无迹应力，正是它给出共形能量。

[原文 v1](https://arxiv.org/abs/2612.25059v1) 的式号以下据 [HTML 全文](https://arxiv.org/html/2612.25059v1)。$W$ 取指定制备、指定填充的经典在壳作用量，量级为 $G^{-1}$。把几何源变成积分变量的处方称为 *setting free*；将原来的 Dirichlet 振幅再认作某个变形 CFT 的配分函数，是附加的全息假设。

## 边界极化与 Harlow–Wu 变分

[§2，(1)–(9)](https://arxiv.org/html/2612.25059v1#S2)，[§3，(34)–(40)](https://arxiv.org/html/2612.25059v1#S3)。$G_{MN}$ 为 Lorentzian 体度量，$G$ 为 Newton 常数，$\kappa=8\pi G$，曲率半径置一，$\Lambda=-1,0,1$。法向 $n$ 指向剔除的一侧，$n^2=\varepsilon$，$\varepsilon=+1$ 对应类时膜，$-1$ 对应类空膜；$K_{\mu\nu}=\frac12\mathcal L_n g_{\mu\nu}$。保留 EOW 膜 $\mathcal B$ 上的张力项，离壳作用量为

$$
 S_{\rm tot}=\frac1{2\kappa}\int_{\mathcal M}\sqrt{-G}(R_G-2\Lambda)\,d^3X
 +\frac{\varepsilon}{\kappa}\int_{\mathcal B}\sqrt{|g|}(K-T_0)\,d^2x .
$$

原文在 (3) 前略去所有一维边界项。下面按 [本库的 Harlow–Wu 约定](../../../../../Drafts/Sewing-compatible%20gravitational%20energy/formalism.md) 补出光滑固定膜的势。令 $h_{MN}=\delta G_{MN}$，$h=G^{MN}h_{MN}$，$h^{MN}$ 用背景度量升指标。则

$$
 \delta L=-\frac{(R^{MN}-\tfrac12 R_G G^{MN}+\Lambda G^{MN})h_{MN}}{2\kappa}\,\epsilon_G+d\Theta,
 \qquad \Theta=\frac1{2\kappa}\iota_v\epsilon_G,\quad v^M=\nabla_N h^{MN}-\nabla^M h .
$$

取背景 Gaussian collar $ds^2=\varepsilon d\rho^2+g_{\mu\nu}dx^\mu dx^\nu$，$n=\partial_\rho$，$\epsilon_{\mathcal B}=\iota_n\epsilon_G$。不要求扰动保持 Gaussian gauge。记 $h_\rho{}^\mu=g^{\mu\nu}h_{\rho\nu}$，$\mathcal D$ 是 $g$ 的联络，则

$$\begin{aligned}
 v^\rho&=\varepsilon\big[\mathcal D_\mu h_\rho{}^\mu-K^{\mu\nu}h_{\mu\nu}-\partial_\rho(g^{\mu\nu}h_{\mu\nu})\big]+Kh_{\rho\rho},\\
 2\delta K&=\partial_\rho(g^{\mu\nu}h_{\mu\nu})-2\mathcal D_\mu h_\rho{}^\mu-\varepsilon Kh_{\rho\rho}.
\end{aligned}$$

在 $v^\rho+2\varepsilon\delta K$ 中法向导数及 $h_{\rho\rho}$ 抵消。再变分面积元，固定 $T_0$，得

$$\begin{aligned}
 (\Theta+\delta\ell)|_{\mathcal B}&=dc_{\mathcal B}+\beta,\qquad
 c_{\mathcal B}=-\frac{\varepsilon}{2\kappa}\iota_{h_\rho{}^\mu\partial_\mu}\epsilon_{\mathcal B},\\
 \beta&=\Pi^{\mu\nu}\delta g_{\mu\nu}\,d^2x,\qquad
 \Pi^{\mu\nu}=\frac{\varepsilon\sqrt{|g|}}{2\kappa}\big[(K-T_0)g^{\mu\nu}-K^{\mu\nu}\big].
\end{aligned}$$

因此原文的归一化是 $T^{BY\,\mu\nu}=4\pi\Pi^{\mu\nu}/\sqrt{|g|}$，而 $\langle\mathcal T_{\mu\nu}\rangle=4\pi\delta W/(\sqrt{|g|}\delta g^{\mu\nu})=-T^{BY}_{\mu\nu}$。负号来自对逆度量变分。下文省略应力的一点函数括号。

取 $a=\sqrt{|g|}$，$K_{\rm TF}^{\mu\nu}=K^{\mu\nu}-Kg^{\mu\nu}/2$，把 $\delta g$ 的迹与无迹部分分开：

$$
 \beta=\frac{\varepsilon}{2\kappa}\left[-aK_{\rm TF}^{\mu\nu}e^\Phi\delta\gamma_{\mu\nu}+(K-2T_0)\delta a\right]d^2x .
$$

- DBC 固定 $g$。类时膜的 $\mathcal A_D$ 记为 $Z_D$，类空膜给出波泛函 $\Psi_D$。
- NBC 放开全部 $g$，自然边界方程是 $\Pi^{\mu\nu}=0$，即 $K_{\mu\nu}=T_0 g_{\mu\nu}$。动量约束 $\mathcal D^\mu(K_{\mu\nu}-Kg_{\mu\nu})=0$ 给出 $\partial_\nu T_0=0$。这里没有指定任意非零动量。
- CBC 的离壳边界项是 $\ell_C=\varepsilon K\epsilon_{\mathcal B}/(2\kappa)$。由无张力的 Dirichlet 作用量减去 $\varepsilon aK/(2\kappa)$ 后，$K\delta a\mapsto-a\delta K$，故

$$
 \beta_C=-\frac{\varepsilon a}{2\kappa}\left[K_{\rm TF}^{\mu\nu}e^\Phi\delta\gamma_{\mu\nu}+\delta K\right]d^2x .
$$

固定 $[\gamma]$ 和 $K(x)$ 即可令此式为零。等价的驻相计算是先把给定的 $K_{\rm src}(x)/2$ 当作 $T_0$ 放入 Dirichlet 泛函，再积分 $\Phi$；被积函数中的几何 $K[g]$ 要到驻点才等于 $K_{\rm src}$。这一区别决定了半个 GHY 项的变分。

于是 [式 (39)](https://arxiv.org/html/2612.25059v1#S3.E39) 的半经典内容是

$$\begin{aligned}
 \mathcal A_{\rm CBC}([\gamma],K_{\rm src})&\simeq\int\mathcal D\Phi\,e^{iW[\gamma,\Phi;K_{\rm src}/2]},\\
 \mathcal A_{\rm NBC}&\simeq\int\mathcal D\gamma\,\mathcal D\Phi\,e^{iW[\gamma,\Phi;T_0]} .
\end{aligned}$$

$\mathcal D\gamma$ 表示还要对独立的共形类数据做变分，包括存在的模参数；上式未规定规范商、测度或振荡积分的积分链。对类时壁，若 $\partial U=\Sigma_2-\Sigma_1+\mathcal B$，则

$$
 \theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c_{\mathcal B},\quad
 \Omega=\delta\theta,\quad \Omega_2-\Omega_1=-\int_{\mathcal B}\delta\beta,\quad
 \delta H_\xi=\Omega(\delta G,\mathcal L_\xi G)
$$

最后一个等号要求 $\xi$ 保持边界问题且右端可积。只看迹部分，$\delta K\wedge\delta a=-\delta a\wedge\delta K$，换极化不改变辛流；三种齐次边界条件各自在其允许切向量上令通量为零。若 $\mathcal B$ 是人工拼接面，应改为匹配 $g_L=g_R$、$\Pi_L+\Pi_R=0$ 及其线性化。此时两侧通量之和为零，不要求每侧单独为零；相反法向只自动消掉外曲率部分，两个同号张力项会留下界面源。带交角时还须匹配 corner 与实际 joint 处方。对移动边界要一同拉回体、壁和端点，$\delta(X^*G)=X^*(h+\mathcal L_{\delta X\circ X^{-1}}G)$；下文固定体解的截断面计算不是一般的扩展相空间构造。

## 法向 Hamiltonian 约束与二维迹流

[§2.1，(6)–(15)](https://arxiv.org/html/2612.25059v1#S2.SS1)。令 $\mathcal T=\mathcal T^\mu{}_\mu$，由上述响应反解

$$
 K=2T_0-4\varepsilon G\mathcal T,\qquad
 K_{\mu\nu}=T_0g_{\mu\nu}+4\varepsilon G(\mathcal T_{\mu\nu}-\mathcal T g_{\mu\nu}).
$$

二维迹反转不改变二次缩并，故

$$
 K_{\mu\nu}K^{\mu\nu}-K^2=-2T_0^2+8\varepsilon GT_0\mathcal T
 +16G^2(\mathcal T_{\mu\nu}\mathcal T^{\mu\nu}-\mathcal T^2).
$$

加上 $\varepsilon(R-2\Lambda)$ 等于零，得到 [式 (10)](https://arxiv.org/html/2612.25059v1#S2.E10)

$$
 T_0\mathcal T=-\frac c{12}R+\frac c6(\varepsilon T_0^2+\Lambda)+t\mathcal O_{\mathcal T\bar{\mathcal T}},\qquad
 c=\frac3{2G},\quad t=-2\varepsilon G=-\frac{3\varepsilon}c,
 \quad \mathcal O_{\mathcal T\bar{\mathcal T}}=\mathcal T_{\mu\nu}\mathcal T^{\mu\nu}-\mathcal T^2 .
$$

作为 Hamilton–Jacobi 方程这只用真空 Einstein 方程。把最末项解释成复合算符的期望值时，曲背景上采用半经典因子化。$T_0=0$ 时约束仍在，但不能除以 $T_0$ 解迹。对 CBC，即使 $K=2T_0$，Gauss 方程仍给

$$
 R=2(\Lambda+\varepsilon T_0^2)-\varepsilon K^{\rm TF}_{\mu\nu}K_{\rm TF}^{\mu\nu},
$$

NBC 才消去整个无迹张量。若 $T_0$ 作为外源随位置改变，动量约束给 $\mathcal D^\mu\mathcal T_{\mu\nu}=\varepsilon\partial_\nu T_0/(4G)$，不是无源守恒律。

对完整 $W[g]$，固定其他源时

$$
 \delta W=\frac1{4\pi}\int\sqrt{|\gamma|}\,(T_{\mu\nu}\delta\gamma^{\mu\nu}-T^\mu{}_\mu\delta\Phi)\,d^2x,
 \qquad T_{\mu\nu}=\mathcal T_{\mu\nu},\quad T^\mu{}_\mu=\gamma^{\mu\nu}T_{\mu\nu} .
$$

由 $R=e^{-\Phi}(R_\gamma-\Box\Phi)$，在参考度量上迹流是

$$
 T_0 T^\mu{}_\mu=-\frac c{12}(R_\gamma-\Box\Phi)+\frac c6e^\Phi(\varepsilon T_0^2+\Lambda)
 +te^{-\Phi}\big[T_{\mu\nu}T^{\mu\nu}-(T^\mu{}_\mu)^2\big].
$$

以下 $\nabla,\Box$ 用 $\gamma$。$te^{-\Phi(x)}$ 一般不是常数，$\varepsilon\Lambda=-1$、$T_0=1$ 时势的常数偏移才消失。

## $D(\Phi)$、$V(\Phi)$ 与未定的动能项

[§2.2，(16)–(33)](https://arxiv.org/html/2612.25059v1#S2.SS2)，[附录 A，(233)–(245)](https://arxiv.org/html/2612.25059v1#A1)。选 $R_\gamma=2k$，$k=0,\pm1$。以下按 $\Phi$ 的导数计阶，固定曲率标签 $k$，在对参考度量取变分后才设 $R_\gamma=2k$。令 $X=(\nabla\Phi)^2$，取

$$
 W_{\rm loc}=\frac c{48\pi}\int\sqrt{|\gamma|}\left[DR_\gamma+\frac12 EX+V\right]d^2x+\cdots.
$$

$\delta(\sqrt{|\gamma|}DR_\gamma)$ 的 Einstein 张量项在二维恒为零，余下 $\gamma_{\mu\nu}\Box D-\nabla_\mu\nabla_\nu D$，所以

$$
 T^{\rm loc}_{\mu\nu}=\frac c{12}\left[-\frac V2\gamma_{\mu\nu}+\gamma_{\mu\nu}\Box D-\nabla_\mu\nabla_\nu D
 +\frac E2\left(\nabla_\mu\Phi\nabla_\nu\Phi-\frac12\gamma_{\mu\nu}X\right)\right]+\cdots .
$$

在没有额外零阶态应力的扇区，写 $T_{\mu\nu}=\alpha\gamma_{\mu\nu}+U_{\mu\nu}$，$\alpha=-cV/24$，$U=O(\nabla^2)$。二次算符恰为 $-2\alpha^2-2\alpha\operatorname{tr}U+\mathcal O_{U\bar U}$。代回得到

$$\begin{aligned}
 -T_0 V&=-2k+2e^\Phi(\varepsilon T_0^2+\Lambda)+\frac{\varepsilon}{8}e^{-\Phi}V^2,\\
 F&:=T_0+\frac{\varepsilon}{4}e^{-\Phi}V=\pm\sqrt{\varepsilon(ke^{-\Phi}-\Lambda)},\qquad V=4\varepsilon e^\Phi(F-T_0),\\
 (T_0+2te^{-\Phi}\alpha)\operatorname{tr}U&=F\operatorname{tr}U=\frac c{12}\Box\Phi .
\end{aligned}$$

$E$ 项无迹。局域项给 $\operatorname{tr}U_{\rm loc}=c(D'\Box\Phi+D''X)/12$，因而在附录 A 的分解中 $D'=1/F$，却多出 $D''X$。取辅助场作用量

$$
 \int\sqrt{|\gamma|}\left[G(\Phi)X\psi-\nabla N\cdot\nabla\psi-NR_\gamma\right]d^2x .
$$

这里 $G(\Phi)$ 是附录的系数函数。两场方程为 $\Box\psi=R_\gamma$、$\Box N=-G(\Phi)X$。前两项的度量变分无迹，末项贡献 $-4\pi\Box N$，所以可取

$$
 W_{\rm nonloc}\supset-\frac c{48\pi}\int\sqrt{|\gamma|}\,D'' X\Box^{-1}R_\gamma\,d^2x,
 \qquad D''=\frac{\varepsilon k e^{-\Phi}}{2F^3} .
$$

这给出一个局部迹的补偿，不固定完整泛函。特别是闭球面上 $\int\sqrt\gamma R_\gamma=8\pi$，$\Box\psi=R_\gamma$ 没有全局光滑解；使用逆算符须另定零模和整体项，非紧情形须定 Green 函数的边界条件。常 $\Phi$ 的结果可绕开这个逆算符直接求出。

令 $r=e^{\Phi/2}$，正支 $dD=2dr/\sqrt{\varepsilon k-\varepsilon\Lambda r^2}$。下列常数取原文 (24)–(27) 的填充归一化：

| $\varepsilon\Lambda$ | $\varepsilon k$ | $D$ | 非退化区间，$F\ne0$ |
|---|---|---|---|
| $-1$ | $1$ | $2\operatorname{arsinh}r$ | $r>0$ |
| $-1$ | $0$ | $2\log r$ | $r>0$ |
| $-1$ | $-1$ | $2\operatorname{arcosh}r$ | $r>1$ |
| $1$ | $1$ | $2\arcsin r$；负支 $2\arccos r$ | $0<r<1$ |
| $0$ | $1$ | $2r$ | $r>0$ |

$\Lambda=k=0$ 时 $F=0$，$V=-4\varepsilon T_0e^\Phi$，常值 $D_0$ 只与常 Weyl 因子相容，不能解任意 $\Phi$ 的二阶迹流。其余分支遇到 $F=0$ 也不能以 $\Phi$ 作光滑径向坐标。

### 四阶项从哪一部分应力产生

把 $d=D'$、$H_{\mu\nu}=\nabla_\mu\nabla_\nu\Phi$ 代入上面的 $U_{\rm loc}$，利用二维迹反转得到

$$\begin{aligned}
 \frac{144}{c^2}\mathcal O_{U_{\rm loc}\bar U_{\rm loc}}={}&d^2[H_{\mu\nu}H^{\mu\nu}-(\Box\Phi)^2]
 +d(2d'-E)\nabla^\mu\Phi\nabla^\nu\Phi H_{\mu\nu}\\
 &+d(E/2-2d')X\Box\Phi+(E^2/8-Ed'/2)X^2 .
\end{aligned}$$

附录 A.2 暂把 $t$ 当独立变量，在其他量固定、此部分于 $t=0$ 消失的处方下乘以 $t e^{-\Phi}/(4\pi T_0)$ 积分。具体地，带权 $f=e^{-\Phi}d^2$ 的第一项分部积分给

$$
 -fR_{\mu\nu}\nabla^\mu\Phi\nabla^\nu\Phi+f'X\Box\Phi-\tfrac12 f'\nabla\Phi\cdot\nabla X .
$$

合并后 $\nabla\Phi\cdot\nabla X/2$ 的系数为 $e^{-\Phi}(d^2-dE)$。再分部积分，利用 $d^2/2-dd'=-\varepsilon\Lambda/(2F^4)$，所得部分为

$$\begin{aligned}
 W_{\rm loc}^{(4)}\big|_{U^2}=-\frac{\varepsilon c}{192\pi T_0}\int\sqrt{|\gamma|}\,e^{-\Phi}\Bigg[&-\frac{R_{\mu\nu}\nabla^\mu\Phi\nabla^\nu\Phi}{F^2}
 +\left(\frac E F-\frac3{2F^2}\right)X\Box\Phi\\
 &+\left(\frac{E^2}8+\frac{E'-E}{2F}-\frac{\varepsilon\Lambda}{2F^4}\right)X^2\Bigg]d^2x .
\end{aligned}$$

这里和以下降阶都假定无一维端点贡献或单独处理端点。当 $\varepsilon\Lambda=-1$，$\Phi=\sigma-2\log\epsilon$，$T_0,E,F=1+O(\epsilon^2)$ 且展开可微，方括号化为 $(X^2-4X\Box\Phi-8R_{\mu\nu}\nabla^\mu\Phi\nabla^\nu\Phi)/8$，给出 (31) 的 $O(\epsilon^2)$ 局域项。平直体 $k=\varepsilon$ 则 $F=\epsilon e^{-\sigma/2}$，$T_0\sim\epsilon$，$E\sim e^{\sigma/2}/\epsilon$，固定有限 $\sigma$ 时这一项为 $O(\epsilon^{-1})$，四阶应力的反馈和非局域项不再受抑制。(245) 不是完整四阶作用量；固定诱导度量时原作用量对 $T_0$ 的依赖全在面积项，部分结果里的 $1/T_0$ 不可能是完整导数项的张力依赖。

## 常截断面：定出积分常数的是填充

[§§3.1–3.2，(41)–(62)](https://arxiv.org/html/2612.25059v1#S3.SS1)，[§5.1.1，(92)–(100)](https://arxiv.org/html/2612.25059v1#S5.SS1.SSS1)。若态保留最大对称性，$T_{\mu\nu}=\alpha\gamma_{\mu\nu}$，直接由迹流取 $\alpha=c\varepsilon e^\Phi(T_0-F)/6$。记 $V_2=\int\sqrt{|\gamma|}\,d^2x$，需要时调节体积。由于 $F'=-\varepsilon ke^{-\Phi}/(2F)$，

$$
 \partial_\Phi(kD+2\varepsilon e^\Phi(F-T_0))=\frac{k}{F}+2\varepsilon e^\Phi(F-T_0)-\frac{k}{F},
$$

所以积分 $\partial_\Phi W=-V_2\alpha/(2\pi)$ 给

$$
 W=\frac{cV_2}{24\pi}\big[kD+2\varepsilon e^\Phi(F-T_0)\big]+\text{常数} .
$$

这也是 $D'R_\gamma+V'=(R_\gamma-2k)/F+V$ 的常场版本。$R_\gamma=2k$ 时 Weyl 驻点就是 $V=0$，由各向同性已足以使全部应力消失。$k\ne0$ 时 $e^{\Phi^\star}=k/(\Lambda+\varepsilon T_0^2)>0$ 且要选 $F(\Phi^\star)=T_0$ 的支；$k=0$ 要求 $\Lambda+\varepsilon T_0^2=0$ 并保留常尺度模。

体内取 $ds^2=\varepsilon d\rho^2+e^{2A(\rho)}\gamma_{\mu\nu}dx^\mu dx^\nu$，保留 $\rho<\bar\rho$。约束和法向方程分别给

$$
 \dot A^2=\varepsilon(ke^{-2A}-\Lambda),\qquad \ddot A=-\varepsilon ke^{-2A}.
$$

于是 $e^A$ 依上表各行依次为 $\sinh\rho,e^\rho,\cosh\rho,\sin\rho$（或 $\cos\rho$）、$\rho$；平直体平膜另有常 $e^{A_0}$。$K^\mu{}_\nu=\dot A\delta^\mu_\nu$，$\Phi=2A(\bar\rho)$，$F=\dot A(\bar\rho)$。又 $R_G=6\Lambda$，故

$$\begin{aligned}
 \partial_\rho(\rho R_\gamma-2\varepsilon e^{2A}\dot A)
 &=2k-2\varepsilon e^{2A}(2\dot A^2+\ddot A)=4\Lambda e^{2A},\\
 16\pi G S_{\rm tot}&=V_2\left[\bar\rho R_\gamma-2\varepsilon e^{2A}\dot A+2\varepsilon e^{2A}(2\dot A-T_0)\right]_{\bar\rho} .
\end{aligned}$$

下端按原文表 2 的坐标区间取原函数为零的参考面，弯曲切片取 $\rho=0$，指数切片可取 $-\infty$。因此 $D=2\bar\rho$，不再有自由的 Euler 项常数。$\dot A=T_0$ 时

$$
 -i\log\mathcal A_{\rm NBC/CBC}=\frac{ckV_2}{24\pi}D(\Phi^\star),\qquad
 D(\Phi^\star)=\begin{cases}
 \log[\varepsilon k(T_0+1)/(T_0-1)] &\varepsilon\Lambda=-1,\ k\ne0,\ T_0>0,\\
 2\arctan(1/T_0)&\varepsilon\Lambda=1,\ T_0>0,\\
 -2\arctan T_0&\varepsilon\Lambda=1,\ T_0<0,\\
 2/T_0&\Lambda=0,\ k=\varepsilon,\ T_0>0 .
 \end{cases}
$$

CBC 代 $T_0=K/2$。这里平膜的作用量为零不适用于有整体认同的平环面。$\sin\rho$ 与 $\cos\rho$ 两种切片在 $F=0$ 处即使诱导半径相同，选取的参考面也不同。

## 起伏截断面的作用量与线性化边界方程

[§4，(63)–(83)](https://arxiv.org/html/2612.25059v1#S4)，[附录 B，(246)–(248)](https://arxiv.org/html/2612.25059v1#A2)。固定上述体解，改放在 $\rho=\tilde\rho(x)=\bar\rho+\tilde\phi(x)$，此时体方程成立，膜方程尚未施加。写 $Y=(\nabla\tilde\rho)^2$，$Q=1+\varepsilon e^{-2A}Y>0$，由秩一更新及 $n\cdot(\partial_\mu+\partial_\mu\tilde\rho\,\partial_\rho)=0$，

$$
 g_{\mu\nu}=e^{2A}\gamma_{\mu\nu}+\varepsilon\partial_\mu\tilde\rho\partial_\nu\tilde\rho,\quad
 \sqrt{|g|}=e^{2A}\sqrt{|\gamma|}\sqrt Q,\qquad
 n^M=Q^{-1/2}(1,-\varepsilon e^{-2A}\nabla^\mu\tilde\rho).
$$

先在固定 $\rho$ 处微分，再限制到图面：

$$\begin{aligned}
 \frac{\sqrt{|g|}K}{\sqrt{|\gamma|}}
 &=\sqrt Q\left[\partial_\rho\left(\frac{e^{2A}}{\sqrt Q}\right)-\varepsilon\nabla_\mu\left(\frac{\nabla^\mu\tilde\rho}{\sqrt Q}\right)\right]\\
 &=2e^{2A}\dot A+\frac{\varepsilon\dot A Y}{Q}-\varepsilon\Box\tilde\rho
 +\frac{e^{-2A}}{2Q}\nabla\tilde\rho\cdot\nabla Y .
\end{aligned}$$

用前面的 EH 原函数逐点积分。除去 $-2\Box\tilde\rho$ 的端点积分，得到 [式 (66)](https://arxiv.org/html/2612.25059v1#S4.E66)

$$
 W[\gamma,\tilde\rho]=\frac1{16\pi G}\int\sqrt{|\gamma|}\left[\tilde\rho R_\gamma+2\varepsilon e^{2A}(\dot A-T_0\sqrt Q)
 +\frac{2\dot A Y+\varepsilon e^{-2A}\nabla\tilde\rho\cdot\nabla Y}{Q}\right]_{\rho=\tilde\rho}d^2x .
$$

在此 ansatz 内不要求振幅小。按导数展开，$2\dot A Y/Q$ 中的 $-2\varepsilon e^{-2A}\dot A Y^2$ 与末项分部积分产生的 $+2\varepsilon e^{-2A}\dot A Y^2$ 抵消，故方括号是

$$
 \tilde\rho R_\gamma+2\varepsilon e^{2A}(\dot A-T_0)+(2\dot A-T_0)Y
 +\varepsilon e^{-2A}\left(\frac{T_0}{4}Y^2-Y\Box\tilde\rho\right)+O(\nabla^6).
$$

零阶关系 $\Phi=2A(\tilde\rho)$ 恢复 $D,V$。由于 $\partial_\mu\tilde\rho\partial_\nu\tilde\rho$ 的无迹部分，等式不能不加修正地用于导数项。例如在常膜附近，若 $x^\mu=w^\mu+v^\mu(w)$，$v=O(\tilde\phi^2)$，按 (70) 恢复共形规范要求

$$\begin{aligned}
 2\nabla_{(\mu}v_{\nu)}-\gamma_{\mu\nu}\nabla\cdot v
 &=-\varepsilon\epsilon^2\left(\partial_\mu\tilde\phi\partial_\nu\tilde\phi-\tfrac12\gamma_{\mu\nu}(\nabla\tilde\phi)^2\right),\\
 \sigma:=\Phi+2\log\epsilon
 &=2T_0\tilde\phi-\varepsilon k\epsilon^2\tilde\phi^2+\nabla\cdot v
 +\tfrac12\varepsilon\epsilon^2(\nabla\tilde\phi)^2+O(\tilde\phi^3),
 \qquad \epsilon=e^{-A(\bar\rho)} .
\end{aligned}$$

这里取 $\dot A(\bar\rho)=T_0$。第一式要反演共形 Killing 算子；全局还可能要变模。原文 (144) 只保留第二式无导数的部分。(71) 用 $\mathcal D\tilde\rho$ 代 $\mathcal D\Phi$ 还假定完整泛函匹配、Jacobian 只贡献 $O(c^0)$。

### 固定有限截断，先做小振幅展开

令 $P(\rho)=2\varepsilon e^{2A}(\dot A-T_0)$，有 $P'=4\varepsilon e^{2A}\dot A(\dot A-T_0)-2k$，故 $P'(\bar\rho)=-2k$、$P''(\bar\rho)=-4kT_0$。按 (77) 减去同一 $\bar\rho$ 处单位张力的参考作用量，得

$$
 \hat S=\frac1{16\pi G}\int\sqrt{|\gamma|}\left[\frac{2\varepsilon(1-T_0)}{\epsilon^2}+\tilde\phi(R_\gamma-2k)
 +T_0\big((\nabla\tilde\phi)^2-2k\tilde\phi^2\big)\right]d^2x+O(\tilde\phi^3).
$$

线性项是 JT 耦合；$T_0\ne0$ 时势的两阶可合写为 $k(1-e^{2T_0\tilde\phi})/T_0$，并未确定三阶以后也是 Liouville。这里可直接与几何方程比较。在固定 $\gamma$、$R_\gamma=2k$ 的背景上，线性化图面的混合外曲率为

$$
 \delta K^\mu{}_\nu=\ddot A\tilde\phi\,\delta^\mu_\nu-\varepsilon\epsilon^2\nabla^\mu\nabla_\nu\tilde\phi,
 \qquad \delta K=-\varepsilon\epsilon^2(\Box+2k)\tilde\phi .
$$

所以二次作用量给出的 $(\Box+2k)\tilde\phi=0$ 正是 $\delta K=0$。NBC 还要 $\nabla_\mu\nabla_\nu\tilde\phi=-k\gamma_{\mu\nu}\tilde\phi$，不能把全部 CBC 标量解计作 NBC 模。$T_0=0$ 时 $\delta\Phi=2T_0\tilde\phi$ 退化，从图面作用量的零二次系数推不出平均曲率方程消失。

### 固定光滑的有限位移，取 $\epsilon\to0$

[§4.1](https://arxiv.org/html/2612.25059v1#S4.SS1) 与 [§5.2，(101)–(113)](https://arxiv.org/html/2612.25059v1#S5.SS2)。当 $\varepsilon\Lambda=-1$，正支有

$$
 e^{A(\bar\rho+\tilde\phi)}=\epsilon^{-1}(\cosh\tilde\phi+\sqrt{1+\varepsilon k\epsilon^2}\sinh\tilde\phi),\quad
 \sigma=2\tilde\phi+O(\epsilon^2).
$$

取 $T_0=1+\tau\epsilon^2+O(\epsilon^4)$，则 $2\varepsilon e^{2A}(\dot A-T_0)=k-2\varepsilon\tau e^{2\tilde\phi}+O(\epsilon^2)$。参考项消去 $k$ 和 $\bar\rho R_\gamma$，$2\dot A-T_0\to1$。独立地，在重整化应力有界的假设下，迹流的二次项为 $O(\epsilon^2)$，

$$
 -\frac{4\pi}{\sqrt{|\gamma|}}\frac{\delta W}{\delta\sigma}
 =-\frac c{12}(R_\gamma-\Box\sigma)+\frac{\varepsilon c}3\tau e^\sigma+o(1).
$$

用单位张力、$\sigma=0$ 的泛函定积分常数，两种计算给同一个差值

$$
 S_L=\frac c{48\pi}\int\sqrt{|\gamma|}\left[\sigma R_\gamma+\tfrac12(\nabla\sigma)^2-4\varepsilon\tau e^\sigma\right]d^2x
 =\frac1{16\pi G}\int\sqrt{|\gamma|}\left[\tilde\phi R_\gamma+(\nabla\tilde\phi)^2-2\varepsilon\tau e^{2\tilde\phi}\right]d^2x .
$$

常截断鞍点有 $\tau=\varepsilon k/2$。对 $\Lambda=0$、$k=\varepsilon$，$e^A=\rho$，则要减去张力 $\epsilon$ 的常膜。取 $T_0=\epsilon+\tau\epsilon^2+O(\epsilon^3)$，$\sigma=2\log(1+\epsilon\tilde\phi)+O(\epsilon^2)$。从 $D=2e^{\Phi/2}$、$V=4\varepsilon(e^{\Phi/2}-T_0e^\Phi)$ 得

$$
 D-D_{\rm ref}\to2\tilde\phi,\qquad V\to-4\varepsilon(\tilde\phi+\tau),\qquad E(\nabla\sigma)^2=O(\epsilon),
$$

故局域差值趋于 $\frac1{16\pi G}\int\sqrt{|\gamma|}[\tilde\phi(R_\gamma-2\varepsilon)-2\varepsilon\tau]d^2x$。这是 JT 而非有限 Weyl 变换的生成泛函；固定非零 $\sigma$ 会留下 $2(e^{\sigma/2}-1)R_\gamma/\epsilon$，调张力无法消掉。$\varepsilon\Lambda=1$ 在实切片上根本没有此大半径极限。

## 全息输入与三种物质、引力分法

[§5.1，(84)–(91)](https://arxiv.org/html/2612.25059v1#S5.SS1)，[§8，(232)](https://arxiv.org/html/2612.25059v1#S8)。迹流不指定种子、态或填充。类时 AdS 取通常的 AdS/CFT；类空 dS 假定未来波泛函等于一个 Euclidean CFT 配分函数，允许非幺正和复共形数据。对另外两类曲体，原文借用的拼接分别是：

- 类时 dS 的 $k=1$ 切片，把 AdS 的 $\sinh\rho$ 流与 dS 的 $\sin\rho$ 流在 $\Phi\to-\infty$ 的缩点匹配配分函数。
- 类空 AdS 的 $k=-1$ 切片，先在 Euclidean AdS 中沿 $\cosh\rho$ 演化至单位半径、$K=0$ 的切片，再沿 Lorentzian 的 $\cos\rho$ 演化。按 (91) 统一用 Lorentzian 记法时两侧 $T_0$ 反号；NBC/CBC 接点两边都趋零。一般振幅还要处理相对 Wick 因子。

平直体的 Carrollian 种子需要另取退化边界和应力的极限；(232) 提议利用 $\sinh\rho\sim\rho$ 从 $\Lambda=-\varepsilon$ 在缩点接到平直流，尚不是已建立的字典。这些匹配的是选定振幅，并未证明一般区域的正则拼接。

[§5.3，(114)–(149)](https://arxiv.org/html/2612.25059v1#S5.SS3)。以下各分法保持总 $W$ 不变。

**一、固定 Liouville 引力。** 由张力项，$W(T_0)-W(1)=\frac c{48\pi}\int\sqrt{|\gamma|}\,4\varepsilon(1-T_0)e^\Phi d^2x$。把此项及 $\Phi R_\gamma+\tfrac12(\nabla\Phi)^2$（相同总系数）归给 $\widetilde S$。剩余物质的迹为 $\operatorname{tr}\widetilde T=\operatorname{tr}T|_{1}-c\Box\Phi/12$，而

$$
 \frac{4\pi}{\sqrt{|\gamma|}}\frac{\delta\widetilde W}{\delta\Phi}
 =-\operatorname{tr}\widetilde T-\frac c{12}R_\gamma .
$$

转走的二阶应力与零阶 $\alpha\gamma_{\mu\nu}$ 的交叉项为 $-2\alpha(c\Box\Phi/12)$，乘 $te^{-\Phi}$ 后正是 (124) 中 $c(1-F)\Box\Phi/12$。物质不再单独满足原 Weyl 恒等式。

**二、固定有限截断的物质。** 令 $\Phi_0=-2\log\epsilon$，$W_{T\bar T}=W[\gamma,\Phi_0;1]$，$\hat S=W-W_{T\bar T}$。物质迹流的耦合是 $\tilde t=t\epsilon^2$，还含 $c(\varepsilon+\Lambda)/(6\epsilon^2)$，仅 $\varepsilon\Lambda=-1$ 时为普通 $T\bar T$ 流。局域引力系数为

$$
 \hat D=D(\Phi_0+\sigma)-D(\Phi_0),\quad
 \hat V=V(\Phi_0+\sigma;T_0)-V(\Phi_0;1),\quad \hat E=E(\Phi_0+\sigma).
$$

若物质态满足 $\hat T_{\mu\nu}=\alpha\gamma_{\mu\nu}$，$\alpha=\varepsilon c(1-F(\Phi_0))/(6\epsilon^2)$，把 $T_{\mu\nu}=\hat T_{\mu\nu}+t_{\mu\nu}$ 代回，得 (138)

$$\begin{aligned}
 (T_0+2\tilde t e^{-\sigma}\alpha)t^\mu{}_\mu={}&-\frac c{12}(R_\gamma-\Box\sigma)+\frac{ce^\sigma}{6\epsilon^2}(\varepsilon T_0^2+\Lambda)\\
 &+\tilde t e^{-\sigma}(\mathcal O_{t\bar t}-2\alpha^2)-2T_0\alpha .
\end{aligned}$$

一般态的交叉项另有 $2\hat T^{\mu\nu}_{\rm TF}t_{\mu\nu}$。取 $F(\Phi_0)=T_0\ne0$，用 $V'=V-2k/F$，得 (142) 中局域积分核

$$
 \hat D R_\gamma+\hat V+\tfrac12\hat E(\nabla\sigma)^2=
 \frac{4\varepsilon(1-T_0)}{\epsilon^2}+\left(\frac{\sigma}{T_0}+\frac{\varepsilon k\epsilon^2\sigma^2}{4T_0^3}\right)(R_\gamma-2k)
 -\frac{k}{T_0}\sigma^2+\tfrac12 E(\Phi_0)(\nabla\sigma)^2+O(\sigma^3).
$$

代 $\sigma=2T_0\tilde\phi-\varepsilon k\epsilon^2\tilde\phi^2+\cdots$，两项正比 $\tilde\phi^2(R_\gamma-2k)$ 的修正相消。在只比较所列局域项、背景 $R_\gamma=2k$ 时动能匹配要求 $E(\Phi_0)=1/T_0$，不是二阶迹流已推出的恒等式。

[附录 C，(249)–(259)](https://arxiv.org/html/2612.25059v1#A3) 取 $\varepsilon\Lambda=-1$，$T_0=\sqrt{1-ck\tilde t/3}$，$\alpha=(T_0-1)/(2\tilde t)$。记 $p=ck/6$，则 $T_0=1-p\tilde t-p^2\tilde t^2/2+\cdots$，$\alpha=-p/2-p^2\tilde t/4+\cdots$。在 $R_\gamma=2k$ 上按 $\tilde t$ 展开 (138)：

$$\begin{aligned}
 \operatorname{tr}t^{(0)}&=\frac c{12}\Box\sigma+pe^\sigma,\\
 \operatorname{tr}t^{(1)}&=e^{-\sigma}\mathcal O^{(0)}_{t\bar t}+(1+e^{-\sigma})\left(p\operatorname{tr}t^{(0)}-\frac{p^2}2\right).
\end{aligned}$$

$\hat S^{(0)}$ 即 $\tau=\varepsilon k/2$ 的 $S_L$。从精确差值另行展开得到 $\hat D=\sigma-\varepsilon k\epsilon^2(1-e^{-\sigma})/2+O(\epsilon^4)$，$\hat V=-2ke^\sigma+\varepsilon k^2\epsilon^2(e^\sigma-e^{-\sigma}+1)/2+O(\epsilon^4)$。$D''$ 项给 (258) 的 $-\varepsilon ck\epsilon^2 e^{-\sigma}(\nabla\sigma)^2\Box^{-1}R_\gamma/(96\pi)$；$\hat E$ 的 $\epsilon^2$ 系数仍未定。

**三、固定未变形共形物质。** 对 $\varepsilon\Lambda=-1$ 只对参考物质取极限，

$$
 W_{\rm CFT}[\gamma]=\lim_{\epsilon\to0}\left[W_{T\bar T}+\frac c{24\pi}\log\epsilon\int\sqrt{|\gamma|}R_\gamma\,d^2x\right],\qquad \bar S=W-W_{\rm CFT} .
$$

这一步不同于 (104) 中把对数项留在参考泛函内。由 $D(\Phi_0)=-2\log\epsilon+2\log[2/(2-k^2)]+o(1)$，$V(\Phi_0;1)\to2k$，有 $\bar D=D-2\log[2/(2-k^2)]$，$\bar V=V-2k$。Euler 项不改变光滑闭膜的局域应力，却会改变分配给引力的 Wald 熵。

## 平环面为何能有非零 CBC 能量

[§6.1，(150)–(171)](https://arxiv.org/html/2612.25059v1#S6.SS1)。取 $\gamma=-\varepsilon\beta^2dt^2+d\phi^2$，$\phi\sim\phi+1$，$L=e^{\Phi/2}$，$B=\beta L$。柱面上先把固有 lapse $B$、周长 $L$ 当作独立源。平移不变、零角动量的固定态 $n$ 满足

$$
 E_n=-\frac{\varepsilon T_{tt}}{2\pi\beta^2},\qquad p_n=-\frac{T_{\phi\phi}}{2\pi},\qquad
 \mathcal E_n=E_n/L,\qquad \mathcal P_n=p_n/L^2 .
$$

$\delta g^{tt}=2\varepsilon\delta B/B^3$，$\delta g^{\phi\phi}=-2\delta L/L^3$，于是

$$
 \delta W_n=\Delta t(-\mathcal E_n\delta B+B\mathcal P_n\delta L),\qquad \mathcal P_n=-\partial_L\mathcal E_n .
$$

第二式由混合导数对易和固定态的固有响应不依赖 $B$ 得到。参考度量上的 $T^\mu{}_\nu$ 本征值是 $2\pi L\mathcal E_n,2\pi L^2\mathcal E_n'$，故二次算符是 $-8\pi^2 L^3\mathcal E_n\mathcal E_n'$。代入迹流并完成平方，

$$\begin{aligned}
 T_0(\mathcal E_n+L\mathcal E_n')&=\frac c{12\pi}(\varepsilon T_0^2+\Lambda)L+\frac{12\pi\varepsilon}c\mathcal E_n\mathcal E_n',\\
 0&=\partial_L\left[\left(T_0L-\frac{12\pi\varepsilon}c\mathcal E_n\right)^2+\varepsilon\Lambda L^2\right],\\
 \mathcal E_n&=\frac{c\varepsilon}{12\pi}\left(T_0L-\sqrt{C_n-\varepsilon\Lambda L^2}\right).
\end{aligned}$$

反转保留侧选另一个根。$\varepsilon\Lambda=-1,T_0=1$ 时，大 $L$ 的 $1/L$ 系数为 $-c\varepsilon C_n/(24\pi)$，与 $2\pi(\Delta_n-c/12)$ 匹配给 $C_{\rm vac}=4\varepsilon\pi^2$。$T_0$ 改变的是态无关的面积能，迹流本身不定 $C_n$。

类时壁 Wick 转动后，两个固有周期为 $B,L$，$\beta=B/L$ 是形状参数。沿用原文的 Lorentzian 记法保留 $\Delta t$，下式为两项选定的真空道贡献，非整个谱的求和：

$$\begin{aligned}
 W^{\rm sp}/\Delta t&=-B\mathcal E_{\rm vac}(L)=\frac{c\varepsilon}{12\pi}B(\sqrt{C-\varepsilon\Lambda L^2}-T_0L),\\
 W^{\rm th}/\Delta t&=-L\mathcal E_{\rm vac}(B)=\frac{c\varepsilon}{12\pi}L(\sqrt{C-\varepsilon\Lambda B^2}-T_0B).
\end{aligned}$$

以热道为例，减掉局域势给的 $c\varepsilon LB(\sqrt{-\varepsilon\Lambda}-T_0)/(12\pi)$ 后，余下

$$
 \frac{W^{\rm th}_{\rm nonloc}}{\Delta t}=\frac{c\varepsilon}{12\pi}\frac LB\frac{C}{\sqrt{C/B^2-\varepsilon\Lambda}+\sqrt{-\varepsilon\Lambda}} .
$$

这是 (167) 中保留整体制备信息的部分。$\varepsilon\Lambda=1$ 时平参考膜局域根本身不是实数，需合并后才谈实热解。固定 $L$ 取 $-\partial_B$ 和 $1-B\partial_B$ 作用在 $W/\Delta t$ 上，空间道得 $\mathcal E_{\rm vac}(L)$ 和零熵，热道得

$$
 \mathcal E_D^{\rm th}=\frac{c\varepsilon L}{12\pi}\left(T_0+\frac{\varepsilon\Lambda B}{\sqrt{C-\varepsilon\Lambda B^2}}\right),\qquad
 \mathcal S_D^{\rm th}=\frac{c\varepsilon CL}{12\pi\sqrt{C-\varepsilon\Lambda B^2}} .
$$

### 保持 $\beta,K$ 做 Weyl 驻相

[§6.2，(172)–(185)](https://arxiv.org/html/2612.25059v1#S6.SS2)。令 $u=e^\Phi$，空间道 $C_a=C$，热道 $C_a=C/\beta^2$。令 $q=\varepsilon\Lambda$，写成

$$
 \frac{W^a}{\Delta t}=\frac{c\varepsilon\beta}{12\pi}\left[\sqrt{C_a u-qu^2}-\frac K2u\right].
$$

对 $u$ 求导后不必先平方。记 $y=\sqrt{C_a/u-q}>0$，则

$$
 K=\frac{C_a-2qu}{\sqrt{C_a u-qu^2}}=y-\frac qy,\quad
 C_a=u y(2y-K),\qquad u(y-K/2)=\frac{C_a}{2y} .
$$

因 $u>0$，$2y-K$ 的号由 $C$ 决定。非零 $C$ 下取 $s=\operatorname{sgn} C$，$2y=K+s\sqrt{K^2+4q}$，故

$$
 u^\star=\begin{cases}
 \dfrac{C_a}{2q}\left(1-\dfrac{sK}{\sqrt{K^2+4q}}\right),&q=\pm1,\\[4pt]
 C_a/K^2,&q=0 .
 \end{cases}
$$

$q=-1$ 要求 $K>2$，$q=1$ 要求 $C>0$，$q=0$ 要求 $C,K>0$。$C=0$ 须回原方程，例如 $q=-1,K=2$ 时整个 Weyl 方向平坦。非退化鞍点给 [式 (177)–(179)](https://arxiv.org/html/2612.25059v1#S6.E179)

$$
 \frac{-i\log\mathcal A_{\rm CBC}^{\rm sp,th}}{\Delta t}
 =\frac{\pi c_{\rm conf}}6\begin{cases}\beta&\mathrm{sp},\\1/\beta&\mathrm{th},\end{cases}
 \qquad c_{\rm conf}=\frac{\varepsilon C}{2\pi^2}\frac c{K+s\sqrt{K^2+4\varepsilon\Lambda}} .
$$

只对常尺度模再求一次导数，有 $\partial_\Phi^2 W^a|_\star/\Delta t=-c\varepsilon\beta C_a^2/(48\pi u^\star y^3)$。这不检验非均匀模稳定性。另一方向上 $\partial_\beta W^a|_\star$ 一般不为零：如再对共形模变分，热态并非这种零动量 NBC 的鞍点。

在鞍点 $\partial_L W|_\beta=0$，故 $d W^\star/d\beta=L^\star\partial_B W|_L$，而不是直接按原来的固有时间读能量。于是 $\mathcal E_{\rm conf}^a=L_a^\star\mathcal E_D^a|_\star$，$\mathcal S_{\rm conf}^a=\mathcal S_D^a|_\star$，

$$\begin{aligned}
 \mathcal E^{\rm sp}_{\rm conf}&=-\frac{\pi c_{\rm conf}}6, &\mathcal S^{\rm sp}_{\rm conf}&=0,\\
 \mathcal E^{\rm th}_{\rm conf}&=\frac{\pi c_{\rm conf}}{6\beta^2}, &\mathcal S^{\rm th}_{\rm conf}&=\mathcal C^{\rm th}_{\rm conf}=\frac{\pi c_{\rm conf}}{3\beta} .
\end{aligned}$$

正 $c_{\rm conf}$ 时热熵为 $2\pi\sqrt{c_{\rm conf}\mathcal E^{\rm th}_{\rm conf}/(6\pi)}$。类空膜上这些导数只是波泛函的形式响应。这里的 $c_{\rm conf}$ 从热力学读出，并未计算相空间荷的 Virasoro 中心扩张。

### 体内独立计算

[§6.3，(186)–(203)，表 3](https://arxiv.org/html/2612.25059v1#S6.SS3)。取

$$
 ds^2=\frac{\varepsilon dr^2}{f(r)}-\varepsilon f(r)d\tau^2+r^2d\phi^2,
 \quad f=C_b-\varepsilon\Lambda r^2,\quad f(L)>0,\quad \Delta\tau=\frac{B\Delta t}{\sqrt{f(L)}} .
$$

保留 $r<L$ 时 $n=\sqrt f\,\partial_r$，外曲率的两个本征值为 $f'/(2\sqrt f)$ 与 $\sqrt f/L$，差为 $-C_b/(L\sqrt f)$。$T^{BY}_{tt}$ 只含第二个本征值和张力，给

$$
 \frac{\varepsilon L}{2\pi B^2}T^{BY}_{tt}=\frac{\varepsilon}{\kappa}(T_0 L-\sqrt{f(L)}) .
$$

固定几何态对应 $C_n=C_b$。以下取 $\varepsilon=1$。若空间圈收缩，$r=0$ 处由 $\phi$ 周期为一得 $C_b=4\pi^2$。以 $\Delta\tau/\kappa$ 为单位，EH 为 $\Lambda L^2$，GHY 为 $Lf'/2+f=4\pi^2-2\Lambda L^2$，和为 $f(L)$；加张力项 $-T_0L\sqrt f$ 即 $W^{\rm sp}$。

热圈收缩时 BTZ 外区取 $r_h\le r\le L$，dS cosmic filling 取 $L\le r\le r_h$，后一种外法向为 $-\sqrt f\,\partial_r$。$C_b=\Lambda r_h^2$，光滑性给 $\Delta\tau/\Delta t=2\pi/r_h$，故 $r_h=2\pi L/\sqrt{4\pi^2-\Lambda B^2}$。两种情形中 EH 均为 $r_h^2-L^2$，GHY 均为 $2L^2-r_h^2$，合为 $L^2$；故

$$
 S_{\rm tot}^{\rm th}=\frac{\Delta t}{\kappa}L(\sqrt{4\pi^2-\Lambda B^2}-T_0B),\qquad
 \mathcal S^{\rm th}=\frac{4\pi^2L}{\kappa\sqrt{4\pi^2-\Lambda B^2}}=\frac{r_h}{4G} .
$$

平直热填充另用 $dR^2-(2\pi R)^2dt^2+L^2d\phi^2$，$B=2\pi R_b$、$K=1/R_b$，GHY 就给 $2\pi L\Delta t/\kappa$，同式取 $\Lambda=0,r_h=L$。热道交换后的真空常数 $C=4\pi^2$ 与固定体态的 $C_b$ 不应混同。最后 $K=2T_0$ 定出 $B^{\rm th}(K)=L^{\rm sp}(K)=\sqrt{2\pi^2(1-K/\sqrt{K^2+4\Lambda})/\Lambda}$，平直极限为 $2\pi/K$，再由 $\beta$ 定另一圈，恢复上面的 CBC 振幅。

## 曲率耦合、Wald 熵与法向测地线段

[§7.1，(204)–(214)，表 4](https://arxiv.org/html/2612.25059v1#S7.SS1)。半径 $r=e^{\Phi/2}$ 的球面取连接两极的子午线，双曲盘取从中心至边界的半直线。内部支点数分别为 $N_A=2,1$。类时膜先作内禀 Euclidean 延拓，类空膜本来就是 Euclidean。旋转对称下

$$
 ds_n^2=r^2(d\chi^2+n^2 f_k(\chi)d\theta^2),\quad \theta\sim\theta+2\pi,
 \qquad f_+=\sin^2\chi,\quad f_-=\sinh^2\chi .
$$

在 $n=1$，$\partial_n g^{\theta\theta}=-2g^{\theta\theta}$，而 $\mathcal T^\theta{}_\theta=\mathcal T^\mu{}_\mu/2$。设 $\log Z=iW$，则 $\partial_n\log Z|_1=(r/2)\partial_r\log Z=\partial_\Phi\log Z$。由归一化副本比值 $Z_n/Z_1^n$ 得

$$\begin{aligned}
 \mathcal S_{\rm rep,loc}&=\frac{icV_2}{24\pi}(1-\partial_\Phi)\left[kD+2\varepsilon e^\Phi(F-T_0)\right]\\
 &=\frac{icV_2}{24\pi}\left[kD-\frac kF-2\varepsilon e^\Phi F'\right]
 =\varepsilon\sqrt\varepsilon\,\frac{cN_A}{12}D .
\end{aligned}$$

最后一步取 (209) 的延拓 $V_2=-i\varepsilon\sqrt\varepsilon\,2\pi N_A/k$，其中双曲盘用重整化体积 $-2\pi$，$\varepsilon\sqrt\varepsilon=1,-i$。类空膜相应的量解释为 $-\operatorname{Tr}\tau_A\log\tau_A$，$\tau_A=\operatorname{Tr}_{\bar A}(|\psi\rangle\langle\varphi|/\langle\varphi|\psi\rangle)$，不假定为正密度矩阵。

二维曲率项的标量 Lagrangian 为 $DR_\gamma/(32\pi G)$。以 Lorentzian 双法向 $b_{\mu\nu}b^{\mu\nu}=-2$ 归一化，单个分叉点给

$$
 S_{\rm Wald}(P)=-2\pi\frac{D(P)}{32\pi G}\gamma^{\mu[\rho}\gamma^{\sigma]\nu}b_{\mu\nu}b_{\rho\sigma}=\frac{D(P)}{8G} .
$$

在 warped 体解中 $\Gamma^M_{\rho\rho}=0$，定 $x^\mu$ 的曲线正交于膜；取与上述延拓一致的线元 $d\mathcal L=\varepsilon\sqrt\varepsilon\,d\rho$，得到 [式 (214)](https://arxiv.org/html/2612.25059v1#S7.E214)

$$
 \boxed{\mathcal S_{\rm rep,loc}=\varepsilon\sqrt\varepsilon\sum_{P\in\partial A}S_{\rm Wald}(P)
 =\frac{\varepsilon\sqrt\varepsilon N_A}{4G}\int_0^{\bar\rho}d\rho=\frac{\mathcal L(\Gamma_A)}{4G}} .
$$

例如 AdS 类时球面、双曲盘分别为 $c\operatorname{arsinh}r/3$、$c\operatorname{arcosh}r/6$；dS 类空球面、双曲盘为 $-ic\operatorname{arcosh}r/3$、$-ic\operatorname{arsinh}r/6$。平直体分别取类时球面 $cr/3$ 和类空双曲盘 $-icr/6$；$\varepsilon\Lambda=1$ 的类时球面和类空双曲盘分别为 $c\arcsin r/3$ 和 $-ic\arcsin r/6$，负支换 $\arccos$。这是给定参考面的局域贡献，$D\mapsto D+D_0$ 会改变答案一个常数。延伸到完整同调曲线的其余段、制备的 Euclidean 帽等可给 $\mathcal S_{\rm ref}$，不由本段计算决定。

## dS 的半直线：为何必须用 $\bar D$ 而不是 $D$

[§7.2，(215)–(231)](https://arxiv.org/html/2612.25059v1#S7.SS2)。取 $\varepsilon=-1,\Lambda=1,k=-1$，

$$
 ds^2=\frac{-d\eta^2+dz^2+dy^2}{\eta^2}=-d\rho^2+\sinh^2\rho\,\frac{du^2+dy^2}{u^2},\qquad
 \eta=\frac{u}{\sinh\rho},\quad z=u\coth\rho .
$$

$\rho=\bar\rho$ 膜满足 NBC，$T_0=\coth\bar\rho$，保留 $z\le\eta\cosh\bar\rho$ 并延拓出原双曲切片的坐标域，使 $\mathcal I^+$ 的 $z<0$ 成为 DBC 浴。取浴端点 $(z,\eta,y)=(-L,\delta,0)$，$0<\delta\ll L$。法向测地线满足 $z^2-\eta^2=u^2=L^2-\delta^2$，$z/\eta=\cosh\rho$；取 $u>0$ 且 $\sinh\rho_{\rm bath}>0$ 的复支

$$
 \rho_{\rm bath}=-\operatorname{arcosh}(L/\delta)-i\pi,\qquad
 \frac{\mathcal L}{4G}=-\frac{ic}6(\bar\rho-\rho_{\rm bath})
 =\frac{\pi c}6-\frac{ic}6\left(\bar\rho+\log\frac{2L}{\delta}\right)+O(c\delta^2/L^2).
$$

实部来自跨支的 $-i\pi$，膜端点仍为实点。膜侧用第三种分法，取 $\xi=-u$，浴侧 $\xi=-z$。假定 CFT 在 $\xi=-\delta$ 透明接合，参考共形因子 $e^{\hat\Phi}=1/(-\xi)$（膜）或 $1/\delta$（浴）。令 $A=\{\xi>L\}$，$I=\{\xi<s\}$，$s<-\delta$。作者提出对广义伪熵取驻值。用真空纯性改算补区间，以 $c\to-ic$、紫外截断的相应复延拓和两端的 Weyl 因子作为物质输入，

$$\begin{aligned}
 \mathcal S^{\rm mat}_{\rm pseudo}&=-\frac{ic}{3}\log\frac{L-s}{\sqrt{\delta(-s)}}+\frac{\pi c}{6},\\
 \mathcal S_{\rm grav}&=-\frac i{8G}\bar D(\Phi^\star)=-\frac{ic}6(\bar\rho-\log2),\\
 \partial_s\mathcal S^{\rm gen}_{\rm pseudo}&=\frac{ic}3\left(\frac1{L-s}+\frac1{2s}\right)=0\quad\Longrightarrow\quad s^\star=-L .
\end{aligned}$$

此时 $2\log(2L/\sqrt{\delta L})-\log2=\log(2L/\delta)$，恰好与体内结果一致。若把总 $D$ 当作引力项，会多出 $-ic\log2/6$。有限浴截断下，测地线的实锚点对应 $-\sqrt{L^2-\delta^2}$，故 [式 (231)](https://arxiv.org/html/2612.25059v1#S7.E231) 对膜位置精确，对浴则取了 UV 极限。这里的透明条件针对物质 CFT，不等于上文要求完整引力响应相消的人工拼接；此算例按同调条件只考虑非空岛，没有建立不同复鞍点之间的普遍选择规则。

[§8](https://arxiv.org/html/2612.25059v1#S8) 把非均匀热膜、非零给定 NBC 动量以及从半经典迹流到量子 Wheeler–DeWitt 方程的推广留作开放问题。就正则量子化而言，当前明确得到的是**在给定填充上变换边界极化的驻相方程**。类空情形的 $e^{iW}$ 还没有给出两份波泛函的物理内积；类时情形的热能及其 $K$ 依赖也不替代带端点的 Hamiltonian 荷代数。
