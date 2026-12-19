---
paper id: 2410.23886v3
title: Notes on the Factorisation of the Hilbert Space for Two-Sided Black Holes in Higher Dimensions
authors:
  - Pan Li
publication date: 2026-12-16T08:01:21Z
abstract: |-
  In this paper, we investigate the Hilbert space factorisation problem of two-sided black holes in high dimensions. We demonstrate that the Hilbert space of two-sided black holes can be factorized into the tensor product of two one-sided bulk Hilbert spaces when the effect of non-perturbative replica wormholes is taken into account. We further interpret the one-sided bulk Hilbert space as the Hilbert space of a one-sided black hole. Therefore, since the Hilbert space of a two-sided black hole can be obtained from the tensor product of two single-sided black hole Hilbert spaces, we consider this as an embodiment of the ER=EPR conjecture, and we show when the entanglement between the two single-sided black holes is sufficiently strong, the (Lorentzian) geometry of a two-sided black hole will emerge.
comments: "Minor corrections"
url: https://arxiv.org/abs/2410.23886v3
summary: "薄壳重叠的连通矩给出 Gram 零谱权重与微正则迹；从零范数商空间到两端可观测量的张量积分解，还差一个保持内积并交织两侧作用的映射。"
tags: []
---

# 薄壳态的零范数关系与双侧黑洞的迹

固定两个渐近端的能窗，取 $D$ 种在视界外无法区分的重壳制备。若 $V e_i=|\Psi_i\rangle$，则制备给出的 Hilbert 空间是

$$
\mathcal H_{\mathrm{bulk}(D)}\simeq
\mathbb C^D/\ker M,\qquad
\langle[a],[b]\rangle=a^\dagger M b,\qquad M=V^\dagger V.
$$

微扰近似给出 $M\propto 1_D$。在作者保留的 replica wormhole 鞍点近似下，令 $N=e^{S_L+S_R}$，归一到平均对角元为一，非对角元的均方为 $1/N$。$D$ 与 $N$ 同阶时，$\operatorname{Tr}M^2$ 中这些项的贡献已与对角项同阶。把各阶循环矩一并求和，$D>N$ 时预解式在零点给出权重 $D-N$。这才是从过完备制备中扣掉态数的步骤。

[提交记录](https://arxiv.org/abs/2410.23886v3) · [v3 PDF](https://arxiv.org/pdf/2410.23886v3) · [v3 HTML](https://arxiv.org/html/2410.23886v3)。本地此前未收录。v1 于 2024-10-31 提交；与 [v2](https://arxiv.org/html/2410.23886v2)（2025-01-14）相比，v3 改写了引言 (1.3) 后的例子：固定外部几何而改变内部激发，去掉了无限多味标量的说法。两版 HTML 的 243 处数学 alttext 逐项一致。下文采用 **PDF 式号**，PDF 第 2 页起正文页码小一；HTML 连续编号与之不同。

## 同一外部几何的制备

§§2.1–2.2，PDF pp. 4–8，正文 pp. 3–7，图 1、2。取 AdS 半径为一，壳的左、右两侧分别为 $\mathcal M_+,\mathcal M_-$，

$$
ds_\pm^2=f_\pm(r)d\tau^2+\frac{dr^2}{f_\pm(r)}+r^2d\Omega_{d-1}^2,
\qquad f_\pm=1+r^2-\frac{M_\pm}{r^{d-2}}.
$$

若 $f_\pm(r_\pm)=0$，近根取 $r-r_\pm=f'_\pm(r_\pm)u^2/4$，径向平面为 $du^2+u^2(f'_\pm d\tau/2)^2$，故光滑填充的周期为

$$
\beta_{L,R}=\frac{4\pi}{f'_\pm(r_\pm)}
=\frac{4\pi r_\pm}{d r_\pm^2+d-2}.
$$

两周期可以不同。球对称无压尘壳有独立的局域质量 $m$，两边诱导度量同为 $h_{ab}$，以共同法向比较外曲率时 (2.3) 写作

$$
\Delta K_{ab}-h_{ab}\Delta K=-S_{ab}.
$$

右端按原式记，若用通常物理面应力则须计入 $8\pi G$。只取足够重、Lorentzian 延拓后始终在视界内的壳；单侧态则用 AdS 真空替换壳内一侧。这里壳有物质响应。透明人工界面采用共同识别和两支**外向**法向，要求 $\gamma_L=\gamma_R,\ \Pi_L+\Pi_R=0$ 及其切向变分，另须相容的参考与 corner 数据；不能把本文的壳当成该界面，也不能用两端 ADM 质量相等代替局部匹配。

令 $\rho_b=e^{-bH}$，$O_i$ 由球面上均匀铺开的重插入组成。式 (2.7)–(2.10) 给出两种未归一态

$$
\begin{aligned}
|\Psi_i\rangle&=\sum_{m,n}e^{-(\widetilde\beta_L E_m+\widetilde\beta_R E_n)/2}
(O_i)_{mn}|E_m\rangle_L|E_n\rangle_R,\\
|\psi_i\rangle&=e^{-\widetilde\beta H/2}O_i|0\rangle.
\end{aligned}
$$

右侧基按 (2.7) 记，(2.4) 的 TFD 则显式标了共轭。$k_A=e^{-\bar\beta_A H_A}$，$A=L,R$，插入后

$$
\begin{aligned}
\langle\Psi_i|k_L k_R|\Psi_j\rangle
&=\sum_{m,n}(O_i)^*_{mn}(O_j)_{mn}
 e^{-(\widetilde\beta_L+\bar\beta_L)E_m-(\widetilde\beta_R+\bar\beta_R)E_n}\\
&=\operatorname{Tr}\big(O_i^\dagger\rho_{\widetilde\beta_L+\bar\beta_L}
 O_j\rho_{\widetilde\beta_R+\bar\beta_R}\big).
\end{aligned}
$$

无壳取 $O=1$，只剩 $m=n$，逆温是两段制备长度之和。重壳极限 $m_i\gg M_\pm$ 下作者采用 $\widetilde\beta_A\simeq\beta_A$，并要求不同 $m_i$ 的间距在半经典上可分辨。此时可固定两端温度改变壳质量。

§2.3，PDF pp. 9–11，正文 pp. 8–10。按 (2.14) 的 Euclidean 符号，恢复 $l$ 后

$$
I=-\frac1{16\pi G}\int_{\rm bulk}\sqrt g\left(R+\frac{d(d-1)}{l^2}\right)d^{d+1}x
+\frac1{8\pi G}\int_{\rm bdy}\sqrt h K\,d^dy-m\int_{\rm shell}dl.
$$

文中未展开法向约定、反项和壳轨道的重整化计算，直接用 (2.15) 的大质量结果

$$
\langle\Psi_i|\Psi_i\rangle\simeq Z_1(\beta_L)Z_1(\beta_R)
 e^{-2m_i\log R_i^*},\qquad R_i^*\sim(Glm_i)^{1/(d-1)}.
$$

$R_i^*$ 是壳的最小半径，取 AdS 单位。下文先将每个 ket 除以 $e^{-m_i\log R_i^*}$，如 (2.16) 略去壳因子。逐列非零重标度不改变张成空间；若要指认具体叠加态，其系数必须相应变换。

## 循环重叠与微正则投影

单个盘上壳的质量沿轨道不变，故 (2.13) 只在 $i=j$ 非零。两个盘一起求和时，$i$ 可接到另一个副本上的 $i$，同理 $j$ 接到 $j$。以横线表示 §2.3 末所说的粗粒化，先用未除去引力范数的态，记其重叠为 $M^{(0)}$。式 (2.17)–(2.23) 的内容是

$$
\begin{aligned}
\overline{M^{(0)}_{ij}}&\simeq Z_1\delta_{ij},\\
\overline{M^{(0)}_{ij}M^{(0)}_{ji}}&\simeq Z_1^2\delta_{ij}+Z_2,\\
\overline{M^{(0)}_{i_1i_2}\cdots M^{(0)}_{i_ni_1}}_{\!c}&\simeq Z_n.
\end{aligned}
$$

$Z_n$ 为整圈连通的 pinwheel。若切成长度 $n-3$ 和 $3$ 的两圈，第一圈闭合要求 $i_1=i_{n-2}$，故该项为 $\delta_{i_1i_{n-2}}Z_{n-3}Z_3$。单侧相应权重为 $\widetilde Z_n$。式 (2.24) 的不因子化是平均乘积与平均值之积不同；作者没有把高维边界理论定义为随机系综。脚注 5 明说高维中盘与 pinwheel 主导尚未证明。

§3.1 开头允许左右 ADM 质量不同，而 (3.20)–(3.22) 写成共同的 $\beta,E$。保留独立能窗 $I_A$，宽 $\Delta E_A$，用 (3.16)–(3.17) 的近似

$$
Z_A(n\beta_A)|_{I_A}=\int_{I_A}dE\,\rho_A(E)e^{-n\beta_A E}
\simeq N_A e^{-n\beta_A E_A},\qquad N_A=\rho_A(E_A)\Delta E_A\simeq e^{S_A}.
$$

窗口应含许多能级，而密度与所保留的 Boltzmann 权重在窗内近似常数；对任意大 $n$ 不自动一致。按作者微正则求和所用的连通权重，每个连通块在每一侧只求一次能量和。令

$$
N=N_L N_R,\quad q=e^{-\beta_L E_L-\beta_R E_R},\quad
\kappa=e^{-\bar\beta_L E_L-\bar\beta_R E_R},
$$

则 $Z_n\simeq Nq^n$，一处插入给 $Z_n(k_L,k_R)\simeq\kappa Nq^n$。后一式中 $\kappa$ 不取 $n$ 次幂。除去各态共同的 $\sqrt{Z_1}$ 后，$M=M^{(0)}/Z_1$，连通权重为

$$
z_n=\frac{Z_n}{Z_1^n}=N^{1-n},\qquad
\overline{\operatorname{Tr}M}=D,\qquad
\overline{\operatorname{Tr}M^2}\simeq D+\frac{D^2}{N}.
$$

这是按平均范数归一，非逐个样本强置 $M_{ii}=1$。$N=N_LN_R$ 是输入的态密度计数，§3.1 还引用先前工作认定足够多薄壳态张满目标空间；下面的计算检验这个计数怎样出现在重叠谱中。

## 图 3 的预解式与零点

PDF pp. 12–15，正文 pp. 11–14。以下沿用 (3.9) 的次序 $M_{ij}=\langle\Psi_i|\Psi_j\rangle$；(3.4) 印成了转置。(3.5) 的矩阵预解式与其迹分别记为 $\widehat R(\lambda)=(\lambda 1-M)^{-1}$ 和 $R(\lambda)$。做图求和时取粗粒化值。大 $|\lambda|$ 展开

$$
R=\frac D\lambda+\sum_{p\ge1}\frac{\overline{\operatorname{Tr} M^p}}{\lambda^{p+1}}.
$$

按图 3 保留不交叉的块分解。固定循环中第一个因子所属的连通块，若它占 $n$ 个位置，则相邻位置之间有 $n$ 段可独立填入长度 $p_a\ge0$ 的链。每段闭合给 $\overline{\operatorname{Tr}M^{p_a}}$，空段也给 $D$。因 $p=n+\sum_a p_a$，每段预解式已带一个 $1/\lambda$，故

$$
\lambda R=D+\sum_{n\ge1} z_n R^n=D+\frac{R}{1-R/N}.
$$

这里对 (3.10) 作了修正。按印式右端还有 $\lambda^{-n}$，取迹会得到 $\lambda R=D+\sum_{n\ge1}z_n(R/\lambda)^n$，从而 $R$ 缺了 $D/\lambda^2$，与一阶矩矛盾。去掉重复因子也恢复了 (3.15) 令 $k_L k_R=1$ 时的 $\operatorname{Tr}(\widehat R M)=\lambda R-D$。

令 $t=D/N$，二次方程和无穷远取 $R\sim D/\lambda$ 的解为

$$
\begin{aligned}
0&=\lambda R^2-N(\lambda+t-1)R+ND,\\
R(\lambda)&=\frac N{2\lambda}\left(\lambda+t-1-\sqrt{(\lambda-a)(\lambda-b)}\right),\\
a&=(1-\sqrt t)^2,\qquad b=(1+\sqrt t)^2.
\end{aligned}
$$

§3.2 的无编号式以 $x=N\lambda,\ y=(N-D)/D$ 表示。将上式换成 $D R(D\lambda)$，恰得该式；它对应的是 $M/D$，即平均迹为一的 Gram 矩阵。这个尺度变换不改变零点留数。

根号在无穷远等价于 $\lambda$，故负实轴趋零时趋向 $-|1-t|$。由此

$$
\lim_{\epsilon\downarrow0}(-\epsilon)R(-\epsilon)
=\frac N2(t-1+|1-t|)=(D-N)_+.
$$

$D<N$ 时 $R(0^-)=-D/(1-t)$；$D=N$ 时 $R(-\epsilon)\sim-N/\sqrt\epsilon$，虽发散但没有零点原子。对有限矩阵，左端是 $\sum_a\epsilon/(\epsilon+\mu_a)$ 的极限，恰数 $M$ 的零本征值。图求和的连续谱只给大维数下的谱权重，不能把临界分支点说成单个有限满秩矩阵的奇点。即使各固定阶归一化矩都吻合，$M\mapsto M+\eta 1$、$\eta\to0^+$ 仍可在每个有限维数把零模全部抬起。把谱权重解释为精确核，还需要有限维上界或对极小谱的独立控制。

## 从支撑投影求迹

对固定的正半定 Gram 矩阵，不必把正整数幂延拓到 $-1$。若 $M u_a=\mu_a u_a$，$\mu_a>0$，则 $Vu_a/\sqrt{\mu_a}$ 是像空间的正交归一基。令 $B=V^\dagger k_Lk_R V$，有

$$
\begin{aligned}
P_{\operatorname{im}V}&=VM^+V^\dagger,\qquad
M^+=\sum_{\mu_a>0}\mu_a^{-1}u_a u_a^\dagger,\\
\operatorname{Tr}(P_{\operatorname{im}V}k_L k_R)
&=\operatorname{Tr}(M^+B)
=-\lim_{\epsilon\downarrow0}\operatorname{Tr}\big(\widehat R(-\epsilon)B\big).
\end{aligned}
$$

最后一步用了 $B\ker M=0$。若算符不保持张成空间，左端是压缩的迹。式 (3.3) 的普通逆在 $D>N$ 不存在；(3.7) 若取正向轮廓，应圈住非零谱并排除原点。只绕原点正向积分 $\widehat R(\lambda)/\lambda$ 给 $-M^+$，因为非零本征值项在零点的留数是 $-1/\mu_a$。

在窄窗常数近似中 $B\simeq\kappa M$，(3.15) 的带标记连通块求和正好是

$$
\overline{\operatorname{Tr}(\widehat R B)}
\simeq\sum_{n\ge1}\kappa z_n R^n
=\frac{\kappa R}{1-R/N}=\kappa(\lambda R-D).
$$

若不归一，改用 $M^{(0)}$ 的预解式迹 $R_0$，此和为 $R_0 Z_1(k_L,k_R)/(1-qR_0)$；(3.20) 分子求和后不应再留自由下标 $n+1$。取负实轴极限并带上上式中的负号，得到该模型预言的迹 $\kappa\min(D,N)$。分别以 $(d_A,N_A)$ 代替 $(D,N)$ 并只插入 $k_A$，即得 (3.24)–(3.27) 的单侧结果，(3.25) 中不需要 $k_R$。于是 $D\ge N,\ d_A\ge N_A$ 时

$$
\operatorname{Tr}_{\mathrm{bulk}(D)}(k_Lk_R)
\simeq N_L e^{-\bar\beta_L E_L}\,N_R e^{-\bar\beta_R E_R}
\simeq\operatorname{Tr}_{L(d_L)}k_L\operatorname{Tr}_{R(d_R)}k_R.
$$

这里先对每个物理内积取支撑，再讨论粗粒化。反过来 $\overline M\simeq1_D$，直接取其逆会把全部 $D$ 个制备都数进去。

### (3.28) 还需要什么映射

在单一能窗内，上述两侧算符近似标量，迹等式只测到了维数。若两个 Hamiltonian 对易，且对所有独立的 $\bar\beta_L,\bar\beta_R$ 都有精确的全谱等式，在有限谱上比较指数函数系数可得每对能量的联合重数 $m_{ab}=m^L_a m^R_b$。逐块选正交基便能交织两个 Hamiltonian，但还未指定简并空间里的区域算符。

设单侧制备矩阵为 $V_L,V_R$，$M_A=V_A^\dagger V_A$。若有从双侧标签到单侧标签对的系数矩阵 $C$，则

$$
U:Va\longmapsto (V_L\otimes V_R)Ca
$$

下降为等距映射的充要条件是 $M=C^\dagger(M_L\otimes M_R)C$：取 $a\in\ker M$ 即知右端向量为零，再对任意 $a,b$ 配对即得保内积。两边同维才由此满射。若还要求它实现给定的两侧可观测量 $A_L,A_R$，必须在相应算符族上检验

$$
V^\dagger A_{LR}V=C^\dagger\big[(V_L^\dagger A_L V_L)\otimes
(V_R^\dagger A_R V_R)\big]C.
$$

若像 (2.7) 那样已把两类制备放在同一对边界 CFT 中，实际可算的是**混合重叠**。令 $T=V_L\otimes V_R$，$K=T^\dagger T=M_L\otimes M_R$，$X=T^\dagger V$。则

$$
M-X^\dagger K^+ X
=V^\dagger(1-TK^+T^\dagger)V
=\big[(1-P_{\operatorname{im}T})V\big]^\dagger\big[(1-P_{\operatorname{im}T})V\big]\ge0.
$$

残差为零当且仅当 $\operatorname{im}V\subseteq\operatorname{im}T$，这时 $C=K^+X$ 满足 $TC=V$；再比较两个秩即知是否满射。该检验还适用于从路径积分取得的正半定分块 Gram 核，先对联合标签取零范数商即可。单凭同维总可任选一个酉同构，但本文只分别求两类态的循环矩，没有给出 $X$，也没有从局域匹配和引力约束构造物理交织映射。

## 两个单侧态何时由连通鞍点主导

§§4–5，PDF pp. 15–18，正文 pp. 14–17。现在令两端质量相等，$N_L=N_R=e^S$，使用同一组单侧薄壳态及其 CRT 共轭。此处 $d$ 改指制备标签数。式 (4.1)–(4.5) 取

$$
|\Psi\rangle=\sum_{i,j=1}^d c_{ij}|\psi_i\rangle|\psi_j\rangle^*,\qquad
c=c^\dagger=c^2,\quad\operatorname{Tr}c=d.
$$

按求和上限 $c$ 是 $d\times d$ 投影，故只能是 $1_d$。若在更大的标签空间取秩 $d$ 投影，下面两项的系数仍相同。记 $G_{ij}=\langle\psi_i|\psi_j\rangle$。右侧共轭使范数中的两个因子依次为 $G_{i_2 i_1}G_{j_1 j_2}$，故两种收缩为

$$
\overline{G_{i_2 i_1}G_{j_1 j_2}}
\simeq\delta_{i_2i_1}\delta_{j_1j_2}\widetilde Z_1^2
+\delta_{i_2j_2}\delta_{i_1j_1}\widetilde Z_2.
$$

乘 $c_{i_1j_1}c^*_{i_2j_2}$ 求和，前项为 $\operatorname{Tr}(cc^\dagger)\widetilde Z_1^2$，后项为 $|\operatorname{Tr}c|^2\widetilde Z_2$。原文 (4.6)–(4.8) 在此省略单侧波浪号。除去共同的 $e^{-2\beta E}$，有

$$
\overline{\langle\Psi|\Psi\rangle}\propto d e^{2S}+d^2e^S,\qquad
\frac{\text{连通}}{\text{非连通}}=\frac{d}{e^S}.
$$

$d\gg e^S$ 时单侧标签已经过完备。不是有 $d$ 个可独立纠缠的物理态。作者把两类 Euclidean 鞍点分别延拓为连通双侧黑洞和两个单侧黑洞，并给出两端纠缠熵在两极限为 $S$ 和 $\log d$；未展开 replica 熵计算。

**用同一个 Gram 谱补算熵。** 令 $W e_i=|\psi_i\rangle$，在 $c=1_d$ 时双侧态是 $WW^\dagger$ 的向量化，故

$$
\rho_L=\frac{(WW^\dagger)^2}{\operatorname{Tr}G^2},\qquad
S(\rho_L)=\log\operatorname{Tr}G^2-
\frac{2\operatorname{Tr}(G^2\log G)}{\operatorname{Tr}G^2}.
$$

非零谱取的是 Gram 本征值的**平方**。若进一步假定单个制备族的经验谱及上述加权矩收敛到图 3 所给的谱，令 $s=\min(d,e^S)$，$r=s/\max(d,e^S)$。当 $d>e^S$ 时把非零本征值整体除以 $d/e^S$，不改变 $\rho_L$。由预解式上下岸之差，非零谱归一后为

$$
d\nu_r(x)=\frac{\sqrt{(b-x)(x-a)}}{2\pi r x}\,dx,\qquad
(1-\sqrt r)^2=a\le x\le b=(1+\sqrt r)^2.
$$

令 $x=1+r-2\sqrt r\cos\theta$，则 $x\,d\nu_r=2\sin^2\theta\,d\theta/\pi$，$\int x^2d\nu_r=1+r$。展开 $\log x=-2\sum_{k\ge1}r^{k/2}\cos(k\theta)/k$，由于

$$
2x\sin^2\theta=(1+r)(1-\cos2\theta)-\sqrt r(\cos\theta-\cos3\theta),
$$

只有前三个谐波贡献，$\int x^2\log x\,d\nu_r=r+(1+r)r/2-r^2/3$，$r=1$ 取连续极限。于是该谱模型给出

$$
S(\rho_L)\simeq\log s+\log(1+r)-\frac{3r+r^2/3}{1+r}.
$$

两端 $r\to0$ 都恢复作者的极限，交叉处比 $\log s$ 少 $5/3-\log2$。此项是上述额外谱假设下的推论，不是 (4.8) 单独决定的。范数中两鞍点的比也不是测量几何连通性的 Born 概率。§4 末和脚注 6 将一般基、不同 ADM 质量及典型态的光滑性留作开放问题；这里的连通优势只适用于指定的共轭配对制备。
