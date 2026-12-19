---
paper id: 2611.36243v1
title: "Edge modes and Hadamard states for quantum electromagnetism"
authors:
  - "Christopher J. Fewster"
  - "Daan W. Janssen"
  - "Kasia Rejzner"
publication date: 2026-11-26T15:26:09Z
abstract: |-
  作者在可扩张到超静态时间管的有限 Cauchy diamond 上，为包含角点敏感观测量的 Maxwell Weyl 代数构造准自由态。无限维边缘零模在内部贡献光滑核，但改变其协方差可以改变 GNS 表示的准等价类；另给出了仅要求保留远离边界观测量的环境 dressing 构造。
comments: "71 pages, 2 figures"
url: https://arxiv.org/abs/2611.36243v1
summary: "给区域 Maxwell 量子拼接提供一个可逐项比较的例子：角点辛对存在、体内态是 Hadamard、两侧的表示能否兼容，是三个不同的问题。"
tags: []
---

**结论。** 对能嵌进超静态时间管的有限 Cauchy diamond，作者在**包含角点观测量**的 Weyl 代数上构造准自由态；Hadamard 条件只检验其在开内部的局域二点函数。无限维边缘零模既没有从 CCR 中删掉，也没有被强行当作正频振子。它们在内部只改光滑项，却能改变全半局域代数的 GNS 表示。对区域拼接，最值得读的是 §3.1、§4.2、§5 与 §6：局域奇性相同，不足以选定接口量子化。

## 哪些规范方向在区域上仍是零方向？

沿用原文 $(+,-,\ldots,-)$、$F=dA$、无外源 $d^*dA=0$；$\Sigma$ 为有角点 $S=\partial\Sigma=\angle D$ 的紧致正规 Cauchy 面，$t$ 表示 pullback，$n$ 表示带相应法向的 normal trace；空间度规正定。§2 允许去掉某些 diamond 尖端，所用内部须在管的开内部因果凸。按 (3.2)–(3.5)，取 $a=t_\Sigma A$, $E=-n_\Sigma F$，则

$$
\sigma_\Sigma((a_1,E_1),(a_2,E_2))=\langle a_1,E_2\rangle_\Sigma-\langle a_2,E_1\rangle_\Sigma,
\quad d^*_\Sigma E_i=0.
$$

取第一个向量为 $(d\lambda,0)$，空间分部积分给 $\sigma_\Sigma=\langle\lambda,d^*_\Sigma E_2\rangle+\int_S\lambda n_SE_2=\int_S\lambda n_SE_2$。这里只能把零角点迹的 $\lambda$ 一律商掉；常值代表的冗余另由 $d\lambda=0$ 与 Gauss 总通量条件处理。作者的 $\mathcal G(D)=d\{\lambda:t_S\lambda=0\}$；Prop. 3.1 把 $\mathrm{Sol}(D)/\mathcal G(D)$ 辛同构到 $(\Omega^1(\Sigma)/d\Omega^0_{t=0}(\Sigma))\oplus\ker d_\Sigma^*$。初值满射依赖文中引用的 Cauchy lens 定理；非退化性来自 $\ker d^*\perp d\Omega^0_{t=0}$ 的正交分解。若取 CPS 约定 $\Omega(X_\lambda,\delta)=\delta H_\lambda$，这就是 $H_\lambda=\int_S\lambda n_SE$（固定 $\lambda$）；若交换插槽则反号。在相邻区域共用接口时，两侧外法向相反，共同规范参数的动量映射对应两侧外向通量之和，应匹配到零；这一步是从公式得到的经典翻译，不是本文给出的量子拼接定理。

§3.2 量子化的是整个解空间：$W(A)W(B)=e^{-i\sigma(A,B)/2}W(A+B)$。局域子代数只取 $W(-G^{\rm PJ}f)$，$f$ 为紧支撑在内部的余闭 1-form。$G^{\rm PJ}=G^- -G^+$，原文 $G^\pm$ 按支撑 $J^\pm$ 标记。用 $\langle f,A\rangle=-\sigma(G^{\rm PJ}f,A)$ 得局域观测量对小规范退化，也不直接检测 $d\lambda$ 的角点迹。Hadamard 定义 3.4 要求局域二点分布可用 1-form 波算子的双解延拓，有正确的因果反对称部，且波前集满足未来—过去的 null bicharacteristic 配对；不是对任意角点 smearings 要求同一个波前条件。

## DEM 条件留下零频自由粒子，而不只是 PMC 振子

管为 $\mathbb R\times\Sigma$，$g=dt^2-g_\Sigma$。DEM 固定壁上的 $A_0=A(\partial_t)$ 为零，并令 $n_S d_\Sigma a(t)=0$，**不**要求 $n_SE=0$；允许的 gauge 参数在整条壁上为零。先选 Lorenz gauge $d^*A=0$，闭连通分支上还去掉 $A_0$ 的 Dirichlet harmonic 标量（4.8）；Prop. 4.1 再选到 $A_0=0$、$d^*a=0$ 的唯一 1-form 代表。空间 Hodge–Helmholtz 拆 $a=A^{\rm t}+d\alpha$（上标 t 是 tangential，不是时间），$A^{\rm t}$ 余闭且 normal trace 为零，$\Delta_\Sigma\alpha=0$。$d^*d$ 对 exact 部为零，对 transverse PMC 部给非负自伴 $K_{\rm t}$：

$$
A^{\rm t}(t)=\cos(t\sqrt{K_{\rm t}})A^{\rm t}(0)+t\operatorname{sinc}(t\sqrt{K_{\rm t}})E^{\rm t}(0),\qquad
\alpha(t)=\alpha(0)+t\dot\alpha(0)
$$

（对 $\alpha$ 固定逐分支常数；这里 $E=\dot a$）。边缘的无限维核来自调和 Dirichlet 延拓，不是 $K_{\rm t}$ 的有限维 Neumann harmonic 核。附录 A 给 Poisson 问题、迹与去核条件；B 用 $a\mapsto A^{\rm t}\oplus\alpha$ 拆波算子为 Dirichlet 标量 $K_0$、PMC $K_{\rm t}$ 和标量 $K_\Phi$。$K_\Phi$ 按 Dirichlet 数据的调和投影 $p_\partial$ 分离零频，非调和部分用 $\Delta_\Sigma\alpha$ 的 Dirichlet 波来解。于是每段传播核（4.23–26）为 $(s-t)\operatorname{sinc}((s-t)\sqrt K)$，核空间上就是 $s-t$；附录 C 的闭二次型、紧 resolvent（$K_0,K_{\rm t}$）及域正则性负责使谱公式成为初值解。把整个 DEM 空间都当作有紧 resolvent 的 PMC 算子，会漏掉边缘核。

## 选择协方差，不改变角点辛配对

定义 4.2 对 gauge-fixed **波解**先取 $\tilde w_\Box=\tilde w_{\rm t}+\tilde w_Z+\tilde w_\Phi-\tilde w_0$。$K_{j,c}=K_j+cp_j$，$p_j$ 投到有限维核，$c>0$；时间标量块有负号，不能在一般波解上宣称正性。$\gamma=\Delta_\Sigma\alpha$ 的块以 $K_{0,c}^{-3/4}\dot\gamma-iK_{0,c}^{-1/4}\gamma$ 构成，时间块为 $K_{0,c}^{1/4}A_0+iK_{0,c}^{-1/4}\dot A_0$。附录 D 用 Lorenz 条件 $\gamma=-\dot A_0$ 和 $\dot\gamma=K_0 A_0$；去掉 $A_0$ 的核后两组合相同，正负块相消。若剩余范数为零，则横向数据及调和边缘数据都为零；由 Dirichlet Poisson 唯一性反推 $\dot\alpha=A_0$，所以剩的恰为零壁迹纯规范。

为看清初值正性，任意 diamond 解在 $\Sigma$ 写 $a=A^{\rm t}+d\alpha$, $E=E^{\rm t}+d\varepsilon$，$\varepsilon$ 调和，选 $\alpha_h=p_\partial\alpha$（同 Dirichlet 迹、逐连通分支去相应常数，差值是小规范）。定义按原文 Green 公式 (4.67) 的

$$
u=K_{{\rm t},c}^{1/4}A^{\rm t},\quad v=K_{{\rm t},c}^{-1/4}E^{\rm t},\qquad q=n_S d\alpha_h,\quad p=t_S\varepsilon.
$$

这里 $q$ 是 $A$ 的 Dirichlet 数据经 Dirichlet-to-Neumann 映射后的坐标，$p$ 是 $E$ 的调和势的迹，**不是**说电通量变成了 $q$。若写 $Q=t_S\alpha_h$、$P=n_SE$，共同的自伴 DtN 映射 $\mathcal N$（均值约束下）给 $q=\mathcal NQ$, $P=\mathcal Np$，故 $\langle q_1,p_2\rangle=\langle Q_1,P_2\rangle$。$K$ 的正负分数次幂互消；对两个调和梯度用 Green 恒等式，得到

$$
\sigma=(\langle u_1,v_2\rangle-\langle u_2,v_1\rangle)+(\langle q_1,p_2\rangle-\langle q_2,p_1\rangle),\qquad
2\mu=\|u\|^2+\|v\|^2+b^2\|q\|^2+b^{-2}\|p\|^2.
$$

内积对第一个槽反线性。$w=\mu+i\sigma/2$ 是由 $(u+iv,bq+ib^{-1}p)/\sqrt2$ 诱导的内积，故 $|\sigma|^2\le4\mu_1\mu_2$；$b>0$ 改变方差不改反对称部。两块 $K_{\rm t}$ 的分数次幂只作为初值范数，不要求任意 diamond 初值满足完整的 PMC 波兼容条件；附录 A 的二次型域包含所需的光滑横向初值。这样 §4.2 不是把 $\mathcal A(D)$ 硬嵌入管代数：管的 DEM 解限制到同一 Cauchy 面保辛，Weyl 嵌入方向是 $\mathcal A(\overline M)\hookrightarrow\mathcal A(D)$。上式把管态的初值范数**延伸**到更大的 diamond 相空间；对内局域 smearing，管传播子由因果凸性与局部唯一性给同一限制，故延伸不改局域奇性。

## 为什么无限个零模也可以不带来 UV 奇性？

在 §4.1.3 和附录 D 中，先由 $G^{\rm PJ}$ 把测试 1-form 送到波解。对 $h(t) f(x)$，正频部分在谱参数 $\xi=\sqrt{K}$ 读到 $\widehat h(\xi)$，而边缘初值只读 $\widehat h(0),\widehat h'(0)$（$s-t$ 核的两个时间矩）。边缘算子 $u_Z$ 取这些系数乘 $n_Sdp_\partial\phi$ 或 $t_Sp_\partial\phi$，其中 $d\phi$ 是 $f$ 的纵向分量。D.52–61 用 $\Delta\phi=d^*f$ 与 $n_S f=0$（内部支撑）将法向迹估计成 Dirichlet Poisson 解的 $H^2$ 范数，得 $\|n_Sdp_\partial\phi\|\lesssim\|f\|_{H^1}$；切向迹用 Neumann Poisson 问题积分分部，得 $\|t_Sp_\partial\phi\|\lesssim\|f\|_{L^2}$。加测试相位 $e^{i(\omega t+k\cdot x)}$ 后，Schwartz 衰减压过空间 Sobolev 范数的多项式增长，在 $|k|/|\omega|$ 有界的锥上任意阶快降，故波前只能在 $\omega=0$。另一方面 $u_Z\circ\Box=0$，波前只能特征；超静态内部不存在非零 null 共向量同时有 $\omega=0$。所以 $u_Z$ 的波前为空，配对所得 $w_Z$ 在内部光滑。这个论证**不是**“零频故必光滑”，空间椭圆性和边界迹估计都不可省。

传播模则利用 $\widehat h(\omega+\sqrt K)$ 的单侧快速衰减和正谱隙得到能量符号限制。由 $w_\Box-w_\Box^{\rm T}=-i\langle f,G^{\rm PJ}h\rangle$ 及正负频波前锥不交，进一步把波前限制到 $G^{\rm PJ}$ 的波前；限制到因果凸内部时只保留正常的 null 传播关系。因此 Thm. 3.5 的态在内部 Hadamard，并未要求沿反射壁或角点的二点分布服从无边界波前条件。

## 表示与 dressing 对拼接提出的两个额外条件

Prop. 5.4 用 Araki–Yamagami 准等价判据：先比较实协方差诱导的拓扑，再在共同 Hilbert 完备化检查协方差平方根之差是否 Hilbert–Schmidt。固定正数 $(b,c)$ 的拓扑等价。边缘单块矩阵在共同完备化的归一化因子之外为 $M_b=\begin{pmatrix}b^2&i\\-i&b^{-2}\end{pmatrix}$，满足 $M_b^2=(b^2+b^{-2})M_b$，故 $\sqrt{M_b}=M_b/\sqrt{b^2+b^{-2}}$。不同 $b$ 的差为非零的固定矩阵张量边界 Hilbert 空间的恒等算子；有正维角点时，平方可和范数随截断模数线性发散。$c$ 只改有限维 transverse 核，不能改变准等价类。**同一经典辛空间、同一内部 Hadamard 类，不蕴含同一个全代数表示。** 这也不等于每对态在局域代数已不准等价。

§6 的另一个问题是把区域代数嵌入无边界环境并保持局域生成元。一般全内部的保持性未证；Prop. 6.5 的例子 $\mathbb R\times T^3$ 将 $T^2\times[0,1/2]$ 两端压平一小段，在补区域 Neumann 延拓 $E'$，法向通量匹配用各侧外法向下的 $n_{S'}E'=-n_SE$；可解性由总通量为零保证。记压平映射为 $z\mapsto f(z)$：$A_z$ 拉回带因子 $f'$，横向 $A$ 乘截止；$E_{x,y}$ 带 $f'$，$E_z$ 不带。这样 $\partial_x\widetilde E_x+\partial_y\widetilde E_y+\partial_z\widetilde E_z=f'(\mathrm{div}E)\circ f$，而 $\langle\widetilde A,\widetilde E\rangle$ 的非零被积项都带正确的换元 Jacobian。零迹的 $d\lambda$ 延为全空间 exact 形式，故 descend 到商，再施 Weyl 函子。该嵌入只在远离接口的内缩 $U_\delta$ 上保证局域保持性和拉回 Hadamard；$\delta\to0$ 的极限没有构造出来。实际应用宜分别检验：经典电通量的对角约化、两边所选表示的兼容、以及 dressing 是否在所需区域保持局域观测量。

Verified: xAct 对未施 Gauss 约束的协变散度乘积法则给零剩余；结合 Stokes 手推角点配对和 DtN 换元。Mathematica 在 $K$ 的单一正特征值与零特征值上重算演化、核对 $bq+ip/b$ 的辛反对称部及矩阵的秩一恒等式；PDF 第 19 页核对协方差各幂、符号。Assumptions: 实 Maxwell 解、固定度规与角点规范参数，圆滑紧空间截面、原文时间管/因果凸条件，$b,c>0$。Not verified: Sobolev/波前集定理与 Araki–Yamagami 判据沿原文重构，并未另证一般化；没有边界 collar 消失极限，也没有引力或 AdS 的推广。
