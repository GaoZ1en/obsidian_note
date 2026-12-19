---
paper id: 2612.00032v1
title: "BV-BFV Geometry and Donaldson-Thomas Theory"
authors:
  - Nima Moshayedi
publication date: 2026-11-24T10:51
abstract: |-
  把反典范曲面两侧的完美复形沿其限制作导出 Lagrange 交，得到 Tyurin 并上的模叠和 −1 移位辛结构。零维完美子概形的 Behrend 加权计数与平滑纤维的度零 DT 级数相同；在特定环面等变退化中还可处理曲线类。局部图给出 BV 临界复形和归一化的有限维高斯推前，特定场论的量子拼接仍是猜想。
comments: "45 pages"
url: https://arxiv.org/abs/2612.00032v1
summary: "用边界限制映射之差的同伦纤维保留匹配障碍；高斯推前能消去非退化块，但全局态还取决于相对平坦系数。"
tags: []
---

# 拼接时保留什么：边界匹配的核、余核与量子系数

若两侧解在同一边界相空间取相同值，只保留相等的点，就抹去了“哪些边界差值根本无法由两侧变形补偿”的信息。本文给出一个可以从头算到数值不变量的例子：在共同的反典范曲面上匹配完美复形。对 koishi 最值得先读的是 §12 的区间作用量、§7 的导出交、§11 的高斯消元和 §14 的反例。四者回答不同的问题：经典数据怎样相等、非横截方向如何保留、哪些量子变量可以消去、为什么逐图算对仍不确定全局态。

## 从端点变分看出交的符号（§§2、7、12）

在复数域、上同调分次下，作者取闭系统 $\iota_Q\omega=\delta S$；有边界则 $\iota_Q\omega=\delta S+\pi^*\alpha^\partial$，$\omega^\partial=\delta\alpha^\partial$ 的次数为 0，bulk BV 形式为 $-1$。$Q^2=(Q^\partial)^2=0$，$Q$ 与边界 $Q^\partial$ 由限制映射联系。别把这里的奇 BV 形式直接当作通常实 Lorentzian CPS 的偶辛形式。

最小例子是 $I=[0,1]$、$B=T^*U$（$\dim_\mathbb C U=n$），$\alpha_B=p_i dx^i$，$S_I=-\int p_i\dot x^i dt$。直接变分给 $\int(\dot p_i\delta x^i-\dot x^i\delta p_i)dt-[p_i\delta x^i]_0^1$；我独立作了分部积分核对符号。故边界一形式取终端减始端。若两端限制在 $L_i=\operatorname{graph}(df_i)$，改进作用量是 $S_I+f_1(x(1))-f_0(x(0))$。内点方程是常值路径，于是剩下的函数是 **$W=f_1-f_0$**。若改用两侧各自的外法向定义边界动量，应先把一侧方向反过来再写这个差。

一般的 reduced boundary datum 是到同一个 0 移位辛叠 $B$ 的 Lagrange 映射 $r_i:L_i\to B$，不要求它们都是嵌入。在匹配点，导出交 $Z=L_0\times^R_B L_1$ 的切复形为
$$
T_Z=\operatorname{Fib}\big(T_{L_0}\oplus T_{L_1}\xrightarrow{dr_0-dr_1}T_B\big),\qquad \operatorname{Fib}=\operatorname{Cone}[-1].
$$
在区间例子令 $V=T_bB,V_i=T_bL_i$。线性算子 $v\mapsto\dot v\,dt$ 的核是两端都允许的常向量 $V_0\cap V_1$；方程 $\dot v=u$ 可解当且仅当 $\int u\,dt\in V_0+V_1$，所以余核为 $V/(V_0+V_1)$。前者是可以移动的方向，后者是不能吸收的边界失配。对于光滑正合图，解消第一个图的理想 $(p_i-\partial_i f_0)$ 再代第二图，得到
$$
\mathcal O_Z\simeq(\mathcal O_U[\xi_1,\ldots,\xi_n],Q\xi_i=\partial_iW),\qquad |\xi_i|=-1,\quad \{x^i,\xi_j\}=\delta^i_j .
$$
也就是 $\mathrm{dCrit}(W)$。临界点切复形为 $[T_U\xrightarrow{\mathrm{Hess}W}T_U^*]_{0,1}$；两项自然配对。作为小检验，取两变量、秩一 Hessian 的图，Sage 给匹配矩阵核、余核各一维。相应余切复形的行列式是 $(\det T_U)^{-1}\det T_U^*=K_U^2$；图上可取平方根 $K_U$。这是局部 orientation，不是全局平凡化的承诺。

## 不只是形式类比：在 Tyurin 并上拼出什么对象（§§3–5）

令 $\mathfrak M_X=\mathrm{Map}(X,\mathrm{Perf})$ 参数化局部可由有界向量丛复形表示的对象。对投影光滑三维簇 $X$ 和光滑反典范除子 $D$，固定 adjunction 平凡化 $K_D\simeq\mathcal O_D$，于是 $\mathfrak M_D$ 是 0 移位辛的。给定 $E$，记 $A=R\Gamma(X,E^\vee\otimes^L E)$，则 $T_{\mathfrak M_X,E}=A[1]$。把除子正合列张量 $E^\vee\otimes^L E$，取导出截面，得到限制导数之纤维
$$
T_{r,E}=R\Gamma(X,E^\vee\otimes^L E\otimes K_X)[1]
\simeq A^\vee[-2]=L_{\mathfrak M_X,E}[-1].
$$
第一步用 $\mathcal O(-D)=K_X$，第二步用三维 Serre 对偶与迹配对。这说明相对非退化；各向同性同伦及其闭性来自引用的移位辛几何定理，不能单从维数读出。闭 CY 三重簇上，迹将 $A\otimes A$ 配到 $\mathbb C[-3]$，两输入移位后便有 $-1$ 次配对。§3 用 holomorphic Chern–Simons 的 $\bar\partial a+[a,a]/2=0$ 示范；在去迹、固定行列式的两项稳定形变问题，$\mathrm{Ext}^1$ 与 $\mathrm{Ext}^2$ 互为对偶。循环极小模型中的势 $\sum_{k\ge2}\langle a,\ell_k(a^k)\rangle/(k+1)!$ 经微分，$k+1$ 个循环项合为 Maurer–Cartan 方程。这一势是形式的，讨论 Milnor 纤维时还需解析临界图。

设两侧 $X_0,X_1$ 沿同一 $D$ 成横截并 $Y_0$，边界体积形式相容。定理 5.3 是 $\mathfrak M_{Y_0}\simeq\mathfrak M_{X_0}\times^R_{\mathfrak M_D}\mathfrak M_{X_1}$：一个点不仅有两个复形，还有其在 $D$ 上**导出限制的等价**。理由不是对几何并机械地应用 Map；这个并并非一般导出叠的同伦推出。作者局部将坐标环写成沿边界商环的 Milnor 拉回方块，用完美复形下降，再对基底族下降。与上述 Lagrange 限制合用，这才赋予 Tyurin 型 $\mathfrak M_{Y_0}$ 全局 $-1$ 移位辛结构。

## 接缝可以有自由度而对计数贡献零（§§5.3–6）

度零数的是 $\mathrm{Hilb}^n_{\rm perf}(Y_0)$：零维子概形的结构层须完美。双交处局部模型 $R=\mathbb C[x,y,z,w]/(xy)$。$R/(y)$ 有交替乘 $x,y$ 的周期二自由解消，因此对 $M=R/I$，$\mathrm{Tor}_{2j}^R(M,R/(y))=\ker(x:M\to M)/yM$（$j\ge1$）。若 $I$ 是有限余长单项式理想，最大的非零 $x^a$ 属于核但不是 $y$ 的倍数，故不能完美。局部环面不动点恰是这些单项式理想；Behrend 函数不变，非平凡环面轨道的 Euler 特征为零。只剩离开 $D$ 的部分贡献，但这**不是**说 $D$ 上没有完美对象。例如长度二的切向 $[a:b:c:d]$ 若 $ab\ne0$ 就是完美的，这一族为 $\mathbb C^*\times\mathbb A^2$。Sage 在基 $1,x,x^2,y$ 的单项式商上给上述偶次 Tor 维数 1；长度二取 $x=N,y=2N$ 同为非零幂零块时该维数为 0。这是机制的例子，不是用有限例子验证下降定理。

按支集分解并用不交并上 Behrend 权的乘法性，接上光滑开集的点 Hilbert 级数，得
$$
\sum_n\chi_c(\mathrm{Hilb}^n_{\rm perf}(Y_0),\nu_n)q^n=M(-q)^{\chi(X_0)+\chi(X_1)-2\chi(D)},\qquad M(q)=\prod_{k\ge1}(1-q^k)^{-k} .
$$
半稳定平滑中 $xy=t$ 在接缝的 Milnor 纤维同伦于圆，Euler 特征也为零，故 CY 平滑纤维的度零 DT 数与此相同。不是非紧完美 Hilbert 概形上虚循环的简单形变不变性。五次三重簇退化例为四次三重簇 $Q$ 与沿亏格 51 曲线爆破的 $\mathbb P^3$，公共曲面为 K3。用 Chern 类在 Sage 重算 $\chi(Q)=-56,\ \chi(D)=24$，指数 $-56+4-100-48=-200$，首个 $q$ 系数为 $200$，符合 $\mathrm{DT}_1=-\chi$。

曲线不能照抄上述“边界给零”。§6 取光滑环面四维全空间到 $\mathbb A^1$ 的双分支退化，并对不动点及紧不变曲线的轨道闭包要求相对 proper（条件 P）。完美的环面不动子概形在接缝两边须以**同一个**曲面零维理想直穿；这种不动点能提升，虚切特征标因基变换不变。若共同限制为 $\xi$，去迹 Mayer–Vietoris 三角形给 $V=V_0+V_1-[T_\xi\mathrm{Hilb}(D)]$，结构层的正合列给 $\chi=\chi_0+\chi_1-\ell(\xi)$。于是 (6.5) 按 $\xi$ 求和，每项是两侧 normal-to-$D$ 配分函数的乘积，乘以 **$q^{-\ell(\xi)} e_T(T_\xi\mathrm{Hilb}(D))$**，不是把两侧的边界权再各乘一次。resolved conifold 的零截面给满足 P 的例子。论文没有给无环面的一般非零曲线类公式。

## 量子拼接：一个确实可算的推前（§§7–13）

临界图的 DT 层是取向后的消失循环；其茎的 Euler 特征为 $(-1)^n[1-\chi(F_{W,p})]$。局域 BV 函数本身并不等于这层。对 $K_U$ 值的多向量，用顶形式收缩把 $Q+\hbar\Delta$ 变成 $(\Omega_U^\bullet[[\hbar]],\,dW\wedge+\hbar d)[n]$。也可从 Weyl 模得到它：$[p_i,x^j]=\hbar\delta_i^j$，右模作用为 $a\cdot p_i=(\partial_i f_0)a-\hbar\partial_i a$，左模用可交换的 $p_i-\partial_i f_1$ 解消。张量后恰剩 $-(\hbar\partial_i+\partial_i W)$；统一的负号由解消分次换号移掉，二次微分为零源于 Hessian 对称。§9 用已有的 Gunningham–Safronov 比较定理联系光滑全纯 Lagrange 子流形的典范模配对与带 monodromy 的 DT 层，不是从局部秩推出全局层等价。

在孤立临界点先作形式和 $\hbar$-进完备，再逆转 $\hbar$。模 $\hbar$ 微分是梯度正则序列的 Koszul 微分，只在顶次留下 Jacobian 代数；逐阶提升给移位后零次的自由模，其秩是 Milnor 数。$W=x^{m+1}/(m+1)$ 时，$D(x^k)=(x^{k+m}+\hbar kx^{k-1})dx$，所以 $dx,\ldots,x^{m-1}dx$ 是基；不能把量子商模当作可任意乘 $x$ 的商环。Milnor 纤维的 $m+1$ 个点给同一权重 $m$。非孤立时不能用这个秩代替整层。

若辅助块 $H_{yy}$ 非退化，先解 $\partial_y W(x,c(x))=0$，得 $Dc=-H_{yy}^{-1}H_{yx}$ 和 $\mathrm{Hess}\,W_{\rm eff}=H_{xx}-H_{xy}H_{yy}^{-1}H_{yx}$。局部带参数 Morse 分裂使 $W=V(x)+z^THz/2$，$H$ 为常数非退化对称阵。文中 $x^4/4+(y-x^2)^2/2$ 消去 $y$ 后是 $x^4/4$；Sage 对消元前的梯度理想算得商维数同为 3。但**直接代临界值只算对势，不一定算对积分密度**。固定 $dz^1\wedge\cdots\wedge dz^r$ 的序，用 (11.1)
$$
E_H(a)=\left.\exp\!\left[-\frac{\hbar}{2}(H^{-1})_{ab}\partial_a\partial_b\right]a\right|_{z=0},\qquad E_H(1)=1 .
$$
只对辅助最高次形式的系数作 $E_H$，其余送零。负号由 $D=+dW\wedge+\hbar d$ 决定：与 $z_a$ 交换一次便得 $E_H((Hz)_a u+\hbar\partial_a u)=0$，正是推前与微分相容所需的“分部积分”。模 $\hbar$ 辅助 Koszul 复形只剩常系数顶形式，完备提升给拟同构，**不要求**剩余 $V$ 的临界点孤立。分块对角时两个常系数算子可交换，只有调换顶形式次序产生 Koszul 符号。Mathematica 用 $H=\left(\begin{smallmatrix}2&1\\1&3\end{smallmatrix}\right)$ 及混合多项式核对两方向分部积分，$E_H(z_1^2)=-3\hbar/5$；对角分块两种消元顺序差为零。此归一化抹去了普通高斯的行列式与轮廓选择；保留 $\hbar$ 联络时二次块还有 $(-1)^r$ 的 monodromy，不能把形式推前直接当一个引力量子测度。

## 相同局部态，为何缝不出同一个全局态（§§14–16）

即使两侧都是零截面，边界模仍可张量平坦线丛；配对留下的是 $E_0^\vee\otimes E_1$。作者取 $Y=\mathbb C^*\times\mathbb C^2,\ W=0$，在 $\mathbb C((\hbar))$ 上令 $D_\lambda=\hbar(d+\lambda\,dx/x\wedge)$。局部选 $\log x$ 即与 $\hbar d$ 等价。全局在 Laurent 模 $x^k$ 上，$\{D_\lambda,\iota_{x\partial_x}\}=\hbar(k+\lambda)$；对 $\lambda\notin\mathbb Z$ 各个权都可逆，逐权给出收缩同伦。$\lambda=0$ 却留下常数和 $dx/x$，经 $[3]$ 移位落在 $-3,-2$ 次。$\lambda=1/3$ 的 holonomy 有三阶，不可能来自改变 DT 平方根的二阶符号。这一例可以检验拼接处方：两种选择的 Euler 特征甚至相同，但态的上同调不同。

给区域量子化最实际的次序是：先从两侧的辛势读出图和符号，保留匹配算子的核与余核；只对非退化的块做带定向的推前；最后检查两侧模的**相对** holonomy。作者实际证明的是上述几何交、指定退化的等变计数和有限维量子推前。命题 15.2 若要用于某个场论，还需把其正则化的边界代数及左右态模全局认成典范量子化模，把其实际 gluing map 认成导出张量积，并控制支集、half-form、极化及相容下降。一个无异常 QME 或相等的一环行列式不能替代这些条件；本文也没有构造 AdS 引力的这套识别。

[arXiv 原文](https://arxiv.org/abs/2612.00032v1) · [当日总览](2026_12_02_overview.md)
