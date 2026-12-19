---
paper id: 2612.04631v1
title: "Double-copy asymptotic symmetries I: in the critical dimension"
authors:
  - Federico Manzoni
publication date: 2026-12-02T21:06:22Z
abstract: |-
  在临界维数 Dc=2p+2 中，将两个 Lorenz 规范的无质量 p-form 与 biadjoint spectator 标量作卷积 double copy。所得 bi-form 分解为 2p-form、双柱混合对称场及迹后裔，包含引力子或其对偶的自由度。作者用分区渐近分析研究场和大规范参数，保留对数多齐次项，并提出以部分场强统一表示的有限渐近荷。
comments: "40 PDF pages; 33 pages of numbered main text and appendices before references"
url: https://arxiv.org/abs/2612.04631v1
summary: "把高形式大规范数据组织成混合对称场的候选边界荷；表示分解和低频参数有用，但 curl 投影及引力规范识别有实质缺口。"
tags: []
---

# Double-copy asymptotic symmetries I: in the critical dimension

## 当前用途与阅读结论

这篇值得深读的直接原因，是它试图把已熟悉的 p-form 大规范参数、约束和边界荷迁移到 hook／window 混合对称场，为当前 CPS 和边界自由度工作提供可计算的自由理论测试床。它不是在一般非线性引力中证明 double copy，也没有给完整的区域拼接定理。

比较可靠的可复用材料是双柱表示分解、形式上的谱系数乘积、低频参数怎样产生大规范数据，以及有限荷所需的径向标度。更强的“统一部分场强自动给出各独立场的荷”不能直接采用：按文中原始 curl 的定义，式 (2.26)–(2.27) 的投影交换在 $p=1$ 就有横向 on-shell 反例；式 (4.9) 前的 double Lorenz $\Rightarrow$ de Donder 也缺少迹反演。下面先把构造展开，在用到这些步骤处明确其限制，不把标度有限当作 Hamiltonian 荷已经推导完成。

来源为 [arXiv v1 全文](https://arxiv.org/pdf/2612.04631v1)。PDF 共 40 页；封面不编号，故从 PDF 2 起，**PDF 页码 = 印刷页码 + 1**。已看实际渲染的 PDF 13、18、20、23、25–28 核对主要公式。

## 1. 临界维数中的单拷贝与卷积双拷贝

采用 mostly-plus 号差，$D_c=2p+2$，retarded Bondi 坐标中

$$
ds^2=-du^2-2du\,dr+r^2\gamma_{ij}dz^idz^j,\quad i=1,\ldots,2p.
$$

每个协变角指标在 Cartesian—Bondi 变换中贡献一个 $r$。若 Cartesian 的 p-form 辐射分量为 $O(r^{-p})$，有 $s$ 个角指标的 Bondi 分量为 $O(r^{-p+s})$。临界维数使通常的辐射与 Coulomb 径向阶相合，但这并不单独确定 Fourier 系数在零频的行为。

两个自由 p-form $C_p,\widetilde C_p$ 分别带颜色指标，$H=dC$，作用量是 $-H^2/[2(p+1)!]$，场方程为 $\partial_\rho H^{\rho\mu[p]}=0$。规范变换 $\delta C=d\epsilon_{p-1}$ 还具有 $\epsilon\sim\epsilon+d\epsilon_{p-2}$ 的 gauge-for-gauge 链。文中用压缩指标 $\mu[p]$ 表示一个反对称的 $p$ 指标块；下文保留这种记号。正文把部分 $d$ 写成 $\partial_{[\mu}\epsilon_{\cdots]}$；若采用单位权重的方括号，迁移到标准微分形式分量时必须恢复相应阶乘，不能仅凭本文的“up to numerical factors”确定荷归一化。

引入 spectator $\Phi_{ab}$，形式上定义

$$
(f\circ g)(x)=\int d^{D_c}y\,f(y)g(x-y),\qquad
\Phi\circ\Phi^{-1}=\delta,
$$
$$
\mathfrak{DC}_{\mu[p];\nu[p]}=C^a_{\mu[p]}\circ\Phi^{-1}_{ab}\circ\widetilde C^b_{\nu[p]}.
$$

它不是一个 $2p$-form，而是 $\Lambda^p\otimes\Lambda^p$ 中的 bi-form。两个参数为

$$
\alpha_{p-1;p}=\epsilon\circ\Phi^{-1}\circ\widetilde C,\qquad
\widetilde\alpha_{p;p-1}=C\circ\Phi^{-1}\circ\widetilde\epsilon,
$$

使 $\delta\mathfrak{DC}=d_1\alpha+d_2\widetilde\alpha$。在允许分部积分且卷积有定义的函数／分布类内，$\partial(f\circ g)=(\partial f)\circ g=f\circ\partial g$，因此两份 Lorenz 条件分别传给两个指标块，$\Box C=0$ 也传给 $\mathfrak{DC}$（附录 A，PDF 29–30）。

这里须区分形式谱规则和字面上的分布逆：正文同时把 spectator 取为齐次 on-shell 解，并在 Fourier 域使用 $c\,\phi^{-1}\widetilde c$。普通 spacetime Fourier 变换还含 $\delta(k^2)$，不能不经处方就把其倒数视为普通矩阵逆。若卷积微分规则处处成立，一个满足 $\Box\Phi=0$ 的对象也不可能拥有普通卷积逆，因为 $\Box(\Phi\circ\Phi^{-1})=0$，而 $\Box\delta\ne0$。本文没有给消解这个分布问题的函数空间或正则化。因此以下把其规则理解为**经选定处方后的 on-shell 振幅乘积**，不声称已建立全局卷积代数上的等价。

## 2. 双柱 multiplet：表示分解成立，不等于已经选出纯引力

用柱高标记 Young 图，Littlewood–Richardson 分解为

$$
\Lambda^p\otimes\Lambda^p
=\bigoplus_{s=0}^p(2p-s,s).
$$

因此 $p=1$ 给二形式 $(2)$ 与对称张量 $(1,1)$；$p=2$ 给四形式 $(4)$、hook $(3,1)$ 和 Riemann 型 window $(2,2)$；$p=3$ 给 $(6),(5,1),(4,2),(3,3)$。这首先是 $GL(D_c)$ 分解。加入 Lorentz 度规后还要减迹，跨两列的迹生成低阶后裔，矩形部分可一直走到标量。

本次用 Sage 的对称函数环，以 $e_p^2$ 展开到 Schur 基，并把行长 $[2^s,1^{2p-2s}]$ 转回上述柱高；$p=1,\ldots,5$ 全部相符。维数核验例如

- $D=4,p=1$：$6+10=16=\binom41^2$；
- $D=6,p=2$：$15+105+105=225=\binom62^2$；
- $D=8,p=3$：$28+420+1512+1176=3136=\binom83^2$。

这些是 **off-shell GL 表示维数**，不是物理极化数。作者的引力解释另用横向 little group 的 Hodge 对偶：在 $D_c-2=2p$ 个横向维度中，$(2p-1,1)$ 的第一列可对偶成长度 $1$，得到引力子的 $(1,1)$ 极化类型。它说明 multiplet 中有引力自由度，不说明所有其他表示或迹标量已被消去，也不证明局域非线性 dual-gravity 相互作用。

### 二次动力学与附录 B

作者选择的自由算符为

$$
\mathcal O=\Box-d_1\delta_1-d_2\delta_2,
\qquad
\mathcal L=\frac1{2(p!)^2}\mathfrak{DC}\cdot\mathcal O\mathfrak{DC},
$$

其中 $d_a$ 反对称化一个导数进第 $a$ 列，$\delta_a$ 是该列散度。规范不变性要求参数满足文中式 (2.23) 的交叉散度约束；它不是任意两个不受限参数的变换。

附录 B 用 family generators $N_a{}^b$ 证明 $[N_a{}^b,\mathcal O]=0$，因此二次算符保持 GL Young 分量。对跨列迹 $T_{12}$ 则只有

$$
[T_{12},\mathcal O]=-2\delta_1\delta_2,
$$

在 double-Lorenz 子空间上才消失。不要把 gauge-fixed 的迹兼容性升级成任意 off-shell Lorentz 不可约分量的独立动力学。

本次以 $p=1$ 的任意 Fourier 张量直接检验：$\mathcal O$ 与转置可交换；其对 $\delta X_{\mu\nu}=k_\mu\alpha_\nu+k_\nu\widetilde\alpha_\mu$ 的作用正比于 $k_\mu k_\nu(k\cdot\alpha+k\cdot\widetilde\alpha)$，与参数约束一致；迹交换子的显式矩阵残差为零。一般 $p$ 的辅助变量证明按附录 B 读出，未用有限个 $p=1$ 检验替代。

### 参数投影的具体含义

$p=1$ 最清楚：对 $B_{\mu\nu}=\mathfrak{DC}_{[\mu;\nu]}$，自然参数是 $\Omega=\alpha-\widetilde\alpha$；对 $S_{\mu\nu}=\mathfrak{DC}_{(\mu;\nu)}$，自然参数是 $\Xi=\alpha+\widetilde\alpha$。它们分别产生二形式和对称张量的规范变化。

$p=2$ 的三块则分别由三形式参数（四形式场）、$(2,1)$ hook 与三形式两种参数（$(3,1)$ 场）、单个 $(2,1)$ 参数（$(2,2)$ 场）控制。window 的 block-exchange 对称性和全反对称部分扣除，使三形式参数从该投影中消失（式 (2.41)–(2.57)，PDF 14–16）。一般双柱场的参数 Young 图由从可移除列末去掉一个 box 得到；这个分类和参数的径向阶是下面标度计算需要的输入。各投影的绝对数值归一化并没有由“删一个 box”自动确定。

## 3. 部分 curl 不是对所有 Young 分量都对角：一个承重步骤的问题

式 (2.25)–(2.27)（PDF 13，印刷 12）以第一列 curl 定义普适 $\mathfrak H$，并断言

$$
P_{(2p+1-s,s)}d_1\mathfrak{DC}
=d_1P_{(2p-s,s)}\mathfrak{DC},
$$

还明确说其他 $s\ne t$ 的分量全部被投影杀掉。按式 (2.25) 右边的原始 curl 定义，这个断言不成立。

取 $p=1$，令输入只有反对称二形式 $B$，则 $P_{(1,1)}B=0$。采用单位权重括号，定义

$$
F_{ab;c}=\partial_{[a}B_{b]c},\qquad
(P_{(2,1)}F)_{ab;c}=F_{ab;c}-F_{[ab;c]}.
$$

后一项扣掉三形式部分，留下 hook。取 mostly-plus 四维平面波，略去共同 $i e^{ik\cdot x}$，

$$
k_\mu=(-1,0,0,1),\qquad B_{12}=1,\quad B_{21}=-1,
$$

其余分量零。它满足 $k^2=0$、两列横向性。可是

$$
F_{01;2}=-\frac12,\qquad F_{[01;2]}=-\frac13,\qquad
(P_{(2,1)}F)_{01;2}=-\frac16\ne0.
$$

右边 $d_1P_{(1,1)}B$ 却为零。本次 xAct 先给一般反对称 $B$ 的 hook 正规形，再作上述显式分量代入，结果一致。这不是不满足 on-shell／Lorenz 条件的反例，也不是只差一个非零整体归一化。

因此必须区分“先投影原场、再构造该场适用的投影导数”和“先对原 bi-form 作单列 curl、再投影”。若作者意图前者，需另给完整的 intertwiner、重排和系数；现有交换图不能充当它的证明。此问题影响第四节把同一个 $\mathfrak H$ 直接认作各独立不可约场的部分场强，但不影响上一节的 LR 表示分解。

## 4. 两个渐近区域：辐射鞍点和低频尾

作者以球面立体坐标 $w\in\mathbb R^{2p}$ 参数化未来零动量：

$$
q^\mu(w)=\tfrac12(1+|w|^2,2w^1,\ldots,2w^{2p},1-|w|^2),
\quad k^\mu=\omega q^\mu(w),\quad\omega>0.
$$

附录 C（PDF 33–34）先加入离壳变量 $m$，令 $k=mt+\omega q$。Jacobian 为 $\omega^{2p}(1+|w|^2)/2$；$\delta(k^2)$ 的未来支给 $1/[\omega(1+|w|^2)]$，故

$$
d^{D_c}k\,\theta(k^0)\delta(k^2)=\tfrac12\omega^{2p-1}d\omega\,d^{2p}w.
$$

本次 Mathematica 在 $p=1,2,3$ 直接算 Jacobian 行列式，相符；文中积分约定的 $(2\pi)^{-D_c}$ 需另外随 Fourier 规范保留。

按形式 on-shell 规则，谱系数为 $\mathrm{dc}_{IJ}=c_I\phi^{-1}\widetilde c_J$，极化为 $\varepsilon^I_{\mu[p]}\widetilde\varepsilon^J_{\nu[p]}$。出射积分的相位为

$$
\exp\left[-i\omega\left(q^0(w)u+r\rho_z(w)\right)\right],\qquad
\rho_z(w)=\frac{|w-z|^2}{1+|z|^2}.
$$

**共线区** $w=z+s/\sqrt r$：$2p$ 个角变量给 Jacobian $r^{-p}$，Gaussian 积分给 $\omega^{-p}$，故

$$
\mathfrak{DC}^{\mathrm{col}}\sim\frac{K^{\mathrm{col}}(z)}{r^p}
\int_0^\infty\frac{d\omega}2\,\omega^{p-1}e^{-i\omega q^0(z)u}
\mathrm{dc}_{IJ}(\omega q(z))\varepsilon^I\widetilde\varepsilon^J+\mathrm{c.c.},
$$

$K^{\mathrm{col}}=\pi^p(1+|z|^2)^p/i^p$。PDF 18 在变量代换处印成 $r^{-p/2}$；实际 Jacobian 是 $(r^{-1/2})^{2p}=r^{-p}$，该页随后给出的 $r^{-p}$ 场阶使用的是正确幂。这是局部笔误，不是另一个不同的衰减律。

**低频／regular 区** $\omega\sim r^{-1}$：若额外指定 $\mathrm{dc}\sim\omega^{\beta_{\mathrm{dc}}-2p}\mathrm{dc}^{(0)}$，则

$$
\int_0^\infty d\omega\,\omega^{\beta-1}e^{-i\omega r\rho}
=\frac{\Gamma(\beta)}{(ir\rho)^\beta}
$$

（先加收敛因子，再解析延拓），给 $r^{-\beta_{\mathrm{dc}}}$ 及角核 $|w-z|^{-2\beta_{\mathrm{dc}}}$。作者取三份软齐次指数 $\beta_C=\beta_{\widetilde C}=\beta_\Phi=p$，于是商的指数仍是 $p$。这是其所选软分支的结论；仅知共线辐射阶 $r^{-p}$，不能反推所有允许谱都有这一零频齐次性。

在 $\beta\to p$ 时角核恰到临界同质次数。其局部极点可从径向小球直接算：

$$
\frac{2\pi^p}{\Gamma(p)}\int_0^1\rho^{2p-1-2\beta}d\rho
=\frac{\pi^p}{\Gamma(p)(p-\beta)}.
$$

本次复算了这个 residue。若相应谱系数为实，相加 c.c. 给 $2\cos(\pi\beta/2)$：奇 $p$ 的零点可取消极点，留下 contact term；偶 $p$ 则需取 finite part、扣除局域极点，有限局域项有 scheme 依赖（式 (3.18)–(3.21)，PDF 20）。对于一般复谱，还须分别保留实、虚部的相位，不能把这个 cosine 因子当成任意谱的全部答案。两区域在共线／软重叠处的分布处方也须一致。

横向极化使含径向指标的辐射分量改善一阶；纯角 $2p$ 指标则由 Jacobian 得 $\mathfrak{DC}_{i[p];j[p]}=O(r^p)$。这些是场分量阶，不是物理振幅随半径增长。

## 5. 大规范参数为什么需要复软数据和对数后裔

单拷贝 residual 参数及 gauge-for-gauge 后裔都满足波动方程。要求角分量 $\epsilon_{i[p-1]}=O(1)$，等价于其 Cartesian 分量 $O(r^{-(p-1)})$，故其低频参数化选择 $\beta\to p-1$。

若直接在领先谱中加入 $\omega^{\beta-2p}\log\omega$，频率积分产生领先 $\log r$。去掉这个 overleading 项要求 $a_0\in\ker K_{p-1}$，其中

$$
(K_\ell f)_{i[p-1]}(z)=\int d^{2p}w\,\rho_z(w)^{-\ell}
J^I_{i[p-1]}(z,w)f_I(w).
$$

$p>1$ 时这是非局域限制，不是普通的“总导数积分为零”。因此作者不选领先 log 分支，而取（式 (3.40)，PDF 23）

$$
c_I^{(\epsilon)}\sim i\omega^{\beta-2p}(b_{0,R}+ib_{0,I})
+\omega^{\beta+1-2p}(b_1-\log\omega\,a_1)+\cdots.
$$

领先角数据正比于

$$
\Gamma(\beta)r^{p-1-\beta}
\left[2\sin\frac{\pi\beta}2 K_\beta b_{0,R}
-2\cos\frac{\pi\beta}2 K_\beta b_{0,I}\right].
$$

$p>1$ 偶数时 $\beta=p-1$ 为奇数，实部生存；$p>1$ 奇数时虚部生存。第一 subleading 的 $\log\omega$ 则给需要的多齐次径向对数项，不能把它当作可任意删除的坐标杂项。

$p=1$ 必须展开 $\Gamma(\beta)$ 的极点。写 $B_R=\int b_{0,R}$、$B_I=\int b_{0,I}$，$L_I(z)=\int b_{0,I}\log\rho_z$，展开得

$$
\epsilon^{(0)}\propto-\frac{2B_I}{\beta}+\pi B_R+2L_I(z)
+2B_I\log r+2\gamma_EB_I+O(\beta).
$$

本次 Mathematica 对 $\Gamma,r^{-\beta},\sin,\cos,K_\beta$ 的展开复现全部这些项。要求 $B_I=0$ 才同时去掉极点和领先径向 log；非平凡角数据可仍由 $L_I(z)$ 留下，实部只给 global mode。

double-copy 参数谱是 $c^{(\alpha)}=c^{(\epsilon)}\widetilde c/\phi$。在所选软分支上，后两项同阶，故 Cartesian 参数仍为 $r^{-(p-1)}$，但它有 $2p-1$ 个角指标，Bondi 参数成为 $O(r^p)$，领先项与 $u$ 无关。这正是有限候选荷需要的参数阶。

作者在 PDF 25 特别提醒：单拷贝虚部无零模，不保证乘 $\widetilde c_0/\phi_0$ 后仍无零模。迁移时应直接检查加权乘积，而非只检查 $\int b_I=0$。例如 $b_I=\cos\theta$ 与权重 $1+a\cos\theta$ 的乘积积分是 $4\pi a/3$，本次积分复算非零；所以“单拷贝为总导数”本身不足以证明 double-copy 参数合格。

## 6. 候选荷的径向计数成立，但 CPS 识别尚未完成

第四节（PDF 26，印刷 25）按 p-form 与 Curtright 荷的类比提出

$$
Q_s=\lim_{r\to\infty}\int_{S_u^{2p}}r^{2p}
(P_s\mathfrak H)_{ru\,k[2p-1]}
(\Xi^{k[2p-1]}+\lambda\Lambda^{k[2p-1]})d\Omega.
$$

这里 $\lambda$ 是两类参数贡献的相对系数，不是球谐本征值。把 $2p-1$ 个角指标用 $r^{-2}\gamma^{ij}$ 升起，测度和升指标合计贡献 $r^{-2p+2}$。若部分场强确实是 $O(r^{p-2})$，参数是 $O(r^p)$，总阶为

$$
(p-2)+p+2p-2(2p-1)=0.
$$

本次核算该计数相符。它说明在这些假设下没有径向幂次发散；不单独证明系数非零、charge integrability、独立规范参数的允许空间，或 $\delta Q=-\iota_{\delta_\epsilon}\Omega$。文中称其为“in analogy with”而没有从选定作用量完整变分推导一般 $s$ 的归一化表面形式；前述 curl 投影反例也使“同一个场强自动分离各 sector”不能直接用。

$p=1$ 时，作者将二形式候选荷归为 $\int H_{rui}\Lambda^id\Omega$，将对称张量候选荷归为（式 (4.11)，PDF 27）

$$
Q_S=-\frac12\int_{S^2}\left[D^jS^{(-1)}_{ij}
+\frac12D_i(\operatorname{Tr}S)^{(-1)}\right]D^iT\,d\Omega.
$$

形式上分部积分给

$$
Q_S=\frac12\int_{S^2}T\left[D^iD^jS^{(-1)}_{ij}
+\frac12D^2(\operatorname{Tr}S)^{(-1)}\right]d\Omega,
$$

这展示辐射剪切的 soft supertranslation 结构与迹标量贡献；单凭此式尚不能确定包括 Coulomb 积分常数的完整 Bondi 质量荷。特别是常数 $T$ 的梯度为零，不能靠它恢复任意独立质量单极。

更直接的规范问题位于式 (4.9)：作者用 double Lorenz 推出 $S$ 在 de Donder 规范。可是原条件只给

$$
\partial^\mu S_{\mu\nu}=0,
$$

而引力度规扰动的 de Donder 是 $\partial^\mu h_{\mu\nu}-\tfrac12\partial_\nu h=0$。同样取 $k=(-1,0,0,1)$，令 $S_{11}=1$、其他分量为零，则 $k^\mu S_{\mu\nu}=0$、$S=1$，de Donder 残差却为 $-k_\nu/2$；本次显式 xAct/矩阵检查非零。可以另作迹反演，或明确去掉标量 sector，但这需要实际场映射，并随之重算式 (4.9) 的系数。不能默默把 $S$ 同时当作原始对称双拷贝和通常的引力度规扰动。

## 怎样用于当前项目

先使用已清楚的代数层：$\Lambda^p\otimes\Lambda^p$ 的 sector 分类、残余参数的软齐次性、leading／subleading log 的角色，以及升角指标后的有限性计数。这些可帮助为高形式或混合对称自由场选边界数据，也提示对 logarithmic large-gauge branch 作何种非局域约束。

若要真正导入 CPS 荷，应先固定某个 sector（最简单是 $p=1$），写出独立场及迹反演，采用该场自己的投影导数，再从二次作用量求辛势和 $k_\epsilon[\delta\Phi;\Phi]$。这是目前缺少的可迁移输入，不是本文已经提供而只需换记号的结果。对区域拼接尤其不能只按共同的 $O(r^0)$ 荷阶认定不同 sector 的边界辛结构相同。

**Verified:** Sage 对 $p=1,\ldots,5$ 的 LR 分解与维数；$p=1$ 二次算符的 Young／迹交换和参数约束；$p=1,2,3$ 的动量 Jacobian；临界角核 residue、$\beta\to0$ 规范参数展开、荷径向计数；横向 on-shell curl 投影反例和 de Donder 反例。

**Assumptions:** 自由质量零理论、mostly-plus、$D=2p+2$、Lorenz 数据；软分析另外选择指定齐次分支和可用的分布延拓。实际卷积逆只能在补充处方后使用，不能从齐次 on-shell 模式直接当作普通分布逆。

**Not verified:** 一般混合对称 sector 的完整 CPS 表面荷、绝对归一化与可积性没有在本文中构造；式 (2.26)–(2.27) 按原始 curl 的交换关系不成立，后续普适场强识别不应直接采用。本文的 mixed-symmetry／twistor／多重拷贝推广属于结论中的后续方向，未在这里补作新研究。
