---
paper id: 2612.15040v1
title: Celestial Carroll Theory
authors:
  - Jan de Boer
  - Jelle Hartong
  - Niels A. Obers
  - Stefan Vandoren
publication date: 2026-12-09T14:14:54Z
abstract: |-
  The authors propose a perturbative Carrollian action on antipodally identified past and future null infinity. Goldstone fields organize the soft sector; a nonlocal interaction functional encodes hard scattering. Under conditions on the latter, BMS Ward identities yield the tree soft graviton theorems and admit an infrared extension.
comments: "8 pages"
url: https://arxiv.org/abs/2612.15040v1
summary: "An explicit first-order paired-shear action separates interior BMS generators, endpoint zero-mode equations, and the renormalization of the first news moment."
tags: []
---

# 把进、出射剪切配成一阶系统

[v1](https://arxiv.org/pdf/2612.15040v1)，下引 PDF 页码与正文页码相同。§§1–2 的问题不是如何由 BMS 唯一决定散射，而是能否把软定理写成一个三维边界作用量的 Ward 恒等式。对径识别球面点后，以同一个 $u$ 标记 $\mathscr I^+$ 的推迟时间与 $\mathscr I^-$ 的超前时间；$\sigma_\pm,\bar\sigma_\pm$ 仍为独立的 in/out 变量，不是把两张面上的剪切逐点设为相等。作用量保留所有频率；外腿才投影为出射正频、入射负频。令 $\kappa^2=32\pi G$，$\partial=\partial_z$。以 $\delta_{h,\bar h}=b\partial+\bar b\bar\partial+h\partial b+\bar h\bar\partial\bar b$ 和 $f=a+u(\partial b+\bar\partial\bar b)/2$，$zz$ 剪切的变分是 $(f\partial_u+\delta_{3/2,-1/2})\sigma_\pm\mp2\partial^2 f$。

给 $C$ 赋变分 $a+\delta_{-1/2,-1/2}C$，给投影联络 $T$ 赋变分 $\partial^3 b+\delta_{2,0}T$，定义

$$\Sigma_\pm=\sigma_\pm\pm(2\partial^2+T)C\pm uT.$$

共轭式交换 $z,\bar z$。具体地，$2\partial^2(\delta_{-1/2,-1/2}C)$ 相比齐次变换多出 $-C\partial^3 b$，恰被 $C\delta T$ 抵消；除齐次权项外还剩 $2\partial^2a+u\partial^3b+aT$。其中前两项是 $2\partial^2 f$，$aT$ 正好进入 $f\partial_u$ 对 $uT$ 的作用。因而在 $C,T,\bar T$ 与 $u$ 无关时 $\Sigma$ 齐次。Mathematica 按独立 $z,\bar z$ 和（反）全纯 $b,\bar b$ 展开了这条恒等式，也核对了 $\partial^2+T/2$ 将 $u$ 无关权 $(-1/2,\bar h)$ 提升为 $(3/2,\bar h)$ 的系数。

以 $\Sigma,C,T,\bar T$ 为独立变量，§2 的 $S_2$ 用 $\Sigma$ 替代 (1) 的剪切，另加 $A\dot C+X\dot T+\bar X\dot{\bar T}$；$Y\bar\partial T+\bar Y\partial\bar T$ 可选，树级推导不使用它。取流出端减流入端、场空间 $\Omega=\delta\theta$，在 $u$ 切面变分得到

$$
\theta=\int d^2z\left[\frac{\Sigma_+\delta\bar\Sigma_- -\bar\Sigma_-\delta\Sigma_+ +\bar\Sigma_+\delta\Sigma_- -\Sigma_-\delta\bar\Sigma_+}{\kappa^2}+A\delta C+X\delta T+\bar X\delta\bar T\right].
$$

所以 $\Omega$ 中两项剪切配对均带 $2/\kappa^2$，不是单张 $\mathscr I$ 的 Ashtekar–Streubel 辛形式。用 $\delta Q=\Omega(\delta,\delta_\xi)$，自由剪切方程 $\partial_u\Sigma=0$ 消去 $a\partial_u$ 的贡献，剩下 $Q_a=\int aA$。对全纯 $b$，若记 $D_h=b\partial+h\partial b$，同一配对给

$$
Q_b=\int d^2z\left[\tfrac{2}{\kappa^2}(\Sigma_+D_{-1/2}\bar\Sigma_-+\bar\Sigma_+D_{3/2}\Sigma_-)+A D_{-1/2} C + X(b\partial T+2T\partial b+\partial^3b)+\bar X b\partial\bar T\right].
$$

这里两对权重各和为 1，角向分部积分恢复 p. 2 的写法，特别是 $\int X\partial^3 b=-\int b\partial^3 X$。在光滑参数且无角边界项时，$D_h(b_1)$ 与 $D_h(b_2)$ 的交换子是 $D_h(b_1\partial b_2-b_2\partial b_1)$；$T$ 的三阶项投影为 $X$ 的线性生成元，不是荷代数的中心项。论文所得为经典无中心 extended BMS₄；$T$ 的形式权 $c=12$ 不能当作量子应力张量中心荷。

# 零阶与一阶 news 矩怎样进入荷

树级取 $\Sigma$ 向常数的余项 $O(|u|^{-1-\epsilon})$（分部积分要求相应导数衰减），$T$ 的余项要求 $O(|u|^{-2-\epsilon})$。规定 $\Sigma_+(+\infty)=\Sigma_-(-\infty)=0$、$\Sigma_+(-\infty)+\Sigma_-(+\infty)=0$，并取共轭条件；因此 $\Delta\Sigma_+=\Delta\Sigma_-$，但这不是一阶矩相等的证明。电型限制在 $T=0$ 时给 $\bar\partial^2\Delta\Sigma_\pm=\partial^2\Delta\bar\Sigma_\pm$。

§3 pp. 3–4：先假定 $S_H$ 只依赖原始剪切。在固定 $\sigma$、$T=0$ 且 $\delta C$ 紧支撑于 $u$ 时，$\delta\Sigma_\pm=\pm 2\partial^2\delta C$。对每个一阶配对，$\delta\Sigma_+$ 的体积分系数是 $2\partial_u\bar\Sigma_-/\kappa^2$，$\delta\Sigma_-$ 的系数是 $-2\partial_u\bar\Sigma_+/\kappa^2$。加共轭，加上 $-\dot A$，积分后给 (4)–(5)：

$$\Delta A=\frac{4}{\kappa^2}\left(\partial^2\Delta\bar\Sigma_-+\bar\partial^2\Delta\Sigma_++\bar\partial^2\Delta\Sigma_-+\partial^2\Delta\bar\Sigma_+\right)=\frac{16}{\kappa^2}\bar\partial^2\Delta\Sigma_+.$$

采用原文 $d^2z$ 及 $\bar\partial(1/z)=\pi\delta^{(2)}(z)$ 的归一化，$a_0=(\bar z-\bar z_0)/(z-z_0)$ 的二阶导数给 $\pi\delta^{(2)}$，从而 $\Delta Q^S_{a_0}=16\pi\Delta\Sigma_+(z_0)/\kappa^2$。$\sigma-\Sigma$ 的常数和线性项只支撑在零频；用原文非零频外腿归一化 $\Delta\Sigma_+=\kappa\lim_{\omega\downarrow0}\omega(a_+^{\rm out}+a_-^{{\rm out}\dagger})/(8\pi)$，丢掉不能作该出射插入的产生算符，得 $\lim\omega a_+^{\rm out}=\kappa\Delta Q^S_{a_0}/2$。总荷守恒及硬腿 Ward 接触项给 (6) 的 $-\kappa\sum_i\eta_i\omega_i a_0(z_i)/2$，$\eta_i=+1$ 出射、$-1$ 入射。这里外腿归一化及接触项是原文输入，不是从一般非局域 $S_H$ 求得的。

一阶矩取 $F=\Sigma_++\Sigma_-$、$U_\pm=\int du\,u\partial_u\Sigma_\pm$、$U=U_++U_-$。在对称截断 $[-R,R]$ 下不能在分部积分时预先扔掉 $[uF]_{-R}^{R}$。按 p. 2 逐条代入，$F(+\infty)=\Sigma_-(+\infty)$，$F(-\infty)=\Sigma_+(-\infty)=-F(+\infty)$，于是 $[uF]_{-R}^{R}=R(F(R)+F(-R))\to0$。这是 p. 3 的分部积分所需条件。取 $C=T=\bar T=0$ 并固定 $\sigma$，$\delta_T\Sigma_\pm=\pm u\delta T$；相同的体积分系数给 $\Delta X=2\bar U/\kappa^2$（(7)，已用 Mathematica 求紧支撑 Euler 项）。软荷来自 $-\int b\partial^3\Delta X$。要得到单个出射外腿还需作者另假定 $\langle(U_+-U_-)\mathcal O_H\rangle_c=0$；套入 $\bar b=(\bar z-\bar z_0)^2/(z-z_0)$ 后，原文 (8) 得 $2S_+^{(1)}$，其中标准算符为

$$S_+^{(1)}=\frac{\kappa}{2}\sum_i\frac{\bar z_i-\bar z_0}{z_i-z_0}\big[(\bar z_i-\bar z_0)\partial_{\bar z_i}-\omega_i\partial_{\omega_i}-s_i\big],\qquad s_i=h_i-\bar h_i.$$

修复不是改外腿归一化。允许 $S_H$ 显含 Goldstone，要求 (10) 的配对位移在连通硬相关函数中不插入 $\delta S_H$。设 $H_\pm=\delta S_H/\delta\sigma_\pm$，$\mathcal T_H=(\delta S_H/\delta T(z))_{\sigma,\bar\sigma}$ 是对 $u$ 无关变分。剪切体方程给 $H_+-H_-=-2\partial_u\bar F/\kappa^2$；(10) 在平凡 Goldstone 背景中给 $0=\mathcal T_H+\int du\,u(H_+-H_-)$。于是 $\mathcal T_H=2\bar U/\kappa^2$，**加**到原先的 $\Delta X$ 上成为 $4\bar U/\kappa^2$，从荷反解单个软外腿时正好除去额外的 2。(10) 不是已证的边界条件保持变换，且该结论只在所述相关函数内成立。

# 端点方程与对数尾

§4 p. 4 的检验可在固定 $\Sigma$ 下做：$\delta_{T_0}\sigma_\pm=\mp u\delta T_0$，故硬作用量的零模变分系数是 $\mathcal T_H-\int du\,u(H_+-H_-)=4\bar U/\kappa^2$。同理，(10) 消去固定 $\sigma$ 的显式 $C$ 零模变分，固定 $\Sigma$ 所剩链式项是 $4(\partial^2\bar N+\bar\partial^2N)/\kappa^2$，其中 $N=\int du\,\partial_u F$。若真的对这些零模积分而不补端点项，便会把本来要插入的矩设为零。原文 (13) 加的是

$$S_{\rm corner}=-\frac{4}{\kappa^2}\int d^2z\big[C_0((\partial^2+T_0/2)\bar N+(\bar\partial^2+\bar T_0/2)N)+T_0\bar U+\bar T_0 U\big].$$

在平凡 Goldstone 背景抵消上述零模方程，却不改变紧支撑变分；以 BMS 变数代换则 $\delta S_{\rm corner}=-\Delta Q^S$，提供路径积分的软插入。尤其别把这个零模作用量当作给每一段有限 $u$ 缝面独立提供的辛势。$\bar b$ 的格林核不是真正反全纯；原文提议以面积固定的 Beltrami 度规、$\partial_u\mu=0$ 和 $R_T=(\bar\partial-\mu\partial-2\partial\mu)T-\partial^3\mu$ 扩展到任意球面向量场。扩展理论的 Ward 恒等式及其唯一性并未由写下 $R_T$ 证明。

§5 pp. 4–5 容许 $F=F_\pm+\beta_\pm/u+O(|u|^{-1-\epsilon})$，导数逐阶衰减。则 $\mathcal B=-[u^2\partial_u F]_{-\infty}^{+\infty}=\beta_+-\beta_-$，而用对称截断的裸矩发散为 $-\mathcal B\log R$。有限矩

$$U_\Lambda=-\int du\,\log(\Lambda|u|)\partial_u(u^2\partial_u F),\qquad \partial_{\log\Lambda}U_\Lambda=\mathcal B$$

在快衰减树级情形分部积分还原 $U$，在 $u=0$ 假设光滑（$u^2\partial_u F$ 压掉界项）。在 $e^{+i\omega u}$ 约定下两尾的余弦积分给 $-\mathcal B\log\omega$，早晚常数差给软极点；$\omega\partial_\omega(1+\omega\partial_\omega)$ 消去极点与常数，只留对数系数（(14)，Mathematica 复核）。若 $\lambda=(\partial b+\bar\partial\bar b)/2$，令 $G=\partial_u(u^2\partial_u F)$，则 $[\partial_u u^2\partial_u,u\partial_u]=0$；$-\lambda\int\log(\Lambda|u|)u\partial_u G$ 分部后产出 $-\lambda U_\Lambda-\lambda\mathcal B$。第一项并入权 $(1,-1)$，第二项是固定 cutoff 的额外变分。

IR 作用量用 $C_\pm=C_0\pm b_\pm\cdot q_{T_0}$ 平移剪切，外腿产生 $e^{-i\omega C_\pm}$。$C_0$ 约束角向能量流与电型 memory，普通四个平移零模不重复积分；$4iL\int N\bar N/(\pi\kappa^2)$ 在 $e^{iS}$ 中给实阻尼。$L=\log(\Lambda/\mu_{\rm IR})$，每个 $b$ 的二次系数是 $8\pi/(\kappa^2 L)$；以有号的硬总动量 $P$ 写指数 $i(8\pi b^2/(\kappa^2L)-b\cdot P)$，配方给 $-i\kappa^2L P^2/(32\pi)$ 的相位（Lorentzian $i\epsilon$，略去源无关行列式）。论文依赖软硬因子化在插荷后仍成立、红外扣除后的 crossing、以及 $\mu_{\rm IR}\ll\omega\sim\Lambda\ll E_{\rm hard}$ 时剩余硬 Ward 项不含 $\log\omega$。据此，外加软外腿改变 IR 因子与硬荷微分该因子的差，连同 $U_\Lambda$ 的变分，决定 1-loop 对数插入。这里没有独立重建完整质量为零的一圈核，也没有授予固定 $\mu_{\rm IR}$ 下任意取 $\omega\to0$ 的极限。

# 用于 CPS 缝合的限度

可直接重用的是切面 $\theta$、紧支撑变分与零模变分的分离，以及 (13) 的端点抵消测试。切开 $u$ 积分时先给两面相反端点取向，再配对剪切和检查额外端点方程；不能因同一 Carroll 坐标就合并 in/out 变量。§6 pp. 5–6 只提出从振幅扣除低阶交换以反求非局域顶角；没有证明量子幺正缝合、一般场依赖荷代数，或由 bulk Einstein 辛势推出这里的交叉配对。频率投影后两侧 memory 的交叉项可生 $\int d\omega/\omega$，但只提示 IR 二次项的来源，不能替代它。最值得带回角项计算的是：先确定在哪个变分空间比较荷，再决定端点应固定、积分还是匹配；三者并不等价。
