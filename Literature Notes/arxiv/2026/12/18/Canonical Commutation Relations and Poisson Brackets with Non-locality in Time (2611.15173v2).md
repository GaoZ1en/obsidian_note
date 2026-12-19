---
paper id: 2611.15173v2
title: Canonical Commutation Relations and Poisson Brackets with Non-locality in Time
authors:
  - Yasu Gen
  - Hiroaki Matsunaga
  - Jojiro Totsuka
publication date: 2026-12-17T11:35:08Z
abstract: |-
  对含固定时间平移的双线性模型，从有限时间变分重建守恒辛形式，以对称模截断求正时间 Poisson 括号，并在相关函数匹配条件下由 Schwinger–Dyson 方程恢复对易子期望。正时间的跳跃发生在位移后的等时点；固定平移的零耦合极限不等于自由理论。新版还求出负时间模和的分布极限。
comments: "24 pages, 2 figures"
url: https://arxiv.org/abs/2611.15173v2
summary: "新版附录 B 将负时间模和与接触项联系起来；利用每个有限截断满足的延迟方程，还可直接证明跨过零点的弱极限。"
tags: []
---

# 从有限时间段的辛势到跨零点的分布括号

[11 月 13 日的 v1 笔记](<../../11/13/Canonical Commutation Relations and Poisson Brackets with Non-locality in Time (2611.15173v1).md>) 留下一个问题：把正时间对易子按齐次方程向后延拓，是否真的得到经典模和？[v2 附录 B、C](https://arxiv.org/html/2611.15173v2) 证明了 $s<0$ 上的分布对应。两个开半轴上的等式本身不固定 $s=0$ 处的接触项。下文用同一截断给出包含零点的证明。量子侧施加全轴齐次延迟方程仍是附加假设。

## 时间截断只切积分变量（§2.1–2.2）

令 $\ell=\sigma/2>0$，$a,a^\dagger$ 是独立复场，$\delta b=0$。作用量
$$
S_{[\tau_0,\tau]}=\int_{\tau_0}^\tau dt\,[i a^\dagger(t-\ell)\dot a(t+\ell)+\lambda b(t)a(t)a^\dagger(t)]
$$
依赖区间外的历史。在整条实线上作紧支撑变分；有限段只用来读出端点势，并非单独在两个时刻固定场值的 Dirichlet 问题。动能变分为
$$
[i a^\dagger(t-\ell)\delta a(t+\ell)]_{\tau_0}^\tau
+i\int_{\tau_0-\ell}^{\tau-\ell}\dot a(u+\sigma)\delta a^\dagger(u)du
-i\int_{\tau_0+\ell}^{\tau+\ell}\dot a^\dagger(u-\sigma)\delta a(u)du.
$$
把两积分都换回 $[\tau_0,\tau]$，体项对应
$$
E_{a^\dagger}(u)=i\dot a(u+\sigma)+\lambda b(u)a(u),\quad
E_a(u)=-i\dot a^\dagger(u-\sigma)+\lambda b(u)a^\dagger(u).
$$
离壳端点势差是 $\vartheta_\tau-\vartheta_{\tau_0}$，其中
$$
\begin{aligned}
\vartheta_\tau={}&i a^\dagger(\tau-\ell)\delta a(\tau+\ell)
-i\int_\tau^{\tau+\ell}\dot a^\dagger(u-\sigma)\delta a(u)du\\
&-i\int_{\tau-\ell}^\tau\dot a(u+\sigma)\delta a^\dagger(u)du.
\end{aligned}
$$
没有空间壁和独立 corner。按库中 $\Omega=\delta\vartheta$ 取变分，再限制在线性化解上，两个带状积分分别给 $(-i)(-i)\lambda$ 与 $-(-i)i\lambda$，故
$$
\Omega_\tau=i\delta a^\dagger(\tau-\ell)\wedge\delta a(\tau+\ell)
-\lambda\int_{\tau-\ell}^{\tau+\ell}b\,\delta a^\dagger\wedge\delta a\,du.
$$
首项求导为 $\lambda[b\delta a^\dagger\wedge\delta a]_{\tau-\ell}^{\tau+\ell}$，抵消积分端点。若分段时沿用同一整段历史，内端点势直接相消；只认同切口点值则连 $\vartheta$ 的第一项都未必相同。

## 有限维反演及正时间求和（§2.3、附录 A）

以下取 $b=1,\lambda,\sigma>0$。令 $D(k)=k-\lambda e^{-i\sigma k}$，$k_n=W_n(i\lambda\sigma)/(i\sigma)$。取 $a=\sum\alpha_n e^{ik_nt}$，$a^\dagger=\sum\beta_n e^{-ik_nt}$，先限于 $|n|\le N$。非对角项除去公因子 $ie^{i(k_n-k_m)\tau+i(k_n+k_m)\ell}$ 后为
$$
1-\lambda\frac{e^{-ik_n\sigma}-e^{-ik_m\sigma}}{k_n-k_m}=0.
$$
对角项则为 $C_n=i e^{ik_n\sigma}-\lambda\sigma=i e^{ik_n\sigma}D'(k_n)$。$D'=0$ 在根处要求 $k=i/\sigma,\lambda=i/(e\sigma)$，排除。故 $\Omega_N=\sum C_n\delta\beta_n\wedge\delta\alpha_n$，$\{\alpha_n,\beta_m\}_N=\delta_{nm}/C_n$。以 $s=t-t'$ 记
$$
P_N(s)=\{a_N(t),a_N^\dagger(t')\}_N
=\sum_{|n|\le N}\frac{e^{ik_n(s-\sigma)}}{i(1+i\sigma k_n)}.
$$
这是先限制辛形式、再求逆，未假定全部历史空间已有唯一辛逆。

根满足 $\sigma\operatorname{Im} k_n=\log(|k_n|/\lambda)$，$\operatorname{Re}(k_n,k_{-n})=(2\pi n,-2\pi n+\pi)/\sigma+o(1)$（$n\to+\infty$）。取 $L=(2\pi N+\pi/2)/\sigma,H=M\log(\sigma L)/\sigma$，下边 $-i\gamma$，$\gamma>\lambda e^{-\gamma\sigma}$。附录 A 的矩形正向围道正好包含截断的根。留数给
$$
P_N(s)=-\frac1{2\pi}\oint\frac{e^{iks}}{k e^{i\sigma k}-\lambda}\,dk.
$$
固定 $s>0$，$M>\max(1,\sigma/s)$，顶边为 $O(Le^{-sH})$。竖边因 $e^{\mp i\sigma L}=\mp i$，$|D(\pm L+iy)|$ 下界可取常数倍 $L+\lambda e^{\sigma y}$；分界 $y=\log(L/\lambda)/\sigma$ 两侧积分均趋零。下边展开 $1/D=\sum_{m\ge0}\lambda^m e^{-im\sigma k}/k^{m+1}$，除首项外有 $O(|k|^{-2})$ 可积上界。核 $e^{ikx}/k^{m+1}$ 在 $x>0$ 向上闭合，取零点留数；$x<0$ 向下闭合为零。$m=0,x=0$ 给 $\lim\arctan(L/\gamma)/\pi=1/2$。于是
$$
P_R(s)=-i\sum_{m\ge0}\frac{(i\lambda)^m}{m!}[s-(m+1)\sigma]^m\Theta(s-(m+1)\sigma).
$$
此处 $P_R$ 已在非正时间补零；只有 $s>0$ 时才直接等于上述点态极限。

## 接触项来自哪一个插入（§3）

无规范对称性。$\phi^I=(a,a^\dagger)$，反场次数 $-1$；对 $e^{iS/\hbar}$，$Q_\hbar=\int(E_I-i\hbar\delta/\delta\phi^I)\delta^L/\delta\phi_I^*$。作用量 Hessian 对称使圆括号内算符对易，反场导数反对易。故 $Q_\hbar^2=0$，而
$$
Q_\hbar(\phi_I^*(u)F)=E_I(u)F-i\hbar\,\delta F/\delta\phi^I(u).
$$
取 $I=a^\dagger,u=t-\sigma,F=a^\dagger(t')$，要求期望在 $Q_\hbar$-正合项上为零，得到时序函数的方程
$$
iG'(s)+\lambda G(s-\sigma)=i\hbar\delta(s-\sigma).
$$
这里用平移不变性。设反序函数 $G_<(s)=\langle\hat a^\dagger(0)\hat a(s)\rangle$ 在正时间各开区间满足齐次延迟方程。$B=G-G_<$ 在 $s>0$ 是对易子期望；$0<s<\sigma$ 时两个延迟项都是 $G_<(s-\sigma)$，所以 $B'=0$。$s>\sigma$ 时才有 $B'=i\lambda B(s-\sigma)$。两种排序在匹配点附近有界，则积分给 $[G]_{s_0}=\hbar\mathbf1_{s_0=\sigma}$。再要求 $G_<$ 在 $0,\sigma,2\sigma,\ldots$ 连续，才有 $B(0^+)=0$，$[B]_\sigma=\hbar$。递推得
$$
B=0,\quad\hbar,\quad\hbar[1+i\lambda(s-2\sigma)]
$$
依次在前三个开区间成立；逐段积分恰为 (3.23) $B=i\hbar P_R$。SD 不定跳点本身的值。$A(u)=a(u+\ell),\bar A(v)=a^\dagger(v-\ell)$ 的动能是局域的，$s=u-v+\sigma$，故跳跃发生在 $u=v$。

## 新版的负时间证明与跨零点的补充

**原文 (B.1)–(B.10)。** 设 $\varphi\in C_c^\infty((-j\sigma/2,0))$，奇数 $j\ge3$，$J=(j+1)/2$，$\Phi(k)=\int e^{iks}\varphi(s)ds$，$q=k e^{i\sigma k}$。先配对再取极限。下边向下闭合无极点；竖边 $|q-\lambda|\ge\lambda/2$，分部积分 $r$ 次给 $O(N^{jM/2-r})$，取 $r>jM/2$。顶边 $q=O(N^{1-M})$，用有限恒等式
$$
\frac{1}{q-\lambda}=-\frac1\lambda\sum_{m=0}^{J-1}(q/\lambda)^m+\frac{(q/\lambda)^J}{q-\lambda}.
$$
余项中 $s+J\sigma>\sigma/2$，分部积分 $J+2$ 次后 $|q^J\Phi|\le\|\varphi^{(J+2)}\|_1 e^{-\sigma H/2}/|k|^2$。余下整函数移到实轴，顶边由右至左，系数为 $-1/(2\pi\lambda^{m+1})$。Fourier 反演给 $\int k^m e^{im\sigma k}\Phi(k)dk/(2\pi)=i^m\varphi^{(m)}(-m\sigma)$，因此
$$
P_N\longrightarrow-\frac1\lambda\sum_{m\ge0}(-i/\lambda)^m\delta^{(m)}(s+m\sigma),\qquad s<0.
$$
此处 $m=0$ 对所有这些测试函数为零。附录 C 另取全轴齐次方程 $iB'_{\rm ext}+\lambda B_{\rm ext}(s-\sigma)=0$，由 $B_{\rm ext}(s)=-(i/\lambda)B'_{\rm ext}(s+\sigma)$ 向后生成相同的系数，包括零点项。

**本笔记的全轴证明。** 对任意支撑在 $[-T,T]$ 的测试函数，根方程使 $e^{-i\sigma k_n}=k_n/\lambda$。每个模配对后满足
$$
\left|\frac{k_n\Phi(k_n)}{i\lambda(1+i\sigma k_n)}\right|
\le C_{T,r}\|\varphi^{(r)}\|_1(1+|n|)^{T/\sigma-r}
$$
（略去有限个小根）。这是因为 $r$ 次分部积分给 $|k_n|^{-r}$，指数增长仅为 $(|k_n|/\lambda)^{T/\sigma}$。取 $r>1+T/\sigma$，得到全轴 $\mathcal D'$ 收敛，涂抹后甚至绝对可和。正半轴的弱极限确为 $P_R$：在 $[a,b]\subset(0,\infty)$ 统一取 $M>\max(1,\sigma/a)$，竖边用 $a$ 控制 $y>0$ 部分，顶边也一致消失；下边首项在配对后按 Fourier 反演，余项绝对可积。

每个有限和都满足 $iP_N'+\lambda P_N(s-\sigma)=0$，分布微分和平移连续，故极限也满足。若两个全轴解在正半轴相同，差 $U(s)=-(i/\lambda)U'(s+\sigma)$ 先在 $(-\sigma,\infty)$ 消失，再逐次向左推出处处为零。由 $P_R$ 在 $\sigma$ 跳 $-i$，第一步便强制 $-\delta(s)/\lambda$，因此
$$
\boxed{\lim_N P_N=P_R-\frac1\lambda\sum_{m\ge0}(-i/\lambda)^m\delta^{(m)}(s+m\sigma)\quad\text{in }\mathcal D'(\mathbb R).}
$$
接触项局部有限，$iP_R'+\lambda P_R(s-\sigma)=\delta(s-\sigma)$ 被首项的延迟抵消，后续系数逐项相消。量子延拓 (C.4) 除以 $i\hbar$ 正是此式。它已超出 §3.2 的有界性假设，不能当作那个推导中实际使用的有界相关函数。

## 极限与模约化（§4–5）

严格 $\lambda=0$ 只有常数解，$\Omega=i\delta\beta\wedge\delta\alpha$，即库中自由模归一化。固定 $\sigma>0$ 后令 $\lambda\downarrow0$，正时间逐段有限和却只剩 $\hbar\Theta(s-\sigma)$。在 $(0,\sigma)$ 主根贡献趋于 $\hbar$，其余根合计趋于 $-\hbar$；只保留主根改变了观测量的括号。全轴极限更坏：取支撑在 $(-\sigma/2,\sigma/2)$、原点值一的探针，经典配对恰为 $-1/\lambda$。

反过来固定 $s>0$ 令 $\sigma\downarrow0$，级数由 $\hbar(\lambda s)^m/m!$ 控制，得 $\hbar e^{i\lambda s}$；先令 $s\downarrow0$ 则总为零。这里可移用于 AdS 模展开的是先固定探针空间、再问截断辛逆是否收敛的步骤。复频两套独立坐标既没有给出正频实结构，也没有构造正定物理内积。
