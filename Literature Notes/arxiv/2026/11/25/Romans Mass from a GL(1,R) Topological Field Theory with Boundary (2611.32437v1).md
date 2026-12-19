---
paper id: 2611.32437v1
title: 'Romans Mass from a $\mathrm{GL}(1,\mathbb{R})$ Topological Field Theory with Boundary'
authors:
  - Euihun Joung
  - J. A. Rosabal
publication date: 2026-11-24T11:35:54
abstract: |-
  An eleven-dimensional topological theory with boundary produces the dilaton and form-field sector of massive type IIA. Its bulk fields are field-strength-degree forms, including a zero-form for the Romans mass. A quadratic boundary term implements duality conditions and breaks GL(1,R) to O(1); the dilaton and potentials arise as boundary modes. The authors derive the reduced Romans action, discuss its extra global mass variation, holonomies and brane constraints, and identify the quadratic Lie superalgebra underlying the bulk action.
comments: "42 pages, 3 figures"
url: https://arxiv.org/abs/2611.32437v1
summary: "可实际重建的 bulk Gauss law→边界 duality→edge action 例子；配对、twist 与 Lagrangian ideal 可移用到区域约化，而质量零模说明边界条件决定 ensemble。"
tags: []
---

# Romans mass as a boundary zero-mode

本文适合 koishi 的边界相空间工作，因为它不只说“超引力是 edge mode”：它给出一个有非退化配对的有限 graded algebra、相应的 11 维一阶作用量、决定边界 Lagrangian 条件的 quadratic term，以及将约束解成边界 potentials 的具体映射。另一个直接用途是研究 **耦合常数何时成为需变分的零模**：把 $m$ 留作场的积分常数，与在外边界固定 $m$，得到不同的全局变分问题。

依据 [arXiv v1 版本页](https://arxiv.org/abs/2611.32437v1) 与[官方 TeX](https://arxiv.org/src/2611.32437v1)，阅读覆盖 §§2–7、附录 A。源文件题名比官方摘要页多了 “Massive Type IIA Forms and the”，这里用官方条目题名。公式直接按 TeX 核读，以下以章节定位，未提供未经核实的 PDF 页码。笔记重建的是 **固定度规上的 bosonic dilaton/form sector**，不是含 Einstein 方程、费米子与完整 brane world-volume 的超引力构造。

## 1. 从 field-strength-degree forms 开始（§2）

取定向 $M_{11}$，$\partial M_{11}=M_{10}$，Stokes 约定为 $\int_{M_{11}}d\alpha=\int_{M_{10}}\alpha$。场为

$$
A_p,\qquad p\in\{0,1,2,3,4,6,7,8,9,10\}.
$$

它们是与 IIA field strengths 同次数的形式，**不是** $p$-form potentials；尤其 $A_0$ 是零形式而非一开始固定的质量。$A_1$ 是 $\mathrm{GL}(1,\mathbb R)$ connection。以下省略时空 wedge，$2\kappa_{10}^2=1$。

$$
DA_p=dA_p-w_pA_1A_p,
$$

$$
\begin{array}{c|rrrrrrrrrr}
p&0&1&2&3&4&6&7&8&9&10\\\hline
w_p&5/2&0&3/2&-1&1/2&-1/2&1&-3/2&0&-5/2
\end{array}
$$

群元 $\lambda=\sigma e^{\varepsilon_0/2}$，$\sigma=\pm1$，作用为 $A_1\mapsto A_1+d\varepsilon_0$、$A_p\mapsto e^{w_p\varepsilon_0}\sigma^{\eta_p}A_p$。偶次数场 $\eta_p=1$，奇次数场 $\eta_p=0$；故偶形式变号、NSNS 形式不变。负群元不能通过半整数权直接写成未经定义的实幂：先区分正模和 sign，再用此处整数 $2w_p$ 写成 $\lambda^{2w_p}$。

bulk action 的中性条件是

$$
w_p+w_{10-p}=0,\qquad w_{2k}=w_{2k-2}+w_3.
$$

取 $w_3=-1$ 后，六个 RR 权依次相差 $-1$，首尾相反，故唯一得到 $(5/2,3/2,1/2,-1/2,-3/2,-5/2)$。这些比值决定后面的 dilaton 耦合；整体归一化是 connection 的选择。

对称写法的 bulk action 为

$$
\begin{aligned}
S_{\rm TFT}=\frac i2\int_{M_{11}}\Big\{&2(A_1dA_9+A_9dA_1)+A_3DA_7+A_7DA_3\\
&+\sum_{k=0}^5(-1)^kA_{2k}(DA_{10-2k}-A_3A_{8-2k})\Big\},
\end{aligned}
$$

$A_{-2}=0$。每一项为 11-form，pair 是 $(A_p,A_{10-p})$；缺少次数 5，所以没有 self-paired field。这一点使 magnetic variables 能真正消去，而不是留下需额外加 duality 的 pseudo-action。

## 2. 边界项决定 duality，而不由 bulk 唯一决定动力学（§2.2）

Euclidean 10 维边界上 $*^2=(-1)^p$。作者先用复化场，bulk action 带 $i$，取

$$
S_b=\frac14\int_{M_{10}}\left(4A_1*A_1+A_9*A_9+A_3*A_3+A_7*A_7+\sum_{k=0}^5A_{2k}*A_{2k}\right).
$$

bulk variation 的 boundary one-form 是

$$
\Theta_\partial=\int_{M_{10}}\left[-i(A_1\delta A_9+A_9\delta A_1)
-\frac i2(A_3\delta A_7+A_7\delta A_3)
+\frac i2\sum_{k=0}^5(-1)^kA_{2k}\delta A_{10-2k}\right].
$$

加 $\delta S_b$，任意变分给

$$
*A_1=-\frac i2A_9,\qquad *A_3=-iA_7,\qquad
*A_{2k}=i(-1)^kA_{10-2k}.
$$

pair 的两个方程必须一致，而不是把两成员都设零。例如 scalar pair 的系数满足 $4\times1=2^2$；另外四对是 $1\times1=1^2$。这留下每对一个正比例，共五个，正的常数 rescaling 和背景 Weyl rescaling 除去两个，仍有三个物理耦合。**bulk 只固定配对和相互作用，不能独自固定这三个 IIA 动力学耦合。** 作者把它们选成 IIA 的值，并非从 topological bulk 推出 supersymmetry。

该边界项不保持 $A_p\to\lambda^{2w_p}A_p$ 的双曲 rescaling，只保留 $\lambda=\pm1$。连续 coset $\mathrm{GL}(1,\mathbb R)/\mathrm O(1)\cong\mathbb R^+$ 的边界模将成为 dilaton；高阶 form gauge parameters 将成为 potentials。边界上这些变换不是可任意 quotient 的 redundancy。另一方面，它们的 gauge-for-gauge 会成为 potentials 的普通 gauge redundancy，下面会具体看到。

## 3. 把 magnetic fields 消去：不能漏掉 exact boundary term（§3.1）

利用 graded Leibniz rule 将高次数场放在前面，$S_{\rm TFT}=S_{\rm BF}+S_\partial$，其中

$$
\begin{aligned}
S_{\rm BF}=i\int_{M_{11}}\Big[&2A_9dA_1+A_7DA_3-A_{10}DA_0
+A_8(DA_2-A_3A_0)\\
&-A_6(DA_4-A_3A_2)-\tfrac12A_3A_4A_4\Big],\\
S_\partial=-\frac i2\int_{M_{10}}\Big[&2A_1A_9+A_3A_7-A_0A_{10}+A_2A_8-A_4A_6\Big].
\end{aligned}
$$

这不是可随意扔掉的分部积分：之后的全部 kinetic terms 都来自 $S_\partial$。

$A_6,\ldots,A_{10}$ 在 bulk 中是 multipliers，强制

$$
dA_1=0,\quad DA_3=0,\quad DA_0=0,\quad
DA_2=A_3A_0,\quad DA_4=A_3A_2.
$$

在边界，它们由 duality 关系代数求得

$$
A_9=2i*A_1,\quad A_7=i*A_3,\quad
A_{10-2k}=-i(-1)^k*A_{2k}\quad(k=0,1,2).
$$

代回后 $S_b$ 每对相消，例如 $A_9*A_9=-4A_1*A_1$；但 $S_\partial$ 不为零，结果是

$$
S_{\rm red}=\int_{M_{10}}\left[2A_1*A_1+\frac12A_3*A_3+\frac12\sum_{k=0}^2A_{2k}*A_{2k}\right]
-\frac i2\int_{M_{11}}A_3A_4A_4.
$$

所以 “$S_b$ 在所选边界条件上为零” 不等于它没有作用，也不等于 stress tensor 为零。其变分选择了 metric-dependent duality 条件；消去 magnetic variables 后的动力学仍依赖度规。

## 4. 显式约束解和 Romans 作用量（§§3.2–4.1）

局部解 flat connection 为 $A_1=\mathcal V^{-1}d\mathcal V$、$\mathcal V>0$。写

$$
A_3=\mathcal V^{-1}H_3,\qquad
A_{2k}=\mathcal V^{(5-2k)/2}F_{2k}.
$$

由于 $D(\mathcal V^wF)=\mathcal V^wdF$，中性条件保证约束变成

$$
dH_3=0,\quad dF_0=0,\quad dF_2=H_3F_0,\quad dF_4=H_3F_2.
$$

局部取

$$
\begin{aligned}
H_3&=dB_2,&F_0&=m,\\
F_2&=dC_1+mB_2,&
F_4&=dC_3-H_3C_1+\frac m2B_2^2.
\end{aligned}
$$

验证最后一个 Bianchi 时，$d(-H_3C_1)=+H_3dC_1$，而 $d(B_2^2)=2H_3B_2$，故正好得到 $H_3F_2$。$m$ 是 $A_{10}$ 约束给出的常数，不是 $A_0$ 的 gauge parameter；零形式没有负一次 gauge parameter。

取 $\mathcal V=e^{\phi/2}$ 后

$$
A_1=\tfrac12d\phi,\quad A_3=e^{-\phi/2}H_3,
\quad A_{2k}=e^{(5-2k)\phi/4}F_{2k},
$$

于是 boundary kinetic terms 变为

$$
\frac12\int_{M_{10}}\left[d\phi*d\phi+e^{-\phi}H_3*H_3+
\sum_{k=0}^2e^{(5-2k)\phi/2}F_{2k}*F_{2k}\right].
$$

$k=0$ 项就是 $\frac12m^2e^{5\phi/2}$ potential。bulk 剩下的 cubic term 中 dilaton 权相消。因 $H_3^2=0$，$H_3F_4^2$ 中所有含 $C_1$ 的项都消失，故

$$
\begin{aligned}
H_3F_4^2
&=H_3\left[(dC_3)^2+mB_2^2dC_3+\frac{m^2}{4}B_2^4\right]\\
&=d\left[B_2(dC_3)^2+\frac m3B_2^3dC_3+\frac{m^2}{20}B_2^5\right].
\end{aligned}
$$

加上前面的 kinetic terms，就得到 Romans dilaton/form action 和 $-i/2$ 乘以上述 CS primitive 的边界积分。Mathematica 对将 $B_2$、$dC_3$ 视为交换偶形式后的多项式导数给零残差；奇形式 $H_3^2=0$ 来自 graded 外代数，不是另设动力学假设。

不能先把全部 magnetic Bianchi 都解成 $F=d_HC+me^{B_2}$（$d_H=d-H_3\wedge$）再消去：那会让 $A_0A_8-A_2A_6+A_4^2/2$ 的纯 $m$ 项按

$$
\frac1{0!4!}-\frac1{1!3!}+\frac1{2\,2!2!}=0
$$

抵消，丢掉正确 electric action 的 $B_2^5$ 项。这里约束、场方程和消去的先后顺序决定 off-shell action；上述系数抵消也已精确核对。

bulk gauge-for-gauge 给边界 Stückelberg redundancy

$$
\delta B_2=d\Lambda_1,\quad
\delta C_1=-m\Lambda_1,\quad
\delta C_3=-mB_2\Lambda_1,
$$

相差 exact terms 的表示等价。这使 $F_2,F_4$ 不变；普通 RR 变换还有 $\delta C_1=d\Lambda_0$、$\delta C_3=-H_3\Lambda_0+d\Lambda_2$。因而“bulk gauge 变物理 edge field”并不意味着得到的 potentials 没有自己的 gauge redundancy。

CS primitive 是局部公式。非平凡 flux 下 potentials 未必全局存在，应该保留 field-strength bulk integral，并要求它们能延伸到 filling。量子上 extension independence、flux quantization 尚未由本文构造完成。

## 5. 全套 Gauss laws 与质量零模的额外方程（§4.2、§4.4）

保留全部场时，除 electric Bianchi 外还有

$$
\begin{aligned}
dF_{2k}&=H_3F_{2k-2},\\
dH_7&=F_0F_8-F_2F_6+\tfrac12F_4^2,\\
2dF_9&=-H_3H_7-\tfrac52F_0F_{10}+\tfrac32F_2F_8-\tfrac12F_4F_6.
\end{aligned}
$$

配合 boundary relations

$$
*d\phi=-iF_9,\quad e^{-\phi}*H_3=-iH_7,\quad
 e^{(5-2k)\phi/2}*F_{2k}=i(-1)^kF_{10-2k},
$$

它们变成 reduced action 的方程。这是 democratic description；不要把所有 Bianchi 在 electric action 的构造阶段一起当作已施加。

特别地，变化 $A_0$ 给 **11-form** 方程 $DA_{10}=A_3A_8$。它拉回 10 维当然恒零，但 bulk 上不恒零。在 trivial holonomy、连通紧致定向 filling 的情形，Stokes 给

$$
\int_{M_{10}}F_{10}=\int_{M_{11}}H_3F_8.
$$

若 $B_2$ 也全局延伸，则反复用 Bianchi 得

$$
H_3F_8=d\left[B_2F_8-\frac12B_2^2F_6+
\frac16B_2^3F_4-\frac1{24}B_2^4F_2+\frac1{120}B_2^5F_0\right],
$$

故条件为 $\int_{M_{10}}(e^{-B_2}F)_{10}=0$，一个 Page combination 的积分约束。它不是无条件的局部 IIA 场方程。

可以直接核对其变分来源。固定 potentials 对 $m$ 求导，利用 duality，得到

$$
\frac1i\frac{\partial\mathcal L}{\partial m}
=F_{10}-B_2F_8+\frac12B_2^2F_6-\frac16B_2^3dC_3-\frac m{20}B_2^5.
$$

而展开 Page polyform 并代入 $F_2,F_4$，有

$$
\frac{\partial\mathcal L}{\partial m}
=i\left[(e^{-B_2}F)_{10}-\frac1{24}d(B_2^4C_1)\right].
$$

Mathematica 对这个多项式等式复算残差为零。只有当 $M_{10}$ 闭且 potentials 全局定义时，exact term 才能直接积分掉。非紧边界若在无穷远固定 $A_0$，则 $m$ 不参与变分，bulk 条件转而决定 asymptotic top-form flux。

对 $m\neq0$，共同 rescaling $\phi\to\phi+4\log\lambda_0$、$F_p\to\lambda_0^{-2w_p}F_p$ 的 on-shell identity 给 $m\,\partial S/\partial m=0$。因此在这些全局条件下额外条件自动成立；$m=0$ 时才可能真正排除通常 massless IIA 允许的 sector。改用 Dirichlet $A_0=0$，而不是对这对施加 twisted duality，可恢复固定质量为零的标准变分问题。

## 6. Holonomy、D8 跳跃与实际允许的 filling（§5）

全局 connection 数据是 flat 一形式 $A_1$ 加实线丛 $L$，后者由 $w_1(L)\in H^1(M_{11};\mathbb Z_2)$ 表示；sign holonomy 不能从 $\oint A_1$ 恢复。沿闭路

$$
\lambda_\gamma=\sigma_\gamma\exp\left(\frac12\oint_\gamma A_1\right),
\qquad W_p(\gamma)=\lambda_\gamma^{2w_p}.
$$

无源时 $DA_0=0$ 给 $(W_0-1)A_0=0$，$W_0=\lambda_\gamma^5$。非零质量因此不允许这个表示上的非平凡 holonomy。$A_3$ 的 transported flux 类似满足 $(W_3-1)\Phi_3=0$，但 $W_3=|\lambda|^{-2}$ 不看 sign：$(-1)^{F_L}$ 不反转 NSNS flux。

D8 源通过

$$
DA_0=J_1=\sum_jq_j\delta_{\mathcal Y_j},\qquad
S_{\rm D8}=i\sum_j\int_{\mathcal Y_j}q_jA_{10}
$$

加入。$q_j=\mathcal V^{5/2}n_j$，$Dq_j=0$，于是 $F_0$ 穿过 $\mathcal Y_j$ 跳 $n_j$。沿闭路积累有向总电荷 $N$ 后，再通过 sign gluing，单值性要求

$$
m_0=W_0(\gamma)(m_0+N),
\qquad W_0=\frac{m_0}{m_0+N}.
$$

分式要求分母非零；若 $m_0=0$，原方程直接给 $N=0$，不能将 $0/0$ 当作任意 holonomy 的公式。Mathematica 已复算该解及 $W_0=-1$ 时 $m_0=-N/2$。以 integral charge lattice 排除非平凡连续 rescaling 后，作者预期只剩 $W_0=\pm1$，分别要求 $N=0$ 或 $N=-2m_0$；这部分量子限制是有根据的预期，不是本文已构造的量子理论。

完整 D8 源不能仅随意加入 $J_1$：$D^2A_2=0$ 还要求 $A_3J_1=0$，否则必须一并加入由 world-volume flux 组织的高次源，满足 twisted-current conservation。作者明确未完成它们的全部 world-volume／anomaly 结构。

sign sheet $\mathcal Y^{O(1)}$ 的位置是 gluing frame 的规范选择，不是局域物理墙；若它在 codimension-two locus $\mathcal R$ 终止，绕 $\mathcal R$ 的 sign holonomy 才不可去除，边界上对应 R7-brane。正则 $A_1$ 时小环 $W_0=-1$，仍给 $N=-2m_0$。无 D8 则附近 $m=0$；有 D8 则其两侧质量可为 $-n/2,+n/2$。张力、core、fermionic consistency 不在本文结果内。

这对区域 sewing 的启发很具体：同一个边界局部作用量，并不保证两种 filling 允许同一组 flux/monodromy。边界环若在无缺陷的 bulk 中可缩，其 flat holonomy 必须平凡；换成有非平凡一圈的 filling，或允许 $\mathcal R$，可允许不同 sector。需要先说明允许的 filling 和 bundle extension，再讨论 sewing 的态空间。

## 7. 可计算的 algebra、twist 和 18 个边界 polarization（§6）

定义 generator $e_p$ 的次数为 $1-p$，故 RR generators 奇、四个 NSNS generators 偶，$\Psi=\sum A_pe_p$ 总次数为 1。采用

$$
[Ae,Bf]=(-1)^{|e||B|}AB[e,f].
$$

非零 brackets 是

$$
\begin{gathered}
[e_1,e_p]=-w_pe_p,\qquad [e_3,e_{2k}]=-e_{2k+2}\ (k=0,\ldots,4),\\
[e_0,e_8]=-e_7,\quad [e_2,e_6]=e_7,\quad [e_4,e_4]=-e_7,\\
[e_3,e_7]=\tfrac12e_9,\quad [e_0,e_{10}]=\tfrac54e_9,\quad
[e_2,e_8]=-\tfrac34e_9,\quad [e_4,e_6]=\tfrac14e_9.
\end{gathered}
$$

配对为

$$
\langle e_1,e_9\rangle=2,\quad \langle e_3,e_7\rangle=1,
\quad \langle e_{2k},e_{10-2k}\rangle=(-1)^{k+1},
$$

按 graded symmetry 补全。RR 上反对称，不能按普通对称 Gram matrix 填数。于是

$$
S_{\rm TFT}=\frac i2\int\langle\Psi,d\Psi\rangle+
\frac i6\int\langle\Psi,[\Psi,\Psi]\rangle,
\quad d\Psi+\tfrac12[\Psi,\Psi]=0.
$$

Sage 用有理数构造全部 structure constants，遍历 $10^3$ 个有序 basis triples：graded Jacobi 与 $\langle[x,y],z\rangle=\langle x,[y,z]\rangle$ 全部成立，Gram matrix rank 为 10。这验证的是此处给出的有限 superalgebra；不等于验证整套量子 AKSZ/BV 量子化。

$\mathfrak g=\mathfrak b\oplus V\oplus\mathfrak b^*$，$\mathfrak b=\langle e_1,e_3\rangle$，$V$ 是六个 RR generators，$\mathfrak b^*=\langle e_9,e_7\rangle$。$\mathfrak b$ 沿 $e_0\to e_2\to\cdots\to e_{10}$ 作用，配对不变性决定 RR–RR brackets。这是 quadratic double extension；最后一步 $[e_3,e_8]=-e_{10}$ 和 $[e_1,e_{10}]$ 只在 11 维最高 Gauss law 中显现，但不能在 bulk algebra 中删除。

更与约化相关的是

$$
\mathfrak a=\langle e_6,e_7,e_8,e_9,e_{10}\rangle.
$$

它同时 Lagrangian、abelian、ideal。故其场只线性出现，约束是 quotient $\mathfrak g/\mathfrak a$ 的 flatness；这解释 magnetic elimination 为何闭合。不是任意选“半数变量”都能有同样效果。

twist 为

$$
\mathcal Se_1=2e_9,\quad\mathcal Se_9=\tfrac12e_1,
\quad\mathcal Se_3=e_7,\quad\mathcal Se_7=e_3,
\quad\mathcal Se_{2k}=(-1)^{k+1}e_{10-2k}.
$$

它使 $S_b=\frac14\int\langle\Psi,*\mathcal S\Psi\rangle$，边界条件为 $*\mathcal S\Psi=-i\Psi$。$\mathcal S^2$ 在 NSNS 为 $+1$、RR 为 $-1$，与 Euclidean $*^2$ 相乘总为 $-1$；每对只选半数数据。Sage 已逐项核对这个平方。$\mathcal S$ **不是** Lie-algebra automorphism，例如 $\mathcal S[e_1,e_3]=e_7$，但 $[\mathcal Se_1,\mathcal Se_3]=0$；不能将其当作 preserving-bracket 的 sewing map。

另一类 topological 边界条件每对固定一成员，留下的五个 generators 必须组成 Lagrangian **subalgebra**。逐对选择有 $2^5=32$ 种 coordinate subspaces，Sage 枚举得到恰好 18 个闭合：含 $e_7$ 的 16 个，另两个为 $\langle e_1,e_3,e_6,e_8,e_{10}\rangle$、$\langle e_3,e_6,e_8,e_9,e_{10}\rangle$。唯一的 ideal 正是 $\mathfrak a$。这不是对所有非坐标 Lagrangian subalgebras 的分类。

sandwich 中两端可选 physical twist boundary 和 topological symmetry boundary：对 $(A_0,A_{10})$，固定 $A_0$ 是固定质量 ensemble，固定 $A_{10}$ 则使质量参与求和／变分。一个 pair 不能在同一边界同时施加完整 twist 和完整 Dirichlet 条件，否则过定；不同 pairs 可混合配置。

## 8. 换到 Lorentzian CPS 时应保留什么（附录 A、§7）

Lorentzian 上 $*^2=(-1)^{p+1}$，bulk 的 $i$ 换成 1，$S_b$ 整体变号；不是只把 duality 中的 $i$ 删除。关系变为

$$
*A_1=\tfrac12A_9,\quad *A_3=A_7,\quad
*A_{2k}=(-1)^{k+1}A_{10-2k},
$$

以 $\phi,H_3,F_{2k}$ 表示后，$S_{\rm red}$ 的 kinetic terms 均带标准 Lorentzian 系数 $-1/2$（保留相应 dilaton 因子），cubic term 为 $-\frac12\int A_3A_4^2$。Euclidean magnetic saddle 是 imaginary，而积分原先可沿实 contour；它不是“所有场均实且同时满足 Euclidean duality”的模型。

可移用到 koishi 当前构造的对象是 **$(\mathfrak g,\langle\ ,\ \rangle,\mathfrak a,\mathcal S)$ 及 $\Theta_\partial$**：它们分别控制 Gauss algebra、边界 symplectic 配对、可闭合的约化和物理 boundary polarization。本文没有给出有限区域 surface-charge algebra 或 gluing Hilbert-space theorem，不能把这个高维 bulk boundary construction 直接等同于已有 AdS 子区域的 edge extension。

独立复算覆盖：权链、CS descent、质量变分的 Page 等式、holonomy 代数、全部 finite graded Jacobi／配对不变性、twist 平方和 32 个坐标 polarization 枚举。其余 brane/global topology 论述按来源解释；未独立证明一般 filling 的 relative-cohomology existence theorem，也未计算 determinant 或量子测度。EH 动力学、费米子、$B_2X_8$ one-loop 项与 extension-independent quantum theory 仍缺失；作者明确把这些留给后续工作。
