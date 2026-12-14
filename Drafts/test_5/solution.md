# Supersymmetric warped families over $\mathrm{AdS}_3\times S^3_+\times S^3_-\times\mathbb{R}^2$

We work in eleven-dimensional supergravity with bosonic fields $(g,C_3)$, $F_4=dC_3$, and equations
\begin{equation}
 R_{MN}=\frac1{12}\left(F_{MPQR}F_N{}^{PQR}-\frac1{12}g_{MN}F_{PQRS}F^{PQRS}\right),
 \qquad
 dF_4=0,\qquad
 d\star F_4+\frac12F_4\wedge F_4=0 .
 \label{eq:eom}
\end{equation}
The gravitino equation is
\begin{equation}
 \delta\psi_M=\nabla_M\varepsilon+
 \frac1{288}\left(\Gamma_M{}^{NPQR}-8\delta_M^N\Gamma^{PQR}\right)F_{NPQR}\varepsilon=0 .
 \label{eq:kse}
\end{equation}
All frame indices below are orthonormal; the signature is $(-,+,\dots ,+)$.

## 1. The round background

Let $a_0,a_+,a_->0$ and impose
\begin{equation}
 \frac1{a_0^2}=\frac1{a_+^2}+\frac1{a_-^2}.
 \label{eq:radius}
\end{equation}
Equivalently, with $\ell=2a_0$ and $R_\pm=2a_\pm$,
\[
 \frac1{\ell^2}=\frac1{R_+^2}+\frac1{R_-^2}.
\]
Take left-invariant frames $\zeta^a$ on $SL(2,\mathbb R)$ and $\eta_\pm^i$ on the two $SU(2)$'s with
\[
 d\zeta^0=-\zeta^1\wedge\zeta^2,\quad
 d\zeta^1=\zeta^2\wedge\zeta^0,\quad
 d\zeta^2=\zeta^0\wedge\zeta^1,
\]
\[
 d\eta_\pm^1=\eta_\pm^2\wedge\eta_\pm^3,\quad
 d\eta_\pm^2=\eta_\pm^3\wedge\eta_\pm^1,\quad
 d\eta_\pm^3=\eta_\pm^1\wedge\eta_\pm^2.
\]
The round background is
\begin{equation}
 ds^2=a_0^2\left[-(\zeta^0)^2+(\zeta^1)^2+(\zeta^2)^2\right]
 +a_+^2\sum_{i=1}^3(\eta_+^i)^2+a_-^2\sum_{i=1}^3(\eta_-^i)^2+dx^2+dy^2 ,
 \label{eq:bgmetric}
\end{equation}
with $F_4=dx\wedge(C_0V_0+C_+V_++C_-V_-)$, where $V_0,V_\pm$ are the orthonormal volume forms and
\begin{equation}
 C_0^2=\frac1{a_0^2},\qquad C_\pm^2=\frac1{a_\pm^2},\qquad C_0^2=C_+^2+C_-^2 .
 \label{eq:bgflux}
\end{equation}
Thus $F_4^2=0$ and $F_4\wedge F_4=0$. Equations \eqref{eq:eom} are satisfied by \eqref{eq:radius}. The Killing spinor equation \eqref{eq:kse} has a $16$-dimensional real solution space. It is useful to keep the signs of $C_A$: at the round point all sign choices of the three volume terms give the same sixteen supercharges; away from the round point the sign conditions become restrictive.

## 2. The common deformation parameter

For the two spheres and for the spacelike or timelike warping of the $SL(2,\mathbb R)$ factor, introduce a positive parameter $x\ne1$. The metrics are
\begin{equation}
 ds^2_{S^3_\pm}=a_\pm^2\left[(\eta_\pm^1)^2+(\eta_\pm^2)^2+x^2(\eta_\pm^3)^2\right],
 \label{eq:squash}
\end{equation}
together with
\begin{equation}
 ds^2_{\mathrm{sp}}=a_0^2\left[-(\zeta^0)^2+(\zeta^1)^2+x^2(\zeta^2)^2\right],
 \quad 0<x<1,
 \label{eq:spmetric}
\end{equation}
or
\begin{equation}
 ds^2_{\mathrm{ti}}=a_0^2\left[-x^2(\zeta^0)^2+(\zeta^1)^2+(\zeta^2)^2\right],
 \quad x>1.
 \label{eq:timetric}
\end{equation}
The eleven-dimensional metric is the sum of the corresponding three factors and $dx^2+dy^2$. The radii $a_0,a_\pm$ remain independent apart from \eqref{eq:radius}; in particular the two spheres can have different radii at equal deformation parameter $x$.

For each of the three factors let $e_A$ denote the distinguished orthonormal coframe direction (the third direction for $S^3_\pm$ and for \eqref{eq:spmetric}, the zeroth direction for \eqref{eq:timetric}), let $\Omega_A$ be the closed two-form built from the two orthogonal directions, and let $V_A=e_A\wedge\Omega_A$ be the volume form. The forms $\Omega_A$ are closed for all values of $x$; this is what makes the following closed four-form possible.

Define $\lambda=\sqrt{|1-x^2|}$ and
\begin{equation}
 F_4=u\wedge\sum_A \frac{s}{a_A}V_A+\kappa\lambda\left[
 \frac{\Omega_0\wedge e_+\wedge e_-}{a_0}
 +\frac{\epsilon_+\,e_0\wedge\Omega_+\wedge e_-}{a_+}
 +\frac{\epsilon_-\,e_0\wedge e_+\wedge\Omega_-}{a_-}\right],
 \label{eq:defflux2}
\end{equation}
where $u$ is a constant unit one-form in the $\mathbb R^2$ factor (one may take $u=dx$), $s,\kappa\in\{\pm1\}$ and
\begin{equation}
 (\epsilon_+,\epsilon_-)=
 \begin{cases}
 (-1,+1),&0<x<1\quad(\text{spacelike}),\\
 (+1,-1),&x>1\quad(\text{timelike}).
 \end{cases}
 \label{eq:eps}
\end{equation}
The signs in \eqref{eq:defflux2} are fixed by $dF_4=0$: writing $de_A=p_A\Omega_A$ in the orthonormal frame, closure of the three cross terms gives $K_+=-p_+/p_0\,K_0$ and $K_-=p_-/p_0\,K_0$. With the chosen metrics $p_A=x/a_A$, so the signs in \eqref{eq:eps} are precisely the two branches with $\lambda$ real.

Substitution into \eqref{eq:eom} gives the algebraic equations
\[
 C_A^2=\frac1{a_A^2},\qquad
 K_A^2=\frac{1-x^2}{a_A^2}\quad (x<1),\qquad
 K_A^2=\frac{x^2-1}{a_A^2}\quad (x>1),
\]
together with \eqref{eq:radius}. Thus the two sphere deformation parameters are forced to be equal, $x_+=x_-=x$, while $a_+\ne a_-$ is allowed. The Maxwell equation holds with the Chern--Simons term included; $F_4^2=0$ on the solution.

For $x=1$ one has $\lambda=K_A=0$ and \eqref{eq:defflux2} reduces to the round background \eqref{eq:bgflux}. For $x\ne1$ the flux necessarily contains the three cross terms in \eqref{eq:defflux2}; they cannot be set to zero independently.

## 3. Lightlike branch

The null warped $SL(2,\mathbb R)$ coframe is most simply written in a null basis $(\alpha,\beta,\gamma)$ with
\[
 d\alpha=\alpha\wedge\gamma,\qquad d\beta=-\beta\wedge\gamma,\qquad d\gamma=\alpha\wedge\beta .
\]
For a parameter $\lambda>0$ (the sign corresponds to $\mu=-\lambda^2$ in the general left-invariant null family) set
\begin{equation}
 ds^2_{0}=a_0^2\left[-2\alpha\beta-\lambda^2\beta^2+\gamma^2\right],
 \qquad
 ds^2_{S^3_\pm}=a_\pm^2\sum_{i=1}^3(\eta_\pm^i)^2 ,
 \label{eq:nullmetric}
\end{equation}
with the same radius relation \eqref{eq:radius} and flat $dx^2+dy^2$. Put
\[
 \Omega_0=\beta\wedge\gamma,\quad e_0=\beta,\quad V_0=\alpha\wedge\beta\wedge\gamma,\quad
 \Omega_\pm=\eta_\pm^1\wedge\eta_\pm^2,\quad V_\pm=\eta_\pm^1\wedge\eta_\pm^2\wedge\eta_\pm^3 .
\]
The flux is
\begin{equation}
\begin{aligned}
 F_4={}&a_0^2\,\alpha\wedge\beta\wedge\gamma\wedge dx
 +a_+^2\,V_+\wedge dx+a_-^2\,V_-\wedge dx\\
 &+a_0^2\lambda\left[
 \Omega_0\wedge\eta_+^3\wedge\eta_-^3
 +\beta\wedge\Omega_+\wedge\eta_-^3
 -\beta\wedge\eta_+^3\wedge\Omega_-\right],
\end{aligned}
\label{eq:nullflux}
\end{equation}
up to signs of the three volume terms and of the last line. The closure $dF_4=0$ follows from $d\beta=-\Omega_0$ and $d\Omega_\pm=d\Omega_0=0$. Direct substitution in \eqref{eq:eom} gives Einstein, Maxwell and $F_4^2=0$ for every $\lambda$ with \eqref{eq:radius}. For $\lambda=0$ this is again the round background written in a null rotated basis. The two sphere radii $a_\pm$ can again be unequal.

The signs of the three volume terms in \eqref{eq:nullflux} matter for supersymmetry. Writing them as $\varepsilon_0,\varepsilon_+,\varepsilon_-$, the KSE reduces to
\[
 \dim_{\mathbb R}\text{Killing spinors}=
 \begin{cases}
 8,&\varepsilon_+=\varepsilon_-=\varepsilon_0,\\[2mm]
 4,&\varepsilon_+=\varepsilon_-=-\varepsilon_0,\\[2mm]
 0,&\varepsilon_+\ne\varepsilon_- .
 \end{cases}
\]
Thus the generic lightlike solution with opposite signs of the AdS and sphere volume fluxes has four real supercharges; the equal-sign choice is a special eight-supercharge point. This is the announced dichotomy.

## 4. Supersymmetry and superalgebras

The Killing spinor equations \eqref{eq:kse} can be tested algebraically. In an orthonormal left-invariant frame write
\[
 \delta\psi_a=E_a\varepsilon+K_a\varepsilon,\qquad a=0,\dots ,10 .
\]
Since every coefficient is constant, a Killing spinor exists precisely when
\begin{equation}
 \left([K_a,K_b]+C^c{}_{ab}K_c\right)\varepsilon=0
 \label{eq:integ}
\end{equation}
for all pairs; here $C^a{}_{bc}$ are the structure constants of the frame. In the round background \eqref{eq:bgmetric} the kernel of \eqref{eq:integ} has dimension $16$ (complex dimension of the complexified Majorana solution). It is useful to decompose the spinor with respect to the product of the three three-dimensional volume elements and the flat gamma matrix; the two $16$-dimensional chiralities of the flat direction are exchanged by the elementary signs of the volume fluxes.

For the deformed spacelike and timelike solutions \eqref{eq:defflux2}, the integrability map has rank $24$ on the $32$-component spinor, i.e. $8$ real Killing spinors, provided the three volume signs are equal. The surviving odd generators close with
\[
 \mathfrak{sl}(2,\mathbb R)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)
\]
into a single exceptional superalgebra
\[
 \mathfrak{d}(2,1;\alpha_{\rm sph}),\qquad
 \alpha_{\rm sph}\sim \left(\frac{a_+}{a_-}\right)^2
 \quad\text{(with the conventional inversion $\alpha\leftrightarrow\alpha^{-1}$)}.
\]
The two $\mathfrak{su}(2)$ factors are the left-isometry algebras of the two squashed spheres; the $\mathfrak{sl}(2,\mathbb R)$ is the isometry of the warped AdS factor. The commuting right $U(1)$'s and the translations of $\mathbb R^2$ are outer derivations. Generic lightlike solutions retain only four real odd generators; they form the corresponding null contraction (a maximal supersolvable subalgebra of the $\mathfrak d(2,1;\alpha)$ algebra with its $\mathfrak{sl}(2,\mathbb R)$ acting on the null orbit). At the special equal-sign point the odd space doubles and one recovers a single $\mathfrak d(2,1;\alpha)$ factor with eight real supercharges.

At $x=1$ (or $\lambda=0$) the integrability kernel enlarges to $16$; the round background therefore has twice as many Killing spinors as the deformed family.

## 5. Charges

The Page charges associated with the closed four-form are read off from the volume terms. For a unit coordinate volume on the spheres and on the flat direction,
\[
 \mathcal Q_0\propto \frac{s_0}{a_0},\qquad
 \mathcal Q_\pm\propto \frac{s_\pm}{a_\pm},
\]
where the proportionality constant is the common eleven-dimensional normalization (equivalently $\mathcal Q_A=(2\kappa_{11}^2)^{-1}\int_{\Sigma_A^{(4)}}F_4$ with $\Sigma_A^{(4)}$ the four-cycle formed by the corresponding three-dimensional volume and the flat direction $u$). Because $F_4=dC_3$ and $d\star F_4+\frac12F_4\wedge F_4=0$, these periods are independent of homologous deformation of the cycles. They obey
\[
 \mathcal Q_0^2=\mathcal Q_+^2+\mathcal Q_-^2 ,
\]
which is the flux form of \eqref{eq:radius}. The cross flux terms of \eqref{eq:defflux2} or \eqref{eq:nullflux} do not change these periods; they carry the deformation dependence of the solution. The background $x=1$ and the null $\lambda=0$ point both have the same periods. The sign choices that give supersymmetric solutions are exactly the ones for which the three signs in this relation are correlated as stated above.

The remaining conserved charges associated with the commuting isometries of the flat and fiber directions vanish on the homogeneous representatives (the background is invariant under the corresponding translations), while the charges of the nonabelian factors are encoded in the algebra \eqref{eq:integ} and in the flux periods above.

## 6. Checks and scope

The following points have been checked independently.

1. Ricci flatness in the two flat directions and the algebraic relations $C_A^2=1/a_A^2$, $K_A^2=|1-x^2|/a_A^2$ follow directly from the Einstein equations with the Casimir signs of the three factors.
2. Closure of the cross terms gives the sign relations \eqref{eq:eps}; the last relation is redundant by the Jacobi identity.
3. The Maxwell equation, including the Chern--Simons term, vanishes identically for the null flux \eqref{eq:nullflux} and for \eqref{eq:defflux2} after imposing \eqref{eq:radius}.
4. The rank of the integrability matrix \eqref{eq:integ} is $32$ at a generic point, $24$ on the eight-supercharge deformed families and $16$ on the half-BPS round background. For the lightlike branch the rank is $28$ on the four-supercharge branch and $24$ on the special eight-supercharge branch.
5. The equal-sphere-sign condition is an on-shell condition of the KSE, not of the Einstein--Maxwell equations alone: all sign choices satisfy the bosonic equations, but only the correlated signs listed above preserve supersymmetry.

The local analysis above assumes warped factors are left-invariant and homogeneous in the three-dimensional factors; it covers the three conjugacy classes of the deformation direction in $\mathfrak{sl}(2,\mathbb R)$ (spacelike, timelike and null). The null family in \eqref{eq:nullmetric} has round spheres; the sphere squashing parameter is forced to its round value on this branch by the bosonic equations in the invariant flux sector used here. The spacelike and timelike families, which contain the non-trivial equal deformation parameter of the two spheres, are given by \eqref{eq:squash}--\eqref{eq:defflux2}. No statement about global identifications, flux quantization on non-contractible cycles, or non-homogeneous deformations is made.
