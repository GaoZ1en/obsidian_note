# 三面三角经典 CPS：核验记录

本文件记录 [regional-cps.md](regional-cps.md) 的独立复算、文献证据和适用限制。所有符号以主笔记为准：四维、号差 $(-+++)$、$16\pi G$ 归一化、未来零生成元、未来末面单位法向。

## 1. 作用量与变分

### 1.1 独立逐分量变分

两个独立子代理分别从 Einstein–Hilbert 体势和四维坐标变分出发，对含非对角 $q_{AB}$、shift、角向 lapse 和可变 metric jet 的度规计算零面拉回。得到一致的 face potential：
$$
16\pi G\,(\Theta_i+\delta\ell_i)
=d(\mu_i\delta X_i)+\text{angular exact}
+\mu_i d\lambda_i d^2x
\left[\big((\kappa_i+\theta_i)q^{AB}-B^{AB}\big)\delta q_{AB}
+2\omega_A^i\delta U_i^A\right],
\tag{V1}
$$
其中 $X_i=\ln a_i$、$B_{AB}=\tfrac12\mathcal L_{k_i}q_{AB}$。闭 cuts 上角向 exact 项积分为零。

**Verified:** 一般双 shift、非对角 $q_{AB}$、随角度变 $a$ 和可变 $\delta U,\delta V$ 的多项式 metric jet，Mathematica 用 $4\times4$ Christoffel 与 $\nabla h$ 计算的残差为 0。

### 1.2 完整区域作用量

主笔记 (3.1) 的 Dirichlet/可加和代表为
$$
\begin{aligned}
16\pi G S_D={}&\int_M R\epsilon-2\int_{\Sigma_f}K\,dV_\Sigma
+2\sum_i\int_{\mathcal N_i}\kappa_i\mu_i d\lambda_i\\
&+2\int_{\mathcal C_0}\mu\ln(-k_u\cdot k_v/2)
-2\sum_i\int_{\mathcal C_i}\mu\ln(-n\cdot k_i).
\end{aligned}
\tag{V2}
$$
改进代表 (3.2) 保持相同的 joint 对数，只加入 $2\sum_i\int\theta_i\mu_i d\lambda_i=2\sum_i[\mu_i]_{\mathcal C_0}^{\mathcal C_i}$。

**Verified:** 两代表的面通量相同；差别仅为端点面积泛函。主笔记 (3.2) 保持与 (3.1) 相同的 joint 对数，只加入 $2\sum_i\int\theta_i\mu_i\,d\lambda_i$，因而
$$
16\pi G(S_C-S_D)=2(A_u+A_v-2A_0),
$$
与 (V3) 一致。

### 1.3 Minkowski 紧区域检查

取平直 Minkowski
$$
ds^2=-dt^2+dr^2+r^2d\Omega^2,
\qquad 0\le t\le T<R,\qquad R-t\le r\le R+t.
$$
初始零面为 $t=r-R$ 与 $t=R-r$，末面 $t=T$。则
$$
R=K=\kappa_\pm=0,\qquad
-n\cdot k_\pm=1,\qquad
-k_+\cdot k_-/2=1.
$$
面积
$$
A_0=4\pi R^2,\qquad A_\pm=4\pi(R\pm T)^2.
$$
所以 $S_\kappa=0$，而
$$
S_{\kappa+\theta}-S_\kappa
=\frac{A_++A_--2A_0}{8\pi G}
=\frac{T^2}{G}.
\tag{V3}
$$
这精确检验了 $\kappa$ 与 $\kappa+\theta$ 代表的端点面积差。

面积换参的链式法则另用球形 Minkowski 段检查。固定仿射区间 $t\in[0,1]$，令
$$
r(t)=(1-t)R+tR_{\rm end}.
$$
去掉单位球面积密度后，$\rho(t)=r(t)^2$，所以
$$
\partial_R\rho(t)=2(1-t)r(t),\qquad
\partial_R\rho(0)=2R,\qquad
\partial_R\rho(1)=0.
$$
这与 (8.7d) 一致：初端 $\delta_s\ln\rho=\delta_s\ln\rho_0$，末端变分为零；不会出现把初端误写为零的符号错误。

另一个必须保留的平直检查是 moduli 族
$$
ds^2=-2a\,du\,dv+b^2(dx^2+dy^2),\qquad \tau=u+v,
$$
$a,b>0$ 为常数态参数。三个 cut 面积同为 $A$，$\eta_0=\ln(a/2)=2\eta_i$，故
$$
\Omega=\frac1{8\pi G}\delta A\wedge\delta\ln a\neq0.
$$
因此固定平直背景的子族上 $\Omega=0$，不能推广成完整平直 moduli 相空间为零。

对 null face 符号，另取内向坐标 $r_0\ge0$，令 $h_{\lambda\lambda}=r_0w(\lambda,x)$，$w$ 在 cuts 附近紧支撑，所有 pullback 变分为零。直接变分给
$$
\delta(16\pi G S_{\rm EH})=-\int \frac{w}{a}\mu\,d\lambda\,d^2x,
\qquad
\delta(16\pi G S_N)=+\int \frac{w}{a}\mu\,d\lambda\,d^2x.
\tag{V4}
$$
两项相消，不依赖图形取向猜测。

## 2. Harlow–Wu 角点势与末面辛形式

### 2.1 角点势

在 null face 上，令 $\nu_i=\rho_i d\lambda_i\wedge d^2x$、$\mu_i=\iota_{k_i}\nu_i$ 为水平面积二形式，则
$$
16\pi G C_i^{\rm full}
=\iota_{(\delta X_i k_i+V_i)}\nu_i
=\delta X_i\mu_i-d\lambda_i\wedge\iota_{V_i}\mu_i,
\qquad V_i=\delta U_i.
$$
在 $\lambda_i=\text{constant}$ 的 cut 上拉回为
$$
C_i|_{\rm cut}=\frac1{16\pi G}\mu_i\delta X_i,
$$
其中 cut 上的 $\mu_i$ 是正面积密度。
在末面上
$$
C_\Sigma=\frac1{16\pi G}\mu\,s^a n^b\delta g_{ab}.
$$
在 null–spacelike corner 上，令 $\eta_i=\ln(-n\cdot k_i)$，有局部恒等式
$$
\mu_i\delta X_i+16\pi G\,C_\Sigma=2\mu_i\delta\eta_i.
\tag{V5}
$$
joint 变分含有 $2\eta\,\delta\mu$ 项，必须保留在 closed-region 变分 (4.8) 中；它的外微分给出角点辛项。null face 端点与末面 GHY 势另外提供 $\mu\,\delta\eta$ 型项。常数 $c_0,c_i$ 乘面积的 joint 泛函只增加 $2c_0\delta\mu-2\sum_i c_i\delta\mu_i$，可加和规范取 $c_0=c_i=0$。

### 2.2 末面 $\Omega$ 的符号

采用正面积测度和 $\delta\theta=\Omega$，末面候选代表为
$$
\boxed{
\Omega_f^{\rm cand}=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}
+\frac1{8\pi G}\sum_i\int_{\mathcal C_i}\delta\mu_i\wedge\delta\eta_i.
}
\tag{V6}
$$
若末面坐标的物理变分保持边缘 shift 为零，则 $\delta X_i=2\delta\eta_i$，
$$
\Omega_f^{\rm cand}=\int_{\Sigma_f}\delta\pi^{ij}\wedge\delta\gamma_{ij}
+\frac1{16\pi G}\sum_i\int_{\mathcal C_i}\delta\mu_i\wedge\delta X_i.
\tag{V7}
$$
共享角点 sector 必须同时进入初末两代表。记其为 $\Omega_{\mathcal C_i}^{\rm sh}$，则
$$
\Omega_f=\Omega_{\rm ADM}+\sum_i\Omega_{\mathcal C_i}^{\rm sh},
$$
$$
\Omega_{\rm init}
=-\sum_i\delta J_i
+\frac1{8\pi G}\int_{\mathcal C_0}\delta\mu\wedge\delta\eta_0
+\sum_i\Omega_{\mathcal C_i}^{\rm sh},
\qquad
\eta_0=\ln(-k_u\cdot k_v/2).
\tag{V8}
$$
(V6) 是一种候选极化，不自动等于 (V8) 所需的共享 sector。裸 EH 在使用不同零面端点取向时会出现相反的端点项；必须同时移动 $C_i$，不能只取裸端点。

### 2.3 类空末面的 ADM 检查

在
$$
ds^2=-M^2dT^2+h_{ij}(dx^i+s^i dT)(dx^j+s^j dT)
$$
中，未来末面的 EH 势为
$$
16\pi G\,\Theta^{\rm EH}_\Sigma
=\left[\delta(2\sqrt h K)
+\sqrt h(K^{ij}-Kh^{ij})\delta h_{ij}
+\partial_i\left(\frac{\sqrt h\,\delta s^i}{M}\right)\right]d^3x.
$$
因此
$$
\Omega_\Sigma
=\int\delta\pi^{ij}\wedge\delta h_{ij}
+\frac1{16\pi G}\delta\int_{\partial\Sigma}
\sqrt\gamma\,m_i\frac{\delta s^i}{M}.
\tag{V9}
$$
(V9) 是裸 EH 的 $\Omega_\Sigma$。Harlow–Wu 末面形式还要加上
$$
\frac1{16\pi G}\sum_i\delta\int_{\mathcal C_i}\mu_i\delta X_i,
$$
在边缘 shift 的物理变分保持为零时得到 (V7)。一般情况下还须并入共享角点 sector 的 descent；不能仅凭 (V9) 宣称与 (V6) 等价。GHY 的精确项本身不改变 $\Omega$。

### 2.4 Rosen 反例：共享角点不能删去

取 Rosen 真空族
$$
ds^2=-2du\,dv+(b+cv)^2(dx^2+dy^2),\qquad u+v\le T,
$$
只变 $b,c$。末面 $v=T-u$ 的诱导度规为
$$
\gamma=\operatorname{diag}\big(2,(b+c(T-u))^2,(b+c(T-u))^2\big),
$$
直接计算得 $K_{ij}=0$，故 ADM 动量 $\pi^{ij}=0$。三个角点
$$
\eta_0=\ln(1/2),\qquad \eta_u=\eta_v=-\frac12\ln2
$$
均不随 $b,c$ 变化，因此末面候选形式 (V6) 给 $\Omega_f^{\rm cand}=0$。

但按 (4.5)，
$$
16\pi G J_v
=\int_0^T4c\,\delta r\,dv
=4cT\,\delta b+2cT^2\,\delta c,
$$
$$
16\pi G\,\delta J_v=-4T\,\delta b\wedge\delta c.
$$
旧的初值代表 (V8) 若不含共享角点 sector，就会给出非零 $-\delta J_v$，与末面结果矛盾。另一方面，直接作用量为
$$
16\pi G S_C=cT(2b+cT)V(2+\ln2),
$$
其二次变分为零，支持末面结果。

因此结论是：$\mathcal C_u,\mathcal C_v$ 必须作为共享角点 sector 同时进入初末两代表；当前 $J_i$ 与端点项的具体记账也需重算。脚本 [regional-corner-rosen-check.wl](checks/regional-corner-rosen-check.wl) 已运行，关键输出为
```text
Final-cap extrinsic curvature = {0, 0, 0}
delta eta_0 = delta eta_u = delta eta_v = 0
16 Pi G J_v = 2*c*T*(2*db + dc*T)
16 Pi G delta J_v (delta_b wedge delta_c coefficient) = -4*T
16 Pi G Omega_init coefficient = 4*T
16 Pi G Omega_f coefficient = 0
```

## 3. 一般 null 数据与坐标检查

### 3.1 Expansion 的一般定义

对 $L=\partial_\lambda+s^A\partial_A$，
$$
\theta=\frac{\partial_\lambda\mu+\partial_A(\mu s^A)}{\mu}.
$$
变分为
$$
\delta\theta=L(\delta\ln\mu)+\mu^{-1}\partial_A(\mu\,\delta s^A).
$$
取平直横向度规 $q_{AB}=\delta_{AB}$、$\mu=1$ 和旋转 generator
$$
L=\partial_\lambda-y\partial_x+x\partial_y,
$$
其散度为零且 $\mathcal L_s\delta_{AB}=0$，故 $\theta=\sigma=0$。这检查了一般水平项。

### 3.2 一般 shift 与 torsion

在
$$
ds^2=-2a\,du\,dv+q_{AB}(dx^A-U^A dv)(dx^B-U^B dv)
$$
中，$L=\partial_v+U^A\partial_A$、$R=\partial_u$，且
$$
\omega_A^L=\frac{\partial_Aa-q_{AB}[R,L]^B}{2a},
\qquad
\omega_A^R=\frac{\partial_Aa+q_{AB}[R,L]^B}{2a}.
$$
两者之和为 $\partial_A\ln a$。非零 $d\omega$ 一般不能通过同时消去两支 shift 消除。

### 3.3 独立分量复算

对一般 null face，独立子代理用 Levi-Civita 联络验证了
$$
\operatorname{Ric}(k,A)=0
\quad\Longleftrightarrow\quad
(\mathcal L_k+\theta)\omega_A
=D_A(\kappa+\theta/2)-D_B\sigma_A{}^B
$$
（在 $[k,e_A]=0$ 的叶坐标和 $k$ 归一化下）。另一项横向约束为
$$
k\theta_l+(\theta+\kappa)\theta_l
=-\frac12R[q]+D_A\omega^A+\omega_A\omega^A,
$$
其中 $\theta_l$ 是另一支法向的 expansion。其 trace-free 部分另有完整输运方程，不能只保留迹。

## 4. 末面嵌入与 proper gauge

固定抽象流形上的 $\Sigma_f$ 不等于固定每个发展中的几何终面。反例：平直环面
$$
ds^2=-2du\,dv+dx^2+dy^2,
$$
初始 $u=v=0$，终面 $u+v=T$。一个在初面邻域为恒等、在终面附近沿法向微小隆起、两端为恒等的微分同胚流保持初始数据和两端 cuts，但可改变终面的 $K_{ij}$。若 proper gauge 要求保持固定 $\Sigma_f$，这两个发展一般不等价。

因此主笔记要求固定时间函数 $\tau$，并取 $\Sigma_f=\tau^{-1}(T)$。$\tau$ 是边界值问题的一部分，不是新的 Einstein 初值数据。若终面点标记也固定，还须保留从 $\mathcal C_0$ 到 $\mathcal C_i$ 的生成元输运映射。

## 5. 文献证据

### Harlow–Wu

- [arXiv:1906.08616v4](https://arxiv.org/abs/1906.08616v4)，PDF pp. 12–17：边界变分、$C$ 项、$\omega=\delta(\Theta-dC)$；pp. 28–30：Einstein–GHY 的体势、边界变分和角点 $C$。
- 该文不直接处理 null spatial boundary；本文的 null 扩展另取 LMPS/JSSS/CFL。

### Lehner–Myers–Poisson–Sorkin

- [Published PRD 94, 084046 (2016)](https://doi.org/10.1103/PhysRevD.94.084046)，[期刊 PDF](https://the-center-of-gravity.com/documents/136/Lehner-Myers-Poisson-Sorkin_Gravitational-action-with-null-boundaries.pdf)，pp. 084046-34–35，Appendix C (C1),(C5)：已核对 published 符号；arXiv v1 的 C1 印刷符号与 journal 不同，正文以 published 为准。
- 主推导：null boundary $\kappa$ 项、null–spacelike 与 null–null joint 对数、可加和规则。

### Jubb–Samuel–Sorkin–Surya

- [arXiv:1612.00149v2](https://arxiv.org/abs/1612.00149v2)，PDF/正文 p. 14 (66)–(70)、p. 16 (76)：固定边界 pullback metric 的局部 corner 推导；null–null 对数无 $1/2$。
- 与 LMPS 的差别是常数乘面积。固定角点泛函 $\int c[g]\mu$ 只改变场空间精确势，不改变 $\Omega$；改变辛结构需要改变边界条件或引入独立边缘变量。

### Ciambelli–Freidel–Leigh

- [arXiv:2309.03932v3](https://arxiv.org/abs/2309.03932v3)，PDF pp. 12–16，式 (60)–(73)：EH 与 Carrollian 势的关系、$\ell_{\mathcal N}=\epsilon_{\mathcal N}(\kappa+\theta)/(8\pi G)$、corner Lagrangian 和总辛形式。
- 其取向与本文过去初始面相反；本文使用直接变分固定符号。

### Mars–Sánchez-Pérez

- [2205.15267v2](https://arxiv.org/abs/2205.15267v2)，Def. 7.5、Thm 7.15：double-null data、角点匹配和真空约束。
- [2301.02722v2](https://arxiv.org/abs/2301.02722v2)，Def. 4.6、Thm 4.17、Thm 5.5：covariant double-null data 与几何唯一性。

### Reisenberger

- [1211.3880v1](https://arxiv.org/abs/1211.3880v1)，p. 38 式 (117)：自由零数据的 symplectic 2-form，含角度—剪切混合项和端点项。
- [0712.2541v4](https://arxiv.org/abs/0712.2541v4)，PDF pp. 2–4，式 (5)–(25)：自由零数据辛形式、$\operatorname{Diff}(S_0)$ kernel、(8) 的角点约束、(9)–(10) 的标量/向量括号，以及 (16) 的非线性 Beltrami 括号。式 (16) 使用文中的复化变分类和端点条件，不是任意实端点数据的实 Poisson 张量。**附注：** 主笔记 §8.4 仅保留此路线作对照，不纳入研究主线，也不要求证明等价性。

### 真正的三面三角例子

- Alishahiha et al., [*Black hole subregion action and complexity*](https://doi.org/10.1103/PhysRevD.99.126016)，期刊版 Fig. 1 右图、§II.B (2.17)–(2.21)：两零面与一类空面、三个 joints 的完整作用量。是对称、在壳 AdS 黑膜算例；两个 mixed joints 在大 $r_{\rm Max}$ 极限贡献消失，不是一般情形。

## 6. 本会话机器核验

脚本：[checks/regional-geometry.wl](checks/regional-geometry.wl)。

运行命令：
```bash
wolframscript -file 'Drafts/double-null gravity/checks/regional-geometry.wl'
```
输出：
```text
g^{uu} = 0
g^{vv} = 0
inverse residual zero = True
rotation divergence = 0
area difference = 8*Pi*T0^2
(area difference)/(8 Pi G) = T0^2/G0
corner bracket {mu,eta} = -8*G0*Pi
symplectic/Poisson product = {{1, 0}, {0, 1}}
nonzero-shear Raychaudhuri residual = 0
linearized one-form Lie derivative = {0, Derivative[1][h][y0]}
expected = {0, Derivative[1][h][y0]}
```
它核验了 (2.1) 的一般一只 shift 逆矩阵、水平旋转 generator 的零散度、Minkowski 面积差 (V3)，并用二维辛矩阵的逆验证 (8.2)/(8.6) 的角点括号。最后的非零剪切真空例
$$
q_{AB}=\operatorname{diag}((1+u)^2,(1-u)^2)
$$
给 $\mu=1-u^2$、$\sigma^A{}_B=\operatorname{diag}(1,-1)/(1-u^2)$，Raychaudhuri 残差为 0，检查了 (5.4) 的剪切系数。最后取 $\omega=dx$、$\delta U=h(y)\partial_x$、$\delta\omega=0$，线性化一形式 Lie 导数给 $\{0,h'(y)\}$，验证 $\delta k=\delta U$ 只出现一次，避免把 $\mathcal L_{\delta U}\omega$ 重复计入。

第二个脚本 [checks/regional-null-potential.wl](checks/regional-null-potential.wl) 直接构造一般双 shift、非对角 $q_{AB}$、角向 lapse 和可变 $\delta U,\delta V$ 的 metric jet，计算 EH 势拉回、面项变分、$dC$ 与 source。两张支各取角点和内部一点，共四个 exact tests，每个五项残差均为
```text
{0, 0, 0, 0, 0}
PASS = True
```
这复核了 (4.4a)–(4.5) 的分部积分；它是若干非平凡 metric jets 的精确抽查，不冒充一般恒等式的机器证明。

第三个脚本 [regional-corner-rosen-check.wl](checks/regional-corner-rosen-check.wl) 给出 §2.4 的反例：末面 $K=0$、角点角恒定，而旧初值代表给出非零 $-\delta J_v$。它否定“共享角点可删去”的旧说法。

## 7. 未解决与未核验

- **附注（非主线）—Verified（解析）:** 在固定共动角标签下对 $\rho_A=\rho_0v_A^2$ 变分得到 (8.7d)。独立检验取 Minkowski 球形零支：初球半径 $R$ 可变，末球半径 $R_{\rm end}\ne R$ 固定，$t=\ell/T$，$r=(1-t)R+tR_{\rm end}$，$v=r/R$。略去固定单位球面积二形式后，$\partial_R\rho|_t=2(1-t)r$，初端为 $2R$ 而末端为零；不能把固定 $v$ 的变分代替固定 $\ell$ 的变分。
- **Verified（解析）:** 在 $p_A$ 非零且不变号的支上，$(\ln|p_A|)'=-I_A'$ 与端长积分给出 $p_A(1)=T^{-1}\int_1^{\bar v_A}e^{I_A(w)}dw$。固定 $T>0$ 后无共同仿射尺度待定；无剪切时回到 $(\bar v_A-1)/T$。不固定 $T$ 而也不给别的尺度规则时，$(p_A,T,a_0)\mapsto(c p_A,T/c,c^2a_0)$ 保持 (8.7b)–(8.7c)，不能据这两式唯一重建 $\eta_0$。
- **Assumptions:** 以上比较采用固定仿射端长、无焦散、面积参数正则及固定末端面积二形式；没有固定 $a_0=1$。由扩展括号得到 (8.8a) 时，$f$ 是标量，$\nu_g$ 是固定在左末端的测试密度。两个泛函和所得积分均在共同重标记下不变。
- **Not verified:** 共享角点 sector $\Omega_{\mathcal C_i}^{\rm sh}$ 的一般形式尚未从完整 joint descent 算出；Rosen 反例说明当前面源与端点记账必须重算。亦未证明修正后的 (6.2) 拉回后等于文献二形式，未排除固定 $s_L=\mathrm{id}$ 后的剩余零模。若 (8.8a) 是物理括号，则 $X_{\lambda[g]}(\rho_0d^2\theta)=8\pi G\nu_g$ 且 $2X_{\lambda[g]}\ln\bar v_L=-X_{\lambda[g]}\ln\rho_0$；这是切向性的必要条件，不是完整 Hamilton 向量。
- (8.4)–(8.5) 是固定 joint-angle 极化的条件性构造；固定-$\tau$ cap 发展映射像的切空间刻画尚未证明。
- (8.5) 的 $C^{-1}$ 是约束线性化的逆算子，但尚未对一般角向依赖求出其积分核函数。
- §5.4 给出自由 profiles（包括 $\mathcal N_v$ 的 shift profile）的面源输运；共享角点 sector 及两侧 mixed evolution 的具体辛耦合尚未在一般解上求值。
- (8.6) 只是二维扩展块括号；本文未把它宣称为物理角点括号。
- 本会话已实际运行两个 Wolfram 脚本；xAct 组件尝试未成功，未把 xAct 列为独立实现。
