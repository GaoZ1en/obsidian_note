---
paper id: 2612.29136v1
title: "Chern--Simons origin of Sen's action and its non-Abelian generalisation"
authors:
  - Klaus Bering
  - Subhroneel Chakrabarti
  - Ondřej Hulík
publication date: 2026-12-17T16:59:32Z
abstract: |-
  We derive Sen's action for self-dual fluxes on the boundary of a doubled Chern-Simons theory. Starting from the gauge-invariant edge action of arXiv:2212.11412, we show that the difference of two copies with the same boundary chirality reduces to Sen's action, with the two Chern-Simons fields supplying the physical and the shadow flux separately. Keeping the boundary Stueckelberg field explicit one obtains in addition the potential-flux action of arXiv:2511.23350, arXiv:2606.18013, whose gauge choices relate Sen's formulation to the description in terms of gauge potentials. We extend the construction to curved spacetime, with independent metrics for the two sectors, and to Abelian twisted self-duality. Finally, starting from three-dimensional non-Abelian Chern-Simons theory we derive a two-dimensional non-Abelian Sen-type action with a Wess-Zumino term, in which the physical and shadow sectors are now described by two decoupled chiral WZW models.
comments: "34 pages, two appendices"
url: https://arxiv.org/abs/2612.29136v1
summary: "同手征而整体异号的两份 CS 边界理论给出 Sen 的物理与影子通量；显式角项和两套反号流代数可用来检验区域拼接时哪些变换才是零方向。"
tags: []
---

# 两份同手征的 Chern–Simons 理论

Sen 作用量把自对偶通量 $\mathcal Q$ 当作独立场，闭性是运动方程。若直接解完 Chern–Simons 理论的平坦性条件，两份边界场都已经局部正合，便看不到这个离壳变量。[原文 §§1–3](https://arxiv.org/html/2612.29136v1#S1) 只在体内消去一个乘子，留下其边界值的自对偶投影。这样所得的两个闭通量在原理论的解上分别为 $2\mathbb a_1$ 和 $-2\mathbb a_2$。第二份的能量反号，手征性不变；它是独立的影子场，不是由约束去掉的规范自由度。

取定向可缩的 $M^{2r+1}$，$r=2n+1$，Lorentz 边界 $\mathcal S=\partial M$，嵌入为 $\iota$。典型例子是半空间或 $r=1$ 时的 $\mathbb R_t\times D^2$。无穷远取适当衰减。以下按 [附录 A](https://arxiv.org/html/2612.29136v1#A1) 的 Stokes 定向，边界上 $\star^2=1$，$P_\pm=(1\pm\star)/2$。两个 $r$-形式的楔积反对称，$X\wedge\star Y$ 却对称，所以 $X_\pm\wedge Y_\pm=0$，不同手征之间配对非退化。原文取端点和角上的全导数积分为零；下文在有限时间区间重算时把它们保留。

## 边界变分与极化（2.1–2.13）

$A\in\Omega^r(M)$，$a=\iota^*A$。取边界 $(r-1)$-形式 $C$，令 $\delta_\lambda A=d\lambda,\ \delta_\lambda C=-\iota^*\lambda$。延拓 $C$ 为 $\widehat C$ 后写

$$
\mathbb A=A+d\widehat C,\qquad \mathbb a=a+dC,\qquad
I_\beta=k\int_M\mathbb A\wedge d\mathbb A+\beta\int_{\mathcal S}\mathbb a\wedge\star\mathbb a,\quad k>0.
$$

改变延拓 $\widehat C\to\widehat C+\zeta$ 引起的差为 $k\int_{\mathcal S}\iota^*\zeta\wedge d\mathbb a=0$。固定度规，利用 $d(\mathbb A\wedge\delta\mathbb A)=d\mathbb A\wedge\delta\mathbb A-\mathbb A\wedge d\delta\mathbb A$，有

$$\begin{aligned}
\delta I_\beta&=2k\int_M\delta\mathbb A\wedge d\mathbb A
 +k\int_{\mathcal S}\delta\mathbb a\wedge(1+c\star)\mathbb a,\qquad c=2\beta/k,\\
(1-c\star)(1+c\star)&=1-c^2.
\end{aligned}$$

边界值可自由变分，故 $c^2\ne1$ 时 $\mathbb a=0$。取 $\beta=-k/2$ 才得到所需的 $d\mathbb A=0,\ (1-\star)\mathbb a=0$。规范不变性本身不定 $\beta$。两份取差 $S_{\rm dbl}=I[\mathbb A_1]-I[\mathbb A_2]$，第二份的体项和边界项一起反号，变分给出同一个投影。

把内部空间推广为带非退化对称配对 $b$ 的 $V$，则 $\mathfrak d=V\oplus V$ 配以 $\eta=b\oplus(-b)$，$\mathfrak l=V_{\rm diag}=\mathfrak l^\perp$。边界 Hamiltonian 所用的自伴对合为 $\mathcal E=1$，使 $\star\mathbb a_{\mathfrak d}=\mathcal E\mathbb a_{\mathfrak d}$。例如 $r=1$，空间平坦性给 $\mathbb A_{\mathfrak d,X}=d_X\Phi_{\rm bulk}$，取边值 $\Phi=(\phi,\psi)$，

$$
H=k\int dx\,\eta(\Phi',\mathcal E\Phi')=k\int dx\,[b(\phi',\phi')-b(\psi',\psi')].
$$

若改取 $\mathcal E=\operatorname{diag}(1,-1)$，第二项变正，两份手征相反，得到非手征场。无度规项的拓扑边界才可直接用 $\mathfrak l$ 上 $\eta=0$ 消去 CS 边界变分；这里的动力学边界没有施加这一条件。

## 有限时间区间上的角项（由式 2.8 补算）

在 $\partial M=\Sigma_f-\Sigma_i+\Gamma$ 上仅给类时侧面 $\Gamma$ 加边界作用量。记 $S=\partial\Sigma$，于是 $\partial\Gamma=-S_f+S_i$。选用只含边界 $C$ 的版本

$$
I=k\int_M A\wedge dA+\int_\Gamma\ell,\qquad
\ell=k a\wedge dC-\frac{k}{2}\mathbb a\wedge\star\mathbb a.
$$

从延拓版到此式用了 $C\wedge da=a\wedge dC+d(C\wedge a)$；若延拓跨过初末面，还要计入这些面上的端点泛函。这里直接变分上述 $I$。体预辛势密度为 $\Theta=k\delta A\wedge A$。因 $a\wedge d\delta C=-d\delta C\wedge a$，

$$\begin{aligned}
\Theta|_\Gamma+\delta\ell
 &=k\delta a\wedge(1-\star)\mathbb a-k\,d\delta C\wedge(a+\star\mathbb a)\\
 &=k\delta a\wedge(1-\star)\mathbb a+k\delta C\wedge d(a+\star\mathbb a)+d\mathcal C,\\
\mathcal C&=-k\delta C\wedge(a+\star\mathbb a).
\end{aligned}$$

$C$ 方程在 $da=0$ 和手征条件下自动满足。按 Harlow–Wu 约定，在满足上述边界方程及其线性化的解空间上取

$$\begin{aligned}
\theta_\Sigma&=\int_\Sigma\Theta-\int_S\mathcal C
 =k\int_\Sigma\delta A\wedge A+k\int_S\delta C\wedge(a+\star\mathbb a),\qquad \omega_\Sigma=\delta\theta_\Sigma .
\end{aligned}$$

对与场无关的 $\lambda$，以下省略拉回。$\delta_\lambda\ell=k\,d\lambda\wedge\mathbb a$ 与体变分在 $\Gamma$ 上的 $k\lambda\wedge da$ 合成 $k\,d(\lambda\wedge\mathbb a)$。所以 $\delta_\lambda I=\alpha_\lambda|_f-\alpha_\lambda|_i$，且

$$\begin{aligned}
\alpha_\lambda&=k\int_\Sigma\lambda\wedge dA-k\int_S\lambda\wedge\mathbb a,\\
H_\lambda=\theta_\Sigma(X_\lambda)-\alpha_\lambda
 &=-2k\int_\Sigma\lambda\wedge dA+k\int_S\lambda\wedge(1-\star)\mathbb a.
\end{aligned}$$

直接收缩 $\omega_\Sigma(\delta,X_\lambda)$，体项给 $2k\int_S\lambda\wedge\delta a-2k\int_\Sigma\lambda\wedge d\delta A$；角项给 $k\int_S[-\lambda\wedge(\delta a+\star\delta\mathbb a)-\delta C\wedge d\lambda]$。在闭合 $S$ 上分部积分，和恰为 $\delta H_\lambda$。因此连边界非零的联合变换也是零方向。删掉角项则会把 $2k\int_S\lambda\wedge\delta a$ 错当作它的荷变分。后面的手征流改变完成后的场，与此规范变换不同。

# 保留边界通量的约化

[§3，式 (3.1)–(3.13)](https://arxiv.org/html/2612.29136v1#S3) 令 $\mathbb Q=\mathbb A_1,\ \mathbb P=\mathbb A_1-\mathbb A_2$，边值为 $q,p$。$\mathbb P$ 表示模去对角子空间后的分量。由 (A.3)，

$$\begin{aligned}
\mathbb Q\wedge d\mathbb P+\mathbb P\wedge d\mathbb Q-\mathbb P\wedge d\mathbb P
 &=2\mathbb Q\wedge d\mathbb P-\mathbb P\wedge d\mathbb P-d(\mathbb P\wedge\mathbb Q),\\
-\tfrac12 q\wedge\star q+\tfrac12(q-p)\wedge\star(q-p)
 &=\tfrac12p\wedge\star p-p\wedge\star q,\\
S_{\rm dbl}/k&=\int_M(2\mathbb Q-\mathbb P)\wedge d\mathbb P
 +\int_{\mathcal S}\left[\tfrac12p\wedge\star p-p\wedge(q+\star q)\right].
\end{aligned}$$

$-p\wedge q$ 来自体全导数。写 $\mathbb Q=\mathbb Q_0+\operatorname{ext}(q)$，$\iota^*\mathbb Q_0=0$。固定 $q$ 变分 $\mathbb Q_0$ 得 $d\mathbb P=0$，故 $\mathbb P=d\mathcal B$，$p=dB$，$B=\iota^*\mathcal B$。这时体积分为零，延拓选择也消失。不能先用边界方程 $p=\star p$，否则 $p\wedge\star p$ 恒为零。$q$ 的负手征部分已经不出现，正手征部分乘二记为 $\mathcal Q$：

$$
S_{\rm Sen}=k\int_{\mathcal S}\left[\tfrac12dB\wedge\star dB-dB\wedge\mathcal Q\right],\qquad
\mathcal Q=(1+\star)q=\star\mathcal Q.
$$

$\delta\mathcal Q$ 只能在正手征子空间中变分，$-dB\wedge\delta\mathcal Q$ 给出 $P_-dB=0$。$B$ 变分给 $d(\star dB-\mathcal Q)=0$，并留下势密度 $k\delta B\wedge(\star dB-\mathcal Q)$。于是

$$
d\mathcal Q=0,\qquad \mathcal H_{\rm s}:=(1+\star)dB-\mathcal Q,\qquad d\mathcal H_{\rm s}=0.
$$

第二个闭性只需 $B$ 方程。提升回原解得 $\mathcal Q=2\mathbb a_1,\ \mathcal H_{\rm s}=-2\mathbb a_2$。反之用 $\mathbb a_1=\mathcal Q/2,\ \mathbb a_2=\mathcal Q/2-dB$，局部取原函数、向领圈延拓再微分即可。可缩的体并不保证边界可缩；边界闭形式的周期必须容许这个填充，例如圆盘填充排除了标量绕数。

## 势与通量的冗余（§4，4.1–4.8）

保留 $q=a_1+dC_1$，置 $\Sigma=-(1+\star)a_1$，在 Sen 作用量内代入

$$
\mathcal F=(1+\star)dC_1-\Sigma,\qquad \star\Sigma=\Sigma.
$$

$C_1\to C_1+\lambda,\ \Sigma\to\Sigma+(1+\star)d\lambda$ 固定 $B,\mathcal F$。取 $\lambda=d^\dagger h,\ d^\dagger=\star d\star,\ \star h=h$，则 $\star dd^\dagger h=\star d\star dh=d^\dagger dh$，即 $\delta_h\Sigma=\Delta h$，$\Delta=dd^\dagger+d^\dagger d$。另有 $r>1$ 的普通势规范变换。$C_1=0$ 给 $\mathcal Q=-\Sigma$。若局部取 $\Sigma=0$，写 $B_{\rm s}=B-C_1$，混合 Hodge 项抵消，

$$
S_{\rm pf}=k\int_{\mathcal S}\left[\tfrac12 dB_{\rm s}\wedge\star dB_{\rm s}-\tfrac12 dC_1\wedge\star dC_1-d(B_{\rm s}\wedge dC_1)\right].
$$

最后一项只在势全局定义、端点条件合适时才能舍去。直接变分规范固定后的作用量会丢掉 $\Sigma$ 方程：$C_1$ 原来的方程 $d(\star dB-dB)=0$ 只给了它的外微分。必须再加

$$
P_-d(B_{\rm s}+C_1)=0,\qquad (B_{\rm s},C_1)\sim(B_{\rm s}-\lambda,C_1+\lambda),\quad P_+d\lambda=0.
$$

波动方程给 $dP_-dC_1=0$，局部可取 $d\lambda=-P_-dC_1$，同时消去两势的负手征部分。剩下 $\mathcal Q=2P_+dC_1,\ \mathcal H_{\rm s}=2P_+dB_{\rm s}$。

# 两个度规与扭曲自对偶

[§5，式 (5.1)–(5.22)](https://arxiv.org/html/2612.29136v1#S5) 在 $g$ 自对偶空间到参考度规 $\widehat g$ 正手征空间的投影可逆处，将前者写成 $F-\mathcal M(F)$ 的图像。$F=\widehat\star F$，$\widehat\star\mathcal M(F)=-\mathcal M(F)$，延拓 $\mathcal M\widehat P_-=0$。若 $g$ 自对偶基为 $\widehat S\widehat\lambda_++\widehat A\widehat\lambda_-$，则 $\mathcal M=-\widehat S^{-1}\widehat A$。展开两个图像元素的零楔积即得

$$
F_1\wedge\mathcal M(F_2)=F_2\wedge\mathcal M(F_1).
$$

第一份边界项用 $\mathcal G=\widehat\star-\mathcal M(1+\widehat\star)$，第二份用 $\widehat\star$。在参考分解下 $\mathcal G(\alpha_+,\alpha_-)=(\alpha_+,-\alpha_--2\mathcal M\alpha_+)$，故 $\mathcal G^2=1$，正空间为所需图像，负空间仍是参考负空间。它一般不同于 $\star_g$。上述对称性使边界变分仍给 $(1-\mathcal G)\mathbb a_1=0$。写 $\mathcal Q=(1+\widehat\star)q$，新增项是

$$
\tfrac12 q\wedge(\widehat\star-\mathcal G)q=\tfrac12\widehat P_+q\wedge\mathcal M(\mathcal Q)=\tfrac14\mathcal Q\wedge\mathcal M(\mathcal Q).
$$

不含 $\mathbb Q_0$，故在 (3.11) 中将 $\star$ 换为 $\widehat\star$ 并加上此项乘 $k$ 的积分就是 (5.12)。若暂把 $1/4$ 改为 $c$，$\delta\mathcal Q$ 的系数是 $dB+2c\mathcal M(\mathcal Q)$ 的负手征部分，故

$$
(1-\widehat\star)dB=-4c\mathcal M(\mathcal Q),\qquad d(\widehat\star dB-\mathcal Q)=0
\quad\Longrightarrow\quad d[\mathcal Q-4c\mathcal M(\mathcal Q)]=0.
$$

非零图像映射要求 $c=1/4$。此时 $\mathcal Q_g=\mathcal Q-\mathcal M(\mathcal Q)=2\mathbb a_1$，$\mathcal H_{\rm s}=(1+\widehat\star)dB-\mathcal Q=2dB-\mathcal Q_g=-2\mathbb a_2$（在提升的解上）。势表述用 $\widehat\star$ 定义 $\mathcal F$；$\Sigma=0$ 时多出 $k\int dC_1\wedge\mathcal M(dC_1)$，要补回 $(1-\widehat\star)d(B_{\rm s}+C_1)=-2\mathcal M(dC_1)$。§8 提议将二次项换成 $kV$：若 $\delta V=\tfrac12\int\delta\mathcal Q\wedge R$，$R$ 参考反自对偶，同样有 $d(\mathcal Q-R)=d\mathcal H_{\rm s}=0$。给定非线性本构关系能否找到这样的协变 $V$ 是另一个问题。

[§6，式 (6.1)–(6.8)](https://arxiv.org/html/2612.29136v1#S6) 放开 $r$ 的奇偶性。令 $\epsilon=(-1)^{r+1}$，$b(v,u)=\epsilon b(u,v)$，常数 $\mathsf J$ 保持 $b$ 且 $\mathsf J^2=\epsilon$。于是 $\mathsf T=\mathsf J\star$ 平方为一，$b(X\wedge Y)$ 交换因子为 $\epsilon(-1)^r=-1$，而 $b(X\wedge\mathsf TY)$ 对称。单份作用量是

$$
I_{\mathsf T}=\epsilon k\int_M b(\mathbb A\wedge d\mathbb A)-\frac k2\int_{\mathcal S} b(\mathbb a\wedge\mathsf T\mathbb a).
$$

由 $b(\mathbb P\wedge d\mathbb Q)=b(\mathbb Q\wedge d\mathbb P)+(-1)^r d\,b(\mathbb P\wedge\mathbb Q)$，体项前的 $\epsilon$ 恰使边界交叉项仍为 $-kb(p\wedge q)$。所以 (3.11) 和 (5.12) 中各楔积以 $b$ 配对、各星算符换成对应的扭曲对合即可。$r=2$ 时取

$$
b=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad \mathsf J=-b,\qquad \mathsf T(F,\star F)=(-\star^2F,\star F)=(F,\star F).
$$

$\mathcal Q=(F,\star F)$ 的闭性正是四维无源 Maxwell 方程；另有独立的一份影子 Maxwell 场。

# 三维非 Abelian CS 与二维手征 WZW

[§7.1，式 (7.1)–(7.13)](https://arxiv.org/html/2612.29136v1#S7.SS1) 取 $\mathfrak d=\mathfrak g\oplus\mathfrak g$，$b$ 为不变非退化对称型，$L=G_{\rm diag}\subset\mathcal D=G\times G$。单个 $r$-形式的三次项要求 $3r=2r+1$，故这里只做 $r=1$。边界取 $ds^2=-dt^2+dx^2$，体积形式 $dt\wedge dx$，$\star dt=-dx,\ \star dx=-dt$。记 $\partial_\pm=\partial_t\pm\partial_x$，$K_\pm=K_t\pm K_x$，则

$$
(1+\star)K=K_-(dt-dx),\qquad \omega_+=dt-dx,\qquad \star K=K\ \Longleftrightarrow\ K_+=0.
$$

每份用 $\mathbb A=A^{\widehat u}=\widehat u^{-1}A\widehat u+\widehat u^{-1}d\widehat u$，$A\to A^v,\ \widehat u\to v^{-1}\widehat u$ 保持它不变。$\widehat u$ 是边界 dressing $u$ 的一次延拓。保持原边界项，体项换成 $k\int_M\operatorname{cs}_b(\mathbb A)$，其中

$$\begin{aligned}
\operatorname{cs}_b(A)&=b(A\wedge dA)+\tfrac13 b(A\wedge[A,A]),\\
\delta\operatorname{cs}_b(A)&=2b(\delta A\wedge F_A)-d\,b(A\wedge\delta A),\qquad F_A=dA+\tfrac12[A,A].
\end{aligned}$$

故边界仍给 $\mathbb a_+=0$。三次项使原先线性乘子的论证不再适用。以下先解各份空间约束，再合成相对场。

## 从空间平坦性到流代数（附录 B.1–B.2）

[式 (B.1)–(B.7)](https://arxiv.org/html/2612.29136v1#A2.SS1) 中，$\mathbb A_t$ 的内部变分给 $F_X=0$。取空间原函数 $g$，$j=g^{-1}dg$，写 $\mathbb A=j-\alpha\,dt$，$\alpha=j_t-\mathbb A_t$。由 $dj=-[j,j]/2$，

$$
\operatorname{cs}_b(j)=-H_G,\qquad H_G=\tfrac16 b(j\wedge[j,j]),\qquad \mathcal W[g]=\int_{Y_g}H_G,\quad \partial Y_g=\mathcal S.
$$

沿 $j-s\alpha\,dt$ 积分 CS 变分，因 $F_j=0$ 且其余曲率项都含 $dt$，只余边界 $-b(j\wedge(-\alpha\,dt))=-b(\alpha,j_x)dt\wedge dx$。所以

$$\begin{aligned}
I/k&=-\mathcal W[g]+\int dt\,dx\left[-b(\alpha,j_x)+\tfrac12 b(j_t-\alpha,j_t-\alpha)-\tfrac12b(j_x,j_x)\right],\\
\alpha&=j_t+j_x,\qquad
I_\chi[g]=-k\int dt\,dx\, b(j_x,j_t+j_x)-k\mathcal W[g].
\end{aligned}$$

对 $\varepsilon=g^{-1}\delta g$，有 $\delta j=D_j\varepsilon$，$\delta\mathcal W=\int dt\,dx\,b(\varepsilon,[j_t,j_x])$（略去时间端点）。故 $\delta I_\chi$ 的场方程系数为

$$
k(\partial_x j_t+\partial_t j_x+2\partial_x j_x-[j_t,j_x])=2k\partial_+j_x.
$$

$D_xj_+=\partial_+j_x=0$ 即 $\partial_+g\,g^{-1}=\xi(t)$。左乘满足 $\dot\ell=-\ell\xi$ 的 $\ell(t)$ 不改变 $j_x$，可选取 $\partial_+g=0$。这是每一份独立的原函数自由度。

在群的局部坐标 $q^m$ 内写 $H_G=d\varpi$，则 $\mathcal W=\int dt\,dx\,\varpi_{mn}\dot q^m q^{\prime n}$。在空间圆周上恢复时间端点势，以下场空间一形式乘积均取外积：

$$\begin{aligned}
\Theta_\chi&=-k\oint dx\,[b(j_x,\varepsilon)+\varpi_{mn}\delta q^m q^{\prime n}],\\
\Omega_{\rm kin}&=k\oint dx\, b(\varepsilon,\partial_x\varepsilon)-\frac k2\oint dx\,b(j_x,[\varepsilon,\varepsilon]),\\
\Omega_{\rm WZ}&=-\frac k2\oint dx\,b(j_x,[\varepsilon,\varepsilon]),\\
\Omega_\chi=\delta\Theta_\chi&=k\oint dx\,b(\varepsilon,D_x\varepsilon),\qquad D_x=\partial_x+[j_x,\cdot].
\end{aligned}$$

第一项的变分用 $\delta\varepsilon=-[\varepsilon,\varepsilon]/2$；第二项中对 $\delta q'$ 分部积分后得到 $d\varpi$，两个括号项相加而非抵消。$D_x\varepsilon=0$ 的解 $g^{-1}\xi(t)g$ 正是上述零方向。取商后按 $\Omega(\delta,X_F)=\delta F$，令 $Q_v=\oint dx\,b(v,j_x)$。由

$$
\delta Q_v=-\oint dx\,b(D_xv,\varepsilon),\qquad
\Omega_\chi(\delta,X)=2k\oint dx\,b(\varepsilon,D_x\bigl(g^{-1}X(g)\bigr))
$$

得 $X_{Q_v}j_x=-D_xv/(2k)$。常数 $u,v\in\mathfrak g$ 定义 $j_u=b(u,j_x)$，因 $b(u,[j_x,v])=-b(j_x,[u,v])$，

$$
\{j_u(x),j_v(y)\}=\frac1{2k}\left[b(j_x(x),[u,v])\delta(x-y)-b(u,v)\partial_x\delta(x-y)\right].
$$

$S_\partial=I_\chi[g_1]-I_\chi[g_2]$ 给 $\Omega_{\rm dbl}=\Omega_{\chi,1}-\Omega_{\chi,2}$ 和 $H=k\oint dx\,[b(j_{1x},j_{1x})-b(j_{2x},j_{2x})]$。第二份的整个括号反号，混合括号为零。两份各自的 Hamilton 方程均为 $\dot j_{ix}=-\partial_x j_{ix}$，这同时检验了辛形式与能量的相对符号。

## 相对场与独立通量（§7.2，7.14–7.29；B.8–B.12）

$L\backslash\mathcal D\simeq G$ 给出 $\mathsf B=g_2^{-1}g_1$。写 $J=\mathsf B^{-1}d\mathsf B$，$\rho=\operatorname{Ad}_{\mathsf B^{-1}}j_2$，则 $j_1=J+\rho$。Polyakov–Wiegmann 恒等式在此归一化下为

$$
\mathcal W[uv]-\mathcal W[u]-\mathcal W[v]=-\int_{\mathcal S}b(u^{-1}du\wedge dv\,v^{-1}).
$$

取 $u=g_2,v=\mathsf B$，右端为 $\int dt\,dx\,[b(J_t,\rho_x)-b(J_x,\rho_t)]$。动能差提取 $-k$ 后的交叉项是 $b(J_x,\rho_t)+b(\rho_x,J_t)+2b(\rho_x,J_x)$。相加后 $\rho_t$ 消失，得到

$$\begin{aligned}
\pi&=-k(J_x+2\rho_x),\qquad S_{\rm first}=\int dt\,dx\, b(\pi,J_+)-k\mathcal W[\mathsf B],\\
j_{1x}&=\tfrac12(J_x-\pi/k),\qquad j_{2x}=-\tfrac12\operatorname{Ad}_{\mathsf B}(J_x+\pi/k),\\
H&=-\oint dx\,b(\pi,J_x),\\
\Omega&=\oint dx\left[b(\delta\pi,\varepsilon)-\tfrac12 b(\pi+kJ_x,[\varepsilon,\varepsilon])\right],\qquad \varepsilon=\mathsf B^{-1}\delta\mathsf B.
\end{aligned}$$

$\pi$ 为机械动量，$\Omega$ 中的 $\pi$ 项来自群标架，$kJ_x$ 项来自 WZ。原圆柱问题上固定 $\mathsf B$ 变 $g_2$，$\delta\pi=-2kD_{1x}\zeta$，$\zeta=\operatorname{Ad}_{\mathsf B^{-1}}(g_2^{-1}\delta g_2)$，故 $\oint dx\,\operatorname{Ad}_{g_1}\delta\pi=0$。只得到 $D_{1x}J_+=0$，所余 $J_+=\operatorname{Ad}_{g_1^{-1}}(\xi_1-\xi_2)$ 可由两次独立的原函数选择消去。Abelian 极限即 $B=\phi-\psi,\ \pi=-k(\phi'+\psi')$、$\oint\pi\,dx=0$，原方程只是 $\partial_x\partial_+B=0$。

视 $\pi$ 为独立局部变量则直接得到 $J_+=0$；$\mathsf B$ 方程 $-\partial_+\pi+[\pi,J_+]-k[J_t,J_x]=0$ 化为 $\partial_+\pi=0$。令

$$
\mathcal Q=f\omega_+,\qquad f=\pi/k+\tfrac12(J_t-J_x).
$$

由 $b(J\wedge\mathcal Q)=-b(J_+,f)dt\wedge dx$，$b(J\wedge\star J)=[b(J_x,J_x)-b(J_t,J_t)]dt\wedge dx$，代入后平方项相消，故 (7.19) 可写成

$$
S_{\rm NA,Sen}=k\int_{\mathcal S}\left[\tfrac12 b(J\wedge\star J)-b(J\wedge\mathcal Q)\right]-k\mathcal W[\mathsf B].
$$

因 $f$ 含速度，需另验约化辛结构。[附录 B.3](https://arxiv.org/html/2612.29136v1#A2.SS3) 写 $J=e_m dq^m$，正则动量 $\mathsf P_m=b(p,e_m)-k\varpi_{mn}q^{\prime n}$。从速度项 $k[-b(J_t,J_t)/2+b(f,J_t)]$ 得 $p=k(f-J_t),\ p_f=0$，Legendre 变换为

$$
\mathcal H=-\frac{b(p,p)}{2k}-\frac k2b(J_x,J_x)+b(f,p-kJ_x)-\frac k2 b(f,f).
$$

保持 $p_f=0$ 给 $\chi=p-kJ_x-kf=0$。$\{p_f,\chi\}$ 以 $kb$ 非退化配对，故为二类。解出 $f=p/k-J_x$，有 $J_t=-J_x$，$p=\pi$，$\mathcal H=-b(p,J_x)$；势中的 $p_f\delta f$ 消失而 WZ 项保留，得到上面的 $\Omega$。

协变变分给 $J=\star J$ 与 $D_J(\star J-\mathcal Q)+[J,J]/2=0$。后式单独就保证

$$\begin{aligned}
\mathcal H_{\rm s}&=\operatorname{Ad}_{\mathsf B}[(1+\star)J-\mathcal Q],\\
d\mathcal H_{\rm s}&=\operatorname{Ad}_{\mathsf B}[D_JJ+D_J(\star J-\mathcal Q)]
=\operatorname{Ad}_{\mathsf B}\left(\tfrac12[J,J]-\tfrac12[J,J]\right)=0.
\end{aligned}$$

再用手征性，$J,\mathcal Q$ 均沿 $\omega_+$，形式括号为零，故 $dJ=d\mathcal Q=0$。局部解 $g_1^{-1}dg_1=\mathcal Q/2$，$g_2=g_1\mathsf B^{-1}$，便有 $j_2=\operatorname{Ad}_{\mathsf B}(\mathcal Q/2-J)=-\mathcal H_{\rm s}/2$。这是手征代表上的字典，不保证每个局部解均可提升。例如 $\mathsf B=1,f$ 为常数总是局部解，周期 $L_x$ 的原函数却要求 $\exp(-L_x f/2)=1$，圆盘填充还要求环路可延拓。

## 势规范留下的一类约束（§7.3，7.30–7.38；B.13–B.18）

另引入 $U_1$，它既不是 dressing $u_1$，也不预设等于空间原函数 $g_1$。令 $\theta=U_1^{-1}dU_1$，$\Sigma=\sigma\omega_+$，用 $\mathcal F=(1+\star)\theta-\Sigma$ 替换 $\mathcal Q$。则 $f=\theta_--\sigma$，

$$
U_1\mapsto U_1v,\qquad \Sigma\mapsto\Sigma+(1+\star)(v^{-1}\theta v+v^{-1}dv-\theta)
$$

保持 $\mathcal F$。在 $U_1=e^{C_1}$ 的正则坐标片内，$U_1^{-1}\delta U_1=\int_0^1 ds\,e^{-sC_1}\delta C_1e^{sC_1}$。取 $\delta C_1=d^\dagger h$、$h=s_0\omega_+$，则 $d^\dagger h=\partial_+s_0$，沿特征线可局部恢复任意无穷小参数。$U_1=1$ 回到独立通量；$\Sigma=0$ 要解 $\partial_-U_1=U_1 f$。

[附录 B.4](https://arxiv.org/html/2612.29136v1#A2.SS4) 中速度耦合为 $kb(J_+,\theta_t-\theta_x-\sigma)$，故 $p=k(f-J_t),\ P=kJ_+,\ p_\sigma\approx0$。由 $J_t=P/k-J_x$ 和 $\theta_t=(p+P)/k-J_x+\theta_x+\sigma$ 得

$$
\mathcal H=\frac{b(P,P)}{2k}+\frac{b(p,P)}{k}-b(p+P,J_x)+b(P,\theta_x+\sigma).
$$

$\dot p_\sigma\approx0$ 给 $P\approx0$；$P_u=b(u,P)$ 满足 $\{P_u(x),P_v(y)\}=-P_{[u,v]}(x)\delta(x-y)$，且 $U_1$ 方程 $\partial_-P+[\theta_-,P]=0$ 保持约束。这里 $p_\sigma,P$ 是一类，与独立 $f$ 的二类对不同。

置 $\sigma=0,\ U_2=U_1\mathsf B^{-1}$，则 $U_2^{-1}dU_2=\operatorname{Ad}_{\mathsf B}(\theta-J)$。两份动能之差为 $kb(J\wedge\star J)/2-kb(J\wedge\star\theta)$，$\mathcal W[U_1]-\mathcal W[U_2]=\mathcal W[\mathsf B]+\int b(J\wedge\theta)$ 补足另一半交叉项。因此得到 $S_{\rm WZW}[U_1]-S_{\rm WZW}[U_2]$，其中 $S_{\rm WZW}[g]=-k\int b(j\wedge\star j)/2-k\mathcal W[g]$。还必须保留

$$
\partial_+U_1\,U_1^{-1}=\partial_+U_2\,U_2^{-1}=:K_+,\qquad (U_1,U_2)\sim(\gamma U_1,\gamma U_2),\qquad \partial_-\gamma=0.
$$

第一式就是 $P=0$。WZW 方程给 $\partial_-K_+=0$，可局部解 $\partial_+\gamma=-\gamma K_+$ 把共同分量消掉。此时 $\mathcal Q=2U_1^{-1}dU_1,\ \mathcal H_{\rm s}=-2U_2^{-1}dU_2$。Abelian 极限 $U_2=e^{-B_{\rm s}}$，恢复 (4.7)–(4.8)。

# 区域拼接的两个符号检验（由上述公式推得）

**侧面定向。** 取两区域共用的类时界面，拉回同一坐标后 $\Gamma_R=-\Gamma_L$。若两边各用诱导定向和同一度规，$\star_R=-\star_L$。在匹配的 $\mathbb a_L=\mathbb a_R=\mathbb a$ 上，两份同 $k$ 的裸 CS 边界变分相消，但两份各自按 (2.6) 加的度规项为

$$
-\tfrac k2\int_{\Gamma_L}\mathbb a\wedge\star_L\mathbb a
-\tfrac k2\int_{\Gamma_R}\mathbb a\wedge\star_R\mathbb a
=-k\int_{\Gamma_L}\mathbb a\wedge\star_L\mathbb a.
$$

两侧若先各自施加正手征条件再匹配，就只剩 $\mathbb a=0$。透明切口可以不加该度规项，在同一平凡化中匹配两侧的场与允许变分；若也引入相同的 $C$，两侧 $a\wedge dC$ 及其角项因定向相反而消失。这与论文在同一有向边界、同一 $\star$ 下对两份完整作用量取差是两个不同的变分问题。

**流代数。** 在论文的同手征异号系统上，若另行要求闭合圆周上两份空间流匹配，取与场无关的周期测试函数 $u,v$，定义

$$
D[u]=2k\oint dx\,b(u,j_{1x}-j_{2x}).
$$

由 (7.12)，第一份贡献 $2k\oint [b(j_{1x},[u,v])-b(u,\partial_xv)]dx$，第二份贡献其以 $j_{2x}$ 替代 $j_{1x}$ 后的负值。于是

$$
\{D[u],D[v]\}=D\bigl[\,[u,v]\,\bigr],\qquad X_{D[v]}j_{ix}=-D_{ix}v.
$$

中心项相消，且 $\partial_t(j_{1x}-j_{2x})=-\partial_x(j_{1x}-j_{2x})$ 保持匹配。只有再限制到 $D=0$ 后，该共同右作用才是拉回辛形式的零方向。它不是 (7.3) 的共同左乘：后者若依赖 $x$，会使 $\pi\to\pi-2k\operatorname{Ad}_{g_1^{-1}}(\ell^{-1}\partial_x\ell)$，虽保持 $\mathsf B$ 却非原动力学边界的冗余。开区间还要处理 $\delta Q_v$ 分部积分产生的 $[b(v,\varepsilon)]$，不能直接沿用圆周结论。

上述检验只涉及经典局部变分及流代数。[§8](https://arxiv.org/html/2612.29136v1#S8) 指出按 $(\mathbb P,\mathbb Q)$ 排列的混合变换行列式为 $+1$，可保持相同单位的两份整格，但并不指定可填充的通量和绕数类。非 Abelian 理论的指数作用量还需 $k\int_Z H_G\in2\pi\mathbb Z$（闭三循环 $Z$），$b$ 未作整归一化前 $k$ 不是指定的整级数。影子扇区的量子处方、紧致手征配分函数、非 Abelian 双度规耦合与高阶规范场推广均未在本文建立。
