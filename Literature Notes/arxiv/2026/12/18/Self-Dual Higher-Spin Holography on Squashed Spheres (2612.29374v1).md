---
paper id: 2612.29374v1
title: Self-Dual Higher-Spin Holography on Squashed Spheres
authors:
  - Felipe Diaz
publication date: 2026-12-17T18:47:24Z
abstract: |-
  在 Berger 三球的正则自对偶 Taub–NUT–AdS 填充上，解 Didenko–Korybut 系统的标量方程，分别取两种无源边界条件，与大 N 自由及临界矢量模型比较。二阶压扁形变还诱导正螺旋度的自旋二、四 Weyl 零形式。作者分析了它们对齐次标量响应的选择定则和宇称偶补全可能带来的修正。
comments: "46 pages"
url: https://arxiv.org/abs/2612.29374v1
summary: "同一条仿射的径向源–响应关系给出两种量子化；其斜率为零时，alternate 无源问题甚至不一定有解。"
tags: []
---

# 两种无源条件是同一直线的两个截距

[原文 v1](https://arxiv.org/html/2612.29374v1) 的 (53)–(56)、(113)、(121) 可以合并成一个径向问题。记 $a=\phi_{(1)}, b=\phi_{(2)}$。在给定的自对偶填充上，正则性只留一个自由常数。消去它得到
$$
b=\left(n-\frac1{J(\nu)}\right)a-\frac{\nu K(\nu)}{4J(\nu)}.
$$
比较两个截距 $a|_{b=0}/b|_{a=0}$ 和求逆斜率 $\partial_b a$ **相差一个负号**。它们对应两次不同的制备；做边界 Legendre 变换时还要指定响应的符号。原文把可逆性作为条件，下面算出这个常数谐波何时不可逆。

## 曲率源的系数（§2，附录 A）

取 AdS 半径一，欧氏号差。自对偶支取 $\eta=0,\bar\eta=1$，Maxwell 场置零。联络 $\Omega$ 只保留振子总次数至二的项；零形式 $C(y,\bar y|x)$ 的 $(m,n)$ 次项按 $1/(m!n!)$ 展开，螺旋度 $(m-n)/2$。式 (25) 的顶角截断是原文采用的输入，不是从一般 Vasiliev 理论推出的全阶等价。联络方程只看 $\bar\partial^2 C(0,\bar y)$；故正螺旋度曲率可以非零而不反作用到这个方程。

标量 $\phi=C(0,0|x)$ 的一阶导数是 $-ie_\mu^{\alpha\dot\alpha}C_{\alpha\dot\alpha}$。在 (28) 的二次顶角
$$
-e^{\beta\dot\beta}y_\beta\int_0^1(1-\tau)d\tau\,
[\bar\partial_{\dot\beta}C(\tau y,\bar y), C((1-\tau)y,\bar y)]_{\bar *}
$$
取 $(1,1)$ 项。两项均取四次 dotted 引力多项式；一次导数后余七次，三次收缩留下一个 $\bar y$。附录 A 的交换子为 $i\bar y_{\dot\beta}\bar C^2/6$，积分给 $-i e^{\alpha\dot\alpha}y_\alpha\bar y_{\dot\alpha}\bar C^2/12$。再取散度得到 (31)
$$
(\nabla^2+2)\phi=\tfrac16\bar C_{\dot\alpha(4)}\bar C^{\dot\alpha(4)}=\tfrac1{24} W_{\mu\nu\rho\sigma} W^{\mu\nu\rho\sigma}.
$$
这里采用原文的 vierbein $e=\tfrac i2(\vartheta^0\mathbf1-i\vartheta^i\tau_i)$。在主标架中只有 $\bar C_{\dot1\dot1\dot2\dot2}=2n\epsilon/(r+n)^3$ 及其排列，六项收缩正好给 $24n^2\epsilon^2/(r+n)^6$。同样，附录 A 中 $W^{0i}$ 在反自对偶基的系数是 $n\epsilon(1,1,-2)/(r+n)^3$，两组反对称指标各给因子二，两个二形式指标对又各有对偶分量，故 $W^2=16(1+1+4)n^2\epsilon^2/(r+n)^6$。

## 正则填充及边界变分（§3）

令 $d\sigma_i=-\epsilon_{ijk}\sigma_j\wedge\sigma_k/2$，Hopf 纤维角周期 $4\pi$。边界代表 $g_\nu=(\sigma_1^2+\sigma_2^2+\nu\sigma_3^2)/4$，$\nu=1+\epsilon=4n^2>0$。式 (38) 中质量 $M=n(1-4n^2)$ 消掉 nut 的奇性，
$$
ds^2=\frac{dr^2}{V}+(r^2-n^2)(\sigma_1^2+\sigma_2^2)+4n^2V\sigma_3^2,
\quad V=\frac{r-n}{r+n}[1+(r-n)(r+3n)].
$$
$V'(n)=1/(2n)$ 与周期相容。置 $y=r-n,\ D=1+y(y+4n)=(r+n)^2-\epsilon$。齐次波算子的径向权重是 $(r^2-n^2)V=y^2D$。写 $\Phi=y\phi$，则
$$
\partial_y[y^2D\partial_y(\Phi/y)]=y(D\Phi')'-D'\Phi,
\qquad D'=2(y+2n).
$$
第二项抵消质量项。故 (46)–(49) 等价于
$$
(D\Phi')'=\frac{4n^2\epsilon^2}{(y+2n)^5},\quad
D\Phi'=c-\frac{n^2\epsilon^2}{(y+2n)^4},\quad \Phi(0)=0.
$$
记 $u=r+n$，从 $2n$ 到 $u$ 积分，所需两个原函数的被积函数为
$$
\mathcal J'=\frac1{u^2-\epsilon},\qquad
\mathcal K'=\frac{\epsilon^2}{u^4(u^2-\epsilon)}=\mathcal J'-u^{-2}-\epsilon u^{-4}.
$$
于是 $\Phi=c\mathcal J-n^2\mathcal K$，在无穷远
$$
J=\int_{2n}^\infty\frac{du}{u^2-\epsilon},\quad K=J-\nu^{-1/2}-\frac{\epsilon}{3\nu^{3/2}},\quad
\Phi=cJ-n^2K-c/r+O(r^{-2}).
$$
由 $1/(r-n)$ 的次项得 $a=cJ-n^2K, b=na-c$。$m^2=-2$ 落在双量子化窗内。standard 固定 $a=0$，给 $b=-\nu K/(4J)$；alternate 固定 $b=0$，给 $a=\nu K/[4(nJ-1)]$。

**笔记中的变分换算。** 只重建固定背景上的标量方程，不假设整个手征系统有同一作用量。取 $z=1/(2r)+O(r^{-3})$，$\phi=z\alpha+z^2\beta+\cdots$，故 $\alpha=2a,\ \beta=4b$。在 $z\geq\delta$ 取欧氏作用量
$$
I_D=\int\sqrt g\,[\tfrac12(\nabla\phi)^2-\phi^2+W^2\phi/24]+\tfrac12\int_{z=\delta}\sqrt\gamma\,\phi^2.
$$
离壳变分给体项 $[-(\nabla^2+2)\phi+W^2/24]\delta\phi$，外法向 $-z\partial_z$，壁项 $\sqrt\gamma(-z\partial_z\phi+\phi)\delta\phi\to-\sqrt{g_\nu}\beta\delta\alpha$。反项无切向导数，三球闭合，没有额外 corner；nut 通量因 $y^2D$ 消失。$I_N=I_D+\int\sqrt{g_\nu}\alpha\beta$ 便给 $+\alpha\delta\beta$。固定背景时壁上二形式是 $-\delta\beta\wedge\delta\alpha$，两极化及固定实 $\kappa$ 的 $\beta=\kappa\alpha$ 都使其为零。后者可由 $I_D+\tfrac\kappa2\int\sqrt{g_\nu}\alpha^2$ 实现。通量为零不保证边值映射可逆。

**独立检查常数模。** $J>0$，$K>0$（$\epsilon\ne0$，由被积函数）。$0<\nu<1$ 时写 $\sqrt\nu=\cos t$，$nJ=t\cot t/2<1/2$；$\nu>1$ 时写 $\sqrt\nu=\cosh t$，$J=t/\sinh t$，$nJ=t\coth t/2$ 严格递增，因 $\sinh t\cosh t>t$。故 $nJ=1$ 有唯一正 $t=1.915008048\ldots$，即 $\nu_*=12.021247236\ldots$。此处 $\mathcal J/(r-n)$ 是齐次 $b=0$ 零模；带曲率源却有 $b=-\nu K/(4J)\ne0$，无正则无源 alternate 解。一般 Robin 奇点在 $\kappa=2(n-1/J)$。这只是齐次径向扇区的检验；自由矢量模型常数本征值早在 $\nu=4$ 已过零，不能把该极点解释成同一高斯积分的相变。

## 矢量模型的谱和（§4、附录 B）

$R_\nu=8-2\nu$，$\mathrm{Vol}_\nu=2\pi^2\sqrt\nu$。用 Wigner 矩阵对角化 $-\nabla_\nu^2+R_\nu/8$，令 $p=2j+1=1,2,\ldots$，固定右权 $m=-j,\ldots,j$ 时另一个指标给 $p$ 重简并。取
$$
E_{jm}=p^2-\nu/4+4(\nu^{-1}-1)m^2,\qquad
Z_\nu(s;\sigma)=\sum_{p,m}p(E_{jm}+\sigma)^{-s}.
$$
以下无第二参数表示 $\sigma=0$。自由模型 $\mathcal O=\varphi^a\varphi^a$ 的均值为 $NZ_\nu(1)/\mathrm{Vol}_\nu$。临界模型引入辅助场后，有效作用量 $\tfrac N2\operatorname{Tr}\log(\mathcal L_\nu+\sigma)-\tfrac{N}{4g}\mathrm{Vol}_\nu\sigma^2$。取 $g\to\infty$，鞍点满足 $Z_\nu(1;\sigma_\nu)=0$。

复算时置 $x=p^2-1/4,B=4m^2,A=B+1/4$，展开
$$
E^{-1}=x^{-1}+\epsilon Ax^{-2}+\epsilon^2(A^2x^{-3}-Bx^{-2})
+\epsilon^3(A^3x^{-4}-2ABx^{-3}+Bx^{-2})+\cdots.
$$
先在收敛域展开再延拓。每项取 $m$ 平均后乘 $p^2$；$\overline B=(p^2-1)/3$，$\overline{B^2}=(p^2-1)(3p^2-7)/15$，$\overline{B^3}=(p^2-1)(3p^4-18p^2+31)/21$。常数和取 $\zeta(0)=-1/2$，由 $S_1(q)=1/(2q^2)-\pi\cot(\pi q)/(2q)$ 反复用 $S_{k+1}=S'_k/(2kq)$ 得 $q=1/2$ 时
$$
\sum x^{-k}=2,\ \pi^2-8,\ 32-3\pi^2,\ -128+10\pi^2+\pi^4/3\qquad(k=1,2,3,4).
$$
代回去，$Z_1(1)=-1/2+2/4=0$，且 $\overline A=x/3$ 使线性项也为零。对 $E^{-2}$ 作同样展开，得到
$$
\begin{aligned}
Z_\nu(1)&=\frac{\pi^2}{40}\epsilon^2+\left(\frac{173\pi^2}{280}-\frac{\pi^4}{16}\right)\epsilon^3+O(\epsilon^4),\\
Z_\nu(2)&=\frac{\pi^2}{4}+\frac{\pi^2}{6}\epsilon+\frac{\pi^2(15\pi^2-136)}{240}\epsilon^2+O(\epsilon^3),\qquad Z_1(3)=\frac{\pi^2}4.
\end{aligned}
$$
所以 $\sigma_\nu=Z_\nu(1)/Z_\nu(2)+O(\epsilon^4)$。展开 $\operatorname{Tr}\log$，两自由能在 $O(N)$ 的差从 $NZ_\nu(1)^2/[4Z_\nu(2)]=N\pi^2\epsilon^4/1600+O(N\epsilon^5)$ 开始，与球面上 $O(1)$ 差无关。

写标量一点函数为 $a_\Delta\epsilon^2(1+r_\Delta\epsilon+\cdots)$。体侧 $J=1-\epsilon/6+3\epsilon^2/40+\cdots$，$K=\epsilon^2/5-5\epsilon^3/14+\cdots$。各自按原文归一化：

| 条件 | 二阶系数 | 相对三阶系数 |
|---|---:|---:|
| alternate | $-1/10$ | $-19/42$ |
| standard | $-1/20$ | $-13/21$ |
| free | $N/80$ | $339/14-5\pi^2/2$ |
| critical | $1/10$ | $505/21-5\pi^2/2$ |

两对 $r$ 之差都是 $1/6$。圆球平均只看线性形变的迹，$2\omega=\epsilon/3$，维数一的积分二点函数按 $e^{(3-2\Delta)\omega}$ 变换。固定体积改用 $\hat g=\nu^{-1/3}g_\nu, u=\log\nu$ 时，$\epsilon^2=u^2(1+u+\cdots)$，算符乘 $\nu^{\Delta/6}$，相对系数变为 $1+r+\Delta/6$。体侧都为 $5/7$，边界侧都为 $533/21-5\pi^2/2$，差没有消失。

更敏感的是 (121)–(124)：在体侧同一斜率及其倒数乘积为一。边界自由理论加 $J\mathcal O/2$，临界鞍点改为 $Z_\nu(1;\sigma_\nu(J))=J\mathrm{Vol}_\nu$（此处 $J$ 是源）。分别在各自的零源点求导，乘积除以 $N$ 为
$$
\frac{Z_\nu(2)}{Z_\nu(2;\sigma_\nu)}=1+2\sigma_\nu\frac{Z_1(3)}{Z_1(2)}+O(\epsilon^3)=1+\frac{\epsilon^2}{5}+O(\epsilon^3).
$$
两个零源点不互为 Legendre 像，故不是 Legendre 恒等式失效。

## 自旋四为什么不改这个响应（§§5–6，附录 C、D）

在球坐标径向线上，$h=1-t^2, q=y_1\bar y_{\dot1}+y_2\bar y_{\dot2}$，一阶解 $C^{(1)}=Ah^3(\bar y_{\dot1}\bar y_{\dot2})^2e^{-tq}$，$A=\epsilon/4$ 至一阶。两项的 dotted 次数各比 undotted 多四。顶角增一个 $y$、减一个 $\bar y$，再收缩 $p$ 次，输出螺旋度 $p-3$。高斯间反对称收缩为零，每次至少消耗一个四次多项式中的振子，交换子只留奇数，故 $p=1,3,5,7$。正螺旋度在 nut 的初值为零，因对称 undotted 指标没有 $SU(2)_L$ 不变量。

取附录 C 的五次与七次收缩源。抽掉 $A^2 y_1^s y_2^s e^{-tq}$ 后，$s=4$ 的径向方程 $hf'+10tf=-4h^6t^7/315$ 给 $(f/h^5)'=-4t^7/315$，即 $f=-h^5t^8/630$。$s=2$ 写作 $f_0+qf_1+q^2f_2$，同样按降次积分：
$$
\begin{aligned}
(f_2/h^5)'&=-2t^5/35,& f_2&=-h^5t^6/105,\\
(f_1/h^4)'&=14f_2/h^5+2ht^4/3,& f_1&=2h^4t^5(7-6t^2)/105,\\
(f_0/h^3)'&=6f_1/h^4-8h^2t^3/5,& f_0&=-2h^3t^4(21-35t^2+15t^4)/105.
\end{aligned}
$$
$\bar y=0$ 只取常数项。自旋四解在 $SU(2)_R$ 属 $j=4$，与线性形变 $j=2$ 的乘积无标量。附录 D 还需排除自旋四联络中的 $j=2$：混合顶角总次数至多四而联络需六；局域流在高斯 $N$ 阶的 $j=2$ 投影含至少 $N+2$ 个差变量，次数六只许 $N$ 次内部收缩，每次至多消一个，取相同参数时仍为零。另一手征的高斯收缩因反对称消失。此结论针对所列顶角。

自旋二则可耦合。若在宇称偶补全中两手征的几何归一化相同、固定磁 Weyl 分量且忽略其他源，边界 $f_0/h^3\to-2/105$ 给 $kA=-2A^2/105$，负螺旋度振幅乘 $1-\epsilon/210$，平方后 $r\mapsto r-1/105$。这只是 (149)–(154) 的齐次修正，三次零形式顶角及非线性几何字典尚缺。以上径向积分、谱和与三角方程已复算；顶角截断及附录 C 的原始 Moyal 源取自论文。这里没有构造 Lorentzian 高自旋 Hilbert 空间。
