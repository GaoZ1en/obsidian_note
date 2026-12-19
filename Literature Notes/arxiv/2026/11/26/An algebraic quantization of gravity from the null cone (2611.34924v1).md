---
paper id: 2611.34924v1
title: An algebraic quantization of gravity from the null cone
authors: [Venkatesa Chandrasekaran]
publication date: 2026-11-25T18:58
abstract: |-
  The author proposes quantizing the reduced data of intersecting null cones in four-dimensional vacuum gravity. A Gaussian representation, a clock restriction and composition of Lorentzian amplitudes lead to a finite-state claim for bounded causal diamonds, an entropy calculation and a semiclassical backreaction equation.
comments: "54 pages + appendices, 34 figures"
url: https://arxiv.org/abs/2611.34924v1
summary: "最值得移植的是双零初值、boost 与角向标架的匹配；有限维性还用到了量子表示、时钟投影和闭切口的迹。"
tags: []
---

**对区域 sewing，优先读 [v1 §3.3、§3.6、附录 B](https://arxiv.org/html/2611.34924v1)。** 作者给出两种不同的商：cap 上匹配同一 Cauchy 数据，或在空间切片的共同二维截面匹配两套法标架。后一种商掉的是共同改变标架，不是相对快度。经典等式已经足以测试一个区域相空间的构造；它们本身不能推出 diamond 的 Hilbert 空间有限维。

## 从 JT 的钟区分面积和时间，到四维的聚焦约束

§2 用带标量的 JT 模型拆开这两个变量。取 $u$ 为仿射参数，固定初始 dilaton 及斜率，约束 $\Phi''=-(\varphi')^2$ 积分两次得 $\Delta\Phi(u_*)=-\int_0^{u_*}(u_*-u)(\varphi')^2du$。同样钟读数上的 boost 动量 $\Phi(S)$ 可以不同；反过来 (2.7) 的势包含 $p_{u_*}\delta u_*$ 及两端 $\Phi(S_i)\delta\Gamma_i$。在固定角点 dilaton 的齐次解中，$\Delta\Phi=c\sin\tau/\cos\sigma$ 改变前一动量。缝合时不仅要比较时钟概率分布，还要配对其波函数的相位。

§3、附录 A 的四维系统是一阶真空 GR 的非退化 tetrad 分支；$B$ 受 simplicity 约束，不是任意独立二形式。解约束后以两个相交 null sheet、共同截面 $S$ 和顶端或 spacelike cap 数据重构局部几何。固定生成线标签 $y$、参考立体角 $\epsilon_0$（积分 $4\pi$），写 $q_{AB}=\varrho^2\bar q_{AB}$，$\bar q$ 的行列式相对参考面积固定。无旋、仿射参数 $u$、$R_{\ell\ell}=0$ 时

$$\begin{align}
\Theta=2\dot\varrho/\varrho,\quad \sigma_{AB}=\varrho^2\dot{\bar q}_{AB}/2,\qquad 0=\dot\Theta+\Theta^2/2+\sigma^2=2\ddot\varrho/\varrho+\tfrac14\operatorname{tr}[(\bar q^{-1}\dot{\bar q})^2].
\end{align}$$

这里升指标的 $\dot{\bar q}$ **不是**逆矩阵的导数。取面积单调的区间，$v=\varrho/\varrho_S$，$p=\dot\varrho>0$。链式法则 $\ddot\varrho=(p/\varrho_S)\partial_v p$ 给

$$\begin{align}
\partial_v\log p=-\tfrac v8\operatorname{tr}[(\bar q^{-1}\partial_v\bar q)^2]=-\partial_v\Xi_y,\quad u_*(y):=p(\epsilon)[u(1)-u(\epsilon)]=\varrho_S\int_\epsilon^1e^{\Xi_y(v)}dv,
\end{align}$$

其中 $\Xi_y(\epsilon)=0$，平滑顶点取 $\epsilon=0,\ p(0)=1$。剪切增加达到同一截面所需的仿射距离，即使末段剪切已为零也不能消去先前的延迟。加权钟 $\bar u_*=\int\varrho_S u_*\epsilon_0/\int\varrho_S\epsilon_0$ 因此大于等于 $(1-\epsilon)\sqrt{\mathscr A/(4\pi)}$：分子至少为 $(1-\epsilon)\mathscr A$，分母至多为 $\sqrt{4\pi\mathscr A}$。到 $p=0$ 时失效的是这个坐标，不一定是时空；越过 caustic 须用另一 diamond 并匹配整个重叠区，不能只指定单一 cut。

## 正则对不是一套与辐射解耦的 Edge 振子

对光滑锥，(3.42) 将拉回的势写成 $\Theta_{\rm red}=\int_S\epsilon_0\mathscr K(y)(\alpha-2\delta J+\delta\Gamma+\Upsilon)$，$\mathscr K(y)=\varrho_S^2/(8\pi G_N)$。这里

$$\begin{align}
\alpha=\tfrac14\int_0^1v^2\operatorname{tr}(\bar q^{-1}\partial_v\bar q\,\bar q^{-1}\delta\bar q)dv,\qquad J=\tfrac1{16}\int_0^1v(1-v^2)\operatorname{tr}[(\bar q^{-1}\partial_v\bar q)^2]dv,
\end{align}$$

$$\begin{align}
\Upsilon=(\ell\cdot\delta n-n\cdot\delta\ell)/(2(-\ell\cdot n)).
\end{align}$$

所以 $\Omega=\delta\Theta_{\rm red}$ 不仅含 $\delta\mathscr K\wedge\delta\Gamma$，也含 $\delta\mathscr K\wedge\alpha$；$\mathscr K\delta J$ 在面积可变时不能按恰当变分扔掉。嵌入 $X$ 的变化使 $\delta(X^*T)=X^*(\delta T+\pounds_{\delta X\circ X^{-1}}T)$，角向位移亦与场耦合。附录 A 处理从 tetrad/connection 势到这个剪切配对及端点变量的约化；对偶零方向上的外曲率由另一张 sheet 的初值沿约束传播。

给定角向识别 $Y$ 与 $\gamma=\Gamma_R-\Gamma_L$，(3.61)–(3.62) 要求

$$\begin{align}
q_+=Y^*q_-,\quad K_+^{(\ell,n)}=e^{\pm\gamma}Y^*K_-^{(\ell,n)},\quad \varpi_+=Y^*\varpi_-+d\gamma.
\end{align}$$

原因是重标 $\ell\mapsto e^\gamma\ell$ 的导数在切向双投影中乘 $\ell_b$ 被消去，在法连接 $-n\cdot\nabla\ell$ 中反而留下 $d\gamma$（取 $\ell\cdot n=-1$）。两侧诱导取向相反；若 $\Gamma_c=(\Gamma_R+\Gamma_L)/2$，则

$$\begin{align}
\mathscr K_+\delta\Gamma_R-\mathscr K_-\delta\Gamma_L=(\mathscr K_+-\mathscr K_-)\delta\Gamma_c+\tfrac12(\mathscr K_++\mathscr K_-)\delta\gamma.
\end{align}$$

第一项在匹配面为零，第二项一般不为零。角向也要先复合嵌入 $s_-=Y\circ g_S$；共同 $g_S$ 的动量是两侧**向外**动量和，置零后其余 $\delta Y$ 已在并区域势内。故 (3.66) 对场空间取 $\delta$ 后，两侧辛形式下降到并区域。若 cap 给定完整初值，匹配 $B,\omega$ 后商共同嵌入/标架；若重叠区超出 cap 的依赖域，还需匹配整个重叠区的 $e,\omega$，三重交上 $L_{ij}L_{jk}=L_{ik}$。

移动 cut 不是在固定解嵌入上演化。令 $\iota_t^*\Theta_t=p\delta q+\delta\chi_t$。沿轨道再加 $\Theta_t(\partial_t\iota_t)$，从作用量抽出 $d\chi_t/dt$，可得 (3.53) 的 $H_c=H\circ\iota_t-\Theta_t(\partial_t\iota_t)+\partial_t\chi_t$。附录 B 将第二项的 surface charge 与另一侧同一位移抵消；对单侧它不能丢，约束给出的 lapse 比为 $N(v)/N(1)=e^{\Xi(v)-\Xi(1)}$。这比只说“两侧 Hamiltonian 相加”更适合作为本地 sewing 的检验。

## 从约化作用量到可缝合的量子振幅（§4、附录 C）

在正则数据 $\phi=(q,p)$ 上构造相对作用量变形算符，以因果分解组织乘积；先拉回约束面再取 Weyl 序，时切路径积分用中点处方。固定面积时每对自由数据选中心 $(q_j^0,p_j^0)$ 和宽度 $\Delta q_j$ 的纯 Gaussian，$\Delta p_j=\hbar/(2\Delta q_j)$。其 Fock 表示不是任意连续场的唯一表示。对改变面积的插入，作者选**纯延拓**；其 GNS 表示不可约，弱闭包为 type I。不是从经典 Poisson 括号独自推出 type I，更不是说每个局域子代数都为 type I。重构度规等复合量要在指定涂抹和算符域上解释。

(4.21) 用 $\bar q=\left(\begin{smallmatrix}e^x&e^xy\\e^xy&e^{-x}+e^xy^2\end{smallmatrix}\right)$。直接矩阵计算给 $\det\bar q=1$、$\operatorname{tr}[(\bar q^{-1}d\bar q)^2]/2=dx^2+e^{2x}dy^2$。作者依此给 $\widehat\Xi$ 选 $X'^\dagger X'+Y'^\dagger e^{2X}Y'$ 的正二次型排序，然后用 (4.24)–(4.26) 的正算符夹置定义面积加权钟；不能仅从经典函数为正推断任意 Weyl 量子化也正。

在 cap 插入完备基的开振幅为 $\sum_n\langle\phi|U_2|n\rangle\langle n|U_1|\psi\rangle$。平方可和加 Cauchy–Schwarz 给绝对和不大于两向量范数之积。这个界是给定表示、可归一化外态的**矩阵元界**，不等于恒等算子有有限迹。§4.4 的可算例子尤其清楚：写 $s$ 为文中的无量纲面积尺度，特定源给第 $k$ 模相位 $e^{-2ik/s}$，Gaussian 方差 $1/(2sk)$，两个连通 Wick 收缩给

$$\begin{align}
2\sum_{k\ge1}(\Delta q_k)^4e^{-2ik/s}=\operatorname{Li}_2(e^{-2i/s})/(2s^2).
\end{align}$$

用 Mathematica 从 $t=1/s\downarrow0$ 展开得到 $\pi^2t^2/12+t^3[-\pi/2+i(\log(2t)-1)]+O(t^4)$。逐模先展开相位会在三阶得到调和级数，而未展开的和绝对收敛。这个例子检验了具体插入，不能替代普遍的非微扰存在证明。

## 有限维性额外用了什么（§5、附录 D、E）

在钟的谱投影 $P_{\mathscr D}=\mathbf1_{\bar u_*\le\ell(\mathscr D)}$ 上有 $0\le s=\mathscr A/(4G_N\hbar)\le s_*=\pi\ell^2/[G_N\hbar(1-\epsilon)^2]$。面积有界还允许连续谱或无限简并。作者的下一步是用跨角点的两次剪切插入测**相对** boost。在相隔 $2d$ 的窄支撑、$d$ 远小于平滑背景尺度时，右侧移动 $d\mapsto e^\eta d$，相关幅度之比为 $4e^\eta/(1+e^\eta)^2$，离开 1 的量是 $\tanh^2(\eta/2)$。构造成有界插入 $\mathcal O$ 后，它给不切开时的非零变化。

相反，对切口基上有限投影 $P$，相位 $e^{i\eta s/(2\pi)}$ 的变化由 (5.32) 界在 $|\eta|\|\mathcal O\|\sqrt{\langle(s-s_0)^2\rangle_P}/\pi$。若无限维，把有界面积区间有限分割，至少一小区间的子空间与全空间同维。按长为 $r$ 的循环排列正交基，每个循环最多一个区间外向量；(5.30c) 的制备权重上下界均匀且下界严格正，因此有限个完整循环上的区间外权重可压到 $O(1/r)$。这批投影趋于恒等，但预测的 boost 变化无法逼近未切振幅。**要求闭合切口对这种求和同样恢复原振幅**才得矛盾；这比上述开振幅的 Cauchy–Schwarz 界强。有限维和面积谱离散是作者在该制备及缝合规则下的结论，不是本文笔记独立建立的量子引力定理。对于反射 AdS 边界，作者再用带非平凡面积带的伴随系统推出热迹有限，进而 $\dim\mathbf1_{[E_0,E_0+\Lambda]}\mathcal H\le e^{\beta\Lambda}Z_\beta$。

将相对 boost 转到一整圈得到 $e^{-s}$ 的权重，$\rho=e^{-\hat s}/Z_1$，从而 $S=\langle s\rangle+\log Z_1$。边际俘获面、大 Schwarzschild 固定质量且角动量求和，是后续对数项的系综。用作者的一圈热核输入 $53/[45(4\pi)^2]$，乘 $8\pi\int_S R\,dA=64\pi^2$ 与 $\log\sqrt s$，复算得 $(106/45)\log s$；(5.69) 中 $q/[2(1-q)]-1/2=106/45$ 给 $q=257/302$。没有独立得到热核谱或其零模测度。§5.4 中不同内部拓扑的填充要由缝合 Gram 矩阵检验线性独立性，零范数组合取商；并非每一种填充都另算一个态。附录 E 将切割不变性、正配对、反转和迹组织为振幅条件，是理解上述有限维论证输入的更短路线。

§6 的一圈回馈还有独立用途：在解族 $g(\phi)$ 上恒有 $E[g]=G[g]+\Lambda g=0$，二次微分给 $E^{(1)}[\delta_I\delta_Jg]=-2E^{(2)}[\delta_Ig,\delta_Jg]$。以相干态实协方差 $\Sigma^{IJ}/2$ 收缩，左边就是 $E^{(1)}[\langle g\rangle-g_0]$，右边是负的 graviton 二点源；线性化算子取延迟逆并保留初值齐次解，得 (6.16)。这里先涂抹、分点求导再取重合极限；附录 D 的行列式比较与角点测度是作者输入。笔记独立复算的是经典聚焦换元、标架匹配、共形度规模空间、指定振幅级数与一圈系数算术；没有从连续无限模表示证明所有无界时钟算符的定义域，也没有独立控制跨角点相关函数的非微扰余项。移植到本地问题宜先用 (3.62)–(3.66)，不必预设这些更强结论。
