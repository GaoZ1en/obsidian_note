# Einstein reduction on marked surfaces with funnel ends

Let $\Sigma$ be the interior of a compact connected oriented surface of genus $g$ with $n$ labelled boundary circles. Fix the marking, including the angular coordinate and clock on each circle. Divide by the connected proper deformations, not by changes of marking. Write $\Lambda=-\lambda\leq0$, $\kappa^2=16\pi G$, $\iota_{X_H}\Omega=-\delta H$. The spatial constraints will first be solved **locally in phase space**, without prescribing the global domain of a spacetime development. The sector used for the hyperbolic coordinates has
$$
-\tfrac12 R[h]=\lambda+\det K^i{}_j>0 . \tag{1}
$$
At zero curvature take the future-convex branch. There is no such curvature restriction on the cut identity below. At an asymptotically flat end the caps approach future null infinity at finite retarded time. Calling them Cauchy surfaces for an unspecified complete quotient spacetime would impose an additional assumption.

## 1. The spatial constraint surface

On a compact time slab use the [fixed-frame metric action](<Boundary charges and the flat limit on the disk.md>), (1)–(10), at every end:
$$\begin{align}
\kappa^2 S&=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+\sum_a\int_{\Gamma_{a,R}}(2\lambda R^2-\mathcal B_a)\,\mathrm du_a\,\mathrm d\phi_a\right],\\
g&=x^{-2}b+C,\qquad b=-\lambda\,\mathrm du^2+2\,\mathrm du\,\mathrm dx+\mathrm d\phi^2,\qquad \mathcal B=C_{ab}b^{ax}b^{bx}+\lambda b^{ab}C_{ab} .
\end{align}$$
Here $x=1/\rho$ and all six components of $C$ are smooth up to the circle. Use translated cap profiles $u=t+\beta x$, $\beta>0$, $\lambda\beta<2$, and no extra cap or joint action. Choose each $\phi$ so $\mathrm dx\wedge\mathrm d\phi$ is positive in the spatial frame convention of the [disk reduction](<Einstein action on the vacuum disk.md>). The measure in the wall action is positive at every end. The outward Einstein potential is $\delta\mathcal B+O(R^{-1})$, with no integration by parts along the wall. For the off-shell symmetry with $\dot F=Y'$, $\dot Y=\lambda F'$, $\xi=F\partial_u+(-\rho Y'+F'')\partial_\rho+(Y-F'/\rho)\partial_\phi$, each end contributes $\oint F(2\lambda R^2-\mathcal B)$ to $\kappa^2\alpha_\xi$ in addition to the bulk $\int\iota_\xi\mathbf L$. Interior cutoffs allow independent transformations. Hence $X_\xi\cdot\theta-\alpha_\xi$ has a sum of charges, not a difference between two future clocks.

The first-order extension of §§1–2 of the disk reduction uses only local identities. Keep $p^{ij}=\sqrt h(K^{ij}-K h^{ij})$ independent and the endpoint $G=2\int\sqrt h K$. The mixed curvature agrees with the geometric one up to $O(x^3)$ in each collar; this does not constrain velocities. Eliminating the multipliers gives $R[h]/2=-\lambda-\det K$ and $D_iK_{jk}=D_jK_{ik}$. In each geodesic collar, with $z^2=\beta(2-\lambda\beta)$ and $k=(1-\lambda\beta)/z$,
$$\begin{align}
h&=z^2\mathrm dx^2/x^2+(x^{-1}+l x+O(x^2))^2\mathrm d\phi^2, &
K^a{}_b&=k\mathbf1+x^2\begin{pmatrix}-D&B\\B&D\end{pmatrix}+O(x^3),\\
\mathcal M&=4l/z^2+2kD,& \mathcal N&=-B .
\end{align}$$
The frame is inward radial first. The trace-free quadratic coefficient follows from Codazzi. With unit rates for all clocks,
$$\begin{align}
S_{1,\rm con}^{\rm sub}&=\int\mathrm dt\big[\Theta_{\rm con}(\partial_t)-H\big],\qquad
\kappa^2\Theta_{\rm con}=\int_\Sigma p^{ij}\delta h_{ij}\,\mathrm d^2y+\delta G^{\rm sub},\\
\kappa^2 H&=\sum_a\oint(\mathcal M_a+1)\,\mathrm d\phi_a,\qquad
\kappa^2 H[Y,F]=\sum_a\oint[F_a(\mathcal M_a+1)+2Y_a\mathcal N_a] \,\mathrm d\phi_a . \tag{2}
\end{align}$$
The subtraction fixes a common energy convention per end; there need not be a vacuum disk filling of the whole surface. With no ends the Hamiltonian vanishes. A seam introduced for the calculation carries no independent wall Lagrangian.

### What Stokes' theorem leaves on a cut

Use the spatial moving frame $\mathscr A=\omega^a J_a+e^aP_a$ of (14) of the disk reduction, $[P_a,P_b]=\lambda\varepsilon_{ab}{}^cJ_c$, $\langle J_a,P_b\rangle=\eta_{ab}$, $\varepsilon_{012}=1$. The other pairings vanish. The two constraints and torsion equation give $\mathscr F_{ij}=0$. On a cut polygon $\mathscr A=G_c^{-1}\mathrm dG_c$, put $b_i=\delta_i G_c G_c^{-1}$. Then $\mathrm db_i=\operatorname{Ad}_{G_c}\delta_i\mathscr A$. On paired sides parametrized in the same direction let $G_c^+=\rho_e G_c^-$, with the plus side traversed in its induced boundary orientation. At a finite cutoff,
$$\begin{align}
\kappa^2\Omega(1,2)&=-2\int_\Sigma\langle\delta_1\mathscr A\wedge\delta_2\mathscr A\rangle\\
&=-2\sum_{\rm physical\ arcs}\int\langle b_1,\mathrm db_2\rangle
-2\sum_e\left\langle\rho_e^{-1}\delta_1\rho_e, b_2(e^-_{\rm end})-b_2(e^-_{\rm start})\right\rangle . \tag{3}
\end{align}$$
Indeed $b_i^+=\delta_i\rho_e\rho_e^{-1}+\operatorname{Ad}_{\rho_e}b_i^-$. The physical arcs have the Stokes orientation, $-\mathrm d\phi$ at an end. Use field-independent bundle transitions if several frame charts are needed. Only the sum is asserted to be antisymmetric, independent of the initial frame and finite in the limit. Dropping the second line's seam sum amounts to assuming a single-valued primitive for a general covariantly closed variation. Even a single cyclic holonomy need not permit it.

## 2. A pair of hyperbolic metrics and its tangent limit

There is a way to evaluate (3) without choosing polygon vertices. Let $J E_1=E_2$, $J E_2=-E_1$ on the oriented spatial frame. Work over $j^2=\lambda$, writing $[1](a+jb)=a$, $[j](a+jb)=b$. Use $\operatorname{tr}(J_a J_b)=\eta_{ab}/2$ in the real two-dimensional representation of $\mathfrak{sl}_2$. Put
$$
A(j)=(\omega^a-j e^a)J_a,\qquad S(j)=J K-j\mathbf1,\qquad
\widehat h(j)=h(S(j)\,\cdot,S(j)\,\cdot). \tag{4}
$$
The minus sign matters for the increasing spatial arguments. In time gauge $e^0=0$ the two noncompact coefficients of $A$ are $(-K_{i2},K_{i1})-j(e_i^1,e_i^2)$. They are a coframe since $\det S=\det K+\lambda$. The compact component $\omega^0$ is their spin connection: the noncompact part of flatness is the torsion equation, while the compact part is Gauss curvature $-1$. Both evaluations of $\widehat h$ are thus hyperbolic. At $j^2=0$ the real metric is the third fundamental form and the coefficient of $j$ satisfies the linearized hyperbolic equation. At each end $S_0^t S_0=z^{-2}\mathbf1$. Completeness follows from the collar and compactness of the core.

Write $C_*=kD-jB$. In the geodesic collar for $h$ one finds
$$\begin{align}
\widehat h_{xx}&=x^{-2}-2z^2 C_*+O(x),& \widehat h_{x\phi}&=2z(kB+jD)+O(x),\\
\widehat h_{\phi\phi}&=(zx)^{-2}+2l/z^2+2C_*+O(x).
\end{align}$$
The geodesic defining function for the boundary metric $\mathrm d\phi^2$ is $y=(x/z)(1-z^2 C_* x^2/2+O(x^3))$; the angle changes by $O(x^3)$. In particular
$$
\widehat h=\frac{\mathrm dy^2}{y^2}+\left(\frac1y+\frac{\mathbf m(\phi)}4 y\right)^2\mathrm d\phi^2,
\qquad \mathbf m=\frac{4l}{z^2}+2C_*=\mathcal M+2j\mathcal N . \tag{5}
$$
The displayed collar is exact in the transported coordinates: the angular scale solves the radial Jacobi equation $\partial_{\log y}^2 L=L$. Equivalently in a projective boundary chart $x_{\rm pr}$ for the developed hyperbolic plane, $\mathbf m=-2\{x_{\rm pr},\phi\}_{\rm Sch}$, as follows by normalizing $(1,x_{\rm pr})^t/\sqrt{x_{\rm pr}'}$ and differentiating twice. The scale in (5) can also be read off from the normal Jacobi field of this lift: with null curve $P$ normalized by $P'^2=1$ the hyperboloid is $P/y+y(P''/2-\mathbf m P/4)$, $-P''{}^2=\mathbf m$.

Let $\mathcal T_\partial$ denote marked hyperbolic metrics smooth in the compactified sense of (5), modulo diffeomorphisms isotopic to the identity relative to the ideal boundary. Use the same marking for both signs. The local target of (4) is
$$
\mathcal T_\partial\times\mathcal T_\partial\quad(\lambda>0),\qquad T\mathcal T_\partial\quad(\lambda=0). \tag{6}
$$
The natural coordinates are metrics with **parametrized** ideal circles. Replacing them by just the conjugacy classes of representations loses the angular data.

### Local lifting and proper gauge

Here is a local argument for (6), including the open condition involved. In a neighborhood of a realized pair choose smooth representative metrics in the same fixed geodesic boundary gauges, for instance by the marked pants construction below. Transport the collar coordinates back by the fixed identifications at the reference pair. Choose oriented coframes agreeing at leading order with the original coframes $S(j)e$; the relative rotations needed for the geodesic frames are constant at leading order followed by $O(x^2)$. Keep these frame choices fixed in the comparison. On compact sets use the positive square root relative to the reference metric. The resulting Cartan connections differ from the reference by $O(x)$ in coordinate components at every end. The same statements over the dual numbers mean a representative metric and its first variation. Split the flat connection back into $\omega-j e$. On the compact part a small perturbation of $e$ is still spacelike of rank two. At infinity the leading spatial coframe is unchanged, $e^0_i=O(x)$; a common Lorentz boost of size $O(x^2)$ restores time gauge. Differentiating the boost costs at most $O(x)$, so the mixed $K$ has the original leading part up to $O(x^2)$. Torsion gives symmetry of $K$. After imposing the spatial geodesic gauge, (2) applies; the end multipliers can be chosen as in §2 of the disk reduction. The boost changes the two hyperbolic coframes by a small flat-connection gauge, hence only by proper reparametrization and rotation as described next.

In a nondegenerate hyperbolic coframe a connection gauge $D_A\chi$ is a diffeomorphism plus a rotation: solve $\iota_v A^{1,2}=\chi^{1,2}$ and use $\mathcal L_v A=D_A(\iota_v A)$ by flatness. A gauge $O(x^2)$ has $v=O(x^3)$. Conversely, for a relative-boundary reparametrization between fixed-leading collars with no linear term in the compactified metric, comparing the tangential, mixed and radial components forces its deviation from the identity to be $O(x^3)$; the coframe rotation is $O(x^2)$ after fixing the leading frame. Thus an infinitesimally trivial pair is a pair of connection gauges of precisely this size. Splitting back, the translation part is $b\nu+v^i\partial_i X$ in a local development. Its variations of $h,K$ are
$$
2bK+\mathcal L_vh,\qquad D_iD_jb+b(K_i{}^m K_{mj}-\lambda h_{ij})+(\mathcal L_v K)_{ij},
$$
with $b=O(x^2)$, $v^i=O(x^3)$. These are proper constraints. The frame rotation has no metric effect. Conversely proper deformations act trivially on (6) along paths staying in (1). Locally the same argument integrates: close gauge transformations can be interpolated near the identity while keeping the coframes nondegenerate and the physical plane spacelike. At the dual point the diffeomorphism and its first variation give exactly the equivalence in the tangent bundle. References to close representatives here use a local slice of marked hyperbolic metrics; no quotient by large isotopies of the end markings is implicit.

This proves a local reduction in the indicated open sector. Splitting **arbitrarily distant** independent Cartan connections need not give a spacelike coframe. A global surjectivity or connected-fiber statement for all AdS topologies does not follow from this argument.

## 3. The form and the action for $2g-2+n>0$

For real hyperbolic data define $\mathfrak b(1,2)=\int_\Sigma\operatorname{tr}(\delta_1 A\wedge\delta_2 A)$ in the preceding collar frames. The variations are $O(x)$, and gauges $O(x^2)$ pair to zero by flatness and Stokes. Thus it descends. By the trace convention,
$$
\boxed{\quad \Omega=\frac4{\kappa^2}[j]\mathfrak b,\qquad
H=\frac1{\kappa^2}[1]\sum_a\oint(\mathbf m_a+1)\,\mathrm d\phi_a .\quad} \tag{7}
$$
Indeed the $j$ coefficient of the trace is $-\tfrac12\langle\delta_1\mathscr A\wedge\delta_2\mathscr A\rangle$. This is the ADM kinetic term of (3), not an assumption that arbitrary flat connections are gravity. For positive $\lambda$ the symplectic form is $2\ell(\mathfrak b_+-\mathfrak b_-)/\kappa^2$; at zero it is the tangent lift multiplied by $4/\kappa^2$.

Cut the compact core into hyperbolic pants along $3g-3+n$ interior cuffs. Denote their dimensionless lengths and displacements by $L_i>0,\tau_i\in\mathbb R$. We fix the sign of $\tau$ below. For the $a$-th funnel let the length at its base be $2\pi p_a>0$. Choose seam feet for the origins of the angular coordinates. On that funnel use an increasing real lift $f_a(\phi+2\pi)=f_a(\phi)+2\pi$; the projective chart on the gap between the two fixed points is $x_{\rm pr}=e^{p_a f_a}$. Thus
$$
m_a=p_a^2 f_a'^2-2\{f_a,\phi\}_{\rm Sch} . \tag{8}
$$
The shift of $f_a$ relative to the feet is retained. For fixed lengths the hexagons obtained by cutting each pant along its perpendicular seams are determined by their three alternating side lengths. Gluing their doubles and attaching the model funnels gives precisely the additional twist and ideal-boundary parametrization variables. The marking lifts displacements through full turns. See [Alekseev–Meinrenken, arXiv:2401.03029v1, PDF and printed p. 35, (57)](https://arxiv.org/pdf/2401.03029v1#page=35). Their trumpet and surface symplectic formulas are on [p. 36, (60)–(61)](https://arxiv.org/pdf/2401.03029v1#page=36) and [pp. 38–39, (62)–(63)](https://arxiv.org/pdf/2401.03029v1#page=38). We fix all signs directly in our spatial orientation and use a reflection to check the length-length components.

In these coordinates the real form is $\mathfrak b=\delta\mathfrak a$, with
$$
\boxed{\quad \mathfrak a=\frac12\sum_i\tau_i\,\delta L_i+
\frac14\sum_a\oint\left(p_a^2 f_a'\delta f_a+\frac{\delta f_a''}{f_a'}\right)\mathrm d\phi_a .\quad} \tag{9}
$$
To verify the normalization on an end put $V=\delta_1 f/f'$, supported as a deformation on its collar, $\delta_1 p=0$. The physical parameter is $Y+jF$. Equations (2), (5) and (7) give $\mathfrak b(1,2)=-\tfrac14\oint V\delta_2 m$. Equivalently apply (15) of the disk reduction to a deformation cut off before the interior, so there is no holonomy variation on the inner portion. In the curl of the first funnel term of (9), integration by parts gives $-\tfrac14\oint V\delta_2(p^2 f'^2)$, **including** the $\delta_2 p$ term. For the second write $l_i=\delta_i\log f'$, $a=f''/f'$; its curl is $\tfrac14\oint(l_1'l_2-l_2'l_1)$. Since $l_1=V'+aV$ and $\delta_2\{f,\phi\}_{\rm Sch}=l_2''-a l_2'$, this gives the remaining contraction.

On an interior collar take coordinates $(v,x_c)$ with $\mathrm dv\wedge\mathrm dx_c>0$, $x_c\sim x_c+1$, and use a flat gauge $A=L H_c\,\mathrm dx_c$, $\operatorname{tr}(H_c^2)=1/2$. Positive twist pulls back by $x_c\mapsto x_c+\tau\eta(v)/L$, with $\eta$ increasing from zero to one. Its tangent in this gauge is $H_c\eta'\mathrm dv$. Pairing with any variation gives $\tfrac12\delta L$ since the Cartan component integrated around the circle differentiates the translation length. Gauge terms supported off the seams of this collar do not affect the pairing. Thus $\mathfrak b(\partial_\tau,\cdot)=\delta L/2$. The expression in (9) uses this twist sign, not a sign inferred from the order of coordinates in another convention.

The possible difference now annihilates every $\delta f_a$ and $\partial_{\tau_i}$. Closedness makes it a form of the lengths alone. At zero twists and identity boundary markings reflect each pant across its seams and each funnel across the marked diameters. This gives a fixed orientation-reversing involution of the marked model preserving the entire length section. It is anti-symplectic for the trace integral: the orientation of integration reverses and the reflection of the frame preserves the trace pairing. Its fixed family is isotropic. The curl of (9) also vanishes there, which proves equality on all pairs of variations. This argument does not rely on realizing length changes by disjointly supported metric variations.

### A free field on each funnel

Set $u=\log f'+p(f-\phi)$ on a single end. This is periodic and unrestricted at fixed $p>0$. In fact $v=e^{p(f-\phi)}$ obeys $v'+pv=p e^u$, so
$$
v(\phi)=\frac{p}{1-e^{-2\pi p}}\int_{\phi-2\pi}^\phi e^{-p(\phi-s)+u(s)}\,\mathrm ds>0,\qquad f=\phi+p^{-1}\log v .
$$
Then $m=(p+u')^2-2u''$. Substituting $\delta u=\delta\log f'+p\delta f+(f-\phi)\delta p$ and integrating by parts gives
$$\begin{align}
4\mathfrak b&=2\sum_i\delta\tau_i\wedge\delta L_i+\sum_a\oint(\delta u_a'\wedge\delta u_a+2\delta p_a\wedge\delta u_a)\,\mathrm d\phi_a,\\
\kappa^2 H&=[1]\sum_a\left[2\pi(1+p_a^2)+\oint (u_a')^2\,\mathrm d\phi_a\right]. \tag{10}
\end{align}$$
For instance the term proportional to $\delta p$ in $\oint\delta u'\wedge\delta u$ is $2\oint(f'-1)\delta p\wedge(\delta\log f'+p\delta f)$; adding $2\oint\delta p\wedge\delta u$ leaves $2p\oint f'\delta p\wedge\delta f$. The zero mode of $u$ is paired with $p$. The nonconstant modes have the invertible derivative pairing on zero-mean tests. These and the cuff pairs give weak nondegeneracy, including after the tangent lift. In formulas with $[1]$ or $[j]$ **all** the displayed hyperbolic variables are taken over the algebra, with positive real lengths in both evaluations or positive base lengths at zero.

One local Hamilton action, modulo a time endpoint, is therefore
$$
S_{\rm red}=\int\mathrm dt\left\{\frac1{\kappa^2}[j]\left[2\sum_i\tau_i\dot L_i+\sum_a\oint(u_a'+2p_a)\dot u_a\,\mathrm d\phi_a\right]-H\right\} . \tag{11}
$$
For a contractible lifted patch of constrained data let $\vartheta$ denote its displayed kinetic one-form. The omitted endpoint is $[W]_i^f$, $W(D)=\int_{D_*}^D(\Theta_{\rm con}-\pi^*\vartheta)$ on that patch, by (7)–(10). The integral includes the cap term of (2). No assertion about periods after an unmarked quotient is made. The Hamilton equations give constant $L_i,\tau_i,p_a$ and $\dot u_a=j(p_a+u_a')$. Indeed the zero mode comes from varying $p_a$, and varying $u_a$ gives $\dot u_a'+\dot p_a=j u_a''$. There is no bulk force on a cuff. Variation of a zero mode is nevertheless physical.

### The original flat endpoint polarization

At $\lambda=0$ let $v$ denote the tangent to the base hyperbolic metric in (6). In fact $4\mathfrak b(v,\delta_{\rm base})/\kappa^2$ is the **original** one-form in (2), not only a primitive with the right derivative. The base connection is $\omega$, and the tangent connection is $-e$. They give
$$
4\mathfrak b(v,\delta_{\rm base})=4\int_\Sigma\operatorname{tr}((-e)\wedge\delta\omega)=2\int_\Sigma\delta\omega^a\wedge e_a=\kappa^2\Theta_{\rm con,0} .
$$
The last equality uses $p^{ij}\delta h_{ij}\,\mathrm d^2y=-2\omega^a\wedge\delta e_a$ and $2\sqrt h K\,\mathrm d^2y=2\omega^a\wedge e_a$. In this pairing $-e$ has a fixed leading frame variation: the leading rotation of $J K-j\mathbf1$ has derivative $z$ at zero. Remove it by a constant compact rotation on each collar, continued into the interior. The change pairs by a boundary term proportional to $\oint\delta\omega^0_\phi=O(x)$, so its limit is zero. The remaining tangent and base variations are $O(x)$, as required for $\mathfrak b$. This argument does not use a single-valued primitive of either connection variation.

For example a cuff contributes $2(v_\tau\,\delta L-v_L\,\delta\tau)/\kappa^2$. A funnel gives $2\kappa^{-2}\oint[(v_u'+v_p)\delta u-v_u\delta p]$ by (10), and the energy sees only the base. At fixed smooth marked data on compact time intervals the split evaluations of (10)–(11) have the regular tangent limit. These statements concern reduced coordinate patches; taking a global limit of an AdS quotient or of its Cauchy domain is a different question.

## 4. A global spatial filling on the future-convex flat branch

At zero curvature one can go beyond the small lifting argument. Take the marked surface of (6), with genuinely hyperbolic funnel monodromies if there are ends, and a tangent vector. This argument also works for a hyperbolic cylinder. We construct an equivariant strictly spacelike surface with $K>0$, and compare all such fillings **as spatial constraint data**. No global quotient of all of Minkowski space by the affine holonomy is needed.

### From the tangent hyperbolic structure to affine data

For a constrained surface the unit future normal $\nu$ has pullback metric $h(K\cdot,K\cdot)$. Its lift is a local isometry from a complete simply connected surface to $\mathbb H^2$, hence a diffeomorphism. We can use $\nu$ itself as parameter. The real holonomy is then the Lorentz holonomy $\Lambda_\gamma$ of this complete metric. To fix the dual sign, let $J_X=X^aJ_a$ in the moving-frame convention. The map
$$
(\Lambda,X)\longmapsto(1-jJ_X)\Lambda,\qquad j^2=0,
$$
is a homomorphism of the affine group to the tangent Lorentz group. Its left Maurer–Cartan form is $\omega-j e$. Thus the derivative of the marked holonomy specifies a translation cocycle $t_\gamma$ by $\delta\Lambda_\gamma\,\Lambda_\gamma^{-1}=-J_{t_\gamma}$; a change of first-order target frame changes it by a coboundary. Conversely this is the affine holonomy of the spatial frame equation. The representation records no independent central winding here; the marked developing maps do.

Choose a normalized developing family of the marked hyperbolic metrics, and use angular coordinates for the projective line at infinity of $\mathbb H^2$. On a lifted end denote its boundary values to first order by $f+j h_b$. These map the lifted angular line to a gap, not to the entire circle. The data consist of these maps including the marking, and the holonomy with its first variation. To see sufficiency, the real developing isometry identifies the universal cover with $\mathbb H^2$. Two normalized developing families with equal holonomy and end values to first order differ to this order by a vector field on the cover which descends and is zero at the boundary: subtract their developing variations and pull back by the inverse derivative of the real development. This is precisely an infinitesimal proper reparametrization. For the background retain the marked identification of the cover throughout; this also retains the chosen lifts at the funnels.

In target Minkowski coordinates write $p(f)=(1,\cos f,\sin f)$, $e(f)=\partial_f p$, $P=p(f)/f'$. At the vacuum angle zero the positive spatial frame has the **inward** radial direction and increasing angular direction. Accordingly the generator $-J_X$ in ambient coordinates acts on a null direction with angular velocity $X^0-X^1\cos f-X^2\sin f=-p(f)\cdot X$. This follows by applying the frame brackets to $(1,-1,0)$ in the inward frame at angle zero and rotating. In particular the tangent developing map of (4) has displacement $-p\cdot B_0$: to first order its hyperboloid point is $\nu-jJ_X\nu$, and at the boundary $X-z\nu\to B_0$ while $J_\nu\nu=0$. This verifies which tangent displacement is specified by the affine construction, not just its Schwarzian derivative.

### Ends and the support function

On a fundamental interval of each funnel use the explicit end of the disk calculation in the form
$$\begin{align}
B_0&=h_b e_0-\frac{h_b'}{f'}e+\frac1{f'}\left(\frac{h_b'}{f'}\right)'p,\qquad
\mathcal M=-P''{}^2,\\
X_*&=P/x+B_0+z^2x(P''/2-\mathcal M P/4) . \tag{12}
\end{align}$$
The equations $p\cdot B_0=-h_b$, $B_0'\parallel P$ determine $B_0$ uniquely by differentiating twice. Under a deck transformation $P\mapsto\Lambda_\gamma P$; the tangent action on $h_b$ therefore gives $B_0\mapsto\Lambda_\gamma B_0+t_\gamma$. Thus (12) extends equivariantly. The end has $K=z^{-1}\mathbf1+O(x^2)>0$. Its Gauss map compactifies as an orientation-preserving local diffeomorphism at the ideal circle: the direction is $f$, the inverse radius has leading factor $z f' x$ in the target, and the map intertwines the given peripheral transformations. It identifies a smaller collar with a collar of the prescribed hyperbolic end, using the same ideal parametrization. This identification can be extended into the marked surface by a collar isotopy. For $n=0$ simply omit the construction of ends.

On the Gauss plane with metric $g_H$ put $s=-\nu\cdot X$. The equations for a normal parametrization are
$$\begin{align}
s(\Lambda_\gamma\nu)&=s(\nu)-(\Lambda_\gamma\nu)\cdot t_\gamma,\\
X&=s\nu-\nabla^H s,\qquad \mathrm d X=\mathsf B\,\mathrm d\nu,\qquad
\mathsf B=s\mathbf1-(\nabla^H)^2s . \tag{13}
\end{align}$$
Indeed $\nu\cdot\mathrm dX=0$ fixes the tangential part of $X$, and the two normal terms in its derivative cancel. The Hessian endomorphism of a linear ambient function on the hyperboloid equals the function times the identity, so $\mathsf B$ descends. For $\mathsf B>0$ the induced metric is $g_H(\mathsf B\cdot,\mathsf B\cdot)$ and $K=\mathsf B^{-1}$. Equation (12) gives $\mathsf B=z\mathbf1+O(x^2)$ on the ends.

First extend the prescribed support functions inward by a partition of unity on the quotient: (13) is an affine transformation law, so affine combinations summing to one respect it. Add a large positive invariant constant $C$ over the compact part to make $\mathsf B$ positive. It is important not to change the required end radius $z$. Where the original $\mathsf B\geq z\mathbf1/2$, keep $C$ for a while and then replace it by $C\chi((r-r_0)/T)$, $r$ the hyperbolic distance along the model funnel, $0\leq\chi\leq1$ identically one below zero and zero above one. The envelope's Hessian has eigenvalues $C\chi''/T^2$ and $C\tanh r\,\chi'/T$. For $T$ sufficiently large their absolute values are below $z/4$. The added zeroth-order term is nonnegative, so convexity holds through the entire transition. This gives a smooth positive filling identical to the prescribed ends sufficiently far out. The choices can be made uniformly over compact smooth parameter intervals. The induced metric is complete. The lifted immersion is embedded: projection along a fixed timelike direction to the Euclidean plane expands lengths, so finite-length paths lift by completeness; the covering of the plane has one sheet.

### Fibers

Match normalized affine holonomies, end data and markings for two such fillings. In the common Gauss parametrization the support functions then differ by a single invariant function. At each end this difference is $O(y^2)$, smoothly with derivatives in compactified coordinates. In detail, in the spatial geodesic gauges the two expansions have the same $P,B_0$. Their coefficients of $x$ differ by a multiple of $P$ by (10) of the disk reduction. In the normals, $\nu=P/(zx)+x(C_1/z+D P)+O(x^2)$, so the angular coordinates of their Gauss maps differ by $O(x^3)$ and their inverse radii by $O(x^3)$. Matching the Gauss maps changes the parameters by $O(x^3)$. Consequently the immersion difference at fixed normal is $x aP+x^2 V+O(x^3)$ with $P\cdot V=0$: the original quadratic coefficients obey this identity by the radial norm and the angular shift only adds a multiple of $P'$. Contracting with $\nu$ proves the estimate.

Linear interpolation preserves (13) and positivity of $\mathsf B$. An $O(y^2)$ change has hyperbolic gradient and Hessian $O(y^2)$ in orthonormal frames, so it preserves the allowed collar. Its normal lapse is the change in $s$ and its tangential velocity is $-\mathsf B^{-1}\nabla^H\delta s$, of coordinate order $O(y^3)$. This is a proper deformation. The remaining parameter change is isotopic to the identity relative to the ends by the marking. Thus on this future-convex **spatial** branch every marked tangent datum is realized and its fiber is connected within the branch. The argument neither divides by additional large diffeomorphisms nor classifies nonconvex representatives or maximal extensions of the resulting spacetime.

### Lifting extrema with positive lapse

For equal future clocks the solution of (11) acts on the end maps by $h_b(t)=h_b(0)+t f'$ in angular coordinates. The affine holonomy stays fixed: the increment $f'$ transforms by the derivative of the target angular map under each deck transformation. Instead of (12) take the exact flat Bondi end $X=\rho P+B_0[h_b(0)+u f']$, $u=t+\beta x$. It is equivariant and induces the flat Bondi metric of (13) of the boundary calculation. At fixed normal, the time derivative of its support is $-\nu\cdot\partial_t X$, since changing the surface parameter only adds a tangent vector. As $P\cdot\partial_t B_0=-1$ this is $1/(zx)+O(1)>0$ near the end. On any compact slab the end can be chosen uniformly. Extend the initial support to the interior and evolve that extension by adding $t-t_i$ on the core. Blend with the prescribed time-dependent end by a time-independent invariant cutoff in the Gauss plane, in a region where the end derivative is positive. Thus $\partial_t s>0$ everywhere. The same constant and slow cutoff construction above restores $\mathsf B>0$ uniformly, without changing $\partial_t s$. The resulting family has positive lapse and the affine holonomy is independent of time. Pulling back the ambient metric therefore gives a genuine flat solution descending to the slab. This use of an ordered family is unnecessary for lifting arbitrary constrained histories.

## 5. What an observer on one funnel cannot determine

On the time-symmetric AdS slice of a one-holed torus, take a pair of pants with lengths $(2\pi p,L,L)$ in curvature $-1$ units, twist the equal cuffs by $\tau$ and attach the fixed funnel. The physical spatial metric is $\ell^2$ times the hyperbolic metric. The unwrapped exterior chord between $\pm\theta$ has
$$
\mathcal L=2\log\frac{\sinh(p\theta)}{p\sin\theta},\qquad \zeta=\partial_{b_0}\mathcal L=\partial_{b_0}\zeta=0,
$$
independent of $(L,\tau)$. This branch is not required to minimize over windings. Its second endpoint limit is not the disk limit. The time-symmetric locus by itself is isotropic, not a second phase space for the conjugate pairs. In (7)–(9) the two signs are independent locally, and the interior part is $\ell\sum_\sigma\sigma\,\delta\tau_\sigma\wedge\delta L_\sigma/\kappa^2$. This identifies exactly what the exterior branch has missed.

There is also a direct measurement protocol for the parameters. For one real hyperbolic copy write normalized projective lifts $Z$ with $\det(Z,Z')=1$ and use the absolute determinants of endpoints transported in a specified homotopy class. Ratios of four such determinants are projective cross ratios; the endpoint scales cancel. Given three distinct reference directions these ratios reconstruct every available direction in that target frame. Comparing the directions and their translates for each generator fixes its projective matrix by the images of three distinct points. An interior length follows from $2\cosh(L/2)=|\operatorname{tr}\rho(\gamma)|$. In a frame with the cuff endpoints at $0,\infty$, an adjacent disjoint axis with endpoints $a,b$ on the same half-line meets its common perpendicular to the cuff at cuff height $\sqrt{ab}$: the perpendicular is the circle centered at zero orthogonal to the semicircle with endpoints $a,b$. Differences of log heights give the offsets of the seam feet, with sign and lifts fixed by the marking. The same reference foot on a funnel fixes the origin for $p f=\log|x_{\rm pr}|$. This reconstruction uses arcs probing the interior, not only exterior return arcs. When the determinants are read as AdS lengths and twists one needs the appropriate spacelike geodesic branches to exist in the chosen development. It does not identify the Fenchel–Nielsen displacement of a cuff with parallel transport of a clock along one open chord.

### The geometric meaning of the free field and the interior pairs

In a funnel axis frame take the foot of the chosen seam at height one and use $x_{\rm pr}=e^{pf}$. The two fixed lines have thus been scaled relative to each other. The normalized vector $Z=(e^{-pf/2},e^{pf/2})^t/\sqrt{pf'}$ and the attracting vector $Z_\infty=(0,1)^t$ obey
$$
u(\phi)=-2\log|\det(Z(\phi),Z_\infty)|-\log p-p\phi ,\qquad u=\log f'+p(f-\phi) . \tag{14}
$$
Equivalently use the logarithm $A_N(\phi,\phi_*)$ of the absolute determinant divided by two for the chord from $\phi$ to the $N$-th translate of $\phi_*$ on this lifted end. For large positive $N$ it is
$$
A_N(\phi,\phi_*)=\log\frac{\sinh[p(2\pi N+f(\phi_*)-f(\phi))/2]}{p\sqrt{f'(\phi_*) f'(\phi)}} .
$$
Thus the large-winding slope is $\pi p$, and
$$
u(\phi)-u(\psi)=-p(\phi-\psi)-2\lim_{N\to\infty}\big[A_N(\phi,\phi_*)-A_N(\psi,\phi_*)\big] . \tag{15}
$$
The error is $O(e^{-2\pi p N})$ on bounded lift intervals. These are renormalized branch lengths, not distances minimized over images. A common shift of $f$ changes $u$ by a constant and leaves every same-funnel determinant unchanged. The seam normalization in (14), or a measurement relative to another axis, is therefore needed for the zero mode paired with $p$ in (10).

For an interior cuff the distinction between the two notions of twist can be made quantitative. In AdS diagonalize the two holonomies, writing the factors as $\operatorname{diag}(e^{-L_\sigma/2},e^{L_\sigma/2})$ in frames adapted to the same oriented generator. On the ordinary axis sheet they translate $X(s)=\ell\operatorname{diag}(e^{-s},e^s)$ by $\mathcal L_c=(L_++L_-)/2$ in dimensionless arclength. The timelike and spacelike normals with off-diagonal entries $(-1,1)$ and $(1,1)$ respectively are constant ambient vectors and hence parallel. The deck map multiplies the two off-diagonal entries by $e^{-(L_+-L_-)/2},e^{(L_+-L_-)/2}$. Comparing the transported clock after closing by the **inverse** deck map therefore gives the signed rapidity $\zeta_c=(L_--L_+)/2$ in this frame. Whenever the axis belongs to the chosen spacetime the physical length is $\ell\mathcal L_c$. Otherwise these are invariants of the developed holonomy, not a claim about the existence of a closed geodesic in a restricted time slab. The contribution of (9) is exactly
$$
\Omega_c=\frac\ell{\kappa^2}\left[\delta(\tau_+-\tau_-)\wedge\delta\mathcal L_c-\delta(\tau_++\tau_-)\wedge\delta\zeta_c\right] . \tag{16}
$$
Thus the closed length and normal boost are two commuting configuration variables. Their momenta are combinations of the **gluing** displacements. Varying a gluing displacement alone keeps the conjugacy class, hence both closed readings, fixed.

At zero curvature write $L(j)=L_0+jL_1$ and choose the unit spacelike invariant vector $n_c$ so the Lorentz generator is $-J_{n_c}$, $\Lambda=\exp(-L_0 J_{n_c})$. Pair $\delta\Lambda\,\Lambda^{-1}=-J_{t_\gamma}$ with $-J_{n_c}$ in the trace. Variations of the conjugating frame drop out because $J_{n_c}$ centralizes $\Lambda$. This gives $L_1=n_c\cdot t_\gamma$, independent of a change of affine origin. The limit of $-\ell\zeta_c$ is the signed axial translation, while $\mathcal L_c$ tends to the boost length. This computation uses a single conjugacy class and no exchange of a cutoff and a curvature limit.

The cyclic case has no pants and no reference foot. The two end translations have a common stabilizer. The [annulus calculation](<Geodesic reduction on the two-ended annulus.md>) removes it using one family of opposite-end chords.
