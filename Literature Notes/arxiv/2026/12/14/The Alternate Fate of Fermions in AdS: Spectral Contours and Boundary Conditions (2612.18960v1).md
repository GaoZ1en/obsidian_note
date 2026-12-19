---
paper id: 2612.18960v1
title: "The Alternate Fate of Fermions in AdS: Spectral Contours and Boundary Conditions"
authors:
  - Biki Bishwakarma
  - Astha Kakkar
  - Swarnendu Sarkar
publication date: 2026-12-11T18:25:51Z
abstract: |-
  The authors study one-loop Dirac partition functions in Euclidean and thermal AdS with alternate boundary conditions. They implement the continuation from the standard to the alternate dimension by changing the contour of the Dirac spectral integral, compare with the two bulk propagators, and apply the results to the phase structure of Gross–Neveu models in AdS.
comments: "32 + 6 pages"
url: https://arxiv.org/abs/2612.18960v1
summary: "The mass-pole residue and a boundary-conditioned image integral give a check on the alternate AdS Dirac spectrum; differentiating the thermal determinant fixes a sign that matters for the AdS3 gap equation."
tags: []
---

# Which boundary condition does the spectral trace compute?

The eigenfunctions of $\not D$ on $\mathbb H^{d+1}$ contain no $M_f$. What distinguishes the two Green functions of $\not D+M_f$ if one uses the same continuum eigenfunctions? Bishwakarma, Kakkar and Sarkar change the contribution of the resolvent pole, keeping the poles of the spectral density fixed. For the thermal quotient this replaces $e^{-n\beta |M_f|}$ by $e^{n\beta |M_f|}$ **and reverses the sign of the mass derivative**. It does not reverse the sign of the Fermi oscillator logarithm. This last distinction affects the use of the result in §4.

References below are to the [v1 PDF](https://arxiv.org/pdf/2612.18960v1), whose file and printed pages agree. The [v1 HTML](https://arxiv.org/html/2612.18960v1) numbers, e.g., PDF (2.25), (2.50), (4.148), (A.159) as (2.29), (2.54), (4.152), (A.163). I use the determinant convention of PDF (1.5)–(1.7), with the Green function sign of (2.58). Several subsequent equalities in v1 are incompatible with these choices; the derivations below specify where the results differ.

## Radial data and the regular solution (§1, pp. 3–6)

Set $L=1$, $M=M_f$, $m=|M|$, $s=\operatorname{sgn}M$, $h=(d+1)/2$ and $c_d=2^{\lfloor h\rfloor}$, the complex bulk Dirac dimension. Write $\epsilon=+1$ for standard and $-1$ for alternate, $a=\epsilon m$, $\Delta_\epsilon=d/2+a$. Unless stated otherwise $0<m<1/2$ when comparing the two. With $\{\Gamma_a,\Gamma_b\}=2\delta_{ab}$,

$$\begin{align}
ds^2&=y^{-2}(dy^2+d\mathbf x^2),&
\not D&=\Gamma_y(y\partial_y-d/2)+y\Gamma^i\partial_i,\\
Z&=\det(\not D+M),& T&=\partial_M\log Z=\operatorname{Tr}(\not D+M)^{-1}=-\operatorname{Tr}G_\psi .
\end{align}$$

Indeed the Euclidean action (1.3) has an overall minus, so its contraction satisfies $(\not D+M)G_\psi=-\delta_g$. The field-independent sign of the Gaussian determinant drops out. Here the trace is the mass-dependent, spectrally paired prescription of the paper; no independent phase of a Dirac determinant is computed.

Putting $\psi=y^{d/2}\phi$, the equation in the $\Gamma_y=r$ component is

$$
(ry\partial_y+M)\phi_r=-y\Gamma^i\partial_i\phi_{-r} .
$$

The indicial root is $-rM$. Denoting the independent data by $A$ and $B$,

$$\begin{align}
\psi_s&=y^{\Delta_-}A-\frac{s}{1+2m}y^{1+\Delta_+}\Gamma^i\partial_i B+\cdots,\\
\psi_{-s}&=y^{\Delta_+}B+\frac{s}{1-2m}y^{1+\Delta_-}\Gamma^i\partial_i A+\cdots .
\end{align}$$

Thus (1.1)–(1.2) label the slow component by $-$ for $M<0$ in the $\not D+M$ convention; for $M>0$ exchange those labels. The source-free standard condition is $A=0$ and the alternate one is $B=0$, in agreement with the projectors following (2.59)–(2.60). The bound $\Delta_-\ge(d-1)/2$ includes equality, but the slow branch contributes $\int_0 dy\,y^{-2m}$ to the Lorentzian Dirac norm. At equality this diverges logarithmically and the descendant equation resonates. The endpoint needs an additional definition. At $M=0$ the two projectors survive although the exponents coincide; signed derivatives below are one-sided.

For $\not D\psi=i\lambda\psi$, let $p=|\mathbf k|y$, $\widehat k\!\!/ =\Gamma^i k_i/|\mathbf k|$. Eliminating the opposite projection and stripping $p^h e^{i\mathbf k\cdot\mathbf x}$ gives

$$
[p^2\partial_p^2+p\partial_p-p^2-(i\lambda\mp1/2)^2]f_\pm=0 .
$$

Interior regularity selects $K$. There is a relative-sign issue in (1.13)–(1.14): with the displayed positive Fourier phase and the Clifford action on a $+$ spinor $u$, $(p\partial_p-\nu)K_\nu=-pK_{\nu+1}$ requires

$$
\psi_{\mathbf k,\lambda}=e^{i\mathbf k\cdot\mathbf x}p^h
\left[K_{i\lambda-1/2}(p)u-i\widehat k\!\!/ K_{i\lambda+1/2}(p)u\right].
$$

In fact $i\widehat k\!\!/(-i\widehat k\!\!/)=1$. The diagonal norm is insensitive to this sign. At $\lambda=iM$, $M>0$, the two leading coefficients from $K_\nu(p)\sim2^{\nu-1}\Gamma(\nu)p^{-\nu}$ give the regular response

$$
 B(\mathbf k)=\mathcal R_m(\mathbf k) A(\mathbf k),\qquad
 \mathcal R_m=-i\widehat k\!\!/\,\frac{\Gamma(1/2-m)}{\Gamma(1/2+m)}\left(\frac{|\mathbf k|}{2}\right)^{2m} .
$$

In the normalization of `Drafts/extrapolate dictionary/alternative_quantization.md`, $y=z$, $L=\ell$, $m=|M_f|\ell$ and coefficients of $(z/\ell)^\Delta$ replace $|\mathbf k|$ by $\ell|\mathbf k|$ in this ratio. For nonzero momentum, fixing $B$ inverts this map between opposite projected spaces. A mixed source $B-F A$ would require $(\mathcal R_m-F)^{-1}$, not merely a different power of $y$ in the extrapolate limit. This is a response relation, prior to fixing boundary contact terms or operator normalization.

## The mass pole and the density poles (§§2.1–2.2, pp. 6–10)

At $p\to0$ the two leading continuum waves after removing $p^{d/2}$ have phases $p^{\pm i\lambda}$ and squared amplitude $|\Gamma(1/2+i\lambda)|^2/2$. Their half-line Fourier delta functions in $\log p$ add, giving the normalization $(2\pi)^d\delta^d(\mathbf k-\mathbf k')|\mathbf k|^d\delta(\lambda-\lambda')/\mu(\lambda)$, with

$$
\mu(\lambda)=\frac1{\pi\Gamma(1/2+i\lambda)\Gamma(1/2-i\lambda)}=\frac{\cosh\pi\lambda}{\pi^2} .
$$

There are $c_d/2$ choices of $u$. Both radial squares equal $K_{1/2+i\lambda}K_{1/2-i\lambda}$ and the odd part of $(M-i\lambda)/(\lambda^2+M^2)$ drops out. In the $d^d k/|\mathbf k|^d$ measure the radial integral is

$$\begin{align}
\int_0^\infty dp\,p^d K_{1/2+i\lambda}(p)K_{1/2-i\lambda}(p)
&=\frac{2^{d-2}}{\Gamma(d+1)}\Gamma(h+i\lambda)\Gamma(h-i\lambda)\Gamma(h+1/2)\Gamma(h-1/2).
\end{align}$$

The sphere area and duplication formula then give (2.19), with $\mathcal V_{d+1}=\int\sqrt g\,d^{d+1}x$ regulated separately:

$$
\frac{T_S}{\mathcal V_{d+1}}=\frac{c_d M}{(4\pi)^h\Gamma(h)}\int_{\mathbb R}\frac{d\lambda}{\lambda^2+m^2}\frac{\Gamma(h+i\lambda)\Gamma(h-i\lambda)}{\Gamma(1/2+i\lambda)\Gamma(1/2-i\lambda)} .
$$

The real integrand behaves as $|\lambda|^{d-2}$, so start with $0<\Re d<1$ and continue in $d$. For the integral without its prefactor, the upper mass pole contributes

$$
P_m=\frac{\pi}{m}\frac{\Gamma(h+m)\Gamma(h-m)}{\Gamma(1/2+m)\Gamma(1/2-m)}=\frac{\Gamma(h+m)\Gamma(h-m)}{m}\cos\pi m .
$$

At $\lambda=i(h+j)$, $1/[\Gamma(1/2+h+j)\Gamma(1/2-h-j)]=(-1)^j\cos(\pi h)/\pi$. Thus the other residues sum to

$$\begin{align}
P_\Gamma&=2\sin(\pi d/2)\sum_{j\ge0}\frac{\Gamma(d+1+j)}{j![(j+h)^2-m^2]}\\
&=\frac{\sin(\pi d/2)\Gamma(d+1)}{m}\int_0^1\frac{t^{h-m-1}-t^{h+m-1}}{(1-t)^{d+1}}dt\\
&=\frac{\sin(\pi d/2)\Gamma(d+1)\Gamma(-d)}m
\left[\frac{\Gamma(h-m)}{\Gamma(1-h-m)}-\frac{\Gamma(h+m)}{\Gamma(1-h+m)}\right]\\
&=\frac{\Gamma(h+m)\Gamma(h-m)}m\tan(\pi d/2)\sin(\pi m).
\end{align}$$

The beta functions are continued together; the difference cancels the leading singularity at $t=1$. Fig. 1 adds twice a clockwise loop about $+im$, equivalently twice a counterclockwise loop about $-im$. The result is $P_\Gamma+\epsilon P_m$. Using $\sin\pi(h-a)=\cos(\pi d/2)\cos\pi m+\epsilon\sin(\pi d/2)\sin\pi m$ gives (2.24)–(2.25), (2.65):

$$
\boxed{\frac{T_\epsilon}{\mathcal V_{d+1}}=\epsilon s\frac{c_d}{(4\pi)^h}\frac{\Gamma(h+a)\Gamma(1-h)}{\Gamma(1-h+a)}} .
$$

At odd integer $d$ the UV pole requires a subtraction. The difference before any unequal finite counterterms is just twice the mass residue,

$$
\frac{T_S-T_A}{\mathcal V_{d+1}}=\frac{2s c_d}{(4\pi)^h\Gamma(h)}\Gamma(h+m)\Gamma(h-m)\cos\pi m .
$$

This reproduces the zero at $m\to1/2$ in §3.1, p. 22, but not the prefactors in (3.110)–(3.112): the spin multiplicity is $c_d$, and **both** gamma factors are required. For $d=1,2$ respectively the difference is $s m\cot(\pi m)$ and $s(1/4-m^2)/\pi$. Equality of the limiting vacuum traces does not imply equality of the thermal spectra.

### Doing the spectral integral before the momentum integral

A way to implement Fig. 2 without the endpoint ambiguity in (2.29) is to use $\nu=1/2+i\lambda$ and the Wronskian $I_{\nu-1}K_\nu+I_\nu K_{\nu-1}=1/p$. Equation (2.27) becomes

$$\begin{align}
\mu(\lambda) K_\nu K_{1-\nu}
 &=\frac1{2\pi}\left(\frac1p-I_\nu K_{1-\nu}-I_{1-\nu}K_\nu\right)\\
 &=\frac1{2\pi}\left[\frac1p-\int_0^\infty dt\,J_1(2p\sinh t)(e^{2i\lambda t}+e^{-2i\lambda t})\right].
\end{align}$$

This uses (2.28) only at order sum $+1$. Replacing $J_{-1}$ by $-J_1$ in the continued order-sum $-1$ formula misses $1/p$: already at $\lambda=0$, $I_{-1/2}K_{1/2}=e^{-p}\cosh(p)/p$, whereas $-I_{1/2}K_{1/2}=-e^{-p}\sinh(p)/p$. The difference integrates to the scaleless $\int_0^\infty p^{d-1}dp$ in dimensional regularization.

For $t>0$ the real-line transform of $M/(\lambda^2+m^2)$ against either phase is $\pi s e^{-2mt}$. The opposite-pole loops of Fig. 2 give $-\pi s e^{2mt}$, not an integral closed along an exponentially growing arc. In particular the residue removes the magnitude of the single numerator $M$; the extra $M_f$ in (2.30)–(2.32) should not propagate. Dropping the scaleless term gives

$$
\frac{T_\epsilon}{\mathcal V_{d+1}}=-\epsilon s c_d\frac{|S^{d-1}|}{(2\pi)^d}\int_0^\infty dp\,p^d I_{1/2+a}(p)K_{1/2-a}(p).
$$

Expanding $I$ and integrating $p^{b-1}K_\rho$ to $2^{b-2}\Gamma((b+\rho)/2)\Gamma((b-\rho)/2)$ gives the radial integral

$$\begin{align}
&\frac{2^{d-1}\Gamma(1+d/2)\Gamma(h+a)}{\Gamma(3/2+a)}\,{}_2F_1(1+d/2,h+a;3/2+a;1)\\
&\qquad=\frac{2^{d-1}\Gamma(1+d/2)\Gamma(h+a)\Gamma(-d)}{\Gamma(1-h+a)\Gamma(1-d/2)} .
\end{align}$$

For $|a|<1/2$ take $-1-2a<\Re d<0$ for this integral and then continue. Duplication gives the same $T_\epsilon$. The large-$t$ test on p. 10 gives $m<1/4$ for **absolute** convergence. For the oscillatory tail, $u=e^t$ gives $u^{2m-3/2}\cos(pu+\pi/4)du$ up to a constant and lower powers. Conditional convergence extends through the open physical window; this does not justify arbitrary changes of integration order.

## Building the inverse from its boundary projector (Appendix A, pp. 33–34; §2.4, pp. 14–15)

Let $x=(y,\mathbf x)$, $\bar x=(-y,\mathbf x)$, $\zeta=|x_1-x_2|^2/(y_1y_2)$ and write (A.156) as

$$
G_\psi=U\alpha(\zeta)+V\beta(\zeta),\quad
U=-\frac{\Gamma_y\Gamma\cdot(\bar x_1-x_2)}{\sqrt{y_1y_2(4+\zeta)}},\quad
V=\frac{\Gamma\cdot(x_1-x_2)}{\sqrt{y_1y_2\zeta}} .
$$

Here $\beta(\zeta)$ is a coefficient, not the thermal period. Put $k=d/2$, $P=\sqrt{\zeta(4+\zeta)}$. Since $y_1\partial_{1a}\zeta=2(x_1-x_2)_a/y_2-\delta_{ay}\zeta$, Clifford multiplication by this gradient takes $U$ to $PV$ and $V$ to $PU$. Differentiating the frames with the $-k\Gamma_y$ connection gives $\not D_1 U=kPV/(4+\zeta)$, $\not D_1 V=kPU/\zeta$. Away from coincidence,

$$\begin{align}
P(\partial_\zeta+k/(4+\zeta))\alpha&=-M\beta,\\
P(\partial_\zeta+k/\zeta)\beta&=-M\alpha .
\end{align}$$

It is simplest to solve (A.159) directly. For $f=(4+\zeta)^k\alpha$ the eliminated equation is

$$
 f''+\left[\frac{P'}P+\frac{k}{\zeta}-\frac{k}{4+\zeta}\right]f'-\frac{M^2}{P^2}f=0 .
$$

The $P'/P$ term contributes $(\zeta+2)/P^2$ to the coefficient of $\alpha'$ in (A.160), in addition to the displayed $d(\zeta+2)/P^2$. Set $f\propto\zeta^{-a}F(x)$, $x=-4/\zeta$. The two indicial choices $a^2=M^2$ give

$$
x(1-x)F''+[1+2a-(2+2a-h)x]F'-a(1+a-h)F=0 .
$$

Normalizing $F(0)=1$ and using $(a+x\partial_x)(a)_j x^j=a(a+1)_j x^j$, one obtains

$$\begin{align}
\alpha&=-\epsilon s C_a\zeta^{-a}(4+\zeta)^{-k}{}_2F_1(1+a-h,a;1+2a;x),\\
\beta&=-C_a\zeta^{-a-1/2}(4+\zeta)^{1-h}{}_2F_1(1+a-h,1+a;1+2a;x),\\
C_a&=\frac{\Gamma(h+a)}{2\pi^{d/2}\Gamma(1/2+a)} .
\end{align}$$

For the normalization, the leading large-negative-$x$ connection coefficient in $\beta$ gives

$$
\beta\sim-C_a4^{-a}\frac{\Gamma(1+2a)\Gamma(h)}{\Gamma(1+a)\Gamma(h+a)}\zeta^{-d/2}=-\frac{\zeta^{-d/2}}{|S^d|} .
$$

Integrating the normal Clifford contraction over a small sphere consequently gives $-1$. At the boundary $U\to-\Gamma_y V$, $\alpha/\beta\to\epsilon s$, so $G_\psi\sim-C_a\zeta^{-\Delta_\epsilon}(1-\epsilon s\Gamma_y)V$. This selects the claimed radial projector. In this reconstruction both $\alpha$'s carry $(4+\zeta)^{-d/2}$, not the unequal powers of (A.162) and (A.163). Also the first term in (A.167)–(A.168) must retain the extra $1/\sqrt\zeta$ in $V$ when multiplying (A.165)–(A.166). Omitting it spoils both the short-distance normalization and the relative boundary powers. That term has zero spin trace for the untwisted quotient.

At coincidence $U\to1$. The connection formula in $\alpha$ gives a local branch $\zeta^{1-h}$ times a power series and a regular branch with coefficient

$$
\alpha_{\rm reg}(0)=-\epsilon s C_a 4^{-k-a}
\frac{\Gamma(1+2a)\Gamma(1-h)}{\Gamma(1+a-h)\Gamma(1+a)} .
$$

Continue from $\Re h<1$ before taking the physical dimension. Duplication reduces $-c_d\alpha_{\rm reg}(0)$ exactly to $T_\epsilon/\mathcal V_{d+1}$. Thus the inverse with a specified projector independently fixes the residue prescription at the level of this traced quantity. In (2.62) and (2.65) the sign relating $\partial_M\log Z$ to the Green function is opposite to that implied by (1.6) and (2.58); the displayed **resolvent** on the right of (2.65) is the one used here.

## Nonzero windings (§§2.3–2.4, pp. 11–22)

In $\mathbb H^3/\mathbb Z$, $z=x_1+ix_2$ and $\gamma^n(y,z)=(e^{-n\beta}y,e^{-n\beta+in\theta}z)$. The antiperiodic sum (2.37) weights each image by $(-1)^n$. Unfolding a pair of sums leaves a relative winding $n$ and one fundamental region, $\int_{e^{-\beta}}^1dy/y=\beta$; $n=0$ belongs to the vacuum term. For $n>0$ set $b=n\beta$ and $q_n=e^{-b}$. The boundary Fourier integral imposes

$$
\delta^2((1-q_n R_{-n\theta})\mathbf k)=\frac{\delta^2(\mathbf k)}{|1-q_ne^{in\theta}|^2} .
$$

The $p\to0$ products in (2.47)–(2.48) reduce to $\tfrac12\Gamma(1/2+i\lambda)\Gamma(1/2-i\lambda)q_n^{-1/2\pm i\lambda}$ after multiplying by $p$. Together with $q_n^{3/2}$ this leaves $q_n$ times two Fourier phases. The gamma functions cancel against $\mu$. The basic integral with the prescribed contours is

$$
\int_{C_\epsilon^\pm}\frac{d\lambda}{\pi}\frac{M e^{\pm i\lambda b}}{\lambda^2+m^2}=\epsilon s e^{-ab} .
$$

Thus pairing $\pm n$ at $\theta=0$ gives $2\epsilon s\beta(-1)^n q_n^{1+a}/(1-q_n)^2$ in the resolvent. In general the orbital denominator in (2.55)–(2.56) is $\det(1-q_n R^n)$: each rotation plane gives $|1-q_ne^{in\theta_i}|^2$, each fixed axis $1-q_n$. A rotation also acts on the spin bundle. The factor $(-1)^n$ alone in (2.37) specifies only the thermal sign; a rotating trace requires the spin lift or a frame incorporating it. The independent calculation below, like §2.4, is restricted to $\theta_i=0$.

### Direct integration over the fundamental region

For a dilation image, $\mathbf t=\mathbf x/y$, $\zeta_0=4\sinh^2(b/2)$, $\zeta_n=\zeta_0(1+|\mathbf t|^2)$, and $d^{d+1}x\sqrt g=(dy/y)d^d t$. Since $\operatorname{tr}(\Gamma_y\Gamma_a)=c_d\delta_{ya}$,

$$\begin{align}
\operatorname{tr}G_\psi(x,\gamma^n x)&=-2\epsilon s c_d C_a\cosh(b/2) h_a(\zeta_n),\\
h_a(\zeta)&=\zeta^{-a}(4+\zeta)^{-h}{}_2F_1(1+a-h,a;1+2a;-4/\zeta)\\
&=\sum_{j\ge0}\frac{4^j(a)_j(h+a)_j}{(1+2a)_j j!}(4+\zeta)^{-h-a-j} .
\end{align}$$

Pfaff's transformed argument $4/(4+\zeta)\le\operatorname{sech}^2(b/2)<1$. With $k=d/2$, the measure is $\pi^k(\zeta-\zeta_0)^{k-1}d\zeta/[\Gamma(k)\zeta_0^k]$. This includes the constant weight of AdS$_3$ and the inverse square root of AdS$_2$. The $j$th integral is

$$
\int_{\zeta_0}^{\infty}\frac{(\zeta-\zeta_0)^{k-1}d\zeta}{(4+\zeta)^{h+a+j}}
=(4+\zeta_0)^{-1/2-a-j}B(k,1/2+a+j).
$$

The $j=0$ term requires $a>-1/2$ in every dimension. This is where the image method sees a restriction that the final thermal character by itself misses. The beta denominator cancels $(h+a)_j$ and its numerator supplies $(1/2+a)_j$. Consequently

$$\begin{align}
\int d^dt\,h_a(\zeta_n)&=\frac{\pi^k\Gamma(1/2+a)}{\zeta_0^k\Gamma(h+a)}(2\cosh(b/2))^{-1-2a}\\
&\quad\times{}_2F_1(a,1/2+a;1+2a;\operatorname{sech}^2(b/2))\\
&=\frac{\pi^k\Gamma(1/2+a)}{\zeta_0^k\Gamma(h+a)}\frac{e^{-ab}}{2\cosh(b/2)} ,
\end{align}$$

where (2.80) gives $[2/(1+\tanh(b/2))]^{2a}$. Multiplication by the trace prefactor and the length $\beta$ gives a **single image**, without its spin-structure weight,

$$
I_n=\int_{\mathbb H^{d+1}/\mathbb Z}\sqrt g\,d^{d+1}x\,\operatorname{tr}G_\psi(x,\gamma^n x)
=-\epsilon s\frac{c_d\beta}{2}\frac{e^{-ab}}{(2\sinh(b/2))^d} .
$$

For example, direct quadrature of the untransformed hypergeometric kernel at $M=1/4$, $n=1$, $\beta=1.4$ gives $I_1/c_d=-0.2143028589$ (standard) and $+0.4315529623$ (alternate) in AdS$_3$. The alternate value would not follow with the decaying mass exponential in (2.89). The growing factor in (2.88) is correct; (2.89)–(2.91) lose it, and (2.89) also loses $\beta$. The AdS$_2$ pair (2.99), (2.102) and standard general-$d$ last line of (2.108) are consistent with $I_n$.

### The sign of the oscillator logarithm

Using $T_\epsilon^{\rm th}=-2\sum_{n\ge1}(-1)^n I_n$, the two representations for $\Delta_\epsilon>0$ are

$$\begin{align}
\partial_M\log Z_\epsilon^{\rm th}&=\epsilon s c_d\beta\sum_{n\ge1}(-1)^n\frac{q_n^{\Delta_\epsilon}}{(1-q_n)^d},\\
\boxed{\log Z_\epsilon^{\rm th}}&=c_d\sum_{n\ge1}\frac{(-1)^{n+1}}{n}\frac{q_n^{\Delta_\epsilon}}{(1-q_n)^d}\\
&=c_d\sum_{j\ge0}\binom{j+d-1}{d-1}\log(1+e^{-\beta(\Delta_\epsilon+j)}) .
\end{align}$$

Indeed $\partial_M q_n^{\Delta_\epsilon}=-n\beta\epsilon s q_n^{\Delta_\epsilon}$. The integration constant here is fixed by continuing the vacuum-subtracted oscillator trace in $\Delta$ from the standard branch. Integrating the alternate expression to $M=+\infty$ as in (2.52) would leave the window and diverge. The last equality follows by the binomial expansion and $\sum_{n\ge1}(-1)^{n+1}z^n/n=\log(1+z)$.

This gives (2.50) and the positive logarithm (3.117), but differentiating (2.53)–(2.54) gives **minus** (2.50). Likewise (3.113) and (3.117) have opposite signs after summation. An extra $\operatorname{sgn}M$ in the integrated (2.104), (2.109) is incompatible with a trace odd in $M$. A mass-independent subtraction cannot fix these differences. Independently, a CAR oscillator of energy $E>0$ contributes $1+e^{-\beta E}$ to a thermal trace; the first Boltzmann coefficient of $\log Z$ is positive in either quantization.

In §3.2 (pp. 23–26, Figs. 3–4) the two sums have different convergence domains. The winding term has magnitude asymptotic to $c_d e^{-n\beta\Delta}/n$, conditionally summable at $\Delta=0$ but no longer termwise differentiable there. For $\Delta<0$ it does not tend to zero. The level sum still converges for every fixed real $\Delta$, with tail proportional to $j^{d-1}e^{-\beta j}$, but this does not extend the unitary domain. The level sum is asymptotically faster for $0<\Delta<1$, not for arbitrary $d$ and $\Delta>1$. With $q=e^{-\beta}$, truncating before level $K$ gives

$$
0\le R_K\le c_d q^\Delta\begin{cases}
q^K/(1-q),&d=1,\\
q^K[(K+1)-Kq]/(1-q)^2,&d=2 .
\end{cases}
$$

The same majorant times $\beta$ controls a one-sided mass derivative. The ten terms used for the plots are not a uniform high-temperature cutoff.

## Gross–Neveu saddles (§§4–5, pp. 26–32)

For $N$ complex fermions write $J=\sum_i\bar\psi^i\psi^i$. Completing the square,

$$
\frac g{2N}J^2-\frac N{2g}(\sigma-gJ/N)^2=\sigma J-\frac N{2g}\sigma^2 .
$$

For constant $\sigma=\sigma_{cl}$, integrating over the fermions gives the leading effective potential per flavor (4.134)–(4.135). With $\mathrm{Vol}$ the regulated spacetime volume,

$$
v=\frac{V_{\rm eff}}N=-\frac{\sigma^2}{2g}-\frac{\log Z(M_f)}{\mathrm{Vol}}+v_{\rm ct},\qquad
v'=-\frac{\sigma}{g}-\frac{T(M_f)}{\mathrm{Vol}}+v_{\rm ct}',\qquad M_f=m_f+\sigma .
$$

For $g>0$ the real auxiliary Gaussian in (4.133) grows as $e^{+N\int\sqrt g\,\sigma^2/(2g)}$. A convergent Hubbard–Stratonovich representation needs a contour, for example an imaginary Gaussian direction before deformation to saddles. The real-axis extrema studied in the paper do not by themselves specify that contour or its dominant saddle. Also the admissible interval is on the **effective** mass $|M_f|L<1/2$, not just on $m_f$; comparing across $M_f=0$ switches the radial projectors if one always calls the slow quantization alternate.

### AdS$_3$ (pp. 27–29)

Restoring $L$, $\Gamma(3/2-m)/\Gamma(-1/2-m)=m^2-1/4$ with $m=|M_f|L$. Hence the alternate trace gives

$$\begin{align}
v_0&=-\frac{\sigma^2}{2g}-\frac1{2\pi L^3}\left(\frac{m^3}3-\frac m4\right),\\
v_0'&=-\frac{\sigma}g-\frac{s}{2\pi L^2}(m^2-1/4),\qquad
v_0''=-\frac1g-\frac{|M_f|}{\pi}\quad(M_f\ne0).
\end{align}$$

On branch $s$ write $u=sM_f>0$. The equation is $u^2+2\pi u/g=1/(4L^2)+2\pi s m_f/g$. The left side is increasing, so there is exactly one open-window root iff

$$
-\frac{g}{8\pi L^2}<s m_f<\frac1{2L},\qquad
M_f=s\left[-\frac\pi g+\sqrt{\frac{\pi^2}{g^2}+\frac{2\pi s m_f}g+\frac1{4L^2}}\right] .
$$

On the left it is the **minus** square root in (4.145), contrary to the following sentence. For the examples in Fig. 5 at $L=1$, $(m_f,g)=(0,10),(\pm0.3,2),(0.65,7)$ admit respectively two, one and zero smooth extrema (A, B, C). All smooth extrema are maxima. The one-sided slopes at $\sigma=-m_f$ are $m_f/g\pm1/(8\pi L^2)$ on the right/left, so a cusp minimum occurs for $|m_f|<g/(8\pi L^2)$. A root hitting the window edge is not a new interior saddle. The cubic is unbounded below on the unrestricted real line, not on this finite interval.

To see the sign sensitivity of Fig. 5, put $b=\beta/L$ and $\mathcal V_3=\mathrm{Vol}/L^3$. The paper uses $-\pi b/2$ (cutoff) or $-b(1-\gamma_E-\log\pi)/2>0$ (dimensional subtraction). Write its (4.148) with $\eta=+1$ and the result from $-\log Z^{\rm th}/\mathrm{Vol}$ above with $\eta=-1$:

$$\begin{align}
v_\beta-v_0&=\eta\frac2{\mathcal V_3 L^3}\sum_{j\ge0}(j+1)\log(1+e^{-b(j+1-m)}),\\
s v_\beta'&=\frac{s m_f-u}g+\frac{1/4-m^2}{2\pi L^2}
+\eta\frac{2b}{\mathcal V_3 L^2}\sum_{j\ge0}\frac{j+1}{e^{b(j+1-m)}+1} .
\end{align}$$

At $u=0^+$ and $1/(2L)^-$ the last term shifts the corresponding critical $s m_f$ by minus $g$ times that term. For negative $\mathcal V_3$ and the printed sign the cusp region shrinks and an aligned root can exit earlier, as reported at $b=5$; changing the volume sign reverses the shifts. The determinant sign reverses them again. These endpoint tests describe the boundaries only while no extra pair of roots appears. I would not infer a scheme-independent thermal instability from the plotted shifts.

### AdS$_2$ (pp. 30–31)

Use $x=M_f L$, $r=m_f L>0$, $w=x-r=\sigma L$, $U=L^2v$. For $d=1-\delta$, $h=1-\delta/2$, expand the alternate ratio using

$$
\frac{\Gamma(1-|x|-\delta/2)}{\Gamma(-|x|+\delta/2)}=-|x|\left[1-\frac\delta2\left(\psi(1-|x|)+\psi(-|x|)\right)+O(\delta^2)\right] .
$$

Here $\psi$ is the digamma function. With $c_d=2^h$ continued as in (4.149), $\Gamma(\delta/2)=2/\delta-\gamma_E+\cdots$ gives the dimensionless trace density

$$
\frac{x}{\pi\delta}-\frac{x}{2\pi}\left[\gamma_E-\log(2\pi)+\psi(|x|)+\psi(1+|x|)+2\pi\cot(\pi|x|)\right] .
$$

Reflection and recurrence combine the last three terms to $2\psi(1-|x|)+1/|x|$. Since the determinant enters with a minus sign, define its nonlinear contribution to $U'$ by

$$
f(x)=\frac{2x\psi(1-|x|)+\operatorname{sgn}x}{2\pi} .
$$

The counterterms linear and quadratic in $w$ cancel the divergent affine derivative and subtract $f(r)+wf'(r)$. Thus (4.152)–(4.153) become

$$\begin{align}
U_0&=-\frac{w^2}{2g}+\int_r^x f(t)dt-w f(r)-\tfrac12w^2 f'(r),\\
U_0'&=-w/g+f(x)-f(r)-wf'(r),\qquad U_0''(r)=-1/g .
\end{align}$$

Primes now denote $x$ derivatives. The subtraction at $r=0$ is not differentiable: $f(0^\pm)=\pm1/(2\pi)$. Nonzero integer poles lie outside the physical interval. For $0<r<1/2$ the root $x=r$ is forced and is a maximum. For $x>0$, $\pi f''(x)=-2\psi^{(1)}(1-x)+x\psi^{(2)}(1-x)<0$, and the sign reverses for $x<0$. Hence $U_0'$ is concave on the right and convex on the left. The additional right root in region A occurs if $U_0'(0^+)<0$; the left crossing in B is bracketed by $U_0'(-1/2)>0>U_0'(0^-)$. Region C in Fig. 6 has only the forced right root. These tests must exclude the discontinuity itself and the endpoints.

With the printed thermal correction (4.154),

$$
U_\beta'=U_0'-2\operatorname{sgn}x\sum_{j\ge0}\frac1{1+\exp[b(j+1/2-|x|)]} .
$$

An independent sign-change search on each open half interval, spacing $10^{-3}$ followed by bracketed root refinement, gives the following checks of Fig. 6(b). The variable here is $x$, not the plotted $\sigma=x-r$ at $L=1$.

| example | $(r,g,b)$ | smooth crossings in $x$ |
|---|---|---|
| AT | $(0.1,1,2)$ | none detected |
| BT | $(0.4,4,8)$ | $-0.361207$ |
| CT | $(0.3,1,25)$ | $-0.159856,\ 0.289546$ |
| DT | $(0.3,4,25)$ | $-0.426728,\ 0.029636,\ 0.270304$ |

Keeping $j=0,\ldots,24$ bounds the omitted derivative by $2e^{-25b}/(1-e^{-b})$. These are finite checks of the plotted cases, not an exclusion of tangent roots over the full parameter plane. Neither continuation past the mass window nor the sign of a real-axis cubic settles the ground-state question in §5. The double-trace and microcanonical proposals there remain open.

## Canonical comparison in global AdS

For `Articles/Quantization in AdS/perturbation/formalism.md` the boundary choice must be made before defining the mode space. The following is a Lorentzian translation, not a construction in v1. Use signature $(-,+,\ldots,+)$, $\bar\psi=i\psi^\dagger\Gamma^{\underline 0}$, fixed metric, $L=1$, $M>0$, and the symmetrized action

$$
S_L=-\int_M\sqrt{-g}\left[\tfrac12\bar\psi\Gamma^\mu\overleftrightarrow D_\mu\psi+M\bar\psi\psi\right]+\int_\Gamma\sqrt{-\gamma}\,\ell .
$$

With independent odd fields the bulk variation is $-\delta\bar\psi(\not D+M)\psi+[(D_\mu\bar\psi)\Gamma^\mu-M\bar\psi]\delta\psi+\nabla_\mu\Theta^\mu$, where

$$
\Theta^\mu=-\tfrac12(\bar\psi\Gamma^\mu\delta\psi-\delta\bar\psi\Gamma^\mu\psi).
$$

At the regulator $y=\rho$ the outward normal Clifford matrix is $-\Gamma_y$. The adjoint reverses the projections, so $\bar A\Gamma_y=-\bar A$ and $\bar B\Gamma_y=\bar B$. The same-branch leading bilinears vanish, and the slow descendant contributes $O(\rho^{1-2m})$. Removing the regulator yields

$$\begin{align}
\sqrt{-\gamma}\,n_\mu\Theta^\mu&\longrightarrow\tfrac12(\bar B\delta A-\bar A\delta B-\delta\bar B A+\delta\bar A B),\\
\sqrt{-\gamma}\,\ell_\epsilon&=\tfrac\epsilon2\sqrt{-\gamma}\,\bar\psi\psi\longrightarrow\tfrac\epsilon2(\bar A B+\bar B A),\\
(\Theta+\delta\ell)_\Gamma&=\begin{cases}
\bar B\delta A+\delta\bar A B,&S,\\
-\bar A\delta B-\delta\bar B A,&A\text{ (alternate)} .
\end{cases}
\end{align}$$

Here the final line denotes the boundary density. Each vanishes at fixed indicated source and adjoint. No tangential derivative has been integrated by parts, so the Harlow–Wu corner one-form $c$ is zero for this completion. With fixed background and cuts, $\theta_\Sigma=\int_\Sigma\Theta-\int_{\partial\Sigma}c$, $\Omega_\Sigma=\delta\theta_\Sigma$. Varying either boundary density gives the same graded flux; on linearized solutions Stokes' theorem yields

$$
\Omega_{\Sigma_f}-\Omega_{\Sigma_i}=-\int_\Gamma d^d x\left(\delta\bar B\wedge\delta A-\delta\bar A\wedge\delta B\right)=0
$$

for $\delta A=\delta\bar A=0$ or $\delta B=\delta\bar B=0$, with no leakage through other ends. On a time-orthogonal slice the future endpoint term gives

$$
\Omega_\Sigma=i\int_\Sigma\sqrt\sigma\,\delta\psi^\dagger\wedge\delta\psi ,
$$

with a symmetric product on the odd coordinates as in `Drafts/covariant phase space quantization of Dirac fermion.md`, despite that draft's opposite metric signature. This gives the positive Dirac norm used above and CAR rather than the scalar commutator.

For the quotient in `Articles/Quantization in AdS/thermodynamics of scalar in ads/laplacian eigenfunctions in thermal Euclidean AdS3.md`, antiperiodicity replaces the scalar condition by $\nu\beta+J\theta=2\pi(l+1/2)$ in a spin frame where $J$ is total angular momentum. At $\theta=0$, two commuting raising operators of a long global AdS$_3$ module add $p+q$ to $EL=\Delta_\epsilon$ with $p,q\ge0$. At fixed level $j$ this gives $j+1$ states per primary. Including particle and antiparticle gives the test

$$
\operatorname{Tr}_{1\text{-particle}} e^{-\beta H}=\frac{2e^{-\beta\Delta_\epsilon/L}}{(1-e^{-\beta/L})^2},\qquad
\log Z^{\rm th}=\sum_{n\ge1}\frac{(-1)^{n+1}}n\operatorname{Tr}_{1\text{-particle}}e^{-n\beta H} .
$$

This tests the domain-dependent gap and multiplicity of a future normalized mode calculation. The Euclidean continuum label $\lambda$ is neither $E$ nor a Matsubara frequency. Agreement of traced inverses does not prove a spectral resolution on the alternate Lorentzian domain, completeness of its modes, or a prescription for general mixed data.
