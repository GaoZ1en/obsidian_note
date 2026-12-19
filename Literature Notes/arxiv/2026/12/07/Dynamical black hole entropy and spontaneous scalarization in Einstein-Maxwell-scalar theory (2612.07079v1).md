---
paper id: 2612.07079v1
title: Dynamical black hole entropy and spontaneous scalarization in Einstein-Maxwell-scalar theory
authors:
  - Wen-Tao Fu
  - Ming-Fei Ji
  - Yu-Sen Zhou
  - Li-Ming Cao
publication date: 2026-12-04T08:43
abstract: |-
  The authors derive a second-order scalar canonical-energy and entropy balance about a nonextremal Reissner–Nordström black hole. The marginal spherical mode controls the leading growth rate and the division of the flux between the horizon and infinity. For exponential scalar–Maxwell coupling a positive quartic fixed-area ADM mass coefficient controls nearby stationary branches, the equal-mass entropy advantage and the jump of inverse heat capacity.
comments: "Revtex4, 26 pages, 2 figures, and 5 tables"
url: https://arxiv.org/abs/2612.07079v1
summary: "给有限视界段的 CPS 能量、截面端点项和 HWZ 熵提供一个可复算的二阶物质例子。"
tags: []
---

# 视界截面熵、外区正则能量与标量化

这篇最直接的用途是把有限零边界上的三个量分清：从辛流积分得到的通量、减掉两端双线性项后的非负物质通量、以及通过 Noether 处方定义的截面熵。它们不是分别假定相等，而是由源于同一个作用量的辛流、聚焦方程、截面位移接起来。后半把这个局部响应与定态分支比较，所用的共同输入是临界零模，而不是把线性不稳定演化积分到晚时。以下页码均为 [arXiv v1](https://arxiv.org/pdf/2612.07079v1) 的 PDF 页（与所印页码相同）。

## 为什么面积必须取在移动的截面上（§II，pp. 2–4）

以 $(-+++)$、$G=1$，取 $L=\epsilon[R-2\nabla_a\phi\nabla^a\phi-f(\phi)F_{ab}F^{ab}]/(16\pi)$，$F=dA$，$f>0$ 偶且 $f(0)=1$，$\alpha=f''(0)/2$。固定无穷远标量源 $\phi_\infty=0$，电荷是 $\int_{S_\infty} f{*F}/(4\pi)$。电 RN 背景 $N=1-2M_0/r+Q^2/r^2$，$F^2=-2Q^2/r^4$，$r_\pm=M_0\pm\sqrt{M_0^2-Q^2}$，$\kappa=(r_+-r_-)/(2r_+^2)>0$。只沿反射对称族变分：$\phi(s)=s\delta\phi+O(s^3)$，$g(s)=g+s^2\delta^2g/2+O(s^4)$，$A(s)$ 同样为偶。没有独立的一阶电真空扰动；$\delta^2$ 是二阶导数，不是 $s^2$ 的系数。

仿射 GNC 中 $ds^2=-2du\,dv-u^2a\,dv^2-2ub_i\,dv\,dx^i+\gamma_{ij}dx^i dx^j$，$C(v)$ 在 $u=0$，固定 $k=\partial_v,l=\partial_u$，$k\cdot l=-1$，$\xi=\kappa(vk-ul)$ 是背景 Killing 场，$v>0$。RN 的 $\theta_v=0$、$\theta_u=-2\kappa v/r_+$、$\partial_u\theta_v=-2\kappa/r_+$。后一等式来自 $\theta_v=\partial_v\log\sqrt\gamma$ 与 $\theta_u=\partial_u\log\sqrt\gamma$。视界切片 $C$ 本身在固定 null 面，另找同一 $v$ 叶上的局部边缘俘获面 $u=U(s;v,x)$。归一化 $\tilde l=-dv$ 后，嵌入切矢含 $\partial_i U\,\partial_u$；外法向的角分量在线性阶是 $D^i U$，散度给 $D^2 U$，同时背景膨胀平移 $U\partial_u\theta_v$。因此 $\delta\widetilde\theta=\delta\theta_v+(D^2-2\kappa/r_+)\delta U$。由于 $\delta\theta_v=0$ 且圆球上的 $-D^2+2\kappa/r_+$ 严格为正，$\delta U=0$，下一阶是

$$\left(\frac{2\kappa}{r_+}-D^2\right)\delta^2 U=\delta^2\theta_v.$$

这是局部截面选择，不是任意切片的 apparent horizon。用紧球无边界令 $\int D^2\delta^2U\,dA=0$，再把位移代回面积：

$$\delta^2 A_T=\delta^2 A+\int_C\theta_u\,\delta^2U\,dA
=\delta^2A-v\int_C\delta^2\theta_v\,dA
=\delta^2 A-v\partial_v\delta^2 A.$$

最后一步用背景 $\partial_v dA=0$ 和一阶扰动为零。不是用 $T(v)$ 的面积取代 $C(v)$ 面积的定义，而是该表达式恰是下节 Noether 熵需要的膨胀修正。极端极限 $\kappa\to0$ 不能直接用同一个可逆算符控制常数模。

## 两端的辛通量与 HWZ 截面项（§III，pp. 4–6）

标量动能变分先给 $\Theta_\phi=-\epsilon_a\nabla^a\phi\,\delta\phi/(4\pi)$，其中 $(\epsilon_a)_{bcd}=\epsilon_{abcd}$；无导数的 $fF^2$ 不进标量势。按 $\omega(\delta_1,\delta_2)=\delta_1\Theta(\delta_2)-\delta_2\Theta(\delta_1)$，得到 $\omega_\phi=\epsilon_a(\delta_1\phi\nabla^a\delta_2\phi-\delta_2\phi\nabla^a\delta_1\phi)/(4\pi)$。令 $\mathcal E[\Sigma]=\int_\Sigma\omega_\phi(\delta\phi,\mathcal L_\xi\delta\phi)$，通量取流出外区为正。对 $\psi=\delta\phi|_{\mathcal H^+}$，代入 $\mathcal L_\xi\psi=\kappa v\partial_v\psi$，按这个取向，积分的被积式成为

$$\frac{\kappa}{4\pi}\left[v(\partial_v\psi)^2-\psi\partial_v(v\partial_v\psi)\right]dv\,dA
=\frac{\kappa}{4\pi}\left[2v(\partial_v\psi)^2-\partial_v(v\psi\partial_v\psi)\right]dv\,dA.$$

所以 $\int_{\mathcal H^+}\omega_\phi=\mathcal F_H-\Delta B_H$，$B_H=\kappa\int_C v\psi\partial_v\psi\,dA/(4\pi)$。未来零无穷用 $u_{\rm ret}=t-r_*$，$\delta\phi=\psi_\infty(u_{\rm ret},x)/r+O(r^{-2})$，$\xi=\partial_{u_{\rm ret}}$，同一乘法展开得 $\mathcal F_\infty=\int du_{\rm ret}d\Omega\,(\partial_{u_{\rm ret}}\psi_\infty)^2/(2\pi)$ 和 $B_\infty=\int d\Omega\,\psi_\infty\partial_{u_{\rm ret}}\psi_\infty/(4\pi)$。由 $d\omega=0$，$\overline{\mathcal E}=\mathcal E-B_H-B_\infty$ 的下降是两非负通量之和。$B_H$ 是用于改写**双线性**辛通量的截面泛函，不等同于 HWZ 熵公式中的边界三形式。

Maxwell 的 $w_c=k^aF_{ac}$ 与 $k$ 正交，$w^2$ 是其横向分量平方；在 RN 背景全平行于 $k_c$，$\delta g=\delta A=0$ 后横向量最早 $O(s^2)$，故二阶 $T_{kk}$ 只剩 $\delta^2T_{kk}=(\partial_v\psi)^2/(2\pi)$。仿射、零 twist 的 Raychaudhuri 方程二阶给 $\partial_v\delta^2\theta_v=-4(\partial_v\psi)^2$；背景及一阶膨胀和剪切为零，所以没有另外的剪切通量。于是

$$\mathcal F_H=-\frac{\kappa}{8\pi}\int_{v_1}^{v_2}dv\,v\,\partial_v^2\delta^2 A
=\frac{\kappa}{8\pi}\Delta(\delta^2 A-v\partial_v\delta^2 A).$$

源文用 $S=(2\pi/\kappa)\int_C(Q_\xi-\xi\cdot\mathbf B_{\mathcal H^+})$ 独立识别这一组合。视界规范 $k\cdot A=k\cdot\delta^2 A=0$（此处 $A$ 是规范势）令电磁项在所选处方中消失；标量无额外 $Q_\xi$，但 $\int_C\xi\cdot\delta\Theta_\phi=B_H$ 必须在二阶 Noether 恒等式保留，与通量的切片项配平。引力两项分别为 $\kappa dA/(8\pi)$ 和 $\kappa v\theta_v dA/(8\pi)$，从而

$$\delta^2 S=\tfrac14\delta^2 A_T,\qquad
\partial_v\delta^2 S=v\int_C(\partial_v\psi)^2dA,\qquad
\Delta\overline{\mathcal E}+T_H\Delta\delta^2 S+\mathcal F_\infty=0,
\quad T_H=\kappa/(2\pi).$$

这是一条割面到割面的平衡律，不是外区能量的正定性。用于区域 CPS 时，可对同一已定取向的零面段检查 $\Delta B_H$ 在共同割面的相消；不能在一个区域保留裸 $\mathcal E$、另一个区域改用 $\overline{\mathcal E}$ 后把两者直接粘上。恢复 $G$ 时面积熵为 $A_T/(4G)$；若把标量换为拉氏量 $-\tfrac12(d\phi_{\rm can})^2\epsilon$，应先用 $\phi_{\rm can}=\phi/\sqrt{4\pi G}$，通量也随之换归一化。

## 临界零模和两端尾部怎样决定增长率（§IV、附录 A）

标量方程是 $\Box\phi=f'(\phi)F^2/4$，线性为 $(\Box+\alpha Q^2/r^4)\delta\phi=0$。用 $\delta\phi=\psi(t,r)Y_{\ell m}/r$、$\int Y_{\ell m}^2=1$、$\partial_{r_*}=N\partial_r$，势为 $V_\ell=N[\ell(\ell+1)/r^2+N'/r-\alpha Q^2/r^4]$。定时切片上的能量是 $(\|\dot\psi\|^2+\langle\psi,L_\ell\psi\rangle)/(4\pi)$，$L_\ell=-\partial_{r_*}^2+V_\ell$。径向积分分部（边界 $N\psi^2/r$ 为零）把几何势和梯度合成 $N(\partial_r\psi-\psi/r)^2$；从而首先变不稳定的只能是 $\ell=0$。当 $\alpha=\alpha_c$，无结点的静态模 $\phi_1$ 满足 $(r^2N\phi_1')'+\alpha_c Q^2\phi_1/r^2=0$，$\phi_1(r_+)=1$，$\phi_1(\infty)=0$。在 $x=(M_0-Q^2/r)/\sqrt{M_0^2-Q^2}$ 下这变成 $[(x^2-1)\partial_x\phi_1]'+\alpha_c\phi_1=0$（此处撇号为 $\partial_x$）；取 $P_\nu(x)$，$\nu(\nu+1)=-\alpha_c$，以无穷远零点定 $\alpha_c$。$u_0=r\phi_1$ 在两端趋非零常数 $r_+,r_\infty$，所以是阈值共振而非 $L^2(dr_*)$ 本征态。固定 $\psi=\sqrt{4\pi}u_0$ 变 $\alpha$，能量降低 $-\Delta\alpha\,Q^2\int\phi_1^2/r^2\,dr$；用宽平滑截断时，临界能量的截断代价只有 $\int u_0^2|\partial_{r_*}\chi|^2dr_*$，可做得任意小。势两端趋零且算符在 $H^2$ 自伴，负 Rayleigh 商给离散负本征值 $-\Gamma^2$。

令 $p$ 为增长模的径向函数，$(L_0(\alpha_c)-\Delta\alpha NQ^2/r^4)p=-\Gamma^2p$，$\delta\phi=be^{\Gamma t}p/r$（此处用角度无关的实际场幅，不另乘 $Y_{00}$）。先从 $u_0p''-pu_0''$ 积分，Wronskian 在 $\pm\infty$ 因 $p,p'$ 衰减为零，得到

$$\Delta\alpha\int_{\mathbb R}\frac{NQ^2}{r^4}u_0p\,dr_*=\Gamma^2\int_{\mathbb R}u_0p\,dr_*.$$

近视界是 $p\sim r_+e^{\Gamma r_*}$，远端是 $p\sim r_\infty e^{-\Gamma r_*}$。因此右积分不是有限常量，而是 $(r_+^2+r_\infty^2)/\Gamma$ 加对数级修正。附录 A 用 $u_0e^{-\lambda|r_*|}$ 作变分试函数得到 $\Delta\alpha=O(\Gamma)$；视界正则因子 $e^{-\Gamma r_*}p$ 的 Taylor 展开控制内端，外端以 $V=O(r_*^{-3})$ 的 Volterra 积分式匹配，尾积分 $\int_R^\infty e^{-\Gamma r_*}/r_*\,dr_*$ 给对数。左积分趋于 $Q^2\int_{r_+}^\infty\phi_1^2/r^2\,dr$：权重 $N/r^4$ 使形状误差（至多线性增长于 $|r_*|$ 的估计）可积。于是

$$\Gamma=C\Delta\alpha+O((\Delta\alpha)^2|\log\Delta\alpha|),\qquad C=\frac{Q^2\int_{r_+}^\infty dr\,\phi_1^2/r^2}{r_+^2+r_\infty^2}.$$

在 $\tau=t+r_*$ 规范下，$\partial_\tau=\kappa v\partial_v$，视界场是 $be^{\Gamma\tau}$，故 $\partial_\tau\delta^2 S=(4\pi r_+^2/\kappa)\Gamma^2(\delta\phi)^2$。无穷远的辐射振幅领先为 $br_\infty e^{\Gamma u_{\rm ret}}$；若取相同 Killing 归一化、对齐时间原点比较等区间，两个积分通量共享 $\Gamma b^2(e^{2\Gamma\tau_2}-e^{2\Gamma\tau_1})$，领先比例为 $r_+^2:r_\infty^2$。这不是任取独立时间平移后不变的通量比，更不是总吸收份额决定瞬时产熵率。

## 固定面积的质量泛函与固定质量的熵比较（§V、附录 B–D）

静态球对称写 $ds^2=-Ne^{-2\zeta}dt^2+dr^2/N+r^2d\Omega^2$，$N=1-2m/r$，$\zeta(\infty)=0$。先固定内边界 $r_0=r_+$、$Q,\alpha$，在球对称时间对称数据上消去 Maxwell 和引力约束。Gauss 定律给径向物理电场 $Q/(r^2 f)$；空间标量曲率 $4m'/r^2$ 代入 Hamiltonian 约束，得 $m'=r^2N\phi'^2/2+Q^2/(2r^2f)$。积分因子 $e^{-\zeta}$ 使左边为 $(e^{-\zeta}m)'$，其中 $\zeta'=-r\phi'^2$。由 $m(r_0)=r_0/2$ 积分到无穷即 (C3)。更直接地，线性化此约束时 $\delta m'+r\phi'^2\delta m=r^2N\phi'\delta\phi'-Q^2 f'\delta\phi/(2r^2 f^2)$；乘同一因子积分，端点只留 $\delta M$。右边分部时内端 $N(r_0)=0$、外端 $\phi=O(1/r),\phi'=O(r^{-2})$，故极值条件正是静态标量方程。这里固定的电荷而非固定 $A_t$ 是消去 Maxwell 场时的系综选择。

记幅度 $x=\phi(r_0)$，以 $\phi=x\phi_1$ 代入约束，取 $f=e^{\alpha\phi^2}$。临界处 $m=M_0-Q^2/(2r)+x^2h_2+x^4h_4+\cdots$，端点 $h_i(r_0)=0$。二、四阶分别是

$$h_2'=\tfrac12(r^2N_0\phi_1\phi_1')',\qquad h_4'=-rh_2(\phi_1')^2+\frac{\alpha_c^2Q^2}{4r^2}\phi_1^4.$$

第一个等式用了零模方程，故 $h_2(\infty)=0$；第二个的首项来自 $N$ 的二阶回授，不能只展开 $f^{-1}$。由 $h_2=r^2N_0\phi_1\phi_1'/2$ 得

$$h_4(\infty)=J/4,\quad J=\int_{r_0}^\infty\left[\frac{\alpha_c^2Q^2}{r^2}\phi_1^4-2r^3N_0\phi_1(\phi_1')^3\right]dr>0.$$

无结点 $\phi_1>0$ 且 $r^2N_0\phi_1'=-\alpha_cQ^2\int_{r_0}^r\phi_1(s)/s^2 ds<0$，给出符号。换一般偶耦合 $f=1+\alpha\phi^2+\beta\phi^4+\cdots$ 后，$h_4'$ 的显式电项改成 $(\alpha_c^2-\beta)Q^2\phi_1^4/(2r^2)$，便不能沿用正性。如果单临界模外的方程可光滑求解，profile 修正是 $O(x^3,x\Delta\alpha)$；其在临界 Hessian 与 $\phi_1$ 的交叉项因零模消失，不改领先四次项。约化质量为 $M-M_0=-C(r_0^2+r_\infty^2)\Delta\alpha x^2/2+Jx^4/4+\cdots$。令幅度导数为零，得 $Jx^2=C(r_0^2+r_\infty^2)\Delta\alpha+O(\Delta\alpha^2)$；代回有 $M_0-M_{\rm sc}=Jx^4/4+O(x^6)$。比较同质量同电荷的 RN，须把 RN 的质量也移到 $M_{\rm sc}$，由 $dS_{\rm RN}=dM/T_0$ 得

$$S_{\rm sc}-S_{\rm RN}=\frac{Jx^4}{4T_0}+O(x^6)
=\frac{(r_0^2+r_\infty^2)^2}{4T_0J}\Gamma^2+O(\Gamma^3|\log(M_0\Gamma)|).$$

这是动、静两条计算共享临界模而得到的比例；线性动态熵的物理二阶项为 $s^2\delta^2 S/2$，除以实际动态视界幅平方 $(s\delta\phi)^2$ 后的率为 $r_0^2\Gamma^2/T_0$。此等式并不判定一个真实演化最后落在稳定分支，也不允许以定态振幅替换动态初始振幅。

另一条比较路径是固定 $Q,\alpha$、允许静态半径随 $x=\phi_h$ 移动，$r_h=r_0+r_2x^2+\cdots$。附录 B 先得到 $m_2=\kappa_0r_0r_2+h_2$，$\zeta_2(r)=\int_r^\infty s(\phi_1')^2ds$。三阶标量方程投影到 $\phi_1$，所留内端项为 $-2\kappa_0r_0^2r_2\phi_1'(r_0)$。体积分中 $\zeta_2[\alpha_cQ^2\phi_1^2/r^2-r^2N_0(\phi_1')^2]=-\zeta_2(2h_2)'$，分部后再用 $\zeta_2'$，使立方梯度项取得第二份，故 $0=-2\kappa_0r_0r_2[r_0\phi_1'(r_0)+\zeta_2(r_0)]+J$。**v1 PDF p. 20 的 (B7) 把 $\zeta_2\phi_1^2$ 印成 $(\zeta_2\phi_1)^2$**；(B6) 投影只产生一次 $\zeta_2$，且 (B10) 和 (B11) 已用一次项，四阶系数由独立约束推导也一致。再以 $2r\phi'_1$ 乘零模式并分部，结合 $\int r^2N_0(\phi_1')^2=\alpha_cQ^2\int\phi_1^2/r^2$，得 $(r_0^2-Q^2)\zeta_2(r_0)-\alpha_cQ^2=-2r_0\int_{r_0}^\infty r(r-r_0)(\phi'_1)^2 dr<0$，所以沿此分支 $M_2=\kappa_0r_0r_2<0$。两条路径并不共享同一个四阶质量系数：此处沿解的第一定律给 $M_2=T_0 S_2$ 与 $M_4=T_0 S_4+T_2S_2/2$，用 RN 的 $S'_{\mathrm{RN}}=1/T,\ S''_{\mathrm{RN}}=-T'/T^2$ 后二次项与 $M_4$ 都消去，四次系数 $M_2(M_2T'_{\rm RN}-T_2)/(2T_0^2)=J/(4T_0)$。从而等质量熵差为 $J(M-M_0)^2/(4T_0M_2^2)+\cdots$，两侧温度连续、逆热容差为 $-T_0J/(2M_2^2)$。比较的是分支沿固定 $Q,\alpha$ 的一侧导数。

复算方面：xAct 在球对称 GNC（任意 $R(u,v)>0$ 和 $g_{vv}=-u^2a(u,v)$）给 $R_{vv}|_{u=0}=-2\partial_v^2R/R$，代入 $\theta_v=2\partial_vR/R$ 核对无剪切聚焦式；非球形的剪切阶数用上面的变分论证。Mathematica 复算了径向降阶、正零模二次型恒等式、面积端点组合、等质量熵展开及约化质量的极值。以 $M_0=1,|Q|=0.7$ 直接对 Legendre 解求零点、导数和积分得 $\alpha_c=8.018970468$、$C=0.01886892592$、视界领先份额 $0.76575223$、$J=2.895800458$、$J/(4T_0)=18.71532791$，与表 I、III、IV 一致。附录 D 的独立不稳定模 Riccati 双端 shooting 和非线性分支数值没有重跑；尤其是表 V 的极限对照仍是源结果。上述微扰及渐近论证固定非极端背景，没有控制 $\Gamma\to0$ 与 $\kappa\to0$ 的双极限。
