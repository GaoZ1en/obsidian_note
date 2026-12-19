---
paper id: 2612.11897v1
title: The Holographic Weyl-Carroll Anomaly
authors:
  - Arnaud Delfante
  - Simon Pekar
  - Matthieu Vilatte
  - Tom Wetzstein
publication date: 2026-12-07T19:00
abstract: |-
  The authors classify local diffeomorphism, Weyl and Carroll boost anomalies of torsion-free two-dimensional conformal Carroll backgrounds. They relate their descent to the BMS3 central extensions and fix the realized mixed anomaly by holographic renormalization of three-dimensional flat Einstein gravity in two gauges.
comments: "42 pages + 23 pages of appendices"
url: https://arxiv.org/abs/2612.11897v1
summary: "用同一混合反常追踪零无穷远辛势、有限反项与 BMS3 角荷归一化；平极限和更换反常代表不能交换。"
tags: []
---

# 从两个连接上曲率到零无穷远的中心荷

作者要解释的不只是为何平直三维 Einstein 引力给 $c_M=3/G$，而是：让零无穷远的**源**离开 Bondi 标架时，什么局域 Ward 反常会在固定标架后留下这个荷代数？答案是 mixed Weyl–Carroll 类，而非单独的 boost 或 Weyl 反常。下面页码均指 [v1](https://arxiv.org/pdf/2612.11897v1)；所引 PDF 页与印刷页相同。设空间截面为正向的 $S^1$（$\phi\sim\phi+2\pi$）；在时间方向紧支撑或分开保留端盖项。这里的背景 boost 平移时钟一形式，不是有限零面的法丛 $SO(1,1)$ boost。

## 固定扭率，不固定两个连接（§§2.1–2.3，pp. 5–12）

$e^0$ 为时钟，度规是 $e^1\otimes e^1$，$e_M$ 是对偶向量。取 $v=e^0\wedge e^1$，$de^0=-\varphi v$、$de^1=\theta v$；故 $[e_0,e_1]=\varphi e_0-\theta e_1$。$\delta e^0=\mathcal L_\xi e^0-\sigma e^0-\lambda e^1$，$\delta e^1=\mathcal L_\xi e^1-\sigma e^1$。Weyl 与 boost 连接分别为 $A,\omega$，内变换为 $d\sigma,d\lambda$。$T^0=de^0+\omega\wedge e^1+A\wedge e^0=0$ 与 $T^1=de^1+A\wedge e^1=0$ 只固定 $A_0=-\theta$ 和 $\omega_0-A_1=\varphi$；先不要把 $\omega$ 设为零。记 $F=dA$、$R=d\omega$。

BRST 的号差按 (2.7)–(2.21)：总次数是 form + ghost，$sd=-ds$；$\widehat\sigma,\widehat\lambda$ 是独立内 ghost，而 $\sigma=\widehat\sigma+\iota_\xi A$、$\lambda=\widehat\lambda+\iota_\xi\omega$ 是 dressing 后的 ghost。用 $\widehat d=d+\widehat s$ 把连接延拓为 $\widehat A=A+\widehat\sigma$、$\widehat\omega=\omega+\widehat\lambda$。要求延拓曲率无 ghost 分量即给出 $\widehat s A=-d\widehat\sigma$、$\widehat s\omega=-d\widehat\lambda$、$\widehat s\widehat\sigma=\widehat s\widehat\lambda=0$；扭率的 ghost-one 部分给出上述标架变换的内部分。用 $\exp(\iota_\xi)$ 共轭将 $\widehat d$ 变成 $\widetilde d=d+s$，把 $e^M$ 变成 $e^M+\xi^M$。此时扭率 ghost-two 部分分别为 $s\xi^0=-\lambda\xi^1-\sigma\xi^0$ 与 $s\xi^1=-\sigma\xi^1$；回到坐标即 $s\xi^a=\xi^b\partial_b\xi^a$。

一致反常是满足 $s\Delta_2^1=d\Delta_1^2$ 的局域二形式，商去 $s$-变分与全导数。两个内生成元交换，故对称配对给 $a_1 R^2+a_2 F^2+a_3 F\wedge R$；用延拓连接转置，取总三形式的 ghost-one 部分，得到 $a_1\widehat\lambda R+a_2\widehat\sigma F+a_3\widehat\sigma R$。闭合用的是 horizontality 后普通四形式在二维消失；**线性独立和穷尽**另需 Appendix D。混合项的两个代表来自同一个恒等式：

$$\widehat d(\widehat\omega\wedge\widehat A)=\widehat A\wedge R-\widehat\omega\wedge F.$$

因此在 ghost-one 阶只差 $\widehat s(\omega\wedge A)$ 与全导数。为了下降到截面，保留 ghost 的导数：$A\wedge d\widehat\lambda=\widehat\lambda F+d(\widehat\lambda A)$，$\widehat s(A\wedge d\widehat\lambda)=-d(\widehat\sigma d\widehat\lambda)$。全 $s$ 另给 $-d\iota_\xi(A\wedge d\widehat\lambda)$；故按 $s\Delta_2^1=d\Delta_1^2$ 取下降式时有整体负号。另两项分别换成 $A\wedge d\widehat\sigma$、$\omega\wedge d\widehat\lambda$。在缝合的有限区间不能先丢掉这个全导数；例如 $d(\widehat\lambda A)$ 要留下有向截面差。

## 把反常移入微分同胚（§2.4；Apps. B、D）

工作在 $e^0=N(du+\kappa d\phi)$、$e^1=\rho(d\phi+\mu du)$ 的可逆标架补丁，$N,\rho>0,1-\kappa\mu\ne0$。令 $\widetilde E^0=\widetilde e^0/N$、$\widetilde E^1=\widetilde e^1/\rho$，$\widetilde{\mathcal E}^0=(N/\rho)(\widetilde E^0-\kappa\widetilde E^1)$。把空间扭率与 $\partial_\phi$ 缩并可解出 $\widetilde A=-\widetilde d\ln\rho+\partial_\phi\widetilde E^1+(A_\phi+\partial_\phi\ln\rho)\widetilde E^1$；代回得 $\widetilde d\widetilde E^1=\widetilde E^1\partial_\phi\widetilde E^1$。时间扭率同样用于解 $\widetilde\omega$，其代表由 $\partial_\phi\widetilde{\mathcal E}^0+(A_\phi+\partial_\phi\ln\rho)\widetilde{\mathcal E}^0$ 及沿 $\widetilde E^1$、$-\widetilde d(N\kappa/\rho)$ 的项组成；那一 exact 项包住独立 boost ghost。代回后 $\widetilde d\widetilde{\mathcal E}^0=\widetilde E^1\partial_\phi\widetilde{\mathcal E}^0+\widetilde{\mathcal E}^0\partial_\phi\widetilde E^1$。用这两条式子把 (2.45) 中的连接消去或移入 exact 项，混合总三形式留下 $-\widetilde E^1\partial_\phi\widetilde{\mathcal E}^0\partial_\phi^2\widetilde E^1$。其二形式为 (2.76)，系数

$$ (\xi^\phi+\mu\xi^u)\partial_\phi^3\mathcal E^0_u+\mathcal E^0_u\xi^u\partial_\phi^3\mu,\qquad \mathcal E_u^0=(N/\rho)(1-\kappa\mu). $$

纯 Weyl 给空间 Beltrami 项 $2\partial_\phi\mu\,\partial_\phi^2(\xi^\phi+\mu\xi^u)$，与 Appendix B 的二维 Riemannian 构造类似；纯 boost 项仍带 $R_{u\phi}$。只有前两项能完全只用标架源写。含坐标分量的反项不是协变反项。

穷尽性的依赖是 Appendix D：在可缩补丁上允许任意有限阶 jet、平滑的零阶可逆 coframe 系数与正阶 polynomial。先以扭率消去反对称 coframe jets，以曲率消去反对称连接 jets，余下对称 jets $U$ 与 $\widetilde d U$ 作可缩对；纤维径向同伦把这些对从全上同调移去。余下四个总一形式与曲率及其对称协变导数（反对称导数依曲率交换子降阶）。Weyl 权算符是 $\{\widetilde d_{\rm red},\partial/\partial\widetilde A\}$，非零权闭项可除以其权数而写成 exact；不是先假定任意光滑源可拆成权本征态。零权总三次仅四个 $\widetilde A\widetilde F,\widetilde A\widetilde R,\widetilde\omega\widetilde F,\widetilde\omega\widetilde R$；可作反项的零权二次中唯有 $\widetilde A\wedge\widetilde\omega$ 有非零像，且像是两个混合项之差。Sage 复核了该有限商的秩。论文分别规约协变内复形和全复形，并由下降同构得到三维空间；这里未逐 jet 重做可缩对的双向重建，也没有涉及全局反常。

## Bondi 截面：先验下降，再验中心性（§2.5，pp. 19–23；App. C）

在 $e^0=du,e^1=d\phi$，要求两个标架的变分为零得到 $\xi^\phi=Y(\phi),\ \xi^u=T(\phi)+uY'(\phi),\ \widehat\sigma=Y',\ \widehat\lambda=T'+uY''$。坐标 BRST 给 $sY=YY'$，$sT=TY'+YT'$。截面下降式中的场无关投影**不是**自动的链映射；用周期性与 Jacobi 检查投影后的项。按 (2.93)–(2.100)，混合系数是 $a_3\int Y'T''d\phi$（$u\int Y'Y'''=0$，奇 ghost）；纯 Weyl 是 $a_2\int Y'Y''d\phi$。展开 $e^{im\phi}$ 得 $(im)(in)^2\cdot2\pi\delta_{m+n,0}=-2\pi i m^3\delta_{m+n,0}$。$YY$ 的编码有 $1/2$，而 $YT$ 没有，故 $c_L=48\pi a_2,\ c_M=24\pi a_3$。非平凡性可在 $m+n=0$ 看出：挪动零模产生的是 $m$，不是 $m^3$。

Sage 对 $m+n+p=0$ 的三项式 $\sum_{\rm cyc}(m-n)(m+n)^3$ 验到零，直接对应 $LLL$ 和 $LLM$ 的 CE 恒等式。纯 boost 候选在 $u=0$ 给 $\int T'T''$，试图产生 $MM$ 项。$[M,M]=0$ 使上述循环和缺一项，在 $(m,n,p)=(1,2,-3)$ 的 $LMM$ 上（抽掉共同系数）剩 $-27+32=5$；因此不是中心扩张。这并没有令 $a_1$ 的背景反常成为平凡类。

## 从 Einstein 辛势读两个规范的响应（§§3.1–3.3，pp. 24–34；App. A）

CNU 取 $g_{rr}=0,g_{ra}=-e^0_a,\partial_r e^M=0$。$R_{rr}=0$ 令 $\sqrt{g_{11}}$ 对 $r$ 仿射，固定斜率与原点即 $g_{11}=r^2$；接着 $R_{r1}$、$R_{11}$ 决定其余径向项。取 $\omega=0$，$A=-\theta e^0-\varphi e^1$。用 $de^0,de^1$，$dA=[e_1(\theta)-e_0(\varphi)]v=-\mathcal Fv$，其中 $\theta\varphi$ 两项抵消。度规 (3.9) 是 $-2e^0(dr-rA)+r^2(e^1)^2+8\pi G e^0(Me^0+Je^1)$（乘积对称化）。余下约束 (3.10) 为 $(e_0+2\theta)M=-(e_1+2\varphi)\mathcal F/(4\pi G)$、$(e_0+2\theta)J=(e_1+2\varphi)M$。因此 $M,J$ 是响应，不是另两件 Dirichlet 源。Appendix A 的 $\mathfrak{iso}(2,1)$ Chern–Simons 重建用 Einstein 配对 $\langle J_I,P_J\rangle=\eta_{IJ}$；special conformal 参数 $Z^0,Z^1$ 改变 $\omega$ 的两个分量并伴随 $\delta A=-Z^1e^1$，不改变 coframe，解释了两套 composite 连接的关系。

取论文 (3.42)–(3.49) 的重整化：$B_{\rm CNU}=[r\theta/(8\pi G)-M/2]v$；角一形式含线性 $r\iota_{\delta e_0}v/(16\pi G)$ 和有限 $\iota_{\varphi\delta e_1-(\delta\varphi)e_1}v/(16\pi G)$，此处被缩并的是**对偶向量**的变分。源势 $\Theta_{\rm CNU}=(\mathcal J_M^a\delta e_a^M)v$ 的系数为

$$\mathcal J_0=-\tfrac12 M e_0-\tfrac{\mathcal F}{8\pi G}e_1,\qquad \mathcal J_1=-\tfrac12 J e_0+\tfrac12 M e_1.$$

代入 coframe 变换，微分同胚一项由 $\mathcal J_M^a e_b^M\partial_a\xi^b+\mathcal J_M^a\xi^b\partial_b e_a^M$ 给出：分部积分后 $\mathcal W_b=v^{-1}\partial_a(v\mathcal J_M^a e_b^M)-\mathcal J_M^a\partial_b e_a^M$（此处 $v$ 在分量中读作体密度）。投影到 $e_0$ 时，$de^0(\cdot,e_0)=\varphi e^1$、$de^1(\cdot,e_0)=-\theta e^1$；与 $\operatorname{div}e_0=\theta,\operatorname{div}e_1=\varphi$ 合并得 $\mathcal W(e_0)=-\tfrac12(e_0+2\theta)M-(e_1+2\varphi)\mathcal F/(8\pi G)$，由体约束消失。$e_1$ 投影同理给第二条约束。trace 为零，而 boost 系数 $\mathcal J_0^a e_a^1=-\mathcal F/(8\pi G)$。于是按论文 $\mathcal A=-\delta S_{\rm ren}$ 的定义，$\mathcal A_{\rm CNU}=(8\pi G)^{-1}\int\lambda F$；若记的是 $\delta S_{\rm ren}$ 则有反号。

BW 取 $e^0=e^{2\beta}du,e^1=e^\psi(d\phi-Udu)$，保留仿射原点 $\mathcal H$（$\sqrt{g_{\phi\phi}}=e^\psi(r-\mathcal H)$）；用 $\bar r=r-\mathcal H$ 和 (3.27)–(3.28) 把动量与 CNU 对齐。$\theta=e^{-2\beta}(\dot\psi+U\psi'+U')$、$\varphi=2e^{-\psi}\beta'$，$v=\mathcal D\,du\wedge d\phi$、$\mathcal D=e^{2\beta+\psi}$。在保持 $e^0_\phi=0$ 的切片上，$\xi=f\partial_u+g\partial_\phi$ 必须伴随 $\lambda_\xi=e^{2\beta-\psi}f'$，不是独立 boost。这里用 $\alpha=1$ 处方 (3.54) 去径向发散，顺序是先在固定 $\ell$ 去 cutoff，再取平极限；角势 (3.55) 中 $-e^\psi(r_c-\mathcal H)\delta\beta\,d\phi/(8\pi G)$ 的有限 $\mathcal H$ 部分不能随发散项一起忘掉。局域 Dirichlet 势 (3.60) 配对 $(\delta\beta,\delta\psi,\delta U)$，不配对 $\delta\mathcal H$；这不等于说角荷里没有 $\mathcal H$。

模端点项，BW 与 CNU 切片上的作用量差为 $Z_{\rm fin}=(16\pi G)^{-1}\int\varphi^2 v$。有限位置的连接可选 $A_{\rm BW}=-\theta e^0,\omega_{\rm BW}=\varphi e^0$，所以 $R_{\rm BW}=-[e_1(\varphi)+\varphi^2]v$。由 $\delta_\sigma\varphi=\sigma\varphi-e_1(\sigma)$ 与 $\delta_\lambda\varphi=(e_0+\theta)\lambda$，分部积分分别给 $\delta_\sigma Z_{\rm fin}=-\int\sigma R_{\rm BW}/(8\pi G)$、$\delta_\lambda Z_{\rm fin}=-\int\lambda e_0(\varphi)v/(8\pi G)$。因此 BW 的 Weyl 项总是与补偿 boost 项配对：

$$\mathcal A_{\rm BW}=\frac1{8\pi G}\int\big[\sigma R_{\rm BW}+\lambda_\xi e_1(\theta)v\big].$$

对后一项积分 $f'$，即 $\mathcal W^{\rm BW}_b\simeq-\delta^u_b\partial_\phi(e^{4\beta}e_1(\theta))/(8\pi G\mathcal D)$。它不是在 BW 上独立重算的 boost Ward identity，而是 $\delta e^0_\phi=0$ 约束对源变分的结果。

## 有限改进与不交换的平极限（§3.4，pp. 35–38）

在 BW 切片置 $E=e^{2\beta-\psi}=\mathcal E_u^0$、$\mu=-U$，先加 $\delta_{\rm red}Z_{\rm fin}$ 到 $\mathcal A_{\rm BW}$，余下 $Ef'[U''-\partial_\phi((\partial_u+U\partial_\phi)\ln E)]/(8\pi G)$ 的积分。再取 $Z_{\rm diff}=-(16\pi G)^{-1}\int(E')^2/E\,du\,d\phi$。它的 Euler 变分系数（抽出 $1/(8\pi G)$）是 $(\ln E)''+[(\ln E)']^2/2$。由 (3.34) 有 $\delta E=f\dot E+gE'+E(\dot f-g'+2Uf')$；分部积分后 $g$ 的系数是 $E'''$，$f$ 的是 $-UE'''-EU'''$。Mathematica 用任意平滑 $E>0,U$ 直接复算了这两个局域系数和 $Z_{\rm diff}$ 的变分；所得正是 (2.76) 的 mixed 代表。若切片有边，要另保留变分中的 $-\partial_\phi(E'\delta E/E)$ 与时间端点项。

反过来要求只有 trace 反常时，Wess–Zumino 要求系数 $X$ 是 boost 不变的协变标量；对 coframe 的二阶、Weyl 权二部分，$\delta_\lambda\theta=0$，$\delta_\lambda\varphi=(e_0+\theta)\lambda$，因此独立的二阶 $\lambda$ 导数先排除 $e_M(\varphi)$，一阶导数再排除 $\varphi^2,\theta\varphi$，剩下 $c_1 e_0(\theta)+c_2\theta^2$（$e_1(\theta)$ 随 $\delta e_1=\lambda e_0$ 变化）。Weyl 两次变分反对称部分与 $(c_1-c_2)\int v\theta[\sigma_2e_0(\sigma_1)-\sigma_1e_0(\sigma_2)]$ 成正比。$c_1=c_2$ 时，利用 $\delta_\sigma\theta=\sigma\theta-e_0(\sigma)$ 和体散度，余下的纯 trace 项是 $\delta_\sigma\int v\theta^2/2$，因而平凡；$[e_0(\theta)+\theta^2]v=d(\theta e^1)$。这个 no-go 用的是 *composite* 源，不能和 §2.3 的独立连接等同。

AdS 对比明确给出失败的极限：有限 $\ell$ 的 Lorentz coframe 为 $(e^0/\ell,e^1)$，$\ell\Omega_\ell=\varphi e^0+\ell^2\theta e^1$。$\delta_\lambda e^1=-\ell^{-2}\lambda e^0$ 使 $\delta_\lambda\theta=\ell^{-2}(e_1+\varphi)\lambda$。所以 (3.85) 中 $-\ell^2\theta^2 v/(16\pi G)$ 虽发散，boost 变分却有限，积分后给 $+\int\lambda e_1(\theta)v/(8\pi G)$；这恰是先取平极限再改进所得 $Z_{\rm fin}$ 所缺的一项。xAct 分量内核对任意可逆二标架检验了 $F,R_{\rm BW}$、Weyl/boost 下的 coframe 标量变分（含 $\ell^{-2}$）及 $d(\theta e^1)$。这里没有把完整 $r$ 展开或两个处方的原始 cutoff 消减重新算一遍。

## 角荷作归一化检验（§3.5，pp. 39–40）

在 Bondi 标架，$M=M_0(\phi),J=J_0+uM_0'$，$f=T+uY'$。论文取 $Q[T,Y]=\tfrac12\int(fM+YJ)d\phi$；时间部分是 $u(YM_0)'/2$，故闭圆上守恒。用 $[Q_1,Q_2]=\delta_2 Q_1$；(3.91) 中 $\delta M$ 与 $\delta J$ 的非齐次部分分别为 $-Y'''/(4\pi G)$、$-f'''/(4\pi G)$。代回后 $u$ 项正是 $-(u/8\pi G)(Y_1Y_2''')'$，余下分部积分给

$$K(1,2)=\frac1{8\pi G}\int_0^{2\pi}(Y_1'T_2''-Y_2'T_1'')d\phi.$$

从 $\mathcal A$ 的归一化有 $a_3=1/(8\pi G),a_1=a_2=0$；此 $K$ 是上面 $a_3\int Y'T''$ 的极化，给 $[L_m,M_n]$ 的中心项 $-im^3\delta_{m+n,0}/(4G)$，Mathematica 复算模系数和 $c_M=3/G$。把 Minkowski 的 $Q[1,0]=-1/(8G)$ 从 $M_0$ 模减去才是 $m^3-m$。这一步是在固定 Bondi 源后做的，与一般源上的“反常密度非零”不同。

用于区域 CPS 时，可直接借用 (3.42) 的 $\Theta_{\rm ren}=\Theta_{\rm EH}+\delta B+dC$ 与两个 $Z$ 的变分。若手头的角改进记为 $-dC_{\rm vault}$，应取 $C_{\rm vault}=-C$，而不是照抄上面的角一形式。改变 $B$ 的 finite 部分会改 Ward 响应；改变 $C$ 会给切面辛结构的有向贡献，不能只在整个圆柱积分相等就认定两个区域辛势相等。先做这个比较，再固定背景将下降式限制到截面，才不会误把零通量、荷可积性或中心项三件事混为一谈。微观边界量子理论及任意有限角的实际荷代数并未由这里的局域反常匹配构造出来。
