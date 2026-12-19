---
paper id: 2612.07888v1
title: How to take the continuum limit of a gravity algebra
authors:
  - Chris Akers
  - Mudassir Moosa
  - Johannes Reinking
publication date: 2026-12-04T17:56
abstract: |-
  The authors construct a sequence of finite-dimensional algebras with nontrivial centers whose represented inductive limit is a type II∞ modular crossed product. The embeddings transfer newly resolved matter modular energy out of a regulated area coordinate. With a compatible trace, the continuous-area model also has an embedding-invariant generalized entropy.
comments: "55 pages, 6 figures, 2 appendices"
url: https://arxiv.org/abs/2612.07888v1
summary: "给区域量子化提供一套显式 refinement map：中心面积在新代数中不再中心，而面积加物质模能量与 Type II 迹有受控的极限。"
tags: []
---

# 面积中心怎样在增加分辨率时消失

有限截断上的区域代数常有面积超选择扇区；连续半经典外区却可由因子描述。两件事并不矛盾：一个粗层算符在细层的**像**可以继续存在，而细层中新可见的算符不必与它对易。本文不只陈述这个可能性，还构造作用在态和算符上的同一套 embedding，并计算哪些量在此映射下真正相容。对区域 sewing，关键输入不是「在哪一层把面积叫作中心」，而是指定增加物质自由度后，原来的界面可观测量由哪一个算符代表。

以下引用 [v1](https://arxiv.org/pdf/2612.07888v1)；正文页 $n$ 对应 PDF 第 $n+1$ 页。所有模能量及 $x,q$ 都是无量纲量。

## 左右 qubit 链与模平移

§2（正文 pp. 6–10）先区分两类映射：态等距映射 $\iota_N$ 以及算符的单射 $*$-同态 $\gamma_N$。要求 $\gamma_N(a)\iota_N\psi=\iota_N a\psi$，这样用更细的代表计算作用与内积不会改变结果。态等价类取范数完备化，算符像的并取双交换子；极限因子类型是关于**这个表示的 von Neumann 闭包**的结论，并非每层中心的直接极限。附录 A（pp. 57–58）区分因子、投影有限性、正常半有限迹；附录 B 列出 §3、§4 重用的符号，尤其是两节的 $K_N$ 归一化不同。

第 $j$ 对由左右两个 qubit 组成。取 $Z|b\rangle=(1-2b)|b\rangle$，参考向量 $|\phi_j\rangle=\sum_b\sqrt{p_{j,b}}|bb\rangle$，其中 $p_{j,b}=e^{-(1-2b)\lambda_j}/(2\cosh\lambda_j)$。$\rho_j=\operatorname{diag}(p_{j,0},p_{j,1})$，且

$$K_{(j)}=-\log\rho_j=\lambda_j Z_\ell^{(j)}+\log(2\cosh\lambda_j)\,1,\qquad K_N=\sum_{j\le N}K_{(j)}.$$

不含面积的 Araki–Woods 系统在态上添 $|\phi_{N+1}\rangle$，算符在新对上添恒等。极限 $\mathcal H_\Omega$ 上左代数 $\mathcal A_\ell$ 由所有有限左矩阵代数生成，右链提供纯化。令 $L_N=\sum_{j\le N}\lambda_j(Z_\ell^{(j)}-Z_r^{(j)})$。每个新添的向量被相应左右差湮灭，$e^{itL_N}$ 在等价类上相容；在局域向量的稠密并上连续且有统一范数界，遂得到强连续的 $e^{itL}$。约定 $\Delta_\Omega=e^{-L}$；若以 $\Delta_\Omega^{it}$ 定义模流，则本文 $e^{itL}$ 实现反向参数的流。对左局域算符，$e^{itL}$ 的共轭等于 $e^{itK_N}$ 的共轭，右差项与标量项不进入交换子。因子类型来自 Araki–Woods 分类；不是说任何 $\lambda_j$ 序列都给 Type III$_1$。

§3（pp. 12–18，(3.7)–(3.29)）先保留连续面积寄存器 $L^2(\mathbb R)_x$，令 $[\hat x,\hat p]=i$，$\mathcal A_N=B(Q_{\ell,N})\bar\otimes L^\infty(\mathbb R)_x$。在原来的添对映射之后，以 $e^{i\hat p K_{(N+1)}}$ 乘态、共轭算符。若 $\kappa_b$ 是新左 qubit 的模能本征值，则 $e^{i\hat p\kappa_b}|x\rangle=|x-\kappa_b\rangle$，故态的 $b$ 分支权重是 $p_{N+1,b}$，而算符的像是

$$\gamma_N(a)(x)=\sum_b a(x+\kappa_b)\otimes|b\rangle\langle b|.$$

两处平移号不同：波函数在新位置 $x$ 读的是原来的 $x+\kappa_b$。在第 $N$ 层，$e^{it\hat x}$ 是中心元；它与新左矩阵元 $|0\rangle\langle1|$ 的交换子却是

$$[\gamma_N(e^{it\hat x}),|0\rangle\langle1|]=e^{itx}(e^{it\kappa_0}-e^{it\kappa_1})|0\rangle\langle1|.$$

只要 $2t\lambda_{N+1}\notin2\pi\mathbb Z$ 就不为零；对旧代数的像则仍中心。反过来，$\hat q_N=\hat x+K_N$ 在新态的每个分支满足 $(x-\kappa_b)+(K_N+\kappa_b)=x+K_N$，因此真正相容的是 $e^{it\hat q_N}$（无须令无界 $\hat x$ 在所有态上有定义）。对于有限二阶矩的态，新添模能的均值给 $\langle x\rangle_{N+1}-\langle x\rangle_N=-S(\rho_{N+1})$，方差则加上 $\lambda_{N+1}^2\operatorname{sech}^2\lambda_{N+1}$；这是独立参考对的条件平移，不是区域物质能量在动力学中耗散。

若 $j_N:Q_N\to\mathcal H_\Omega$ 为旧系统的规范等距映射，则 $F_N=(j_N\otimes1)e^{-i\hat p K_N}$ 把模能为 $\kappa_{\{n\}}$、面积位置为 $q-\kappa_{\{n\}}$ 的分支送到固定 $q$。$F_{N+1}\iota_N=F_N$ 由平移抵消，像的并稠密，得到 $F:\mathcal H\simeq\mathcal H_\Omega\otimes L^2(\mathbb R)_q$。同一变换将算符送为

$$F[e^{it\hat q_N}]F^{-1}=e^{it\hat q},\qquad F[a_N]F^{-1}=e^{-i\hat p L}[a_N]_1e^{i\hat p L}.$$

第二式用的是 $K_N$ 和 $L$ 在旧左代数上实现同一共轭（在 $\hat p$ 谱上逐点成立）。若 $a_N=|n\rangle\langle m|$，这个算符把 $q$ 移动 $+\kappa_n-\kappa_m$：它改变了左模能，但不是脱离面积条件单独施加左矩阵。各层表示是放大再共轭，因而正常；闭包恰为上面两种生成元定义的 $\mathcal A_\ell\rtimes\mathbb R$。当 $\mathcal A_\ell$ 是 Type III$_1$ 时，由模 crossed product 定理得到 Type II$_\infty$，即整个代数没有非标量中心。§3.5 的双边 AdS 外区解释依赖半经典 JLMS：$\hat q\leftrightarrow\beta(H_L-\langle H_L\rangle)=A/(4G)+K_L-\langle S\rangle$。$K_L$ 是单边模能，$K_L-K_R$ 才对应 $L$；不能把 $\hat x$ 或二者之一径直当成已定义的连续 boost Hamiltonian。

## 为什么迹的权重为 $e^x$

§3.6（pp. 21–27）中 $\operatorname{Tr}$ 是未归一化左矩阵迹，有限层迹为 $\tau_N^f(a)=\int dx\, f(x)\operatorname{Tr}a(x)$。塞入前节的分支公式并以 $y=x+\kappa_b$ 换变量，得到旧坐标上的权重 $\sum_b f(y-\kappa_b)$。取 $f(y)=e^y$ 恰好给 $e^y\sum_b e^{-\kappa_b}=e^y$。这是用 **$-\log\rho$ 而非去常数的模能** 的地方。若要求每层共用同一正局部可积 $f$，作者 Prop. 3.5 的唯一性还有两个实质条件：令 $g=e^{-x}f$，每段尾链给 $g=\mu_{N,k}*g$，$\mu_{N,k}$ 在尾能量 $E$ 上赋权 $e^{-E}$（计重数）。若全部尾能量生成的闭子群非稠密，便有非零频率对其取相位 $1$；比较只差一位的能量得 $e^{2it\lambda_j}=1$ 对所有尾位成立，整体模流在该时间只剩有限头部的内自同构，与 III$_1$ 冲突。对 $\mu_N=\sum_{k\ge1}2^{-k}\mu_{N,k}$ 应用正测度版 Choquet–Deny；因分布支持正能量，$\int e^{-sE}\,d\mu_N=1$ 只可能有 $s=0$，故 $g$ 常数。这里用的是源文引用的模理论与卷积定理，不是有限矩阵计算给出的唯一性。

极限迹在此规范下由 $\langle\Omega,0_p|e^{\hat q/2}\hat a e^{\hat q/2}|\Omega,0_p\rangle$ 表示，$0_p$ 是归一成常数波函数 $1$ 的广义向量，不是 Hilbert 空间的归一态。拉回第 $N$ 层时，$e^{K_N/2}$ 抵掉参考向量的 $e^{-K_N/2}$，剩下 $\sum_n|nn\rangle$，对右因子求内积正好给未归一化矩阵迹；$q$ 权重则拉回成 $e^x dx$。这就是相容族确实**延拓到正常半有限迹**的依据，不能只从代数并上的相容性推得。

§3.7（pp. 28–30，Prop. 3.8）：令 $\sigma_N(x)=\operatorname{tr}_r|\psi_N(x)\rangle\langle\psi_N(x)|$。对迹 $\tau_N$ 的密度是 $\varrho_N(x)=e^{-x}\sigma_N(x)$，所以在两项可积时

$$S_N=\langle x\rangle_N-\int dx\,\operatorname{Tr}[\sigma_N(x)\log\sigma_N(x)].$$

新右 qubit 标签使交叉分支在偏迹中消失，于是新左块是 $p_b\sigma_N(x+\kappa_b)$；乘 $e^{-x}$ 后，$p_b=e^{-\kappa_b}$ 恰使之成为 $\varrho_N(x+\kappa_b)$。因此嵌入态的密度由同一个 $\gamma_N$ 推送（无界密度用谱截断解释），且 $\tau$ 和 $u\log u$ 的函数运算相容。等价地，$-\int\operatorname{Tr}\sigma\log\sigma$ 增加 $-\sum_b p_b\log p_b$，刚好补回面积均值的下降。该项包含对 $x$ 扇区分布的微分熵，不只是给定面积时的条件物质熵；改变总迹常数也改变熵的加性零点。

## 真正有限的面积格点：强极限、迹与熵的区别

§4（pp. 31–54）令 $h_N=2^{-N}$、$\mathcal G_N=[-2^N,2^N)\cap h_N\mathbb Z$。格基 $|a\rangle_N$ 代表 $h_N^{-1/2}\mathbf1_{[a,a+h_N)}$，添格作用是把粗单元写成两个归一细单元之和除以 $\sqrt2$。其算符矩阵单位在同一细分偏移上保留两份；极限中作用为在源单元上截断后平移，而不是对一个常值波函数作秩一投影。§4.1 用半径增长控制外部尾范数、用步长控制相位和位置移位，从该辅助格系统恢复 Weyl 的乘法和平移；两者共同生成 $B(L^2(\mathbb R))$。§4.3 的区域代数却只使用面积**对角**块，再借模能 dressing 才出现特定平移。

此节把 $K_N$ 改为 $\sum_{j\le N}\lambda_j Z_\ell^{(j)}$，不含 $\log Z_N$，其中 $Z_N=\prod_{j\le N}2\cosh\lambda_j$。取一个 $0<\lambda<1$ 的无理数，其二进截断 $s_k$ 给 $(\lambda_{2k-1},\lambda_{2k})=(s_k,1-s_k)$。每对和为 1、每个系数在相应 dyadic 网格上；故 $\epsilon_n=\sum_{j\le N}(1-2n_j)\lambda_j\in h_N\mathbb Z$ 且 $|\epsilon_n|\le\lceil N/2\rceil$。它是两种非公度常数交替的可和扰动，作者据分类取得 III$_1$。在第 $N$ 层，$\widehat{\mathcal A}_N=\bigoplus_{a\in\mathcal G_N}B(Q_{\ell,N})$，右链为重数。记新模能 $k_b=(1-2b)\lambda_{N+1}$。在 (4.64)、(4.70) 中，算符块 $O_a$ 复制到 $b$ 左子块及两个格点 $a-k_b+\delta$，$\delta=0,h_{N+1}$；态在相同分支的振幅为 $\sqrt{p_b/2}$。格窗随层增长，实际无需周期卷回。像保留乘法及伴随但不保单位：新格窗有超出旧像的部分。

用 $q=a+\epsilon_n$ 后，同一分支的新标签是 $q+\delta$。所以 $F_N$ 把 $(n,n',a)$ 变成 Araki–Woods 向量乘以归一 $[q,q+h_N)$ 指示函数，并与等距映射相容。所有固定旧 qubit 配置可用附加参考对近似；格窗对所有新配置至少共同覆盖 $[-2^N+\lceil N/2\rceil,2^N-\lceil N/2\rceil)$，格函数在紧支撑上稠密，得到 §4.3 的酉同构。一个固定 $a$ 的 $|n\rangle\langle m|$ 在极限先选取源区间 $[a+\epsilon_m,a+\epsilon_m+h_N)$，再把 $q$ 平移 $\epsilon_n-\epsilon_m$；因此属于 crossed product。反向，层单位像 $J_N$ 是分配置的窗口投影，紧支撑上最终为恒等，故 $J_N\to1$ 强收敛。(4.98) 的误差来自每个单元 $|e^{itq}-e^{ity}|\le |t|h_N$，从而 $\|[e^{it\hat q_N}]-e^{it\hat q}J_N\|\le |t|h_N$；$J_N\not\to1$ 在算符范数下，结论是强收敛。局域算符的有限层和则恰为 $e^{-iL\hat p}a e^{iL\hat p}J_N$。两族都返回极限，证明 Theorems 4.6–4.7 而不需要假定格点 $q$ 逐层精确不变。

迹的有限层权重为 $w_N(a)=e^a(e^{h_N}-1)/Z_N$，乘以未归一化左矩阵迹。相容性直接来自

$$\sum_{b=0}^1\sum_{\delta=0,h_{N+1}}w_{N+1}(a-k_b+\delta)
=\frac{e^a}{Z_{N+1}}(e^{h_{N+1}}-1)(1+e^{h_{N+1}})\sum_b e^{-k_b}=w_N(a).$$

极限迹在 $n$ 对角投影上的值是 $e^{-\epsilon_n}Z_N^{-1}\int_{a+\epsilon_n}^{a+\epsilon_n+h_N} e^q dq=w_N(a)$，给出限制一致性 (4.102)。§4.5 用 $\widetilde\lambda_j=2^{-j}\lfloor2^j\lambda_j\rfloor$ 替换一般输入，以 $R_{N+1}>R_N+|\widetilde\lambda_{N+1}|+h_{N+1}$ 防止折回，并以 $R_N-\sum_{j\le N}|\widetilde\lambda_j|\to\infty$ 保证窗口强收敛。$\sum_j|\widetilde\lambda_j-\lambda_j|<\infty$ 时，单对纯化向量的正对角重标定及其逆离恒等的偏差均可和，于是乘积在范数下收敛；模流之差由有界 $D=\sum_j(\widetilde\lambda_j-\lambda_j)Z_\ell^{(j)}$ 的 cocycle $u_t=e^{itD}$ 实现。因 $\sigma_s(D)=D$，$u_s\sigma_s(u_t)=u_{s+t}$，两种协变表示通过 $U_t\mapsto u_tU_t$ 对应。这一步保的是 crossed product 的同构，不是原格点面积与新格点面积逐本征值相同。

**连续面积的精确熵等式不能无修改地用到 §4。** §5 的总结（正文 p. 55，PDF p. 56）将迹、密度与熵并列；Prop. 3.8 的密度证明实际在连续面积模型。对 §4 给定的均匀细分振幅，旧块概率密度矩阵 $\sigma(a)$ 在两个子块的概率系数各为 $p_b/2$；子块迹权重却是旧权重的 $p_b e^\delta/(1+e^h)$ 倍，其中 $h=h_{N+1}$。设旧态在一块支撑且归一（同一比率也适用于任意旧块），则新密度相对于 $\gamma_N(\varrho_N)$ 的比率为 $(1+e^h)/(2e^\delta)$。代入 $-\tau(\varrho\log\varrho)$，各 $b$ 求和后

$$S_{N+1}-S_N=-\log[(1+e^h)/2]+h/2=-\log\cosh(h/2).$$

它不为零，但为 $O(h^2)$，后续几何格细分的变化可和。这不影响迹相容或因子极限；它决定了有限网格熵能否作为逐层不变的 sewing 数据。若需要精确不变，应另外匹配态的单元测度与迹权重，不能只检查块迹。

这里用 Mathematica 复算了二级矩阵的共轭相位、模能均值与方差、连续密度的指数抵消、有限格迹的四分支求和和积分，以及上面非零熵差的化简；取实 $\lambda,t$，$h>0$，正迹归一化，熵公式用归一态。极限的矩阵元映射和强收敛按上面的论证重建；III$_1$ 分类、Choquet–Deny、标准迹定理和 JLMS 是引用输入，未另证。对区域 CPS 的实质下一步是从界面约束或变分原理导出这样的模能补偿映射，并指定参考态、生成元归一化与可比较的局部代数。本文从目标代数反向选 embedding，并非已从引力约束构造出该映射。
