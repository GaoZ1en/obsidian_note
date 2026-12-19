---
paper id: 2612.00245v1
title: "Black hole thermodynamics from generalized boundary terms in f(R) gravity"
authors:
  - Federico Scali
  - Sergio Luigi Cacciatori
  - Matteo Galaverni
  - Gabriele Gionti S.J.
  - Orlando Luongo
publication date: 2026-11-30T19:26
abstract: |-
  在欧氏 Schwarzschild 鞍点以 δR 与 K 的幂乘 δK 成正比来代替固定标量曲率。背景扣除后，幂指数高于 −1 时恢复通常的 f(R) 热力学；低于 −1 时多项式修正一般发散；临界值留下可写作 Laplace 变换的有限因子，其系综解释仍待与 Hamilton 荷比较。
comments: "9 pages; invited contribution, published in Entropy"
url: https://arxiv.org/abs/2612.00245v1
summary: "临界边界条件固定的是 R 与 log K 的组合；有限欧氏能量可直接作为时间平移 Hamilton 荷的待检验对象。"
tags: []
---

# 改的是边界数据，还是视界熵？

同一个 Ricci 平坦的 Schwarzschild 解、同一个无锥奇点的周期，也能给出不同的欧氏热力学势。Scali 等改变的是外边界上哪些变分算作允许，而不是体方程。关键例子是 $\delta R=\alpha\,\delta\log K$：背景扣除后仍留下有限因子。**算出这个因子不等于推翻 Wald 熵。** 值得 koishi 接手的恰是作者没有算的量：在这种边界数据下，渐近时间平移的可积 Hamilton 荷是否就是 $\partial_\beta I_E$？

## 作为标尺的参考背景（§§II–III）

用 $R$ 表示标量曲率，$b$ 表示原文的截断半径 $\mathcal R$，$m=GM$，$k=8\pi G$。四维欧氏度规为 $ds^2=Vd\tau^2+V^{-1}ds^2_{\rm rad}+s^2d\Omega^2$，这里 $ds^2_{\rm rad}=(ds)^2$、$V(s)=1-2m/s$，$s$ 是面积半径。光滑原点要求 $\beta=8\pi m$；不另加一个“视界边界”。假设 $f(0)=0$ 且此解属于理论，则 bulk 作用量为零。在 $s=b>2m$ 上取外法向 $n=\sqrt V\,\partial_s$、$K=\nabla_\mu n^\mu$，由散度公式得到
$$
K=\frac{1}{s^2}\partial_s(s^2\sqrt V)\bigg|_b=\frac{2/b-3m/b^2}{\sqrt{V(b)}},\quad K_0=2/b,\quad \sqrt h=b^2\sqrt{V(b)}\sin\theta .
$$
xAct/xCoba 在此欧氏度规上分别计算 $R$、$n^2-1$、$\nabla\cdot n-K$，均为零。参考空间 $\mathbb R^3\times S^1$ 的周期必须是 $\beta\sqrt{V(b)}$，而非 $\beta$，否则同一 $b$ 上的两个诱导度规不同。

通常固定边界度规和 $R$，欧氏边界项为 $-k^{-1}\int\sqrt h f'(R)K$。在共同诱导几何上相减，
$$
I_{\rm GR}(b)=\frac{4\pi\beta}{k}\big[-(2b-3m)+2b\sqrt{1-2m/b}\big]\ \longrightarrow\ \frac{4\pi\beta m}{k}=\frac{\beta^2}{2k}.
$$
通常的 $f(R)$ 结果是 $I_D=f'(0) I_{\rm GR}$；于是 $S_D=f'(0)A_h/(4G)$，是同一个 bulk 拉氏量的 Wald 值。抄用原文时有个符号陷阱：p.3 (7) 最右端给平直参考作用量写了正号，但该式积分前是负号，且 $K_0>0$；p.4 (19) 若沿用 (14) 的 $c_1=-1$，外面也不应再有负号。由两者相同的外法向直接代入 (18) 得到的是 (20) 及上面的有限差。Mathematica 取极限给方括号 $m$，不依赖这两处印刷符号。

## 给定一族允许变分，反求边界泛函（§IV）

除固定度规的边界值外，令 $\delta R=\alpha K^r\delta K$，以下 $\alpha$ 是固定常数，$[\alpha]={\rm length}^{r-1}$，取 $K>0$ 实支。固定的不是 $R$ 本身：$r\ne-1$ 时沿允许变分 $R-\alpha K^{r+1}/(r+1)$ 不变；$r=-1$ 时则是 $R-\alpha\log(K/K_*)$ 不变，$K_*$ 是固定的量纲标尺。负的非整数幂不能不经说明地移到 $K$ 换号的内边界。

把欧氏边界密度写作 $\sqrt h B/k$。在度规固定后，所需的是沿上述曲线抵消 bulk 的 $+f'(R)\delta K$ 项。可以不背 (14) 的 Gamma 函数，而用沿曲线的导数 $D_K=\partial_K+\alpha K^r\partial_R$ 重建它：
$$
B=\sum_{n\ge1}c_n f^{(n)}(R)K^{p_n},\quad p_n=1+(n-1)(1+r),\quad D_K B=-f'(R).
$$
第一项要求 $c_1=-1$；由 $p_n-1=p_{n-1}+r$，其余逐阶给出 $p_n c_n=-\alpha c_{n-1}$。因而 $c_n=(-1)^n\alpha^{n-1}/\prod_{j=1}^n p_j$，用 Gamma 递推即 (14)。这也解释了为何 $r=-1-1/j$（正整数 $j$）要另行处理：某个分母为零。Mathematica 已将原文 Gamma 比值代回这个递推。附录 A 以 $h_*=1/(1+r)$ 定义变换 $f^{[h_*]}(z)=\sum_n\Gamma(h_*) f^{(n)}(0)z^n/\Gamma(n+h_*)$，对平移后的 $f(R+z)$ 取 $z=-\alpha K^{1+r}/(1+r)$，减 $f(R)$ 后除以 $\alpha K^r$ 即 $B$。在 $\Re h_*>1$，这是用 $(h_*-1)(1-t)^{h_*-2}$ 加权积分 $f(R+zt)$；单项式的 Beta 积分已核对。附录提出绕支点的解析延拓，这本身不保证截断移至无穷远的极限存在。

## 幂次怎样决定无穷远还剩什么

在两个鞍点 $R=0$，所以第 $n$ 项的非平凡几何因子只是 $b^2\sqrt V(K^{p_n}-K_0^{p_n})$。设 $y=m/b$，则 $K/K_0=(1-3y/2)/\sqrt{1-2y}=1-y/2+O(y^2)$。先扣背景再展开，对每个固定 $n$ 得
$$
I_n(b)\sim-\frac{\beta^2}{2k}\,p_n c_n f^{(n)}(0)\left(\frac b2\right)^{(1-n)(1+r)} .
$$
Mathematica 对任意实幂展开 $\sqrt{1-2y}[(K/K_0)^p-1]$，一次项确为 $-py/2$。$n=1$ 正好回到标尺。若 $r>-1$，高阶项均衰减；对无穷级数，还需要在 $(2/b)^{1+r}=0$ 附近可一致求和，不能只靠逐项极限。若 $r<-1$，非零高阶项逐项增长，非线性多项式一般发散；这不是“所有重求和的非多项式都发散”的证明。$\alpha=0$ 或纯线性 $f$ 自然没有这些修正。

临界指数 $r=-1$ 要单独求解：所有 $p_n=1$，令 $B=-K H(R)$，则 $D_KB=-[H+\alpha H']$。取原文选定的级数支 $H=\sum_{n\ge1}(-\alpha)^{n-1}f^{(n)}$，逐项即有 $H+\alpha H'=f'$。此时几何上每项都与 GR 的背景差相同，故
$$
I_E=\frac{\beta^2}{2k}H(0),\qquad H(0)=-\frac1\alpha\int_0^\infty e^{-t} f(-\alpha t)\,dt .
$$
后式使用 $f(0)=0,\alpha\ne0$ 及 $\int_0^\infty e^{-t}t^n dt=n!$；需允许沿该射线延拓并交换积分与求和，或另给重求和处方。局部解析性不够，因为 $H$ 的级数没有 $1/n!$。多项式没有这个困难。例如 §V 的 $f(R)=R+a R^\lambda/\lambda!$、整数 $\lambda\ge2$，有 $H(0)=1+a(-\alpha)^{\lambda-1}$。用 Mathematica 做上述矩积分（$\alpha>0$ 检查；多项式恒等式延至实 $\alpha$）与直接求导一致。固定 $\alpha$ 后 $F=I_E/\beta=H(0)\beta/(2k)$，$E=\partial_\beta I_E=H(0)\beta/k$，$S=\beta E-I_E=H(0)\beta^2/(2k)$；二次模型尤其简单：$H(0)=1-a\alpha$，而 $f'(0)=1$。

## 将欧氏结果交还给 CPS（§VI）

这一有限因子改变的是**这套边界作用量及背景扣除给出的热力学量**。只在度规上匹配两个截断面，并不自动证明有限截断处额外的固定组合 $R-\alpha\log(K/K_*)$ 也完全相同：在两个 $R=0$ 的鞍点它们相差 $-\alpha\log(K/K_0)$，虽于无穷远趋零，有限作用量仍来自背景差。因而可行的后续问题是：选定同一渐近数据和参考能量，先求允许变分下的边界辛通量，再算 $\delta H_{\partial_t}$；检验取无穷远极限后它是否等于 $\delta[H(0)M]$。这是从本文导出的比较方案，不是本文已构造的荷。若只比较 $S$ 的两个数字，不知道变分是否切于同一解空间、时间平移的生成元是否同一个，就不能在“不同系综”“内禀熵改变”“该边界条件不可接受”三者间作出裁决。

[arXiv 原文](https://arxiv.org/abs/2612.00245v1) · [当日总览](2026_12_02_overview.md)
