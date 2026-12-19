---
paper id: 2611.36379v1
title: "Limits of Observer Choice for Brown–York Gravitational Energy"
authors:
  - "Hong-Xun Wang"
  - "Samuel L. Braunstein"
  - "Zhi-Wei Wang"
publication date: 2026-11-26T16:53:38Z
abstract: |-
  固定欧氏参考并让同一空间切片决定观察者及小球，作者求出 Schwarzschild 中局域曲率权重与无穷远 Brown–York 能量的精确关系、任意球对称切片的径向平衡律，以及非退化成员保持自身局域权重时向 Kerr 二阶延拓的单极障碍。
comments: "11 pages"
url: https://arxiv.org/abs/2611.36379v1
summary: "有限边界荷的可解例子：区分切片法向、参考减法、生成元和无穷远初值类。"
tags: []
---

**结论。** 固定欧氏参考，并要求所有球使用同一切片的法向观察者，局部与无穷远的 Brown–York 能量不能独立调整。Schwarzschild 的标量平坦族有 $W=\tfrac32(m_0/M)^2$、$E_{\rm BY}(\infty)=m_0$。Kerr 的慢转动测试进一步排除非退化成员保持原 $W$ 的二阶延拓。这不是任意准局域能量的 no-go。

## 小球：切片曲率与法向 Weyl 数据

取 $G=1$、四维真空、$K_{ij}=-\gamma_i{}^a\gamma_j{}^b\nabla_a n_b$，$n$ 未来指向，球的外平均曲率取平直球 $k=2/R$。$E_{\rm BY}=(8\pi)^{-1}\int_S(k_0-k)dA$，$k_0$ 来自同一二维度规的欧氏嵌入。区别测地小球半径 $\epsilon$ 和对称球面积半径 $R$。§II 引 Fan–Shi–Tam：

$$E_{\rm BY}=\frac{{}^{3}R}{12}\epsilon^3+\left[\frac{|{}^{3}{\rm Ric}|^2}{60}-\frac{13({}^3R)^2}{1440}+\frac{D^iD_i{}^3R}{120}\right]\epsilon^5+O(\epsilon^6).$$

原文 Weyl 约定下真空约束给 $\vphantom{R}{}^3R=|K|^2-K^2$, $\vphantom{R}{}^3{\rm Ric}_{ij}=E_{ij}-Q_{ij}$，$Q_{ij}=KK_{ij}-K_i{}^kK_{kj}$。对 $T_{kij}=D_kK_{ij}$，利用末两指标对称，展开可得 $\|T-T_{(kij)}\|^2=\|T_{kij}-T_{ikj}\|^2/3$。前两指标对偶给 $C_{ij}=\varepsilon_i{}^{kl}D_kK_{lj}$，此差的平方即 $2\|C\|^2/3$。Codazzi 给其对称部分 $\pm H_{ij}$，反对称部分由真空动量约束消去。对 Hamiltonian 约束施 $\Delta$，用协变乘积法则得 (7)：$\Delta{}^3R=2\mathcal D+4|H|^2/3$，其中 $\mathcal D=K^{ij}\Delta K_{ij}-K\Delta K+|D_{(k}K_{ij)}|^2-|DK_{\rm trace}|^2$，最后一项是迹的梯度平方。把它代回五阶项得 $|H|^2/90+|E-Q|^2/60+\mathcal D/60-13(|K|^2-K^2)^2/1440$。仅当整个邻域标量平坦，磁项与 $\mathcal D$ 抵消，剩 $|{}^3{\rm Ric}|^2/60$；单点 $\vphantom{R}{}^3R(p)=0$ 不可删导数项。$W$ 只是相对于光锥小球参考 $B/90$ 的比值，$B=|E|^2+|H|^2$，不是必选归一化。

## Schwarzschild：一个质量函数同时控制两端

§III–IV，写 $f=1-2M/R$、$A=1-2m(R)/R$，在 $f,A>0$ 的外部开区间作图 $t=h_0(R)$。空间线元 $dR^2/A+R^2d\Omega^2$ 的径/切向截面曲率为 $-A'/2R$ 和 $(1-A)/R^2$，所以 $\vphantom{R}{}^3R=4m'/R^2$。三阶项处处消失即 $m=m_0$。$f^{-1}-f(h'_0)^2=A^{-1}$ 给 $h'_0=\pm\sqrt{2(M-m_0)}R/[(R-2M)\sqrt{R-2m_0}]$，要求 $m_0\le M$。入射支 $K$ 的径向和两个角向特征值分别为 $-\kappa/2,\kappa,\kappa$，$\kappa=\sqrt{2(M-m_0)/R^3}$，故 $|K|^2-K^2=0$。径向 boost 保持 Schwarzschild 的 $H=0$ 和 $E=(M/R^3)\operatorname{diag}(1,1,-2)$（径向最后），切片 Ricci 的同一矩阵系数是 $m_0/R^3$。由此 $c_5=m_0^2/(10R^6)$，$B/90=M^2/(15R^6)$。

圆球 $k=2\sqrt A/R$，$E(R)=R(1-\sqrt A)$，故 $E(\infty)=m_0$。$W=1$ 选 $m_0=\pm\sqrt{2/3}M$；标准无穷远质量选静态 $m_0=M$，此时 $W=3/2$；PG 的 $m_0=0$ 反而令 BY 圆球值为零。非静态端有非零分量 $K_{ij}$ 按 $R^{-3/2}$ 衰减，不能把同一 ADM 初值不变性定理套到这些切片。§III.D 对 $N=\sqrt A$ 和生成元 $Nn$，广义 Komar 密度 $s^iD_iN=\sqrt A\partial_R\sqrt A=m_0/R^2$，积分得 $m_0$；Killing 场 $\partial_t=Nn+\beta$ 的 Komar 荷却是 $M$。有 shift 的 stationarity 不等于法向演化为零。

一般球对称切片也有精确恒等式 $m=E-E^2/(2R)$，这是 Riemannian Hawking 质量，不是含 $k^2-\tau^2$ 的 spacetime Hawking 质量。对 $c_3(R)=[\epsilon^3]E_{\rm BY}(S_\epsilon(p_R))$，有 $m'=3R^2c_3$；若 $m(\infty)=M$ 且积分收敛，$M-m(R)=3\int_R^\infty\rho^2c_3(\rho)d\rho$。这是光滑 inverse mean-curvature flow 的 Geroch 公式在圆球上去掉两个非负项（切向 $\nabla\log k$ 与无迹 $k_{AB}$）后的等号情形，$d\ln A_S=2dR/R$；真空切片的标量曲率可为负，故非无条件单调性。Brown–Lau–York 例 $E(R)=M$ 得 $m=M-M^2/(2R)$ 和 $c_3=M^2/(6R^4)$；若只要求在一点 $m'=0$，还可以用 $m'',m'''$ 调五阶项，不受处处标量平坦的限制。

§V 的 Liu–Yau 用 $\sqrt{k^2-\tau^2}$ 代替 $k$，$\tau=K-K_{ij}\nu^i\nu^j$，于是 Schwarzschild 圆球不依赖切片。但对小球，代 $k\sim2/\epsilon$ 得附加三次项 $\langle\tau^2\rangle/8$。由单位二球的二阶和四阶平均，$\langle\tau^2\rangle=2K^2/5+2|K|^2/15$；与 BY 三阶相加得 $|K_{ij}-K\gamma_{ij}/3|^2/10$。Epp 在相同圆参考上也有切片不变的圆球值，作者未算其小球；Wang–Yau 随每个球共同选择参考与观察者，不受本文单一切片前提约束。

## Kerr：二阶单极怎样排除延拓

§VI 令 $M=1$，Boyer–Lindquist 外区 $r>2$，$c=\sqrt{2(1-m_0)}$，取出射支 $h_0'>0$。令 $t=h_0+a h_1+a^2h_2+o(a^2)$，保持 $\vphantom{R}{}^3R=0$ 与 $S_W=|{}^3{\rm Ric}|^2-2WB/3=0$。背景 $H=0$ 使法向倾斜对 $B$ 的一阶变化（超 Poynting 向量）消失；沿 Killing 位移也不变，所以形变算子独立于 $W$。在球谐 $Y_{\ell m}$ 上设 $L=\ell(\ell+1),d=r-2m_0$，(38) 给

$$\begin{aligned}
L_R\chi&=\frac{c\sqrt d}{r^4}(L\chi-2(r+4m_0)\chi'-4rd\chi''),\\
L_S\chi&=-\frac{2m_0c\sqrt d}{r^7}(-\tfrac52 L\chi+(5r-16m_0)\chi'-2rd\chi'').
\end{aligned}$$

自旋反号配合 $\phi$ 反射只保证未形变背景的标量无一次源，不预先置 $h_1=0$。组合 $-r^3 L_S/m_0-L_R=6c\sqrt d\,(2d\partial_r-L)/r^4$ 消去二阶导，齐次解 $\chi\propto d^{L/2}$ 代回 $L_R$ 得 $-Lc[(L-2)r+6m_0]\chi/(r^4\sqrt d)$。对 $m_0c\ne0$，$\ell\ge1$ 不能在开区间为零，仅 $\ell=0$ 的常数平移保留，不贡献二阶交叉项。

二阶源取自未形变的 Kerr 切片（附录 B）；$S_W^{(0)}=S_S^{(0)}-2(W-1)B^{(0)}/3$，其中 $B^{(0)}=6(3r-8m_0)/r^9$ 是自旋二阶超能量的单极投影。组合式固定 $\chi_0'=r^4[S_R^{(0)}+(r^3/m_0)S_W^{(0)}]/(12cd^{3/2})$。求导、代回 $L_R\chi_0+S_R^{(0)}$，得到 (46)：

$$\mathcal R_0(W)=-\frac{4[2(W+m_0^2)r+3m_0^2-8Wm_0]}{m_0r^6}\ \longrightarrow\ -\frac{4m_0(5r+3-12m_0)}{r^6}\quad(W=3m_0^2/2).$$

BL 展开中的 $r=2$ 极点抵消，残差在任何外部开区间都不恒为零。若 $W=W_0+w_2a^2$，额外源为 $-4w_2/r^6$，对应 $\delta\chi_0'=(w_2/3m_0)\partial_{m_0}h_0'$，在 $L_R$ 的核内，只把解沿球对称族平移，不能修复残差。四极提供另一个交叉检查，不是结论的必要条件。整个论证不需轴对称形变假设，也不取无穷远或视界边界条件；不覆盖 $m_0=0,M$ 或无 Schwarzschild 极限的切片。

把例子搬到 CPS 时，应先固定参考、初值边界条件及 lapse/shift，再比较 Hamiltonian。上式是已选参考的 on-shell 球能量，不是任意边界条件下的 $\delta H_\xi$；比较场依赖向量 $Nn$ 时也不能悄悄把 $\delta\xi$ 当零。

Verified: xAct 检查约束右侧的 Laplacian 乘积法则；Mathematica 给出圆球质量恒等式、Komar 密度、单位球和双曲小球的五阶项，并由 PDF 第 10 页核对的 (B1–B2) 重算 (46–49)，包括权重漂移项消失。附录 A 的 (A4) 代 (2) 得到 $28603748943/409600000000000$，与 (A3) 和 (A6) 的零自旋项一致。Assumptions: 真空、固定欧氏参考，Kerr 验算在 $r>2,m_0<1,m_0\ne0$。Not verified: 未从四维度规独立重生成 (38) 和附录 B 的张量源，也未逐项运行附录 C 的作者代码。
