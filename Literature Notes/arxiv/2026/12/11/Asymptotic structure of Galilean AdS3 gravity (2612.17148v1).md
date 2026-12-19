---
paper id: 2612.17148v1
title: Asymptotic structure of Galilean AdS3 gravity
authors:
  - Luis Avilés
  - Oscar Fuentealba
  - Diego Hidalgo
  - Pablo Rodríguez
publication date: 2026-12-10T17:23
abstract: |-
  The paper constructs asymptotic conditions for three-dimensional Galilean AdS gravity as Chern–Simons theory for the doubly extended Newton–Hooke algebra. The charges give two copies of an infinite-dimensional Maxwell algebra, with an extended Bargmann flat limit. Dressed Newton–Cartan configurations have four global charges. The authors compute an entropy for Euclidean solid-torus fillings and obtain a Cardy-like formula under a ground-state assumption.
comments: "37 pages, no figures"
url: https://arxiv.org/abs/2612.17148v1
summary: "An explicit nonsemisimple Chern–Simons test of integrability, opposite signed levels, and the survival of mixed central terms in a contraction."
tags: []
---

# From Newton–Hooke connections to integrable circle charges

The question is not whether to contract the Brown–Henneaux brackets term by term, but which nonrelativistic boundary data give a finite charge pairing at all. The bulk is a Chern–Simons theory with $\ell>0$, $\Lambda=-\ell^{-2}$, $k=1/(4G_G)$, and $\epsilon_{12}=1$. In §2, $A=e^aP_a+\tau H+\omega J+\omega^aG_a+mM+sS$; $\tau$ is the clock, $e^a$ the spatial coframe and $m,s$ the two Abelian connections. The action uses $k/(4\pi)$ times $\langle A\wedge\mathrm dA+\frac23 A\wedge A\wedge A\rangle$. Its pairing is $\langle J,M\rangle=\langle H,S\rangle=1$, $\langle G_a,P_b\rangle=-\delta_{ab}$, zero otherwise. Nondegeneracy is why the equations set **all** components of $F$ to zero, including $\mathrm d\tau$ and the curvatures of $m,s$. With $\tau,e^a$ a coframe, the translation and mass constraints solve the spin connections; the Galilei-invariant structures are the clock and the *inverse* spatial metric, not $\delta_{ab}e^a_\mu e^b_\nu$ under boosts. App. B contracts $\mathfrak{so}(2,2)\oplus\mathfrak u(1)^2$, not $\mathfrak{so}(2,2)$ alone.

At finite $\ell$ use $\jmath^\pm=(J\pm\ell H)/2$, $g^\pm_{1}=(G_1\pm\ell P_1)/2$, $g^\pm_{-1}=(G_2\pm\ell P_2)/2$ and $s^\pm=(S\pm\ell M)/2$. For example,

$$
[g_1^\pm,g_{-1}^\pm]=\frac14(-S\mp2\ell M-S)=-s^\pm,
\qquad [g_1^+,g_{-1}^-]=\frac14(-S+S)=0.
$$

Each block has $[\jmath,g_m]=m g_{-m}$ and pairing $\langle\jmath^\pm,s^\pm\rangle=\pm\ell/2$, $\langle g^\pm_m,g^\pm_m\rangle=\mp\ell/2$. Sage checked the split and invariance of the original pairing on the entire basis. The two sectors are independent in Lorentzian signature; the levels have opposite signs in the pairing, with the same $k$.

## Fixed chemical potentials and the cocycle

In radial gauge $A^\pm=b_\pm^{-1}(a^\pm+\mathrm d)b_\pm$, with fixed radial frame and $\varphi\sim\varphi+2\pi$. Suppress $\pm$ and write $h=+1$ or $-1$ for the chirality. On the boundary $a_\varphi=e^\alpha\jmath+\beta g_h+\gamma s$. To preserve the missing $g_{-h}$ component, choose the parameter along $g_{-h}$ to be $e^\alpha u$. Its transformed $g_{-h}$ component is $(e^\alpha u)'+h(e^\alpha\epsilon_{g_h}-\beta\epsilon_\jmath)$, so with $\epsilon_\jmath=e^\alpha f$ we must take $\epsilon_{g_h}=\beta f-h(\alpha'u+u')$. The component along $s$ in (3.5) is

$$
\epsilon_s=\gamma f-h(e^{-\alpha}\beta)'u-h e^{-2\alpha}\beta(e^\alpha u)'
+ e^\alpha v+e^{-\alpha}v''+e^{-\alpha}(\alpha'v)'.
$$

Here $(f,u,v)=(\epsilon_J,\epsilon_G,\epsilon_S)$ are fixed smearings, even though $\epsilon$ depends on the fields. The choice of the last component is part of the boundary ansatz, not implied by the vanishing $g_{-h}$ component. The temporal connection has the same form with $(f,u,v)\mapsto(\mu_J,\mu_G,\mu_S)$ and $\delta\mu_i=0$. Flatness makes $\partial_t a_\varphi=D_\varphi a_t$; preservation of $a_t$ gives the transport equations (3.11)–(3.13), e.g. $\dot f=\mu_J f'-\mu_J'f$ with the two lower components driven by the fixed $\mu_G,\mu_S$.

In the surface orientation/sign of (3.15), $\delta Q=-k\oint\langle\epsilon,\delta a_\varphi\rangle\mathrm d\varphi/(2\pi)$. Divide the integrand by $h\ell/2$ to get $e^\alpha f\delta\gamma+\epsilon_s e^\alpha\delta\alpha-\epsilon_{g_h}\delta\beta$. The $u$-terms are $-h[(\beta'u+\beta u')\delta\alpha-(\alpha'u+u')\delta\beta]$. On the closed circle, integrate $(\beta u)'$ and $u'$ by parts. For the $v$-terms, integrate $v''\delta\alpha+(\alpha'v)'\delta\alpha$ by parts to get $v(\delta\alpha''-\alpha'\delta\alpha')$. Thus

$$
\delta Q=-\frac{hk\ell}{4\pi}\oint\mathrm d\varphi\bigl(f\,\delta\mathcal J+u\,\delta\mathcal G+v\,\delta\mathcal S\bigr),\qquad
\begin{aligned}
\mathcal J&=e^\alpha\gamma-\tfrac12\beta^2,\\
\mathcal G&=h(\alpha'\beta-\beta'),\\
\mathcal S&=\tfrac12 e^{2\alpha}+\alpha''-\tfrac12(\alpha')^2.
\end{aligned}
$$

The omitted total derivative (in the divided integrand) has primitive $-h\beta u\delta\alpha+h u\delta\beta+(\alpha'v+v')\delta\alpha-v\delta\alpha'$. It matters if the angular region is an interval. On the circle the one-form is exact for fixed smearings. In particular $a_t$ defines an integrable boundary Hamiltonian at fixed $\mu_i$; integrating $\langle a_t,\delta a_\varphi\rangle$ on the circle produces the same three densities. This is a source/response statement, not integrability of arbitrary varying multipliers.

The transformation of $\alpha$ is $\delta\alpha=\alpha'f+f'$. Substituting into $\delta\mathcal S=e^{2\alpha}\delta\alpha+(\delta\alpha)''-\alpha'(\delta\alpha)'$ gives $f\mathcal S'+2f'\mathcal S+f'''$. Substituting $\delta\beta=(\epsilon_{g_h})'-he^{2\alpha}u$ and $\delta\gamma=\epsilon_s'-h\beta e^\alpha u$ into the other two gives

$$
\begin{aligned}
\delta\mathcal G &= f\mathcal G'+2f'\mathcal G+u\mathcal S'+2u'\mathcal S+u''',\\
\delta\mathcal J &= f\mathcal J'+2f'\mathcal J+u\mathcal G'+2u'\mathcal G+v\mathcal S'+2v'\mathcal S+v'''.
\end{aligned}
$$

Mathematica reproduced these three variations and the total derivative in the charge integrand in both copies. In (3.22) $\mathcal X=-2h\sum_n X_n e^{-in\varphi}/(k\ell)$; hence $Q_X[e^{im\varphi}]=X_m$. With $\{Q_1,Q_2\}=\delta_2Q_1$, the $f'''$ term integrates to the cubic central term in $i\{J_m,S_n\}$ and the $u'''$ term to the same coefficient in $i\{G_m,G_n\}$. These brackets are $(m-n)S_{m+n}+hk\ell m^3\delta_{m+n,0}/2$. The $JJ,JG$ brackets are Witt and its weight-two action, with no central term; $SS,GS$ vanish. The cancellation of the third derivative on wedge modes uses a vacuum shift: writing $S_m=\widehat S_m-hk\ell\delta_{m,0}/4$ changes the cocycle to $hk\ell(m^3-m)/2$. This explains how the wedge can be Newton–Hooke despite the cubic presentation (v1 §3, PDF pp. 9–13).

For the flat limit first take the combinations in (3.28): $L=J^++J^-$, $H=-(J^+-J^-)/\ell$, $G=G^++G^-$, $P=(G^+-G^-)/\ell$, $S=-(S^++S^-)$, $M=-(S^+-S^-)/\ell$, mode by mode. In $LM$, the signed levels subtract before division, giving $-[k\ell/2-(-k\ell/2)]/\ell=-k$; $HS$ and $GP$ have $+k$. The $HH,HP,HM,PP$ brackets carry $\ell^{-2}$, while $HG\to-(m-n)P_{m+n}$ and $GG\to-(m-n)S_{m+n}$. The surviving brackets give the extended Bargmann algebra of modes. Sage checked the cubic cocycle and mixed contraction coefficients; this is a contraction of **charge algebras**, not a derivation of a flat-boundary action or phase space.

## Dressed NC solutions and the thermal cycle

In §4.1 and App. A the radial representative is chosen so that the spatial line element is $\mathrm dr^2+g^2r^2(\mathrm d\varphi+a\,\mathrm dt/\ell)^2$. Constant $\alpha^\pm,\beta^\pm,\gamma^\pm$ in the rest frame force $\mu_G^\pm=0$. The coordinate change in (4.25) removes the local rotation but leaves the helical identification $(\bar t,\bar\varphi)\sim(\bar t+\pi ag,\bar\varphi+2\pi g)$. The Abelian dressing is not fixed by the local clock and inverse spatial metric. On undressed NC data the isometries include arbitrary time-dependent translations and rotations (Coriolis algebra); including $m^{\rm NC}=r^2\mathrm dt/(2\ell)$, $s^{\rm NC}=r^2\mathrm d\varphi/(2\ell^2)$ and allowing compensators restricts the translations to $\ddot B^a+B^a=0$ and rotations to constants. In the time/rotation frame specified there,

$$
E=\tfrac{k\ell}{2}(\mathcal J^++\mathcal J^-),\quad L=-\tfrac{k\ell}{2}(\mathcal J^+-\mathcal J^-),\quad
M=\tfrac{k}{2}(\mathcal S^++\mathcal S^-),\quad S=\tfrac{k\ell}{2}(\mathcal S^+-\mathcal S^-).
$$

The ratio $S/M=a$ and $|S|\le\ell M$ follow from $\mathcal S^\pm=e^{2\alpha^\pm}/2\ge0$; $M_{\rm NC}=k/2$ is nonzero. With the angular circle contractible and identity holonomy in the chosen group representation (App. F), conjugate each $a_\varphi$ to a rotation plus central part. The rotation coefficient must be integral and the central coefficient vanishes in that representation; this sets $\mathcal J^\pm=0$, $\mathcal S^\pm=m_\pm^2/2$. Hence $M=k(m_+^2+m_-^2)/4$ and $S=k\ell(m_+^2-m_-^2)/4$. A zero integer must be treated as a limit if it requires $e^{\alpha^\pm}=0$; one must separately specify the allowed group quotient and spin structure. These labels come from monodromy, not a Hilbert-space count.

For the Euclidean **thermal** filling the angular loop is instead noncontractible. Apps. C–E continue the two real blocks to one complex NW connection with $I_E=-2\operatorname{Im} I_{\rm CS}[A]$. Use $[\hat\jmath,\hat g_a]=\epsilon_{ab}\hat g_b$, $[\hat g_a,\hat g_b]=+\epsilon_{ab}\hat s$ and positive Euclidean pairing of the $\hat g_a$. The thermal cycle has period 1 in adapted coordinates. Write

$$
a_\varphi=e^\sigma\hat\jmath+\beta\hat g_1+\gamma\hat s,
\qquad a_{\tilde\tau}=\mu_J a_\varphi+ e^\sigma\mu_S\hat s.
$$

Conjugation by $\exp(-\beta e^{-\sigma}\hat g_2)$ removes $\hat g_1$; since $[\hat g_2,\hat\jmath]=\hat g_1$ and $[\hat g_2,\hat g_1]=-\hat s$, the transformed central coefficient of $a_\varphi$ is $\gamma+\beta^2 e^{-\sigma}/2$. With $\mathcal J=e^\sigma\gamma+\beta^2/2$, $\mathcal S=e^{2\sigma}/2$, a trivial thermal holonomy with the identity chosen in App. E therefore imposes $\mu_Je^\sigma=2\pi n$ and $\mu_J e^{-\sigma}\mathcal J+ e^\sigma\mu_S=0$. The CS entropy is $k\ell\operatorname{Im}(\mu_J\mathcal J+\mu_S\mathcal S)=\pi nk\ell\operatorname{Im}(e^{-\sigma}\mathcal J)$, with the square-root branch $\sqrt{2\mathcal S}=e^\sigma$. The Euclidean reality conditions are not the Lorentzian thermal ensemble.

**Thermodynamic sign in v1.** With the continued charges in (4.42), put $\alpha_E=\sqrt{1+a_E^2/\ell^2}$, assume $a_E,g_E,k,\ell,n>0$, and take the square root with positive real part. Since $M_E=kg_E^2(1+\alpha_E)/4$ and $S_E=a_EM_E$, (4.42) gives $\mathscr S=\pi n[(1+\alpha_E)L_E-a_E E_E/\ell]/[g_E\alpha_E(1+\alpha_E)]$. Multiplying by the printed $T$ gives $T\mathscr S=-E_E-\Omega L_E$, not $E_E-\Omega L_E$. Mathematica gives $T\partial_{E_E}\mathscr S=-1$, $T\partial_{L_E}\mathscr S=-\Omega$ on this branch. Flipping the overall square-root sign flips both, not just the energy sign. For example, (4.43) with $a_E=\sqrt3$, $k=g_E=\ell=n=1$, $A_E=0$, $B_E=-1$ gives $E_E=1$, $L_E=\sqrt3$, $T\mathscr S=2$ and $E_E-\Omega L_E=4$. Also, (4.45) as printed has no $\delta$ on the last two charges (PDF p. 20, printed p. 19); inserting them does not repair the energy coefficient. Use the holonomy calculation in complex variables; do not import the printed real first law or the subsequent angular-momentum inequality from this comparison without reconciling conventions.

## Modular saddle and implications for CPS

The paper assumes the cycle-exchange map $(\mu_J,\mu_S)\mapsto(-4\pi^2/\mu_J,4\pi^2\mu_S/\mu_J^2)$ acts without extra factors on the dual partition function, and assumes a gap and the dressed NC ground state. After adding the inverse-transform term $2\pi\operatorname{Im}(\mu_J\widetilde{\mathcal J}+\mu_S\widetilde{\mathcal S})$ to (4.49), the coefficient of $\mu_S$ vanishes at $\mu_J^2=4\pi^2\widetilde{\mathcal S}_0/\widetilde{\mathcal S}$. The remaining exponent is $\pm4\pi^2\operatorname{Im}[\widetilde{\mathcal J}\sqrt{\widetilde{\mathcal S}_0/\widetilde{\mathcal S}}+\widetilde{\mathcal J}_0\sqrt{\widetilde{\mathcal S}/\widetilde{\mathcal S}_0}]$. Mathematica checked the stationarity and substitution for positive square-root ratios before analytic continuation. With $\widetilde{\mathcal J}_0=0$, $\widetilde{\mathcal S}_0=k\ell/(8\pi)$ and $\widetilde{\mathcal J},\widetilde{\mathcal S}=k\ell(\mathcal J,\mathcal S)/(4\pi)$ this agrees with the $n=1$ complex holonomy calculation. The contour, spectral gap of the dual theory, and one-loop characters are not established by the saddle match.

For the vault, the useful quantity is the charge **one-form** before quotient or contraction. Off shell $\delta L_{\rm CS}=k\langle\delta A\wedge F\rangle/(2\pi)+\mathrm d\Theta$ with $\Theta=-k\langle A\wedge\delta A\rangle/(4\pi)$. Thus $\omega(\delta,D\epsilon)=-k\langle\delta A\wedge D\epsilon\rangle/(2\pi)=+k\mathrm d\langle\epsilon,\delta A\rangle/(2\pi)$ on a linearized flat solution, at fixed parameter in the contraction. With the induced Stokes orientation this has the opposite sign to (3.15); matching that formula requires reversing the cut orientation or reversing the generator convention consistently. The angular Hessian of the integrated Hamiltonian is symmetric at fixed $\mu_i$, so the integrated wall flux vanishes on a full circle with the chosen fixed sources. On an arc the displayed total derivative need not vanish. In $\Omega_\Sigma=\delta(\int_\Sigma\Theta-\int_{\partial\Sigma}c)$ the endpoint compensation has to follow from the wall action, not from setting the primitive to zero on each side of a cut. Match $a_\varphi$ and the retained boundary frame before taking the diagonal quotient; comparing the two abstract central charges alone does not prove sewing. This is a classical boundary-charge benchmark, not a derivation of relativistic AdS$_3$ boundary-graviton quantization.
