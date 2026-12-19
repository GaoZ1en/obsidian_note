---
paper id: 2612.10036v1
title: Reduction and superselection of General Relativity on a null surface with boundary
authors:
  - Oleksandra Hrytseniak
  - Luca Mrini
  - Aldo Riello
  - Michele Schiavina
publication date: 2026-12-06
abstract: |-
  The authors use Kijowski–Tulczyjew reduction and staged Hamiltonian reduction on a finite null segment of vacuum General Relativity. They compare Dirichlet, Iyer–Wald and ADM-compatible corner choices, obtain a weakly symplectic constraint quotient, and describe a conditional partial Poisson reduction whose sectors are labelled by pairs of corner flux orbits. The field-dependent gauge symmetries before reduction are described by a Hamiltonian Lie algebroid.
comments: "Preliminary version"
url: https://arxiv.org/abs/2612.10036v1
summary: "给出有限零面拼接可用的约束传播、割面动量映射和与 ADM 端盖兼容的角辛项，并区分这些构造与尚待证明的第二阶段正则性。"
tags: []
---

# 从零面变分数据到有向角荷

本文问的不是如何在无穷远选取对称代数，而是：给真空四维 GR 的有限零面段 $N\simeq[0,1]\times S^2$，哪些初始数据方向真在预辛核里，哪些方向要在施加零面约束后才能除去，两个割面最后还保留哪些电荷数据？关键是不能把这三个操作合成一次「模去 gauge」。以下固定 [arXiv v1](https://arxiv.org/pdf/2612.10036v1)；PDF 页与印刷页相同，记 $\oint_{\partial N}=\int_{C^+}-\int_{C^-}$，沿用源文省略的 Einstein–Hilbert 总归一化和 $\iota_{X_H}\Omega=\delta H$ 约定。

## Carroll 数据与 KT 核（§§2–3，附录 A–C）

取秩二的 $h_{ab}$、未来生成元 $\ell^a$ 和 rigging 诱导的一形式 $k_a$，满足 $h_{ab}\ell^b=0,\ k_a\ell^a=1$，$q_a{}^b=\delta_a{}^b-k_a\ell^b$。Assumption A 要求光线无端点退化、每条生成线从 $C^-$ 到 $C^+$，并有光滑的割面商。$\Theta_{ab}=\tfrac12\mathcal L_\ell h_{ab}$，$\theta=h^{ab}\Theta_{ab}$，$\sigma_{ab}=\Theta_{ab}-\tfrac12\theta h_{ab}$；$\nabla_\ell\ell=\kappa\ell$，$\pi_a$ 是 rigged connection 的 Hájíček 数据（水平）。令 $\epsilon_N=k\wedge\epsilon_C$，$\mu=\kappa+\theta/2$。$\delta\ell^a=A\ell^a+\beta^a,\ \delta k_a=-Ak_a+\rho_a,\ \delta h_{ab}=\gamma_{ab}-2k_{(a}h_{b)c}\beta^c$；后三个独立分量 $\beta,\rho,\gamma_{ab}$ 水平，$\gamma=h^{ab}\gamma_{ab}$。

Dirichlet 势 (26)–(28) 把零面 Brown–York 张量的分量配到 $h,\ell$：

$$\vartheta=\int_N\epsilon_N\left(\tfrac12\sigma^{ab}\gamma_{ab}-\tfrac12\mu\gamma-\pi_a\beta^a+\theta A\right),\qquad T_a{}^b=D_a\ell^b-\delta_a{}^bD_c\ell^c=\sigma_a{}^b-\mu q_a{}^b+(\pi_a-\theta k_a)\ell^b.$$

这里 $D$ 是 rigged connection，不是退化度规的唯一 Levi–Civita 联络；尤其剪切是 $h,\ell$ 的导数，不是独立动量。对 $(\alpha,\xi)$（$\xi(\ell)=0$）有 $\ell\mapsto e^\alpha\ell,\ k\mapsto e^{-\alpha}(k+\xi)$；附录 B 给出场依赖变换的 $\check g^*\vartheta-\vartheta=\oint\epsilon_C\delta\alpha-\delta\int_N\epsilon_N\mathcal L_\ell\alpha$。例如对固定 boost，$\iota_\alpha\vartheta=\int_N\epsilon_N\theta\alpha$，故由 Cartan 公式

$$\iota_\alpha\Omega=-\delta\int_N\epsilon_N(\mathcal L_\ell\alpha+\theta\alpha)=-\delta\oint_{\partial N}\epsilon_C\alpha.$$

于是水平 shift 全部在核中，boost 只有在两端消失才在核中。逆向不能只靠对称性：附录 C 由独立 $\delta\kappa,\delta\pi$ 先钉住核向量的 $\gamma,\beta$ 为零；对无迹测试变分沿母线分部积分，得到 $(2\mathcal L_\ell+\theta)\mathring\gamma(X)=0$ 和端点零值，故 $Xh=0$。从 (31) 和 (129) 收集 $\beta^a$ 系数得到 $q_a{}^bX\pi_b=(\Theta_a{}^b-\kappa q_a{}^b)\rho_b(X)+q_a{}^b\partial_b A(X)$，从 $\gamma$ 得 $X\kappa=(\mathcal L_\ell+\kappa)A(X)$；余项是 $-\oint A(X)\delta\epsilon_C$。这里决定符号的是 $-\big(\delta\pi_a-\Theta_a{}^b\rho_b+\kappa\rho_a+\tfrac12\gamma\pi_a\big)\wedge\beta^a$ 的收缩，以及 $\partial_a A\wedge\beta^a$；$\rho$ 项在整体负号内为 $-\Theta\rho+\kappa\rho$（印刷 p.66，亦与 (35) 相符）。

沿原生成元参数 $s$ 解 $U''=\mu U'$，归一化到 $U|_- =0,\ U|_+=1$：$U'(s)$ 是 $\exp(\int_{s_-}^{s}\mu)$ 除以其在全线段的积分。令 $\alpha_V=-\log\ell[U]$ 和 $\xi_V=e^{\alpha_V}dU-k$；后者水平，且 $e^{\alpha_V}(\mu+\ell[\alpha_V])=0$。所得 $\hat\phi$ 满足 $\hat k=dU,\ \hat\ell[U]=1,\ \hat\kappa=-\hat\theta/2$。此变换并不要求 $\alpha_V|_{\partial N}=0$，故商不能只如实记作切片 $\mathcal K_*$；还要记 $a=\alpha_V|_{\partial N}$。由 (36) 得 $\Omega_{\mathcal P}=\Omega|_{\mathcal K_*}-\oint\delta\epsilon_C\wedge\delta a$。固定 boost $c$ 使 $a\mapsto a-c$；与面积配对的符号由此固定。

## 解两种约束，然后计算边缘辛项（§§4–5，附录 D–E）

写 $C_a=D_b T_a{}^b=-\mathcal R k_a+\mathcal D_a$。用 $\ell^a T_a{}^b=-\theta\ell^b$，把 $-\ell^a D_b T_a{}^b$ 写成 $D_b(\theta\ell^b)+T_a{}^bD_b\ell^a$；$T_a{}^bD_b\ell^a=\Theta_a{}^b\Theta_b{}^a+\kappa^2-(\theta+\kappa)^2$，故 (54) 是 $\mathcal L_\ell\theta+\theta^2/2-\kappa\theta+\sigma_a{}^b\sigma_b{}^a$。水平投影 (55) 给 $\mathcal D_a$。核方向上 $X\mathcal R=2A\mathcal R$、$X\mathcal D_a=A\mathcal D_a+\rho_a\mathcal R$；用 $Xk=-Ak+\rho$ 得 $XC_a=AC_a$，与 $X\epsilon_N=-A\epsilon_N$ 抵消。所以 $\mathcal C[X]=\int_N\epsilon_N X^a C_a$ 能降到 KT 商；应固定整个 $X^a$，而非随场变化的水平/垂直分量。

对保两割面的微分同胚，势的收缩是 $\oint\iota_{X\cdot T}\epsilon_N-\mathcal C[X]$（(59)，附录 E 对 $D X$ 分部积分）。作用在 $(\hat\phi,a)$ 上后，$a$ 作为角标量随 $X$ 变化，配对项补出 $+\oint\epsilon_C X[a]$，故 (61) 为

$$J_{\mathcal P}(X,c)=\mathcal C[X]-\oint_{\partial N}\epsilon_C\big[(\pi_a-\partial_a a)X^a+c\big].$$

在 $X|_{\partial N}=0$ 的子群下，$J$ 正是约束，故可先做零动量约化。固定参考 $\ell_*=\partial_u$、$k=du$、$0\le u\le1$；这些是由沿光线流动得到的坐标，不是额外的物理边界条件。令 $r=\sqrt{\det h_{AB}}>0$、$m=\sigma_A{}^B\sigma_B{}^A$；$m$ 只依赖共形度规。在 dressing gauge，$\theta=r'/r$，$\mathcal R=\theta'+\theta^2+m$，从而

$$r''+mr=0,\qquad \partial_u(\epsilon_C\pi_A)=\sigma_A{}^B\epsilon_C\pi_B-\epsilon_C q_A{}^C D_B\sigma_C{}^B.$$

前式用两端面积密度，不把两端膨胀也指定；后式只要一端的 $\epsilon_C\pi_A$。给定一个沿线严格正解 $r_0$，$v$ 是齐次方程的第二解 iff $(r_0^2(v/r_0)')'=0$；没有非零两端都为零的解，且两端插值函数 $z_\pm$ 可由 $r_0\int du/r_0^2$ 构造为内部正函数。于是 $\epsilon_C=z_-E^-+z_+E^+$（$z_-(0)=z_+(1)=1$，另两边为零）。Damour 方程令 $M'(u)=\sigma(u)M(u),\ M(1)=1$，则 $\epsilon_C\pi(u)=M(u)\big[P^+-\int_1^u M(s)^{-1}\epsilon_C(s)q\cdot D\sigma(s)\,ds\big]$，这里用 $a^+=0$ 的代表；因此 $P^-$ 并非可与 $P^+$ 一起任意指定。积分原式也给出固定运输的 $X^A$ 的有向动量差 $-\int_N\epsilon_N X^a(D_b-\pi_b)\sigma_a{}^b$；实际角荷还含 $X[a]$，不能把裸 $\pi$ 的平衡式当作全部 dressing 后的荷。若另指定终端膨胀零，$r'(1)=0$ 给 $r(1)-r(0)=\int_0^1 u m(u)r(u)du\ge 0$；这才是附加条件下的面积关系，不与两端自由数据矛盾。

以 $C^-$ 锚定生成线来选规范，比较 $\ell$ 与 $\ell_*$ 的流给出 $\psi\in\mathrm{Diff}^{-}(N)$。右除两端恒等的 $\mathrm{Diff}_0(N)$ 后，$\psi^+=\psi|_{C^+}$ 留下。固定 $\ell_*,U_*$ 的水平切片上，势只剩剪切项和面积角项；沿对称轨道的部分用 $J(X)=-\int_{C^+}\langle P,X\rangle$ 恢复。用右 Maurer–Cartan 形式 $Y^+$，$\delta Y^+=\tfrac12[Y^+\wedge Y^+]$，其中 $\delta P\wedge Y^+$ 是混合项、$\tfrac12\langle P,[Y^+\wedge Y^+]\rangle$ 是两条轨道方向的项：

$$\underline\Omega=\tfrac12\int_N\delta(\epsilon_N\sigma^{ab})\wedge\delta h_{ab}-\oint\delta\epsilon_C\wedge\delta a+\delta\int_{C^+}\langle P,Y^+\rangle.\tag{66}$$

这里 $P=E^+(\pi-da)|_{C^+}$。所以只在未来端看到 $T^*\mathrm{Diff}$ 型项是锚定选择，不是抹掉过去端的角对称。若只除恒等连通分支，源文 Remark 5.11 指出 $\psi^+$ 参数空间变成双覆盖。

### 面积响应核与弱非退化

(67) 的体项等于 $\tfrac14\int_N\epsilon_N(\mathcal L_\ell\mathring\gamma_a{}^b+\gamma\sigma_a{}^b)\wedge\mathring\gamma_b{}^a$。$\delta m=\sigma_a{}^b\mathcal L_\ell\mathring\gamma_b{}^a$：$\delta\sigma$ 中的交换子在 $\mathrm{tr}(\sigma\delta\sigma)$ 消去。因此 $(\partial_u^2+m)\delta\epsilon_C=-\epsilon_C\delta m$。设 $W=z_+z_-'-z_+'z_-<0$，$G(u,s)=z_+(\min(u,s))z_-(\max(u,s))/|W|$；导数跳跃 $W/|W|=-1$，所以 $G$ 是 $-\partial_u^2-m$ 的 Dirichlet 核。代入

$$\delta\epsilon_C(u)=z_-(u)\delta E^-+z_+(u)\delta E^++\int_0^1G(u,s)\epsilon_C(s)\delta m(s)ds,\qquad \gamma=2\delta\epsilon_C/\epsilon_C.$$

这使 (67) 非局域于母线，但仍横向超局域；把 $\gamma$ 当独立共轭变量会改变可观测代数。Prop. 5.9 的核证明先分别测试 $\delta P,\delta\psi^+,\delta a^\pm$，令核向量的这些动量与坐标变化（$\delta\psi^+,\delta P,\delta E^\pm$）消失。对一条母线记 $H=\mathring\gamma(V),\ n=\delta_V r$，用 $L=\partial_u^2+m$，$Lf=-\mathrm{tr}(\sigma H)/2$ 且 $f$ 两端为零。对任意无迹测试 $K$，其面积响应 $\tilde n$ 满足 $L\tilde n=-r\mathrm{tr}(\sigma K')$。$4\int \tilde n Lf=4\int f L\tilde n$ 由于两者 Dirichlet；代回 (70)，将 $K'$ 分部积分得到 $2rH'+r'H+2n\sigma+4(rf\sigma)'=0$，端点 $H=0$，这里撇号在无迹张量上取 $h$ 对称投影。令 $Z=H+2f\sigma,\ w=n+r'f$，则 $2rZ'+r'Z+2w\sigma=0$，$f''=-\mathrm{tr}(\sigma Z)/2$。由 $Ln=-r\mathrm{tr}(\sigma H')$ 与 $r''=-mr$，有 $w''=-mw-r\mathrm{tr}(\sigma Z')+r'f''=0$。端点值给出 $w=0$，继而 $Z=0,f=0,H=n=0$。最后用两端独立 $\delta E^\pm$ 测试，令余下 $\delta_V a^\pm=0$。这是弱非退化，不等于辛算子满射到光滑余切空间。

## 第二阶段：余伴随轨道不是两个独立指定的边界条件（§6）

剩余群在每端是 $\mathrm{Diff}^+(S^2)\ltimes C^\infty(S^2)$；$c$ 是 boost，不是移动割面的 supertranslation。用无向局部配对 $\int_C(P_aX^a+Ec)$，括号第二分量 $X[e]-Y[c]$；对 $[X,Y]$ 分部积分及 $\int E\,Y[c]=\int E\,dc(Y)$ 得 (73) 的 $\delta_{X,c}(P,E)=(\mathcal L_XP+E dc,\mathcal L_X E)$。$E>0$ 时 Moser 定理先固定同总面积的密度，再以 $P/E\sim\varphi^*(P/E)+dc$ 除去 exact 部分；$H^1(S^2)=0$，留下涡度 $d\pi/E$ 在保面积微分同胚下的轨道。简单 Morse 涡度时，源文调用已有的 measured Reeb graph 分类。Damour 传播约束要求两轨道**共同**落在通量映射像中。

对有 Hamilton 向量场的不变函数 $f$，$dh_\xi(X_f)=\Omega(\rho(\xi),X_f)=-\rho(\xi)f=0$，故流不离开通量级集。若 $V,W$ 在轨道逆像切空间，减掉 $\rho(\xi_V),\rho(\xi_W)$ 使之进入 $\ker dh$，混合项因动量映射方程消失，须从 $\Omega(V,W)$ 扣除 $\langle h,[\xi_V,\xi_W]\rangle$。在 $a^\pm=0,\psi^+=1$ 的切片，$h$ 的负 Stokes 配对把这项写成 $+\omega_{O^+}-\omega_{O^-}$，与体项合成 (80)；还须除沿母线相同的对角 $\mathrm{Diff}(S^2)$。第二阶段用 **Assumption B**：自由主丛商、轨道逆像的子流形及切空间条件、$(\ker dh)^\Omega=\mathfrak g_\partial\cdot x$。这些没有对一般数据证明；圆对称数据已不自由，而且源文没有证明所有 admissible 流张满扇区切空间。不要把条件扇区当成全局光滑辛叶分解，更不是量子化定理。

## 与 ADM 端盖拼接、以及场依赖的规范参数（§§7–8）

拼接的可移植对象是**面积与相对快速度**。§7.1 的同一割面两种 IW 分解中，$s_\mu(\delta n^\mu+g^{\mu\nu}\delta n_\nu)$ 的两个系数相反，和只余 $-\int\epsilon_S\delta\lambda$（(98)–(100)）。因此当 cap 用 ADM 势时，按本文整体取向 null 势取 $\vartheta-\oint\epsilon_C\delta\lambda$；$\lambda=\log(-\sqrt2 n\cdot\ell)$，$n$ 是 cap 单位法向。若把 lapse/法向固定，$\lambda$ 只随 $\ell$ 变，面积角对可以消失；若 cap 法向是独立角变量，boost 后 $\hat\lambda=\lambda+\alpha_V|_{\partial N}$，降到 $-\oint\delta\epsilon_C\wedge\delta\hat\lambda$，与 Dirichlet 的 $a$ 角色相同（boost 参数负号对换）。这不是一条「改任意角项都无影响」的规则。

更精确地，在固定 conormal $\nu$ 时用 $\lambda_\nu=\log\nu(\ell)$（取正支），$\Omega_c=\Omega-c\oint\delta\epsilon_C\wedge\delta\lambda_\nu$。在 dressing 切片上记 $\lambda_\nu(\hat\ell)$ 仍为函数，(Theorem 7.12) 给 $\Omega^{(c)}_{\mathcal P}=\widetilde\Omega+(1-c)\oint\delta\epsilon_C\wedge\delta(\lambda_\nu(\hat\ell)-a_c)$。取 $a_c=(a-c\lambda_\nu(\hat\ell))/(1-c)$ 后 $(1-c)\delta(\lambda_\nu-a_c)=\delta(\lambda_\nu-a)$，所以从 Dirichlet 到 $c\ne1$ 的映射拉回正确。固定 ambient rigging 的 IW 是 $c=1/2$，相当于 boost 参数乘二并因 conormal 的拉回加一个场无关 cocycle；$c=1$ 且法向冻结时此映射奇异，不能简单取极限。在区域拼接记号中应先统一 $C^\pm$ 的 Stokes 符号与 EH 总系数，再匹配 $E$ 和相对法向数据，最后才判断是否商去对角 boost；只匹配 $d\pi/E$ 不恢复角辛势。

§8 用群胚而非一个固定大群，因为 $\xi(\ell)=0$ 的参数空间随 $h$ 变。全 boost–shift 群胚是 $\mathcal K\times_{\mathcal K_*}\mathcal K$，角平凡子群胚是 $\mathcal K\times_{\mathcal P}\mathcal K$；给定目标间的两个 dressing，唯一的箭头由二者复合得到。加入保角的微分同胚后，动量截面在 $(\alpha,\xi,X)$ 上是 $\mathcal C[X]-\oint\iota_{X\cdot T}\epsilon_N-\oint\epsilon_C\alpha$，在角平凡子代数胚上为零；它随商降成上面的 $J$，不是把场依赖参数直接当作固定 Lie 代数参数计算括号。

**复算范围。** xAct 在三维 $N$ 的约束 $h_{ab}\ell^b=0,k_a\ell^a=1$ 下复算了 (25) 的相容性及 $\delta(\epsilon_N C_a)=0$ 的代数组合。Mathematica 复算 dressing 的系数、面积方程、$m=k^2,0<k<\pi$ 的正弦 Dirichlet 解及跳跃 $-1$、Prop. 5.9 中 $w''$ 的重组、(7.12) 角二形式的坐标拉回。轨道分类、无限维光滑结构及全群胚定理为来源结果；第二阶段正则性仍是条件。重用时先取 (61)、(66)、(69) 和 (100)，不必等待第二阶段条件解决。
