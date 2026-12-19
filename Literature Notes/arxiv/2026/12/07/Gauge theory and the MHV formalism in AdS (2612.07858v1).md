---
paper id: 2612.07858v1
title: Gauge theory and the MHV formalism in AdS
authors:
  - Tim Adamo
  - Jeffrey Opreij
  - David Skinner
  - Iustin Surubaru
publication date: 2026-12-04T17:36
abstract: |-
  The authors construct a chiral boundary polarization for Yang–Mills on Euclidean AdS₄ that makes expansion about the self-dual sector possible. They give Parke–Taylor MHV correlators and radial tree sewing rules, and an algorithm for recovering ordinary Dirichlet tree correlators through a nonlinear change of sources and a partial Legendre transform.
comments: "23+4 pages, 5 figures"
url: https://arxiv.org/abs/2612.07858v1
summary: "以 AdS₄ Yang–Mills 为例，把正则 bulk 解的边界极化、非线性源重定义和部分 Legendre 变换写成可比较的变分构造。"
tags: []
---

# 先选正则解的极化，再拼回 Dirichlet 关联函数

普通 AdS Dirichlet Yang–Mills 可以用一阶作用量写出，却不能在任意固定 Dirichlet 源上以 $g=0$ 的自对偶解作展开点。本文解决的是后一个问题：以正则自对偶解为零响应子空间选边界坐标，再把这套坐标中的关联函数通过部分 Legendre 变换换回原极化。对当前区域 sewing，最值得抄作测试的是**哪两组数据是共轭的**，以及 nonlinear source merger 与消去边界动量所产生的两腿核为何不是同一种操作。下文页码均指 [v1 PDF](https://arxiv.org/pdf/2612.07858v1)（正文印刷页码相同）。

## Dirichlet 障碍与线性混合源（§§1–2.1，pp. 2–9）

Euclidean Poincaré AdS₄ 中，四维 YM 的经典共形不变性允许改用平直半空间 $z>0$。取欧氏 $*^2=1$（2-forms）、$F^-=\tfrac12(F-*F)$、$F=dA+A\wedge A$，$B$ 为反自对偶伴随二形式。Chalmers–Siegel 作用量是

$$S[A,B]=\int\operatorname{tr}(B\wedge F^-)+\frac{g^2}{2}\int\operatorname{tr}(B\wedge B).$$

$B$ 的方程 $F^-=-g^2B$ 在 $g\ne0$ 给 $S[A]=-\int\operatorname{tr}(F^-\wedge F^-)/(2g^2)$，即 YM 减去 $\int\operatorname{tr}(F\wedge F)/(4g^2)$；无分部。对平凡束上充分衰减的场，在文中边界取向及使实场范数为正的配对下，$\int\operatorname{tr}(F\wedge F)=\operatorname{CS}[a]=\|F^+\|^2-\|F^-\|^2$。一个使 $\operatorname{CS}[a]<0$ 的边界数据就不可能有有限曲率范数的 $F^-=0$ 延拓。与此相反，在 $g\ne0$ 的二阶椭圆 YM 问题中，可在零解附近微扰指定一般 Dirichlet 数据；两点、三点需记得上式的 CS 接触项。

按源取 $a=A|_z$、$b=*_{3}(B|_z)$，把变分中的 $B\wedge d_A\delta A$ 分部，得到边界势 $\Theta_z=\int_{\Sigma_z}\operatorname{tr}(b\cdot\delta a)$（此式为向量／形式规范，后面的双旋量配对有 $\sqrt2$）。在 Gauss 约束 $d_a^\dagger b=0$ 上，与衰减规范转动 $\delta a=d_a\eta$ 的配对是 $\int\operatorname{tr}(d_a^\dagger b\,\eta)=0$。因此线性先去掉纵向，再在 $q\ne0$ 分解 $C=\nabla\times$ 的谱；以 Fourier 模 $e^{iq\cdot y}$，$C_{ij}=-i\epsilon_{ijk}q_k$，$C^2=|q|^2\Pi_T$，$\Pi^\pm=(\Pi_T\pm C/|q|)/2$。用 $k=|q|$，两条径向一阶方程是

$$\partial_z a=-C a,\qquad \partial_z b=+C b.$$

因此 $a^+$、$b^-$ 对应 $e^{-kz}$，$a^-$、$b^+$ 对应 $e^{kz}$；$L^2$ 条件对波包还要有 $\int k|a^+|^2<\infty$、$\int |b^-|^2/k<\infty$。保留 $a^+,b^-$ 为独立源，先加 $-\int\operatorname{tr}(b^-a^-)$ 改势为 $\int\operatorname{tr}(b^+\delta a^+-a^-\delta b^-)$，不是同时固定 $a$、$b$。但非 Abelian 时即使用 Coulomb gauge 作这两个谱投影，$\partial_z a^- -ka^-=-\Pi^-\mathcal N(a)$ 也产生响应：解的增长系数置零后 $a^-(0)=\int_0^\infty e^{-kz}\Pi^-\mathcal N(a(z))dz$。因此 APS 源有良好的正则问题，却一般有 $S_{\mathrm{sd,on\ shell}}=-\int\operatorname{tr}(b^-a^-)\ne0$，不能给一个无自对偶树振幅的展开起点。

## Wilson 线将非线性正则支拉直（§§2.2–2.4，pp. 9–15）

对每个 $\mathbf q\ne0$ 取复零动量 $p^\pm=(\pm ik,\mathbf q)=\kappa^\pm\widetilde\kappa^\pm$（后一式是双旋量分解），归一化 $\widehat\kappa^+=\kappa^-$、$\langle\kappa^+\kappa^-\rangle=1$。作者要的是两个坐标 $P^\pm[a]$：在边界小规范变换下不变，线性为 $\kappa^{\pm\alpha}\kappa^{\pm\beta}a_{\alpha\beta}$，在**非线性**自对偶解上精确按 $e^{\mp kz}$ 演化。线性配对对两个物理分量非退化，故正规范截面上可作形式反演。若 $L$ 是线性反演，则二阶项为 $-L(P^+_{(2)}[a_{(1)}],P^-_{(2)}[a_{(1)}])$，而不是把完整非线性源直接当 Fourier 系数。若另一个坐标首项差在 $n$ 阶，平移协变性令输出 $\mathbf q=\sum_i\mathbf q_i$，径向演化要求 $\pm|\mathbf q|=\sum_i\sigma_i|\mathbf q_i|$ 才能残留；一般动量不满足。唯一性论证针对一般动量和通常核，不排除仅支撑在共振集上的分布，也不证明形式级数收敛。

构造用复化空间中的平面 $x^{\alpha\dot\alpha}+\lambda^\alpha\xi^{\dot\alpha}$。因 $F^-=0$，连接限到这个全零反自对偶平面时平坦。所取的矩形轮廓有一条在 $z=0$ 沿 $v_\lambda^{\alpha\beta}=\lambda^\alpha\lambda^\beta$ 的 Wilson 线，另一条在高度 $z$ 平移了 $\Delta y^{\alpha\beta}=\sqrt2 z\lambda^{(\alpha}\widehat\lambda^{\beta)}/\langle\lambda\widehat\lambda\rangle$ 并反向；两端延到无穷远的线段在衰减假设下给单位元。因此 $W_\lambda[a(z)](y+\Delta y)=W_\lambda[a(0)](y)$。取 $\lambda=\kappa^\pm(q)$，在横向对 $W_\lambda-1$ 作 Fourier 投影，复平移转为相位 $e^{i q\cdot\Delta y}$，解出 $P^\pm(z)=e^{\mp kz}P^\pm(0)$。这个操作依赖源文采用的复化／解析延拓或一般动量的微扰意义，不能仅凭实切片上一个 $L^2$ 估计跨过轮廓奇点。

路径有序展开 (2.38) 的 $n$ 阶核很实用。固定输出角旋量，写 $v=\kappa^\pm\kappa^\pm$，对给定颜色次序的输入 $\mathbf q_1,\ldots,\mathbf q_n$，核为

$$\frac{\prod_i(v\cdot a(q_i))}{\prod_{r=1}^{n-1} i v\cdot(\mathbf q_1+\cdots+\mathbf q_r)}.$$

动量守恒 $\sum q_i=q$ 来自 Fourier 积分，分母来自依次积分有序参数间隔。二阶规范相消可直接看出：在 $P_{(2)}$ 把第一槽换成 $i q_1\eta_1$，分母被抵消，给有序项 $\eta_1 v\cdot a_2$；换第二槽时 $v\cdot q_2=-v\cdot q_1$，给 $-(v\cdot a_1)\eta_2$。相加抵消 $P_{(1)}([a,\eta])$。这与端点规范变换趋单位的 Wilson 线论证一致。若 $P^-(0)=0$，反演中的每个乘积只含衰减的模；反之一个增长 $P^-$ 与正则、在所用函数类中有界的 Wilson 坐标不相容。两边均按源的形式微扰条件理解。

在双旋量约定下，引入 $b^\pm[a,b]$ 为 $P^\pm[a]$ 的共轭，而**不是**再次对 $b$ 作线性 helicity 投影：

$$\Theta_z=\sqrt2\int\frac{d^3q}{(2\pi)^3}\operatorname{tr}\left(b^+(-q)\,\delta P^+(q)+b^-(-q)\,\delta P^-(q)\right).$$

即在约束、固定规范后令新动量为反演 Jacobian 对 $b$ 的伴随作用。$g=0$ 在壳 $L_{\rm sd}=0$，相邻两切片的 $\Theta$ 由变分恒等式相等（侧面衰减）；既然每个独立 $\delta P^\pm(z)$ 带 $e^{\mp kz}$，动量就带 $e^{\pm kz}$。写 $a^\pm=\mp P^\pm/(\sqrt2 k)$ 后加 $-\int_q 2k\operatorname{tr}[b^-(-q)a^-(q)]$，只把负 helicity 的位置换成动量：

$$\Theta'_0=\int_q\operatorname{tr}[-2k b^+(-q)\delta a^+(q)-2k a^-(q)\delta b^-(-q)].$$

固定 $a^+,b^-$ 即有良好变分原理。**在 $g=0$**、正则解上 $a^-=b^+=0$，边界项和 bulk 在壳作用量都消失。这不是说加入 $g^2B^2/2$ 后的混合极化作用量仍为零。以规范 $m\cdot a=0$、$m_{\alpha\beta}=o_\alpha o_\beta$ 表示时，可把 $a^-$ 提升为独立变量、$b^{\rm in}$ 固定：边界项为 $-\sqrt2\int\operatorname{tr}b\cdot(a-a[a^+,a^-])-\int_q 2k\operatorname{tr}(b^{\rm in}a^-)$。变 $a$ 消掉旧势，变 $b$ 强制反演，变 $a^-$ 则给 $b^-=b^{\rm in}$。把反演展开成 $a_{(1)}+\sum_{n\ge2}a_{(n)}$，高阶项都只带一个 $b$ 腿；例如 (2.45) 的二阶核（省略动量卷积）为

$$-\sqrt2\,\frac{o^{(\alpha}[k_1\langle o1^{\sigma_1}\rangle\kappa_1^{-\sigma_1,\beta)}+k_2\langle o2^{\sigma_2}\rangle\kappa_2^{-\sigma_2,\beta)}]}{\langle o1^{\sigma_1}\rangle\langle1^{\sigma_1}2^{\sigma_2}\rangle\langle2^{\sigma_2}o\rangle}.$$

它乘两个 $a^\sigma$ 源；与 $b$ 的两个角旋量收缩生成 (3.2) 的三腿边界顶点。一般 (2.45) 将中间分母改成有序括号链，分子对所有 $r$ 的相应 $k_r$ 项求和。顶点作用是实现全非线性极化，而不是新增可独立调节的边界耦合。

## Radial ordering 怎样产生 partial-energy poles（§§3–4，pp. 15–21）

线性外线用 $e^{-kz+iq\cdot y}$，$A_{\alpha\dot\alpha}=i o_\alpha\widetilde\kappa^+_{\dot\alpha}/\langle o\kappa^+\rangle$、$B_{\alpha\beta}=\kappa^+_\alpha\kappa^+_\beta$ 乘该因子。固定 $m\cdot q\ne0$，(3.3) 的横向 BA 核是 $\theta(w-z)e^{-k(w-z)}\Pi^+-\theta(z-w)e^{-k(z-w)}\Pi^-$；在 $A$ 腿再分别施 $\delta_{j\mu}-m_jp_\mu^{\mp}/(m\cdot q)$，并有径向接触项 $-im_i n_\mu\delta(z-w)/(m\cdot q)$。横向部分有跳跃 $-\Pi_T$，故是负号的 $\partial_z-C$ 逆核，$z=0$ 的负 helicity 与 $z=\infty$ 的增长尾被正确去掉；$w\to0^+$ 投到边界给 (3.4) 衰减的负 helicity 核。没有把这个一阶混合核当成普通二阶 Dirichlet Green 函数。

每个自对偶 bulk 顶点与新增边界顶点恰一个 $B$ 腿，每个 $B^2$ 插入两个；树图每条内部 BA 边消掉一个 $B$ 腿。若有 $n_{B^2}$ 次插入，则外部负 helicity 腿数是 $1+n_{B^2}$。全正扇区不存在，单负由 $g=0$ 的在壳作用量为零而消失。本文给出的 MHV 结果是 $\delta^3(\sum_i q_i)\langle r^+s^+\rangle^4/[E\prod_i\langle i^+(i+1)^+\rangle]$，$E=\sum_i k_i$。若形状是一个单顶点，$\int_0^\infty dz\,e^{-Ez}=1/E$，不存在多顶点 partial energies；**不能反过来**从这个积分证明整组 Witten 图的自对偶部分已经折叠为 Parke–Taylor 顶点。作者在 v1 PDF p. 17 明确把完整推导留给后续 twistor 工作，并报告了直接低阶及高点数数值核对。

接受作者给出的顶点后，可独立重做级数中所有径向分母。给树选根，内边 $e$ 的动量朝根流；若靠根端高度更大，取同一个 $\kappa^+(q_e)$ 进两端的顶点，否则取 $\kappa^-(q_e)$。翻转根使 $p^\pm(q_e)=-p^\mp(-q_e)$，角旋量只改标度；它在负腿有 $+2$ 次齐次度，在正腿有 $-2$ 次，两端抵消。每条边有 $e^{-K_e|z_v-z_u|}/(2K_e)$，$K_e=|q_e|$。固定排列 $z_{\sigma(1)}<\cdots<z_{\sigma(n_v)}$，用间隔 $d_m=z_{\sigma(m)}-z_{\sigma(m-1)}$（$z_{\sigma(0)}=0$）。指数 $\sum_v E_v z_v+\sum_e K_e|z_v-z_u|$ 中，$d_m$ 的系数为

$$D_{\sigma,m}=\sum_{a\ge m}E_{\sigma(a)}+\sum_{e\,\text{跨过第 }m\text{ 个间隔}}K_e.$$

原因是外腿的高度是前面间隔之和，内边高度差只含两端之间的间隔。各 $d_m>0$ 独立，积分给 $\prod_m1/D_{\sigma,m}$；把 $\prod_e(2K_e)^{-1}$ 和该径向排序的 Parke–Taylor 顶点相乘，再对排序及平面树求和，即 (4.3)。例：$z_L>z_R$ 时置 $s=z_R,d=z_L-z_R$，权重为 $\exp[-(E_L+E_R)s-(E_L+K)d]$，故乘积是 $[E(E_L+K)]^{-1}$；反序把分母换成 $E(E_R+K)$ 同时换内部旋量。三顶点 $z_C<z_L<z_R$ 时，两个边为 $C-L,C-R$，分母为 $E, E_L+E_R+K_1+K_2,E_R+K_2$。双价 MHV 顶点（源自二次 $B^2$）也应计入，故全负的三点允许非零，不与 $g=0$ 的平凡性矛盾。文中的 (4.6) 全负三点的 folded poles 是手征极化的结果，不能作为普通 Dirichlet YM 的极点结构。

## 两种不同的边界拼接（§5，pp. 21–23）

先给真正固定的数据 $a(y)=\sum_i a_i e^{iq_i\cdot y}$。对颜色相邻的有序集合 $I$，把上一节 Wilson 核用在 $q_I=\sum_{i\in I}q_i$，取 $a_I^\pm=\mp P_I^\pm/(\sqrt2 |q_I|)$：分母的动量是有序部分和而不是任意分区。这是一个非线性**源合并**，多个入射可在一个手征插入中出现，而且多粒子项混合 helicity。再对 $b^-$ 作部分 Legendre 变换：若 $W_{\rm ch}$ 为混合极化在壳作用量，则树级 Dirichlet 泛函为

$$W_D[a]=\operatorname{ext}_{b^-}\left(W_{\rm ch}[a^+[a],b^-]+\int_q 2k\operatorname{tr}[b^-(-q)a^-[a](q)]\right).$$

因为 $\delta_{b^-}W_{\rm ch}=-2k a^-_{\rm response}$，驻点恰使响应等于指定的 $a^-[a]$。自由二次核的逆负责二腿边界拼接；用单分量代数看，在 $W_{\rm ch}$ 的配对中若二次项为 $g^2 b^2/4$，加上线性项 $(2k a^-+J)b$，则 $b=-(2/g^2)(2k a^-+J)$，代回给 $-(2k a^-+J)^2/g^2$。线性回代产生负 helicity 入射，平方的逆 Hessian 则联接两个响应节点；用泛函／图规则比较时必须带上动量配对、相位，不能把这个裸负号直接当成图因子。原文的归一化 (5.3)–(5.4) 给 $X_I=a_I^+[a]a^+(q_I)-4k_I^2a_I^-[a]b^-(q_I)/g^2$，二个 $b^-$ 腿在相反动量上的图因子为 $+2k/g^2$。前者来自坐标代换及外腿归一，后者是消去动量；并非两套都等于 bulk 内边因子 $1/(2K)$。

四点时，单手征四点、两组三点沿边界核相接、带一个相邻对合并的三点及二点合并项都可能出现。全正时，单正插入不能给 $b^-$，而手征两点以上需要至少两条负腿；四点、两组三点及单合并三点均排除，剩 (5.6) 的两项 $-\mathcal A_2(X_{12},X_{34})-\mathcal A_2(X_{23},X_{41})$（源的图归一）。这说明全正 Dirichlet 并非因为手征全正为零就为零。接触项的处理仍需区分 $n=2,3$ 与 $n\ge4$。

本次复算的是 Fourier 投影代数、Wilson 二阶规范相消、横向一阶 Green 函数跳跃、按径向排序积分得到的两／三顶点分母、角旋量 Schouten 与单模 Legendre 消元；纯代数和阻尼积分用 Mathematica，取实 $q\ne0$、$K_e,E>0$ 和一般外部动量。未从完整 lightcone Witten 图重新导出任意点数的 MHV 顶点、纵向接触项的抵消或作者 Dirichlet 图规则的逐腿归一化。用于自己的 CPS／AdS 量子化时，可直接借鉴 $\Theta\to\Theta-\delta\int 2k b^-a^-$ 及「先拉直正则子空间，才换极化」的流程；任意截面上的角点项、零模、解析处方和量子测度还必须另定。这里的两种 sewing 都是树级边界响应的拼接，不是已完成的引力区域约束约化。
