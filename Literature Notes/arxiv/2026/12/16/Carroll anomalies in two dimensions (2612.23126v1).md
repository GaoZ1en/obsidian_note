---
paper id: 2612.23126v1
title: Carroll anomalies in two dimensions
authors:
  - Daniel Grumiller
  - Lucas de Souza
  - Dmitri Vassilevich
publication date: 2026-12-14T19:00:01Z
abstract: |-
  We study two-dimensional Carrollian conformal field theories with an arbitrary anisotropy exponent $z$ of Weyl rescalings. Solving the Wess--Zumino consistency conditions, we find all Weyl and boost anomalies up to mass dimension two. Their form and number depend on $z$: a mixed Weyl-boost anomaly exists for all $z$, while additional anomalies arise for $z=1,0,-1$. We integrate the anomalies to anomalous actions, derive the anomalous Ward identities, and match each anomaly coefficient with a central charge of the corresponding conformal Carroll algebra, i.e., BMS$_3$, twisted warped Virasoro, BMS$_2$, or its generic-$z$ counterpart. The only central charge without an anomaly counterpart (for BMS$_2$) arises from a zero mode of the energy-momentum tensor when space is compact. As a byproduct, we obtain the finite transformation law (generalized Schwarzian) for generic $z$. For $z=0$, we find a mixed anomaly not considered previously.
comments: "29 pages"
url: https://arxiv.org/abs/2612.23126v1
summary: "从二维 Carroll 源的局域 WZ 条件算到边界荷的二余循环：z=0 的 twist 来自一阶混合反常，而 BMS₂ 的常数中心项来自允许能量密度有加性单值差的圆周扇区。"
tags: []
---

# 二维 Carroll 边界荷的中心项从哪里来？

在平直源 $h=dy,\ n=dt$ 上，保持源的变换有两个任意函数，空间重参数化 $\varepsilon(y)$ 和沿时钟方向的平移 $\eta(y)$。把同一时刻的两个荷密度记为 $T_1^\star,T_2$。例如 $z=0$ 时，本文找到的混合反常给出

$$
\delta_\eta T_1^\star\big|_{\rm inh}=-a_\kappa\eta'',\qquad
\delta_\varepsilon T_2\big|_{\rm inh}=a_\kappa\varepsilon''.
$$

这两项放进 $\delta_1 Q_2$ 恰好反对称。它们来自同一个对曲源的响应 $-a_\kappa\int(\lambda\,dn+\psi\,dh)/(2\pi)$，虽然该反常在平直源上取值为零。**先对源变分，再取平直极限**，才能从反常读出荷代数。反过来，$z=-1$ 的 $[L_0,M_0^-]$ 可以非零，却不必有相应的局域反常。

[提交记录](https://arxiv.org/abs/2612.23126v1) · [v1 全文](https://arxiv.org/html/2612.23126v1) · [PDF](https://arxiv.org/pdf/2612.23126v1)。以下式号按 v1 HTML。文中不选取微观作用量，也不计算某个模型的行列式。输入是背景变换下有效作用量 $W$ 的**局域**变分；所求是允许的形式和系数与中心荷的换算，不是系数的数值。

## 余标架及局域变换

[§2 (1)–(7)](https://arxiv.org/html/2612.23126v1#S2)、[附录 A (94)–(97)](https://arxiv.org/html/2612.23126v1#A1)。取非退化余标架 $(h,n)$，对偶为 $(w,v)$，即 $h(w)=n(v)=1,\ h(v)=n(w)=0$。Carroll 数据是空间一形式 $h$ 与时钟向量 $v$；补充的 $n,w$ 随 boost 改变。$\gamma_{\mu\nu}=h_\mu h_\nu+n_\mu n_\nu$ 用来记体积，并不是一个 boost 不变的非退化时空度规。取

$$
\mu=h\wedge n=\sqrt\gamma\,d^2x,\qquad dh=H\mu,\quad dn=N\mu,\qquad
XO=O'=w^\mu\partial_\mu O,\quad DO=\dot O=v^\mu\partial_\mu O.
$$

由 $dO=O'h+\dot O n$ 及 $d^2O=0$，$[D,X]=HX+ND$。再用 $d(On)=(O'+NO)\mu$，$d(Oh)=(-\dot O+HO)\mu$ 得

$$
X^\dagger=-X-N,\qquad D^\dagger=-D+H.
$$

这里和下文的形式转置按 $\int\mu$，取无边界或变分、检验函数紧支；在有边界的区域，上两式的积分分别还要保留 $\int_{\partial}\!On$ 和 $-\int_{\partial}\!Oh$。圆周上的荷用 $dy$ 定向。

设 $\chi=(\xi^\mu,\lambda,\psi)$。去掉各张量的 $\mathcal L_\xi$ 后，(6) 是

$$
\begin{aligned}
\Delta h&=\lambda h,&\Delta n&=z\lambda n-\psi h,\\
\Delta w&=-\lambda w+\psi v,&\Delta v&=-z\lambda v.
\end{aligned}
$$

特别地 $\Delta\mu=(1+z)\lambda\mu$。在 $d(\lambda h)$ 中 $d\lambda\wedge h=-\dot\lambda\mu$，在 $-d(\psi h)$ 中 $-d\psi\wedge h=\dot\psi\mu$，所以

$$
\Delta H=-z\lambda H-\dot\lambda,\qquad
\Delta N=-\lambda N-\psi H+\dot\psi+z\lambda'.
$$

例如 $\Delta(XH)=\psi DH-(1+z)\lambda XH-zH X\lambda-XD\lambda$；把标架导数当作固定坐标导数会漏掉第一项。

## 解 Wess–Zumino 条件

[§3 (15)–(34)](https://arxiv.org/html/2612.23126v1#S3)、[附录 B (98)–(109)](https://arxiv.org/html/2612.23126v1#A2)。主文保持任意微分同胚无反常，只用余标架及其逆构造局域多项式。每个导数记质量维数一，$h,n,w,v,\lambda,\psi$ 记零，$\xi$ 记 $-1$；这不是按 $z$ 计的加权维数。按分部积分去掉参数的导数，写

$$
\mathcal A(\chi)=\delta_\chi W=\frac1{2\pi}\int\mu\,(\lambda\mathcal R+\psi\mathcal B),\qquad
\mathcal A\sim\mathcal A+\delta_\chi W_{\rm loc}.
$$

(17) 用 (7) 让第二组参数也随第一组变换，$\delta_1\chi_2=[\chi_1,\chi_2]$。其向量部分是 Lie 括号，标量部分是

$$
\lambda_{12}=\mathcal L_{\xi_1}\lambda_2-\mathcal L_{\xi_2}\lambda_1,\qquad
\psi_{12}=\mathcal L_{\xi_1}\psi_2-\mathcal L_{\xi_2}\psi_1+(1-z)(\psi_1\lambda_2-\psi_2\lambda_1).
$$

以下改作**固定检验参数**的场变分 $\Delta$。两次参数变分在反对称化时贡献 $2\mathcal A([\chi_1,\chi_2])$，移项后 $\Delta_1\mathcal A_2-\Delta_2\mathcal A_1=-\mathcal A([\chi_1,\chi_2])$。与 $\xi$ 有关的条件由协变性给出。其余条件可直接对任意函数作形式转置：

$$
\begin{aligned}
\lambda\mapsto\Delta_\lambda\mathcal R+(1+z)\lambda\mathcal R&\quad\text{自伴},\\
\psi\mapsto\Delta_\psi\mathcal B&\quad\text{自伴},\\
\Delta_\lambda\mathcal B+2z\lambda\mathcal B
&=(\psi\mapsto\Delta_\psi\mathcal R)^\dagger\lambda .
\end{aligned}
$$

末式的 $2z$ 是体积权 $1+z$ 减去括号的 $1-z$。下面用这三个算符条件独立消元，尤其可以不展开 (109) 的双参数多项式。

**零阶。** $\mathcal R,\mathcal B$ 都是常数，混合条件只要求 $2z\mathcal B=0$。$\Delta\int\mu=(1+z)\int\mu\lambda$，故只有 $z=-1$ 的 $\mathcal R=a_R$ 和 $z=0$ 的 $\mathcal B=a_K/4$ 留下。前者对所有 $z$ 一致，但只有在体积 Weyl 不变时才不能减掉。

**一阶。** 令 $\mathcal R=A H+B N,\ \mathcal B=C H+E N$。两个自伴条件的一阶主部分分别为 $-A D+zB X$ 与 $E D$，故 $A=zB=E=0$。混合条件变为

$$
-C D\lambda+zC H\lambda=B(D-H)^\dagger\lambda=-B D\lambda.
$$

于是只有 $z=0,\ B=C=-a_\kappa$。同阶反项 $\int\mu H,\int\mu N$ 分别是 $\int dh,\int dn$；在这里二者的变分都不能改变体内的反常。取 (32) 的代表元

$$
\mathcal A_\kappa=-\frac{a_\kappa}{2\pi}\int\mu(\lambda N+\psi H)
=\frac{a_\kappa}{2\pi}\int\mu(\lambda'-\psi H).
$$

**二阶。** $\lambda,\psi$ 各能乘 $H^2,N^2,HN,DH,XH,DN,XN$。不带参数的导数项可用 (21) 化成前三项。直接变分得到 (107)：

$$
\begin{aligned}
\Delta\int\mu H^2&=\int\mu\lambda[2DH-(1+z)H^2],\\
\Delta\int\mu N^2&=-\int\mu\{\lambda[(1+z)N^2+2zXN]+2\psi DN\},\\
\Delta\int\mu HN&=\int\mu\{\lambda[DN-zXH-(1+z)HN]-\psi DH\}.
\end{aligned}
$$

例如 $2N(\dot\psi-\psi H)$ 分部积分后只剩 $-2\psi DN$。用三个反项分别置 $\lambda DH,\psi DN,\lambda DN$ 的系数为零，保留 (105) 的下标，公共因子按上面的 $1/(2\pi)$ 提出：

$$
\begin{aligned}
\mathcal R&=\alpha_1 H^2+\alpha_2 N^2+\alpha_5 HN+\alpha_8 XH+\alpha_{12}XN,\\
\mathcal B&=\alpha_3 H^2+\alpha_4 N^2+\alpha_6 HN+\alpha_9 DH+\alpha_{10}XH+\alpha_{14}XN.
\end{aligned}
$$

由于 $(XD)^\dagger=(D-H)(X+N)=XD+2ND+(DN-HN)$，$(X^2)^\dagger=X^2+2NX+(XN+N^2)$，Weyl 自伴算符中 $-\alpha_8 XD+z\alpha_{12}X^2$ 要求一阶项正好为 $-\alpha_8 ND+z\alpha_{12}NX$。实际的一阶项是

$$
-(2\alpha_1H+\alpha_5N)D+
[z(\alpha_5-\alpha_8)H+(2z\alpha_2-\alpha_{12})N]X .
$$

因此 $\alpha_1=0,\ \alpha_5=\alpha_8,\ 2z\alpha_2=(1+z)\alpha_{12}$。boost 变分中带导数的部分为

$$
\alpha_{14}(XD-HX)+(2\alpha_4N+\alpha_6H)D.
$$

自伴要求 $X$ 的系数为零，继而 $\alpha_{14}=\alpha_4=\alpha_6=0$。这两次比较只需比较一阶项，因为与转置之差若只剩实乘法算符，反自伴就要求它为零。

现在 $\Delta_\psi\mathcal R$ 的算符是

$$
(2\alpha_2N+\alpha_8H)(D-H)+\alpha_8(DH)
+\alpha_{12}[XD-HX+(DN-XH)].
$$

这里 $(DH)$ 等表示乘以标架导数的值。混合条件两边分别为

$$
\begin{aligned}
&-\alpha_9D^2-(2\alpha_3+z\alpha_9)HD
+\alpha_{10}[(z-1)(XH)-zHX-XD]\\
={}&-\alpha_8HD-2\alpha_2[ND+(DN)]
+\alpha_{12}[XD+HX+2ND+2(DN)].
\end{aligned}
$$

比较 $D^2,XD,HD,ND,HX$，得到

$$
\alpha_9=0,\qquad 2\alpha_3=\alpha_8,\qquad
\alpha_2=\alpha_{12}=-\alpha_{10},\qquad (z-1)\alpha_{12}=0.
$$

$\alpha_8$ 给任意 $z$ 都存在的 (20)。$z=1$ 时第二个解的被积式 $\lambda(N^2+XN)-\psi XH$ 加上 $\tfrac12\Delta\int\mu N^2$ 的相应被积式，正好变为 $-\psi(XH+DN)$。故本文的两个二阶代表元是

$$
\begin{aligned}
\mathcal A_L&=\frac{a_L}{24\pi}\int\mu\left[-\lambda'H+\frac\psi2 H^2\right],\\
\mathcal A_M&=\frac{a_M}{24\pi}\int\mu(\psi'H+\dot\psi N)
=-\frac{a_M}{24\pi}\int\mu\,\psi(H'+\dot N),\qquad z=1.
\end{aligned}
$$

$\mathcal A_M$ 在这个方案中只显含 $\psi$。其 Weyl 变分在 $z=1$ 给 $\mu(\lambda'\dot\psi-\dot\lambda\psi')=d(\lambda\,d\psi)$，不是逐点为零。$\mathcal A_L$ 的两项则必须共同保留：变分 $-\lambda'H$ 中 $w\mapsto w+\psi v$ 产生 $-\psi\dot\lambda H$，正好与 $\Delta_\lambda(H^2/2)+2z\lambda H^2/2$ 配对。

## 沿 Weyl 和 boost 轨道积分

[§4 (35)–(48)](https://arxiv.org/html/2612.23126v1#S4)。先作坐标变换 $g^\nu{}_\mu=\partial x^\nu/\partial\widetilde x^\mu$，再 Weyl，最后 boost。省去坐标拉回，终点是

$$
\begin{aligned}
\widetilde h&=e^\lambda h,&\widetilde n&=e^{z\lambda}n-\psi e^\lambda h,\\
\widetilde H&=e^{-z\lambda}(H-\dot\lambda),&
\widetilde N&=e^{-\lambda}(N+z\lambda')+e^{-z\lambda}[\dot\psi-\psi(H-\dot\lambda)].
\end{aligned}
$$

例如再左乘无穷小 Weyl 和 boost，$\delta\lambda=\widetilde\lambda,\ \delta\psi=\widetilde\psi-(1-z)\widetilde\lambda\psi$，这也是把终点变分写回旧变量的 (46)。WZ 条件保证单连通群坐标片内的路径无关性。按 (40) 对两段路径各积分一次，令 $\phi(\lambda,\psi)$ 表示上式的源：

$$
\mathcal W=W[\widetilde h,\widetilde n]-W[h,n]
=\int_0^1 d\tau\,\mathcal A_{\phi(\tau\lambda,0)}(0,\lambda,0)
+\int_0^1 ds\,\mathcal A_{\phi(\lambda,s\psi)}(0,0,\psi).
$$

这里不能把 [(47)](https://arxiv.org/html/2612.23126v1#S4.E47) 按字面作方形区域上的均匀二重积分。例如 $z=0$ 时 $\mathcal A_K$ 在第二段的体积已经是 $e^\lambda\mu$，不是再平均一次所得的 $\mu(e^\lambda-1)/\lambda$。

第一段 $\mu_\tau(X_\tau\lambda)H_\tau=\mu\lambda'(H-\tau\dot\lambda)$。第二段 $\mu_s H_s^2=\mu e^{(1-z)\lambda}(H-\dot\lambda)^2$。对于 $z=1$，$X_s=e^{-\lambda}(X+s\psi D)$，$D_s=e^{-\lambda}D$，故

$$
\begin{aligned}
\mu_s[(X_s\psi)H_s+(D_s\psi)N_s]
&=\mu\{(\psi'+s\psi\dot\psi)(H-\dot\lambda)
+\dot\psi[N+\lambda'+s\dot\psi-s\psi(H-\dot\lambda)]\}\\
&=\mu[\psi'H+\dot\psi N+s\dot\psi^2]+d(\lambda\,d\psi).
\end{aligned}
$$

丢掉上面明确的端项后，(48) 就是以下各适用项之和：

$$
\begin{aligned}
2\pi\mathcal W_L&=\frac{a_L}{12}\int\mu\left[-H\lambda'+\tfrac12\lambda'\dot\lambda
+\tfrac12\psi e^{(1-z)\lambda}(H-\dot\lambda)^2\right],\\
2\pi\mathcal W_M&=\frac{a_M}{12}\int\mu\left[H\psi'+N\dot\psi+\tfrac12\dot\psi^2\right],\\
2\pi\mathcal W_\kappa&=a_\kappa\int\mu[\lambda'-\psi e^\lambda(H-\dot\lambda)],\\
2\pi\mathcal W_K&=\frac{a_K}{4}\int\mu\,\psi e^\lambda,\qquad
2\pi\mathcal W_R=a_R\int\mu\,\lambda.
\end{aligned}
$$

这是两个背景之间的作用量差，对群参数局域。若只给终点的 $\widetilde H,\widetilde N$，消掉参数须解 $D\lambda=H-e^{z\lambda}\widetilde H$ 及 $\psi$ 的一阶方程，需要初值。反常不确定 $W$ 的不变部分，也不选择态。

## 源变分与 Ward 恒等式

[§5 (49)–(59)](https://arxiv.org/html/2612.23126v1#S5)。固定归一化

$$
\delta W=-\frac1{2\pi}\int\mu(\mathcal H^\mu\delta h_\mu+\mathcal N^\mu\delta n_\mu),\qquad
T_1=n_\mu\mathcal H^\mu,\quad T_2=n_\mu\mathcal N^\mu.
$$

将 $\mathcal L_\xi h=\iota_\xi dh+d(h_\mu\xi^\mu)$ 和 $n$ 的同类式代入。记 $\operatorname{div}J=\partial_\mu(\sqrt\gamma J^\mu)/\sqrt\gamma$。分部积分后 $\xi^\mu$ 的系数正比于

$$
\varepsilon_{\mu\nu}(H\mathcal H^\nu+N\mathcal N^\nu)-h_\mu\operatorname{div}\mathcal H-n_\mu\operatorname{div}\mathcal N,
\qquad \varepsilon_{\mu\nu}=h_\mu n_\nu-n_\mu h_\nu .
$$

分别与 $w,v$ 收缩，再比较 $\lambda,\psi$：

$$
\begin{aligned}
\operatorname{div}\mathcal H&=H T_1+N T_2,&
\operatorname{div}\mathcal N&=-H h_\mu\mathcal H^\mu-N h_\mu\mathcal N^\mu,\\
h_\mu\mathcal H^\mu&=-\mathcal R-zT_2,& h_\mu\mathcal N^\mu&=\mathcal B.
\end{aligned}
$$

这里 $\mathcal H^\mu=T_1 v^\mu-(\mathcal R+zT_2)w^\mu,\ \mathcal N^\mu=T_2 v^\mu+\mathcal B w^\mu$。用 $\operatorname{div}v=-H,\operatorname{div}w=N$ 还可把 (52) 化为沿时钟的两个方程：

$$
\begin{aligned}
DT_2-(1+z)HT_2&=H\mathcal R-X\mathcal B-2N\mathcal B,\\
DT_1-2HT_1&=X(\mathcal R+zT_2)+N[\mathcal R+(1+z)T_2].
\end{aligned}
$$

在 $h=dy,n=dt$ 上，$\mathcal R=\delta^z_{-1}a_R,\ \mathcal B=\delta^z_0 a_K/4$ 是常数，$\delta^z_r$ 指 $z=r$ 时取一，否则取零。因此

$$
T_2=T_2(y),\qquad T_1=T_1^\star(y)+zt\,\partial_y T_2(y).
$$

两个积分函数的非齐次变换要从 $\delta\mathcal W$ 求。固定坐标 Jacobian 和群参数，按 (58) 用与 $\delta W$ 相同的负号定义 $\mathcal H_A,\mathcal N_A$。将 $\delta\widetilde n_\nu=(e^{z\lambda}\delta n_\mu-\psi e^\lambda\delta h_\mu)g^\mu{}_\nu$ 等代入 $\delta W[\widetilde h,\widetilde n]=\delta W+\delta\mathcal W$，比较两个独立变分得 (61)：

$$
\begin{aligned}
g\widetilde{\mathcal N}&=e^{-(1+2z)\lambda}(\mathcal N+\mathcal N_A),\\
g\widetilde{\mathcal H}&=e^{-(2+z)\lambda}(\mathcal H+\mathcal H_A)+\psi g\widetilde{\mathcal N}.
\end{aligned}
$$

下式 $n\mathcal H_A$ 等表示直接收缩。将两式投影到 $\widetilde n$，用 Ward 恒等式消掉空间分量，得到与 (63) 等价的三角形式

$$
\begin{aligned}
\widetilde T_2&=e^{-(1+z)\lambda}(T_2+n\mathcal N_A)-\psi e^{-2z\lambda}(\mathcal B+h\mathcal N_A),\\
\widetilde T_1&=e^{-2\lambda}(T_1+n\mathcal H_A)+\psi e^{-(1+z)\lambda}(\mathcal R+zT_2-h\mathcal H_A)+\psi\widetilde T_2.
\end{aligned}
$$

### 在平直源附近变分

只在变分后取 $H=N=0$，并限制到下节所需的 $\partial_t\lambda=0$。设 $\delta h=u\,dy+b\,dt,\ \delta n=c\,dy+d\,dt$，此处 $d$ 是分量。逆标架由对偶关系决定，对固定函数 $F$ 有

$$
\begin{aligned}
\delta\mu&=(u+d)\mu,&\delta H&=b'-\dot u,&\delta N&=d'-\dot c,\\
\delta F'&=-uF'-c\dot F,&\delta\dot F&=-bF'-d\dot F.
\end{aligned}
$$

$\mathcal W_L$ 中二次的 $(H-\dot\lambda)^2$ 无贡献，余下两项对 $b$ 给 $-b'\lambda'-b(\lambda')^2/2$，即 $n\mathcal H_A=-a_L[\lambda''-(\lambda')^2/2]/12$。$\mathcal W_\kappa$ 中 $\delta(\mu\lambda')/\mu=d\lambda'$，另两项给

$$
-\psi e^\lambda(b'-\dot u+b\lambda')\ \simeq\ e^\lambda(b\psi'-u\dot\psi),
$$

其中 $\simeq$ 表示相差一个积分端项。这就产生 $n\mathcal H_A=-a_\kappa e^\lambda\psi',\ h\mathcal H_A=a_\kappa e^\lambda\dot\psi,\ n\mathcal N_A=-a_\kappa\lambda'$。$K,R$ 两项只需变分体积，各对 $h\mathcal H_A,n\mathcal N_A$ 贡献相同的 $-a_K\psi e^\lambda/4,-a_R\lambda$。

$M$ 项的符号可以完整地由 (48)、(58) 固定：

$$
\begin{aligned}
2\pi\delta\mathcal W_M=\frac{a_M}{12}\int\mu\Big[&(b'-\dot u)\psi'+(d'-\dot c)\dot\psi
+\tfrac12(u-d)\dot\psi^2-b\psi'\dot\psi\Big]\\
=\frac{a_M}{12}\int\mu\Big[&-b(\psi''+\psi'\dot\psi)+(u-d)(\dot\psi'+\tfrac12\dot\psi^2)+c\ddot\psi\Big].
\end{aligned}
$$

于是

$$
\left.(n\mathcal H_A,h\mathcal H_A,n\mathcal N_A,h\mathcal N_A)\right|_M
=\frac{a_M}{12}\left(\psi''+\psi'\dot\psi,-\dot\psi'-\tfrac12\dot\psi^2,\dot\psi'+\tfrac12\dot\psi^2,-\ddot\psi\right).
$$

这四项与 [v1 (59)](https://arxiv.org/html/2612.23126v1#S5.E59) 印出的 $a_M$ 部分整体反号。最简单的检验是纯平移 $\psi=j'(y)$：$\int H\psi'$ 对 $h_t$ 的变分是 $-j'''$，因 (58) 的负号，$\widetilde T_1^\star$ 中必须是 $+a_Mj'''/12$。这与最终 (70)、(79) 一致。

## 有限变换与广义 Schwarzian

[§6 (64)–(70)](https://arxiv.org/html/2612.23126v1#S6.E64)。要求两端各自的源均为平直形式，故

$$
d\widetilde y=e^\lambda dy,\qquad d\widetilde t=e^{z\lambda}dt-\psi e^\lambda dy.
$$

写 $x=\widetilde y,\ p=f'(x)>0,\ q=p'/p$。第一式说明 $y=f(x)$，第二式给 $\partial_{\widetilde t}t=p^z$，因而

$$
y=f(x),\qquad t=p^z\widetilde t+j(x),\qquad
\lambda=-\log p,\qquad \psi=zq\widetilde t+p^{-z}j'.
$$

此处 $f,j,p,q$ 的撇对 $x$ 求导，反常流公式中的撇仍是旧坐标下的 $X$。固定旧 $t$ 时 $\partial_x\widetilde t=-\psi$，所以

$$
X=p^{-1}(\partial_x-\psi\partial_{\widetilde t}),\qquad D=p^{-z}\partial_{\widetilde t},\qquad
X^2\lambda-\tfrac12(X\lambda)^2=-\frac{S(f)}{p^2},\qquad
S(f)=q'-\tfrac12q^2=\{f,x\}.
$$

在 $\widetilde t=0$ 取 $\widetilde T_1^\star$，旧 $T_1$ 仍有 $zjT_2'$。由投影式得到所有 $z$ 共有的部分，正是一般 $z$ 的 [(93)](https://arxiv.org/html/2612.23126v1#S6.E93)：

$$
\boxed{\begin{aligned}
\widetilde T_1^\star(x)&=p^2[T_1^\star(f)+zjT_2'(f)]+(1+z)p j'T_2(f)+\frac{a_L}{12}S(f),\\
\widetilde T_2(x)&=p^{1+z}T_2(f).
\end{aligned}}
$$

剩余的 $\widetilde t$ 依赖由 $z\widetilde t\partial_x\widetilde T_2$ 恢复。下面三种情形各自**再加**一对非齐次项。

**$z=1$，BMS$_3$。** $D\psi=q/p$，$XD\psi+(D\psi)^2/2=S(f)/p^2$。在 $\widetilde t=0$，

$$
\begin{aligned}
X\psi&=\frac{j''-2qj'}{p^2},\\
p^2[X^2\psi+(X\psi)D\psi]&=\frac{j'''-3qj''+(3q^2-3q')j'}p.
\end{aligned}
$$

第二行须在取切片前再作用一次 $X$。由 $-h\mathcal H_A+n\mathcal N_A$ 另有 $2\psi S(f)$，相加得

$$
\begin{aligned}
(\Delta\widetilde T_1^\star,\Delta\widetilde T_2)_M
&=\frac{a_M}{12}\big([(f,j),x],S(f)\big),\\
[(f,j),x]&=\frac{j'''-3qj''+(2q^2-q')j'}p
=\left.\frac d{ds}\{f+sj,x\}\right|_{s=0}.
\end{aligned}
$$

这里 [(68)](https://arxiv.org/html/2612.23126v1#S6.E68) 的 $n\mathcal H_A$ 中 $M$ 项应取正号，而 $n\mathcal N_A$ 已取正确的正号。[(69)](https://arxiv.org/html/2612.23126v1#S6.E69) 第二行通分到 $p^3$ 时首项应为 $3(f'')^2j'$，少 $j'$ 会使纯重参数化 $j=0$ 也产生平移 Schwarzian。上述变分式同时固定了这两个问题。

**$z=0$，twisted warped Virasoro。** $\psi=j',\ D\psi=0$。$\widetilde T_2$ 中 $p\,n\mathcal N_A$ 和 $-\psi\mathcal B$ 各给 $-a_Kj'/4$；$\widetilde T_1^\star$ 中 $K$ 的两项 $n\mathcal N_A-h\mathcal H_A$ 相消，留下 $-\psi^2\mathcal B$。于是

$$
(\Delta\widetilde T_1^\star,\Delta\widetilde T_2)_{\kappa,K}
=\left(-a_\kappa(j''-qj')-\frac{a_K}{4}(j')^2,\ a_\kappa q-\frac{a_K}{2}j'\right).
$$

**$z=-1$，BMS$_2$。** $\widetilde T_2$ 权为零，体积项给 $-a_R\lambda=a_R\log p$。$\widetilde T_1^\star$ 中相同的两项抵消，$\mathcal R=a_R$ 留下

$$
(\Delta\widetilde T_1^\star,\Delta\widetilde T_2)_R=(a_R p j',a_R\log p).
$$

## 圆周上的单值性及 $c_0$

[§6.1 (71)–(78)](https://arxiv.org/html/2612.23126v1#S6.SS1)。取 $f(x+2\pi)=f(x)+2\pi$，$j$ 周期，故 $p,q,\lambda,\psi$ 均周期。另作一个全局选择：允许覆盖空间上的 $T_2$ 有常数加性单值差，

$$
T_2(y)=T_2^\star(y)+a_0y,\qquad T_2^\star(y+2\pi)=T_2^\star(y).
$$

这里所谓 zero mode 是 $\partial_yT_2$ 的平均值，**不是周期函数 $T_2^\star$ 的常数 Fourier 模**。由于非齐次部分都周期，变换后单值差为 $2\pi a_0p^{1+z}$。要对任意 $f$ 仍是常数，必须 $a_0=0$ 或 $z=-1$。$T_1^\star$ 的权恒为二，同样要求它没有此类单值差。$z=-1$ 时 $\widetilde a_0=a_0$，(75) 成为

$$
\begin{aligned}
\widetilde T_1^\star&=p^2[T_1^\star(f)-j(T_2^{\star\prime}(f)+a_0)]+\frac{a_L}{12}S(f)+a_Rpj',\\
\widetilde T_2^\star&=T_2^\star(f)+a_R\log p+a_0(f-x).
\end{aligned}
$$

在固定 $a_0$ 的扇区用周期部分定义荷，故无穷小变换中多了 $(-a_0\eta,a_0\varepsilon)$。若一开始要求源的泛函导数是圆周上全局单值的普通张量，就没有这个扇区。紧化本身不产生非零 $a_0$。而且 $f\to f+2\pi$ 会令 $\widetilde T_2^\star$ 平移 $2\pi a_0$，讨论有限群时要指定提升或相应的识别。

## 从密度的非齐次变换到荷二余循环

[§§6.2–6.3 (79)–(93)](https://arxiv.org/html/2612.23126v1#S6.SS2)。令 $f(y)=y+\varepsilon(y),\ j=\eta$ 至一阶。保持平直源的向量与补偿参数为

$$
\xi=\varepsilon\partial_y+(\eta+zt\varepsilon')\partial_t,\qquad
\lambda=-\varepsilon',\qquad\psi=\eta'+zt\varepsilon''.
$$

在单值扇区按 (86) 对 $dy/(2\pi)$ 作实圆周配对：

$$
Q[\varepsilon,\eta]=\int\frac{dy}{2\pi}[\varepsilon T_1+(\eta+zt\varepsilon')T_2]
=\int\frac{dy}{2\pi}(\varepsilon T_1^\star+\eta T_2).
$$

被去掉的是 $zt(\varepsilon T_2)'$。若 $a_0\ne0$，直接用全 $T_2$ 积分会多出切口项；下文只在 $t=0$ 对周期密度 $T_2^\star$ 配对，用 (75) 变换它。这时统一记 $J=T_1^\star$，$P$ 为参与配对的周期密度。线性化结果是

$$
\begin{aligned}
\delta J&=\varepsilon J'+2\varepsilon'J+z\eta P'+(1+z)\eta'P+\frac{a_L}{12}\varepsilon'''
+\delta^z_1\frac{a_M}{12}\eta'''-\delta^z_0 a_\kappa\eta''+\delta^z_{-1}(a_R\eta'-a_0\eta),\\
\delta P&=\varepsilon P'+(1+z)\varepsilon'P+\delta^z_1\frac{a_M}{12}\varepsilon'''
+\delta^z_0(a_\kappa\varepsilon''-\tfrac{a_K}{2}\eta')+\delta^z_{-1}(a_R\varepsilon'+a_0\varepsilon).
\end{aligned}
$$

以 (87) 的生成关系为输入，固定第二个 smearing，直接分部积分：

$$
\begin{aligned}
\delta_1 Q_2&=Q[\varepsilon_2\varepsilon_1'-\varepsilon_1\varepsilon_2',\,
\varepsilon_2\eta_1'-\varepsilon_1\eta_2'+z(\varepsilon_1'\eta_2-\varepsilon_2'\eta_1)]+K(1,2),\\
K(1,2)&=\int\frac{dy}{2\pi}\Big[
\frac{a_L}{12}\varepsilon_2\varepsilon_1'''
+\delta^z_1\frac{a_M}{12}(\varepsilon_2\eta_1'''+\eta_2\varepsilon_1''')\\
&\qquad +\delta^z_0\big(a_\kappa(\eta_2\varepsilon_1''-\varepsilon_2\eta_1'')-\tfrac{a_K}2\eta_2\eta_1'\big)\\
&\qquad +\delta^z_{-1}\big(a_R(\varepsilon_2\eta_1'+\eta_2\varepsilon_1')+a_0(\eta_2\varepsilon_1-\varepsilon_2\eta_1)\big)\Big].
\end{aligned}
$$

例如 $P'$ 的系数是 $z\varepsilon_2\eta_1+\eta_2\varepsilon_1$，移走导数以后 $\varepsilon_2\eta_1'$ 的系数由 $1+z$ 降到一。$K$ 的反对称性依赖奇阶导数反自伴、偶阶导数自伴；$a_0$ 项不含导数，常数 smearing 也能测到。该式是这里可直接与边界荷变分比较的量。

### 平面模与圆柱模

一般 $z$ 时论文将 $y$ 复化，假定可以用 Laurent 留数及 $[Q,O]=\delta O$，定义 $L_n=\operatorname{Res}y^{n+1}J,\ M_m=\operatorname{Res}y^m P$。用 $\operatorname{Res}(y^k F')=-k\operatorname{Res}(y^{k-1}F)$ 得

$$
\begin{aligned}
[L_n,L_m]&=[-(n+m+2)+2(n+1)]L_{n+m}
+\frac{a_L}{12}n(n^2-1)\delta_{n+m,0},\\
[L_n,M_m]&=[-(n+m+1)+(1+z)(n+1)]M_{n+m},\qquad [M_n,M_m]=0.
\end{aligned}
$$

这复现 (11)、(91)，即 $W(a,b)$ 的 $a=b=-z$，$c_L=a_L$。$z=\pm1$ 改用 $M_m^\pm=M_{m\pm1}$，分别使第二行的系数成为 $n-m$ 和 $-n-m$。$z=1$ 时 $\operatorname{Res}y^{m+1}(y^{n+1})'''=n(n^2-1)\delta_{n+m,0}$，混合中心项与 Virasoro 项同型。

特殊 $z$ 在 §6.2 是通过比较有限变换识别系数。也可以从上面的实圆周 $K$ 直接算出 (12)–(14) 中的相位。以下明确采用复模括号 $[Q_1,Q_2]_{\rm modes}=i\delta_1 Q_2$，令 $E_n=e^{iny}$，取

$$
L_n=-Q[E_n,0]+\frac{a_L}{24}\delta_{n0},\qquad
\begin{cases}
M_n^+=-Q[0,E_n]+\dfrac{a_M}{24}\delta_{n0},&z=1,\\
M_n=-Q[0,E_n]+i a_\kappa\delta_{n0},&z=0,\\
M_n^-=Q[0,E_n],&z=-1.
\end{cases}
$$

例如 $z=0$ 时，两个未移位的生成元都带负号，混合项为 $ia_\kappa(in)^2=-ia_\kappa n^2$。$i(in)^3=n^3$，而 $L_0$ 的位移在 $m=-n$ 时贡献 $-2n\,a_L/24$。同理在混合括号中，$z=0$ 的位移补上 $-ia_\kappa n$。写 $\delta=\delta_{n+m,0}$，得到

$$
\begin{aligned}
 z=1:\quad [L_n,M_m^+]&=(n-m)M_{n+m}^++\frac{a_M}{12}n(n^2-1)\delta,\\
 z=0:\quad [L_n,M_m]&=-mM_{n+m}-ia_\kappa n(n+1)\delta,\qquad [M_n,M_m]=\tfrac{a_K}{2}n\delta,\\
 z=-1:\quad [L_n,M_m^-]&=-(n+m)M_{n+m}^-+(a_R n-ia_0)\delta .
\end{aligned}
$$

$z=\pm1$ 时平移理想仍交换。于是三个特殊值分别有 $c_M=a_M$、$(c_\kappa,c_K)=(a_\kappa,a_K)$、$(c_R,c_0)=(a_R,a_0)$，均另有 $c_L=a_L$。$z=-1$ 混合括号的非中心系数在 $m=-n$ 时本来就是零，平移 $M_0^-$ 不能消掉 $c_0$。

$z=0$ 时另有不同于加常数的改基。置 $L_n^{\rm new}=L_n+d(n+1)M_n$，新的混合中心系数是 $-ia_\kappa+d a_K/2$。若 $a_K\ne0$，取 $d=2ia_\kappa/a_K$，则 $[L^{\rm new},L^{\rm new}]$ 的三次项系数为

$$
\frac{a_L}{12}+2ia_\kappa d-\frac{a_K}2 d^2
=\frac{a_L}{12}-\frac{2a_\kappa^2}{a_K}.
$$

这改变了哪一个生成元叫作空间重参数化，并没有给出消掉 $\mathcal A_\kappa$ 的局域反项。若 $a_K=0$，上述改基连混合项也不能改变。

## 与引力边界荷比较时固定什么

[§7](https://arxiv.org/html/2612.23126v1#S7) 采用三维渐近平直 Einstein 引力的已知输入 $c_M=3/G,\ c_L=0$，故按本文约定

$$
\mathcal A_M=-\frac1{8\pi G}\int\mu\,\psi(H'+\dot N),\qquad
\delta_\varepsilon P\big|_{\rm inh}=\frac1{4G}\varepsilon''',\qquad
\delta_\eta J\big|_{\rm inh}=\frac1{4G}\eta'''.
$$

从边界代数回推 $\mathcal A_M$ 用的是同一组源、同一平移生成元和同一模归一化。这里没有由三维作用量重新推出 $3/G$。有物理边界时，按 Harlow–Wu 的约定，从未施加场方程的 $S=\int_M L+\int_\Gamma\ell$（连同所需 joint 项）写

$$
\delta L=E\delta\Phi+d\Theta,\qquad
(\Theta+\delta\ell)|_\Gamma=dc+\beta,\qquad
\Omega_\Sigma=\int_\Sigma\delta\Theta-\int_{\partial\Sigma}\delta c.
$$

若边界生成泛函正是此处的 $W$，取与 (50) 相同的定向及作用量符号，源响应部分是 $\beta=-\mu(\mathcal H^\mu\delta h_\mu+\mathcal N^\mu\delta n_\mu)/(2\pi)$。固定源令此项在允许变分上消失，仍须保留 $c$；让源变化时，$\delta\beta$ 包含 $-\delta(\mu\mathcal H^\mu)\wedge\delta h_\mu/(2\pi)$ 和 $n$ 的同类项，不能沿用无通量的荷括号。对固定 smearing，若已验证变换与边界条件相容、无通量且 $\delta H_i=\Omega_\Sigma(\delta,X_i)$ 可积，则 $X_1[H_2]=\Omega_\Sigma(X_1,X_2)$。与上面的 $\delta_1Q_2$ 比较时，若定义 $\{H_1,H_2\}=X_2[H_1]$，须先反号，再作复模转换。本文的源 Ward 恒等式没有证明这些 Hamiltonian 条件，特别不能从平直源上的非零中心项直接推断 bulk 的规范约束异常。若把这些对称性本身规范化，才要求总的中心项连同 ghost 贡献抵消。

## 独立联络与微分同胚反常

§7 的 Note added 对比了 $z=1$ 时另取 Weyl、boost 联络为背景的 BRST 分类。按本文作者的换算，消去联络后，混合类给 $\mathcal A_M$，纯 Weyl 部分要补上 $\psi H^2/2$ 才成 $\mathcal A_L$；依赖独立 boost 联络的纯 boost 类在这里只用 $(h,n)$ 的复形中没有对应项。因而不能仅凭中心扩张已经列完，推出任意源空间或更高导数阶的局域反常也已列完。

[附录 C (110)–(114)](https://arxiv.org/html/2612.23126v1#A3) 放开微分同胚无反常的限制。取 $e$ 的两行为 $h_\mu,n_\mu$，$\Gamma=e^{-1}de$，即 $\Gamma^\mu{}_{\nu\rho}=w^\mu\partial_\rho h_\nu+v^\mu\partial_\rho n_\nu$；它一般有挠，不能换成 $\gamma$ 的 Levi-Civita 联络。令 $B^\mu{}_\nu=w^\mu h_\nu+zv^\mu n_\nu,\ C^\mu{}_\nu=v^\mu h_\nu$，则 (113) 是

$$
\widetilde\Gamma=g^{-1}(\Gamma+B\,d\lambda-e^{(1-z)\lambda}C\,d\psi)g+g^{-1}dg.
$$

例如 (110) 的三项在略去端项后为

$$
\mathcal A_G=\frac{a_G}{192\pi}\int\big[(\partial_\mu\xi^\nu)\,d\Gamma^\mu{}_\nu
+\psi\,d\operatorname{tr}(\Gamma C)-\lambda\,d\operatorname{tr}(\Gamma B)\big].
$$

微分同胚给联络的非张量项 $\partial_\rho\partial_\nu\xi^\mu$。相应有限作用量 (112) 的 $G$ 部分含延拓至 $\partial\mathcal U=\mathcal M$ 的 $\tfrac13\int_{\mathcal U}\operatorname{tr}(dg\,g^{-1})^3$，另有边界上的联络配对。作者没有判定此候选是否独立于已有各类。

另一个候选 [(111)](https://arxiv.org/html/2612.23126v1#A3.E111) 在本文光滑可逆余标架的假设下可以直接化简。局部有

$$
\Gamma^\nu{}_{\nu\beta}=\partial_\beta\log|\det e|,\qquad
\sqrt\gamma\,\varepsilon^{\alpha\beta}\partial_\alpha\Gamma^\nu{}_{\nu\beta}
=\epsilon^{\alpha\beta}\partial_\alpha\partial_\beta\log|\det e|=0.
$$

$\xi^\mu\partial_\mu$ 再作用一次也为零，因为 $\epsilon^{\alpha\beta}$ 是常数符号。因此按 v1 (4) 的联络，$\mathcal A_D$ 的两项逐点为零；不需要加反项。这是对文中将两者非平凡性均列为未决的一个局部补充，不涉及奇异标架或全局群反常。对 $\mathcal A_G$ 不能同样推断，因 $d\Gamma=-\Gamma\wedge\Gamma$ 本身未必为零。
