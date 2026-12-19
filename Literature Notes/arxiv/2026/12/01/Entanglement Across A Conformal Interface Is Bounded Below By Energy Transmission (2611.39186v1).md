---
paper id: 2611.39186v1
title: "Entanglement Across A Conformal Interface Is Bounded Below By Energy Transmission"
authors:
  - "Elisa Gramaglia"
  - "Andreas Karch"
  - "Hirosi Ooguri"
  - "Mianqi Wang"
publication date: 2026-11-29T00:43
abstract: |-
  For an interface between compact unitary two-dimensional CFTs, the authors derive the lower bound on the effective entanglement central charge from energy transmission. The proof evaluates a mixed entropy derivative for the symmetric interval and uses strong subadditivity, with an assumption on the removal of endpoint regulators.
comments: "15 PDF pages, including supplemental material"
url: https://arxiv.org/abs/2611.39186v1
summary: "Gives a stress-transmission test for proposed two-dimensional interface sewing states."
tags: []
---

# Stress transmission fixes the initial slope; strong subadditivity bounds the final slope

For a conformal interface at $x=0$ in a compact unitary 2D CFT, the result is $c_{LR}\le c_{\rm eff}\le\min(c_L,c_R)$; the upper bound is earlier work. For the new lower bound the precise hypothesis includes Supplemental Assumption (A): remove the endpoint walls in the mixed endpoint derivative, with both parts of that derivative tending to the infinite-cylinder answers. A discrete defect spectrum with a gap above the selected vacuum sector and nonzero vacuum overlap of the outer data motivate this step, but are not themselves a uniform derivative estimate. This matters for sewing: the mixed entropy response is calibrated by a cross-interface stress two-point function, not by assuming a Hilbert-space tensor factorization at the interface.

## Folding and the four null-shifted intervals

Holomorphic normalization is $\langle T_L(z)T_R(z')\rangle_I=c_{LR}/[2(z-z')^4]$, and the same-side vacuum coefficient is $c_\alpha/2$. Use a common proper endpoint cutoff $\epsilon$ and endpoints $-a,b$, with $a=\ell e^{-u}$, $b=\ell e^u$. Folding the right theory onto the left gives a correlator of twists acting on different tensor factors; the inversion at radius $\ell$ exchanges their distances without exchanging their labels. The scale and endpoint pieces then give Eq. (2):

$$
S(a,b)=\frac{c_L}{6}\log\frac{2a}{\epsilon}+\frac{c_R}{6}\log\frac{2b}{\epsilon}+F(u),\qquad
X=\log\frac{(a+b)^2}{4ab}=\log\cosh^2u,\quad \Phi(X)=F(u)-F(0).
$$

$F$ is even; the symmetric expansion uses regularity at the coincident *folded* insertions, not a physical left–right coincidence. In Lorentzian $(x,t)$ move endpoints to $(-a+p/2,p/2)$ and $(b-q/2,q/2)$ along inward future null rays. The cross-ratio becomes $(a+b-p)(a+b-q)/[(2a-p)(2b-q)]$. For $b>a$, $0\le q\le b-a$, admissible small $p\ge0$, the four $X$ values are $X,X+Y,X-Z,X+Y-Z$, with $Y\ge0$ and $0\le Z\le X$. On the common Cauchy curve (null segments understood as limits), SSA for the two singly shifted intervals cancels the cutoff terms, because each endpoint occurs once on either side. It asserts $\Phi(X+Y)-\Phi(X)\ge\Phi(X-Z+Y)-\Phi(X-Z)$, i.e. convexity. Taking $W\to\infty$ at fixed asymmetry **before** $|u|\to\infty$, the outer asymptotic $F(u)=c_{\rm eff}|u|/3+o(|u|)$ gives $\Phi'(\infty)=c_{\rm eff}/6$. Since $X=u^2+O(u^4)$, it remains to get $F''(0)=c_{LR}/3$.

## Symmetric-interval modular Hessian (Eqs. 9–16, Suppl. A–C)

At $a=b=\ell$, $w=\log[(z+\ell)/(\ell-z)]=s+i\tau$ sends the interface to $s=0$ and the banks of the cut to $\tau=0,2\pi$. Walls $s=\pm W$ give $\epsilon=\ell/\sinh W$ in the paper's scheme. The reference state is $\rho_0=e^{-2\pi H}/Z$; $K_0=-\log\rho_0=2\pi\int_{-\ell}^\ell dx\,[(\ell^2-x^2)/(2\ell)]T_{00}+\mathrm{const}$, with $T_{00}=-(T+\bar T)/(2\pi)$. Let $\rho_a,\rho_b,\rho_{ab}$ denote derivatives of the normalized cut state. The resolvent derivative is $K_b=-\int_0^\infty dr\,R_r\rho_bR_r$ with $R_r=(\rho_0+r\mathbf 1)^{-1}$. Since $\int_0^\infty\lambda/(\lambda+r)^2\,dr=1$ on the support, $\operatorname{Tr}(\rho K_a)=-\partial_a\operatorname{Tr}\rho=0$. Consequently

$$
\partial_a\partial_b S=C_{ab}-g_{\rm BKM}(\rho_a,\rho_b),\quad
C_{ab}=\operatorname{Tr}(\rho_{ab}K_0),\quad
 g_{\rm BKM}=\int_0^\infty dr\,\operatorname{Tr}(\rho_a R_r\rho_b R_r).
$$

This is not a classical variance of endpoint charges: it keeps noncommuting effects. The endpoint translations have support of their gradients on disjoint bands, left $s_1<0$ and right $s_2>0$. The stress insertions for each side are $V_\alpha=(2\pi\ell)^{-1}\int ds\,\xi_\alpha'(s)\int_0^{2\pi}d\tau\,[(1+\cosh w)T_\alpha+(1+\cosh\bar w)\bar T_\alpha]$, with $\int\xi_\alpha'=1$. The factors follow from $dw/dz=(1+\cosh w)/\ell$; the Schwarzian and 1-point pieces cancel in normalized variations. For example $\rho_a$ inserts $-V_L$ between the fractional powers $\rho_0^{1-\tau/(2\pi)}$ and $\rho_0^{\tau/(2\pi)}$ with centered stress tensors.

**BKM.** The resolvent integral for eigenvalues $p_i=e^{-2\pi E_i}/Z$ gives $(\log p_i-\log p_j)/(p_i-p_j)$, limit $1/p_i$ at coincidence. Write $\omega=E_i-E_j$; the two Euclidean intervals turn the kernel into $\sqrt{p_i p_j}\pi\omega e^{-\omega(\tau_1-\tau_2)}/\sinh\pi\omega$. At infinite $W$, the paper uses the connected same-chirality cross correlator $G(w)=c_{LR}/[2(2\sinh(w/2))^4]$. For $d=s_2-s_1>0$, Fourier transform of $G(-t-d+i\pi)=c_{LR}\operatorname{sech}^4[(t+d)/2]/32$ with $dt/(2\pi)$ and $e^{i\omega t}$ is $e^{-i\omega d}c_{LR}\omega(1+\omega^2)/[24\sinh(\pi\omega)]$ (Beta integral). Integrating the two $\tau$ weights gives factors $P(s_1,\omega)P(s_2,-\omega)$ where $P(s,\omega)=1+\omega^2+\omega^2\cosh s+i\omega\sinh s$; after cancellation the rational denominator is $1+\omega^2$ (S12). Its polynomial part Fourier-transforms into contact terms, which vanish with separated bands. Close below; at $\omega=-i$ the two numerators are $-e^{-s_1}$ and $-e^{s_2}$, canceling $e^{-d}$. The residue times the clockwise contour gives $\pi$, leaving $g_{\rm BKM}=c_{LR}/(12\ell^2)$ as both normalized profiles integrate to one.

**Modular energy.** $\operatorname{Tr}\rho_{ab}=0$ drops constants in $K_0$. The integrated connected Ward three-point function on the cylinder gives $(4+w_{12}\partial_{w_{12}})G(w_{12})$ (S15–16); equivalently $-2\pi\partial_\beta[c_{LR}(\pi/\beta)^4/(2\sinh^4(\pi w_{12}/\beta))]_{\beta=2\pi}$. The integral in $x=e^{\sigma}$ reduces to the double-pole rational kernel $x/[(x-e^{w_1})^2(x-e^{w_2})^2]$ times constants; the logarithm difference on the interior time strip is $w_{12}$. For $\Re w_{12}<0$, $G=(c_{LR}/12)\sum_{m\ge2}m(m^2-1)e^{m w_{12}}$. The response includes at most one factor of $\tau_1-\tau_2$; the other time integral pairs a mode $|m|\ge2$ with only $0,\pm1$ from the endpoint profile, and is zero. This is why $C_{ab}=0$ rather than an entropy first-law contribution of the same order. Now $\partial_a u=-1/(2a),\ \partial_b u=1/(2b)$, so $\partial_a\partial_b S=-F''(0)/(4\ell^2)=-c_{LR}/(12\ell^2)$. The two limiting slopes give the bound. Saturation means $\Phi$ is linear (trivial interface, factorized interface and partially transmitting product constructions give checks); it is not a general classification.

## Breaking geometric modular flow and extracting interface data (Suppl. D–E)

At asymmetry the would-be geometric vector has normal component $\xi^x(t,0)=2\pi t(b-a)/(a+b)$. The displacement $D=T_L+\bar T_L-T_R-\bar T_R=2(T_L-T_R)$ follows by continuity of the tangential energy flux; the modular-energy balance has leakage $-\xi^xD/(2\pi)$. Thus $\langle D(t)D(0)\rangle=2(c_L+c_R-2c_{LR})/t^4$ in these conventions. The cylinder interface moves by $u(1-\cos\tau)+O(u^3)$ from its cut position; its varying Hamiltonian must be time-ordered. Resolvent variation at first order produces a factor $1/(1+\omega^2)$ multiplying $u\delta D_{ij}$. Transforming with $e^{-|\varsigma|}/2$, using $t=R\tanh(\varsigma/2)$ and displacement dimension two, gives the additive modular correction $(b-a)/[2(a+b)^2]\int_{-R}^R dt\,(R-|t|)^2D(t)$ with $R=(a+b)/2$, up to a constant and $O((b-a)^2)$. This is an operator integrated over the interface worldline, not a local cut integral. To import it into CPS notation, use the sign of the right-minus-left energy density, $D/(2\pi)$, for the balance of the deformation generator; geometric flow works only if it preserves the interface or the displacement vanishes.

In replicas the two twist dimensions are $\Delta_\alpha=c_\alpha(n-1/n)/12$. At large $X$ the boundary twist has lowest boundary dimension $\hat\Delta_*$: $e^{(1-n)F_n}\sim B_*^LB_*^R e^{-X\hat\Delta_*}$ and $c_{\rm eff}=6\partial_n\hat\Delta_*|_1$. Near $X=0$ the folded bulk OPE begins at scalar dimensions $\Delta_L+\Delta_R+2m$. With products of OPE and one-point coefficients $\lambda_m$, the $m=0$ piece fixes $F(0)=\log g$, and $c_{LR}=c_Lc_R/(c_L+c_R)-6\partial_n\lambda_1|_1$. The remaining entropy above $c_{LR}X/6$ is a sum $\sum_{m\ge2}[-\partial_n\lambda_m|_1]k_m(1-e^{-X})$, $k_h(\eta)=\eta^h{}_2F_1(h,h;2h;\eta)$. SSA bounds the **sum**, not each coefficient independently; compute it before the large-$X$ limit. The other channel gives Eq. (S45) by applying $\partial_X+(1-e^{-X})\partial_X^2$ to the BOPE, where it acts with eigenvalue $h(h-1)$; take the symmetric limit only after summing. These extra expansions assume termwise replica differentiation. They are useful for testing interface models without equating energy and entanglement transmission by fiat.

**Verified:** Reconstructed SSA with canceling endpoint terms, the resolvent Hessian, the residue after removing contacts, the time-mode selection and the geometric-flow leakage condition. Mathematica checked the mixed $X$ derivative $-1/(2\ell^2)$, log divided difference, Gamma reduction and pole numerator, thermal-period derivative, rational partial fractions and Fourier-mode generating series, and the Jacobian for the leading displacement kernel. **Assumptions:** separated bands, $\ell>0$, vacuum interface in compact unitary 2D CFT, specified wall-limit hypothesis. **Not verified:** uniform control of the wall limit in the mixed derivative, or termwise replica differentiation for general defect spectra. The entropy test constrains a candidate quantum interface state; it does not construct a gravitational sewing map.
