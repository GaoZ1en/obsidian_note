---
paper id: 2607.13765v1
title: Perturbative algebraic quantum field theory with smoothened boundary
authors: [Kasia Rejzner, Michele Schiavina]
publication date: 2026-07-15T12:28
abstract: "We formulate quantisation of gauge field theories on globally hyperbolic Lorentzian manifolds with marked hypersurfaces within the framework of perturbative algebraic quantum field theory (pAQFT) enriched by the Batalin, Fradkin, Vilkovisky formalism (BV/BFV). This allows one to incorporate some crucial aspects of the local functorial approach to gauge field theory on manifolds with boundary within the algebraic setting. In particular, we provide a pAQFT-formulation of the modified classical and quantum master equations (after Cattaneo, Mnev and Reshetikhin CMR), as well as a constructive way to build a renormalised quantum BFV operator correcting the failure of the Quantum Master Equation by means of boundary terms (in the appropriate sense). We find that the renormalised quantum homotopy dg Lie algebra arising from the Anomalous Master Ward Identity becomes curved when boundaries are considered. The failure of the quantum master equation is thus encoded by a nontrivial curvature term in an $L_\\infty$ algebra. As a byproduct, we recover previous results of Hollands' on the relation between the (boundary) BRST charge and the BV operator, and we recover CMR's ansatz for the quantum BFV operator at leading perturbative order on causal cylinders in Abelian Yang--Mills theory."
comments: "62pp + refs"
pdf: "[[Attachments/Assets/Perturbative algebraic quantum field theory with smoothened boundary (2607.13765v1).pdf]]"
url: https://arxiv.org/abs/2607.13765v1
tags: []
---

# Classical BV Theory

## Variation of the Regulated Action

We consider a local BV action on a globally hyperbolic spacetime $\displaystyle{M}$ without boundary. To restrict the action to a compact region $\displaystyle{C}$, choose a smooth cutoff $\displaystyle{0\leq f\leq 1}$ of compact support, with $\displaystyle{C\subset\operatorname{supp}f}$ and $\displaystyle{f=1}$ on a compact interior region $\displaystyle{C'\Subset C}$. The fields are defined on $\displaystyle{M}$. We vary the regulated action at fixed $\displaystyle{f}$,

$$\begin{align}
L_f & =\int_M f\mathcal L, & \delta\mathcal L & =\mathcal E_a\delta\phi^a+\mathrm d\theta \\
\delta L_f & =\int_M f\mathcal E_a\delta\phi^a-\int_M\mathrm df\wedge\theta
\end{align}$$

where $\displaystyle{\mathrm d}$ is the spacetime exterior derivative and $\displaystyle{\delta}$ is the variation on field space. The second term is supported in the closure of the collar $\displaystyle{N=(\operatorname{supp}f)^\circ\setminus C'}$. For a first-order Lagrangian density the two terms give the functional derivative

$$\begin{align}
\dfrac{\delta L_f}{\delta\phi^a} & =f\mathcal E_a-(\partial_\mu f)\dfrac{\partial\mathcal L}{\partial(\partial_\mu\phi^a)}
\end{align}$$

The source derivative is obtained by varying the density before smearing its Euler derivative with $\displaystyle{f}$. Denoting the source derivative by $\displaystyle{e_f}$ and the boundary contribution by $\displaystyle{\Theta_f}$, we have

$$\begin{align}
e_f & =\int_M f\mathcal E_a\delta\phi^a, & \Theta_f & =-\int_M\mathrm df\wedge\theta, & \delta L_f & =e_f+\Theta_f
\end{align}$$

## Classical Master Equation

A field $\displaystyle{\phi^a}$ of ghost number $\displaystyle{g_a}$ is paired with an antifield $\displaystyle{\phi_a^*}$ of ghost number $\displaystyle{-1-g_a}$. The BV symplectic form $\displaystyle{\Omega}$ has degree $\displaystyle{-1}$. Its inverse $\displaystyle{\Pi}$ defines the degree-one antibracket $\displaystyle{(F,G)=\Pi(\delta F,\delta G)}$. Let $\displaystyle{Q}$ be the bulk BV vector field and define the smeared source vector by $\displaystyle{\iota_{Q_f}\Omega=e_f}$. For a bulk action satisfying the classical master equation modulo a divergence, the source self-bracket takes the form

$$\begin{align}
\dfrac{1}{2}\iota_Q\iota_Q\boldsymbol\omega & =\mathrm d j_{\rm src}, & \Omega & =\int_M\boldsymbol\omega \\
\dfrac{1}{2}\Pi(e_f,e_f) & =\int_M f^2\mathrm d j_{\rm src}=-2\int_M f\,\mathrm df\wedge j_{\rm src}
\end{align}$$

The antibracket of the regulated action uses its full functional derivative. Expanding in $\displaystyle{e_f}$ and $\displaystyle{\Theta_f}$ gives the degree-one current

$$\begin{align}
J_{\rm cl}^{\rm std}(f) & =-\dfrac{1}{2}(L_f,L_f) \\
 & =2\int_M f\,\mathrm df\wedge j_{\rm src}-\dfrac{1}{2}\left[\Pi(e_f,\Theta_f)+\Pi(\Theta_f,e_f)+\Pi(\Theta_f,\Theta_f)\right]
\end{align}$$

Each term contains a derivative of the cutoff. By the graded Jacobi identity,

$$\begin{align}
(L_f,J_{\rm cl}^{\rm std}(f)) & =0, & (L_f,(L_f,F)) & =-(J_{\rm cl}^{\rm std}(f),F)
\end{align}$$

To take a sharp boundary limit, let $\displaystyle{f_n}$ tend boundedly almost everywhere to the characteristic function $\displaystyle{\mathbf 1_C}$. On smooth field configurations we obtain

$$\begin{align}
\mathrm df_n & \longrightarrow \mathrm d\mathbf 1_C, & f_n\,\mathrm df_n=\dfrac{1}{2}\mathrm d(f_n^2) & \longrightarrow \dfrac{1}{2}\mathrm d\mathbf 1_C \\
\lim_{n\to\infty}\Theta_{f_n} & =-\int_M\mathrm d\mathbf 1_C\wedge\theta=\int_{\partial C}\theta
\end{align}$$

with the outward orientation on $\displaystyle{\partial C}$. Thus a switch from zero to one has weight one for $\displaystyle{\mathrm df}$ and weight $\displaystyle{1/2}$ for $\displaystyle{f\,\mathrm df}$.

The boundary fields are obtained by restricting the fields and the transverse jets entering $\displaystyle{\theta}$ to $\displaystyle{\partial C}$ and quotienting the kernel of the resulting two-form. Denote this map by $\displaystyle{\pi}$. For smooth BV–BFV data one imposes $\displaystyle{\iota_{Q_f}\iota_{Q_f}\delta\Theta_f=0}$. When the boundary two-form and the normalized current descend in the sharp limit, they define the BFV symplectic form $\displaystyle{\Omega_\partial}$ and boundary action $\displaystyle{S_\partial}$ by

$$\begin{align}
\pi^*\Omega_\partial & =\lim_{n\to\infty}\delta\Theta_{f_n}, & \pi^*S_\partial & =\lim_{n\to\infty}J_{\partial,n}
\end{align}$$

where $\displaystyle{J_{\partial,n}}$ is smeared with the chosen boundary orientation and weight. The degree-zero form $\displaystyle{\Omega_\partial}$ defines an even Poisson bracket. The bulk differential projects to $\displaystyle{Q_\partial=\{S_\partial,\cdot\}_\partial}$; on a closed cut the boundary master equation is $\displaystyle{\{S_\partial,S_\partial\}_\partial=0}$. At codimension $\displaystyle{k}$ the corresponding symplectic form and action have degrees $\displaystyle{k-1}$ and $\displaystyle{k}$.

# Quantum BV Theory

## Modified Quantum Master Equation

We split the action as $\displaystyle{L=L_0+V}$ and fix a gauge in which the free kinetic operator $\displaystyle{P}$ admits retarded and advanced Green operators $\displaystyle{G^R,G^A}$. These propagate the dynamical fields with the antifields held fixed. The causal propagator and the Peierls bracket are

$$\begin{align}
\Delta & =G^R-G^A, & \{F,G\}_P & =\langle F^{(1)},\Delta G^{(1)}\rangle
\end{align}$$

with right and left functional derivatives in the first and second slots. Choose the symmetric Hadamard part $\displaystyle{H}$ compatible with the free BV differential $\displaystyle{Q_0}$. On regular functionals the Hadamard product and the Feynman contraction kernel are given by

$$\begin{align}
W & =H+\dfrac{i}{2}\Delta, & W_{\rm F} & =H+\dfrac{i}{2}(G^R+G^A) \\
F\star_H G & =m\exp\!\left(\hbar\langle W,\partial\otimes\partial\rangle\right)(F\otimes G), & \dfrac{1}{i\hbar}[F,G]_{\star_H} & =\{F,G\}_P+\mathcal O(\hbar)
\end{align}$$

where $\displaystyle{m}$ is ordinary multiplication and the commutator is graded. Time-ordered products are obtained by Wick contractions with $\displaystyle{W_{\rm F}}$ and, for local vertices, by extending these products to coincident points by causal renormalization. Write $\displaystyle{\mathcal T}$ for the resulting time-ordering map. Ordinary multiplication in the $\displaystyle{\mathcal T}$ representation represents the time-ordered product.

If $\displaystyle{L_0}$ includes the quadratic terms linear in antifields, $\displaystyle{Q_0=\delta_{\rm KT}+\gamma_0}$ contains both the free equations and the linear BRST transformation. In the minimal free splitting we retain only the antifield-independent quadratic action $\displaystyle{L_{00}}$ in $\displaystyle{L_0}$. Then $\displaystyle{Q_{00}=\delta_{\rm KT}}$ sends antifields to the free equations and annihilates fields, and $\displaystyle{J_{00}^{\rm std}=0}$. In either splitting the free differential acts on the ambient spacetime; the interaction $\displaystyle{V}$ is smeared with $\displaystyle{f}$.

For an even local vertex $\displaystyle{U}$ of ghost number zero, the anomalous master Ward identity is

$$\begin{align}
Q_{0,\mathcal T} & =\mathcal T^{-1}Q_0\mathcal T \\
Q_{0,\mathcal T}e^{iU/\hbar} & =\dfrac{i}{\hbar}\kappa(U)e^{iU/\hbar}, & \kappa(U) & =Q_0U+\dfrac{1}{2}(U,U)-i\hbar\mathcal A(U)
\end{align}$$

where $\displaystyle{\mathcal A}$ is the local anomaly for the chosen time ordering and the exponential is a formal series in the coupling. The modified quantum master equation requires a renormalized degree-one current $\displaystyle{J}$ such that

$$\begin{align}
\kappa(V) & =-J, & \operatorname{supp}J & \subseteq\overline N
\end{align}$$

At tree level we can express this current in terms of the self-brackets of the regulated actions. Writing $\displaystyle{L_f=L_{0,f}+V}$, we obtain

$$\begin{align}
B_0(V) & =Q_0V-(L_{0,f},V) \\
-\kappa_{\rm cl}(V) & =-(L_{0,f},V)-\dfrac{1}{2}(V,V)-B_0(V) \\
 & =J_{\rm cl}^{\rm std}(f)-J_{0,\rm cl}^{\rm std}(f)-B_0(V)
\end{align}$$

The two free transformations in $\displaystyle{B_0}$ agree where $\displaystyle{f=1}$. Their difference contributes to the current in the collar. At higher orders a cohomologically trivial bulk anomaly can be removed by finite local counterterms, which also change the representative of $\displaystyle{J}$. A nontrivial bulk anomaly obstructs the modified master equation.

## Interacting BV Differentials

Consider a homogeneous observable $\displaystyle{F}$ of parity $\displaystyle{|F|}$. The formal scattering matrix and the time-ordered insertion of $\displaystyle{F}$ are

$$\begin{align}
S & =\mathcal T(e^{iV/\hbar}), & U_F & =\mathcal T(e^{iV/\hbar}F)
\end{align}$$

The retarded and advanced Møller maps act by

$$\begin{align}
R(F) & =S^{-1}\star_H U_F, & A(F) & =U_F\star_H S^{-1}
\end{align}$$

where the inverse is taken with respect to $\displaystyle{\star_H}$. Since $\displaystyle{A(F)=S\star_H R(F)\star_H S^{-1}}$, the two maps induce the same interacting product $\displaystyle{F\star_V G=R^{-1}(R(F)\star_H R(G))}$. The corresponding BV differentials are $\displaystyle{Q_V^R=R^{-1}Q_0R}$ and $\displaystyle{Q_V^A=A^{-1}Q_0A}$.

Differentiating the master Ward identity in the direction $\displaystyle{F}$, with a graded parameter so that the perturbed vertex remains even, gives

$$\begin{align}
D_VF & =\kappa'(V)[F]=Q_0F+(V,F)-i\hbar\mathcal A'(V)[F] \\
Q_0 U_F & =U_{D_VF}-\dfrac{i}{\hbar}U_{JF}, & Q_0 S & =-\dfrac{i}{\hbar}U_J
\end{align}$$

Acting on the inverse scattering matrix in $\displaystyle{R(F)}$ gives $\displaystyle{Q_0(S^{-1})=-S^{-1}\star_H(Q_0S)\star_H S^{-1}}$. In $\displaystyle{A(F)}$ the same variation acts on the right of $\displaystyle{U_F}$ with the sign $\displaystyle{(-1)^{|F|}}$. Substituting the two variations, we obtain

$$\begin{align}
Q_V^R F & =D_VF+\dfrac{i}{\hbar}\Omega_J^R F, & \Omega_J^R F & =J\star_V F-JF \\
Q_V^A F & =D_VF+\dfrac{i}{\hbar}\Omega_J^A F, & \Omega_J^A F & =(-1)^{|F|}F\star_V J-JF \\
(Q_V^R-Q_V^A)F & =\dfrac{i}{\hbar}[J,F]_{\star_V}
\end{align}$$

Both differentials square to zero since $\displaystyle{Q_0^2=0}$. For local insertions the products are understood through the corresponding renormalized time products. In particular, using $\displaystyle{U_F=S\star_H R(F)=A(F)\star_H S}$ gives

$$\begin{align}
U_{Q_V^R F} & =Q_0U_F+\dfrac{i}{\hbar}A(J)\star_H U_F \\
U_{Q_V^A F} & =Q_0U_F+\dfrac{i}{\hbar}(-1)^{|F|}U_F\star_H R(J)
\end{align}$$

## Higher Ward Identities

To obtain the Ward identities for several insertions, conjugate $\displaystyle{Q_{0,\mathcal T}}$ by ordinary multiplication by $\displaystyle{e^{iV/\hbar}}$. The conjugated operator and its action on the unit are

$$\begin{align}
\widehat Q_V F & =e^{-iV/\hbar}Q_{0,\mathcal T}(e^{iV/\hbar}F), & \widehat Q_V^2 & =0, & \widehat Q_V(1) & =-\dfrac{i}{\hbar}J
\end{align}$$

In the graded symmetric convention let $\displaystyle{\ell_n=\kappa^{(n)}(V)}$. Expanding in graded parameters $\displaystyle{t_i}$ for which $\displaystyle{\sum_i t_i F_i}$ is even gives

$$\begin{align}
\ell_0 & =-J, & \ell_1(F) & =D_VF \\
\ell_2(F,G) & =(F,G)_{\rm pol}-i\hbar\mathcal A''(V)[F,G] \\
\ell_n(F_1,\ldots,F_n) & =-i\hbar\mathcal A^{(n)}(V)[F_1,\ldots,F_n],\qquad n\geq 3
\end{align}$$

where $\displaystyle{(F,G)_{\rm pol}}$ denotes the polarization of $\displaystyle{(U,U)/2}$ with these parameters. Differentiating the exponential Ward identity assigns a subset $\displaystyle{I}$ of the insertions to $\displaystyle{\kappa}$ and the remaining insertions to the exponential. For $\displaystyle{a=i/\hbar}$ this gives

$$\begin{align}
\widehat Q_V\!\left(\prod_{i=1}^n F_i\right) & =\sum_{I\subseteq\{1,\ldots,n\}}\epsilon_I a^{1-|I|}\ell_{|I|}(F_I)\prod_{j\notin I}F_j
\end{align}$$

with the Koszul sign $\displaystyle{\epsilon_I}$ of the permutation. Applying $\displaystyle{\widehat Q_V}$ a second time yields the curved $\displaystyle{L_\infty}$ identities. In degrees zero and one they read

$$\begin{align}
\ell_1(\ell_0) & =0, & D_V^2 F & =-\ell_2(\ell_0,F)
\end{align}$$

Thus the square of the bulk operation $\displaystyle{D_V}$ is determined by an insertion of the boundary current.

## Past and Future Cauchy Surfaces

Take two Cauchy surfaces $\displaystyle{\Sigma_-,\Sigma_+}$ with disjoint collars $\displaystyle{N_-,N_+}$, and an observable $\displaystyle{F}$ supported between them. Assume compact spatial slices or a spatial cutoff equal to one on the causal region under consideration, with no lateral current contribution. Decompose $\displaystyle{J=J^-+J^+}$ according to the support of $\displaystyle{\mathrm df}$. The two terms include the opposite orientations of the past and future switches. By causal factorization the later insertion stands on the left in the time-ordered product, so that

$$\begin{align}
JF & =J^+\star_V F+(-1)^{|F|}F\star_V J^- \\
\Omega_J^R F & =J\star_V F-JF=[J^-,F]_{\star_V} \\
\Omega_J^A F & =(-1)^{|F|}F\star_V J-JF=-[J^+,F]_{\star_V}
\end{align}$$

For a conserved current the two charges can cancel in $\displaystyle{J^-+J^+}$ on shell. The retarded correction still acts by the past charge alone.

# Quantization on a Cauchy Surface

## Free Scalar Field

Consider a free Klein–Gordon field with smooth compactly supported Cauchy data on $\displaystyle{\Sigma}$. Let $\displaystyle{n}$ denote the future-directed unit normal and $\displaystyle{\mathrm d\sigma}$ the induced volume form. The field and its momentum satisfy

$$\begin{align}
q & =\phi|_\Sigma, & p & =\nabla_n\phi|_\Sigma, & \{q(x),p(y)\}_{\rm can} & =\delta_\Sigma(x,y)
\end{align}$$

With $\displaystyle{\Delta(z,y)=\{\phi(z),\phi(y)\}_P}$, the solution determined by the data is

$$\begin{align}
\phi(z)=\beta(q,p)(z) & =\int_\Sigma\mathrm d\sigma_y\left[\nabla_{n_y}\Delta(z,y)\,q(y)-\Delta(z,y)\,p(y)\right]
\end{align}$$

Indeed the coefficients of $\displaystyle{q}$ and $\displaystyle{p}$ are respectively $\displaystyle{\{\phi(z),p(y)\}_P}$ and $\displaystyle{-\{\phi(z),q(y)\}_P}$. The equal-time data of $\displaystyle{\Delta}$ reproduce $\displaystyle{q,p}$ on the cut. By uniqueness of the Cauchy solution the pullback to initial data satisfies

$$\begin{align}
\{\beta^*F,\beta^*G\}_{\rm can} & =\beta^*\{F,G\}_P
\end{align}$$

On regular polynomial functionals of the data introduce the contraction operators

$$\begin{align}
B & =\int_\Sigma\mathrm d\sigma_y\,\dfrac{\delta}{\delta q(y)}\otimes\dfrac{\delta}{\delta p(y)}, & K & =\int_\Sigma\mathrm d\sigma_y\,\dfrac{\delta^2}{\delta q(y)\delta p(y)}
\end{align}$$

where $\displaystyle{B^t}$ exchanges the two slots. The Weyl and standard products are given by

$$\begin{align}
F\star_{\rm W}G & =m\exp\!\left(\dfrac{i\hbar}{2}(B-B^t)\right)(F\otimes G) \\
F\star_{\rm st}G & =m\exp(-i\hbar B^t)(F\otimes G)
\end{align}$$

Acting on an ordinary product, $\displaystyle{K}$ gives a cross term $\displaystyle{B+B^t}$. The change of ordering is therefore

$$\begin{align}
N(F\star_{\rm st}G) & =NF\star_{\rm W}NG, & N & =\exp\!\left(\dfrac{i\hbar}{2}K\right)
\end{align}$$

For a single canonical pair this gives $\displaystyle{q\star_{\rm st}p=qp}$ and $\displaystyle{q\star_{\rm W}p=qp+i\hbar/2}$. Since $\displaystyle{\beta}$ is linear, its pullback preserves every Weyl contraction. Writing $\displaystyle{\alpha_H=\exp(\hbar\langle H,\partial^2\rangle/2)}$ for the change from bulk Weyl to Wick symbols, we obtain the map from bulk Wick symbols to standard symbols on $\displaystyle{\Sigma}$,

$$\begin{align}
T_\Sigma & =N^{-1}\beta^*\alpha_H^{-1}, & T_\Sigma(F\star_H G) & =T_\Sigma F\star_{\rm st}T_\Sigma G
\end{align}$$

The scalar Cauchy data carry a nonzero symplectic form but no gauge constraint. In particular, adding an antifield-independent scalar potential gives $\displaystyle{Q_{00}V=(V,V)=0}$ and generates no classical BFV charge.

## Boundary States

For a gauge theory the boundary action $\displaystyle{S_\partial}$ generates a differential on boundary observables. To act on states we choose a polarization of the boundary fields and quantize $\displaystyle{S_\partial}$ in this polarization. Denoting the resulting operator by $\displaystyle{\widehat\Omega_\partial}$, the modified master equation for a boundary state $\displaystyle{Z}$ with residual BV fields is

$$\begin{align}
(\hbar^2\Delta_{\rm res}+\widehat\Omega_\partial)Z & =0
\end{align}$$

where $\displaystyle{\Delta_{\rm res}}$ acts on the residual fields. On operators representing boundary observables the charge acts by its graded commutator.

# Abelian Yang–Mills Theory

## Gauge-Fixed Action and Boundary Current

We consider a trivial $\displaystyle{U(1)}$ bundle on four-dimensional Minkowski spacetime with signature $\displaystyle{(-+++)}$ and orientation $\displaystyle{\mathrm dt\wedge\mathrm d^3x}$. The field content consists of the gauge field $\displaystyle{A_\mu}$, ghost $\displaystyle{c}$, antighost $\displaystyle{\bar c}$, auxiliary field $\displaystyle{b}$, and their antifield densities. Their ghost numbers are

$$\begin{align}
\operatorname{gh}(A_\mu,c,\bar c,b) & =(0,1,-1,0), & \operatorname{gh}(A^{*\mu},c^*,\bar c^*,b^*) & =(-1,-2,0,-1)
\end{align}$$

In the minimal free splitting the Lagrangian densities are

$$\begin{align}
\mathcal L_{00} & =\dfrac{1}{4}F_{\mu\nu}F^{\mu\nu}-b\partial_\mu A^\mu+\dfrac{\xi}{2}b^2-\partial_\mu\bar c\,\partial^\mu c \\
\mathcal V & =A^{*\mu}\partial_\mu c-\bar c^* b, & F_{\mu\nu} & =\partial_\mu A_\nu-\partial_\nu A_\mu
\end{align}$$

where $\displaystyle{\xi}$ is the gauge-fixing parameter. We use the Darboux antibracket

$$\begin{align}
(F,G) & =\sum_a\int\mathrm d^4x\left(F\dfrac{\overleftarrow\delta}{\delta\phi^a}\dfrac{\overrightarrow\delta}{\delta\phi_a^*}G-F\dfrac{\overleftarrow\delta}{\delta\phi_a^*}\dfrac{\overrightarrow\delta}{\delta\phi^a}G\right)
\end{align}$$

Acting on fields and antifields with the interior differential $\displaystyle{s=(L,\cdot)}$ gives

$$\begin{align}
sA_\mu & =\partial_\mu c, & s\bar c & =b, & sc & =sb=0 \\
sA^{*\mu} & =-\partial_\nu F^{\nu\mu}+\partial^\mu b, & sc^* & =\Box\bar c-\partial_\mu A^{*\mu} \\
sb^* & =-\partial\cdot A+\xi b-\bar c^*, & s\bar c^* & =-\Box c
\end{align}$$

where $\displaystyle{\Box=\partial^\mu\partial_\mu}$. In particular $\displaystyle{s^2b^*=-\Box c+\Box c=0}$ and $\displaystyle{s^2c^*=\Box b+\partial_\mu\partial_\nu F^{\nu\mu}-\Box b=0}$ off shell. The gauge-fixing and ghost terms follow from $\displaystyle{s[\bar c(-\partial\cdot A+\xi b/2)]}$ by writing $\displaystyle{\bar c\Box c=\partial_\mu(\bar c\partial^\mu c)-\partial_\mu\bar c\,\partial^\mu c}$. We use the first-derivative density above in the regulated action.

Smearing $\displaystyle{V=\int\mathrm d^4x\,f\mathcal V}$ gives $\displaystyle{(V,V)=0}$. Acting with the ambient free differential on the two antifields in $\displaystyle{V}$, we obtain

$$\begin{align}
\kappa_{\rm cl}(V) & =Q_{00}V \\
 & =\int\mathrm d^4x\,f\left[(-\partial_\nu F^{\nu\mu}+\partial^\mu b)\partial_\mu c+b\Box c\right] \\
 & =\int\mathrm d^4x\,f\partial_\nu k^\nu=-\int\mathrm d^4x\,(\partial_\nu f)k^\nu \\
k^\nu & =-F^{\nu\mu}\partial_\mu c+b\partial^\nu c
\end{align}$$

where $\displaystyle{F^{\nu\mu}\partial_\nu\partial_\mu c=0}$ by antisymmetry. To evaluate the self-bracket of the full regulated action, smear the free action with the same $\displaystyle{f}$. Its transformations of the two antifields become

$$\begin{align}
(L_{00,f},A^{*\mu}) & =f(-\partial_\nu F^{\nu\mu}+\partial^\mu b)-(\partial_\nu f)F^{\nu\mu}+b\partial^\mu f \\
(L_{00,f},\bar c^*) & =-\partial_\mu(f\partial^\mu c)
\end{align}$$

Substituting in the mixed bracket gives

$$\begin{align}
(L_{00,f},V) & =\int\mathrm d^4x\left[f^2\partial_\nu k^\nu+f(\partial_\nu f)(k^\nu+b\partial^\nu c)\right] \\
 & =\int\mathrm d^4x\,f(\partial_\nu f)F^{\nu\mu}\partial_\mu c
\end{align}$$

Both diagonal brackets vanish, hence $\displaystyle{J_{\rm cl}^{\rm std}(f)=-(L_{00,f},V)}$. Subtracting $\displaystyle{B_0(V)=Q_{00}V-(L_{00,f},V)}$ gives the adjusted current

$$\begin{align}
J_{\rm cl} & =\int\mathrm d^4x\,(\partial_\nu f)\left(-F^{\nu\mu}\partial_\mu c+b\partial^\nu c\right)
\end{align}$$

which includes the contribution of the auxiliary field and has unit weight at the past switch.

## Boundary Symplectic Form and Charge

On a future-oriented constant-time surface $\displaystyle{\Sigma}$ introduce the boundary fields

$$\begin{align}
a_i & =A_i|_\Sigma, & x & =-A_t|_\Sigma, & E^i & =F^{0i}|_\Sigma \\
u & =(A^{*0}+\dot{\bar c})|_\Sigma, & j & =-\dot c|_\Sigma
\end{align}$$

where $\displaystyle{x\,\mathrm d^3x}$ and $\displaystyle{j\,\mathrm d^3x}$ are the pullbacks of $\displaystyle{*A}$ and $\displaystyle{*\mathrm dc}$ respectively. Taking a variation of the action and collecting the time endpoint terms, we obtain

$$\begin{align}
\theta_\Sigma & =\int_\Sigma\mathrm d^3x\left(E^i\delta a_i-b\delta x+u\delta c+j\delta\bar c\right), & \Omega_\Sigma & =\delta\theta_\Sigma
\end{align}$$

Here the varied coordinate stands on the right. In particular the variation of the ghost kinetic term $\displaystyle{\dot{\bar c}\dot c}$ contributes $\displaystyle{\dot{\bar c}\,\delta c-\dot c\,\delta\bar c}$ at the endpoint. Quotienting the kernel of $\displaystyle{\Omega_\Sigma}$ leaves the Darboux pairs $\displaystyle{(a_i,E^i),(x,-b),(c,u),(\bar c,j)}$, with $\displaystyle{\{q,p\}_\Sigma=+\delta}$ and symmetric bracket for an odd pair.

For spatially compact data the charge on the past cut is

$$\begin{align}
H_\Sigma & =\int_\Sigma\mathrm d^3x\,k^0 \\
 & =\int_\Sigma\mathrm d^3x\left(-E^i\partial_i c+bj\right)=\int_\Sigma\mathrm d^3x\left(c\partial_iE^i+bj\right)
\end{align}$$

The first term pairs the ghost with the Gauss constraint. Taking the bracket $\displaystyle{X=\{H_\Sigma,\cdot\}_\Sigma}$, we find

$$\begin{align}
Xa_i & =\partial_i c, & Xu & =\partial_i E^i, & Xx & =j, & X\bar c & =b \\
XE^i & =0, & Xc & =0, & Xb & =0, & Xj & =0
\end{align}$$

These transformations agree with the restriction of $\displaystyle{s}$ to the cut; in particular $\displaystyle{su=sA^{*0}+\dot b=\partial_i E^i}$. Since $\displaystyle{E^i,c,b,j}$ are invariant, $\displaystyle{\{H_\Sigma,H_\Sigma\}_\Sigma=0}$.

To quantize the charge, choose polarized wavefunctions $\displaystyle{\psi(a,c,x,j)}$ on a polynomial test domain. Placing the configuration variables on the left and representing $\displaystyle{E^i}$ and $\displaystyle{-b}$ by derivatives gives

$$\begin{align}
\widehat E^i & =-i\hbar\dfrac{\delta}{\delta a_i}, & \widehat{-b} & =-i\hbar\dfrac{\delta}{\delta x} \\
\widehat H_\Sigma & =i\hbar\int_\Sigma\mathrm d^3x\left[(\partial_i c)\dfrac{\delta}{\delta a_i}+j\dfrac{\delta}{\delta x}\right]
\end{align}$$

The coefficients are odd and independent of $\displaystyle{a_i,x}$, so $\displaystyle{\widehat H_\Sigma^2=0}$. In the polarization $\displaystyle{\psi(a,c,b,\bar c)}$ it is $\displaystyle{b}$ that acts by multiplication and $\displaystyle{j}$ is represented by $\displaystyle{i\hbar\,\delta^L/\delta\bar c}$. The same monomial $\displaystyle{bj}$ is then represented by $\displaystyle{i\hbar b\,\delta^L/\delta\bar c}$. Its graded adjoint action gives both $\displaystyle{Xx=j}$ and $\displaystyle{X\bar c=b}$.

## Peierls Bracket of the Charge

Set the external antifields to zero and take $\displaystyle{\xi=-1}$. The field equations give

$$\begin{align}
b & =-\partial\cdot A, & \partial_iE^i & =\dot b, & \Box A_\mu & =\Box c=\Box\bar c=\Box b=0
\end{align}$$

The charge reduces to the wave pairing on $\displaystyle{\Sigma_t}$,

$$\begin{align}
H_t & =W_t(c,b), & W_t(v,w) & =\int_{\Sigma_t}\mathrm d^3x\,(v\dot w-\dot v\,w) \\
\partial_t W_t(v,w) & =\int_{\Sigma_t}\mathrm d^3x\,\partial_i(v\partial_i w-\partial_i v\,w)=0
\end{align}$$

where in the last line $\displaystyle{v,w}$ solve the wave equation and the spatial flux vanishes. Thus the current smeared across a past collar with $\displaystyle{\int\mathrm dt\,\dot f_-=1}$ equals $\displaystyle{J^-=\int\mathrm dt\,\dot f_- H_t=H_\Sigma}$ on shell.

Let $\displaystyle{D_y(z)=D(z-y)}$ be the scalar wave kernel with $\displaystyle{D_y|_{t_z=t_y}=0}$ and $\displaystyle{\partial_{t_z}D_y|_{t_z=t_y}=\delta^3(\mathbf z-\mathbf y)}$. In this gauge the brackets entering the charge calculation are

$$\begin{align}
\{A_\mu(z),A_\nu(y)\}_P & =\eta_{\mu\nu}D_y(z), & \{c(z),\bar c(y)\}_P & =-D_y(z) \\
\{b(z),A_\mu(y)\}_P & =-\partial_{z^\mu}D_y(z), & \{b(z),b(y)\}_P & =0
\end{align}$$

By conservation, $\displaystyle{W_t(v,D_y)=W_{t_y}(v,D_y)=v(y)}$. Using $\displaystyle{\partial_{z^\mu}D_y=-\partial_{y^\mu}D_y}$ then gives the action of the charge at an arbitrary bulk point,

$$\begin{align}
\{J^-,A_\mu(y)\}_P & =-W_t(c,\partial_{z^\mu}D_y)=\partial_\mu c(y) \\
\{J^-,\bar c(y)\}_P & =W_t(b,D_y)=b(y), & \{J^-,c(y)\}_P & =\{J^-,b(y)\}_P=0
\end{align}$$

On regular polynomial observables these brackets extend by the graded Leibniz rule. Let $\displaystyle{\beta}$ now be the solution map for the gauge-fixed wave equations. For $\displaystyle{F}$ supported between the two collars, the leading action of the retarded current insertion is

$$\begin{align}
\beta^*\!\left(\left.\dfrac{1}{i\hbar}\Omega_J^R F\right|_{\hbar^0}\right) & =\beta^*\{J^-,F\}_P=\{H_\Sigma,\beta^*F\}_\Sigma
\end{align}$$

For a polarized symbol $\displaystyle{g}$ and its multiplication operator $\displaystyle{M_g}$, the same action is $\displaystyle{[\widehat H_\Sigma,M_g]_{\rm gr}/(i\hbar)=M_{Xg}}$. In $\displaystyle{Q_V^R}$ the insertion has coefficient $\displaystyle{i/\hbar=-1/(i\hbar)}$, so at this order it cancels the bulk BRST variation on the gauge-fixed solutions.

# Physical Observables and States

On a causal cylinder with the minimal free splitting, let $\displaystyle{q_H=R(J^-)}$ be the interacting past charge. When the renormalized current satisfies the BRST conservation Ward identity and $\displaystyle{B_0(V)=0}$, it is the retarded interacting BRST charge. Applying the retarded map to the differential between the two cuts gives

$$\begin{align}
Q_{00}R(F) & =R(D_VF)+\dfrac{i}{\hbar}[q_H,R(F)]_{\star_H}
\end{align}$$

Assume the free Koszul–Tate complex resolves the equations of motion. Taking its cohomology on the Møller image puts the interacting fields on shell. If the charge preserves closed and exact observables, the action induced by $\displaystyle{D_V}$ on closed representatives is

$$\begin{align}
[R(D_VF)] & =\left[\dfrac{1}{i\hbar}[q_H,R(F)]_{\star_H}\right]
\end{align}$$

where the outer brackets denote on-shell classes. Since $\displaystyle{q_H}$ is odd, the square of its graded adjoint action satisfies

$$\begin{align}
[q_H,[q_H,G]_{\star_H}]_{\star_H} & =[q_H\star_H q_H,G]_{\star_H}
\end{align}$$

If $\displaystyle{q_H\star_H q_H}$ is central on shell, the induced BRST operation squares to zero. The physical observables are its ghost-number-zero cohomology classes.

For the Kugo–Ojima construction take a Krein-space representation in which the charge acts by a symmetric operator $\displaystyle{\widehat q}$ on a common invariant domain $\displaystyle{\mathcal D}$, with $\displaystyle{\widehat q^2=0}$. For $\displaystyle{\psi\in\ker\widehat q}$ and $\displaystyle{\chi\in\mathcal D}$,

$$\begin{align}
\langle\psi,\widehat q\chi\rangle & =\langle\widehat q\psi,\chi\rangle=0
\end{align}$$

so the inner product descends to the quotient by exact states. If its restriction to $\displaystyle{\ker\widehat q}$ is positive semidefinite and the null subspace equals the space of exact states (closed in the chosen domain topology), the physical Hilbert space is

$$\begin{align}
\mathcal H_{\rm phys} & =\overline{\ker\widehat q/\operatorname{im}\widehat q}
\end{align}$$

where the completion is taken in the induced norm. A closed observable preserves the kernel and the image of the charge, while an exact observable sends closed states to exact states. Its action on $\displaystyle{\mathcal H_{\rm phys}}$ therefore depends only on its BRST class on the common physical domain.
