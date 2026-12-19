# Einstein–scalar 引力的 Noether 荷：逐式推导核对

对应 `Noether-charges-slow-scalar.md`，1492 行，SHA-1 `6165a331056e6363bb5b1f07bb2b901a8100992a`。以下按原稿展示公式的顺序排列：正文 51 块，A 38 块，B 35 块，C 27 块，D 30 块。标题中的 `L起–止` 是这一版原稿的行号，不是笔记行号或论文中的公式编号。若一块含多行等式，在该条内再按行拆开。

## 还需要补哪些推导

主要缺的是三段计算：**有限截断的离壳荷、预辛形式收缩后的角项、慢分支的逐阶余项**。前两段分别用到 D.3 和 D.4，第三段放在 A.1–A.2。B、C 已给出两种衰减条件各自的收敛性估计，不必在正文或 A.3 再算一遍。

### 优先补出的等式

| 原稿位置 | 还需写出的步骤 | 建议放置处 |
| --- | --- | --- |
| L278–285、L314–323、L695–708 | 两个面内散度在末角产生的法平面导数与 $\delta_\xi\eta$ 抵消。再用切片 Gauss、Codazzi 把体项收为约束，**先不拉回解空间**。 | D.3 末补角上的等式；正文 L314 前写下方的离壳式。A.3 换反项即可。 |
| L383–396 | 从切片势变到协变势时保留角二形式；补标量密度收缩。固定 $\xi^\mu$ 不等于固定 $\xi_\parallel^a$。L1458 要先配对含 $K_{ab}\delta\xi_\parallel^b$ 的两项，余下才是反对称散度。 | D.2 末补势的转换；D.4 补 L1428、L1452、L1460 三条下的计算。正文保留 L393–395 的重组与估计。 |
| L416–426 | 降指标还要变分 $\gamma_{ab}$。把 Lie 导数项和 Hessian 项各化出一次闭合角上的散度，分别追踪迹与导数对易产生的曲率项。 | 降指标放 D.5；两次分部积分放正文 L422 前，直接用 L430–435。 |
| L459–485、L511–528 | 法向约束与标量方程迭代；给出一次径向反演和一般阶归纳。先比较截断线以下的系数，再用奇偶性确定 Taylor 余项。 | A.1。特别是 $\mathcal O(r^{-2})$ 不能直接换成 $\mathcal O(x^{2N+2})$。 |
| L567–590、L600–615 | 对已匹配的解析式求导，消去 $C''$ 得 $A'/A$；再由 $C'(0)=1$ 构造 $U_N$。提取幂发散后仍须排除对数。 | A.2 写消元与反项构造。余下的可积性引用 C.2；无需另列一套反项系数递推。 |
| L801–842、L869–872 | 写出法向 Ricci 恒等式、二维圆柱曲率的散度式和标量 Laplace 算符的法向分解。 | B.2、B.3 各写一次。A.1、C.2、C.3 可直接引用，不沿用 B 的衰减阶数。 |

其中最值得单列的是同一截断 $r$ 上的恒等式（推导见 L314–323 条，另一种推导见 L695–697 条）：

$$\begin{aligned}
X_\xi\cdot\theta|_{\Sigma_r}-\alpha_\xi|_{\Sigma_r}
&=2\int_{\Sigma_r}\mathrm d^2x\sqrt\sigma\,\tau_\mu E_g^{\mu\nu}\xi_\nu
+\int_{\partial\Sigma_r}\mathrm dx\sqrt h\,\tau^{(1)a}\mathcal T_{ab}\xi_\parallel^b.
\end{aligned}$$

B.4、C.4 在参考配置的一个端点上用这条式子，不能假定参考配置满足全部体方程。正文和 A.3 求荷时，才在解空间令第一项为零。若直接从作用量的一般变分出发，用 $2\nabla_\mu E_g^{\mu\nu}=E_\phi\nabla^\nu\phi$ 和 $D_a\mathcal T^a{}_b=2E_{g\,nb}+F_\phi D_b\phi$ 也能同时得到两端的 $\alpha_\xi$ 与径向的 $\beta_\xi$；两种证明选一种展开即可。

### 只需补条件、短式或内部引用之处

- **L27–45、L766–771。** 明写曲率对易号和三个散度定理的符号。要求 $g^{(0)ab}\partial_at\,\partial_bt<0$；有限半径处切片为空间型本身不能保证极限分母非零。
- **L172–174、L377–379。** 在 B.5 确定快模后，补 $X_\xi\cdot\delta\chi=\xi^{(0)a}D_a^{(0)}\chi+\tfrac{2-\Delta}{2}\chi D_a^{(0)}\xi^{(0)a}$，再将 $X_\xi$ 限制到 $\chi=0$。A.3 的生成元余项更强，已有 L680–683。
- **L199–213、L644–646。** 正文离壳只证明标量体项与径向边界项之和有极限，见 B.3 L869–887。A 的构型空间已固定低阶系数，C.3 L1172–1202 才能分别取极限。两处不可互引来代替证明。
- **L264、L662。** $\theta$ 有限本身推不出 $\delta\theta$ 有限。分别引用 B.3 L923–928、C.3 L1206–1214 及 L734、L1033 的局部一致估计。
- **L291–293、L712–715。** 两端之差有极限还不够。B.4 以参考配置固定一端；C.4 要先插值自由数据，再代入 $A,C$，不能线性插值整个度规。
- **L1029。** 如果保留最后的坐标变换，须说明如何在路径上逐点固定生成元，再应用场独立向量的 Hamiltonian 方程。

### 可直接订正的地方

- **L398 的积分序号。** 按积分号从 L392 起计，依次衰减的是第四、第五、第六个积分，阶数为 $o(r^{-1/2})$、$o(1)$、$o(r^{-1})$。第三个是 L393 的第一项，给出 $-\delta H_\xi$，必须保留。
- **A.1、A.3 的排字。** L523 `corfficient` 应为 `coefficient`；L526 提取系数后的左右括号需配对；L720 的全角竖线 `｜` 应为 `|`。

### 读法与核对范围

下文的“定义／假设”是输入；“已有”指原稿已给计算或能直接代入的式子；“需补”指本笔记展开了原稿省去的中间步骤，不等于结果错误；“有条件”列明额外假设。条目中的简写只在相应计算内有效。$\kappa=8\pi G$，而 $q,s,W,A,P,V$ 等随分节重新定义；例如正文 Hamiltonian 计算的 $W^a=\sqrt h\,\tau^{(1)a}$ 与 C、D 的反项函数 $W$ 无关。渐近记号沿用原稿 L86–98，特别是 $o(r^{-1})$ 自带正幂余量。

这里核对的是公式和原稿内部的依赖。有关既有 Noether 定理的适用条件、前作和其他外部文献的 `(cite)` 仍需回原文核实。A.1 的计算给出已有解必须满足的渐近关系，不证明全局解存在，也不证明别的离壳构造不可能。慢分支的核对止于 A.3 的荷及 B–D 中相关支撑式，不外推正文的荷代数。

## 正文：Setup 与渐近对称

### L33–38 · 截断区域

这是积分域的定义。$M_{r_\infty}$ 里初末面的截断和径向边界上的初末切片必须用同一个 $r_\infty$。L551、L816 用 $M_{r_\infty}-M_{r_0}$ 时，下端的径向面和两个 joint 是**整个** $S_{r_0}$ 被减掉；$r_0$ 固定。这里不要求把渐近坐标延拓到内部，也没有给 $r_0$ 增加变分条件。

### L42–45 · 取向与散度定理

第一式是取向选择；再用 $\partial^2M=0$ 得第二式。后面用正体积密度时还要乘单位法向的模平方。记 $[I]_i^f=I_f-I_i$，则

$$\begin{aligned}
\int_M\sqrt{-g}\,\nabla_\mu V^\mu
 &=\int_\Gamma\sqrt{-\gamma}\,n_\mu V^\mu-\left[\int_\Sigma\sqrt\sigma\,\tau_\mu V^\mu\right]_i^f,\\
\int_\Gamma\sqrt{-\gamma}\,D_a v^a
 &=-\left[\int_{\partial\Sigma}\sqrt h\,\tau^{(1)}_a v^a\right]_i^f,\\
\int_\Sigma\sqrt\sigma\,\mathscr D_i w^i
 &=\int_{\partial\Sigma}\sqrt h\,n^{(1)}_i w^i .
\end{aligned}$$

**建议写出。** 这三式反复决定 L180、L278、L314、L357、L807、L824 与 D.2 的符号。不能在第二式已经取负号后，再因 $\partial\Gamma$ 的取向重复变号。

### L49–53 · 径向单位法向与第二基本形式

归一化 $\mathrm dr$ 得 $n^2=1$。$\gamma^\mu{}_{\nu}=\delta^\mu{}_{\nu}-n^\mu n_\nu$ 投影至 $T\Gamma_r$；$n$ 超曲面正交，$K^\Gamma_{ab}=K^\Gamma_{ba}=\tfrac12(\mathcal L_n g)_{ab}$。迹为 $\nabla_\mu n^\mu$，因为 $n^\nu\nabla_\mu n_\nu=0$。B.1 和 D.1 都由这组定义出发。

### L57–61 · Cauchy 面

$\tau^2=-1$，负号使 $\tau(t)>0$。$\sigma^\mu{}_{\nu}=\delta^\mu{}_{\nu}+\tau^\mu\tau_\nu$；仍取 $K^\Sigma_{ij}=+\tfrac12(\mathcal L_\tau g)_{ij}$。初末面均用未来向 $\tau$，不是把 $K_i^\Sigma$ 自身反号。初面相对末面的负号由 L42 给出。

### L65–67 · 非正交角

定义 $\sinh\eta=n\cdot\tau$，所以 $\cosh\eta=\sqrt{1+(n\cdot\tau)^2}>0$。后面的 $\delta\eta$ 必须先变分整个收缩，再除以 $\cosh\eta$，见 D.2。正交情形 $\eta=0$ 可用来查号，但不能先假设 $\delta\eta=0$。

### L71–74 · 两个投影法向

$\gamma\cdot\tau=\tau-\sinh\eta\,n$ 的模平方为 $-\cosh^2\eta$；$\sigma\cdot n=n+\sinh\eta\,\tau$ 的模平方为 $+\cosh^2\eta$。归一化即原式。这也给出 $n^{(1)}\cdot n=\cosh\eta$ 和 $\tau^{(1)}\cdot\tau=-\cosh\eta$。

### L78–82 · Joint 的度规与曲率

将 L71 代入两种表达式，$h$ 都是同时消去 $n,\tau$ 的投影。投影 $\nabla\tau^{(1)}$ 至 joint 后，先投影至 $\Gamma$ 的步骤可省，故 $K^H=h^{ab}D_a\tau^{(1)}_b$。在 $d=2$ 时 $h^a{}_a=1$，不是 2；这决定 L855、L1139 的首项抵消。

### L88–90 · 强化的 little-o

**假设。** 对每组有限阶导数，余项比指定幂次多衰减一个正幂。于是 $r\partial_r$ 和切向导数不恶化阶数，$\int_r^\infty o(s^{-1})\,\mathrm ds=o(1)$。通常意义下的 $1/(r\log r)$ 会使结论失败，本文定义已经排除了它。B.3、B.5 还要用 L734 对所考虑的变分族的局部一致性。

### L94–96 · 带首项的 $\mathcal O$

这里的 $\mathcal O(r^p)$ 不只表示有界比值，还给出光滑首项。特别地，$r\partial_r f-pf=o(r^p)$。只从 $|f|\leq C r^p$ 不能反推此定义。B.5 的 $\mathcal O(r^{-2})$ 来自积分后的极限系数；$\delta$ 保持这些估计依赖允许的配置族，并非单靠坐标导数定义。

### L104–106 · 质量参数

在 $g_{rr}=r^{-2},\ \gamma=r^2g^{(0)}$ 中，$\sqrt{-g}=r\sqrt{-g^{(0)}}$。作用在 $r^{-p}u(x)$ 上的径向算符为 $r^{-1}\partial_r(r^3\partial_r)-m^2$，首项系数 $p(p-2)-m^2$；切向项再低两阶。选根 $\Delta$，另一根为 $2-\Delta$。

### L110–112 · 正文的参数区间

$\Delta<1$ 使两个根按上述顺序分开；$2\Delta>1$ 同时用于 $r^{-2\Delta}$ 的径向可积性和 $1+\Delta>2-\Delta$。后者保证正文允许的径向坐标位移不改变快模。这里不是对所有 counterterms 的必要性定理。

### L116–121 · 离壳条件与可变系数

**配置空间的输入，不能从 B.5 倒推。** 固定 $g^{(0)}$，故 $\delta g_{ab}=o(r)$，$\delta\phi=r^{-\Delta}\delta\psi+o(r^{-1})$；$\delta g_{rr}=o(r^{-3})$，$\delta g_{ra}=o(r^{-1/2})$。此时并未定义所有离壳场的 $\chi$。A 分支的 $\chi$ 则已是离壳数据。

### L127–129 · 取极限

先由 L133 指定有限截断作用量。极限的存在由 L816–859 证明；$\delta S=\lim\delta S_{r_\infty}$ 另见 L869–926。不能因为各项都能写在有限截断上就逐项取极限。

### L133–138 · 各项的归一化

- EH 的 $+2$ 对应 $\Lambda=-1$。对非零模长的单位法向 $v$，GHY 密度为 $v^2 K/(8\pi G)$；依 L42 给出径向正号及末减初的类空面负号。$-1/(8\pi G)$ 是径向面积 counterterm，不是 GHY 的一部分。
- Joint 的 $+[\int\sqrt h\,\eta]_i^f/(8\pi G)$ 必须配合 D.2 的 $-\sqrt h\,\delta\eta$，最终是 $\eta\delta\sqrt h$。L807 是对同一符号的独立核验。
- 标量 kinetic、mass 均带 $-1/2$。$-\Delta\phi^2/2$ 的变分给 $-\Delta\phi\delta\phi$ 以及 $-\Delta\phi^2\gamma^{ab}\delta\gamma_{ab}/4$，分别进入 $F_\phi$ 与 $\mathcal T^{ab}/2$。L831 的平方配方检验同一系数，无须先设 $E_\phi=0$。

### L146–148 · 场空间向量

定义用主动变换，$\xi$ 与配置无关。只要给出它对坐标场的作用，局域泛函上的作用由链式法则确定。此处的向量并不预设边界上的 $\xi^r=0$。

### L152–155 · 与变分的收缩

用 $\delta g,\delta\phi$ 作为场空间坐标一形式，有 $X_\xi\cdot\delta g=2\nabla_{(\mu}\xi_{\nu)}$、$X_\xi\cdot\delta\phi=\xi^\mu\partial_\mu\phi$。$\delta\xi^\mu=0$ 不代表 $\delta\xi_\mu$、$\delta\xi_\parallel^a$ 或 $\delta(n\cdot\xi)$ 为零，见 D.1。

### L159–162 · 生成元的余项阶数

**建议补一小段。** 要求保持所有允许的场，可以先在精确领头度规上测试。此时

$$\begin{aligned}
(\mathcal L_\xi g)_{rr}&=2r^{-1}\partial_r(\xi^r/r)=o(r^{-3}),\\
(\mathcal L_\xi g)_{ra}&=r^2g^{(0)}_{ab}\partial_r\xi^b+r^{-2}\partial_a\xi^r=o(r^{-1/2}).
\end{aligned}$$

第一式从无穷远积分得 $\xi^r=r\lambda(x)+o(1)$；第二式的 $r^{-2}\partial_a\xi^r=\mathcal O(r^{-1})$，故 $\partial_r\xi^a=o(r^{-5/2})$，积分给 $\xi^a=\xi^{(0)a}+o(r^{-3/2})$。回代一般配置，$2g_{ra}\partial_r\xi^a=o(r^{-3})$，$g_{ra}\partial_b\xi^r=o(r^{1/2})$，其余差项也满足 L116。取向量场具备与 L88 相容的可微渐近展开；若仅假设逐点有界，不能直接对余项求导。

### L166–168 · 边界共形 Killing 方程

$ab$ 分量的 $r^2$ 系数是 $\mathcal L_{\xi^{(0)}}g^{(0)}_{ab}+2\lambda g^{(0)}_{ab}$。固定源要求它为零；二维取迹给 $\lambda=-D^{(0)}_a\xi^{(0)a}/2$。代回既给 L166 也给 L159 的符号。

### L172–174 · 慢模与正文快模的变换

$\xi^r\partial_r(r^{-p})=-p\lambda r^{-p}+o(r^{-p-1})$。取 $p=\Delta$ 得原式。**正文用到但没有显式写出的检查：** 对 L983 的解再取 $p=2-\Delta$。慢模产生的误差 $o(r^{-1-\Delta})$ 比快模小，故

$$
X_\xi\cdot\delta\chi=\xi^{(0)a}D^{(0)}_a\chi+\tfrac{2-\Delta}{2}\chi D^{(0)}_a\xi^{(0)a}.
$$

因而 $X_\xi$ 保持边界方程；bulk 方程由协变性保持。L391、L409 将 $X_\xi$ 限制到预相空间前需要这一点。A 分支不能用相同的不等式，须用 L666 的更强余项。

## 正文：作用量变分与 Noether 荷

### L180–183 · 有限截断下的变分分解

**已有。** 从 L133–138 的完整作用量变分，固定 $r,t$ 所定义的嵌入，不能固定法向量或夹角。下文在有限截断的计算中省略下标 $r_\infty$，记 $[A]_i^f=A_f-A_i$，积分只在不引起混淆时省略坐标微元。由 L42–45 的定向和 $\tau^2=-1$，

$$\begin{aligned}
\int_M\sqrt{-g}\,\nabla_\mu V^\mu
&=\int_\Gamma\sqrt{-\gamma}\,n_\mu V^\mu-\left[\int_\Sigma\sqrt\sigma\,\tau_\mu V^\mu\right]_i^f,\\
\int_\Gamma\sqrt{-\gamma}\,D_aW^a
&=-\left[\int_{\partial\Sigma}\sqrt h\,\tau^{(1)}_aW^a\right]_i^f,\qquad
\int_\Sigma\sqrt\sigma\,\mathscr D_i U^i=\int_{\partial\Sigma}\sqrt h\,n^{(1)}_iU^i.
\end{aligned}$$

第一式的终面通量取负，第二式的终角通量也取负，不再另乘一次 L44 的负号。变分后将 $\Gamma$ 上的全散度移到角上，剩余的 $\Gamma$ 积分才是 L182 的两项。这里尚未取极限，也未令边界变分为零。

### L187–195 · 场方程系数、边界应力和角势

**L188–190，体项。** 写 $p_{\mu\nu}=\delta g_{\mu\nu}$，$p=g^{\mu\nu}p_{\mu\nu}$，$p^{\mu\nu}$ 表示升指标后的 $p_{\mu\nu}$，不是 $\delta g^{\mu\nu}$。令 $G_{\mu\nu}$ 为 Einstein 张量。D.1、D.2（L1253–1257、L1302–1305）给出

$$\begin{aligned}
\delta[\sqrt{-g}(R+2)]&=\sqrt{-g}\left[-(G^{\mu\nu}-g^{\mu\nu})p_{\mu\nu}+\nabla_\mu V^\mu\right],\qquad V^\mu=\nabla_\nu p^{\mu\nu}-\nabla^\mu p,\\
\frac{\delta(\sqrt{-g}L_\phi)}{\sqrt{-g}}
&=\left[\frac12\nabla^\mu\phi\nabla^\nu\phi-\frac14g^{\mu\nu}\big((\nabla\phi)^2+m^2\phi^2\big)\right]p_{\mu\nu}
-\nabla^\mu\phi\nabla_\mu\delta\phi-m^2\phi\delta\phi\\
&=\frac12T^{\mu\nu}p_{\mu\nu}+(\nabla^2\phi-m^2\phi)\delta\phi-\nabla_\mu(\nabla^\mu\phi\,\delta\phi).
\end{aligned}$$

所以 $E_g^{\mu\nu}=-(G^{\mu\nu}-g^{\mu\nu})/(16\pi G)+T^{\mu\nu}/2$。最后的散度在 $\Gamma$ 给 $-n^\mu\nabla_\mu\phi\,\delta\phi$，在终面给 $+\tau^\mu\nabla_\mu\phi\,\delta\phi$。

**L191–194，GHY 消去度规的法向导数。** 取 $(u,q,\epsilon)=(n,\gamma,+1)$ 或 $(\tau,\sigma,-1)$，$K$ 为相应的外曲率迹，$D^{(q)}$ 为面内导数。D.1 的 $\delta u^\mu=-p^{\mu\nu}u_\nu+\epsilon u^\mu p_{uu}/2$ 与 $\delta K=\nabla_\mu\delta u^\mu+u^\mu\nabla_\mu p/2$ 给出，令 $W^\mu=q^{\mu\rho}u^\sigma p_{\rho\sigma}$，

$$\begin{aligned}
u_\mu V^\mu+2\delta K
&=-\nabla_\mu W^\mu-p^{\mu\nu}\nabla_\mu u_\nu
=-D^{(q)}_A W^A-K^{AB}\delta q_{AB},\\
\epsilon\sqrt{|q|}\,u_\mu V^\mu+2\epsilon\,\delta(\sqrt{|q|}K)
&=\epsilon\sqrt{|q|}\left[(Kq^{AB}-K^{AB})\delta q_{AB}-D^{(q)}_A W^A\right].
\end{aligned}$$

第一行中 $\nabla_\mu W^\mu=D^{(q)}_A W^A-\epsilon W^\mu u^\rho\nabla_\rho u_\mu$，恰与 $p^{\mu\nu}\nabla_\mu u_\nu$ 的加速度部分相消。第二行 $-2\epsilon\delta K$ 与 GHY 的 $+2\epsilon\delta K$ 相消，故在 $\Sigma$ 留下 $K^{\Sigma ij}-K^\Sigma\sigma^{ij}$，而在 $\Gamma$ 留下相反次序。D.2 L1309–1345 已完成这两步。两个反项的变分为

$$\begin{aligned}
\frac{1}{\sqrt{-\gamma}}\delta\left[\sqrt{-\gamma}\left(-\frac{1}{8\pi G}-\frac{\Delta}{2}\phi^2\right)\right]
&=-\left(\frac{1}{16\pi G}+\frac{\Delta}{4}\phi^2\right)\gamma^{ab}\delta\gamma_{ab}-\Delta\phi\,\delta\phi.
\end{aligned}$$

按 L182 的 $\mathcal T^{ab}/2$ 读出 L191，标量两项合成 L192 的 $F_\phi$。这里 $\phi^2$ 乘在应力上的系数是 $-\Delta/2$，不是变分密度里的 $-\Delta/4$。

**L194，Hayward 项。** 两个面内散度按 L180–183 的定向在终角均取正。由 L71–74、D.2 L1349–1366，写 $s=\sinh\eta$、$c=\cosh\eta$，

$$\begin{aligned}
c\,\delta\eta&=-p_{n\tau}+\tfrac{s}{2}(p_{nn}-p_{\tau\tau}),\\
\frac{\sqrt h}{16\pi G}\left(p_{n\tau^{(1)}}+p_{\tau n^{(1)}}\right)+\frac{\delta(\sqrt h\eta)}{8\pi G}
&=\frac{-\sqrt h\,\delta\eta+\delta(\sqrt h\eta)}{8\pi G}=\frac{\eta\,\delta\sqrt h}{8\pi G}.
\end{aligned}$$

这里消掉的是夹角变分；一般变分的法向导数已由 GHY 消掉。不能预先置 $\eta=0$ 并丢掉 $\delta\eta$。L197 的引文可具体指 D.1–D.2；标量分部积分和反项变分在这两节之外。

### L199–201 · 体项和径向边界项的联合极限

**已有，B.3 L867–907。** 只对 $\mathcal C$ 作估计。令 $A(r)=r^{2-\Delta}(r\partial_r+\Delta)\phi$。由 $m^2=\Delta(\Delta-2)$，径向主部满足

$$\begin{aligned}
r^{1-\Delta}(r\partial_r+2-\Delta)(r\partial_r+\Delta)\phi&=\partial_r A,\\
\sqrt{-g}E_\phi\delta\phi&=\sqrt{-g^{(0)}}\delta\psi\,\partial_r A+o(r^{-1})+\mathcal O(r^{-1-2\Delta})+o(r^{-2\Delta}),\\
\sqrt{-\gamma}F_\phi\delta\phi&=-\sqrt{-g^{(0)}}\delta\psi\,A+o(1).
\end{aligned}$$

第一积分的上端与最后一行抵消。如 $\phi=r^{-\Delta}\psi+r^{-p}b$，$1<p<2-\Delta$，则 $A=(\Delta-p)b\,r^{2-\Delta-p}$ 可发散，不能离壳分别取极限。引力项在适配 $\Gamma$ 的正交标架中，法法、切切收缩为 $r\,o(r^{-1})o(r^{-1})$，混合收缩为 $r\,o(r^{-2})o(r^{-1/2})$；引力边界项见 L224–226。可积性用到 $2\Delta>1$ 及 L86–90 中 $o$ 带严格额外幂次的约定。

### L205–207 · 每个端面的势单独收敛

**已有，B.1 L766–794、B.3 L909–919。** 在 $\Sigma$ 的正交标架，$K^\Sigma_{ij}$ 与 $\delta\sigma_{ij}$ 均为 $o(r^{-1/2})$，$\sqrt\sigma=\mathcal O(1)$，故引力密度为 $o(r^{-1})$。标量项须保留倾角引起的法向分量：

$$\begin{aligned}
\sqrt\sigma\,\tau^\mu\nabla_\mu\phi\,\delta\phi
&=\sqrt\sigma\left(c\,\tau^{(1)a}D_a\phi+s\,n^\mu\nabla_\mu\phi\right)\delta\phi
=\mathcal O(r^{-1-2\Delta})+o(r^{-1/2-2\Delta}).
\end{aligned}$$

两项都可积。$\delta g^{(0)}=0$ 给 $\delta\sqrt h=o(1)$，故角势 $\eta\delta\sqrt h=o(r^{-1/2})$，极限为零。

### L211–213 · 变分与去截断交换

**已有条件，不能只凭逐点有限。** 对光滑场族 $\Psi(\lambda)$，先在有限截断写

$$\begin{aligned}
S_{r_\infty}[\Psi(\lambda)]-S_{r_\infty}[\Psi(0)]
&=\int_0^\lambda d\lambda'\,\delta S_{r_\infty}[\Psi(\lambda')](\partial_{\lambda'}\Psi).
\end{aligned}$$

B 的 L734、L863 要求对场族与允许变分局部一致的估计。由 B.2 的作用量收敛和 B.3 的联合余项界，可在此式右边先取极限再对 $\lambda$ 求导。对二阶变分使用同一条件。

### L217–220 · 体方程与边界变分的先后

**成立。** 先取支撑在内部的独立变分，不改变任何边界数据。$-16\pi G E_g^{\mu\nu}=0$ 降指标后给 $G_{\mu\nu}-g_{\mu\nu}=8\pi G T_{\mu\nu}$，$E_\phi=0$ 给 Klein–Gordon 方程。随后在满足体方程的背景上测试一般允许变分；此时每个有限截断的体积分都为零，不曾把 L199 的两个离壳极限拆开。

### L224–226 · 度规边界变分的消失

**已有，且不需要体方程。** B.1 L749–755、B.2 L849–853、B.3 L884–887 给出

$$\begin{aligned}
8\pi G\mathcal T^a{}_b&=(K^\Gamma-2)\delta^a_b-(K^{\Gamma a}{}_b-\delta^a_b)-4\pi G\Delta\phi^2\delta^a_b=o(r^{-1}),\\
\sqrt{-\gamma}\,\mathcal T^{ab}\delta\gamma_{ab}&=\mathcal O(r^2)\,o(r^{-3})\,o(r)=o(1).
\end{aligned}$$

最后一个因子用 $\delta g^{(0)}_{ab}=0$。L222 可直接引 B.3。

### L230–232 · 仅用标量体方程确定第二支

**已有，B.5 L975–986。** $E_\phi=0$ 使上文 $\partial_r A=\mathcal O(r^{-1-2\Delta})+o(r^{-2\Delta})$ 可积；定义 $A(\infty)=-(2-2\Delta)\chi$。因 $\Delta<1$，第二次积分为

$$\begin{aligned}
r^\Delta\phi-\psi&=-\int_r^\infty d\rho\,\rho^{-3+2\Delta}A(\rho)=\chi r^{-2+2\Delta}+o(r^{-2+2\Delta}).
\end{aligned}$$

$\chi$ 前的正号由积分方向和 $A(\infty)$ 的负号共同确定。此处不依赖 B.5 后半段的度规坐标变换。

### L236–238 · 标量边界系数的符号

**成立。** B.2 L849 给 $(n^\mu\nabla_\mu-r\partial_r)\phi=o(r^{-1-\Delta})$，而 $1+\Delta>2-\Delta$。于是

$$\begin{aligned}
F_\phi&=-r^{-(2-\Delta)}A(r)+o(r^{-1-\Delta})=(2-2\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}),\\
\sqrt{-\gamma}F_\phi\,o(r^{-1})&=o(r^{\Delta-1}).
\end{aligned}$$

所以只有 $\delta\phi$ 的 $r^{-\Delta}\delta\psi$ 支留下有限贡献。这里背景在体壳上，测试变分不必满足线性化体方程。L234 也可直接引 L885 和 L981。

### L242–244 · 径向边界泛函

**成立。** L224 的度规项消失，L236 的余项在紧边界段上一致趋零，故体壳上有

$$\begin{aligned}
\delta S-[\theta]_i^f&=(2-2\Delta)\int_\Gamma\sqrt{-g^{(0)}}\,\chi\,\delta\psi.
\end{aligned}$$

L243 左侧只表示径向边界部分。若未固定端面数据，不能把右侧当成全部 $\delta S$。

### L248–250 · 自由慢支给出自然边界方程

**成立。** 取 $\delta g=0$，$\delta\phi=f(r)r^{-\Delta}b(x^a)$，$f$ 在大 $r$ 等于一、内部为零，$b$ 支撑在两端之间。此变分属于 $T\mathcal C$，$[\theta]_i^f=0$。令 L242 的配对对任意 $b$ 消失，因 $2-2\Delta\ne0$ 得 $\chi=0$。这不是对离壳配置预设快支系数，也不要求任意 $b$ 都能延拓成线性化解。

### L254–256 · 预辛形式的拉回和有限性

**定义成立；L264 的理由需加强，所需估计已有。** 记 $\iota:\tilde{\mathcal P}\hookrightarrow\mathcal C$，则 $\delta(\iota^*\theta)=\iota^*\delta\theta$。在有限截断先变分，B.3 L923–928 的三项分别来自

$$\begin{aligned}
&\frac{1}{16\pi G}\delta[\sqrt\sigma(K^{\Sigma ij}-K^\Sigma\sigma^{ij})]\wedge\delta\sigma_{ij},\qquad
\delta(\sqrt\sigma\,\tau^\mu\nabla_\mu\phi)\wedge\delta\phi,\qquad
\frac{1}{8\pi G}\delta\eta\wedge\delta\sqrt h.
\end{aligned}$$

前两项要变分动量密度整体，包含测度、法向量和升指标。L734 的局部一致性使这些双线性项仍满足 L205 的收敛界。有限的一形式本身并不保证其场空间导数有有限极限。

### L260–262 · 切片无关性与边界通量

**成立。** 在体解空间对 L242 取外微分，固定 $g^{(0)}$，得

$$\begin{aligned}
0=\delta^2 S&=[\delta\theta]_i^f+(2-2\Delta)\int_\Gamma\sqrt{-g^{(0)}}\,\delta\chi\wedge\delta\psi.
\end{aligned}$$

再拉回 $\tilde{\mathcal P}$，$\iota^*\delta\chi=\delta(\iota^*\chi)=0$，故 $[\Omega]_i^f=0$。仅有体方程不消去最后一项。

### L272–274 · 固定截断上的离壳对称变分

**需补从 D.3 到正文的合并步骤。** 记 $\delta_\xi=X_\xi\cdot\delta$，分别在两面分解同一个 $\xi$：

$$\begin{aligned}
u&=n\cdot\xi,\qquad Y^\mu=\xi^\mu-u n^\mu=\xi_\parallel^\mu,\\
v&=\tau\cdot\xi,\qquad Z^\mu=\xi^\mu+v\tau^\mu,\qquad Z_i=\xi_i.
\end{aligned}$$

这里 $u,v$ 为标量，$\xi=Z-v\tau$，故通常的时间 lapse 是 $-v$。对 $L=(R+2)/(16\pi G)-[(\nabla\phi)^2+m^2\phi^2]/2$，协变性给

$$\begin{aligned}
\delta_\xi(\sqrt{-g}L)&=\partial_\mu(\sqrt{-g}\,\xi^\mu L),\\
\delta_\xi S_{\rm bulk}&=\int_\Gamma\sqrt{-\gamma}\,uL-\left[\int_\Sigma\sqrt\sigma\,vL\right]_i^f.
\end{aligned}$$

固定嵌入时，$\xi$ 一般并不切于任一面，面作用量的变分不能只取面内 Lie 导数。把面内散度产生的角项全归入 $[\alpha_\xi]_i^f$，只将 $\Gamma$ 上剩余的积分归入 $\beta_\xi$。L273 此时是有限截断恒等式，$\beta_\xi$ 尚可依赖场；判定对称性须等到 L297。

### L278–285 · 两个 GHY 项、反项和 Hayward 项逐项合并

**L279–280，端面体积项。** 记 $Q_\Sigma=K^\Sigma_{ij}K^{\Sigma ij}$、$Q_\Gamma=K^\Gamma_{ab}K^{\Gamma ab}$，$R_{\tau\tau}=R_{\mu\nu}\tau^\mu\tau^\nu$、$R_{nn}=R_{\mu\nu}n^\mu n^\nu$。由 D.3 L1374、L1376、L1405，终面 GHY 项在提取 $\sqrt\sigma/(8\pi G)$ 后为

$$\begin{aligned}
-\frac{\delta_\xi(\sqrt\sigma K^\Sigma)}{\sqrt\sigma}
&=-K^\Sigma(\mathscr D_iZ^i-vK^\Sigma)-Z^i\mathscr D_i K^\Sigma+\mathscr D_i\mathscr D^iv-v(R_{\tau\tau}+Q_\Sigma)\\
&=\mathscr D_i(\mathscr D^iv-K^\Sigma Z^i)-v[R_{\tau\tau}+Q_\Sigma-(K^\Sigma)^2].
\end{aligned}$$

与体通量按 $1/(16\pi G)$ 统一系数，Gauss 收缩 $R+2R_{\tau\tau}=R^\Sigma+(K^\Sigma)^2-Q_\Sigma$ 给

$$\begin{aligned}
-v(R+2)-2v[R_{\tau\tau}+Q_\Sigma-(K^\Sigma)^2]
&=-v[R^\Sigma+Q_\Sigma-(K^\Sigma)^2+2].
\end{aligned}$$

这给 L279。L280 是 $-vL_\phi=+v[(\nabla\phi)^2+m^2\phi^2]/2$，没有端面标量反项。

**L281–282，两个面内散度的来源。** 对径向面先用 D.3 L1373、L1375、L1404，保留引力反项 $-1$：

$$\begin{aligned}
\frac{\delta_\xi[\sqrt{-\gamma}(K^\Gamma-1)]}{\sqrt{-\gamma}}
&=(K^\Gamma-1)(D_aY^a+uK^\Gamma)+Y^aD_aK^\Gamma-D_aD^au-u(R_{nn}+Q_\Gamma)\\
&=D_a[(K^\Gamma-1)Y^a-D^au]+u[K^\Gamma(K^\Gamma-1)-R_{nn}-Q_\Gamma],\\
\frac{\delta_\xi(\sqrt{-\gamma}\phi^2)}{\sqrt{-\gamma}}
&=D_a(Y^a\phi^2)+u(K^\Gamma\phi^2+2\phi\,n^\mu\nabla_\mu\phi).
\end{aligned}$$

按本笔记 L180–183 条的两个面内 Stokes 公式，终角处在 $\sqrt h/(8\pi G)$ 之外的引力系数为

$$\begin{aligned}
&\underbrace{\tau^{(1)a}D_a u-(K^\Gamma-1)\tau^{(1)}\!\cdot\xi}_{\Gamma}
+\underbrace{n^{(1)i}\mathscr D_i v-K^\Sigma n^{(1)}\!\cdot\xi}_{\Sigma}
+\underbrace{\delta_\xi\eta+\eta\,\delta_\xi\sqrt h/\sqrt h}_{\text{Hayward}}.
\end{aligned}$$

$\Gamma$ 上的 $-D^a u$ 遇终角负号变成正导数，$\Sigma$ 上的 $+\mathscr D^i v$ 遇外向法向仍为正。展开导数，

$$\begin{aligned}
\tau^{(1)a}D_a u&=\tau^{(1)\mu}K^\Gamma_{\mu\nu}\xi^\nu+\tau^{(1)\mu}n^\nu\nabla_\mu\xi_\nu,\\
n^{(1)i}\mathscr D_i v&=n^{(1)\mu}K^\Sigma_{\mu\nu}\xi^\nu+n^{(1)\mu}\tau^\nu\nabla_\mu\xi_\nu,\\
(\tau^{(1)\mu}n^\nu+n^{(1)\mu}\tau^\nu)\nabla_\mu\xi_\nu
&=\frac{\tau^\mu n^\nu+n^\mu\tau^\nu-s(n^\mu n^\nu-\tau^\mu\tau^\nu)}{c}\nabla_\mu\xi_\nu=-\delta_\xi\eta.
\end{aligned}$$

最后一步正是 D.3 L1411；合并的张量是对称的，无需另添 $1/2$。这消去 $\xi$ 在角的法平面内的导数，留下的 $\eta\,\delta_\xi\sqrt h=\eta\sqrt h\,h^{\mu\nu}\nabla_\mu\xi_\nu$ 只含沿角的导数。于是 L281 的 $K^\Gamma_{\mu\nu}$ 和 $K^\Sigma_{\mu\nu}$ 都取正，两个迹都取负，$+\gamma_{\mu\nu}$ 来自 $-(K^\Gamma-1)$ 的常数部分。标量反项的散度另给

$$\begin{aligned}
-\frac{\Delta}{2}\int_\Gamma\sqrt{-\gamma}\,D_a(Y^a\phi^2)
&=\left[\frac{\Delta}{2}\int_{\partial\Sigma}\sqrt h\,\phi^2\,\tau^{(1)}\!\cdot\xi\right]_i^f,
\end{aligned}$$

即 L282 第一项。以上抵消不要求两个面正交。

**L283，径向引力项。** 提取 $\sqrt{-\gamma}\,u/(16\pi G)$。由 $R-2R_{nn}=R^\Gamma-(K^\Gamma)^2+Q_\Gamma$ 和 $\gamma^{ab}\gamma_{ab}=2$，

$$\begin{aligned}
R+2+2[K^\Gamma(K^\Gamma-1)-R_{nn}-Q_\Gamma]
&=R^\Gamma+(K^\Gamma)^2-Q_\Gamma-2K^\Gamma+2,\\
(K^\Gamma-2)^2-(K^\Gamma_{ab}-\gamma_{ab})(K^{\Gamma ab}-\gamma^{ab})
&=(K^\Gamma)^2-4K^\Gamma+4-(Q_\Gamma-2K^\Gamma+2).
\end{aligned}$$

反项产生的是 $-2K^\Gamma$，不是 $-4K^\Gamma$。这与 B.2 L832 的组合一致。

**L284，径向标量项。** 写 $n\phi=n^\mu\nabla_\mu\phi$。将 $uL_\phi$ 与标量反项非散度部分相加，提取 $-\sqrt{-\gamma}\,u/2$ 后得到

$$\begin{aligned}
(n\phi)^2+D_a\phi D^a\phi+m^2\phi^2+\Delta(K^\Gamma\phi^2+2\phi\,n\phi)
&=(n\phi+\Delta\phi)^2+D_a\phi D^a\phi+\Delta(K^\Gamma-2)\phi^2.
\end{aligned}$$

用的是 $m^2-\Delta^2=-2\Delta$，未使用标量方程。**判断：** L279–284 各项符号均成立。D.3 已给单项变分，未给两面散度与 $\delta_\xi\eta$ 的合并；B.2 的径向恒等式只核对最后两个组合，不能代替角项推导。L287 宜补上述合并及两种 Gauss 收缩。

### L291–293 · 单个端点的 $\alpha_\xi$ 有限

**已有，B.4 L941–971；依赖 L321 括号内等式的离壳版本。** $\delta_\xi S$ 与 $\beta_\xi$ 有限先只给 $[\alpha_\xi]_i^f$ 有限。取初面外区的参考配置 $g=dr^2/r^2+r^2g^{(0)}_{ab}dx^a dx^b$、$\phi=0$。L949–953 给

$$\begin{aligned}
G^a{}_b-\delta^a_b&=\left(-2+\frac{R^{(0)}}{2r^2}+3-\frac{R^{(0)}}{2r^2}-1\right)\delta^a_b=0,\qquad R_{na}=0.
\end{aligned}$$

故 $\tau\cdot n=0$ 时 $\tau_\mu E_g^{\mu\nu}=0$，且 $\mathcal T_{ab}=0$。并非要求 $E_{nn}=0$。由本笔记 L314–323 条的有限截断离壳式，参考初面的 $\alpha_\xi$ 等于 $X_\xi\cdot\theta$ 减一个与大截断无关的内部积分，有有限极限。按 L963 在大 $r$ 插值，只替换初面邻域，保持终面邻域不变，故原终面的 $\alpha_\xi$ 等于插值配置上的 $\delta_\xi S-\beta_\xi+\alpha_{\xi,i}$ 的极限；交换两面再做一次。此论证只用 L321 的有限截断代数，不能先用 L325 的荷有限性，亦不能只引用已拉回的 L321。

### L297–300 · 离壳异常的归一化

**已有，B.4 L932–939。** B.2 L849–850 给两个曲率偏差的二次组合及 $(n\phi+\Delta\phi)^2$ 都是 $o(r^{-2})$，$D_a\phi D^a\phi=\mathcal O(r^{-2-2\Delta})$，$(K^\Gamma-2)\phi^2=o(r^{-1-2\Delta})$。乘 $\sqrt{-\gamma}\,u$ 后仅剩本征曲率，且

$$\begin{aligned}
u&=\frac{\xi^r}{\sqrt{g^{rr}}}=-\frac12D^{(0)}_a\xi^{(0)a}+o(1),\\
\frac{\sqrt{-\gamma}}{16\pi G}uR^\Gamma&\longrightarrow-\frac{\sqrt{-g^{(0)}}}{32\pi G}D^{(0)}_a\xi^{(0)a}R^{(0)}.
\end{aligned}$$

负号来自 L160 的径向分量，非 $\Gamma$ 的向外通量。常数系数 $1/32$ 是 $1/16$ 与 $1/2$ 的乘积。

### L304–306 · 取极限后的 Noether 条件

**成立。** L159–174 保证 $X_\xi$ 是允许变分；L211、L291、L297 使 L273 可以逐项去截断。固定 $g^{(0)}$、场独立的 $\xi$ 及积分区域，$\delta\beta_\xi=0$，不必 $\beta_\xi=0$。若要再把 $X_\xi$ 限制到预相空间，体方程由协变性保持；在 L230 的展开中，$o(1)\partial_r(r^{-\Delta}\psi)$ 和 $o(r^{-3/2})\partial_a(r^{-\Delta}\psi)$ 都是 $o(r^{-(2-\Delta)})$，故

$$\begin{aligned}
\delta_\xi\chi&=\xi^{(0)a}D^{(0)}_a\chi+\frac{2-\Delta}{2}\chi D^{(0)}_a\xi^{(0)a}.
\end{aligned}$$

因而 $\chi=0$ 也被保持。这一步与离壳 $\delta\beta_\xi=0$ 是两个条件。

### L314–323 · 从 $X_\xi\cdot\theta-\alpha_\xi$ 到离壳约束和边界荷

**L315，定义。** 按 L273 的端点符号，荷取 $X_\xi\cdot\theta-\alpha_\xi$。以下先做有限截断、尚未拉回的计算。用 $P^{ij}=K^{\Sigma ij}-K^\Sigma\sigma^{ij}$，由 D.3 L1374 得

$$\begin{aligned}
\frac{1}{16\pi G}\int_\Sigma\sqrt\sigma\,P^{ij}\delta_\xi\sigma_{ij}
&=\frac{1}{8\pi G}\int_\Sigma\sqrt\sigma\left[P^{ij}\mathscr D_i\xi_j-v\big(Q_\Sigma-(K^\Sigma)^2\big)\right]\\
&=\frac{1}{8\pi G}\int_{\partial\Sigma}\sqrt h\, n^{(1)}_iP^{ij}\xi_j
-\frac{1}{8\pi G}\int_\Sigma\sqrt\sigma\left[\xi_j\mathscr D_iP^{ij}+v\big(Q_\Sigma-(K^\Sigma)^2\big)\right].
\end{aligned}$$

**L316–318，面内项。** 分部积分的负项给 L316。将 $-\alpha_\xi$ 的 L279 加入，$v/(16\pi G)$ 所乘系数变成

$$\begin{aligned}
R^\Sigma+Q_\Sigma-(K^\Sigma)^2+2-2[Q_\Sigma-(K^\Sigma)^2]
&=R^\Sigma-Q_\Sigma+(K^\Sigma)^2+2.
\end{aligned}$$

所以 L317 中的二次项正好和 L279 括号内相反。标量势收缩减去 L280 给

$$\begin{aligned}
(\tau^\mu\nabla_\mu\phi)(\xi^\nu\nabla_\nu\phi)-\frac{v}{2}[(\nabla\phi)^2+m^2\phi^2]&=\tau^\mu\xi^\nu T_{\mu\nu}.
\end{aligned}$$

**L319–320，角项。** 分部积分的 $+n^{(1)}_iP^{ij}\xi_j$ 与 L281 的第二项相消；L194 与 L282 的 $\eta\,\delta_\xi\sqrt h$ 也相消。其余只来自 $-\alpha_\xi$，合为

$$\begin{aligned}
\tau^{(1)a}\left[\frac{(K^\Gamma-1)\gamma_{ab}-K^\Gamma_{ab}}{8\pi G}-\frac{\Delta}{2}\phi^2\gamma_{ab}\right]Y^b
&=\tau^{(1)a}\mathcal T_{ab}Y^b.
\end{aligned}$$

这里是 $Y^b=\gamma^b{}_{\mu}\xi^\mu$ 而非直接取坐标分量 $\xi^b$；在一般 $g_{ra}\ne0$ 的截断面两者不同。

**L321，离壳组合。** Codazzi 与 Gauss 在类空切片上的收缩为

$$\begin{aligned}
G_{\tau i}&=\mathscr D_j K^{\Sigma j}{}_i-\mathscr D_i K^\Sigma,\qquad
2G_{\tau\tau}=R^\Sigma+(K^\Sigma)^2-Q_\Sigma,\\
2\tau_\mu\xi_\nu E_g^{\mu\nu}
&=-\frac{Z^iG_{\tau i}-v(G_{\tau\tau}+1)}{8\pi G}+\tau^\mu\xi^\nu T_{\mu\nu}.
\end{aligned}$$

第二行用 $\xi=Z-v\tau$ 和 $g_{\tau\tau}=-1$，逐项重现 L316–318。故对每个截断都有

$$\begin{aligned}
X_\xi\cdot\theta-\alpha_\xi
&=2\int_\Sigma\sqrt\sigma\,\tau_\mu\xi_\nu E_g^{\mu\nu}
+\int_{\partial\Sigma}\sqrt h\,\tau^{(1)a}\mathcal T_{ab}Y^b.
\end{aligned}$$

**独立核对。** 由 $\nabla_\mu T^{\mu\nu}=E_\phi\nabla^\nu\phi$ 和 Bianchi 恒等式，$2\nabla_\mu E_g^{\mu\nu}=E_\phi\nabla^\nu\phi$，故

$$\begin{aligned}
E_g^{\mu\nu}\delta_\xi g_{\mu\nu}+E_\phi\delta_\xi\phi&=2\nabla_\mu(E_g^{\mu\nu}\xi_\nu),\\
D_a\mathcal T^a{}_b&=-\frac{R_{nb}}{8\pi G}-\Delta\phi D_b\phi=2E_{g\,nb}+F_\phi D_b\phi.
\end{aligned}$$

这里 $E_{g\,nb}$ 表示将 $E_g$ 降指标后作法切投影。第一行解释为何没有独立的 $E_\phi$ 约束；第二行是 L331–334 在离壳的版本。代入 L180，$\Gamma$ 上 $Y^b$ 的非散度项消掉，剩余为

$$\begin{aligned}
D_a(\mathcal T^a{}_bY^b)+u\left[2E_{g\,nn}+\mathcal T^{ab}K^\Gamma_{ab}+F_\phi n\phi\right].
\end{aligned}$$

散度积分在终角取负，移到 $X_\xi\cdot\theta-\alpha_\xi$ 后为正；法向括号中 $2E_{g\,nn}=[R^\Gamma-(K^\Gamma)^2+Q_\Gamma+2]/(16\pi G)+T_{nn}$，$T_{nn}=[(n\phi)^2-(D\phi)^2-m^2\phi^2]/2$，与其余两项相加又给 L283–284 的系数。

**L322，最后才取壳。** $E_g=0$ 已足以去掉体约束；$\chi=0$ 用来选定本文的预相空间。由 B.3、B.4，$X_\xi\cdot\theta$ 与 $\alpha_\xi$ 各有极限，从而在壳上剩下的边界积分有限。不能只凭 $\mathcal T^a{}_b=o(r^{-1})$ 推出这一点。**判断：** 本式未见符号或归一化错误。L312、L325 应分别补定义依据、D.3 L1374 及切片 Gauss–Codazzi 收缩，显式把离壳等式放在拉回之前，供 B.4 L957–959 引用。

## 正文：时间演化、Hamiltonian 方程与荷代数

以下取 $1/2<\Delta<1$，$\kappa=8\pi G$。在有限截面上略去 $r_\infty$ 下标，写 $K_{ab}=K^\Gamma_{ab}$，$K=K^\Gamma$，$u^a=\tau^{(1)a}$，$W^a=\sqrt h\,u^a$，$Y^a=\xi_\parallel^a$，$f=n_\mu\xi^\mu$，$p=n^\mu\nabla_\mu\phi$。设 $d_\xi=D^{(0)}_a\xi^{(0)a}$。固定嵌入、$t$、$g^{(0)}$ 和 $\xi^\mu$，不固定 $Y^a,f$。极限与变分采用 L86–98、L734 的可微、局部一致估计。L767–770 还用到 $g^{(0)ab}\partial_at\,\partial_bt<0$，即边界截线仍为空间型；若 L29 只约束有限半径的切片，须补明此条件。

### L331–338 · 有限截面的散度与迹

L332–334：对 L191 取散度，$D\gamma=0$，标量反项给 $-\Delta\phi D_b\phi$。按 L895 的 Codazzi 号和 L218，

$$\begin{aligned}
D_aK^a{}_b-D_bK &= R_{nb}=\kappa pD_b\phi,\\
D_a\mathcal T^a{}_b&=-(p+\Delta\phi)D_b\phi=F_\phi D_b\phi.
\end{aligned}$$

L335–337：边界维数为二，故 $2\kappa\mathcal T^a{}_a=2(K-2)-2\kappa\Delta\phi^2$。对 D.3 L1391 再取迹，用 Einstein 方程的 $nn$ 分量得

$$\begin{aligned}
R^\Gamma&=R-2R_{nn}+K^2-K_{ab}K^{ab}\\
&=-2-2\kappa T_{nn}+K^2-K_{ab}K^{ab},\\
K^2-K_{ab}K^{ab}&=2+2(K-2)+(K-2)^2-(K_{ab}-\gamma_{ab})(K^{ab}-\gamma^{ab}),\\
2T_{nn}&=p^2-D_a\phi D^a\phi-m^2\phi^2.
\end{aligned}$$

解出 $2(K-2)$，再减 $2\kappa\Delta\phi^2$，标量质量系数为 $-\kappa(m^2+2\Delta)=-\kappa\Delta^2$。两条等式均只需体 Einstein 方程，尚未用 $\chi=0$。

### L342–345 · 标量边界方程消去通量

由 B.1 L752、B.5 L981–985，

$$\begin{aligned}
F_\phi&=-(r\partial_r+\Delta)\phi-(n^r-r)\partial_r\phi-n^aD_a\phi\\
&=(2-2\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}).
\end{aligned}$$

后两项分别为 $o(r^{-1-\Delta})$、$o(r^{-3/2-\Delta})$，这里用 $1+\Delta>2-\Delta$。L249 令 $\chi=0$；又 $p-\Delta\phi=\mathcal O(r^{-\Delta})$，故 $(p+\Delta\phi)(p-\Delta\phi)=-F_\phi(p-\Delta\phi)=o(r^{-2})$。符号正确。

### L349–353 · 渐近 Ward 恒等式

L350 用 $D_b\phi=\mathcal O(r^{-\Delta})$ 乘 L343。L351 中两个外曲率平方项都是 $o(r^{-2})$，因为 L753 给 $K^a{}_b-\delta^a_b=o(r^{-1})$；$D_a\phi D^a\phi=\mathcal O(r^{-2-2\Delta})$，其余标量项由 L344 消去。故 $2\kappa\mathcal T^a{}_a=R^\Gamma+o(r^{-2})$。L352 用 L754；并不要求 $R^{(0)}$ 为常数。

### L357–364 · 时间差与反常项的符号

L359 用 L322。令 $J^a=\mathcal T^a{}_bY^b$。在 $(t,x)$ 坐标中 $W_a=-\sqrt{-\gamma}\,\partial_at$，所以

$$\begin{aligned}
\int_{\Gamma_{r_\infty}}\!\mathrm d^2x\sqrt{-\gamma}\,D_aJ^a
&=\left[\int\!\mathrm dx\sqrt{-\gamma}\,J^t\right]_i^f
=-\left[\int\!\mathrm dx\,W_aJ^a\right]_i^f .
\end{aligned}$$

这给 L360 的负号，与 L44 一致。L361 是乘积求导，第一项用 L334，第二项用 $\mathcal T^{ab}$ 对称。用 L349–353、L368–371，

$$\begin{aligned}
\sqrt{-\gamma}\,F_\phi Y^bD_b\phi&=o(1),\\
\sqrt{-\gamma}\,\mathcal T^{ab}D_aY_b
&=\tfrac12\sqrt{-\gamma}\,\mathcal T^a{}_a d_\xi+r^2\mathcal O(1)o(r^{-3})o(r)\\
&=\frac{\sqrt{-g^{(0)}}}{4\kappa}R^{(0)}d_\xi+o(1).
\end{aligned}$$

因此 L362 的系数是 $-1/(4\kappa)$，正是 L299。固定 $g^{(0)},\xi^{(0)}$ 后 $\delta(H_{\xi,f}-H_{\xi,i})=0$，不是一般地 $H_{\xi,f}=H_{\xi,i}$。

### L368–371 · 投影向量与应力张量的阶数

由 L159–167、L750–753，

$$\begin{aligned}
f&=\xi^r/\sqrt{g^{rr}}=-d_\xi/2+o(r^{-1}),\qquad Y^a=\xi^a-fn^a=\xi^{(0)a}+o(r^{-3/2}),\\
\mathcal L_Y\gamma_{ab}&=r^2\mathcal L_{\xi^{(0)}}g^{(0)}_{ab}+o(r)=\gamma_{ab}d_\xi+o(r),\\
\kappa\mathcal T^a{}_b&=(K-2)\delta^a_b-(K^a{}_b-\delta^a_b)-\tfrac\kappa2\Delta\phi^2\delta^a_b=o(r^{-1}).
\end{aligned}$$

第二行中 $r^2\partial_a(Y^b-\xi^{(0)b})=o(r^{1/2})$；第三行用 $2\Delta>1$。再升或降一指标分别得 $\mathcal T^{ab}=o(r^{-3})$、$\mathcal T_{ab}=o(r)$。这两条估计不需要场方程。

### L377–379 · Hamiltonian 方程的符号与切性

按 L254–255、L315，场空间 Cartan 公式给

$$\begin{aligned}
i_{X_\xi}\Omega+\delta H_\xi=\mathcal L_{X_\xi}\theta-\delta\alpha_\xi
\quad\text{在 }\tilde{\mathcal P}\text{ 上}.
\end{aligned}$$

右端逐个时间截面为零是待证命题，不能只由其末、初差为零推出。$X_\xi$ 对体方程的切性来自协变性；将 L160–161 作用于 L985，$o(1)\partial_r(r^{-\Delta}\psi)=o(r^{-1-\Delta})$ 不混入快模，故

$$\begin{aligned}
X_\xi\cdot\delta\chi=\xi^{(0)a}D^{(0)}_a\chi+\tfrac{2-\Delta}{2}d_\xi\chi.
\end{aligned}$$

这补足了 $\chi=0$ 上的切性。负号由 L391–403 的有限截面计算确定。

### L383–387 · 由 ADM 势恢复协变势与角项

记 $V^\mu=g^{\rho\sigma}\delta\Gamma^\mu_{\rho\sigma}-g^{\mu\rho}\delta\Gamma^\sigma_{\rho\sigma}=\nabla_\nu(g^{\mu\rho}g^{\nu\sigma}\delta g_{\rho\sigma})-\nabla^\mu(g^{\rho\sigma}\delta g_{\rho\sigma})$，$v_a=n^\nu\delta g_{a\nu}$。D.2 L1318–1320 给

$$\begin{aligned}
\sqrt\sigma(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij}
&=-\sqrt\sigma\,\tau_\mu V^\mu-2\delta(\sqrt\sigma K^\Sigma)
-\sqrt\sigma\,\mathscr D_i(\sigma^{i\mu}\tau^\nu\delta g_{\mu\nu}).
\end{aligned}$$

最后一项积分给 $-\sqrt h\,n^{(1)\mu}\tau^\nu\delta g_{\mu\nu}$。用 L1356–1357，连同 L194 的 Hayward 余项有

$$\begin{aligned}
-\sqrt h\,n^{(1)\mu}\tau^\nu\delta g_{\mu\nu}+2\eta\,\delta\sqrt h
&=W^av_a+2\delta(\sqrt h\,\eta).
\end{aligned}$$

因此 $2\kappa\theta_g$ 等于 $-\int_\Sigma\mathrm d^2x\sqrt\sigma\,\tau_\mu V^\mu+\int_{\partial\Sigma}\mathrm dx\,W^av_a$ 加上 $-2\delta\int_\Sigma\mathrm d^2x\sqrt\sigma K^\Sigma+2\delta\int_{\partial\Sigma}\mathrm dx\sqrt h\,\eta$。再取 $\delta$ 只去掉两项全变分，**不能去掉** $\delta(W^av_a)=\delta(W^an^\nu)\wedge\delta g_{a\nu}$。这解释 L386 的正号和 $1/(2\kappa)$，也说明它和 B.3 L925 的 $\delta\eta\wedge\delta\sqrt h/\kappa$ 不是单独相等，而与各自体项合起来相等。

L384–385 用 D.1 L1286：$\sqrt\sigma\,\tau_\mu/\sqrt{-g}=-\partial_\mu t$（适配 $t$ 的坐标），变分为零；将 $\sqrt{-g}$ 移入两项的变分，标量部分由 $\delta^2\phi=0$ 得楔积。全式成立于离壳、有限截面，未令 $\eta=0$。

### L391–396 · 收缩的体项、角项和边界应力张量

以下逐项按 $i_X(\delta A\wedge\delta B)=(X A)\delta B-\delta A(X B)$，$X=X_\xi$，$XA=i_X\delta A$。记 $q_{ab}=\delta\gamma_{ab}$，$q=\gamma^{ab}q_{ab}$，$s=n^\mu n^\nu\delta g_{\mu\nu}$，$A=W_aY^a$，$U_a=D^bq_{ab}-D_aq$。D.1 L1287–1295 给

$$\begin{aligned}
\delta W^a&=\tfrac12W^aq-W^bq_b{}^a,\qquad \delta W_a=\tfrac12W_a q,\\
\delta f&=fs/2,\qquad \delta Y^a=fv^a,\qquad \delta A=Aq/2+W_b\delta Y^b.
\end{aligned}$$

**L392 的两个体积分。** 置 $P^\mu=\sqrt{-g}\,\nabla^\mu\phi$，$L_\phi=-[(\nabla\phi)^2+m^2\phi^2]/2$。因 $\delta\xi^\mu=0$，标量收缩为

$$\begin{aligned}
i_X(\delta P^\mu\wedge\delta\phi)
&=\mathcal L_\xi(P^\mu\delta\phi)-\delta(P^\mu\xi^\nu\nabla_\nu\phi)\\
&=\partial_\nu[(\xi^\nu P^\mu-\xi^\mu P^\nu)\delta\phi]
 +\xi^\mu\partial_\nu(P^\nu\delta\phi)-\delta(P^\mu\xi^\nu\nabla_\nu\phi),\\
\partial_\nu(P^\nu\delta\phi)&=\sqrt{-g}\big(E_\phi\delta\phi+\tfrac12T^{\rho\sigma}\delta g_{\rho\sigma}\big)-\delta(\sqrt{-g}L_\phi),\\
i_X(\delta P^\mu\wedge\delta\phi)
&=\partial_\nu[(\xi^\nu P^\mu-\xi^\mu P^\nu)\delta\phi]-\delta(\sqrt{-g}\,T^{\mu\nu}\xi_\nu)\\
&\quad+\sqrt{-g}\,\xi^\mu\big(E_\phi\delta\phi+\tfrac12T^{\rho\sigma}\delta g_{\rho\sigma}\big).
\end{aligned}$$

引力部分用 D.4 L1420–1434。具体地，令 $B^{\mu\nu}=\nabla^\mu\xi^\nu-\nabla^\nu\xi^\mu$，$C^{\mu\nu}=R^{\mu\nu}-g^{\mu\nu}(R/2+1)$。L1423 给 $i_X V^\mu=-\nabla_\nu B^{\mu\nu}+2R^{\mu\nu}\xi_\nu$。与上面相同的向量密度 Lie 导数展开中，用 L1303–1304 写

$$\begin{aligned}
\partial_\nu(\sqrt{-g}V^\nu)&=\delta[\sqrt{-g}(R+2)]+\sqrt{-g}\,C^{\rho\sigma}\delta g_{\rho\sigma},\\
i_X\delta(\sqrt{-g}V^\mu)
&=\partial_\nu\big[\sqrt{-g}(\xi^\nu V^\mu-\xi^\mu V^\nu)+\delta(\sqrt{-g}B^{\mu\nu})\big]\\
&\quad-2\delta(\sqrt{-g}\,C^{\mu\nu}\xi_\nu)+\sqrt{-g}\,\xi^\mu C^{\rho\sigma}\delta g_{\rho\sigma}.
\end{aligned}$$

乘 L385 的 $-1/(2\kappa)$ 再加标量式，非散度项正好是 $-2\delta(\sqrt{-g}E_g^{\mu\nu}\xi_\nu)+\sqrt{-g}\,\xi^\mu(E_g^{\rho\sigma}\delta g_{\rho\sigma}+E_\phi\delta\phi)$，因 $E_g=-C/(2\kappa)+T/2$。用 L1286 收回测度即 L392，$\delta$ 作用于 $\xi_\nu=g_{\nu\rho}\xi^\rho$，不是固定下标分量。

**把散度项投到角上。** 对反对称 $B^{\mu\nu}$，$\tau_\mu\nabla_\nu B^{\mu\nu}=\mathscr D_\nu(\tau_\mu B^{\mu\nu})$（外曲率对称，加速度项抵消）。L1439 把 $\tau_\mu n^{(1)}_\nu$ 的反对称部分换成 $u_\mu n_\nu$。且在 $(t,r,x)$ 中

$$\begin{aligned}
\frac{\sqrt h\,(u_\mu n_\nu-u_\nu n_\mu)}{\sqrt{-g}}
&=-(\partial_\mu t\,\partial_\nu r-\partial_\nu t\,\partial_\mu r),
\end{aligned}$$

故密度中的 $\delta$ 可带过这个比值。标量散度给角密度 $(fW^aD_a\phi-Ap)\delta\phi$。引力散度与 L386 相加，暂乘 $2\kappa$，得到

$$\begin{aligned}
&-fW^aV_a+A n_\mu V^\mu
-\delta(\sqrt h\,u_\mu n_\nu B^{\mu\nu})+i_X[\delta(W^an^\nu)\wedge\delta g_{a\nu}].
\end{aligned}$$

**L395 的两组导数。** 展开楔积的第二项成 $-\delta(W^an^\nu\mathcal L_\xi g_{a\nu})+W^an^\nu\mathcal L_\xi\delta g_{a\nu}$。与 $B$ 的变分相加，$\nabla_n\xi_a$ 抵消，余 $-2\delta[W^a(D_af-K_{ab}Y^b)]$（L1445–1447）。再用 L1312 的 $n_\mu V^\mu=-2\delta K-K^{bc}q_{bc}-D_bv^b$，角密度成为

$$\begin{aligned}
&(XW^a)v_a+W^a\big[(Xn^\nu)\delta g_{a\nu}+n^\nu\mathcal L_\xi\delta g_{a\nu}-fV_a\big]\\
&\quad-2\delta[W^a(D_af-K_{ab}Y^b)]-A(2\delta K+K^{bc}q_{bc}+D_bv^b).
\end{aligned}$$

L1453–1455 的方括号可在背景的 Gaussian 法坐标 $\rho$ 验算，$g_{\rho\rho}=1$、$g_{\rho a}=0$，但不令 $s,v_a$ 为零。用 $\Gamma^\rho_{ab}=-K_{ab}$、$\Gamma^a_{\rho b}=K^a{}_b$，

$$\begin{aligned}
V_a&=\partial_\rho v_a+Kv_a+U_a-D_as,\\
Xn^\rho&=-\partial_\rho f,\qquad Xn^b=-\partial_\rho Y^b-D^bf,\\
n^\nu\mathcal L_\xi\delta g_{a\nu}
&=\mathcal L_Yv_a+f\partial_\rho v_a+sD_af+q_{ab}\partial_\rho Y^b+v_a\partial_\rho f,\\
(Xn^\nu)\delta g_{a\nu}+n^\nu\mathcal L_\xi\delta g_{a\nu}-fV_a
&=\mathcal L_Yv_a+2D_a\delta f-q_{ab}D^bf-f(U_a+Kv_a).
\end{aligned}$$

这里 $sD_af+fD_as=2D_a\delta f$。与 $-2\delta(W^aD_af)$ 合并，$D_a\delta f$ 消去，剩下

$$\begin{aligned}
-2\delta W^aD_af-W^aq_{ab}D^bf-fW^aU_a
&=W^a\big[(q_{ab}-\gamma_{ab}q)D^bf-fU_a\big].
\end{aligned}$$

除以 $2\kappa$ 即 L395，两项的相对负号正确。

**L393 与 L394 的应力张量项。** 由 L1288、L1373，

$$\begin{aligned}
XW^a&=W^a(D_bY^b+fK)-W^b(D_bY^a+D^aY_b+2fK_b{}^a),\\
(XW^a)v_a+W^a(\mathcal L_Yv_a-fKv_a)-A D_bv^b
&=W_aD_b(Y^bv^a-Y^av^b)-2W^aK_{ab}\delta Y^b.
\end{aligned}$$

第一项由 L430–437 积分为零；第二项一般不为零。D.4 L1458–1464 若说所有含 $v_a$ 的项都是散度，须明确先从 $2\delta(W^aK_{ab}Y^b)$ 中拆出 $+2W^aK_{ab}\delta Y^b$ 配对。保留总变分时，实际余项为

$$\begin{aligned}
&2\delta(W^aK_{ab}Y^b)-2W^aK_{ab}\delta Y^b-2A\delta K-AK^{bc}q_{bc}\\
&=2\kappa\Big[-\delta(W^a\mathcal T^{\rm BY}_{ab}Y^b)+W^a\mathcal T^{\rm BY}_{ab}\delta Y^b
 +\tfrac A2\mathcal T_{\rm BY}^{bc}q_{bc}\Big],\\
\mathcal T^{\rm BY}_{ab}&=(K\gamma_{ab}-K_{ab})/\kappa .
\end{aligned}$$

第二行展开时用 $\delta A=Aq/2+W_b\delta Y^b$。最后恢复 L191 的两项反项 $c\gamma_{ab}$，$c=-1/\kappa-\Delta\phi^2/2$。它们对方括号的贡献为

$$\begin{aligned}
-\delta(cA)+cW_b\delta Y^b+\tfrac12Acq=-A\delta c=A\Delta\phi\,\delta\phi.
\end{aligned}$$

因此将 $\mathcal T^{\rm BY}$ 换成 $\mathcal T$ 时，必须在原标量项 $(fW^aD_a\phi-Ap)\delta\phi$ 中减去同一贡献，得到 $fW^aD_a\phi\,\delta\phi+A F_\phi\delta\phi$。这逐项给出 L393–394；$W^a\mathcal T_{ab}\delta Y^b$ 来自场依赖投影，不是 $\delta\xi^\mu$。L391–396 的结果正确，D.4 未单独给出标量和反项的这一步重组。

### L400–403 · 拉回、取极限及 L398 的计数错误

L392 在 $E_g=E_\phi=0$、$\delta E_g=0$ 上为零。L393 第一项是保留的荷变分。L398 称第三、四、五个积分衰减，**若按积分号计数，明确应改为第四、五、六个**。具体地，$W^a=\mathcal O(1)$，$A=\mathcal O(r^2)$，$q_{ab}=o(r)$，$q=o(r^{-1})$，$v_a=n^r\delta g_{ar}+n^bq_{ab}=o(r^{1/2})$。于是

$$\begin{aligned}
W^a\mathcal T_{ab}\delta Y^b&=\mathcal O(1)o(r)o(r^{-3/2})=o(r^{-1/2}),\\
A(\tfrac12\mathcal T^{ab}q_{ab}+F_\phi\delta\phi)&=\mathcal O(r^2)[o(r^{-3})o(r)+o(r^{-(2-\Delta)})\mathcal O(r^{-\Delta})]=o(1),\\
fW^aD_a\phi\,\delta\phi&=\mathcal O(r^{-2\Delta})=o(r^{-1}),\\
W^a[(q_{ab}-\gamma_{ab}q)D^bf-fU_a]&=o(r)\mathcal O(r^{-2})+o(r^{-1})=o(r^{-1}).
\end{aligned}$$

第二行用 $\chi=0$。这给 L401。L402 交换变分与极限可直接用 B.3 L928 和上列估计：沿光滑解族，L391 将有限截面荷的导数写成 $-i_X\delta\theta_{r_\infty}$ 加局部一致趋零的余项，导数局部一致收敛；荷本身由 L314–323、B.4 有极限，沿族积分即证。仅有荷有限不足以交换这两个操作。

### L409–412 · 荷的括号与测度变化

L410 采用 $\{H_1,H_2\}=X_2H_1=\Omega(X_2,X_1)$，与 L378 的负号一致；在预相空间上加核方向不改变此值。对 L322 求导本有两项。D.1 L1288、1295 给

$$\begin{aligned}
\delta(W^aY_1^b)&=\big(\tfrac12W^aq-W^cq_c{}^a\big)Y_1^b+W^af_1v^b=o(r^{-1})+o(r^{-3/2}).
\end{aligned}$$

乘 $\mathcal T_{ab}=o(r)$ 后为 $o(1)$，可取 $\delta=X_2$。故 L411 正确；L414 的“vanishes”指乘积取极限，不是有限截面投影和测度不变。

### L416–418 · 降指标产生的补偿项

令 $\widehat\delta_\xi=X_\xi\cdot\delta-\mathcal L_Y$。L218 在三维等价于 $R_{\mu\nu}=-2g_{\mu\nu}+\kappa(\nabla_\mu\phi\nabla_\nu\phi+m^2\phi^2g_{\mu\nu})$；代入 L1397–1398 即 D.5 L1471–1472。对 $\kappa\mathcal T^a{}_b=(K-1-\kappa\Delta\phi^2/2)\delta^a_b-K^a{}_b$ 用 $\widehat\delta_\xi\phi=fp$，得

$$\begin{aligned}
\kappa\widehat\delta_\xi\mathcal T^a{}_b
&=(D^aD_b-\delta^a_bD^2)f+\kappa f(D^a\phi D_b\phi-K\mathcal T^a{}_b)+f\delta^a_b\,B,\\
B&=\tfrac12R^\Gamma+2-\kappa m^2\phi^2-\kappa D_c\phi D^c\phi-K(1+\tfrac\kappa2\Delta\phi^2)-\kappa\Delta\phi p\\
&=\tfrac12R^\Gamma-\kappa\mathcal T^c{}_c+\kappa\Delta\phi F_\phi-\tfrac\kappa2\Delta\phi^2(K-2)-\kappa D_c\phi D^c\phi.
\end{aligned}$$

最后一行用 $m^2=\Delta(\Delta-2)$ 和 L335。首两项由 L351 抵消到 $o(r^{-2})$，其余分别为 $o(r^{-2})$、$o(r^{-1-2\Delta})$、$\mathcal O(r^{-2-2\Delta})$。降指标必须同时变分 $\gamma_{ac}$；L1373 给 $\widehat\delta_\xi\gamma_{ac}=2fK_{ac}$，所以

$$\begin{aligned}
\widehat\delta_\xi\mathcal T_{ab}
&=\kappa^{-1}(D_aD_b-\gamma_{ab}D^2)f
 + f(2K_{ac}-K\gamma_{ac})\mathcal T^c{}_b+o(1).
\end{aligned}$$

第二项为 $o(r)o(r^{-1})=o(1)$，这正是 L1487–1492；不能先把 $-K\mathcal T^a{}_b$ 略去。$D-D^{(0)}=o(r^{-1})$（指连接系数差），$\gamma_{ab}\gamma^{cd}=g^{(0)}_{ab}g^{(0)cd}+o(r^{-1})$，再用 $f=-d_\xi/2+o(r^{-1})$ 得 L417 的 $-1/(2\kappa)$。

### L422–426 · Lie 括号、曲率项与反对称中心项

先在有限截面取 $Y=\xi_{1\parallel}$、$Z=\xi_{2\parallel}$、$J^a=\mathcal T^a{}_bY^b$，写 $d_i=d_{\xi_i}$。由 L369，$\mathcal L_Z\gamma^{ab}=-d_2\gamma^{ab}+o(r^{-3})$，$D_bZ^b=d_2+o(r^{-1})$。故 L411 中 Lie 导数项满足

$$\begin{aligned}
\gamma^{ac}(\mathcal L_Z\mathcal T_{cb})Y^b
&=\mathcal L_Z J^a+(D_bZ^b)J^a+\mathcal T^a{}_b[Y,Z]^b+o(r^{-2})\\
&=D_b(Z^bJ^a-Z^aJ^b)+Z^aD_bJ^b+\mathcal T^a{}_b[Y,Z]^b+o(r^{-2}),\\
D_bJ^b&=F_\phi Y^bD_b\phi+\tfrac12\mathcal T^{bc}\mathcal L_Y\gamma_{bc}
=\frac{R^{(0)}d_1}{4\kappa r^2}+o(r^{-2}).
\end{aligned}$$

第一行的正号来自 $-\mathcal T^a{}_b\mathcal L_ZY^b=\mathcal T^a{}_b[Y,Z]^b$。乘 $W_a=\mathcal O(r^2)$ 后，散度按 L430–437 积分为零；$[Y,Z]^a-[\xi_1,\xi_2]_\parallel^a=o(r^{-3/2})$，因 $\xi_i^r\partial_r\xi_j^a=o(r^{-3/2})$ 且 $f_i n^a=o(r^{-3/2})$，故括号项给 $H_{[\xi_1,\xi_2]}$。此推导不假设 $\mathcal T_{ab}$ 逐点有有限极限。

以下只在共形边界计算，暂以 $D,g,R,Y,Z$ 表示 $D^{(0)},g^{(0)},R^{(0)},\xi_1^{(0)},\xi_2^{(0)}$。由 $W_a/r^2\to-\sqrt{-g}\,\partial_at$，连同 L417，扣除 Lie 括号后的余项为

$$\begin{aligned}
-\frac1{4\kappa}\int_{\partial\Sigma}\!\mathrm dx\sqrt{-g}\,
\left[Rd_1 Z^t-2Y^b(D^tD_b-\delta^t_bD^2)d_2\right].
\end{aligned}$$

为处理 Hessian，用 $D^aY_b+D_bY^a=\delta^a_b d_1$ 及其散度 $D^2Y^a=-R^a{}_bY^b$。于是

$$\begin{aligned}
D_b(D^aY^b-D^bY^a)&=D^ad_1+2R^a{}_bY^b=D^ad_1+RY^a,\\
D_b(Y^bD^as-Y^aD^bs)&=Y^b(D^aD_b-\delta^a_bD^2)s+(D^aY^b)D_bs,\\
D_b[(D^aY^b-D^bY^a)s]&=(D^ad_1+RY^a)s+2(D^aY^b)D_bs-d_1D^as .
\end{aligned}$$

此处 $s$ 为任意边界标量。两倍第二式减第三式，令 $s=d_2$，得

$$\begin{aligned}
2Y^b(D^aD_b-\delta^a_bD^2)d_2
&=D_b\big[2(Y^bD^ad_2-Y^aD^bd_2)-(D^aY^b-D^bY^a)d_2\big]\\
&\quad+d_2(D^ad_1+RY^a)-d_1D^ad_2 .
\end{aligned}$$

方括号反对称，积分又由 L430–437 为零。余项因此是

$$\begin{aligned}
-\frac1{4\kappa}\int_{\partial\Sigma}\!\mathrm dx\sqrt{-g}\,g^{at}
\left[d_1(D_ad_2+RZ_a)-d_2(D_ad_1+RY_a)\right].
\end{aligned}$$

这正是 L424–425。$Rd_1 Z_a$ 来自应力张量的迹，$-Rd_2Y_a$ 来自交换协变导数，两处不能只保留其一。固定边界数据后余项在场空间为常数，因而是中心项。平直圆柱取 $Y=F(x^+)\partial_+$、$Z=G(x^+)\partial_+$、$x^+=t+x$，所得 $\int\mathrm dx\,(F'G''-G'F'')/(32\pi G_{\rm N})=-\int\mathrm dx\,F G'''/(16\pi G_{\rm N})$，其中 $G_{\rm N}$ 表示牛顿常数。符号与 L409 的括号次序一致。原文从 L417 到 L423 真正略去的是上述两次反对称散度分解，不是还需另假定一个中心荷。

### L430–435 · 闭合角上的反对称散度

恢复有限截面记号。L431 对两个指标分别插入 $\delta^a_c=h^a{}_c-u^au_c$；L432 用 $u_cu_dS^{cd}=0$。置 $V^a=h^a{}_cu_dS^{cd}$，则 $h^b{}_du_cS^{cd}=-V^b$。逐项收缩得

$$\begin{aligned}
u_aD_b(h^a{}_ch^b{}_d S^{cd})&=-(D_bu_a)h^a{}_ch^b{}_dS^{cd}=-K^H_{dc}S^{cd}=0,\\
-u_aD_b(u^bV^a)&=-u_au^bD_bV^a,\\
-u_aD_b(u^ah^b{}_du_cS^{cd})&=D_b(h^b{}_du_cS^{cd})=-D_bV^b.
\end{aligned}$$

第二行用 $u_aV^a=0$，第三行用 $u_au^a=-1$。相加即 $-h^b{}_aD_bV^a$，是角上内禀散度的负值，因截面闭合而积分为零。适配坐标下还可直接核对 $\sqrt h\,u_aD_bS^{ab}=-\partial_x(\sqrt{-\gamma}S^{tx})$。同一证明适用于 $g^{(0)}$；闭合性正是 L1461 及 L422–426 两次分部积分所需的条件。

## Appendix A · 慢衰减分支的构造

下文沿用 L86–98 的强渐近记号：$o(r^\lambda)$ 对每组所需导数都有正幂余量，$\mathcal O(r^\lambda)$ 还指定了首项系数；对场族的局部一致性见 L734、1033。取 $\kappa=8\pi G$，$m^2=\Delta(\Delta-2)$，在径向计算中暂记 $D_r=r\partial_r$、$B=r^2g_{rr}$、$z=\sqrt\kappa\phi$，$x=\sqrt\kappa\psi r^{-\Delta}$，$P=(D_r+2-\Delta)(D_r+\Delta)$。$x$ 在幂级数中不是角坐标。A.1 先用在壳方程求系数；L493 以后把这些系数关系作为构型空间的定义，不再把整个径向方程当作离壳恒等式。

### L451–455 · 初始度规条件

**假设，非由正文推出。** 相较 L116–121，放宽 $g_{rr}$，却加强 $g_{ra},g_{ab}$。把 L740–745 用在 $B=1+o(1)$ 上，得到

$$\begin{aligned}
(g^{rr})^{-1}&=B/r^2-\gamma^{ab}g_{ra}g_{rb}=B/r^2+\mathcal O(r^{-4}),\\
n^\mu\partial_\mu&=(B^{-1/2}+\mathcal O(r^{-2}))D_r+\mathcal O(r^{-2})\partial_a,\\
K^{\Gamma a}{}_{b}&=B^{-1/2}\delta^a_b+\mathcal O(r^{-2}),\qquad R^\Gamma=\mathcal O(r^{-2}).
\end{aligned}$$

最后一行用 $\partial_r\gamma_{ab}=2rg^{(0)}_{ab}+\mathcal O(r^{-1})$、$D_ag_{rb}=\mathcal O(r^{-1})$。这里用不到完整的 L493。

### L459–461 · 法向约束确定 $A_1$

**需补推导，系数正确。** $nn$ 投影给出

$$\begin{aligned}
(K^\Gamma)^2-K^\Gamma_{ab}K^{\Gamma ab}-R^\Gamma-2
&=\kappa[(n^\mu\nabla_\mu\phi)^2-D_a\phi D^a\phi-m^2\phi^2],\\
2(B-1)&=m^2Bz^2-(D_rz)^2+\mathcal O(r^{-2})\\
&=(m^2-\Delta^2)x^2+o(r^{-2\Delta})=-2\Delta x^2+o(r^{-2\Delta}).
\end{aligned}$$

第二行先将约束乘 $B$。故 $A_1=-\Delta$。要排除**正文原条件**下的非零 $\psi$，不能仅在加强横向衰减后得出；C.1 L1037–1049 已另证：正文条件使左边为 $o(r^{-1})$，右边首项为 $2\Delta x^2$。

### L465–467 · 三次源项

**需补推导。** 只需 $z=x+o(r^{-\Delta})$。由下文 L511 的径向分解，$Pz=m^2(B-1)z+\tfrac12(D_r\log B)D_rz+\mathcal O(r^{-2-\Delta})$。因 $D_rx=-\Delta x$，

$$\begin{aligned}
D_r\log B&=-2\Delta A_1x^2+o(r^{-2\Delta}),\\
Pz&=(m^2+\Delta^2)A_1x^3+o(r^{-3\Delta})=2\Delta^2(1-\Delta)x^3+o(r^{-3\Delta}).
\end{aligned}$$

除 $\sqrt\kappa$ 后 $2\kappa=16\pi G$。$2+\Delta>3\Delta$，故横向导数不改此系数。

### L471–473 · 反演径向算子与三次余项

**需补积分。** $P r^{-s}=(s-\Delta)(s-2+\Delta)r^{-s}$。在 $s=3\Delta$ 处分母为 $4\Delta(2\Delta-1)$，故

$$\begin{aligned}
c_1&=-\frac{\Delta(1-\Delta)}{2(1-2\Delta)},\qquad \kappa c_1=-\frac{4\pi G\Delta(1-\Delta)}{1-2\Delta}.
\end{aligned}$$

设 $w=z-x-c_1x^3$，$Pw=e=o(r^{-3\Delta})$。先从固定半径积分，再用 $r^\Delta w\to0$：

$$\begin{aligned}
(D_r+\Delta)w&=r^{-(2-\Delta)}\left[b(x^a)+\int_{r_0}^{r}s^{1-\Delta}e(s)\,\mathrm ds\right],\\
w&=-r^{-\Delta}\int_r^\infty s^{\Delta-1}(D_s+\Delta)w(s)\,\mathrm ds.
\end{aligned}$$

将正幂余量缩小到小于 $2-4\Delta$ 即得 $w=o(r^{-3\Delta})$，快齐次模尚未定。相同估计可对切向导数重复，径向导数由方程恢复。$3\Delta=1$ 时非零系数也不属 $o(r^{-1})$。

### L477–479 · 四次回授与 $A_2$

**需补展开。** 在 L459 的约束中，$Bz^2=x^2+(A_1+2c_1)x^4+o(r^{-4\Delta})$，$(D_rz)^2=\Delta^2(x^2+6c_1x^4)+o(r^{-4\Delta})$。因此

$$\begin{aligned}
2A_2&=m^2(A_1+2c_1)-6\Delta^2c_1\\
&=\Delta^2(2-\Delta)-4\Delta(1+\Delta)c_1=\frac{\Delta^2(4-5\Delta)}{1-2\Delta}.
\end{aligned}$$

$4\Delta<2$ 使几何误差 $\mathcal O(r^{-2})$ 在此阶之外。L481 的第二个 `(cite)` 若指只保留 $A_1$，需明确写成 $B=1-\Delta x^2+o(r^{-1})$；它在 $4\Delta\le1$ 时确实不够。

### L483–485 · 五次源、快模与共振

**需补展开；原源项正确。** $D_r\log B=-2\Delta A_1x^2-\Delta(4A_2-2A_1^2)x^4+o(r^{-4\Delta})$。扣去 $P(c_1x^3)$ 后，$x^5$ 的系数为

$$\begin{aligned}
&m^2(A_2+A_1c_1)+\Delta^2(2A_2-A_1^2+3A_1c_1)\\
&=\Delta(3\Delta-2)A_2+2\Delta(2\Delta-1)A_1c_1-\Delta^2A_1^2\\
&=-\frac{\Delta^3(10-26\Delta+15\Delta^2)}{2(1-2\Delta)}.
\end{aligned}$$

$B-1$ 和 $D_r\log B$ 都从 $r^{-2\Delta}$ 开始，故只需 $z$ 已知到 $o(r^{-3\Delta})$；$2+\Delta>5\Delta$ 保证几何误差足够小。在 $\Delta<1/3$ 时再除 $8\Delta(3\Delta-1)$，得到

$$\begin{aligned}
c_2&=\frac{\Delta^2(10-26\Delta+15\Delta^2)}{16(1-2\Delta)(1-3\Delta)}.
\end{aligned}$$

在 $0<\Delta\le1/5$ 它非零且 $5\Delta\le1$。在 $\Delta>1/3$ 时快模先于五次项，L483 是**源的**展开，不能直接说场的下一项是五次项。$\Delta=1/3$ 时源系数为 $-1/6$，$P(x^5\log r)=-\tfrac43 x^5$，故 $z$ 含 $+x^5\log r/8$；L491 已把这类共振排除。

### L493–498 · 从在壳渐近系数到离壳构型空间

**定义；需区分两条截断线。** $1/\Delta\notin\mathbb Z$，$N=\lfloor1/\Delta\rfloor$。于是

$$\begin{aligned}
2N\Delta&<2<(2N+2)\Delta,\\
(2N-1)\Delta&<2-\Delta<(2N+1)\Delta.
\end{aligned}$$

这里保留 $B$ 中指数小于 $2$ 的所有偶次幂、$z$ 中快模之前的所有奇次幂，比 L487 只为维持 $o(r^{-1})$ 所需者更多。$\psi,\chi$ 独立可变，$A_k,c_j$ 固定；$\delta g_{rr}$ 中已写出的项随 $\psi$ 一同变化。定义不声称任意这样的边界数据都延拓为全局解，也未证明这是使作用量有限的最弱条件。

### L504–507 · 截断多项式

**已有。** $\sqrt\kappa(\kappa^j\psi^{2j+1}r^{-(2j+1)\Delta})=x^{2j+1}$，$r^2\mathcal O(r^{-4})=\mathcal O(r^{-2})$。故 $B=A+\mathcal O(r^{-2})$，$z-C=\sqrt\kappa\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)})$，$A(0)=C'(0)=1$。$C$ 不含快模。

### L511–514 · 两条径向方程的精度

**法向方程见 L459；标量方程需补。** 令 $v=n^\mu\nabla_\mu\phi$。由 $n^\nu\nabla_\nu n_a=D_a\log\sqrt{g^{rr}}$，

$$\begin{aligned}
\nabla^2\phi&=n^\mu\nabla_\mu v+K^\Gamma v+D_aD^a\phi-D^a\log\sqrt{g^{rr}}D_a\phi,\\
v&=B^{-1/2}D_r\phi+\mathcal O(r^{-2-\Delta}),\\
B\nabla^2\phi&=D_r^2\phi+\left(2-\tfrac12D_r\log B\right)D_r\phi+\mathcal O(r^{-2-\Delta}).
\end{aligned}$$

用 $\nabla^2\phi=m^2\phi$ 并移项即得 L513。这里 $D_aD^a\phi$ 有一个 $\gamma^{ab}=\mathcal O(r^{-2})$，移位 $n^a$ 也为 $\mathcal O(r^{-2})$；约束中的 $(K^\Gamma)^2-K^\Gamma_{ab}K^{\Gamma ab}=2/B+\mathcal O(r^{-2})$ 只保证 L512 的精度。

### L518–521 · 径向余项与形式幂级数余项

**需补逻辑；若作直接的余项换算则错误。** $D_r C=-\Delta xC'$，$D_r^2 C=\Delta^2(x^2C''+xC')$，$D_r\log A=-\Delta xA'/A$。第一式中 $C(z-C)$ 恰从 $r^{-2}$ 开始。第二式左侧 $P$ 湮灭快模，右侧它乘 $A-1$ 或 $D_r\log A$ 为 $\mathcal O(r^{-2-\Delta})$，最后将标量式除 $\Delta$。所以首先得到的是

$$\begin{aligned}
(2-m^2C^2)A-2+\Delta^2 x^2(C')^2&=\mathcal O(r^{-2}),\\
\Delta x^2 C''+(\Delta-2)xC'-(\Delta-2)AC-\frac{\Delta x^2}{2}\frac{A'}A C'&=o(r^{-(2-\Delta)}).
\end{aligned}$$

$\mathcal O(r^{-2})$ **不**蕴含 $\mathcal O(x^{2N+2})$。应在 $\psi\ne0$ 处比较低于截断线的各阶系数，或直接将其置零作为普适系数的定义。左侧分别是 $x$ 的解析偶、奇函数，且 $A(0)=1$；消去至 $x^{2N},x^{2N-1}$ 后才有 L519–520 的 Taylor 余项。所得恒等式在 $\psi=0$ 仍成立，而恒为零的 $\psi$ 本身不能确定这些系数。

### L525–528 · 三角递推与非共振条件

**递推正确。** $x^{2k}$ 阶的 $AC^2$ 至多用 $A_{k-1},c_{k-1}$；$x^2(C')^2$ 至多用 $c_{k-1}$。求出 $A_k$ 后，标量式右侧 $x^{2k+1}$ 阶至多用 $A_k,c_{k-1}$。左侧对 $x^{2j+1}$ 的乘子为

$$\begin{aligned}
\Delta(2j+1)2j+(\Delta-2)2j=4j((j+1)\Delta-1).
\end{aligned}$$

$1\le j<N$ 时 $(j+1)\Delta\le N\Delta<1$。依次求 $A_1,c_1,\ldots,A_{N-1},c_{N-1},A_N$，不需要 $c_N$。若 $1/\Delta$ 为整数，在 $j=1/\Delta-1$ 处需另检验相容性。L526 的左圆右方括号不配对，是排版错误。

**若要从 L451 和 $z=x+o(r^{-\Delta})$ 证明在壳展开，可补以下归纳。** 设 $z=\sum_{l=0}^{j-1} c_l x^{2l+1}+o(r^{-(2j-1)\Delta})$，其中 $1\le j\le N$。约束可解为 $B=(2-(D_rz)^2)/(2-m^2z^2)+\mathcal O(r^{-2})$，故确定到 $x^{2j}$ 阶。标量右侧随之确定到 $x^{2j+1}$ 阶；$j<N$ 时用 L471 的两次积分，取余量小于 $2-(2j+2)\Delta$。到 $j=N$ 时，扣掉 $C$ 后有 $P(z-C)=o(r^{-(2-\Delta)})$，因 $2+\Delta$ 与 $(2N+1)\Delta$ 都大于 $2-\Delta$。此时 $\partial_r[r^{2-\Delta}(D_r+\Delta)(z-C)]=o(r^{-1})$ 可积；令极限为 $-(2-2\Delta)\sqrt\kappa\chi$，第二次积分得到 L497。将快模放回约束，交叉项为 $\mathcal O(r^{-2})$，即 L494 所需精度。此论证只约束已有解的渐近式。

### L536–541 · 裸作用量与定向

**已有。** 从 L133–138 去掉 $-\kappa^{-1}\int_\Gamma\sqrt{-\gamma}$ 与 $-\Delta\int_\Gamma\sqrt{-\gamma}\phi^2/2$。$n^2=1,\tau^2=-1$，GHY 项在 $\Gamma,\Sigma_f,\Sigma_i$ 的符号分别为 $+,-,+$；Hayward 项为末端减初端。比较 $r_0$ 与 $r_\infty$ 时内管的符号还要反向。

### L545–547 · 径向 Gauss 分解

**已有恒等式，推导如下。** 对 $a^\mu=n^\nu\nabla_\nu n^\mu$，Gauss 式与协变导数换序给出

$$\begin{aligned}
R&=R^\Gamma+2R_{\mu\nu}n^\mu n^\nu-(K^\Gamma)^2+K^\Gamma_{ab}K^{\Gamma ab},\\
R_{\mu\nu}n^\mu n^\nu&=\nabla_\mu a^\mu-n^\mu\nabla_\mu K^\Gamma-K^\Gamma_{ab}K^{\Gamma ab}.
\end{aligned}$$

用 $n^\mu\nabla_\mu K^\Gamma=\nabla_\mu(K^\Gamma n^\mu)-(K^\Gamma)^2$ 即得散度前的 $-2$。

### L551–556 · 两个径向端点及两个时间端点

**B.1–B.2 已有，L792–795、805–820 是精确几何计算，不限 $\Delta$。** 径向散度通量为 $-\kappa^{-1}[\int_{\Gamma_r}\sqrt{-\gamma}K^\Gamma]_{r_0}^{r_\infty}$，恰抵径向 GHY。时间末端加上其 GHY 后的被积因子是

$$\begin{aligned}
\tau_\mu(K^\Gamma n^\mu-a^\mu)-K^\Sigma
&=-\cosh\eta K^H-n^{(1)i}\mathscr D_i\eta\\
&=-\mathscr D_i(\eta n^{(1)i})+\eta\cosh\eta\,h^{ab}K^\Gamma_{ab}+(\eta\sinh\eta-\cosh\eta)K^H.
\end{aligned}$$

第一项给 $-[\int_{\partial\Sigma_r}\sqrt h\,\eta]_{r_0}^{r_\infty}$，抵掉 Hayward；其余乘 $\sqrt\sigma=\sqrt h/(\sqrt{g^{rr}}\cosh\eta)$ 即 L554。初端整体反号。物质项只用 $g^{\mu\nu}=n^\mu n^\nu+\gamma^{\mu\nu}$。

### L560–563 · 可能的对数项

**已有 C.1 L1053–1066。** $\sqrt{-g}=\mathcal O(r)$ 乘 $R^\Gamma=\mathcal O(r^{-2})$ 或 $D_a\phi D^a\phi=\mathcal O(r^{-2-2\Delta})$，分别给 $r^{-1},r^{-1-2\Delta}$ 阶。$\sqrt h/\sqrt{g^{rr}}=\mathcal O(1)$，$\eta,K^H=\mathcal O(r^{-1})$，$h^{ab}K^\Gamma_{ab}=\mathcal O(1)$。这里仅排除幂发散，不能据此排除对数。

### L567–570 · 离壳抽取幂发散

**需补中间等式。** 略去 $\sqrt{-g}$ 后，$\kappa v^2=\Delta^2 x^2(C')^2/A+\mathcal O(r^{-2})$，$\kappa\phi^2=C^2+\mathcal O(r^{-2})$。于是方括号等于

$$\begin{aligned}
\frac{2-\Delta^2x^2(C')^2}{A}+2-m^2C^2+\mathcal O(r^{-2})
&=2\frac{2-\Delta^2x^2(C')^2}{A}+\mathcal O(r^{-2}).
\end{aligned}$$

这里只用已固定的多项式关系 L519，因 $x^{2N+2}=o(r^{-2})$。再乘 $r\sqrt{-g^{(0)}}\sqrt A+\mathcal O(r^{-1})$。余项与 L560 的曲率项同阶。

### L574–576 · 径向原函数的符号

**已有。** $\partial_r x=-\Delta x/r$ 导致

$$\begin{aligned}
\partial_r(r^2 A^{-1/2})&=\frac{r}{\sqrt A}\left(2+\frac{\Delta x A'}{2A}\right).
\end{aligned}$$

从原被积函数减去此导数，余下 $-\Delta rx[A'/A+2\Delta x(C')^2]/(2\sqrt A)$。

### L580–582 · 消去 $C''$，不除以 $x$

**需补关键推导。** 微分的是 L518 的解析恒等式，不是未确定的径向余项。对第一式微分，再将第二式乘 $2\Delta C'$：

$$\begin{aligned}
(2-m^2C^2)A'-2m^2ACC'&=-2\Delta^2x(C')^2-2\Delta^2x^2 C'C''+\mathcal O(x^{2N+1}),\\
2\Delta^2x^2 C'C''&=2m^2ACC'-2m^2x(C')^2+\Delta^2x^2\frac{A'}A(C')^2+\mathcal O(x^{2N+1}).
\end{aligned}$$

$ACC'$ 抵消，且 $2(m^2-\Delta^2)=-4\Delta$，故

$$\begin{aligned}
\left[(2-m^2C^2)A+\Delta^2x^2(C')^2\right]\frac{A'}A&=-4\Delta x(C')^2+\mathcal O(x^{2N+1}).
\end{aligned}$$

方括号由 L519 等于 $2+\mathcal O(x^{2N+2})$，除之即得 L581。$A(0)=1$，整个计算在 $\psi=0$ 也正则。

### L586–590 · 可积的径向余项

**已有，建议写成定积分。** 令 $\epsilon=2(N+1)\Delta-2>0$，则 $rx^{2N+2}=\mathcal O(r^{-1-\epsilon})$。故

$$\begin{aligned}
\int_{r_0}^{r_\infty}\frac{r}{\sqrt A}(2-\Delta^2x^2(C')^2)\,\mathrm dr
&=\left[\frac{r^2}{\sqrt A}\right]_{r_0}^{r_\infty}+b(r_0,x^a)+\mathcal O(r_\infty^{-\epsilon}),
\end{aligned}$$

其中 $b$ 为余项从 $r_0$ 到无穷的积分。可积性来自严格幂差，不来自通常意义的 $o(r^{-1})$。

### L594–596 · 上端点的归一化

**已有。** L569 的 $2$ 乘 $1/(16\pi G)$ 给 $1/\kappa$，上端点为正，下端点有限。该项只代表 L569 的显式部分；没有对 L569 的 $\mathcal O(r^{-1})$ 余项作积分收敛断言。

### L600–602 · 局域反项多项式的唯一性

**需补构造。** $C=x+\mathcal O(x^3)$ 有奇的局部逆，$A(C^{-1}(z))^{-1/2}$ 是偶函数。取至 $z^{2N}$ 的非恒定部分即 $U_N$。等价地，$C^{2k}$ 的最低项是 $x^{2k}$，故

$$\begin{aligned}
a_k&=[x^{2k}]\left(A^{-1/2}-1-\sum_{l=1}^{k-1}a_l C^{2l}\right),\\
a_1&=-A_1/2=\Delta/2,\qquad a_2=3A_1^2/8-A_2/2-2a_1c_1=-\frac{\Delta^2}{8(1-2\Delta)}.
\end{aligned}$$

唯一性限于给定次数、无常数项的偶多项式，不是对所有有限反项的唯一性断言。

### L606–609 · 快模对端点只贡献有限项

**已有结论，补首个有限项。** $U_N'(C)=\Delta x+\mathcal O(x^3)$，故

$$\begin{aligned}
U_N(z)-U_N(C)&=U_N'(C)(z-C)+\mathcal O((z-C)^2)\\
&=\kappa\Delta\psi\chi\,r^{-2}+o(r^{-2}).
\end{aligned}$$

乘 $\sqrt{-\gamma}=r^2\sqrt{-g^{(0)}}(1+\mathcal O(r^{-2}))$，此项及行列式修正均为有限项，$r^2x^{2N+2}\to0$。因此只匹配了幂发散，不能在变分中把 $z$ 直接换成 $C$。

### L613–615 · 反项和完整的离壳有限性

**已有 C.2–C.3，不能单由 L608 推出。** 记 $f=1+U_N(z)$。$-\kappa^{-1}f$ 的二次项为 $-\Delta\phi^2/2$。依 B.2 L824–827 将径向反项差写成 $-\kappa^{-1}\int\sqrt{-g}(fK^\Gamma+n^\mu\nabla_\mu f)$ 及时间端点 $-f\tanh\eta$。用下文 L701 的配方后，非曲率部分中唯一不显然的小量满足

$$\begin{aligned}
U_N'(C)&=\frac{\Delta x C'}{\sqrt A}+\mathcal O(x^{2N+1}),\\
2f(C)^2-U_N'(C)^2&=\frac{2-\Delta^2x^2(C')^2}{A}+\mathcal O(x^{2N+2})=2-m^2 C^2+\mathcal O(x^{2N+2}).
\end{aligned}$$

第一行用 L600 的导数及 L580，第二行用 L519。由 $C'(0)=1$ 可换回 $z$。C.2 L1133 的四项乘体积后均可积。圆柱的 $\int\sqrt{-\gamma}R^\Gamma=2\int_{\partial\Sigma_f-\partial\Sigma_i}\sqrt h K^H$ 只抵消共同权重 $1/r$ 的部分，余权重 $1/\sqrt{g^{rr}}-1/r=\mathcal O(r^{-1-2\Delta})$ 可积。其余端点为 $\eta(h^{ab}K^\Gamma_{ab}-f)+f(\eta-\tanh\eta)+\eta\tanh\eta K^H=\mathcal O(r^{-3})$。这才排除对数；同一估计用于保持系数关系的变分。

### L623–626 · 固定嵌入的离壳变分

**已有 D.1–D.2 和正文 L187–195。** D.2 L1309–1345 中的 $-2\delta K$ 与 GHY 的 $2\delta K$ 抵消。两侧内禀散度在末端合出

$$\begin{aligned}
\frac{\sqrt h}{2\kappa}(n^\mu\tau^{(1)\nu}+\tau^\mu n^{(1)\nu})\delta g_{\mu\nu}
+\frac1\kappa\delta(\sqrt h\eta)
&=\frac1\kappa(-\sqrt h\delta\eta+\delta(\sqrt h\eta))=\frac\eta\kappa\delta\sqrt h.
\end{aligned}$$

这是 L1355–1366，初端反号。分部积分 $-\nabla^\mu\phi\nabla_\mu\delta\phi$ 在 $\Gamma$ 给 $-v\delta\phi$，在 $\Sigma_f$ 给 $+\tau^\mu\nabla_\mu\phi\delta\phi$。因此 $\theta$ 仍由 L193–194 的引力、角、标量三项组成；反项无导数，不另生角项。此步不设 $E_g,E_\phi$ 为零。

### L630–633 · 两个边界变分系数

**已有，差别只在反项。** 由 D.1 L1277–1281，

$$\begin{aligned}
-\frac1\kappa\delta(\sqrt{-\gamma}f)
&=-\sqrt{-\gamma}\left(\frac{f}{2\kappa}\gamma^{ab}\delta\gamma_{ab}+\frac{U_N'(z)}{\sqrt\kappa}\delta\phi\right).
\end{aligned}$$

加到 $\sqrt{-\gamma}[(K^\Gamma\gamma^{ab}-K^{\Gamma ab})\delta\gamma_{ab}/(2\kappa)-v\delta\phi]$ 上，按 $\tfrac12\mathcal T^{ab}\delta\gamma_{ab}+F_\phi\delta\phi$ 读出两式。取 $U_1=\Delta z^2/2$ 正好回到 L191–192。

### L637–640 · 慢幂逐阶相消

**已有 C.1 L1072、C.2 L1103–1116。** $K^{\Gamma a}{}_b=f\delta^a_b+\mathcal O(r^{-2})$，$K^\Gamma=2f+\mathcal O(r^{-2})$，故 $\kappa\mathcal T^a{}_b=(2f-f-f)\delta^a_b+\mathcal O(r^{-2})$。由 C.2 L1103–1107 的导数关系及 $U_N''(0)=\Delta$，

$$\begin{aligned}
v+\frac{U_N'(z)}{\sqrt\kappa}
&=\frac{1}{\sqrt\kappa}\left(-\frac{\Delta xC'}{\sqrt A}+U_N'(C)\right)
+\big[-(2-\Delta)+\Delta\big]\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}).
\end{aligned}$$

括号为 $\mathcal O(x^{2N+1})=o(r^{-(2-\Delta)})$；$F_\phi$ 是全式的负值。$\chi$ 尚未置零。

### L644–646 · 边界变分与自然边界方程

**已有 C.3 L1199–1204。** $\mathcal T^{ab}=\mathcal O(r^{-4})$、固定 $g^{(0)}$ 使 $\delta\gamma_{ab}=\mathcal O(1)$，故度规项为 $\mathcal O(r^{-2})$。标量项只留 $r^2 r^{-(2-\Delta)}r^{-\Delta}=1$ 的乘积，系数为 $(2-2\Delta)\sqrt{-g^{(0)}}\chi\delta\psi$。先用内支撑变分得到体方程，再任取 $\delta\psi$（连同其诱导的高阶变化）得 $\chi=0$。

**与 B.3 的差别。** B.3 L869–889 需把标量体项积分出的上端点与 $F_\phi\delta\phi$ 相消，B.5 再从在壳方程得到快模。此处快模在构型空间中已经指定；C.3 L1157–1168 给 $\sqrt{-g}E_g^{\mu\nu}\delta g_{\mu\nu}=\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3})$。标量的纯多项式余项由 C.2 L1127–1129 的多项式恒等式求导成为 $\mathcal O(z^{2N+1})$，而 $(D_r+2-\Delta)$ 消去 $F_\phi$ 的首项，故 $\sqrt{-g}E_\phi\delta\phi=r\,o(r^{-(2-\Delta)})\mathcal O(r^{-\Delta})=o(r^{-1})$。体项与类时边界项才各自离壳有限。

### L652–654 · 拉回预辛势后取场空间外微分

**定义；有限性已有 C.3 L1206–1214。** 将 B.3 L923–926 的有限截断恒等式用于本分支。正交标架中 $K^\Sigma_{ij}=\mathcal O(r^{-1})$、$\delta\sigma_{ij}=\mathcal O(r^{-2\Delta})$，且 $\tau^\mu\nabla_\mu\phi=\cosh\eta\,\tau^{(1)a}D_a\phi+\sinh\eta\,v=\mathcal O(r^{-1-\Delta})$。故两项面密度均为 $\mathcal O(r^{-1-2\Delta})$，角项和其外微分 $\delta\eta\wedge\delta\sqrt h$ 为 $\mathcal O(r^{-2})$。允许的变分保持这些估计，局部一致收敛才允许把 $\delta$ 移入极限。

### L658–660 · Cauchy 面无关性

**已有结论；L662 的理由需限定。** 在体解空间上而尚未固定 $\chi$ 时，二次变分给

$$\begin{aligned}
\Omega_f-\Omega_i&=-(2-2\Delta)\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\delta\chi\wedge\delta\psi.
\end{aligned}$$

拉回 $\tilde{\mathcal P}$ 后切向变分满足 $\delta\chi=0$，故右边为零。单凭 $\theta$ 逐点有限不能推出 $\delta\theta$ 有限；需引用 L1214 的变分估计，而非另加未经说明的可微性假设。

### L666–669 · 渐近生成元的充分条件

**给定的向量场类，不必声称穷尽性。** 记 $s=\tfrac12 D^{(0)}_a\xi^{(0)a}$。$\mathcal L_\xi g_{ab}$ 的 $r^2$ 系数为 $(\mathcal L_{\xi^{(0)}}g^{(0)})_{ab}-2s g^{(0)}_{ab}=0$，余项 $\mathcal O(1)$。$\mathcal L_\xi g_{ra}$ 中 $g_{rr}\partial_a\xi^r=\mathcal O(r^{-1})$、$g_{ab}\partial_r\xi^b=\mathcal O(r^{-1})$，其余含 $g_{ra}$ 的项也不超过此阶。这里的 $\mathcal O(r^{-1}),\mathcal O(r^{-2})$ 比 L159–162 要强。

### L673–676 · 径向分量的张量修正

**需补一行。** 不把 $B$ 本身当张量分量做 Lie 导数：

$$\begin{aligned}
r^2\mathcal L_\xi g_{rr}&=\xi^\mu\partial_\mu B+2B(\partial_r\xi^r-\xi^r/r)+2r^2g_{ra}\partial_r\xi^a.
\end{aligned}$$

后两项分别为 $\mathcal O(r^{-2})$。$\xi^r+rs=\mathcal O(r^{-1})$ 与 $\xi^a-\xi^{(0)a}=\mathcal O(r^{-2})$ 作用于 $B$ 给至多 $\mathcal O(r^{-2})$，作用于 $\phi$ 给 $\mathcal O(r^{-2-\Delta})$。

### L680–683 · 两个独立系数的共形权重

**已有。** 对 $r^{-p}b(x^a)$，主算子 $\xi^{(0)a}\partial_a-sD_r$ 给 $r^{-p}(\xi^{(0)a}\partial_a b+psb)$。取 $p=\Delta,2-\Delta$；$(2j+1)\Delta=2-\Delta$ 等价于 $1/\Delta=j+1$，故在本分支快模不会与慢幂混合。$\chi=0$ 的边界方程由此保持。

### L687–689 · 非线性系数关系的保持

**已有。** 主算子是导子，作用于 $x$ 得 $\sqrt\kappa r^{-\Delta}(X_\xi\cdot\delta\psi)$，作用于 $x^k$ 即乘 $kx^{k-1}$。所以对 $A,C$ 分别得 $A'\delta_\xi x,C'\delta_\xi x$，无需使 $A_k,c_j$ 变动，也不必除以 $\psi$。这保证 $X_\xi$ 是构型空间上的切向量。

### L695–697 · 离壳对称变分的分解

**需补计算。** 可由 L623 直接推得，无需先求 $\delta_\xi K$。以下写 $\xi_\parallel^a=\gamma^a{}_\mu\xi^\mu$，$q=n_\mu\xi^\mu$。由收缩 Bianchi 恒等式和 $\nabla_\mu T^{\mu\nu}=E_\phi\nabla^\nu\phi$，

$$\begin{aligned}
2\nabla_\mu E_g^{\mu\nu}&=E_\phi\nabla^\nu\phi,\\
E_g^{\mu\nu}\mathcal L_\xi g_{\mu\nu}+E_\phi\mathcal L_\xi\phi&=2\nabla_\mu(E_g^{\mu\nu}\xi_\nu).
\end{aligned}$$

由 D.3 L1372–1378，边界变分密度除 $\sqrt{-\gamma}$ 后为 $\mathcal T^a{}_b D_a\xi_\parallel^b+F_\phi\xi_\parallel^bD_b\phi+q(\mathcal T^{ab}K^\Gamma_{ab}+F_\phi v)$。Codazzi 式 L895 给

$$\begin{aligned}
D_a\mathcal T^a{}_b&=-R_{nb}/\kappa-U_N'D_b\phi/\sqrt\kappa=2E_{g\,nb}+F_\phi D_b\phi.
\end{aligned}$$

分部积分后切向项恰抵体散度的切向通量，剩下 $D_a(\mathcal T^a{}_b\xi_\parallel^b)$。其末端为 $-\int\sqrt h\,\tau^{(1)a}\mathcal T_{ab}\xi_\parallel^b$，因为在 $\Gamma$ 内末端法向为类时。故有限截断下

$$\begin{aligned}
\alpha_\xi|_{\Sigma_r}&=X_\xi\cdot\theta|_{\Sigma_r}-2\int_{\Sigma_r}\mathrm d^2x\sqrt\sigma\,\tau_\mu E_g^{\mu\nu}\xi_\nu-\int_{\partial\Sigma_r}\mathrm dx\sqrt h\,\tau^{(1)a}\mathcal T_{ab}\xi_\parallel^b,\\
\beta_\xi|_{\Gamma_r}&=\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}\,q\left(2E_{g\,nn}+\mathcal T^{ab}K^\Gamma_{ab}+F_\phi v\right).
\end{aligned}$$

这里的 $E_{g\,nb},E_{g\,nn}$ 是降指标后的投影。这两式尚未用体方程，初端对 $\alpha_\xi$ 取反号。

### L701–708 · 时间端点约束及径向平方的展开

**需补推导。** 先核 L702–705。写 $p=\tau_\mu\xi^\mu$，$P^{ij}=K^{\Sigma ij}-K^\Sigma\sigma^{ij}$。将 D.3 L1374 代入 $\theta$ 的引力部分，得到

$$\begin{aligned}
X_\xi\cdot\theta_{\rm grav,bulk}|_{\Sigma_r}
&=\frac1\kappa\int_{\Sigma_r}\mathrm d^2x\sqrt\sigma\,[-\xi_j\mathscr D_iP^{ij}-pP^{ij}K^\Sigma_{ij}]
+\frac1\kappa\int_{\partial\Sigma_r}\mathrm dx\sqrt h\,n^{(1)}_i P^{ij}\xi_j,\\
2\tau_\mu E_g^{\mu\nu}\xi_\nu&=-\frac1\kappa\xi_j\mathscr D_iP^{ij}+\frac p{2\kappa}(R^\Sigma-P^{ij}K^\Sigma_{ij}+2)+\tau^\mu\xi^\nu T_{\mu\nu}.
\end{aligned}$$

第二行由 $R_{\tau j}=\mathscr D_i P^i{}_j$、$2G_{\tau\tau}=R^\Sigma-P^{ij}K^\Sigma_{ij}$ 与 $\xi^\mu=\sigma^\mu{}_\nu\xi^\nu-p\tau^\mu$ 得到。相减后动量约束项消去，引力项为 $-p(R^\Sigma+P^{ij}K^\Sigma_{ij}+2)/(2\kappa)$；标量部分 $(\tau^\mu\nabla_\mu\phi)\mathcal L_\xi\phi-\tau^\mu\xi^\nu T_{\mu\nu}=p[(\nabla\phi)^2+m^2\phi^2]/2$。除分部积分所得 $n^{(1)}P\xi$，还保留 L695 的 $-\tau^{(1)}\mathcal T\xi_\parallel$ 和 $\eta X_\xi\cdot\delta\sqrt h/\kappa$。若改用 D.3 L1403–1414 直接变分，不能略去 $\delta_\xi\eta$；本推法已在 D.2 处理它。

再核 L706–707。暂将 $K^\Gamma$ 写作 $K$，$K^\Gamma_{ab}$ 写作 $K_{ab}$。由 Gauss 式而非在壳约束，

$$\begin{aligned}
4\kappa E_{g\,nn}&=R^\Gamma-K^2+K_{ab}K^{ab}+2+\kappa[v^2-D_a\phi D^a\phi-m^2\phi^2],\\
2\kappa\mathcal T^{ab}K_{ab}&=2K^2-2K_{ab}K^{ab}-2fK,\\
2\kappa F_\phi v&=-2\kappa v^2-2\sqrt\kappa U_N'v.
\end{aligned}$$

合并并用边界维数为二，

$$\begin{aligned}
K^2-K_{ab}K^{ab}-2fK&=\kappa^2[(\mathcal T^a{}_a)^2-\mathcal T^{ab}\mathcal T_{ab}]-2f^2,\\
-\kappa v^2-2\sqrt\kappa U_N'v&=-\kappa F_\phi^2+(U_N')^2.
\end{aligned}$$

再乘 $\sqrt{-\gamma}\,q/(2\kappa)$ 即 L706–707。此配方与 C.2 L1087–1091 的径向被积式相同，但权重是 $q$ 而不是 $1/\sqrt{g^{rr}}$。取 $U_1$ 才化为正文 L283–284。

### L712–715 · 单个时间端点的有限性

**已有 C.4 L1230–1243，依赖 B.4 的参照构型而非其线性插值。** $X_\xi\cdot\delta S$ 与 $\beta_\xi$ 有限先只控制两端之差。取 $u(t)$ 在初端为零、末端为一，径向远区改为 $A(ux),C(ux),u\chi$，各余项乘 $u$，内区用径向截断保持原样。直接取 $1+u(A(x)-1)$ 会把 $x^{2k}$ 项乘 $u$ 而非 $u^{2k}$，破坏 L493。初端远区变为 L943：$\phi=0$、$K^\Gamma_{ab}=\gamma_{ab}$，故 $\mathcal T=0$；由 L949–953，切向 $R^a{}_b=(-2+R^{(0)}/(2r^2))\delta^a_b$ 与 $R=-6+R^{(0)}/r^2$ 给 $E_g^a{}_b=0$，$R_{na}=0$，且 $\tau\cdot n=0$，故 $\tau_\mu E_g^{\mu\nu}=0$。本笔记 L695–697 条的端点恒等式保证该初端有限。再用 $\alpha_f=X_\xi\cdot\delta S-\beta_\xi+\alpha_i$，末端邻域未改，故原末端有极限。交换两端，同样处理光滑场族的变分。

### L719–721 · 经典异常的系数

**已有 C.4 L1220–1228。** 除 $R^\Gamma$ 外各项阶数依次为 $r^{-4},r^{-4+2\Delta},r^{-2-2\Delta},r^{-2(N+1)\Delta}$，都为 $o(r^{-2})$。而

$$\begin{aligned}
q&=\xi^r/\sqrt{g^{rr}}=-s\sqrt A+\mathcal O(r^{-2})=-s+\mathcal O(r^{-2\Delta}),\\
\frac{1}{2\kappa}\sqrt{-\gamma}\,qR^\Gamma&\longrightarrow-\frac{1}{32\pi G}\sqrt{-g^{(0)}}\,D^{(0)}_a\xi^{(0)a}R^{(0)}.
\end{aligned}$$

$\delta g^{(0)}=0$ 且 $\delta\xi=0$ 才有 $\delta\beta_\xi=0$，并非要求 $\beta_\xi=0$。L720 全角 `｜` 应改为 `|`。

### L725–728 · 约束消去与边界荷

**已有正文 L314–323 的计算结构；替换完整反项后仍成立。** 由本笔记 L695–697 条的离壳式，

$$\begin{aligned}
X_\xi\cdot\theta|_{\Sigma_r}-\alpha_\xi|_{\Sigma_r}
&=2\int_{\Sigma_r}\mathrm d^2x\sqrt\sigma\,\tau_\mu E_g^{\mu\nu}\xi_\nu
+\int_{\partial\Sigma_r}\mathrm dx\sqrt h\,\tau^{(1)a}\mathcal T_{ab}\xi_\parallel^b.
\end{aligned}$$

$\eta X_\xi\cdot\delta\sqrt h$ 和 $n^{(1)}P\xi$ 在有限截断已相消。先拉回 $\tilde{\mathcal P}$ 使体约束消失，再取极限。$\sqrt h=\mathcal O(r)$、$\tau^{(1)a}=\mathcal O(r^{-1})$、$\mathcal T_{ab}=\mathcal O(1)$、$\xi_\parallel^b=\xi^{(0)b}+\mathcal O(r^{-2})$，与 L712 的极限一致。这里不需要 D.4 的直接辛形式计算，也没有由此证明慢分支的荷代数；D.5 L1477–1489 使用二次反项及 $2\Delta>1$，不能原样移用。

**核算结论。** 未发现本段展示式的数值系数或符号有误。实质上须避免的是 L518 把径向误差直接当更高阶 Taylor 余项，以及 L662 单从势的有限性推其外微分有限；前者可用系数比较补足，后者已有 C.3 的局部一致估计。低阶积分、L580 的消元和 L695–708 的离壳端点计算是原段主要省略步骤。L526、L720 为排版问题。

## Appendix B · 正文分支的渐近分析

这里的 $K$、$K^a{}_b$ 在不带上标时指 $K^\Gamma$、$K^{\Gamma a}{}_b$。以下至 L969 均为离壳计算。简写 $N_r=1/\sqrt{g^{rr}}$、$v^a=\gamma^{ab}g_{rb}$ 为径向 lapse 与 shift，$N_r$ 不是 A.1 的截断阶数 $N$。只有 B.5 使用运动方程。

### L740–745 · 分块逆与 $K^\Gamma$

把度规精确写为 $N_r^2\mathrm dr^2+\gamma_{ab}(\mathrm dx^a+v^a\mathrm dr)(\mathrm dx^b+v^b\mathrm dr)$。对照 $rr$ 给 $N_r^2=g_{rr}-\gamma^{ab}g_{ra}g_{rb}$，行列式是 $N_r^2\det\gamma$。逆矩阵由 $N_r^{-2}(\partial_r-v)^2+\gamma^{ab}\partial_a\partial_b$ 读出（此处是对称张量积）；$n=N_r^{-1}(\partial_r-v)$。在 $\Gamma_r$ 上投影 $\mathcal L_n g$，$\partial_a N_r$ 所乘的 $n_b$ 为零，故

$$2N_r K_{ab}=\partial_r\gamma_{ab}-\mathcal L_v\gamma_{ab}=\partial_r\gamma_{ab}-D_ag_{rb}-D_bg_{ra}.$$

### L749–755 · 每个逆矩阵分量的阶

写 $p_{ab}=g_{ab}-r^2g^{(0)}_{ab}=o(r)$。$\gamma/r^2$ 与 $g^{(0)}$ 相差 $o(r^{-1})$，展开逆矩阵、行列式即第一行。$v^a=o(r^{-5/2})$，$\gamma^{ab}g_{ra}g_{rb}=o(r^{-3})$；由 L740 所以 $g^{rr}=r^2+o(r)$，$g^{ra}=-g^{rr}v^a=o(r^{-1/2})$，$g^{rr}v^av^b=o(r^{-3})$。乘除 $N_r$ 得第三行。$\partial_r p=o(1)$，$D_ag_{rb}=o(r^{-1/2})$，故 $K_{ab}=r^2g^{(0)}_{ab}+o(r)$；升一个指标、取迹分别得第四行。$r$ 在切片上为常数，$R[\gamma]=r^{-2}R[\gamma/r^2]$，切向可微性给最后一行。

### L759–762 · 展开到绝对阶 $r^0$

设 $e=r^2(g_{rr}-r^{-2})-g^{(0)cd}g_{rc}g_{rd}=o(r^{-1})$。用 $r^{-2}g^{(0)ab}$ 替代 $\gamma^{ab}$ 在 $r^2N_r^2$ 中只漏 $o(r^{-2})$，故 $N_r^{-1}=r(1-e/2+o(r^{-2}))$。代 L740，首项的修正为 $-r^2 e g^{(0)}_{ab}/2$；$re\,\partial_r p=o(1)$，$r(D-D^{(0)})g_{r\cdot}=o(r^{-1/2})$。这说明 $g_{ra}g_{rb}$ 在这里不能先丢，尽管在 L749 的粗估计中可以丢。

### L766–771 · 两组时间法向及面积元

分别在 $\Gamma_r$ 与 $M$ 归一化 $-\mathrm dt$；$\partial_r t=0$，所以 $\tau^{(1)a}$ 用 $\gamma^{ab}$，而 $\sinh\eta$ 的分母用完整的 $g^{ab}$。后者分母 $\sqrt{g^{rr}}\sqrt{-g^{ab}t_at_b}=\mathcal O(1)$ 且首项非零，$t_a=\partial_a t$。$h_{xx}=g_{xx}$，$K^H=D_a\tau^{(1)a}=\mathcal O(r^{-1})$。最后一行来自 $|\mathrm dr|_\sigma^2=g^{rr}+(\tau^r)^2=g^{rr}\cosh^2\eta$ 与 $\sqrt\sigma=\sqrt h/|\mathrm dr|_\sigma$；$\cosh\eta-1=o(r^{-1})$。须假定极限切片仍 spacelike。

### L777–780 · 在法向二维平面内反解

L71 第一式乘 $\cosh\eta$ 得 $\tau$，再代 L71 第二式，使用 $1+\sinh^2\eta=\cosh^2\eta$。下两块为简化投影，局部写 $u=\tau^{(1)},\ w=n^{(1)},\ c=\cosh\eta,\ s=\sinh\eta$。

### L784–788 · $K^\Sigma$ 的三个投影

$e$ 为 joint 上的单位切向量。由 $\tau=cu+sn$、$w=cn+su$ 及 $u\cdot\nabla_X n=-n\cdot\nabla_X u$，对任意 $X$ 有

$$\begin{aligned}
e\cdot\nabla_e\tau&=c\,e\cdot\nabla_e u+s\,e\cdot\nabla_e n,\\
w\cdot\nabla_X\tau&=X(\eta)-u\cdot\nabla_X n.
\end{aligned}$$

第二式依次取 $X=e,w$。后者 $u\cdot\nabla_w n=c\,u\cdot\nabla_n n+sK_{uu}=\tau\cdot\nabla_n n+sK_{uu}$，即第三行。由 $n=N_r\mathrm dr$ 得 $a_a=(\nabla_n n)_a=-D_a\log N_r$；$e(\eta)=o(r^{-3/2})$，$K_{eu}=o(r^{-1})$，$w(\eta)=o(r^{-1/2})$，故各分量至少满足原文的共同界。这里的投影对一般 $\eta$ 成立。

### L792–795 · 两个迹

$h^{ab}K_{ab}-K_{uu}=K$，因此把 L784 第一、三行相加得到 $K^\Sigma$。另由 $w^2=1$，$\mathscr D_i w^i=e\cdot\nabla_e w=c\,h^{ab}K_{ab}+sK^H$。这两个迹恰好分别消除 L807 的法向加速度项与 $w(\eta)$ 的导数。

### L801–803 · Gauss 与法向演化合成标量曲率

先用 $R^\Gamma=R-2R_{nn}+K^2-K_{ab}K^{ab}$，再用 $[\nabla_\mu,\nabla_\nu]n^\mu=R_{\rho\nu}n^\rho$ 推得 $R_{nn}=-n(K)-K_{ab}K^{ab}+\nabla_\mu a^\mu$。代回并写 $n(K)=\nabla_\mu(Kn^\mu)-K^2$，得到 L801。**引用建议：** 严格说纯切向 Gauss 式还差法向 Ricci 恒等式。L545、L893、L1039 可共用这两式。

### L807–812 · 径向通量、GHY 和 Hayward

令 $V=Kn-a$。$n\cdot V=K$，所以 L801 中 $-2\nabla\cdot V$ 在外、内两端都与对应的 GHY 相消。L42 给 Cauchy 面的符号 $+\tau\cdot V$，再减 $K^\Sigma$。由 L792，

$$\begin{aligned}
\tau\cdot V-K^\Sigma&=-cK^H-w(\eta),\\
-\sqrt\sigma\,w(\eta)&=-\partial_i(\sqrt\sigma\,\eta w^i)+\sqrt\sigma\,\eta\mathscr D_iw^i.
\end{aligned}$$

最后一式第一项给 $-[\int\sqrt h\,\eta]_{r_0}^{r_\infty}$，再按末减初，正好消掉四个角。第二项用 L792 第二行。这里 $c,s,w$ 同 L784。

### L816–820 · 裸作用量的径向积分

$\nabla\phi\cdot\nabla\phi=(n\phi)^2+D_a\phi D^a\phi$，其中 $n\phi=n^\mu\nabla_\mu\phi$。先把标量作用量乘回公共因子 $16\pi G$，得到 $-8\pi G$。端面项乘 L766 的 $\sqrt\sigma=\sqrt h N_r/c$，$s/c=\tanh\eta$，因此剩余项是 $\eta h^{ab}K_{ab}-(1-\eta\tanh\eta)K^H$。尚未用任何 falloff，A.2 可直接引用。

### L824–827 · 一般 counterterm 的角项

对 $fn$ 用 L42：$\int_M\sqrt{-g}\,\nabla\cdot(fn)=[\int_{\Gamma_r}\sqrt{-\gamma}\,f]_{r_0}^{r_\infty}-[\int_\Sigma\sqrt\sigma\, f\sinh\eta]_i^f$，其中各积分取壳层。移项后端面为正，L766 给 $+f\tanh\eta$；放回作用量还要乘 $-1/(8\pi G)$。$n(f)=f'(\phi)n\phi$ 是产生标量交叉项的唯一来源。

### L831–836 · 正文配方

把 L824 从 L816 减去。在 $16\pi G$ 归一化下要减 $2(fK+n(f))$。令 $q=n\phi$，$f=1+4\pi G\Delta\phi^2$。两组恒等式分别是

$$\begin{aligned}
K^2-K_{ab}K^{ab}+2-2K&=(K-2)^2-(K_{ab}-\gamma_{ab})(K^{ab}-\gamma^{ab}),\\
q^2+m^2\phi^2+\Delta K\phi^2+2\Delta q\phi&=(q+\Delta\phi)^2+\Delta(K-2)\phi^2 .
\end{aligned}$$

第一行用 $\gamma^{ab}\gamma_{ab}=2$，第二行用 $m^2=\Delta^2-2\Delta$。最后两行分别来自 L816 的角项与 L824 的 $-f\tanh\eta$。这也给 L278 的 $\beta$ 中的局域组合，但后者的整体因子另由对称变分决定。

### L840–842 · Lorentzian cylinder 的曲率积分

**建议补一个不依赖拓扑定理符号约定的证明。** 将 $u=\tau^{(1)}$ 沿 $t$ 的叶延拓至 $\Gamma_r$，令 $k=D_au^a$、$b^a=u^bD_bu^a$。空间投影一维，故 $D_au^bD_bu^a=k^2$。Ricci 对易给

$$-\tfrac12R^\Gamma=R^\Gamma_{ab}u^au^b=-u(k)-k^2+D_ab^a,\qquad R^\Gamma=2D_a(ku^a-b^a).$$

本笔记 L42–45 条的第二个散度定理及 $u\cdot b=0$ 给 $\int\sqrt{-\gamma}R^\Gamma=2[\int\sqrt h\,K^H]_i^f$；空间圈闭合，没有侧边。消掉的是共同的 $1/r$ 权重，不能把依赖 $x^a$ 的 $N_r$ 提出积分。正文的 $N_r-1/r=o(r^{-2})$，C.2 的则是 $\mathcal O(r^{-1-2\Delta})$。

### L848–851 · 径向可积幂次

$N_r^{-1}-r=o(1)$ 与 $n^a=o(r^{-3/2})$ 使 $n\phi-r\partial_r\phi=o(r^{-1-\Delta})$。$(r\partial_r+\Delta)$ 杀掉慢模，所以平方是 $o(r^{-2})$。$K^a{}_b-\delta^a_b$ 也为 $o(r^{-1})$；两个平方乘 $\sqrt{-g}\sim r$ 均给 $o(r^{-1})$。$D\phi\cdot D\phi$ 要升指标；另一个乘积用 $(K-2)\phi^2=o(r^{-1-2\Delta})$，乘体积后为 $o(r^{-2\Delta})$。后者用到了 $2\Delta>1$。

### L855–859 · 初末面可积幂次

$h^{ab}K_{ab}=1+o(r^{-1})$，$f-1=\mathcal O(r^{-2\Delta})=o(r^{-1})$。把差分成 $\eta(h^{ab}K_{ab}-f)+f(\eta-\tanh\eta)$，两项由 $\eta=o(r^{-1/2})$ 与 $\eta-\tanh\eta=\eta^3/3+\cdots$ 得 $o(r^{-3/2})$。$\eta\tanh\eta\,K^H=o(r^{-2})$。$\sqrt h N_r$ 有界。要对整个估计变分，应先使用 L840 的精确抵消，再变分剩下的可积密度。

### L869–872 · 先保留径向算符，再乘变分

**建议在 B.3 加下列通式，A.1、C.3 也用。** 分解 $\nabla^\mu\phi=n^\mu n\phi+D^\mu\phi$，对切向量 $Y$ 有 $\nabla\cdot Y=D\cdot Y-a\cdot Y$，所以

$$E_\phi=n(n\phi)+K n\phi+D_aD^a\phi-a^aD_a\phi-m^2\phi,\qquad a_a=D_a\log\sqrt{g^{rr}}.$$

写 $P=r\partial_r$。L749 及 L88 给 $n(n\phi)=P^2\phi+o(r^{-1-\Delta})$，$Kn\phi=2P\phi+o(r^{-1-\Delta})$；切向二阶项为 $\mathcal O(r^{-2-\Delta})$。因 $P^2+2P-m^2=(P+2-\Delta)(P+\Delta)$，写 $Y=(P+\Delta)\phi=o(r^{-1})$，则

$$r^{1-\Delta}(P+2-\Delta)Y=\partial_r(r^{2-\Delta}Y).$$

$\delta\phi-r^{-\Delta}\delta\psi=o(r^{-1})$ 乘 $(P+2-\Delta)Y$ 再乘 $r$ 才是 $o(r^{-1})$。测度修正也是可积的。几何余项乘 $r^{1-\Delta}$ 给 $\mathcal O(r^{-1-2\Delta})+o(r^{-2\Delta})$。这一步没有令 $E_\phi=0$。

### L876–880 · 径向端点

$\delta\psi$ 与 $\sqrt{-g^{(0)}}$ 均不依赖 $r$，故上一全导数积分给两个端点。下端 $r_0$ 固定，所有余项可积；上端 $r^{2-\Delta}Y=o(r^{1-\Delta})$ 仍可能发散。例：余项 $r^{-p}$，$1<p<2-\Delta$，给 $(\Delta-p)r^{2-\Delta-p}$。

### L884–887 · 同一个标量端点带负号

$F_\phi=-Y+o(r^{-1-\Delta})$。第二项乘 $r^{2-\Delta}$ 是 $o(r^{1-2\Delta})$；$Y$ 乘 $r^2o(r^{-1})$ 是 $o(1)$。因此只剩 $-\sqrt{-g^{(0)}}\delta\psi\,r^{2-\Delta}Y$，与 L876 抵消。引力项 $\mathcal T^{ab}=o(r^{-3})$，乘 $o(r)\sqrt{-\gamma}$ 得 $o(1)$。**正文和 C.3 的关键区别正是 L876 不能提前取极限。**

### L893–898 · Ricci 的三个投影

第一行把 L801 的 $\nabla\cdot a=D\cdot a-a^2=-N_r^{-1}D^2N_r$ 代入。第二行是单法向 Codazzi 收缩，$R_{na}=D_bK^b{}_a-D_aK$。第三行可直接反解 D.3 的 L1396：令变形向量在切片邻域内为 $\partial_r=N_r n+v$，法向速度为 $N_r$，切向速度为 $v$，则

$$\begin{aligned}
(\partial_r-\mathcal L_v)K^a{}_b
 &=-D^aD_bN_r+N_r(R^{\Gamma a}{}_b-\gamma^{a\mu}\gamma_b{}^\nu R_{\mu\nu}-KK^a{}_b),\\
R^{\Gamma a}{}_b&=\tfrac12R^\Gamma\delta^a_b .
\end{aligned}$$

升指标后没有独立 $2K^a{}_cK^c{}_b$ 项。这里将 D.3 当局部形变恒等式使用，不要求 $\partial_r$ 是渐近对称。

### L902–905 · 不能按同一阶估计所有引力分量

L893 前后两投影为 $-2$ 乘相应单位张量加 $o(r^{-1})$；$T_{nn}$ 与正交切向分量是 $\mathcal O(r^{-2\Delta})$。中间投影的坐标分量 $o(r^{-1})$ 还需乘切向正交基的 $r^{-1}$，物质相应为 $\mathcal O(r^{-1-2\Delta})$。因此 $E_g$ 的对角块为 $o(r^{-1})$，混合块 $o(r^{-2})$。$n^r=\sqrt{g^{rr}}$，$n^a=g^{ra}/\sqrt{g^{rr}}$ 给第一行三个收缩，尤其 $g^{ra}\delta g_{ra}=o(r^{-1})$。变分对角块 $o(r^{-1})$，混合块 $o(r^{-1/2})$。乘 $r$ 得 $o(r^{-1})+o(r^{-3/2})$。

### L911–917 · Cauchy 面与角的一形式

正交径向、空间切向分别带 $r,r^{-1}$，故 $\delta\sigma$ 三块粗界为 $o(r^{-1/2})$；乘 L784 的 $K^\Sigma$ 和有界 $\sqrt\sigma$ 得 $o(r^{-1})$。L777 给 $\tau\phi=c\,u\phi+s\,n\phi=\mathcal O(r^{-1-\Delta})+o(r^{-1/2-\Delta})$；再乘 $\delta\phi$ 后两幂可积。$\delta\sqrt h=\sqrt h\,h^{xx}\delta h_{xx}/2=o(1)$，所以 $\eta\delta\sqrt h$ 在端圈趋零，不是再沿 $r$ 积分。

### L923–926 · 场空间二形式

有限截断下直接对 L187 最后三项用 $\delta(p\,\delta q)=\delta p\wedge\delta q$。Hayward 一形式给 $+\delta\eta\wedge\delta\sqrt h$。对两条允许变分，L911 的乘积界在再变分后不恶化，因 $\delta g^{(0)}=0$ 且变分保持余项阶；配合 L734 的一致性可交换极限和 $\delta$。此处与 L383 是同一个二形式的两种写法，后者还需 D.2 的边界变分及 $\delta^2=0$。

### L934–937 · $\beta$ 的有限极限

L278 的非曲率项正是 L831 的平方及乘积，L848 给它们整体 $o(r^{-2})$。由 L749，$\sqrt{-\gamma}R^\Gamma=\sqrt{-g^{(0)}}R^{(0)}+o(1)$；$n\cdot\xi=N_r\xi^r\to-D^{(0)}\cdot\xi^{(0)}/2$。乘 $1/(16\pi G)$ 得 L297。固定 $g^{(0)},\xi$ 才能推出 $\delta\beta=0$。

### L943–945 · 参考配置的选择

只在初面附近的大 $r$ 端取精确领头形式。它属于配置空间，但一般不是解；$R^{(0)}$ 无需为零。若只知道 $X_\xi\cdot\delta S$ 与 $\beta$ 有限，只能推出两个端点之差有限，还不能推出每个 $\alpha$ 有限。

### L949–953 · 参考配置的 Ricci 张量

L740 给 $N_r=1/r$、$v=0$、$K^a{}_b=\delta^a_b$、$K=2$，故 $\mathcal T=0$，$\tau\cdot n=0$。L893 的 $D_aN_r$、$\partial_r K^a{}_b$ 均为零，得 $R_{nn}=-2$、$R_{na}=0$、$R^a{}_b=(-2+R^{(0)}/(2r^2))\delta^a_b$，取迹即 $R$。代 L187：切向组合 $-2+R^{(0)}/(2r^2)-R/2-1=0$，混合组合为零，故 $\tau_\mu E_g^{\mu\nu}=0$；法向组合一般不为零。

### L957–959 · 单端点的离壳恒等式

**应从 L314 在删除约束项之前取出。** 在有限截断把 $X_\xi\cdot\theta-\alpha_\xi$ 写成 $2\int_\Sigma\sqrt\sigma\,\tau_\mu\xi_\nu E_g^{\mu\nu}$ 加边界应力张量积分，再移项。若只引用 L323 的在壳结论，逻辑不足。L949 使大 $r$ 端的约束密度为零、外圈积分为零；内部约束积分是与截断无关的有限量。剩余 $X_\xi\cdot\theta$ 用 L911。

### L967–969 · 为什么插值能证明原配置的结论

选固定光滑开关，初面邻域为零、末面邻域为一，只在充分大半径将各余项乘开关；切向导数不改变幂次，径向过渡留在有限区域。由固定主部和非退化性，可在外区保持 Lorentzian signature 与 $t$ 的类时梯度。对插值配置用 L272 移项，右边三项分别用 B.3、L934、L957。$\alpha_f$ 只依赖末面的局部数据，故与原配置一致；交换初末面得另一端。再变分时开关固定；需要 L734、L863 对变分及 $X_\xi$ 作用后估计的局部一致性，不能只靠有限差值。

### L977–979 · 在壳标量的第一积分

现在才令 $E_\phi=0$。把 L869 第一行的余项移到右边，乘 $r^{1-\Delta}$，用 L869 的乘积导数，得到 $\mathcal O(r^{-1-2\Delta})+o(r^{-2\Delta})$。此处 $2\Delta>1$ 使被求导的量有极限，且尾积分以正幂趋零。

### L983–986 · 第二积分与快模归一化

令刚才的极限为 $-(2-2\Delta)\chi$。$\partial_r(r^\Delta\phi)=r^{\Delta-1}(P+\Delta)\phi$，所以出现 $r^{2\Delta-3}$。由 $r^\Delta\phi\to\psi$，从 $r$ 到无穷远积分得到 $r^\Delta\phi-\psi=\chi r^{2\Delta-2}+o(r^{2\Delta-2})$；再除 $r^\Delta$。系数的正号来自积分上下限。这两块足以支撑 L230，以下换坐标不是求 $\chi$ 的先决条件。

### L990–992 · 消除径向 shift

沿 $n$ 的曲线以 $r$ 参数化，旧坐标满足 $\mathrm dx^a/\mathrm dr=-v^a$。以曲线在无穷远的标签为新坐标，则 $\partial_r|_{\text{新标签}}=N_r n$，与切片正交。积 $o(r^{-5/2})$ 得位移 $o(r^{-3/2})$；$r^2$ 乘其切向导数仍是 $o(r)$。改变标量的量为 $o(r^{-3/2-\Delta})$。这只是局部渐近构造。

### L996–999 · 切向 Einstein 方程的无迹部

三维取迹消去 $R$，由 L217 得 $R_{\mu\nu}=(-2+8\pi Gm^2\phi^2)g_{\mu\nu}+8\pi G\partial_\mu\phi\partial_\nu\phi$。L893 第三式令 $v=0$，减一半迹；二维内禀 Ricci 与质量项都消掉。写 $S^a{}_b=K^a{}_b-\frac12K\delta^a_b$，则

$$ (N_r^{-1}\partial_r+K)S^a{}_b=-N_r^{-1}(D^aD_bN_r)_{\mathrm{TF}}-8\pi G(D^a\phi D_b\phi)_{\mathrm{TF}}.$$

$N_r=1/r+o(r^{-2})$ 的第一项切向常数，故右边为 $o(r^{-3})+\mathcal O(r^{-2-2\Delta})$。

### L1003–1006 · 无迹部为何达到 $r^{-2}$

若上一右端为 $J$，则 $\partial_r(r^2S)=r^2N_r J+(2r-r^2N_r K)S$。第一项 $o(r^{-2})+\mathcal O(r^{-1-2\Delta})$，第二项 $o(1)o(r^{-1})$，这里先用粗估计 $S=o(r^{-1})$。右端按 L88 可积，得到 $r^2S$ 有极限且尾积分有正幂余量，符合 L94 的强 $\mathcal O$。切向求导用相同方程，径向导数由方程递推。

### L1010–1013 · 从无迹曲率到归一化度规

无 shift 时 $\partial_r\gamma_{ab}=2N_r\gamma_{ac}K^c{}_b$，$\partial_r\log\sqrt{-\gamma}=N_r K$。求商的导数正好减迹。阶数依次 $r^{-2}r^{-1}r^2r^{-2}=r^{-3}$；积分常数由 $\gamma/r^2\to g^{(0)}$ 固定。

### L1017–1020 · 第二次坐标变换

令 $\rho^2=\sqrt{-\gamma}/\sqrt{-g^{(0)}}$。L749 给 $\rho=r+o(1)$，$\partial_r\rho=1+o(r^{-1})$、$\partial_a\rho=o(1)$。原径向项变为 $N_r^2(\mathrm d\rho-\partial_a\rho\,\mathrm dx^a)^2/(\partial_r\rho)^2$。交叉项 $o(r^{-2})$，切向新增项同阶；L1010 给原切向项 $\rho^2 g^{(0)}+\mathcal O(1)$。由 L740 取迹，$K=\sqrt{g^{\rho\rho}}(\partial_\rho\log\sqrt{-\gamma}-D_av^a)=2\sqrt{g^{\rho\rho}}/\rho+\mathcal O(\rho^{-2})$。此后才改记 $\rho$ 为 $r$。

### L1024–1027 · 法向约束与径向回馈

$K^2-K^a{}_b K^b{}_a=K^2/2-\operatorname{tr}(S^2)$。在新坐标 L1017 保证 $S=\mathcal O(r^{-2})$，且 $(K-2)^2=o(r^{-2})$。L1039 左端的几何组合故为 $2(K-2)+\mathcal O(r^{-2})$。右端 $8\pi G[(n\phi)^2-D\phi\cdot D\phi-m^2\phi^2]$，$\Delta^2-m^2=2\Delta$，快慢交叉从 $r^{-2}$ 起，得第一行。再由 L1017 得 $\sqrt{g^{rr}}/r=1+4\pi G\Delta\psi^2 r^{-2\Delta}+\mathcal O(r^{-2})$；取负二次幂，因 $4\Delta>2$ 可将平方吸入余项，回代 L740 即第二行。

**L1029 的最后一句有条件。** 两次位移对应的标量修正比快模小。对每条给定解上的插值路径，可在每个路径点把切向生成元当作固定测试向量，$\xi^{(0)}=0$ 时由 L314 的外圈估计有 $H_\xi\equiv0$，再用 L400 得零方向。若把选坐标规则直接视作场依赖向量并作 $\delta$，则还要扣除 $H_{\delta\xi}$ 等变分，不能援引 $\delta\xi=0$。保留这段时建议说明逐点冻结；路径的内部延拓也要保持给定的时空与边界条件。

## Appendix C · 慢衰减分支的渐近分析

本节用 $s=\sqrt{8\pi G}$、$z=s\phi$、$W=1+U_N(z)$、$q=n^\mu\nabla_\mu\phi$ 简写。$U_N'$ 总是对无量纲自变量求导；$nU_N=sU_N'q$。$x=s\psi r^{-\Delta}$ 不是 $z$。L1039、L1045 是与正文边界条件的比较；从 L1053 起只使用施加在 $\mathcal C$ 上的关系，不再令 bulk EOM 为零。

### L1039–1041 · 为什么原度规条件已太强

由 L801 的切向 Gauss 式直接移项。L749 的曲率估计不涉及标量；令 $K^a{}_b=\delta^a_b+p^a{}_b$，$p=o(r^{-1})$，则 $K^2-\operatorname{tr}(K^2)-2=2\operatorname{tr}p+(\operatorname{tr}p)^2-\operatorname{tr}(p^2)$，所有项均为 $o(r^{-1})$；$R^\Gamma$ 更小。此处用的是正文全部 metric falloffs，不是 A.1 加强后的混合及切向条件。

### L1045–1047 · 比较法向源项

从 L187 收缩两次 $n$ 得 $2T_{nn}=q^2-D\phi\cdot D\phi-m^2\phi^2$。旧 metric falloffs 给 $q=-\Delta r^{-\Delta}\psi+o(r^{-\Delta})$，$D\phi\cdot D\phi=\mathcal O(r^{-2-2\Delta})$。$\Delta^2-m^2=2\Delta$。若要求解满足 Einstein 方程，则 L1039 等于 $16\pi G T_{nn}$，故 $2\Delta<1$ 时逐点 $\psi=0$。不由此推出其他配置空间不存在。

### L1053–1058 · 先以 $A$ 而非 counterterm 展开

沿用 L740 精确公式。$\gamma/r^2-g^{(0)}=\mathcal O(r^{-2})$，所以逆、体积元及 $R^\Gamma$ 的相对或缩放修正为 $\mathcal O(r^{-2})$。$\gamma^{ab}g_{ra}g_{rb}=\mathcal O(r^{-4})$ 与 $g_{rr}$ 的余项同阶，故 $N_r^2=A/r^2+\mathcal O(r^{-4})$。$A(0)=1$ 保证大 $r$ 可开方。$n^a=-v^a/N_r=\mathcal O(r^{-2})$；$\sqrt{-g}=N_r\sqrt{-\gamma}$，$\partial_r\gamma_{ab}=2rg^{(0)}_{ab}+\mathcal O(r^{-1})$，$D_ag_{rb}=\mathcal O(r^{-1})$，得 $K^a{}_b=A^{-1/2}\delta^a_b+\mathcal O(r^{-2})$。这一块可供 L567 使用，不依赖尚未定义的 $U_N$。

### L1062–1066 · 角与 Cauchy 面

用 L766 的精确式。$g^{ra}=\mathcal O(r^{-1})$，故 $\eta=\mathcal O(r^{-1})$；$\tau^{(1)a}$ 的修正为 $r^{-1}\mathcal O(r^{-2})$，$\sqrt h$ 的修正为 $r\mathcal O(r^{-2})$。$\sqrt\sigma=\sqrt hN_r/\cosh\eta$ 的最慢修正来自 $\sqrt A-1=\mathcal O(r^{-2\Delta})$。L784 的 $K_{eu}$ 没有 $A^{-1/2}$ 项，$e(\eta)=\mathcal O(r^{-2})$，故混合正交分量为 $\mathcal O(r^{-2})$。法向分量中 $w(\eta)=\mathcal O(r^{-1})$；$\tau\cdot\nabla_n n$ 由 $D_a\log\sqrt{g^{rr}}=\mathcal O(r^{-2\Delta})$ 再乘切向单位向量而更小。

### L1072–1075 · $A^{-1/2}$ 换成 $W$

L600 与 L606 分别给 $A^{-1/2}-1-U_N(C)=\mathcal O(x^{2N+2})=o(r^{-2})$ 和 $U_N(z)-U_N(C)=\mathcal O(r^{-2})$。快模的交叉项只能保到 $\mathcal O(r^{-2})$，不能普遍声称 $o(r^{-2})$。设 $K^a{}_b=W\delta^a_b+p^a{}_b$，则 $s^2\mathcal T^a{}_b=(\operatorname{tr}p)\delta^a_b-p^a{}_b$。这正是 L637 的第一行，不用 L1111。

### L1081–1083 · counterterm 的法向导数

L824 取 $f=W$，$n(f)=sU_N'q$。因反项有系数 $-1/(8\pi G)$，在共同 bulk 归一化 $1/(16\pi G)$ 中要减 $2(WK+sU_N'q)$，而在角上是减 $W\tanh\eta$。

### L1087–1091 · 精确配方及 $\beta$ 的同一组合

令 $K=K^a{}_a$，$\operatorname{tr}(K^2)=K^a{}_bK^b{}_a$。在二维，L630 给

$$\begin{aligned}
s^4[(\mathcal T^a{}_a)^2-\mathcal T^{ab}\mathcal T_{ab}]&=(K-2W)^2-\operatorname{tr}(((K-W)\mathbf 1-K^a{}_b)^2)\\
 &=K^2-\operatorname{tr}(K^2)-2WK+2W^2,\\
-s^2 F_\phi^2&=-s^2q^2-2sU_N'q-(U_N')^2.
\end{aligned}$$

第一式的矩阵写法中 $K^a{}_b$ 指整张混合矩阵。以上两行与 L816 对照，剩余正是 $2-2W^2+(U_N')^2-m^2z^2$；角项照 L1081。这里是恒等式，不能把最后这个多项式提前当成恒等于零。L701 的 $\beta$ 用同样的代数但不含径向积分或其端角项。

### L1095–1097 · 曲率的潜在对数项

用 L840 减掉 $1/r$ 乘整个二维积分。由 L1053，$N_r-1/r=(\sqrt A-1)/r+\mathcal O(r^{-3})=\mathcal O(r^{-1-2\Delta})$。两个带自身测度的曲率都是 $\mathcal O(1)$，故加权余项可积。这里仅需 $\Delta>0$，不是正文的 $2\Delta>1$。

### L1103–1107 · 微分的是解析展开

L600 是 $x=0$ 邻域内的 Taylor 等式。求导得 $U_N'(C)C'=-A'/(2A^{3/2})+\mathcal O(x^{2N+1})$；代 L580，再以 $C'(0)=1$ 除 $C'$。比较线性项得 $U_N''(0)=\Delta$，也就是 $a_1=\Delta/2$。不需要再写 $a_k$ 的独立递推。

### L1111–1116 · 法向动量中的慢模逐项相消

$P=r\partial_r$，$n\phi=A^{-1/2}P\phi+\mathcal O(r^{-2-\Delta})$，$PC=-\Delta xC'$。快模上的 $A^{-1/2}-1$ 只给 $\mathcal O(r^{-2-\Delta})$。对 $z=C+s\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)})$，Taylor 展开 $U_N'$ 至一次，$U_N''(C)=\Delta+\mathcal O(x^2)$；L1103 的余项可丢，因为 $(2N+1)\Delta-(2-\Delta)=2((N+1)\Delta-1)>0$。最后 $-q-U'_N/s$ 的系数是 $(2-\Delta)-\Delta$。这是 L637 第二行的独立证明，不能反过来引用 L637。

### L1120–1123 · 两个平方的截断精度

$U_N'(C)$ 的误差虽仅到 $x^{2N+1}$，但其首项是 $\mathcal O(x)$，平方的交叉项已是 $\mathcal O(x^{2N+2})$。$W(C)^2=1/A+\mathcal O(x^{2N+2})$。合并后分子为 $2-\Delta^2x^2(C')^2$，L519 除 $A$ 得 $2-m^2C^2$ 加同阶余项。

### L1127–1129 · 从 $C(x)$ 换到完整 $z$

$C$ 是奇多项式，$C'(0)=1$，在零点有局部解析逆。因而组合多项式 $2-2W(z)^2+U_N'(z)^2-m^2z^2$ 在 $z=0$ 的消失阶数至少为 $2N+2$。现在才代 $z=s\phi$；若直接逐项把 $C$ 换成 $s\phi$ 并分别估计，会产生无法排除的 $r^{-2}$ 误差。无需假设边界上 $\psi$ 处处非零。

### L1133–1135 · 四个幂次对应哪四项

依次为 $r(r^{-2})^2$、$r(r^{-2+\Delta})^2$、$r\,r^{-2}(r^{-\Delta})^2$、$r(r^{-\Delta})^{2N+2}$，来自 L1072、L1111、切向逆度规和 L1127。第四项要求 $(N+1)\Delta>1$；第二项只需 $\Delta<1$。无一项用在壳条件。

### L1139–1143 · 非正交角的残差

L1072 给 $h^{ab}K_{ab}-W=\mathcal O(r^{-2})$，因为角的维数为一。$\eta$ 乘此差为 $\mathcal O(r^{-3})$；$W(\eta-\tanh\eta)$ 与 $\eta\tanh\eta K^H$ 同阶。$\sqrt h N_r=\mathcal O(1)$。把 $W$ 直接替成 1 会漏掉 $\eta U_N$，因而不能照搬正文配方。

### L1151–1153 · $nU_N$ 的第一项

L630 给 $q=-U_N'/s-F_\phi$。所以 $nU_N=-(U_N')^2-sU_N'F_\phi$。第二项阶数为 $r^{-\Delta}r^{-(2-\Delta)}=r^{-2}$，在离壳时一般不是更小阶。

### L1157–1162 · Ricci 估计为何与应力张量匹配

代 L893。$K=2W+\mathcal O(r^{-2})$，$\operatorname{tr}(K^2)=2W^2+\mathcal O(r^{-2})$。混合张量 $W\delta^a_b$ 的 shift Lie 导数只作用于 $W$，故法向演化给 $nW$；$D^aD_bN_r/N_r=\mathcal O(r^{-2-2\Delta})$。于是

$$\begin{aligned}
R^a{}_b&=(-nW-2W^2)\delta^a_b+\mathcal O(r^{-2}),\\
R_{nn}&=-2nW-2W^2+\mathcal O(r^{-2}).
\end{aligned}$$

这里 $R^a{}_b$ 为投影后的 bulk Ricci。由 L1127 得 $(U_N')^2-2W^2=-2+m^2z^2+o(r^{-2})$。法向多出的一个 $(U_N')^2=s^2q^2+\mathcal O(r^{-2})$，给出第四行。

### L1166–1168 · 混合块的权重

为比较 L187 的 Einstein 张量，先用三维 trace reversal：$R_{\mu\nu}+(2-m^2 z^2)g_{\mu\nu}-s^2\nabla_\mu\phi\nabla_\nu\phi$ 的对角块是 $\mathcal O(r^{-2})$，取迹还原不改变此界。$R_{na}=-D_a W+\mathcal O(r^{-2})$，$D_aW=\mathcal O(r^{-2\Delta})$；$T_{na}=qD_a\phi$ 同阶，正交切向再给 $r^{-1}$。变分依次为 $\delta A=\mathcal O(r^{-2\Delta})$、$r^{-2}\delta\gamma=\mathcal O(r^{-2})$、$\mathcal O(r^{-1})$。三项乘 $r$ 分别给 $r^{-1-2\Delta},r^{-3},r^{-1-2\Delta}$，第一界足够，不必假设混合方程为零。

### L1172–1176 · 标量残差的每一项

从 L869 的精确分解出发，在 $nq+Kq$ 中先写 $K=2W+(K-2W)$。链式法则给

$$\begin{aligned}
nq&=-U_N''q-nF_\phi=U_N''U_N'/s+U_N''F_\phi-nF_\phi,\\
2Wq&=-2WU_N'/s-2W F_\phi .
\end{aligned}$$

合并质量项及 $(K-2W)q$，得到前两行；切向部分是 $D^2\phi-a^aD_a\phi$。特别是 $U''F$ 前的正号决定下一步 fast mode 是否消失。

### L1180–1182 · 余项为何可以求导

L1127 左侧是多项式，求 $z$ 导数再除 2，得到 $U_N'U_N''-2WU_N'-m^2z=\mathcal O(z^{2N+1})$。代入 $z=s\phi$ 后用 $(2N+1)\Delta>2-\Delta$。这是先在自变量上求导，不是把径向 $\mathcal O$ 估计除以 $\partial_r\phi$。

### L1186–1189 · 快模为什么也消失

$2W-U_N''=2-\Delta+\mathcal O(r^{-2\Delta})$，$n=P+\mathcal O(r^{-2\Delta})P+\mathcal O(r^{-2})\partial_a$。作用于 L1111，最慢修正为 $\mathcal O(r^{-2-\Delta})$；$(P+2-\Delta)(\chi r^{-(2-\Delta)})=0$。余项导数仍为 $o(r^{-(2-\Delta)})$，这里须用 L88。

### L1193–1195 · 标量 bulk 单独可积

$(K-2W)q$ 与 $D^2\phi$ 均为 $\mathcal O(r^{-2-\Delta})$，$a^aD_a\phi$ 更小。合并 L1180、L1186 得 $E_\phi=o(r^{-(2-\Delta)})$。$\sqrt{-g}\,\delta\phi=\mathcal O(r^{1-\Delta})$，故乘积 $o(r^{-1})$。这不是把 $E_\phi$ 设为零。

### L1199–1202 · timelike boundary 的极限

L1072 再升指标得 $\mathcal T^{ab}=\mathcal O(r^{-4})$。乘 $\sqrt{-\gamma}=\mathcal O(r^2)$ 与 $\delta\gamma_{ab}=\mathcal O(1)$ 得第一行。标量项用 $\delta\phi=C'(x)r^{-\Delta}\delta\psi+r^{-(2-\Delta)}\delta\chi+\cdots$，只有 $C'(0)=1$ 的首项与 L1111 的快模相乘能留下 $r^0$。由此 L644 在离壳空间就可定义。

### L1208–1212 · Cauchy 面变分

$\sqrt\sigma=\mathcal O(1)$。L1062 的 $K^\Sigma$ 正交分量至多 $\mathcal O(r^{-1})$，乘 $\delta\sigma$ 的最慢分量 $\mathcal O(r^{-2\Delta})$ 给第一行。$\tau\phi=\cosh\eta\,\tau^{(1)}\phi+\sinh\eta\,q=\mathcal O(r^{-1-\Delta})$，给第二行。$\eta=\mathcal O(r^{-1})$，$\delta\sqrt h=\mathcal O(r^{-1})$，给第三行。再作允许的变分，注意 $\delta U_N=\mathcal O(r^{-2\Delta})$，$A_k,c_j$ 不变，L923 同样收敛。

### L1220–1222 · 对称变分的幂次

L701 中去掉 $R^\Gamma$ 后，方括号就是 L1087 已估算的四项；L1133 的阶数各减一，因为那里含 $\sqrt{-g}$。再乘 $\sqrt{-\gamma}\,n\cdot\xi=\mathcal O(r^2)$ 后都趋零。这一步不能把径向可积性直接等同于边界极限存在，须用这四条点态估计。

### L1226–1228 · 同一个 anomaly

由 L666、L1053，$n\cdot\xi=\xi^r\sqrt A/r+\mathcal O(r^{-2})=-D^{(0)}\cdot\xi^{(0)}/2+\mathcal O(r^{-2\Delta})$；$\sqrt{-\gamma}R^\Gamma=\sqrt{-g^{(0)}}R^{(0)}+\mathcal O(r^{-2})$。余项不留下 $\psi$ 项。固定源使极限与配置无关。

### L1232–1235 · 插值的是自由数据而非整个度规

在 L967 的时间开关 $u$ 下，替换 $\psi\mapsto u\psi,\ \chi\mapsto u\chi$，故 $A_k x^{2k}\mapsto u^{2k}A_kx^{2k}$，$c_jx^{2j+1}\mapsto u^{2j+1}c_jx^{2j+1}$。若把整个差值乘 $u$，首个 $A_1 x^2$ 项已经不符。对 $g_{ra},g_{ab}-r^2g^{(0)}_{ab}$ 及独立余项直接插值。径向切换取在固定有限区间，不改无穷远系数。

### L1239–1241 · 单个 $\alpha$ 的极限

参考端 $z=0$、$U_N(0)=U_N'(0)=0$，恢复 L949 的计算；L957 的离壳恒等式仍成立，因为 $\alpha$ 与 $\mathcal T$ 的 counterterm 变化成对出现。插值后 $X_\xi$ 仍为切向量，L1193–1212 与 L1226 可用。L695 移项给 L1239，末面邻域不变，交换两端即完成。这里没有使用慢分支的 Hamiltonian 方程或荷代数。

## Appendix D · 几何公式库的核对

D.1–D.4 的等式在有限截面上成立，不用场方程。D.5 从 L1470 起用三维 Einstein 方程，L1484 再取正文的渐近条件。按 L42–81 的定向及外曲率定义，**D 的 30 个展示式未发现符号或系数错误**。需补的是若干等式之间的计算，尤其是 L1452、L1460 以及从它们到 L393–395 的步骤。正文 L398 对积分的编号确有误。

以下取 $[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma$，建议在 L27 明写。记 $q_{\mu\nu}=\delta g_{\mu\nu}$，$q^{\mu\nu}$ 指用背景度规升指标，$q=g^{\mu\nu}q_{\mu\nu}$。在 $\Gamma$ 上简写 $K_{ab}=K^\Gamma_{ab}$、$K=K^\Gamma$，并按切、法向分解

$$\begin{aligned}
f&=n\cdot\xi,\qquad u^a=\xi_\parallel^a,\qquad t^a=\tau^{(1)a},\\
p_{ab}&=\delta\gamma_{ab},\qquad p=\gamma^{ab}p_{ab},\qquad v_a=n^\nu q_{a\nu},\qquad s=n^\mu n^\nu q_{\mu\nu}.
\end{aligned}$$

这里 $t^a$ 是角上的单位法向，不是时间坐标向量。记 $\delta_\xi=X_\xi\cdot\delta$（作用在场空间零形式上），$\kappa=8\pi G$。

### L1253–1257 · D.1 逆度规、联络和体积元

**已有。** 由 $\delta(g^{\mu\rho}g_{\rho\nu})=0$ 得 $\delta g^{\mu\nu}=-q^{\mu\nu}$。变分度规相容性并利用无挠性，$2g_{\rho\lambda}\delta\Gamma^\lambda{}_{\mu\nu}=\nabla_\mu q_{\nu\rho}+\nabla_\nu q_{\mu\rho}-\nabla_\rho q_{\mu\nu}$。Jacobi 公式给 $\delta\log\sqrt{-g}=q/2$。分别用于 L1302、L1420 和正文 L188–190。

### L1261–1266 · 两类单位法向

**已有。** L49、L57 的定义函数固定，故单位余法向 $N_\mu$ 的变分正比于自身。令 $N^2=\epsilon=\pm1$，变分归一化给

$$\begin{aligned}
\delta N_\mu&=\tfrac\epsilon2 N_\mu q_{NN},&\delta N^\mu&=-q^{\mu\nu}N_\nu+\tfrac\epsilon2 N^\mu q_{NN}.
\end{aligned}$$

$n$ 取正、$\tau$ 取负；不能只给下指标结果升指标。用于 L1293、L1349、L1452，亦对应 B.3 L903 的法向分量。

### L1270–1273 · 外曲率迹

**已有。** 取邻近各叶的单位法向延拓，$K^N=\nabla_\mu N^\mu$，而 $\delta\Gamma^\mu{}_{\mu\nu}=\nabla_\nu q/2$。两式的联络项同号。用于 L1309、L1317；若直接变分 $K^N_{ij}$，还须变分缩并它的逆诱导度规。

### L1277–1281 · 三种诱导体积元

**已有。** 固定嵌入使诱导度规的变分等于 $q_{\mu\nu}$ 的拉回。角上 $h^{\mu\nu}q_{\mu\nu}$ 是内禀迹，不是对退化的时空张量 $h_{\mu\nu}$ 求逆。用于 L191、L194、A.3 L631 和 B.3、C.3 的 L916、L1211。

### L1285–1289 · 积分中带法向的密度

**已有，宜说明密度约定。** 在适配切片的固定坐标中，$\sigma^{\mu\nu}q_{\mu\nu}=q+q_{\tau\tau}$，故 $\delta(\sqrt\sigma\tau_\mu)=\sqrt\sigma\tau_\mu q/2$，正好抵去分母变分。角上同理，$h^{ab}p_{ab}=p+p_{tt}$，$\delta t_a=-t_a p_{tt}/2$，故

$$\begin{aligned}
\delta(\sqrt h\,t_a)&=\tfrac12\sqrt h\,t_a p, &
\delta(\sqrt h\,t^a)&=\sqrt h\,(t^a p/2-t^b p^a{}_b).
\end{aligned}$$

第一条体密度公式使 L384–385 可把 $\sqrt\sigma\tau_\mu/\sqrt{-g}$ 提到 $\delta$ 外；后两条用于 L393–395、L411–414。它们不表示动力学度规下的 $\sqrt h\,t^a$ 固定。

### L1293–1296 · 固定向量的投影变分

**已有。** L144 固定的是 $\xi^\mu$，不是 $\xi_\mu$ 或 $u^a$。由 $\delta f=fs/2$、$\delta n^\mu=-v^\mu-sn^\mu/2$ 得 $\delta(\xi^\mu-fn^\mu)=fv^\mu$。用 L749–754、L903 有 $v_a=n^r q_{ar}+n^b p_{ab}=o(r^{1/2})$，故 $\delta u^a=o(r^{-3/2})$。与 L1285 合用即得 L414 的 $o(r^{-1})$；该变分只在取极限后才可从荷的变分中略去。

### L1302–1305 · D.2 Einstein–Hilbert 变分

**已有。** Palatini 恒等式 $\delta R_{\mu\nu}=\nabla_\rho\delta\Gamma^\rho{}_{\mu\nu}-\nabla_\nu\delta\Gamma^\rho{}_{\mu\rho}$ 给出散度，记其向量为

$$\begin{aligned}
V^\mu&=g^{\rho\sigma}\delta\Gamma^\mu{}_{\rho\sigma}-g^{\mu\rho}\delta\Gamma^\sigma{}_{\rho\sigma}=\nabla_\nu q^{\mu\nu}-\nabla^\mu q.
\end{aligned}$$

变分变量为下指标度规，故体项是 $-G^{\mu\nu}q_{\mu\nu}$。L134 的 $+2$ 再给 $+q$，与 L188、L1433 一致。

### L1309–1313 · 类时边界的法向投影

**正确，宜补加速度抵消。** $n_\mu V^\mu=\nabla_\mu(v^\mu+sn^\mu)-q^{\mu\nu}\nabla_\mu n_\nu-n^\mu\nabla_\mu q$。代入 L1270 消去 $n^\mu\nabla_\mu q$ 得 L1311。令 $a_\nu=n^\mu\nabla_\mu n_\nu$，则

$$\begin{aligned}
\nabla_\mu v^\mu&=D_av^a-a_av^a,&q^{\mu\nu}\nabla_\mu n_\nu&=K^{ab}p_{ab}+a_av^a.
\end{aligned}$$

两项相消，故 $n_\mu V^\mu=-2\delta K-K^{ab}p_{ab}-D_av^a$。L1332、L1458 均需此式，不要求径向法向为测地线。

### L1317–1321 · Cauchy 面的法向投影

**已有。** 令 $w^\mu=\sigma^{\mu\rho}\tau^\nu q_{\rho\nu}$，则 $q^{\mu\nu}\tau_\nu=w^\mu-q_{\tau\tau}\tau^\mu$，$\delta\tau^\mu=-w^\mu+q_{\tau\tau}\tau^\mu/2$。故 $-2\delta K^\Sigma$ 前的符号不变；此时 $\nabla_\mu w^\mu=\mathscr D_i w^i+(\nabla_\tau\tau)\cdot w$，仍与 L1327 的加速度项抵消。到 L1340 才出现类空面的通量负号。

### L1325–1328 · 法向导数分解

**已有。** $N^\nu\nabla_\mu N_\nu=0$，在第一指标插入 $\delta_\mu^\rho=P_\mu{}^\rho+\epsilon N_\mu N^\rho$ 即得，$P$ 为相应切投影。除上述用途外，B.1 L784–794 中的法向加速度也按这个约定取号。

### L1332–1336 · 径向 GHY 项与端点

**已有。** 以 $1/(2\kappa)$ 为公因子，$2\delta(\sqrt{-\gamma}K)/\sqrt{-\gamma}=2\delta K+Kp$。与 L1312 相加，余项 $-D_av^a$ 在 $\Gamma$ 上积分得 $+\int_{\partial\Sigma_f-\partial\Sigma_i}\sqrt h\,t_av^a$，因未来端通量为 $-t_av^a$。加入反项 $-\int_\Gamma\sqrt{-\gamma}\,W/\kappa$ 后，$\kappa\mathcal T_{ab}=(K-W)\gamma_{ab}-K_{ab}$。正文 L191 取 $W=1+\kappa\Delta\phi^2/2$，A.3 L631 取 $W=1+U_N(\sqrt\kappa\phi)$。

### L1340–1343 · 类空 GHY 项与端点

**已有。** 未来端组合是 $-\tau_\mu V^\mu-2\delta(\sqrt\sigma K^\Sigma)/\sqrt\sigma$。L1320 的散度因此变正，普通空间 Stokes 给 $+n^{(1)}_i w^i$。体面项即 L193，初端整体反号；若再把 $\tau$ 改作过去指向便重复改号。

### L1349–1351 · 非正交夹角

**已有。** $\delta(n_\mu\tau^\mu)=\tau^\mu\delta n_\mu+n_\mu\delta\tau^\mu=-q_{n\tau}+\sinh\eta\,(s-q_{\tau\tau})/2$，左侧为 $\cosh\eta\,\delta\eta$。正交背景也有 $\delta\eta=-q_{n\tau}$，不能因背景角为零就删除其变分。用于 L1355、L1410 和 B.3 L925。

### L1355–1358 · 两个角通量相加

**已有。** L71–74 给 $q_{nt}+q_{\tau n^{(1)}}=[2q_{n\tau}-\sinh\eta(s-q_{\tau\tau})]/\cosh\eta$，恰为 $-2\delta\eta$。这里用的是对称收缩，区别于 L1438 的反对称双法向。

### L1362–1366 · Hayward 消项与两种势的等价性

**已有；通往 L383 的一步应补。** L136 和 A.2 L540 的系数都是 $1/\kappa$，恰好消去 $-\sqrt h\,\delta\eta/\kappa$，留下 L194 的 $\eta\,\delta\sqrt h/\kappa$。反过来，在单个未来端把 L1340 和 L1362 展回去，有

$$\begin{aligned}
2\kappa\theta_{\rm grav}
&=-\int_\Sigma\sqrt\sigma\,\tau_\mu V^\mu+\int_{\partial\Sigma}\sqrt h\,t^a v_a
+2\delta\left(\int_{\partial\Sigma}\sqrt h\,\eta-\int_\Sigma\sqrt\sigma K^\Sigma\right).
\end{aligned}$$

此处及下文省略有限截面下标和坐标微分。再取 $\delta$，场空间恰当项消失，第二项留下 L386；直接变分 L193–194 则得 B.3 L923–926。两种写法相同，不能同时再加一份角项。

### L1372–1378 · D.3 切向拉回与体积元

**已有。** 写 $\xi=u+fn=z-\ell\tau$，其中 $z^i=\sigma^i{}_\mu\xi^\mu$、$\ell=\tau\cdot\xi$。在 $\Gamma$ 上拉回 $\nabla_\mu\xi_\nu$ 得 $D_a u_b+fK_{ab}$，在 $\Sigma$ 上是 $\mathscr D_i z_j-\ell K^\Sigma_{ij}$。对称化相加给前两式，取半迹给后两种面元；角上直接取 $h^{\mu\nu}\nabla_\mu\xi_\nu$，无需正交假设。用于 L278–284、L315–320、L701–705、L1458 及 D.5 降指标。

### L1382–1386 · 法向形变的曲率项

**正确，需补曲率号。** 固定嵌入、拉回度规的计算等价于固定度规、由流推动嵌入并把结果拉回原面，二者只取一次。对形变速度 $fn$，令 $e_a$ 为随流的切基，$\nabla_{fn}e_a=\nabla_a(fn)$，$\nabla_{fn}n=-D^cf\,e_c$。变分 $K_{ab}=g(\nabla_a n,e_b)$，有

$$\begin{aligned}
\delta_\perp K_{ab}
&=g(\nabla_a\nabla_{fn}n,e_b)+g(R(fn,e_a)n,e_b)+g(\nabla_a n,\nabla_b(fn))\\
&=-D_aD_b f-f R_{anbn}+fK_{ac}K^c{}_b.
\end{aligned}$$

$\delta_\perp$ 表示纯法向形变。升指标再加 $-2fK^{ac}K_{cb}$，所以混合分量中两个二次/曲率项均取负；切向速度给对应张量的 $\mathcal L_u$。这是 L1396、L1403 的共同起点。

### L1390–1392 · Gauss 方程及还缺的投影

**已有；若供前文统一引用，宜补 Codazzi 与标量收缩。** 在 $R_{ab}=g^{\rho\sigma}R_{\rho a\sigma b}$ 中分离 $n^\rho n^\sigma$，其余用 Gauss 方程得 L1391。对任意上述单位法向 $N$、诱导度规 $P$ 及导数 $D^P$，还需要

$$\begin{aligned}
R&=R^P+\epsilon\big(2R_{NN}-(K^N)^2+K^N_{ij}K^{Nij}\big),\\
R_{Ni}&=D^P_j K^{Nj}{}_i-D^P_i K^N.
\end{aligned}$$

第二式从 $[\nabla_j,\nabla_i]N^j$ 的切向投影收缩得到。两式分别支撑 L279、L283、L316–321、L332–337、B.3 L895、C.1 L1040。另由 $\nabla_\mu(N^\nu\nabla_\nu N^\mu)=K^N_{ij}K^{Nij}+N\cdot\nabla K^N+R_{NN}$，取 $N=n$ 消去 $R_{nn}$，才是 A.2 L546、B.2 L802 的含散度版本。

### L1396–1399 · 混合外曲率的 Ricci 形式

**已有。** L1391 给 $-K^a{}_cK^c{}_b-R^a{}_{nbn}=R^{\Gamma a}{}_b-\gamma^{a\mu}\gamma_b{}^\nu R_{\mu\nu}-KK^a{}_b$。除 D.5 外，取 $\xi=\partial_r$，$f=1/\sqrt{g^{rr}}$、$u^a=\gamma^{ab}g_{rb}$，左侧成为相邻叶的 $\partial_r K^a{}_b$，解出切向 Ricci 即 B.3 L896–897；B.5 L997 与 C.3 L1158 继用。这里选 $\partial_r$ 只是局部几何计算，不要求它属于渐近对称。

### L1403–1406 · 两类外曲率迹的形变

**已有。** 混合形式直接取迹。一般 $N$ 的法向速度为 $\epsilon(N\cdot\xi)N$，故纯法向贡献为

$$\begin{aligned}
\delta_\perp K^N&=-(D^P)^2(N\cdot\xi)-\epsilon(N\cdot\xi)(R_{NN}+K^N_{ij}K^{Nij}).
\end{aligned}$$

两式 Laplace 项同号，$R_{NN}$ 项异号。取 $\xi=\partial_r$ 还原 B.3 L894。为核 L278–285 和 A.3 L701–708，将 L1372 的面元乘进来，得到

$$\begin{aligned}
\frac{\delta_\xi[\sqrt{-\gamma}(K-W)]}{\sqrt{-\gamma}}
&=D_a[(K-W)u^a-D^af]\\
&\quad+f[K^2-K_{ab}K^{ab}-R_{nn}-KW-W_{,\phi}\,n\cdot\nabla\phi],\\
\frac{\delta_\xi(\sqrt\sigma K^\Sigma)}{\sqrt\sigma}
&=\mathscr D_i(K^\Sigma z^i-\mathscr D^i\ell)
+\ell[R_{\tau\tau}+K^\Sigma_{ij}K^{\Sigma ij}-(K^\Sigma)^2].
\end{aligned}$$

体密度的 Lie 导数给 $\Gamma$ 上 $+f$、未来端 $-\ell$ 乘体拉格朗日量。用本笔记 L1390–1392 条的标量收缩消去 $R_{nn},R_{\tau\tau}$，得到 L279–280、L702–703；$\Gamma$ 上以 $\sqrt{-\gamma}f/(2\kappa)$ 为公因子，余下

$$\begin{aligned}
R^\Gamma+K^2-K_{ab}K^{ab}+2-2KW-2W_{,\phi}\,n\cdot\nabla\phi
-\kappa[(n\cdot\nabla\phi)^2+D_a\phi D^a\phi+m^2\phi^2].
\end{aligned}$$

取两种 $W$ 并用 $F_\phi=-n\cdot\nabla\phi-W_{,\phi}/\kappa$ 配方，即 L283–284、L706–707，也对应 B.2 和 C.2 L1088–1089 的径向被积式。这一步必须保持离壳。

### L1410–1414 · 角变分与对称作用的端点

**公式已有，需补端点消项。** 在 L1349 取 $q=\mathcal L_\xi g$ 得第一式，L1377 加乘积法则给第二式。从 L71–74 看出 $t^\mu n^\nu+n^{(1)\mu}\tau^\nu$ 对称，故又有

$$\begin{aligned}
\delta_\xi\eta&=-(t^\mu n^\nu+n^{(1)\mu}\tau^\nu)\nabla_\mu\xi_\nu,\\
t^aD_af+n^{(1)i}\mathscr D_i\ell+\delta_\xi\eta
&=t^aK_{ab}u^b+n^{(1)i}K^\Sigma_{ij}z^j.
\end{aligned}$$

上节两个散度在未来角给出的导数恰是左侧前两项。加上 $-(K-W)t\cdot u-K^\Sigma n^{(1)}\cdot z$，得到 L281–282、L704–705，另留 $\eta\,\delta_\xi\sqrt h/\kappa$。这也解释了 L315 与 L726 作差时消去的角贡献。B.4 L958、C.4 L1237 所需的是这一计算在施加场方程**以前**的版本。

### L1420–1424 · D.4 引力势在微分同胚方向的取值

**已有。** 在本笔记 L1302–1305 条定义的 $V^\mu$ 代入 $q_{\mu\nu}=2\nabla_{(\mu}\xi_{\nu)}$。由 $\nabla_\nu\nabla^\mu\xi^\nu-\nabla^\mu\nabla_\nu\xi^\nu=R^{\mu\nu}\xi_\nu$，令 $A^{\mu\nu}=\nabla^\mu\xi^\nu-\nabla^\nu\xi^\mu$，则 $X_\xi\cdot V^\mu=-\nabla_\nu A^{\mu\nu}+2R^{\mu\nu}\xi_\nu$。$A$ 未含 $1/2$，故 Ricci 项为两倍。

### L1428–1434 · 场空间收缩、密度与体约束

**正确，需补从 L1431 到 L1433。** 左侧为 $X_\xi\cdot\delta(\sqrt{-g}V^\mu)/\sqrt{-g}$，因 $\delta^2\Gamma=0$。对固定 $\xi^\mu$，场空间 Cartan 公式第一项等于自然向量密度的时空 Lie 导数，第二项为 $-\delta(\sqrt{-g}\,X_\xi\cdot V^\mu)$。展开用

$$\begin{aligned}
\mathcal L_\xi(\sqrt{-g}V^\mu)&=\partial_\nu[\sqrt{-g}(\xi^\nu V^\mu-\xi^\mu V^\nu)]+\xi^\mu\partial_\nu(\sqrt{-g}V^\nu),\\
\partial_\nu(\sqrt{-g}V^\nu)&=\delta[\sqrt{-g}(R+2)]+\sqrt{-g}(G^{\rho\sigma}-g^{\rho\sigma})q_{\rho\sigma},\\
\delta(\sqrt{-g}\nabla_\nu A^{\mu\nu})&=\partial_\nu\delta(\sqrt{-g}A^{\mu\nu}).
\end{aligned}$$

第二式右端第一项乘 $\xi^\mu$ 与 $-2\delta(\sqrt{-g}R^{\mu\nu}\xi_\nu)$ 合并，给出 L1433。此处 $\delta\xi_\nu=q_{\nu\rho}\xi^\rho$，不可丢掉。乘 L385 的 $-1/(2\kappa)$ 后得到 L392 的引力部分。

**正文还需标量对应式。** 对 L384 用同一密度恒等式和 $L_\phi=-[(\nabla\phi)^2+m^2\phi^2]/2$ 的变分，有

$$\begin{aligned}
&X_\xi\cdot[\delta(\sqrt{-g}\nabla^\mu\phi)\wedge\delta\phi]\\
&=\partial_\nu[\sqrt{-g}(\xi^\nu\nabla^\mu\phi-\xi^\mu\nabla^\nu\phi)\delta\phi]
-\delta(\sqrt{-g}T^{\mu\nu}\xi_\nu)
+\sqrt{-g}\,\xi^\mu(\tfrac12T^{\rho\sigma}q_{\rho\sigma}+E_\phi\delta\phi).
\end{aligned}$$

这里 $\partial_\nu(\sqrt{-g}\nabla^\nu\phi\,\delta\phi)=\sqrt{-g}(T^{\rho\sigma}q_{\rho\sigma}/2+E_\phi\delta\phi)-\delta(\sqrt{-g}L_\phi)$。由 L188，以上两种体项相加正是 L392，尚未拉回解空间。

### L1438–1440 · 双法向与变分移出角积分

**已有，另需密度恒等式。** L71–74 两侧均为 $\tau\wedge n/\cosh\eta$。对反对称 $S^{\mu\nu}$，$\tau_\mu\nabla_\nu S^{\mu\nu}=\mathscr D_i(\tau_\mu S^{\mu i})$，所以未来端角通量是 $+\tau_\mu n^{(1)}_\nu S^{\mu\nu}=+t_\mu n_\nu S^{\mu\nu}$。将 L1432 的 $\delta$ 移到整个角密度外还须说明

$$\begin{aligned}
\delta\left(\frac{\sqrt h\,t_{[\mu}n_{\nu]}}{\sqrt{-g}}\right)=0.
\end{aligned}$$

在固定适配坐标中 $\sqrt h\,t_\mu/\sqrt{-\gamma}$ 拉回 $\Gamma$ 后固定（L1285），$\sqrt{-\gamma}\,n_\nu/\sqrt{-g}=\partial_\nu r$（L743）；延拓 $t_\mu$ 的法向分量在反对称化中消失。因此 L1445 的负号只来自 L385，非另一次角定向改号。

### L1444–1448 · Komar 型表面项与角二形式

**正确。** 记 $M^{\mu\nu}=\sqrt h\,t^\mu n^\nu$。楔积收缩的第二项是 $-\delta M^{\mu\nu}\mathcal L_\xi g_{\mu\nu}=M^{\mu\nu}\mathcal L_\xi q_{\mu\nu}-\delta(M^{\mu\nu}\mathcal L_\xi g_{\mu\nu})$。后一个变分与 L1445 的反对称项相加时，括号内为

$$\begin{aligned}
M^{\mu\nu}(\nabla_\mu\xi_\nu+\nabla_\nu\xi_\mu)+\sqrt h\,t_\mu n_\nu A^{\mu\nu}
=2\sqrt h\,t^a(D_af-K_{ab}u^b).
\end{aligned}$$

这里 $D_af$ 对 $n_\nu\xi^\nu$ 用乘积法则，$\nabla_a n_\nu$ 拉回即 $K_{a\nu}$。因而 L1446 的 $-2$ 与 L1447 的负号均对。

### L1452–1456 · 切向一形式恒等式

**式子正确，建议写出证明。** 仅为验算，在原度规的 $\Gamma$ 附近取高斯坐标 $\mathrm ds^2=\mathrm d\rho^2+\gamma_{ab}\mathrm dx^a\mathrm dx^b$。不约束 $q_{\rho\rho}=s$ 或 $q_{a\rho}=v_a$，也不随变分重选坐标。此时 $\xi^\rho=f$、$\xi^a=u^a$，$\Gamma^\rho{}_{ab}=-K_{ab}$、$\Gamma^a{}_{\rho b}=K^a{}_b$，所以

$$\begin{aligned}
\delta_\xi n^\rho&=-\partial_\rho f, &\delta_\xi n^b&=-\partial_\rho u^b-D^bf,\\
(\mathcal L_\xi q)_{a\rho}&=(\mathcal L_u v)_a+f\partial_\rho v_a+sD_af+v_a\partial_\rho f+p_{ab}\partial_\rho u^b,\\
\nabla_\rho q_{a\rho}&=\partial_\rho v_a-K_a{}^bv_b, &
\gamma^{bc}\nabla_b q_{ac}&=D^bp_{ab}+K_a{}^bv_b+Kv_a,\\
V_a&=\partial_\rho v_a+D^bp_{ab}+Kv_a-D_a(p+s).
\end{aligned}$$

第一行与第二行合并消去 $\partial_\rho f,\partial_\rho u^b$，再减 $fV_a$ 消去 $\partial_\rho v_a$。$sD_af+fD_as=D_a(fs)=2D_a\delta f$，剩下

$$\begin{aligned}
(\delta_\xi n^\nu)q_{a\nu}+n^\nu(\mathcal L_\xi q)_{a\nu}-fV_a
&=(\mathcal L_u v)_a+2D_a\delta f-p_{ab}D^bf-f(D^bp_{ab}-D_ap+Kv_a).
\end{aligned}$$

两边都是截面上的一形式，故不要求原稿共形无穷远附近采用这一坐标。特别是 $Kv_a$ 不能略去，也没有剩下的 $K_a{}^bv_b$。

### L1460–1462 · 反对称散度与 Hamilton 方程的余项

**积分为零正确，但 L1458 略过了收集各项的步骤。** 写 $b^a=\sqrt h\,t^a$。除去 $1/(2\kappa)$，L1432 和 L1446 合成的引力角密度是

$$\begin{aligned}
&(\delta_\xi b^a)v_a+b^a[(\delta_\xi n^\nu)q_{a\nu}+n^\nu(\mathcal L_\xi q)_{a\nu}-fV_a]
+(b\cdot u)n_\mu V^\mu-2\delta[b^a(D_af-K_{ab}u^b)].
\end{aligned}$$

用 L1452，$2b^aD_a\delta f$ 先消去。由 L1285、L1372，$\delta_\xi b^a=b^a(D_cu^c+fK)-b^c(D^au_c+D_cu^a+2fK^a{}_c)$。所有显含 $v$ 的项为

$$\begin{aligned}
&(\delta_\xi b^a)v_a+b^a(\mathcal L_u v)_a-fKb^av_a-(b\cdot u)D_cv^c+2fb^aK_{ab}v^b\\
&=b_a[(D_cu^c)v^a+u^cD_cv^a-v^cD_cu^a-u^aD_cv^c]
=b_aD_c(u^cv^a-u^av^c).
\end{aligned}$$

末个含 $K_{ab}$ 的项来自 $\delta u^b=fv^b$，不是令投影固定。由正文 L430–437，$t_aD_c S^{ac}$ 是角上内禀散度，闭合角积分消失；不是逐点为零。

**接回 L393–395。** $-b^ap_{ab}D^bf-2\delta b^a D_af=b^a(p_{ab}-\gamma_{ab}p)D^bf$，连同 $-fb^a(D^bp_{ab}-D_ap)$ 给 L395。余下外曲率项满足

$$\begin{aligned}
&2\delta(b^aK_{ab})u^b-(b\cdot u)(2\delta K+K^{ab}p_{ab})\\
&=-2\delta[b^a(K\gamma_{ab}-K_{ab})]u^b+(b\cdot u)(K\gamma^{ab}-K^{ab})p_{ab}.
\end{aligned}$$

恢复 $1/(2\kappa)$，加本笔记 L1428–1434 条的标量通量 $[fb^aD_a\phi-(b\cdot u)n\cdot\nabla\phi]\delta\phi$，即得

$$\begin{aligned}
-\delta(b^a\mathcal T_{ab}u^b)+b^a\mathcal T_{ab}\delta u^b
+(b\cdot u)(\mathcal T^{ab}p_{ab}/2+F_\phi\delta\phi)+fb^aD_a\phi\,\delta\phi.
\end{aligned}$$

换成带 $W$ 的应力张量和 $F_\phi$ 不改变右侧，因为 $\delta(b^a\gamma_{ab})=b_b p/2$，剩下的 $\delta W-W_{,\phi}\delta\phi$ 也为零。这一步对 A.3 的局域反项同样成立。

**L398 的积分序号有误。** 从 L392 起共有六个积分，第三个是 $-\delta\int b^a\mathcal T_{ab}u^b$，必须保留。应写“最后三个积分”（第四至第六）。由 $b^a=\mathcal O(1)$、$b\cdot u=\mathcal O(r^2)$、$\mathcal T_{ab}=o(r)$、$\delta u^a=o(r^{-3/2})$，第四个是 $o(r^{-1/2})$；第五个用 L225、L342 及 $D_a\phi\,\delta\phi=\mathcal O(r^{-2\Delta})$ 得 $o(1)$；第六个由 $p_{ab}=o(r)$、$D^bf=\mathcal O(r^{-2})$ 得 $o(r^{-1})$。前两个体积分在 $E_g=E_\phi=0$ 且 $\delta E_g=0$ 的拉回上消失。还须保证 $X_\xi$ 保持 $\chi=0$（L985 代入 Lie 导数即得 L682 的变换律），并在允许的光滑场族上控制极限与变分的交换，方得 L400–403。

### L1470–1473 · D.5 三维 Einstein 方程的切向投影

**已有，宜写明迹反演。** L218 在三维给 $R=-6-2\kappa T^\mu{}_\mu$，于是

$$\begin{aligned}
R_{\mu\nu}&=-2g_{\mu\nu}+\kappa(T_{\mu\nu}-g_{\mu\nu}T^\rho{}_\rho)
=(-2+\kappa m^2\phi^2)g_{\mu\nu}+\kappa\nabla_\mu\phi\nabla_\nu\phi.
\end{aligned}$$

L1396 中切向 Ricci 带负号，且二维 $R^\Gamma_{ab}=R^\Gamma\gamma_{ab}/2$，故出现 $+2-\kappa m^2\phi^2$ 和 $-\kappa D^a\phi D_b\phi$。这里不需标量方程或 $\chi=0$；使用的维数和单位 AdS 半径均不可省略。B.5 L997–998 用的也是这一投影的无迹部分。

### L1477–1482 · 混合应力张量的变分

**正确，需补中间式，尤其是 $F_\phi$ 的符号。** 对混合指标 $\kappa\mathcal T^a{}_b=(K-W)\delta^a_b-K^a{}_b$，有 $\kappa\mathcal T^c{}_c=K-2W$。从 L1470 的迹减去未取迹部分，并用 $(\delta_\xi-\mathcal L_u)W=fW_{,\phi}\,n\cdot\nabla\phi$，得

$$\begin{aligned}
\kappa(\delta_\xi-\mathcal L_u)\mathcal T^a{}_b
&=(D^aD_b-\delta^a_bD^2)f+\kappa f(D^a\phi D_b\phi-K\mathcal T^a{}_b)+f\delta^a_b B,\\
B&=\tfrac12R^\Gamma+2-\kappa m^2\phi^2-KW-W_{,\phi}\,n\cdot\nabla\phi-\kappa D_c\phi D^c\phi.
\end{aligned}$$

其中 $-K^2+K(K-W)=-KW$。正文 $W=1+\kappa\Delta\phi^2/2$ 下，用 $n\cdot\nabla\phi=-F_\phi-\Delta\phi$ 和 $m^2=\Delta(\Delta-2)$，有

$$\begin{aligned}
2-\kappa m^2\phi^2-KW-W_{,\phi}\,n\cdot\nabla\phi
&=2-K+2\kappa\Delta\phi^2-\tfrac{\kappa\Delta}2K\phi^2+\kappa\Delta\phi F_\phi\\
&=-\kappa\mathcal T^c{}_c-\tfrac{\kappa\Delta}2(K-2)\phi^2+\kappa\Delta\phi F_\phi.
\end{aligned}$$

这核定了 L1480–1481 的 $+8\pi G$ 与 $-4\pi G$。L1484 的估计成立：L351 给 $R^\Gamma/2-\kappa\mathcal T^c{}_c=o(r^{-2})$，L343 给 $\phi F_\phi=o(r^{-2})$，L753 给 $(K-2)\phi^2=o(r^{-1-2\Delta})$，而 $D_c\phi D^c\phi=\mathcal O(r^{-2-2\Delta})$。前两项须按上述组合估计，不能把 $R^\Gamma$ 单列为小量 $o(r^{-2})$。

**与 A、C 的关系。** L1477 的具体多项式不能原样套给 $U_N$。若希望两支共用，可用 L1040 的几何恒等式结合 Einstein 方程得到的法向约束 $K^2-K_{ab}K^{ab}=R^\Gamma+2+\kappa[(n\cdot\nabla\phi)^2-D_a\phi D^a\phi-m^2\phi^2]$。把左侧写成 $2KW-2W^2+\kappa^2[(\mathcal T^a{}_a)^2-\mathcal T^{ab}\mathcal T_{ab}]$，即得

$$\begin{aligned}
2B&=\kappa^2[(\mathcal T^a{}_a)^2-\mathcal T^{ab}\mathcal T_{ab}]-\kappa(F_\phi^2+D_a\phi D^a\phi)\\
&\quad+2-2W^2+W_{,\phi}^2/\kappa-\kappa m^2\phi^2.
\end{aligned}$$

恰为 L706–707 方括号减 $R^\Gamma$。在 A 的假设下可由 L1127–1129、L1220–1224 直接估计为 $o(r^{-2})$。这也提供正文另一种核验：末行在二次反项下等于 $-\kappa^2\Delta^2\phi^4/2$。该改写用了法向 Einstein 方程，不能反向用作离壳推导 $\beta_\xi$ 的依据。

### L1486–1490 · 降指标与正文的非齐次项

**正确，建议补到 L417 的最后一步。** 降指标时 $(\delta_\xi-\mathcal L_u)\gamma_{ac}=2fK_{ac}$，故在 Hessian 项以外尚有

$$\begin{aligned}
f(2K_{ac}-K\gamma_{ac})\mathcal T^c{}_b+fD_a\phi D_b\phi+\frac f\kappa\gamma_{ab}B.
\end{aligned}$$

$2K_{ac}-K\gamma_{ac}=o(r)$、$\mathcal T^c{}_b=o(r^{-1})$ 来自 L753、L191 和 $2\Delta>1$；后两项分别为 $\mathcal O(r^{-2\Delta})$ 和 $o(1)$。不必假设 $\mathcal T_{ab}$ 有逐点有限极限。由 L159、L751、L936 和带导数的 L86–96，

$$\begin{aligned}
f&=\xi^r/\sqrt{g^{rr}}=-\tfrac12D^{(0)}_c\xi^{(0)c}+o(r^{-1}),\\
\Gamma[\gamma]^c{}_{ab}-\Gamma[g^{(0)}]^c{}_{ab}&=o(r^{-1}),\qquad
\gamma_{ab}\gamma^{cd}=g^{(0)}_{ab}g^{(0)cd}+o(r^{-1}).
\end{aligned}$$

于是 $\kappa^{-1}(D_aD_b-\gamma_{ab}D^2)f$ 正给 L417 的 $-1/(16\pi G)$ 及边界二阶微分算子。可把 L416 的出处明确指向 D.5；L422–426 仍要另用 L349–352、共形 Killing 方程和闭角分部积分，不能仅由这一变换律直接读出。
