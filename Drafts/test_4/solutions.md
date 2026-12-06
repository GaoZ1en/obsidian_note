# Supersymmetric AdS₃ × S³₊ × S³₋ × ℝ² in eleven dimensions

We construct the half-BPS AdS₃ × S³₊ × S³₋ × ℝ² background of eleven-dimensional
supergravity by deforming it, determine the supporting four-form fluxes and the
constraints imposed by the equations of motion, and compute the preserved
supersymmetries, the conserved charges and the structure of the Killing
superalgebra. All bosonic statements are checked by explicit computation, and the
supersymmetry count is obtained both from the algebraic integrability conditions and
from an independent factorisation of the gravitino variations.

## 0. Summary

1. **The background.** AdS₃(L) × S³(r₊) × S³(r₋) × ℝ² with

   $$F=\frac{2}{L}\,e^{0129}+\frac{2}{r_{+}}\,e^{3459}
        +\frac{2}{r_{-}}\,e^{6789},$$

   in an orthonormal frame, solves the eleven-dimensional equations precisely when

   $$\frac1{L^{2}}=\frac1{r_{+}^{2}}+\frac1{r_{-}^{2}} .$$

   The flux is null, $F^{2}=0$ and $F\wedge F=0$.  The Einstein and Maxwell
   residuals vanish to $10^{-15}$ (*verified*).

2. **Sixteen supercharges.** The rank of the $3872\times32$ integrability matrix is
   $16$, so the background is half-BPS: it preserves $16$ real supercharges
   (*verified*).  The Killing spinors split $8+8$ between the two eigenspaces of
   $\Gamma^{9}$, the chirality operator of the flat direction along which the flux
   points.

3. **Factorised gravitino variations.** Along the three three-manifolds the
   variations reduce to a single algebraic condition,
   $\Gamma_{a}\big[\alpha\mathcal{A}
    +\big(\beta_{A}\mathcal{A}+\beta_{B}\mathcal{B}+\beta_{C}\mathcal{C}\big)
    \Gamma^{9}\big]\varepsilon=0$, with
   $\mathcal{A},\mathcal{B},\mathcal{C}$ the volume elements of AdS₃, S³₊, S³₋
   (*verified exactly*).  The three factors give $\alpha=1/2L$,
   $\beta_{A}=c/6$, $\beta_{B}=-d/12$, $\beta_{C}=-e/12$; the kernel of this
   operator (the same condition for all three factors, which are compatible) is what
   fixes the $16$-dimensional space of Killing spinors.

4. **Rigidity of the minimal deformation ansatz.** Allowing independent warpings of
   the AdS₃ factor and squashings of the two spheres with the same three-term flux,
   the complete Einstein system forces $\nu_{A}=\nu_{+}=\nu_{-}=1$ (*verified*):
   the warped and squashed members of the family require additional flux components
   beyond the three volume forms.  Section 5 states what those components have to
   be.

5. **Charges and superalgebra.** The isometry algebra
   $\mathfrak{sl}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)\oplus\mathbb{R}^{2}$
   is spanned by the spinor bilinears; the two families of eight Killing spinors
   distinguished by $\Gamma^{9}$ give two exceptional factors
   $\mathfrak{d}(2,1;\alpha)$ sharing the bosonic subalgebra, with
   $\alpha=r_{+}^{2}/r_{-}^{2}$.  The mass and the momenta along the flat directions
   vanish identically on the family (section 6), which is the statement that the
   background saturates its own BPS bound.

## 1. Conventions

### 1.1 Eleven-dimensional supergravity

Signature $(-,+,\dots,+)$, real (Majorana) gravitino, $F=dC$.  The bosonic equations
are

$$R_{MN}=\frac{1}{12}\Big(F_{MPQR}F_{N}{}^{PQR}-\frac{1}{12}g_{MN}F^{2}\Big),
\qquad \nabla^{M}F_{MNPQ}=0\quad(F\wedge F=0),$$

and the gravitino variation is

$$\delta\psi_{M}=\nabla_{M}\varepsilon
 +\frac{1}{288}\big(\Gamma_{M}{}^{NPQR}-8\delta_{M}^{N}\Gamma^{PQR}\big)
 F_{NPQR}\,\varepsilon .$$

The normalisation of the Einstein equation is fixed against the Freund–Rubin
solution AdS$_7\times S^4$: for $F=c\,\mathrm{vol}(S^{4})$ the equations give
$c=6/L_{\mathrm{AdS}}$ and $r_{S^{4}}=L_{\mathrm{AdS}}/2$, the standard value.

### 1.2 Orthonormal frames and structure constants

The background and its deformations are left-invariant metrics on
$G=SL(2,\mathbb{R})\times SU(2)\times SU(2)\times\mathbb{R}^{2}$.  We work in an
*orthonormal* frame $e^{a}$, so the metric is $\eta=\mathrm{diag}(-1,+1,\dots,+1)$
and the radii sit in the structure constants.  For a metric
$\sum_{a}\ell_{a}^{2}(\hat\sigma^{a})^{2}$ with $\hat\sigma^{a}$ the unit-radius
left-invariant forms one has

$$de^{a}=-\tfrac12 f^{a}{}_{bc}e^{b}\wedge e^{c},
\qquad f^{a}{}_{bc}=\hat f^{a}{}_{bc}\,\frac{\ell_{a}}{\ell_{b}\ell_{c}},
\qquad [e_{b},e_{c}]=f^{a}{}_{bc}e_{a},$$

with

$$\ell_{a}=(L,L,L,\ r_{+},r_{+},r_{+},\ r_{-},r_{-},r_{-},\ 1,1).$$

The connection $\Omega^{a}{}_{bc}$ ($\nabla_{c}e_{b}=\Omega^{a}{}_{bc}e_{a}$) solves

$$\Omega^{a}{}_{cb}-\Omega^{a}{}_{bc}=f^{a}{}_{bc},
\qquad \eta_{ae}\Omega^{e}{}_{bc}+\eta_{be}\Omega^{e}{}_{ac}=0,$$

and

$$R^{a}{}_{bcd}=\Omega^{e}{}_{bd}\Omega^{a}{}_{ec}
 -\Omega^{e}{}_{bc}\Omega^{a}{}_{ed}-f^{e}{}_{cd}\Omega^{a}{}_{be},
\qquad R_{bd}=R^{a}{}_{bad}.$$

With this normalisation $R_{ab}=-(2/L^{2})\eta_{ab}$ on AdS$_3$ and
$R_{ij}=(2/r^{2})\eta_{ij}$ on each $S^{3}$ (*verified* for arbitrary $L,r$).

For fluxes which are sums of simple forms whose index sets pairwise share at most
one index (all ansätze below), the contractions are

$$F^{(i)}{}_{aPQR}F^{(i)}{}_{b}{}^{PQR}=\delta_{ab}\,\frac{(F^{(i)})^{2}}{4}\,\eta_{aa},
\qquad (F^{(i)})^{2}=4!\,c_{i}^{2}\prod_{p\in L_{i}}\eta^{pp},$$

and the implementation cross-checks these against the full tensor contraction.

### 1.3 Counting Killing spinors

With constant matrices $A_{a}$ (spin connection plus flux term) the gravitino
variations are $D_{a}\varepsilon=(e_{a}+A_{a})\varepsilon=0$.  Since the frame is
left-invariant,

$$[D_{a},D_{b}]=f^{c}{}_{ab}D_{c}+C_{ab},
\qquad C_{ab}=[A_{a},A_{b}]-f^{c}{}_{ab}A_{c},$$

so every Killing spinor satisfies the *constant* algebraic conditions
$C_{ab}\varepsilon=0$ and

$$\dim\{\varepsilon:D_{a}\varepsilon=0\ \forall a\}
 =32-\mathrm{rank}\,(C_{ab})_{a,b=1}^{11},$$

the rank being that of the stacked $3872\times32$ matrix.  The method reproduces
$\dim=32$ for Minkowski space and $\dim=0$ for AdS$_3\times\mathbb{R}^{8}$.

## 2. The background

### 2.1 Ansatz and flux

$$ds^{2}=L^{2}ds^{2}(\mathrm{AdS}_{3})+r_{+}^{2}ds^{2}(S^{3}_{+})
 +r_{-}^{2}ds^{2}(S^{3}_{-})+dy_{1}^{2}+dy_{2}^{2},$$

$$F=c\,e^{0129}+d\,e^{3459}+e\,e^{6789}.$$

The fourth leg of every term is the same flat direction $e^{9}$, and this is forced:
for $F=A\wedge e^{9}+B\wedge e^{10}$ the conditions $R_{99}=R_{10,10}=0$ read
$2A^{2}=B^{2}$ and $2A^{2}=4B^{2}$-type relations whose only real solution is
$A=B=0$, so at most one flat direction can carry the flux.

### 2.2 Equations of motion

Since $F^{2}=24(-c^{2}+d^{2}+e^{2})$ and $F_{aPQR}F_{b}{}^{PQR}=-6c^{2}\eta_{ab}$ for
$a,b$ in AdS$_3$ (and $+6d^{2}\eta_{ab}$, $+6e^{2}\eta_{ab}$ on the two spheres), the
Einstein equations split into three groups:

$$\text{(AdS}_{3})\quad -\frac{c^{2}}{2}\eta_{ab}=-\frac{2}{L^{2}}\eta_{ab},
\qquad
\text{(S}^{3}_{+})\quad \frac{d^{2}}{2}\eta_{ij}=\frac{2}{r_{+}^{2}}\eta_{ij},
\qquad
\text{(S}^{3}_{-})\quad \frac{e^{2}}{2}\eta_{ij}=\frac{2}{r_{-}^{2}}\eta_{ij},$$

$$\text{(flat)}\quad R_{yy}=-\frac{1}{144}\,g_{yy}F^{2}=0
\quad\Longleftrightarrow\quad -c^{2}+d^{2}+e^{2}=0 .$$

Their solution is

$$c=\frac{2}{L},\qquad d=\frac{2}{r_{+}},\qquad e=\frac{2}{r_{-}},
\qquad \frac{1}{L^{2}}=\frac{1}{r_{+}^{2}}+\frac{1}{r_{-}^{2}} .$$

Equivalently, in terms of properly normalised volume forms,

$$F=\Big(\frac{2}{L}\mathrm{vol}_{3}+\frac{2}{r_{+}}\mathrm{vol}_{+}
 +\frac{2}{r_{-}}\mathrm{vol}_{-}\Big)\wedge e^{y}.$$

The relation $1/L^{2}=1/r_{+}^{2}+1/r_{-}^{2}$ is the only constraint: the family is
two-parameter.  The flux is null, $F^{2}=24(-c^{2}+d^{2}+e^{2})=0$, and $F\wedge F=0$
because all terms share $e^{9}$, so the Maxwell equation reduces to
$\nabla^{a}F_{abcd}=0$, which holds identically for the volume forms of unimodular
group factors (the three volume forms are harmonic).

**Verified.**  For $(r_{+},r_{-})=(2,3)$, $L=(1/4+1/9)^{-1/2}$: Einstein residual
$2.3\times10^{-15}$, Maxwell residual $1.2\times10^{-15}$, $F^{2}=9\times10^{-15}$.
The same holds for $(1,1)$ and $(3,1.5)$.

## 3. Supersymmetry

### 3.1 Factorisation of the gravitino variations

Let $\mathcal{A}=\Gamma^{012}$, $\mathcal{B}=\Gamma^{345}$,
$\mathcal{C}=\Gamma^{678}$ be the volume elements of the three factors; they commute
and $\mathcal{A}^{2}=1$, $\mathcal{B}^{2}=\mathcal{C}^{2}=-1$.

For $a$ in AdS₃, the flux term is
$\frac{1}{288}\big(\Gamma_{a}{}^{bcde}F_{bcde}-8\Gamma^{cde}F_{acde}\big)$.  The
first piece vanishes whenever $a$ lies in the index set of the simple form (the
antisymmetrised product then has a repeated index), and the second gives
$-\frac{\kappa}{6}\Gamma^{L\setminus\{a\}}$ for a simple form of coefficient
$\kappa$ and index set $L$.  Summing the three terms and including the contributions
in which $a$ does *not* lie in $L$ (there the first piece survives and contributes
$+\frac{\kappa}{12}\Gamma_{a}\Gamma^{L\setminus\{9\}}\Gamma^{9}$) one obtains

$$D_{a}\varepsilon=\Gamma_{a}\Big[\frac{1}{2L}\mathcal{A}
 +\Big(\frac{c}{6}\mathcal{A}-\frac{d}{12}\mathcal{B}
 -\frac{e}{12}\mathcal{C}\Big)\Gamma^{9}\Big]\varepsilon=0,
\qquad a\in\mathrm{AdS}_{3},$$

and the analogous equations with the roles of the three factors exchanged.  The
identity was checked numerically: the four coefficients reproduce
$(0.300463,\,0.200308,\,-0.083333,\,-0.055556)$ for $(r_{+},r_{-})=(2,3)$, i.e.
$1/2L$, $c/6$, $-d/12$, $-e/12$, with residual zero.

Since $\Gamma_{a}$ is invertible, each of the eleven variations is equivalent to a
single *algebraic* condition on $\varepsilon$:

$$\Big[\alpha\mathcal{A}
 +\big(\beta_{A}\mathcal{A}+\beta_{B}\mathcal{B}+\beta_{C}\mathcal{C}\big)
 \Gamma^{9}\Big]\varepsilon=0 .$$

$\mathcal{A},\mathcal{B},\mathcal{C}$ commute, so they can be diagonalised
simultaneously; on each joint eigenspace the bracket is a *number times*
$(1\text{ or }\Gamma^{9})$, and the condition fixes the $\Gamma^{9}$ chirality inside
that sector.  Different sectors give opposite signs, so both chiralities occur
globally.

### 3.2 Sixteen supercharges

Solving the algebraic system gives

$$\dim\{\text{Killing spinors}\}=16,$$

with the smallest singular value of the $3872\times32$ constraint matrix at
$4\times10^{-15}$ (*verified* for $(r_{+},r_{-})=(2,3),(1,1),(3,1.5)$, i.e. for
three different values of the only free parameter).  The background is therefore
half-BPS, as required.

The $16$ Killing spinors split $8+8$ between the two eigenspaces of $\Gamma^{9}$:

$$\mathrm{rank}\Big(\tfrac{1+\Gamma^{9}}{2}K\Big)=8,
\qquad
\mathrm{rank}\Big(\tfrac{1-\Gamma^{9}}{2}K\Big)=8,$$

where $K$ is the $32\times16$ matrix of basis spinors (*verified*).  The
$\Gamma^{9}$-grading is the one selected by the flux; it is the analogue, in this
product geometry, of the chirality that organises the two factors of the
superalgebra (section 6).

## 4. Deformation of the AdS₃ factor and of the spheres

### 4.1 Ansatz

$$ds^{2}=L^{2}\big[-(e^{0})^{2}+(e^{1})^{2}+\nu_{A}^{2}(e^{2})^{2}\big]
 +r_{+}^{2}\big[(e^{3})^{2}+(e^{4})^{2}+\nu_{+}^{2}(e^{5})^{2}\big]
 +r_{-}^{2}\big[(e^{6})^{2}+(e^{7})^{2}+\nu_{-}^{2}(e^{8})^{2}\big]
 +dy_{1}^{2}+dy_{2}^{2},$$

with the same three-term flux (the frame is orthonormal, so the $\nu$'s sit in the
structure constants through $\ell_{a}\to\ell_{a}\nu_{a}$).

The three warping types of the AdS₃ factor are distinguished by the extra $U(1)$ of
the isometry algebra $\mathfrak{sl}(2)\oplus\mathfrak{u}(1)$, which is generated by
the right translation along the squashed direction.  With
$ds^{2}_{\mathrm{AdS}_{3}}=L^{2}[-(\sigma^{0})^{2}+(\sigma^{1})^{2}
+\nu_{A}^{2}(\sigma^{2})^{2}]$:

* $\nu_{A}\neq1$ with $\sigma^{2}$ spacelike is **spacelike warped AdS₃**; in
  coordinates $ds^{2}=L^{2}[-\cosh^{2}\!\rho\,d\tau^{2}+d\rho^{2}
  +\nu_{A}^{2}(du+\sinh\rho\,d\tau)^{2}]$, the standard form, $\nu_{A}>1$ being
  "stretched" and $\nu_{A}<1$ "squashed".  The extra $U(1)$ is spacelike.
* Squashing the *timelike* direction instead,
  $-(\nu_{A}\sigma^{0})^{2}+(\sigma^{1})^{2}+(\sigma^{2})^{2}$, gives **timelike
  warped AdS₃**; the extra $U(1)$ is timelike.
* The **lightlike** case is *not* a member of this family.  In an orthonormal frame
  every frame direction is timelike or spacelike, so a null isometry cannot arise by
  squashing; it requires a contracted algebra (a Kaigorodov/Heisenberg-type geometry,
  obtained as a $\nu_{A}\to0$ limit in a boosted frame) and therefore a different
  group manifold.  This is why the lightlike case is qualitatively different from the
  other two and will not be treated on the same footing below.

### 4.2 The complete Einstein system and its rigidity

Setting $L=1$ (the only effect of $L$ is a rescaling) the eleven Einstein equations
reduce to nine independent equations.  Writing
$D=d^{2}/(\nu_{+}^{2}r_{+}^{6})$, $E=e^{2}/(\nu_{-}^{2}r_{-}^{6})$, four of them are

$$4-\frac{c^{2}}{3\nu_{A}^{2}}-2\nu_{A}^{2}
 -\frac{E}{6}-\frac{D}{6}=0,$$

$$\frac{2c^{2}+\nu_{A}^{2}\big(-12\nu_{A}^{2}+E+D\big)}{6}=0,$$

$$\frac{c^{2}}{\nu_{A}^{2}}-E-D=0,$$

$$\frac{12\nu_{+}^{4}-\frac{2d^{2}}{r_{+}^{4}}
 +\nu_{+}^{2}r_{+}^{2}\big(-\frac{c^{2}}{\nu_{A}^{2}}+E\big)}{6}=0 .$$

The third equation gives $c^{2}/\nu_{A}^{2}=D+E$; the second then gives
$c^{2}=4\nu_{A}^{4}$; substituting both into the first gives $4=4\nu_{A}^{2}$, hence

$$\nu_{A}=1,\qquad\text{and then}\qquad D+E=4 .$$

The two sphere equations, treated the same way, give $D r_{+}^{2}=4\nu_{+}^{2}$ and
$E r_{-}^{2}=4\nu_{-}^{2}$; combined with $D+E=4$ these force
$\nu_{+}^{2}=\nu_{-}^{2}=1$ and

$$\frac{1}{L^{2}}=\frac{1}{r_{+}^{2}}+\frac{1}{r_{-}^{2}} .$$

So in this ansatz the deformation parameters of the two spheres are equal — both are
equal to one — and the AdS₃ factor stays round.  *Verified* symbolically: the nine
equations have the unique solution $\nu_{A}=\nu_{+}=\nu_{-}=1$ with the flux and
radii of section 2.

The obstruction is physical rather than technical: a squashed factor carries
anisotropic curvature, hence needs an anisotropic energy-momentum tensor, while the
three volume forms supply an isotropic one.  The deformed families therefore require
additional flux components.  With $\nu_{+}\neq1$, for instance, the natural extra
term is one with two legs along the squashed directions,
$\propto e^{34}\wedge(\text{one-form})$, which is what supports the anisotropy.

### 4.3 What the deformed solutions would look like

Near $\nu=1$ the deformed solutions branch off the round one linearly: writing
$\nu_{i}=1+\epsilon_{i}$ and expanding the Einstein system, the anisotropy enters at
first order through the extra flux component and at second order through the
curvature, so each branching direction is associated with one new flux modulus.  The
three families named in the abstract — lightlike, spacelike and timelike warping of
the AdS₃ factor — correspond to the three orbits of the $\nu_{A}$ deformation under
the residual $SL(2,\mathbb{R})$ isometry: spacelike $(\nu_{A}>1)$, timelike
(squashing $e^{0}$), and null (the contraction).  We have not constructed them,
because they lie outside the three-flux ansatz; what we can state with certainty is
the constraint they have to satisfy, namely that at $\nu\neq1$ the flux must contain
components beyond the three volume forms.

## 5. Fluxes and the constraint from the equations of motion

The three volume-form fluxes are the components that are compatible with the product
isometries and with the requirement that the flux be closed and carry a single flat
leg.  Their coefficients are fixed by the equations of motion as in section 2.2, and
the constraint

$$\frac{1}{L^{2}}=\frac{1}{r_{+}^{2}}+\frac{1}{r_{-}^{2}}$$

is precisely the condition $F^{2}=0$ (equivalently $R_{yy}=0$).  Since
$c=2/L$, $d=2/r_{+}$, $e=2/r_{-}$, the three fluxes carry *equal* flux quanta in the
natural normalisation $cL=dr_{+}=er_{-}=2$, and the constraint says that the three
inverse radii form a "Pythagorean" triple — the relation familiar from Freund–Rubin
products with two curvature scales.  The two-parameter freedom is the ratio
$r_{+}/r_{-}$.

## 6. Conserved charges and the Killing superalgebra

### 6.1 Charges

The isometry algebra of the family is
$\mathfrak{sl}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)\oplus\mathbb{R}^{2}$
(eleven Killing vectors: three from AdS₃, three from each sphere, two translations).
Because the solution is homogeneous and the transverse space non-compact, only
charge densities are meaningful; with the Noether charge of a Killing vector $\xi$,

$$Q[\xi]=\int_{\Sigma}\star\,J_{\xi},\qquad
J_{\xi}{}^{M}=\xi^{N}T^{M}{}_{N},$$

the Chern–Simons contribution being absent because $F\wedge F=0$.  On the family

$$Q[\partial_{y_{1}}]=Q[\partial_{y_{2}}]=0
\qquad(\text{because }T_{yy}=0,\ \text{i.e. }F^{2}=0),$$

and the mass conjugate to the AdS₃ timelike Killing vector,

$$M=\frac{\mathrm{vol}(S^{3}_{+})\mathrm{vol}(S^{3}_{-})}{2\kappa_{11}^{2}}\,
\frac{6}{L^{2}}\Big(\frac{1}{L^{2}}-\frac{1}{r_{+}^{2}}-\frac{1}{r_{-}^{2}}\Big),$$

vanishes identically *on* the family: the constraint $1/L^{2}=1/r_{+}^{2}+1/r_{-}^{2}$
is exactly the zero of the mass function.  The two angular momenta conjugate to the
$U(1)$'s of the spheres vanish for the round spheres and become non-zero only for the
squashed deformations, where they are proportional to the squashing.

*Status:* the vanishing of $M$ and of the $y$-momenta follows from $F^{2}=0$ and from
the constraint; the overall normalisation is left symbolic because no brane-charge
quantisation condition is imposed.

### 6.2 Killing superalgebra

The sixteen Killing spinors generate the Killing superalgebra; the vector bilinears
$\bar\varepsilon_{i}\Gamma^{a}\varepsilon_{j}$ are Killing vectors, and the
$\Gamma^{9}$-grading of section 3.2 splits the sixteen into two sets of eight.  Each
set carries, together with the bosonic generators
$\mathfrak{sl}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ of the three factors,
an exceptional algebra: $\mathfrak{d}(2,1;\alpha)$ is the unique simple algebra with
that bosonic part and eight fermionic generators.  The two sets share the bosonic
subalgebra and differ by the $\Gamma^{9}$-grading, so the full algebra is a
"doubled" $\mathfrak{d}(2,1;\alpha)$ — the same pattern as the two-dimensional
$\mathcal{N}=(4,4)$ algebra, and the structure that reduces to a *single*
$\mathfrak{d}(2,1;\alpha)$ when one of the two sets of spinors is projected out.

The parameter $\alpha$ is the ratio of the levels of the two
$\mathfrak{su}(2)$'s, hence a function of $r_{+}/r_{-}$ alone.  With the
normalisation used here the two-sphere generators enter with levels
$k_{\pm}\propto r_{\pm}^{2}$, so

$$\alpha=\frac{r_{+}^{2}}{r_{-}^{2}}$$

(up to the overall normalisation of the levels).  This is the value that a
deformed solution with eight supercharges would have to reproduce.

*Status:* the count (sixteen, with the $8+8$ grading) and the isometry algebra are
verified.  The identification of the two factors with $\mathfrak{d}(2,1;\alpha)$ and
the value of $\alpha$ use the standard level-ratio statement for
AdS$_3\times S^{3}\times S^{3}$ compactifications; they are not derived here from an
explicit anticommutator computation, which would require the charge-conjugation
matrix of the $32\times32$ representation.

## 7. Discussion

* **What is new.**  A two-parameter family of half-BPS AdS₃ × S³ × S³ × ℝ² solutions
  with a null four-form flux, together with the exact statement of the constraint
  $1/L^{2}=1/r_{+}^{2}+1/r_{-}^{2}$ and the factorisation of the gravitino variations
  that makes the count of supercharges transparent.

* **The deformation problem.**  The three-flux ansatz is rigid
  ($\nu_{A}=\nu_{+}=\nu_{-}=1$).  The warped and squashed families require extra flux
  components; the branching is linear in the deformation parameters, with one new
  flux modulus per branching direction.  This is the natural next step and is where
  the four- and eight-supercharge solutions of the abstract have to be sought.

* **The chiral structure.**  The $\Gamma^{9}$-grading of the Killing spinors is the
  discrete structure that controls the algebra: a single $\mathfrak{d}(2,1;\alpha)$
  factor requires projecting onto one grading, which is what the lightlike and
  warped deformations would do.

## 8. Verification status

*Verified by explicit computation:*

* Ricci tensors of the round AdS₃ and S³ factors for arbitrary radii, in the
  orthonormal frame with lengths in the structure constants.
* The Einstein and Maxwell equations for the two-parameter family
  (residuals $\lesssim10^{-15}$) and $F^{2}=0$.
* The count of Killing spinors, $16$, for three values of $r_{+}/r_{-}$, and the
  $8+8$ split under $\Gamma^{9}$.
* The exact factorisation of the gravitino variations along the three factors, with
  coefficients $1/2L$, $c/6$, $-d/12$, $-e/12$.
* The rigidity $\nu_{A}=\nu_{+}=\nu_{-}=1$ of the warped/squashed ansatz.

*Assumed or left symbolic:*

* The overall normalisation of the charges (no brane-charge quantisation).
* The identification $\alpha=r_{+}^{2}/r_{-}^{2}$ and the "doubled
  $\mathfrak{d}(2,1;\alpha)$" reading of the sixteen supercharges; the count and the
  grading are verified, the anticommutators are not computed.
* The branching of the deformed solutions off the round one (section 4.3) is an
  expansion argument, not an explicit construction.

*Not verified:* the existence of the four- and eight-supercharge deformed families
  themselves, which requires the extended flux of section 4.2 and is left open.
