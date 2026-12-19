---
paper id: 2612.09892v1
title: Relational Surface Operations and Quantum Sewing in the Poisson Sigma Model
authors:
  - Nima Moshayedi
publication date: 2026-12-06
abstract: |-
  Poisson sigma model solutions give relations on parametrized interval boundary data. A collared filling lemma establishes classical sewing before smooth reduction; a handle contributes an isotropy commutator. The author transfers the polynomial interval BFV charge through second order and regularizes the one-loop modular tadpole on a free arc by a relative primitive, with an explicit mixed gauge on the punctured torus. The comparison of the sewn and observable disks has a second-order gauge criterion.
comments: "50 pages, 15 figures"
url: https://arxiv.org/abs/2612.09892v1
summary: "将经典关系拼接、残余零模传递、端点 cochain pairing 和闭合模反常分离，给区域 sewing 一个可逐步实施的模型。"
tags: []
---

# 先拼接代表元，再问 BFV 复形能否拼接

[arXiv v1](https://arxiv.org/pdf/2612.09892v1)（PDF 页＝印刷页）。这篇适合作为有限区域拼接的对照，因为它把同一个 cut 的三个问题分开：边界数据是否能以**指定代表**接合；残余及角数据是否在定向配对后正确传递；量子比较是否独立于切法。第一项在任意 Poisson 靶成立；后两项有明确而不同的有限阶结果，不是任意 genus 的全阶量子 bordism functor。

## 区间约束、特征叶与曲面填充（§§2–3）

场为 $X:\Sigma\to M,\ \eta_i\in\Omega^1(\Sigma,X^*T^*M)$，$S=\int_\Sigma(\eta_i\wedge dX^i+\tfrac12\pi^{ij}\eta_i\wedge\eta_j)$。以 $\eta_i\wedge d\delta X^i=d\eta_i\,\delta X^i-d(\eta_i\,\delta X^i)$ 分部积分，得到 $dX^i+\pi^{ij}\eta_j=0,\ d\eta_i+\tfrac12\partial_i\pi^{jk}\eta_j\wedge\eta_k=0$ 和 $-\int_{\partial\Sigma}\eta_i\delta X^i$。场方程正是 $T\Sigma\to A=T^*M$ 的 Lie algebroid morphism：对靶坐标和余标架分别与 $d$ 交换；因此能沿任意光滑源映射拉回。自由弧上 $\eta_{\rm tan}=0$，故 $X$ 常值，但不同自由弧不必同一点；$X$ 窗固定 $X$，$E$ 窗在加 $\int_I\eta_iX^i$ 后固定 $\eta$。出窗随边界取向、入窗逆之。

区间相空间的惯例是 $\omega_I=-\delta\int_0^1a_i\delta u^i dt=\int\delta u^i\wedge\delta a_i dt$，与上面的有向势相符。$F^i=\dot u^i+\pi^{ij}a_j$；对 $G_b=\int b_i F^i$ 取 $b(0)=b(1)=0$ 得 $\delta G_b=\int[(-\dot b_i+\partial_i\pi^{jk}a_k b_j)\delta u^i+b_i\pi^{ij}\delta a_j]dt$，所以特征向量是 $(-\pi^{ij}b_j,\dot b_i+\partial_i\pi^{jk}a_j b_k)$。在 $\delta F$ 中 $\dot b$ 抵消，剩下 Jacobiator 和 $-\partial_k\pi^{ij}b_jF^k$，故沿约束。逆向先用终值 $b(1)=0$ 解伴随线性 ODE，再测试任意 $\delta a$ 和 $\delta u(0)$；前者确定位置分量是 $-\pi b$，后者迫使 $b(0)=0$。特征叶就是端点固定的 cotangent homotopy；取带 sitting instants 的路径空间 $\mathcal C$，$L_2$ 为此等价关系。$W(A)=\mathcal C/L_2$ 可只是一组箭头而非光滑流形。对一族解 $\delta^2S=0$ 给有向边界辛形式和为零；这只是各向同性恒等式，不自行证明无穷维关系是光滑 Lagrangian。

为判断边界数据能否填入曲面，将自由弧塌缩为单位箭头，得相对基本群胚。必要性是将 bulk morphism 限制到路径及同伦。充分性（Lemma 3.1，pp.8–10）更强：保持每个窗完整作为单条边，给内边选带 sitting instants 的路径，反向边用逆路径。把边 morphism 沿 collar 投影拉回；所有顶点附近都是常值、零协向量。每个面内边界的箭头乘积等于单位，故有固定端点的 $A$-null homotopy。在方形把法向参数压平，再把恒定三边放到周长的静止段，用圆周单调同伦延伸至盘内，即得到和旧 collar 在开集上一致的填充。于是每个窗可**独立**换成同类代表元并重填。取根后沿割开盘的边界走一圈，得到（以 $uv$ 表示先 $u$ 后 $v$）

$$\prod_{j=1}^{g} a_j b_j a_j^{-1} b_j^{-1}\prod_{k=1}^b t_k c_k t_k^{-1}=e_x.\tag{3.1}$$

同一 handle 的两割边在盘周长交错，故产生 commutator 而非两个独立 trace。$t_k$ 把第 $k$ 个边界词 $c_k$ 拉到根的 isotropy。比如在 Heisenberg 群，取 $a=1+uE_{12},\ b=1+vE_{23}$，$ab=1+uE_{12}+vE_{23}+uvE_{13}$ 而 $aba^{-1}b^{-1}=1+uvE_{13}$（Sage 精确复算）；若该群作线性 Poisson 靶上零点的 isotropy，单边界 punctured torus 可承载非单位的中心箭头，盘则不能。附录 D 的零 Poisson、常 Poisson 例分别区分填充纤维与相位信息；非可积例表明这里不需光滑群胚假设。

拼接前用 lemma 在两侧同时把对应箭头换成**同一条窗路径**；由于两边在 collar 内由投影给出，缝上后无需再解一个微分方程。这也适用于一张曲面上的两个窗。切开任一解给反向蕴涵，因此关系合成准确；strip 是 $L_2$ 而不是路径空间对角线，所以用 Karoubi 包络的对象 $(\mathcal C,L_2)$ 才有正确的恒等态射。三窗盘的单位和结合律由这个几何拼接定律得到，而非由量子角归一化倒推。

## 残余场不能从 seam 零模中先删掉（§§4–5.4）

BV–BFV 把 $X,E$ 升为源微分形式组成的 AKSZ 超场；动能生成源 $d$，$\tfrac12\pi^{ij}(X)E_iE_j$ 生成靶 Poisson 微分。固定边界值先向 collar 延拓，涨落取 $\Omega^\bullet(\Sigma,B_X)$ 与 $\Omega^\bullet(\Sigma,B_\eta)$；用相对积分对偶选残余代表，非零模以混合传播子收缩，边界插入保留极化。形式指数坐标随背景 $x$ 变，故 $d_x$ 与 Grothendieck 的连接/曲率顶点进入图展开。§4.6 将图的内部碰撞归入 BV Laplacian、传播子微分的 projector 项和边界算符；$X$–free 的角碰撞留下整连通分支的角乘子 $T(C)$，$E$–free 处两种有向面互消。给定 Def. 4.2 的混合传播子、碰撞恒等式和边界平坦性，结果是 $(D_\partial-i\hbar\Delta_{\mathcal V})Z=0$，$D_\partial=d_x+(i/\hbar)\Omega_\partial^{\rm twisted}-\sum_C T(C)$。一个态闭不等于 $D_\partial^2=0$；后者用完整边界模上的平坦性。

光滑圆缝上 Fourier 核 $\exp[(i/\hbar)\int_J E_iX^i]$ 把导数经分部积分换成对面的乘法；相反取向给 graded transpose。还要做残余 BV pushforward：在细胞模型 $(U,V)=(C^\bullet(\tilde\Sigma,B),C^\bullet(J))$，未切复形是 $f=r_+-r_-$ 的核。移位 cone 的元 $(u,v)\in U^n\oplus V^{n-1}$ 的微分 $(du,fu-dv)$ 平方为零；商掉 $\ker f$ 后 $s(w,v)=(v,0)$ 给 $ds+sd=1$。非分离圈上两个常数限制相同，因此 $H^0(J)$ 经 connecting map 产生 $H^1(\Sigma)$ 的穿缝周期，可用 collar 上 $f(s)ds$ 且法向积分为一来表示；沿缝还有一个周期，二者相交一次。先删掉零模会丢失这个残余配对。Prop. 5.2 把 $P_*\operatorname{Contr}_J$ 与圆柱插入比较；相容 propagator、残余模型、外角算符和归一化下，互不相交光滑圆缝的次序可换。它没有证明移动区间缝的端点也可换。

区间还留下 $\int_I d(EX)^{(0)}=(EX)^{(0)}_+-(EX)^{(0)}_-$。内点的 Fourier duality 不检验这里的复合算符。令 $C_I$ 包括配对、pushforward、端点操作，缺陷 $A_I=d_{\rm sewn}C_I-C_Id_{\rm cut}$。对齐两个微分后 $d_{\rm sewn}A_I+A_Id_{\rm cut}=0$；但允许的 $C_1$ 必须保留首阶 Fourier 核和支撑。实际首阶方程是 $d_{\rm sewn,0}C_1-C_1d_{\rm cut,0}=C_0d_{\rm cut,1}-d_{\rm sewn,1}C_0$；要在**允许的** map complex 中消去右侧，不能用全空间里的形式 exactness。这一等式可直接搬到其他区域的角拼接测试。

## 区间的二阶荷来自删去模式的回馈（§§5.5–5.6）

固定背景、base-form degree 0；$\lambda$ 数 Poisson 顶点，$\nu=i\hbar$ 数量子阶数。绝对多项式复形 $U^0=\mathbb R[t]_{\le N},\ U^1=\mathbb R[t]_{\le N-1}dt$；相对复形 $V^0=t(1-t)\mathbb R[t]_{\le N-1},\ V^1=\mathbb R[t]_{\le N}dt$。$X=q+dt\,\xi, E=c+dt\,a$，ghost number 为 $0,-1,1,0$。积分对偶 $U^0\leftrightarrow V^1, U^1\leftrightarrow V^0$，前者为普通 $L^2$，后者权重 $t(1-t)$，都非退化。按 $dt$ 在左，

$$S_{I,0}=-\int c_i\partial_tq^i dt,\qquad S_{I,1}=\int(\pi^{ij}(q)a_ic_j+\tfrac12\partial_k\pi^{ij}(q)\xi^kc_ic_j)dt.$$

自由 $Q_0=\{S_{I,0},-\}$ 与投影交换（Stokes 用 $c$ 在两端为零）。graded Weyl 按 $[P,Q]_{\rm gr}=\nu$；换成位置 normal order 时，一次收缩在 $(a,q)$ 给 $+K_{0,N}/2$、在 $(c,\xi)$ 给 $-K_{1,N}/2$，所以在已除 $\nu$ 的荷中添 $\tfrac\lambda2\int(K_{0,N}-K_{1,N})\partial_i\pi^{ij}c_jdt$ 的 normal-ordered 像。$K$ 是相应积分对偶的核对角；余下 $c$ 在位置表示仍带 $\nu$。源文的 Legendre 极限只适用于正则测试，不能用来定义碰撞算符。

截断相互作用本身不闭合。$N=1$、$v=t(1-t)$、$\pi^{xy}=y$ 时，$v$ 投到 $U^0$ 为 $A=\int v=1/6$，$v^2$ 投到 $V^0$ 为 $Bv$、$B=\int v^2/\int v=1/5$。代入常值位置、$c_i=v\hat c_i$，$Q_1x=Ay\hat c_y,\ Q_1y=-Ay\hat c_x,\ Q_1\hat c_y=B\hat c_x\hat c_y$；故 $Q_1^2x=A(B-A)y\hat c_x\hat c_y=y\hat c_x\hat c_y/180$。显式修正来自高 cutoff $\mathcal F_M=\mathcal F_N\oplus L$ 的辛正交补，而非选另一个排序。两边保留相同的自由上同调（常数、相对积分），所以补空间无上同调。把配对线性变量写成 $Q_0 u=v, Q_0v=0$，反向映射 $\kappa v=u$ 延伸为导子，在正补空间次数 $r$ 取 $h=\kappa/r$。其反对易子先在生成元等于恒等，再由 Euler 次数给 $Q_0h+hQ_0=1$。

令 $B_{[1]}$ 为 $S_{1,M}-S_{1,N}$ 的补空间线性项。完整靶 Jacobi 给 $\{S_{1,M},S_{1,M}\}|_N=0$（固定靶 Taylor 次数，取 $M$ 足够大使全 Hamilton 向量在小场上被包含）；限制到 $N$ 后仅 $\{S_{1,N},S_{1,N}\}_N+\{B_{[1]},B_{[1]}\}_M|_N$ 可存活。用 $Q_0hB_{[1]}=B_{[1]}$ 得

$$S_{2,N}=\tfrac12\{hB_{[1]},B_{[1]}\}_M\big|_N,\qquad Q_0S_{2,N}=-\tfrac12\{S_{1,N},S_{1,N}\}_N.\tag{5.15}$$

在上例，两个线性补模式系数 $\int3\ell_1h_2=1/2,\ \int\ell_2h_1=-1/10$（$\ell_n=P_n(2t-1), h_n=(2n+1)v\ell'_n/[n(n+1)]$），按源文 p.27 收缩给 $Q_2x=-y_0a_{x,1}c_{y,1}/20$ 的相关项；$Q_0a_{x,1}=c_{x,1}$ 且 $c_{i,1}=\hat c_i/3$，恰给 $-y\hat c_x\hat c_y/180$。Weyl graded commutator 只取奇数次收缩；两个一阶顶点之间至多两次（每个 $qa c$ 无 $\xi$，每个 $\xi cc$ 无 $a$；混合项各型也最多一次），故只有经典的一次收缩项。$S_0$ 二次所以其交换子也精确，$D_{X,N}^2=0\bmod\lambda^3$，$S_2$ 三个动量因子经除 $\nu$ 后是 $\lambda^2\nu^2$。这是代数 Fourier dual 的结论，不是连续区间的角复合算符已构造好。

## 自由弧可以吸收对角项；闭帽不能这样做（§6、附录 B）

对密度 $\rho$，$X_\rho(f)=\mathrm{div}_\rho X_f$，$X_f(g)=\{f,g\}$；$\rho\mapsto e^k\rho$ 使 $X_\rho\mapsto X_\rho-X_k$。一圈自收缩对靶张量给 $\rho^{-1}\partial_i(\rho\pi^{ij})\eta_j=-X_\rho^j\eta_j$；残余对角投影给 $e_K=\sum_j(-1)^{p_j}u_j\wedge v^j$，积分 $\chi(\Sigma,B_X)=2-2g-b-k_X$。为消去 $\int_\Sigma e_K O_Y^{(0)}$，$Y=X_\rho$，先在自由弧内部选一个边界一形式，其积分正好是 $\int e_K$，向 collar 延拓为 $\tilde\beta$。$e_K-d\tilde\beta$ 有零积分，故在 $H^2(\Sigma,\partial\Sigma)$ 上为零，可加零迹 primitive $\alpha_0$。令 $\alpha=\alpha_0+\tilde\beta$；由 $QO_Y^{(1)}=dO_Y^{(0)}$，

$$Q\int_\Sigma \alpha\wedge O_Y^{(1)}=\int_\Sigma d\alpha\,O_Y^{(0)}-\int_{\partial\Sigma}\alpha\,O_Y^{(0)}=\int_\Sigma e_K O_Y^{(0)}.$$

边界项不是无条件扔掉：它的支撑在 free arc，而那里的整个 momentum 超场拉回为零。对同一个 $e_K$，不同 primitive 的差 $\beta$ 闭且迹支撑在 $J$；Stokes 给 $\int_J\beta=0$，故可在弧上取一个同样支撑在 $J$ 的原函数并向 collar 延拓，从 $\beta$ 减去其微分，得到零边界迹的代表。由此参数空间是 $H^1(\Sigma,\partial\Sigma)$，单边界时维数 $2g$。要检测插入是否非零，Prop. 6.3 取 $\pi=y^2\partial_x\wedge\partial_y$、平坦密度 $X_\rho=2y\partial_x$。把 $X^{(1)},\eta^{(1)}$ 沿一条闭一形式 $\tau$ 展开，$m=\int\beta\wedge\tau\ne0$；源微分和两份 $\tau$ 的乘积消失，限制后的 $Q$ 值都含 $y^2$，插入却是 $2my b_x$，不可能 exact。这里的次数论证比仅在退化叶上看 $X_\rho$ 更强。切区间新增一单位 $\chi$ 同时也新增一个 $X$ 窗，故相对 trace 相同；切圆则两个修正都为零。

一圈图恒等式还需 ordinary mixed propagator。§6.5 在一个 $X$ 窗和一个 free arc 的直角角点用四个反射腔体，把原穿孔环面加倍成 $\chi=4(-1)-2=-6$ 的闭 genus 4 面；$X$ 奇于 $X$ 壁、$E$ 奇于 free 壁。闭 Hodge kernel 的 image sum 权为 $\chi_E(g)=\epsilon(g)\chi_X(g)$，来自拉回第二变量时的取向，不除以四。只有 identity image 在内对角奇异，角点用四项角差 (6.11)（墙上 odd trace 消失），使碰撞面与 projector 的相对归一化相容。作者验证了该几何的一圈图条件（固定形式背景，平直密度 affine 情形可保全部 base degree）；未建立任意角几何的同一结论。闭 cohomological 模型没有自由弧，附录 B 的 Euler 元 $\sum(-1)^{|e|}ee^\vee=(2-2g)[\Sigma]^\vee$ 使 $\Delta_\rho S_0\propto(2-2g)X_\rho^i b_i$，$g\ne1$ 时需模类为零。对普通标量帽更直接：$\int\{f,g\}\rho=-\int gX_\rho(f)\rho$，循环性迫使 $X_\rho=0$，若改成 twisted trace 则首阶 twist $-X_\rho$。这不是自由弧消除局部 tadpole 所能替代的条件。

## 两种盘的比较应测偏斜类，而非单个轮图（§7，附录 A、C）

全自由盘的边界可观测乘积用 Kontsevich 角规约；三窗盘则把两个 $E$ 模配到一个 $X$ 模。即使能把有限模式的自由复形挠缩到常数位置（成对的非恒定模式与 $\xi$ 是 Koszul 对），再用微扰 retract，仍可在输出施加 $T_s=1+s(\lambda\nu)^2W^{ik}\partial_i\partial_k$，$W^{ik}=\partial_l\pi^{ij}\partial_j\pi^{kl}$。它固定单坐标，作用于 $x^ix^k$ 给 $2sW^{ik}$，故 $T_s^{-1}(T_sf\star T_sg)$ 的轮图对称系数移动 $-2sW^{ik}$。附录 A 从树级 Fourier symbol 读乘法 germ，附录 C 的线性 Poisson BCH/PBW–Duflo 规约才选定角规约的 $-W^{ik}/24$；紧群 Haar 图是另一已具体化的范例，不等于非线性 continuum disk。

真正的不变量在 Prop. 7.2：若两微分乘积已结合到 $\nu^2$ 且 $B_1=\{\cdot,\cdot\}/2$ 相同，减掉二阶结合律给 $A=B_2'-B_2$ 的 Hochschild cocycle。对称部分可由微分 coboundary 消去；$T=\exp(\nu V+\nu^2 D)$ 改变全偏斜 $A^-$ 为 $[\pi,V]$ 的差，因 $-\mathcal L_V B_1$ 的全偏斜是 $-\mathcal L_V\pi$。若一阶识别固定，就须 $A^-=0$；若可延至三阶结合律，才知 $A^-$ 是 Poisson cocycle。这个判据没有算出待比较的 continuum 三窗盘。**对于 koishi 的区域模型，先固定一阶源–响应识别，再比较二阶偏斜类；不要把某套角反项给出的对称轮系数当 sewing 不变量。**

**复算范围。** Sage 精确矩阵复算 handle commutator 的非单位例。Mathematica 在 $\pi^{xy}=y$ 下复算多项式投影、两项 Legendre 积分、$1/180$、$X_\rho=(1,0)$、$W=\mathrm{diag}(1,0)$ 及坐标乘积移动系数。通用配置空间碰撞恒等式及圆缝的传播子比较未从头机器复算；本文在 Problem 7.3 明留连续端点 pairing、正 base degree 和不同切法的一致性为开放问题。
