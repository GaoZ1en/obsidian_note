---
paper id: 2612.02561v1
title: "A supergravity perspective on radial cutoff in AdS₃"
authors:
  - Lucas S. Sousa
publication date: 2026-12-01T19:00
abstract: |-
  作者从 R-R 支撑的 AdS₃ 的双 T 对偶出发，以带 NS-NS 和 R-R 荷的弦束缚态消除发散的 dilaton，并将所得背景联系到 TsT 变换。度规的径向反演不动点被提议为全息截断面；作者讨论广义共形标度、混合边界条件以及该截面上的 Virasoro 荷，并将其与维数四的不可重整形变联系起来。
comments: "39 pages of main content, 7 pages of Appendix and 1 Figure"
url: https://arxiv.org/abs/2612.02561v1
summary: "一个显式含 dilaton 与 B 场的有限径向边界模型；背景反演和开弦变量可复算，但印出的 ASG 生成元不保持所列边界条件，中心荷加倍不能作为已建立结果使用。"
tags: []
---

# 带 dilaton 的 AdS₃ 截断：背景构造与荷的成立条件

[原文 v1](https://arxiv.org/abs/2612.02561v1)。PDF 共 51 页；封面之后印刷页码从 1 开始，故以下“正文 p.n”对应 PDF p.(n+1)。精读它的理由是当前 AdS 量子化／混合边界条件工作需要一个不只含 Einstein 度规的模型：在 dilaton 有法向梯度时，$K_{ij}=0$ 仍不意味着边界应力为零，也不意味着径向位置固定的相空间已构造好。

这篇最稳妥的用法是分开三层：可直接检查的 TsT 背景；由标度推断的候选形变；需要进一步建立的有限边界 Hamilton 荷。最后一层不能仅凭摘要所报 $c=3L/G$ 当作完成。

## 1. 双 T 对偶为何给出特殊半径？

§3 先回顾纯三维 Einstein 引力的 $T\bar T$/有限截断对应。其作用是给出比较基准：FG 展开在纯引力情形截断，源度规与应力的流可和有限半径诱导度规对应。加入 dilaton、$B_2$、R-R 场以后，这套只用度规的源／响应映射不再自动适用；作者没有在本文证明新模型与通常 $T\bar T=\det T$ 完全等价。

§4 从 D1/D5 的近视界 string-frame 背景出发。令 $L^2=\sqrt{Q_1Q_5}$，

$$
ds^2=\frac{L^2}{r^2}dr^2+\frac{r^2}{L^2}(-dt^2+dx^2)
+L^2d\Omega_3^2+\sqrt{Q_1/Q_5}\,dy_a^2,\qquad
e^{2\phi_0}=Q_1/Q_5.
$$

原始 $F_3$ 支撑 AdS₃ 与 $S^3$，$F_7=-\star F_3$；紧致内部通量给 D1/D5 整数荷。先 Wick 转到两个等距欧氏方向，再分别 T 对偶，平行块变成 $L^2/r^2$，但 $e^{2\phi}=e^{2\phi_0}L^4/r^4$ 在 $r\to0$ 发散。只改变度规还不足以得到处处弱耦合的背景。

引入同时带 NS-NS 与 R-R 荷的弦束缚态后，原文给出径向因子 $p(r)=r^4/(L^4+\eta^2r^4)$。最终更便于使用的 TsT 形式为（4.21–4.26）

$$
\begin{aligned}
ds^2&=\frac{L^2}{r^2}dr^2+A(r)(-dt^2+dx^2)+ds^2_{S^3\times T^4},\\
A(r)&=\frac{r^2/L^2}{1+\eta^2r^4/L^4},\qquad
e^{2\phi}=\frac{e^{2\phi_0}}{1+\eta^2r^4/L^4},\\
B_2&=\frac{i\eta r^4}{L^4+\eta^2r^4}\,dt\wedge dx,\qquad
F_1=\frac{2i\eta}{Q_1}r\,dr.
\end{aligned}
$$

此外 $F_3$ 的 AdS 分量被同一分母压低，$F_5$ 有 $dr\wedge\mathrm{vol}(T^4)$ 和 $dt\wedge dx\wedge\mathrm{vol}(S^3)$ 两项。它们不能在边界变分里先删掉；它们既支撑背景，又影响物质的正则动量。

$\eta>0$ 时，径向反演

$$
r\longmapsto\frac{L^2}{\eta r}
$$

保持**度规**不变，其不动点为 $r_*=L/\sqrt\eta$。$\eta$ 可用 $r'=\sqrt\eta r$、$x'=x/\sqrt\eta$ 吸收，使不动点写成 $r'_*=L$；若 $x$ 紧致，周期同时改变，不能把这个变换当成不改变全局数据的物理等价。下面讨论边界时采用吸收后的 $\eta=1$ 记号。

反演不保持所有场：$e^{2\phi}$ 与 $B_2$ 改变。几何反演本身因而没有证明完整超引力相空间两侧的态、荷和边界条件已被识别。§7.1 也承认没有加入实现完整 self-duality 所需的 fermionic T 对偶；在 $r_*$ 放类时边界仍是本文的物理提议，而非度规等距强制的一条定理。

## 2. TsT 与常数 B 移位的对应，及 NS-NS 例外

§4.4 证明的操作关系是：在非退化的等距块上，一次坐标 shear 可写成 T–B-shift–T，再组合成 TsT。对 NS-NS 块，可用二维矩阵直接看出机制。取欧氏 $E_0=g_0=aI$，$\beta_{12}=\eta$，

$$
E=(E_0^{-1}+\beta)^{-1}
=\frac1{1+\eta^2a^2}
\begin{pmatrix}a&-\eta a^2\\ \eta a^2&a\end{pmatrix}.
$$

对称部分给变形度规，反对称部分给 $B$；取 $a=r^2/L^2$ 就得到上述分母。矩阵反演已复算。正负号依赖把 $B_{12}$ 与 TsT 参数同向还是反向；Lorentzian 的 $i$ 则来自作者的 Wick 路径，不能从这个实欧氏矩阵直接删去。

R-R 势也要一起变换。原文把任意 $C_p$ 分解成不含 $dy$、含一个 $dy$、同时含 $dx\wedge dy$ 的部分；$dy\mapsto dy+\eta dx$ 后只有第二类产生

$$
C_p\mapsto C_p+\eta C_{p[y]}\wedge dx.
$$

T–B–T 的分级形式代数给同一式子，因此不仅 $g+B$ 匹配。此处所需输入是等距性、非奇异 Buscher 变换和相同势的规范选择；本次复算了 NS-NS 矩阵子块，R-R 全部阶数的 Buscher 代数仍采用原文（4.34–4.53）。

§6 的纯 NS-NS AdS₃ 很有用：$B_{tx}$ 已使

$$
\det E=g_{tt}g_{xx}+B_{tx}^2
=(-r^2/L^2)(r^2/L^2)+(r^2/L^2)^2=0.
$$

这阻止**该分解路径**中的双 T 对偶，不能推出纯 NS-NS 背景本身不能做 TsT。它恰好提醒我们，同一个形式变换在不同通量支上可能穿过不同奇异坐标图。

## 3. 哪些“光滑性”与开弦性质确实能算出来？

取径向固有坐标 $\rho=L\log(r/L)$、$a(\rho)=\tfrac12\log A$，度规的三维部分是 $d\rho^2+e^{2a}\eta_{ij}dx^idx^j$。因此

$$
R_3=-4a''-6(a')^2,\qquad
(R_{\mu\nu}R^{\mu\nu})_3=4(a''+(a')^2)^2+2(a''+2(a')^2)^2.
$$

加上半径 $L$ 的 $S^3$ 贡献后，设 $u=\eta^2r^4/L^4$，复算得到（4.29）

$$
\begin{aligned}
R_{10}&=\frac{56u}{L^2(1+u)^2},\\
R_{\mu\nu}R^{\mu\nu}&=\frac{8(3-16u+98u^2-16u^3+3u^4)}{L^4(1+u)^4},\\
R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
&=\frac{8(3-16u+114u^2-16u^3+3u^4)}{L^4(1+u)^4}.
\end{aligned}
$$

三条残差均为零，$r\to0,\infty$ 的极限为 $(0,24/L^4,24/L^4)$。这验证了这些标量无发散，不足以无条件证明 supergravity 近似有效：还要 $L^2\gg\alpha'$、$e^{\phi_0}\ll1$，并注意全局／tidal 奇性不只由这三项决定。

§7.3 中最容易移用的另一组对象是开弦变量。按欧氏块的 $G_{\rm open}=g-Bg^{-1}B$，上述矩阵直接给

$$
G_{\rm open}=aI,
\qquad G_s=g_s\sqrt{\frac{\det G_{\rm open}}{\det(g+B)}}
=g_s\sqrt{1+\eta^2a^2}=e^{\phi_0}.
$$

度规与耦合都回到未变形形式，非交换信息留在 $(g+B)^{-1}$ 的反对称部分。矩阵关系和耦合抵消已复算。由于两个参与方向含 Wick 转过的时间，不能据此不经分析地宣布普通实 Lorentzian QFT 的幺正性或时间非局域性已被控制。

§5 从弦世界面正则动量 $P_i=g_{ij}\dot X^j+iB_{ij}X'^j$ 解释两端的动量／绕数交换。§7.3 则用 abelian $r$ 矩阵讨论经典 Yang–Baxter 可积结构，并核对 D1/D5 Page 通量不变。该结论关于指定紧周期上的通量；不是所有局部 Maxwell 形式的积分都自动量子化，也不能把“没有新增紧周期通量”解释成没有新增场。

## 4. GCS 固定的是候选源维数，不是完整 T-bar-T 字典

背景在 spurion 变换

$$
(r,x^i,\eta)\mapsto(r/\lambda,\lambda x^i,\lambda^2\eta)
$$

下不变，度规平行项和径向项的权重抵消已复算。$[\eta]=-2$，因此把 $\eta$ 当作线性源时，二维形变算符的工程维数是 4。

为何不能只看度规首项？因为近 $r=0$ 时

$$
A=\frac{r^2}{L^2}-\eta^2\frac{r^6}{L^6}+\cdots,
\quad e^{2\phi}=e^{2\phi_0}(1-\eta^2r^4/L^4+\cdots),
\quad B_{tx}=i\eta r^4/L^4+O(\eta^3).
$$

度规、dilaton 从 $\eta^2$ 开始，$B$ 与部分 R-R 场却从 $\eta$ 开始。若把 $\eta^2$ 错当唯一源，会忽略线性物质模式并误读算符维数。

采用作者的应力／源变分约定，且忽略额外 Weyl anomaly 与导数源项时，spurion Ward 恒等式写成

$$
T^i{}_i=-2\eta\mathcal O_\eta.
$$

它说明共形破缺的标度，不证明 $\mathcal O_\eta=\det T$，也不确定通常与 single-trace $T\bar T$ 的混合系数。真正的源／响应字典还需对耦合的度规、$B$、dilaton、R-R 涨落统一归一化；原文结论部分也把它留作后续工作。

## 5. 不动截面上 K 为零，为什么应力仍非零？

以 $n=(r/L)\partial_r$ 及 $K_{ij}=\tfrac12\mathcal L_n\gamma_{ij}$ 定号，直接得到

$$
K_{ij}=\frac1L\frac{1-r^4/L^4}{1+r^4/L^4}\gamma_{ij},\qquad
K=\frac2L\frac{1-r^4/L^4}{1+r^4/L^4},\qquad
n\phi=-\frac2L\frac{r^4/L^4}{1+r^4/L^4}.
$$

前两式在 $r=L$ 为零，但 $n\phi=-1/L$。这里明确使用与原文（7.5）相同的 $K$ 结果；其（7.3）的 $K_{ij}=-\nabla_in_j$ 写法与这个正号定义不一致，转入自己的 CPS 约定时须先统一方向，不能一边引用定义一边引用相反号的结果。

string-frame 边界项为 $S_{\rm GH}=(8\pi G)^{-1}\int\sqrt{|\gamma|}e^{-2\phi}K$。按原文采用的 BY 表达式（7.7）

$$
T^{(s)}_{ij}=\frac{e^{-2\phi}}{8\pi G}
(K\gamma_{ij}-K_{ij}+2\gamma_{ij}n\phi),
$$

即使 $K_{ij}=0$，仍有纯 trace 背景应力 $-e^{-2\phi(L)}\gamma_{ij}/(4\pi GL)$。因此不能直接套用纯 Einstein “全测地边界”的荷结论。这组径向微分已复算，但从完整 IIB action 导出全部边界动量并未独立完成。

§7.5 的意图是配合 $g_{ri}=O(\Delta r)$、允许二维 Weyl 因子、$\delta e^{2\phi}=-e^{2\phi_0}\alpha(t,x)+O(\Delta r^2)$、$\delta B_{tx}=O(\Delta r)$。其中 $\Delta r=r-L$。从 $\mathcal L_\xi g_{rr}=0$ 得 $\xi^r=r\alpha$；再用 $\delta B_{tx}|_L=0$ 把 $\alpha$ 绑到两个切向函数的散度，形式上是 $\alpha=-(\partial_tF_t+\partial_xF_x)/4$。切向函数满足二维波型 Cauchy–Riemann 条件，因而分成左右手函数。

作者接着计算特殊变换下的在壳边界变分：度规项互抵，$B$ 的 Dirichlet 项消失，dilaton 留下 $\int\sqrt{|\gamma|}e^{-2\phi_0}16\alpha/L$，GH 项给相反项，R-R 两项再次相消，最终报 $\delta S=O(\Delta r)$。这是（7.54–7.90）的论证链；本次未独立重做十维所有 R-R 边界收缩。尤其，这里展示的是沿指定变换的抵消；建立整个允许场空间上的可变分性，还需说明这些变换是否穷尽允许的独立边界变分。

## 6. 印出的生成元没有通过最先应做的边界条件检验

源文正文 p.35／PDF p.36（7.93）写单手征向量

$$
\xi=T(x^+)\partial_+-F(r)T''(x^+)\partial_-
-\frac r2T'(x^+)\partial_r,
\qquad F(r)=\frac{L^4}{2r^2}-\frac{r^2}{2}.
$$

这里把原文函数 $f(r)$ 记为 $F$，以免与度规系数混淆。取合法的单位选择 $L=1$，$x^\pm=t\pm x$，则 $g_{+-}=-A/2$、$g_{rr}=1/r^2$。直接按原文（7.36）的 $\delta g=\mathcal L_\xi g$ 算

$$
\begin{aligned}
(\mathcal L_\xi g)_{r+}
&=g_{rr}\partial_+\xi^r+g_{+-}\partial_r\xi^-\\
&=-\frac{T''}{2r}+\frac A2F'T''
=-\frac{T''}{r}.
\end{aligned}
$$

因为 $F'=-r^{-3}-r$，第二项也是 $-T''/(2r)$。在 $r=1$ 这不是 $O(r-1)$，违反（7.35）的 $g_{ri}=O(\Delta r)$。在 xAct/Wolfram 的精确分量计算中得到同一非零残差；原文保留的 $O(\Delta r^2)$ 向量修正，其一阶径向导数在截面上为零，不能消去这项。

只把 $\xi^-$ 的符号改正可让这一分量消失，但那也改变后面的度规、曲率与荷变分，不能把局部改号当作整篇 ASG 结论已修复。本笔记不替作者重建新的相空间或 central extension。原文 §7.6 随后对有径向分量的向量使用 Barnich–Troessaert 修正括号以闭合；这一步首先需要正确的场依赖延拓，不能绕过上面的边界保持条件。

还有一个与区域拼接直接相关的区别：$\xi^r|_L=-LT'/2$ 通常非零。若截面是固定嵌入的有限边界，这不是切向对称；若允许嵌入一起移动，则须把嵌入变分及其角点贡献纳入相空间。只把向量切向投影可以得到圆周 Witt 代数，但不等于保留完整径向向量时已经得到同一个 Hamilton 作用。

## 7. 原文的中心项如何来，为什么还不能采用其“加倍”结论？

§7.6 明言 BY 张量在有物质场时一般不守恒，完整荷处理还需物质强度项。作者于是定义

$$
\widehat T_{ij}=T^{(s)}_{ij}-\frac12\gamma_{ij}T^{(s)k}{}_k.
$$

去 trace 只保证 $\widehat T^i{}_i=0$；守恒还需其 $++$、$--$ 分量分别为手征函数。在所考虑的背景变换轨道上，作者以此写

$$
Q[T_+,T_-]=\oint dx\,(T_+\widehat T_{++}+T_-\widehat T_{--}).
$$

原文（7.125–7.131）从 $\delta\gamma_{\pm\pm}$ 的三阶导数项得到 $\delta K_{\pm\pm}=L\partial_\pm^3T_\pm/2$，再以中央核系数 $Le^{-2\phi(L)}/(16\pi G)$ 对比 $c/(24\pi)$，得到

$$
c_{\rm source}=\frac{3Le^{-2\phi(L)}}{2G}.
$$

把内部体积和常数 dilaton 吸收到未变形的有效 $G$ 后，$e^{-2\phi(L)}/e^{-2\phi_0}=2$，于是报 $c=3L/G$。这个 **2 的代数来源**可以检查：沿 $r_*(\eta)=L/\sqrt\eta$ 有 $1+\eta^2r_*^4/L^4=2$，而固定半径再取 $\eta\to0$ 得 1。它是沿移动截面取极限与固定位置取极限的不交换，不单凭这个数就说明“两份 CFT 自由度相加”。

在本次核验中，进入该中央核的生成元已不满足所列边界条件；此外 $\widehat T$ 是否来自完整 IIB CPS 的 Hamilton 生成元、物质源的 Ward 项与 symplectic flux 如何补齐，正文并未完整构造。因此 **中心荷加倍是本文声称、但本笔记不能确认的结果**，不应作为 AdS 量子化计数的已验证输入。这里没有给出一个相反的正确中心荷数值。

## 8. 复场、UV 超对称与实际可移用对象

附录 B 列出 IIB pseudo-action、$F_5=\star F_5$ 和各场方程；附录 C 检查 UV 截断，此时 $F_3,H$ 消失，$F_1,F_5$ 与流动 dilaton 支撑另一端的 AdS₃。本文并未独立验证完整十维方程；上面的曲率标量核验不能代替 R-R 和 dilaton 方程。

附录 D 明确处理复场：Lorentzian 写法下 $F_1,F_5$ 为纯虚，$B$ 也带 $i$。可保留欧氏／复 saddle 的解释；若继续为实 Lorentzian 场，则转入 IIB*，并非不改变理论的普通 Wick 逆变换。这个限制必须跟随任何有关边界 Hilbert 空间与幺正性的使用。

附录 E 的 UV Killing-spinor 构造先用 dilatino 条件把双重态联系为 $\epsilon_1=-i\epsilon_2$，再施加内部 gamma 投影，剩余径向／球面方程给 $\sqrt r$ 乘 SU(2)、U(2) 矩阵的解。末尾计为八个实的普通 supercharges，不计超共形伙伴；主文较早的实分量叙述并不完全一致。本次没有重做十维 gamma 矩阵和 reality condition，因此只保留“作者给出 UV 候选 Killing spinors”，不把内部 SO(4) 保持当成整个流上 SUSY 自动保持的证明。

对当前研究可直接拿走的是：$A(r)$ 与 dilaton 的耦合剖面、径向反演、$K_{ij}=0$ 但 $n\phi\ne0$ 的截面、开弦矩阵恒等式及完整源组的标度。若要从这里建立可用于拼接或量子化的荷，下一项必需输入是兼容边界条件的向量与允许变分空间，然后才是含物质／嵌入项的辛流和 Hamilton 荷；不能从两个手征函数或一个形式中心核跳过这些步骤。
