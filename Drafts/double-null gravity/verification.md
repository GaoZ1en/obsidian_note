# 核验记录

## 1. 机器核验：double-null Ricci 分量

**Verified.** 使用 Wolfram Engine 14.3 对一般非对角角度度规
$$
h=\begin{pmatrix}f&c\\c&h\end{pmatrix},
\qquad ds^2=-2A\,du\,dv+h_{ab}dx^a dx^b,
$$
其中 $A,f,c,h$ 都是 $(u,v,x,y)$ 的任意光滑函数，直接由四维 Levi-Civita 联络计算 Ricci 张量。定义
$$
k_i=\frac12\partial_i h,\quad K_i=h^{-1}k_i,\quad
\theta_i=\operatorname{tr}K_i,\quad a=\ln A,\quad \kappa_i=\partial_i a.
$$
以下残差全部为 0：

| 分量 | 核验目标 |
|---|---|
| $R_{uu}$ | $-\partial_u\theta_u-\operatorname{tr}K_u^2+\kappa_u\theta_u$ |
| $R_{vv}$ | $-\partial_v\theta_v-\operatorname{tr}K_v^2+\kappa_v\theta_v$ |
| $R_{ux},R_{uy}$ | $D_bK_u{}^b{}_a-D_a\theta_u-\frac12D_a\kappa_u+\frac12\theta_uD_a a$ |
| $R_{uv}$ | $\frac12\Delta_h A-\partial_u\partial_v a-\partial_v\theta_u-K_u:K_v$ |
| $R_{xx},R_{xy},R_{yy}$ | README 式 (2.4) |

可复算脚本：[checks/double-null-ricci.wl](checks/double-null-ricci.wl)。

运行命令：
```bash
wolframscript -file 'Drafts/double-null gravity/checks/double-null-ricci.wl'
```
最终输出：
```text
Residuals for README (2.1)-(2.4):
<|Ruu -> 0, Rvv -> 0, Rux -> 0, Ruy -> 0, Ruv -> 0, Rxx -> 0, Rxy -> 0, Ryy -> 0|>
AllZero = True
Minkowski R_uv residual = 0
```

另检查平直 Minkowski 的球坐标双零形式：
$$
A=1,\qquad r=\frac{v-u}{\sqrt2},\qquad h=r^2d\Omega^2,
$$
$$
R_{uv}=-\partial_v\theta_u-K_u:K_v=0,
\qquad \theta_u=2r_u/r,\quad K_u:K_v=2r_ur_v/r^2.
$$

**Assumptions.** 光滑、$A\neq0$、$\det h>0$；没有使用 Einstein 方程来简化 Ricci 计算。$R_{va},R_{vv}$ 由 $u\leftrightarrow v$ 对称性得到，脚本另独立核验了 $R_{vv}$。

**Not verified.** 没有用本脚本证明特征初值问题适定性；该部分依赖 Mars–Sánchez-Pérez/Rendall 定理。

## 2. 独立复核：symplectic potential 与角点

两个独立子代理分别从 Harlow–Wu 体势
$$
\Theta^\mu_{\rm EH}
=\frac{\sqrt{-g}}{16\pi G}
\left(\nabla_\nu\delta g^{\mu\nu}-\nabla^\mu\delta g\right)
$$
和坐标变分
$$
\partial_\nu(\sqrt{-g}\,\delta g^{\mu\nu}_{\rm up})
+\sqrt{-g}\,\Gamma^\mu_{\nu\lambda}\delta g^{\nu\lambda}_{\rm up}
-\sqrt{-g}\,g^{\mu\nu}\partial_\nu\operatorname{tr}\delta g_{\rm up}
$$
出发，对非对角 $h$ 的多变量一参变分计算零面拉回。两者给出一致结果：在未来初始面取向下，
$$
16\pi G\,J
=\rho\left[D\delta a-\theta\delta a+2\delta\theta+B^{ab}\delta h_{ab}\right],
$$
以及
$$
16\pi G\,J-2\delta[\rho(\kappa+\theta)]
=\rho\sigma^{ab}\delta h_{ab}-(\theta+2\kappa)\delta\rho-D(\rho\delta a).
$$
这里 $J$ 是未加 null boundary improvement 的 EH 势拉回。因此每支角点为 $+(16\pi G)^{-1}\int_{\mathcal C}\rho_{\mathcal C}\delta a_{\mathcal C}$，两侧合并为
$$
\Omega_{\mathcal C}=\frac1{8\pi G}\int_{\mathcal C}\delta\rho_{\mathcal C}\wedge\delta a_{\mathcal C}.
$$

**独立检查通过。** 两个子代理使用不同计算入口；fresh reviewer 另检查了端点抵消和 smooth/extended sector 的区别。

**关键限制。**

- 该结论固定 null-frame/边界极化和参数标签；改变极化会使势相差总变分或正合项。
- 有限区间还有外端项。平直环面、常数 $A$、常数 $\rho$ 的双参数族中，体 current 为零，两个外端项恰好抵消角点项。
- 光滑 affine 解空间中，$a_{\mathcal C}$ 的常数值是两侧法向的共同归一化 gauge；互反 boost 保持 $a_{\mathcal C}$ 不变。面积—boost 对作为物理 edge mode 需要扩展相空间或保留有荷相对变换的边界极化。Chandrasekaran–Flanagan 的 $b_r$ 是 half-sided boost 参数之差，不等同于固定坐标下的 $a_{\mathcal C}$。

## 3. 受控极限

### 3.1 TT 波

Minkowski 背景 $A=1,h=I$，取线性化 TT 扰动
$$
h_{ab}=\delta_{ab}+P_{ab}f(v)+P_{ab}g(u),\qquad P=\operatorname{diag}(1,-1).
$$
在 $f_1=v(1-v)$、$f_2=v^2(1-v)$ 的测试例中，
$$
16\pi G\,\Omega/\text{单位截面积}
=\int_0^1(f_1'f_2-f_2'f_1)\,dv=-\frac1{30}.
$$
这验证 spin-2 辐射通量，并排除“所有辛结构都在 corner scalar 对”的解释。

### 3.2 Rosen plane wave

$$
ds^2=-2du\,dv+(b+cv)^2(dx^2+dy^2),\qquad A=1,\qquad r=b+cv\neq0.
$$
真空、仿射。$\rho=r^2$ 与 $u$ 无关，所以 $\theta_u=0$、$\sigma_u=0$；非零项在 $D=\partial_v$ 的 $v$ 支：
$$
\theta_v=\frac{2c}{r},\qquad \sigma_v=0,\qquad 16\pi G J_v=4r\,\delta c,
\qquad 16\pi G J_u=0.
$$
故
$$
\delta(16\pi G J_v)=4\,\delta r\wedge\delta c\neq0.
$$
这验证面积—surface tension 项不能在真空仿射条件下删去。

### 3.3 水平 generator 与面积密度

取平直横向度规 $q_{ab}=\delta_{ab}$、$\rho=1$，并取水平 generator
$$
\ell=\partial_\lambda-y\,\partial_x+x\,\partial_y.
$$
其散度 $\partial_x(-y)+\partial_y(x)=0$，且 $\mathcal L_s\delta_{ab}=0$，所以一般定义 (4.6) 给 $\theta=\sigma=0$。这直接检查了水平项不会在平直旋转 generator 上制造虚假膨胀或剪切。

对一般变分，由 (4.6) 得
$$
\delta\theta
=\ell(\delta\ln\rho)+\rho^{-1}\partial_A(\rho\,\delta s^A).
$$
因此在允许 $\delta s^A$ 的切片上，不能只变分 $\ell\ln\rho$ 而丢掉第二项。纯坐标重标记也必须从变换后的 $q_{ab}$ 和 generator 重新计算 $\rho,s^A$，不能把逆变换的密度与 shift 混用。

### 3.4 固定 unimodular metric 的双支面积时钟

令 $s_i=\sqrt{\rho_i}$、$\theta_i=2s_i'/s_i$、$V_i=\sigma_i^2/2$。Raychaudhuri 为 $s_i''+V_i s_i=0$。在固定 unimodular profile、因而 $\delta\sigma_i{}^a{}_b=\delta V_i=0$ 的限制族上，Wronskian 守恒给
$$
16\pi G\,\Omega_0
=\int_{\mathcal C}\delta\rho_{\mathcal C}\wedge
\delta\left[\sum_i L_i\theta_i|_{\mathcal C}\right].
$$
这是一对“面积—加权 expansion 和”，不是两个独立面积对；固定末端面积后 Wronskian 约束使该项消失。

### 3.5 平直时空中的非平凡角点 twist

取 Minkowski 时空中的类空角面
$$
(t,z)=\left(\frac{x^2-y^2}{2},xy\right)
$$
在原点的小邻域。令 $\varrho^2=x^2+y^2$，两组正交单位法向为
$$
T=\frac{\partial_t+x\partial_x-y\partial_y}{\sqrt{1-\varrho^2}},
\qquad
Z=\frac{\partial_z-y\partial_x-x\partial_y}{\sqrt{1+\varrho^2}}.
$$
取 $\ell=(T+Z)/\sqrt2$、$n=(T-Z)/\sqrt2$，则
$$
\omega=-g(\nabla_\ell,n)=g(dT,Z)
=\frac{x\,dy-y\,dx}{\sqrt{1-\varrho^4}},
\qquad d\omega\big|_0=2\,dx\wedge dy\neq0.
$$
这是独立子代理给出的几何反例，未使用 Einstein 方程：平直背景不排除非零 null-frame torsion。它说明不能把 $a_{\mathcal C}$ 的完整角向梯度都当成可在固定强双零坐标中任意消去的规范。

## 4. 文献视觉核验

详细页码、版本和公式号见 [sources/source-ledger.md](sources/source-ledger.md)。重点包括：

- Mars–Sánchez-Pérez 2205.15267v2，PDF p. 26 Def. 7.5、p. 30 Thm 7.15；
- Mars–Sánchez-Pérez 2301.02722v2，PDF p. 21 Def. 4.6、p. 23 Defs. 4.9–4.10、p. 29 Thm 4.17、p. 31 Thm 5.5；
- Christodoulou 0805.3880v1，PDF pp. 68–69、93–94、580、588；
- Harlow–Wu 1906.08616v4，PDF pp. 12–17、28–30；
- Ciambelli–Freidel–Leigh 2309.03932v3，PDF pp. 7–13、22–24；
- Reisenberger 1211.3880v1，PDF p. 38 式 (117)，已渲染看图；
- Chandrasekaran–Flanagan 2309.03871v2，PDF pp. 25–34、50–55、61；
- Ciambelli–Klinger 2607.07785v1，PDF pp. 10–17，已视觉核验式 (26)–(29) 的权重问题。

## 5. 未解决与未核验

- 一般光滑双零数据的完整量子 gluing 代数尚未推出。
- Raychaudhuri/Damour/corner constraints 的算子排序异常没有计算。
- 面积—boost 对在任意边界极化下的最终规范商地位没有统一定理。
- 本文的 symplectic potential 复核使用 Wolfram；xAct 组件尝试未成功产出结构化结果，因此未把 xAct 列为独立验证。Mathematica 与 xAct 同为 Wolfram 内核，不构成两个独立实现。

## 6. 独立审稿后的修正

fresh reviewers 检查后，本文明确区分并修正了以下容易混淆的点：

- 一般双零坐标保留 shifts；无 shift 是受 Frobenius/twist 限制的子类，不是一般真空发展的规范；
- $\mathcal N_u=\{v=0\}$ 的生成元是 $\partial_u$，$\mathcal N_v=\{u=0\}$ 的生成元是 $\partial_v$；
- CHD 的 $\ell$ 是 rigging 对偶一形式，$\ell^{(2)}$ 是 rigging 范数，$Y=\tfrac12i^*\mathcal L_\xi g$；
- 一般双零坐标的条件是 $g^{uu}=g^{vv}=0$，完整 shift 形式包含 $B^2,C^2,BC$ 项；无 shift 是可积分布的子类；
- 固定 $u,v$ 后仍有在角点恒等的角标签传播变换 $x'=X(u,v,x)$，它改变 shifts，须与共同角点微分同胚及边界规范商区分；
- expansion 用 $\theta=\rho^{-1}\mathcal L_\ell\rho$ 定义；有水平 generator 时包含 $\partial_A s^A$，且 $\bar q=q/\rho$ 是权重 $-1$ 密度，其 Lie 导数含 $-(\partial_A s^A)\bar q$；
- Rosen 例的非零项在 $v$ 支：$\theta_u=0$、$\theta_v=2c/r$、$16\pi GJ_v=4r\delta c$；
- 每支横向二基本型是 $k^v|_{v=0}$、$k^u|_{u=0}$；沿发生器的 $k^u|_{v=0}$、$k^v|_{u=0}$ 已由 $h$ 剖面决定；
- (4.3) 是未改进 EH 势；(4.4) 左侧保留 $16\pi G$ 因子；
- CFL corner Lagrangian 系数为 $(8\pi G)^{-1}$；
- 固定坐标测度下 spin-0 项是 $-\delta\mu\wedge\delta\rho$，不是 $-\delta\mu\wedge\delta\ln\rho$；固定 $\ell$ 时 spin-1 项为零；
- $a_{\mathcal C}$ 的常数变化来自共同归一化，互反 boost 保持 $a_{\mathcal C}$ 不变；
- 面积参数要求 $\theta_i\neq0$，dressing time 不受同一条件限制；
- mixed Einstein equations 建立发展，不直接保证两侧辐射算符有非零 Poisson 对易子；必须反演总辛形式或构造 Peierls bracket。
