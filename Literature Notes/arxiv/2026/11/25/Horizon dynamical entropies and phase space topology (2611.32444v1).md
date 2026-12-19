---
paper id: 2611.32444v1
title: Horizon dynamical entropies and phase space topology
authors:
  - Matteo Bruno
  - Simone Speziale
publication date: 2026-11-24T11:42:20
abstract: |-
  The authors compare phase-space topologies intended to select Hamiltonian generators of diffeomorphisms of a finite null hypersurface. Sobolev control selects the momentum polarization. A bulk-plus-boundary derivative norm gives the opposite density properties for a scalar, but its extension to positive semidefinite metrics encounters a positivity obstruction. The work compares these constructions with prescriptions for dynamical black-hole entropy.
comments: "34 pages; proceedings of Geometry of Classical and Quantum Space-Times"
url: https://arxiv.org/abs/2611.32444v1
summary: "把 null 荷的 polarization 歧义转成 trace／稠密性问题；度规正性障碍可复用，但标量新拓扑尚不足以连续延拓 Hamiltonian。"
tags: []
---

# Horizon dynamical entropies and phase space topology

对 koishi 最有用的不是又一个熵公式，而是一个需要分开的三层问题：**corner 通量能否在某个子空间消失、该子空间是否稠密、生成元是否在所选拓扑下连续。** 前两层不自动给第三层。文章对度规正性造成的稠密性障碍有清晰论证；对标量的新拓扑，结论 §6 自己也把 symplectic form 和 Hamiltonian 的连续性列为开放问题。下面的显式高频序列说明：对文中不控制纵向 bulk 导数的新范数，标准生成元确实不连续，不能直接用“连续延拓”完成构造。

阅读依据为 [官方 v1 TeX](https://arxiv.org/src/2611.32444v1) 及[版本页](https://arxiv.org/abs/2611.32444v1)，覆盖 §§2–6 与附录 A。PDF／HTML 正文连接未成功，故以下按章节和公式内容定位，不给未经核实的 PDF 页码。发表时间按版本页 UTC 记录。

## 1. 从 null potential 到两个不同的熵候选（§2）

设有限 null hypersurface 为 $\mathcal N\simeq [\lambda_0,\lambda_1]\times S^2$，沿生成线 $l=\partial_\lambda$。记 expansion 为 $\theta$，shear 为 $\sigma_{AB}$，cut 的面积形式为 $\epsilon_S$，并有

$$
\epsilon_{\mathcal N}=d\lambda\wedge\epsilon_S,
\qquad i_l\epsilon_{\mathcal N}=\epsilon_S,
\qquad d\epsilon_S=\theta\epsilon_{\mathcal N}.
$$

本文限制 $\delta l_\mu=\delta l^\mu=\delta k=0$，其中 $k$ 是 inaffinity；这固定 null 边界结构而不冻结辐射。$I_\xi$ 是场空间收缩，$i_\xi$ 是时空收缩；$\curlywedge$ 以下表示场空间外积，不能与时空 wedge 混淆。

在 $16\pi G=1$ 单位下，作者使用的 covariant potential 家族是

$$
\vartheta^{(c)}=
\bigl[\sigma^{AB}\delta\gamma_{AB}+(2-c)\delta\theta\bigr]\epsilon_{\mathcal N}
+(1-c)\theta\delta\epsilon_{\mathcal N}.
$$

这里用 $\vartheta$ 记 potential，避免与 expansion 共用 $\theta$。其变化为

$$
\omega=\delta(\sigma^{AB}\epsilon_{\mathcal N})\curlywedge\delta\gamma_{AB}
-\delta\theta\curlywedge\delta\epsilon_{\mathcal N},
$$

不依赖 $c$：第二项来自 $(2-c)\delta\epsilon\curlywedge\delta\theta$，第三项贡献 $(1-c)\delta\theta\curlywedge\delta\epsilon$，合起来恰为 $-\delta\theta\curlywedge\delta\epsilon$。所以改变 potential 可以改变荷的积分拆分，却不改变这个 bulk current。

保持边界结构的 CFP 向量写成

$$
\xi=(T+\lambda W)\partial_\lambda+Y^A\partial_A,
$$

其中 $T,W,Y^A$ 不依赖 $\lambda$。§2 的 surface charge 为

$$
Q^{(c)}_\xi[S]
=2\oint_S\left[W\left(1-\frac c2\lambda\theta\right)
-T\theta-Y^A\eta_A\right]\epsilon_S,
$$

$\eta_A$ 是文中 cut 法向连接数据。对本文主要关心的 $Y=0$ 不需要另选其规范。

- 非膨胀、无 shear 的 horizon 上，要求 **potential 对任意变分都消失**，会消去 $(2-c)\delta\theta$，故选 $c=2$。
- 如果只要求 symmetry flux $I_\xi\vartheta$ 在非膨胀解上为零，则所有 $c$ 都可；再要求 Minkowski 光锥上荷为零，利用 $\theta=2/\lambda$、保持锥尖的 $T=0$，得到 $Q=2(1-c)\oint W\epsilon_S$，故选 $c=1$。

这两个条件不是同一个 stationarity 假设。Killing horizon 上 $\xi=\kappa\lambda\partial_\lambda$、$\theta=0$，两者都给 $Q=2\kappa A$。恢复作用量系数后

$$
Q_{\rm phys}=\frac{\kappa A}{8\pi G},\qquad
\frac{2\pi}{\kappa}Q_{\rm phys}=\frac{A}{4G}.
$$

形式上，非平稳 cut 的同一 boost 荷对应 $\frac1{4G}\oint(1-c\lambda\theta/2)\epsilon_S$；把它解释成 dynamical entropy 仍依赖论文所强调的近 Killing-horizon 情境，不能推广成任意 null cut 的热力学熵定理。以上退化和归一化代入已用 Mathematica 复算。

## 2. “不可积”究竟卡在哪个 corner 项（§2.1）

作者的分解是

$$
-I_\xi\omega=\delta j^{(c)}_\xi-dX^{(c)}_\xi,
$$

$$
\begin{aligned}
j^{(c)}_\xi={}&\sigma^{AB}\epsilon_{\mathcal N}\mathcal L_\xi\gamma_{AB}
+(2-c)\delta_\xi\theta\,\epsilon_{\mathcal N}
+(1-c)\theta\delta_\xi\epsilon_{\mathcal N},\\
X^{(c)}_\xi={}&\bigl[\sigma^{AB}\delta\gamma_{AB}+(2-c)\delta\theta\bigr]i_\xi\epsilon_{\mathcal N}
+(1-c)\theta i_\xi\delta\epsilon_{\mathcal N}.
\end{aligned}
$$

积分后，障碍只在 $\partial\mathcal N$。对所有 $c$，先消去 shear 的 corner 项；$c=2$ 还要求 corner expansion 为零，$c=1$ 则可通过固定 $\delta\theta=0$，或令 corner 面积退化来消去相应项。后者正是后文“边界度规趋零”的来源，不是任意规定一个函数空间。

文章研究的策略是：在一个使 corner 项消失的子集上定义候选 $H_\xi=\int j_\xi$；如果子集稠密、而 $H_\xi$ 连续，就可唯一延拓。关键是 **稠密性只保证连续延拓的唯一性，不保证其存在**。此外，延拓的函数是否仍有满足 $\delta H=-I_\xi\Omega$ 的 Hamiltonian vector field，还涉及 $\Omega$ 的连续性和定义域。

## 3. 一维模型：完成后保留的是独立的边界 jet（§3）

在 $[0,1]$ 上取

$$
\Omega=\int_0^1\delta f'\curlywedge\delta f\,dx,
\qquad\delta_\xi f=\xi f'.
$$

直接收缩并对 $\delta f$ 的项分部积分：

$$
\begin{aligned}
-I_\xi\Omega
&=\int_0^1\bigl[\xi f'\delta f'-(\xi f')'\delta f\bigr]dx\\
&=\delta\int_0^1\xi(f')^2dx-[\xi f'\delta f]_0^1\\
&=-\delta\int_0^1f(\xi f')'dx+[\xi f\delta f']_0^1.
\end{aligned}
$$

这里 $\xi$ 场独立，$\delta_\xi f'=(\xi f')'$。不能把 $f'$ 当成普通 scalar 而丢掉 $\xi'f'$。

定义 $Q=\{f:f(0)=f(1)=0\}$、$P=\{f:f'(0)=f'(1)=0\}$。普通 $L^2$ 太弱，两者都稠密。$H^1$ 控制函数 trace，所以 $Q$ 的闭包是一个真闭子空间；却不控制导数的端点 trace，因而可在越来越薄的边界层中把导数抹平，$P$ 稠密。

相反的范数是

$$
\|f\|_B^2=\int_0^1|f|^2dx+|f'(0)|^2+|f'(1)|^2.
$$

微分 trace $DTf=(f'(0),f'(1))$ 满足 $|DTf|\leq\|f\|_B$；其完成空间为

$$
\mathcal H_B\simeq L^2([0,1])\oplus\mathbb R^2,
\qquad Uf=(f,f'(0),f'(1)).
$$

完成空间里的最后两个数是独立数据，不应说成任意 $L^2$ 函数自身已有经典边界导数。严格说，闭的是完成后延伸的 trace 的 kernel；原来的光滑 $P$ 只是该 kernel 内的稠密核心。

可以直接构造 $U(Q)$ 的稠密性，避免对一列变化很快的函数误用逐个连续性。先用紧支撑光滑函数逼近目标 bulk $L^2$ 数据，再在左端添加

$$
r_{\varepsilon,a}(x)=
\begin{cases}a x(1-x/\varepsilon)^2,&0\leq x\leq\varepsilon,\\0,&x>\varepsilon.
\end{cases}
$$

它的端点值为零，左端导数为 $a$，连接处值与导数都为零，且

$$
\int_0^\varepsilon r_{\varepsilon,a}^2dx
=\frac{a^2\varepsilon^3}{105}\longrightarrow0.
$$

右端取 $-r_{\varepsilon,b}(1-x)$ 即得到右端导数 $b$。连接处可在保留端点 jet 的情况下光滑化。这个有限构造证明：bulk 极限、左右导数数据可以独立指定，同时保留 $f(0)=f(1)=0$。边界层积分和 jet 已用 Mathematica 复算。这也补足 §3.2 原证明对任意 $f_n$ 的固定 $1/n$ 边界层缺少统一控制之处；结论本身不需要那个未经控制的序列。

## 4. 标量 null 数据：rigging 无关性与新范数的实际局限（§4）

固定光滑正则背景，$\mathcal N=I\times S^2$，$l=\partial_s$、$n=-ds$。退化 $q$ 的横向 inverse 记 $q^{-1}$；另一个正半定 inverse 可写成

$$
q^{-1}+l\otimes X+X\otimes l+F\,l\otimes l,
\qquad F\geq q(X,X).
$$

Sobolev 范数控制 $|\phi|^2+|\dot\phi|^2+q^{-1}(d\phi,d\phi)$。改变 inverse 后导数部分变成

$$
(1+F)|\dot\phi|^2+q^{-1}(d\phi,d\phi)+2\dot\phi\,X\phi.
$$

Cauchy–Schwarz 给 $|X\phi|\leq\sqrt{Fq^{-1}(d\phi,d\phi)}$，再用 Young 不等式，取 $t=1+1/(F+1)$，有

$$
(1+F)a^2+b^2+2aX\phi
\geq\frac{a^2}{F+1}+\frac{b^2}{F+2},
\quad a=\dot\phi,\quad b^2=q^{-1}(d\phi,d\phi).
$$

紧致性给统一正下界，上界同样由 Young 不等式得到，故不同光滑 rigging 只改变等价范数。这里正半定约束和紧致区间都是必要条件；两个系数已独立化简核对。

$H^1$ 的 trace estimate 使 $\phi|_{\partial\mathcal N}=0$ 的闭包闭而不稠密。推导时要注意初末 cut 的 Stokes 符号：沿 $+l$ 的同一个面积定向给末端减初端，不是两个正范数的和。用两端 cutoff，或选择指向外侧的向量，才得到

$$
\|\phi(s_0)\|_{L^2(S_0)}^2+\|\phi(s_1)\|_{L^2(S_1)}^2
\leq C\|\phi\|_{H^1(\mathcal N)}^2.
$$

§4.1 印出的无 cutoff 的“和等于单个 Stokes 积分”符号不成立；这个 trace 结论仍可按 §5.1 的双 cutoff 方法得到。

相反，§4.2 用

$$
\|\phi\|_B^2=
\sum_{i=0,1}\oint_{S_i}|\dot\phi|^2\epsilon_{S_i}
+\int_I ds\oint_{S_s}\bigl(|\phi|^2+|D_S\phi|^2\bigr)\epsilon_{S_s}.
$$

在 $q_s$ 光滑且一致正定时，其完成空间为

$$
L^2(S_0)\oplus L^2(S_1)\oplus\int_I^\oplus H^1(S^2,q_s)ds.
$$

bulk 直积分与 $L^2(I)\widehat\otimes H^1(S^2,\hat q)$ 范数等价，因为 $I\times S^2$ 紧致。用有限个光滑角向模、逐个选择足够薄的纵向边界层，可将上一节的构造提升到这里。于是“边界值零”稠密，“边界纵向导数零”的闭包不稠密。这是可复用的函数空间结论。

### 为什么它尚不提供连续的生成元

在固定 product 背景、$I=[0,1]$、取角向常模且将角向体积归一为 1，考虑 $\xi=\partial_s$。按上面一维 symplectic 符号，候选生成元是 $H=\int_0^1(\phi')^2ds$。令

$$
w(s)=1-\cos(2\pi s),\qquad
\phi_n(s)=\frac{w(s)\sin(2\pi ns)}n,\quad n\geq2.
$$

两端 $\phi_n=\phi'_n=0$，所以它们已处在 corner 障碍消失的光滑子集内；但精确积分给

$$
\|\phi_n\|_B^2=\frac{3}{4n^2}\to0,
\qquad H[\phi_n]=\pi^2\left(3+\frac1{n^2}\right)\to3\pi^2.
$$

因此 **不存在与这个光滑候选一致、在该完成空间上连续的 Hamiltonian 延拓**。不是只缺一个连续性证明，而是这一具体候选在这一范数下不连续。取 $u_n=w\sin(2\pi ns)/\sqrt n$、$v_n=w\cos(2\pi ns)/\sqrt n$，二者的 $B$ 范数都趋零，而

$$
\int_0^1(u_nv'_n-v_nu'_n)ds=-3\pi,
$$

故相应双线性 symplectic form 也不连续。以上积分已用 Mathematica 一般整数 $n\geq2$ 计算，并代入 $n=2,3,4$ 复核。整体 symplectic 符号翻转只改变结果符号，不改变不连续性。原文 §4 的 $\delta\phi\curlywedge\delta\dot\phi$ 顺序与 §3 toy model 相反，却沿用了同号的生成元公式；这里明确固定 §3 约定，不以它隐藏这个符号问题。

§4.3 又称把边界项改成 $|\cos\alpha\,\dot\phi-\sin\alpha\,\phi|^2$ 后，$\alpha=\pi/2$ 与 $H^1$ 拓扑等价。这也不成立：$\sin(2\pi ns)$ 的 bulk $L^2$ 范数平方是 $1/2$、两端值为零，而 $H^1$ 范数平方是 $1/2+2\pi^2n^2$。新边界值项无法补回缺失的 bulk 纵向导数控制。因此不能直接采用文中的整个混合 polarization／Hamiltonian 家族。这个问题不影响下一节单独成立的度规正性障碍。

## 5. 度规不能像标量那样自由调整边界 jet（§5 与附录 A）

固定 null kernel 后，几何数据是 $q_{AB}(s,x)$，每个内部 cut 上正定，即 $C^\infty(I,\mathrm{Met}(S^2))$。这是锥，不是线性空间。作者在对称张量的 ambient space 上选固定辅助圆球度规 $\hat q$，再以 $\|q-q'\|$ 定义距离；不能用待比较的动态度规自身定义一个未经说明的“线性范数”。

Sobolev 选择为

$$
\|t\|_{H^1}^2=\int_I ds\oint_{S^2}
\bigl(|t|_{\hat q}^2+|\hat D t|_{\hat q}^2+|\dot t|_{\hat q}^2\bigr)\epsilon_{\hat q}.
$$

trace 连续，所以边界度规全零的几何不能逼近边界非零的几何。另一方面，把 $s$ 在两端作平滑的局部 flattening，$q_\varepsilon(s)=q(r_\varepsilon(s))$，令 $r'_\varepsilon=0$ 在两端、只在厚度 $O(\varepsilon)$ 的 collar 改变参数，可保正定并使 $\dot q_\varepsilon$ 在两端为零；对固定光滑 $q$，$H^1$ 差的平方为 $O(\varepsilon)$。这解释 $c=2$ 所需的角点非膨胀／无 shear 数据为何可以构成稠密核心，但不是对所有可能相空间拓扑的唯一性定理。

将相反的标量范数直接用于 $t_{AB}$，就控制了 $\dot q(s_0)$、$\dot q(s_1)$ 的 $L^2$ trace。对内部正定、两端全零的平滑 $h$，任意角向向量 $v$ 满足

$$
\dot h(s_0)(v,v)=\lim_{s\downarrow s_0}\frac{h(s)(v,v)}{s-s_0}\geq0,
\qquad
\dot h(s_1)(v,v)\leq0.
$$

由于正半定张量锥在 $L^2$ 中闭，这两个不等式保留到这种范数的极限。证明闭性只需取几乎处处收敛子列，得到几乎处处正性；若极限光滑，再用连续性推广到每一点。无须错误地把 $L^2$ 收敛说成处处收敛。

于是若目标 $q$ 不满足 $\dot q(s_0)\geq0$、$\dot q(s_1)\leq0$，便不可能由该子集逼近。例如 $q(s)=(1+s)\hat q$ 在 $[0,1]$ 上处处正定，而 $\dot q(1)=\hat q>0$，已经违反右端必要条件。以单位圆球作辅助度规，任意 $\dot h(1)\leq0$ 与 $\hat q$ 的张量 $L^2$ 距离平方至少为 $\int|\hat q|^2\epsilon_{\hat q}=8\pi$。故这是一个固定正距离障碍，而非坐标表示失效。

即便只让两端 rank 至多 1、从而面积为零，也仍有非零 kernel 方向。该方向上的左端导数必须非负、右端必须非正；因此不可能逼近左端导数负定或右端导数正定的目标。这个较弱条件同样不稠密。

附录 A 还解释了一个容易误判的拓扑事实：正定锥在一致范数下有内点，在二维 $H^1$ 下却无内点。利用小圆盘上的 logarithmic cutoff $u_\delta$，保持 $u_\delta(x_*)=1$，同时

$$
\|\hat D u_\delta\|_{L^2}^2\leq\frac{2\pi}{\log(r_0/\delta)}\to0,
\qquad \|u_\delta\|_{L^2}\to0.
$$

于是 $h-u_\delta\alpha\otimes\alpha$ 可以在某一点失去正性而与 $h$ 任意接近。这与正半定锥 **闭** 不矛盾；闭集不必有内点。其小量估计和锥闭性是 §5 障碍论证真正用到的附录内容。

## 6. 对 CPS／区域 sewing 的具体用法

可直接带走的是：给有限 null 区域选择相空间时，必须同时声明 **范数、完成后保留的 cut 数据、几何正性锥、生成元的连续性定义域**。它们不由经典场方程自动确定。将两个区域 glue 时，完成空间里的独立边界 jet 也不能自动当成两侧同一个 bulk 函数的 trace；要另写匹配映射和约束。

$c=2$ 的 momentum potential、显式 $Q^{(c)}_\xi$ 与正性导致的端点导数限制，是本文最接近当前边界荷工作的输入。恢复 $16\pi G$、固定 null normal 和 cut orientation 后才能对照其他 CPS 记号。本文没有建立 Einstein–scalar 耦合后的完整相空间、没有加入 edge modes，也没有证明该拓扑与区域量子化所需的表示相容。

**结论边界：** 度规新范数的失败已由正性论证支持；“所有其他引力 polarization 均不可能”不是本文定理。标量新范数的 trace／稠密性结构有用，但其标准纵向 diffeomorphism 生成元不能按所述范数连续延拓，故不宜把摘要中的 integrability 当作已完成的 Hamiltonian 构造。独立复算是上述有限积分、范数系数、退化极限及高频反例；未独立重建完整 Einstein null current 的张量变分或量子熵解释。
