# Global realization and connected fibers of the AdS constraint map

## 1. The statement

Let $\Sigma$ be the interior of a compact connected oriented surface, closed of genus at least two or with finitely many labelled ideal circles. Keep the markings relative to the circles, including the lifts of the gluing displacements. The hyperbolic structures used below are complete smooth conformally compact metrics with their ideal boundary parametrized, modulo diffeomorphisms isotopic to the identity relative to that boundary. Write $\mathcal T_\partial$ for this space. No cusps, particles, finite walls or unmarked quotient are included.

Take the spatial constraint surface of the [fixed-frame Einstein variational problem on marked surfaces](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–2. In particular the independent momentum is retained when solving the spatial equations. The potential is $\kappa^{-2}(\int p^{ij}\delta h_{ij}+\delta G^{\rm sub})$, $G=2\int\sqrt h\,\operatorname{tr}K$, and an artificial cut adds no new wall. We use the same connected proper deformations and do not impose the physical evolution equation. Write
$$
I=h/\ell^2,\qquad B=\ell K^i{}_j,\qquad J E_1=E_2,\qquad \nabla_v\nu=Bv
$$
in unit AdS coordinates. Thus $B$ is self-adjoint, $d^\nabla B=0$ and $K_I=-1-\det B$. Here $K_I$ denotes intrinsic Gauss curvature. From now on lengths are in radius units. In particular the dimensionless defining coordinate is $x=\ell/\rho$ if $\rho$ was dimensional. On each collar the prescribed leading shape is $k\mathbf 1$ and $z=(1+k^2)^{-1/2}$, with $k$ the dimensionless slope parameter. In a spatial geodesic gauge
$$
I=z^2\frac{\mathrm dx^2}{x^2}+(x^{-1}+O(x))^2\mathrm d\phi^2,
\qquad B=k\mathbf1+O(x^2) . \tag{1}
$$
The coefficients after compactification are smooth. Different fixed finite $k$ are allowed on different ends. The proper generators have normal component $O(x^2)$ and tangential coordinate components $O(x^3)$, with smooth coefficients. The condition on the open sector is
$$
1+\det B>0. \tag{2}
$$
This inequality is uniform for each datum by (1) and compactness of the core. No upper bound $\det B<1$ is imposed.

**Claim.** On this sector the map
$$
\Pi(I,B)=([g_+],[g_-]),\qquad
 g_\pm=I((JB\mp\mathbf1)\,\cdot,(JB\mp\mathbf1)\,\cdot) \tag{3}
$$
has image $\mathcal T_\partial\times\mathcal T_\partial$. Each fiber is path connected by smooth proper constraint deformations satisfying (1)–(2) throughout. In particular (3) gives a bijection after the connected proper quotient. This is a statement about spatial data, not uniqueness of the maximal extension of an arbitrary region of a spacetime.

There are two separate uses of maximal surfaces in the proof. A unique minimal Lagrangian map on the universal covers fixes a common maximal core. A curvature flow connects an arbitrary representative to that core. Neither the maximal surface nor the flow is assumed to satisfy the prescribed conformal jets. In §6 we replace the ends of the entire path. This is necessary even for a constant nonzero $k$.

**Normalization of the ideal metric.** The defining function immediately before (5) of the marked-surface calculation must start with $zx$, not $x/z$, since $(g_\pm)_{\phi\phi}=(zx)^{-2}+O(1)$. In detail, let the coefficient of $x$ in the angular scale of (1) be $l$, and write $B=k\mathbf1+x^2 T+O(x^3)$ with $T_{22}=-T_{11}=D$, $T_{12}=B_{12}^{(2)}$ in the inward orthonormal frame. Codazzi gives the trace condition. For $\sigma=\pm1$, the quadratic correction in $(JB-\sigma\mathbf1)^t(JB-\sigma\mathbf1)$ is $2(k\mathbf1-\sigma J)T$. Thus, with $C_*=kD-\sigma B_{12}^{(2)}$, the radial and angular coefficients are $x^{-2}-2z^2 C_*+O(x)$ and $(zx)^{-2}+2l/z^2+2C_*+O(x)$, respectively. The geodesic function is $y=zx(1-z^2 C_*x^2/2+O(x^3))$. Indeed $\partial_x\log y=x^{-1}-z^2 C_*x+O(x^2)$ and $y^{-2}=(zx)^{-2}+C_*+O(x)$. The resulting aspect $4l/z^2+2C_*$ is unchanged. The angular correction is $O(x^3)$. We fix representatives on a common compactification in the form
$$
g_\pm=\frac{\mathrm dy^2}{y^2}+\left(y^{-1}+m_\pm(\phi)y/4\right)^2\mathrm d\phi^2,\qquad y=zx \tag{4}
$$
near each ideal circle, by separate relative-boundary isotopies of the two metrics. The exact angular factor follows from the curvature $-1$ Jacobi equation. Once (4) is fixed, identifications from the raw metrics of (3) to the reference collars have the identity jet up to $O(x^3)$ in both coordinates.

## 2. Normal geodesics, the marking and a common maximal core

### A left coordinate without a radial gauge in the interior

Use the matrix model $G\in\mathrm{PSL}(2,\mathbb R)$, with metric $-\det$ on tangent matrices at the identity, and local lifts to $\mathrm{SL}(2,\mathbb R)$. The use of the projective model is for **spatial frame data**. An immersion on the simply connected cover lifts to the time cover; constant target changes of lift leave the first and second forms unchanged. Along an actual path choose the time lift continuously. Write the ambient action as $G\mapsto g_+Gg_-^{-1}$, using the dual representation on the right if the spinor convention is $X\mapsto g_+Xg_-^t$. In particular use the same identification of the right hyperbolic plane for all representatives.

An oriented timelike normal geodesic is specified by two unit future complex structures
$$
p=\nu G^{-1},\qquad q=G^{-1}\nu,\qquad p=\operatorname{Ad}_G q . \tag{5}
$$
Each lies in a copy of the hyperbolic plane of curvature $-1$. If $V=\mathrm dG\,G^{-1}$, then $V\perp p$, and
$$
\mathrm dp-\operatorname{Ad}_G\mathrm dq=[V,p]=-2pV,\qquad
\mathrm d\nu\,G^{-1}=\tfrac12(\mathrm dp+\operatorname{Ad}_G\mathrm dq). \tag{6}
$$
Left multiplication by $p$ on spatial vectors acts as $-J$ in the inward frame: at $G=1$ take $p=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, $E_1=-\operatorname{diag}(1,-1)$ and $E_2=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. Thus the two differentials, in these identifications, are $B+J$ and $B-J$. Their pullbacks are exactly (3), since $J(B\pm J)=JB\mp\mathbf1$. Orient the two hyperbolic planes by the indicated spatial basis at the reference complex structure. Both Jacobians in these orientations are $1+\det B$, positive by (2). By completeness, both maps on the universal cover are diffeomorphisms onto $\mathbb H^2$: for either pullback metric they are local isometries from a complete surface. We may use $p$ as global coordinate on the cover. Along a normal geodesic the shift
$$
G_r=\cos r\,G+\sin r\,\nu,\qquad \nu_r=-\sin r\,G+\cos r\,\nu \tag{7}
$$
leaves $p,q$ unchanged for constant $r$. On a surface $B=k\mathbf1$ it gives $B_r=\tan(\arctan k-r)\mathbf1$, as long as the differential has not vanished.

Let $D_\pm$ be the developing isometries for the two chosen marked hyperbolic structures (4), with representations $\rho_\pm$. The map $F=D_-D_+^{-1}$ uses the identity marking in the middle. It is bi-Lipschitz by (4) and compactness, hence has a quasisymmetric extension $f$ to the ideal circles of the two **planes**. This is the full circle conjugacy, not merely a conjugacy on the limit sets. For a representative of the pair choose the two frame identifications with $D_\pm$ by the marked isometries, lifted through the relative isotopies. Their common labeling of the deck group is essential. In particular $q\circ p^{-1}$ has ideal map $f$: in the compact core the equivariant comparison with $F$ has bounded displacement, and on the corresponding lifted ends the difference of the two identifications is $O(x^3)$ in collar coordinates. Equivalently one can normalize the representative by a proper spatial isotopy so that $p=D_+$ exactly. The endpoint isotopy can be taken with the proper jets: factor off the small collar displacement by a cutoff interpolation on a thinner collar; a remaining relative isotopy trivial near the ends is realized in the interior by isotopy extension for collars.

We will repeatedly use the converse marking test. Suppose the resulting Gauss maps are developing isometries of complete metrics, equivariant with the fixed $\rho_\pm$, and agree with the reference end identifications to the above orders. If each is at bounded distance from $D_\pm$ as a map of the **same** universal cover, the resulting pairs have the correct marking. In fact the comparison diffeomorphism on the base extends as the identity at the ideal circles. Geodesic interpolation on the hyperbolic cover to the identity descends and extends continuously relative to the circles (bounded hyperbolic displacements there have vanishing compactified size). The relative homotopy implies relative isotopy by the surface homotopy-isotopy theorem. For a cylinder one must use the lifts on both ends: a relative full twist is not a bounded-displacement change of the identity lift. On a disk the relative mapping class group is trivial. This explains why prescribing only the representations is insufficient.

### The maximal lift

We use [Bonsante–Schlenker, arXiv:0911.4124v1, PDF and printed p. 2, Theorem 1.4](https://arxiv.org/pdf/0911.4124v1#page=2): every quasisymmetric circle homeomorphism admits a unique quasiconformal minimal Lagrangian diffeomorphism of the hyperbolic planes with this ideal map. Let $\Psi$ be this extension of $f$. Uniqueness gives $(\rho_+,\rho_-)$ equivariance. Area preservation and the quasiconformal bound imply a two-sided uniform Lipschitz bound. Moreover $\Psi$ and $F$ are a bounded distance apart. Indeed $\Psi F^{-1}$ is a quasi-isometry fixing the ideal circle pointwise. Apply stability of quasi-geodesics to two orthogonal complete lines through any point. Its image is a uniformly bounded distance from both lines, hence from their intersection.

For clarity, write $\mathrm d\Psi=R b$, with $R$ an oriented isometry of tangent planes and $b$ positive self-adjoint, $\det b=1$. Minimality of the graph is equivalent to $R$ being parallel for the two connections. To check it set $\nabla R=RJ\alpha$ in oriented frames. The graph is minimal precisely when the trace of $\nabla\mathrm d\Psi$ with respect to $1+b^2$ vanishes: the normal projection of $(0,w)$ can vanish only for $w=0$. At $b=\operatorname{diag}(r,r^{-1})$, in normal coordinates write $b_{ij;k}$ for its covariant derivatives. The determinant and torsion equations give
$$
b_{22;k}=-r^{-2} b_{11;k},\quad
b_{12;1}=b_{11;2}+\alpha_1/r,\qquad b_{12;2}=b_{22;1}-r\alpha_2 .
$$
After applying $R^{-1}$ and multiplying the trace by $1+r^2$, the components are $-(r^3+r)\alpha_2$ and $(r+r^{-1})\alpha_1$. This also proves the converse.

For each $p$ let $G_\infty(p)$ be the unique oriented isometry sending $q=\Psi(p)$ to $p$ with tangent map $-R^{-1}$. It is equivariant. Parallelity of the tangent isometry means $\mathrm dG_\infty G_\infty^{-1}\perp p$: the tangential covariant derivative of the isometry is the tangential part of the bracket with $\mathrm dG_\infty G_\infty^{-1}$, and only its isotropy component contributes. Thus (6) holds with normal $pG_\infty$ and $\operatorname{Ad}_{G_\infty}\mathrm dq=-b\,\mathrm dp$. Consequently
$$
I_\infty=\tfrac14 g_{\mathbb H}((1+b)\cdot,(1+b)\cdot),\qquad
\mathrm d\nu_\infty G_\infty^{-1}=\tfrac12(1-b)\,\mathrm dp . \tag{8}
$$
This is a complete spacelike immersion. In an eigenbasis of $b$ the differential of $G_\infty$ is a quarter-turn times $(1+b)/2$ by (6). Thus the shape is trace free with principal values $\pm(r-1)/(r+1)$, uniformly inside $(-1,1)$. Conversely for a maximal representative with $|B|_{\rm op}<1$ uniformly, $-\operatorname{Ad}_G\mathrm dq(\mathrm dp)^{-1}=-(B-J)(B+J)^{-1}$ is positive symmetric of determinant one (diagonalize the traceless $B$). The induced isometry $-\operatorname{Ad}_{G}^{-1}$ is parallel by horizontality. Hence $q\circ p^{-1}$ is minimal Lagrangian. If its ideal map is $f$, the representative in left coordinates must be (8), by uniqueness of $\Psi$ and of an isometry with given point and derivative. In particular a separate choice of normal phase has not survived on the maximal surface.

## 3. Realization at smooth ideal circles

The passage from (8) to a filling of (1) is not a boundary regularity assumption on the maximal surface. We need only convergence on unit hyperbolic balls as those balls leave the core. In this section each ideal circle is treated separately.

### A reference collar and its normalization

On a lifted collar use the boundary projective directions of $D_\pm$ to form normalized spinors $Z_\pm$ of Wronskian one in the increasing local angle. Convert the right dual action back to transpose notation for this formula. Put
$$
P=Z_+Z_-^t,\quad U=Z_+'Z_-^t-Z_+Z_-'{}^t,\quad
\mathcal M=-P''{}^2,\quad c=kz,\quad Q_*=P''/2-\mathcal M P/4 .
$$
By the [disk development, (8)–(13)](<Einstein action on the vacuum disk.md>), an exact spacelike end in unit coordinates is
$$
G_*^k=P/x-cU+z^2 x Q_* . \tag{9}
$$
All formulas are equivariant: on the cyclic cover the normalized spinors transform by the lifted peripheral projective transformations up to signs, which do not affect the projective immersion. In particular $P'^2=1$, $P\cdot Q_*=-1/2$, $U^2=-1$ and $U\perp P,P',Q_*$. They give $(G_*^k)^2=-1$, (1) after a proper collar adjustment, and (2) for small $x$. To verify the frames at the two ends of the normal geodesic, $\nu-kG_*^k\to U/z$; in $p=\nu\operatorname{adj}G_*^k$ the leading nilpotent has image $[Z_+]$, and the transpose computation in the dual convention gives $[Z_-]$. These are the specified developing directions, not just functions with the same Schwarzian. The resulting local hyperbolic isometries to the prescribed ends have coordinate form $(y,\phi)=(zx+O(x^3),\phi+O(x^3))$ by (4). Equivalently compare the leading and linear terms of the two compactified metrics: boundary scale one fixes the leading radial coefficient, the mixed term kills the linear angular displacement, and the absence of linear metric terms kills both quadratic displacements. We use the left Gauss map as coordinate on a smaller collar so $p=D_+$ exactly. In this gauge the reference maps are denoted $G_*^k(p),\nu_*^k(p)$.

Any initial representative in this same left gauge can be arranged to equal (9) sufficiently far out by a proper deformation. Here one needs the **order** of agreement, not only the common ideal points. In spatial geodesic coordinates the moving-frame equations give $G=P/x-cU+xC_1+x^2 C_2+O(x^3)$, with $P\cdot C_2=0$ and $C_1$ fixed modulo $P$ by $P''$. The boundary projective directions of (5) fix $P,U$ up to a common sign in the matrix representative. Hence the difference at common left coordinates is $x aP+O(x^2)$ in the ambient matrices; a change of angle by $O(x^3)$ costs just $O(x^2)$ there. In smooth target conformal coordinates the difference is $O(x^3)$: the $x aP$ term rescales the ray and first changes inverse radius at cubic order. The same conclusion follows from geodesic collar comparison in §4 of the disk calculation. Interpolate these two embeddings near infinity, equal to the old one on the compact side and to (9) on the outer side. For instance use the small ambient exponential in AdS, with a cutoff at $x\sim\epsilon$. The relative displacement is $O(x^2)$ in physical unit frames with all fixed-order derivatives on unit balls, so the exponential and its inverse are in their uniform local domains. In conformal coordinates the interpolation is smooth and differs by $O(x^3)$ (the geodesic equation has Christoffels $O(x^{-1})$ and the quadratic correction to this displacement starts at order five). The induced compactified metric changes by $O(x^2)$ and the mixed shape by $O(x^2)$, by the conformal shape formula. In the transition the scaled $C^2$ error tends to zero. This preserves (1)–(2), and the path has lapse $O(x^2)$ and coordinate shift $O(x^3)$. Restore the left parameter by the new left Gauss map if necessary; it already agrees with the desired parameter in the unchanged reference tail. Thus from now on the starting surface may be taken to have an exact reference tail.

### Limits in moving charts

Use unit hyperbolic balls centered at a sequence escaping a funnel, matching source and target frames by the common $(y,\phi)$ collar. On lifted collars the changes $y=y_n Y$, $\phi=\phi_n+y_n v$ send the two metrics (4) to the same half-plane metric in the smooth topology on each compact set of $Y>0$. After normalizing the two developing isometries by these frames, $F$ converges locally smoothly to the identity. This follows also by integrating the frame equation, starting with orthonormal initial frames. We use the corresponding *independent* left and right isometries to normalize AdS matrices. All assertions of closeness of two immersions on these balls use the same normalizations for both.

The exact collars in left coordinates have $q\to p$ and shape tending to $k\mathbf1$ in these charts. They therefore converge to the standard umbilic model with $p=q$. Explicitly, the model at zero shape is the half-turn $G^0(p)=p$ as a projective matrix, and the model at shape $k$ is its parallel shift (7) by $-\arctan k$. This follows either from (9) or from (6): $\operatorname{Ad}_G\mathrm dq(\mathrm dp)^{-1}=(B-J)(B+J)^{-1}$ in the spatial identifications, which fixes the rotation at $p=q$ when $B=k\mathbf1$. These limits are smooth: the coefficients in (1), (4) have smooth remainders and the rescaled frame equations converge with their initial point and frame. For shifts of the exact collar by any constant
$$
r\in[0,\arctan k]\quad\text{or the reversed interval if }k<0,
$$
the limiting model has shape $\tan(\arctan k-r)\mathbf1$. This is a compact family of strictly spacelike, strictly negatively curved models. The induced metric is bounded above and below relative to the left metric, uniformly in these shifts.

The left-parametrized maximal core (8) tends to $G^0$ in the same charts. Here are details of the compactness argument, since bounded distance without derivative control would not suffice for cutting a surface. Recenter $\Psi$ by the isometries just used. Its images of the centers are bounded, and $\mathrm d\Psi$ and its inverse are bounded. The corresponding $G_\infty,\nu_\infty$ at the centers stay in a compact frame set by their point and rotation description. The shape is uniformly bounded with $|B|_{\rm op}\leq b_*<1$. Such maximal immersions have uniform local bounds on all covariant derivatives of the shape: in static charts aligned at a center the spacelike graph equation has a uniform spacelike margin on a smaller disk by the Hessian estimate in §5 below, and the maximal equation is quasilinear uniformly elliptic there. The Hessian bound first gives Lipschitz coefficients, then interior Schauder estimates give all derivatives. The singular values of the two Gauss map differentials relative to the induced metric lie in $[1-b_*,1+b_*]$, and those of their inverses in $[(1+b_*)^{-1},(1-b_*)^{-1}]$. Differentiating (6), or the connection formula for the coframes $B\pm J$, transfers the higher derivative bounds to the hyperbolic charts. Thus a subsequence of the maps and inverses converges smoothly on compact sets. The limit is minimal Lagrangian and a uniform bounded distance from the identity on **all** of $\mathbb H^2$, since the bound relative to $F$ was independent of the centers. Its boundary value is the identity, so uniqueness gives the identity itself. The lift (8) then gives the half-turn model. Every subsequence has this limit.

### Cutting a maximal core to the prescribed tilt

For the zero-tilt model let $R_{\max}$ be the shift of (9) by $r=\arctan k$, applied to its own normal. On a transition of fixed hyperbolic width far out, interpolate $G_\infty$ to $R_{\max}$ by the short ambient exponential, in the same $p$ parameter. Both are smoothly close to the same model, so any fixed smooth cutoff flat at the seams gives a spacelike immersion with (2). Next decrease the shift $r$ to zero over a long interval of $-\log y$. More precisely take
$$
 R(r,p)=\cos r\,G_*^k(p)+\sin r\,\nu_*^k(p),\qquad
 r=\arctan k\;\chi\big((-\log y-a)/T\big) , \tag{10}
$$
where $\chi=1$ below zero and $0$ above one. In the normalized charts its first and second jets differ from those of the shift frozen at the local value by $O(1/T)$, since $-\log y$ has uniformly bounded first and second derivatives. Choose $T$ large using the strict margins of the compact model family. This argument does not claim that the normal for variable $r$ is $\nu_r$. Beyond the transition the immersion is exactly (9). All interpolations are equivariant under the peripheral action, hence define the lifted immersion on the union of the lifts of the ends and the unchanged core.

Completeness follows from the exact ends. The two new Gauss maps are complete developing isometries, by (2) and the end behavior. On the ends they are the prescribed ones up to the proper jets, and on the remaining compact part equivariance gives the bounded-distance test of §2. We have therefore realized the given **marked** pair, with the full metric boundary conditions. When $\Sigma$ is closed no collar operation is required. This proves surjectivity.

## 4. The angle flow with only a lower determinant bound

It remains to connect every representative to the common construction of §3. The flow parameter $s$ in this proof is **not** the boundary clock. On the space of equivariant immersions consider the normal flow
$$
\partial_s G=\Theta\nu,\qquad
\alpha=\arctan a,\quad \beta=\arctan b,\quad
\Theta=\alpha+\beta,\quad \Delta=\alpha-\beta,\qquad a\geq b , \tag{11}
$$
where $a,b$ are the eigenvalues of $B$ and each angle is in $(-\pi/2,\pi/2)$. The speed is smooth through umbilics. This is Smoczyk's Lagrangian angle flow. [Smoczyk, arXiv:1107.1836v1, PDF and printed p. 2, Theorem 1.2](https://arxiv.org/pdf/1107.1836v1#page=2) assumes $|ab|<1$ in these units on a compact surface; see also [p. 12, Lemma 3.6](https://arxiv.org/pdf/1107.1836v1#page=12) and [p. 18, (43)](https://arxiv.org/pdf/1107.1836v1#page=18). The symbol $K$ in that theorem is the **extrinsic** product $ab$. An initial shape close to $k\mathbf1$ at a tilted end need not satisfy its upper bound. We give the estimate needed here instead of applying that convergence theorem.

Put $P=(1+a^2)^{-1}$, $Q=(1+b^2)^{-1}$ locally, and $L=\operatorname{tr}((1+B^2)^{-1}\nabla^2)$, using the induced connection. The normal variation in our convention gives
$$
\partial_s I=2\Theta\, I(B\cdot,\cdot),\qquad
\partial_s B=\nabla^2\Theta-\Theta(1+B^2),\qquad
(\partial_s-L)\Theta=-2\Theta. \tag{12}
$$
Here the Hessian in the mixed shape equation has one index raised. The last identity follows by differentiating the trace of $\arctan B$, without differentiating eigenvectors.

At a nonumbilic point choose an orthonormal eigenframe. Write $X,Y,Z,W$ for the $111,112,122,222$ entries of the fully symmetric covariant derivative of the second form. Then
$$\begin{align}
(\partial_s-L)\alpha
 &=\sin\Delta\cos\Delta-\Theta
 -2PQ\,\frac{1+ab}{a-b}(P Y^2+Q Z^2),\\
(\partial_s-L)\Delta
 &=\sin(2\Delta)-4PQ\cot\Delta\,(P Y^2+Q Z^2). \tag{13}
\end{align}$$
For the first identity, Codazzi and the curvature commutator give $\nabla_{11}B_{22}-\nabla_{22}B_{11}=(1+ab)(a-b)$ in covariant notation. After multiplication by $P$ the resulting zero-order term is $P Q(1+ab)(a-b)=\sin\Delta\cos\Delta$. The second differential of the speed on $\nabla_1 B$ is
$$
-2aP^2 X^2-2bQ^2 Z^2+2\frac{P-Q}{a-b}Y^2 .
$$
The second derivative of the larger eigenvalue in $L a$ adds $2(P Y^2+Q Z^2)/(a-b)$ to the frozen component derivative. The gradient contribution to $(\partial_s-L)\alpha$ is therefore
$$\begin{align}
&P\left[-2aP^2 X^2-2bQ^2 Z^2-2(a+b)PQY^2-\frac{2(PY^2+QZ^2)}{a-b}\right]
+2aP^2(PX^2+QY^2)\\
&\hspace{12mm}=-2PQ\,\frac{1+ab}{a-b}(P Y^2+Q Z^2),
\end{align}$$
using $bQ+(a-b)^{-1}=Q(1+ab)/(a-b)$. Subtract (12) from twice this equation to get the second line. In particular this calculation controls the sign of the gradient term without assuming a sign of the mean curvature.

The condition (2) is precisely $\Delta<\pi/2$, since $\cos\Delta=(1+ab)\sqrt{PQ}$. Let $d_0=\sup\Delta(0)<\pi/2$. Comparison with $d'=\sin 2d$ up to the first possible exit gives
$$
\Delta(s)\leq \arctan(e^{2s}\tan d_0)<\pi/2,\qquad
\|\Theta(s)\|_\infty\leq e^{-2s}\|\Theta(0)\|_\infty . \tag{14}
$$
The first estimate is a finite-time gap, not an all-time gap. For the latter part of the argument one must control the individual angles. Since $\Theta=2\alpha-\Delta$, (13) gives
$$
(\partial_s-L)\alpha\leq -2\alpha+\Delta+\sin\Delta\cos\Delta\leq -2\alpha+\pi/2 .
$$
The last bound uses monotonicity of $d+\sin d\cos d$ on $[0,\pi/2]$. The same inequality holds for $-\beta$ by (12)–(13). Consequently, with $M_0=\sup\max(\alpha(0),-\beta(0))$,
$$
\max(\alpha,-\beta)\leq \pi/4+(M_0-\pi/4)e^{-2s},\qquad
\|B(s)\|_{\rm op}\leq\tan\max(M_0,\pi/4) . \tag{15}
$$
At an umbilic a positive upper comparison for $\Delta$ cannot have first contact. For an upper comparison for $\alpha$ the smooth function $\Theta/2\leq\alpha$ touches it from below at an umbilic and satisfies the stronger inequality there. Use $-\Theta/2$ for $-\beta$. One can always first add a strictly positive perturbation to the barriers.

The comparisons are made on compact time intervals already in the bounded-geometry class, before passing to its maximal time. On a noncompact quotient choose a nonnegative proper exhaustion equal to $-\log y$ near infinity on each funnel; it has bounded initial gradient and Hessian. On the universal cover use instead the initial intrinsic distance from a point, modified near the point to be smooth. This is proper by completeness; there is no cut locus by Cartan–Hadamard, and the two-sided curvature bounds and Hessian comparison bound its gradient and Hessian away from the modified ball. On each such existing interval the metric and the difference of connections are bounded relative to the initial ones, so the same exhaustion has bounded $L$. Adding $\epsilon e^{Cs}(1+\text{exhaustion})$ to a scalar supersolution localizes first contact; choose $C$ larger than the reaction Lipschitz constant and the required bound for $L$. Then let $\epsilon\downarrow0$. This procedure does not presuppose a uniform higher-order estimate up to an unknown terminal time. Equations (12), (14) and (15) give in the original normal-flow parametrization
$$
 C^{-1}I(0)\leq I(s)\leq C I(0) \tag{16}
$$
with $C$ independent of time, by integrating $2\|B\|\,\|\Theta\|_\infty$. In particular the flow does not lose completeness.

## 5. Noncompact continuation and the limit

### The solution class and local estimates

We give the analytic details used to continue the flow; an estimate for a closed graph in a fixed coordinate box would not give the required assertion on a universal cover. The initial data have bounded geometry and all covariant derivatives of $B$ bounded by (1), as can also be seen in the rescaled collar charts of §3. Work on the cover or in uniformly controlled balls. On a short interval solve for a normal graph over the initial immersion using (7) with a variable graph function. At zero graph the principal linearization is $L$, and the normal speed is the scalar graph velocity times a smooth positive factor equal to one initially. On a small uniform $C^2$ neighborhood it is uniformly parabolic. The coefficients in the graph equation in the rescaled charts are uniformly smooth: differentiating (7) gives the spatial factor $\cos r+\sin r B$ and normal term $\mathrm dr$, with no dependence on the position of an unnormalized ambient frame.

For specificity use uniform parabolic Hölder spaces $C^{2+\gamma,1+\gamma/2}$ to $C^{\gamma,\gamma/2}$, $0<\gamma<1$, for zero initial correction. The linear Cauchy inverse for the frozen linearization is bounded uniformly for intervals of length at most one: the maximum principle gives the sup estimate, and local interior and initial Schauder estimates on the uniformly controlled balls give the global estimate after taking the supremum. Existence follows by exhaustion with zero lateral data and diagonal limits on interior balls (initial corner compatibility can be arranged by cutting off the forcing near the artificial sides). Uniqueness among bounded solutions uses the exhaustion barrier. Take the approximate solution $s\Theta(0)$; its residual tends to zero in the target norm on shrinking intervals, and its coefficients in the linearization converge to the initial ones there. The bounded linear inverse and the quadratic remainder estimate on a small ball give the contraction for the correction. This yields short-time existence, uniqueness in this class, and a uniform restart time under uniform bounds on the initial geometry and sufficiently many derivatives. Smoothness follows by differentiating the equation. The construction is equivariant, and removing the bounded tangential velocity gives the normal parametrization. Locally the inverse reparametrization gives uniqueness for the normal flow as well.

We now derive uniform interior estimates **without** assuming prior control of the tilt relative to a fixed ambient observer. At any time lift the complete immersion to the AdS time cover. Projection along static time to the spatial $\mathbb H^2$ expands lengths and is a local diffeomorphism. A lift of any path of finite length extends by completeness, so this projection is a covering, thus a diffeomorphism. In a fixed static frame on any existing time interval the family is therefore a family of entire graphs $T=u(s,P)$ for
$$
\overline g=-N^2\mathrm dT^2+g_{\mathbb H},\quad N=\cosh r,\quad
w^2=1-N^2|Du|^2_{\mathbb H}>0 .
$$
The normal component of graph velocity gives $u_s=\Theta w/N$. With $D$ the hyperbolic derivative and $II=I(B\cdot,\cdot)$, the static connection gives
$$
 II_{ij}=\frac Nw\left[D_iD_j u+(\partial_i\log N)u_j+(\partial_j\log N)u_i
              -N\langle DN,Du\rangle u_i u_j\right] . \tag{17}
$$
The $TT$ connection is $N DN$ and the mixed connection is $(\partial_i\log N)\partial_T$. Since $I\leq g_{\mathbb H}$, (15) bounds $II$ also on hyperbolic unit vectors. Solving (17) for the Hessian gives its uniform bound in a unit ball about the static origin even if $w$ is small. In the same ball $|u_s|\leq\pi$.

Choose the static frame anew at each final spacetime point, with $Du=0$ there and the point at the origin. The Hessian bound makes $Du$ small in a fixed smaller ball at this final time. At earlier times a time distance $d$ away, spatial interpolation of $\|u(s)-u(s-d)\|_\infty\leq\pi d$ with the Hessian bound changes the gradient by at most $C\sqrt d$ on a smaller ball. Thus there is a uniform backward parabolic cylinder with $w\geq 1/2$. Its size can be shortened to avoid the initial time. In this cylinder the graph equation is uniformly parabolic with bounded spatial Hessian and time derivative. Its principal coefficients are the positive shape derivatives $(1+B^2)^{-1}$ contracted with the inverse induced metric, as follows from (17). All lower derivatives of the operator needed on the realized jet range are bounded.

Use [Andrews, arXiv:math/0402235v1, PDF and printed p. 3, Theorem 5](https://arxiv.org/pdf/math/0402235v1#page=3), the two-space-variable interior estimate without a concavity hypothesis. If the operator is required on the whole Hessian space, extend it from the bounded jet range: the linearized Hessian bounds hold on a slightly larger convex Hessian ball at fixed lower jets. An extension is the infimum over jets $(r_0,z_0)$ in the bounded range of $F(r_0,z_0)+\mathcal P^+_{\lambda_0,\Lambda_0}(r-r_0)+C|z-z_0|$, where $r$ is the Hessian, $z$ collects the remaining arguments and $\mathcal P^+(H)=\sup_{\lambda_0\mathbf1\leq A\leq\Lambda_0\mathbf1}\operatorname{tr}(A H)$. The two-sided ellipticity and lower-jet Lipschitz inequalities show that it agrees on the smaller range and is globally Lipschitz and uniformly monotone. The lower jets can be restricted to a small chart with the uniform spacelike margin. The resulting $C^{2+\gamma,1+\gamma/2}$ estimate, then interior Schauder estimates on the original smooth equation, bound every covariant derivative of $B$ on intervals bounded away from the initial time, uniformly in the final time and the center. The initial interval is controlled by the short-time construction.

If a finite terminal time existed, (14)–(16) would give a uniform strict curvature gap up to it, bounded geometry and complete metrics. On the simply connected cover the negative curvature also gives infinite injectivity radius. The derivative estimates just proved allow a restart with uniform lifetime at times approaching the terminal time, a contradiction. The solution exists for all $s\geq0$.

### Convergence of the immersion, not only the angle

By interpolation of the exponentially small sup bound for $\Theta$ with its uniform higher derivative estimates, each $\|\nabla^r\Theta\|_\infty$ is integrable in $s$ and decays exponentially. One may interpolate with order greater than $2r$ on unit coordinate balls. It follows from (12) that $I,B$ converge smoothly with uniform derivative control relative to $I(0)$. In passing to a fixed connection use $\partial_s\Gamma=I^{-1}*\nabla(\Theta II)$, integrable with every covariant derivative; induction controls the difference from the initial connection in all fixed norms. The limit metric is complete by (16).

A timelike unit vector need not be bounded in a fixed Euclidean frame. For actual convergence of the developed immersions choose domain frames with $\dot e_i=-\Theta B e_i$ and put $E_i=\mathrm dG(e_i)$. In ambient $\mathbb R^{2,2}$,
$$
\dot G=\Theta\nu,\qquad \dot\nu=-\Theta G+\sum_i(e_i\Theta)E_i,\qquad
\dot E_i=(e_i\Theta)\nu . \tag{18}
$$
For example the $\Theta B e_i$ term in $\partial_s\mathrm dG(e_i)$ cancels the frame evolution. The coefficient matrix in (18) has integrable norms, so the moving frames converge relative to their initial frames, uniformly even when normalized anew on every initial unit ball. All fixed spatial derivatives converge there as well by differentiating the linear system, using the corresponding integrable bounds and the spatial frame equations. This gives a smooth equivariant limiting immersion. By (14)–(15) it is maximal, $B_\infty$ has eigenvalues $\pm b$, $0\leq b\leq1$.

We next exclude $\sup b=1$; the finite-time lower bound in (14) alone does not do this. On a complete maximal surface the second form is traceless Codazzi. In isothermal coordinates it is the real part of a holomorphic quadratic differential, and wherever $b>0$,
$$
\Delta_{I_\infty}\log b=2K_{I_\infty}=-2(1-b^2) . \tag{19}
$$
Indeed $b$ is the modulus of its holomorphic coefficient times the inverse conformal factor squared. A point with $b=1$ forces $b\equiv1$ by the strong maximum principle applied to $-\log b$ with its bounded linear zeroth-order coefficient. The same argument works at an escaping maximum: take pointed limits on the universal cover with centers $b\to1$. The complete nonpositively curved simply connected cover has infinite injectivity radius, and the derivative bounds give smooth pointed compactness, including the second form. The limit is flat. But $K_{I(0)}\leq-\epsilon<0$ uniformly, and (16) gives, at every center on the cover,
$$
\operatorname{area}_{I_\infty} B_{I_\infty}(P,R)
\ \geq\ C^{-1}\frac{2\pi}{\epsilon}\left(\cosh(\sqrt{\epsilon/C}\,R)-1\right).
$$
This follows from inclusion of the initial ball of radius $R/\sqrt C$, the area comparison between the two metrics and the Jacobi field comparison on the initial Cartan–Hadamard plane. At a sufficiently large **fixed** radius it contradicts a flat pointed limit, whose ball area is at most $\pi R^2$. Hence $\sup b<1$. Smooth uniform convergence, together with (14) for bounded times, gives a single strict gap $1+\det B\geq c_0>0$ along this whole flow including the limit.

Both Gauss maps are now uniformly bi-Lipschitz with respect to $I(0)$ for every $s\in[0,\infty]$. They are complete developing isometries for their own pullbacks, and their derivatives and inverse derivatives are controlled in normalized coordinates. Differentiating (5) and using (18) gives
$$
 |\partial_s p|_{\mathbb H}=|\partial_s q|_{\mathbb H}=|\nabla\Theta|_I . \tag{20}
$$
In particular the displacements from their initial maps are uniformly bounded; the tails tend uniformly to zero. Thus $q_\infty p_\infty^{-1}$ has the same boundary map $f$ as at the start. By §2 the limiting immersion in the left coordinates is exactly $G_\infty$ of (8). This proves convergence to a common core, not yet a proper path with the prescribed ends.

## 6. A proper path in a fixed fiber

Fix two data with the same value of (3), and use the same reference metrics, developing maps and lifted end identifications for both. Perform the preliminary proper adjustments in §3, using a common outer collar. Run (11) on each surface. In this section write $G_s(p)$ for the surfaces **after** using their current left Gauss maps to return to the fixed left parameter $p=D_+$. These parametrizations are smooth at each finite $s$, and converge smoothly on compact sets at $s=\infty$ by (18)–(20). In particular $G_0=G_*^k$ sufficiently far out for both surfaces. The flow between these two times has not been required to preserve the cap slope.

### Uniform comparison at an end

On each lifted end put
$$
 a_k=\arctan k,\quad r_s=a_k(1-e^{-2s}),\qquad R_s(p)=R(r_s,p)
 =\cos r_s\,G_*^k(p)+\sin r_s\,\nu_*^k(p). \tag{21}
$$
Here $R$ is the actual **equivariant** model of (10), not a diagonal half-turn constructed in unrelated left and right frames. The estimate used to cut off the flow is
$$
 G_s-R_s\ \longrightarrow\ 0 \quad\text{in normalized local } C^m\text{ on unit balls at the end, uniformly for }0\leq s\leq\infty , \tag{22}
$$
for every fixed $m$. The difference can be taken using local matrix lifts with common sign or a short exponential. This is not a statement of uniform convergence in the original unbounded ambient coordinates.

To prove it, take any sequence of centers escaping the end and normalize the two hyperbolic charts as in §3. At time zero the surfaces converge on each fixed compact set to the whole umbilic model of shape $k\mathbf1$. For bounded flow times, the bounds of §5 give subsequential smooth compactness in the original normal parametrization in these charts, by (18) and the spatial frame equations. The limits solve (11) with that complete initial surface and belong on every finite interval to the bounded-geometry uniqueness class. The explicit solution is the family of parallel shifts by $r_s$: in (7) the new angle sum is $2(a_k-r_s)$ and $r_s'=2(a_k-r_s)$. The left Gauss point stays fixed for this model. Returning to the left coordinates in the convergence is legitimate: at bounded times the inverse images of a compact ball remain in a uniformly larger ball by (16), (20) and the uniform lower singular value of $\mathrm dp_s$. The maps and inverses converge there in every fixed order. This proves (22) on any bounded time interval.

For unbounded times the integrable tails of (18), and their spatial derivatives, give uniform closeness to the limit in the same initial normalizations; at the initial centers the reference frames in those normalizations range over a compact set. The inverse left coordinate changes also have uniformly small tails on each fixed ball by the inverse derivative bounds and (20). Thus the argument is uniform in the position of the center. Alternatively take a sequence $s_n\to\infty$, compare $s_n$ with a fixed large time $S$ using these tails, take the limit of centers at time $S$, and finally let $S\to\infty$. The model shifts have the same uniform tail property. This proves (22) on the compactified time interval. Pointwise-in-time convergence at infinity would not suffice.

### The repaired path

Use one and the same pair of transition bands for the two flows on each end. Write $v=-\log y$ and let $\eta$ be a smooth cutoff from zero to one across $0<v-A<1$. On this first band replace $G_s$ by
$$
 \widetilde G_s=\exp\!\left((1-\eta(v-A))\log(G_s R_s^{-1})\right) R_s . \tag{23}
$$
Choose $A$ so large that (22) puts the relative matrix in the local logarithm branch in every normalized chart, uniformly in $s$. The local branch is natural under conjugation, hence (23) is equivariant. For example in matrix lifts it is the branch near trace $+2$ continued from the identity, with positive relative trace. One can equivalently use the short ambient exponential between the two points. The cutoff derivatives in the scaled charts are uniformly bounded. The result is uniformly $C^2$ close to the corresponding umbilic model on the band. Inside use $G_s$ without modification. Outside the first band continue by (10) with the variable shift $r_s\chi((v-A-1)/T)$, then by the unshifted $G_*^k$. The uniform margins in §3 allow one sufficiently large $T$ for all times. This keeps the immersion spacelike and $1+\det B>0$ on both bands. There is no lift problem for (23): all operations use the actual equivariant matrices, and a continuous time lift on the simply connected spatial cover times the parameter interval extends the initial lift. The possible change of a fixed projected deck lift is discrete and cannot jump. An independently specified set of absolute times on unrelated target sheets is not part of the data (3).

At $s=0$ both replacements are exactly the original, previously standardized, ends. At $s=\infty$ **the two repaired immersions coincide** since they have the same left-parametrized maximal core, the same reference collars, the same shifts and the same cutoffs. At every time the outer collar is fixed, so there is a common compact set outside which there is no variation at all. In particular we have not changed the asymptotic clock or carried out a boundary symmetry to make the endpoints agree. Each repaired immersion is complete. Its new Gauss maps need not equal the old ones inside the bands, but are developing isometries with the same equivariance and the original end identifications. They pass the bounded-distance marking test of §2. Any spatial geodesic gauge adjustment of the common tail can be chosen once and for all.

For a finite smooth path one need not differentiate a flow at infinite parameter. Stop both repaired paths at a common sufficiently large finite $S$. On the remaining compact set they are $C^2$ close to the same repaired limit, and they agree on the outer collars. Join them by the short equivariant exponential, now with constant interpolation parameter on the surface. The compact set has a strict spacelike and curvature margin, so this interpolation is admissible. Smoothly flatten the parameter at the concatenation points. For closed $\Sigma$ the same last argument applies directly on a compact fundamental region without (21)–(23).

Finally, for any of the paths just constructed write $\delta G=b\nu+\mathrm dG(V)$. The equivariance is fixed, so $b,V$ descend. Differentiating the spatial immersion equations gives in unit variables
$$
\delta I=2b\,II+\mathcal L_V I,\qquad
\delta II=\nabla^2 b+b\big(II\,I^{-1}II-I\big)+\mathcal L_V II . \tag{24}
$$
These are the ADM constraint directions with the signs of the disk action. The main portion of the path has compactly supported velocity on the quotient, and the preliminary changes have precisely the proper orders in §1. Thus the path is generated by proper constraints; positive lapse is not required of a gauge interpolation. Conversely the proper constraint flows in the indicated sector act trivially on (3), by the two flat connections or the variation of their developing maps. This proves connectedness of the fibers in the claimed sense.

## 7. Scope

For example, take the same marked hyperbolic metric $g$ in both factors, $I=g/5$, $B=2\mathbf1$. Then $K_I=-5$, both pullbacks in (3) equal $g$, and $\det B=4$. The auxiliary flow has $B(s)=\tan(e^{-2s}\arctan 2)\mathbf1$ and $I(s)=\cos^2(e^{-2s}\arctan 2)g$. It crosses $\det B=1$ without any loss of rank. On a funnel this flow changes (1) immediately, whereas (23) and the subsequent slow shift keep $B=2\mathbf1$ at infinity. This distinguishes the one-sided curvature condition from the two-sided bound and the proper path from the auxiliary flow.

The input on the ideal circles was the full smooth marking. The common maximal core was selected using the induced quasisymmetric map of the two universal circles. Merely specifying peripheral traces would not determine that map. The two constraints were used everywhere, but not the physical time equation. The angle flow is an auxiliary deformation and is generally **not** proper before the repair. After the repair the original proper quotient is the entire marked product. Its symplectic form and Hamiltonian are given by (7) of the marked-surface calculation; the pants coordinates and formulas (8)–(11) there apply for $2g-2+n>0$. For the disk use (16)–(23) of the disk calculation. For the [two-ended annulus](<Geodesic reduction on the two-ended annulus.md>) use (6)–(12) there, retaining the common translation length and dividing out the common dilation in each real factor. This removes the earlier local-image qualification in the AdS branch (2); it does not prove that every solution outside the negative-intrinsic-curvature branch can be brought into it, nor does it divide by mapping classes or select a maximal Lorentzian extension. No assertion about a global single-valued action primitive on an unmarked quotient is needed here.
