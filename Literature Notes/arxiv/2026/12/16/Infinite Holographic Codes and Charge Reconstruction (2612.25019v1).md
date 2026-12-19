---
paper id: 2612.25019v1
title: Infinite Holographic Codes and Charge Reconstruction
authors:
  - Daniel Murphy
publication date: 2026-12-15T18:12:25Z
abstract: |-
  We study how bulk charge is encoded in boundary observable algebras in holographic quantum error-correcting codes, using established theory of symmetry sectors. A boundary observer who reconstructs a bulk region can measure its charge, but this measurement differs from measuring the total charge of the boundary region. We identify the algebraic relations that distinguish reconstructed bulk charge and explain how its representation dimensions appear in the associated sector structure. This description remains available for outer group actions, even when the center of the neutral boundary algebra no longer resolves regional charge. Neutral boundary operations balance charged contributions from the reconstructed bulk and the remaining boundary degrees of freedom, giving a relation analogous to Gauss's law. In Appendix C, we treat symmetries and charge reconstruction for unions of disjoint boundary regions.
comments: "26 pages + appendices"
url: https://arxiv.org/abs/2612.25019v1
summary: "外作用下楔区荷投影属于分别中性代数在联合中性代数中的相对交换子；拼接两区时，联合才可重构的逻辑因子和被内化的纯辅助因子给出不同的指数与互信息贡献。"
tags: []
---

# 两侧分别中性与拼接以后中性

设 $A$ 重构 $w=\mathrm{EW}(A)$，$Z$ 是边界区域代数 $F$ 内与整个楔区代数对易的部分。取有限群 $G$。在解码坐标中

$$
F=B(\mathcal H_w)\bar\otimes Z,\qquad
K=B(\mathcal H_w)^G\bar\otimes Z^G\ \subset\ M=(B(\mathcal H_w)\bar\otimes Z)^G.
$$

将两个量子比特分别给楔区和剩余系统，$\mathbb Z_2$ 的生成元取 $Z_{\rm P}\otimes Z_{\rm P}$，下标 P 表示 Pauli 矩阵。$X\otimes X\in M$ 保持总宇称，却交换 $(1\pm Z_{\rm P}\otimes1)/2$。若剩余比特是跨切口 Bell 对的一半，编码等距映射为 $V\psi=\psi\otimes\Phi_+$，则

$$
V^*(X\otimes X)V=X\langle\Phi_+|X\otimes1|\Phi_+\rangle=0,\qquad
V^*(X\otimes X)^2V=1.
$$

这个中性操作可以改变楔区荷，一次操作却没有任何非零的码内矩阵元。换成有逐元外作用的剩余因子，$M$ 连总荷的中心分块都没有了，仍有

$$
\boxed{K'\cap M=\bigoplus_{\pi\in S_w}\mathbb C p_\pi,\qquad p_\pi V=VP_\pi.}
$$

$P_\pi$ 测量楔区态的不可约表示类型。这里有两种不同的子代数选择：上式对易掉了楔区的全部中性操作；对两个分离区域，若只对易掉并区的中性剩余操作，联合才可解码的部分还留下**重数矩阵代数**，其中心才是荷投影代数。

[提交记录](https://arxiv.org/abs/2612.25019v1) · [v1 全文](https://arxiv.org/html/2612.25019v1) · [PDF](https://arxiv.org/pdf/2612.25019v1)。以下按 v1 HTML 的节、定理与式号。群的 Hilbert 空间表示均取真正的酉表示，不只给共轭作用；$\operatorname{Tr}$ 为通常迹，$\operatorname{tr}$ 为归一化矩阵迹。文末三能级拼接例为另作的计算。

## 从编码确定的区域支撑

[§§3.1–3.4，(3)–(9)](https://arxiv.org/html/2612.25019v1#S3.SS1)。在可数个有限维格点上指定单位向量 $\Omega_s$，将有限激发的线性包完备化，取 $\mathcal H_b=\bigotimes_s^{\Omega_s}\mathcal H_s$。于是 $\mathcal H_b=\mathcal H_w\otimes\mathcal H_{w^c}$，$\mathcal B_w=B(\mathcal H_w)\otimes1$。无限楔区仍为 I 型是所选表示的性质。态限于此表示中的正规态。

取等距编码 $V:\mathcal H_b\to\mathcal H$。重构是正规保幺单射 $*$-同态 $\iota_A:\mathcal B_w\to\mathcal O_A$，满足 $\iota_A(x)V=Vx$。设补区按同样方式重构 $\mathcal B_{w^c}$，两边界代数对易。令

$$
\mathcal Z_A=\iota_A(\mathcal B_w)'\cap\mathcal O_A,\qquad \alpha_A(y)=V^*yV.
$$

$I$ 型因子的正规表示是恒等表示的重数放大。在此坐标中，若 $y\in\mathcal O_A$ 的矩阵元为 $y_{ij}$，用楔区矩阵单位夹乘并求和得 $\sum_k e_{ki}y e_{jk}=1\otimes y_{ij}\in\mathcal Z_A$；再取有限矩阵截断的强极限，得到 $\mathcal O_A=\mathcal B_w\bar\otimes\mathcal Z_A$。对 $z\in\mathcal Z_A$，

$$
xV^*zV=V^*\iota_A(x)zV=V^*z\iota_A(x)V=V^*zVx.
$$

换用 $x'\in\mathcal B_{w^c}$ 和 $\iota_{A^c}$，由局域性同样成立。两套 bulk 代数生成 $B(\mathcal H_b)$，故 $V^*zV=\chi_A(z)1$，$\chi_A$ 是固定的正规态。于是

$$
\alpha_A(x\otimes z)=x\chi_A(z),\quad
\omega_\rho|_{\mathcal O_A}=\rho_w\otimes\chi_A,\quad
E_A=\iota_A\alpha_A:\ x\otimes z\longmapsto x\chi_A(z)\otimes1.
$$

$E_A$ 是双模的条件期望，却可能不忠实。开头的 $X\otimes X$ 也说明 $\alpha_A$ 一般不保乘法。下文计算指数的忠实条件期望另行指定。

给定 $U_gV=Vv_g$，$v_g=v_g^w\otimes v_g^{w^c}$，$\sigma_g=\operatorname{Ad}U_g$ 保持 $\mathcal O_A$。则 $\sigma_g\iota_A(v_g^{w*}xv_g^w)$ 也是 $x$ 的重构，未必等于原来的 $\iota_A(x)$。例如 $V\psi=\psi\otimes\xi$，$q=|\xi\rangle\langle\xi|$ 时，$x\otimes1$ 与 $x\otimes q+\gamma(x)\otimes(1-q)$ 给出同一码内作用，任取非平凡自同构 $\gamma$ 可改变支撑外的作用；群平均未必仍保乘法。

取区域投影

$$
p_A=[\overline{\mathcal O_A' V\mathcal H_b}].
$$

此子空间约化 $\mathcal O_A'$，故 $p_A\in\mathcal O_A$。若 $e\in\mathcal O_A$ 为投影且 $eV=V$，则 $ea'V=a'V$ 对所有 $a'\in\mathcal O_A'$ 成立，故 $p_A\leq e$。同理 $k\in\mathcal O_A$ 满足 $kV=0$ 即有 $kp_A=0$。又 $\iota_A(x)a'V=a'Vx$，对 $x^*$ 也成立，故 $[p_A,\iota_A(x)]=0$。于是

$$
\iota_A^{\rm s}(x)=\iota_A(x)p_A\in p_A\mathcal O_Ap_A
$$

以 $p_A$ 为单位，独立于延拓。$U_ga'V=(U_ga'U_g^*)Vv_g$ 保持该支撑，两种重构之差消灭 $V$，从而

$$
\sigma_g(p_A)=p_A,\qquad
\sigma_g(\iota_A^{\rm s}(x))=\iota_A^{\rm s}(v_g^w x v_g^{w*}).
$$

这一步不要求先有全代数上的协变选择。由对易性 $p_A=1_w\otimes r$，而 $\|(1-1\otimes e)V\psi\|^2=(1-\chi_A(e))\|\psi\|^2$，故 $r=q_A:=\operatorname{supp}\chi_A$。支撑内的剩余代数为 $q_A\mathcal Z_Aq_A$。**$p_A$ 不等于一般的码投影 $VV^*$**：每个 Bell 对的一侧有满支撑，但成对的参考态只有一维。

[§3.5，(10)](https://arxiv.org/html/2612.25019v1#S3.SS5) 的 flat 假设为 $\mathcal Z_A=B(\mathcal K_A)\bar\otimes\mathcal R_A$，$\chi_A=\omega_{\xi_A}\otimes\tau_A$，其中 $\tau_A$ 是 II$_1$ 切口因子（有限时为矩阵因子）的忠实归一化迹。因此

$$
q_A=|\xi_A\rangle\langle\xi_A|\otimes1,\qquad
\mathcal R_A^{\rm s}:=q_A\mathcal Z_Aq_A\simeq\mathcal R_A.
$$

内禀的是这个角，而非全代数中的保幺嵌入 $1\otimes\mathcal R_A$。例如令 $q=|\xi_A\rangle\langle\xi_A|$，由 $q\otimes1+(1-q)\otimes r$ 共轭把 $1\otimes z$ 送到 $q\otimes z+(1-q)\otimes rzr^*$；非中心酉元 $r$ 可改变这份嵌入而不动支撑。这正是多区拼接时要另给辅助因子嵌入的原因。

## 有限切口：测量区域总荷时对楔区做了什么？

[§2.1–2.2，(1)–(2)](https://arxiv.org/html/2612.25019v1#S2.SS1) 与 [附录 B.3，(34)–(39)](https://arxiv.org/html/2612.25019v1#A2.SS3)。省略解码酉矩阵 $W_A$，取

$$
D_A=D_w\otimes|\xi_A\rangle\langle\xi_A|\otimes\frac{1_\gamma}{D_\gamma},\qquad
U_g^A=v_g^w\otimes\ell_g^A,\quad \delta_A(g)=\iota_A(v_g^w)^*U_g^A=1\otimes\ell_g^A.
$$

最后一式由全重构协变性推出：去除楔区作用后与 $\iota_A(\mathcal B_w)$ 对易。另设 $\ell^A=f\otimes w_A$，$f_g\xi_A=\xi_A$。记 $P_\tau^A,P_\pi,\widehat Q_\rho,Q_\phi$ 分别为区域总表示、楔区、整个剩余表示和切口表示的等型投影。对真正的表示 $u$，投影是 $d_\pi|G|^{-1}\sum_g\overline{\chi_\pi(g)}u_g$，$d_\pi=\dim V_\pi$。$\widehat Q_\phi q_A=Q_\phi q_A$，但在辅助系统激发上未必相等。两侧 Bell 向量满足 $(x\otimes1)\Phi_\gamma=(1\otimes x^T)\Phi_\gamma$，故切口表示配成 $w_A,\overline{w_A}$ 时

$$
(Q_\phi\otimes1)\Phi_\gamma=(1\otimes Q_{\bar\phi}^{A^c})\Phi_\gamma,\qquad
V^*\delta_A(g)V=\operatorname{tr} w_A(g)\,1.
$$

后式模长为一当且仅当 $w_A(g)$ 为标量。单侧作用即使保持归一化迹，也通常把固定的配对态移出码空间。

设切口中 $\phi$ 出现 $n_\phi$ 次，$r_\phi=n_\phi d_\phi/D_\gamma$。在 $V_\pi\otimes V_\phi$ 上总荷 $\tau$ 的投影 $\Pi_\tau$ 秩为 $N_{\pi\phi}^\tau d_\tau$，$N_{\pi\phi}^\tau=\dim\operatorname{Hom}_G(V_\tau,V_\pi\otimes V_\phi)$。$\operatorname{Tr}_{V_\phi}\Pi_\tau$ 与 $\pi(G)$ 对易，故等于 $N_{\pi\phi}^\tau d_\tau 1_{V_\pi}/d_\pi$。乘上切口迹权 $n_\phi/D_\gamma$ 得 (35)：

$$
V^*P_\tau^A\iota_A(P_\pi)Q_\phi V
=r_\phi\frac{N_{\pi\phi}^\tau d_\tau}{d_\pi d_\phi}P_\pi.
$$

总荷为平凡表示时须 $\phi=\bar\pi$。若 $r_\phi=d_\phi^2/|G|$，由 $\sum_\phi N_{\pi\phi}^\tau d_\phi=\sum_\phi N_{\bar\pi\tau}^\phi d_\phi=d_\pi d_\tau$ 得 $V^*P_\tau^AV=d_\tau^2 1/|G|$。此时总荷测量的概率对所有逻辑输入都相同，而 $V^*\iota_A(P_\pi)V=P_\pi$。

有限情形分别对易掉楔区和剩余的中性重数矩阵，留下 $B(V_\pi\otimes V_\rho)$，再取不变部分给

$$
K'\cap M\simeq\bigoplus_{\pi,\rho,\tau}M_{N_{\pi\rho}^\tau}(\mathbb C),
$$

略去不存在的输入与零块。中心块由 $\iota_A(P_\pi)\widehat Q_\rho P_\tau^A$ 选出。$Q_\phi$ 要属于这里，须且只须在每个整个剩余荷块 $\widehat Q_\rho$ 上为零或恒等。以 B.16 的 $f=X\otimes X,w_A=X$ 为例，固定剩余宇称仍允许两种切口宇称。固定 $\pi$ 的有限包含矩阵是限制到出现的 $\rho$ 行的 $\Lambda_{\rho\tau}=N_{\pi\rho}^\tau$；完整矩阵满足 $\Lambda d=\Lambda^Td=d_\pi d$，由加权 Cauchy–Schwarz 有 $\|\Lambda\|=d_\pi$，删行后可减小。例如 $S_3$ 的 $\pi=\mathbf2$ 与一根置换表示切线 $\mathbf1\oplus\mathbf2$，两行为 $(0,0,1),(1,1,1)$，$\Lambda\Lambda^T$ 的特征值 $2\pm\sqrt2$。这个多矩阵包含不能直接当作无限因子的不可约包含。

## 外作用：从荷投影到不可约包含

[§§4.1–4.2，(11)–(16)](https://arxiv.org/html/2612.25019v1#S4.E11)。取 $F=\mathcal O_A$ 和给定的全协变重构，或 $F=p_A\mathcal O_Ap_A$ 和内禀重构；以下单位元相应改变。$Z=\iota(\mathcal B_w)'\cap F$ 是有可分预对偶的因子。假定

$$
\sigma_g|_F=\operatorname{Ad}(v_g^w)\otimes\theta_g,\qquad
\theta_g\text{ 为外自同构}\quad(g\ne e).
$$

[命题 2.2](https://arxiv.org/html/2612.25019v1#S2.Thmproposition2) 引用的有限群不动点定理给 $Z^G$ 为因子，$(Z^G)'\cap Z=\mathbb C$，群平均是唯一正规条件期望，指数 $|G|$。若 $\sigma_g$ 在 $F$ 内由酉元实现，左乘 $v_g^{w*}\otimes1$ 就在 $1\otimes Z$ 内实现 $\theta_g$，矛盾。因此 $M=F^G$ 也是因子。

取 $\mathcal H_w=\bigoplus_{\pi\in S_w}\mathcal H_\pi\otimes V_\pi$，$\mathcal H_\pi$ 为非零重数空间。$p_\pi=\iota(P_\pi)\in K$。若 $y\in K'\cap M$，它先与各 $p_\pi$ 对易，再与 $B(\mathcal H_\pi)$ 对易，故 $y_\pi=1_{\mathcal H_\pi}\otimes\sum e_{ij}\otimes z_{ij}$。每个 $z_{ij}\in(Z^G)'\cap Z$ 是标量，剩下的矩阵再由不变性和 Schur 引理化为标量。这给出开头的相对交换子公式。若出现多个荷，每一 $p_\pi$ 在 $M$ 中都非中心。

用 $p_\pi$ 压缩 $K\subset M$，消去公共因子 $B(\mathcal H_\pi)$，得到 [定理 1](https://arxiv.org/html/2612.25019v1#Thmtheorem1) 的 (13)：

$$
1\otimes Z^G\ \subset\ (B(V_\pi)\otimes Z)^{\operatorname{Ad}\pi\otimes\theta}.
$$

其相对交换子只有标量。要具体写出相应扇区，令 $\widetilde Z=Z\bar\otimes B(\ell^2)$，新增因子上群作用平凡，$N=\widetilde Z^G$。有限因子里 $d>1$ 个正交等距元不可能各自有迹为一的值域投影。共同放大后用命题 2.2 的带荷 Cuntz 多重态

$$
\psi_i^*\psi_j=\delta_{ij}1,\quad \sum_i\psi_i\psi_i^*=1,\quad
\widetilde\theta_g(\psi_j)=\sum_i\psi_i\pi(g)_{ij}.
$$

[附录 D.1](https://arxiv.org/html/2612.25019v1#A4.SS1) 的映射及其逆是

$$
\Phi_\pi(e_{ij}\otimes z)=\psi_i z\psi_j^*,\qquad
\Phi_\pi^{-1}(z)=(\psi_i^*z\psi_j)_{ij}.
$$

两项相乘产生 $\delta_{jk}\psi_i zz'\psi_l^*$；群作用产生的系数是 $\pi(g)_{ki}\overline{\pi(g)_{lj}}$，恰为 $\pi(g)e_{ij}\pi(g)^*$ 的 $kl$ 元。于是大代数映到 $N$，小代数 $1\otimes N$ 映到 $\rho_\pi(N)$，其中

$$
\rho_\pi(n)=\sum_i\psi_i n\psi_i^*,\qquad \rho_\pi(n)\psi_j=\psi_j n.
$$

同型另一组 $\varphi_i$ 给出的 $\sum_i\varphi_i\psi_i^*\in N$ 为酉交织子；乘积多重态 $\psi_i^\pi\psi_j^\lambda$ 按 $\pi\otimes\lambda$ 变换。用命题 2.2 的统计维数与 [D.4，(48)](https://arxiv.org/html/2612.25019v1#A4.E48) 的指数–统计关系，共同放大不改最小指数，故

$$
[(B(V_\pi)\otimes Z)^G:1\otimes Z^G]_0=[N:\rho_\pi(N)]_0=d_\pi^2.
$$

也可不借统计维数核对这个平方：先在 $B(V_\pi)\otimes Z$ 上取归一化矩阵迹再取群平均，等于先取对角群平均再取矩阵迹。两次群平均各有指数 $|G|$，矩阵迹指数 $d_\pi^2$（下文对任意 $D$ 算出）；由指数乘法性，限制后的矩阵迹指数仍为 $d_\pi^2$。此处不可约，期望唯一。$S_3$ 的不动点包含指数为 $6$，二维荷块为 $4$，符号与平凡表示的块均为 $1$；指数不命名荷。

[附录 D.3、D.5](https://arxiv.org/html/2612.25019v1#A4.SS3) 还区分了另一处出现的群代数。对外作用 $B^G\subset B\subset B\rtimes G$，$e_G=|G|^{-1}\sum_g\lambda_g$ 满足 $e_G b e_G=E_G(b)e_G$。$\sum_g b_g\lambda_g$ 与 $B^G$ 对易迫使每个 $b_g$ 为标量，故第一层相对交换子是 $\mathbb C[G]$。其特征标中心投影在叉积中，既非 $p_\pi$，也不是有限切口投影的极限。对角包含的对偶典范自同态对象是 $\bar\rho_\pi\rho_\pi\simeq\bigoplus_\tau N_{\bar\pi\pi}^\tau\rho_\tau$，不同于整个不动点包含的 $\bigoplus_\tau d_\tau\rho_\tau$。恢复扩张的乘法还需 Q-system 的单位和乘法交织子。这里给定有限群，没有从一个满足 DHR 局域化与可输运性条件的网重建规范群。

## 中性块的荷交换与码内选择定则

[§§4.3–4.5，(17)–(21)](https://arxiv.org/html/2612.25019v1#S4.E17)。固定入射 $\lambda$、出射 $\pi$，

$$
p_\pi Mp_\lambda\simeq B(\mathcal H_\lambda,\mathcal H_\pi)\bar\otimes
\big(\operatorname{Hom}(V_\lambda,V_\pi)\otimes Z\big)^G.
$$

内部矩阵 $T\mapsto\pi(g)T\lambda(g)^*$ 属于 $\pi\otimes\bar\lambda$。中性收缩要求剩余**算符**的荷 $\tau\prec\bar\pi\otimes\lambda$。阿贝尔群加法记号下即 $q_{\rm res}=q_{\rm in}-q_{\rm out}$。$M$ 为因子时任意两个出现的非零投影间都有非零块，否则 $p_\pi$ 湮灭 $p_\lambda$ 的中心支撑 $1$。但若 $y$ 属于该中性块，$\alpha_A(y)$ 与 $v_g^w$ 对易，故

$$
\pi\ne\lambda\quad\Longrightarrow\quad V^*yV=P_\pi\alpha_A(y)P_\lambda=0.
$$

若 $yV$ 非零，其像在码空间的正交补。Gauss 律的类比限于两因子荷的配平，未对每个楔区态强加 singlet 约束。

对整个区域的带荷多重态 $X_j$，在放大后取同荷参考 $s_i^\tau=1\otimes\psi_i^\tau$，则

$$
m=\sum_i X_i(s_i^\tau)^*\in\widetilde M,\quad X_j=ms_j^\tau,\quad
p_\pi X_jp_\lambda=(p_\pi mp_\lambda)s_j^\tau.
$$

若 $X_i$ 也满足 Cuntz 关系则 $m$ 为酉元。有限群轨道的线性包有限维，逐个不可约分量如此展开，得到 $\widetilde F=(\widetilde M\cup\{s_i^\tau\}_{i,\tau})''$。原代数中若 $P_\pi V^*X_jVP_\lambda$ 有非零分量，等变性使 $e_j\mapsto P_\pi V^*X_jVP_\lambda$ 成为交织子，必要条件是 $\tau\prec\pi\otimes\bar\lambda$。这里的 $\tau$ 是整个物理算符的荷，正与前面用来补偿的剩余荷互为对偶；允许的通道也可能压缩为零。

## 切口乘积作用与网络极限

[附录 A，(23)–(26)](https://arxiv.org/html/2612.25019v1#A1)。给定 $R=\overline{\bigotimes}_{b\ge1}(M_{q_b},\operatorname{tr})$ 的乘积迹表示，$\theta_g=\bigotimes_b\operatorname{Ad}u_b(g)$。令 $w_n=\bigotimes_{b\le n}u_b(g)$，其余位置补单位。对前 $m$ 根链上的 $a$，$n\ge m$ 时共轭已等于 $\theta_g(a)$，保迹及局部稠密性给出所有 $x\in R$ 上的迹二范数收敛。若

$$
\sum_b(1-|\operatorname{tr}u_b(g)|)=\infty,
$$

则对每个有限前缀，$\prod_{m<b\le n}|\operatorname{tr}u_b(g)|\le e^{-\sum_{m<b\le n}(1-|\operatorname{tr}u_b(g)|)}\to0$。这使 $\tau(a^*w_n)\to0$，由 $L^2$ 稠密性和酉元一致有界得到 $w_n\to0$ 弱收敛。另若存在真正的内部实现元 $u\in R$，则 $w_n^*u=t_n$ 与前 $n$ 根链对易，仅在尾部作用，

$$
|\tau(a^*u)|=|\tau(a^*w_m)|\prod_{m<b\le n}|\operatorname{tr}u_b(g)|\,|\tau(t_n)|\to0.
$$

于是 $u$ 与所有局部元正交，不可能是酉元。这一步才排除了别的实现元；仅第一根链无迹、其余恒等就能使总乘积为零，作用仍是内的。

若每根链给真正的群表示且每个 $g\ne e$ 都满足发散条件，有限切口的等型投影只剩恒等元的贡献：

$$
Q_\phi^{(n)}=\frac{d_\phi}{|G|}\sum_g\overline{\chi_\phi(g)}w_n(g)
\xrightarrow{\rm WOT}\frac{d_\phi^2}{|G|}q_A.
$$

对于非平凡群极限不是投影，故也非强收敛。恒定链表示时 $\eta=\max_{g\ne e}|\operatorname{tr}u_g|<1$，由 $|\chi_\phi|\le d_\phi$ 得归一化秩与极限之差至多 $d_\phi^2(|G|-1)\eta^n/|G|$。相反，bulk 每站参考向量若各自固定，有限乘积在稠密的有限激发向量上最终恒定，故强收敛到 $v_g^w$，相应特征标投影也强收敛。两种参考态给出了不同的荷极限。

[附录 B.1–B.2](https://arxiv.org/html/2612.25019v1#A2.SS1) 有一个无须假设网络极限的实现：每对链以 $|G|^{-1/2}\sum_h|h,h\rangle$ 为参考，$\lambda_g\otimes\overline{\lambda_g}$ 固定它，左正则表示在 $g\ne e$ 时迹为零。左半无限积是超有限 II$_1$ 因子，乘积配对酉元在两侧联合空间存在，单侧作用却是外的。

对于分层完美张量网，$2m$ 条腿中已有 $k\ge m$ 条输出，输入维数为 $q^{2m-k}$，补成酉矩阵需辅助维数 $q^{2k-2m}$。若实酉表示 $u$ 满足 $u_g^{\otimes2m}|T\rangle=|T\rangle$，取辅助表示 $u^{\otimes2(k-m)}$ 和 $k-m$ 对 Bell 向量，输入乘辅助与输出表示等价；去掉已给的等距像后两正交补仍等价，遂能等变地补全。两侧贪心解码覆盖全层时，(27) 的输入除逻辑态外只剩两边纯辅助向量和切口 Bell 对。例 B.7 取六点二次多项式求值码，任三点决定多项式，故三对三分割均最大纠缠。$\mathrm{AGL}(1,q)$ 对 $f\mapsto af+b$ 的置换表示 $u=\mathbf1\oplus V$ 满足非恒等元最多一个不动点，$|\operatorname{tr}u_g|\le1/q$；二重传递使交换子二维，$\dim V=q-1$ 且不可约。

[定义 B.3](https://arxiv.org/html/2612.25019v1#A2.Thmproposition3) 另要求所有用到的区域、并区与补区在同一套 Hilbert 空间嵌入 $j_n,k_n$ 和算符嵌入 $\Phi_n,\kappa_n$ 下满足

$$
j_n V_n=V_{n+1}k_n,\quad \Phi_n(y)j_n=j_n y,\quad \kappa_n(x)k_n=k_nx,\quad
\Phi_n\iota_{A,n}=\iota_{A,n+1}\kappa_n.
$$

解码后添入纯参考向量和成对切口向量，算符添单位，且表示和共轭作用都与嵌入相容，弱闭包上有正规重构。此时 (28)–(29) 的切口 Hilbert 空间为 $L^2(\mathcal R_A,\tau_A)$，两侧左右乘；纯参考部分的有限参考投影强降到秩一投影，左右乘局部矩阵得到稠密组的矩阵单位，故弱闭包是全 $B(\mathcal H_w\otimes\mathcal K_A)$。端点重新归属可把切口腿改为辅助腿。单层解码、逐区极限或有限投影的弱收敛均未证明多区同时相容，更未证明中性包含本身收敛。

## 荷的熵与 singlet 缝合

[§4.6，(22)](https://arxiv.org/html/2612.25019v1#S4.E22) 与 [引理 D.2](https://arxiv.org/html/2612.25019v1#A4.SS2)。若 $[D_w,v_g^w]=0$，令 $t_\pi=\operatorname{Tr}(P_\pi D_w)$，则每个非零块为 $t_\pi D_\pi^{\rm mult}\otimes1_{V_\pi}/d_\pi$。在其支撑内取对数，三项分别为 $\log t_\pi,\log D_\pi^{\rm mult},-\log d_\pi$，故

$$
S(D_w)=\underbrace{H(t)+\sum_\pi t_\pi S(D_\pi^{\rm mult})}_{S_{\rm alg}(\omega;\mathcal B_w^G)}
+\langle L_G\rangle,\qquad L_G=\sum_\pi(\log d_\pi)p_\pi\in K'\cap M.
$$

中性代数在各重数空间上取通常迹。$L_G$ 在有限群情形有界，阿贝尔群时恒零；外作用假设只在将每项系数认成对角包含的 $\tfrac12\log[\cdot:\cdot]_0$ 时需要。若另外把**态矢量**限制到全局不变子空间，则

$$
\begin{aligned}
(\mathcal H_w\otimes\mathcal H_{w^c})^G
&=\bigoplus_\pi\mathcal H_\pi\otimes\mathcal H_{w^c,\bar\pi}\otimes\mathbb C s_\pi,\\
s_\pi&=d_\pi^{-1/2}\sum_i|i\rangle\otimes|\bar i\rangle.
\end{aligned}
$$

因为 $(V_\pi\otimes V_\sigma)^G\simeq\operatorname{Hom}_G(\bar V_\pi,V_\sigma)$。两边中性代数在此空间上互为交换子，共享配对块的中心；$\operatorname{Tr}_{\bar V_\pi}|s_\pi\rangle\langle s_\pi|=1/d_\pi$，故定荷 singlet 的楔区熵至少为 $\log d_\pi$。只要求密度矩阵在共轭下不变并不能推出两侧配成 singlet。

在 flat 区域上取 $T_A=\operatorname{Tr}_{\mathcal H_w\otimes\mathcal K_A}\otimes\tau_A$，编码密度是 $D_w\otimes|\xi_A\rangle\langle\xi_A|\otimes1$，故边界熵等于 $S(D_w)$。有限切口改用通常迹就多出

$$
\log D_\gamma=H(r)+\sum_\phi r_\phi\log n_\phi+\sum_\phi r_\phi\log d_\phi,
$$

由 $r_\phi=n_\phi d_\phi/D_\gamma$ 直接得到。此项由码固定，$\langle L_G\rangle$ 随输入改变；归一化迹的选择不是对无穷面积项作了无调节器依赖的减除。

## 分离区域：从两套剩余代数找出共同重构的部分

[附录 C.1，定义 C.1、命题 C.2，(40)–(42)](https://arxiv.org/html/2612.25019v1#A3.SS1)。设 $R=\bigcup_i R_i$ 为有限个相互分离区域的并，$w_i=\mathrm{EW}(R_i)$ 两两不交且包含于 $w=\mathrm{EW}(R)$，$c=w\setminus\bigcup_i w_i$。这里的 gap 指多出来的逻辑区域。假设各片与并区都有前述区域重构和态分解，且

$$
\mathcal O_R=\bigvee_i\mathcal O_{R_i}\simeq\bar\otimes_i\mathcal O_{R_i},\qquad
\iota_R|_{\mathcal B_{w_i}}=\iota_{R_i},\qquad
\mathcal H_w=(\bigotimes_i\mathcal H_{w_i})\otimes\mathcal H_c.
$$

第一式要求乘法诱导正规空间张量积同构（加性与 split），第二式要求在全代数上相同。使用对称性时还要求这些选择协变，bulk 表示按上式真正分解。此处沿用附录 C 的局部记号，$F=\bigvee_i\iota_{R_i}(\mathcal B_{w_i})$，$\mathcal L_c=\iota_R(\mathcal B_c)$。同一个交换子可按两种解码计算：

$$
\begin{aligned}
\mathcal O_R&\simeq\bar\otimes_i(\mathcal B_{w_i}\bar\otimes\mathcal Z_{R_i})
\simeq F\bar\otimes\mathcal L_c\bar\otimes\mathcal Z_R,\\
\mathcal D_c:=\bigvee_i\mathcal Z_{R_i}&=F'\cap\mathcal O_R=\mathcal Z_R\vee\mathcal L_c
\simeq\mathcal Z_R\bar\otimes\mathcal L_c,\\
\omega_\rho|_{\mathcal D_c}&=\chi_R\otimes\rho_c,\qquad
\sigma_g|_{\mathcal D_c}=\theta_g^R\otimes\operatorname{Ad}(v_g^c).
\end{aligned}
$$

每个 $\mathcal Z_{R_i}$ 上的态都与输入无关，联合代数却允许任意 $\rho_c$。$c$ 的信息在分片剩余系统的关联中。对每个 $g\ne e$，若至少一片剩余因子作用为外，则张量积作用为外：假定有内部实现元，对其余因子取非零正规切片 $a$，则 $ax=\theta_g^{R_i}(x)a$，而 $a^*a,aa^*$ 均为标量，极分解给出内部酉实现元，矛盾。因 $\operatorname{Ad}v_g^c$ 为内，$\theta_g^R$ 必为外。

若各区 flat，还需 (F′) 这条具体嵌入条件：

$$
\mathcal F_R=\Big(\bar\otimes_i\mathcal F_{R_i}\Big)\bar\otimes B(\mathcal K_{\rm gap}),\qquad
\xi_R=\Big(\bigotimes_i\xi_{R_i}\Big)\otimes\xi_{\rm gap}.
$$

取 $Q=\prod_i q_{R_i}$，并记 $D=\dim\mathcal H_c$，$K=\dim\mathcal K_{\rm gap}$（此处 $K$ 是维数）。$Q$ 只固定各片的纯辅助向量，$q_R$ 还把 $\xi_{\rm gap}$ 固定。用前者压缩得

$$
\boxed{\bar\otimes_i\mathcal R_{R_i}^{\rm s}\simeq Q\mathcal D_cQ
\simeq B(\mathcal H_c)\bar\otimes B(\mathcal K_{\rm gap})\bar\otimes\mathcal R_R.}
$$

左边为有限因子。若 $D$ 或 $K$ 无穷，右边就含有保幺的无限 I 型因子，其中有 $s^*s=1,ss^*<1$ 的移位，与忠实有限迹矛盾。因此 $D,K<\infty$。唯一归一化迹对应 $\operatorname{tr}_c\otimes\operatorname{tr}_{\rm gap}\otimes\tau_R$，实际码态则为 $\rho_c\otimes\omega_{\xi_{\rm gap}}\otimes\tau_R$。两片间一根被并区内化的 $q$ 维 Bell 键，即使没有任何新逻辑格点，也会给 $K$ 乘上 $q^2$。

## 中性包含给出重数和维数；如何给荷命名？

[定理 2，(43)–(44)](https://arxiv.org/html/2612.25019v1#Thmtheorem2)。现在只需 (40)、(42)、$1\le D<\infty$、$\mathcal Z_R$ 为可分预对偶因子且 $\theta^R$ 逐元外。令

$$
N=\mathcal Z_R^G\otimes1,\quad M=\mathcal D_c^G,\qquad
\mathcal H_c=\bigoplus_\pi\mathbb C^{m_\pi}\otimes V_\pi.
$$

$N,M$ 都是因子，$N'\cap\mathcal D_c=1\otimes\mathcal L_c$，故

$$
N'\cap M=1\otimes\mathcal L_c^G\simeq\bigoplus_{m_\pi>0} M_{m_\pi}(\mathbb C),\qquad
P_\pi^cV=VP_{\pi,\mathrm{bulk}}^c.
$$

$P_\pi^c$ 是此相对交换子的极小**中心**投影。若 $m_\pi>1$，还要在矩阵块中取极小投影 $e=|\eta\rangle\langle\eta|\otimes1_{V_\pi}$ 才剩一份 $V_\pi$。$Ne\subset eMe$ 正是定理 1 的包含，指数 $d_\pi^2$；直接读矩阵块的阶数得到的是 $m_\pi$。

取 $T=\mathrm{id}\otimes\operatorname{tr}_c$，$E_c^0=T|_M:M\to N$。它迹掉逻辑部分，方向与 $\alpha_R(z\otimes a)=\chi_R(z)a$ 相反。为核对指数，用 $u_{ij}=\sqrt D(1\otimes e_{ij})$，对 $x=z\otimes e_{kl}$，

$$
T(u_{ij}^*x)=\frac{\delta_{ik}\delta_{jl}}{\sqrt D}z,\quad
\sum_{ij}u_{ij}T(u_{ij}^*x)=x,\quad
\sum_{ij}u_{ij}u_{ij}^*=D^2 1.
$$

这是矩阵迹期望的准基；因子情形给 $\operatorname{Ind}(T)=D^2$。由迹的等变性，

$$
E_c^0 E_G^{\mathcal D_c}=E_G^{\mathcal Z_R}T,\qquad
\operatorname{Ind}(E_c^0)|G|=|G|D^2.
$$

到此只算出了指定期望的指数。再用原文 (44) 引用的有限指数因子包含在相对交换子投影分拆下的统计维数可加性，取一组正交的 $e_{\pi,a}$ 和为一：

$$
[M:N]_0^{1/2}=\sum_{\pi,a}[e_{\pi,a}Me_{\pi,a}:Ne_{\pi,a}]_0^{1/2}
=\sum_\pi m_\pi d_\pi=D.
$$

故 $E_c^0$ 达到最小指数，是唯一极小期望，$E_c^0(e_{\pi,a})=d_\pi/D$。仅知道 $D^2$ 不够，例如 $\mathbb Z_2$ 的 $1\oplus1$ 与 $1\oplus\mathrm{sgn}$ 都给 $4$，相对交换子分别为 $M_2$ 与 $\mathbb C^2$。

[命题 C.3](https://arxiv.org/html/2612.25019v1#A3.Thmproposition3) 再给 $N\subset M\subset\mathcal D_c$、带群元素标签的作用和已知满足 $v_g^c\Omega_c=\Omega_c$ 的参考向量。由 $\mathcal L_c=N'\cap\mathcal D_c$，$\mathcal Z_R=\mathcal L_c'\cap\mathcal D_c$ 分离两个因子。令 $e_{\mathbf1}=|\Omega_c\rangle\langle\Omega_c|$，取未知块的极小投影 $e$ 和其值域正交基 $\eta_j$。展开非零 $y\in e_{\mathbf1}Me$：

$$
y=\sum_j z_j\otimes|\Omega_c\rangle\langle\eta_j|,\qquad
\sum_j\theta_g^R(z_j)\overline{\pi(g)_{kj}}=z_k
\quad\Longrightarrow\quad
\theta_g^R(z_j)=\sum_k z_k\pi(g)_{kj}.
$$

所以 $\eta_j\mapsto z_j$ 是非零交织子，由不可约性为单射，测出系数空间在剩余作用下的表示就得到了 $\pi$，不是 $\bar\pi$。没有参照时，$v_g^c$ 与 $\lambda(g)v_g^c$ 给出相同的共轭作用，两个真正实现又恰好只差一维特征标。仅知参考**态**不变不能排除非平凡特征标；全局 singlet 也允许两侧带相反的荷。

例如 [B.7–B.8，(32)–(33)](https://arxiv.org/html/2612.25019v1#A2.E32) 的仿射群。$\chi_V$ 在单位元、非零平移、其余元素上取 $q-1,-1,0$。每个从乘法群拉回的特征标 $\lambda$ 在平移子群上平凡，故 $\langle\chi_V^2,\chi_\lambda\rangle=((q-1)^2+q-1)/(q(q-1))=1$。$q-1$ 个特征标和 $V$ 已穷尽平方维数和，剩余维数给 $V\otimes V=\bigoplus_\lambda\lambda\oplus(q-2)V$。两格点 $u^{\otimes2}=2\cdot\mathbf1\oplus\bigoplus_{\lambda\ne\mathbf1}\lambda\oplus qV$，故相对交换子是 $M_2\oplus\mathbb C^{q-2}\oplus M_q$，总指数 $q^4$，最后一块取极小投影后指数仅为 $(q-1)^2$。

## 互信息中的两个维数

[命题 C.4，(45)–(47)](https://arxiv.org/html/2612.25019v1#A3.SS4)。在两片 split、flat 且满足 (F′) 时，取并区态相对于两片边缘态乘积的 Araki 相对熵。去掉共同的各片纯辅助态后，在同一坐标中两密度为

$$
\begin{aligned}
&D_{w_1w_2c}\otimes|\xi_{\rm gap}\rangle\langle\xi_{\rm gap}|\otimes1_{\mathcal R_R},\\
&D_{w_1}\otimes D_{w_2}\otimes\frac{1_c}{D}\otimes\frac{1_{\rm gap}}{K}\otimes1_{\mathcal R_R}.
\end{aligned}
$$

第二行来自各片切口迹经 (41) 的传输。公共 RT 态贡献零，纯辅助态相对最大混态贡献 $\log K$。无需输入对称或剩余作用外，允许扩展实值，

$$
I(R_1:R_2)=S_{\rm rel}\left(\rho_{w_1w_2c}\middle\|\rho_{w_1}\otimes\rho_{w_2}\otimes\frac{1_c}{D}\right)+\log K.
$$

当有关熵有限时，展开第二个密度的对数得

$$
\begin{aligned}
I(R_1:R_2)&=S(w_1)+S(w_2)-S(w_1w_2c)+\log D+\log K\\
&=I_\rho(w_1:w_2)+\log D-S_\rho(c\mid w_1w_2)+\log K.
\end{aligned}
$$

纯乘积输入给 $\log(DK)$，即 (41) 中 $\mathcal R_R$ 嵌入分片支撑 RT 乘积的指数 $(DK)^2$ 的半对数。中性 gap 包含指数却是 $D^2$。若 $c$ 独立且最大混合，$\log D$ 被抵消；若与楔区某个子系统最大纠缠，条件熵为 $-\log D$。因此固定包含并未固定互信息。

## 一个可以直接拼接的三能级模型（另算）

取 $G=\mathbb Z_3$，$X|j\rangle=|j+1\rangle$，所有标号模三。令 $A,B$ 为两片，$C$ 为补区，唯一的逻辑格点为 $c$，先给出有限编码

$$
V_0|s\rangle=\frac1{\sqrt3}\sum_t|t\rangle_A|t+s\rangle_B|t+2s\rangle_C.
$$

任意两个输出坐标都可逆解 $(s,t)$，故迹掉任意两片时，$|s\rangle\langle s'|$ 的像为 $\delta_{ss'}1/3$。单片没有逻辑楔区。并区 $AB$ 作置换酉变换

$$
|a,b\rangle\longmapsto |s=b-a\rangle_c|r=2b-a\rangle,\qquad
V_0|s\rangle\longmapsto|s\rangle_c\otimes\frac1{\sqrt3}\sum_r|r,r\rangle_{rC}.
$$

$1_A\otimes X_B\otimes X_C^2$ 实现逻辑 $X_c$，因为 $s\mapsto s+1$；并区解码后为 $X_c\otimes X_r^2$。若只保留这些有限腿，剩余作用为内，尚不能套用定理 2。

现在让 $A,B$ 各自与补区另配独立的可数多组三维 Bell 对，每对上取 $X\otimes\bar X$，两套左半代数记作 $R_A^\infty,R_B^\infty$。另在 $A,B$ 之间放一对**群作用平凡**的三维 Bell 辅助腿。编码为 $V_0$ 张量这些固定向量。两套无限乘积表示独立，其余全是有限维腿，因而乘法确实给出空间 split。单片全为迹态，$q_A=q_B=1$；并区的辅助态为内部 Bell 向量，切口代数为

$$
\mathcal R_{AB}=M_3(r)\bar\otimes R_A^\infty\bar\otimes R_B^\infty,\qquad
\mathcal D_c\simeq M_3(c)\otimes M_9(\mathrm{gap})\bar\otimes\mathcal R_{AB}.
$$

这里 $D=3,K=9$，(F′) 中分片辅助因子均为标量。对两个非单位群元都有 $\operatorname{tr}X^g=0$，并区剩余作用为外。$X_c$ 为正则表示，故 $N'\cap M=\mathbb C^3$，每个极小投影约化指数 $1$，总中性指数 $9$；支撑 RT 包含指数为 $27^2$。直接算互信息：两片有限腿各有熵 $2\log3$，并区有限腿熵为 $S(\rho_c)+\log3$，两个独立无限尾的态在相对熵两端相同，故

$$
I(A:B)=3\log3-S(\rho_c).
$$

还能在这个模型里直接读出 C.3 的荷标签。取 $\zeta=e^{2\pi i/3}$，$|k\rangle_X=3^{-1/2}\sum_s\zeta^{-ks}|s\rangle$，则 $X_c|k\rangle_X=\zeta^k|k\rangle_X$。令 $Z_r|r\rangle=\zeta^r|r\rangle$，在并区剩余因子上有 $X_r^2Z_r^k X_r^{-2}=\zeta^{-2k} Z_r^k=\zeta^k Z_r^k$。故相对于已知平凡荷的 $|0\rangle_X$，

$$
y_k=|0\rangle_X\,{}_X\!\langle k|\otimes Z_r^k\in e_{\mathbf1}Me_k,\qquad
V^*y_kV=|0\rangle_X\,{}_X\!\langle k|\,\operatorname{tr}(Z_r^k)=0\quad(k=1,2).
$$

这里 $e_k$ 投到 $|k\rangle_X$，$e_{\mathbf1}=e_0$，$V$ 含全部配对态。对两个约化指数同为一的非平凡荷，恰是剩余系数的相位 $\zeta,\zeta^2$ 区分了它们。用来辨认荷的这个中性算符本身没有码内跃迁振幅。

拿掉内部 Bell 对，$D$ 与中性指数不变，互信息恰减 $2\log3$。这给区域拼接一个可操作的区分：先允许逻辑输入变化，在联合剩余代数中找出可变的矩阵因子；再比较 $Q$ 与 $q_R$ 所固定的向量。只数内部化的切口腿，会把不会随输入改变的 $M_9$ 也算成逻辑自由度。

## 相邻片与全边界：联合可实现不等于逐片可实现

[§3.6](https://arxiv.org/html/2612.25019v1#S3.SS6)、[C.5–C.6](https://arxiv.org/html/2612.25019v1#A3.SS5)。对固定 $g$，设有全协变重构且 $\mathcal Z_A$ 为因子。若 $a\in\mathcal O_A$ 实现 $\sigma_g$ 且 $[a,VV^*]=0$，则 $u=\iota_A(v_g^w)^*a\in\mathcal Z_A$ 保码，$V^*uV=\chi_A(u)1$ 必为酉元。故 $up_A=\lambda p_A$，$\theta_g^A$ 在 $q_A\mathcal Z_Aq_A$ 上逐点平凡。反之，取 $q=q_A$，选部分等距元 $s_0=q,s_j^*s_j\le q$，其值域投影正交且和为一。若角上作用平凡，

$$
u=\sum_j\theta_g^A(s_j)s_j^*,\quad uq=q,\quad
uzu^*=\sum_{jk}\theta_g^A(s_j)(s_j^*zs_k)\theta_g^A(s_k)^*=\theta_g^A(z).
$$

中间矩阵元属于固定角，强和给酉元，故 $\iota_A(v_g^w)u$ 是所需的保码实现。**判据是支撑角上的作用恒等，不仅是内作用。** 若只求尖锐局域实现且有 Haag 对偶，固定补区迫使实现元属于 $\mathcal O_A$，外作用已排除它。若加厚到 $\widetilde A$，另有空间 split 酉元 $W(xy)W^*=x\otimes y$，$x\in\mathcal O_A,y\in\mathcal O_{\widetilde A^c}$，则 $W^*(U_g\otimes1)W$ 在对偶性下属于 $\mathcal O_{\widetilde A}$，仍不保证保码（推论 A.7）。

对全边界分片，若各片代数对易并生成 $B(\mathcal H)$，各自都有保码实现元 $a_i$，则 $U_g=\lambda\prod_i a_i$，因二者在所有生成元上共轭相同。于是 $v_g=\lambda\prod_i(V^*a_iV)$，每项仅作用于 $w_i$，不可能非平凡地共轭深部 $\mathcal B_c$。反推至多得到有一片支撑剩余作用非平凡，不能推出每片都外。若三个片的任意两片都能重构同一非平凡逻辑因子，也不能让三套代表元处处相同，否则该代表元与每一片对易，只能为标量（命题 C.8）。

在一个固定分割上若另有与各单片相容的全边界重构 $\iota_P$，由 I 型重数表示 $\mathcal H=\mathcal H_b\otimes\mathcal K_\partial$，$\iota_P(x)=x\otimes1$，$V\psi=\psi\otimes\xi_0$。各片剩余代数与 $F$ 对易，又与 $F$ 一起生成全代数，故

$$
\bigvee_i\mathcal Z_{R_i}=F'=1_{\otimes_i\mathcal H_{w_i}}\otimes B(\mathcal H_c)\bar\otimes B(\mathcal K_\partial).
$$

协变时 $(v_g^*\otimes1)U_g=1\otimes W_g^\partial$，$W_g^\partial\xi_0=\xi_0$，联合剩余作用由 $v_g^c\otimes W_g^\partial$ 内实现。这里没有假设分片 split，不能套用 (41) 推出深部维数有限。譬如 $L$ 与 $L'$ 在 $L^2(L)$ 上生成全代数，若把 $L$ 上的外作用正规延拓且逐点固定 $L'$，实现酉元反而必须在 $L$ 中。因而联合实现不必能拆成独立作用。

最后在有限、逐点张量分解的边界对称性下，命题 C.13 给出

$$
\prod_i\delta_{R_i}(g)V=\iota_P\Big(\bigotimes_i v_g^{w_i}\Big)^*U_gV=Vv_g^c,
\qquad
\prod_{i\in S}\delta_{R_i}(g)=\iota_{R_S}(v_g^{c_S})\delta_{R_S}(g).
$$

第二式是可解码真子并区，还剩并区自己的 wall。例 C.14 的五比特码将物理腿分为 $12|34|5$，三个 wall 为 $XXIII,IIXXI,IIIIX$。按 $XZZXI,IXZZX,XIXZZ,ZXIXZ$ 排列稳定子，其反对易位串依次为 $1001,1010,0011$；任意两个异或为第三个，三者异或才为零。故所有非空真子乘积均有 $PWP=0$，三者乘积为逻辑 $\bar X=XXXXX$。而 $XIYYI\,\bar X=-IXZZX$，所以前两片的完整代数中已有 $-XIYYI$ 重构 $\bar X$。任意两片至多丢掉两个量子比特，距离三足以纠正这类擦除。只拼接 wall 与允许全部区域可观测量，得到不同的访问条件。

用于引力区域拼接时，这些结论提供的是量子代数判据。需先给出约束后可独立变化的逻辑代数、各侧嵌入及实际的对角群作用；若物理态还需取不变向量，应另做上文的共轭表示配对。连续边界群、带中心扩张的实现、非 I 型局域 bulk 代数及相邻区域的非 split 表示均不能直接代入有限群的指数公式。文中的荷是等型投影和算符扇区，未构造引力表面荷生成元。
