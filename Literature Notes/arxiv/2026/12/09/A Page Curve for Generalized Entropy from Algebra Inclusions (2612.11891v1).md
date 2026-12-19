---
paper id: 2612.11891v1
title: A Page Curve for Generalized Entropy from Algebra Inclusions
authors:
  - Jingxin Tu
  - Pim van den Heuvel
  - Jeremy van der Heijden
  - Erik Verlinde
publication date: 2026-12-07T19:00
abstract: |-
  A finite-index inclusion and its dual expectation define an entropy increment bounded on both sides. The bounds correspond to two different entanglement patterns. The authors realize the increment using modular crossed products, and relate its state-independent part to the trace normalization induced by a lifted canonical endomorphism.
comments: "32 pages + appendix. 5 figures"
url: https://arxiv.org/abs/2612.11891v1
summary: "区域量子化中同一个代数嵌入在继承迹和输运迹下可给出不同的熵差；本文给出用有限 index 对齐两种迹的模型。"
tags: []
---

# 迹归一化如何改变区域包含的熵差

在区域量子化里，两个区域代数各有良好定义仍不足以比较熵；还要指定如何嵌入以及如何比较迹。此文以一次放出 Hawking 量子的离散步为模型，构造一个不需要迹就有定义的 $\Delta S$，继而用连续 core 的迹解释它。**这是一步的上下界和饱和条件，不是时变背景自动穿过 Page time 的定理。** 以下引 [v1](https://arxiv.org/pdf/2612.11891v1)；首张是标题及摘要，印刷页 $p$ 对应 PDF 第 $p+1$ 页。

## 一次蒸发步：限制态，再沿条件期望延拓（§2；Appendix A.2–A.4）

令 $\mathcal A_B\subset\mathcal A_{BH}$ 为因子包含，$\mathcal A_R=\mathcal A_{BH}'$、$\mathcal A_{RH}=\mathcal A_B'$ 为同一表示下的交换子。放出 $H$ 对应 $BH\to B$ 和 $R\to RH$，不是预设 Hilbert 空间分解。取全局向量 $\lvert\Phi\rangle$ 与所需标准形、忠实性条件，它在各代数上定义约化态 $\phi_{BH},\phi_B,\phi_R,\phi_{RH}$。$E_I:\mathcal A_{BH}\to\mathcal A_B$ 是正规忠实条件期望，固定 $\mathcal A_B$ 且满足双模性质 $E_I(b_1ab_2)=b_1E_I(a)b_2$。令 $E'_H:\mathcal A_{RH}\to\mathcal A_R$ 为由 $E_I$ 的 Kosaki 对偶权正规化所得期望，并令 $d_H=\sqrt{\mathrm{Ind}\,E_I}$，不是为 $R\to RH$ 另选一个迹或期望。有限 index 时，对偶权在单位元处给该 index 标量；这是两个相对熵能够互补的输入。

用空间导数记号 $D_1=d(\phi_B\circ E_I)/d\phi_R$、$D_2=d(\phi_R\circ E'_H)/d\phi_B$，(3.10) 是 $D_1D_2=1/\mathrm{Ind}\,E_I$。分母的交换子态来自同一净化向量，所以 $-\langle\Phi|\log D_i|\Phi\rangle$ 分别是左右两边的 Araki 相对熵。两空间导数按此关系互为倒数乘常数，取对数并取期望给和式 $2\log d_H$。得到

$$\Delta S=S_{\rm rel}(\phi_{BH}\Vert\phi_B\circ E_I)-\log d_H
=\log d_H-S_{\rm rel}(\phi_{RH}\Vert\phi_R\circ E'_H).$$

两个量都非负，故 $-\log d_H\le\Delta S\le\log d_H$。等号条件不是“熵很接近最大”而是准确的态等式：向上 $\phi_{RH}=\phi_R\circ E'_H$（$H$ 不再与旧辐射关联的有限维图像），向下 $\phi_{BH}=\phi_B\circ E_I$。对于 type III，不把图像里的“最大混合 $H$”当成一个已存在的矩阵因子。

## 同一个迹的限制与重新标定（§3.1–3.3，印刷 pp. 10–15）

若大代数本来有半有限迹 $\tau_{BH}$，取 $\tau_{BH}=(\tau_{BH}|_{\mathcal A_B})\circ E_I$。先记 $\tau_0=\tau_{BH}|_{\mathcal A_B}$，$\rho_B=d\phi_B/d\tau_0$，期望的双模性质给 $\tau_{BH}(\rho_Ba)=\tau_0(\rho_B E_I(a))$，所以延拓态的密度就是嵌入的 $\rho_B$。因此在熵有限（或差可由相对熵定义）的情形，

$$\begin{aligned}
S_{\rm rel}(\phi_{BH}\Vert\phi_B\circ E_I)
&=\tau_{BH}(\rho_{BH}\log\rho_{BH})-\tau_{BH}(\rho_{BH}\log\rho_B)\\
&=-S_{\tau_{BH}}(\phi_{BH})-\tau_0(\rho_B\log\rho_B)\\
&=S_{\tau_0}(\phi_B)-S_{\tau_{BH}}(\phi_{BH}).
\end{aligned}$$

$\tau\mapsto k\tau$ 时密度变为 $\rho/k$，熵变 $+\log k$。故取 (3.6) 的 $\tau_B=\tau_0/d_H$ 才有 $S_{\tau_B}(\phi_B)-S_{\tau_{BH}}(\phi_{BH})=\Delta S$。若只继承迹，差不会为负；向下支不能用数据处理不等式排除。空间导数写法 (3.7)–(3.8) 中不能把不对易算符乘积直接取对数拆开，应使用 cocycle 的幺正参数乘法规则，在零参数处取生成元的期望。

在 Jones 基本构造中，沿期望的 GNS 等距嵌入 $V_I,V_H$ 产生投影 $e_I=V_IV_I^\dagger,e_H=V_HV_H^\dagger$。例如 $e_I a e_I=E_I(a)e_I$，且 $e_I|\Psi_I\rangle=|\Psi_I\rangle$，故 $\langle\Psi_I|a|\Psi_I\rangle=\langle\Psi_I|E_I(a)|\Psi_I\rangle$（(3.29)）；$e_H$ 在交换子侧同理。于是解码模型中 $|\Psi_H\rangle\to|\Psi_I\rangle$ 改变的是哪一侧的态满足期望不变性。这解释了如何**切换可饱和的分支**，并不从演化方程算出切换时间。

### 有限矩阵里复算 index、迹与斜率

对 $E_I=\mathrm{id}_B\otimes\operatorname{Tr}_H/d$，准基 $u_{ij}=\sqrt d(1\otimes e_{ij})$ 满足 $\sum u_{ij}E_I(u_{ij}^*a)=a$：在任一矩阵单位上只有配合的 $(i,j)$ 留下。$\sum u_{ij}u_{ij}^*=d^2\mathbf1$，所以经半步归一化，不是减 $\log\mathrm{Ind}\,E_I$ 而是减 $\log d$。大代数若用普通矩阵迹，限制到 $B$ 的迹是 $d\operatorname{Tr}_B$，除以 $d$ 恢复普通小代数矩阵迹。密度 $\rho_B\otimes\mathbf1/d$ 的对数给 $S_{\rm rel}(BH\Vert B\circ E_I)=S(B)-S(BH)+\log d$；交换子端给 $S(R)-S(RH)+\log d$，用全局纯态 $S(BH)=S(R),S(RH)=S(B)$ 确实和为 $2\log d$。

以三比特按 $B,H,R$ 排序，取 $|\Phi_q\rangle=(|000\rangle+\sqrt q|110\rangle+\sqrt{1-q}|011\rangle)/\sqrt2$。Mathematica 直接偏迹得到 $B$ 谱 $(1-q/2,q/2)$、$R$ 谱 $((1+q)/2,(1-q)/2)$。故 $\Delta S=h(q/2)-h((1-q)/2)$（$h$ 为二元熵），在 $q=1,1/2,0$ 分别为 $+\log2,0,-\log2$，区间内导数为 $\tfrac12\log[(2-q)(1+q)/(q(1-q))]>0$。端点用支持子空间或连续极限，无须假称这些有限维纯向量是全部代数的忠实标准形。矩阵单位准基与迹变更也作了精确代数检验。$q$ 只标记净化模式，不是本文从物理演化推出的时间参数。

## 连续 core：为什么先对齐 modular flow（§4.1–4.2，印刷 pp. 16–22；App. A.5）

对 type III$_1$ 取 $\widehat{\mathcal A}_{BH}=\mathcal A_{BH}\rtimes_{\omega_{BH}}\mathbb R$，参考态 $\omega$ 不等于被测的 $\phi$。在 $\mathcal H\otimes L^2(\mathbb R)$ 上，$[\hat h,\hat t]=i$，用 $\Delta_\omega^{-i\hat t}a\Delta_\omega^{i\hat t}$ 与 $e^{is\hat h}$ 生成。$e^{is\hat h}$ 平移 $\hat t$ 为 $\hat t-s$，共轭后给 modular 演化。仅已知 $\omega_B=\omega_{BH}|_B$ 不意味着 $\sigma_t^{\omega_{BH}}$ 保持 $B$。选 $\omega_{BH}=\omega_B\circ E_I$，模群按期望相容性限制到 $\sigma_t^{\omega_B}$，故小代数使用同一 dressing 和模平移幺正元嵌入。若用其他大代数参考态，(4.38)–(4.40) 以 Connes cocycle 更换规范：在表示里把共同的 $a$ 改成新参考态的 dressing，平移幺正元左乘相应的 dressed $(D(\omega_B\circ E_I):D\omega_{BH})_s$。不能只把原来的 $\hat h$ 限制到子空间。

半有限 core 的迹在 $\hat h$ 谱上用 $e^{-\mu}d\mu$，dual weight 则用 $d\mu$；故 dual weight 相对迹的密度是 $e^{\hat h}$。参考向量配波包 $|\Omega\rangle\otimes c(\mu)$ 时，密度为 $|c(\hat h)|^2 e^{\hat h}$，乘迹权得到逆因子抵消，$S_\tau=-\langle\hat h\rangle+S(c)$。例如 Mathematica 验证方差 $w^2>0$ 的高斯下 $\int e^{-\mu}e^\mu |c|^2d\mu=1$；在固定同一波包时，把相对迹乘 $1/d_H$ 会给熵减 $\log d_H$。一般 $|\Phi\rangle\otimes c$ 采用慢变宽波包近似 (4.12)，再多一项 $-S_{\rm rel}(\phi_{BH}\Vert\omega_{BH})$，这一步不是任意 core 态的精确密度。

在 $\omega_{BH}=\omega_B\circ E_I$ 下，以 $E_I$-不变态为参考有 Pythagoras 分解：$S(\phi_{BH}\Vert\omega_{BH})$ 为 $S(\phi_{BH}\Vert\phi_B\circ E_I)+S(\phi_B\Vert\omega_B)$。半有限情形可直接用两个都在子代数的参考密度的 log 作差，再限制态；一般情形用 (4.18) 的 cocycle 链式导数。故 $S(c)$ 抵消、$\hat h$ 的标量差贡献 $-\log d_H$，加上非负的相对熵增量即 (4.19)。**v1 的号差**：由 (4.17) 定义，$\Delta S_{\rm rel}=S(\phi_B\Vert\omega_B)-S(\phi_{BH}\Vert\omega_{BH})$。上升支的 (4.22)（PDF p. 21／印刷 p. 20）左端应为 $-2\log d_H$，印成了正号；正的是 $-\Delta S_{\rm rel}$。用 (4.16) 得右端 $+\log d_H$ 不变，图 3 和主结论也不变。将 $-\log d_H$ 解释为面积损失还用了 (4.23)–(4.28) 的形式左右 modular Hamiltonian 拆分；严格 type III$_1$ 不各自拥有这种单边密度，未在此识别实际几何角面积算符。

## 从两步 Jones 位移得到迹的相对比例（§4.3、§5，印刷 pp. 22–32）

基本构造 $\mathcal B_{BH}=\langle\mathcal A_{BH},e_I\rangle$ 给塔 $\mathcal A_B\subset\mathcal A_{BH}\subset\mathcal B_{BH}$；$E_H:\mathcal B_{BH}\to\mathcal A_{BH}$ 是下行期望。canonical endomorphism 由相邻标准形的两个 modular conjugation 合成，在上方延拓为 $\gamma:\mathcal B_{BH}\to\mathcal A_B$ 的同构。取 $\psi_{BH}=\omega_B\circ\gamma$ 为顶层参考，$\chi_{BH}=\omega_B\circ E_\gamma$，$E_\gamma=E_I\circ E_H$。lift 不是把两个不同参考态的 $\widehat J$ 生乘：两者之间插入从 $\psi_{BH}$ 到 $\omega_{BH}\circ E_H$ 的 cocycle 幺正 (4.44)。在 $e^{is\hat h}$ 上，第一个共轭改参考态，交换到 commutant 的第二个共轭把条件期望换成对偶期望；(4.53) 的 Kosaki 等式把对偶权正规化的因子 $\mathrm{Ind}\,E_I$ 提出。再变回 $\psi_{BH}$ 表示，两个 cocycle 相乘给

$$\widehat\gamma(e^{is\hat h_\psi})=(\mathrm{Ind}\,E_I)^{is}
\Delta_\psi^{-i\hat t}(D\chi_{BH}:D\psi_{BH})_s\Delta_\psi^{i\hat t}e^{is\hat h_\psi}.$$

在 $s=0$ 微分，乘积各因子从 $1$ 出发，得到 $\log\mathrm{Ind}\,E_I$ 加 dressed 空间导数的 log (4.57)，不是在有限 $s$ 时假设幺正因子彼此对易。dressed $b$ 则映到 dressed $\gamma(b)$ (4.58)。在同一 core 上用 dual weight 对迹的密度解释这个幺正恒等式，并用期望保持限制迹，(4.64)–(4.65) 给 $\tau_{\rm transported}=(\mathrm{Ind}\,E_I)^{-1}\tau_{\rm inherited}$，因子对应**越两级**。作者在 (4.67) 以对偶的等 index 台阶等分归一化，故一级比例 $1/d_H$。相乘只能固定两级比例；要在不同的分区模型复制一级结果，需指定相同的对称选取（或构造逐级的输运，见脚注 18），不能用乘法性质单独决定中间迹。这里沿原文使用 lifted modular conjugation、Kosaki 及 Izumi 的算子结果，没有另证无界生成元的共同域。

## 对区域量子化的用法

先在有限 CS/BF 边代数或有限截断模型写明 $(\mathcal A_B,\mathcal A_{BH},E_I)$、哪个参考态使 modular flow 相容、跨缝是固定同一荷的继承迹还是沿 canonical shift 输运迹；再比较熵。它与经典 CPS 的角荷关系是**归一化问题的量子对照**，不能从这里推出零面 boost 荷等于 $\log d_H$。实际嵌套 QFT 区域一般没有有限 index 期望；§5 说可用算符值权作嵌入与 lift，但不能把权拆成正规化态加有限常数，限制迹亦可能不半有限，双边界随之失效。要移植到指定几何切面，缺的是那一对代数、期望／权及其和物理切面荷的对应，而不是再拟合一条 Page 曲线。
