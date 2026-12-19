---
paper id: 2610.16271v2
title: Physical Local Charges in Doubled Four-Dimensional Chern-Simons Theory and a Diagonal Coset Realization
authors:
  - Wentao Zeng
  - Yifan He
  - Xian Wu
publication date: 2026-12-14T04:43:25Z
abstract: |-
  In doubled four-dimensional Chern-Simons theory, local charges at the finite poles can move the defect group fields while fixing both Gaudin currents. We prove that these charges, the regular-zero charges and the charges at infinity are strongly gauge invariant and in involution for simple poles and zeros, nonzero individual and total levels, and smooth periodic reduction fields. Their quadratic members reproduce the full Hamiltonian modulo the residual constraint for fixed boundary weights. For two poles we derive a local symplectic correspondence between the diagonally gauged $SU(2)\times SU(2)$ defect system and four Wess-Zumino-Witten fields with a common vector gauging. Six chiral densities reconstruct the stress tensor. Five local charges and four Wilson traces are independent on a regular open set of the eighteen-dimensional homogeneous quotient.
comments: "29 pages, no figures"
url: https://arxiv.org/abs/2610.16271v2
summary: "有限极点荷沿两套 Gaudin 流都看不见的方向移动缺陷群场；对角陪集的局部辛映射及齐次商上的九个独立积分给出了判断这种运动是否为规范的具体检验。"
tags: []
---

# 固定两套 Gaudin 流以后还有哪些物理运动？

在有限谱极点 $q$，缺陷变量是 $(\Gamma_q,\gamma_q)$。第一套 Gaudin 流读出 $\Gamma_q$，第二套只读出

$$
\Delta_q=\Lambda_q^{\mathfrak h},\qquad
\Lambda_q=\operatorname{Ad}_{\gamma_q}\Gamma_q-\frac{k_q}{2\pi}\gamma_q'\gamma_q^{-1}.
$$

丢掉的 $\Lambda_q^{\mathfrak f}$ 进入边界能量。取 $I_{q,1}=\frac12\int\langle\Lambda_q^{\mathfrak f},\Lambda_q^{\mathfrak f}\rangle dx$，则

$$
X_{I_{q,1}}\Gamma_p=X_{I_{q,1}}\Delta_p=0,\qquad
X_{I_{q,1}}\gamma_p=-\delta_{pq}\Lambda_q^{\mathfrak f}\gamma_q.
$$

在下文的两极点模型，让另一个极点的两个群元具有不平行的转轴。固定它们的无穷小共同共轭只能为零。于是只要右端非零，这就是商空间上的运动。**投影到两套流的映射的核，比约束面上预辛形式的核大。**

[提交记录](https://arxiv.org/abs/2610.16271v2)：v1 为 2026-10-12 06:49:59 UTC，v2 为 2026-12-14 04:43:25 UTC。旧题及详注见 `Literature Notes/arxiv/2026/10/14/Regular-Zero Drinfeld-Sokolov Charges in Doubled Four-Dimensional Chern-Simons Theory (2610.16271v1).md`。[v1](https://arxiv.org/pdf/2610.16271v1) §7.2，pp. 14–15 已有 $H_{\rm fin}$ 与两流对易的引理；其用途是证明零点荷守恒。v2 把每一极点的密度单独取出，算出局部括号，纳入任意正整数幂的积分，并把整个 $H_0$ 放入所得交换代数。v1 §§2、9 的 trivial monodromy 限制在 v2 §2.1 得到澄清：约化场严格周期，不要求 Lax 平行移动一周为单位元。恰是后者的迹补足了齐次扇区缺的四个积分。v1 附录 B 的 $A$ 型生成式仍可另参旧注；v2 的附录 A–C 已换成辛形式、陪集坐标和独立性证明。以下式号按 [v2 PDF](https://arxiv.org/pdf/2610.16271v2) 及 [TeX](https://arxiv.org/src/2610.16271v2)，正文印刷页与 PDF 页一致；书目 comments 为 29 页，实际 PDF 到 p. 28。

## 极点和零点的变分问题

§2，pp. 4–6。$M=\mathbb R_t\times S_R^1\times\mathbb{CP}^1$，$x\sim x+L$，$L=2\pi R$。取连通半单群 $H\subset G$，$\mathfrak g$ 上不变对称非退化配对限制到 $\mathfrak h$ 仍非退化，已包含嵌入指数。$\mathfrak f=\mathfrak h^\perp$，只用 $[\mathfrak h,\mathfrak f]\subset\mathfrak f$。取互异有限单极点 $q\in P_N$，

$$
\omega=\varphi(z)dz,\quad \varphi(z)=\sum_q\frac{k_q}{z-q},\quad k_q\ne0,\quad K=\sum_qk_q\ne0,\quad k_\infty=-K.
$$

假定有限零点 $\zeta_i$ 都是单零点，记 $d_i=\varphi'(\zeta_i)$。$A,B$ 分别取值于 $\mathfrak g,\mathfrak h$。(2.2) 只写了 bulk。按 [Stedman, 2601.18647v1](https://arxiv.org/pdf/2601.18647v1) (2.13)–(2.21)，PDF pp. 7–8，印刷 pp. 6–7，令 $\langle\!\langle X,Y\rangle\!\rangle_b=\operatorname{res}_b\omega\langle X,Y\rangle$，微分形式相乘取 wedge。记 $W_b=\mathbb R_t\times S_R^1$ 位于谱点 $b$，$d^2x=dt\wedge dx$。在时间端点固定变分，未施加运动方程的作用量为

$$
\begin{aligned}
S={}&\frac{i}{8\pi^2}\int_M\omega\wedge(\mathrm{CS}(A)-\mathrm{CS}(B))
 +\frac1{4\pi}\sum_{b\in P_N\cup\{\infty\}}\int_{W_b}\langle\!\langle A,B\rangle\!\rangle_b\\
&+\frac1{4\pi}\sum_b\int_{W_b}d^2x\,\langle\!\langle A_x^{\mathfrak f},A_t^{\mathfrak f}-\epsilon_b A_x^{\mathfrak f}\rangle\!\rangle_b\\
&+\frac1{4\pi}\sum_i\int_{W_{\zeta_i}}d^2x\left(\langle\!\langle A_x,A_t-\alpha_i A_x\rangle\!\rangle_{\zeta_i}
 -\langle\!\langle B_x,B_t-\beta_i B_x\rangle\!\rangle_{\zeta_i}\right),\\
\mathrm{CS}(A)={}&\langle A,dA+\tfrac13[A,A]\rangle .
\end{aligned}
$$

在极点，第一行给 $\langle\!\langle A-B,\delta A+\delta B\rangle\!\rangle_b/(4\pi)$。令 $A_{t,x}^{\mathfrak h}=B_{t,x}$，余下 $\mathfrak f$ 部分与第二行的变分相加，$-A_x\delta A_t$ 和 $A_x\delta A_t$ 抵消，得到 $k_b\langle A_t^{\mathfrak f}-\epsilon_b A_x^{\mathfrak f},\delta A_x^{\mathfrak f}\rangle/(2\pi)$，故取 $A_t^{\mathfrak f}=\epsilon_b A_x^{\mathfrak f}$。在零点允许世界面分量至多有单极点，记 $a_\nu,b_\nu$ 为 $A_\nu dz,B_\nu dz$ 的留数。由于 $\varphi=d_i(z-\zeta_i)+\cdots$，余项是

$$
\frac{d_i}{2\pi}\left(\langle a_t-\alpha_i a_x,\delta a_x\rangle
 -\langle b_t-\beta_i b_x,\delta b_x\rangle\right)d^2x.
$$

这里逐项使用 $A_t\delta A_x-A_x\delta A_t+\delta[A_x(A_t-\alpha_i A_x)]=2(A_t-\alpha_i A_x)\delta A_x$（配对省略）。按 Stedman (2.15)、(2.19) 展开，(2.20) 印出的整体系数少一倍且 $B$ 项相对号不同；独立变分给出的两个零留数条件仍是 v2 (2.4)，并不令 $a_x,b_x$ 为零。四维手征边界条件取 $\epsilon_b,\alpha_i,\beta_i=\pm1$。

解 bulk Gauss 约束后保留 dressing 的缺陷值 $g_q,h_q$；有限极点共同左乘下 $\gamma_q=h_q^{-1}g_q$ 不变，空间匹配解出开头的 $\Delta_q$。这一步不能用全局抹去 dressing 代替。**原约化的记号有一处需修正**：Stedman (5.32) 与 v2 (2.5) 一致，但 (5.39)–(5.43)（PDF pp. 25–26，印刷 pp. 24–25）写 $\gamma_q\mathcal J_q\gamma_q^{-1}$，同时在 (5.39) 之后定义 $\mathcal J_q=(k_q/2\pi)\gamma_q'\gamma_q^{-1}$。要保留外面的共轭，里面应为 $(k_q/2\pi)\gamma_q^{-1}\gamma_q'$。否则多做一次共轭，连下面左右流对易的抵消都不成立。以下直接用 v2 的显式式子，$a=-\mathcal N_0$。

## 缺陷二形式的逆与剩余规范变换

(2.5)–(2.10)、(7.3)、附录 A.1，pp. 5–6、12、18–19。暂略 $q$，令 $c_q=k_q/(2\pi)$，$\theta=\gamma^{-1}\delta\gamma$。作者采用 $\Omega=-\delta\mathcal A$，$\iota_{X_F}\Omega=\delta F$，$X_F[G]=\{G,F\}$。单个极点贡献为

$$
\Omega_q=\int dx\left(\frac{c_q}{2}\langle\theta\wedge\partial_x\theta\rangle
 -\langle\Gamma,\theta\wedge\theta\rangle-\langle\theta\wedge\delta\Gamma\rangle\right).
$$

写切向量为 $(u,v)=(\gamma^{-1}\delta\gamma,\delta\Gamma)$，$\mathscr D_q u=[\Gamma,u]+c_qu'$。周期积分使 $\mathscr D_q$ 反自伴，故

$$
\begin{aligned}
\Omega_q((u,v),(\xi,\eta))&=\int dx\,(-\langle u,\eta\rangle+\langle v-\mathscr D_q u,\xi\rangle),\\
\delta\Lambda(\xi,\eta)&=\operatorname{Ad}_\gamma(\eta-\mathscr D_q\xi).
\end{aligned}
$$

对 $F[\Gamma,\Lambda]$ 先按两个槽取梯度 $V,U$，令 $w=\operatorname{Ad}_{\gamma}^{-1}U$。代回复合场，$\delta F=\int(\langle V+w,\eta\rangle+\langle\mathscr D_qw,\xi\rangle)dx$。比较得 $u=-V-w,\ v=-\mathscr D_q V$，即

$$
\boxed{X_F\Gamma=[V,\Gamma]-c_qV',\quad X_F\Lambda=[\Lambda,U]+c_q U',\quad
 X_F\gamma=-\gamma V-U\gamma.}
$$

因此 $\{\Gamma_1(x),\Gamma_2(y)\}=[C_{12},\Gamma_1]\delta_{xy}-c_q C_{12}\partial_x\delta_{xy}$，$C_{12}=T_a\otimes T^a$；$\Lambda$ 括号两项反号，左右及异极点对易。也可直接看 $\{\Gamma[\xi],\gamma\}=\gamma\xi$，$\{\Gamma[\xi],\Gamma\}=\mathscr D_q\xi$，$\Lambda$ 中两项都产生 $c_q\operatorname{Ad}_\gamma\xi'$，相减为零。

记 $\Gamma_\infty=\sum_q\Gamma_q,\ \Delta_\infty=\sum_q\Delta_q$。$C_\infty=\Gamma_\infty^{\mathfrak h}-\Delta_\infty\approx0$ 的中心项因左右反号相消，余下 $[C^{\mathfrak h}_{12},C_{\infty1}]\delta_{xy}$。注意作者的 $\delta_\mu=\{C_\infty[\mu],\cdot\}=-X_{C_\infty[\mu]}$。故

$$
\delta_\mu\gamma_q=\gamma_q\mu-\mu\gamma_q,\qquad
\delta_\mu J_q=[J_q,\mu]+c_q\mu',\qquad J_q=\Gamma_q,\Lambda_q.
$$

这是 $h^{-1}\gamma_qh$ 与 $h^{-1}J_qh+c_qh^{-1}h'$ 的无穷小式。以下强等号都在已约掉有限缺陷、尚未取 $C_\infty=0$ 的空间上成立。强不变的 $Q$ 满足 $\{Q,f C_\infty[\mu]\}=\{Q,f\}C_\infty[\mu]$，因此给出 $N(\mathcal I_\infty)/\mathcal I_\infty$ 中的类；$\mathcal I_\infty$ 为剩余约束生成的理想。几何辛商在正则层上理解。

## 三族荷及其括号

§§3–6，pp. 6–11。令 $J(z)=\sum_qJ_q/(z-q)$，这里 $J=\Gamma,\Delta$，相应 $s=g,h$。$L^s=2\pi J/\varphi$。在 $\zeta_i$，仿射变换的平移项 $\varphi(\zeta_i)\mu'/(2\pi)$ 消失，单零点给出 $j_i^s=\operatorname{res}_{\zeta_i} L^s dz=2\pi J(\zeta_i)/d_i$。故 $P(j_i^s)$ 对任何伴随不变多项式逐点规范不变。另两族取

$$
u_q=\Lambda_q^{\mathfrak f},\quad u_\infty=\Gamma_\infty^{\mathfrak f},\quad
\tau_b=\tfrac12\langle u_b,u_b\rangle,\qquad
I_{b,m}=\int\tau_b^m dx,\qquad Q_{i,P}^s=\int P(j_i^s)dx.
$$

在极点是正交投影杀掉 $\mu'$，故 $\delta_\mu u_b=[u_b,\mu]$。三族密度至多用到 $\gamma_q'$。

**同一零点。** 对 $\Gamma(\zeta_i)$ 的自括号，$\sum_q\Gamma_q/(\zeta_i-q)^2=-\partial_z\Gamma(\zeta_i)$，故 $\delta$ 项为 $-[C_{12},\partial_z\Gamma_1(\zeta_i)]\delta$，$\delta'$ 项为 $d_i C_{12}\delta'/(2\pi)$。不必假设它在该点闭合。对同一单理想上次数 $m,n$ 的 $P,R$，不变性给 $[X,\nabla R(X)]=0$，而梯度等变性给

$$
[\nabla R(X),\nabla P(X)]=D(\nabla P)_X[\,[\nabla R(X),X] \,]=0.
$$

所以 $\delta$ 项在奇异 $X$ 也消失。剩下的是

$$
\{Q_{i,P}^s,Q_{i,R}^s\}=\pm\frac{2\pi}{d_i}\int\langle\nabla P(j),\partial_x\nabla R(j)\rangle dx,
$$

$g$ 取正、$h$ 取负。Evans 相容条件要求 $\langle\nabla P,d\nabla R\rangle=dF_{P,R}$。把径向向量 $X$ 代入，两端分别为 $(n-1)\langle\nabla P,\nabla R\rangle$ 和 $(m+n-2)F_{P,R}$，固定了齐次原函数。周期性此时才令积分为零。反例是迹配对的 $\mathfrak{sl}_3$ 上 $P=P_2^2,\ R=\mathrm{Tr}X^3,\ P_2=\frac12\mathrm{Tr}X^2$，一形式为 $4P_2dR$，在 $\operatorname{diag}(1,0,-1)$ 处不闭。逐个复单理想选择次数 $m_a+r h_{\mathfrak s}+1$ 的相容族是 DS–Evans 外部输入，$m_a$ 为指数，$h_{\mathfrak s}$ 为 Coxeter 数；只用不含导数的多项式。二次型 $P_2=\langle X,X\rangle/2$ 总相容。

**不同位置。** 两个不同零点使 $[\varphi(z)-\varphi(w)]/(w-z)=0$，余下与 $\langle[A,B],J(z)-J(w)\rangle$ 成正比，因梯度 $A,B$ 各与自己的流对易而为零。左右混合项恒零。有限极点由 $\{\Delta_q[\eta],\Lambda_q\}=[\eta,\Lambda_q]-c_q\eta'$ 得到 $\{\Delta_q[\eta],\tau_q\}=0$，且 $\{\Gamma_p,\tau_q\}=0$。在无穷远，对任意 $\mathfrak g$ 值 $\xi$ 有 $\{\Gamma_\infty[\xi],j_i^g\}=[j_i^g,\xi]$，故 $\tau_\infty$ 与不变零点密度对易，并不要求它固定 $\Gamma(z)$。这些是分布恒等式。

**同一极点。** 取 $\lambda_q=c_q,\ \lambda_\infty=-K/(2\pi)$。$\delta$ 项含 $[u_b(x),u_b(y)]\delta_{xy}=0$；$\langle u(x),u(y)\rangle-\tau(x)-\tau(y)=-\tfrac12\langle u(x)-u(y),u(x)-u(y)\rangle$ 在对角线上一阶也为零，可以乘 $\delta'_{xy}$ 消去。因此

$$
\begin{aligned}
\{\tau(x),\tau(y)\}&=\lambda(\tau(x)+\tau(y))\partial_x\delta(x-y),\\
\{\tau,I_n\}&=\lambda n(\tau\partial_x\tau^{n-1}+\partial_x\tau^n)=\lambda n(2n-1)\tau^{n-1}\tau',\\
\{I_m,I_n\}&=\frac{\lambda mn(2n-1)}{m+n-1}\int\partial_x\tau^{m+n-1}dx=0.
\end{aligned}
$$

$T_b=\tau_b/\lambda_b$ 满足 $\{T_b[f],T_b[g]\}=T_b[fg'-f'g]$，不同极点的 Witt 代数彼此对易。对易的是幂的圆周积分，不是局部密度或任意 smearing。由 $U=m\tau_q^{m-1}u_q$ 得 $X_{I_{q,m}}\gamma_q=-m\tau_q^{m-1}u_q\gamma_q$。

令 $\widehat Q_i^s=\frac12\int\langle j_i^s,j_i^s\rangle dx$，将 $\operatorname{res}_{\zeta_i}\langle J,J\rangle dz/\varphi=\langle J(\zeta_i),J(\zeta_i)\rangle/d_i$ 代入边界能量即得

$$
H_{\rm red}=H_0-C_\infty[a],\quad
H_0=\sum_b\frac{\epsilon_b}{\lambda_b}I_{b,1}+\sum_i\frac{d_i}{2\pi}(\alpha_i\widehat Q_i^g-\beta_i\widehat Q_i^h).
$$

$\lambda_\infty$ 和 $d_i$ 都保留符号。固定常数权重即足够；若仅乘子 $a$ 依赖场，$\{Q,H_{\rm red}\}=-\int\langle\{Q,a\},C_\infty\rangle dx\approx0$，外给 $a$ 则强守恒。场依赖权重没有这个约束因子。

附录 A.2（pp. 19–20）给出另一种检验。令

$$
M^g=a+\frac{2\pi\epsilon_\infty}K u_\infty+\sum_i\frac{\alpha_i j_i^g}{z-\zeta_i},\qquad
M^h=a+\sum_i\frac{\beta_i j_i^h}{z-\zeta_i}.
$$

$1/(\zeta_i-q)=-1/(q-\zeta_i)$ 给 $V_q=-M^g(q),\ U_q=M^h(q)+\epsilon_q u_q/c_q$。因 $[\Lambda_q,u_q]^{\mathfrak h}=0$，两个流都满足 $\dot J_q=[J_q,M^s(q)]+c_q\partial_x M^s(q)$。将曲率 $\dot L^s-\partial_x M^s+[M^s,L^s]$ 乘 $\varphi/(2\pi)$，极点留数由此消失，零点因 $[j_i^s,J(\zeta_i)]=0$ 无极部，无穷远趋零，故平坦。但

$$
\dot\gamma_q=\gamma_q M^g(q)-M^h(q)\gamma_q-\epsilon_q u_q\gamma_q/c_q
$$

还含有限极点手征符号，两套平坦性方程都不含它。

## 两极点：怎样从缺陷相空间得到四个 WZW 场

§§7.1–7.3，pp. 11–15；附录 A.1、A.3。取 $G=SU(2)^2$，$H$ 为对角子群。$t_i=-i\sigma_i/2$，$X\cdot Y=-2\mathrm{Tr}(XY)$，故 $[X,Y]=X\times Y$。两因子配对相加，对角上为 $2X\cdot Y$，投影平方范数为 $|X\pm Y|^2/2$。令 $q=\mp1$ 各有单位 level，$\varphi=2z/(z^2-1)$，$\zeta=0,\ d=-2$，$\epsilon_{\pm1}=\beta=1,\ \epsilon_\infty=\alpha=-1$。依次用 $(1,2),(3,4)$ 标记两个极点的因子，群元、左流、右流分别记 $g_a,p_a,r_a$。以下 $a$ 作下标时为因子编号，独立出现时仍为乘子。写

$$
D_a=\operatorname{Ad}_{g_a},\quad \ell^a=g_a^{-1}dg_a,\quad \rho^a=D_a\ell^a,\quad
r_a=D_ap_a-\rho_x^a/(2\pi),\quad J_L=\sum_a p_a,\quad J_R=\sum_a r_a.
$$

$C_\infty=(\mathcal C/2,\mathcal C/2)$，$\mathcal C=J_L-J_R$。$j^g=-\pi(p_1-p_3,p_2-p_4)$，$j^h=-\pi(d_r,d_r)/2$，$d_r=r_1+r_2-r_3-r_4$。六个密度为

$$
\begin{array}{ll}
 q_1=\frac{\pi^2}2|p_3-p_1|^2,& \tau_{-1}=\frac14|r_1-r_2|^2,\\
 q_2=\frac{\pi^2}2|p_4-p_2|^2,& \tau_1=\frac14|r_3-r_4|^2,\\
 \tau_\infty=\frac14|p_1+p_3-p_2-p_4|^2,& q_h=\frac{\pi^2}4|d_r|^2.
\end{array}
$$

这里每个 $\mathfrak{su}(2)$ 的齐次不变量只有平方范数的幂及其倍数。左边按 $(13)(24)$ 配对，右边按 $(12)(34)$ 配对。两次用 $|u-v|^2=2(|u|^2+|v|^2)-|u+v|^2$，得到

$$
\begin{aligned}
\mathsf t_L&=(q_1+q_2)/\pi+\pi\tau_\infty=\pi\sum_a|p_a-J_L/4|^2,\\
\mathsf t_R&=q_h/\pi+2\pi(\tau_{-1}+\tau_1)=\pi\sum_a|r_a-J_R/4|^2,\\
\mathcal H_0&=\mathsf t_L+\mathsf t_R=\pi\sum_a(|p_a|^2+|r_a|^2)-\frac\pi4(|J_L|^2+|J_R|^2).
\end{aligned}
$$

共同仿射平移在减均值时消失，未用 $\mathcal C=0$。一阶作用量是 $S_1=\int dt\,\mathcal A(\dot\Phi)-\int d^2x(\mathcal H_0-a\cdot\mathcal C)$，$\mathcal A=-\int dx\sum_a p_a\cdot\theta_a+\mathcal A_{\rm mag}$，$\theta_a=g_a^{-1}\delta g_a$。$-\delta\mathcal A_{\rm mag}$ 为仿射项，局部可沿 $g_s=g^0e^{sY}$ 将二形式与 $\partial_s$ 缩并后从 0 到 1 积分，取负即得 (A.1)。

取共用辅助联络 $A_t,A_x$，这不是四个独立规范场。将 $\mathcal L_1$ 中的均值项及乘子项替为

$$
 A_t\cdot\mathcal C+A_x\cdot J-2|A_x|^2/\pi,\qquad J=J_L+J_R.
$$

配方得 $\pi|J|^2/8-2|A_x-\pi J/4|^2/\pi$ 加 $A_t\cdot\mathcal C$。因 $|J|^2+|\mathcal C|^2=2(|J_L|^2+|J_R|^2)$，作可逆移位 $A_t=a+\pi\mathcal C/8$ 后只比原密度多负平方，**离壳**成立。反过来固定 $A_\pm=A_t\pm A_x$，$\partial_\pm=\partial_t\pm\partial_x$，耦合为 $A_+\cdot J_L-A_-\cdot J_R$。每个 $p_a$ 的项为

$$
-2\pi|p_a|^2+p_a\cdot K_a,\qquad K_a=-\ell_-^a+A_+-D_a^TA_-.
$$

驻点给

$$
4\pi p_a=K_a,\qquad 4\pi r_a=-\rho_+^a-A_-+D_aA_+.
$$

代回 $|K_a|^2/(8\pi)$。其纯导数项与 $-|\ell_x^a|^2/(4\pi)$ 合为标准动能及 $-\ell_t^a\cdot\ell_x^a/(4\pi)$。对后一项对应的一形式 $\alpha=-\int\ell_x\cdot\theta\,dx/(4\pi)$，$\delta\ell_x=u'+[\ell_x,u]$ 及 Maurer–Cartan 方程给

$$
\delta\alpha(U,V)=\frac1{4\pi}\int(2u\cdot v'-\ell_x\cdot[u,v])dx,
\quad u=\theta(U),\ v=\theta(V).
$$

第一项与 $\delta\mathcal A_{\rm mag}$ 抵消，余项为 $\mathsf H(u,v,w)=-u\cdot[v,w]/(4\pi)$ 的 transgression。选 $dc_a^0=\mathsf H$，两势差为 $\delta\mathcal F_a$，只改时间端点。再把 $A_-\cdot\rho_-^a/(4\pi)$ 与 $A_-\cdot\rho_x^a/(2\pi)$ 相加，并消去单独的 $A_\pm$ 平方，得到

$$
\begin{aligned}
S_{\rm gWZW}=\sum_a\int d^2x\bigg[&\frac{|\ell_t^a|^2-|\ell_x^a|^2}{8\pi}+c_a^0(\partial_t g_a,\partial_x g_a)\\
&+\frac1{4\pi}\left(A_-\cdot\rho_+^a-A_+\cdot\ell_-^a+A_-\cdot(I-D_a)A_+\right)\bigg].
\end{aligned}
$$

共轭变分 $u=(I-D_a^T)\mu$ 下，利用 $D_a\partial_+\ell_-^a=\partial_-\rho_+^a$，前一行的变分乘 $4\pi$ 后为 $\int(\partial_+\mu\cdot\ell_-^a-\partial_-\mu\cdot\rho_+^a)d^2x$。后一行取 $\delta A_\pm=[A_\pm,\mu]+\partial_\pm\mu$ 正好抵消，假定 $\mu$ 在时间端点为零。按 $-\mathrm{Tr}$ 而非 $-2\mathrm{Tr}$ 计，四因子 level 各为 2，对角为 8；$\int_{S^3}\mathsf H=-4\pi$。§8 以 $c(k)=3k/(k+2)$ 算得 $4c(2)-c(8)=18/5$，不是从经典 Witt 括号读出的中心项。

## 九维截面与辛映射

共同共轭把 $g_3$ 的轴转至 $e_z$，把 $g_4$ 的轴转至 $xz$ 平面正 $x$ 侧。用 $\phi=(u,v,\chi,\psi,\vartheta)$ 写

$$
(g_1,g_2,g_3,g_4)=(e^{u\cdot t},e^{v\cdot t},e^{2\chi t_z},e^{2\psi n\cdot t}),\qquad n=(\sin\vartheta,0,\cos\vartheta),
$$

$|u|,|v|<2\pi$，三个角在 $(0,\pi)$。稳定子仅余无效中心。记上标 $\Sigma$ 为四项和，$M=\sum_a(I-D_a)$。由于 $w\cdot Mw=\frac12\sum_a|w-D_aw|^2$，两轴不平行使 $M$ 可逆。分别变分 $A_-,A_+$ 得

$$
 A_+=-M^{-1}\rho_+^\Sigma,\qquad A_-=M^{-T}\ell_-^\Sigma.
$$

代回的附加项是 $\mathcal K_{ij}\partial_-\phi^i\partial_+\phi^j/(4\pi)$，$\mathcal K_{ij}=\ell_i^\Sigma\cdot M^{-1}\rho_j^\Sigma$。故

$$
\begin{aligned}
4\pi g_{ij}&=\sum_a\ell_i^a\cdot\ell_j^a+\mathcal K_{ij}+\mathcal K_{ji},\qquad
4\pi(c_{ij}-c^0_{ij})=\mathcal K_{ij}-\mathcal K_{ji},\\
\mathcal L_9&=\tfrac12g_{ij}(\dot\phi^i\dot\phi^j-\phi'^i\phi'^j)+c_{ij}\dot\phi^i\phi'^j,\qquad P_i=g_{ij}\dot\phi^j+c_{ij}\phi'^j.
\end{aligned}
$$

给定 $(\phi,P)$，用 $\dot\phi=g^{-1}(P-c\phi')$ 求 $A_\pm$ 再求 $p_a,r_a$，就是 $\jmath$。求和给 $4\pi J_L=-\ell_-^\Sigma+4A_+-(4I-M^T)A_-=4(A_+-A_-)=4\pi J_R$，确实落在约束面。再由 (A.5) 得 $\jmath^*\mathcal A-\delta\mathcal F$ 的 $\delta\phi^i$ 系数为

$$
\begin{aligned}
&-\sum_a\ell_i^a\cdot p_a+\frac1{4\pi}\sum_a\ell_i^a\cdot\ell_x^a+c^0_{ij}\phi'^j\\
&=\frac1{4\pi}\left(\sum_a\ell_i^a\cdot\ell_t^a+\mathcal K_{ij}\partial_+\phi^j+\mathcal K_{ji}\partial_-\phi^j\right)+c^0_{ij}\phi'^j=P_i.
\end{aligned}
$$

所以 $\jmath^*\Omega=\int\delta\phi^i\wedge\delta P_i\,dx$，且端点全导数在 Legendre 变换中抵消，$\jmath^*\mathcal H_0=\frac12(P-c\phi')^Tg^{-1}(P-c\phi')+\frac12\phi'^Tg\phi'$。

**可逆性。** 附录 A.3 将一般 $\mathcal H_0$ 展成 $\tfrac12\langle\Gamma,\mathsf A\Gamma\rangle+\langle\mathsf B,\Gamma\rangle+\mathsf V$。设 $D_q=\operatorname{Ad}_{\gamma_q}$，$(\mathsf L a)_q=D_q^{-1}a-a$，$\rho=\sum_q c_q(\gamma'_q\gamma_q^{-1})^{\mathfrak h}$。一阶密度除磁项为

$$
-\tfrac12\langle\Gamma,\mathsf A\Gamma\rangle-\langle\Gamma,w+\mathsf L a\rangle+\langle a,\rho\rangle-\mathsf V,\qquad w_q=\gamma_q^{-1}\dot\gamma_q+\mathsf B_q.
$$

依次消去 $\Gamma=-\mathsf A^{-1}(w+\mathsf L a)$、$a=-(\mathsf L^*\mathsf A^{-1}\mathsf L)^{-1}(\mathsf L^*\mathsf A^{-1}w+\rho)$，两个逆都须存在。若 $\mathsf A>0$，速度 Hessian 是 $\mathsf A^{-1/2}$ 在两侧夹住到 $(\operatorname{im}\mathsf A^{-1/2}\mathsf L)^\perp$ 的投影，核恰为共同共轭。在本例 $\mathsf A/(2\pi)=\Pi+\mathcal D^T\Pi\mathcal D$，$\Pi$ 减去四项均值，$\mathcal D=\operatorname{diag}(D_a)$。在 $\phi_0=(0,0,\pi/2,\pi/2,\pi/2)$，前两个旋转为单位，后两个绕 $z,x$ 轴转 $\pi$。零向量须四项相同且为两转轴共同固定，故只能为零。$\mathsf L$ 也单射。这给出 $\phi_0$ 的 $C^0$ 邻域内的局部辛同构，不假定动量或空间导数小，不推出任意边界符号下都能消元。

**坐标检查。** 附录 B.1，pp. 21–22。令 $E_a,F_a$ 为 $\ell^a,\rho^a$ 在 $d\phi^i$ 下的矩阵。指数坐标 $w=u,v$ 上 $E(w)=\int_0^1e^{-s[w]_\times}ds$，$F(w)=E(-w)$，$[w]_\times v=w\times v$。$c_a^0=-(r-\sin r)\iota_w d^3w/(2\pi r^3)$，$r=|w|$，故 $dc_a^0=-\sin^2(r/2)d^3w/(\pi r^2)$；后三角度只参数化一条线和一个平面，其上相应势拉回为零。在 $\phi_0$，$\ell^3=\rho^3=2e_zd\chi,\ \ell^4=2e_xd\psi-2e_yd\vartheta,\ \rho^4=2e_xd\psi+2e_yd\vartheta$，$M^{-1}=\operatorname{diag}(1/2,1/4,1/2)$。代入得到

$$
\det(2\pi g_0)=2,\qquad 4\pi c|_0=(du_2+dv_2)\wedge d\vartheta.
$$

求 $dc$ 必须先微分再取值。以 $N=M^{-1}$，$\partial_iN=N\sum_a D_a[\ell_i^a]_\times N$，对 $4\pi(c-c^0)=\ell_r^\Sigma\wedge\rho_s^\Sigma N_{rs}$ 使用 $d\ell^a(U,V)=-\ell^a(U)\times\ell^a(V)$ 和相反号的右式。写 $\nu_r=N_{rr}|_0$，则 $4\pi(dc)_{123}|_0=-1-2\sum\nu_r-2\sum_{r<s}\nu_r\nu_s=-9/2$。用此法在有理数上重算全部 84 个递增指标分量，非零的 16 个与 (B.7) 一致。

## 六个手征输运方程与截面补偿

§7.4、附录 B.2–B.3，pp. 15–16、22–24。任一加权平方项可写作 $F=\pi|b|^2/(s\cdot s)$，$b=\sum_a s_aj_a$，$j=p,r$。$\{b,b\}$ 的中心系数为 $\sigma(s\cdot s)/(2\pi)$，$\sigma_p=-1,\ \sigma_r=1$。两槽各缩并 $2\pi b/(s\cdot s)$，交换子仍在对角线上消失，得到 $\{F(x),F(y)\}=\sigma(F(x)+F(y))\delta'_{xy}$。不同项对易，故 $\partial_+(q_1,q_2,\tau_\infty)=0$，$\partial_-(q_h,\tau_{-1},\tau_1)=0$。

由 $-4\pi(p_a-J_L/4)=E_a^\perp\partial_-\phi$，其中 $E_a^\perp=E_a+(D_a^T-I)Y,\ Y=M^{-T}E_\Sigma$，求平方和。交叉项为 $(F_\Sigma-E_\Sigma)^TY+Y^T(F_\Sigma-E_\Sigma)$，纯补偿项 $Y^T(M+M^T)Y$ 恰消去其中两项，故 $\sum(E_a^\perp)^TE_a^\perp=4\pi g$。右侧用 $F_a^\perp=F_a+(D_a-I)M^{-1}F_\Sigma$ 得同一矩阵。$E_a^\perp w=0$ 意味着 $E_aw=(I-D_a^T)Yw$ 是共同共轭，截面横截性给 $w=0$，所以整个坐标片上 $g>0$。于是

$$
\mathsf t_{L,R}=\tfrac14 g_{ij}\partial_{\mp}\phi^i\partial_{\mp}\phi^j,\quad
\mathcal E=\mathsf t_L+\mathsf t_R,\quad \mathcal P=\mathsf t_R-\mathsf t_L=P_i\phi'^i.
$$

反对称势不贡献 $\mathcal P$。符号也可由 $P_{\rm tr}=\pi\int\sum_a(|r_a|^2-|p_a|^2)dx$ 核对：$\{g_a,P_{\rm tr}\}=2\pi(g_ap_a-r_ag_a)=g_a'$，$\int\mathcal Pdx-P_{\rm tr}=\pi\int J\cdot\mathcal Cdx/4$，两者在商上生成同一平移。

原流 $k_a=g_a^{-1}X_F g_a=-V_a-D_a^TU_a$ 未必切于截面。加上 $(I-D_a^T)\mu$ 得 $\widehat k_a$，令 $\widehat k_{3x}=\widehat k_{3y}=0$ 先解 $\mu_{x,y}$（行列式 $4\sin^2\chi$），再令 $(\sin\psi\,\partial_\vartheta n+\cos\psi\,e_y)\cdot\widehat k_4=0$ 解 $\mu_z$（分母 $2\sin\psi\sin\vartheta$）。例如 $F=I_{-1,1}$ 有 $U_1=-U_2=(r_1-r_2)/2$，其余梯度全零，故 $\mu=0$，$X_F u=-E(u)^{-1}D_1^T(r_1-r_2)/2$。这个流确实改变物理坐标。

附录 B.3 给更直接的解族。取 $u=-v=e_z[h_R(t+x)+h_L(t-x)]$，三个角固定在参考点，剖面光滑周期且振幅小。此时 $A_\pm=0$，$p_1=-p_2=-h_L'e_z/(2\pi)$，$r_1=-r_2=-h_R'e_z/(2\pi)$，其余为零。两组对易流各作自由输运，群方程给 $\dot h=h_L'+h_R'$。于是

$$
 q_1=q_2=(h_L')^2/8,\quad \tau_\infty=(h_L')^2/(4\pi^2),\quad
 \tau_{-1}=(h_R')^2/(4\pi^2),\quad q_h=\tau_1=0.
$$

固定 $h_L$ 改变 $h_R$ 时，$\Gamma$ 不变、$\Delta=0$，能量却改变了 $\int (h_R')^2dx/(2\pi)$ 相对于 $h_R=0$ 的贡献。这也从解而非括号证明了两流不分离物理态。

## Wilson 迹在流代数上是 Casimir，在物理相空间上不是

§7.5，pp. 16–17；附录 C，pp. 24–25。$L^g(\pm1)$ 的四个块为 $L_a=2\pi p_a$。略去编号，$\partial_x U(x,y)=-L_a(x)U(x,y)$，$U(y,y)=1$。取 $\mathcal W=\mathrm{Tr}_{\mathbf2} U(L,0)$，周期的 $SU(2)$ 规范提升只共轭 monodromy；反周期提升会翻转基本表示迹的号，此时 $\mathcal W^2-1$ 才是伴随迹。$2\pi r=gL_ag^{-1}-g'g^{-1}$ 和 $g(L)=g(0)$ 使右流不给新的四个迹。

在路径有序积中插入一次 $\delta p$，循环移动矩阵，令 $T(x)=U(x,0)U(L,x)$，则

$$
\delta\mathcal W=-2\pi\int\mathrm{Tr}(T\delta p)dx=\int V\cdot\delta p\,dx,\quad
 V=\pi(T-\tfrac12\mathrm{Tr}(T)\mathbf1).
$$

$T'=[T,2\pi p]$，故 $V$ 光滑周期且 $X_{\mathcal W}p=[V,p]-V'/(2\pi)=0$。它固定所有 $p_b,r_b$，于是与四迹、所有局部荷、约束及 $H_0$ 对易。但 $X_{\mathcal W_a}g_b=-\delta_{ab}g_bV_a$。当 $|\mathcal W_a|<2$ 且其余三个群元无共同无穷小稳定子时这个运动无法被共轭消除。若 monodromy 为 $\pm\mathbf1$ 则 $V=0$。

**独立性只在齐次商上证明。** 取场及乘子空间常数。平移不变泛函在此的梯度恒定，等于限制后导数的 $1/L$；二形式也带 $L$，故先取括号再限制与先限制再取齐次括号一致。磁项消失，$r_a=D_ap_a$，$\mathcal A_{\rm hom}=-L\sum p_a\cdot\theta_a$。正则商 $(T^*SU(2))^4/\!/_{0}SU(2)$ 维数 $24-2\cdot3=18$。$Q_{f,m}=L^{1-m}Q_{f,1}^m$，且 $\mathcal P=0$ 给

$$
\tau_{-1}+\tau_1-\tfrac12\tau_\infty=\frac{q_1+q_2-q_h}{2\pi^2}.
$$

所以局部积分至多五个独立。定义 $C_a=|p_a|^2/2$，$C_{ij}^{L,R}=|j_i+j_j|^2/2$（分别取 $p,r$），$C_{\rm tot}=|J_L|^2/2$。两棵树各自的部分和集合嵌套或不交；嵌套时括号正比于 $J_S\cdot(J_S\times J_T)=0$。左右对易。取以下九个二次量，顺序为

$$
(C_1,C_2,C_3,C_4,C_{13}^L,C_{24}^L,C_{\rm tot},C_{12}^R,C_{34}^R).
$$

在 (C.4)–(C.5) 取 $D_{1,2,3}$ 分别为沿 $x,y,z$ 轴正转 $\pi/2$，$D_4(x,y,z)=(z,x,y)$，

$$
(p_1,p_2,p_3,p_4)=((-3,5,-6),(7,2,1),(-2,-1,2),(-1,-1,2)).
$$

得到 $J_L=J_R=(1,5,-1)$。固定群元，以四个三维动量为列。前三行取块 $(I-D_a)_a$；每个左平方和对应一行，在 $a\in S$ 的块填 $(\sum_{b\in S}p_b)^T$，其余填零；右平方和则填 $(\sum_{b\in S}r_b)^TD_a$。例如 $C_{12}^R$ 的前两块是 $(-2,-2,-8),(2,8,-2)$。依此从旋转和动量重建矩阵，在 Sage 有理数域算得 $\det=-584720$，秩 12，与 (C.6) 相符。故在 $\ker d\mathcal C$ 上余下九行独立，且都消去规范切向，独立性传到商上。

在 $\sin(\pi L\sqrt{2C_a})\ne0$ 时由 $\mathcal W_a=2\cos(\pi L\sqrt{2C_a})$ 局部求回 $C_a$；再由五个积分除以 $L$，解得

$$
\begin{aligned}
C_{13}^L&=2(C_1+C_3)-q_1/\pi^2,&C_{24}^L&=2(C_2+C_4)-q_2/\pi^2,\\
C_{12}^R&=2(C_1+C_2-\tau_{-1}),&C_{34}^R&=2(C_3+C_4-\tau_1),\\
C_{\rm tot}&=2(C_{13}^L+C_{24}^L-\tau_\infty).
\end{aligned}
$$

共同缩放动量 $p_a\mapsto sp_a$ 保留约束，行列式乘 $s^9$，可避开所有共振点。指定手征性下 $H_{\rm hom}=2\pi L(2\sum C_a-C_{\rm tot}/2)$；改固定权重仍是上述二次量的线性组合。因此正则开集上有九个独立对易积分，局部满足 Liouville 判据。这里没有证明公共水平集紧致，也没有把齐次秩计数推广到场论。

## 切成区间后，哪些等式还成立？

以下沿 `Drafts/Sewing-compatible gravitational energy/formalism.md` (4)–(5)、(17)、(22) 做一个区域计算，不是作者声称的四维边界约化定理。取 $S_9$ 为局部离壳作用量，固定同一截面与二形式势。文中的 $\Omega=-\delta\mathcal A$ 与本地 $\Omega_{\rm HW}=\delta\theta_\Sigma$ 相反；$\theta_\Sigma=\int P_i\delta\phi^i dx$ 时 $\Omega_{\rm HW}(\delta,X_F)=\delta F$，所以 Hamilton 流不用改号。

在 $[t_1,t_2]\times[l,r]$ 取 $dt\wedge dx$ 定向，无附加壁项。直接变分 (7.18) 得

$$
\Theta=P_i\delta\phi^i dx+B_i\delta\phi^i dt,\qquad
B_i=g_{ij}\phi'^j+c_{ij}\dot\phi^j=-\partial\mathcal L_9/\partial\phi'^i.
$$

故 $c_{\rm HW}=0,\ \beta=B_i\delta\phi^i dt$，取壁的诱导定向，$r$ 端为 $-dt$。固定 Dirichlet 源或令 $B_i=0$ 可使壁项消失；源可变时须保留 $\delta\beta=\delta B_i\wedge\delta\phi^i dt$。由 $d\delta\Theta=0$ 及输运方程分别有

$$
\Omega_{\rm HW}(t_2)-\Omega_{\rm HW}(t_1)=\int_{t_1}^{t_2}[\delta B_i\wedge\delta\phi^i]_l^r dt,\quad
\frac d{dt}\int_l^r\mathcal E dx=[\mathcal P]_l^r=[B_i\dot\phi^i]_l^r.
$$

前者是辛通量，后者是能量流。对手征密度另有 $d\int_l^r f^m dx/dt=\sigma[f^m]_l^r$。直接截断缺陷荷也会出问题：$\delta\Lambda=\operatorname{Ad}_\gamma(\eta-\mathscr D_q\xi)$ 中积分分部留下

$$
\delta I_{q,m}\big|_{\rm end}=-c_q[\langle\operatorname{Ad}_\gamma^{-1}(m\tau_q^{m-1}u_q),\xi\rangle]_l^r.
$$

故不能把 (5.14) 的全导数直接改成端点差，称为区间 Poisson 括号；例如 $m=n$ 时那样会得到一般非零的自括号。须先选使生成元可微且流切于允许数据的边界条件或补充边界系统。

还有一个独立的 corner 检验。令靶空间势 $c\to c+d\lambda$，$\mathcal L_9$ 的变化为 $\partial_t(\lambda_i\phi'^i)-\partial_x(\lambda_i\dot\phi^i)$。于是

$$
\Delta\int_l^rP_i\delta\phi^i dx=\delta\int_l^r\lambda_i\phi'^i dx-[\lambda_i\delta\phi^i]_l^r.
$$

若要保持原来的壁问题，须同时取 $\Delta\ell=-\lambda_i\dot\phi^i dt$。此时 $\Delta(\Theta+\delta\ell)|_{\rm wall}=-d(\lambda_i\delta\phi^i)$，故 $\Delta c_{\rm HW}=-\lambda_i\delta\phi^i$。在 $\theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c_{\rm HW}$ 中端点项抵消，只剩场空间恰当项，辛形式不变。透明拼接要匹配同一光滑 collar 上的场、响应、截面及势的过渡数据，内部壁的定向相反才使这些端点与通量逐项相消。只匹配两套 Gaudin 流连上面的 $h_R$ 都不能确定，更不足以支持这种拼接。

这一计算限于局部约化后的二维模型。四维 bulk 到缺陷的完整 Dirac 约化仍取自 Stedman，未重建带空间端点的四维变分问题；全局 WZ 势、非平凡提升扇区、一般场的积分完备性与量子化均不由上述局部辛映射保证。
