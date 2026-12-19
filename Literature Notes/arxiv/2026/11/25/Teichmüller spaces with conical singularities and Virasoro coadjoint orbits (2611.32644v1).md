---
paper id: 2611.32644v1
title: Teichmüller spaces with conical singularities and Virasoro coadjoint orbits
authors:
  - Anton Alekseev
  - Rea Dalipi
  - Samson Shatashvili
publication date: 2026-11-24T14:03:45
abstract: |-
  The Teichmüller space of hyperbolic zero-metrics on a disk with a marked cone point of angle 2πβ is S1\Diff(S1) for every β>0. An Atiyah–Bott construction, with a cone-tip contribution removed and a Drinfeld–Sokolov condition at infinity, yields a closed two-form. It is symplectic on noninteger elliptic orbits, while at positive integers it is the pullback of the KKS form on an exceptional Virasoro orbit. The extra presymplectic kernel recovers the boundary covering group even when its infinitesimal interior isometries are incomplete.
comments: ""
url: https://arxiv.org/abs/2611.32644v1
summary: '锥角不改变带标记圆盘的 S1\Diff 构型空间，却改变其二形式；整数角多出的零模给出 exceptional Virasoro quotient，可校准 AdS3 边界约化。'
tags: []
---

# Cone metrics, the tip contribution, and the Virasoro quotient

本文给 koishi 一个很具体的 AdS₃／边界量子化校准：**同一个构型空间不代表同一个 symplectic phase space；应先计算二形式的 kernel，再决定 quotient。** 对整数锥角，不能因为边界 stabilizer 是 $\mathrm{PSU}^{(n)}(1,1)$，就假设它已作为完整的 bulk isometry group 被商掉。文章从两个边界的 Atiyah–Bott 贡献算出这个区别。

依据 [官方 v1](https://arxiv.org/abs/2611.32644v1) 和[官方 TeX](https://arxiv.org/src/2611.32644v1)，覆盖 §§2–4 与附录 A。主分类为 math.DG，交叉 math.SG、hep-th，来自今日 hep-th cross-list。以下引用章节与公式内容，不给未核过的 PDF 页码；公式由 TeX 直接核读。独立计算包括 xAct/xCoba 的曲率及 Mathematica 的连接、Schwarzian、Fourier 和部分 tip 系数，具体范围在推导处说明。

## 1. 必须保留“带标记点”这个数据（§3、附录 A）

令 $\overline{\mathbb D}$ 为闭圆盘，$p$ 是内部标记点，$\beta>0$。0-metric 指内部度规 $g$ 满足：对任意光滑 boundary-defining function $\varrho$，$\varrho^2g$ 光滑且正定地延伸至外边界。它不是在边界消失的度规，而是具有 $\varrho^{-2}$ 的 ideal-boundary 发散。另在 $p$ 要求 simple cone singularity：在延伸过 $p$ 的 holomorphic 坐标 $z$ 中

$$
g=e^{2u}|z|^{2(\beta-1)}|dz|^2,
\qquad u,\Delta_0u\in L^1_{\rm loc},
$$

分布条件包括 $p$ 本身。锥角为 $2\pi\beta$；本文的 singularity order $\beta$ 比通常 divisor 的系数多 1。

固定标准 complex structure、$p=0$ 时模型是

$$
g^\beta=\frac{4\beta^2r^{2\beta-2}}{(1-r^{2\beta})^2}
(dr^2+r^2dx^2),\qquad 0<r<1,\quad x\sim x+2\pi.
$$

这是局部 developing map $z\mapsto z^\beta$ 拉回 Poincaré metric。非整数 $\beta$ 时 developing map 多值，但旋转 monodromy 保持目标度规，故拉回度规单值。近原点 $R=2r^\beta$ 给 $g^\beta\sim dR^2+\beta^2R^2dx^2$，读出锥角；近 $r=1$，取 $\varrho=1-r$，有 $\varrho^2g^\beta\to dr^2+dx^2$。xAct/xCoba 在 $\beta>0,0<r<1$ 下计算 Ricci scalar 为 $-2$，即 Gauss curvature $K=-1$。这个计算不包括 tip 的分布曲率。

附录 A 为构型空间识别提供了承重输入：给定闭圆盘上的光滑 complex structure、内部点和 $\beta>0$，恰有一个相容的 hyperbolic cone 0-metric。存在性用光滑到边界、将 $p$ 送到 0 的 uniformization map 拉回上述模型。唯一性的关键不是只说“曲率相同”，还须控制 tip 和 infinity：

1. 去掉已知的 $|z|^{2(\beta-1)}$ 后，曲率方程为 $\Delta_0u=|z|^{2(\beta-1)}e^{2u}$。
2. simple-singularity 条件排除额外的 delta 项，$u$ 次调和而局部有上界。$0<\beta<1$ 时取 $1<q<(1-\beta)^{-1}$，右端局部 $L^q$；$\beta\geq1$ 时右端局部有界。
3. 椭圆正则性给 $u\in W^{2,q}_{\rm loc}$，二维 embedding 给连续代表。因此两个相同 $\beta$ 的度规之比 $g_2=e^{2v}g_1$ 中 $v$ 连续过 tip。
4. 外边界的 0-metric 条件保证 infinity completeness。对两个方向分别应用附录采用的 singular Schwarz lemma，得到 $g_2\leq g_1$ 和反向不等式。

这些解析定理作为论文的外部输入使用，本次没有独立重证其一般版本。

带标记点的 metric／complex-structure 对的全局 stabilizer 是保原点的圆周旋转 $S^1$。商掉只在内部作用、外边界逐点固定的 diffeomorphisms 后，

$$
\mathrm{Teich}^{\beta}(\overline{\mathbb D},p)
\cong S^1\backslash\mathrm{Diff}^+(S^1),\qquad\beta>0.
$$

它作为 homogeneous space 不依赖 $\beta$。特别地，$\beta=1$ 时锥奇点可去，**标记点仍在**；只有进一步忘掉标记点，才是通常 $\mathrm{PSU}(1,1)\backslash\mathrm{Diff}^+(S^1)$ 的无标记圆盘。

## 2. 先固定 Virasoro normalization（§2）

取 lift $f:\mathbb R\to\mathbb R$，$f'>0$、$f(x+2\pi)=f(x)+2\pi$。论文用 Hill operator $\partial_x^2+T(x)$，其 right coadjoint action 是

$$
T\mapsto T_f=T(f)(f')^2+\frac12\mathcal S(f),
\qquad \mathcal S(f)=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2.
$$

所以原点常数 $T_\beta=\beta^2/4$ 变为

$$
T_f=\frac{\beta^2}{4}(f')^2+\frac12\mathcal S(f).
$$

这不是使用常见 $-c/12$ Schwarzian 系数的 stress tensor normalization。线性化 $f=x+\varepsilon v$ 给

$$
\delta_vT_\beta=\frac12(v'''+\beta^2v').
$$

Mathematica 已复算线性化，并核对 $1,\cos\beta x,\sin\beta x$ 解相应 stabilizer ODE。周期条件才决定哪些解属于 circle vector fields：

- $\beta\notin\mathbb Z_{>0}$ 时，只有常数解周期，stabilizer 为 $S^1$。
- $\beta=n\in\mathbb Z_{>0}$ 时，另有 $\cos nx,\sin nx$，stabilizer 增为圆周上作用的 $n$ 重覆盖 $\mathrm{PSU}^{(n)}(1,1)$。

归一化基 $X_0=\partial_x/n$、$X_c=\cos nx\,\partial_x/n$、$X_s=\sin nx\,\partial_x/n$ 满足 $[X_0,X_c]=-X_s$、$[X_0,X_s]=X_c$、$[X_c,X_s]=X_0$；三式已显式复算。这识别的是 Lie algebra，覆盖次数还需全局群映射。

## 3. Boundary covering group 不等于 bulk 全局等距群（§§2.2、3.2）

$\mathrm{PSU}^{(n)}(1,1)$ 在 $|z|=1$ 上作用为

$$
z\mapsto\left(\frac{az^n+b}{\bar b z^n+\bar a}\right)^{1/n},
\qquad |a|^2-|b|^2=1,
$$

根的 $n$ 个分支给覆盖。设 $\mu_n(z)=z^n$，则 $\mu_n(gz)=\Pi_n(g)\mu_n(z)$，$\Pi_n$ 是投影到 Möbius group 的映射。角向 lift 形式为 $F=nf$，它满足 $F(x+2\pi)=F(x)+2\pi n$；次数 $n$ 的局部 diffeomorphism 不是普通 circle diffeomorphism，但与后者的 $\mathbb Z_n$ quotient 对应。于是

$$
\mathcal O^{(n)}\cong
\mathrm{PSU}^{(n)}(1,1)\backslash\mathrm{Diff}(S^1)
\cong\mathrm{PSU}(1,1)\backslash\mathrm{Diff}^{(n)}(S^1).
$$

内部却不能把所有这些变换当作全局等距变换。对 $w=z^n$，目标 Möbius vector field 的常数部分 $\delta w=b$ 拉回为 $\delta z=b/(nz^{n-1})$；$n>1$ 时在 tip 发散。它在 punctured disk 上局部有定义，但某些积分曲线有限参数内撞到 puncture，不完备。故完整的边界 covering-group action 不提升为该 punctured disk 上的完整等距群。

这解释了为什么 metric quotient 一直只有 $S^1$，而不是在整数点突然自动变成 exceptional orbit。后者必须从 presymplectic kernel 的进一步约化获得。

## 4. 明确的 coframe、flat connection 与 monodromy（§4.1、§4.2.1）

按作者的 Cartan 号差

$$
d\alpha_1=\sigma\wedge\alpha_2,\qquad
d\alpha_2=-\sigma\wedge\alpha_1,
\qquad
A=\frac12\begin{pmatrix}\alpha_2&\alpha_1+\sigma\\\alpha_1-\sigma&-\alpha_2\end{pmatrix}.
$$

模型 coframe 和 spin connection 为

$$
\alpha_1=\frac{2\beta r^\beta}{1-r^{2\beta}}dx,
\quad\alpha_2=-\frac{2\beta r^{\beta-1}}{1-r^{2\beta}}dr,
\quad\sigma=\beta\frac{1+r^{2\beta}}{1-r^{2\beta}}dx.
$$

从而

$$
A^\beta_r=\begin{pmatrix}-\frac{\beta r^{\beta-1}}{1-r^{2\beta}}&0\\0&\frac{\beta r^{\beta-1}}{1-r^{2\beta}}\end{pmatrix},\qquad
A^\beta_x=\begin{pmatrix}0&\frac\beta2\frac{1+r^\beta}{1-r^\beta}\\-\frac\beta2\frac{1-r^\beta}{1+r^\beta}&0\end{pmatrix}.
$$

可直接计算 $\partial_rA_x+[A_r,A_x]=0$。更强的显式 trivialization 是

$$
G^\beta=
\begin{pmatrix}\cos(\beta x/2)&\sin(\beta x/2)\\-\sin(\beta x/2)&\cos(\beta x/2)\end{pmatrix}
\begin{pmatrix}\sqrt{\frac{1-r^\beta}{1+r^\beta}}&0\\0&\sqrt{\frac{1+r^\beta}{1-r^\beta}}\end{pmatrix},
\qquad A^\beta=(G^\beta)^{-1}dG^\beta.
$$

$G(x+2\pi)=M_\beta G(x)$，其中 $M_\beta=h_{-2\pi\beta}$、$h_t=\exp(tJ/2)$、$J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$。这是一种带固定 monodromy 的 pure-gauge 表示，不是单值的全局 gauge trivialization。在 SL lift 中整数 $\beta=n$ 给 $M_n=(-1)^n\mathbf1$，投到 PSL 后中心不可见。

Mathematica 对 radial、angular 两分量及 flatness 的矩阵残差均得到零。化简 angular 分量时明确取正根 $d=\sqrt{(1-t)/(1+t)}$、$t=r^\beta\in(0,1)$，另一对角元为 $1/d$；没有用不带条件的 PowerExpand 消除根号。

一般 metric 先由保 $p$ 的 diffeomorphism $\varphi$ 拉回，再做在外边界为零的 coframe rotation $h_\theta$，于是 $G=\varphi^*G^\beta h_\theta$。为消除整体旋转歧义，作者把 $L=d_p\varphi\in\mathrm{GL}^+(2,\mathbb R)$ 作 $L=QT$ 的 QR 分解，并用 $Q^{-1}$ 固定 $L$ 为正对角 upper triangular。该全局 section 是下面 tip 公式选代表的依据。

## 5. Atiyah–Bott 形式为何必须算两个边界（§4.2.2）

采用 trace 配对和

$$
\omega_{\rm AB}=\frac12\int\mathrm{Tr}(\delta A\wedge\delta A).
$$

这里同时有场空间外积和曲面形式外积，$\delta$ 是场空间微分。令 $\Xi=\delta GG^{-1}$，则

$$
\delta A=G^{-1}d\Xi G,
\quad
\omega_{\rm AB}^{\varepsilon,R}
=\frac12\oint_{r=R}\mathrm{Tr}(\Xi d\Xi)
-\frac12\oint_{r=\varepsilon}\mathrm{Tr}(\Xi d\Xi).
$$

减号来自 annulus 的内边界定向。尽管 $\Xi$ 只按 $M_\beta$ 共轭准周期，trace 组合周期；这里固定 $\beta$，没有额外 $\delta M_\beta$ seam 项。让锥角本身也变分，不在该计算中。

### Tip 不是零贡献

在 real blow-up 的 tip circle，$\tilde x=\arg L(\cos x,\sin x)^T$，$\theta_0$ 不依赖角度，

$$
G_0=h_{-\beta\tilde x}h_{\theta_0},\qquad
\omega_{\rm in}=\frac{\beta^2}{4}\int_0^{2\pi}\delta\tilde x\wedge\partial_x\delta\tilde x\,dx.
$$

$\delta\theta_0$ 的项因总角导数积分为零而消失。置 $L=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$、$\Delta=ad-bc>0$，从

$$
\delta\tilde x=(-\sin\tilde x,\cos\tilde x)(\delta LL^{-1})
\binom{\cos\tilde x}{\sin\tilde x}
$$

算角积分可得

$$
\begin{aligned}
\omega_{\rm in}&=\frac{\pi\beta^2}{4}\mathrm{Tr}(J\delta LL^{-1}\wedge\delta LL^{-1})\\
&=\frac{\pi\beta^2}{4\Delta^2}
(d\delta a-c\delta b+b\delta c-a\delta d)
\wedge(-b\delta a+a\delta b+d\delta c-c\delta d).
\end{aligned}
$$

其几何变量是 tip complex structure $I(p)=L^{-1}JL$，不是单纯一个数值 cone angle。它是该有限维 coadjoint orbit 的 KKS form 的拉回乘常数。独立复算在 $L=\mathbf1$ 的 $(\delta a,\delta b)$ 方向给角积分 $\pi$、trace commutator 为 1，核对了此对方向的 $\pi\beta^2/4$ 系数；一般 $L$ 的完整积分采用来源结果。

### 外边界的 normal jets 如何保留下来

记 $\varrho=1-r$。为不与度规和矩阵 entries 混淆，将源文的边界函数 $g,h$ 改记 $\gamma,\eta$：

$$
\tilde r=1-\varrho\gamma(x)+O(\varrho^2),\quad
\tilde x=f(x)+O(\varrho),\quad
\theta=\varrho\eta(x)+O(\varrho^2),\qquad\gamma>0.
$$

作者从 $G=e^{-\beta\tilde xJ/2}e^{-sH}e^{\theta J/2}$、$H=\mathrm{diag}(1,-1)$、$s=\frac12\log[(1+\tilde r^\beta)/(1-\tilde r^\beta)]$ 计算边界项。虽然 $s$ 发散，

$$
\delta s=-\frac12\delta\log\gamma+O(\varrho),\quad
\cosh2s=\frac1{\beta\varrho\gamma}+O(1).
$$

因此 rotation 的 $O(\varrho)$ 变分与后者相乘留下有限 mixed term。不能因 $\theta|_\partial=0$ 就提前删掉所有 rotation 贡献。最终

$$
\omega_{\rm out}=\int_0^{2\pi}\left[
\frac14\delta\log\gamma\wedge\partial_x\delta\log\gamma
-\frac12\delta\left(\frac{f'}\gamma\right)\wedge\delta\eta
-\frac{\beta^2}{4}\delta f\wedge\delta f'\right]dx.
$$

裸 $\omega_{\rm AB}=\omega_{\rm in}+\omega_{\rm out}$ 一般 **不直接 descend** 到只保边界参数的 Teichmüller space。paper 的最终对象不是把 tip integral 默认为零，而是明确使用 $\omega_{\rm AB}-\omega_{\rm in}$，然后施加下述 DS 条件。

## 6. DS normalization 实际消去了哪个 mixed term（§4.2.3）

用 singular gauge matrix $r_{\rm DS}=\mathrm{diag}(\varrho^{-1/2},\varrho^{1/2})$，定义 $B=r_{\rm DS}^{-1}Ar_{\rm DS}+r_{\rm DS}^{-1}dr_{\rm DS}$。其 boundary pullback 为

$$
\iota^*B=\begin{pmatrix}
(\gamma'+\eta f')/(2\gamma)&f'/\gamma\\
*&-(\gamma'+\eta f')/(2\gamma)
\end{pmatrix}dx.
$$

DS 要求右上为 1、对角为零，所以实际需要

$$
\gamma=f',\qquad\eta=-\frac{f''}{f'}.
$$

这些条件可用 boundary collar 内的、边界逐点固定的 diffeomorphism 和 rotation 完成，不影响 tip。此时 $\delta(f'/\gamma)=0$，mixed term 才消失，留下

$$
q^*\omega_\beta=\frac14\int_0^{2\pi}\left[
\delta\log f'\wedge\partial_x\delta\log f'
+\beta^2\delta f'\wedge\delta f\right]dx.
$$

剩下的 lower-left coefficient 是 $-T_f$，其中 $T_f=\beta^2(f')^2/4+\mathcal S(f)/2$。它恰好是常数 Hill potential 的 coadjoint transform。也可用 projective developing coordinate 检查：Mathematica 给

$$
\mathcal S\!\left(\tan\frac{\beta f}2\right)
=\mathcal S(f)+\frac{\beta^2}{2}(f')^2,
$$

因此 $T_f=\frac12\mathcal S(\tan(\beta f/2))$，在各无 pole 的 projective chart 中成立。

闭性由原构造和最终表达式可见。对残余 $f\mapsto f+c$，第一项无变化，收缩第二项给 $-\beta^2\int\delta f'/4=0$，故形式 basic，确实 descend 到 $S^1\backslash\mathrm{Diff}(S^1)$。这一步是具体 quotient 检验，不能只援引“群作用保持二形式”。

## 7. 整数角的额外 kernel 可以逐模读出

在 $f=x$，令两个切向量为周期函数 $u,v$，则

$$
\omega_\beta(u,v)=\frac14\int_0^{2\pi}
[u'v''-v'u''+\beta^2(u'v-v'u)]dx
=-\frac12\int_0^{2\pi}u(v'''+\beta^2v')dx.
$$

分部积分无边界项依赖其周期性。对 $u=\cos kx,v=\sin kx$，Mathematica 的一般整数 $k\geq1$ 积分是

$$
\boxed{\ \omega_\beta(\cos kx,\sin kx)=\frac\pi2k(k^2-\beta^2)\ }.
$$

常数方向先由 $S^1$ quotient 去掉。非整数 $\beta>0$ 时其余 Fourier pair 非零，形式 weakly nondegenerate，给相应 elliptic orbit 的 symplectic form。$\beta=n$ 时恰好多出 $k=n$ 的两个实零模，故 $\omega_n$ 在原 Teichmüller space 上只 presymplectic。

进一步 quotient 的投影为

$$
\pi_n:S^1\backslash\mathrm{Diff}(S^1)
\longrightarrow\mathrm{PSU}^{(n)}(1,1)\backslash\mathrm{Diff}(S^1),
\qquad \omega_n=\pi_n^*\omega_{\rm KKS}^{(n)}.
$$

两条丢掉的实方向是 stabilizer algebra 相对于 rotations 的差，不是两个传播不稳定模。在 $F=nf$ 变量中

$$
q^*\omega_n=\frac14\int[\delta\log F'\wedge\partial_x\delta\log F'+\delta F'\wedge\delta F]dx,
$$

$n$ 从局部公式的系数移到 $F$ 的 winding／准周期条件里，不能因为公式看起来与 $n=1$ 相同就删除覆盖数据。

rigid-rotation Hamiltonian 的论文归一化为

$$
H_\beta[f]=\int_0^{2\pi}\left[\frac{\beta^2}{4}(f')^2+\frac12\mathcal S(f)\right]dx
=\frac14\int_0^{2\pi}\left[\beta^2(f')^2-\left(\frac{f''}{f'}\right)^2\right]dx.
$$

最后等式用周期分部积分。这个号差下不要直接称它为正的物理 AdS 能量；物理 stress normalization 还需转换。

## 8. 对 AdS₃ 边界约化与区域 sewing 的转换

作为一个**另行声明的物理记号对照**，若采用

$$
\delta_v\mathcal L=v\mathcal L'+2v'\mathcal L-\frac c{12}v''',
\qquad Q_v=\frac1{2\pi}\int v\mathcal L\,dx,
$$

则应取 $\mathcal L=-cT/6$。因此常数背景 $\mathcal L_\beta=-c\beta^2/24$，$\beta=1$ 是 cylinder vacuum 的 $-c/24$。若 KKS／Hamiltonian 收缩的整体号也与本文保持同一约定，则相应二形式与 Hamiltonian 同乘 $-c/(12\pi)$；改变 cut orientation 或 Hamiltonian 收缩号时须一起调整。这里 $c$ 并非论文从这个二维模型算出的 Brown–Henneaux central charge；在具体 AdS₃ theory 中还需通过作用量的 CS level／$G,\ell$ 归一化确定。

可复用的三步是：先给允许的 cone metrics 与标记点数据；再保留并计算 tip 和 ideal-boundary 两贡献；最后决定哪些 corner 数据／coframe normal jets 被固定或去掉，才读取 boundary orbit。只给 Virasoro algebra 或指出一个 Möbius stabilizer，都不能替代这条实际映射。

本文也没有构造两个任意区域的 sewing kernel、量子 inner product 或 defect 的 unitary Hilbert space。尤其 $\beta=n>1$ 的 exceptional orbit 是数学上良好的 symplectic quotient，不自动代表可接受的正能量 AdS₃ sector。$\beta=0$ 不在假设内，不能将上述锥角结论不加说明地推广到 cusp。

本次独立检查支持模型内部 $K=-1$、给定 $G$ 的两分量与 flatness、DS leading coefficients $1,-\beta^2/4$、Schwarzian 映射、stabilizer brackets、Fourier kernel 和一个 tip coefficient。一般 coframe 的完整 outer-boundary 极限与一般 $L$ 的 tip 积分按来源推导解释，未独立逐项重算；uniformization／Schwarz lemma 与全局 Lie-group covering 分类作为论文的明确输入使用。没有发现会改变本次推荐的反例。
