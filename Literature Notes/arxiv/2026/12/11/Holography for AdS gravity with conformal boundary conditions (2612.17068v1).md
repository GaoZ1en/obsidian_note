---
paper id: 2612.17068v1
title: Holography for AdS gravity with conformal boundary conditions
authors:
  - Kuroush Allameh
  - Sunil Kumar Sake
  - Edgar Shaghoulian
publication date: 2026-12-10T16:44
abstract: |-
  The authors propose a holographic dual for AdS gravity with fixed boundary conformal class and trace of the extrinsic curvature. A holographic CFT is coupled to a dynamical Weyl mode, with a higher-dimensional Liouville sector in even boundary dimension, and deformed by a dressed stress-tensor square. The coupling is related to the mean curvature. The checks are the radial Hamiltonian constraint and semiclassical partition functions.
comments: "32 pages plus appendices"
url: https://arxiv.org/abs/2612.17068v1
summary: "The trace Legendre transform gives a second polarization for finite AdS sewing and tests which boundary stress tensor and volume pair enter the radial constraint."
tags: []
---

# York polarization at a finite cutoff

How does the finite-cutoff theory change when the boundary volume is integrated over rather than fixed? The paper fixes the conformal class and outward mean curvature $K$ of a smooth boundary, not the whole induced metric and not the whole Brown–York momentum. It proposes a large-$N$ boundary theory for this ensemble and compares its real saddles with Einstein gravity. Take Euclidean signature, bulk dimension $d+1$, $d>2$, $\ell=1$, and $K_{\mu\nu}=\tfrac12\mathcal L_n g_{\mu\nu}$ for the outward unit normal. The sphere and thermal branches below have $K>d$; ellipticity of the Euclidean boundary problem is not a statement about Lorentzian well-posedness.

## Boundary data and radial constraint

In v1 §2, (2.1)–(2.14) (PDF pp. 4–6, printed pp. 3–5), the Einstein–Hilbert sign is $-1/(16\pi G)$ and the boundary term is $-\int\sqrt g K/(8\pi Gd)$. Start from ordinary Euclidean Dirichlet variation without intrinsic counterterms. Add $(d-1)\int\sqrt g K/(8\pi Gd)$ and use $\delta\sqrt g=-\tfrac12\sqrt g\,g_{\mu\nu}\delta g^{\mu\nu}$. The terms proportional to $g_{\mu\nu}\delta g^{\mu\nu}$ combine as $-K+(d-1)K/d=-K/d$:

$$
\delta I_{\rm CBC}\big|_{E=0}
=-\frac{1}{16\pi G}\int\mathrm d^dx\sqrt g\left(K_{\mu\nu}-\frac Kd g_{\mu\nu}\right)\delta g^{\mu\nu}
+\frac{d-1}{8\pi Gd}\int\mathrm d^dx\sqrt g\,\delta K.
$$

Thus the pair $((d-1)K/(8\pi Gd),\sqrt g)$ is exchanged in the boundary potential: the trace term $-(d-1)K\,\delta\sqrt g/(8\pi Gd)$ becomes $(d-1)\sqrt g\,\delta K/(8\pi Gd)$. Replacing $K$ in the *added* term by a prescribed $K_0$ gives the same on-shell values at $K=K_0$; before imposing it, the remaining Weyl variation is proportional to $K-K_0$. Requiring zero response to *every* metric variation would additionally impose umbilicity. For $g_{\mu\nu}=e^{2\Phi}\tilde g_{\mu\nu}$, the trace part of $\delta g^{\mu\nu}$ drops out and the fiducial tensor is

$$
\tilde T^{\rm CBC}_{\mu\nu}=\frac{e^{(d-2)\Phi}}{8\pi G}\left(K_{\mu\nu}-\frac Kd g_{\mu\nu}\right).
$$

It is not the ordinary Dirichlet tensor $T_{\mu\nu}$. In §3 the tensor $t_{\mu\nu}$ has the curvature counterterms subtracted from $T_{\mu\nu}$ but retains the cosmological counterterm:

$$
\begin{aligned}
8\pi G\,t_{\mu\nu}&=K_{\mu\nu}-Kg_{\mu\nu}+(d-1)g_{\mu\nu},\\
\tilde T^{\rm CBC}_{\mu\nu}-\tilde t_{\mu\nu}&=\mu e^{d\Phi}\tilde g_{\mu\nu},&
\mu&=\frac{(d-1)(K-d)}{8\pi Gd},&\lambda&=\frac{4\pi G}{d}.
\end{aligned}
$$

The Euclidean spacelike-normal Gauss constraint is $K^2-K_{\mu\nu}K^{\mu\nu}-d(d-1)-R=0$. Inserting the traceless decomposition gives $K_{\mu\nu}K^{\mu\nu}=K^2/d+(8\pi G)^2 e^{-2d\Phi}\tilde T^{\rm CBC}_{\mu\nu}\tilde T_{\rm CBC}^{\mu\nu}$. The other contraction needed below is

$$
(8\pi G)^2\left[t_{\mu\nu}t^{\mu\nu}-\frac{(t^\mu{}_\mu)^2}{d-1}\right]
=K_{\mu\nu}K^{\mu\nu}-K^2+2(d-1)K-d(d-1).
$$

Both follow by decomposing $K_{\mu\nu}$ into its trace and traceless parts; xAct checked the traceless square and Mathematica the coefficients in $d\mu-d\lambda[t_{\mu\nu}t^{\mu\nu}-(t^\mu{}_\mu)^2/(d-1)]$. With the above dictionary this last expression is exactly $(K^2-K_{\mu\nu}K^{\mu\nu}-d(d-1))/(16\pi G)$.

## Deforming the Dirichlet theory before integrating the Weyl mode

In §3, (3.1)–(3.14), subtract the curvature counterterms from the Dirichlet generating functional, add the cosmological shift $\mu\int\sqrt g$, and deform by the stress-square flow. Write the shifted stress at running coupling as $t_{\mu\nu}=T_{\mu\nu}+\alpha_d\lambda^{-(d-2)/d}C_{\mu\nu}$, $C^{(1)}_{\mu\nu}=R_{\mu\nu}-Rg_{\mu\nu}/2$, and $C^{(n)}_{\mu\nu}\propto\lambda^{2(n-1)/d}$. In the flow operator $X$, the explicit scalar curvature cancels the trace of $C^{(1)}$ since $C^{(1)\mu}{}_{\mu}=-(d-2)R/2$. The surviving explicit curvature terms have factors $\bar\lambda^{(2n-2d)/d}$. Integration to the upper end produces $\lambda^{(2n-d)/d}/[(2n-d)/d]$; the constant-Weyl trace relation $T^{(n)\mu}{}_{\mu}=(d-2n)L^{(n)}$ (modulo divergences) identifies this primitive with the corresponding counterterm. The $n=d/2$ term is exceptional; the seed trace is anomalous in even $d$ and $X\sim-\mathcal A/(d\lambda)$. The matching uses the same lower-limit prescription in both pieces. The first counterterm is *not* cancelled: in fiducial variables its subtraction gives the Weyl kinetic term.

On a closed boundary, or with the integrations by parts justified, the proposed functional (3.13) is

$$
\begin{aligned}
I={}&I_m[\tilde g]+I_{\rm WZ}[\Phi,\tilde g]
+\int\mathrm d^dx\sqrt{\tilde g}\left[-\frac{e^{(d-2)\Phi}}{16\pi G(d-2)}\left(\tilde R+(d-1)(d-2)\tilde\nabla_\mu\Phi\tilde\nabla^\mu\Phi\right)+\mu e^{d\Phi}\right]\\
&+\int\mathrm d^dx\sqrt{\tilde g}\int_0^\lambda\mathrm d\bar\lambda\,e^{-d\Phi}
\left(\tilde t_{\mu\nu}\tilde t^{\mu\nu}-\frac{(\tilde t^\mu{}_\mu)^2}{d-1}\right)_{\bar\lambda}.
\end{aligned}
$$

The kinetic sign is negative: $R[g]=e^{-2\Phi}[\tilde R-2(d-1)\tilde\Box\Phi-(d-1)(d-2)(\tilde\nabla\Phi)^2]$ and the integration by parts of $-2(d-1)e^{(d-2)\Phi}\tilde\Box\Phi$ reverses the net sign inside the square brackets. The redefinition $\chi^2=(d-1)e^{(d-2)\Phi}/[2\pi G(d-2)^2]$ gives $-\tfrac12[(\tilde\nabla\chi)^2+\tfrac{d-2}{4(d-1)}\tilde R\chi^2]$. Its potential is proportional to $\chi^{2d/(d-2)}$ and the stress square is dressed by $\chi^{-2d/(d-2)}$. This is classical weight counting, not a finite-$N$ beta-function calculation.

For even $d$, $I_{\rm WZ}=I_m[e^{2\Phi}\tilde g]-I_m[\tilde g]$ keeps the physical metric fixed under $\tilde g\mapsto e^{-2\sigma}\tilde g,\ \Phi\mapsto\Phi+\sigma$. In the Liouville scheme (§3.1, App. B) one uses $e^{d\Phi}Q_d[g]=\tilde Q_d+\tilde P_d\Phi$ with critical $Q_d$-curvature and formally self-adjoint critical GJMS operator $P_d$. Integrating along $s\Phi$, $0\le s\le1$, gives $\int\sqrt{\tilde g}(\Phi\tilde Q_d+\tfrac12\Phi\tilde P_d\Phi)$ with the holographic anomaly coefficient of (3.26). With the exponential potential this is the classical higher-dimensional Liouville sector, not the whole theory. The local anomaly can differ by trivial divergences between counterterm and $Q$-curvature schemes; a regional cut must retain the induced boundary terms instead of invoking equality of closed-manifold integrals.

## The Weyl equation, not a constant-Weyl scaling argument

Let $I_{tt}$ be the last term above and $B_\lambda$ the difference between $\delta(I_{\rm WZ}+I_{tt})/\delta\Phi(x)$ and $-d\lambda\sqrt{\tilde g}\,e^{-d\Phi}[\tilde t_{\mu\nu}\tilde t^{\mu\nu}-(\tilde t^\mu{}_\mu)^2/(d-1)]_\lambda$. App. A (PDF pp. 33–39) treats $\tilde t$ as the stress of the functional with the $\mu$ term omitted. That functional depends on the physical metric, so its $\Phi$ derivative equals $\sqrt{\tilde g}\,\tilde t^\mu{}_\mu$, and diffeomorphism variation gives $\tilde\nabla^\mu\tilde t_{\mu\nu}=\tilde t^\mu{}_\mu\tilde\nabla_\nu\Phi$. In differentiating $B_\lambda$ along the flow, the derivative terms from Weyl-varying the Ricci tensor in $\tilde t$ integrate against this conservation law; the two stress Hessian terms cancel by interchange of the metric variations, as in (A.15)–(A.18). The result is a homogeneous transport equation:

$$
\partial_\lambda B_\lambda(x)=-4\int\mathrm d^dy\,e^{-d\Phi(y)}
\left(\tilde t_{\mu\nu}-\frac{\tilde g_{\mu\nu}}{d-1}\tilde t^\rho{}_\rho\right)(y)
\frac{\delta B_\lambda(x)}{\delta\tilde g^{\mu\nu}(y)}.
$$

The small-$\lambda$ condition is imposed on the subtracted flow: the even-dimensional term $d\lambda X\to-\mathcal A$ cancels the WZ variation, whereas the odd-dimensional limit vanishes directly. For a power/log expansion, a first nonzero term $\lambda^s(\log\lambda)^j$ with $s>0$ would yield $s\lambda^{s-1}(\log\lambda)^j$ on the left, absent on the right because $\tilde t=O(\lambda^{-(d-2)/d})$ at worst. Thus $B_\lambda=0$ order by order in the class assumed by the paper; this is not a nonperturbative uniqueness argument.

Vary the subtracted Ricci term at fixed $\tilde g$: the derivative of the weight gives $-(\tilde R+(d-1)(d-2)(\tilde\nabla\Phi)^2)$ after factoring $e^{(d-2)\Phi}/(16\pi G)$; integrating the gradient variation by parts adds $2(d-1)[\tilde\Box\Phi+(d-2)(\tilde\nabla\Phi)^2]$. xAct reproduced this Euler derivative. Consequently (3.17) reduces to

$$
\frac{1}{\sqrt{\tilde g}}\frac{\delta I}{\delta\Phi}
=\frac{e^{d\Phi}}{16\pi G}\bigl[K^2-K_{\mu\nu}K^{\mu\nu}-d(d-1)-R[g]\bigr]
$$

when the stress is replaced by its bulk counterpart. The coefficient is fixed by the trace exchange; one cannot use $\tilde T^{\rm CBC}$ directly in place of $\tilde t$ in the flow.

## Thermal torus, thermal curvature and the round sphere

**Flat torus (§4).** At zero twist, define $V=\mathrm{Vol}[T^{d-1}]$ in the physical metric. The seed has $\log Z_0/V=c_0^{(0)}/\beta'^{d-1}$ with $c_0^{(0)}=(4\pi/d)^{d-1}/(4dG)$. The saddle exponent per $V$ is $(d-1)(\beta-\beta')^2/(4d\lambda\beta')+c_0^{(0)}/\beta'^{d-1}$. Its $\beta'$ derivative gives $(\beta'^2-\beta^2)\beta'^{d-2}=4dc_0^{(0)}\lambda$. Put $b_0=\beta'/\beta$ and rescale $\beta=e^\Phi\tilde\beta$, $V=e^{(d-1)\Phi}\tilde V$. The coefficient of $e^{d\Phi}\tilde V\tilde\beta$ in $I$ is $\mu-(d-1)(1-b_0)^2/(4d\lambda b_0)$, and its vanishing determines $b_0=(K+\sqrt{K^2-d^2})/d>1$. The other root makes $e^{d\Phi}$ negative. On shell only $-c_0^{(0)}\tilde V/(b_0\tilde\beta)^{d-1}$ remains. Mathematica checked both saddle equations. The paper uses a boost for the factor $(1-\sum_i\tilde\Omega_i^2)^{-d/2}$; the contour and prefactors of the kernel are not fixed by this calculation.

**Thermal sphere (§5, App. D).** Use the seed coefficients in (5.5) and the $O(r_c^{-2})$ shift of the kernel in (5.2). If $e^\Phi=w/\tilde\beta$, then $R[g]=O(\tilde\beta^2)$, and the shifts in $w,b_0$ at this order do not enter the saddle value of the leading action by stationarity in both variables. At $w_0=(4\pi/d)[b_0^{2-d}/(b_0^2-1)]^{1/d}$, the negative curvature counterterm contributes $-(d-1)w_0^{d-2}/(16\pi G)$ per $\mathrm{Vol}[S^{d-1}]\tilde\beta^{3-d}$; the kernel adds the same coefficient times $b_0-1$. The seed's subleading term contributes $+(d-1)(4\pi/d)^{d-2}b_0^{3-d}/(16\pi G)$. Therefore

$$
c_1\tilde R=\frac{d-1}{16\pi G}\left(\frac{4\pi}{d}\right)^{d-2}b_0^{3-d}
\left[1-\left(\frac{b_0^2}{b_0^2-1}\right)^{(d-2)/d}\right].
$$

This is the coefficient in $I/\mathrm{Vol}[S^{d-1}]=-c_0/\tilde\beta^{d-1}+c_1\tilde R/\tilde\beta^{d-3}+\cdots$. It agrees with the visually checked (2.27), (5.18) and (5.21); Mathematica reduced the two coefficient expressions to the same function for $b_0>1$. This does not test the higher-curvature kernel or term $O(\tilde\beta^{5-d})$.

**Round $S^d$ (§§2.1, 6, App. C).** For $\mathrm ds^2=\mathrm dr^2/(1+r^2)+r^2\mathrm d\Omega_d^2$ the outward normal gives $K=d\sqrt{1+r^{-2}}$ and $\tilde T^{\rm CBC}=0$. In the boundary calculation isotropy means $\tilde t_{\mu\nu}$ is a metric multiple, so its stress square is $-d/(d-1)$ times that coefficient squared. The subtracted trace flow is a quadratic for that coefficient; the branch continuous to the seed is (6.18), which at the physical coupling gives $t^\mu{}_\nu=\tfrac{d-1}{8\pi G}(1-\sqrt{1+r^{-2}})\delta^\mu{}_{\nu}$ for $r=e^\Phi$. Its trace plus $d\mu$ vanishes at $r=d/\sqrt{K^2-d^2}$. One can verify the functional dependence without the hypergeometric primitive: the bulk cosmological-counterterm Dirichlet action at arbitrary trial $r$ satisfies

$$
r\frac{\mathrm d}{\mathrm dr}\left[\frac{I_{\rm D}[r]}{\mathrm{Vol}[S^d]}+\mu r^d\right]
=dr^d\left[\frac{d-1}{8\pi G}(1-\sqrt{1+r^{-2}})+\mu\right],
$$

which is the boundary trace derivative. Mathematica checked this identity and integrated the bulk volume for $d=3,4,5$. The additive constant requires the App. C seed prescription: terms $\bar\lambda^{2n/d-2}$ in the flow yield lower endpoint powers except at $n=d/2$, where the logarithm and constant-Weyl WZ term must be kept in a common scheme. With that normalization the paper obtains (6.32), (6.36), both equal to

$$
\log Z[S^d]=\frac{\mathrm{Vol}[S^d]}{8\pi G}\left[\frac{K r^d}{d}-d\int_0^r\frac{x^d\mathrm dx}{\sqrt{1+x^2}}\right].
$$

For example $d=4$ gives $\tfrac\pi{4G}\log[(K-4)/(K+4)]+2\pi K/[G(K^2-16)]$. The derivative check does not independently determine the even-dimensional finite subtraction or its complex branch conventions.

## Regional use

The addition to the Euclidean boundary potential is an exact field-space variation; it changes the polarization, not the antisymmetrized trace flux. Indeed $\delta(\sqrt g\,\delta K)=\delta\sqrt g\wedge\delta K=-\delta(K\,\delta\sqrt g)$. In the vault's Lorentzian convention $\delta L=E\delta g+\mathrm d\Theta$, $\Omega_\Sigma=\delta(\int_\Sigma\Theta-\int_{\partial\Sigma}c)$, the spacelike-normal timelike wall has **opposite action sign** from the Euclidean formula here: the York shift to the positive Lorentzian GHY coefficient is $-(d-1)\sqrt{-g}K/(8\pi Gd)$. At a transparent identification the outward $K$ and traceless curvature flip while the volume and conformal data agree. Match the full source and response, not just $K$ or the vanishing trace of $\tilde T^{\rm CBC}$. Use the antisymmetrized flux test only after computing $c$ from the finite Lorentzian action with the actual joints. The paper does not derive that corner potential, the Weyl contour beyond the real saddle, a Lorentzian phase space with normalizable Weyl modes, or a one-loop equivalence. The useful benchmarks here are the classical trace pair, the distinct stress tensors, and the $c_0,c_1$ response coefficients.
