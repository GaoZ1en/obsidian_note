---
paper id: 2612.00131v1
title: "Linearization instability in electric Carroll gravity"
authors:
  - Arjun Bagchi
  - Daniel Grumiller
  - Luciano Montecchio
  - Ashish Shukla
  - Pushkar Soni
publication date: 2026-11-30T19:00
abstract: |-
  电 Carroll 引力在外曲率张量为零的背景上丢失一阶标量约束，线性理论比非线性理论多一个局域自由度。二阶约束给出无法延拓的显式扰动。Carroll–Kasner 背景保留标量约束并恢复正确计数，但这不构成线性化稳定性的完整证明。
comments: "9 pages"
url: https://arxiv.org/abs/2612.00131v1
summary: "在取线性化辛商或作高斯一环积分前，可用一个逐点的二阶约束测试扰动是否真切于解空间。"
tags: []
---

# 零外曲率处，约束面不是它的线性化

**满足线性化场方程，并不保证它是某条精确解曲线的速度。** 本文的障碍尤其适合在 CPS 中使用：它是局域标量，不必先积分为一个全局 Taub 荷。电 Carroll 引力在 $\bar K_{ij}=0$ 的背景上，一阶方程根本看不见 Hamilton 约束；二阶却要求一阶外曲率落在 DeWitt 二次型的零锥上。“不稳定”指延拓失败，不是扰动随时间指数增长。

## 电极限保留的约束

取 $d>1$ 个空间维，退化度规 $h_{\mu\nu}v^\nu=0$，钟形式 $\tau_\mu v^\mu=-1$。用局域 Carroll boost 固定 time gauge：$\tau=-Ndx^0$，$v=N^{-1}(\partial_0-N^i\partial_i)$；$g_{ij}$ 是正定空间度规，$D$ 是它的 Levi-Civita 导数。作者取 $K_{\mu\nu}=-\tfrac12\mathcal L_vh_{\mu\nu}$，故
$$
K_{ij}=-\frac{\partial_0g_{ij}-2D_{(i}N_{j)}}{2N},\qquad
S_{\rm el}=\frac1{16\pi G}\int |N|\sqrt g\,(K^{ij}K_{ij}-K^2)\,d^{d+1}x .
$$
没有 ADM 的空间曲率势。令 $C(K)=K^{ij}K_{ij}-K^2$；lapse 方程给 $C=0$，shift 方程给 $D_j(K^j{}_i-\delta^j_i K)=0$。演化方程是 $\mathcal L_vK_{\mu\nu}=-2K_{\mu\rho}K^\rho{}_\nu+KK_{\mu\nu}$，所以演化是超局域的，动量约束则仍有空间导数。

## 丢掉的不是一个动能项，而是一条乘子方程

在 $\bar K_{ij}=0$（不是只有其迹为零）的背景，局部取沿 $\bar v$ 搬运的坐标，使 $\bar N^i=0,\ \partial_0\bar g_{ij}=0$。记 $u^\mu=\delta v^\mu,\ \sigma_{ij}=\delta g_{ij}$，用 $16\pi G=1$ 计正则动量。此时
$$
K^{(1)}_{ij}=-\frac{1}{2\bar N}[\dot\sigma_{ij}+2\bar D_{(i}(\bar N u_{j)})],\qquad
S^{(2)}=\int |\bar N|\sqrt{\bar g}\,C(K^{(1)}) .
$$
$S^{(2)}$ 包含这个二次型，**却不要求它为零**：它前面的 lapse 是已指定的背景值。$u^0$ 不出现。$\pi^{ij}=-\mathrm{sgn}(\bar N)\sqrt{\bar g}(K^{(1)ij}-\bar g^{ij}K^{(1)})$ 是权重一的密度；取迹反解产生 $1/(d-1)$。因此二次 Hamilton 量含 $|\bar N|[\pi^{ij}\pi_{ij}-\pi^2/(d-1)]/\sqrt{\bar g}$，而 $\bar N u^i$ 乘的是 $\mathcal H_i^{(1)}=2\bar g_{ij}\bar D_k\pi^{jk}$。这是 (23)–(28) 中不能互换的两项。

$u^0,u^i$ 的 $d+1$ 个动量都是初级约束；保持 $\pi_i$ 得 $d$ 个动量约束，保持 $\pi_0$ 却恒等成立。余下约束彼此对易，没有三级约束。按局域 bulk 计数（不把边界大微分同胚当已证明的规约），$n_{\rm config}=(d+1)(d+2)/2$，减去 $2d+1$ 个一类约束，得到 $d(d-1)/2$，比完整理论的 $(d+1)(d-2)/2$ 多一。在平直背景，$\delta_\xi u^i=-\partial_0\xi^i$，可设 $u^i=0$；无穷远衰减并去掉调和零模后，迹反演的度规扰动随时间线性，斜率无散度。余下规范消去纵向初始数据后，(16) 除 TT 部分还含 $\delta_{ij}\eta/(1-d)+x^0\partial_i\partial_j\chi$；两标量函数提供一个模的初值数据。线性时间因子只反映演化方程没有空间传播项。

## 一个不能用二阶场修补的反例

把 $K_{ij}=\epsilon K^{(1)}_{ij}+\epsilon^2K^{(2)}_{ij}+\cdots$ 代回**完整**约束，$C=\epsilon^2 C_{\bar g}(K^{(1)})+O(\epsilon^3)$；$K^{(2)}$ 前没有 $\bar K$ 可以配对，度规升降的修正也进不了这一阶。故任何精确解曲线都必须逐点满足
$$
C_{\bar g}(K^{(1)})=0,
$$
即便它已满足一阶动量和演化方程。作者取静态 TT 型的 $K^{(1)}$：其散度和迹为零，但正定空间度规给 $C=|K^{(1)}_{\rm TT}|^2$；只要存在这样的非零模就已反证可延拓性。注意“多一个标量自由度”是线性计数，**不是**说只要从线性谱删掉一个标量，剩下所有 TT 方向就是真切向量。$\delta_\xi K^{(1)}=\mathcal L_\xi\bar K=0$，所以障碍不是规范选择所致。

另给一个不用挑 TT 极化、且确实衰减的平直例子（本笔记复算）：取 $u^i=0$，$\sigma_{ij}=x^0\partial_i\partial_j\chi$，$\chi=e^{-|\mathbf x|^2}$。则 $K^{(1)}_{ij}=-\partial_i\partial_j\chi/2$ 与时间无关，动量约束化为 $\partial^j\partial_i\partial_j\chi-\partial_i\partial^2\chi=0$。但在原点 $K^{(1)}_{ij}=\delta_{ij}$，故 $C(0)=d-d^2\ne0$。Mathematica 在 $d=3$ 直接对高斯求导给出三分量动量残差 $(0,0,0)$、标量障碍 $-6$；xAct 也核过三维迹反演和 (29a) 的二阶系数。对区域拼接而言，即使两侧这类扰动的迹在界面匹配，也没有理由能把它缝成一个精确解的切矢。

## 两个对照：磁理论与非零外曲率

磁 Carroll 理论从不同的 $c\to0$ 缩放得到，乘子 $\phi^{\mu\nu}$ 直接强制 $K_{\mu\nu}=0$。平直背景上，固定 $u^\mu=0$ 后有 $\dot\sigma_{ij}=0$，且空间曲率的标量约束 (17a) 并未消失。剩余 $\xi^0(\mathbf x)$ 作用于乘子扰动含 $-2(\partial^i\partial^j-\delta^{ij}\partial^2)\xi^0$，去掉它的标量部分。因此留下两份 TT 初始数据；(19) 中乘子随时间由 $-\partial^2\sigma^{\rm TT}$ 驱动，计数与完整磁理论一致。故不能把电理论的失败归因于“Carroll 度规都退化”。

End Matter 给出更好的电理论对照：在 $d=3$，$t>0$，$2MG=1$，取 $\bar N=-2/3,\ \bar g=t^{-2/3}dz^2+t^{4/3}d\Omega_2^2$。我由 $-\dot{\bar g}/(2\bar N)$ 算得混合外曲率本征值 $(-1/2,1,1)/t$。它的平方迹等于迹的平方 $9/(4t^2)$，但它本身非零：现在是在锥面而不在锥尖。时间导数也满足 $\partial_t\bar K^i{}_j=\bar N\bar K\bar K^i{}_j$。令 $\bar S^{ij}=\bar K^{ik}\bar K_k{}^j-\bar K\bar K^{ij}$，则 (43) 是
$$
\mathcal H_\perp^{(1)}=2\bar K_{ij}\pi^{ij}+\frac{\sqrt{\bar g}}{8\pi G}\bar S^{ij}\sigma_{ij} .
$$
此处 $\pi^{ij}$ 是扰动动量。理解系数的捷径是对完整密度 $16\pi G(P^{ij}P_{ij}-P^2/2)/\sqrt g$ 求一阶变分：体积因子的变分乘背景约束为零；对 $P$ 求导并用 $\bar N<0$ 的背景动量就得 $2\bar K_{ij}$，对度规求导得 $\bar S$ 项。已用 Mathematica 的对角背景及一般对称扰动独立检查这一步。现在保持 $\pi_0$ 确实给一个次级约束；论文用背景动量约束与演化方程验证 (48) 中的括号以及显含时间的约束传播，无三级约束。十个配置变量减去八个一类约束，余二而非三。这里没有另行复现全部分布 Poisson 括号；也不能由计数相同推出一般延拓定理，作者明确指出还需给定函数空间并证明线性化约束映射的满射性。

做 CPS 或一环行列式时，可以先问：给定 Jacobi 场是否通过 $C_{\bar g}(K^{(1)})=0$ 这个**必要**检验，再问辛退化方向该如何规约。两步顺序不可倒置。本文没有给一个修正后的量子测度，也没有说明如何在有限边界上把所有大规范变换除掉。

[arXiv 原文](https://arxiv.org/abs/2612.00131v1) · [当日总览](2026_12_02_overview.md)
