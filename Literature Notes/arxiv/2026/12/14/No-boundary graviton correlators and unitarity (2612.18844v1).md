---
paper id: 2612.18844v1
title: No-boundary graviton correlators and unitarity
authors:
  - Shubhashis Mallik
  - Gaurav Narain
publication date: 2026-12-11T17:07:33Z
abstract: |-
  The authors compute the tree-level transverse-traceless graviton wave function through fourth order on complex no-boundary saddles of Einstein gravity with closed spherical slices and fixed final geometry. The regular Euclidean cap prepares the Lorentzian state. They derive saddle-wise optical relations, evaluate the finite-size time integrals and their flat-slicing limits, and find an additional homogeneous channel from the scale factor and lapse required by the Wheeler–DeWitt equation. They study complex rotations of Newton's constant, normalizability and the interference of the two contributing Lorentzian branches in equal-time correlators.
comments: "v1: 1 + 47 pages, 5 tables, 6 figures"
url: https://arxiv.org/abs/2612.18844v1
summary: "The quartic Hamilton–Jacobi source from the volume momentum is saturated by scale-factor exchange plus lapse extremization, provided the off-saddle width is differentiated from (66), not literally from (67)."
tags: []
---

# What is lost by quantizing the tensors on a fixed saddle?

At fixed final volume, two orthogonal tensor harmonics can have correlated variances even if the only field exchanged between the two pairs is the homogeneous geometry. A pair sources the scale factor along the entire preparation history and shifts the stationary value of the constant lapse. These two responses are different. Neither alone gives the square of the volume momentum in the Hamilton–Jacobi equation. In particular, fixing the final volume is **not** equivalent to freezing the volume history.

The calculation below uses the [v1 HTML](https://arxiv.org/html/2612.18844v1) and [v1 PDF](https://arxiv.org/pdf/2612.18844v1). Page numbers are both PDF and printed pages. Appendix numbers follow the PDF: e.g. (B8) is HTML (122). There is a consequential extra factor of $\nu$ in (67), p. 21. It disappears upon evaluating the power spectrum but not upon differentiating it. The independent quartic check below uses the boundary momentum (66) and recovers the paper's nonlinear comparison.

# The variational problem on the closed slice

In §§I–II, pp. 4–9, $\Lambda=3H^2$, $M_{\rm Pl}^2=(8\pi G)^{-1}$, $V_3=2\pi^2$, $\kappa=V_3M_{\rm Pl}^2/2=\pi/(8G)$. With $\rho$ the unit round metric and $\bar D$ its connection,

$$\begin{aligned}
ds^2&=-\frac{N_c^2}{q}(1+\alpha)^2dt^2+q\,\widehat\gamma_{ij}(dx^i+N^i dt)(dx^j+N^jdt),\qquad 0\leq t\leq1,\\
\widehat\gamma&=\rho e^h,\qquad h^i{}_i=\bar D^ih_{ij}=0,\qquad q=a^2,\qquad \dot N_c=0.
\end{aligned}$$

The determinant condition fixes the inhomogeneous volume perturbation. The constant harmonic of $\alpha$ belongs to $N_c$ and is not integrated a second time. Write $N=N_c$ below. The final data are $q_f,h_f$; initially $h=0$ and $-3\dot q/(2N)=-3i$. The latter is **not** the canonical momentum. With Einstein–Hilbert plus the Dirichlet surface prescription reduced to first-order ADM form, the initial Legendre transform gives

$$\begin{aligned}
S_0[q;N]&=\kappa\int_0^1dt\left[6N(1-H^2q)-\frac{3\dot q^2}{2N}\right]+q(0)\pi_q(0),\qquad \pi_q=-3\kappa\dot q/N,\\
\delta_q S_0&=\frac{3\kappa}{N}\int_0^1dt\,(\ddot q-2H^2N^2)\delta q+\pi_q(1)\delta q_f+q(0)\delta\pi_q(0).
\end{aligned}$$

Thus $\pi_q(0)=-6i\kappa$, not $q(0)=0$ off shell. There is no spatial wall or corner on $S^3$. The final metric is fixed in the variational problem, varied as an argument of the resulting action. At fixed $N$,

$$\begin{aligned}
s&=H^2Nt+i,\qquad \nu^2=H^2q_f-s(1)^2,\qquad H^2\bar q=s^2+\nu^2,\\
S_0(N)&=\kappa(2H^4N^3+6iH^2N^2-6H^2q_fN-6iq_f),\\
\partial_N S_0&=6\kappa(1-\nu^2),\qquad N_\pm=(\pm x_f-i)/H^2,\qquad x_f=\sqrt{H^2q_f-1}.
\end{aligned}$$

Only at stationarity does $\bar q(0)=0$. For $x_f>0$, $iS_0(N_\pm)/\hbar=4\kappa(1\mp i x_f^3)/(\hbar H^2)$. At $N_+$, $s=\tan\eta$, $Ndt=\bar q\,d\eta$ and $\bar q=H^{-2}\sec^2\eta$. The path runs from $i\infty$ to $0$ on the Euclidean cap, then to $\vartheta_f=\arctan x_f$; $N_-$ ends at $-\vartheta_f$. The broken contour represents the geometry. Reduced vertices singular at the throat must still be continued from the original complex path.

## Spatial and kinetic vertices (Appendices A and D, pp. 33–35, 38)

Set $\Omega=\widehat\gamma^{-1}\dot{\widehat\gamma}$, $\sigma^i{}_j=\widehat\gamma^{ik}\widehat\nabla_{(k}N_{j)}$, $d=\bar D_iN^i$. The ADM bulk integrand in units of $M_{\rm Pl}^2\sqrt\rho/2$ is

$$
N(1+\alpha)(\widehat R-2\Lambda q)+\frac{q^2}{N(1+\alpha)}\left[-\frac{3\dot q^2}{2q^2}+\tfrac14\operatorname{tr}\Omega^2+\frac{2\dot q}{q}d-\operatorname{tr}(\Omega\sigma)+\operatorname{tr}\sigma^2-d^2\right].
$$

There is no tensor determinant vertex. Expanding $e^{-h}\partial_t e^h=\dot h-[h,\dot h]/2+[h,[h,\dot h]]/6+\cdots$, cyclicity kills the cubic and gives $(1/4-1/3)\operatorname{tr}[h,\dot h]^2$ in $\operatorname{tr}\Omega^2$. Hence the quartic kinetic density is $-q^2\operatorname{tr}[h,\dot h]^2/(48N)$.

An alternative to the seven contractions in (7) is to keep the connection difference $C^k{}_{ij}=\widehat\Gamma^k{}_{ij}-\bar\Gamma^k{}_{ij}$ until after polarizing. Its trace vanishes. With $Q(X)^k{}_{ij}=\bar D_iX^k{}_j+\bar D_j X^k{}_i-\bar D^k X_{ij}$,

$$\begin{aligned}
C_1&=Q(h)/2,\qquad C_2=Q(h^2)/4-hQ(h)/2,\\
C_3&=Q(h^3)/12-hQ(h^2)/4+h^2 Q(h)/4,\\
\widehat R_{ij}&=2\rho_{ij}+\bar D_k C^k{}_{ij}-C^k{}_{j\ell} C^\ell{}_{ik}.
\end{aligned}$$

Integrating the derivative against $\widehat\gamma^{ij}$ changes the last sign in the integrated scalar curvature. Write $(C_r C_s)_{ij}=(C_r)^k{}_{i\ell}(C_s)^\ell{}_{jk}$. Expanding $2\operatorname{tr}e^{-h}+\widehat\gamma^{ij}(CC)_{ij}$, using $\bar D_i\bar D_j h^{ik}=3h_j{}^k$, gives representatives under the spatial integral

$$\begin{aligned}
\mathcal V_2&=-\tfrac14|\bar D h|^2-\tfrac12 h_{ij}h^{ij},\\
\mathcal V_3&=\tfrac14 h^{ij}\bar D_j h_{km}(\bar D_i h^{km}-2\bar D^m h_i{}^k)-\tfrac13\operatorname{tr}h^3,\\
\mathcal V_4&=\tfrac1{12}\operatorname{tr}h^4+\tfrac12(h^2)^{ij}(C_1C_1)_{ij}-2h^{ij}(C_1C_2)_{ij}+\rho^{ij}(C_2 C_2+2 C_1 C_3)_{ij}.
\end{aligned}$$

This last expression is (A6), equivalent under integration to $P_4+(h_{ij}h^{ij})^2/24$. The real orthonormal harmonics satisfy $-\bar D^2 G^a=(\lambda_a-2)G^a$, $n_a=l_a+1\ge3$, $\lambda_a=n_a^2-1$, $g_n=2(n^2-4)$. Insert $h=\sum h_a G^a$ and differentiate $\int\sqrt\rho\,\mathcal V_{3,4}$ three and four times for $C_{abc},D_{abcd}$ respectively. For a specified differentiated pair $ab$ the kinetic derivative gives

$$
V^K_{ab|cd}=-\frac1{24}\int\sqrt\rho\,\operatorname{tr}\big([G^a,G^c][G^b,G^d]+[G^a,G^d][G^b,G^c]\big).
$$

There are six choices, since the differentiated pair is distinguished. There are only three pairings in an exchange graph.

## Inhomogeneous constraints and the exceptional scalar

The TT conditions kill the first-order sources, so only the background Hessian and the $h^2$ sources of the auxiliaries enter through fourth order. Put $\widehat N^i=(\bar q/N)N^i=\bar D^i\widehat\psi+\widehat\beta^i$, $\bar D_i\widehat\beta^i=0$, $\Delta=\bar D^2$. The lapse multiplies the **pointwise** curvature. In (A9) the combination $h^2_{ij}+\rho^{ij}\bar D_k(C_2)^k{}_{ij}-h^{ij}\bar D_k(C_1)^k{}_{ij}-\rho^{ij}(C_1 C_1)_{ij}$ reduces to $\mathcal V_2$ without discarding a divergence against $\alpha$. Integrating the shift derivative in $-\operatorname{tr}(\Omega\sigma)$ gives $\widehat\nabla_j\Omega^j{}_i$; the connection correction is $-(C_1)^k{}_{ji}\dot h^j{}_k=-\dot h^{jk}\bar D_i h_{jk}/2$. Thus

$$\begin{aligned}
J&=\mathcal V_2-\frac{\bar q^2}{4N^2}\operatorname{tr}\dot h^2,\qquad
\widehat\jmath_i=-\frac{\bar q}{2N}\big(\bar D_j[h,\dot h]^j{}_i+\dot h^{jk}\bar D_i h_{jk}\big),\qquad Y=\bar D^i\widehat\jmath_i.
\end{aligned}$$

The shift square gives $2\widehat\psi\Delta\widehat\psi-\widehat\beta(\Delta+2)\widehat\beta/2$ by $\bar R_{ij}=2\rho_{ij}$. Including $-6s^2\alpha^2-4s\alpha\Delta\widehat\psi+\alpha J-\widehat\psi Y+\widehat\beta\cdot\widehat\jmath^T$ in the same density (measure $Ndt\sqrt\rho\,d^3x$), variation yields

$$\begin{aligned}
12s^2\alpha+4s\Delta\widehat\psi&=J,\qquad 4\Delta(\widehat\psi-s\alpha)=Y,\qquad(\Delta+2)\widehat\beta=\widehat\jmath^T,\\
4s^2(\Delta+3)\alpha&=J-sY.
\end{aligned}$$

On the invertible blocks the stationary action is half the linear coupling, i.e. (13) with density

$$
\frac{(J-sY)(\Delta+3)^{-1}(J-sY)}{8s^2}-\frac18 Y\Delta^{-1}Y+\frac12\widehat\jmath^T\cdot(\Delta+2)^{-1}\widehat\jmath^T.
$$

$L=0$ is reserved for $q,N$. At $L=1$, $u=\widehat\psi-s\alpha$ gives $-6u^2+\alpha(J-sY)-uY$. The null direction requires $P_1(J-sY)=0$, but $u=-Y/12$ leaves $Y^2/24$ in the density. Dropping the whole scalar block misses $M_{\rm Pl}^2\int Ndt\sum_m Y_m^2/48$ for adjacent levels. The vector kernel requires $\int\sqrt\rho\,\xi^i\widehat\jmath_i=0$ for all six Killing vectors. These and the four scalar projections are the linearization-stability conditions (A16). The regular first-order modes below have $h_a=O(t^{l_a/2})$ and $\bar q=O(t)$, so the quadratic sources vanish at the pole. The isometry charges propagated from it vanish; this is not an inverse on unrestricted pairs of Cauchy data.

# The Gaussian kernel and its lapse derivative

From (21)–(30), pp. 9–11,

$$\begin{aligned}
S_2&=\frac{M_{\rm Pl}^2}{8}\sum_a\int_0^1dt\left(\frac{\bar q^2}{N}\dot h_a^2-N\lambda_a h_a^2\right),\\
\mathcal O_a&=-\partial_t\frac{\bar q^2}{N}\partial_t-N\lambda_a,\qquad
\pi_a=\frac{M_{\rm Pl}^2\bar q^2}{4N}\dot h_a.
\end{aligned}$$

With $\tan\chi=s/\nu$, $d\chi/dt=\nu N/\bar q$, choose $\nu=1$ at either saddle. The mode equation becomes $h_{\chi\chi}+2\tan\chi\,h_\chi+(\xi^2-1)h=0$, $\xi^2=1+\lambda/\nu^2$. The solutions and normalized left solution are

$$\begin{aligned}
f_\xi(\chi)&=e^{i\xi\chi}(\xi\cos\chi-i\sin\chi),\qquad \partial_\chi f_\xi=i(\xi^2-1)e^{i\xi\chi}\cos\chi,\\
K&=\frac{f_\xi+\rho_a f_{-\xi}}{(f_\xi+\rho_a f_{-\xi})(\chi_f)},\qquad
\rho_a=-\frac{f_\xi(\chi_0)}{f_{-\xi}(\chi_0)}=\left(\frac{\nu-1}{\nu+1}\right)^\xi\frac{\nu\xi+1}{\nu\xi-1}.
\end{aligned}$$

Here $\chi_f=\chi(1)$ varies **at fixed $q_f$**. At the saddle $\xi=n$, $\rho_a=\partial_N\rho_a=0$; $f_n(iy)=e^{-ny}\cosh y(n+\tanh y)$ decays at the south pole. The initial momentum selects the cap and regularity selects this solution, without a separate past-infinity prescription.

Write $\mathcal A=S_0+\sum_{m\ge2}\Gamma_m h_f^m/m!$, with label contractions implicit, and $\psi_m=-i\Gamma_m/\hbar$ including the tree factor $1/\hbar$. The boundary term $[\pi_a h_a/2]_0^1$ gives, with $r=\rho_a e^{-2i\xi\chi_f}$,

$$\begin{aligned}
\Gamma_{2,a}(N)&=\frac{M_{\rm Pl}^2 q_f}{4}\nu\frac{\partial_\chi(f_\xi+\rho_a f_{-\xi})}{f_\xi+\rho_a f_{-\xi}}\bigg|_{\chi_f}\\
&=\frac{iM_{\rm Pl}^2 q_f}{4}\frac{\lambda_a(1+r)}{\nu\xi-is(1)-r(\nu\xi+is(1))}.
\end{aligned}$$

**Difference from (67).** The numerator contains $\nu^2(\xi^2-1)=\lambda_a$, not $\nu\lambda_a$. The extra $\nu$ printed in (67) does not follow from (66). At $N_+$ set $x=x_f$, $D_a=n_a-ix$. Then

$$\begin{aligned}
\Gamma_{2,a}&=\frac{iM_{\rm Pl}^2 q_f\lambda_a}{4D_a},\qquad
\partial_N(\nu\xi-is(1))\big|_+=-H^2(x/n_a+i)=-iH^2 D_a/n_a,\\
B_a&:=\partial_N\Gamma_{2,a}\big|_+=\frac{iH^2}{n_a}\Gamma_{2,a}.
\end{aligned}$$

Literal differentiation of (67) instead gives $B_a-H^2x\Gamma_{2,a}$. Differentiating the already restricted (68) does not define this transverse derivative at all.

# The homogeneous exchange and the Wheeler–DeWitt equation

## Two stationary eliminations (§§III, VI, VII; Appendices B–C, pp. 35–37)

At fixed $N$, $q=\bar q+Q$ with $\dot Q(0)=Q(1)=0$. Only the kinetic coefficient of $S_2$ depends on $q$. To fourth order, suppressing the subscript $f$ on the amplitudes,

$$\begin{aligned}
S_Q&=\int_0^1dt\left[-\frac{3\kappa}{2N}\dot Q^2+J_Q Q\right],\quad J_Q=\sum_a j_a h_a^2,\quad j_a=\frac{M_{\rm Pl}^2}{4N}\bar q\dot K_a^2,\\
-\frac{3\kappa}{N}\ddot Q&=J_Q,\qquad G_Q(t,t')=\frac{N}{3\kappa}(1-\max(t,t')),\\
S_Q^{\rm cl}&=\tfrac12\int J_Q G_Q J_Q=\frac{N}{6\kappa}\int_0^1dt\left(\int_0^t J_Q(t')dt'\right)^2.
\end{aligned}$$

The sign comes from the negative kinetic term; the last equality uses $1-\max(t,t')=\int_0^1du\,\Theta(u-t)\Theta(u-t')$. Now $S_0''(N_+)=12\kappa H^2 x$. Extremizing in the remaining variable gives

$$
\delta N=-\frac{\sum_a B_a h_a^2}{2S_0''}+O(h^3),\qquad
\tfrac12 S_0''\delta N^2+\tfrac12\delta N\sum_a B_a h_a^2=-\frac{(\sum_a B_a h_a^2)^2}{8S_0''}.
$$

The determinant of the lapse Hessian affects the next loop order. Write $\Gamma_4^{\rm hom}=\delta_{ab}\delta_{cd}(\gamma^Q_{ac}+\gamma^N_{ac})+\text{two pairings}$. Four differentiations give a factor eight per pairing. In terms of the running background coordinate $s$,

$$\begin{aligned}
U_a(s;x)&=\int_0^{t(s)}j_a(t)dt,\qquad u_a=U_a(x;x),\\
\gamma^Q_{ab}&=\frac4{3\kappa H^2}\int_i^x ds\,U_a(s;x)U_b(s;x),\qquad
\gamma^N_{ab}=-\frac{B_a B_b}{12\kappa H^2x}.
\end{aligned}$$

These are the two terms in (84)–(88) and (57); (75) precedes the lapse shift. With $w=e^{2i\eta}=(1+is)/(1-is)$, $A_n(w)=n+1+(n-1)w$, $F_n(w)=w^{(n-1)/2}A_n(w)/2$,

$$\begin{aligned}
U_a(s;x)&=\frac{M_{\rm Pl}^2}{4}\int_{i\infty}^{\eta(s)}d\eta\,(\partial_\eta K_a)^2
=\frac{iM_{\rm Pl}^2\lambda_a^2}{32 F_{n_a}(w_f)^2}P_a(w),\\
P_a(w)&=\frac{w^{n_a-1}}{n_a-1}+\frac{2w^{n_a}}{n_a}+\frac{w^{n_a+1}}{n_a+1}.
\end{aligned}$$

Here $P_a(w)$ denotes the primitive of (86), not the power spectrum. Since $P_a'=w^{n_a-2}(1+w)^2$, integration by parts gives the rational expression (87) directly:

$$
\int_0^{w_f}\frac{P_aP_b}{(1+w)^2}dw=-\frac{P_aP_b}{1+w_f}\bigg|_{w_f}+\int_0^{w_f}(1+w)(w^{n_a-2}P_b+w^{n_b-2}P_a)dw.
$$

Only the endpoint can diverge as $w_f\to-1$. For $\delta=\pi/2-\vartheta_f$, it supplies $-M_{\rm Pl}^2\lambda_a\lambda_b/(96V_3 H^2n_an_b\delta)$ in $\gamma^Q$; $\gamma^N$ has the opposite leading term. Keeping the spurious factor in (67) would produce a cubic rather than linear large-$x$ divergence in $\gamma^N$.

## Independent check of the quartic source

The whole-line lapse integral formally group averages $e^{-iN\widehat{\mathcal H}/\hbar}$, giving $2\pi\hbar\delta(\widehat{\mathcal H})$ in a spectral representation. Acting with the constraint gives $i\hbar$ times the endpoint difference, zero in the background approximation by $\operatorname{Im} S_0\sim6\kappa H^2N^2$ for real $N$. A half-line would retain the endpoint at zero. Neither the imaginary-momentum state nor the distributional projector is thereby a normalized Hilbert vector.

The leading WKB equation is (B2), with $\pi=\partial\mathcal A$:

$$
0=-\frac{\pi_q^2}{6\kappa}-6\kappa(1-H^2q_f)+\sum_a\left(\frac{2\pi_a^2}{M_{\rm Pl}^2q_f^2}+\frac{M_{\rm Pl}^2\lambda_a}{8}h_a^2\right)-\frac{M_{\rm Pl}^2}{12}C_{abc}h_a h_b h_c+\mathcal H_4+\cdots .
$$

$\partial_{q_f} S_0=-6\kappa x$ cancels the potential. Put $\omega_a=2\Gamma_{2,a}/(M_{\rm Pl}^2q_f^2)$, $\mathcal L_{a_1\dots a_m}=x\partial_{q_f}+\sum_r\omega_{a_r}$. Collecting the square of $\pi_a=\Gamma_{2,a}h_a+\Gamma_{3,abc}h_bh_c/2+\cdots$ and that of $\pi_q=-6\kappa x+\sum_a(\partial_{q_f}\Gamma_{2,a})h_a^2/2+\cdots$ yields

$$\begin{aligned}
x\partial_{q_f}\Gamma_{2,a}+\omega_a\Gamma_{2,a}&=-M_{\rm Pl}^2\lambda_a/8,\\
\mathcal L_{abc} I_{abc}&=1/2,\qquad \Gamma_{3,abc}=M_{\rm Pl}^2 C_{abc} I_{abc}/2,\\
\mathcal L_{abcd}\Gamma_{4,abcd}&=-12\mathcal H_{abcd}-\frac{2}{M_{\rm Pl}^2q_f^2}\sum_{(ab|cd),e}\Gamma_{3,abe}\Gamma_{3,cde}\\
&\quad+\frac1{6\kappa}\sum_{(ab|cd)}\delta_{ab}\delta_{cd}\,\partial_{q_f}\Gamma_{2,a}\,\partial_{q_f}\Gamma_{2,c}.
\end{aligned}$$

Here $\mathcal H_{abcd}$ is the symmetric coefficient without factorial at the linear momenta. For the last term, $-1/(24\kappa)$ multiplies the unsymmetrized square; multiply by $4!/2$ for the flow and divide by three pairings. No TT exchange can be substituted for this source.

To check (B8) independently, differentiate the **integral** for $\gamma^Q$ along the saddle, not in the lapse direction. Since $x\partial_{q_f}=H^2\partial_x/2$ and $\partial_x\log f_n(\arctan x)=2\omega_n/H^2$, the derivatives of the four normalization factors cancel the four width terms. Only the upper limit remains. Moreover the primitive above gives

$$\begin{aligned}
u_a&=\frac{iM_{\rm Pl}^2\lambda_a(2n_a^2-1-2in_a x-x^2)}{16n_a D_a^2},\\
\partial_{q_f}\Gamma_{2,a}&=\frac{iM_{\rm Pl}^2\lambda_a}{4D_a}\left(1+\frac{i(1+x^2)}{2xD_a}\right)=2u_a+\frac{B_a}{2x},\\
\mathcal L_{aa}B_a&=\frac{iH^2}{n_a}\left(\omega_a\Gamma_{2,a}-\frac{M_{\rm Pl}^2\lambda_a}{8}\right)=-2H^2 u_a .
\end{aligned}$$

Consequently

$$\begin{aligned}
\mathcal L_{aabb}\gamma^Q_{ab}&=\frac{2}{3\kappa}u_a u_b,\\
\mathcal L_{aabb}\gamma^N_{ab}&=\frac{u_a B_b+B_a u_b}{6\kappa x}+\frac{B_aB_b}{24\kappa x^2},\\
\mathcal L_{aabb}(\gamma^Q_{ab}+\gamma^N_{ab})&=\frac1{6\kappa}\left(2u_a+\frac{B_a}{2x}\right)\left(2u_b+\frac{B_b}{2x}\right).
\end{aligned}$$

This verifies the homogeneous flow for arbitrary physical levels away from the turning point. It tests the relative signs and all three terms, not merely the late-time cancellation. It is a Hamilton–Jacobi check, not a calculation of ordering corrections or the quantum hypersurface-deformation algebra.

# Finite-time vertices and exchange

## A single spatial vertex (§VII, pp. 22–28; Appendix G, pp. 42–43)

The fixed-lapse tree expansion uses the linear solution $h_a=K_a h_{f,a}$ on every contact vertex. The correction to the interior tensor starts at $h_f^2$ and has zero endpoint values. Its term linear in the first variation of $S_2$ vanishes. Thus

$$\begin{aligned}
I_{a_1\dots a_m}&=\int_0^1 Ndt\prod_r K_{a_r},\qquad I^{\rm kin}_{ab|cd}=\int_0^1dt\,\frac{\bar q^2}{N}\dot K_a\dot K_b K_c K_d,\\
\Gamma_4^{\rm local}&=\frac{M_{\rm Pl}^2}{2}\left(D_{abcd} I_{abcd}+\sum_{\text{six pairs}}V^K_{ab|cd}I^{\rm kin}_{ab|cd}+V^{\rm con}_{abcd}\right).
\end{aligned}$$

At the saddles $Ndt=-2i\,dw/[H^2(1+w)^2]$, $K_a=F_{n_a}(w)/F_{n_a}(w_f)$. Set $l_T=\sum_r l_r=2p$ and let $e_k$ be the elementary symmetric polynomials in the $l_r$. Since $A_{n_r}=2+l_r(1+w)$, the first two terms of $w^p\prod A/(1+w)^2$ combine into $2^m\partial_w(w^{p+1}/(1+w))$ by $e_1=2p$. Integrating the remaining polynomial gives

$$
I_{a_1\dots a_m}=-\frac{2iw_f}{H^2\prod_r A_{n_r}(w_f)}\left[\frac{2^m}{1+w_f}+\sum_{k=2}^m2^{m-k}e_k\sum_{j=0}^{k-2}\binom{k-2}{j}\frac{2w_f^j}{l_T+2j+2}\right].
$$

There is no logarithm at future infinity. The candidate total-level poles $l_T=-2,-4,\ldots,-2(m-1)$ occur when a power becomes $w^{-1}$ at the **south pole**. These are poles of the continued time kernel, distinct from zeros of an external normalization or angular selection rules. The normalization cancels $w_f^p$ even for half-integral $p$. Differentiating the original integral in $x$ gives the upper endpoint $1/H^2$ and $-2\sum_r\omega_r I/H^2$, proving the cubic flow above.

At fixed levels and $x\to+\infty$,

$$\begin{aligned}
H^2 I_{a_1\dots a_m}&=\delta^{-1}-i K_m+O(\delta),\\
K_m&=l_T+1-\sum_{k=2}^m\frac{(k-2)!\,e_k}{\prod_{j=1}^{k-1}(l_T+2j)}.
\end{aligned}$$

The sum uses $\int_0^1 dz\,z^p(1-z)^{k-2}$. For three legs put $\Omega=\sum n_r$, $\sigma_j=e_j(n_1,n_2,n_3)$. Then $-K_3=F_{S^3}=(\sigma_3+\Omega\sigma_2-\Omega^3+3\Omega)/(\Omega^2-1)$, so

$$
\psi_{3,abc}^{(+)}=\frac{M_{\rm Pl}^2 C_{abc}}{2\hbar H^2}\left(-\frac i\delta+F_{S^3}+O(\delta)\right).
$$

Only after taking late time, scale $n_r=Rk_r$, $R\to\infty$ with $H$ fixed. Writing $\mathsf e_j=e_j(k_r)$, $k_T=\sum k_r$, one obtains $F_{S^3}/R\to-k_T+\mathsf e_2/k_T+\mathsf e_3/k_T^2$ and $K_4/R\to k_T-\mathsf e_2/k_T-\mathsf e_3/k_T^2-2\mathsf e_4/k_T^3$. Several simple curvature poles have merged. Sending $q_f$ to infinity at fixed $n$ keeps the curvature at horizon crossing; it does not give this limit.

## The six constraint integrals (Table 1 and Appendix F, pp. 39–41)

In the source densities replace $h,\dot h$ by a pair $G^a,G^b$ and strip their time functions. This gives $\mathcal S^\alpha_{ab}=-(\bar D G^a\cdot\bar D G^b+2 G^a\cdot G^b)/4$, $\mathcal S^{\dot\alpha}_{ab}=-G^a\cdot G^b/4$, and $\mathcal J_{ab,i}=-(\bar D_j[G^a,G^b]^j{}_i+G^{b,jk}\bar D_iG^a_{jk})/2$, $\mathcal S^\psi_{ab}=\bar D^i\mathcal J_{ab,i}$. For $X=\alpha,\dot\alpha$, $E^{XY}_{ab|cd}$ pairs $\mathcal S^X_{ab}$ and $\mathcal S^Y_{cd}$ through $P_{\ge2}(\Delta+3)^{-1}$. Expanding the square in (13), the $YY$ term has kernel $[(\Delta+3)^{-1}-\Delta^{-1}]/8$. Thus $E^{\psi\psi}$ uses eigenvalue $1/[\lambda_L(3-\lambda_L)]$ and $E^{\beta\beta}$ pairs the transverse currents with $1/[(L-1)(L+3)]$. These are finite harmonic sums, $L\leq\min(l_a+l_b,l_c+l_d)$; the paper leaves the general angular overlaps unevaluated.

For each permutation of $abcd$, multiply $Ndt\prod K$ by the indicated angular coefficient and time factor. Write $v_r=(\bar q/N)\dot K_r/K_r$.

| Angular coefficient | Time factor |
|---|---|
| $E^{\alpha\alpha}$ | $1/(8s^2)$ |
| $E^{\alpha\psi}$ | $-v_d/(4s)$ |
| $E^{\alpha\dot\alpha}$ | $v_c v_d/(4s^2)$ |
| $3E^{\psi\psi}/8-E^{\beta\beta}/2+E^{(1)}/24$ | $v_b v_d$ |
| $E^{\dot\alpha\psi}$ | $-v_a v_b v_d/(4s)$ |
| $E^{\dot\alpha\dot\alpha}$ | $v_a v_b v_c v_d/(8s^2)$ |

$E^{(1)}$ pairs the $L=1$ projections of $\mathcal S^\psi$. The sum over all 24 permutations is $V^{\rm con}$. In particular the fourth row without angular factors is $I^{\rm kin}_{bd|ac}$. With $v_r=i\lambda_r(1+w)/A_{n_r}(w)$ and $s=i(1-w)/(1+w)$ the kinetic integral becomes

$$
I^{\rm kin}_{ab|cd}=\frac{2i\lambda_a\lambda_b}{H^2 w_f^p\prod_r A_{n_r}(w_f)}\int_0^{w_f}dw\,w^p A_{n_c}(w)A_{n_d}(w).
$$

The other rows reduce to polynomials times $w^p/(1-w)^k$, $k=1,2$. For a monomial use $\mathcal J_p^{(0)}=w^{p+1}/(p+1)$, $\mathcal J_p^{(1)}=-\log(1-w)-\sum_{m=1}^p w^m/m$ at integral $p$, and $\mathcal J_p^{(2)}=w^p/(1-w)-p\mathcal J_{p-1}^{(1)}$ for $p>0$. Half-integral powers reduce by $w=z^2$. The separate integrals require an analytic path past $w=1$, not ordinary integration through the throat.

There is a local check of the logarithm cancellation asserted after (F8). On the saddle use primes for $\partial_\eta$. The double divergence of $[h,h']$ is zero by antisymmetry. Applying $h''=\Delta h-2h-2s h'$ in $J'$ gives

$$
J'=-\tfrac12(\bar D h\cdot\bar D h'+h'\cdot\Delta h)+s\,h'\cdot h'=Y+s\,h'\cdot h',\qquad
(J-sY)'\big|_{s=0}=0
$$

since $s'=1+s^2$. Thus in the coordinate $s$, $Ndt=ds/H^2$ and the double pole of the completed square has no residue. A pole in the primitive remains; uniform volume fails as a clock there. At $w_f=-1$ all six are finite. In the flat-slicing limit the curvature commutator $\bar D^j(\bar D_i\bar D_j\widehat\psi-\rho_{ij}\Delta\widehat\psi)=2\bar D_i\widehat\psi$ becomes negligible. Appendix F finds the pure energy-density terms suppressed by $R^{-2}$ relative to the surviving momentum terms, including their angular factors. For example $I^{\rm kin}_{ab|cd}\sim-i R^3 k_a^2 k_b^2[k_T^2+k_T(k_c+k_d)+2k_ck_d]/(H^2 k_T^3)$.

## TT exchange (§VII.C, pp. 25–26; Appendix E, pp. 38–39)

For $\mathcal O_nG_n=\delta(t-t')$, take the regular left solution and the right solution vanishing at $t=1$. The jump is $-[\bar q^2\partial_tG_n/N]_{t'-}^{t'+}=1$. Since $f_n\partial_\eta f_n^*-f_n^*\partial_\eta f_n=-2in\lambda_n\cos^2\eta$ on the real segment, continuation gives

$$
G_n(t,t')=c_n[K_n(t)K_n(t')-K_n(t_<)K_{-n}(t_>)],\qquad c_n=\frac{iH^2|f_n(\vartheta_f)|^2}{2n\lambda_n}.
$$

The first product imposes final Dirichlet data. With $J_e=M_{\rm Pl}^2 N\sum_{ab} C_{eab}K_aK_b h_a h_b/4$, the interior correction is $-4G_eJ_e/M_{\rm Pl}^2$. The stationary action contains $-2\int J_eG_eJ_e/M_{\rm Pl}^2$, hence

$$\begin{aligned}
\Gamma^{\rm ex}_{4,abcd}&=-M_{\rm Pl}^2\sum_{(ab|cd),e}C_{abe}C_{cde} I_{ab|cd;e},\\
I_{ab|cd;e}&=\int Ndt\,Ndt'\,(K_aK_b)(t)G_e(t,t')(K_cK_d)(t')\\
&=c_e\left[I_{abe}I_{cde}-\int Ndt\left(K_cK_dK_{-e}\int_0^t Ndt' K_aK_bK_e+(ab\leftrightarrow cd)\right)\right].
\end{aligned}$$

The inner integral is the cubic primitive already computed, with its upper endpoint changed but its normalization unchanged. Only the **later integrand** has the reflected label. There is no separate reflected primitive evaluated at the pole $n_a+n_b-n_e=1$. This explains regularity at the stretched configuration, while the earlier vertex gives partial poles $n_a+n_b+n_e=\pm1$.

For an explicit evaluation of the ordered part, write $X=e^{i\eta}$ and the unnormalized cubic primitive as $\Phi_{abe}/(2iH^2)$, $\Phi=X^{\Omega-1}Q(X^2)/(1+X^2)$. Its coefficients are fixed by $d\Phi=X^{\Omega-2}\prod A_r(X^2)dX/(1+X^2)^2$:

$$
Q_0=\frac{\prod(n_r+1)}{\Omega-1},\quad Q_1=\frac{2(\Omega\sigma_3-\Omega^2+\sigma_2+3)}{\Omega^2-1},\quad Q_2=\frac{\prod(n_r-1)}{\Omega+1}.
$$

The ordered numerator $\int(\Phi_{abe}d\Phi_{cd,-e}+\Phi_{cde}d\Phi_{ab,-e})$ reduces to $\tfrac12\int_0^{w_f}dw\, w^p A_{-e}(A_cA_d Q_{abe}+A_aA_b Q_{cde})/(1+w)^3$, where $A_{-e}=A_{-n_e}$. Divide by $(2iH^2)^2 f_e f_{-e}\prod_{r=a}^d f_r$ at the final point. Expansion around $w=-1$ gives (82); the leading two singular powers cancel those of the image product. Equivalently near future infinity the difference of normalized modes on the later leg starts at the decaying solution after the common constant and quadratic terms. The limiting exchange is finite.

A second Hamilton–Jacobi check follows from moving the Dirichlet endpoint. In $s$ the principal coefficient is $H^2\bar q^2$. Differentiating $G_e(x,s';x)=0$ and using the jump gives $\partial_x G_e(s,s';x)=K_e(s)K_e(s')/(H^2q_f^2)$ at fixed interior points. The outer upper-limit terms vanish, and the external normalizations cancel the width terms, so $\mathcal L_{abcd}I_{ab|cd;e}=I_{abe}I_{cde}/(2q_f^2)$. Multiplication by $-M_{\rm Pl}^2 C_{abe}C_{cde}$ reproduces the exchange source of (B8).

For the flat limit of this radial kernel take $n_e=Rs_0$, $s_0>0$. For each triple $(k_a,k_b,s_0)$ or $(k_c,k_d,s_0)$ let $E$ be its sum, $\alpha=\mathsf e_2/E+\mathsf e_3/E^2$, $\beta=\mathsf e_3/E$. With $z=R(1+w)/2$, $A_n\to2(1+kz)$ and $Q\to4(1+\alpha z+\beta z^2)$. Define $c_j^L$ by expanding $(1-s_0z)(1+k_c z)(1+k_d z)(1+\alpha_L z+\beta_L z^2)$ and interchange pairs for $c_j^R$. Integrating the terms of degree $3,4,5$ after the two singular powers cancel gives (E3)–(E5):

$$
\lim_{R\to\infty}R\lim_{w_f\to-1}I_{ab|cd;e}=-\frac{i}{2H^2s_0^3}\left[\alpha_L\alpha_R+\beta_L+\beta_R-2s_0(\alpha_L+\alpha_R)+2s_0^2-\sum_{v=L,R}\left(\frac{c_3^v}{k_T}+\frac{c_4^v}{k_T^2}+\frac{2c_5^v}{k_T^3}\right)\right].
$$

The homogeneous term instead has support only at zero pair momentum, with two momentum delta functions and inverse-volume suppression in a flat box. It is not the $s_0\to0$ value of this TT line.

# The biaxial test (Appendix H, pp. 43–45)

For one helicity at $l=2$, $(2,0)\otimes(2,0)=\bigoplus_{j=0}^4(j,0)$. The accessible fields are the tensor quintet, homogeneous pair and Killing shift. Take $h=b\,\mathrm{diag}(1,1,-2)$ in the invariant frame. The commutator vanishes, as does the Killing source. The exact curvature $8e^{-b}-2e^{-4b}=6-12b^2+20b^3-21b^4+\cdots$ and $\operatorname{tr}\dot h^2=6\dot b^2$ reduce the action to (H1). Its bulk equations are

$$
\ddot q=2H^2N^2-q\dot b^2,\qquad \partial_t(q^2\dot b/N)=8N(e^{-4b}-e^{-b})/3.
$$

The authors shoot from the regular nut with $q=2iNt+H^2N^2t^2+\cdots$, $b=\dot b(0)t+\cdots$, varying $N,\dot b(0)$ to hit $q_f,b_f$. The coefficient of $b_f^3$ in $3\kappa q_f^2\dot b(1)/N$ is $4S_4$ in $S_{\rm cl}=\sum S_j b_f^j$. The single normalized amplitude is $h_G=\sqrt{6V_3}\,b$, $n=3$. Its operator in $b$ is $3\kappa\mathcal O_3$, and the cubic source is $60\kappa N K^2 b_f^2$, so

$$
\frac{S_4}{\kappa}=-21 I_{GGGG}-\frac{60^2}{2\cdot3}I_{GG|GG;G}+\frac{9V_3}{M_{\rm Pl}^2}(\gamma^Q_{GG}+\gamma^N_{GG}).
$$

At $H=x_f=1$ the last term from the primitives above is independently $-1134/3125+4034i/21875$. Added to the rounded fixed-background $0.2006+2.0879i$ it agrees within rounding with the nonlinear $-0.1622401+2.2723199i$ of Table 5. Literal (67) would give $2.51712+0.3444114i$ for the correction. I have not rerun the nonlinear shooting.

At late time the two homogeneous contributions to $H^2 S_4/\kappa$ are $-2x/3+94i/35$ and $2x/3-4i$ up to $O(x^{-1})$. Since $(\operatorname{tr}h^2)^2=36b^4$, their finite parts give $47/630-1/9$. The full coefficient in $-\hbar H^2\log|\Psi_+|/\kappa$ multiplying $(\operatorname{tr}h^2)^2$ is $221/60+101/63+47/630-1/9=21/4$. This recovers the Taylor series of the continued Taub–NUT action,

$$
\frac{\hbar H^2}{\kappa}\log|\Psi_+|=4-36b^2+108b^3-189b^4+\cdots=4e^{-3b}(2-e^{-3b})+O(b^5).
$$

For the whole quintet write $r^2=\operatorname{tr}h^2$, $T=\operatorname{tr}h^3$, $\lambda_*=2\kappa/(\hbar H^2)$. The unique fourth invariant follows from $\operatorname{tr}h^4=r^4/2$. The branch density is proportional to $e^{-\lambda_*(6r^2+18T+21r^4/4+\cdots)}$. For a flat five-component measure, $\langle r^{2j}\rangle_0=(5/2)_j/(6\lambda_*)^j$; the eigenvalue angle has measure $|\sin3\varphi|d\varphi$ and $T=r^3\cos3\varphi/\sqrt6$, hence $\langle T^2\mid r\rangle_0=r^6/18$. Expanding the weight gives $\langle T\rangle=-18\lambda_*\langle T^2\rangle_0=-35/(192\lambda_*^2)$ and the correction to $\langle r^2\rangle_0$ is its covariance with $-21\lambda_*r^4/4+162\lambda_*^2T^2$, giving the relative $91/(96\lambda_*)$ of (H10). These are moments of the tree weight, not a full one-loop calculation including the other helicity and the measure.

# What is unitary on a complex saddle?

## Cap, reflection and cut (§§IV–V, pp. 13–18)

For a real, time-reversal invariant constraint operator the formal complex lapse evolution satisfies

$$
U(N)^\dagger=U(-N^*),\qquad U(N_\pm)=e^{\mp i x_f\widehat{\mathcal H}/(\hbar H^2)}e^{-\widehat{\mathcal H}/(\hbar H^2)}.
$$

Only the first factor is unitary given self-adjointness. The cap factor prepares initial data. With the negative gravitational kinetic term it need not be a bounded heat operator. Complex conjugation in the field basis sends $\pi\to-\pi^*$ on momentum eigenstates, preserving the imaginary initial momentum. Under $F^\#(N)=F(-N^*)^*$, $\bar q,K$ are even, $\mathcal O,G,G_Q$ and the vertex measures are odd. A tree has $V+(V-1)$ odd factors. Thus $\Gamma_m^\#=-\Gamma_m$, $\psi_m^\#=\psi_m$: the two saddle wave functions are conjugates, and the real contour gives a real state.

This alone does not constrain a single branch. At the saddle $f_{-n}(1/X)=-f_n(X)$; conjugation exchanges the two caps, and inversion maps the conjugate contour to the other saddle with reversed measure. Reflected labels mean analytic continuation of the radial kernels with the angular tensors held fixed, not a growing mode integrated at the original south pole. For a contact vertex (48) gives $\psi^{(+)}(-n_r)=-\psi^{(-)}(n_r)$, hence $\psi^{(+)}(n_r)+\psi^{(+)}(-n_r)^*=0$.

For an internal TT line $c_{-n}=-c_n$. Subtraction removes ordering:

$$
G_n-G_{-n}=c_n(K_n-K_{-n})\otimes(K_n-K_{-n}).
$$

With $\mathcal J_{ab}=M_{\rm Pl}^2 N C_{abe}K_a K_b/2$, put $\mathfrak D_{ab}=\int dt\,\mathcal J_{ab}(K_e-K_{-e})$. The internal reflection difference $\Delta_e$ of the cubic is $-i\mathfrak D_{ab}/\hbar$. The Gaussian variance is

$$
P_e=(2\Re\psi_{2,e})^{-1}=\frac{2\hbar H^2|f_e(\vartheta_f)|^2}{M_{\rm Pl}^2 n_e\lambda_e}.
$$

Therefore $4ic_e/(\hbar M_{\rm Pl}^2)=-P_e/\hbar^2$ gives, before summing over degeneracies and channels,

$$
\Delta_e\psi^{(ab|cd)}_4=\frac{4ic_e}{\hbar M_{\rm Pl}^2}\mathfrak D_{ab}\mathfrak D_{cd}=P_e\,\Delta_e\psi_{3,abe}\,\Delta_e\psi_{3,cde}.
$$

This cut is for a propagating TT line. Neither an independent positive-frequency lapse particle nor an optical theorem for the full group-averaged norm follows from it.

## Which saddles and which real coupling? (§VI, pp. 18–21)

For $x_f>0$ the two Gaussian steepest-descent factors are $\sqrt{2\pi\hbar/(12\kappa H^2x_f)}\,e^{\pm i\pi/4}$. For $H^2q_f<1$ the authors' thimble prescription retains only $N_+$, resolving the Euclidean Stokes degeneracy by rotating $G_N=|G_N|e^{i\theta}$. For these Neumann data this prescription is not needed to distinguish the two Lorentzian branches. At the coalescence $S_0''=0$; the phase separation is of order $x_f^3/(G\hbar H^2)$ and for $x_f\lesssim(G\hbar H^2)^{1/3}$ the separate Gaussian approximations require uniform Airy treatment.

Every tree carries one net $G_N^{-1}$, including $B_aB_b/S_0''$. The contact discontinuity at finite rotation is $(e^{-i\theta}-e^{i\theta})\psi^{(+)}$, while the real width is proportional to $n\cos\theta\pm x_f\sin\theta$. Both Lorentzian Gaussians are damped only if $\tan|\theta|<3/x_f$ near zero; the lowest mode sets the bound. The background weights instead have ratio

$$
\frac{|\Psi_+|^2}{|\Psi_-|^2}\bigg|_{h=0}=\exp\left[-\frac{2\pi x_f^3\sin\theta}{|G_N|\hbar H^2}\right].
$$

Avoiding exponential branch bias requires the stronger $|\theta|\ll |G_N|\hbar H^2/(2\pi x_f^3)$. The regulator removal and the late-time limit cannot be interchanged freely.

# Equal-time moments of the two branches (§§VIII–IX, pp. 28–32)

For real field products at fixed $q_f$, put $\mathcal X=\langle\Psi_+|\Psi_-\rangle/\langle\Psi_+|\Psi_+\rangle$ and normalize the cross matrix element by $\langle\Psi_+|\Psi_-\rangle$. Expanding the square gives

$$
\langle O\rangle_\Psi=\frac{\langle O\rangle_++\Re(\mathcal X\langle O\rangle_\times)}{1+\Re\mathcal X}.
$$

Per Gaussian oscillator the relative overlap is $(\Re\psi_2/\psi_2^*)^{1/2}$ up to a phase. Retaining only $3\le n\le x_f$ bounds its product in modulus by

$$
\exp\left[-\frac14\sum_{3\le n\le x_f}2(n^2-4)\log(1+x_f^2/n^2)\right].
$$

At $x_f=5$ this is $8.79\times10^{-8}$. The leading continuum exponent is $-x_f^3\int_0^1du\,u^2\log(1+u^{-2})/2=-x_f^3(\log 2+2-\pi/2)/6$. This is already a finite subset bound in the Gaussian approximation, not an evaluation of the unregulated determinant. For fixed low-degree field products Gaussian cross contractions use $1/(2\psi_2^*)$ whose modulus is at most $P_n$. Time-odd measurements are different: $\langle\{h,\pi_h\}/2\rangle_\pm=\mp\hbar x_f/(2n)$, whereas the real state has zero expectation.

Within a branch set $W_m=2\Re\widetilde\psi_m$ including both homogeneous terms. Wick contraction of the probability density gives

$$\begin{aligned}
\langle h_a h_b\rangle&=\delta_{ab}P_a,\qquad P_a=\frac{2\hbar H^2}{M_{\rm Pl}^2 n_a\lambda_a}\left(1+\frac{\lambda_a}{H^2q_f}\right),\\
\langle h_a h_b h_c\rangle&=-P_aP_bP_c W_{abc},\\
\langle h_a h_b h_c h_d\rangle_c&=P_aP_bP_cP_d\left[-W_{abcd}+\sum_{(ab|cd),e}P_e W_{abe}W_{cde}\right].
\end{aligned}$$

In the bispectrum the three factors $|f_r|^2$ remove the external denominators of the cubic primitive, leaving the quadratic polynomial in $(H^2q_f)^{-1}$ of (97). The second term of the trispectrum contracts two cubic **boundary** kernels; it must not replace the bulk exchange already in $W_4$. For $a\ne b$ the homogeneous contribution to the connected covariance of $h_a^2,h_b^2$ is $-2P_a^2P_b^2\operatorname{Im}(\gamma^Q_{ab}+\gamma^N_{ab})/\hbar$.

# Translation to canonical quantization and regional preparation

In `Articles/Quantization in AdS/perturbation/formalism.md` the convention is $\omega=\delta\theta$, $i\omega(\Phi,\Phi^*)=1$. Here $\theta=\pi_q\delta q+\sum_a\pi_a\delta h_a$ on the reduced Cauchy data, with no spatial corner. The physical spatial metric perturbation at fixed $q$ is $q h_{ij}$, not the dimensionless matrix $h_{ij}$. On the real segment the positive-norm oscillator mode in that convention is

$$
\Phi_n=\sqrt{\frac{2H^2}{M_{\rm Pl}^2n\lambda_n}}\,f_n^*,\qquad
i\omega(\Phi_n,\Phi_n^*)=i\frac{M_{\rm Pl}^2\bar q}{4}(\Phi_n'\Phi_n^*-\Phi_n^{*\prime}\Phi_n)=1.
$$

Thus $P_n=\hbar|\Phi_n(\vartheta_f)|^2$. The ket's regular classical solution $K_n$ uses the **conjugate** of this oscillator mode. The Dirichlet image in $G_n$ is required for a preparation functional but not for the unconstrained Wightman sum.

For `Drafts/Gravitational sewing and relational time/regional-gaussian-preparation.md` the analogous operation is to retain the residual coordinate until its coupling to the prepared fields is known. If a nondegenerate block $z^I$ has Hessian $A_{IJ}$ and coupling $z^I B_{I,ab}h_a h_b/2$, eliminating it gives $-(B_{I,ab}h_a h_b)(A^{-1})^{IJ}(B_{J,cd}h_c h_d)/8$. Here the two successive blocks are the mixed-boundary $Q$ Hessian and $S_0''$. A true zero mode of the regional Hessian cannot be treated this way: its projected source must vanish or be paired with retained data. The $L=1$ block above supplies a concrete test for accidentally deleting the non-null partner. No spatial interface, ghost pairing or new surface charge is constructed on this closed slice.

For `relational-time-model.md`, the real-line lapse average corresponds to imposing the common constraint, not reading a clock. The WKB flow $x\partial_{q_f}$ selects an orientation; the same volume lies on two branches. The fixed-$q_f$ Born prescription (90) is an additional choice, not a derived positive physical inner product. The vanishing time-odd correlation in the real state tests that distinction even where the single-branch field distribution is accurate. A relational propagator would further require a clock measurement, branch prescription and physical pairing through the turning point. The paper's tree identities do not supply these, the full angular trispectrum, or the one-loop measure and ghost contributions.
