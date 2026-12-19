---
paper id: 2612.28212v1
title: Local boundaries in GR and the gauge question for well-posedness
authors:
  - Antonia Seifert
  - Fernando Abalos
  - Luis Lehner
publication date: 2026-12-17T08:58:14Z
abstract: |-
  The initial-boundary value problem (IBVP) for Einstein's equations seeks initial and boundary data that lead to a well-posed evolution. This is considerably harder than for the initial value problem, because the boundary data must at the same time be consistent with the constraints, carry the physical degrees of freedom, and fix the gauge, including the location of the boundary itself. Recent analyses based on different geometrically motivated boundary data have reached apparently different conclusions, particularly for Dirichlet, conformal-volume and conformal--mean-curvature data. We approach this question from the characteristic structure of Einstein's equations. A strongly hyperbolic formulation with auxiliary gauge and constraint metrics separates the incoming characteristic modes into physical, gauge and constraint sectors. Incoming constraint violations are excluded by the boundary conditions, and the remaining modes identify the geometric information the boundary data must carry. This leads to two necessary requirements: the data must be compatible with the constraint-satisfying characteristic fields, and they must determine the incoming fields uniquely. Together with the Kreiss-Lopatinski criterion, which addresses continuous dependence on the data, these requirements provide a framework for determining whether the IBVP is well-posed. Applied to linear perturbations of flat spacetime, they show that no boundary data containing the conformal class give a strongly well-posed problem, and they clarify the apparently different conclusions of recent analyses.
comments: "38 pages, 1 figure"
url: https://arxiv.org/abs/2612.28212v1
summary: "平壁的法向位移是 Dirichlet 映射的核；共形类加体积或平均曲率虽能固定它，却分别在掠射处损失 1 阶和 3/2 阶的正则性，因而拼接时要另验传输符号。"
tags: []
---

# 类时壁上的六个入射场

四维真空 Einstein 方程在 Minkowski 背景上线性化。$\mathcal C$ 是类时壁，$p$ 是它的单位空间法向，初始叶的单位时间法向 $n$ 切于壁，$\mathfrak C=\Sigma_t\cap\mathcal C$ 的正交标架为 $e_1,e_2$。号差 $(-+++)$。在平壁上，一个法向位移可以不改变诱导度量，却改变外曲率。此时指定六个诱导度量分量，一方面多指定了一个受 Gauss 方程限制的组合，另一方面漏掉了这个位移。改给共形类和一个能看到位移的量，仍有另一个问题：一列越来越贴着壁传播的引力波，可以在壁上产生越来越小的指定数据。

[原文 v1，表 1、§§I–II](https://arxiv.org/html/2612.28212v1#S1) 中的导数损失是**给定非齐次壁数据，估计解在壁上的一阶导数**时，相对边界算子自身微分阶数的额外损失。它不直接计量齐次演化的体能量，也不是几何解空间取商后的估计。以下式号均指 v1 HTML。

## 物理、规范与约束锥

[§IV，(IV.1)–(IV.36)](https://arxiv.org/html/2612.28212v1#S4) 先处理 Maxwell 势。取 $Z=\tilde g^{ab}\nabla_a A_b$，在 $\nabla_a F^{ab}$ 上加 $\hat g^{ba}\nabla_a Z$。其主符号为
$$
\mathfrak N^{ab}=\ell^2 g^{ab}-\ell^a\ell^b+(\hat g\ell)^a(\tilde g\ell)^b,
\qquad \ell_a\mathfrak N^{ab}=(\ell\hat g\ell)(\tilde g\ell)^b.
$$
两横向偏振在物理锥上，$h_b=\ell_b$ 在规范锥上，只有约束锥能携带 $\delta Z\ne0$。正入射时去掉入射和出射的约束振幅，吸收壁上的相位，剩下 $H_n=(\tilde\lambda^+-\tilde\lambda^-)/\tilde c_\alpha$、$H_k=\tilde\lambda^++\tilde\lambda^-$。于是 $\tilde c_\alpha H_n+H_k=2\tilde\lambda^+$ 已由出射波确定。此节的规范速度是 $1/\tilde c_\alpha$；引力部分把速度本身写成 $\tilde\alpha$。

[§V.1，(V.1)–(V.26)](https://arxiv.org/html/2612.28212v1#S5.SS1) 用两个辅助逆度量
$$
\tilde g^{ab}=g^{ab}+(1-\tilde\alpha^{-2})n^an^b,
\qquad \hat g^{ab}=g^{ab}+(1-\hat\alpha^{-2})n^an^b.
$$
指标仍用 $g$ 升降。对 $m=g,\tilde g,\hat g$，写
$$
G_m^{abcd}=\tfrac12(m^{bc}g^{da}+m^{ac}g^{db}-m^{ab}g^{dc}),\qquad
G_g=G,\quad G_{\tilde g}=\tilde G,\quad G_{\hat g}=\hat G.
$$
这里 $G$ 在对称张量上作迹反转。改进的调和规范方程及其散度满足
$$
\begin{aligned}
R^{ab}-\tfrac12 Rg^{ab}-\hat G^{abcd}\nabla_c Z_d&=0,
&Z^d&=\tilde G^{stfd}\partial_f g_{st},\\
0=-\nabla_a(\hat G^{abcd}\nabla_c Z_d)&=-\tfrac12\hat g^{ac}\nabla_a\nabla_c Z^b+\cdots .
\end{aligned}
$$
第二式中另两项的二阶导数交换后抵消。初始 Einstein 约束及 $Z|_\Sigma=0$ 由第一式的法向投影给出 $\nabla_n Z|_\Sigma=0$。再要求壁不注入约束破坏，才可在约束传播问题唯一的前提下令 $Z=0$。

冻结系数，代入 $H_{ab}=h_{ab}e^{i\ell\cdot x}$。记 $C_m(h)_b=(m\ell)^a h_{ab}-\ell_b m^{ac}h_{ac}/2$，$a\odot b=a_{(i}b_{j)}$。主符号 (V.9) 可写成
$$
\mathfrak N(\ell)h=-\tfrac12\ell^2 Gh+G(\ell\odot C_g(h))-\hat G^{abcd}\ell_c C_{\tilde g}(h)_d,
$$
其中末项的自由指标为 $ab$。两个缩并直接给出
$$
C_m(\ell\odot\chi)=\tfrac12(\ell m\ell)\chi,\qquad
\ell_a(\mathfrak N h)^{ab}=-\tfrac12(\ell\hat g\ell) C_{\tilde g}(h)^b.
$$
先取三个锥互异，$n$ 对三者均类时，壁对三者也均类时。

- 在 $l=\pm|k|n+k$ 上，取 $\sigma=e_1e_1-e_2e_2,\ 2e_1\odot e_2$，此处 $e_A\perp k,n$。$C_g(\sigma)=0$。加上纯规范项 $-2l\odot C_{\tilde g}(\sigma)/(l\tilde g l)$ 使 $\delta Z=0$；这里 $C_{\tilde g}(\sigma)$ 本已为零。
- 在 $\tilde l=\pm\tilde\alpha|k|n+k$ 上，$\tilde l\odot\chi$ 的前两项相消，第三项也为零。任意四个独立 $\chi$ 给四个规范模。
- 在 $\ell=\hat l=\pm\hat\alpha|k|n+k$ 上，可不选[附录 D.2](https://arxiv.org/html/2612.28212v1#A4.SS2) 的分量基，直接构造给定 $C_{\tilde g}(h)=z$ 的解。令 $T^{ab}=\hat G^{abcd}\ell_c z_d$，则 $\ell_aT^{ab}=0$。取
$$
h_0=-\frac{2}{\ell^2}GT,\qquad
h=h_0+\frac{2\ell\odot(z-C_{\tilde g}(h_0))}{\ell\tilde g\ell}.
$$
四维中 $G^2=1$，故 $C_g(h_0)=0$，第一项给 $T$；补上的纯规范项不改 Einstein 符号，却使末项恰为 $-T$。任意 $z$ 给出四个独立的约束模。

每个符号有 $2+4+4$ 个独立振幅，已穷尽十个二阶方程行列式的二十次次数，故
$$
\det\mathfrak N=\mathrm{const.}\,(\ell^2)^2(\ell\tilde g\ell)^4(\ell\hat g\ell)^4 .
$$
在单位空间波矢球面上分片选连续正交标架即可保持基的一致条件数。重锥不能直接代入上述分母；$\hat g=g$ 时附录 D.3 改用 $e_A\odot k,kk,e_1e_1+e_2e_2$ 补足约束方向；三锥全重合时主部就是经迹反转解耦的十个波方程。由 (V.22)–(V.26)，排除四个入射约束模后只剩六个入射振幅，出射场由内部给出。

## 平壁上 Dirichlet 映射的左右核

[§V.2，(V.27)–(V.39)](https://arxiv.org/html/2612.28212v1#S5.SS2) 取 $k=p$，$+$ 出射、$-$ 入射。规范模没有 $AB$ 分量，物理模只有 $AB$ 分量，合起来
$$
H_{\mathcal C}=\begin{pmatrix}
H_{nn}&H_{n1}&H_{n2}\\
H_{n1}&\Lambda_+&\Lambda_\times\\
H_{n2}&\Lambda_\times&-\Lambda_+
\end{pmatrix}.
$$
这里 $\Lambda_j$ 是偏振 $j$ 的入射、出射振幅连同相位之和。减掉出射部分，三个时间分量给三个切向规范振幅，角面无迹部分给两偏振。$\operatorname{tr}H_{\mathfrak C}=0$ 是相容条件，$\chi=p$ 则完全不出现。

一般入射时取 $x>0$，$p=\partial_x$ 指入区域，壁切向坐标 $(t,y,z)$。对 $e^{st+i\eta y}$，$\gamma=\operatorname{Re}s>0$，取
$$
\nu=-\sqrt{s^2+\eta^2},\qquad v:=\nu_{\tilde\alpha}=-\sqrt{s^2/\tilde\alpha^2+\eta^2},\qquad
\operatorname{Re}\nu,\operatorname{Re}v<0.
$$
[附录 B.6，(B.30)–(B.36)](https://arxiv.org/html/2612.28212v1#A2.SS6) 的缩并 Gauss 方程来自 $R_{\mathcal C}=\kappa^2-\mathfrak K_{ij}\mathfrak K^{ij}$。变分为
$$
\delta R_{\mathcal C}=2\kappa\,\delta\kappa-2\mathfrak K^{ij}\delta\mathfrak K_{ij}
+2\mathfrak K^i{}_k\mathfrak K^{jk}H_{ij}.
$$
平壁右边为零。左边 $D^iD^j H_{ij}-D^2\operatorname{tr}_{\mathcal C}H$ 的符号为
$$
-\eta^2\mathcal H_{tt}-2i\eta s\mathcal H_{ty}+s^2\mathcal H_{yy}+\nu^2\mathcal H_{zz}=0. \tag{B.33}
$$
这才是任意入射时的左核。令 $\eta=0$ 回到角面无迹条件；加 $2\phi g_{\mathcal C}$ 则左边改变 $4\nu^2\phi$，故对 $\gamma>0$ 可由共形因子补足。右核是 $H=\mathcal L_{fp}g$，$f\propto e^{st+vx+i\eta y}$。它在平壁有 $H_{ij}=0$、$H_{xx}=2vf$、$H_{ix}=D_i f$。即便壁是镜面 $H_{\mathcal C}=0$，这个自由度仍在。也可取 $f=F(t-x/\tilde\alpha)$，$F$ 光滑且支撑在正时间，直接得到零初值和零诱导度量下的非零解。

# 共形类加第六个数据的边界矩阵

## 哪一个估计

[§§III.1–III.3，(III.1)–(III.29)](https://arxiv.org/html/2612.28212v1#S3) 先以全空间初值解 $u_{\mathrm I}$ 承载初值，再求零初值的 $u_{\mathrm B}$，使 $Bu_{\mathrm B}=f-Bu_{\mathrm I}$。先置体源 $F=0$。沿 $x$ 衰减的模张成稳定子空间，边界矩阵是 $B$ 对这个子空间的限制：
$$
\mathcal M^i{}_j=B^i_A(s,\nu_j,i\eta)\mathcal H_j^A,\qquad
\mathcal M\Lambda=\widehat f .
$$
齐次主问题的弱 Kreiss–Lopatinski 条件是 $\det\mathcal M\ne0$ 对所有 $\gamma>0$ 成立。若有右半平面零点，按 $(s,\eta)\mapsto\lambda(s,\eta)$ 缩放即可得到无界增长率。令 $\varrho=(|s|^2+\eta^2)^{1/2}$；把场的模基归一化到一致良态，并将微分阶数 $a_i$ 的第 $i$ 行除以 $\varrho^{a_i}$，得到零次齐次的矩阵。**一致**条件要求它的逆在 $\varrho=1,\gamma>0$ 上一致有界，包括趋向赤道的极限。

对一阶系统，强广义适定性使用 (III.26) 的估计，记 $\|\cdot\|_{\gamma}$ 为同时对时间以 $e^{-2\gamma t}dt$ 积分的 $L^2$ 范数：
$$
\gamma\|u\|_{M,\gamma}^2+\|u\|_{\mathcal C,\gamma}^2
\le C\big(\gamma^{-1}\|F\|_{M,\gamma}^2+\|f\|_{\mathcal C,\gamma}^2\big).
$$
二阶系统改估计一阶导数。若归一化逆矩阵只满足 $\|\mathcal M_{\rm norm}^{-1}\|\lesssim(\varrho/\gamma)^L$，则边界强迫的迹满足
$$
\varrho|\widehat H(0)|+|\partial_x\widehat H(0)|
\lesssim (\varrho/\gamma)^L\sum_i\varrho^{1-a_i}|\widehat f_i| .
$$
这里 $0$ 表示 $x=0$。按 (III.31)–(III.34)，固定 Laplace 权重时右侧使用时间和切向方向 $H^{1-a_i+L}$ 的范数。$L$ 是最坏方向的额外阶数，未必每行都需要这么多。相同的估计若只沿一条路径给出下界，则只证明必要损失。

[§III.4，(III.35)–(III.42)](https://arxiv.org/html/2612.28212v1#S3.SS4) 的掠射点为 $s=\pm i\eta$。取 $\eta>0$，在 $s=\gamma+i(\eta+\delta)$、$|\delta|\le\eta$、$0<\gamma\le\eta$ 上，
$$
|\nu|^2=|s-i\eta||s+i\eta|\ge\gamma\eta\gtrsim\gamma\varrho,
\qquad |\nu|^2\big|_{\delta=0}=\gamma\sqrt{\gamma^2+4\eta^2}.
$$
所以归一化逆矩阵中同一方向每多一个 $\varrho/\nu$ 就多损失半阶。标量 Neumann 解 $\widehat u=\widehat f e^{\nu x}/\nu$ 的一阶导数在壁上需 $H^{1/2}$，但体能量的乘子为
$$
\frac{\varrho^2+|\nu|^2}{4|\operatorname{Re}\nu|\,|\nu|^2}
\asymp\gamma^{-3/2}\varrho^{1/2}\qquad(s=\gamma+i\eta,\ \eta\gg\gamma),
$$
因为法向积分另给 $1/(2|\operatorname{Re}\nu|)$。相应的体估计只需 $H^{1/4}$；齐次 Neumann 的能量通量甚至恒为零。

## 六列的构造及 $s=0$ 的假零点

[§V.3，(V.40)–(V.44)](https://arxiv.org/html/2612.28212v1#S5.SS3) 及[附录 C.1–C.3](https://arxiv.org/html/2612.28212v1#A3) 中，取 $(t,x,y,z)$ 坐标，令
$$
q=(s,\nu,i\eta,0),\qquad r=(s,v,i\eta,0),\qquad \epsilon=(0,-i\eta,\nu,0).
$$
$\epsilon\cdot q=0$ 且 $\epsilon^2=\nu^2-\eta^2=s^2$。取 $h^+=\epsilon\epsilon-s^2 dz\,dz$、$h^\times=-2\epsilon\odot dz$，后者按 (V.43) 的 $yz$ 分量 $-\nu$ 选取，较 (C.3) 翻转偏振号。规范列为 $r\odot\chi$，$\chi=dx,-dt,dy,dz$。物理列乘 $e^{\nu x}$，规范列乘 $e^{vx}$。为写出逆矩阵，依 (V.42) 记
$$
(P,U,N,Y,W,Z_z)=(\tilde\lambda_p,\lambda_+,\tilde\lambda_n,\tilde\lambda_{e_1},\lambda_\times,\tilde\lambda_{e_2}),
$$
$$
(a,b,c,d,e)=(\mathcal H_{yy}-\mathcal H_{zz},\mathcal H_{ty},\mathcal H_{tt}+\mathcal H_{yy},\mathcal H_{yz},\mathcal H_{tz}).
$$
五行均消去 $\Omega g_{\mathcal C}$。将第六个数据 $X$ 放第一行，直接拉回得到
$$
\begin{pmatrix}X\\a\\b\\c\\d\\e\end{pmatrix}=
\begin{pmatrix}
 A&B&C&D&E&F\\
 0&\nu^2+s^2&0&i\eta&0&0\\
 0&0&-i\eta/2&s/2&0&0\\
 0&\nu^2&-s&i\eta&0&0\\
 0&0&0&0&-\nu&i\eta/2\\
 0&0&0&0&0&s/2
\end{pmatrix}
\begin{pmatrix}P\\U\\N\\Y\\W\\Z_z\end{pmatrix}. \tag{V.43}
$$
关于 $z\to-z$，末两行为奇，其余共形行为偶。偶块三阶子式为 $(\nu^2+s^2-\eta^2)\nu^2/2=s^2\nu^2$，奇块给 $-\nu s/2$，故 $\det\mathcal B_X=-A\nu^3s^3/2$。$\nu=0$ 时五行中 $P,W$ 两列都消失，任意一行 $X$ 至多消掉一个核方向。两列对应完整扰动仍独立，例如 $W$ 有 $xz$ 分量而 $P$ 没有。故在此局部六行问题中，**无论第六行如何选择，只要是按自身阶数归一化后正则的局部算子，就不可能有一致逆**。

$s=0$ 不同。这里补出原文提到但未显写的换基。先取 $\varrho=1,\eta>0$，则 $v,\nu=-\eta+O(s^2)$，$\epsilon=i(r-s\,dt)+O(s^2)$。保留四个规范列，物理列改为
$$
\frac{h^++r\odot(r-2s\,dt)}{s^2},\qquad
\frac{h^\times+2i r\odot dz}{s}.
$$
第一列分子中零阶和一次项抵消，除后 $zz$ 分量为 $-1$；第二列趋于 $2i\,dt\odot dz$。四个规范列在极限既无 $zz$ 也无 $tz$ 分量，仍相互独立。把指数恢复后 $\nu-v=O(s^2)$，相同组合的一阶法向导数也有界。由此在该邻域得到条件数有界的稳定子空间基，行列式除去 $s^3$；$\eta<0$ 由反射处理。**若 $A$ 自身趋零仍要另查**。离开这里，按 (C.3) 当前归一化，$h^+$ 是二次，$h^\times$ 与规范列是一次，分别除以 $\varrho^2,\varrho,\varrho$；不能把未乘 $s$ 的叉偏振也当作二次列。

## 两种第六行的差别

在两个物理掠射点附近 $|s|\asymp|\eta|\asymp\varrho$。由第二、四行消元，再用第三行，得到
$$
\begin{aligned}
sN&=a-c-s^2U, & i\eta Y&=a-(\nu^2+s^2)U,\\
2i\eta s b&=\eta^2 sN+s^2 i\eta Y=\nu^2 a-\eta^2 c-2s^2\nu^2 U,\\
U&=\frac{\nu^2 a-\eta^2 c-2i\eta s b}{2s^2\nu^2},
& W&=\frac{i\eta e/s-d}{\nu},\qquad Z_z=2e/s.
\end{aligned}
$$
因而偶块最坏为 $\varrho^2/|\nu|^2$，奇块为 $\varrho/|\nu|$。还要解 $P$，不能由行列式的零点重数直接读损失。

**共形类与体积。** [§VI.2，(VI.3)–(VI.6)](https://arxiv.org/html/2612.28212v1#S6.SS2) 取 $\mu_g=dv_g(dv_{g_{\mathcal C}})^{-2/3}$，它涉及四维体积，不只是壁的体积。以 $\delta\log|\det g|=g^{ab}H_{ab}$ 得
$$
\begin{aligned}
X_\mu=\frac{\delta\mu_g}{\mu_g}
&=\tfrac12\mathcal H_{xx}+\tfrac16(-\mathcal H_{tt}+\mathcal H_{yy}+\mathcal H_{zz})\\
&=\tfrac v2 P-\tfrac{\eta^2}{3}U+\tfrac16(sN+i\eta Y)\\
&=\tfrac v2P+\tfrac{2a-c}{6}-\tfrac{\nu^2}{2}U.
\end{aligned}
$$
最后一行用 $2\eta^2+\nu^2+2s^2=3\nu^2$。$U$ 的二阶极点在 $vP$ 中消失，故 $\varrho|P|$ 最多多出 $\varrho/|v|$。即使调和规范 $v=\nu$ 也没有三次极点。取 $c=1$、其余数据零，$\varrho^2|U|\asymp\varrho^2/|\nu|^2$ 达到上界。故最坏损失为 **一阶**。单独的规范掠射 $s=\pm i\tilde\alpha\eta$ 在两锥分开时只给半阶。

**共形类与平均曲率。** [§VI.3，(VI.7)–(VI.9)](https://arxiv.org/html/2612.28212v1#S6.SS3) 用沿 $p$ 的曲率迹，按 (C.49)–(C.50) 的号数，平壁上
$$
\delta\mathfrak K_{ij}=\tfrac12(\partial_x H_{ij}-D_iH_{xj}-D_jH_{xi}),\qquad
X_\kappa=\tfrac12\partial_x\operatorname{tr}_{\mathcal C}H+s\mathcal H_{tx}-i\eta\mathcal H_{xy}.
$$
$\partial_x$ 应对每列分别乘其根。切向纯规范项相消，$P$ 给 $(s^2+\eta^2)P/2$，$U$ 给 $\nu\eta^2U/2-\eta^2\nu U$，故
$$
X_\kappa=\tfrac12\nu^2P-\tfrac12\eta^2\nu U,
\qquad P=\frac{2X_\kappa}{\nu^2}+\frac{\eta^2}{\nu}U .
$$
这里 $A=\nu^2/2$ 而非 $v^2/2$，因为法向位移只通过壁上的波算子进入曲率迹。取同一 $c=1$ 的数据，$\varrho|P|\asymp(\varrho/|\nu|)^3$。由前面的逆式也得相同上界，故最坏损失为 **$3/2$ 阶**。单独给 $X_\kappa$ 的列相对于其一阶算子只损失一阶；最坏项来自共形数据经 $U$ 再传入 $P$。若把五个共形源恒设为零，只考察第六个源，就测不到这个最坏值。

这两组数据在 $\gamma>0$ 都满足弱条件。其余归一化频率远离上述零点及 $s=0$ 的换基区，连续可逆性给出一致界。物理掠射处 $v^2=\eta^2(1-\tilde\alpha^{-2})$，故规范波在 $\tilde\alpha>1$ 时衰减，等于一时同样掠射，小于一时成为向体内传播的振荡模。原文的广义适定性判断限于 $\tilde\alpha\ge1$。

**估计的限度。** [§III.3](https://arxiv.org/html/2612.28212v1#S3.SS3) 和 [§III.5.3 (a)–(c)](https://arxiv.org/html/2612.28212v1#S3.SS5.SSS3) 明确说没有自行证明体估计。表 1 将这两种平壁问题称为有损失的广义适定，还需要 $f=0$ 时的体源估计 $\|u\|_{M,\gamma}\lesssim\gamma^{-1}\|F\|_{M,\gamma}$，以及相应的边界强迫体控制。按作者对 [41] 的说明，所引结果针对常系数、严格双曲、一阶、非特征边界；到这里有重特征根的强双曲系统是猜测性推广，二阶到伪微分一阶约化后的适用性也需补证。上面复算得到的是平壁常系数、无体源的**迹估计**。从它到一般初边值问题的结论有这些附加前提。

# 球壁的低阶项

[§III.5，表 2、(III.43)–(III.45)](https://arxiv.org/html/2612.28212v1#S3.SS5) 区分三种奇性。主符号在右半平面有孤立零点时，正则小扰动只能移动零点，不能消除随频率线性增长的实部。处处有核时没有这样的孤立根，$O((\varrho R)^{-1})$ 的矩阵元反而可能使它可逆。零点在虚轴上时，完整算子的根即使移到右侧，只要实部被统一常数 $\gamma_0$ 控制，仍可在 $\operatorname{Re}s>\gamma_0$ 估计。只有增长率随频率无界才排除这种统一指数权重；还须另外界定逆矩阵的增长。

## 球面如何测到位移

[附录 B.1–B.4，(B.1)–(B.25)](https://arxiv.org/html/2612.28212v1#A2) 取球内区域，在 $(R,0,0)$ 用 $p=-\partial_x$，法向距离为 $R-x$。令 $y^A=(y,z)$，则
$$
R-x=\frac{|y|^2}{2R}+\cdots,\qquad
t_A=\partial_A+\frac{y^A}{R}p+\cdots .
$$
若切标架旋转给第 $A$ 个系数矩阵 $B_A$，平面 Dirichlet 矩阵为 $\mathcal M_0$，$V=\operatorname{diag}(\nu_j)$，则限制每个模后有相位因子 $1+\nu_j|y|^2/(2R)$。对衰减充分的频率波包用 $y^A e^{i\eta\cdot y}=-i\partial_{\eta_A}e^{i\eta\cdot y}$ 分部积分，得到
$$
\widehat H_{\mathcal C}=\mathcal M_0\Lambda+
\frac iR\sum_A\partial_{\eta_A}(B_A\Lambda)
-\frac1{2R}\Delta_\eta(\mathcal M_0V\Lambda)+\cdots .
$$
它已不再是逐频率相乘的矩阵。取列序 $(+,\times,n,p,q,1)$、行序 $(tt,ty,tz,yy,yz,zz)$，先微分再置 $\eta_A=(\eta,0)$。$p$ 列的平面值恒零，所以相位项不贡献此列。$H_{AA}$ 中的 $2y^AH_{pA}/R$ 给 $i\partial_{\eta_A}(i\eta_A)/R=-1/R$，故该列的乘法部分为
$$
-\frac1R(0,0,0,1,0,1)^T .
$$
这也等于法向位移 $P/2$ 所给的 $2(P/2)\mathfrak K_{AB}$，这里 $\mathfrak K_{AB}=-\delta_{AB}/R$。

以 $w=(\eta^2,2i\eta s,0,-s^2,0,-\nu^2)$ 左乘，即取 (B.33) 的负号。$w\mathcal M_0=0$ 且 (B.23) 给 $w(iB_A-\partial_{\eta_A}(\mathcal M_0V))=0$。特别是 $p$ 列上导数的系数为 $i\mathcal M_0 e_{(A)}$，可吸收到切向规范振幅 $\Lambda_A+i\partial_{\eta_A}P/R$ 中。乘法部分给
$$
w\widehat H_{\mathcal C}=\frac{(2s^2+\eta^2)P-\nu\eta^2 U}{R}+O(R^{-2}). \tag{B.25}
$$
$P$ 的系数直接来自 $w$ 的第四、第六分量之和取负；物理项也可从 Gauss 方程复算：平壁 $U$ 模满足 $\delta\mathfrak K_{tt}=0$、$\delta\kappa=-\eta^2\nu U/2$，于是 $\delta R_{\mathcal C}=(-4/R+2/R)\delta\kappa=\eta^2\nu U/R$ 到这一阶。几何上 $(\mathfrak K^{ij}-\kappa g_{\mathcal C}^{ij})D_iD_j$ 在球壁的符号是 $-(2s^2+\eta^2)/R$。

在其余五维块可逆且展开正则处，$U$ 对 $P$ 的反馈在投影方程中再低一阶。于是 $P\simeq Rw\widehat H_{\mathcal C}/(2s^2+\eta^2)$，行列式按 (B.19) 为 $s^3\nu(2s^2+\eta^2)/(4R)+O(R^{-2})$；(C.25) 因标架相反差一个号。一般频率上 $\varrho|P|$ 比数据大 $R\varrho$。在 $s_0=\pm i\eta/\sqrt2$ 附近，$2s^2+\eta^2=2(s-s_0)(s+s_0)$，还可能多出 $\varrho/\gamma$。此时 $v^2=\eta^2(1-1/(2\tilde\alpha^2))$，$\tilde\alpha>1/\sqrt2$ 时是沿壁以 $1/\sqrt2$ 传播的表面波。叉偏振的掠射在另一频率，不叠加。

[附录 C.1，(C.25)–(C.26)](https://arxiv.org/html/2612.28212v1#A3.SS1) 据此报球面 Dirichlet 在掠射层外损失两阶。但 B.4 末段也指出，$2s^2+\eta^2=0$ 恰使首个非零阶消失，至 $1/R$ 的行列式并不决定那里完整算子的行为。这里复算的是首阶模型的损失计数；要把它变成整球上的一致估计仍需控制表面波附近的余项、频率耦合和局部化。尤其不能由此把 §II 的任意数据唯一可解读成已由该展开证明的全局存在唯一性定理。

## 掠射层内为什么不能判定稳定性

[附录 A，(A.9)–(A.16)](https://arxiv.org/html/2612.28212v1#A1) 的圆盘标量波可精确比较。平壁上的 Dirichlet、向内 Neumann 和 $\partial_t^2-\partial_\sigma^2$ 三行分别为 $1,\nu,\nu^2$。圆周上旋转法向给 Neumann 行 $+1/R$，相位给 $-\partial_\eta^2(\nu^2)/(2R)=-1/R$；Dirichlet 行给 $1-\partial_\eta^2\nu/(2R)=1-s^2/(2R\nu^3)$。按实际边界值归一化后，
$$
\mathcal M_N=\nu+\frac{s^2}{2R\nu^2}+\cdots,
\qquad \mathcal M_N^{\rm exact}=-s\frac{I_m'(sR)}{I_m(sR)},\qquad \eta=m/R,
$$
后式由圆心正则解 $e^{st+im\theta}I_m(sr)$ 得到。截断展开的零点落在修正与首项同阶处。精确齐次 Neumann 问题若有 $\operatorname{Re}s>0$ 的非零模，乘共轭积分则 $s^2\|u\|^2=-\|\nabla u\|^2$，矛盾。局部截断的根不可直接当作腔模。

[附录 B.5、C.2、C.4](https://arxiv.org/html/2612.28212v1#A3.SS4) 中，令 $\tau=(2s^2/\tilde\alpha^2+\eta^2)/(2v^3)$。与球面 Dirichlet 不同，$A$ 已有零阶非零部分，故相位及标架转动都在 $1/R$ 阶进入行列式。对体积数据，(C.45) 的乘法行列式除以平壁值后，物理与规范掠射处的三次奇异项分别来自
$$
\frac1R\left(-\frac{\eta^4}{2s^2\nu^3}-3\tau\right).
$$
平均曲率数据还由 (V.47) 的 $\sigma_{\rm l.o.}=-1/R$ 和 $B/A=-\eta^2/\nu$ 给出相对修正 $\sigma_{\rm l.o.}\eta^2 B/(2s^2\nu^2 A)=+\eta^4/(2Rs^2\nu^3)$，恰抵消第一项。再加 $A$ 自身的 $-\tau/R$，(C.65) 为
$$
\frac{\det\mathcal M_{\rm mult}}{\det\mathcal M_0}
=1+\frac1R\left(\frac{4s^2}{\eta^2\nu}-4\tau\right)+O(R^{-2}).
$$
当 $v=\nu$ 时两例在掠射处的首要奇异修正均为 $2\eta^2/(R\nu^3)$。形式上的根 $\nu^3=-2\eta^2/R$ 中只有负实根向内衰减，它给纯虚 $s$，但这并未排除增长。因为
$$
|\nu_j|^3\lesssim\eta^2/R
\quad\Longleftrightarrow\quad
|s-s_{\rm glancing}|\lesssim |\eta|^{1/3}R^{-2/3}
$$
正是展开失效的量级。此处 $\partial_\eta\Lambda\sim\eta\Lambda/\nu_j^2$ 时，(B.9) 中含振幅导数的项与相位修正同阶。层外才可沿用平壁的损失计数。层内需要一致的 Airy 渐近。论文 §VI.3 转述 Liu 等 [36] 在球腔共形类加平均曲率时发现增长率随角动量如 $\ell^{1/3}$ 增大，固定正时间的放大超过任意多项式；这不是 (C.65) 推出的结果，也不能据此断言体积数据有同样的不稳定性。

§VI 与 An–Anderson [7–9] 的比较还涉及初值的定义。若十个 $g_{ab},\partial_tg_{ab}$ 都有初值，$g_{pn}$ 在初始角面上的值已给定；只给初始叶的内禀度量与外曲率，则 $H_{pn}=\partial_n\xi_p+\partial_p\xi_n$ 仍能随壁的初速度改变。曲率迹方程含 $\partial_n H_{pn}$，并不代替其初值。角度数据、光滑解的唯一性、数据映射的稠密值域和带范数的连续依赖应分别判断。§§VI.1–2 所引 [7,8] 的损失参数也不按这里的壁迹范数定义。以上涉及其他论文的比较均按本篇 v1 的叙述。

# 对透明拼接的一个检验

以下是按 [sewing-compatible energy 的约定](../../../../../Drafts/Sewing-compatible%20gravitational%20energy/formalism.md) 作的应用。原文 §VII 把双侧界面留作后续问题。先在固定参考 collar 取
$$
S_R=\frac1{16\pi G_N}\int_R\sqrt{-g}\,(R[g]-2\Lambda)
+\frac1{8\pi G_N}\int_{\mathcal B}\sqrt{-\gamma}\,K^{\rm out}+S_{\rm ref}+S_J.
$$
$S_J$ 只含该变分问题所需的 joint，人工界面不带独立源。取 $\delta L=E\cdot\delta g+d\Theta$，用协变诱导度量作为源，Einstein–GHY 的壁变分写作
$$
(\Theta+\delta\ell)|_{\mathcal B}=dc+\Pi^{ij}\delta\gamma_{ij},\qquad
\Pi^{ij}=\frac{\sqrt{-\gamma}}{16\pi G_N}(K^{\rm out}\gamma^{ij}-K_{\rm out}^{ij})+\Pi^{ij}_{\rm ref},
\qquad
\Omega_\Sigma=\int_\Sigma\delta\Theta-\int_{\partial\Sigma}\delta c .
$$
这里 $\gamma_{ij}$ 是壁度量。显式地，在背景 Gaussian collar 中令 $m$ 为外向法向，$a_{ab}=\delta g_{ab}$，$a_\parallel=\gamma^{ij}a_{ij}$。固定壁时 $16\pi G_N$ 倍的 Einstein 势在壁上的标量系数为
$$
 m_a(\nabla_b a^{ab}-\nabla^a a^b{}_b)
 =D_i a_m{}^i+K^{\rm out}a_{mm}-K_{\rm out}^{ij}a_{ij}-\partial_m a_\parallel .
$$
而 $2\delta K^{\rm out}=\partial_m a_\parallel-2D_i a_m{}^i-K^{\rm out}a_{mm}$。相加只剩 $-D_i a_m{}^i-K_{\rm out}^{ij}a_{ij}$，再由体积元变分补上 $K^{\rm out}a_\parallel$。散度给 $c_{\rm grav}=-\iota_{a_m{}^i\partial_i}\epsilon_{\mathcal B}/(16\pi G_N)$，参考项、要求的 joint 和嵌入拉回另计入相应势与响应。

本文球壁的 $p$ 向内，故 $K^{\rm out}_{ij}=-\mathfrak K_{ij}$；原文 §VI.1 的 $\Pi^{ij}_{\rm paper}=\mathfrak K^{ij}-\kappa\gamma^{ij}$ 用该方向计算时，正好是上式去掉参考项和密度系数后的量。外壁 Dirichlet 令 $\delta\gamma=0$ 可以消掉源变分，却不保证演化的唯一性。

具体取平壁、无参考项，做固定框架下的 $H=\mathcal L_{fp}g$，$p$ 仍向内。代入已算出的 $H_{ij}=0, H_{pi}=D_i f$，有
$$
\delta\mathfrak K_{ij}=-D_iD_jf,\quad
\delta K^{\rm out}_{ij}=D_iD_jf,\qquad
\delta\Pi^{ij}=\frac{\sqrt{-\gamma}}{16\pi G_N}
(\gamma^{ij}D^2-D^iD^j)f .
$$
因此可用一个具有非零 Hessian 的 $f$ 直接测试候选匹配条件：若仅要求 $\delta\gamma_L=\delta\gamma_R$，左边可以有这支波而右边为零。若还要求 $\delta\Pi_L+\delta\Pi_R=0$，并在同一壁坐标中用各自向内的法向记 $f_L,f_R$，则取迹先得 $2D^2(f_L+f_R)=0$，再代回得 $D_iD_j(f_L+f_R)=0$。对非零 Fourier 模这正是 $f_L=-f_R$，即同一个几何位移；仿射零模仍须由框架和初值处理。该检验只隔离了纯法向这一支。

若框架也动，应对 $\widehat h=h+\mathcal L_u G$ 做上述计算。联合重标记 $(h,u)\mapsto(h+\mathcal L_wG,u-w)$ 不改 $\widehat h$；固定 $u$ 的法向规范模则不能单凭 $\delta Z=0$ 或 $\delta\gamma=0$ 宣告为 $\ker\Omega$。在同一光滑 collar 上匹配度量、外向响应、框架及所需 jets，取同一保域 Killing 流，才有
$$
\delta\beta_L+\delta\beta_R=\delta(\Pi_L+\Pi_R)^{ij}\wedge\delta\gamma_{ij}=0
$$
以及相反取向的 corner 项抵消。这里是已匹配解上的通量抵消。若要从两边的任意入射数据构造解，还须在两侧衰减子空间的直和上施加传输条件，连同约束和框架固定检查核、余核及归一化最小奇异值。单壁共形数据的负结果不能替代这个双侧估计，通量抵消也不能证明它。
