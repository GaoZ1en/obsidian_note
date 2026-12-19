---
paper id: 2612.21193v1
title: Rotating horizon thermodynamics with shear work
authors:
  - Thiago Campos
publication date: 2026-12-13T21:53:10Z
abstract: |-
  We extend horizon thermodynamics to rotating Kerr--Schild horizons on maximally symmetric backgrounds with an arbitrary radial mass function. Within the covariant phase space formalism, we derive the generalized Misner--Sharp mass $U=r_h/2$ on the horizon. The quasi-local first law $dU=T\,dS-P\,dV+X\,dY$ includes the shear work $X\,dY$ from a variation in horizon eccentricity $Y$. For Kerr--AdS, the thermodynamic-geometric volume mismatch in the standard first law and its failure in Hawking's rotating frame at infinity play analogous roles in capturing the horizon's oblate deformation.
comments: ""
url: https://arxiv.org/abs/2612.21193v1
summary: "A fixed-reference Kerr–Schild surface charge gives a horizon energy after a second background addition; the exact eccentricity work law and the nonclosed variation for a varying horizon generator can be compared on the same Kerr family."
tags: []
---

# Which variation gives the energy of a rotating horizon?

On a stationary horizon the coefficient of $M'(r_h)$ in the charge of $t+\Omega\varphi$ vanishes. The same derivative enters the surface gravity, hence the pressure and the work required to change the shape of the horizon at fixed area. Campos obtains

$$
 U=\mathcal H_{t+\Omega\varphi}(r_h)-P_\Lambda V=\frac{r_h}{2},\qquad
 dU=T\,dS-P\,dV+X\,dY.
$$

Here $\mathcal H$ is already a **regularized** surface charge. The first equality is a choice of generalized Misner–Sharp mass. The differential in the second equality varies the surface, its generator and, in general, the reference geometry. Even for vacuum Kerr it differs from the Iyer–Wald variation with the generator held fixed at the background value.

References are to the [v1 PDF](https://arxiv.org/pdf/2612.21193v1), with PDF and printed pagination coinciding (title page counted as p. 1). The [v1 HTML](https://arxiv.org/html/2612.21193v1) numbers the subsections numerically and the appendix equations consecutively. Units are $G_N=c=1$, signature $(-,+,+,+)$.

## The primitive on the Kerr–Schild family

[§§I–II.A](https://arxiv.org/html/2612.21193v1#S2.SS1), pp. 1–2, (1)–(7). Fix $\bar g$, the cut $\mathcal S$ and $\xi$. For the Einstein–Hilbert sector take

$$
 L=\frac{R-2\Lambda}{16\pi}\epsilon,\qquad
 \Theta_{\nu\alpha\beta}(h)=\frac{\epsilon_{\mu\nu\alpha\beta}}{16\pi}
 (\nabla_\sigma h^{\sigma\mu}-\nabla^\mu h),\qquad
 (Q_\xi)_{\alpha\beta}=-\frac{\epsilon_{\alpha\beta\mu\nu}}{16\pi}\nabla^\mu\xi^\nu,
$$

where $h_{\mu\nu}=\delta g_{\mu\nu}$, $h=g^{\mu\nu}h_{\mu\nu}$ and $h^{\mu\nu}=-\delta g^{\mu\nu}$. Equation (2) asks for $-\iota_\xi\Theta=\delta\mathcal B_\xi$ locally, stronger than closedness of the integrated charge variation. The input from [Jaraba, Campos and Baldiotti, 2608.16534v1, §III, (18)–(30)](https://arxiv.org/html/2608.16534v1#S3) can be seen directly. Write

$$
 g_{\mu\nu}=\bar g_{\mu\nu}+fk_\mu k_\nu,\qquad
 g^{\mu\nu}=\bar g^{\mu\nu}-fk^\mu k^\nu,\qquad
 k^2=0,\qquad k^\sigma\bar\nabla_\sigma k^\mu=\alpha k^\mu.
$$

Both metrics raise $k_\mu$ to the same vector. The determinant lemma gives $\epsilon=\bar\epsilon$, so $h=0$ and $h^{\sigma\mu}=\delta(fk^\sigma k^\mu)$. For $C^\mu{}_{\sigma\lambda}=\Gamma^\mu{}_{\sigma\lambda}-\bar\Gamma^\mu{}_{\sigma\lambda}$,

$$
 C^\sigma{}_{\sigma\lambda}=0,\qquad
 C^\mu{}_{\sigma\lambda}k^\sigma=\frac12 k^\rho\bar\nabla_\rho(fk^\mu k_\lambda).
$$

Thus $C^\mu{}_{\sigma\lambda}h^{\sigma\lambda}=f^2 k^\mu(k^\rho\bar\nabla_\rho k^\lambda)\delta k_\lambda=0$ by $k^\lambda\delta k_\lambda=0$. Also $C^\mu{}_{\sigma\lambda}k^\sigma k^\lambda=0$. Consequently

$$
 \nabla_\sigma h^{\sigma\mu}
 =\delta\bar\nabla_\sigma(fk^\sigma k^\mu)
 =\delta(\nabla_\sigma\bar g^{\sigma\mu}),\qquad
 (\mathcal B_\xi)_{\alpha\beta}
 =-\frac{\epsilon_{\alpha\beta\mu\nu}}{16\pi}\xi^\nu\nabla_\sigma\bar g^{\sigma\mu}.
$$

This step uses no equation for $M(r)$. A field-independent two-form on this family remains arbitrary. With the choice (4), (5) is

$$
 \Delta_{\bar g}\mathcal H_\xi[g]=\int_{\mathcal S}(Q_\xi+\mathcal B_\xi)
 =-\frac{1}{8\pi}\int_{\mathcal S}
 (\nabla^\alpha\xi^\beta+\xi^\beta\nabla_\sigma\bar g^{\sigma\alpha})\,dS_{\alpha\beta},
 \quad dS_{\alpha\beta}=\tfrac12\epsilon_{\alpha\beta\theta\phi}\,d\theta\,d\phi.
$$

At $g=\bar g$ the second term vanishes but the Komar term need not. In particular the symbol $\Delta_{\bar g}$ does not denote subtraction of the entire value at $g=\bar g$. With the specified identification of background cuts, (6)–(7) prescribe

$$
 \mathcal H_\xi[g]=\Delta_{\bar g}\mathcal H_\xi[g]+\Delta_{\mathrm{Mink}}\mathcal H_\xi[\bar g].
$$

## The oblate cut integral

[§II.B](https://arxiv.org/html/2612.21193v1#S2.SS2), pp. 2–3, (8)–(16). Put $b=1-\Lambda r^2/3$, $B=r^2+a^2$, $u=\cos\theta$, $\rho^2=r^2+a^2u^2$, $\Delta_\theta=1+\Lambda a^2u^2/3$, $\Xi=1+\Lambda a^2/3>0$. In Gibbons coordinates

$$\begin{aligned}
 d\bar s^2&=-\frac{b\Delta_\theta}{\Xi}dt^2+\frac{\rho^2}{Bb}dr^2
 +\frac{\rho^2}{\Delta_\theta}d\theta^2+\frac{B\sin^2\theta}{\Xi}d\phi^2,\\
 k_\mu dx^\mu&=\frac{\Delta_\theta}{\Xi}dt+\frac{\rho^2}{Bb}dr-\frac{a\sin^2\theta}{\Xi}d\phi,
 & f&=\frac{2rM(r)}{\rho^2}.
\end{aligned}$$

Here $k^\mu=(-1/b,1,0,-a/B)$ is affinely geodesic and $\sqrt{-g}=\rho^2\sin\theta/\Xi$. The Gürses–Gürsey ansatz gives $g^{rr}=\Delta/\rho^2$ with $\Delta=Bb-2rM(r)$. At a positive root $r_h$,

$$
 2r_h M_h=B_h b_h,\qquad
 g^{\mu r}\partial_\mu\big|_h=\frac{B_h}{\rho_h^2}(t+\Omega\varphi),\qquad
 t=\partial_t,\quad \varphi=\partial_\phi,\quad \Omega=\frac{a b_h}{B_h}.
$$

For the following independent reduction of (5), keep $\Omega$ constant when differentiating in $r$. Set $W=k\cdot\xi=(\Delta_\theta-a\Omega\sin^2\theta)/\Xi$. Since $\xi^\flat=\bar g(\xi,\cdot)+fWk$ and $2\nabla_\mu\xi_\nu=(d\xi^\flat)_{\mu\nu}$, the inverse metric gives

$$\begin{aligned}
 2\rho^2\nabla^t\xi^r
 &=-\rho^2\sum_{i=t,\phi}(g^{ti}g^{rr}-g^{tr}g^{ri})\partial_r\xi_i\\
 &=-B b'+BW\partial_r f+\frac{2ra f\sin^2\theta}{\Xi}(\Omega+a\Lambda/3),\\
 \nabla_\sigma\bar g^{\sigma r}
 &=\frac{\partial_r(\rho^2 f)}{\rho^2}=\frac{2(M+rM')}{\rho^2}.
\end{aligned}$$

With $\epsilon_{tr\theta\phi}>0$ and $\mathcal J=-\mathcal H_\varphi$, the integral is

$$
 \Delta_{\bar g}\mathcal H_\xi[g]
 =\frac1{8\Xi}\int_{-1}^1 du\,\left[2(M+rM')-2\rho^2\nabla^t\xi^r\right].
$$

The $M$-independent part is $Bb'/(4\Xi)=-\Lambda rB/(6\Xi)$. The coefficient of $M'$ inside the brackets is

$$
 2r\left(1-\frac{BW}{\rho^2}\right)
 =\frac{2ra(B\Omega-ab)}{\Xi}\frac{1-u^2}{\rho^2},\qquad
 \int_{-1}^1\frac{1-u^2}{\rho^2}\,du
 =\frac{2}{a^2}\left[\frac{B}{ar}\arctan\frac ar-1\right].
$$

For the coefficient of $M$, integrate the middle term by parts:

$$\begin{aligned}
 &\int_{-1}^1du\left[2+2BW\partial_u\frac{u}{\rho^2}
 -\frac{4r^2a(\Omega+a\Lambda/3)(1-u^2)}{\Xi\rho^2}\right]\\
 &=8-\frac{4a(\Omega+a\Lambda/3)}{\Xi}\int_{-1}^1du\,\frac{Bu^2+r^2(1-u^2)}{\rho^2}
 =\frac{8(1-a\Omega)}{\Xi}.
\end{aligned}$$

The background term (15) cancels the first, $M$-independent contribution. One can compute it without the rotating metric. In static spherical background coordinates $(t,R,\Theta,\phi)$ use the flat Kerr–Schild chart of Appendix B, $d\bar t=dt+\Lambda R^2 dR/(3-\Lambda R^2)$, $k^{\bar g}=d\bar t+dR$, $f_{\bar g}=\Lambda R^2/3$. For $t=\partial_{\bar t}$ the spherical two-form has angular part $\Lambda R^3\sin\Theta\,d\Theta\wedge d\phi/(24\pi)$ by (5); any $d\bar t\wedge dR$ part pulls back to zero at fixed $t$. The axial Komar term vanishes on the static slice and the axial $\mathcal B$ pulls back to zero since $\varphi$ is tangent to the cut. The corresponding ellipsoid has $R\sin\Theta=\sqrt{B/\Xi}\sin\theta$, $R\cos\Theta=r\cos\theta$. The angular form is $\Lambda/(24\pi)$ times the contraction of the Euclidean volume form with $R\partial_R$, whose divergence is three. Thus

$$
 \Delta_{\mathrm{Mink}}\mathcal H_\xi[\bar g]
 =\frac{\Lambda}{8\pi}\frac{4\pi rB}{3\Xi}=\frac{\Lambda rB}{6\Xi}.
$$

This derivation uses the common static patch; the algebraic formulas continue wherever the chosen charts and cuts are regular. Combining the terms yields (13):

$$
 \mathcal H_\xi(r)=\mathcal E_{\mathrm{GG}}-\Omega\mathcal J_{\mathrm{GG}}
 =\frac{1-a\Omega}{\Xi^2}M(r)
 +\frac{B\Omega-ab}{2a^2\Xi^2}\left[B\arctan\frac ar-ar\right]M'(r).
$$

At $r_h$, $B_h\Omega-ab_h=0$ **before** angular integration and $1-a\Omega=r_h^2\Xi/B_h$. Hence

$$
 \mathcal H_\xi(r_h)=\frac{r_h b_h}{2\Xi},\qquad
 U:=\mathcal H_\xi(r_h)+\Delta_{\mathrm{Mink}}\mathcal H_\xi[\bar g](r_h)
 =\frac{r_h}{2\Xi}\left(b_h+\frac{\Lambda B_h}{3}\right)=\frac{r_h}{2}.
$$

The background charge enters twice relative to (5): once to regularize, once to assign the background its own mass. The second choice is motivated by the spherical result, not fixed by (2).

### The two limits in the appendices

[Appendix A](https://arxiv.org/html/2612.21193v1#A1), pp. 6–7, (A1)–(A6), HTML (45)–(50). For $\Lambda=0$, $b=\Delta_\theta=\Xi=1$ and $k=dt+\rho^2dr/B-a\sin^2\theta\,d\phi$. The integral reduces to $(1-a\Omega)M+(B\Omega-a)[B\arctan(a/r)-ar]M'/(2a^2)$. There is no reference term. At $\Omega=a/B_h$, $M_h=B_h/(2r_h)$, it gives $r_h/2$ even for nonconstant $M$.

[Appendix B](https://arxiv.org/html/2612.21193v1#A2), p. 7, (B1)–(B11), HTML (51)–(61). At $a=0$ use $k=dt+dr/b$ and arbitrary $f(r)$. The two contributions to (5) now give

$$
 \Delta_{\bar g}\mathcal H_t[g]
 =\frac{r^2}{4}\left[b'-f'+\frac{(r^2f)'}{r^2}\right]
 =\frac{rf}{2}-\frac{\Lambda r^3}{6},\qquad
 \mathcal H_t=\frac{rf}{2}.
$$

But $g^{rr}=b-f$, so $M_{\rm MS}[g]=r(1-g^{rr})/2=\mathcal H_t+\Lambda r^3/6$. In particular $f_h=b_h$ gives $M_{\rm MS}[g]_h=r_h/2$. This check uses the areal radius; on the rotating cut the areal radius is $\sqrt{B_h/\Xi}$, not $r_h$.

## Pressure, eccentricity and the constrained volume

[§III.A](https://arxiv.org/html/2612.21193v1#S3.SS1), pp. 3–4, (17)–(32). In the remaining thermodynamic formulas write $r=r_h$. The horizon identity $\nabla_\mu(\xi^2)=-2\kappa\xi_\mu$ and $W_h=\rho_h^2/B_h$ give $\xi_r|_h=\rho_h^2/B_h$ and $\partial_r\xi^2|_h=-\rho_h^2\Delta'_h/B_h^2$ at fixed $\Omega$. Thus

$$
 T=\frac{\Delta'_h}{4\pi B},\qquad S=\frac{A}{4}=\frac{\pi B}{\Xi},\qquad
 V=\frac{4\pi rB}{3\Xi}=\frac{4rS}{3}.
$$

$T$ is signed, in particular negative for a cosmological root with $\Delta'_h<0$. $V$ is the Euclidean volume of the **background coordinate ellipsoid**, not the proper volume of a spacelike black-hole interior. With semiaxes $\sqrt{B/\Xi}$ and $r$, the second and first eccentricities are

$$
 Y=\frac ar\sqrt{\frac b\Xi},\qquad
 \widetilde Y=\frac{Y}{\sqrt{1+Y^2}},\qquad
 S=\pi r^2(1+Y^2).
$$

Take $a\ge0$, $b>0$ and $\Xi>0$; the restriction $b>0$ excludes the pure de Sitter root $b=0$. Scaling the lengths at fixed $Y$ in (17) gives $U=2TS-3PV$. With $U$ and $T$ specified this fixes

$$
 P=\frac{\Delta'_h-r\Xi}{8\pi r B}
 =P_\Lambda-\frac{a^2 b}{8\pi r^2 B}-\frac{M'_h}{4\pi B},\qquad
 P_\Lambda=-\frac{\Lambda}{8\pi},
$$

where $\Delta'_h=2rb+Bb'-Bb/r-2rM'_h$. Already for constant $M$ the pressure need not be a matter stress. At $a=0$ the last term is the additional radial stress if Einstein's equation is imposed with $\Lambda$ on the geometric side.

To recover the work coefficient, use

$$
 \frac{dr}{r}=\frac{dS}{2S}-\frac{Y\,dY}{1+Y^2},\qquad
 dU+P\,dV=\left(\frac12+\frac43 PS\right)dr+\frac43 Pr\,dS.
$$

The coefficient of $dS$ is $r(1+8PS)/(4S)=T$; the remaining coefficient is

$$
 X=-\frac{YH}{1+Y^2}=-\frac{Yr^2(\Delta'_h+2r\Xi)}{6B},\qquad
 H=U+PV=\frac{\Delta'_h+2r\Xi}{6\Xi}=2TS-2PV.
$$

There is no $d\Delta'_h$ in $dU$: changes in the first radial jet at fixed shape and area change $T,P,X$ without changing $U$. Since $V=V(S,Y)$ one cannot extract $P$ by varying $V$ independently at fixed $(S,Y)$. Instead

$$
 H(S,P,Y)=\sqrt{\frac{S}{\pi(1+Y^2)}}\left(\frac12+\frac43 PS\right),\qquad
 dH=T\,dS+V\,dP+X\,dY.
$$

For (27), use $(r,Y)$ in the first two rows of the minor at fixed $\Lambda$:

$$
 \frac{\partial(S,Y,P)}{\partial(r,a,\Delta'_h)}
 =2\pi r(1+Y^2)\,\frac{\sqrt b}{r\Xi^{3/2}}\,\frac{1}{8\pi r B}
 =\frac{\sqrt b}{4r^3\Xi^{5/2}}.
$$

This is a rank statement for unrestricted horizon data: $M_h$ is fixed by the root, $M'_h$ is still adjustable. It need not hold on a prescribed solution family with an equation of state for the matter. In particular at fixed $\Lambda$ vacuum Kerr–AdS has only two continuous parameters. The single-valued expression for $H$ follows from the explicit elimination of $r$, not from local rank alone.

## Changing the frame at infinity

[§III.B](https://arxiv.org/html/2612.21193v1#S3.SS2), pp. 4–5, (33)–(43). Set $M=m=Bb/(2r)$, $\nu=l^{-2}=-\Lambda/3>0$, $\Xi=1-a^2\nu$, $b=1+r^2\nu$. In the nonrotating frame

$$
 M_U=\frac m{\Xi^2},\quad J=aM_U,\quad \Omega=\frac{ab}{B},\quad
 P_\Lambda=\frac{3\nu}{8\pi},\quad V_U=V+\frac{4\pi}{3}a^2M_U.
$$

An independent check of the volume uses $dM_U-\Omega\,dJ=(r^2\Xi/B)dM_U-\Omega M_U\,da$. The $dr$ coefficient is $r\Delta'_h/(2B\Xi)=T\partial_r S$ and the $da$ coefficient is $a b\Delta'_h/(2B\Xi^2)=T\partial_aS$. Subtracting $T\partial_\nu S$ from the $d\nu$ coefficient gives

$$
 \frac{rB}{2\Xi}+\frac{ra^2 b}{\Xi^2}-\frac{a^2\Delta'_h}{4\Xi^2}
 =\frac{rB}{2\Xi}+\frac{a^2M_U}{2}=\frac{3}{8\pi}V_U.
$$

Thus $dM_U=T\,dS+\Omega\,dJ+V_U\,dP_\Lambda$. Hawking's rotating frame uses $\Omega_H=\Omega-a\nu=a\Xi/B$ and $M_H=M_U-a\nu J=m/\Xi$. Its additional term follows by differentiating the change of generator:

$$\begin{aligned}
 dM_H-T\,dS-\Omega_H\,dJ-V\,dP_\Lambda
 &=(V_U-V)dP_\Lambda-J\,d(a\nu)\\
 &=\frac{a^2M_U}{2}d\nu-aM_U(\nu\,da+a\,d\nu)
 =\frac{M_H}{2\Xi}d\Xi.
\end{aligned}$$

Both frames give $M_H-\Omega_H J=M_U-\Omega J=U+P_\Lambda V$. The resulting identity of one-forms is

$$\begin{aligned}
 -P_{\rm rot}\,dV+X\,dY
 &=-J\,d\Omega_H+\frac{M_H}{2\Xi}d\Xi\\
 &=-J\,d\Omega+(V_U-V)dP_\Lambda,
 &P_{\rm rot}&=P-P_\Lambda=-\frac{a^2b}{8\pi r^2B}.
\end{aligned}$$

Only the sums agree. At fixed $\Lambda$ the volume correction vanishes while the rotating-frame term generally does not. For variable $\Lambda$, subtracting $P_\Lambda V_U$ instead of $P_\Lambda V$ would shift $U$ by $-P_\Lambda(V_U-V)$; (41) is not the ordinary Legendre transform of $M_U$ in both conjugate pairs.

## Shape of the horizon cut

[§§III.C–IV](https://arxiv.org/html/2612.21193v1#S3.SS3), p. 5, (44). At $dt=dr=0$, the term $f_h k_\phi^2$ adds to $\bar g_{\phi\phi}$, giving

$$
 q_{\theta\theta}=\frac{\rho_h^2}{\Delta_\theta},\qquad
 q_{\phi\phi}=\frac{B^2\Delta_\theta\sin^2\theta}{\Xi^2\rho_h^2},\qquad
 \sqrt q=\frac S\pi\sin\theta.
$$

Put $\sigma=-\Lambda S/(3\pi)$, so $1+\sigma=b/\Xi>0$. Substituting $a^2=r^2Y^2/(1+\sigma)$,

$$\begin{aligned}
 q_{\theta\theta}&=\frac S\pi\frac{1+\sigma+Y^2\cos^2\theta}{1+\sigma+Y^2(1+\sigma\sin^2\theta)},\\
 (\partial_Y q_{\theta\theta})_{S,\Lambda}
 &=-\frac{2S}{\pi}\frac{Y(1+\sigma)^2\sin^2\theta}{[1+\sigma+Y^2(1+\sigma\sin^2\theta)]^2},\\
 \partial_Y\log q_{\phi\phi}&=-\partial_Y\log q_{\theta\theta}.
\end{aligned}$$

With the angular labels held fixed the strain is pointwise traceless. For $Y>0$ away from the poles meridians contract and axial orbits expand as $Y$ increases. The strict inequalities after (44) require $Y>0$: at $Y=0$ both first derivatives and $X$ vanish. The equatorial orbit has length $2\pi\sqrt{(S/\pi)(1+Y^2)}$, so even at fixed area the change is visible in intrinsic orbit lengths. The Euclidean ellipsoid used for $V$ instead has equatorial circumference $2\pi\sqrt{S/\pi}$.

At fixed $(S,P,\Lambda)$, $\delta H=X\delta Y$ on the unrestricted family. Holding $P$ fixed can require changing $M'_h$. The metric still depends on $\Lambda$ at fixed $(S,Y)$, so the thermodynamic coordinates do not reconstruct all intrinsic metrics in the enlarged family. This shear compares equilibrium cuts. The optical shear is the trace-free part of $\tfrac12\mathcal L_\xi q_{AB}$ and vanishes on each Killing horizon. No dissipative flux, new propagating mode or local stress conjugate to every traceless $\delta q_{AB}$ is derived. The quantum statistical relation and higher-dimensional extension mentioned in §IV are open.

## Fixed generator, moving cut and the regional variational problem

In the conventions of `Drafts/Sewing-compatible gravitational energy/formalism.md`, §§1–3, 5, a finite timelike regulator would start off shell from

$$
 I_R=\int_R L+\int_{\mathcal B}\ell+I_J,\qquad
 \ell=\frac{K^{\rm out}}{8\pi}\epsilon_{\mathcal B}+\ell_{\rm ref},\qquad
 \delta L=E\cdot\delta g+d\Theta.
$$

The joint terms are those required by the chosen endpoint data. On a smooth wall, with the covariant induced metric as source,

$$\begin{aligned}
 (\Theta+\delta\ell)|_{\mathcal B}&=dc+\beta,\qquad
 \beta=\Pi^{ij}\delta\gamma_{ij},\qquad
 \Pi^{ij}=\frac{\sqrt{-\gamma}}{16\pi}(K\gamma^{ij}-K^{ij})+\Pi^{ij}_{\rm ref},\\
 \theta_\Sigma&=\int_\Sigma\Theta-\int_{\partial\Sigma}c,\qquad
 \Omega_\Sigma=\delta\theta_\Sigma,\qquad
 \Omega_{\Sigma_2}-\Omega_{\Sigma_1}=-\int_{\mathcal B}\delta\Pi^{ij}\wedge\delta\gamma_{ij}.
\end{aligned}$$

The last equality is on linearized solutions at fixed couplings with all intervening boundary pieces included. For example, in a fixed Gaussian collar with outward unit normal $n$ the Einstein–GHY variation leaves $-D_i h_n{}^i\,\epsilon_{\mathcal B}/(16\pi)$ beside the metric response, $h_n{}^i=\gamma^{ij}n^\mu h_{\mu j}$. This gives $c=-\iota_{h_n^\parallel}\epsilon_{\mathcal B}/(16\pi)$ before reference and joint contributions. Fixed $\gamma$ kills the source flux but generally forbids the change of shape.

On a timelike regulator write $\gamma=-N^2dt^2+q_{AB}(dx^A+N^A dt)(dx^B+N^B dt)$. At fixed $N,N^A$ the coefficient of $\delta q_{AB}$ in $\beta$ is the density $\Pi^{AB}+2N^{(A}\Pi^{B)t}+N^AN^B\Pi^{tt}$. Denote this coefficient by $p^{AB}$. For a diagonal cut metric with the area-preserving variation of (44), its work density would be

$$
 p^{AB}\delta q_{AB}=(p^{\theta\theta}q_{\theta\theta}-p^{\phi\phi}q_{\phi\phi})\,\partial_Y\log q_{\theta\theta}\,\delta Y.
$$

A purely isotropic response gives zero here. Identifying a wall work term with $X\,dY$ would require the actual response, including any lapse and shift variations, references and joints, and a controlled horizon limit or an independent null action. Neither the primitive $\mathcal B_\xi$ nor $X\,dY$ specifies that variational problem.

For fixed $\xi$ write $J_\xi=\Theta(\mathcal L_\xi g)-\iota_\xi L=dQ_\xi+\mathcal C_\xi$, where $\mathcal C_\xi$ is the Einstein constraint form. Varying before imposing the equations of motion gives

$$
 d(\delta Q_\xi-\iota_\xi\Theta)=\omega(h,\mathcal L_\xi g)-\delta\mathcal C_\xi-\iota_\xi(E\cdot h)+\frac{\delta\Lambda}{8\pi}\iota_\xi\epsilon,
$$

since $\delta_\Lambda L=-\epsilon\,\delta\Lambda/(8\pi)$. For a fixed embedding and boundary-preserving $\xi$ the on-shell identity at fixed $\Lambda$ reads

$$
 \Omega_\Sigma(h,\mathcal L_\xi g)
 =\int_{\partial\Sigma}\left[\delta Q_\xi-\iota_\xi\Theta(h)-\delta c(h,\mathcal L_\xi g)\right].
$$

At a Killing solution the left side vanishes: with outer-minus-inner orientation it is the **difference** of the two cut variations which vanishes. If the inner cut is a smooth bifurcation surface with fixed generator, $\xi=0$ there and the normal derivative gives $\kappa\,\delta A/(8\pi)$ from $\delta Q_\xi$, not $\delta(\kappa A/8\pi)$. The regular Kerr–Schild cut need not be that surface. For arbitrary $M(r)$ one cannot drop the Einstein constraint terms off shell; in a matter-supported family one must also include the matter potential and charges. Even in vacuum the $\delta\Lambda$ term survives on an extended solution family before boundary subtraction. On a constant-$t$ shell the pullback of $\iota_\xi\epsilon$ integrates to $4\pi[r(r^2+a^2)]_{r_1}^{r_2}/(3\Xi)$, since $\int_{-1}^1\rho^2du=2(r^2+a^2/3)$. This accounts for the geometric volume in a radial difference, not by itself for $V_U$ at infinity.

Two operations on the cut are especially easy to isolate here. For its embedding $F$ and $v=\delta F\circ F^{-1}$,

$$
 \delta\int_{\mathcal S_0}F^*\alpha_\xi
 =\int_{\mathcal S_0}F^*\big[(\delta\alpha)_\xi+\alpha_{\delta\xi}+\mathcal L_v\alpha_\xi\big]
$$

for a form linear in $\xi$. The first term must also vary any moving reference. Indeed $a$ occurs in the background components of (8); fixing the background tensor by going to a common Cartesian chart then moves the oblate surfaces. In the regional problem the pullback acts on the full action and corner data, $h\mapsto h+\mathcal L_v g$. The generator term in the total differential is $-\mathcal J\,d\Omega$; the fixed-parameter charge variation instead uses $\delta Q_\xi-Q_{\delta\xi}$. The background addition alone contributes $-P_\Lambda\,dV-V\,dP_\Lambda$ at the horizon.

A direct integrability test needs neither matter nor a variable coupling. Take $\Lambda=0$, $m=B/(2r)$, $J=am$, $\Omega=a/B$ on the subextremal Kerr family. Evaluating the fixed-generator variation at each solution gives

$$
 \alpha=dm-\Omega\,dJ=T\,dS,\qquad
 d\alpha=-d\Omega\wedge dJ=\frac{a(3r^2+a^2)}{2r^2B}\,dr\wedge da.
$$

By contrast $d(m-\Omega J)=\alpha-J\,d\Omega=dr/2$. Each constant coefficient $\Omega_0$ gives an exact $d(m-\Omega_0J)$; selecting $\Omega_0=\Omega(r,a)$ **after** variation does not give an exact one-form on this two-parameter family. This is precisely where the thermodynamic exactness of $U$ and the restricted integrability of (2) answer different questions. The calculation supplies a finite test for a proposed regional generator, not a Hamiltonian or a sewing law for a moving null boundary.
