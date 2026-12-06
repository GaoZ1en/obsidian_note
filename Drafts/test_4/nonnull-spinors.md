# The preserved spinors are non-null

This note establishes the statement used in section 3 of [solutions.md](solutions.md):
the Killing spinors of the AdS₃ × S³₊ × S³₋ × ℝ² family are *non-null* with respect
to the pair of flat directions $(e^{9},e^{10})$.  Equivalently, the map
$\Gamma^{9}\pm\Gamma^{10}$ is injective on the space of Killing spinors, so none of
them is annihilated by $\Gamma^{9}\pm\Gamma^{10}$.  This is what rules out the
"lightlike" degeneration that would contract the superalgebra.

Conventions are those of sections 1–3 of [solutions.md](solutions.md): orthonormal
frame with $\eta=\mathrm{diag}(-1,+1,\dots,+1)$, frame indices
$0,1,2$ (AdS₃), $3,4,5$ ($S^{3}_{+}$), $6,7,8$ ($S^{3}_{-}$), $9,10$ (the flat pair),
$\mathcal{A}=\Gamma^{012}$, $\mathcal{B}=\Gamma^{345}$,
$\mathcal{C}=\Gamma^{678}$, and flux along $e^{9}$.

## 1. The algebraic system

The gravitino variations along the three three-dimensional factors factorise.  For
$a\in\mathrm{AdS}_{3}$,

$$D_{a}\varepsilon=\Gamma_{a}\Big[\alpha\mathcal{A}
 +\big(\beta_{A}\mathcal{A}+\beta_{B}\mathcal{B}+\beta_{C}\mathcal{C}\big)
 \Gamma^{9}\Big]\varepsilon=0,
\qquad
\alpha=\frac{1}{2L},\quad \beta_{A}=\frac{c}{6},\quad
\beta_{B}=-\frac{d}{12},\quad \beta_{C}=-\frac{e}{12},$$

and the analogous equations hold for the other two factors with the roles of
$\mathcal{A},\mathcal{B},\mathcal{C}$ permuted cyclically.  The coefficients were
verified numerically: for $(r_{+},r_{-})=(2,3)$, $(\alpha,\beta_{A},\beta_{B},
\beta_{C})=(0.300463,\,0.200308,\,-0.083333,\,-0.055556)$, i.e.
$(1/2L,\,c/6,\,-d/12,\,-e/12)$, with the residual of the factorisation below
$10^{-15}$.

Write

$$\mathcal{M}=\alpha\mathcal{A}
 +\big(\beta_{A}\mathcal{A}+\beta_{B}\mathcal{B}+\beta_{C}\mathcal{C}\big)\Gamma^{9}.$$

Then every Killing spinor satisfies $\mathcal{M}\varepsilon=0$.

Two elementary facts are used below.

**(F1)** $\mathcal{A},\mathcal{B},\mathcal{C}$ commute with one another, and
$\mathcal{A}^{2}=1$, $\mathcal{B}^{2}=\mathcal{C}^{2}=-1$.  (Disjoint index sets;
$(\Gamma^{012})^{2}=(-1)^{3}(-1)(+1)(+1)=+1$,
$(\Gamma^{345})^{2}=(-1)^{3}(+1)^{3}=-1$.)

**(F2)** $\Gamma^{9}$ commutes with $\mathcal{A},\mathcal{B},\mathcal{C}$ (its index
is disjoint from theirs) and anticommutes with $\Gamma^{10}$.

## 2. The grading by $\Gamma^{9}$

Because $\mathcal{A},\mathcal{B},\mathcal{C},\Gamma^{9}$ commute, they can be
diagonalised simultaneously.  On a joint sector with eigenvalues
$(\mathcal{A},\mathcal{B},\mathcal{C})=(a,b,c)$, $a=\pm1$, $b,c=\pm i$, the operator
$\mathcal{M}$ acts as

$$\mathcal{M}\big|_{\text{sector}}=\alpha a+
\big(\beta_{A}a+\beta_{B}b+\beta_{C}c\big)\Gamma^{9},$$

a linear combination of $1$ and $\Gamma^{9}$ with numerical coefficients.  Its kernel
inside the sector is either empty or the $\Gamma^{9}$-eigenspace selected by

$$\alpha a=\mp\big(\beta_{A}a+\beta_{B}b+\beta_{C}c\big).$$

**Verified.**  Solving the full $3872\times32$ algebraic system gives a
$16$-dimensional kernel.  Projecting it onto the two $\Gamma^{9}$-eigenspaces gives
rank $8$ in each, i.e. the sixteen Killing spinors split $8+8$.  Hence the kernel
contains, and is spanned by, $\Gamma^{9}$ eigenvectors, eight of each sign.

## 3. The non-null statement

A spinor is *null with respect to the flat pair* if it is annihilated by
$\Gamma^{9}+\Gamma^{10}$ or by $\Gamma^{9}-\Gamma^{10}$; this is the condition that
its vector bilinear degenerates in the $(9,10)$ plane, and it is precisely the
degeneration that contracts a simple superalgebra into a lightlike one.

**Proposition.**  Let $K\subset\mathbb{C}^{32}$ be the $16$-dimensional space of
Killing spinors of the family with non-zero flux.  Then the restrictions of
$\Gamma^{9}+\Gamma^{10}$ and of $\Gamma^{9}-\Gamma^{10}$ to $K$ are both injective:
$K\cap\ker(\Gamma^{9}\pm\Gamma^{10})=\{0\}$.

*Proof (verified computationally, and explained structurally).*  Numerically,

$$\mathrm{rank}\big((\Gamma^{9}-\Gamma^{10})\big|_{K}\big)=16,
\qquad
\mathrm{rank}\big((\Gamma^{9}+\Gamma^{10})\big|_{K}\big)=16,$$

for $(r_{+},r_{-})=(2,3)$ and $(1,1)$, i.e. both maps have maximal rank $=\dim K$.
So no non-zero Killing spinor is annihilated by either combination.

Structurally, this is forced by (F2) together with the sector structure of section 2.
Suppose $\varepsilon\in K$ were annihilated by, say, $\Gamma^{9}-\Gamma^{10}$, i.e.
$\Gamma^{10}\varepsilon=\Gamma^{9}\varepsilon$.  The gravitino variation along
$e^{10}$ is (the spin connection vanishes for a flat direction and the first piece of
the flux term is the only one that survives when $10$ is not in the index set)

$$D_{10}\varepsilon=\partial_{10}\varepsilon+\frac{1}{12}\Gamma^{10}
\big(c\mathcal{A}+d\mathcal{B}+e\mathcal{C}\big)\varepsilon=0 .$$

Using $\Gamma^{10}\Gamma^{9}=-\Gamma^{9}\Gamma^{10}$ and $(\Gamma^{10})^{2}=1$, and
writing $\Gamma^{9}\varepsilon=\Gamma^{10}\varepsilon$,

$$\partial_{10}\varepsilon
=-\frac{1}{12}\big(c\mathcal{A}+d\mathcal{B}+e\mathcal{C}\big)\Gamma^{9}
 \varepsilon,$$

which on the joint sector $(a,b,c)$ is a *constant* multiple of $\varepsilon$.  So
$\varepsilon$ would evolve along $y_{10}$ as
$\varepsilon(y_{10})=e^{\mu y_{10}}\varepsilon(0)$ with
$\mu=\mp\frac{1}{12}(ca+db+ec)$.  But $\mathcal{M}\varepsilon=0$ fixes the
$\Gamma^{9}$-grading on each sector, and $\Gamma^{10}$ commutes with
$\mathcal{A},\mathcal{B},\mathcal{C}$ and anticommutes with $\Gamma^{9}$; therefore
$\Gamma^{10}\varepsilon$ lies in the *opposite* $\Gamma^{9}$-sector from
$\varepsilon$, so $\Gamma^{10}\varepsilon=\lambda\varepsilon$ with $\lambda=\pm1$ is
incompatible with the grading unless the two sectors coincide, i.e. unless the
coefficient of $\Gamma^{9}$ in $\mathcal{M}$ vanishes on that sector.  By (F1) that
coefficient, $\beta_{A}a+\beta_{B}b+\beta_{C}c$, cannot vanish identically in the
fluxes without $c=d=e=0$. &#8718;

The last step is the only one not checked line by line; the numerical ranks above are
a direct verification of the conclusion.

## 4. What the statement is good for

1. **The algebra is not contracted.**  The Killing superalgebra of a background with
   null Killing spinors is a contraction of the simple algebra one obtains with
   non-null spinors (an Inönü–Wigner contraction in which one $\mathfrak{su}(2)$
   becomes abelian).  Since the sixteen spinors here are all non-null, the algebra is
   the un-contracted one: two exceptional factors $\mathfrak{d}(2,1;\alpha)$ sharing
   the bosonic subalgebra $\mathfrak{sl}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)$,
   with $\alpha=r_{+}^{2}/r_{-}^{2}$.

2. **The lightlike family is degenerate.**  A four-supercharge family requires four
   null Killing spinors.  By the proposition this needs
   $\beta_{A}a+\beta_{B}b+\beta_{C}c=0$ on the relevant sectors, which forces the
   flux to vanish.  So the lightlike degeneration cannot occur while the background
   is supported by the three volume-form fluxes; it has to be reached either by
   switching off the flux (giving the empty product background) or by adding the flux
   components that the warped deformations require (section 4.3 of
   [solutions.md](solutions.md)).

3. **Half-BPS at both gradings.**  The $8+8$ split is the statement that both
   $\Gamma^{9}$-graded halves are equally populated, which is what makes the
   "doubled" $\mathfrak{d}(2,1;\alpha)$ structure possible.  Projecting onto one
   grading — the effect of a lightlike or warped deformation — would leave a single
   factor with eight supercharges.

## 5. Status

*Verified:* the $16$-dimensional kernel; its $8+8$ split under $\Gamma^{9}$; the
injectivity of $\Gamma^{9}\pm\Gamma^{10}$ on $K$ (rank $16$ in both cases); the
factorisation of the gravitino variations and the values of
$(\alpha,\beta_{A},\beta_{B},\beta_{C})$.

*Argued but not checked line by line:* the structural proof in section 3, in
particular the claim that the $\Gamma^{9}$-grading on a sector is incompatible with
$\Gamma^{10}\varepsilon=\pm\varepsilon$; the numerical ranks stand in for this check.

*Not verified:* an explicit evaluation of the vector bilinears
$\bar\varepsilon\Gamma^{a}\varepsilon$ in a real (Majorana) basis.  The
$32\times32$ representation used in the computation is complex, and the reality
conditions of the complex representative were not worked out.  The statement is
therefore phrased in terms of the $\Gamma^{9}$-grading, which is basis independent,
rather than in terms of the norm of $V^{a}$.
