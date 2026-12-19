---
paper id: 2612.11659v1
title: "Rotating conformal boundaries in gravity: locality and vanishing Weyl anomalies"
authors:
  - Damián A. Galante
  - Robert C. Myers
  - Bruno Sivilotti
  - Themistocles Zikopoulos
publication date: 2026-12-07
abstract: |-
  Five-dimensional Einstein gravity at a finite S¹ × S³ wall is studied with fixed boundary conformal class and mean curvature. The high-temperature rotating saddles obey nontrivial locality relations of four-dimensional thermal effective actions. Two complementary families of saddles give a = c = 0 at leading semiclassical order at zero cosmological constant, with perturbative locality tests also performed for either sign of the cosmological constant.
comments: "5 pages + Supplemental Material"
url: https://arxiv.org/abs/2612.11659v1
summary: "有限壁的 York 极化给出动态 Weyl 因子和无迹边界应力；平壁腔体的旋转鞍点提供可直接复算的热配分函数和反常诊断。"
tags: []
---

# 固定共形类和平均曲率时，旋转热响应能否来自局域边界理论？

[arXiv v1](https://arxiv.org/pdf/2612.11659v1)，PDF 页与印刷页相同。将读法分成两套几何：圆球但两个转速独立，用一个线性关系读 $a$；等转速但 squash 非零，用一个对数读 $c$。前者不能单独测出 $c$，后者仅用静态圆点展开也不能检验旋转局域性。两条路线的共同输入是有限壁的 York 边界条件，不是对径向 cutoff 的 Dirichlet 作用量加一个任意有限反项。

## York 极化和归一化（(11)–(12)、(19)，pp.2–4）

$d=4$ 是壁维数，$K$ 用外法向。取 $I_D=-(16\pi G_N)^{-1}(\int\sqrt g(R-2\Lambda)+2\int\sqrt h K)$，再加 $(d-1)/(8\pi G_Nd)\int\sqrt h K$，即把 GHY 系数变为 $1/d$。以 $h_{ij}=e^{2\omega}\bar h_{ij}$，在壳上对协变度规变分：$\delta\sqrt h=\sqrt h h^{ij}\delta h_{ij}/2$，所以

$$\delta I_{\rm CBC}=\frac1{16\pi G_N}\int_{\partial M}\sqrt h\Big[(K^{ij}-Kh^{ij}/d)\delta h_{ij}+\frac{2(d-1)}{d}\delta K\Big].$$

于是 Weyl 变分 $2\delta\omega h_{ij}$ 不再有共轭响应；留下的 trace pair 是 $K$ 与 $2(d-1)\sqrt h/(16\pi G_Nd)$。这直接给 CPS 有限壁的无通量条件：**同时**固定 $[h]$ 和 $K$，改变 Weyl 因子本身并非在移动 Dirichlet 源。用 Lorentz 签名的 timelike 壁、spacelike 单位法向时，$R[h]=2\Lambda+K^2-K_{ij}K^{ij}$。记 $\bar T_{ij}=e^{2\omega}(K_{ij}-Kh_{ij}/4)/(8\pi G_N)$ 为在固定代表 $\bar h$ 中取指标的应力；此权重来自协变度规变分的 $e^{2\omega}$ 及密度的 $e^{4\omega}$。则 $K_{ij}K^{ij}=K^2/4+(8\pi G_N)^2e^{-8\omega}\bar T_{ij}\bar T^{ij}$。代入 $R[h]=e^{-2\omega}(\bar R-6\bar\Box\omega-6(\bar D\omega)^2)$ 得

$$\bar\Box\omega+(\bar D\omega)^2-\frac{\bar R}{6}-\frac{32\pi^2G_N^2}{3}e^{-6\omega}\bar T_{ij}\bar T^{ij}+\left(\frac{K^2}{8}+\frac{\Lambda}{3}\right)e^{2\omega}=0.$$

这是 (19) 的应力–Weyl 约束，是可用于 AdS 有限壁的经典源–响应关系，不是已构造的四维量子 Liouville 作用量。以 $R=\Lambda=0$ 作鞍点，只有边界项，$\ln Z=K\operatorname{Vol}(\partial M)/(32\pi G_N)$；常尺度变换下 $K\mapsto K/\alpha$、体积 $\mapsto\alpha^4$，自然归一化是 $(G_NK^3)^{-1}$。

## 从圆球独立转速提取 $a$（(3)–(7)、(13)–(16)、(S32)–(S36)）

半径为一的代表中，$\tilde\beta=\beta/r$，沿热圈 $(\tau,\varphi_i)\sim(\tau+\beta,\varphi_i-i\tilde\beta\omega_i)$；虚转速是真 Euclidean 截面，再续到实 $\omega_i$ 且热 Killing 向量处处 timelike。令 $z=\sin^2\theta,\ x_i=1-\omega_i^2>0,\ V^2=zx_1+(1-z)x_2$。局域热作用量在 uniform-temperature frame 有 $\tilde\beta^{-3}$ 乘三维体积、下一阶 $-\tilde\beta^{-1}\int\sqrt{\hat g}(c_1\hat R+c_2F^2)$；之后由更高导数标量组成。圆球的局部共形平坦性最终约束 $\ln Z^{\rm path}=-\sum_q\tilde\beta^{2q}S_q/(\tilde\beta^3x_1x_2)$，$S_q=\sum_{m+n\le q}a_{m,n;q-m-n}x_1^m x_2^n$。这是路径积分系数：$\ln Z^{\rm path}=\ln Z^{\rm trace}-\tilde\beta E_{\rm Casimir}$，圆球中 $E_{\rm Casimir}=3a/4$ 只改 $a_{1,1;0}$。还要区别把原边界换到 uniform frame 的 Wess–Zumino 项 $a\tilde\beta(x_1-x_2)^2/(12x_1x_2)$；它不是同一个 Casimir 平移。

构造上取 $\epsilon=\tilde\beta/(2\pi),\ K=1/\epsilon$ 作单位选择，从 Euclidean horizon 的 Gaussian normal 距离设 $y=\varrho^2/\epsilon^2$，壁在 $y_w(z)$。首阶是逐点 boost 的 Rindler wedge；每阶 $\epsilon^{2n}$ 未知量服从线性径向方程，角导数作为低阶来源，正则性除奇异解；壁位移和 $z$ 重参数化与剩余积分函数用 $[h],K$ 固定。源文 End Matter 给普通径向函数次数 $\le2n$、旋转 shift $\le2n-1$ 的多项式范围，并列出壁的 Weyl 数据而未列完整递推方程。恢复 $K$ 后 $e^{2\omega}=(2\pi/(K\tilde\beta))^2\mathcal P(z)$，$\mathcal P=\sum_n\epsilon^{2n}\mathcal P^{(n)}$。例如 $\mathcal P^{(0)}=1/V^2$、$\mathcal P^{(1)}=(19x_1x_2-[1+6(x_1+x_2)]V^2)/(2V^4)$；二阶 (S33) 同样是 $V^{-2},V^{-4},V^{-6}$ 的线性组合。

$S^3$ 的体积元为 $2\pi^2dz$（已积分两个角），壁体积正比 $\tilde\beta\int e^{4\omega}dz$；因此 $\sum_q\tilde\beta^{2q}\widetilde S_q=-x_1x_2\int_0^1\mathcal P^2dz$，$\widetilde S_q=G_NK^3 S_q/\pi^5$。把 $w=V^2$ 作积分变量，$\int_0^1w^{-n}dz=(x_2^{1-n}-x_1^{1-n})/[(n-1)(x_1-x_2)]$，相等时取连续值。对 $\mathcal P_0^2,2\mathcal P_0\mathcal P_1,\mathcal P_1^2+2\mathcal P_0\mathcal P_2$ 逐项积分，依次得到 $-1,\ [2-7(x_1+x_2)]/(8\pi^2)$ 和

$$\widetilde S_2=\frac{-9+27(x_1+x_2)-141(x_1^2+x_2^2)+117x_1x_2}{128\pi^4}.$$

局域 CFT 的路径积分关系 (7) 在 $q=2$ 是 $a_{0,0;2}/3+a_{1,0;1}+a_{2,0;0}+a_{1,1;0}=a/12$。上式分子给 $-9/3+27-141+117=0$，所以在使用局域有效作用量识别时 $a=0$。也将源文的 $q=3,4,5$ 系数代回 (7)、(S12)–(S13) 得零；印刷 p.9 的 $R_3$ 是 $+10a_{40}+20a_{50}$，文本提取在该处不可靠。检查的是源文方程和系数之间的关系，**未独立生成**高阶 bulk 解。首项给 $c_0=\pi^3/(2G_NK^3)$，故反常为零不意味着热熵为零。

## 等转速、非圆 Berger 球与 $c$（(8)–(10)、(20)–(32)、(S6)–(S23)）

$\lambda$ 伸缩 Hopf 纤维，$x=1-\lambda\Omega^2>0$ 时图形均匀。记 $\eta=\sin^2\theta\,d\varphi_1+\cos^2\theta\,d\varphi_2$，等温 Kaluza–Klein 约化空间度规与热连接为

$$d\hat s^2=x^{-1}\big[d\theta^2+\sin^2\theta\cos^2\theta(d\varphi_1-d\varphi_2)^2\big]+\lambda x^{-2}\eta^2,\qquad A=-i\lambda\Omega\eta/x.$$

取 $n_i dy^i=\sqrt\lambda\eta/x$，其 Ricci 为 $(4x-2\lambda)\hat g_{ij}+4(\lambda-x)n_in_j$，$\hat R=8x-2\lambda$。体积 $2\pi^2\sqrt\lambda/x^2$。曲率的迹和 traceless part 分别由 $4x-\lambda$ 与 $\lambda-x$ 给出；热场强成对产生 $t=\lambda(1-x)$，每对显式导数贡献 $\lambda$。因此 $2q$ 导数的不变量可写为 $x^i\lambda^jt^k$、$i+j+k=q$ 的线性组合；替换 $t$ 后只出现 $x^m\lambda^n$ 且 $0\le m,n\le q,\ m+n\ge q$。纯曲率中在各向同性点无一次无迹变形；等价地，静态圆点的 squeezing 一阶只剩体积缩放 $\delta r/r=\delta\lambda/6$。积分不变量随 $r^{3-2q}$ 缩放，除去显式 $\sqrt\lambda$ 后得到 $(3\partial_\lambda+q)\widetilde T_q|_{\lambda=x=1}=0$。后者单独由尺度/各向同性可得，比跨参数三角支撑的 locality test 弱。

对原四维乘积代表（未作热等温重标），$E_4=0$、$W_4^2=2(\mathrm{Ric}_3^2-R_3^2/3)=64(\lambda-1)^2/(3r^4)$；局部曲率不感知热圈 twisting。由 $c/(16\pi^2)$ 积分，与 $x^{-1}$ 及温度重尺度的常 Weyl 参数相乘，合成 $\ln Z_{\rm anom}=(4c/3)\sqrt\lambda(\lambda-1)^2\tilde\beta\ln(\tilde\beta^2x)$。有限 $\int W^2$ 反项只移 $\tilde\beta$ 一次的能量，不移 $\tilde\beta\log\tilde\beta$；不能用圆球的 $3a/4$ 固定 squashed sphere 的真空能。

等转速的引力计算不是只用局部不变量：它从 Ricci-flat 旋转 KK 黑洞 (27) 的四个参数 $\rho_+,\rho_-,\rho_\infty,\rho_w$ 构造。$\Delta_\rho=(\rho^2-\rho_+^2)(\rho^2-\rho_-^2)$，$H=1+\rho_+^2\rho_-^2/\rho^4$，$k=(\rho_\infty^2-\rho_+^2)(\rho_\infty^2-\rho_-^2)/(\rho_\infty^2-\rho^2)^2$。先将坐标跟着 horizon 的 Hopf 平移来消去其 shift，正则性定 $\beta_{\rm bulk}=2\pi/\kappa_H$；壁处又平移使壁 shift 为零，差值 $(W_+-W_w)/\alpha$ 是 $\Omega$。以壁横向系数作半径，$e^{2\omega}=\rho_w^2 k_w,\lambda=H_w/k_w$，$\tilde\beta=\alpha\beta_{\rm bulk}$，$\alpha^2=\Delta_w/(\rho_w^6H_wk_w)$。平均曲率用 $K=(n^\rho/2)\partial_\rho\log\det h_{\rm ind}$：$\sqrt{\det h_{\rm ind}}\propto\rho k\sqrt{\Delta_\rho}$，$n^\rho=\sqrt{\Delta_\rho}/(\rho^2 k)$，故 $K=\partial_\rho(\rho k\sqrt{\Delta_\rho})/(\rho^3 k^2)$。这给 (30) 及 (S15) 的代数边界映射。以 $u=\rho_+^2/\rho_w^2,v=\rho_-^2/\rho_w^2,s=\rho_w^2/\rho_\infty^2$，前三个式子反解 $u,v,s$，最后一个给 $Ke^\omega$。取与大静态黑洞相连的支；原参数域不够时作者对四维 EMD 作 $\Phi\to-\Phi,\ F\to i e^{3\Phi}\star_4F$ 后 uplift，利用代数延拓，而未在 v1 完成相图。

于是 $\ln Z=\pi\sqrt\lambda\,\tilde\beta K e^{4\omega}/(16G_N)$，即 $\sum_q\tilde\beta^{2q}\widetilde T_q=-x^2(\epsilon K e^\omega)^4$。静态圆支 $v=s=0$ 给 $\epsilon^2=u(1-u),\ Ke^\omega=(3-2u)/\sqrt{1-u}$；令 $d=1-u$ 取小根，$d=\epsilon^2+\epsilon^4+\cdots$，则 $-u^2(3-2u)^4=-1-6\epsilon^2-15\epsilon^4+\cdots$，匹配 (18) 在 $\lambda=x=1$。一般 $\widetilde T_1=[(\lambda-8)x+\lambda]/(4\pi^2)$；$\widetilde T_2$ 的分子 $-9\lambda^2+2\lambda(32-5\lambda)x-(5\lambda^2-64\lambda+224)x^2$ 除 $128\pi^4$，在 $\lambda=1$ 给 $\widetilde S_2(x,x)$。代数映射及代数在壳作用量在此支不会产出 $\log\tilde\beta$；结合 $\lambda\ne1$ 的非零 $W^2$，得 $c=0$，不是把一个可能的对数项归到 Casimir 能里。

## 迁移到有限 AdS 壁时的止点

$\Lambda\ne0$ 时 $R-2\Lambda=4\Lambda/(d-1)$ 在壳不为零，故不能沿用纯边界体积公式。作者把 boosted Rindler 换成局部 boosted planar horizon，对 $\tilde\beta^2$ 和 $\kappa=-\Lambda/(6K^2)$ 作双级数；圆球 $q=2,3,4,5$ 的关系检查到 $(K\ell)^{-2(8-q)}$，并非任意 $\Lambda$ 或非零 $\Lambda$ 下已知完整 $c$。AdS 的 $K\ell\to4$ 时部分系数发散；先做高温再送壁到边界，不一定可换序。这里也没有一圈结果或旋转态的 Lorentz 稳定性定理；局域热响应的通过不能代替无外源真空的应力两点函数。

**复算范围。** xAct 检查了四维迹分解和 York 变分的 Weyl 项消去；用显式三维度规作分量计算，得 $\hat R=8x-2\lambda,\det\hat g|_{z}=\lambda/(4x^4)$ 及上述 $W_4^2$。Mathematica 复算 $S_0,S_1,S_2$ 的积分、(7)/(S12)/(S13) 的高阶系数关系、(S15) 与 (S16) 的 $x=1-\lambda\Omega^2$ 相容、圆静态支二阶以及 $\widetilde T_{1\ldots5}$ 的支撑与 (10)。采用 $K>0$、正热范数及所述支；完整高阶径向递推、非静态等转速反解的全系数与相图仍是来源结果。对 koishi 最可复用的是 CBC 的边界变分和 (19)，可把固定 $[h],K$ 的有限壁与固定整个边界度规的 AdS 源–响应区分开来。
