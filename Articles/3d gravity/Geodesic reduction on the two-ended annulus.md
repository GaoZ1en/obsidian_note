# Geodesic reduction on the two-ended annulus

For a disk, folding a circle with a reflected copy of itself gives two endpoints where the projective rays coincide. On the annulus pair the two **different** asymptotic circles with opposite angular directions. In the ordinary hyperbolic sector the rays never coincide. There is a single periodic field and its conjugate per chirality, with no tip condition and no extra monodromy constraint. Its zero modes include the relative end marking.

The existence of a two-Liouville description is not a novelty claim. [Henneaux, Merbis and Ranjbar, arXiv:1912.09465v2, PDF p. 26, printed p. 25, (3.40)–(3.41) and the discussion below](https://arxiv.org/pdf/1912.09465v2#page=26) obtain the coupling to the holonomy and its conjugate, and explain the opposite-end pairing via a free boson and a Bäcklund transformation. Here we compute the fields as the length and clock twist of marked geodesics, give their inverse on arbitrary smooth periodic data, and check the action against the metric symplectic form including variations of the holonomies.

## 1. Marking and the measurement

Use the [metric variational problem and ADM reduction on a marked surface](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–2. In particular $\Lambda=-\lambda$, $\kappa^2=16\pi G$, $\iota_{X_H}\Omega=-\delta H$, the endpoint potential includes $\delta G^{\rm sub}/\kappa^2$, and each end contributes $(\mathcal M+1)/\kappa^2$ to the unit-clock energy. The signs refer to **future** clocks at both ends. The radial coordinate $x$ increases inward, $\mathrm dx\wedge\mathrm d\phi_i>0$ on each collar. A positive deck transformation increases $\phi_R$ by $2\pi$ and decreases $\phi_L$ by $2\pi$. A marked arc specifies lifts at both ends. We do not minimize over windings, quotient by a Dehn twist, or hold the mass and spin fixed.

In the hyperbolic component of the annulus each real copy of the marked metric (4) there is a hyperbolic cylinder. Its universal cover is $\mathbb H^2$, its cyclic generator translates along the unique invariant axis by $2\pi p$, $p>0$. In a projective coordinate with the repeller at zero and the attractor at infinity the two ends occupy opposite half-lines. Since each boundary parametrizes its entire interval once, the boundary maps have the form
$$
x_R(u)=e^{p f_R(u)},\qquad x_L(v)=-e^{-p f_L(v)},\qquad f_i'>0,\quad f_i(z+2\pi)=f_i(z)+2\pi . \tag{1}
$$
Here $u,v$ are angular arguments, not times. The remaining target dilation identifies $(f_R,f_L)\sim(f_R+c,f_L-c)$. These two real lifts modulo the common action retain the relative twist. Indeed identifying the axis and a foot gives a reference cylinder; maps of both ideal boundaries extend by interpolating their increasing lifts across the cylinder. Two choices with the same lifted boundary maps differ by a relative-boundary isotopy (the relative winding is zero). Forgetting the lifts would erase the relative full turns. Use one such triple per sign in AdS, and its tangent at zero curvature.

The normalized projective vectors, with determinant one against their own derivatives, are
$$
Z_R=\frac{(e^{-p f_R/2},e^{p f_R/2})^t}{\sqrt{p f_R'}},\qquad
Z_L=\frac{(e^{p f_L/2},-e^{-p f_L/2})^t}{\sqrt{p f_L'}} .
$$
Pair $u=\theta+c$, $v=-\theta+c$ and define, at $c=0$,
$$\begin{align}
A&=\log\frac{-\det(Z_R(u),Z_L(v))}{2}
=\log\frac{\cosh[p(f_R(u)+f_L(v))/2]}{p\sqrt{f_R'(u) f_L'(v)}},\\
D&=\partial_c A . \tag{2}
\end{align}$$
Both are periodic in $\theta$. $D$ moves the two endpoints in the same **local** angular direction. The symbols $A,D$ below always mean the reading and its transverse derivative, not a time derivative substituted in a trial history.

In AdS put $P_i=Z_{i,+} Z_{i,-}^t$ in the ambient matrix model of the [disk calculation](<Einstein action on the vacuum disk.md>), $X^2=-\det X$. Take the ordinary lifts of the two diamonds in the same BTZ bridge. The two projective maps in (1) are those of the developed spacetime ends in a common frame. One way to check the identification is to put $G=X/\ell$, $\ell=1/\sqrt\lambda$, and use the two Gauss maps $\nu G^{-1},-\nu^t(G^t)^{-1}$ into the planes of unit complex structures. At $G=1$, $\nu=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, take the spatial basis $-\operatorname{diag}(1,-1)$ and $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. Left multiplication by $\nu$ acts by $-J$. The two differentials have norms $|(K\pm J/\ell)\,\cdot\,|_h$, giving exactly (4) of the surface calculation. At infinity the leading nilpotents have image lines $[Z_+],[Z_-]$: in $\nu G^{-1}$ subtract $kXG^{-1}$ first and use $\nu-kX\to U/z$, $G^{-1}=\operatorname{adj}(G)$ and the spinor formula for $U$ in (11) of the disk calculation. The transpose gives the other line. Thus the relative projective frames are not chosen independently at the two ends.

Since $-2P_R\cdot P_L=4e^{A_++A_-}$, the dimensionless length with subtraction $2\log(2R/\ell)$ is $A_++A_-$. Orient the chord from $L$ to $R$ and use the parallel normal pointing toward increasing local angle at $L$ and decreasing local angle at $R$. In the projective patch both $x_{i,\sigma}$ are increasing and $x_{L,\sigma}<x_{R,\sigma}$. The boost to equal target time therefore gives the difference of the two logarithms with the same sign as on the disk:
$$
\mathcal L_{LR}=A_++A_-,\qquad \zeta_{LR}=A_--A_+ . \tag{3}
$$
There is no vacuum chord between disconnected asymptotic boundaries. The subtraction specifies a length scale, not a subtraction of a disk angle factor. The chord in the cover is proportional to $e^sP_R+e^{-s}P_L$ with a positive constant. Both diagonal entries of $X$ are positive. In particular the deck generator has positive squared norm $b^2\ell^2+(a^2-b^2)X_{11}X_{22}$ there, $a=(p_++p_-)/2$, $b=(p_+-p_-)/2$.

## 2. Global inverse of the periodic measurements

Fix a single real copy. With $U=Z_R(\theta)$ and $V=-Z_L(-\theta)$ one has $\det(U,V)=2e^A$, $\det(U,U')=1$, $\det(V,V')=-1$. The sum and difference of the two logarithmic derivatives of the determinant are $A'$ and $D$. Thus $M=(U,V)$ satisfies
$$
2M'=M\begin{pmatrix}A'+D&e^{-A}\\e^{-A}&A'-D\end{pmatrix}. \tag{4}
$$
The converse needs only $A,D\in C^\infty(S^1,\mathbb R)$, with **no inequalities** on the values of either field. Set $M=\sqrt{2}\,e^{A/2}N$. The right evolution of $N$ has generator
$$
B=\frac12\begin{pmatrix}D&e^{-A}\\e^{-A}&-D\end{pmatrix},\qquad N'=N B .
$$
If $T'=T B$, $T(0)=1$, then $T(2\pi)$ has determinant one and all four entries strictly positive. In fact each row evolves in the positive cone, with strictly inward derivative on its nonzero boundary; equivalently remove the diagonal by positive integrating factors and iterate the off-diagonal integral equation. This works over every positive-length interval. Writing the period matrix as $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ gives $(a+d)^2\geq 4ad=4(1+bc)>4$. In particular
$$
p=\frac1\pi\operatorname{arcosh}\frac{\operatorname{tr}T(2\pi)}2>0 . \tag{5}
$$
Choose the rows of $N(0)$ to be left eigenvectors for $e^{-\pi p},e^{\pi p}$, in that order, with determinant one and the growing row positive. The decaying row has signs $(+,-)$. At any $\theta$ the transported rows are left eigenvectors of the one-period transport starting there. Positivity for this interval implies the same signs everywhere. Therefore
$$
M(\theta+2\pi)=\operatorname{diag}(e^{-\pi p},e^{\pi p})M(\theta),\quad
f_R(\theta)=p^{-1}\log(U_2/U_1),\quad f_L(-\theta)=-p^{-1}\log(-V_2/V_1).
$$
The Wronskians from (4) give strict increase in the two own arguments and fix the scale of each column, and the period identity gives exactly the required increments. Positive reciprocal rescaling of the rows is just the residual dilation in (1). The reconstructed determinant and its transverse derivative give back (2). The spectral gap is strict for each pair of smooth data, hence this inverse is smooth, for example by normalizing the growing row to unit norm at the origin. We have obtained a global chart on the stated marked cylinder data:
$$
\{p>0,f_R,f_L\}/\mathbb R\ \longleftrightarrow\ C^\infty(S^1)^2 . \tag{6}
$$
The theorem concerns marked data; it does not identify all globally distinct extensions behind a horizon. For a disk antiperiodicity followed from regularity at the two coincident rays. Here the strict positivity of the transfer produces hyperbolicity automatically. A parabolic end is not another smooth point of (6).

## 3. The full kinetic form from the two boundary generators

Since $Z_i''=m_i Z_i/4$ and $4\partial_u\partial_v A=e^{-2A}$, one obtains
$$
W_\epsilon=A'+\epsilon D,\qquad
m_\epsilon=W_\epsilon^2+2W_\epsilon'+e^{-2A},\qquad
m_+=m_R(\theta),\quad m_-=m_L(-\theta). \tag{7}
$$
Here $\epsilon$ distinguishes ends, not chiralities. The unfurled stresses are $p^2 f_i'^2-2\{f_i,\phi_i\}_{\rm Sch}$. The integration by parts below has no seam at $\theta=0$ since all the folded fields are periodic, including when $\delta p\ne0$.

For one real copy let $h_+=h_R(\theta)$, $h_-=h_L(-\theta)$ and $B_\epsilon=h_\epsilon W_\epsilon-h_\epsilon'$ with interval primes. Varying (7) gives
$$
\delta\oint\sum_\epsilon h_\epsilon m_\epsilon=2\oint\sum_\epsilon\left[\epsilon B_\epsilon\delta D-(B_\epsilon'+h_\epsilon e^{-2A})\delta A\right]\mathrm d\theta .
$$
For the two precompositions $\Delta f_i=h_i f_i'$ at fixed $p$, (2) gives $2\Delta A=B_+-B_-$; taking its center derivative gives $2\Delta D=B_+'+B_-'+(h_++h_-)e^{-2A}$. Hence
$$
\iota_\Delta\oint\delta D\wedge\delta A\,\mathrm d\theta=-\tfrac14\delta\oint(h_R m_R+h_L m_L)\,\mathrm d\phi . \tag{8}
$$
The last integral is the sum in the respective local coordinates. Its right hand side is precisely the contraction of the real trace form $\mathfrak b$ of (7) in the marked-surface calculation. That identification uses the Einstein action on the two physical walls and the **full** spatial kinetic term. All fixed-$p$ variations of (6) come from these precompositions, including the relative translation. Thus the difference of the forms annihilates a codimension-one subspace at each point. A skew form on the remaining one-dimensional quotient vanishes. This proves $\mathfrak b=\oint\delta D\wedge\delta A$ even when both variations move the monodromy. It matters that the ADM trace splits into the two real forms before using this argument: in a simultaneous comparison a term proportional to $\delta p_+\wedge\delta p_-$ would not be ruled out by (8) alone.

Consequently, for AdS with $\sigma$ the chirality,
$$\begin{align}
\Omega&=\frac{2\ell}{\kappa^2}\sum_{\sigma=\pm1}\sigma\oint\delta D_\sigma\wedge\delta A_\sigma\,\mathrm d\theta,\\
H&=\frac1{\kappa^2}\sum_\sigma\oint\big[D_\sigma^2+(A_\sigma')^2+e^{-2A_\sigma}+1\big]\mathrm d\theta . \tag{9}
\end{align}$$
The constant is the two disk energy shifts, removable together. It is not a monodromy potential. In the original end data $\oint m_i=\oint[p^2 f_i'^2+(f_i''/f_i')^2]$, so the minimum at fixed $p$ occurs for translations. This gives the independent identity $\oint(D^2+A'^2+e^{-2A})\geq2\pi p^2$ with equality precisely at constant $A,D$.

### A zero-mode test

Take $f_i(\phi_i)=\phi_i+a_i$, $\alpha=a_R+a_L$. Equation (2) gives
$$
A=\log[\cosh(p\alpha/2)/p],\qquad D=p\tanh(p\alpha/2),\qquad
\delta D\wedge\delta A=\tfrac14\delta(p^2)\wedge\delta\alpha .
$$
In particular $D^2+e^{-2A}=p^2$ and $\alpha=2\operatorname{arctanh}(D/p)/p$. At $\alpha=0$ the length alone is stationary against an end displacement, whereas its transverse derivative changes. Put
$$\begin{align}
\Phi&=\tfrac12(\alpha_++\alpha_-), & T&=\tfrac\ell2(\alpha_+-\alpha_-),\\
E_R&=\frac\pi{\kappa^2}(p_+^2+p_-^2+2), & J_R&=\frac{\pi\ell}{\kappa^2}(p_+^2-p_-^2).
\end{align}$$
Then
$$
\boxed{\Omega_{\rm const}=\delta E_R\wedge\delta T+\delta J_R\wedge\delta\Phi,\qquad H_{\rm const}=2E_R .} \tag{10}
$$
The conjugate charge is a **single-end** energy. Equal future evolution advances $T$ at rate two. A stationary Killing flow advances one future clock and retards the other. The relative angular displacement is a sum because the two positive angular coordinates follow opposite directions on the common circle. With the marking retained it is real. A change of marked winding adds $2\pi$ to $\Phi$; a mapping class quotient must act on the whole family, not just the homogeneous mode.

In particular the zero-mode kinetic term can be checked on paths which do **not** conserve $p$. Put $y=p\alpha/2$. Directly,
$$
D\,\delta A=p\tanh^2 y\,\delta y-\tanh y\,\delta p
=\tfrac14 p^2\,\delta\alpha+\delta\big[p(y/2-\tanh y)\big] .
$$
After summing the two chiralities the kinetic circulation around a closed path is $\oint(E_R\,\mathrm dT+J_R\,\mathrm d\Phi)$, including paths with variable mass and spin. Omitting the relative end shifts gives zero on this test and cannot be repaired by a single-valued time endpoint.

### Arbitrary histories and the flat contraction

Use $j^2=\lambda$, $\mathbf A=q+jr$, $\mathbf D=d+js$ from (2). In AdS, $2q=\mathcal L_{LR}$ and $2r=-\ell\zeta_{LR}$. At zero take the tangent of (6); the normalized null directions of the opposite gaps are distinct. With the $R$ ray first and $L$ second, use $P_i=p(f_i^{\rm ang})/(f_i^{\rm ang})'$ where $f_i^{\rm ang}=2\arctan x_i$ in a common chart and $p(\alpha)=(1,\cos\alpha,\sin\alpha)$. Then $2q=\log(-P_R\cdot P_L/2)$; $2r$ is the oriented normal separation $N_\perp\cdot(X_L-X_R)$ with the tangent angular displacements as in §5 of the disk calculation. One must transport the two lines to the same sheet, including the translation part of the holonomy.

The reduced action on the marked coordinate space is
$$\begin{align}
S_{\rm cyl}&=\int\mathrm dt\left[\frac4{\kappa^2}\oint(s\dot q+d\dot r)\,\mathrm d\theta-H\right],\\
H&=\frac2{\kappa^2}\oint\left[d^2+\lambda s^2+q'^2+\lambda r'^2+e^{-2q}\cosh(2\sqrt\lambda r)+1\right]\mathrm d\theta . \tag{11}
\end{align}$$
All four smooth periodic functions are free as initial data. On a lifted local patch of the constraint surface the difference from the constrained ADM action is the time endpoint of the path integral of $\Theta_{\rm con}-4\kappa^{-2}\oint(s\delta q+d\delta r)$. On a smooth section over a star-shaped set of (6), take the straight-line homotopy from any constant reference data. This statement is before eliminating the momenta. On a general AdS space of fillings it asserts no vanishing of periods around unidentified vertical loops. In flat space the trace formula for the original polarization in §3 of the marked-surface calculation gives the global expression directly:
$$
\Theta_{\rm con,0}=\frac4{\kappa^2}\oint(s\,\delta q-r\,\delta d)\,\mathrm d\theta,\qquad W_0=-\frac4{\kappa^2}\oint rd\,\mathrm d\theta .
$$

For $\lambda>0$, eliminate $s=\dot q/\lambda$ and $d=\dot r$ and use $\tau=t/\ell$. One gets
$$
S_{\rm cyl}^{(2)}=\frac\ell{\kappa^2}\sum_{\sigma=\pm1}\int\mathrm d\tau\oint\mathrm d\theta\left[(\partial_\tau A_\sigma)^2-(A_\sigma')^2-e^{-2A_\sigma}-1\right] . \tag{12}
$$
These are two periodic Liouville theories. They involve opposite boundaries of a fixed real copy, not opposite chiralities of one boundary. At zero the equations are $\dot q=\dot d=0$, $\dot r=d$, $\dot s=q''+e^{-2q}$. The last source has nonzero mean; there is no stationary vacuum point analogous to the disk at $q=d=0$. Evolution in either case is simply $c\mapsto c+jt$ in (2), with conserved holonomy. For the two real actions this follows from $4\partial_u\partial_v A=e^{-2A}$ and uniqueness by the smooth wave difference estimate on compact slabs. Formula (6) then gives global smooth solutions, without a periodicity condition in time. The $\lambda\downarrow0$ assertion compares reduced histories on compact time intervals, not quotient spacetimes at fixed BTZ parameters.

## 4. Spatial realization of the marked data

The inverse (6) concerns boundary maps. It remains to check that the annular coordinate space is not larger than the space of spacelike constrained representatives. In flat space §4 of the marked-surface calculation gives the convex realization. In AdS there is a convenient construction on the ordinary BTZ sheet. Choose the cap slope $\beta=1/\lambda$ so that $k=0$. Use dimensionless arclength $s$ and write on the cover
$$
X(s,\theta)=\ell\frac{e^s P_R(\theta)+e^{-s}P_L(-\theta)}{\sqrt{-2P_R\cdot P_L}} . \tag{13}
$$
The surface is equivariant for the cyclic pair of holonomies. The normal plane of a chord in the ambient space has signature $(-,+)$. Projection to it of each endpoint derivative in $\theta$ preserves its positive squared norm, since the derivative is orthogonal to its own ray and projection subtracts a multiple of that ray. At equal $p_+=p_-$ and identity parametrizations the two projections are in the same spacelike cone. This follows already on the time-symmetric hyperbolic cylinder, where (13) runs along the normals to the axis. The two cones cannot interchange under continuous deformation of the positive exponents and increasing lifts. Hence the projected separation is spacelike and nonzero for all $s,\theta$.

There is also a curvature check. Along each chord the separation perpendicular to its tangent is $W=e^s a+e^{-s}b$ with spacelike vectors in the same cone in a parallel plane (the common prefactor is included in $a,b$). In its orthonormal basis write $W=|W|(\cosh\eta,\sinh\eta)$. Then
$$
\ell|K_{12}|=|\partial_s\eta|=\frac{2|\det(a,b)|}{e^{2s}a^2+e^{-2s}b^2+2a\cdot b}<1 .
$$
The first equality follows by differentiating the transverse unit tangent in the parallel plane. The strict bound follows from $|\det(a,b)|^2=(a\cdot b)^2-a^2 b^2$. Since $K_{11}=0$ along the geodesic, $\lambda+\det K>0$ everywhere.

The lifted surface is complete. On a compact fundamental interval in $\theta$, the transverse scale grows as $e^{|s|}$ at the two ends, with the tangent component of the angular derivative bounded (it is constant along each chord by the Jacobi equation and the unit-speed parametrization). Thus escape down an end has infinite length; the quotient has a compact middle. Completeness lifts. Project the surface to the static spatial hyperbolic plane of global AdS. This local diffeomorphism expands lengths because the omitted static direction is timelike. Path lifting by completeness gives a covering, hence a single graph over the simply connected plane. The equivariant graph therefore descends to an embedded annulus in the bridge quotient. In particular no second identification of the end lifts has entered.

### Repair of the end gauge

It would be insufficient to stop at (13). In the radial coordinate making the coefficient of the local ray exactly $1/x$, the chord end is $P_i/x+x C_{\rm chord}$ with $C_{\rm chord}$ proportional to the other ray. It need not have the right $K$ falloff. Use on each end the explicit spatial collar (13) of the disk calculation at $k=0$,
$$
X_*=P_i/x+\ell^2 x(P_i''/2-\mathcal M_i P_i/4) .
$$
Here $\mathcal M_i=-P_i''{}^2$ and the prime uses its own angle. Both ends being compared are equivariant and have $P_i\cdot C=-\ell^2/2$. In a smooth target conformal chart the two embeddings agree through first order in $x$ and differ by $O(x^2)$ with smooth coefficients. Indeed the compactified coordinates are smooth functions of $xX$ and $x$ near the ray. Interpolate the ambient vectors by a cutoff supported between $\epsilon$ and $2\epsilon$, constant on either side, and normalize the result to norm $-\ell^2$ by a positive scalar. This is equivariant. The squared norm differs from $-\ell^2$ by $O(x^2)$ in the transition. Its compactified embedding differs from the original by $O(\epsilon^2)$, its first derivatives by $O(\epsilon)$ and second derivatives by $O(1)$. The compactified tangent metric at the end is positive, so the interpolation stays spacelike for small $\epsilon$. The conformal shape formula $K^i{}_j=y\bar K^i{}_j-\bar\nu(y)\delta^i_j$, with $y$ a target defining function, gives $K^i{}_j=O(\epsilon)$ throughout the transition since both ends meet the boundary orthogonally in the conformal metric. Thus (1) of the surface calculation is preserved. On the new outer collar $K^i{}_j=O(x^2)$ as required. Completeness and the graph argument still apply.

This construction works for smooth families on a compact parameter interval, using a common transition radius. It leaves the normalized boundary rays and the marked holonomy fixed. The hyperbolic Gauss maps are developing isometries of the two complete metrics and have exactly these boundary maps, so the construction realizes (6) for each sign. It lifts arbitrary paths to the spatial constraints without imposing a time equation, as needed in (11).

### Stationary paths

For histories obtained by translating the centers as above, before repair the time variations of the two endpoints project to timelike vectors in the same future cone of the parallel plane. The projections preserve their timelike norms by the same null-ray argument. Their positive combination is timelike; projecting further orthogonally to the spacelike transverse separation preserves its future direction. Thus the family has positive lapse. For a spacetime lift use at each end the exact Bondi embedding of the translated rays,
$$
X_{\rm B}=P_i(u,\phi)/x-U_i(u,\phi),\qquad U_i=\lambda^{-1}\partial_u P_i,
\qquad u=t+x/\lambda .
$$
Indeed $U_i'=\mathcal N_i P_i$, $U_i^2=-1/\lambda$, $U_i\cdot P_i=U_i\cdot P_i'=0$. The spinor equations give $\partial_u U_i=\mathcal M_i P_i-P_i''$ up to the sign fixed by $P_i\cdot\partial_u U_i=1$; explicitly $\partial_u U_i=(\mathcal M_i/2)P_i-2Z_{i,+}'Z_{i,-}'{}^t=\mathcal M_i P_i-P_i''$. Thus the induced spacetime metric has $g_{u\rho}=-1$, $g_{u\phi}=\mathcal N_i$, $g_{uu}=\mathcal M_i-\lambda\rho^2$, $g_{\phi\phi}=\rho^2$. Expanding at fixed $t$ cancels the constant term between $P_i/x$ and $-U_i$. This end also agrees with (13) in the compactified first jet. Apply the same interpolation on a compact time slab, now including time derivatives. At the ideal end the compactified time direction is transverse to the cap with positive lapse there, so the small first-derivative change preserves that sign. The resulting local spacetime is a pullback of AdS with the fixed wall frame and satisfies the missing evolution equations. No claim that a chosen quotient is the unique maximal extension follows from the variational principle on this slab.
