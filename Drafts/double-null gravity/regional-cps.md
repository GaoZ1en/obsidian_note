# 两零初面、一类空末面上的经典引力协变相空间

2026-12-10。本文处理四维真空 Einstein 引力，区域 $M$ 的边界为两张横交零超曲面 $\mathcal N_u,\mathcal N_v$ 和一张类空末面 $\Sigma_f$。三个 codimension-2 曲面
$$
\mathcal C_0=\mathcal N_u\cap\mathcal N_v,\qquad
\mathcal C_u=\mathcal N_u\cap\Sigma_f,\qquad
\mathcal C_v=\mathcal N_v\cap\Sigma_f
$$
均紧致且无边界。允许一般角向依赖、null shifts 和角点 torsion；不作线性化或对称约化。

**结论先行。** 这区域的经典 CPS 可以从一个完整的 EH+GHY+null+joint 作用量出发严格定义，但“经典辛形式”与“proper-gauge 商后的物理 Poisson bracket”必须分开。$\mathcal C_u,\mathcal C_v$ 是初末共有的共享角点，其 sector 必须同时进入两个代表：
$$
\Omega_f=\Omega_{\rm ADM}+\sum_{i=u,v}\Omega_{\mathcal C_i}^{\rm sh},
\qquad
\Omega_{\rm init}=-\sum_i\delta J_i+\Omega_{\mathcal C_0}
+\sum_{i=u,v}\Omega_{\mathcal C_i}^{\rm sh}.
$$
$\Omega_{\rm ADM}=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}$。共享角点 sector 的一般形式仍须由完整 joint descent 重算；Rosen 反例表明，不能把 $\mathcal C_u,\mathcal C_v$ 简单删去或只分配给末面。约去 proper gauge 后，物理括号一般不是局域 $\{\gamma,\pi\}=\delta$，而是约束与 gauge 投影后的 Dirac/Peierls bracket。

## 1. 区域、时间函数与取向

取 $u,v$ 为两个光函数，令
$$
\mathcal N_u=\{v=0\},\qquad \mathcal N_v=\{u=0\},\qquad
\mathcal C_0=\{u=v=0\}.
$$
$\mathcal N_u$ 的未来零生成元记为 $k_u=R=\partial_u$，$\mathcal N_v$ 的记为 $k_v=L=\partial_v+U^A\partial_A$。参数 $\lambda_u,\lambda_v$ 从 $\mathcal C_0$ 正向增加至 $\mathcal C_u,\mathcal C_v$，满足 $k_i(\lambda_i)=1$。

末面必须作为边界值问题的一部分固定。一个等变的做法是从初始零叶函数构造
$$
\tau[g]=u[g]+v[g],
$$
并在 $d\tau$ 类时的局部发展域中取
$$
\Sigma_f=\{\tau=T\}.
$$
也可以把 $\tau$ 作为额外 clock 场加入，再商掉其规范变换。仅仅固定一个场独立背景 $\tau$ 并不使初始数据限制单射；同样的初始零数据可以发展到不同的终面切片。proper gauge 必须保持所选等变 clock 规则。

计算时先取光学坐标和固定参考域，再把拉回度规作为变数，并在该代表中令 $\delta u=\delta v=\delta\tau=0$；$u|_{\mathcal N_u}$、$v|_{\mathcal N_v}$ 的生成元参数也固定。若换用移动边界代表，必须补上 embedding/pullback 的 Lie–transport 项。

取向约定：

- $k_u,k_v$ 未来指向；
- $n$ 为 $\Sigma_f$ 的未来单位法向，$n^2=-1$；
- $K=\nabla_\mu n^\mu$；
- $\mu_i>0$ 为零面 cut 的面积密度；
- $\partial M=\mathcal N_u\cup\mathcal N_v\cup\Sigma_f$ 取外定向；
- $\mathcal C_0$ 是初始角点，$\mathcal C_u,\mathcal C_v$ 是初末共有的共享角点。

作用量中的 corner 积分使用诱导取向；辛形式中的角点项另用正面积测度并显式写符号。无边界性使角向全导数积分为零。

## 2. 一般非线性坐标与变量

### 2.1 一只 shift 的一般双零形式

一般双零坐标只要求 $g^{uu}=g^{vv}=0$。沿 $k_u=R=\partial_u$ 传播角标签后，可把一般度规写成
$$
\boxed{
ds^2=-2a\,du\,dv
+q_{AB}\big(dx^A-U^A dv\big)\big(dx^B-U^B dv\big).
}
\tag{2.1}
$$
这里 $a>0$，$q_{AB}>0$，$U^A$ 是保留的 shift。它展开为
$$
g_{uu}=0,\quad g_{uA}=0,\quad
g_{vv}=q_{AB}U^AU^B,\quad
g_{vA}=-q_{AB}U^B,\quad
g_{uv}=-a.
$$
在共标架
$$
\big(du,\ dv,\ dx^A-U^A dv\big)
$$
中求逆，直接得到 $g^{uu}=g^{vv}=0$。因此 (2.1) 不是无 shift 子类；它保留了一般 null torsion。

两个生成元为
$$
L=\partial_v+U^A\partial_A,\qquad R=\partial_u.
$$
定义
$$
\kappa_L=L\ln a,\qquad \kappa_R=R\ln a,
$$
以及两支 cut 几何
$$
\mu=\sqrt{\det q},\qquad
\chi^u_{AB}=\frac12\partial_u q_{AB},\qquad
\theta_u=\partial_u\ln\mu,
$$
$$
\chi^v_{AB}=\frac12(\partial_v+\mathcal L_U)q_{AB},\qquad
\theta_v=\frac{\partial_v\mu+\partial_A(\mu U^A)}{\mu},
$$
$$
\sigma^i_{AB}=\chi^i_{AB}-\frac12\theta_i q_{AB}.
\tag{2.2}
$$
这里 $\mathcal L_U$ 是 $q_{AB}$ 的张量 Lie 导数。Torsion 一形式满足
$$
\omega_A^L=\frac{\partial_Aa-q_{AB}[R,L]^B}{2a},
\qquad
\omega_A^R=\frac{\partial_Aa+q_{AB}[R,L]^B}{2a},
\qquad
\omega_A^L+\omega_A^R=\partial_A\ln a.
\tag{2.3}
$$
所以一般不能同时令两支 torsion 为零。

### 2.2 面积密度与 unimodular 度规

写
$$
q_{AB}=\mu\,\bar q_{AB},\qquad \det\bar q_{AB}=1.
$$
$\bar q_{AB}$ 是权重 $-1$ 的角向张量密度。对 $k=\partial_\lambda+s^A\partial_A$，expansion 是面积密度的几何 Lie 导数：
$$
\theta=\frac1\mu\mathcal L_k\mu
=\frac{\partial_\lambda\mu+\partial_A(\mu s^A)}{\mu}.
$$
若 $\mathcal L_s^{(0)}$ 表示对 $\bar q_{AB}$ 分量的普通张量 Lie 导数，则权重 $-1$ 的密度 Lie 导数为
$$
\mathcal L_k^{(-1)}\bar q_{AB}
=(\partial_\lambda+\mathcal L_s^{(0)})\bar q_{AB}
-(\partial_A s^A)\bar q_{AB}.
\tag{2.4}
$$
只有角标签沿 $k$ 传播且变分保持该条件时，才可简化成 $\theta=\partial_\lambda\ln\mu$。一般水平变分必须保留散度项。

## 3. 完整区域作用量

### 3.1 两种等价代表

令 $\epsilon$ 为时空体积形式，$dV_\Sigma$ 为 $\Sigma_f$ 的诱导体积形式。一个 Dirichlet 型、可加和的完整作用量是
$$
\begin{aligned}
16\pi G\,S_D={}&\int_M R\,\epsilon
-2\int_{\Sigma_f}K\,dV_\Sigma\\
&+2\sum_{i=u,v}\int_{\mathcal N_i}\kappa_i\,\mu_i\,d\lambda_i\\
&+2\int_{\mathcal C_0}\mu\ln\!\left(-\frac{k_u\cdot k_v}{2}\right)
-2\sum_{i=u,v}\int_{\mathcal C_i}\mu\ln(-n\cdot k_i).
\end{aligned}
\tag{3.1}
$$
三个 joint 分别对应 null–null、null–spacelike、null–spacelike。符号来自外定向：初零面外法向指向过去，末面外法向指向未来。

(3.1) 采用 LMPS/JSSS 的可加和归一化。JSSS 与 LMPS 在 null–null joint 的 $\ln2$ 常数上不同；它改变作用量值，但若真是常数则不改变 $\Omega$。加入固定角点泛函 $\int c[g]\mu$ 只把 symplectic potential 改变一个场空间精确形式，不改变 $\Omega$；要改变极化须改变允许变分、边界条件或引入独立边缘变量。

为写出最简洁的 null canonical potential，本文使用与 (3.1) 相差端点面积项的改进代表
$$
\boxed{
\begin{aligned}
16\pi G\,S_C={}&\int_M R\,\epsilon
-2\int_{\Sigma_f}K\,dV_\Sigma\\
&+2\sum_{i=u,v}\int_{\mathcal N_i}(\kappa_i+\theta_i)\mu_i\,d\lambda_i\\
&+2\int_{\mathcal C_0}\mu\ln\!\left(-\frac{k_u\cdot k_v}{2}\right)\\
&-2\sum_{i=u,v}\int_{\mathcal C_i}\mu\ln(-n\cdot k_i).
\end{aligned}}
\tag{3.2}
$$
因为 $\theta_i\mu_i=\partial_{\lambda_i}\mu_i+\partial_A(\mu_iU_i^A)$，而闭 cut 上角向散度积分为零，(3.2) 与 (3.1) 的差恰为
$$
2\sum_i\int_{\mathcal N_i}\theta_i\mu_i\,d\lambda_i
=2\sum_i\big[\mu_i\big]_{\mathcal C_0}^{\mathcal C_i}.
$$
两代表给出相同的 face flux，但端点面积项的分配不同。本文后续 CPS 计算采用 (3.2)。

### 3.2 固定的边界数据与允许变分

Off-shell 配置空间由固定区域嵌入和固定 $\tau$ 的度规组成。允许变分保持三个面及 corner 的识别。对经典 phase space，初始零面的数据是态数据，应当允许变化；不能把它们当成外部 Dirichlet 源而令 $\delta q_{AB}=0$，否则初值问题没有非平凡态空间。

若需要固定外部边界源，可另外施加 Dirichlet 条件；此时 (3.2) 的边界源项消失，但 phase space 也随之缩小。本文不这样做。

(3.2) 的 joint 变分含有
$$
2\eta_0\delta\mu_{\mathcal C_0}
-2\sum_i\eta_i\delta\mu_i.
$$
它与面端点、末面 GHY 势一起构成角点 symplectic potential；不能把它删去，也不能仅凭 $\mu\,\delta\eta$ 与 $\eta\,\delta\mu$ 形式不同就宣称相互抵消。若另外加入常数 $c_0,c_i$ 乘面积的 joint 泛函，closed-region 变分只再增加 $2c_0\delta\mu_{\mathcal C_0}-2\sum_i c_i\delta\mu_i$；可加和规范取 $c_0=c_i=0$。提取 final $\theta_\Sigma$ 时须把端点 $\mu_i\delta X_i$ 加回。

在 null face 上固定光函数叶分解和生成元参数约定，允许：

- cut metric $q_{AB}$ 变化；
- lapse $a$、shift $U^A$、torsion $\omega_A$ 按度规变分变化；
- 横向 rigging 变分，只要保持同一 null hypersurface 的几何。

这正是 characteristic initial data 的变分，而不是固定 null normal 的静态边界问题。

## 4. Harlow–Wu 变分与边界势

遵循工作区约定
$$
\delta S=\int_M E\cdot\delta g+\text{boundary},
\qquad
\omega=\delta\Theta,
\qquad
\theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}C,
\qquad
\Omega=\delta\theta_\Sigma.
\tag{4.1}
$$
在 spatial/null boundary $\Gamma$ 上，一般变分给
$$
(\Theta+\delta\ell)|_\Gamma=dC+J_\Gamma.
\tag{4.2}
$$
Harlow–Wu 的强条件 $J_\Gamma=0$ 适用于固定边界源、使源项消失的 Dirichlet 极化。本文的 $\mathcal N_u,\mathcal N_v$ 是自由初值面，$J_{\mathcal N_i}$ 正是 (4.5) 的 symplectic source，不能令它为零。此处 $\ell$ 包括 (3.2) 的 GHY 与 null boundary Lagrangians；joint 是二维项，不包含在三维 $\ell$ 中。

### 4.1 Null face

在 $\mathcal N_i$ 上令
$$
b_i=\delta\ln a_i,\qquad
B_{AB}=\frac12\mathcal L_{k_i}q_{AB}.
$$
令 $\nu_i=\rho_i\,d\lambda_i\wedge d^2x$，并把水平面积二形式记为 $\mu_i=\iota_{k_i}\nu_i$（它包含 shift 的 $d\lambda_i$ 分量）。直接变分给 null face 上的物理角点势
$$
16\pi G\,C_i^{\rm full}
=\iota_{(b_i k_i+V_i)}\nu_i
=b_i\mu_i-d\lambda_i\wedge\iota_{V_i}\mu_i,
\qquad V_i=\delta U_i.
\tag{4.3}
$$
在共动背景坐标中这就是 $b_i\rho_i d^2x-d\lambda_i\wedge\iota_{V_i}(\rho_i d^2x)$。在 $\lambda_i=\text{constant}$ 的 cut 上第二项拉回为零，故
$$
C_i|_{\rm cut}=\frac1{16\pi G}\mu_i b_i,
$$
其中 cut 上的 $\mu_i$ 是正面积密度。
若终 cut 不是 $\lambda_i$ 的等值面，还会多出 $\delta\ln(k_i\tau)$ 项。本文选 $\tau=u+v$，使 $\mathcal C_u,\mathcal C_v$ 都是 $\lambda_i=\text{constant}$，且 $k_i\tau=1$，因此可使用上面的 cut 势。face source 为
$$
\begin{aligned}
16\pi G\,(\Theta_i+\delta\ell_i)
={}&d(\mu_i b_i-d\lambda_i\wedge\iota_{V_i}\mu_i)\\
&+\mu_i\,d\lambda_i\,d^2x\,
\left[\big((\kappa_i+\theta_i)q^{AB}-B^{AB}\big)\delta q_{AB}
+2\omega_A^i\delta U_i^A\right].
\end{aligned}
\tag{4.4}
$$
若把生成元向量固定，$\delta U_i^A=0$，但 $q_{AB}$ 仍可变化；闭 cut 条件用于把角向散度项积分掉。

为说明 (4.4) 并非跳步，取局部横向 Gaussian 坐标
$$
g=-2a\,dr\,dt-2rH\,dt^2
+q_{AB}(dx^A-U^A dt)(dx^B-U^B dt),
$$
令 $L=\partial_t+U^A\partial_A$、$k=\partial_r/a$、$\nu=a\rho\,dr\wedge dt\wedge d^2x$。EH 势拉回中的径向收缩满足
$$
\begin{aligned}
a\rho\,v^r=\rho\big[&2\delta\kappa-(L+\theta)\delta\ln a
+2L\delta\ln\rho+\chi^{AB}\delta q_{AB}
-2\omega_A\delta U^A\big]\\
&+\partial_A(\rho\,\delta U^A).
\end{aligned}
\tag{4.4a}
$$
把 $2\delta[(\kappa+\theta)\rho]$ 的变分加入并分部积分，恰好得到 (4.4)：$L(\rho\delta\ln a)$ 与 $L(\rho\delta\ln\rho)$ 归入 $dC_i$，角向散度在闭 cut 上消失。保留任意角向 $a$、非对角 $q_{AB}$ 和 $\delta U^A$ 时，各项仍按此式相消。四个非平凡 metric-jet 的精确抽查见 [regional-null-potential.wl](checks/regional-null-potential.wl)。

用 $\mathfrak m_i=\kappa_i+\theta_i/2$ 和 $\sigma_{AB}=B_{AB}-\theta q_{AB}/2$，(4.4) 的源项成为
$$
\boxed{
J_i=\frac1{16\pi G}\int_{\mathcal N_i}\mu_i\,d\lambda_i\,d^2x\,
\left[2\mathfrak m_i\,\delta\ln\mu_i
-\bar\sigma_i^{AB}\delta\bar q_{AB}
+2\omega_A^i\delta U_i^A\right].
}
\tag{4.5}
$$
这里 $\bar\sigma^{AB}=\tfrac12\bar q^{AC}\bar q^{BD}\mathcal L_{k}\bar q_{CD}$。这一式明确显示 spin-0、spin-2、spin-1 三个扇区。

### 4.2 类空末面

在 $\Sigma_f$ 上，GHY 变分给
$$
C_\Sigma=\frac1{16\pi G}\mu\,s^a n^b\delta g_{ab},
\tag{4.6}
$$
其中 $s^a$ 是 $\Sigma_f$ 内、指向 $\partial\Sigma_f$ 外的单位向量。源项是通常的 Brown–York/ADM 动量：
$$
J_\Sigma=\int_{\Sigma_f}\pi^{ij}\delta\gamma_{ij},
\qquad
\pi^{ij}=\frac{\sqrt\gamma}{16\pi G}
\left(K^{ij}-K\gamma^{ij}\right).
\tag{4.7}
$$
在 $\mathcal C_i$ 上，$k_i=E_i(n+s_i)$，null face 的 $b_i$ 与末面的 $C_\Sigma$ 满足
$$
b_i+(16\pi G\,C_\Sigma/\mu)=2\delta\ln E_i.
$$
(3.2) 的 joint 变分恰好抵消这个 $2\delta\ln E_i$，所以三个 corners 不额外施加动力学的角点条件；它们只修复变分原理。

把各面合并，完整变分可简洁写成
$$
\begin{aligned}
16\pi G\,\delta S={}&-\int_M G^{ab}h_{ab}\,\epsilon
+\int_{\Sigma_f}(K^{ij}-Kh^{ij})\delta h_{ij}\,dV_\Sigma\\
&+\sum_i\int_{\mathcal N_i}\mu_i\,d\lambda_i\,d^2x\,
\left[\big((\kappa_i+\theta_i)q^{AB}-B^{AB}\big)\delta q_{AB}
+2\omega_A^i\delta U_i^A\right]\\
&+2\int_{\mathcal C_0}\eta_0\,\delta\mu
-2\sum_i\int_{\mathcal C_i}\eta_i\,\delta\mu_i.
\end{aligned}
\tag{4.8}
$$
最后一行不可删：它参与形成 (6.2) 的共享角点 sector。若另外加入常数 $c_0,c_i$ 乘面积的 joint 泛函，closed-region 变分只再增加 $2c_0\delta\mu-2\sum_i c_i\delta\mu_i$；可加和规范取 $c_0=c_i=0$。第一项给真空 Einstein 方程；其余各项是初始零面、末面和角点的 symplectic sources。

## 5. 解空间的独立数据

### 5.1 Covariant characteristic data

一般非线性初值数据最清楚地写成两份 Mars–Sánchez-Pérez characteristic hypersurface data：
$$
D_i=(\mathcal H_i,\gamma_i,\ell_i,\ell_i^{(2)},Y_i),
$$
其中 $\gamma_i$ 是退化诱导度规，$\ell_i$ 是 rigging 对偶一形式，$Y_i=\tfrac12i^*\mathcal L_{\xi_i}g$ 是横向二基本型。每一支满足真空特征约束
$$
\mathcal R_i=0,\qquad \mathcal R_{iA}=0,\qquad \mathcal R_{iAB}=0.
\tag{5.1}
$$
两份数据在 $\mathcal C_0$ 匹配诱导度规、两个法向第二基本型、法联络 torsion 一形式，以及两侧 ambient Ricci 在共同切丛上的 pullbacks；最后一项在真空自动满足，不是额外指定 $\operatorname{Ric}(k_u,k_v)$。函数 $\mu_{uv}=g(n_u,n_v)|_{\mathcal C_0}<0$ 给出两零法向的相对归一化。

Damour 约束可具体写成
$$
(\mathcal L_k+\theta)\omega_A
=D_A(\kappa+\theta/2)-D_B\sigma_A{}^B.
\tag{5.2}
$$
只要 $\mathcal L_k$ 是完整的几何/密度 Lie 导数，$D$ 是 cut connection，且 $k(\lambda)=1$，这条式对一般 shift 也成立；无 shift 只是其分量形式更简单。

CHD 还包含 rigging 表示自由 $\xi_i\mapsto z_i(\xi_i+T_i)$。这种辅助 rigging 的表示冗余可以先商掉，或先固定一个 rigging section。非平凡的 CHD isometry 若改变物理 frame 或带荷端点数据，则不是表示冗余，不能自动商掉；它属于另一套边界极化或扩展相空间。

### 5.2 末面数据不是额外独立初值

$\Sigma_f$ 的 $(\gamma_{ij},K_{ij})$ 由初始特征数据发展到 $\tau=T$ 得到。这里前提是发展覆盖指定 cap，且区域内每条未来不可延因果曲线都到达它；仅 $d\tau$ 类时不足以保证 $\Sigma_f$ 是 Cauchy slice。固定等变 $\tau$ 只是固定终端 Cauchy slice 的选法，不增加 Einstein 初始自由度。若把 $\Sigma_f$ 的度规和曲率另行指定，它们必须满足通常的 Hamiltonian/momentum constraints、与初始零面的相容条件，并等于发展映射的终值；这不是一套新的自由数据。

如果终面的点标记也固定，则从 $\mathcal C_0$ 到 $\mathcal C_i$ 的生成元输运映射必须作为边界框架数据保留，不能在坐标选择中悄悄删去。

### 5.3 函数空间层面的参数化

令 $\mathcal D$ 为满足 (5.1)、角点匹配、光滑无焦散且发展覆盖指定 $\Sigma_f$ 的完整 CHD 数据集合。初值限制在 interior-supported diffeomorphisms 下一般不单射，所以 $\mathcal D$ 只是解空间的代表集合；在固定参考域和已实施 bulk gauge 的代表中，可写
$$
\mathcal P_{\rm pre}\simeq\mathcal D/\!\sim_{\rm trivial\ representation},
\qquad
\mathcal P=\mathcal P_{\rm pre}/\ker\Omega .
\tag{5.3}
$$
$G_{\rm gauge}$ 自然映入 $\ker\Omega$，但二者不必相等；若 $\ker\Omega$ 还有额外方向，必须一并商掉，或把相空间称为仍有退化的 extended presymplectic space。
在每支选取与固定 clock 规则绑定的仿射 chart，并把参数范围固定为 $s_i\in[0,1]$（或另行固定端长）后，一组方便的自由 profiles 可取为：公共 $q_{\mathcal C}$、两侧初始 expansion $\theta_u|_{\mathcal C_0},\theta_v|_{\mathcal C_0}$、相对归一化 $m$、一侧初始 torsion $\omega_u|_{\mathcal C_0}$，以及两支相容的 unimodular profiles $\bar q_u(s_u,x),\bar q_v(s_v,x)$。仿射条件 $\kappa_i=0$ 是坐标选择，但该选择必须与 clock 规则一起固定；若改 $s_i=f_i(\lambda_i)$，必须同时变换终面/clock 和端点映射，不能再把它当作纯表示冗余。面积因子由 Raychaudhuri 方程积分得到，shear 由自由 $\bar q_i$ 的导数重建，$\pi_i$ 由 Damour/横向输运得到，并满足角点值匹配。这里“独立数据”是函数空间中的独立 profiles，不是角点上的有限个分量。

### 5.4 一套可计算的具体标记

为了把辛形式真正拉回到自由数据，取一个与 clock 绑定的双仿射标记：
$$
\tau=s_u+s_v,\qquad \kappa_u=\kappa_v=0,\qquad a|_{\mathcal N_u\cup\mathcal N_v}=1.
$$
在 $\mathcal N_u$ 上使用共动角标签，故 $U_u=0$；在 $\mathcal N_v$ 上保留 shift $U_v(s_v,x)$，把它作为标签输运/边界框架数据。两支在 $\mathcal C_0$ 的 shift 取零，torsion 初值满足 $\omega^R|_{\mathcal C}=-\omega^L|_{\mathcal C}$。自由输入取
$$
\mu_{\mathcal C},\quad \theta_u|_{\mathcal C},\quad \theta_v|_{\mathcal C},
\quad \omega^L_{\mathcal C},\quad
\bar q_u(s_u,x),\quad \bar q_v(s_v,x),\quad U_v(s_v,x),
$$
并施加两支在 $\mathcal C_0$ 的公共值匹配。$U_v$ 是标签/边界框架 profile；它在 proper-gauge 商中的冗余单独处理，但在计算 (6.2) 的 pullback 时必须保留。其余量由下列输运问题重建：

1. **面积与剪切**

   令 $k_u=\partial_{s_u}$、$k_v=\partial_{s_v}+U_v^A\partial_A$。标量用 $k_i$ 作用，角度度规用张量 Lie 导数：
   $$
   \theta_i=k_i\ln\mu_i+\partial_AU_i^A,\qquad
   \chi^i_{AB}=\frac12\mathcal L_{k_i}q_{AB},\qquad
   \sigma^i_{AB}=\chi^i_{AB}-\frac12\theta_iq_{AB}.
   $$
   等价地，$\mathcal L_{k_v}q=\partial_{s_v}q+\mathcal L_{U_v}q$，不是 $\partial_{s_v}q+U^A\partial_Aq$。真空 Raychaudhuri 方程为
   $$
   k_i\theta_i
   =-\frac12\theta_i^2-\sigma_i{}^A{}_B\sigma_i{}^B{}_A.
   \tag{5.4}
   $$
   给定 $\mu_{\mathcal C},\theta_i|_{\mathcal C}$、$\bar q_i$ 和 $U_i$，这是正则一阶 ODE；shear 由 $\bar q_i$ 的权重 $-1$ Lie 导数重建。

2. **Torsion**
   $$
   (\mathcal L_{k_i}\omega^i)_A+\theta_i\omega_A^i
   =D_A(\theta_i/2)-D_B\sigma_i{}_A{}^B,
   \tag{5.5}
   $$
   其中 $(\mathcal L_{k_v}\omega)_A=k_v\omega_A+\omega_B\partial_AU_v^B$，$D_A$ 是 cut connection，右端散度是 $D_B\sigma_A{}^B$。初值 $\omega^L_{\mathcal C}$ 已列入自由输入，另一支取负值。

3. **Shift 与横向相容**

   $U_v(s_v,x)$ 是自由标签 profile；其横向导数由 torsion 决定：
   $$
   \partial_{s_u}U_v^A=-2q^{AB}\omega_B^L
   \quad\text{在初面 }a=1\text{ 的坐标中}.
   \tag{5.6}
   $$
   这与 (5.5) 共同保证 $\mathcal N_v$ 的横向 Damour 约束。$\mathcal N_u$ 上 $U_u=0$，相应 torsion 沿 $s_u$ 输运。

线性化必须同时变分输运算子。例如
$$
\delta(\mathcal L_{k_v}q)
=\mathcal L_{k_v}\delta q+\mathcal L_{\delta U_v}q,
\qquad
\delta(\mathcal L_{k_v}\omega)
=\mathcal L_{k_v}\delta\omega+\mathcal L_{\delta U_v}\omega,
$$
其中 $\delta k_v=\delta U_v^A\partial_A$，所以 $\delta k_v$ 只通过 $\mathcal L_{\delta U_v}\omega$ 出现一次；面积密度的变分还包含 $\delta(\partial_AU_v^A)$。权重 $-1$ 的 $\bar q$ 变分另外包含 $-(\partial_A\delta U_v^A)\bar q$。cut connection 也变分，例如
$$
\delta(D_B\sigma_A{}^B)
=D_B\delta\sigma_A{}^B
+\delta\Gamma^B{}_{BC}\sigma_A{}^C
-\delta\Gamma^C{}_{BA}\sigma_C{}^B,
$$
其中 $\delta\sigma_A{}^B$ 已包含升指标的变分。
$$
把这些线性化量代入 (5.4)–(5.6) 解得 $\delta\mu_i,\delta\sigma_i,\delta\omega_i$，再反对称化 $\delta J_i$。$\delta U_v$ 是已知输入，不再独立指定。自由数据上的面贡献为
$$
\begin{aligned}
16\pi G\,\Omega_{\rm init}^{\rm face}
={}&-\sum_i\int d\lambda_i\,d^2x\,
\Big[\delta(2\kappa_i+\theta_i)\wedge\delta\mu_i
-\delta(\mu_i\bar\sigma_i^{AB})\wedge\delta\bar q_{iAB}\\
&\hspace{38mm}+2\delta(\mu_i\omega_A^i)\wedge\delta U_i^A\Big].
\end{aligned}
\tag{5.7}
$$
完整初值形式还必须加上
$$
16\pi G\,\Omega_{\rm init}
=16\pi G\,\Omega_{\rm init}^{\rm face}
+2\int_{\mathcal C_0}\delta\mu\wedge\delta\eta_0
+16\pi G\sum_{i=u,v}\Omega_{\mathcal C_i}^{\rm sh}.
$$
共享角点 sector $\Omega_{\mathcal C_i}^{\rm sh}$ 不能删去。末面 ADM 数据若需要，须另用完整特征发展映射求得，不能把面内输运当作 cap 映射。

## 6. 总辛形式

### 6.1 在末面上计算

取 $\Sigma_f$ 为 Harlow–Wu 积分面。定义 null–spacelike joint angle
$$
\eta_i=\ln(-n\cdot k_i),\qquad i=u,v.
$$
若把共享角点 sector 取为
$\Omega_{\mathcal C_i}^{\rm sh}=(8\pi G)^{-1}\int_{\mathcal C_i}\delta\mu_i\wedge\delta\eta_i$，则得到末面候选代表
$$
\boxed{
\Omega_f^{\rm cand}
=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}
+\frac1{8\pi G}\sum_{i=u,v}
\int_{\mathcal C_i}\delta\mu_i\wedge\delta\eta_i.
}
\tag{6.1}
$$
这一候选不能单独用来定义初值代表；共享角点 sector 的一般形式仍须由完整 joint descent 核定。
这里两个共享角点均使用正面积测度。若在 $\Sigma_f$ 上选用边缘 shift 在变分中保持为零的坐标，并令 $X_i=\ln a_i$，则 $\delta X_i=2\delta\eta_i$，于是
$$
\Omega_f^{\rm cand}
=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}
+\frac1{16\pi G}\sum_{i=u,v}
\int_{\mathcal C_i}\delta\mu_i\wedge\delta X_i.
\tag{6.1'}
$$
$\mathcal C_0$ 不直接出现在末面代表中；它通过初始数据的角点匹配和 proper gauge 进入解空间。

### 6.2 共享角点与初始代表

$\mathcal C_u,\mathcal C_v$ 是初始特征面和末面共有的边界，不能把它们唯一分配给某一侧。Harlow–Wu descent 在两张面上给出同一个角点势：
$$
\theta_{\Sigma}\supset-\int_{\partial\Sigma}C.
$$
因此对共享角点 $\mathcal C_i$，
$$
\theta_i\supset-\int_{\mathcal C_i}C_i,
\qquad
\theta_f\supset-\int_{\mathcal C_i}C_i.
$$
该项在 $\theta_f-\theta_i$ 中相消，但同时贡献给两个预辛形式。记这个共享角点二形式为 $\Omega_{\mathcal C_i}^{\rm sh}$，则结构上
$$
\boxed{
\Omega_f=\Omega_{\rm ADM}
+\sum_{i=u,v}\Omega_{\mathcal C_i}^{\rm sh},
\qquad
\Omega_{\rm init}
=-\sum_{i=u,v}\delta J_i
+\Omega_{\mathcal C_0}
+\sum_{i=u,v}\Omega_{\mathcal C_i}^{\rm sh}.
}
\tag{6.2}
$$
其中
$$
\Omega_{\mathcal C_0}
=\frac1{8\pi G}\int_{\mathcal C_0}\delta\mu\wedge\delta\eta_0,
\qquad
\eta_0=\ln\!\left(-\frac{k_u\cdot k_v}{2}\right).
$$
相同的 $\Omega_{\mathcal C_i}^{\rm sh}$ 必须出现在 (6.1) 与 (6.2) 中；只把它放在末面代表中会破坏 $\Omega_{\rm init}=\Omega_f$。

(6.1) 写出的
$$
\Omega_{\mathcal C_i}^{\rm cand}
=\frac1{8\pi G}\int_{\mathcal C_i}\delta\mu_i\wedge\delta\eta_i
$$
是一个候选极化，不应在未核对共享角点 descent 前直接等同于 $\Omega_{\mathcal C_i}^{\rm sh}$。Rosen 平面波检查表明，当前 $J_i$ 与这一候选项不能组成一致的初值代表；详见 §10 与 [regional-corner-rosen-check.wl](checks/regional-corner-rosen-check.wl)。因此 (6.1) 应视为末面候选代表，而 (6.2) 是包含共享角点 sector 的正确结构。

### 6.3 Null 数据下的 kinematic 扇区

在固定 $\lambda$ 取向、暂时不约化约束和端点的单支 face 上，(4.5) 给出
$$
16\pi G\,J_{\mathcal N}
=\int d\lambda\,d^2x\,
\left[(2\kappa+\theta)\delta\mu
-\mu\bar\sigma^{AB}\delta\bar q_{AB}
+2\mu\omega_A\delta U^A\right].
\tag{6.3}
$$
因而其变分具有三个 Darboux 型扇区：
$$
(\mu,\,2\kappa+\theta),\qquad
(\bar q_{AB},\,-\mu\bar\sigma^{AB}),\qquad
(U^A,\,2\mu\omega_A).
\tag{6.4}
$$
(6.4) 只是 canonical 配对，不能直接读成局域 Poisson brackets。几何上 $\sigma_{AB}$ 含有 $\partial_\lambda q_{AB}$，$\kappa$ 和 $\omega$ 也不是独立 momenta；此外还有端点、角点匹配、spin-2 对称无迹投影和 proper-gauge kernel。若形式上把这些量扩成独立 cotangent 变量，初始取向还会带来 (6.2) 的整体负号。因此本文不把未经约束约化的等 $\lambda$ delta 括号当作物理括号。

## 7. Proper gauge 与 kernel

### 7.1 Proper gauge 的定义

先区分两个对象。$G_{\rm BVP}$ 是保持区域结构的微分同胚群：三张面、三个 corners、取向、null 参数 convention、角点识别和所选 clock/rigging 极化。其无穷小生成元构成李代数 $\mathfrak g_{\rm BVP}$；离散大变换须另定。真正的 gauge 子代数由
$$
\mathfrak g_{\rm gauge}
=\{\xi\in\mathfrak g_{\rm BVP}:\ \iota_{X_\xi}\Omega=0
\ \text{对所有允许切向变分 }\delta\}
\tag{7.1}
$$
定义。在 $\Omega=\delta\Theta$ 约定下，Iyer–Wald 恒等式给出
$$
\Omega(\delta,\mathcal L_\xi g)
=\int_{\partial\Sigma}
\big(\delta Q_\xi-\iota_\xi\Theta+\text{relative terms}\big),
$$
所以 $\iota_{X_\xi}\Omega(\delta)$ 是右边的负号；若 $\xi$ 场依赖，还须减去 $Q_{\delta\xi}$。这里积分是 codimension-2 的 $\partial\Sigma$，不是三维 $\partial M$。

保持边界或极化一般只是必要条件，不自动推出 zero mode。最终辛约化应商完整 $\ker\Omega$；若它大于本群在解空间上的像， presymplectic form 仍有额外退化，不能仅凭 $G_{\rm BVP}$ 的稳定子宣称已得到辛流形。若 $\tau$ 已经作为 bulk gauge fixing 实施，则保持 $\tau$ 可行；若 $\tau$ 只是额外 clock 场，则内部支撑的 $\xi\tau\neq0$ 仍可能是 EH 零方向，必须连同 clock gauge 一起处理。

### 7.2 两类边界变换

必须区分：

- **proper gauge**：保持边界值问题、在解空间上视为同一物理态的变换；
- **charged boundary symmetry**：保持区域但改变边界源或 frame，产生 Noether 荷的变换。

例如共同角微分同胚只在它保持所选边界源/识别且满足 (7.1) 时才是 gauge；延伸到外端点的一般角微分同胚不必是零模式。改变固定边界源的变换不是同一 phase space 的 symmetry；若已知带面积荷，就必须改变边界条件、扩展相空间，或固定 moment map 后再约化，不能任意选择是否商掉。移动角点或末面的 cut-moving 变换不属于固定区域的 $G_{\rm BVP}$，须另建扩展相空间。是否保留有荷相对归一化决定 (6.1)–(6.2) 的面积—框架对是否出现。

## 8. 约化后的 Poisson brackets

### 8.1 约化前的显式括号

在 $\Sigma_f$ 的 ADM 坐标中，未约化括号为
$$
\{\gamma_{ij}(x),\pi^{kl}(y)\}_-
=\delta_{(i}{}^k\delta_j)^l\delta^3(x,y).
\tag{8.1}
$$
若把 (6.1)–(6.2) 的角点变量作为独立扩展变量，则在正面积测度下
$$
\{\mu(x),\eta_i(y)\}_{\mathcal C_i}
=-8\pi G\,\delta^2(x,y),
\qquad
\{\mu(x),\eta_0(y)\}_{\mathcal C_0}
=-8\pi G\,\delta^2(x,y).
\tag{8.2}
$$
在末面边缘 shift 固定为零的 $X_i=\ln a_i$ 坐标中，$\{ \mu,X_i\}_{\mathcal C_i}=-16\pi G\,\delta^2$。一旦 proper gauge 固定相应角度、$X_i$ 或 $\mu$，这些对应对应方向被约束/商掉，不能继续当作物理括号。

### 8.2 一般非线性约化括号

设 $\chi_\alpha=0$ 包括 Hamiltonian/momentum constraints、角点匹配以及所选 gauge conditions，并假设它们已构成第二类集合、约束矩阵在指定函数空间和边界条件下可逆。令
$$
C_{\alpha\beta}=\{\chi_\alpha,\chi_\beta\}_-,
\qquad C^{\alpha\beta}=(C^{-1})^{\alpha\beta}.
$$
则对 gauge-invariant functionals $F,G$，
$$
\boxed{
\{F,G\}_D
=\{F,G\}_-
-\int\{F,\chi_\alpha\}_-
C^{\alpha\beta}
\{\chi_\beta,G\}_-.
}
\tag{8.3}
$$
若仍有第一类约束，则再商掉其 Hamiltonian vector fields。物理括号也可用 Peierls 构造定义，但这需要与边界条件相容的超曲 Green operators；它不是“总辛形式”的另一个名字。边缘括号也不自动保证局域性。

因此，约化后的答案通常不是一组新的局域 $\delta$ 括号，而是：

- 体内约束与空间 gauge 投影后的 Dirac/Peierls bracket；
- 保留下来的边界/edge modes 可能具有的局域括号（须另行核验）；
- 角点匹配造成的非局域关联。

在没有边界、没有 edge modes 的闭合 Cauchy 切片上，GR 甚至没有完全的局域物理括号；本题的三个 corners 可能保留部分边界括号，但必须由 (6.1) 的 kernel 计算决定，不能先验假定。

### 8.3 一个正则层上的具体约化

取 §5.4 的双仿射标记，并假设解层正则、无偶然非微分同胚零模。以下给出条件性构造；它展示固定角度极化需要怎样的时间/空间投影，但不在本文中证明 cap 发展映射像的完整切空间刻画。§8.4 只给出与 Reisenberger 数据的比较，不是已完成的物理约化。分两种极化讨论。

**极化 A：固定 joint angles。** 把 $\eta_0,\eta_u,\eta_v$ 作为固定的边界 frame 数据，即允许变分满足 $\delta\eta_j=0$。此时 (6.1) 的候选角点二形式消失；共享 sector 的一般形式仍须另核，
$$
\Omega_f=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}.
$$
Iyer–Wald 收缩在末切边界上给出
$$
\Omega_f(\delta,\mathcal L_\xi g)
=\int_{\partial\Sigma_f}
\big(\delta Q_\xi-\iota_\xi\Theta+\text{relative terms}\big).
$$
固定 frame 且边界源自由时，ADM 动量约束的边界项正比于 $Y|_{\partial\Sigma_f}$。取支撑在边界附近、但可在任意边界邻域内变化的 $\delta$ 可强制 $Y|_{\partial\Sigma_f}=0$；这不要求 $Y$ 在边界邻域恒等。固定 clock 已排除正常形变，内部正则性进一步使零方向为保持固定 clock 的空间微分同胚。因此在这个极化中
$$
\ker\Omega_f
=\operatorname{Diff}_{\partial}(\Sigma_f)
\quad\text{（加上已实施的 bulk gauge）},
\tag{8.4}
$$
其中 $\operatorname{Diff}_{\partial}$ 由在 $\partial\Sigma_f$ 上取零的空间向量场生成。这里没有遗漏法向零方向：在真空约束面上，内部紧支撑 lapse 的 Hamiltonian 向量 $X_H[N]$ 满足 $\Omega(\delta,X_H[N])=\pm\delta H[N]=0$，但它一般不保持 $C_\tau=0$。保持时间规范的 lapse 必须满足相应的齐次椭圆边值问题；在上述唯一可解的正则层上只有平凡解，因此 $X_H[N]$ 不在所选固定-$\tau$ 切空间中。若上述固定-$\tau$ 切空间刻画成立，商掉 (8.4) 的核后预辛形式下降为辛形式；这一额外刻画本文未单独证明。

为写出物理括号，在 $\Sigma_f$ 上取边界固定的空间 harmonic gauge
$$
G^k=\gamma^{ij}\Gamma^k_{ij}=0.
$$
固定 clock 后不能把未配对的 $H$ 直接放进第二类系统，也不能用一个只消去 $\pi_\lambda$ 的辅助 clock 对冒充引力时间约化。这里使用引力时间规范：把 $\tau[g]$ 视为初始光学数据构造的固定引力泛函，取
$$
C_\tau:=\{\tau,H\}_- -1=0.
$$
它表示在 Hamiltonian 演化下保持 $\tau$ 的规范化；在边界条件固定、Faddeev–Popov 算子可逆的正则层上，$C_\tau=0$ 是关于 lapse 的椭圆边值问题，边界值由固定的光学速率 $k_i\tau$ 给出（在 §5.4 中均为 $1$），并与 $H=0$ 配对。令
$$
\chi=(H,C_\tau,M_i,G^k).
$$
在正则层上它们构成第二类集合。局部自由度检查也一致：每点 ADM 变量 $12$ 个，$H,C_\tau$ 与 $M_i,G^i$ 共 $8$ 个第二类条件，商后剩 $4$ 个相空间分量，即四维 GR 的两个引力偏振。物理括号为
$$
\{F,G\}_{\rm phys}
=\{F,G\}_-
-\int\{F,\chi_\alpha\}_-
(C^{-1})^{\alpha\beta}
\{\chi_\beta,G\}_-,
\qquad
C_{\alpha\beta}=\{\chi_\alpha,\chi_\beta\}_-.
\tag{8.5}
$$
在边界固定 harmonic 坐标、$C_\tau$ 的 lapse 边值问题唯一可解且空间 Faddeev–Popov 算子可逆的函数空间上，这是作用在商空间可观测变分上的具体 Dirac 投影：$C^{-1}$ 由带边界条件的线性方程 $C_{\alpha\beta}v^\beta=w_\alpha$ 求出，因而是约束线性化的非局域逆算子，不是未定义的符号。空间 harmonic 坐标固定空间 gauge，边界取零条件固定 edge 框架。一般不存在保留全部局域 $\gamma,\pi$ 括号的规范，因为空间微分同胚已被商掉。

**极化 B：自由 joint angles 的条件性扩展。** 若不固定 $\eta_j$，则形式上的角点 boost 向量 $X=\partial/\partial\eta_j$ 给出
$$
\iota_X\Omega_j=-\frac1{8\pi G}\delta\mu_j.
$$
只要 $\delta\mu_j$ 允许非零，$X$ 就不是这个二维块的 kernel；面积缩放方向给出 $\iota_{\partial_{\ln\mu}}\Omega_j=(8\pi G)^{-1}\mu_j\delta\eta_j$，也不是 kernel。因此二维扩展块无零方向，其逆给
$$
\{\mu_j(x),\eta_j(y)\}_{\rm ext}=-8\pi G\,\delta^2(x,y).
\tag{8.6}
$$
但 (8.6) 只是扩展变量块，不是本文已构造的物理括号：在 §5.4 的 $a=1$、$\tau=s_u+s_v$ 标记中，$\eta_i=\tfrac12\ln(1/2)$、$\eta_0=\ln(1/2)$ 固定，不能独立变分；一般情况下 $\mu_i$ 又是末面诱导面积，不能脱离面积匹配和完整约束面把它当自由坐标。要保留物理角点对，必须另建可变 frame 的扩展相空间、势和匹配条件，并在匹配后求逆。本文不据此宣称物理角点括号已保留。

### 8.4 附注：Reisenberger 路线（非主线）

> 本节仅保留为文献对照。后续研究不采用 Reisenberger 的端点极化，也不把证明区域 CPS 与其自由零数据括号的等价性作为目标；本节公式不参与主结论。

本节在无焦散、无生成元交叉、两支面积参数均不退化的子域上比较区域数据与 Reisenberger 数据。固定两个末 cut 的面积密度和端点标架；选定共同仿射端长 $T>0$，不沿用 §5.4 的 $a|_{\rm initial}=1$。以下重建两支的仿射标记及初角点归一化，并区分扩展数据括号与尚待验证的区域物理括号。零 expansion 层不在这个坐标域中。

令 $S_0=\mathcal C_0$，末 cuts 对应 $S_L=\mathcal C_u$、$S_R=\mathcal C_v$。从区域解定义
$$
v_A=\sqrt{\rho_A/\rho_0},\qquad
\lambda=-\ln|n_L\cdot n_R|,\qquad
\tau_a=\frac{n_L\cdot\nabla_an_R-n_R\cdot\nabla_an_L}{n_L\cdot n_R},
$$
并以 $s_A^i$ 记录从 $S_0$ 到 $S_A$ 的标签输运，$m_A$ 为 unimodular 角度度规的 Beltrami 坐标。反过来，在 $v_A$ 为合法坐标的正则层上，这些数据唯一重构初始零面；类空 cap 由关系规则 $\tau[g]=T$ 选出。因此映射是发展映射与端点评估的复合，不是额外指定一套 cap 初值。

端点数据满足恒等式
$$
\rho_0\bar v_A^2\,d^2\theta
=s_A^*(\rho_{{\rm end},A}\,d^2y^A).
\tag{8.7a}
$$
所以 $\bar v_A,s_A,\rho_0$ 不能在不检查端点密度时任意独立变化；Reisenberger 的自由数据表述已经包含这一相容性。本文采用其固定端点面积和复 Beltrami 标架的变分类，并在局部 patches 上取紧支撑变分，再用固定 transition functions 和单位分割拼接。闭 cut 无边界的条件是 patches 之间全导数相消；剩余规范是单一的全局 $\operatorname{Diff}(S_0)$，不是各 patch 独立规范。

从 §5.4 的一般 profiles 到本节共动面积参数数据还有一个标签商：在每支内部取支集避开 $\mathcal C_0$ 和末 cut 的角向量场，并沿生成线延拓。它一般改变 $U_v$ 和角度度规分量，却保持光函数、cap、端点映射和三个 cut 的标签；在末面辛形式中其收缩为零。通向共动数据的映射正是先商掉这些内部标签方向。商后剩余的零方向才是 $S_0$ 的共同重标记 (8.7)，不再包含这一内部 kernel。

面积参数与仿射参数的关系必须显式保留。令 $p_A=dv_A/ds_A$，并令
$$
\mathcal S_A{}^B{}_C=\frac12\bar q_A^{BD}\partial_{v_A}\bar q_{A DC}.
$$
由 $\theta_A=2p_A/v_A$ 和 Raychaudhuri 得
$$
\frac{dp_A}{dv_A}
=-\frac{v_Ap_A}{2}\,
\mathcal S_A{}^B{}_C\mathcal S_A{}^C{}_B,
\qquad
T=\int_1^{\bar v_A}\frac{dv_A}{p_A},
\tag{8.7b}
$$
而在 $S_0$ 上
$$
a_0=-k_L\cdot k_R
=|p_L(1)p_R(1)|e^{-\lambda}.
\tag{8.7c}
$$
若不指定 $T$，则 $p_A\mapsto c p_A$、$T\mapsto T/c$、$a_0\mapsto c^2a_0$ 同时保持 (8.7a)–(8.7c)，却使 $\eta_0$ 改变 $2\ln c$。本节固定 $T$ 作为比较各态的仿射标记，并不声称该尺度方向自动是 proper gauge。写
$$
I_A(v)=\frac12\int_1^v w\,
\mathcal S_A{}^B{}_C(w)\mathcal S_A{}^C{}_B(w)\,dw .
$$
则 $p_A(v)=p_A(1)e^{-I_A(v)}$，端长唯一确定
$$
p_A(1)=\frac1T\int_1^{\bar v_A}e^{I_A(w)}\,dw .
$$
无剪切时 $p_A=(\bar v_A-1)/T$。因此 $a_0$ 由 (8.7c) 给出，不再另设 $a_0=1$；初角点变分为
$$
\delta\eta_0
=\delta\ln|p_L(1)|+\delta\ln|p_R(1)|-\delta\lambda,
$$
$$
T\,\delta p_A(1)
=e^{I_A(\bar v_A)}\delta\bar v_A
+\int_1^{\bar v_A}e^{I_A(w)}\,\delta_w I_A(w)\,dw .
$$

用 $\ell\in[0,T]$ 记仿射参数，避免与端点映射 $s_A$ 混淆。沿同一生成元，
$$
\ell=\int_1^{v_A(\ell)}\frac{dw}{p_A(w)},
$$
故固定 $\ell$ 的变分满足
$$
0=\frac{\delta_\ell v_A}{p_A(v_A)}
-\int_1^{v_A}\frac{\delta_w p_A(w)}{p_A(w)^2}\,dw .
$$
对已拉回同一共动角标签的函数或张量分量，
$$
\delta_\ell F=\delta_vF+(\partial_vF)\delta_\ell v_A.
$$
由 $\rho_A=\rho_0v_A^2$，
$$
\delta_v\ln\rho_A=\delta\ln\rho_0,\qquad
\delta_\ell\ln\rho_A
=\delta\ln\rho_0+\frac{2}{v_A}\delta_\ell v_A.
\tag{8.7d}
$$
初端 $\delta_\ell v_A(0)=0$，所以 $\delta_\ell\ln\rho_A(0)=\delta\ln\rho_0$；末端 $\delta_\ell v_A(T)=\delta\bar v_A$，与 (8.7a) 的变分一致。若目标角坐标中的生成元流为 $\Phi_A^i(v,\theta)$，则
$$
s_A^i(\theta)=\Phi_A^i(\bar v_A(\theta),\theta),\qquad
\delta s_A^i=(\delta_v\Phi_A^i)|_{\bar v_A}
+(\partial_v\Phi_A^i)|_{\bar v_A}\,\delta\bar v_A .
$$
这里沿支求导的是流 $\Phi_A$，不是只定义在端点的 $s_A$。

这些恒等式也足以完成二形式的拉回。把 (5.7) 写到固定 $v_A$ 的面积坐标中，体内 spin-0 项满足
$$
\delta_v\mu_A=v_A^2\delta\rho_0,\qquad
\delta_v\theta_A=\frac{2}{v_A}\delta_vp_A,
$$
所以
$$
-\int_{\mathcal N_A}\delta\theta_A\wedge\delta\mu_A
=-2\int_1^{\bar v_A}v_A\,\delta_vp_A\wedge\delta\rho_0\,dv_A.
\tag{8.7e}
$$
由 $p_A=p_A(1)e^{-I_A}$，
$$
\delta_vp_A=\frac{p_A}{p_A(1)}\delta p_A(1)-p_A\delta_vI_A.
$$
第一项是各支共同的初始仿射尺度；在两支之和中，它恰好抵消初角点项
$$
2\delta\mu\wedge\delta\eta_0
=2\delta\mu\wedge
\big(\delta\ln|p_L(1)|+\delta\ln|p_R(1)|-\delta\lambda\big)
$$
的前两项，留下 $2\delta\lambda\wedge\delta\mu$。第二项满足 $\delta I_A$ 只依赖 $\bar q_A$ 的变分，并且
$$
\sigma_A{}^A{}_B=p_A\mathcal S_A{}^A{}_B,
$$
故 (8.7e) 的第二项正是 (5.7) 的 unimodular spin-2 项，不再产生新的标量配对。

移动上限 $\bar v_A$ 的项与流映射变分 (8.7d) 合并，使用
$$
\tilde\tau_R\,dy_R=\rho_0(d\lambda-\tau),\qquad
\tilde\tau_L\,dy_L=\rho_0(d\lambda+\tau)
$$
恰好给 Reisenberger (6) 的两个 $\delta\tilde\tau_A\wedge\delta s_A$ 项。端点共形条件使其余全导数在闭 cut 上消失。因此在 (8.7a)、(8.7b)、(8.7d) 和固定端点标架所定义的切空间上，
$$
\boxed{\Omega_{\rm init}\ \longrightarrow\ \Omega_{\rm Reisenberger}.}
\tag{8.7f}
$$
这把 (5.7) 的每一项分配到面积—$\lambda$、spin-2、端点向量和初角点项；差项应由上述端点条件或闭 cut 全导数消去。该拉回仍是待完成的核对目标，本文不把它当作已证明的二形式相等。

为陈述文献括号，把两支角点动量拉回 $S_0$（下式的 $dy_A^i$ 表示 $ds_A^i$）：
$$
\tilde\tau_R^i\,dy_R^i=\rho_0(d\lambda-\tau),
\qquad
\tilde\tau_L^i\,dy_L^i=\rho_0(d\lambda+\tau).
$$
其共同角微分同胚 kernel 由
$$
\tilde\tau_R^i\partial_as_R^i+\tilde\tau_L^m\partial_as_L^m
=2\rho_0\partial_a\lambda
\tag{8.7}
$$
生成。必须区分扩展自由数据括号与商空间括号：

- 在扩展数据上，Reisenberger 给出
  $$
  \{\rho_0(\theta_1),\lambda(\theta_2)\}_\bullet
  =8\pi G\,\delta^2(\theta_2-\theta_1),
  $$
  $$
  \{s_A^i(\theta_1),\tilde\tau_{Bj}(\theta_2)\}_\bullet
  =16\pi G\,\delta_{AB}\delta^i{}_j\delta^2(\theta_2-\theta_1).
  \tag{8.8}
  $$
- 固定 $\theta=y_L$ 后，$s_L^i(\theta)=\theta^i$ 是固定函数，故它与任何量的 Dirac 括号为零；因此 (8.8) 的第二行不能原样称为物理括号。
- 第一行可用于计算两个共同重标记不变泛函的扩展括号。令 $f$ 是固定左端点 $S_L$ 上的实函数，$\nu_g$ 是 $S_L$ 上的固定实测试密度，定义
  $$
  \rho_0[f]=\int_{S_0}d^2\theta\,f(s_L(\theta))\rho_0(\theta),
  \qquad
  \lambda[g]=\int_{S_L}(\lambda\circ s_L^{-1})\,\nu_g
  =\int_{S_0}\lambda(\theta)\,s_L^*\nu_g(\theta).
  $$
  $\rho_0[f]$ 是密度与标量的不变配对；$\lambda[g]$ 直接在固定端点 $S_L$ 上积分，因而不依赖共同重标记。$s_L$ 与 $\rho_0,\lambda$ 在扩展括号中交换，故
  $$
  \boxed{\{\rho_0[f],\lambda[g]\}_{\bullet}
  =8\pi G\int_{S_L}f\,\nu_g.}
  \tag{8.8a}
  $$
  在固定 $s_L=\mathrm{id}$ 的截面上，若 $\nu_g=g\,d^2\theta$，这就是 $8\pi G\int fg\,d^2\theta$。规范不变性可直接检查：若共同重标记为 $Y$，则 $\delta\rho_0=D_A(\rho_0Y^A)$、$\delta(f\circ s_L)=Y(f)\circ s_L$，所以
  $$
  \delta\int f(s_L)\rho_0
  =\int \big[Y(f)\rho_0+fD_A(\rho_0Y^A)\big]
  =\int D_A(f\rho_0Y^A)=0.
  $$
  第二个泛函按定义在固定 $S_L$ 上积分，也不变。这个论证证明 (8.8a) 的值与代表无关；它没有构造区域上的 Hamilton 向量。

  切向性可在 $s_L=\mathrm{id}$ 截面上具体检验。按 $X_F(h)=\{h,F\}$ 的约定，若区域括号给出 (8.8a)，则对任意 $f,\nu_g$ 必须有
  $$
  X_{\lambda[g]}(\rho_0\,d^2\theta)=8\pi G\,\nu_g,\qquad
  X_{\rho_0[f]}\lambda=-8\pi G\,f,\qquad Xs_L=0.
  $$
  由 (8.7a)，固定左末端密度要求
  $$
  2X_{\lambda[g]}\ln\bar v_L=-X_{\lambda[g]}\ln\rho_0.
  $$
  因而只改变 $\rho_0$、固定 $\bar v_L$ 的向量不是所需切向量。对每个候选 $X$，右支也须满足 (8.7a) 的线性化，两支都须有 $XT=0$，$Xp_A(1)$ 必须取端长积分给出的值，并保持端点共形条件。最后须对每个允许变分验证
  $$
  \Omega_{\rm init}(\delta,X_F)=\delta F,
  \qquad F=\lambda[g]\ \text{或}\ \rho_0[f].
  $$
  上述必要条件未确定 $X_F$ 在剪切、角点动量和右端点映射方向上的作用，也不足以检验该配对。故 (8.8a) 是已算出的扩展括号和候选区域括号，不是本文已证明的物理括号。
- 一般的商空间可观测量须沿 (8.7) 轨道不变，例如相对端点映射 $s_R\circ s_L^{-1}$ 和输运到固定端点标签的面积密度。其括号由 (8.8)、Reisenberger (11)–(14) 的角点括号及 Dirac 投影求出；本文不把裸 $s_L$ 当作物理坐标。内部标签方向已识别为一类零方向，但区域二形式与该文献数据空间的等价尚未证明，因此不能把文献的非退化性直接移用于本区域。

Beltrami 括号 (8.9) 在 Reisenberger 的复化变分类 $\mathcal C$ 中成立：
$$
\begin{aligned}
\{m(1),\bar m(2)\}_\bullet
={}&\frac{4\pi G}{\rho_0}\delta^2(\theta_2-\theta_1)H_{12}
\left[\frac{1-m\bar m}{v_A}\right]_1
\left[\frac{1-m\bar m}{v_A}\right]_2\\
&\times\exp\int_1^2
\frac{\bar m\,dm-m\,d\bar m}{1-m\bar m}.
\end{aligned}
\tag{8.9}
$$
这里允许 $\delta m$ 与 $\delta\bar m$ 按 Reisenberger 的端点规则独立变化；$\bar m$ 不必是 $m$ 的逐点复共轭。$H_{12}$ 是有向核，因此不能把 (8.9) 直接断言为任意实端点数据的实 Poisson 张量。对实且规范不变的内部支撑可观测量，Reisenberger 证明括号与 Hilbert action 的 Peierls bracket 一致并保持实性；本文只在该可观测类上使用它。

因此，本文有两层强度不同的结论：

- 一般区域极化：(3.2)、(4.4)–(4.8) 给出作用量与面源；(6.1) 是末面候选代表，(6.2) 给出必须同时包含共享角点 sector 的结构；
- 面积参数正则子域：(8.7a)–(8.7d) 给出端点相容性、固定仿射端长的重建和换参变分；(8.8a) 给出共同重标记不变的扩展括号。区域二形式与文献二形式的拉回比较、全核以及端点泛函的 Hamilton 向量尚未证出。

## 9. 作用量与极化 ambiguity

本题有几个必须写明的选择：

1. **Null boundary term**：$\kappa$ 与 $\kappa+\theta$ 的代表相差端点面积项 (3.2)；face flux 相同，corner potential 不同。
2. **Null–null joint**：JSSS 的 $\ln|k_u\cdot k_v|$ 与 LMPS 的 $\ln|k_u\cdot k_v|/2$ 相差常数乘面积；若面积可变，作用量值不同，但辛形式不变。
3. **Joint 泛函**：加入一个固定的角点泛函 $\int c[g]\mu$ 只把 $\theta$ 改变一个场空间精确形式 $dA$，不改变 $\Omega$。要改变辛结构，必须改变允许变分/边界条件，或引入独立的边缘变量及其非精确 symplectic potential。本文取可加和规则 $c_0=0$。
4. **Final slice**：固定 $\tau$ 是边界值问题的一部分；不固定 $\tau$ 就必须把终面 embedding 模 proper gauge 的关系数据加入。
5. **Boundary frame**：固定 null generator 与允许其有荷 rescaling 是不同理论极化；前者可能消去面积—框架对，后者保留它。

## 10. 可区分的检验

1. **平直环面 moduli 族**：取
   $$
   ds^2=-2a\,du\,dv+b^2(dx^2+dy^2),\qquad \tau=u+v,
   $$
   $a,b>0$ 为常数态参数，三个 cut 面积相同。则 $\eta_0=\ln(a/2)=2\eta_i$，由共享角点结构
   $$
   \Omega=\frac1{8\pi G}\delta A\wedge\delta\ln a\neq0.
   $$
   所以“平直背景必有 $\Omega=0$”只适用于固定全部 moduli 的子族，不是完整相空间。球对称 Minkowski 族
   $ds^2=-2a\,du\,dv+[R+c(u-v)]^2d\Omega_2^2$ 也给出非零角点对。
2. **Rosen 反例**：取
   $$
   ds^2=-2du\,dv+(b+cv)^2(dx^2+dy^2),\qquad u+v\le T.
   $$
   末面 $K_{ij}=0$，且 $\eta_0,\eta_u,\eta_v$ 不随 $b,c$ 变化，所以末面候选形式 $\Omega_f^{\rm cand}=0$。但按 (4.5)，
   $$
   16\pi G J_v=4cT\,\delta b+2cT^2\,\delta c,
   \qquad
   16\pi G\,\delta J_v=-4T\,\delta b\wedge\delta c,
   $$
   旧的初值代表会给出非零 $-\delta J_v$。这说明共享角点 sector 不能删去，且当前 $J_i$/端点记账也需重算。完整输出见 [regional-corner-rosen-check.wl](checks/regional-corner-rosen-check.wl)。
3. **Minkowski + TT**：检验 spin-2 项 $-\mu\bar\sigma^{AB}\delta\bar q_{AB}$ 在一般非线性记号下回到线性引力波通量。
4. **非零 twist**：平直时空中非平直类空角面可产生 $d\omega\neq0$；检验一般 shift 项 $2\omega_A\delta U^A$ 不可删。
5. **角标签重标记**：$X=(1+\lambda)x$ 型变换必须同时改变 $\mu$ 和 $U^A$，使 $\theta=\mu^{-1}(\partial_\lambda\mu+\partial_A(\mu U^A))$ 不变。
6. **Final time function**：固定 $\tau=u+v$ 与不固定 $\tau$ 的解空间不同；用平直环面上的终面隆起例检验不能把固定嵌入当作自动规范。

## 11. 当前结论与未解决之处

**已经得到：**

- 三面三 corners 的完整作用量 (3.2)，包括各边界与 joint 的取向和归一化；
- Harlow–Wu 边界势 $C_i=(16\pi G)^{-1}\mu_i\delta\ln a_i$ 和 null face source (4.5)；
- 末面候选形式 (6.1)、共享角点结构 (6.2)，以及 Rosen 反例对旧初值代表的否定；
- 一般非线性解数据的函数空间参数化 (5.3)；
- proper-gauge/full-kernel 区分，以及正则层上固定 joint-angle 极化的候选 kernel (8.4) 和引力时间规范投影 (8.5)；
- 附注 §8.4 保留 Reisenberger 面积参数数据的换参公式；该路线不纳入主线，也不要求证明等价性；
- 自由 joint-angle 的二维扩展块 bracket (8.6)，但明确它尚未成为物理相空间结论。

**仍需具体计算：**

- 从完整 joint descent 计算共享角点 sector $\Omega_{\mathcal C_u}^{\rm sh},\Omega_{\mathcal C_v}^{\rm sh}$，并重算面端点项；
- 在当前固定末端极化上比较修正后的区域二形式与 Reisenberger 二形式，刻画区域全核；
- 检验 (8.8a) 的两个端点泛函是否具有满足区域配对式的切向 Hamilton 向量；
- 证明 (8.4)–(8.5) 所需的固定-$\tau$ cap 发展映射像和切空间刻画。

因此，本区域已得到完整作用量、特征初值重建和共享角点的正确结构；Rosen 反例说明旧的初值预辛形式不完整。下一步是重算共享角点与面端点的共同 descent，再完成区域预辛形式的求逆，而不是提前量子化。

## 参考文献

- D. Harlow and J.-q. Wu, [*Covariant Phase Space with Boundaries*](https://arxiv.org/abs/1906.08616v4).
- M. Mars and G. Sánchez-Pérez, [*Double Null Data and the Characteristic Problem in General Relativity*](https://arxiv.org/abs/2205.15267v2).
- M. Mars and G. Sánchez-Pérez, [*Covariant Definition of Double Null Data and Geometric Uniqueness of the Characteristic Initial Value Problem*](https://arxiv.org/abs/2301.02722v2).
- J. Lehner, R. C. Myers, E. Poisson and R. D. Sorkin, [*Gravitational Action with Null Boundaries*](https://arxiv.org/abs/1609.00207).
- J. Jubb, J. Samuel, S. Sorkin and S. Surya, [*Boundary and Corner Terms in the Action for General Relativity*](https://arxiv.org/abs/1612.00149v2).
- L. Ciambelli, L. Freidel and R. G. Leigh, [*Null Raychaudhuri: Canonical Structure and the Dressing Time*](https://arxiv.org/abs/2309.03932v3).
- M. P. Reisenberger, [*The Symplectic 2-form for Gravity in terms of Free Null Initial Data*](https://arxiv.org/abs/1211.3880v1).
- M. P. Reisenberger, [*The Poisson Bracket on Free Null Initial Data for Gravity*](https://arxiv.org/abs/0712.2541v4).

详细证据与核验见 [regional-verification.md](regional-verification.md)。
