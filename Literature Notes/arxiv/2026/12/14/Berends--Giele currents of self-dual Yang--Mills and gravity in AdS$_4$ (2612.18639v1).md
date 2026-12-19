---
paper id: 2612.18639v1
title: 'Berends--Giele currents of self-dual Yang--Mills and gravity in AdS$_4$'
authors:
  - Chanon Hasuwannakit
  - Kirill Krasnov
publication date: 2026-12-11T15:02:56Z
abstract: |-
  In the Euclidean Poincaré patch, the authors solve the all-positive-helicity tree recursion of self-dual Yang–Mills theory and self-dual gravity with linear boundary conditions on a holomorphic-gauge scalar potential. The half-space inverse gives a homogeneous wave at each merger. Chains in Yang–Mills theory and differential operators on spanning trees in gravity give the currents and the boundary correlators with one negative-helicity leg.
comments: "No comments field on arXiv; 72 PDF pages including references."
url: https://arxiv.org/abs/2612.18639v1
summary: "A closed multiparticle solution map in which the choice of homogeneous completion can be followed from the Green kernel through every internal vertex to the boundary response."
tags: []
---

# Which part of a perturbiner is fixed by the boundary?

In the all-plus sector the vertex supplies a factor of the inverse propagator. On a half-space, cancelling it **does not** give the identity on arbitrary sources: the particular solution must be corrected by a regular homogeneous one. This is already visible at two legs. At higher orders each such correction is itself an input wave to the next vertex. The currents here are classical off-shell legs, not Noether currents.

Equation numbers refer to the [v1 text](https://arxiv.org/html/2612.18639v1). §2 is on PDF pp. 10–16 (printed 9–15), §3 on PDF pp. 16–42 (15–41), §4 on PDF pp. 42–64 (41–63); §5 begins on PDF p. 64 (63).

## Linear data and the scalar gauge

With unit AdS radius, $g=\Omega^2(\mathrm dz^2+\mathrm d\vec x^2)$, $\Omega=1/z$, $z>0$. In the flat soldering frame $\Upsilon_{AA'}=\Omega^{-2}\partial_{AA'}\Omega=-\partial_{AA'}z$. Primed and unprimed spinors are independent. Indices are raised from the left and lowered from the right, $\langle ij\rangle=i_A j^A$, $[ij]=\bar i_{A'}\bar j^{A'}$, $\langle q|\Upsilon|i]=-q^A\Upsilon_{AA'}\bar i^{A'}$. In particular $q^A i_A=-\langle qi\rangle$.

For a frame field with $n$ symmetric unprimed indices and one primed index the symmetrised connection terms in (24)–(25) have coefficient $3/2-n/2$. Thus (47)–(50) follow by the product rule:

$$
\begin{aligned}
\nabla_{(AA'} A_{A_1\ldots A_n)}{}^{A'}
 &=\Omega^{(n-5)/2}\partial_{(AA'}\big(\Omega^{(3-n)/2} A_{A_1\ldots A_n)}{}^{A'}\big),\\
\sqrt g\,\psi\nabla A &\longrightarrow
 (\Omega^{(n+3)/2}\psi)\,\partial(\Omega^{(3-n)/2} A).
\end{aligned}
$$

Hence the redefinitions are $(\Omega A,\Omega^2\psi)$ for Yang–Mills and $(a,\Omega^3\psi)$ for the gravitational connection perturbation and its multiplier. The free kinetic operators are flat. This does not remove the conformal factor from the gravitational interaction.

In (53) the symmetric $\psi^{AB}$ imposes $F_{AB}=0$. Flatness on each $q^A\partial_{AA'}$ plane allows $q^A A_{AA'}=0$ locally. Then $A_{AA'}=q_A a_{A'}$ and $\partial^{A'}a_{A'}=0$ give $a_{A'}=\partial_{A'}\phi$ with $\partial_{A'}=q^A\partial_{AA'}$. Only $\psi=\psi^{AB}q_Aq_B$ couples. With the coupling sign of (68),

$$
 S_{\rm SDYM}=\int\mathrm d^4x\,\mathrm{tr}\,\psi\left(\Box\phi+\partial_{M'}\phi\,\partial^{M'}\phi\right),\qquad
 \Box=\tfrac12\partial_{AA'}\partial^{AA'}=\partial_z^2+\partial_{\vec x}^2.
$$

The antisymmetric primed contraction retains the commutator. For a given colour word the vertex is $\{F,G\}=\partial_{M'}F\,\partial^{M'}G$ with the subwords in that order.

Regular linear data have $\mathcal E_i=e^{i\vec k_i\cdot\vec x-k_i z}$, $k_i=|\vec k_i|$, $\partial_{AA'}\mathcal E_i=i_A\bar i_{A'}\mathcal E_i$. The bispinor $\vec k_i+\Upsilon k_i$ includes the Fourier $i$ in its tangential part. Since $\partial_{A'}\mathcal E_i=-\langle qi\rangle\bar i_{A'}\mathcal E_i$, the external data of (94), (158) are

$$
\begin{array}{c|cc}
 &\phi(i)=\hat\Phi(i)\mathcal E_i&\psi(0)\\ \hline
 {\rm SDYM}&\mathcal E_i/(\langle qi\rangle\langle iq\rangle)&\langle q0\rangle^2\mathcal E_0\\
 {\rm SDGR}&\mathcal E_i/\langle qi\rangle^4&\langle q0\rangle^4\mathcal E_0.
\end{array}
$$

These choices fix external helicity conventions, not a unit KG or graviton norm. In particular they are independent of the internal reflection coefficient; using $G_f(z,0)$ instead would multiply a wave by $(1+f)/(2k)$, and using $\partial_{z'}G_f(z,0)$ by $(1-f)/2$.

## The half-space inverse (§3.4)

For blocks $P_1,\ldots,P_N$ of $P$, set $k=k_P=|\sum_{i\in P}\vec k_i|$ and $K=k_{P_1,\ldots,P_N}=\sum_s k_{P_s}$ (the paper's $k_N$). The comma matters. The merged spinors are refactorised from the null bispinor $\vec k_P+\Upsilon k_P$, not obtained by adding their constituent spinors. With the common boundary phase suppressed,

$$
 \mathcal E_N=e^{-Kz},\qquad \mathcal E_P=e^{-kz},\qquad
 \Box_N=K^2-k^2=\sum_{a<b}\langle P_a P_b\rangle[P_a P_b].
$$

For $k>0$ the derivative jump of $e^{-k|z-z'|}/(2k)$ is $-1$. A regular homogeneous image term gives (71)–(76)

$$
 G_f=\frac{e^{-k|z-z'|}+f(\vec k)e^{-k(z+z')}}{2k},\qquad
 \Box G_f=-\delta(z-z'),\qquad (1+f)\partial_z G_f=(1-f)kG_f\quad(z=0).
$$

Here $\partial_z$ points **into** the half-space. Scalar Dirichlet and Neumann are $f=-1,+1$, respectively. Robin $\partial_z=\lambda$ on the response gives $f=(k-\lambda)/(k+\lambda)$ unless $k+\lambda=0$, where the regular homogeneous mode is in the kernel. The no-image choice $f=0$ imposes $(\partial_z-k)\phi_{\rm resp}=0$; it is nonlocal in the boundary coordinates. It fixes the decaying component of the boundary jet to the incident data, leaving the complementary component free. This is the linear APS helicity split ($a^+,b^-$ fixed, $a^-,b^+$ responses). The authors do not identify the two nonlinear gauge problems.

Splitting the integral at $z$ gives, for $K>k$,

$$
\begin{aligned}
 \int_0^\infty G_f e^{-Kz'}\mathrm dz'
 &=\frac1{2k}\left(\frac{e^{-kz}-e^{-Kz}}{K-k}+\frac{e^{-Kz}+f e^{-kz}}{K+k}\right),\\
 G_f(-\Box_N\mathcal E_N)&=\mathcal E_N+w_f\mathcal E_P,\qquad
 w_f=-\frac{(1+f)K+(1-f)k}{2k}.
\end{aligned}
$$

This reproduces (89)–(90). Independently, applying $(1+f)\partial_z-(1-f)k$ at zero to the last pair of waves gives $-(1+f)K-(1-f)k-2kw_f=0$. At $K=k>0$ the two terms cancel; the integral *before* multiplication is $e^{-kz}[z/(2k)+(1+f)/(4k^2)]$. This removes the apparent energy denominator, not arbitrary collinear spinor poles or the $k=0$ infrared problem. Even $f=0$ has a merger: truncating the integration region already changes the inverse.

## Colour-ordered currents and their roots (§§3.5–3.8)

For a word $W$, $\phi_W=G_f\sum_{W=UV}\{\phi_U,\phi_V\}$ with nonempty consecutive subwords. For groups labelled $i,j$ write

$$
 Q_{ij}=\frac{\langle ij\rangle}{\langle qi\rangle\langle jq\rangle},\quad
 X_{I|J}=\sum_{i\in I,j\in J}\langle qi\rangle[ij]\langle jq\rangle,\quad
 \chi(P_1,\ldots,P_N)=\prod_{a=1}^{N-1} Q_{P_a P_{a+1}}^{-1}.
$$

The plane-wave vertex is $-X_{I|J}\mathcal E_{I,J}$. In particular $Q_{12}X_{1|2}=\Box_{1,2}$, and

$$
 \phi_{12}=\frac{\mathcal E_{1,2}+w_f(1,2)\mathcal E_{12}}{\langle q1\rangle\langle12\rangle\langle2q\rangle}.
$$

For a fixed split, joining two chains at cut $a$ multiplies the full chain by $Q_{P_aP_{a+1}}$. Schouten gives $Q_{ij}=\sum_{a=i}^{j-1}Q_{a,a+1}$ in the ordered block labels. Hence each pair in the following sum collects just its own $Q_{ij}$:

$$
 \sum_{a=1}^{N-1}Q_{a,a+1}X_{1\ldots a|a+1\ldots N}
 =\sum_{i<j}Q_{ij}X_{i|j}=\Box_N.
$$

This is (105), the step that permits cancellation *after* summing the binary cuts. With $S(i)=1$, the source for this split is $-\Box_N\mathcal E_N\chi\prod_s S(P_s)$ times all external normalisations. Propagating it gives (111)–(112):

$$
\begin{aligned}
 S(W)&=\sum_{N\ge2,\, W=P_1\cdots P_N} w_f(P_1,\ldots,P_N)\chi(P_1,\ldots,P_N)\prod_s S(P_s),\\
 \phi_W&=\prod_{i\in W}\hat\Phi(i)\sum_{N\ge1,\, W=P_1\cdots P_N}\chi(P_1,\ldots,P_N)\mathcal E_N\prod_s S(P_s).
\end{aligned}
$$

Indeed every homogeneous output has the *same* wave $\mathcal E_W$ and so gives the one-block term. Iteration yields planar rooted trees with node weight $w_f\chi$ and at least two children per internal node, not only binary trees. For $123$ the three nontrivial splits have coefficients $\chi(1,2,3)$, $\chi(12,3)S(12)$ and $\chi(1,23)S(23)$. Weighting these by the corresponding $w_f$ and adding gives $S(123)$. At $f=-1$ this is exactly minus their sum, so the nonlinear Dirichlet correction vanishes at the boundary at each order.

## Gravity: radial powers from commuting derivatives

In (138)–(156) the action $\int\psi^{ij} F^i\wedge F^j$ uses a symmetric trace-free multiplier. Around $F^i=\Sigma^i$ the trace term drops out. The connection perturbation in (152) is $a_{ABCA'}=q_Aq_Bq_C\partial_{A'}\phi$. All $[a,a]$ terms contain $q_E q^E=0$. The wedge pairing of $d_Aa$ with itself subtracts its two chiral contractions; the paper obtains cancellation of their terms quadratic in $\Upsilon$. Taking the coupling of (154), $S=\int\psi(\Box\phi+\Omega V/2)$, $\psi=\psi^{ABCD}q_Aq_Bq_Cq_D$. One can recover the relative coefficients directly from (156):

$$
\begin{aligned}
 V&=\Omega^{-6}\{\Omega^2\partial_{M'}\phi,\Omega^2\partial^{M'}\phi\},\\
 \partial_{N'}(\Omega^2\partial_{M'}\phi)
 &=\Omega^2\partial_{N'}\partial_{M'}\phi+2\Omega^3\Upsilon_{N'}\partial_{M'}\phi.
\end{aligned}
$$

The product of the last terms vanishes by antisymmetry. The two second derivatives in $\Omega V$ come with $z$; each mixed term comes with $2$. With $Y_i=\langle qi\rangle\langle q|\Upsilon|i]$, $Y_I=\sum_{i\in I}Y_i$, insertion of $\partial_{M'}\mathcal E_I=-\sum_{i\in I}\langle qi\rangle\bar i_{M'}\mathcal E_I$ gives the symmetric cross vertex

$$
 \mathcal V[\mathcal E_I,\mathcal E_J]=X_{I|J}\big[zX_{I|J}+2(Y_I-Y_J)\big]\mathcal E_{I,J}.
$$

The $1/2$ has cancelled the two orders of each **unordered** bipartition. Acting on a polynomial times a wave would now mix powers: $\Box(z^m\mathcal E_N)=(\Box_N z^m-2mKz^{m-1}+m(m-1)z^{m-2})\mathcal E_N$.

Instead define the oriented edge of (159)–(163), holding primed spinors fixed,

$$
 D_{ij}=\Upsilon_{AA'}\left(\bar j^{A'}\frac{\partial}{\partial i_A}-\bar i^{A'}\frac{\partial}{\partial j_A}\right),\qquad
 W_{ij}=\frac{\langle qi\rangle^2\langle jq\rangle^2}{\langle ij\rangle}.
$$

All $D$ commute since their coefficients contain no unprimed variables. The variation of $i_A\bar i_{A'}+j_A\bar j_{A'}$ is purely along $\Upsilon$ by primed Schouten. From $\langle i|\Upsilon|i]=-2k_i$ one obtains $D_{ij}k_i=D_{ij}k_j=[ij]/2$. Consequently

$$
 D_{ij}k=0,\quad D_{ij}K=[ij],\quad D_{ij}\mathcal E_N=-z[ij]\mathcal E_N,\quad
 [D_{ij},G_f(\vec k_P)]=0,\qquad D_{ij}w_f=-\frac{1+f}{2k}[ij].
$$

The commutator is for a propagator carrying **both** ends of the edge. The derivative does not commute with multiplication by the merging weight. At two legs put $B=W_{12}\hat\Phi(1)\hat\Phi(2)=1/(\langle12\rangle\langle q1\rangle^2\langle q2\rangle^2)$. Since $D_{12}\langle12\rangle=2K$,

$$
 \frac{D_{12}B}{B}=-\frac{2K}{\langle12\rangle}+\frac{2(Y_1-Y_2)}{\langle q1\rangle\langle q2\rangle}.
$$

In $D_{12}[-B\Box_{1,2}\mathcal E_{1,2}]$ the first term cancels against $D_{12}\Box_{1,2}=2K[12]$; the other term and $D_{12}\mathcal E_{1,2}$ reproduce the two pieces of the vertex. Propagating gives (173)–(176) in the form

$$
 \phi_{12}=(D_{12}B-z[12]B)\mathcal E_{1,2}
 +\left(w_f D_{12}B-\frac{1+f}{2k}[12]B\right)\mathcal E_{12}.
$$

Dropping the last term would already spoil the scalar Neumann condition at $z=0$: the derivative of $-z[12]B$ would remain uncancelled.

## Spanning trees and the weight in (184)

Take an unordered partition of $W$ into blocks, and a spanning tree $T$ on the blocks, $W_T=\prod_{e\in T}W_e$, $D_T=\prod_{e\in T}D_e$. Reversing an edge changes both signs. Cutting an edge $ij$ separates $I\ni i$ from $J\ni j$. Following the unique oriented path between every pair replaces the telescoping chain proof by

$$
 \sum_{ij\in T} Q_{ij}X_{I|J}=\sum_{a<b} Q_{ab}X_{a|b}=\Box_N.
$$

For the two component trees set $H=W_{T_I}W_{T_J}\prod_s\hat\Phi(P_s)$. Their internal derivatives can be pulled outside the cross vertex: they preserve each child's total tangential momentum and commute with spacetime derivatives. To join the two trees one needs (183):

$$
 -\sum_{i\in I,j\in J}D_{ij}\big[\langle qi\rangle\langle jq\rangle X_{I|J}H\mathcal E_N\big]
 =X_{I|J}\big[zX_{I|J}+2(Y_I-Y_J)\big]H\mathcal E_N.
$$

There is a qualification to the wording of **(184)**. The relevant operator $L_u^J=\sum_{j\in J}\langle qj\rangle u\cdot\partial_j$ counts **bracket weight**, not ordinary total polynomial degree in the spinors. For example

$$
 L_u^J\langle jk\rangle=\langle qj\rangle\langle uk\rangle+\langle qk\rangle\langle ju\rangle=\langle qu\rangle\langle jk\rangle,
$$

with coefficient one, not two. Thus $\langle qj\rangle$ and $\langle jk\rangle$ each have weight one, a reciprocal bracket weight minus one. With this interpretation the authors' counting is right: $X_{I|J}H$ has $J$-weight $1+3(|J|-1)-4|J|=-|J|-2$. When the derivative hits $\langle qi\rangle\langle jq\rangle$ it gives $Y_i-Y_j$. Summing these terms and those from $XH$ before the outer minus gives $[|J|-(|J|+2)]Y_I-[|I|-(|I|+2)]Y_J$. Differentiating the wave supplies the $z$ term. The literal generalisation to arbitrary spinor-homogeneous sums of unequal bracket weights is not justified. This does not change (183). As a finite independent check I differentiated the two joining terms for $I=\{1,2\},J=\{3\}$, $T_I=12$, $q=(1,2)$, $\Upsilon=\mathbf1$, $\bar i=(1,3),(-2,1),(3,4)$ respectively. With symbolic unprimed spinors the rational residual vanishes separately at orders $z^0,z^1$.

Now $\langle qi\rangle\langle jq\rangle W_{T_I}W_{T_J}=Q_{ij}W_T$. Joining and marking an edge is bijective to cutting it, so summing over marked edges supplies $-\Box_N$ *inside* $D_T$. Applying the half-space inverse gives (179)–(180):

$$
\begin{aligned}
 \phi_W&=\sum_{\mathcal P,\,N\ge1}\sum_T D_T\left[W_T\prod_{s=1}^N\hat\Phi(P_s)\,\mathcal E_N\right]\prod_{t=1}^N a(P_t),\\
 a(W)&=\langle qW\rangle^4\sum_{\mathcal P,\,N\ge2}\sum_T D_T\left[W_T\prod_s\hat\Phi(P_s)\,w_f\right]\prod_t a(P_t),\qquad a(i)=1.
\end{aligned}
$$

Here $\mathcal P$ runs over the indicated partitions. Each merged spinor is an independent argument at its parent; $a(P)$ is the already computed amplitude relative to $\hat\Phi(P)=\langle qP\rangle^{-4}$ and stays **outside** the parent derivatives. Iteration produces nested partitions (188)–(194), with a separate tree sum at each node. Three leaves give three trees on the singleton split, three pair-plus-single splits (including $13|2$), and one fully merged wave. The maximum radial degrees are respectively two, one and zero.

## Amputation, total energy and use in CPS

With the boundary momentum delta function stripped, $\mathcal A_{0;W}=\int\mathrm d^3\vec x\,\mathrm dz\,\psi(0)\Box\phi_W$, $\vec k_0=-\vec k_W$. The fully merged term is killed. At other splits $\int_0^\infty e^{-(k_0+K)z}\mathrm dz\,\Box_N=K-k_0$. Thus (130), (198) follow from the merger recursions by replacing the **root** weight only: $w_f\mapsto\langle q0\rangle^2(K-k_0)$ for $S(W)$ and $\langle qW\rangle^4 w_f\mapsto\langle q0\rangle^4(K-k_0)$ for $a(W)$. In gravity the energy remains inside the derivatives; the additional terms are $\sum_{e\in T}[e]D_{T\setminus e}(W_T\prod_s\hat\Phi(P_s))$. Dependence on $f$ first survives at four points through internal mergers.

For $E_T=k_0+k_1+k_2$, $\langle12\rangle[12]=(K-k_0)E_T$ gives

$$
\begin{aligned}
 \mathcal A^{\rm YM}_{0;12}&=\frac{\langle q0\rangle^2[12]}{\langle q1\rangle\langle2q\rangle E_T},\\
 \mathcal A^{\rm GR}_{0;12}&=\frac{\langle q0\rangle^4[12]}{\langle q1\rangle^2\langle q2\rangle^2}
 \left(-\frac{[12]}{E_T^2}+\frac{2(Y_1-Y_2)}{\langle q1\rangle\langle q2\rangle E_T}\right).
\end{aligned}
$$

The double pole is from differentiating $1/E_T$; its coefficient is minus the square of the Yang–Mills residue. $E_T\to0$ requires continuation. §5 reports numerical evidence for noncommuting limits near half-collinear four-point data, not an all-order distributional limit. Nor does this compute full Dirichlet Einstein or Yang–Mills correlators: scalar Dirichlet does not fix the gauge field or the metric, changes of $q$ need not be proper at the boundary, and opposite-helicity exchanges are absent.

For the vault's `perturbation/cps-paqft-formalism/tree_cps_pipeline_note.md`, the directly reusable object is the map from incident coefficients to $\phi_W$. At a single internal line the change of prescription factorises:

$$
 (G_f-G_{f'})J(z)=\frac{f-f'}{2k}e^{-kz}\int_0^\infty e^{-kz'}J(z')\,\mathrm dz'.
$$

This is an exact test for the homogeneous part of a proposed sewing kernel. It is not a retarded Lorentzian inverse. At quadratic order the off-shell variation of $\int\psi\Box\phi$ has radial term $[-\psi\partial_z\delta\phi+(\partial_z\psi)\delta\phi]_{z=0}$ for regular decaying data. It vanishes for homogeneous fluctuations with the same self-adjoint Robin operator on both fields (or adjoint operators on the paired slots). For a momentum multiplier the transpose pairs $\vec k$ with $-\vec k$; arbitrary $f$ in the recursion alone does not prove this condition. The cubic derivative terms require their own boundary variation. Before interpreting the tree coefficients as canonical coordinates one needs an actual Lorentzian variational problem, $(\Theta+\delta\ell)|_\Gamma=\mathrm dc+\beta$, and the pullback of $\delta(\int_\Sigma\Theta-\int_{\partial\Sigma}c)$ including any remaining flux $\delta\beta$. Neither vanishing corner terms nor a canonical normalisation follow from cancelling $\Box_N$.
