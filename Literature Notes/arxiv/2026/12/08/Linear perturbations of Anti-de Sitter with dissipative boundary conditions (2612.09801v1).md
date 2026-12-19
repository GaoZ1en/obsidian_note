---
paper id: 2612.09801v1
title: Linear perturbations of Anti-de Sitter with dissipative boundary conditions
authors:
  - Andrea Nützi
publication date: 2026-12-06
abstract: |-
  Using a Maurer–Cartan reformulation regular at the timelike conformal boundary of AdS₄, the author proves inverse-polynomial decay for linearized Einstein evolution with dissipative Weyl boundary data. The decay power improves with the regularity of the initial data. A gauge gives a noncharacteristic symmetric hyperbolic curvature equation with propagating constraints, and exponentially damped transport of the frame and connection transfers the curvature decay to metric data.
comments: ""
url: https://arxiv.org/abs/2612.09801v1
summary: "给出 AdS₄ 耗散边界的显式 helicity 投影与外向通量估计，适合界定哪些边界数据不能直接用封闭 AdS 模式量子化。"
tags: []
---

# 耗散边界下如何从 Weyl 曲率控制线性化度规

[arXiv v1](https://arxiv.org/pdf/2612.09801v1)（PDF 页与印刷页相同）。问题不是重复证明曲率变小，而是找到可从初边值数据控制的**整套**线性化解：Weyl 曲率、标架、联络与约束。AdS 半径取一，$\mathrm{Ric}(g)=-3g$、号差 $(-+++)$。在 $M=\mathbb R_\tau\times S^3_+$ 上 $r=\xi^4>0$，$g_{\rm AdS}=r^{-2}g_E$，$g_E=-d\tau^2+g_{S^3}$；$\mathscr I=\{r=0\}$ 是 timelike 固定边界。下文 $r$ 是 defining function，不是光学半径。

## 把标架和曲率分开，但保留重建度规的映射（§2）

用 $\mathfrak l^k=\Omega^k\otimes\mathfrak K_{\rm AdS}$ 记录标架/联络，十个 AdS Killing 矢量延伸到闭半球、且与 $\mathscr I$ 相切；线性微分 $d_{\mathfrak l}=d_{\rm dR}\otimes1$，anchor 在函数上为 $\rho_{\mathfrak l}(\omega\otimes\zeta)f=\omega\zeta[f]$。括号除了 $[\zeta,\zeta']$ 还有 Killing 矢量对系数形式的 Lie 导数；这一点使基变换后的非线性主部不是十套常系数方程。Weyl 复形 $\mathcal I^2$ 是 $\star_{[g_E]}=\pm i$ 的二形式各自取对称无迹平方、乘源文的 $(-1)$-density 后取互为共轭的实子空间（实秩十）。后两级是三、四形式值的同手征二形式（三级还去迹），$d_\mathcal I$ 按共形平坦代表的 Levi–Civita 外导数构造，线性化方程的曲率部分即 Bianchi。记 $\sigma:\mathcal I^k\to\mathfrak l^k$ 为源文 Def. 6 的链嵌入：在一点把二形式识别成 **在该点为零、但有指定无穷小 Lorentz 转动的一支 Killing 场**，再保留第一个形式因子。于是 $\rho_{\mathfrak l}\sigma=0$，$d_{\mathfrak l}\sigma=\sigma d_\mathcal I$（Lemma 5）；后一恒等式使方程自身也有一个微分。

具体地，$\mathfrak g^k=\mathfrak l^k\oplus\mathcal I^{k+1}$，$d_{\mathfrak g}(v,w)=(d_{\mathfrak l}v-(-1)^{k+1}\sigma w,d_\mathcal I w)$。交叉项在 $d_{\mathfrak g}^2$ 为 $(-1)^k(d_{\mathfrak l}\sigma-\sigma d_\mathcal I)w$，为零。非线性 (8) 的第一分量是 $d_{\mathfrak l}u_0+\tfrac12[u_0,u_0]_{\mathfrak l}=\sigma(u_\mathcal I)$，第二分量是 $d_\mathcal I u_\mathcal I+[u_0,u_\mathcal I]_\mathcal I=0$。线性化给三角系统：$d_\mathcal I u_\mathcal I=F_\mathcal I$ 先解，再解 $d_{\mathfrak l}u_0=\sigma(u_\mathcal I)+F_0$；强迫必须满足 $d_{\mathfrak g}F=0$。

对 $u_0=\sum\omega_\ell\otimes\zeta_\ell$，令 $F_{u_0}(V)=\sum\omega_\ell(V)\zeta_\ell$。以 $(1+F_{u_0})$ 把背景正交标架 $\not X_\mu$ 送到 $E_\mu$，则 $g^{-1}=(1+F_{u_0})^{\otimes2}g_{\rm AdS}^{-1}$。只要逐点可逆，$g$ 是 Lorentz metric；对壳内的框架联络先由 (70) $[E_\mu,E_\nu]=(\Gamma^\gamma_{\mu\nu}-\Gamma^\gamma_{\nu\mu})E_\gamma$ 得无挠，继而 (72) 是

$$R_{\mu\nu\alpha\beta}=4w_{\mu\nu\alpha\beta}+\eta_{\mu\beta}\eta_{\nu\alpha}-\eta_{\nu\beta}\eta_{\mu\alpha}.$$

收缩 $\eta^{\mu\alpha}$，无迹 $w$ 不贡献，背景项给 $(1-4)\eta_{\nu\beta}$；于是 $\mathrm{Ric}=-3g$，$w$ 正是该标架中 $W/4$。反向从 $g$ 选正交标架及 Levi–Civita 联络重建 $u_0,u_\mathcal I$；Weyl 的第二方程随 torsion-free Bianchi 和常 Ricci 成立（Props. 3–4）。这在开半球是非线性等价，不自动给出正则的非线性 IBVP。在线性层次可直接用

$$\delta(r^{-2}g^{-1})^{ab}=F^a{}_c\,g_E^{cb}+F^b{}_c\,g_E^{ac}$$

把 $u_0$ 的估计翻译为紧化逆度规估计；法向切性和 $F$ 正则意味着不必让 defining locus 漂移。Prop. 5 的独立非线性结论还要求 anchor 无挠、$\|u_0\|_\infty$ 小且 $\tau$ 可积：令 $v=(1+F_{u_0})^{-1}\dot\gamma$、$E=r^{-2}d\tau(v)$。$\nabla^{\rm AdS}d\tau=r^{-1}(d\tau\otimes dr+dr\otimes d\tau)$ 抵消 $d(r^{-2})$ 的背景项，故 $|d\log E/d\tau|\lesssim\|u_0\|_\infty$；有界能量给 $d\tau/ds$ 上界且 $|dr/ds|\lesssim r^2$，不能在有限仿射参数达到 $r=0$。这是给定满足假设的几何的完备性，不是由本文线性衰减推出真实非线性解。

## 外向 gauge 选择怎样把两个 incoming 分量显出来（§3）

用立体投影 $y^i=\xi^i/(1+r)$，$r=(1-|y|^2)/(1+|y|^2)$，$X_i$ 是 $-\partial_{y^i}$，$S=y^i\partial_{y^i}$。因此 $S r=-(1-r^2)$，$|S|^2_{g_E}=1-r^2$，$\mathrm{div}_{S^3}S=3r$。取 $T_q=\partial_\tau+qS$，$|T_q|^2=1-q^2(1-r^2)$，$q\in(1/2,1)$；它 timelike 且在 $\mathscr I$ 指向外。$u_0$ 的十个规范条件都是 $\iota_{T_q}\omega_\ell=0$，对模掉 $\ker\iota_{T_q}$ 的二形式方程取演化部分。Weyl 方程用 $T_q^\flat$ 乘法的伴随 $\widetilde\iota_{T_q}$ 定义 $\mathcal I_q^k$，由演化目标除以 $\mathcal I_q^3$；不对 $\mathcal I^2$ 额外除掉 Weyl 的物理分量。

在沿 $T_q$ 作 Lorentz boost 的正交架 $V_0=T_q/|T_q|,V_i$ 中，$E_\pm^a=(\theta^0\wedge\theta^a\pm i\theta^b\wedge\theta^c)/2$（$abc$ 循环）把每一手征表示成 spin 2 的无迹对称张量。写 $Z=\xi^i a^i_{\mathcal I,2}$，其中 $a^i_{\mathcal I,2}$ 是 §3.2 的主符号矩阵；在 $r=0$ 谱为 $-1,-1/2,0,1/2,1$，实化各重数二。可在北向旋转轴的模型中取 spin 1 生成元 $J$ 谱 $-1,0,1$，$Z$ 由 $(J\otimes1+1\otimes J)/2$ 限制到无迹对称平方；减去 trace 正好删一个零权。按 (128) 外法向 $d(-r)$ 的矩阵是 $(1-q^2)(q\mathbf1-Z)$；唯一负的权是 $Z=1$，故 (129) 的投影为

$$\Pi=\tfrac23 (Z+1)(Z+\tfrac12)Z(Z-\tfrac12),\qquad \Pi u_\mathcal I|_{\mathscr I}=0.$$

在五个特征值上此多项式为 $0,0,0,0,1$；不依赖 $q$，只杀自对偶的 helicity $+2$ 与反自对偶的 $-2$ 共两个**实**分量。允许边界迹上 $A^{\rm bd}$ 正定，是最大非负条件而非零通量的 reflecting condition。$q=1/2$ 留零本征值，不能用本文的非特征估计；演化约束的下一级谱 $q-1/2,q,q+1/2$ 都正，故误差方程不用再指定边界迹。初始角相容则不是只检查一次 $\Pi u=0$：将演化写为 $\partial_\tau v=Gv+f$，逐次作时间导数得到 $\Pi(G^n v_0+\sum_{\ell=0}^{n-1}G^\ell\partial_\tau^{n-1-\ell}f|_0)=0$（Def. 9），因为 $G,\Pi$ 时间无关。光滑解对应所有 $n$，有限阶正则只需相应有限阶。

## 能量、边界层损失和衰减（§§4.1–4.2）

令 $A^\mu X_\mu+L$ 是 Weyl 演化乘 $|T_q|^3$ 后在实基中的算子，$A^0$ 一致正，$A^\mu$ 对称。对 $v=u_\mathcal I$ 的系数，$j=v^T A^\mu v\,X_\mu$ 给

$$\mathrm{div}_{d\tau\,\mu_{S^3}}j=2v^Tf+v^T[\mathrm{div}(A^\mu X_\mu)-L-L^T]v.$$

(134) 的括号为 $-qr[(3-q^2(1-r^2))\mathbf1-6qZ+4q^2Z^2]$。把 $Z$ 值写成 $n\sqrt{1-r^2}$，$a=q\sqrt{1-r^2}$，中括号标量在 $n=\pm1,\pm1/2,0$ 分别是 $3(1\mp a)^2,\ 3(1\mp a),\ 3-a^2$，至少 $3(1-q)^2$。所以对 $f=0$ 的时空层积分给

$$E(\tau)+\int_{\tau_0}^{\tau}\!\int_{\mathscr I\cap M_t} v^TA^{\rm bd}v+3q(1-q)^2\int_{\tau_0}^{\tau}\!\int_{M_t}r|v|^2\le E(\tau_0),\qquad E=\int_{M_t}v^TA^0v.$$

时间端点是 $E(\tau)-E(\tau_0)$，空间边界的正号是耗散的关键；即使舍掉边界项，也只有带 $r$ 的体耗散，不能推导统一无损谱隙。近边界取 cutoff $\chi$，一维恒等式 $\int |\chi v|^2dr=-2\int r(\chi v)\cdot\partial_r(\chi v)dr$（$r=0$ 的显式因子令边界项为零），用 Cauchy–Schwarz 和有界测度系数得 $\|v\|_2^2\lesssim\int r(|v|^2+|\chi Sv|^2)$。非特征法向矩阵可逆，故 $\chi Sv$ 由时间/球面导数、$v$（及有源时 $f$）控制。$\partial_\tau$ 和包含 spin 旋转补偿的 $W_i=\epsilon_{ijk}L_{jk}/2+2J_{10}a^i_{\mathcal I,2}$ 同时与演化和投影交换，于是把零阶能量用于这几条切向导数后，$\int_0^\tau E(t)dt\lesssim\|v_0\|_{H^1}^2$。单调性又给 $\tau E(\tau)\le\int_0^\tau E$，开方即 $(1+\tau)^{-1/2}$，损失一阶初值。

高阶不是任意法向微分再施加 $\Pi$。Prop. 6 先在边界 collar 以方程回收法向导数，切向/时间能量沿层积分并迭代上述加权步骤；北极一侧则用 $X_i$ 和矩阵 $N_i$ 的交换后块系统。其承重项 $R_{ij}=X_i(A^j)-N_i^TA^j-A^j N_i$ 满足 $R+R^T\ge 2q(1-q)^2r\mathbf1$（Lemma 21），在离边界处恢复不退化的体阻尼；较低空间阶作为源，经指数卷积再对空间阶归纳（(161)–(168)）。最终 (20a) 对整数 $s,k\ge0$ 给 $\|u_\mathcal I(\tau)\|_{\not H^s}\lesssim (1+\tau)^{-k/2}\|u_\mathcal I(0)\|_{H^{s+k}}$（无源）；有源时另乘同一衰减因子后加 $\sum_{a=0}^k\int_0^{\max(1,\tau)}(1+t)^{(k-a)/2}\|F_\mathcal I(t)\|_{\not H^{s+a}}dt$。$\not H$ 是可含时间导数的适配基范数；初值端时间导数由演化换掉。$q$ 趋区间端点时不主张估计常数一致。

## 标架的阻尼与全约束回传（§§4.3–4.4）

对每个 Killing 系数，(180) 在 $T_q$-水平基中是 $(T_q+q)v_0=|T_q|^2 f_0$，$f_0$ 由 $\sigma(u_\mathcal I)+F_0$ 取演化分量。空间特征迹在初始球内向 $e^{-q\tau}y$ 回溯，因此不需要另给 incoming 标架数据。无源时 $v_0(\tau,y)=e^{-q\tau}v_0(0,e^{-q\tau}y)$；仅按压缩区域的 Jacobian 粗估 $L^2$ 反而会失去阻尼。对这个齐次例可用 $H^1\hookrightarrow L^6$：$e^{3q\tau/2}\|v_0(0)\|_{L^2(B_{e^{-q\tau}})}\lesssim e^{q\tau/2}\|v_0(0)\|_{L^6}$，乘原幅度给 $e^{-q\tau/2}$；一阶空间导数因 $[T_q,X_i]=-qX_i$ 还有一份振幅阻尼，同样给 $H^1$ 衰减。源文处理有源高阶改为 $v_0,X_i v_0$ 的联合对称系统，得到 (20b) 的 $e^{-\tau/64}$ 初值项及 $e^{-(\tau-t)/64}$ 卷积。比如卷积 $(1+t)^{-k/2}$ 时，在 $t=\tau/2$ 分开：前半指数小、后半取统一多项式界，故不改变衰减幂。于是该规范中的度规和联络随 Weyl 一起衰减。

这些估计不需先假定所有约束，但 Cor. 1 要解的是完整系统。取演化解的误差 $e=d_{\mathfrak g}u-F$；由 $d_{\mathfrak g}^2=0,\ d_{\mathfrak g}F=0$ 得 $d_{\mathfrak g}e=0$。它落在上面省去的角容许子空间；$d\tau\,e|_0=0$ 且该空间上 $d\tau$ 乘法单射，所以 $e|_0=0$。误差的 Weyl、再 de Rham 子系统都只有出流，唯一性依次给两者为零。在一般初值把 $u_0$ 拆成 $T_q$-水平部分加 $d\tau b$；后一项不改初始约束。先演化水平部分，再取初始 $b$ 的平滑延拓 $B$，加 $d_{\mathfrak l}(\tau\psi(\tau)B)$ 补回原始时间分量，$\psi$ 在 $\tau<1$ 支撑；$d_{\mathfrak l}^2=0$ 保证不改方程或 Weyl 投影。这样说的线性稳定性是**存在一个受控规范代表**，不是所有坐标分量或所有规范的统一耗散定理。

**给 AdS 量子化的用法。** 直接借 (129) 和上述能量流比较 incoming/outgoing 的边界域，作为 reflecting 模式谱的反例对照。此处的正通量是 Weyl 双曲系统的能量流，没有被证明等同于某套 renormalized CPS 通量；要讨论开放系统量子化，须另从具体作用量算边界辛流，并决定是否加入外部自由度使合系统闭合。不能从这里直接推出反射边界的自伴扩张、基态或非线性稳定性。

**复算范围。** xAct 复算 (72) 的 Lorentz 曲率收缩；Sage 在 $\mathbb Q(i)$ 的五维对称无迹表示精确复算主符号的归一化谱和极端权投影，实化即重数二。Mathematica 复算立体投影下 $Sr,|S|^2,\mathrm{div}S$ 及阻尼多项式对五个权的下界。一般变系数高阶交换子、角正则的 IBVP 定理与非线性完备性按来源论证重建，未机器复现全部矩阵与 PDE 假设。
