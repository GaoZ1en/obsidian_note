# 双零特征初值问题中的引力变量与协变相空间

2026-12-10。本文讨论四维真空 Einstein 引力，保留完整非线性、一般角向依赖和 codimension-2 corner data。目标是回答两个不同的问题：经典解空间应怎样参数化；若从这个解空间出发做协变相空间量子化，哪些变量真正自然。本文不把特征初值问题的存在性定理当成量子化定理，也不把“约束变成输运方程”理解成约束消失。

**结论先行。** 最自然的经典对象不是单独一张零超曲面上的度规，而是两张零超曲面的完整特征数据：诱导退化度规、零发生器、横向二基本型、lapse/rigging 数据，以及角点上的匹配条件。在可取的强双零无 shift 切片中，这可具体写成两侧的角度度规 $h_{ab}$、一阶法向导数 $k^{u,v}_{ab}$ 和两侧 lapse $a=\ln A$；Einstein 方程把 Raychaudhuri 方程、Damour 方程和角点兼容条件组织成沿零生成线的输运与重构。一般角点 twist 则必须保留 shifts 或 covariant torsion 数据。四维协变相空间给出三个自然的扇区：面积—surface tension、零发生器—Hájiček 一形式、unimodular 角度度规—densitized shear。共同角点使两侧数据不能简单张量积；面积—相对 boost 对是否作为物理 edge mode 保留，取决于边界条件、规范商和是否允许 half-sided boost/Weyl shock，而不是由“有两个零面”自动决定。

## 1. 设定、规范与记号

取局部发展域由两张横向相交的零超曲面
$$
\mathcal N_u=\{v=0\},\qquad \mathcal N_v=\{u=0\}
$$
界定，交线
$$
\mathcal C=\mathcal N_u\cap\mathcal N_v=\{u=v=0\}
$$
为类空二维曲面。一般双零坐标保证 $g^{uu}=g^{vv}=0$，可写成
$$
ds^2=-2A\,du\,dv
+h_{ab}\big(dx^a+B^a du+C^a dv\big)
      \big(dx^b+B^b du+C^b dv\big).
\tag{1.0}
$$
展开后 $g_{uu}=h_{ab}B^aB^b$、$g_{vv}=h_{ab}C^aC^b$、$g_{ua}=h_{ab}B^b$、$g_{va}=h_{ab}C^b$、$g_{uv}=-A+h_{ab}B^aC^b$。不能一般同时消去两个 shift $B^a,C^a$：这要求两个零法向张成的分布可积，而非真空 Einstein 方程的结论。与法框架无关的角点障碍是 $d\omega_{\mathcal C}\neq0$；单独的 $\omega_{\mathcal C}\neq0$ 可能由 boost 产生。

为了把方程写成可独立核验的显式形式，本文在若干计算段采用更强的**无 shift 子类**
$$
\boxed{ds^2=-2A\,du\,dv+h_{ab}(u,v,x)\,dx^a dx^b,}
\qquad a,b=1,2,\quad A>0,\quad h_{ab}>0.
\tag{1.1}
$$
这里 $g_{uu}=g_{vv}=g_{ua}=g_{va}=0$，$g_{uv}=-A$，$g_{ab}=h_{ab}$，号差为 $(-,+,+,+)$。$x^a$ 在角点选取，并沿两个零生成方向传播。$u,v$ 在各自初始面上取仿射参数，即
$$
\kappa_u:=\partial_u a\big|_{\mathcal N_u}=0,\qquad
\kappa_v:=\partial_v a\big|_{\mathcal N_v}=0.
\tag{1.2}
$$
仿射条件是坐标/rigging 选择，不是 Einstein 方程。式 (2.1)–(2.6) 都是这个无 shift 子类中的显式方程；一般解空间由下一节的 covariant characteristic hypersurface data 参数化，不要求满足无 shift 条件。这个子类仍保留完整非线性和一般角向依赖，但不是对全部 corner data 的对称约化。

定义
$$
k^u_{ab}:=\frac12\partial_u h_{ab},\qquad
k^v_{ab}:=\frac12\partial_v h_{ab},
$$
$$
K_u{}^a{}_b=h^{ac}k^u_{cb},\qquad
K_v{}^a{}_b=h^{ac}k^v_{cb},\qquad
\theta_i=\operatorname{tr}K_i,\qquad i=u,v,
$$
以及剪切
$$
\sigma^u_{ab}=k^u_{ab}-\frac12\theta_u h_{ab},\qquad
\sigma^v_{ab}=k^v_{ab}-\frac12\theta_v h_{ab}.
\tag{1.3}
$$
$D_a$ 和 $\operatorname{Ric}(h)_{ab}$ 表示 $h_{ab}$ 的二维 Levi-Civita 联络和曲率。约定 $K_u:K_v:=K_u{}^a{}_bK_v{}^b{}_a$。

## 2. 经典数据：什么独立，什么被决定

### 2.1 强双零规范中的完整初始数据

角点上的三个张量 $h_{ab},k^u_{ab},k^v_{ab}$ 并不足以参数化一般局部发展。完整数据应放在两张初始零超曲面上：

- 在 $\mathcal N_u=\{v=0\}$ 上：内蕴角度度规剖面 $h_{ab}(u,0,x)$、横向二基本型 $k^v_{ab}(u,0,x)=\tfrac12\partial_vh_{ab}|_{v=0}$，以及 lapse；
- 在 $\mathcal N_v=\{u=0\}$ 上：内蕴角度度规剖面 $h_{ab}(0,v,x)$、横向二基本型 $k^u_{ab}(0,v,x)=\tfrac12\partial_uh_{ab}|_{u=0}$，以及 lapse；
- 在 $\mathcal C$ 上：两侧 $h_{ab}$ 连续，横向导数与另一侧的切向导数匹配，即 $k^v|_{\mathcal N_u,\mathcal C}=k^v|_{\mathcal N_v,\mathcal C}$、$k^u|_{\mathcal N_u,\mathcal C}=k^u|_{\mathcal N_v,\mathcal C}$；$a$ 连续，角坐标按同一微分同胚识别。

本面上的 $k^u|_{v=0}=\tfrac12\partial_u h|_{v=0}$ 与 $k^v|_{u=0}=\tfrac12\partial_v h|_{u=0}$ 是沿发生器的切向导数，已由各自 $h$ 剖面决定，不是第二份独立辐射数据。横向 $k^v|_{v=0}$、$k^u|_{u=0}$ 才是加大的受约束数据，须由面上运输方程控制。在双仿射条件 (1.2) 下，$a(u,0,x)=a(0,v,x)=a_{\mathcal C}(x)$，所以两侧 lapse 不是可另给的 profiles；一般非仿射或更一般的 CHD 规范才需要额外 rigging 数据。

不依赖坐标的等价表述是 Mars–Sánchez-Pérez 的 characteristic hypersurface data
$$
D_i=(\mathcal H_i,\gamma_i,\ell_i,\ell_i^{(2)},Y_i).
$$
这里 $\gamma_i$ 是退化诱导度规；$\ell_i=i_i^*g(\xi_i,\cdot)$ 是横向 rigging $\xi_i$ 的对偶一形式，不是 intrinsically 已指定的生成元；$\ell_i^{(2)}=g(\xi_i,\xi_i)$；$Y_i=\tfrac12i_i^*\mathcal L_{\xi_i}g$。生成元 $n_i$ 由 $\gamma_i(n_i,\cdot)=0$、$\ell_i(n_i)=1$ 确定。两份数据再加角点归一化函数 $\mu<0$（嵌入时 $\mu=g(n_u,n_v)|_{\mathcal C}$）组成 double-null data。真空约束在每支上写成 $R=0$、$R_A=0$、$R_{AB}=0$；前两类包含 Raychaudhuri/Damour 内容，$R_{AB}=0$ 在初值问题中承担沿零面的几何演化。本文的无 shift 双零坐标是这套 covariant data 的一个受限制坐标切片。

### 2.2 Einstein 方程的分类

在 (1.1) 中，真空方程的首要分量可写为
$$
R_{uu}=-\partial_u\theta_u-\operatorname{tr}(K_u^2)+\kappa_u\theta_u=0,
\qquad
R_{vv}=-\partial_v\theta_v-\operatorname{tr}(K_v^2)+\kappa_v\theta_v=0.
\tag{2.1}
$$
$$
R_{ua}=D_bK_u{}^b{}_a-D_a\theta_u-\frac12D_a\kappa_u
+\frac12\theta_uD_a a=0,
\tag{2.2}
$$
以及 $u\leftrightarrow v$ 的方程。混合分量为
$$
R_{uv}=\frac12\Delta_h A-\partial_u\partial_v a
-\partial_v\theta_u-K_u:K_v=0,
\tag{2.3}
$$
角度分量为
$$
\begin{aligned}
R_{ab}={}&\operatorname{Ric}(h)_{ab}-D_aD_b a-\frac12(D_a a)(D_b a)\\
&+A^{-1}\Big[
\partial_u k^v_{ab}+\partial_v k^u_{ab}
+\theta_u k^v_{ab}+\theta_v k^u_{ab}\\
&\hspace{35mm}-2\big(k^u h^{-1}k^v+k^v h^{-1}k^u\big)_{ab}
\Big]=0.
\end{aligned}
\tag{2.4}
$$
这些公式使用 $k_i=\partial_i h/2$、$K_i=h^{-1}k_i$ 和标准 Ricci 约定 $R_{bd}=\partial_a\Gamma^a_{bd}-\partial_d\Gamma^a_{ba}+\Gamma^a_{ae}\Gamma^e_{bd}-\Gamma^a_{de}\Gamma^e_{ba}$。不同文献若把 $K_i$ 定义为 $-\partial_i h/2$ 或采用相反 Riemann 号差，(2.2) 的前两项会整体反号；本文的机器核验按这里明写的约定进行。作为符号检查，$A=1$、$h=dx^2+e^{2ux}dy^2$ 给 $R_{ux}=-(1+ux)$，与 (2.2) 的 $D_bK_u{}^b{}_x-D_x\theta_u$ 一致。

分类如下：

| 对象 | 角色 |
|---|---|
| $h_{ab}|_{\mathcal N_u,\mathcal N_v}$、$k^v_{ab}|_{\mathcal N_u}$、$k^u_{ab}|_{\mathcal N_v}$、$a_{\mathcal C}$ | 受约束的特征初值数据；不是彼此独立的辐射自由度，须满足 (2.2) 及其 $v$ 版本和面上运输条件 |
| (2.2) 及 $u\leftrightarrow v$ | 初始零面上的 Damour/动量型约束；沿零面必须成立 |
| (2.1) | Raychaudhuri 约束/演化；只决定标量 $\partial_i\theta_i$，不决定整个 $\partial_i k^i_{ab}$ |
| (2.3)–(2.4) | 体演化/重构；与 $R_{AB}=0$ 的面上运输共同决定混合导数 $\partial_u\partial_v h_{ab}$、剩余法向二阶导数和 interior lapse $A$ |
| $h$ 的角向曲率、$\theta_i$、$\sigma_i$ | 由 $h,k_i$ 决定，不是额外独立数据 |
| Weyl 曲率 | 由 Bianchi 恒等式从上述数据输运；不能另行自由指定后再要求同一 Einstein 解 |

在仿射初始面 $\kappa_u=\kappa_v=0$ 上，(2.2) 变为
$$
D_bK_u{}^b{}_a-D_a\theta_u=-\frac12\theta_uD_a a,
\qquad
D_bK_v{}^b{}_a-D_a\theta_v=-\frac12\theta_vD_a a.
\tag{2.5}
$$
这给出一个重要细节：**在这个无 shift、双仿射子类中，lapse 的角向梯度一般不是完全自由的。** 在 $\theta_u\neq0$ 的区域，第一式代数地确定 $D_a a$；在 $\theta_v\neq0$ 的区域，第二式也必须给出同一个 $D_a a$。于是除积分兼容条件外，还有特殊角点约束
$$
\frac{2}{\theta_v}\big(D_bK_v{}^b{}_a-D_a\theta_v\big)
=
\frac{2}{\theta_u}\big(D_bK_u{}^b{}_a-D_a\theta_u\big)
\tag{2.6}
$$
（只在两侧 expansion 均非零时作此除法）。同时由 $k_i$ 构成的候选一形式 $D_a a$ 必须闭；这是对 $h,k_i$ 的非平凡兼容条件，不是把恒等式 $d^2a=0$ 再数成一条独立方程。若 $\theta_i=0$，不能除以 $\theta_i$；该处退化为相应的发散约束，并可能留下额外的 lapse 梯度自由。一般有 shift 的 CIVP 不能直接使用 (2.5)–(2.6)，须回到 CHD 的角点匹配条件。

### 2.3 角点到底保留什么

角点数据可分成三层：

1. **共享几何**：$h_{ab}|_{\mathcal C}$，以及两侧角坐标的识别。
2. **两侧各自的一阶法向几何**：$k^u_{ab}|_{\mathcal C}$、$k^v_{ab}|_{\mathcal C}$，等价于两侧 expansion 与 shear；二者须满足角点匹配，不能视为完全独立。
3. **相对框架/rigging**：一般由 null-frame torsion 一形式 $\omega_{\mathcal C}$ 和两侧法向归一化描述。在无 shift 子类中 $\omega_{\mathcal C}=0$，$a_{\mathcal C}(x)$ 的梯度受 (2.5)–(2.6) 约束；其在每个连通分支上的常数值只是两侧法向的共同归一化。互反 boost 保持 $A_{\mathcal C}$ 不变，改变的是另一组框架变量。一般非零 twist 不能编码进 $d a_{\mathcal C}$，而须由 shifts 或 CHD torsion 数据保留。

只匹配 $h_{ab}$ 不够。Mars–Sánchez-Pérez 的 covariant double-null data 明确要求匹配诱导度规、两个法向第二基本型、法联络的 torsion 一形式，以及时空 Ricci 的横向拉回；真空条件下最后一项自动满足。见 [2205.15267v2](https://arxiv.org/abs/2205.15267v2) Def. 7.5、[2301.02722v2](https://arxiv.org/abs/2301.02722v2) Def. 4.6。这些是几何角点兼容条件；本文的 (2.5)–(2.6) 只是它们在无 shift、双仿射子类中与真空约束相遇后的特殊表现形式，不是一般 CHD 兼容条件的替代。

在 CHD 的自洽数据层，可将自由 profiles 直观地看成两支相容的共形角度剖面；角点积分数据是 $h_{\mathcal C}$、两侧 expansion $\theta_u,\theta_v$ 和 torsion 一形式 $\omega_{\mathcal C}$。共形剖面的公共角值已经包含在 $h_{\mathcal C}$ 中，不能重复计数。这是函数空间的分类，不是有限维自由度的天真分量计数。

### 2.4 规范自由

选定双零叶分解、选择角标签如何沿生成线传播、以及在给定边界条件下作规范商，是三件不同的事。选定两个光函数并未固定角标签的传播；固定 $u,v$ 后仍可作
$$
x'^a=X^a(u,v,x),\qquad X^a|_{u=v=0}=x^a,
$$
它保持 $g^{uu}=g^{vv}=0$ 和角点内蕴度规，却会非齐次地改变两个 shift。沿一族发生器传播角标签可以消去一个 shift；一般不能同时消去两个。角点处是否把这个变换商掉，还取决于边界条件和所保留的荷。

剩余自由包括：

- 角点处共同的二维微分同胚；它同时改变两侧角坐标；
- 固定 $u,v$ 下、在角点恒等的角标签传播变换 $X(u,v,x)$；它改变 shifts，不是新的物理数据；
- 两侧零法向的共同常数 rescaling，等价于 $a_{\mathcal C}\to a_{\mathcal C}+\text{constant}$；互反 boost $s_+=-s_-$ 则保持 $a_{\mathcal C}$ 不变；
- 若放弃仿射条件，沿每条生成线的正重参数化，以及更一般的 null-hypersurface rigging 变换；任意 $U(u,x),V(v,x)$ 并不自动保持 (1.1) 的无 shift 形式；
- 在 covariant CHD 语言中，每张零超曲面的 rigging 规范变换 $(z,\zeta)$。

这里必须区分“坐标标签不变”与“同一几何解”的规范等价。固定强双零坐标时，简单地把 $u$ 换成角依赖的 $e^{f(x)}u$ 一般会重新引入 shift，不能据此断言任意 $a_{\mathcal C}(x)$ 都能在不改变坐标标签的情况下抹去。

## 3. 为什么 CIVP 有帮助，又为什么没有绕过约束

传统 spacelike 初值问题需要在类空曲面上解 Hamiltonian/momentum constraints，再选一个时间流。双零 CIVP 把约束改写在零超曲面上：

- Damour 方程 (2.2) 是沿零面的约束/输运；
- Raychaudhuri 方程 (2.1) 是面积变量的二阶演化；
- 角度方程 (2.4) 与混合方程 (2.3) 重构体度规；
- 剩余角点信息作为积分常数和边界数据保留。

因此优势是真实的：方程更接近一阶输运，面积变量提供自然的 relational clock，角点对称性也更容易从作用量中读出。但 Einstein 方程并没有变成无约束理论。约束从“一个类空曲面上的椭圆问题”变成“两张零面上的输运问题加角点兼容问题”；量子化时仍须处理这些约束、规范商和可能的异常。

Rendall 的定理及其 Mars–Sánchez-Pérez 的 covariant 重构保证：满足适当光滑性、角点兼容条件，并且每一支都满足真空特征约束 $\mathcal R=0$ 的数据有局部真空发展，且在初始数据等价意义下唯一。光滑性和几何角点兼容本身不够。这些定理不保证量子约束可解、不选定真空、也不提供有限维 Hilbert space。

关于 Christodoulou：在 [*The Formation of Black Holes in General Relativity*](https://arxiv.org/abs/0805.3880v1) 中，特征初值问题用于短脉冲引力辐射和 trapped-surface 形成；其初始光锥有一段内区严格平直，数据并非任意两张零面的完全一般 Goursat 数据。该书 §2.2 明确把相关唯一性归于 Rendall。把它与一般双零 CIVP 定理并列时，应保留这个设定差别。

## 4. 从 Einstein–Hilbert 到零边界协变相空间

### 4.1 Harlow–Wu 约定与零边界的新问题

遵循工作区 [Harlow–Wu 约定](</Users/koishi/Documents/Note/Articles/Quantization in AdS/perturbation/formalism.md#L7-L25>)：
$$
\delta S=\int_M E\cdot\delta\Phi+\int_{\partial M}(\Theta+\delta\ell),
\qquad
\omega=\delta\Theta,
\qquad
\theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c.
\tag{4.1}
$$
Einstein–Hilbert 的体 symplectic potential current 可取
$$
\theta^\mu_{\rm EH}
=\frac{\sqrt{-g}}{16\pi G}
\left(g^{\mu\alpha}\nabla^\nu\delta g_{\alpha\nu}
-g^{\alpha\beta}\nabla^\mu\delta g_{\alpha\beta}\right).
\tag{4.2}
$$
Harlow–Wu 的 Einstein–GHY 例子采用非零诱导度规的 spatial boundary。零边界的诱导度规退化，普通 GHY 项不能直接照搬；需要 null boundary term、corner term 和明确的边界极化。这也是工作区 formalism 首行排除 null boundaries 的原因。

一个可用的单支改进来自 Ciambelli–Freidel–Leigh：在 null boundary 上加入与 $\kappa+\theta$ 有关的边界 Lagrangian，并保留 corner 项。在其规范下可写成
$$
L_{\rm tot}=L_{\rm EH}-d\ell_{\mathcal N},
\qquad
\ell_{\mathcal N}=\frac1{8\pi G}\epsilon_{\mathcal N}(\kappa+\theta),
\qquad
\ell_{\rm cor}=\frac1{8\pi G}\epsilon_{\mathcal C},
$$
其总辛形式化为 Carrollian canonical form。详见 [2309.03932v3](https://arxiv.org/abs/2309.03932v3) §3.4。本文不把这一特定改进说成唯一可能的 Harlow–Wu 延拓；$\ell_{\mathcal N}$ 在双零坐标中往往表现为沿生成线的全导数，实际作用量仍须连同端点和角点一起读取。

### 4.2 单支原始势与角点项

取 $\rho=\sqrt{\det h}$，零面取向为 $\epsilon=A\rho\,du\wedge dv\wedge d^2x$。在 $\mathcal N_u=\{v=0\}$ 上取 $D=\partial_u$、拉回取向 $-du$；在 $\mathcal N_v=\{u=0\}$ 上取 $D=\partial_v$、拉回取向 $+dv$。两侧未来初始面的 bulk 势均可写成
$$
16\pi G\,J
=\rho\left[D\delta a-\theta\,\delta a
+2\delta\theta+B^{ab}\delta h_{ab}\right],
\qquad B_{ab}=\frac12Dh_{ab}.
\tag{4.3}
$$
这里的 $J$ 是**未加 null boundary improvement** 的 Einstein–Hilbert 势在零面上的拉回；加入 improvement 或改变边界极化会使势代表相差总变分或正合项。

令 $\kappa=Da$、$\theta=D\ln\rho$、$\sigma_{ab}=B_{ab}-\frac12\theta h_{ab}$，有恒等式
$$
\begin{aligned}
16\pi G\,J-2\delta[\rho(\kappa+\theta)]
={}&\rho\,\sigma^{ab}\delta h_{ab}
-(\theta+2\kappa)\delta\rho
-D(\rho\,\delta a).
\end{aligned}
\tag{4.4}
$$
因此沿有限零线段积分时，$-D(\rho\delta a)$ 给出末端项和角点项。在 $16\pi G J$ 的记号下，每支角点分子为 $+\rho_{\mathcal C}\delta a_{\mathcal C}$，实际势带因子 $(16\pi G)^{-1}$；在未来初面取向下，两支合并为
$$
\boxed{\Omega_{\mathcal C}
=\frac{1}{8\pi G}\int_{\mathcal C}
\delta\rho_{\mathcal C}\wedge\delta a_{\mathcal C}}
\tag{4.5}
$$
（闭合 $\mathcal C$、固定参数、固定 null-frame 极化）。式 (4.5) 是原始势的角点结构，配对的是面积与 $a_{\mathcal C}$ 所表示的归一化，不应单独读成“面积与互反 boost 必然构成物理边缘模”。有限区间的外端项、体项和规范商仍须一起计算。

一个直接的反例是平直横向环面：$A$ 为常数、$h=\rho I$，只允许 $(\delta A,\delta\rho)$ 变化。原始体 current 为零；两个外端的 $-\delta\rho_{\rm end}\wedge\delta a_{\rm end}$ 恰好抵消 (4.5) 的角点项。只保留角点会制造伪辛对。

### 4.3 三个自然扇区

在单支零面上作面积—unimodular 分解
$$
q_{ab}=\rho\,\bar q_{ab},\qquad \det\bar q_{ab}=1,
$$
并用面积形式的 Lie 导数定义 expansion 与剪切：
$$
\theta=\frac1\rho\mathcal L_\ell\rho
=\frac{\partial_\lambda\rho+\partial_A(\rho s^A)}{\rho},
\qquad
\sigma_{ab}=\frac12\mathcal L_\ell q_{ab}-\frac12\theta q_{ab}
=\frac{\rho}{2}\mathcal L_\ell\bar q_{ab},
\tag{4.6}
$$
其中 $\ell=\partial_\lambda+s^A\partial_A$。$\bar q_{ab}=q_{ab}/\rho$ 是权重 $-1$ 的角向张量密度，因此
$$
\mathcal L_\ell\bar q_{ab}
=(\partial_\lambda+\mathcal L_s)\bar q_{ab}
-(\partial_A s^A)\bar q_{ab}.
$$
只有在角标签沿 $\ell$ 传播且变分保持这一条件时，才有 $\theta=\partial_\lambda\ln\rho$ 和 $\sigma_{ab}=\tfrac\rho2\partial_\lambda\bar q_{ab}$。保留水平变分 $\delta s^A$ 时，$\partial_A s^A$ 必须留在 $\theta$ 和 $\mu$ 中；相应地
$$
\delta\theta=\ell(\delta\ln\rho)+\rho^{-1}\partial_A(\rho\,\delta s^A).
$$
相应的 canonical 势自然分成
$$
(\rho,\mu),\qquad \mu=\kappa+\frac{d-1}{d}\theta
\quad(d=2:\ \mu=\kappa+\tfrac12\theta),
\tag{4.7}
$$
$$
(\ell^a,\rho(\pi_a-\theta k_a)),
\tag{4.8}
$$
$$
(\bar q_{ab},\rho\bar\sigma^{ab}),
\tag{4.9}
$$
其中 $\pi_a$ 是 Hájiček 一形式，$k_a$ 是 Ehresmann 一形式，$\bar\sigma^{ab}=\tfrac12\bar q^{ac}\bar q^{bd}\mathcal L_\ell\bar q_{cd}$；在随发生器传播的角标签中才可把 $\mathcal L_\ell$ 换成 $\partial_\lambda$。若固定 $\ell$，则 $\delta\ell^a=0$，spin-1 项为零；若允许水平变分并固定 $k=d\lambda$、$k(\ell)=1$，则 $\epsilon_{\mathcal N}=\rho\,d\lambda\,d^2x$ 且 $k_a\delta\ell^a=0$，spin-1 项化为 $-\delta(\rho\pi_a)\wedge\delta\ell^a$。若还允许 $\ell$ 的尺度变化，测度也随尺度变化，不能无条件使用下式。取固定坐标测度 $d\lambda\,d^2x$ 时，单支辛结构呈
$$
\Omega_{\mathcal N}=\frac1{8\pi G}\int d\lambda\,d^2x
\left[-\delta\mu\wedge\delta\rho
-\delta\big(\rho(\pi_a-\theta k_a)\big)\wedge\delta\ell^a
+\frac12\delta(\rho\bar\sigma^{ab})\wedge\delta\bar q_{ab}\right]
+\Omega_{\rm corner}.
\tag{4.10}
$$
这里不能把固定测度下的 $\delta\rho$ 擅自换成 $\delta\ln\rho$；若重新引入场依赖面积密度，则测度也必须同时变换。
这不是四维物理相空间的最终分解，而是非常可用的变量选择：spin-0、spin-1、spin-2 在非线性层面直接可见，而且约束只混合这些扇区，不把它们线性化。

使用 Ciambelli–Klinger 2026 的式 (27)–(29) 时必须先修正其式 (28) 的逆指标权重：由 $q_{ab}=\Omega^{2/d}\bar q_{ab}$ 应得 $q^{ab}=\Omega^{-2/d}\bar q^{ab}$，不是 $\Omega^{d/2}\bar q^{ab}$。修正后 spin-2 动量才是 $\Omega\bar\sigma^{ab}$ 型对象。该文式 (26) 的 $\tau_{ab}$ 若按其后势公式理解，应满足 $8\pi G\,\tau_{ab}=\sigma_{ab}-\mu q_{ab}$，否则差一个因子 2。详见 [sources/source-ledger.md](sources/source-ledger.md)。

### 4.4 两侧共享角点时为什么不能直接张量积

$\mathcal N_u$ 和 $\mathcal N_v$ 共享同一个 $h_{\mathcal C}$、$\rho_{\mathcal C}$ 和角坐标识别。式 (4.10) 两侧都含 spin-0 面积变量；把它们当成两个独立 canonical systems 会重复计算同一角度面积。正确处理至少需要：

1. 识别共享的 $h_{\mathcal C},\rho_{\mathcal C}$ 和角点框架数据；
2. 施加适用时的角点约束；在无 shift 子类中是 (2.5)–(2.6)，一般情形回到 CHD 匹配条件；
3. 商掉共同角微分同胚和剩余 boost/rigging 规范；
4. 保留 mixed equations 对两侧 profiles 的耦合，而不是只做几何拼接。

这解释了为什么“单支 null phase space 已完全理解”并不自动给出“双支量子代数”。Ciambelli–Klinger 的 [2607.07785v1](https://arxiv.org/abs/2607.07785v1) 是近期最直接的尝试，但其最终 matched-pair gluing 仍是条件性提案；其中心 cross-expansion 核并未从一般双零 CPS 数据算出。

## 5. 面积、expansion 与 boost：三个不能混用的陈述

### 5.1 面积—expansion 不是普遍 Darboux 对

在角标签沿发生器传播、且变分保持这一传播条件的切片上，恒等地有 $\theta_i=D_i\ln\rho$；一般水平变分必须使用 (4.6) 的完整定义。真空 Raychaudhuri 方程控制的是 $D_i\theta_i$，不是这个定义。要把面积参数 $s_i=\sqrt{\rho_i}$ 当作时钟，须 $\theta_i\neq0$ 且单调、无 caustic；这是额外条件。面积是角点/切片函数，expansion 是沿生成线的导数，二者配对还需要边界条件和规范固定。

一个可控的非平凡例子可说明何时出现“和”而不是两个独立对。取两支仿射参数区间 $[0,L_i]$，固定两侧 unimodular metric，因而混合指标剪切 $\delta\sigma_i{}^a{}_b=0$、$\delta V_i=0$。令
$$
s_i=\sqrt{\rho_i},\qquad \theta_i=2\frac{s_i'}{s_i},\qquad
V_i=\frac12\sigma_i:\sigma_i.
$$
Raychaudhuri 方程成为 $s_i''+V_i s_i=0$。在此限制族上，
$$
16\pi G\,\Omega_0
=-\sum_i\int\delta\theta_i\wedge\delta\rho_i
=\int_{\mathcal C}\delta\rho_{\mathcal C}\wedge
\delta\left[\sum_i L_i\theta_i|_{\mathcal C}\right].
\tag{5.1}
$$
所以出现的是一对“面积—加权 expansion 和”，不是两个面积对。若进一步固定末端面积，Wronskian 约束使 (5.1) 消失。一般 $\delta\sigma_i\neq0$ 时还有体内剪切项，不能把 (5.1) 当成全相空间结论。

### 5.2 面积—相对 boost 对在什么意义下存在

Chandrasekaran–Flanagan 的 [2309.03871v2](https://arxiv.org/abs/2309.03871v2) 对光滑双零数据、half-sided boost 扩展、边界极化和退化商作了仔细区分。在其事件视界、线性化、晚时渐近和特定边界条件下，最终 corner 对可写为
$$
\{\mathcal A(x),\mathcal B(y)\}
=-16\pi G\,\delta^2(x,y),
\qquad
\mathcal A=\ln\sqrt q,\quad \mathcal B=2b_r,
\tag{5.2}
$$
其中 $b_r$ 是两侧 half-sided boost 参数之差。等价地，面积密度与 $b_r$ 配对。$b_r$ 不等同于光滑度规中固定坐标标签下的 $\ln A_{\mathcal C}$；允许 half-sided boost 会引入 Weyl shock，扩大解空间。

因此应分别陈述：

- **原始势/固定框架极化**：式 (4.5) 的 area–$a_{\mathcal C}$ 项确实存在；
- **光滑 affine 解空间**：$a_{\mathcal C}$ 的常数值是共同归一化 gauge，梯度只在无 shift 子类中受 (2.5)–(2.6) 约束；不能未经规范商就把它称为新物理自由度；
- **扩展相空间或不商掉有荷相对变换的边界极化**：相对 boost 可以成为真实 edge mode，并与面积配对，如 (5.2)。仅“不固定框架”而不说明保留哪些有荷变换，并不充分。

Reisenberger 的自由零数据公式给出一条独立线索。其每支辛形式含 $\delta\lambda\wedge\delta\rho_0/(16\pi G)$，$\lambda=-\ln|n_L\cdot n_R|$；改用面积参数 $n_i=\partial_{\sqrt{\rho_i/\rho_0}}$ 后，
$$
\lambda=\ln|\theta_L\theta_R|-\ln(4A_{\mathcal C}),
$$
与固定极化下的 $\delta\rho_{\mathcal C}\wedge\delta\ln[4A_{\mathcal C}/|\theta_u\theta_v|]$ 一致，但它不是 (4.5) 在任意参数下的等价形式。令 $w_i=\sqrt{\rho_i/\rho_{\mathcal C}}$，角点处 $D_iw_i=\theta_i/2$，故 $n_i=(2/\theta_i)D_i$；这个改写只需面积参数局部可用、$\theta_i|_{\mathcal C}\neq0$ 并固定符号，不需要两支仿射。同一公式还含体内剪切辐射项和角度—剪切混合项，所以它支持“面积与时钟/框架的组合自然配对”，不支持“任意两条 expansion 是两条独立面积动量”。

### 5.3 Dressing time 提供另一种时钟

Ciambelli–Freidel–Leigh 的 dressing time 不是简单取 $\theta$，而是利用 surface tension 与 clock rate 的关系构造
$$
\mu=\frac{V''}{V'},
\tag{5.3}
$$
并通过与 Raychaudhuri 约束共轭的 clock 变量重新组织 spin-0  sector。这说明 null 初值问题自然诱导的是“约束—时钟”结构，而不是唯一的时间函数。面积参数要求 $\theta_i\neq0$；dressing time 则可在 $\mu$ 光滑、$V'$ 非零时跨越 $\theta=0$。任何时钟选择仍须处理 caustic 和两侧时钟匹配问题。

## 6. 量子化：自然变量与可行路线

### 6.1 先量子化辛结构，不先假定 Hilbert space 分解

从 CPS 出发，第一步是在约束解空间上计算 $\omega=\delta\theta$，再商掉其核。自然候选变量是
$$
\hat\rho,\ \hat\mu,\qquad
\hat\ell^a,\ \widehat{\rho(\pi_a-\theta k_a)},\qquad
\hat{\bar q}_{ab},\ \widehat{\rho\bar\sigma}^{ab},
\tag{6.1}
$$
以及角点上的共享面积、相对框架和两侧 expansion 数据。它们不是一组彼此独立的 Cartesian 坐标；Poisson bracket 是场依赖的，并受 Raychaudhuri、Damour 和角点兼容条件约束。

### 6.2 三条互补路线

1. **非线性变形量子化。** 将双支数据拉回到总辛形式，约束约化并求逆后，再对所得的场依赖 Poisson 结构尝试变形量子化。单支 (4.10) 只是预辛两形式，不是可直接求逆的物理相空间。它保留非线性引力，但须解决算子排序、约束异常和表示问题。Weyl/CCR 代数只适用于已选定的辛向量空间或线性化切空间，不能直接等同于完整非线性相空间的量子化。
2. **约束量子化与 crossed product。** 把保持角点的 superboost/superrotation 作为辛对称性，把移动角点的 supertranslation 作为改变相空间域的操作；用扩展相空间、channel 或 crossed product 实现。移动角点的变换不是固定 phase space 上的普通 symplectomorphism。
3. **关系式时钟演化。** 在 $\theta_i\neq0$ 或 dressing-time 有效的区域，以面积/clock rate 为内部时间，沿 null evolution 定义态和 observables 的演化。必须单独处理时钟失效区域。

这些路线并不互斥。CIVP 的贡献是给出非微扰经典数据和约束输运；它没有替我们选定量子态、复结构或红外完成。

### 6.3 两侧 gluing 的量子问题

量子层面至少要做三件事：

- 将共享 $h_{\mathcal C},\rho_{\mathcal C}$ 的两份经典数据识别为同一组算符，并先处理 $h_{\mathcal C}$ 的角微分同胚/关系式 observables；
- 将两侧数据拉回到总辛形式 $\Omega$，再反演 $\Omega$ 或构造 Peierls bracket；mixed Einstein equations 本身只建立发展，并不单独决定两侧辐射算符之间一定存在非零 Poisson 对易子；
- 检查约束实现是否产生中心扩张或异常，并明确它依赖哪种边界极化。

把两侧独立 null hypersurface algebras 直接张量积，会重复计算角点面积并漏掉混合方程。这是当前最值得优先计算的结构性缺口。

## 7. 可区分的检验

以下检验分别针对不同解释，不能互相替代：

1. **Minkowski + TT 波**：验证 spin-2 symplectic flux 非零，而背景 $\theta=\sigma=0$。这排除“所有物理信息都在 corner scalar 对”的说法。
2. **Rosen plane wave**：$ds^2=-2du\,dv+(b+cv)^2(dx^2+dy^2)$，$A=1$，真空且仿射。令 $r=b+cv\neq0$，则 $\theta_u=0$、$\theta_v=2c/r$、$\sigma_v=0$；非零 spin-0 symplectic potential 来自 $D=\partial_v$ 的 $v$ 支，$16\pi G J_v=4r\,\delta c$。这检验面积—surface tension 项是否遗漏。
3. **球对称 Vacuum**：验证 Raychaudhuri 与 (2.3)–(2.4) 的耦合，并检查面积时钟在 $\theta=0$ 时失效。
4. **非平凡角点 twist**：平直 Minkowski 中选取非平直类空角面，可产生非零 null-frame torsion $d\omega$。这检验“一般双零数据都能同时取无 shift 坐标”的说法；非零 twist 须由 shifts 或 CHD torsion 数据保留。
5. **有限环面与端点**：检验 (4.5) 的角点项是否被外端项抵消，避免把极化依赖的边界项误认为新边缘模。
6. **Half-sided boost 扩展**：区分光滑 sector 与含 Weyl shock 的扩展 sector；在 §5.2 所列的视界、线性化、晚时边界条件和规范商下复现 (5.2)，不把该括号推广为所有扩展 sector 的普遍结论。
7. **约束代数**：对 Raychaudhuri/Damour 和 corner symmetry 检查 Jacobi 恒等式、中心项及算子排序异常。

## 8. 当前判断与未解决之处

**已经清楚：** 双零 CIVP 提供了一般非线性的经典数据与局部发展；自然变量可按 spin-0/1/2 组织；零边界作用量会产生不可忽略的 corner 项；两侧共享角点使问题本质上是约束商与 gluing，而不是两个独立系统的量子张量积。

**尚未解决：** 对一般光滑双零数据，尚无一个同时满足以下要求的最终公式：完整边界极化、共同角点的规范商、mixed equations 的耦合、约束异常和量子表示。特别地，面积—相对 boost 对在光滑 sector 中何时退化、在何种扩展中成为物理 edge mode，以及两支 spin-0 数据在量子层面如何合成一个相容代数，仍需具体计算。

因此，CIVP 最有希望的方向不是“绕开 Hamiltonian constraint”，而是把引力重写成一套带角点边界数据的非线性 null transport system，再用 CPS 直接研究其约束、时钟和边缘模。

## 参考文献

- D. Harlow and J.-q. Wu, [*Covariant Phase Space with Boundaries*](https://arxiv.org/abs/1906.08616), arXiv:1906.08616v4.
- M. Mars and G. Sánchez-Pérez, [*Double Null Data and the Characteristic Problem in General Relativity*](https://arxiv.org/abs/2205.15267v2), J. Phys. A 56 (2023) 035203.
- M. Mars and G. Sánchez-Pérez, [*Covariant Definition of Double Null Data and Geometric Uniqueness of the Characteristic Initial Value Problem*](https://arxiv.org/abs/2301.02722v2), J. Phys. A 56 (2023) 255203.
- V. Chandrasekaran and E. E. Flanagan, [*Horizon Phase Spaces in General Relativity*](https://arxiv.org/abs/2309.03871v2), arXiv:2309.03871v2.
- M. P. Reisenberger, [*The Symplectic 2-form for Gravity in terms of Free Null Initial Data*](https://arxiv.org/abs/1211.3880v1), Class. Quantum Grav. 30 (2013) 155022.
- L. Ciambelli, L. Freidel and R. G. Leigh, [*Null Raychaudhuri: Canonical Structure and the Dressing Time*](https://arxiv.org/abs/2309.03932v3), arXiv:2309.03932v3.
- L. Ciambelli and M. S. Klinger, [*Quantization of Gravity on Null Hypersurfaces*](https://arxiv.org/abs/2607.07785v1), arXiv:2607.07785v1.
- D. Christodoulou, [*The Formation of Black Holes in General Relativity*](https://arxiv.org/abs/0805.3880v1), arXiv:0805.3880v1.

机器核验、原始页码和独立复核记录见 [verification.md](verification.md) 与 [sources/source-ledger.md](sources/source-ledger.md)。
