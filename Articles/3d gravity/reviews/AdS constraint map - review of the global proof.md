# The AdS constraint map: review of the global proof

The line numbers and unlettered equations refer to [Global realization and connected fibers of the AdS constraint map](<../Global realization and connected fibers of the AdS constraint map.md>), the 280-line version with SHA-256 prefix `5ad56875d4f17bf9`. The question is whether the negative-intrinsic-curvature sector of the **spatial** constraint surface realizes the marked product and has connected proper fibers. The boundary problem is that of [the marked-surface calculation](<../Einstein reduction on marked surfaces with funnel ends.md>), §§1–2, with finite prescribed slopes and smooth compactifications. The two reference developing maps, not just their holonomies, are fixed.

**Verdict.** I find the claim correct on this domain, with local additions to the proof. The most important omission is the passage from local graph uniqueness to uniqueness on a complete noncompact surface (lines 188, 253). There is a direct comparison proof below. Lines 160–176 also need a time-continuity argument for a supremum not necessarily attained. The compactness argument for (22) works with these details; §3 below gives a different proof with a uniform power bound. Neither a second determinant inequality nor an assumption on the smooth ideal jets of the maximal surface is needed.

The result is a bijection of the indicated quotient with the marked product. This audit does not prove a global smooth choice of section, contractibility of a fiber, a statement about other curvature sectors, or a spacetime extension theorem. The separate symplectic and Hamiltonian calculations are not consequences of a set-theoretic bijection.

## 1. Finite-time preservation and continuation

[Smoczyk, arXiv:1107.1836v1, PDF/printed pp. 1–2, Theorems 1.1–1.2](https://arxiv.org/pdf/1107.1836v1#page=1) assumes a closed initial manifold and, for convergence in dimension two, $|ab|<1$ in radius units. The estimate in [Lemma 3.6, p. 12](https://arxiv.org/pdf/1107.1836v1#page=12) is an angle estimate. Neither result proves the noncompact assertion used here.

### First exit at infinity (lines 132–176)

Take the maximal smooth solution obtained by uniform local construction, requiring on **each already existing compact time interval** equivalence of the metrics and finite bounds on $|\nabla^j B|$ for every fixed $j$. Intrinsic bounded geometry alone is not the definition of this class. In the moving orthonormal frames of (18), the time derivative of the matrix of $B$ is just the matrix of (12), since the frame correction commutes with $B$. It is uniformly bounded on such an interval. The ordered eigenvalues are Lipschitz functions of a symmetric matrix in operator norm. Thus $s\mapsto\sup_x\Delta(x,s)$ is continuous even if the supremum escapes to infinity.

The signs in (13) pass an independent check. With $[\nabla_1,\nabla_2]e_2=K_I e_1$, the covariant commutator on $II_{12}$ gives $-K_I(a-b)$. The second derivative of the larger eigenvalue contributes $-2P(PY^2+QZ^2)/(a-b)$ in the angle equation. Combining it with the spectral second derivative of the speed and the chain rule cancels $X^2$ and gives
$$
 (\partial_s-L)\alpha=PQ(1+ab)(a-b)-\Theta
 -2PQ\frac{1+ab}{a-b}(P Y^2+Q Z^2).
$$
In particular the gradient sign is governed by $1+ab$, not $1-ab$. At an umbilic a barrier touching $\alpha$ from above also touches the smooth lower support $\Theta/2$ from above. A strictly positive upper barrier for $\Delta$ cannot touch there.

Apply the exhaustion comparison of line 176 on every closed subinterval before a possible first exit of the supremum. The Hessian of the initial exhaustion remains bounded there by the connection variation formula and the solution class just specified. On the cover the quotient exhaustion is not proper; the smoothed initial distance used in the draft works. Pass to the exit time by continuity. For a finite exit $S$ one obtains
$$
 \sup\Delta(S)\leq\arctan(e^{2S}\tan d_0)<\pi/2,
$$
a contradiction. This is not a time-independent lower bound for $1+\det B$. Equations (14)–(15) instead imply, with $M=\tan\max(M_0,\pi/4)$,
$$
 e^{-M\|\Theta_0\|_\infty} I_0\leq I_s\leq e^{M\|\Theta_0\|_\infty} I_0,
$$
by integrating $2M\|\Theta_0\|_\infty e^{-2s}$. Completeness is available before any uniform high derivative estimate at the putative terminal time.

### Global uniqueness without a global normal tube (lines 186–190, 253)

The short-time construction needs a parametrized normal graph, not injectivity of a normal exponential on a tube about the whole image. At zero its scalar evolution has linearization $L_0-2$. The linear Cauchy inverse on zero-initial-data uniform Hölder spaces is bounded on short intervals by the sup estimate and initial and interior Schauder estimates on uniformly controlled charts. Exhaustion for the linear problem need impose no data at infinity. The residual of $s\Theta_0$ is $O(\tau^{1-\gamma/2})$ in $C^{\gamma,\gamma/2}$ on $[0,\tau]$ by smooth bounded initial jets. The contraction and the removal of the bounded tangential velocity then give a normal solution. Uniqueness of the scalar equation on individual small balls **without lateral data** would not prove uniqueness of the normal solution.

For the latter, lift two solutions from the same initial immersion to the same AdS time cover. In a single fixed static frame each is an entire graph: the spatial projection expands lengths, so finite-length paths lift to their endpoints by completeness. The target plane is simply connected. The inverses are smooth in time by the local inverse theorem and uniqueness of each inverse. With the same initial time lift their height difference satisfies
$$
 |u_1(s,P)-u_2(s,P)|\leq\frac{2\pi S}{\cosh r(P)},\qquad 0\leq s\leq S,
 \tag{A}
$$
since $|(u_i)_s|=|\Theta_i|w_i/N\leq\pi/N$. No uniform lower bound on either $w_i$ at infinity has been used.

A positive maximum of $u_1-u_2-\varepsilon s$ is therefore attained in space and at positive time. There $Du_1=Du_2$ and $D^2u_1\leq D^2u_2$. The equation is independent of the height. At fixed gradient, (17) makes the second form increasing in the Hessian with a fixed induced metric, and the derivative of the trace of $\arctan B$ is positive on positive semidefinite increments. Hence $(u_1)_s\leq(u_2)_s$, contradicting the time inequality at the maximum, also if it is at $S$. Exchange the two graphs. Their parametrizations differ by a family of diffeomorphisms whose time derivative must vanish because both velocities are normal. This proves uniqueness. For just the pointed umbilic limit in line 253 there is an even shorter check: (14) with $d_0=0$ forces $\Delta\equiv0$, then Codazzi and (12) give the stated parallel family.

### Regularity at a possible terminal time (lines 190–206)

There is no circular tilt estimate. In the fixed frame of a backward cylinder, $I\leq g_{\mathbb H}$ implies $|II|_{\rm op,g_{\mathbb H}}\leq M$. Solving (17), using $|Du|<1/N$ and $|DN|\leq N$, gives
$$
 |D^2 u|_{\rm op,g_{\mathbb H}}\leq \frac{M+3}{N}.
$$
Choose this frame at the final center with $Du=0$ and keep it fixed at earlier times. Spatial interpolation with the height speed bound gives $|Du(s)-Du(s-d)|\leq C\sqrt d$ on a smaller ball. Shrinking the ball and time depth makes the gradient uniformly small on the cylinder. For a variation $H$ of the coordinate Hessian the graph speed has derivative
$$
 D_{D^2u} (\Theta w/N)[H]=\operatorname{tr}\big((1+B^2)^{-1} I^{-1} H\big).
$$
The factors $w/N$ and $N/w$ cancel. In fixed small coordinate balls take a convex product of bounded Hessians, small gradients, and base coordinates strictly inside the spacelike range. The derivative is uniformly elliptic on the whole product, not just along the solution, and the lower jet derivatives are bounded.

[Andrews, arXiv:math/0402235v1, PDF/printed p. 3, Theorem 5](https://arxiv.org/pdf/math/0402235v1#page=3) does not require concavity in two space dimensions. [The proof, p. 5, opening of §3](https://arxiv.org/pdf/math/0402235v1#page=5), works on such a convex jet set, so the global Pucci extension in line 204 is optional. The displayed estimate on p. 3 prints the same time in both Hessians; the time estimate is explicitly derived in [§3.4, p. 7](https://arxiv.org/pdf/math/0402235v1#page=7). In fact spatial $C^{2,\gamma}$ and the height speed bound alone give a positive time exponent for the Hessian by interpolating second differences with step $d^{1/(2+\gamma)}$. This suffices to start Schauder bootstrapping.

Thus the derivative estimates hold for times bounded away from zero, uniformly in the center and final time. Initial estimates supply the rest. If the maximal time is finite, (14) gives a gap up to that time. Negative curvature on the simply connected cover gives infinite injectivity radius; the Gauss equation and shape estimates bound curvature derivatives. Uniform graph restarts are now legitimate. The argument did not assume a prior all-time Gauss inverse bound.

## 2. What actually converges (lines 210–234)

For each fixed $j$, interpolation on uniformly controlled balls with an order $m>2j$ gives a bound $C_j e^{-2(1-j/m)s}$ for $\nabla^j\Theta$. The variation of the connection has components
$$
 \partial_s\Gamma^k{}_{ij}=I^{kl}\big[\nabla_i(\Theta II_{jl})+\nabla_j(\Theta II_{il})-\nabla_l(\Theta II_{ij})\big].
$$
The right side and its evolving covariant derivatives are integrable. To pass to the fixed connection, first integrate the difference tensor itself, then apply $\nabla_0^j$ to its time derivative: conversion of $j$ derivatives uses derivatives of the difference only through order $j-1$. This also puts (12) in fixed uniform norms. On initial unit balls the moving domain frames obey $\dot e_i=-\Theta Be_i$, with coefficients integrable in every fixed spatial norm. In these frames the ambient linear system (18) has entries $\Theta$ and $e_i\Theta$ up to signs. Its fundamental matrix and all its spatial derivatives converge by integration and induction. This proves convergence of the immersion in initial normalized frames; an integrable scalar normal speed alone would not do so in Lorentz signature.

The argument excluding $\sup b=1$ by area comparison is valid. At $b>0$ set $w_b=-\log b$. Then $\Delta w_b=2(1-e^{-2w_b})=c(w_b)w_b$, with $0\leq c\leq4$. A zero forces $b=1$ on the component and then everywhere by continuity. At an escaping maximum take smooth pointed limits on the simply connected cover; the limit is complete and flat. For $C^{-1}I_0\leq I_\infty\leq CI_0$ the initial ball of radius $R/\sqrt C$ lies in the final ball of radius $R$, with final area density at least $C^{-1}$ times the initial one. Initial curvature $K_0\leq-\epsilon$ gives the exponential lower bound of line 225. Choose **one finite radius** at which it exceeds $\pi R^2$ and only then take pointed limits. There is no exchange of a growing radius with pointed convergence. The next section provides an independent exclusion of an escaping maximum for the prescribed ends.

From (18), $\partial_s p=\mathrm dG(\nabla\Theta)G^{-1}$, with the analogous left translation for $q$. Thus (20) is exact. With the strict limit gap and the finite-interval bounds, both Gauss maps are uniformly bi-Lipschitz from the initial cover. For example, at $P=p_\infty(X)$ compare $q_\infty(X)$ with $q_0(X)$ and then with $(q_0p_0^{-1})(P)$. The distance is bounded by the $q$ displacement plus $\operatorname{Lip}(q_0p_0^{-1})$ times the $p$ displacement. This fixes the **full** ideal map, not only its restriction to the limit set.

## 3. A uniform end estimate replacing the double limit in (22)

The following estimate is derived here, not taken from a compact flow theorem. Keep the **initial normal-flow labels** throughout the scalar estimate. On a given end set
$$
 v=-\log y,\qquad a_k=\arctan k,\qquad
 \theta_k(s)=2a_k e^{-2s},\qquad E=\Theta-\theta_k(s),\qquad L_s=A_s^{ij}\nabla_i^s\nabla_j^s .
$$
For some $\delta>0$ and every fixed $j$, on a slightly smaller end one has
$$
 \boxed{\quad |\nabla_0^j E|_{I_0}\leq C_j e^{-s}y^\delta,\qquad 0\leq s<\infty .\quad} \tag{B}
$$
The constants may depend on the initial datum and the chosen slope. It is enough to have proved the fixed-connection estimates of §2; no lower bound for $1+\det B_\infty$ is needed.

Indeed $(\partial_s-L_s+2)E=0$ on the end. Since $v$ is independent of $s$, the metric and connection bounds give
$$
 |L_s v|+A_s^{ij}v_i v_j\leq C_1 .
$$
For $H=e^{-s-\delta v}$,
$$
 (\partial_s-L_s+2)H=(1+\delta L_s v-\delta^2 A_s^{ij}v_i v_j)H\geq\tfrac12 H
$$
if $0<\delta<1$ is small enough. At $s=0$, (1) gives $E=O(y^2)$ with all derivatives in rescaled charts. On the finite inner circle of the end, (14) bounds $|E|$ by $C e^{-2s}$. A constant multiple of $H$ therefore dominates both signs there and initially. For the infinite side, compare on the quotient end on $[0,S]$ after adding $\varepsilon e^{Cs}(1+v-v_0)$ to the supersolution, where $v\geq v_0$. Let $\varepsilon\downarrow0$ at finite $S$; the remaining bound is independent of $S$. This proves (B) at order zero without prescribing any time-dependent boundary value at infinity.

In the initial rescaled unit charts the coefficients of the homogeneous linear equation for $E$ are uniformly parabolic and bounded with every needed derivative by (12), (16) and the connection estimates. In a backward cylinder of bounded size the weight changes by only a bounded factor. Interior linear parabolic estimates, and initial estimates using the $O(y^2)$ initial jets for cylinders meeting zero, give (B) with the **same** $\delta$ in each fixed order. Use a smaller end to avoid the inner circle. Different slopes on other ends do not enter the argument.

### A second proof of strict curvature at the limit

Put $k_s=\tan(a_k e^{-2s})$ and $D_s=B_s-k_s\mathbf1$. Since $\dot k_s=-\theta_k(1+k_s^2)$, (12) gives in fixed domain coordinates
$$
 \dot D_s=(\nabla_s^2 E)^\sharp-E(1+B_s^2)-\theta_k(B_s+k_s\mathbf1)D_s . \tag{C}
$$
The inhomogeneous term is $O(e^{-s}y^\delta)$ and the coefficient of $D_s$ is integrable uniformly. Gronwall and $D_0=O(y^2)$ give $D_s=O(y^\delta)$ for all time. In particular $B_\infty=O(y^\delta)$ on every end. The projections of any sequence with $b\to1$ must stay in a compact subset of the quotient surface. The strong maximum principle of §2 would give a flat limit everywhere, inconsistent with decay on a funnel, or with Gauss–Bonnet in the closed case. This gives the strict gap without pointed compactness in this topology.

### Returning to the current left coordinate

After the preliminary proper adjustment write $\bar G_s$ for the normal parametrization, with $p_0=D_+$, and $G_s=\bar G_s\circ p_s^{-1}$ in plane coordinates. On an initial normalized ball of center height $y_n$ use the same two ambient normalizations for all $s$. Compare (18) with the matrix system having $\Theta=\theta_k$ and $e_i\Theta=0$, starting at the **same initial frame at each point**. Its first two columns are precisely the parallel shift of $G_*^k,\nu_*^k$ through $r_s=\int_0^s\theta_k=a_k(1-e^{-2s})$ and its shifted normal; the other columns are constant. This comparison system is not claimed to be the flow of the nonumbilic reference collar.

By (B) the coefficient difference on any fixed enlargement of the ball is $O_{C^m}(e^{-s}y_n^\delta)$. Both coefficient matrices have integrable $C^m$ norms and the normalized initial frames have bounded $C^m$ norms. Variation of constants gives, uniformly up to $s=\infty$,
$$
 \|\bar G_s-R_s\circ p_0\|_{C^m}+\|\nu_s-\nu^R_s\circ p_0\|_{C^m}\leq C_m y_n^\delta . \tag{D}
$$
Here $\nu^R_s$ is the normal for the spatially constant shift. Let $F_s=p_s\circ p_0^{-1}$. By (20), $d(F_s(P),P)\leq W:=\int_0^\infty\|\nabla\Theta\|_\infty\,\mathrm ds<\infty$, so $F_s^{-1}(B_1)\subset B_{1+W}$. On a fixed slightly larger ball, $y\asymp y_n$. The constant shift fixes the left Gauss point, so (5) and (D) give $F_s-\mathrm{id}=O_{C^m}(y_n^\delta)$ there in normalized plane coordinates. The strict gap bounds the inverse derivative. Differentiating $F_s\circ F_s^{-1}=\mathrm{id}$ inductively gives uniform inverse bounds, and $F_s^{-1}-\mathrm{id}=-(F_s-\mathrm{id})\circ F_s^{-1}$ gives the same rate on $B_1$.

There are two contributions in the current left coordinate:
$$
 G_s-R_s=(\bar G_s\circ p_0^{-1}-R_s)\circ F_s^{-1}
          +R_s\circ F_s^{-1}-R_s .
$$
The first is controlled by (D). For the second use the uniform $C^{m+1}$ bound of $R_s$ on the enlarged ball, from the smooth rescaled reference frames and the compact range of $r_s$. The chain rule and the mean value estimate thus give
$$
 \boxed{\quad \sup_{0\leq s\leq\infty}\|G_s-R_s\|_{C^m(B_1)}\leq C_m y_n^\delta .\quad} \tag{E}
$$
The matrix signs are chosen in the common local lift. This proves (22) without taking successive limits of flows and centers. It is a bound on **rescaled** balls. It does not imply ordinary smooth compactifiability of the flowing family or the proper lapse and shift orders. The exact outer replacement remains essential.

## 4. Realization and the reference end (lines 31–120)

### What selects the maximal core

[Bonsante–Schlenker, arXiv:0911.4124v1, PDF/printed p. 2, Theorem 1.4](https://arxiv.org/pdf/0911.4124v1#page=2) supplies exactly the existence and uniqueness of the quasiconformal minimal Lagrangian extension of a quasisymmetric ideal map. Here the comparison $F=D_-D_+^{-1}$ is bi-Lipschitz by the common leading collars and compactness of the core. Uniqueness supplies equivariance, and the singular values of the extension $\Psi$ have product one and bounded ratio. The bounded-distance comparison with $F$ follows from quasi-geodesic stability applied to intersecting perpendicular lines, as in line 64. No regularity theorem for conformal jets is being invoked.

For $\mathrm d\Psi=Rb$, $\det b=1$, the two torsion identities in line 69 imply that the graph mean curvature vanishes exactly when $\nabla R=0$: the two coefficients of the connection difference are multiplied by $-(r^3+r)$ and $r+r^{-1}$ in the trace calculation. Neither vanishes for $r>0$. With the point and tangent isometry of line 73, horizontality then gives (8). Conversely at a trace-free shape with eigenvalues $a,-a$, $|a|<1$, the matrix $-(B-J)(B+J)^{-1}$ is positive symmetric with eigenvalues $(1\pm a)/(1\mp a)$. Thus uniqueness does select the same projective immersion, not just its Gauss images.

In the independent left and right renormalizations the maps $F_n$ tend to the identity on each compact set. The bounded-distance estimate alone would not give convergence of derivatives of $\Psi_n$. The missing input in such a shorter argument would be precisely the shape bound from (8), the elliptic static graph estimate and the nondegenerate Gauss differential used in line 109. They give smooth compactness of maps and inverses; a limit is minimal Lagrangian and at one fixed bounded distance from the identity on the **whole** plane. Uniqueness then gives the identity. This part of the realization argument is independent of the flow.

### The right dual, scale and phase in (9)

In the inverse right-action convention use $J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $D_-^\vee=J_0D_-J_0^{-1}=-D_-^t$ for the spinor on the right. The last equality is for traceless complex structures. Taking the unconverted ideal direction of $D_-$ in a transpose formula would be wrong. The draft specifies this conversion verbally; it is worth displaying it.

Let $A_\pm=(Z_\pm,Z_\pm')$ have determinant one, $\mathcal M=(m_++m_-)/2$, $\mathcal N=(m_+-m_-)/4$, $c=kz$, $y=zx$. From $Z_\pm''=m_\pm Z_\pm/4$ we have $Q_*=Z_+' Z_-'{}^t$. In these bases (left and right multiplication by $A_+$ and $A_-^t$ understood), the position and an unnormalized normal are
$$
 H=\begin{pmatrix}1/x&c\\-c&z^2x\end{pmatrix},\qquad
 W=\begin{pmatrix} k/x&-z+t\\ z+t&kz^2x\end{pmatrix},\qquad
 t=-\frac{zx^2\mathcal N}{2(1+z^2x^2\mathcal M/4)} .
$$
Indeed $\det H=1$, $\det W=1-t^2$, and orthogonality to the angular derivative is $zx\mathcal N/2+(x^{-1}+z^2x\mathcal M/4)t=0$. Multiplying $WH^{-1}$ and $-(H^{-1}W)^t$ gives, respectively, the matrices of $p_*$ and $q_*^\vee$ in the two conjugation frames:
$$
 \frac1{\sqrt{1-t^2}}\begin{pmatrix}ct&-(1\mp zt)/y\\ y(1\pm zt)&-ct\end{pmatrix}. \tag{F}
$$
The reference developing maps $D_+,D_-^\vee$ in those frames are (F) at $t=0$: differentiating $A_\pm\left(\begin{smallmatrix}0&-1/y\\y&0\end{smallmatrix}\right)A_\pm^{-1}$ gives the metric (4) and the prescribed boundary direction. This also checks $y=zx$, **not** $x/z$ in line 57 of the earlier marked-surface note. The corrected expansion in line 31 of the global proof is right and preserves the stated aspect.

Set $L_y=\operatorname{diag}(\sqrt y,1/\sqrt y)$. At the center use $h_+=L_y A_+^{-1}$ and $h_-=L_y A_-^{-1}J_0$. The two reference points then coincide at $J_0$, and
$$
 h_+G_*^k h_-^{-1}=-c\mathbf1-zJ_0\ \sim\ c\mathbf1+zJ_0.
$$
The right side is the shift through $-a_k$ of $G^0=J_0$, $\nu^0=-\mathbf1$. There is no additional rotation. On the whole rescaled chart with the center normalization fixed, the matrices $L_{y_n} A_\pm(\phi_n)^{-1}A_\pm(\phi_n+y_n v)L_{y_n}^{-1}$ converge smoothly on bounded $v$ to $\left(\begin{smallmatrix}1&0\\v&1\end{smallmatrix}\right)$ by the spinor equation. The discrepancy of (F) from the references is $O(x^2)$ in normalized units and $O(x^3)$ in the original two collar coordinates. These coordinate remainders are smooth: in the rescaled chart invert the reference map at the center, using the spinor Taylor expansion and its nonsingular limiting differential, then multiply the coordinate correction by $y_n$.

### Why the preliminary adjustment is proper (line 97)

Here the common boundary points alone would not suffice. The radial frame system in [the disk calculation](<../Einstein action on the vacuum disk.md>), (7)–(10), has no logarithmic resonance: the sole possible pole in its conjugated equation has coefficient proportional to $zk-c=0$ in radius units. Normalization of the two spinors and the oriented normal fixes $P$ and $-cU$ in the same local lift. The $P''$ equation fixes $C_1$ modulo $P$. Passing to the common left coordinate by $O(x^3)$ changes the leading radial term by $O(x)P$ and the angular term by $O(x^2)$. Thus the difference is $x aP+O(x^2)$ with smooth remainders on an angular fundamental region.

Write $x aP=a x^2G+O(x^2)$. The radial rescaling changes inverse radius by $O(x^3)$ and leaves the angular and time directions unchanged; the remaining $O(x^2)$ changes those directions by $O(x^3)$ as well. In target conformal coordinates the two maps therefore differ by $x^3$ times a smooth vector. For the geodesic interpolation write the coordinate displacement along the interpolant as $x^3 U(\tau)$ from its initial point, with $x$ the domain label. The equation for $U$ has right side $-x^3\bar\Gamma(\partial_\tau U,\partial_\tau U)$ with $\bar\Gamma$ here the **physical** target Christoffels, $O(1/x)$. The coefficients after multiplying by $x^3$ extend smoothly and are $O(x^2)$ because the target defining function divided by $x$ is smooth and positive. At $x=0$ the endpoint map in the scaled velocity is the identity. Smooth dependence and the inverse function theorem give a smooth cubic displacement for the short exponential. This justifies more than a formal order count for a singular connection.

The compactified induced metric changes by $O(x^2)$. The conformal shape formula $B=\rho\,\bar B-\bar\nu(\rho)\mathbf1$ for a target defining function $\rho$ gives the same order for the mixed shape. On $x\sim\epsilon$ cutoff derivatives in rescaled charts are bounded, so the physical $C^2$ error there is $O(\epsilon^2)$. Resolving the smooth cubic velocity in the compactified normal and tangent frame gives $b=O(x^2)$ and $V^i=O(x^3)$ in physical lapse and coordinate shift. This is the step that would fail if (E) alone were used for the initial adjustment.

## 5. Two transition bands and the fixed marking (lines 238–274)

For the frozen umbilic model set $a=a_k$. Its induced metric and curvature margin at displacement $r$ are $\cos^2(a-r)g_{\mathbb H}\geq z^2g_{\mathbb H}$ and $1+\det B=\sec^2(a-r)\geq1$ for $r$ between zero and $a$. These constants need not be uniform in unbounded $k$. On the first band, (E) gives an error $O(e^{-\delta A})$ in $C^2$ relative to the actual equivariant shift. Conjugation of $G_sR_s^{-1}$ under a frame change is by the left factor. For a lift $H$ with $t=\operatorname{tr}H/2$ close to $1$, the logarithm is $f(t)(H-t\mathbf1)$, with $f(t)=\operatorname{arccosh}(t)/\sqrt{t^2-1}$ continued smoothly through $1$ to $\arccos(t)/\sqrt{1-t^2}$. This proves compatibility of branches without requiring a small unnormalized matrix norm. On the second band the $C^2$ error relative to the frozen model is $o_{A\to\infty}(1)+O(T^{-1})$, by bounded first and second derivatives of $-\log y$ and compactness of the shift interval. Choose the bands once for both histories and the finitely many ends.

A useful failure test is the exact diagonal model. A variable shift gives the metric $\cos^2(a-r)g_{\mathbb H}-\mathrm dr^2$. For $k=2$ a return from $r=\arctan 2$ to zero in one unit of $v=-\log y$ has $|\partial_v r|>1$ somewhere and is **not spacelike**, however far out the band is placed. This rules out a direct narrow cutoff of the full tilt. It does not affect (23), which cuts off only the small discrepancy before the slow return. When $k=0$ the second band is unnecessary.

The repaired exterior is exactly the same smooth collar for all $s$, not merely a surface with the same boundary directions. The compact part converges smoothly in the common left parametrization, by (18)–(20) and local inverse convergence. Both repaired limits are identical. At sufficiently large finite $S$ the short exponential between the two repaired surfaces is uniformly admissible on the remaining compact quotient by the strict margins of that common limit. It is constant on the common exterior. No differentiability in a compactified flow-time variable is required.

### Relative isotopy, lifts and proper generators

For each Gauss map the comparison with its reference must use the **same lifted source**, including across different ends. The actual reference tails give the proper jets there; equivariance bounds the distance on the compact remainder. Geodesic homotopy on the plane descends and extends relative to the circles because bounded hyperbolic lengths have vanishing compactified diameter at an escaping initial point. Apply the relative form of the surface homotopy-isotopy theorem; see [Farb–Margalit, *A Primer on Mapping Class Groups*, Princeton edition, PDF pp. 58–59, printed pp. 41–42, after Theorem 1.12 and §1.4.2](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=58). For the cylinder with axial translation length $L$, the displacement of a power $n$ at distance $d$ from the axis satisfies $\cosh D=1+(\cosh(nL)-1)\cosh^2 d$. A relative full twist cannot have bounded displacement on both ends in one lift.

To enforce proper jets throughout a smooth relative isotopy $u_t$ whose endpoints have identity two-jet, interpolate the boundary Taylor polynomial of $u_t$ through order two from the identity in a second parameter. Its normal derivative remains positive, so these are local diffeomorphisms on a uniform small collar. Extend their velocity by a cutoff and integrate in the second parameter to obtain $w_t$ with the same two-jet as $u_t$ and $w_0=w_1=\mathrm{id}$. Then $w_t^{-1}u_t$ is the required proper isotopy. This need not preserve an exact geodesic coordinate gauge at intermediate times; that gauge is restored by a proper collar change.

One must not require the two closed-surface Fuchsian representations separately to lift as homomorphisms to $\widetilde{\mathrm{PSL}}_2$. For an equivariant path take a lift on $\widetilde\Sigma\times[0,1]$ and any fixed elementwise lifts of its projected holonomies. With $Z$ a central generator,
$$
 \widetilde G_t(\gamma X)=Z^{n_\gamma}\widetilde\rho_+(\gamma)\widetilde G_t(X)\widetilde\rho_-(\gamma)^{-1}.
$$
The integer is constant in $X,t$ by continuity. The corrected pair acts in the product modulo the diagonal center; the composition law follows by applying this identity twice. A point with fixed projected image throughout the path has fixed lifted image. Thus the construction does not insert a relative winding between ends. Separate absolute target-sheet data are not part of (3).

Finally $\delta G=b\nu+\mathrm dG(V)$ implies $\delta\nu=-bG+\mathrm dG(\nabla^I b)+\mathrm d\nu(V)$. In (5) the terms proportional to $b$ cancel. With (6) this gives directly
$$
 \delta g_\pm=\mathcal L_{W_\pm}g_\pm,\qquad W_\pm=V+(B\pm J)^{-1}\nabla^I b . \tag{G}
$$
The coordinate components of the gradient are $O(x^3)$ for smooth $b=O(x^2)$, and the inverses are bounded at the ends. This checks both the proper restoration of the left coordinate and the converse inclusion of proper orbits in fibers. The main repaired path even has compactly supported velocity on the quotient. In the fixed-frame variational problem the spatial potential is $\kappa^{-2}(\int p^{ij}\delta h_{ij}+\delta G^{\rm sub})$. The endpoint variation is retained in the potential and drops out of its exterior derivative. With independent ADM momentum, (24) is the constraint variation of the disk calculation, (3)–(6) and §4. The proper orders make its boundary generator vanish. A transition band introduces no additional wall. Neither the gauge interpolation nor its proof uses the physical time equation.

**Disposition.** Add the supremum-continuity and complete-graph uniqueness arguments to §§4–5. For §6 either keep the normalized pointed proof with the explicit uniqueness and inverse controls, or use (B)–(E). The latter also gives a separate check of the limit gap. Retain the cubic preliminary adjustment, the two distinct transition bands and the finite-time join. The earlier defining-function error belongs to the companion note, not to the reviewed version.
