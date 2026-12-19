---
paper id: 2611.40520v1
title: "Comment on “An algebraic quantization of gravity from the null cone”"
authors:
  - "Christopher J. Mogni"
publication date: 2026-11-30T06:01
abstract: |-
  The unsubtracted positive linearized clock loses all finite-reading states at fixed positive area as radial resolution is removed. The coupled nonlinear problem is open. Identity gluing with weights uniformly bounded away from zero is finite precisely in finite dimension. A lower-bounded subtracted quadratic clock satisfying Weyl displacement hypotheses has infinite rank strictly above its spectral infimum.
comments: "Comment on arXiv:2611.34924; 21 PDF pages"
url: https://arxiv.org/abs/2611.40520v1
summary: "Separates nonemptiness, spectral rank and trace convergence in null-cone quantization."
tags: []
---

# 空投影、无限秩和拼接收敛是三件事

这篇评论没有证明完整因果菱形的 Hilbert 空间无限维。它先排除了**固定正面积、圆背景、正序且不减真空**的线性化时钟在连续极限中的非空有限读数扇区；再指出，即使完整理论有非空投影和面积上界，也要独立证明拼接收敛；最后对另一种（真空减除的二次）时钟，在明确的算符域假设下证明无限秩。三步的假设不相同。[被评论的原论文 v1](https://arxiv.org/abs/2611.34924v1) §§5.1–5.2 是论证对象；[Silva](https://arxiv.org/abs/2611.36695v1) 的双零锥/时间采样是另一种修补思路。

## 从 Raychaudhuri 到有序的时钟形式（§2）

入射锥由过去帽切到角点 $S$，每个生成元 $y$ 以 $v=\varrho/\varrho_S(y)\in[\epsilon,1]$ 参数化，$dA=\varrho^2\epsilon_0$，$\epsilon_0$ 为单位球面积形式。真空、仿射参数 $u$ 下，令 $p=d\varrho/du>0$；从 $\theta=2p/\varrho$ 及无 twist 的 Raychaudhuri 方程消掉 $\theta^2/2$，得到 $\partial_v\log p=-v\operatorname{tr}[(\bar q^{-1}\partial_v\bar q)^2]/8$（$\bar q$ 为单位行列式共形度规）。于是 $p=p_\epsilon e^{-\Xi_y}$，其中

$$\begin{align}
\Xi_y(v)=\tfrac14\int_\epsilon^v dw\,w[(\partial_w z^1)^2+e^{2z^1}(\partial_w z^2)^2],\qquad p_\epsilon\Delta u=\varrho_S\int_\epsilon^1 e^{\Xi_y(v)}dv.
\end{align}$$

这个乘积不受各生成元常数仿射重标影响。论文 (3) 量子化的平均采用 $\hat a=\int_S\hat\varrho_S\epsilon_0$ 和 $\phi_y=\hat\varrho_S(y)\hat a^{-1/2}\psi$，将时钟形式写为 $\int_S\epsilon_0\int_\epsilon^1dv\,\|e^{\hat\Xi_y(v)/2}\phi_y\|^2$，不能把角点因子随意移进指数。采用 (5) 的正序（第二极化是 $A^\dagger e^{2\hat z^1}A$），$\hat\Xi\ge0$；在固定面积 $A>0$ 扇区用 $\hat a^2\le4\pi A$，时钟下界是 $(1-\epsilon)\sqrt{A/(4\pi)}$。因此 $s=A/(4G_N\hbar)\le\pi\ell^2/[G_N\hbar(1-\epsilon)^2]$ 是**以受限态存在为前提**的角点面积上界。若另有统一下界 $\hat\Xi\ge-C$，面积上界乘 $e^{2C}$。

## 为什么正序读数逃向无穷（§3，§4，附录 A）

固定分辨了角向自由度的生成元；一个极化已足够。用 $S(f)=\int_\epsilon^v f\sqrt w\,\partial_w\hat z^1\,dw$，正焦聚形式 $q_\psi$ 满足 $4q_\psi\ge\sum_i\|S(f_i)\psi\|^2$，其中 $f_i$ 为任意实正交归一径向测试族。固定局部面积时的线性括号为 $[\hat z^1(w),\hat z^1(t)]/i=-\gamma_y\operatorname{sgn}(w-t)/(wt)+k_\partial$，$\gamma_y>0$ 吸收了 $\hbar$ 及角向归一化。对 $w,t$ 求导并乘 $\sqrt{wt}$ 后，主项为 $2\gamma_y\delta'(w-t)/\sqrt{wt}$，取 $\delta'$ 为对 $w-t$ 求导。取实单位 bump $F$，$G=F'/\|F'\|_2$，则 $\int FG=0,\ \int FG'=-\|F'\|_2$。两者都缩到 $w_0$ 附近宽度 $h$、振幅乘 $h^{-1/2}$ 后，配对的主项变为 $2\gamma_y\int FG'/(w_0 h)$；光滑边界核只有 $O(h)$，至多含 $\delta$ 的余项为 $O(1)$。共同场域只需一次作用：$2|\operatorname{Im}\langle S(F_h)\psi,S(G_h)\psi\rangle|$ 不超过两范数平方之和，故一个缩窄测试对就排除有限正焦聚。

对谱作结论需要**一致**的正则化控制：在 $v_0<1$ 以下放 $N/2$ 个不重叠测试对，每对宽 $O(1/N)$，取向令各主项正，合计 $\Lambda_N\gtrsim\gamma_yN^2$。先固定 $N$ 再提高径向分辨率，使每项括号一致收敛。固定含有 $j\ge2$ 模的旋转不变角截断，球谐加法定理使 $\gamma_y$ 与 $y$ 无关。于是所有 $v\ge v_0$ 有同一个任意大的标量下界 $b$，进而 $\hat{\bar u}_*\ge(1-v_0)e^b\sqrt{A/(4\pi)}$。对固定帽值 $\ell$，正则化投影最终严格为零；固定 $L>0$ 的 $L(L+\hat{\bar u}_*)^{-1}$ 在范数中趋零。原文固定分辨率令 $L\to\infty$ 并不交换该极限。相同机制在有限模 Gaussian 采样中可见：$Q_n=\sum_i\mu_{ni}g_i^2$，$g_i$ 独立标准正态且 $\mu_{ni}\ge0$，故 $\mathbb E e^{-tQ_n}=\prod_i(1+2t\mu_{ni})^{-1/2}\le(1+2t\,\mathbb E Q_n)^{-1/2}$；以 Markov 不等式得任意有界采样窗的概率趋零。

非线性场空间的正交余标架为 $(dz^1,e^{z^1}dz^2)$，沿生成元连接分量 $m(w)=e^{z^1}\partial_w z^2$。固定局部面积的经典逆辛核把 sign 核乘 $\cos\Phi$，$\Phi=\int_t^w m$。$\cos\Phi=1$ 且其一阶偏导在对角线为零；故不改 $\delta'$ 项。附录 A 的校正是对 $(\cos\Phi-1)/(wt)$ 求交叉导数的四个项乘 sign 及 $\sqrt{wt}$。以 $|\Phi|\le2[\log(v/\epsilon)\Xi_y^{(2)}]^{1/2}$ 和 $\Xi_y^{(2)}=\int wm^2/4$，分开估计每个乘积核，得到 $\|T\|_{HS}\le C_\epsilon\Xi_y^{(2)}$。求 $N/2$ 对矩阵元的绝对值之和至多再乘 $\sqrt{N/2}$。齐次边界核经二维极化空间传递，若两侧径向导数均平方可积，有限秩部分用 Bessel 得到不随 $N$ 增大的和；这不等于控制了所有角点耦合。

反过来，任何有限正焦聚态都令 $f\mapsto S(f)\psi$ 为 Hilbert–Schmidt：缩窄而归一的测试弱趋于零，故其剪切作用强趋零，态中的未缩放交换子也必须趋零。定理 4.2 只在逐态余项满足 $\sum_k|r_k|=o(\Lambda_N)$（或论文较强的 $O(\sqrt N\,q_\psi)+O_\psi(1)$ 界）时排除完整耦合态。对真正的正时钟，还须在角点夹入后的 $\phi_y$ 上控制括号并沿 $S$ 积分；论文 (14) 的预算为 $4[\ell-(1-\epsilon)\sqrt{A/(4\pi)}]/(1-v_0)$。附录 A 的 Jensen/Fatou 只在所述正则化条件下给出逐态形式发散，不能替代一致谱界。

## 区域振幅的收缩不等于迹收敛（§5）

设 $H_D$ 已非零，且面积有界。未来区域准备映射 $C_b$ 给出 $W=C_b^\dagger C_b$，原论文在此有 $c1\le W\le1$，$c=e^{-s_*}\min_{[0,s_*]}f_b>0$，$f_b$ 是选定的面积 Gaussian 权。有限秩截断 $P$ 上立即有 $c\,\mathrm{rk}P\le\mathrm{Tr}(PWP)\le\mathrm{rk}P$。取上确界即 $C_b$ 是 Hilbert–Schmidt 当且仅当 $H_D$ 有限维。原文用带符号可观测量的 cut sum 与未切几何的答案符号不同；它须额外给出这些 cut sum 收敛为该答案，不能从开接口的矩阵元有界推得。若除以截断迹，固定秩 $r$ 的探针 $Q$ 也只有 $\mathrm{Tr}(PWPQ)/\mathrm{Tr}(PWP)\le r/(c\,\mathrm{rk}P)$，无限维极限不能是 $\mathcal B(H_D)$ 上的 normal 边际。独立计算一个单位向量 $\chi$ 在未切几何的非零概率 $p_\chi$ 并证明其为 cut limit，就已有 $w_\chi/p_\chi\le\dim H_D\le w_\chi/(cp_\chi)$。附录 D.3 的 cyclic trace 估计只控制较强焦聚权重的 saddle family，尚不能替代这个输入。koishi 的拼接里可把这作为条件检查：先明确接口的核/迹类理想，再声明 identity closure 有有限范数，不把有限数值当定义。

## 减真空后二次权重与精确指数不交换（§6，附录 B–C）

在一个实张量球谐 $j\ge2$ 上，交换 $\int_\epsilon^1dv\int_\epsilon^v dw$ 后，延迟 $q(h)=a\int v(1-v)|h'|^2dv$；而 CPS 配对是 $\Omega(h,g)=b\int v^2(h'g-g'h)dv$，$a>0$、$b\ne0$ 依谐波与辛取向。紧支集固定两切面度规；角点 normal connection 还需 $\int vh\,dv=0$，因为线性运输给 $\delta\varpi_I(1)=-t_j\int v^2h'dv/2=t_j\int vh\,dv$，$t_j^2=(j-1)(j+2)/2$。令 $t=-\log(1-v)$，则 $q=a\int v|\partial_t h|^2dt$，而 $\Omega=b\int v^2[(\partial_t h)g-(\partial_t g)h]dt$。在三块 $t\in(2iL,(2i+1)L)$ 内各置一对伸长的 $F,F'$，共用三维单位系数向量并使它垂直于两个 moment 向量；配对无跨块项，$q(h_L)+q(g_L)=O(1/L)$，$\Omega\to2b\int_0^1|F'|^2\,dx$。这是局部角点方向上“时钟几乎不罚、辛形式仍测得到”的自由度。

对下有界自伴 $U$，要求 Weyl 位移保形式域并满足 $u[W(f)\psi]+u[W(-f)\psi]-2u[\psi]=2q(f)\|\psi\|^2$：分点乘积的交叉项在相反位移下相消，态无关减项也消掉。若 $\ell>\inf\sigma(U)$ 且下水平投影有限秩，地态空间 $P_0H$ 有有限正维数且有间隙 $\Delta>0$，因此 $\|(1-P_0)W(\pm f)P_0\|^2\le2q(f)/\Delta$。压缩两个位移并取同一子列，极限是两个酉矩阵，满足 $AB=e^{i\theta}BA$；固定重标一包，使 $\theta/2\pi$ 无理，则取行列式矛盾。该结论只对 $(-\infty,\ell]$；把它解释为物理窗 $[0,\ell]$ 要 $U\ge0$ 或另控负谱。实际径向权重的 $\int |(\sqrt{v(1-v)})'|^2dv$ 在角点对数发散；标准光滑采样不等式不能确立这个 $U$ 的下有界性。先平方再角向平均在独立谐波的模型里会累加负期望；先把场严格 band limit 再平方则把所有高 $j$ 模留在核外、不约束其态数。

精确入射剪切取 $\bar q=\bar q_0 e^{\alpha_L h_LT}$，$T$ 为相对 $\bar q_0$ 自伴、无迹的实谐波 endomorphism；$\bar q^{-1}\partial_v\bar q=\alpha_L h_L'T$。在包支集内 $1-v\le e^{-2L}$，故 $\int v|h_L'|^2dv\gtrsim e^{2L}/L$。最后一包之后存留区间长 $e^{-7L}$，球平均 Jensen 给 $\bar u_{*,L}\ge R\exp[-7L+c\alpha_L^2e^{2L}/L]$，$R=\sqrt{A/(4\pi)}$。固定非零振幅时发散；两包都要满足精确帽值则振幅各为 $O(Le^{-L})$、配对降至 $O(L^2e^{-2L})$。这里只精确计算入射几何，对另半锥仍只匹配到一阶。不能把二次反例外推成完整量子时钟的 no-go。

**Verified:** 自行重建了 sign 核的分布主项、Bessel/不确定性范数界、截断迹和 Weyl 行列式论证；Mathematica 核对焦聚积分交换产生的权重、运输核四项、径向分部积分的被积恒等式、Gaussian 积分、位移二阶差分和角点采样发散系数 $1/4$；xAct 核对升指标剪切平方等于 endomorphism 迹平方。**Assumptions:** 固定正面积且保留辐射模、测试避开端点；任何涉及正则化谱的结论使用该段指定的一致性。**Not verified:** 波动角点数据时的精确交换子、闭合迹的全态收敛、减除后精确时钟的定义域和谱。适合与原稿的版本更新对照，但不把评论对 v1 的结论自动移给 v2。
