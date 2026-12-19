---
paper id: 2612.22079v1
title: Dynamical degrees of freedom in nonlinear $f(Q)$ gravity
authors:
  - Jin-Jian Song
  - Jia-Jun Chen
  - Xian Gao
publication date: 2026-12-14T12:04:21Z
abstract: |-
  In coincident gauge the metric velocity Hessian of nonlinear f(Q) gravity has generic rank seven, but a pair of primary constraints has nonzero bracket. The authors obtain eight local dynamical pairs, exhibit an unbounded reduced Hamiltonian, and explain the rank loss on flat FLRW backgrounds.
comments: "8 pages, 1 figure"
url: https://arxiv.org/abs/2612.22079v1
summary: "The same shift Hessian fixes the last Dirac multiplier and cancels the second-class measure factor upon reduction, on the patch with nonparallel gradients and nonzero transverse Hessian."
tags: []
---

# Eight pairs from a rank-seven metric Hessian

The velocities that occur only linearly determine a two-form on the primary surface. Its rank, not the number of missing squares in the kinetic energy, determines how many consistency equations remain to be imposed. Here the null direction of that form is a shift along an intersection of two level surfaces. The second derivative of one defining function **along the tangent with its components held fixed** decides whether this last shift can be eliminated.

References are to the [v1 PDF](https://arxiv.org/pdf/2612.22079v1), pages 1–8 (PDF and printed pagination agree, first page unnumbered); the [HTML](https://arxiv.org/html/2612.22079v1) uses consecutive numbers in the appendices. The local measure calculation and the boundary bookkeeping below are additions to the paper.

## The coincident gauge and the velocity terms

In four dimensions, $(-+++)$, $M_{\rm Pl}^2/2=1$, a flat torsion-free connection is locally given by $\Gamma^\lambda{}_{\mu\nu}=(\partial x^\lambda/\partial\xi^a)\partial_\mu\partial_\nu\xi^a$. For compactly supported diffeomorphisms, writing the variational derivatives relative to $\sqrt{-g}$ and varying $g_{\mu\nu}$, the Noether identity is $-2\mathring\nabla_\mu E^\mu{}_{\nu}+E_a\partial_\nu\xi^a=0$. An invertible $\partial_\nu\xi^a$ makes the vacuum connection equations consequences of the metric equations. Set $\xi^a=x^a$; there is no residual arbitrary local diffeomorphism. This argument says nothing about inequivalent affine holonomies or surface generators.

Now $Q_{\alpha\mu\nu}=\partial_\alpha g_{\mu\nu}$, $Q_\alpha=g^{\mu\nu}Q_{\alpha\mu\nu}$, $\tilde Q_\alpha=g^{\mu\nu}Q_{\mu\alpha\nu}$. With the signs of (1)–(2),

$$
\begin{aligned}
 Q&=\tfrac14 Q_{\alpha\mu\nu}Q^{\alpha\mu\nu}
 -\tfrac12 Q_{\alpha\mu\nu}Q^{\mu\nu\alpha}
 -\tfrac14 Q_\alpha Q^\alpha+\tfrac12 Q_\alpha\tilde Q^\alpha,\\
 S&=-\int\sqrt{-g}\,f(Q)\,d^4x
 \quad\longleftrightarrow\quad \int\sqrt{-g}\,[-\phi Q+U(\phi)]\,d^4x,\\
 \phi&=f'(q),\qquad U=\phi q-f(q),\qquad U'=q .
\end{aligned}
$$

Use one branch with $f'f''\ne0$. The $\phi$ equation is $Q=q$. Let $h=\det h_{ij}>0$, $N>0$, $K_{ij}=(\dot h_{ij}-D_iN_j-D_jN_i)/(2N)$, $\sigma=\sqrt h/N$. In $-Q={}^{(3)}R+K_{ij}K^{ij}-K^2+\mathring\nabla_\mu W^\mu$ the vector $W^\mu=2Kn^\mu-2a^\mu+Q^\mu-\tilde Q^\mu$ has components (Appendix A)

$$
 \sqrt{-g} W^0=-\sigma\partial_iN^i,\qquad
 \sqrt{-g} W^i=N\sqrt h\,U^i+\sigma(\dot N^i+X^i),\quad
 U^i=h^{-1}\partial_j(hh^{ij}),\quad X^i=N^i\partial_jN^j-N^j\partial_jN^i .
$$

For example $Q^\mu-\tilde Q^\mu=(-g)^{-1}\partial_\nu[(-g)g^{\mu\nu}]$. Its time component times $\sqrt{-g}$ is $[-\dot h+\partial_i(hN^i)]/(N\sqrt h)$; $2\sqrt h K$ cancels $\dot h$ and leaves $-\sigma\partial_iN^i$. Separate $\partial_\mu(\phi\sqrt{-g}W^\mu)$ **before** the Legendre transform. The remaining density is

$$
 \mathcal L=N\sqrt h\,[\phi({}^{(3)}R+K_{ij}K^{ij}-K^2)+U-U^i\partial_i\phi]
 +\sigma[(\partial_iN^i)\dot\phi-\partial_i\phi(\dot N^i+X^i)].
$$

All spatial integrations below are local, with variations and smearings supported away from the boundary. The endpoint of the separated divergence changes the potential by $\delta\int_\Sigma\phi\sqrt{-g} W^0$, not its exterior derivative. Its spatial part cannot be dropped at a physical wall.

## Primary brackets and the only secondary constraint

Inverting $\pi^{ij}=\sqrt h\,\phi(K^{ij}-Kh^{ij})$ gives $K_{ij}=(\pi_{ij}-\pi h_{ij}/2)/(\sqrt h\,\phi)$. Thus, with $D$ acting on the weight-one momentum density and $J_i=2h_{ij}D_k\pi^{kj}$,

$$
\begin{aligned}
 H_C&=\int d^3x\left[\frac{N}{\sqrt h\,\phi}(\pi_{ij}\pi^{ij}-\tfrac12\pi^2)-N^iJ_i
 -N\sqrt h(\phi\,{}^{(3)}R+U-U^i\partial_i\phi)+\sigma X^i\partial_i\phi\right],\\
 \Phi_N&=\pi_N,\qquad \Phi_i=\pi_i+\sigma\partial_i\phi,\qquad
 \Phi_\phi=\pi_\phi-\sigma\partial_iN^i .
\end{aligned}
$$

These five primaries vanish weakly. $J_i$ alone is not a diffeomorphism constraint. For independent tests, $\{q,p\}=+\delta^3$, the two canonical pairs in the mixed bracket give (6)

$$
 \{\Phi_i[\beta^i],\Phi_\phi[\gamma]\}
 =-\int d^3x\,[\beta^i\partial_i(\gamma\sigma)+\gamma\partial_i(\beta^i\sigma)]
 =-\int d^3x\,\beta^i\gamma\partial_i\sigma .
$$

The discarded divergence is $-\partial_i(\beta^i\gamma\sigma)$. Neither term alone gives a multiplication operator. In the order $(N,i,\phi)$ the coefficient of the delta function is

$$
 \Omega_{AB}=\begin{pmatrix}0&A_j&B\\-A_i&0&C_i\\-B&-C_j&0\end{pmatrix},\qquad
 A_i=\frac{\sigma}{N}\partial_i\phi,\quad B=-\frac{\sigma}{N}\partial_iN^i,\quad C_i=-\partial_i\sigma .
$$

Set $w^i=\epsilon^{ijk}\partial_j\phi\,\partial_k\sigma$ with $\epsilon^{123}=1$. Removing shift row and column $k$ gives determinant $(\sigma w^k/N)^2$. If $w\ne0$ the only kernel is $(0,w^i,0)$. Contracting the shift variation of $-H_C$ with $w$ kills all terms proportional to $\partial_i\phi,\partial_i\sigma$. In particular the variation of $-\sigma (N^i\partial_i\phi)\partial_jN^j$ supplies $w^i\partial_i(\sigma N^k\partial_k\phi)$, and the other shift term supplies $\sigma w^i[(\partial_iN^k)\partial_k\phi-N^k\partial_k\partial_i\phi]$. Hence

$$
 \Psi=w^i[J_i+2\sigma(\partial_iN^k)\partial_k\phi]\approx0 .
$$

The generator $\tilde\Phi_w[\lambda]=\int\lambda w^i\Phi_i$ shifts $N^i$ by $\lambda w^i$; derivatives of the coefficients multiplying primaries give weakly zero terms. With $w^k\partial_k\phi=0$,

$$
\begin{aligned}
 \{\tilde\Phi_w[\lambda],\Psi[\eta]\}
 &\approx-2\int d^3x\,\eta\sigma w^i\partial_k\phi\,\partial_i(\lambda w^k)\\
 &=\int d^3x\,\eta\lambda\,\mathcal A,\qquad
 \mathcal A=2\sigma\kappa,\quad \kappa=w^iw^j\partial_i\partial_j\phi .
\end{aligned}
$$

The derivative of $\lambda$ drops out pointwise. $w^i\partial_i(w^j\partial_j\phi)=0$ does **not** imply $\kappa=0$: it gives the term with the opposite sign from differentiating $w$. If $\kappa\ne0$, preservation of $\Psi$ fixes $\lambda$.

In Appendix A the remaining primaries are $(\Phi_N,A^i\Phi_i,C^i\Phi_i,\Phi_\phi)$ with indices raised by $h$. Their block $\Omega_4$ has determinant $(A^2 C^2-(A\cdot C)^2)^2$. The full equation for a source $(a,b,c)$ can be solved in the following order:

$$
 \begin{pmatrix}\Omega_4&0&\mathcal D\\0&0&\mathcal A\\-\mathcal D^\dagger&-\mathcal A&\mathcal O_{\Psi\Psi}\end{pmatrix}
 \begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}a\\b\\c\end{pmatrix},\qquad
 z=\mathcal A^{-1}b,\quad x=\Omega_4^{-1}(a-\mathcal Dz),\quad
 y=\mathcal A^{-1}(\mathcal O_{\Psi\Psi}z-\mathcal D^\dagger x-c).
$$

Spatial derivatives act on the inverse coefficients too. No inverse differential operator is needed on this patch. All six constraints are second class: $(22-6)/2=8$.

## Pullback of the potential and the second-class measure

Put $u=N^i\partial_i\phi$, $v=N^i\partial_i\sigma$. In the convention $\Omega_\Sigma=\delta\theta_\Sigma$, $\delta H=\Omega_\Sigma(\delta,X_H)$, the primary pullback in (14) is the identity

$$
 \sigma(\partial_iN^i)\delta\phi-\sigma\partial_i\phi\,\delta N^i
 =u\,\delta\sigma-v\,\delta\phi-\delta(\sigma u)+\partial_i(\sigma N^i\delta\phi).
$$

Thus the compact-support bulk form is $\int_\Sigma d^3x\,(\delta\pi^{ij}\wedge\delta h_{ij}+\delta u\wedge\delta\sigma-\delta v\wedge\delta\phi)$. For a cut the same rewriting adds $\int_{\partial\Sigma}dS_i\,\delta(\sigma N^i)\wedge\delta\phi$ to this bulk expression. This is before any chosen wall Lagrangian and corner subtraction. In Harlow–Wu conventions one still needs $(\Theta+\delta\ell)|_\Gamma=dc+\beta$ and $-\int_{\partial\Sigma}\delta c$; (3) does not specify such wall data. The divergence from integrating $2\pi^{ij}D_iN_j$ also contributes $2\pi^{ij}N_j dS_i$ to the integrated Legendre transform. A regional Hamiltonian does not follow by restricting (5).

For the last variable take $N^i=N_0^i(u,v)+\zeta w^i$. Integrating $-\sigma u\partial_iN^i$ by parts gives

$$
 -\sigma X^i\partial_i\phi\simeq uv+2\sigma N^i\partial_i u-\sigma N^iN^j\partial_i\partial_j\phi .
$$

Including $N^iJ_i$ in the phase-space Lagrangian, the difference from $\zeta=0$ is $\zeta\Psi_0-\sigma\kappa\zeta^2$. Thus $\Psi=\Psi_0-\mathcal A\zeta$ and the reduced **Hamiltonian** acquires $-\Psi_0^2/(4\sigma\kappa)$. The pairs are $(h_{ij},\pi^{ij}),(\sigma,u),(\phi,-v)$.

**An application to the vault's second-class path integral.** With the original primaries, keep four by omitting $\Phi_k$ where $w^k\ne0$ and replace $\Phi_k$ by $w^i\Phi_i$. The absolute Jacobian is $|w^k|$. In this basis the absolute Pfaffian is $|\sigma w^k/N|\,|\mathcal A|$ by the null row. Undoing the basis change gives $(\sigma/N)|\mathcal A|$. After the five primary delta functions integrate out their momenta, at fixed $h,\phi$,

$$
 |dN|=\frac{N}{\sigma}|d\sigma|,\qquad d^3N^{\rm shift}=du\,dv\,d\zeta,
 \qquad \int d\zeta\,\delta(\Psi_0-\mathcal A\zeta)=|\mathcal A|^{-1} .
$$

Indeed the inverse shift Jacobian has rows $\partial_i\phi,\partial_i\sigma,\partial\zeta/\partial N^i$ and determinant $w^i\partial\zeta/\partial N^i=1$. Cross derivatives with respect to the retained fields are off diagonal in a triangular change of variables. All factors cancel, leaving precisely the local Darboux measure. This uses a finite-dimensional constraint determinant or a formal time-sliced measure respecting these block identities. It is not a regulator-independent theorem for a continuum determinant or a prescription through $\kappa=0$.

## Eliminating the auxiliary field first

Appendix A instead retains the divergence inside $-N\sqrt h Q$. The $\partial_i\dot N^i$ terms in $\partial_\mu(\sqrt{-g}W^\mu)$ cancel, leaving $-d\dot\sigma+r_i\dot N^i$ with $d=\partial_iN^i$, $r_i=\partial_i\sigma$. The six-dimensional Hessian from $K$ is nondegenerate for $f'\ne0$. The rank-one correction $-N\sqrt h f'' Q_{,\dot g}\otimes Q_{,\dot g}$ has a nonzero component on the kernel if $(d,r_i)\ne0$. One then gets rank seven. The new momenta satisfy $\Pi_\sigma=-f'd$, $\Pi_i=f'r_i$. Fix $r_k\ne0$ and put $F_*=\Pi_k/r_k$ without summing. Then

$$
 C_\sigma=\Pi_\sigma+F_*d,\qquad C_I=\Pi_I-r_I F_*\quad(I\ne k).
$$

Under $C_I[\beta]$, $\delta N^i=\beta(\delta^i_I-\delta^i_k r_I/r_k)$, $\delta F_*=0$, $\delta\Pi_\sigma=-\partial_I(\beta F_*)+\partial_k(\beta F_*r_I/r_k)$. Adding $F_*\partial_i\delta N^i$ leaves $-\beta(\partial_I F_*-r_I\partial_k F_*/r_k)$. This is the rank-two primary block on $w\ne0$, now with $F_*=\phi$. The pullback $F_*(-d\dot\sigma+r_i\dot N^i)\simeq(N^i\partial_i F_*)\dot\sigma-v\dot F_*$ has the same residual shift direction; its equation and stabilization are (9)–(11). Thus $(20-3-1)/2=8$ again. More generally rank $r$ of the Hessian and rank $2m$ of the primary block give $r+m$ pairs **if** each remaining primary has exactly one secondary, all are second class and the chain closes there. The rank alone does not supply these hypotheses.

## A constraint-satisfying slice and an unbounded direction

For $f=Q+Q^2/2$, $U=(\phi-1)^2/2$, on an open patch of the initial slice set

$$
 \bar h_{ij}=\delta_{ij},\quad \bar\pi^{ij}=0,\quad \bar N^i=0,\quad
 \bar\sigma=1+\epsilon z,\quad \bar\phi=2+\alpha x+\tfrac12\beta y^2,\qquad \bar q=\bar\phi-1>0 .
$$

Choose $|\epsilon z|<1/2$ and $\alpha\beta\epsilon\ne0$. The primary momenta are fixed by (4); $\Psi=0$ while $\bar w=(\beta\epsilon y,-\alpha\epsilon,0)$ and $\bar\kappa=\alpha^2\epsilon^2\beta$. Appendix B finds $\dot{\bar h}=\dot{\bar\phi}=\dot{\bar\sigma}=0$ here. Writing $a_i=\partial_i\bar\phi$, the divergence of $\dot{\bar\pi}^{ij}$ lies in the span of $a^j$ and $\delta_z^j$. Then $\dot{\bar\Psi}=2\alpha\epsilon\beta\bar\sigma\dot{\bar N}^y=0$. The $\sigma,\phi$ equations give $a_i\dot{\bar N}^i=-\bar q^2/(2\bar\sigma^2)$ and $\epsilon\dot{\bar N}^z=-\bar q/\bar\sigma$. In particular $\partial_i\dot{\bar N}^i=-\bar q/\bar\sigma^2+\bar q/\bar\sigma^2=0$, although the shift velocity itself is nonzero. The perturbation argument assumes a smooth solution extending this slice; it is not a proof of hyperbolicity.

Expand before setting $t=0$. The term $-\sigma\dot N^i\partial_i\phi$ leaves $-\dot{\bar N}^i q_1\partial_i q_2$ besides the canonical terms, with $q_1=\delta\sigma,q_2=\delta\phi$, $p_1=a_i\delta N^i$, $p_2=-\epsilon\delta N^z$ on the slice. In general $p_2$ also contains $(\partial_i\bar N^i)q_1$. With $\eta=\delta N^y$,

$$
 \delta N^x=(p_1-\beta y\eta)/\alpha,\qquad
 a_i\partial_j\delta N^i=\partial_jp_1-\beta\delta_j^y\eta .
$$

Inserting this in (15) and $N^iJ_i$ gives precisely

$$
 \mathcal L^{(2)}_\eta=-\beta\bar\sigma\eta^2+2\eta J_w,\qquad
 J_w=\partial_i\delta\pi^{iy}-\frac{\beta y}{\alpha}\partial_i\delta\pi^{ix}
 +\bar\sigma\left(\partial_y-\frac{\beta y}{\alpha}\partial_x\right)p_1 .
$$

The term $-J_w^2/(\beta\bar\sigma)$ in (24) is lost by freezing the background gradients before commuting the derivatives. The other pure extra-pair terms in (25) follow from expanding $-(\phi-1)^2/(2\sigma)$, adding $\dot{\bar N}^i q_1\partial_iq_2$, and integrating $p_1p_2+2\bar\sigma p_2\partial_zp_1/\epsilon$ to $\bar\sigma(p_2\partial_zp_1-p_1\partial_zp_2)/\epsilon$. At $\beta=0$ the shift imposes $\partial_i\delta\pi^{iy}+\bar\sigma\partial_y p_1=0$ instead. The singular limit of the solved Hamiltonian does not count that branch.

The nonlinear instability does not depend on the sign of $\beta$. For general $f$ replace $2$ in $\bar\phi$ by an interior value of the chosen branch. Keep $h,\pi^{ij},\sigma,\phi$ fixed but vary compactly supported $u,v$. From $\Psi=0$,

$$
 N^z=v/\epsilon,\quad N^y=\frac1\beta\left(\partial_y-\frac{\beta y}{\alpha}\partial_x\right)u,\quad
 N^x=\frac{u-\beta yN^y}{\alpha} .
$$

In (15) the $x$ total derivative integrates to zero; completing the $N^y$ square gives (26)

$$
 \Delta H_{\rm red}=-\int d^3x\left[v\left(u+\frac{2\sigma}{\epsilon}\partial_z u\right)+\sigma\beta (N^y)^2\right].
$$

Taking $v$ equal to a positive constant times the nonzero bracketed function of $u$ sends the energy to $-\infty$ as the constant grows. This varies a genuine momentum on the constraint surface, not an undetermined multiplier. It concerns coincident-time evolution, not a positive-energy theorem for Einstein gravity.

## Which other counts does this exclude?

On flat FLRW (Appendix C), write $\Gamma^0{}_{00}=c_1$, $\Gamma^0{}_{ij}=c_2\delta_{ij}$, $\Gamma^i{}_{0j}=c_3\delta^i_j$. Flatness gives $c_2c_3=0$, $\dot c_2=-c_1c_2$, $\dot c_3=(c_1-c_3)c_3$. When both vanish only time is reparametrized and the primary block vanishes. For $c_3\ne0$, $\xi^i=\xi^0 x^i$, $\dot\xi^0=c_3\xi^0$; the spatial gradients vanish but $\partial_i\bar N^i=-3/\xi^0$ leaves rank two. For $c_2\ne0$, $s=\xi^0-|\vec\xi|^2/2$, $\dot s=1/c_2$ in comoving time, $\xi^i=x^i$. On spacelike cuts $D=1-c_2^2|\vec\xi|^2/a^2>0$, $\bar\sigma=a^3D/|c_2|$ and $\bar\phi=\bar\phi(s)$ have parallel spatial gradients. All three branches have $\bar w=0$. The last branch can retain tangential quadratic shift terms since $\partial_i\partial_j\bar\phi=\bar\phi''\xi_i\xi_j-\bar\phi'\delta_{ij}$. The rank bound $6+\tfrac12\operatorname{rank}\Omega$ explains why eight pairs cannot be seen there; it does not by itself derive the smaller cosmological counts quoted from earlier work.

Appendix D tests another possible reduction: can a linear combination of the forty once-differentiated metric equations cancel all third derivatives? At fixed background, with $P^{\alpha\mu\nu}=\tfrac12\partial Q/\partial Q_{\alpha\mu\nu}$, $B_{\mu\nu}=k_\alpha P^\alpha{}_{\mu\nu}$, their symbol uses

$$
 E_{\mu\nu}=f'G^{(1)}_{\mu\nu}(k,H)-4f'' B_{\mu\nu} B^{\rho\sigma}H_{\rho\sigma} .
$$

For an identity $L^{\mu\nu}(k)E_{\mu\nu}=0$ linear in $k$ through $L$, take $H_{\rho\sigma}=k_\rho\zeta_\sigma+k_\sigma\zeta_\rho$. The Einstein part vanishes. If $K_\nu=k^\mu B_{\mu\nu}$ is not the zero polynomial then $L^{\mu\nu}B_{\mu\nu}=0$. For non-null $k$ the Einstein symbol has only the four Bianchi left nulls. Thus $L^{\mu\nu}=k^{(\mu}a^{\nu)}$; each linear diagonal entry vanishes on $k^\mu=0$ so its quotient by $k^\mu$ is constant. It remains to test $a^\nu K_\nu=0$.

I recomputed the needed minor directly from (1). At the origin insert $Q_{300}=2\epsilon$, $Q_{001}=Q_{010}=-1/(2\alpha)$, $Q_{003}=Q_{030}=-1/\epsilon$ and $g=\operatorname{diag}(-1,1,1,1)$. For each $\nu$ take one quarter of the coefficient of $t$ in $Q$ under

$$
 Q_{abc}\mapsto Q_{abc}+t k_a(k_b g_{c\nu}+k_c g_{b\nu}).
$$

The factor four comes from the definition of $P$ and symmetry in $b,c$. In the columns $(k_0k_1,k_1k_2,k_0^2,k_1^2)$ the four resulting polynomials give

$$
 \begin{pmatrix}
 -1/(8\alpha)&0&0&0\\0&0&0&1/(8\alpha)\\0&1/(8\alpha)&0&0\\0&0&-\epsilon/4&-\epsilon/4
 \end{pmatrix},\qquad \det=\frac{\epsilon}{2048\alpha^3} .
$$

This agrees with (D3). It excludes those four proposed lower-order relations at this prolongation on an open patch. Neither this minor nor the local Dirac inverse proves a globally regular reduced phase space, a quantum constraint algebra or a physical inner product.
