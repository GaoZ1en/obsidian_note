# Hamiltonian reduction of the Einstein action on the vacuum disk

Take $\Lambda=-\lambda\leq0$, $\ell=1/\sqrt\lambda$ for $\lambda>0$, $\kappa^2=16\pi G$, signature $(-,+,+)$ and $\iota_{X_H}\omega=-\delta H$, $\{A,H\}=X_H A$. We reduce the metric action on a spacelike disk, with no inner boundary, in the oriented degree-one sector. The off-shell variables left at the end are **arbitrary histories** of four functions $(q,r,d,s)$ on a fixed cut. In particular $d$ and $s$ will be angular derivatives, not replacements for time derivatives using an equation of motion.

The reduction is Hamiltonian. First add the auxiliary ADM momentum by an invertible Legendre transformation in the spatial metric velocities. Then vary the multipliers, solve the spatial constraints, and divide out their proper deformations. In this order the momentum on a trial history need not be the extrinsic curvature of the metric history defined by the same lapse and shift. The length and twist are measured in the space form developed from each constrained disk. They need not be geodesic observables of an arbitrary three-metric away from a stationary path.

At positive $\lambda$ the combinations $(\mathcal L\mp\zeta)/2$ have Dirichlet Liouville dynamics. The first-order action (22), unlike the second-order action, continues to zero curvature. There one measures the relative normalization and signed separation of two outgoing null lines. The [boundary calculation](<Boundary charges and the flat limit on the disk.md>) derives the metric generators independently and specifies the topology of the limit. We use only the variational problem from its first section in the reduction.

## 1. The Einstein action and its time boundary

Fix the clock and angle $\phi\sim\phi+2\pi$ at the end. In a collar $x=1/\rho$,
$$\begin{align}
g&=x^{-2}b+C, & b&=-\lambda\,\mathrm du^2+2\,\mathrm du\,\mathrm dx+\mathrm d\phi^2,\\
\mathcal B&=C_{ab}b^{ax}b^{bx}+\lambda b^{ab}C_{ab}, &
\kappa^2 S[g]&=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+
\int_{\rho=R}(2\lambda R^2-\mathcal B)\,\mathrm du\,\mathrm d\phi\right]. \tag{1}
\end{align}$$
All six components of $C$ in $(u,x,\phi)$ are smooth up to the end and varied. The wall integral uses the positive measure. At fixed source the bulk density in $\rho$ is $-4\lambda\rho+O(\rho^{-2})$ and its outward variation is $\delta\mathcal B+O(R^{-1})$, without integrating along the wall. There is no added time cap or joint action. Variations can initially be supported away from the time ends. The prescription at $\lambda=0$ is not obtained by setting $\lambda=0$ in a finite timelike Gibbons–Hawking term.

Use a spacelike foliation with $t=u-\beta x$ near the end, $\beta>0$, $\lambda\beta<2$. The two caps have identical translated profiles. The clock at infinity is still $u=t$. At zero curvature these are spacelike caps ending at finite retarded time, not Cauchy surfaces for the whole of Minkowski space. Set
$$
z=\sqrt{\beta(2-\lambda\beta)},\qquad c=1-\lambda\beta,\qquad k=c/z,\qquad k^2+\lambda=z^{-2}.
$$
Then $b=-\lambda\mathrm dt^2+2c\,\mathrm dt\,\mathrm dx+z^2\mathrm dx^2+\mathrm d\phi^2$. In ADM variables $g=-N^2\mathrm dt^2+h_{ij}(\mathrm dy^i+v^i\mathrm dt)(\mathrm dy^j+v^j\mathrm dt)$, put
$$
K^{g}_{ij}=\frac{\dot h_{ij}-(\mathcal L_v h)_{ij}}{2N},\qquad
p^{ij}=\sqrt h(K^{ij}-K h^{ij}),\qquad K=h^{ij}K_{ij} .
$$
Here $K_{ij}$ without the superscript is independent; $K^{ij}=(p^{ij}-h^{ij}p^l{}_l)/\sqrt h$ in two dimensions. We omit $\kappa^{-2}$ from $p$. In $(x,\phi)$ take
$$\begin{align}
h&=x^{-2}(z^2\mathrm dx^2+\mathrm d\phi^2)+O(1), & N&=1/(zx)+O(x),\\
v^x&=c/z^2+O(x^2),& v^\phi&=O(x^2), & K^i{}_j-(K^g)^i{}_j&=O(x^3). \tag{2}
\end{align}$$
The last condition matches only the leading and quadratic coefficients of the mixed tensor. It imposes no time equation since $h^{-1}\dot h/(2N)=O(x^3)$. Equivalently replace $K^g$ there by $-\mathcal L_v h/(2N)$ with the first index raised. This auxiliary extension includes the stationary value of $p$ for **every** metric history in (1).

Let $\nu$ be the future unit normal and $a^\mu=\nu^\alpha\nabla_\alpha\nu^\mu$. The scalar curvature identity is
$$
\sqrt{-g}R[g]=N\sqrt h\left(R[h]+K^g_{ij}(K^g)^{ij}-(K^g)^2\right)+2\partial_\mu\left[\sqrt{-g}(K^g\nu^\mu-a^\mu)\right].
$$
The time divergence gives $G^g=2\int_{\Sigma_R}\sqrt h K^g$. The radial divergence gives $-2\sqrt h(v^\rho K^g+D^\rho N)$, with $D$ the spatial connection. In the volume use
$$
p^{ij}(\dot h_{ij}-\mathcal L_v h_{ij})-N\sqrt h(K_{ij}K^{ij}-K^2)
=N\sqrt h\big[\mathcal D(K^g)-\mathcal D(K-K^g)\big],\qquad
\mathcal D(B)=B_{ij}B^{ij}-(\operatorname{tr}B)^2 .
$$
The auxiliary equation is $K=K^g$ as tensors; the DeWitt quadratic form is invertible. Integrating $-p^{ij}\mathcal L_v h_{ij}$ by parts adds $-2p^\rho{}_j v^j$ at the wall. Replacing $K^g$ by $K$ in the radial term costs $O(x)$ by (2). We obtain the first-order extension
$$\begin{align}
\kappa^2 S_1&=\lim_{R\to\infty}\left\{\int\mathrm dt\left[\int_{\Sigma_R}(p^{ij}\dot h_{ij}-N\mathcal H-v^i\mathcal H_i)\,\mathrm d^2y+\oint B_R\,\mathrm d\phi\right]+[G]_i^f\right\},\\
\mathcal H&=\sqrt h\left(K_{ij}K^{ij}-K^2-R[h]-2\lambda\right), & \mathcal H_i&=-2D_j p^j{}_i,\\
B_R&=2\lambda R^2-\mathcal B-2\sqrt h_{(\rho)}(K^\rho{}_j v^j+D^\rho N),&G&=2\int_{\Sigma_R}\sqrt h K\,\mathrm d^2y . \tag{3}
\end{align}$$
Here $D_jp^j{}_i$ differentiates a density. We have chosen the first-order endpoint $G$; keeping $G^g$ instead adds exactly $[G^g-G]_i^f$ inside the braces. Eliminating the auxiliary tensor first recovers (1), including the endpoints. In reducing (3) instead, **do not** use this auxiliary equation. The leading divergence of $G$ is field independent; below we subtract its vacuum value. The kinetic integral converges since $p^{ij}=O(1)$ in $x$ and $\dot h_{ij}=O(1)$. Before imposing constraints keep the multiplier combination regulated as in (3).

As a corner check, on the original metric histories the time component of the Einstein potential density is
$$
V^t=p_g^{ij}\delta h_{ij}+2\delta(\sqrt h K^g)+\partial_i\left(\frac{\sqrt h}{N}\delta v^i\right).
$$
The circle contribution is $O(x)$ since $\sqrt h_{(x)}/N=O(x^{-1})$ and $\delta v^x=O(x^2)$. Only the variation of $G^g$ survives in addition to the canonical term. The leading cap divergence is $4cR\oint\mathrm d\phi$, independent of the dynamical data. No finite boost term was discarded.

## 2. Elimination of the multipliers

Variations of $N,v^i$ with compact spatial support impose $\mathcal H=\mathcal H_i=0$ throughout the open disk. The asymptotic relations (2) must still be checked; in particular they could in principle restrict which constrained curves are allowed. In a spatial geodesic collar choose
$$
h=z^2\frac{\mathrm dx^2}{x^2}+L^2\mathrm d\phi^2,\quad L=x^{-1}+l x+O(x^2),\qquad E_1=\frac{x}{z}\partial_x,\quad E_2=L^{-1}\partial_\phi .
$$
This is a spatial gauge only. A geodesic defining function $\tilde x=x e^w$ solves $|\mathrm d\log\tilde x|_h^2=z^{-2}$ with $w|_0=0$. After dividing the equation by $x$, its coefficient of $\partial_x w$ is $2/z^2$ at zero, and $w=O(x^2)$. The transported angle differs by $O(x^3)$. This is a proper reparametrization even when performed separately on each disk. Label the frame components by $1,2$ (the first points inward) and write
$$\begin{align}
K_{ab}&=k\delta_{ab}+x^2\begin{pmatrix}A&B\\B&D\end{pmatrix}_{ab}+O(x^3),\\
N&=1/(zx)+xn+O(x^2), &v^x&=c/z^2+x^2 V+O(x^3),& v^\phi&=x^2 W+O(x^3).
\end{align}$$
Expansion of (2), before using either constraint, yields
$$
A=-zV-cn,\qquad B=-W,\qquad D=zV-cn-2kl. \tag{4}
$$
For example with $\bar h=x^2 h$ the mixed curvature is $(v^x/xN)\mathbf1+\bar h^{-1}(\dot{\bar h}-\mathcal L_v\bar h)/(2N)$. The radial and angular derivatives of the shift give the different coefficients in (4).

In the $t,x,\phi$ coordinates the end values are $C_{tt}=-2n/z+2cV$, $C_{tx}=z^2 V$, $C_{t\phi}=W$, $C_{xx}=C_{x\phi}=0$, $C_{\phi\phi}=2l$. With $b^{ax}=(c,\lambda,0)$ this gives
$$\begin{align}
\mathcal M&:=C_{ab}b^{ax}b^{bx}+2\lambda C_{\phi\phi}=4l/z^2+2kD, & \mathcal N&:= C_{t\phi}=-B,\\
\mathcal B&=\mathcal M+2\lambda(zn-l).
\end{align}$$
In $x$ the last term of $B_R$ has the opposite sign, since $\rho$ increases outwards. Its sum with the divergent subtraction is
$$\begin{align}
\frac{2\lambda}{x^2}+2z(x^{-2}+l+O(x))\left[(k+x^2 A)(c/z^2+x^2 V)+\frac{x^2}{z^2}\partial_x N+O(x^3)\right]
=2\lambda(zn-l)+O(x).
\end{align}$$
Thus $B_R=-\mathcal M+O(x)$. The surviving wall term is a function of spatial data, not a multiplier. We have not inserted a charge from the solution space.

The three constraints are precisely the Gauss and Codazzi equations
$$
\frac12R[h]=-\lambda-\det K^a{}_b,\qquad D_i K_{jk}=D_j K_{ik}. \tag{5}
$$
Put $\mu=E_1\log L=-1/z+2l x^2/z+O(x^3)$. The equation $E_1 K_{22}=E_2 K_{12}+\mu(K_{11}-K_{22})$ implies $A=-D$ even when $k=0$. For every such end choose $n=-l/z$, $V=(D+kl)/z$, $W=-B$. These match (4); at $c=0$ the choice of $n$ is optional. Extend with positive lapse and arbitrary smooth shift in the interior. No restriction on the time derivatives of $A,B,D,l$ has arisen. The remaining action on the constraint surface, after vacuum subtraction, is
$$
\kappa^2 S_{1,\rm con}^{\rm sub}=\int\mathrm dt\left[\int_\Sigma p^{ij}\dot h_{ij}\,\mathrm d^2y-\oint(\mathcal M+1)\,\mathrm d\phi\right]+[G^{\rm sub}]_i^f . \tag{6}
$$

### An extension with entirely independent multiplier jets

The same result follows with only $K^i{}_j=k\delta^i_j+O(x^2)$ and no other condition tying it to $N,v$. In this case use the auxiliary square and endpoint in §1 but keep the radial divergence of the curvature decomposition in its original form. Before taking the limit the correct wall is
$$
B_R^{\rm free}=B_R[K^g]-2(p-p_g)^\rho{}_j v^j .
$$
Here $B_R[K^g]$ denotes the expression in (3) evaluated on the geometric curvature. In the $x$ chart $(p-p_g)^x{}_x=-z(D-D_g)+O(x)$, so the limiting wall is $-(4l/z^2+2kD_g)-2k(D-D_g)=-\mathcal M$. Thus even the subleading multiplier jets can be varied independently. Simply replacing $K^g$ by $K$ throughout the wall in this larger class would miss a finite trace correction. In this extension $\mathcal M$ denotes the canonical aspect; it equals the metric aspect when the auxiliary equation holds or the jets are matched as in (2). The same distinction applies to $\mathcal N$. The two constrained actions coincide; the choice following (5) realizes the matched description for every constrained curve.

## 3. Solving the spatial equations

Use the simply connected disk and develop its oriented frame into the Lorentzian space form of curvature $-\lambda$. This construction uses only (5). For AdS project the developing map $X$ to the quadric in $\mathbb R^{2,2}$, $X^2=-1/\lambda$, lifting time continuously. For flat space use $X\in\mathbb R^{2,1}$ and suppress terms proportional to $\lambda X$. In an orthonormal spatial frame with coframe $e^a$ the equations are
$$\begin{align}
\partial_i X&=e_i^a E_a, & \partial_i\nu&=K_{ia}E_a,\\
\partial_i E_a&=\omega^b{}_{ai}E_b+K_{ia}\nu+\lambda e_{ia}X . \tag{7}
\end{align}$$
Here $a,b=1,2$ and $\omega^b{}_a$ is the spatial metric connection. Commuting derivatives gives the torsion-free condition, symmetry of $K$, and (5). Hence transport from an arbitrary initial frame gives all solutions, up to one target isometry. Conversely any spacelike immersed disk in the model gives such data. This is a spatial moving-frame integration, not the Einstein development in time.

### Regularity at the end

In the geodesic collar, $x\partial_x$ acts on $(X,E_1,E_2,\nu)^t$ by the matrix
$$
M(x)=\begin{pmatrix}0&z&0&0\\z\lambda&0&0&z K_{11}\\0&0&0&z K_{12}\\0&z K_{11}&z K_{12}&0\end{pmatrix}=M_0+x^2 M_2(x).
$$
The indicial roots are $-1,0,0,1$, with $M_0^3=M_0$. In the equation for $x^{-M_0}(X,E_1,E_2,\nu)^t$ the only possible pole is the projection of $M_2$ from the $-1$ to the $+1$ eigenspace. It vanishes:
$$
(z\lambda,1,0,c)\,M_2(x)\,(1,-1/z,0,k)^t=0 .
$$
The transformed equation is regular, including angular derivatives. There is no logarithmic datum. Write
$$\begin{align}
X&=P/x+B_0+xC_1+x^2 C_2+O(x^3), & E_1&=(-P/x+x C_1+2x^2C_2)/z+O(x^3),\\
\nu&=kP/x+\nu_0+x(k C_1+D P)+O(x^2), & E_2&=P'+x B_0'+O(x^2), \tag{8}
\end{align}$$
where the prime now means $\partial_\phi$. The frame norms give $P^2=0$, $P\cdot C_1=-z^2/2$, $P\cdot C_2=0$, $P'^2=1$. In particular $P$ never vanishes. Define $U=z(\nu_0-kB_0)$. The constant terms of the radial equation and the derivative of $\nu-kX$ give
$$
B_0=-cU,\qquad \nu_0=\lambda z U,\qquad U'=-B P=\mathcal N P . \tag{9}
$$
The angular equation $E_2'=L(-\mu E_1+K_{22}\nu+\lambda X)$ gives
$$\begin{align}
P''{}^2&=\lim_{x\to0}L^2(\mu^2-K_{22}^2-\lambda)=-4l/z^2-2kD=-\mathcal M,\\
P''&=2C_1/z^2+(2l/z^2+2kD)P . \tag{10}
\end{align}$$
Thus the same quantity that survived in the action is fixed by the null curve of the spatial development.

### The circle data

For $\lambda>0$, identify $(X_{-1},X_0,X_1,X_2)$ with the matrix $\left(\begin{smallmatrix} X_{-1}+X_1&X_2-X_0\\X_2+X_0&X_{-1}-X_1\end{smallmatrix}\right)$ of quadratic form $-\det$. In the oriented vacuum component factor the null curve as
$$
P=Z_+Z_-^t,\qquad Z_\pm=\sqrt{2/f_\pm'}\,(\cos(f_\pm/2),\sin(f_\pm/2))^t .
$$
Indeed $P'^2$ is the product of the two spinor Wronskians; reciprocal rescaling sets both to one. Their signs are fixed by the vacuum. The projective degrees cannot change continuously and are both one in the chosen sector. For each spinor $Z''=m[f]Z/4$, where $m[f]=-f'^2-2\{f,\phi\}_{\rm Sch}$. From $P''{}^2$ and (9) we obtain
$$\begin{align}
U&=(Z_+'Z_-^t-Z_+Z_-'{}^t)/\sqrt\lambda,\\
\mathcal M&=\tfrac12(m[f_+]+m[f_-]),& \mathcal N&=\frac{m[f_+]-m[f_-]}{4\sqrt\lambda}. \tag{11}
\end{align}$$
To see the first equality, $z(\nu-kX)$ has norm squared $-1/\lambda$ and is orthogonal to the spatial tangent frame. Its limit $U$ is orthogonal to $P,P'$ and, by (9), to $P''$. The Gram determinant of these three vectors is $-1$. The displayed spinor expression has the required norm and orientation. Differentiating it gives the second aspect in (11).

At $\lambda=0$ write $P=p(f)/f'$ with $p(f)=(1,\cos f,\sin f)$ and $e=\partial_f p$. The direction has degree one and $P'^2=1$ fixes the scale. As $B_0'=-\mathcal N P$, set $h_b=-p\cdot B_0$. Differentiating first fixes $e\cdot B_0=-h_b'/f'$ and then fixes the component along $p$:
$$\begin{align}
B_0&=h_b e_0-\frac{h_b'}{f'}e+\frac1{f'}\left(\frac{h_b'}{f'}\right)'p,\qquad e_0=(1,0,0),\\
\mathcal M&=m[f], &2\mathcal N&=\partial_{h_b}m[f]. \tag{12}
\end{align}$$
For example $h_b=\alpha\circ f$ gives $B_0'=f'^2(\alpha'+\alpha''')\circ f\,P$. The symbol $h_b$ denotes the entire displacement of this particular cut. There is no assumption that it equals a fixed function plus $t f'$.

The target freedoms in (7) are exactly the two target projective groups with their lift identifications, or the tangent projective group in the flat case. Whenever comparing two disks, fix the projected frames by $f_\pm(0)=0$, $f_\pm'(0)=1$, $f_\pm''(0)=0$, and take the first equality for **real lifts**. In the target cover fix the corresponding real boundary time at the marked point to zero and lift continuously, not modulo an AdS period. At zero fix the same three conditions on $f$ and their tangent conditions $h_b(0)=h_b'(0)=h_b''(0)=0$. Formulas involving an arbitrary frame, such as (11)–(12), do not require this normalization. The remaining questions are whether the disks exist for all these labels and whether the disk interior carries extra canonical data. We address them separately.

## 4. Global disks and proper deformations

### A spacelike end for every pair of lifts

Put $Q_* = P''/2-\mathcal M P/4$. This is a null vector with $P\cdot Q_*=-1/2$ and $P'\cdot Q_*=0$. Differentiating these relations gives
$$
Q_*'=\frac{\mathcal M}{4}P'-\frac{\lambda\mathcal N}{2}U,
$$
where the last term is absent in the flat case. An explicit end is
$$
X_*=P/x-cU+z^2x Q_* . \tag{13}
$$
At zero use $U=-B_0$. In AdS, $X_*^2=-1/\lambda$. Its induced metric is
$$\begin{align}
h_{xx}&=z^2/x^2, & h_{x\phi}&=z^2 c\mathcal N/2,\\
h_{\phi\phi}&=(x^{-1}+z^2 x\mathcal M/4)^2-\lambda z^4 x^2\mathcal N^2/4 .
\end{align}$$
It is positive for sufficiently small $x$. A normal before unit normalization is
$$
k(P/x+z^2x Q_*)+\lambda z U-\frac{zx\mathcal N}{2(x^{-1}+z^2 x\mathcal M/4)}P' .
$$
Its squared norm is $-1+O(x^4)$. Differentiating gives $K^i{}_j=k\delta^i_j+O(x^2)$, with $K_{12}=-x^2\mathcal N+O(x^3)$ in the orthonormal frame obtained with the radial direction first. Returning to the spatial geodesic collar changes neither label. In particular (13) prescribes no Einstein time derivative.

### Filling the interior

In target static coordinates use
$$
g_*=-A_*\,\mathrm dT^2+A_*^{-1}\mathrm dR^2+R^2\mathrm d\Phi^2,\quad A_*=1+\lambda R^2,\quad g_{\rm opt}=A_*^{-2}\mathrm dR^2+A_*^{-1}R^2\mathrm d\Phi^2.
$$
A graph $T=E(R,\Phi)$ is spacelike precisely when $|\mathrm dE|_{g_{\rm opt}}<1$. For any disk developed by (7), projection to the static spatial disk is a local diffeomorphism since the vertical direction is timelike. It is proper by (8): the spatial radius tends uniformly to infinity as $x\to0$. The disk has no other end. The projection is therefore a covering of the simply connected spatial disk and hence a diffeomorphism. In particular the immersion is embedded. For the explicit end (13) the boundary angular map has degree one and positive derivative, so its spatial projection is one-to-one in a sufficiently small collar. It remains to extend its time graph.

* At zero curvature $E=R+O(1)$ uniformly in angle. Choose $R_0$ large and a constant $b$ strictly between $\max_\Phi E(R_0,\Phi)$ and $\min_\Phi E(2R_0,\Phi)$. On the intervening annulus take $b+m_\epsilon(E-b)$, where $m_\epsilon$ is a convolution of the positive part with a compactly supported even nonnegative mollifier of radius $\epsilon$. For $\epsilon$ below the two gaps this equals the constant graph at the inner seam and the original graph at the outer seam. Since $0\leq m_\epsilon'\leq1$, it is spacelike. Fill the rest by the constant.
* In AdS use $\chi=\arctan(\sqrt\lambda R)$ and $v=\sqrt\lambda E$. The bound becomes $|\mathrm dv|<1$ on the unit hemisphere. The compactified graph is strictly spacelike up to the equator by (13). On the equator its derivative has absolute value strictly less than one and the short arc is a spherical minimizing geodesic. Thus the boundary values have a Lipschitz extension with constant $b_1<1$ to the whole sphere, e.g. the infimum of the boundary values plus $b_1$ times spherical distance. Smooth this extension by averaging rotations near the identity. The result $v_\epsilon$ has the same gradient bound and uniform error at most $\epsilon$ from the extension. On a thin equatorial collar $y=\pi/2-\chi\leq\delta$ bound both gradients by $b_2<1$. There $|v-v_\epsilon|\leq 2b_2y+\epsilon$. Patch by $\eta v+(1-\eta)v_\epsilon$ with $\eta=1$ for $y\leq\delta e^{-m}$, zero for $y\geq\delta$, and $|\eta'|\leq C/(my)$. The gradient is bounded by $b_2+C(2b_2+\epsilon e^m/\delta)/m<1$ for large $m$ followed by small $\epsilon$.

Both constructions give smooth local choices in the boundary data. In AdS the smoothed interior extension can be held fixed in a small data neighborhood, since the transition annulus is compact and the inequality strict. Along any smooth path one can patch the local time graphs by a partition depending only on the path parameter: the spacelike gradient ball is convex and all the graphs coincide sufficiently far out for each label. To extend the prescribed spatial parametrization, interpolate the collar map $(x,\phi)\mapsto(1/R,\Phi)$ from the identity in lifted coordinates. Its boundary Jacobian stays positive, so the interpolation is an isotopy on a smaller collar. Extend its velocity field by a cutoff and integrate on the disk. These operations apply also to smooth finite-dimensional families of data. In particular the construction does not assume that all disks of an arbitrary history foliate one target spacetime.

### No interior label survives

Fix the target frame and compare two disks with equal circle data. They have equal $P,B_0$ in (8). By (10) their $C_1$ differ only by a multiple of $P$, removable by a radial change $x\mapsto x+O(x^3)$. Then $\Delta X=x^2\Delta C_2+O(x^3)$ with $P\cdot\Delta C_2=0$. In the target compactified coordinates $(T-\int_0^R A_*^{-1}\mathrm dr,1/R,\Phi)$ the difference is $O(x^3)$: the angular variation costs one inverse radius, and in flat space the possible $x^2$ term in $\Delta(T-R)$ vanishes by the displayed orthogonality. The spatial parametrizations differ by a proper reparametrization. After matching them, convex interpolation at fixed target spatial point connects the graphs by spacelike graphs with this same end behavior. Such differences change $x^2h$ and the mixed $K$ only at $O(x^2)$ or higher. For the latter use $K^i{}_j=y\bar K^i{}_j-\bar\nu(y)\delta^i_j$ for $y=1/R$ and the target conformal metric $y^2g_*$. A residual compactly supported orientation-preserving disk reparametrization is isotopic to the identity relative to the end.

In fact the variation of (7) by $\delta X=b\nu+v^i E_i^{\rm coord}$, $E_i^{\rm coord}=\partial_i X$, gives
$$
\delta h=2bK+\mathcal L_vh,\qquad \delta K_{ij}=D_iD_j b+b(K_i{}^m K_{mj}-\lambda h_{ij})+\mathcal L_vK_{ij} .
$$
These are precisely the constraint deformations: varying $\int(b\mathcal H+v^i\mathcal H_i)$ with respect to $p$ gives the first identity, and varying with respect to $h$ gives the second after inserting $K_{ij}=(p_{ij}-h_{ij}p^a{}_a)/\sqrt h$ and (5). Here $b=O(x^2)$, $v^i=O(x^3)$ in the collar for the interpolations above, so they carry no surface generator. Thus the fibers just described are connected proper-deformation orbits. The nondegeneracy check below will exclude any additional null direction. In particular passing to the spatial geodesic collar along a path does not shift the kinetic potential: a time-dependent proper spatial reparametrization with infinitesimal label $v$ contributes, on the momentum constraint,
$$
\int_\Sigma p^{ij}\mathcal L_v h_{ij}\,\mathrm d^2y+\delta_v G=\lim_{R\to\infty}\oint_{\partial\Sigma_R}(2p^i{}_jv^j+2\sqrt h K v^i)\,\mathrm dS_i=0 .
$$
The integrand is $O(x)$ in the $x$ chart, with the coordinate surface element for a density. Here and below the limit of a difference is taken before removing its regulator.

## 5. Pulling back the kinetic term without an evolution equation

Use $x$ increasing inward and orient the frame and the positive spatial integral by $\mathrm dx\wedge\mathrm d\phi$. The outer boundary in Stokes' theorem is then the **lower** endpoint of $x$. Write $E_0=\nu$, $\eta=\operatorname{diag}(-1,1,1)$ and $\varepsilon_{012}=1$. The moving-frame connection $\mathscr A=\omega^a J_a+e^a P_a$ has
$$
[J_a,J_b]=\varepsilon_{ab}{}^cJ_c,\quad [J_a,P_b]=\varepsilon_{ab}{}^cP_c,\quad [P_a,P_b]=\lambda\varepsilon_{ab}{}^cJ_c,\qquad \langle J_a,P_b\rangle=\eta_{ab},
$$
with the other pairings zero. On the disk $e^0=0$, $\omega^2_i=K_{i1}$ and $\omega^1_i=-K_{i2}$. These are the components of (7), not independent Chern–Simons fields or a new choice of wall action. Only the **spatial** curvature of $\mathscr A$ vanishes.

In a positively oriented orthonormal coframe, $p^{ij}\delta h_{ij}\,\mathrm d^2y=-2\omega^a\wedge\delta e_a$. For example the two coefficients of $\delta e^1$ in the orthonormal frame are $-2K_{22},2K_{12}$. The trace addition in (3) is $2\sqrt h K\,\mathrm d^2y=2\omega^a\wedge e_a$. Hence the potential on constrained disks and its curl are
$$\begin{align}
\kappa^2\Theta_{\rm con}&=\int_\Sigma p^{ij}\delta h_{ij}\,\mathrm d^2y+\delta G^{\rm sub}=2\int_\Sigma\delta\omega^a\wedge e_a,\\
\kappa^2\Omega_{\rm con}(1,2)&=-2\int_\Sigma\langle\delta_1\mathscr A\wedge\delta_2\mathscr A\rangle
=2\lim_{x\to0}\oint\langle\chi_1,\delta_2\mathscr A_\phi\rangle\,\mathrm d\phi . \tag{14}
\end{align}$$
Here $\delta_1\mathscr A=D_{\mathscr A}\chi_1$ follows by varying the developing frame and $D_{\mathscr A}\delta_2\mathscr A=0$. Use a smooth frame on the disk for Stokes, rotating to the polar frame at the end by a field-independent winding rotation. There is no inner circle. A change of initial frame adds a parallel section to $\chi_1$ and integrates to zero.

To compute the last integral write $\chi=\alpha^a J_a+\xi^a P_a$. In (7), $\delta X=\xi^a E_a$ and $\alpha^2=\delta\nu\cdot E_1$. Label a tangent at the cut by
$$
\delta f_\pm=(Y\pm\sqrt\lambda F) f_\pm',\qquad\text{or at zero}\qquad \delta f=Y f',\quad \delta h_b=Y h_b'+F f' .
$$
For AdS, $\delta P=Y P'+\lambda F U-Y'P$ follows from the two spinors. In particular $\delta P\cdot U=-F$, $\delta U\cdot P=F$. At zero $\delta P=Y P'-Y'P$ and $\delta B_0\cdot P=-F$ by (12). Inserting (8)–(9) in the frame components yields
$$
(\xi^0,\xi^1,\xi^2)=x^{-1}(F/z,kF,Y)+O(1),\qquad \alpha^2=-\lambda F/x+O(1) .
$$
On the other hand $\omega_\phi=(E_1 L,-LK_{22},LK_{12})$, $e_\phi=(0,0,L)$, so
$$
\delta\omega_\phi=x(\delta l/z,-k\delta l-\delta D,\delta B)+O(x^2),\qquad \delta e_\phi^2=x\delta l+O(x^2).
$$
The contraction in (14) is
$$\begin{align}
\lim_{x\to0}\langle\chi_1,\delta_2\mathscr A_\phi\rangle
&=-F_1(z^{-2}+k^2+\lambda)\delta_2 l-k F_1\delta_2D+Y_1\delta_2B\\
&=-\tfrac12 F_1\delta_2\mathcal M-Y_1\delta_2\mathcal N . \tag{15}
\end{align}$$
This is an independent determination of the multiplier-free wall energy in (6) from the ADM kinetic term. In particular the angular deformation has the same normalization as the clock deformation in the combined generator $\kappa^{-2}\oint[F(\mathcal M+1)+2Y\mathcal N]$. Both are derived here, not orbit inputs.

### Measurements on the developed disk

Write $j^2=\lambda$, $[j](a+jb)=b$. The two evaluations of $\mathbf f=f+jh_b$ are $f_\pm$ at positive $\lambda$, and at zero it is a tangent lift. Then (11)–(12) say $m[\mathbf f]=\mathcal M+2j\mathcal N$. Define, at fixed center $b_0$ and $w=\sin\theta$,
$$\begin{align}
\mathbf Q&=\log\frac{\sin[(\mathbf f(b_0+\theta)-\mathbf f(b_0-\theta))/2]}{w\sqrt{\mathbf f'(b_0+\theta)\mathbf f'(b_0-\theta)}}=q+jr,\\
\partial_{b_0}\mathbf Q&=d+js . \tag{16}
\end{align}$$
Here $f_\sigma$ is an increasing lift, $f_\sigma(\phi+2\pi)=f_\sigma(\phi)+2\pi$, in both copies. In the [unit-radius notation](<geodesic length and twist.md>) the right argument is $x_R=\tau+\phi$ and the left is $x_L=\tau-\phi$, mapped to $f_+(x_R)$ and $-f_-(-x_L)$ respectively. In (16) the origins are already those of the chosen cut. At zero curvature use one such lift $f$ and a smooth periodic $h_b$.

In AdS take the oriented geodesic from $b_0-\theta$ to $b_0+\theta$ and put
$$
\mathcal L=\lim_{R\to\infty}\left(\frac{\operatorname{length}_R}{\ell}-2\log\frac{2Rw}{\ell}\right).
$$
Use the boundary clock at each end to fix the future timelike normal. Parallel transport the first frame along the oriented geodesic and compare it with the second frame. We take the spatial normal to approach the direction of increasing $\phi$ at the first end and decreasing $\phi$ at the second. The rapidity of the transported first clock relative to the second in this frame is $\zeta$.

For this calculation use unit-radius coordinates, $R$ in units of $\ell$, length in units of $\ell$, and label endpoints in traversal order. In a projective patch of the target take null coordinates $U,V$ increasing with $x_L,x_R$, respectively, and the bulk metric $(\mathrm dZ^2-\mathrm dU\,\mathrm dV)/Z^2$. Choose the projective poles outside the two boundary spans. Write

$$\begin{align}
A=U_1-U_2>0,\qquad B=V_2-V_1>0,\qquad Z_i=\frac{\sqrt{U'_i V'_i}}{R}+o(R^{-1}),
\end{align}$$

where the primes are derivatives with respect to the corresponding physical null coordinates. The cutoff relation follows by matching the leading cylinder metric. The boost $(U,V)\mapsto(e^a U,e^{-a}V)$ with $2a=\log(B/A)$ brings the endpoints to equal target time. The resulting semicircle has diameter $\sqrt{AB}$, so its length is $\log(AB/(Z_1 Z_2))+o(1)$.

In the boosted coordinates the inherited clock has normalized null components $(e^{\eta_i},e^{-\eta_i})$ with $\eta_i=a+\frac12\log(U'_i/V'_i)$. Its spatial component is $-\sinh\eta_i$. The time normal and the oriented spatial normal of the semicircle are parallel along it. Because the spatial normal points in opposite coordinate directions at the ends, the two clocks have rapidities $-\eta_1,+\eta_2$ in this parallel frame. Hence

$$\begin{align}
A^U&=\log\frac{A}{\sqrt{U'_1 U'_2}},& A^V&=\log\frac{B}{\sqrt{V'_1 V'_2}},\\
\operatorname{length}_R&=2\log R+A^U+A^V+o(1),& \zeta&=-\eta_1-\eta_2=A^U-A^V .
\end{align}$$

This fixes the sign used in [Wang and Wu, Eqs. (4.47)–(4.48) and (4.61)](https://arxiv.org/html/2312.10751v2#S4.SS2). Each ratio is invariant under projective changes of patch. Taking the tangent of half the target angle and using the sine subtraction formula gives $A^U=\log(2w)+Q_-$ and $A^V=\log(2w)+Q_+$. Consequently
$$
\mathcal L=Q_++Q_-=2q,\qquad \zeta=Q_--Q_+=-2r/\ell .
$$
At zero, now label $\phi_{1,2}=b_0\pm\theta$ in the order of the arguments of (16). The cut specifies the two lines $X_i=\rho_i P_i+B_{0i}$ by (12), including their transverse offsets. Put $a=(f_1-f_2)/2$, $b=(f_1+f_2)/2$ and $N_\perp=(\cot a,\cos b/\sin a,\sin b/\sin a)$. This unit spacelike vector kills both $P_i$ and has $N_\perp\cdot e(f_{1,2})=\mp1$. Thus
$$\begin{align}
2q&=\log\frac{-P_1\cdot P_2}{2w^2},\\
2r&=(h_{b1}-h_{b2})\cot a-\frac{h_{b1}'}{f_1'}-\frac{h_{b2}'}{f_2'}=N_\perp\cdot(X_2-X_1).
\end{align}$$
The last expression is independent of the affine origins and changes sign through a crossing. In particular the observable continued to this separation is $-\ell\zeta$, not the dimensionful length at fixed radial cutoff.

### The range on a single cut

For one lift put $Q=Q_f$, $D_f=\partial_{b_0}Q_f$. At $\theta=0$ the divided difference of $f$ is smooth and even and the ratio in (16) tends to one. At $\pi$ use the complementary arc and degree one. Thus $Q,D_f$ belong to
$$
\mathcal E=\{\sin^2\theta\,a(-\cos\theta):a\in C^\infty([-1,1],\mathbb R)\} .
$$
We give the inverse since the absence of another closing condition is important for the action. Set $b_0=0$ by translation. In terms of the normalized lift in §3 let $U=Z(\theta)$, $V=-Z(-\theta)$, using $U,V$ only for these two columns here. Then $\det(U,V)=2we^Q$, $\det(U,U')=1$, $\det(V,V')=-1$. The sum and difference of $\det(U',V)$ and $\det(U,V')$, divided by $\det(U,V)$, are $Q'+\cot\theta$ and $D_f$. Consequently
$$
2(U,V)'=(U,V)\begin{pmatrix}Q'+\cot\theta+D_f&e^{-Q}/w\\e^{-Q}/w&Q'+\cot\theta-D_f\end{pmatrix}.
$$
Conversely write $y=-\cos\theta$, $Q=(1-y^2)a(y)$, $D_f=(1-y^2)p(y)$ for arbitrary smooth $a,p$. The substitutions
$$
U+V=2\sqrt2\,e^{Q/2}\sin(\theta/2)\alpha(y),\qquad U-V=2\sqrt2\,e^{Q/2}\cos(\theta/2)\beta(y)
$$
give the regular system
$$\begin{align}
2\partial_y\alpha&=b\alpha+(1-y)p\beta,&2\partial_y\beta&=(1+y)p\alpha-b\beta, & b&=-a\int_0^1 e^{-v Q}\,\mathrm dv .
\end{align}$$
Its trace is zero. Here $\beta(y)$ is a frame vector, not the slope of the cap. Choose $\det(\beta,\alpha)=1$ at one point and define
$$
Z(\phi)=\sqrt 2\,e^{Q(y)/2}\big[\cos(\phi/2)\beta(y)+\sin(\phi/2)\alpha(y)\big],\qquad y=-\cos\phi .
$$
This gives one smooth antiperiodic lift. The $p$ terms in the Wronskian cancel since $(1+y)\cos^2(\phi/2)=(1-y)\sin^2(\phi/2)$. Thus $\det(Z,Z')=e^Q[1+(1-y^2)b]=1$ and $f=2\arg Z$ has $f'=2/|Z|^2>0$. Scaling $a,p$ to zero with the initial frame fixed preserves the Wronskian and hence the projective degree, which at zero is one. Substitution recovers both the determinant and its center derivative. The only free frame is a constant target $SL(2,\mathbb R)$, acting projectively. The equation on a compact interval also gives smooth dependence. Taking two copies of this inverse or its tangent gives precisely $\mathcal E^4$, without imposing a relation between the two arcs after inversion.

### Folding the circle integral

Only identities of circle maps are needed now. For a single lift let $X_i=\delta_i f\circ f^{-1}$, $B_f(1,2)=\oint X_1(X_2'''+X_2')\,\mathrm d\phi$. If $\delta_1 f=V_1 f'$, then $\delta_2 m=-2 f'^2(X_2'''+X_2')\circ f$ implies $B_f(1,2)=-\tfrac12\oint V_1\delta_2m$. Integrating by parts on the circle, antisymmetrizing and changing variables gives
$$
2B_f=\oint\left[\frac{\delta f''\wedge\delta f'}{f'^2}-\delta f'\wedge\delta f\right]\mathrm d\phi .
$$
For this calculation only, set $u=b_0+\theta$, $v=b_0-\theta$ and write
$$\begin{align}
a&=\delta f(u),& b&=\delta f(v),& l&=\delta\log f'(u),& r&=\delta\log f'(v),& k&=\cot\frac{f(u)-f(v)}2 .
\end{align}$$

Here primes on $l,r$ denote their own argument derivatives. By (16),

$$\begin{align}
2\delta Q&=k(a-b)-l-r,\\
2\delta D_f&=k(f'(u)l-f'(v)r) -\frac12(1+k^2)(f'(u)-f'(v))(a-b)-l'-r'.
\end{align}$$

Use $\partial_\theta a=f'(u)l$, $\partial_\theta b=-f'(v)r$ and $\partial_\theta k=-(1+k^2)(f'(u)+f'(v))/2$. Taking the wedge product gives

$$\begin{align}
4\delta D_f\wedge\delta Q &=l'\wedge l-f'(u)l\wedge a+r'\wedge r-f'(v)r\wedge b +\partial_\theta\mathcal C,\\
\mathcal C&=l\wedge r-k(l-r)\wedge(a-b)+a\wedge b .
\end{align}$$
At either end $a-b,l-r=O(w)$ and $k=O(w^{-1})$ by periodicity, so $\mathcal C$ vanishes there. The two arc densities integrate over the circle once; hence $B_f=2\int_0^\pi\delta D_f\wedge\delta Q\,\mathrm d\theta$. Using $\delta\mathbf f=(Y+jF)\mathbf f'$ in (14)–(15) gives
$$
\boxed{\Omega_{\rm con}=\frac2{\kappa^2}[j]B_{\mathbf f}=\frac4{\kappa^2}\int_0^\pi(\delta s\wedge\delta q+\delta d\wedge\delta r)\,\mathrm d\theta .} \tag{17}
$$
This is weakly nondegenerate on the quotient: interior smooth tests separate all four functions. In particular proper deformations exhaust the kernel before quotienting.

For clarity the energy can also be computed without using a strip equation in physical time. The two-point determinant of the normalized lift satisfies $\partial_{z_i}^2(w e^Q)=m[f](z_i)w e^Q/4$ at each endpoint $z_{1,2}=b_0\pm\theta$. Its mixed derivative gives $\partial_{b_0}^2Q=Q''+(e^{-2Q}-1)/w^2$, now with interval primes. Combining them yields
$$
m[f](b_0\pm\theta)=(Q'+\cot\theta\pm D_f)^2+2(Q'+\cot\theta\pm D_f)'+e^{-2Q}/w^2 .
$$
Adding the two arcs and integrating by parts drops $[Q'+Q\cot\theta]_0^\pi=0$. The real coefficient of $m[\mathbf f]+1$ in (6) gives
$$
\boxed{E_\lambda=\frac2{\kappa^2}\int_0^\pi\left[d^2+\lambda s^2+q'^2+\lambda r'^2+\frac{e^{-2q}\cosh(2\sqrt\lambda r)-1+2q}{w^2}\right]\mathrm d\theta .} \tag{18}
$$

## 6. The endpoint functional and the reduced action

Let $Z=(q,r,d,s)$ denote the four data here, $\pi$ the map of a constrained disk to $Z$, and
$$
\vartheta=\frac4{\kappa^2}\int_0^\pi(s\,\delta q+d\,\delta r)\,\mathrm d\theta .
$$
By (17) the one-form $a=\Theta_{\rm con}-\pi^*\vartheta$ is closed on the **spatial constraint surface**. To integrate it we must still account for the fibers. From $\delta\omega=D_\omega\alpha+\lambda[e,\xi]$ and $D_\omega e=0$, (14) gives
$$
\kappa^2\Theta_{\rm con}(\delta)=\lim_{R\to\infty}\left[-2\oint_{x=1/R} L\alpha^2\,\mathrm d\phi-4\lambda\int_{\Sigma_R}\xi^0\sqrt h\,\mathrm d^2y\right] . \tag{19}
$$
The two terms are not separately finite in general. For a proper deformation the first vanishes: $\alpha^2=E_1(\xi^0)+K_{1a}\xi^a=O(x^2)$ with $a=1,2$ on the right. With the target boundary frame fixed, the second is the differential of $-4\lambda/\kappa^2$ times the signed spacetime volume between two graphs. In static coordinates that volume is $\int R(T_1-T_0)\,\mathrm dR\,\mathrm d\Phi$; it converges because the time difference is $O(R^{-3})$. This fixes the integral of $a$ along any vertical path and gives zero for a vertical loop.

Here is one prescription for the primitive $W_\lambda$ that does not require an unspecified choice of closed one-form. Fix the target frames by the initial normalized projective vectors and their first derivatives, and a reference vacuum disk. Lift the straight path $\sigma\mapsto\sigma Z$, $0\leq\sigma\leq1$, to constrained disks $D_\sigma$ starting at the reference disk. Use §4 and end at the desired disk, adding a vertical path if needed. Set
$$
W_\lambda(D)=\int_0^1\left[\Theta_{\rm con}(\partial_\sigma D_\sigma)-\vartheta(\partial_\sigma(\sigma Z))\right]\mathrm d\sigma
\quad\text{with the vertical contribution of (19) if needed}. \tag{20}
$$
This is a spatial quadrature. Two lifts with equal endpoints, in the same target normalization, can be interpolated over the path by the graph construction, with parametrizations differing only by proper reparametrizations. The latter do not contribute to (19). Stokes' theorem and closedness give independence of the lift. For a smooth one-parameter family $D(v)$, lift the rectangle $(\sigma,v)\mapsto\sigma Z(v)$ locally in $v$ by §4, with the initial endpoint fixed, appending the vertical interpolation to $D(v)$. The local graphs can be patched by parameter-dependent convex combinations on the rectangle. Applying Stokes' theorem to the closed $a$ on this family gives $\partial_v W_\lambda=a(\partial_v D)$, hence $\delta W_\lambda=a$. This is why a choice of representative at the time ends matters at nonzero $\lambda$ even though it does not enter (17).

### The flat primitive in closed form

For $\lambda=0$, (19) is just a circle integral. Here $k=1/z$ and $B_0'=-\mathcal N P$. In the notation of (8) the coefficient of $x$ in $E_1\cdot\partial_\phi X=0$ and the coefficient of $x^2$ in $E_1\nu=K_{11}E_1+K_{12}E_2$ give, respectively,
$$
C_2\cdot P'=-z^2\mathcal N/6,\qquad \nu_2=k C_2-\tfrac12 A_3P+\tfrac z2 B P',
$$
where $A_3$ is the cubic coefficient of $K_{11}$, $\nu_2$ the quadratic coefficient of $\nu$. With $\delta P=Y P'-Y'P$, $P\cdot C_2=0$ and $P'\cdot C_1=0$ from (10),
$$
\alpha^2=\delta\nu\cdot E_1=\frac{2k}{z}\delta P\cdot C_1+x\left(\frac{3k}{z}\delta P\cdot C_2+\frac B2Y\right)+O(x^2)=Y'-xY\mathcal N+O(x^2).
$$
The first term in $L\alpha^2$ integrates to zero. Therefore $\kappa^2\Theta_{\rm con}=2\oint Y\mathcal N\,\mathrm d\phi$. From (12), $B_f(h_b,\delta f)=\oint Y\mathcal N\,\mathrm d\phi$; splitting the circle gives
$$\begin{align}
\Theta_{\rm con,0}&=\frac4{\kappa^2}\int_0^\pi(s\,\delta q-r\,\delta d)\,\mathrm d\theta, &
W_0&=-\frac4{\kappa^2}\int_0^\pi r d\,\mathrm d\theta . \tag{21}
\end{align}$$
Unlike the action check on solutions, this evaluation uses no relation between $d$ and $\dot r$.

### Arbitrary physical histories

Combining (6), (17)–(20) gives the following identity for every smooth history of constrained disks, with the limits at the spatial ends taken in the stated weighted class:
$$\begin{align}
S_{1,\rm con}^{\rm sub}&=S_{\rm geo,\lambda}+[W_\lambda]_i^f,\\
S_{\rm geo,\lambda}&=\boxed{\int\mathrm dt\left[\frac4{\kappa^2}\int_0^\pi(s\dot q+d\dot r)\,\mathrm d\theta-E_\lambda(q,r,d,s)\right]} . \tag{22}
\end{align}$$
Conversely (16), (13), the graph filling and (4)–(5) lift any smooth $\mathcal E^4$ path to the constrained first-order action. The substitution is not an extremization in $q,r,d,s$. In particular the lapse and shift are absent from (22), there is no remaining radial equation, and no time equation was imposed in deriving it. For variations supported away from the time ends the two actions give the same variational principle. To use $q,r$ as fixed endpoint configurations, one explicitly subtracts $[W_\lambda]_i^f$ from the constrained action. At zero the original potential instead naturally pairs $q,d$ with $4(s,-r)/\kappa^2$.

At positive $\lambda$, $s,d$ in (22) are auxiliary for this polarization. Completing their squares gives $s=\dot q/\lambda$, $d=\dot r$ **now**, and leaves
$$\begin{align}
S_{\rm geo,\lambda}^{(2)}=\frac2{\kappa^2}\int\mathrm dt\int_0^\pi\mathrm d\theta\left[\frac{\dot q^2}{\lambda}+\dot r^2-q'^2-\lambda r'^2-\frac{e^{-2q}\cosh(2\sqrt\lambda r)-1+2q}{w^2}\right]. \tag{23}
\end{align}$$
Put $\tau=\sqrt\lambda\,t$, $Q_\pm=q\pm\sqrt\lambda\,r$. This is $\ell/\kappa^2$ times the sum of the two strip actions $\int\mathrm d\tau\,\mathrm d\theta[(\partial_\tau Q)^2-Q'^2-(e^{-2Q}-1+2Q)/w^2]$. Writing $\varphi=-Q-\log(2\mu w)$ with $\mu>0$ gives $\varphi_{\tau\tau}-\varphi_{\theta\theta}+4\mu^2e^{2\varphi}=0$ with $e^{-\varphi}=2\mu w e^Q$ vanishing at both ends. This single-copy Dirichlet Liouville theory is known; see [Dorn and Jorjadze, §2.1](https://arxiv.org/pdf/hep-th/0610197#page=4). With the same cylinder time the two momenta of $\mathcal L,\zeta$ are $\ell(\partial_\tau\mathcal L,\partial_\tau\zeta)/\kappa^2$. At zero the $s^2$ term disappears. One may eliminate $d$ but not $s$ by an invertible Legendre transformation in this polarization. Its variation imposes $\dot q=0$; $s$ is still an independent phase-space coordinate, not a gravitational constraint left unsolved.

As a check, varying (22) gives $\dot q=\lambda s$, $\dot r=d$ and, with $\mathbf D=d+js$,
$$
\dot{\mathbf Q}=j\mathbf D,\qquad \dot{\mathbf D}=j\left(\mathbf Q''+\frac{e^{-2\mathbf Q}-1}{w^2}\right).
$$
These are exactly the translations of the center by $jt$ in (16). They reproduce the vacuum solutions with the chosen boundary clock. A test distinguishing (22) from a calculation only on those solutions is to take $q=b(t)\sin^2\theta$ with nonconstant $b$ and $r=d=s=0$. The spatial construction lifts it, although it violates $\dot q=\lambda s$ for every $\lambda$. At zero even the first kinetic term $s\dot q$ can be probed by independently varying $s$ on this path.

### A finite-amplitude test with two arbitrary functions of time

In flat space take the smooth increasing lift $f_a(0)=0$, $\tan f_a(\phi)=e^{2a}\tan\phi$ (continued across the poles), and $h_b(\phi)=b\cos(2 f_a(\phi))$. Take **independent** functions $a(t),b(t)$. The source derivative is
$$
f_a'=\frac{e^{2a}}{\cos^2\phi+e^{4a}\sin^2\phi},\qquad \partial_a f_a=f_a'\sin 2\phi=\sin(2f_a).
$$
The Schwarzian of $\tan f_a$ is $2$, hence $\mathcal M=3(f_a')^2-4$. Equation (12) gives $\mathcal N=-6b(f_a')^2\sin(2f_a)$. In (19) the parameter $Y$ is $\dot a\sin2\phi$. Changing to $y=f_a(\phi)$ gives
$$\begin{align}
2\oint Y\mathcal N\,\mathrm d\phi&=-12b\dot a\oint\sin^2(2y)\,\mathrm dy=-12\pi b\dot a,\\
\oint(\mathcal M+1)\,\mathrm d\phi&=3\oint(e^{2a}\cos^2y+e^{-2a}\sin^2 y-1)\,\mathrm dy=6\pi(\cosh 2a-1).
\end{align}$$
Independently (16) at center zero gives
$$
q=\tfrac12\log(\cos^2\theta+e^{4a}\sin^2\theta),\quad d=r=0,\quad s=-4b f_a'(\theta)\sin^2 f_a(\theta).
$$
Thus $4\int s\dot q\,\mathrm d\theta=-32b\dot a\int_0^\pi\sin^4 y\,\mathrm dy=-12\pi b\dot a$, with no shift (21). In both calculations the resulting action is
$$
\boxed{\left.S^{\rm sub}_{1,\rm con}\right|_{a,b}=\frac1{\kappa^2}\int\mathrm dt\left[-12\pi b\dot a-6\pi(\cosh 2a-1)\right].} \tag{24}
$$
This is a restriction of the action, not an assertion of a consistent truncation. The kinetic term tests precisely what is lost by imposing $\dot q=0$ too early. For a closed path it measures $-12\pi\oint b\,\mathrm da/\kappa^2$, which cannot be corrected by any single-valued endpoint functional.

### Lifting stationary paths

One can check that no equation of the unreduced variational problem has been lost. Invert the initial measurements and take the two maps at arguments $\phi\pm\sqrt\lambda\,t$, or $h_b(t)=h_b(0)+t f'$ at zero. These give every stationary path modulo target isometries. Indeed at zero this follows by direct integration, and at positive $\lambda$ the two smooth strip solutions with the same initial data coincide by the following estimate. For $v=Q_1-Q_2$ use the energy $\tfrac12\int_0^\pi(v_\tau^2+v'^2+2v^2/w^2)\,\mathrm d\theta$. Its derivative is the integral of $v_\tau v$ times the coefficient $2[1-\int_0^1 e^{-2(Q_2+a(Q_1-Q_2))}\mathrm da]/w^2$ which is bounded on compact slabs. The end flux vanishes for the stated weights. The resulting bound by a constant times the difference energy gives uniqueness.

In the target space form use the boundary map just obtained to build a fixed-frame spacetime collar, for example by integrating the source-preserving vectors (8) of the boundary calculation along an interpolation of the lifts. The images of $u=t+\beta x$ are spacelike there, with time graphs strictly ordered at fixed target spatial point. On a compact slab the derivative of the graph time with respect to $t$ has a positive lower bound near the end: at the boundary it is $f'$ at zero and $2 f_+'f_-'/\big(f_+'+f_-'\big)$ for AdS. One can fill these graphs **with positive lapse**. At zero choose the same large annulus in §4 for the slab and an increasing $b(t)$ in the common gap, so the time derivative is a convex combination of positive derivatives. For AdS perform the infimum extension at successive times with the same Lipschitz constant, on a slightly larger slab. Taking an infimum preserves a uniform lower bound on time increments, since every function under the infimum increases by at least that bound. Smooth by positive convolution also in time, retaining the lower bound, and use the same time-independent cutoff on the equatorial collar. Thus the filled graphs remain ordered and spacelike. Extending the spatial parametrizations as in §4 yields a genuine metric solution with $N>0$, with $K=K^g$ and the desired stationary path. This last construction is needed only for lifting extrema, never to evaluate (22) on a trial history.

The result is an off-shell **canonical** reduction in the specified disk sector. It is not the statement that the lengths of geodesics in an unconstrained off-shell three-metric determine that metric, or that one may set $K=K^g$ and also keep arbitrary first-order paths after imposing (5). Nor is the construction a prescription for summing over incomplete fillings, nontrivial holonomies or changes of topology.

## 7. Local generators on the interval

On the reduced phase space the Hamiltonian derivative of a smooth functional must be represented by four densities belonging to $\mathcal E$ with no endpoint distributions. An endpoint coefficient of $q/w^2$ does not have a smooth Hamiltonian vector: testing in the interior forces that vector to vanish everywhere. Interior point brackets also mean distributional kernels on smooth smearings. For the circle generators differentiability can be checked before inverting any differential operator.

Set $\ell=1$ in this check. In a single chirality $\sigma$, put $D=D_f$ and write $z_\epsilon=b_0+\epsilon\theta$, $h_\epsilon=h(z_\epsilon)$, $T_\epsilon=(m[f](z_\epsilon)+1)/4$. Here $\epsilon=\pm1$ labels the endpoint independently of the chirality. For $H_\sigma[h]=2\kappa^{-2}\oint h T\,\mathrm d\phi$ use
$$
W_\epsilon=Q'+\cot\theta+\epsilon D,\quad F=e^{-2Q}/w^2,\quad 4T_\epsilon=W_\epsilon^2+2W_\epsilon'+F+1,\quad A_\epsilon=h_\epsilon W_\epsilon-h_\epsilon'.
$$
Primes on all folded functions denote $\partial_\theta$. Then
$$\begin{align}
\kappa^2\delta H_\sigma[h] &=\left[\sum_\epsilon\left\{h_\epsilon(\delta Q'+\epsilon\delta D) +A_\epsilon\delta Q\right\}\right]_0^\pi\\
&\quad+\int_0^\pi\mathrm d\theta\sum_\epsilon \left[\epsilon A_\epsilon\delta D-(A_\epsilon'+h_\epsilon F)\delta Q\right].
\end{align}$$

Since $\delta Q'=O(w)$, $\delta Q,\delta D=O(w^2)$ and $A_\epsilon=O(w^{-1})$, the endpoint variation vanishes. The form $2\sigma\kappa^{-2}\int\delta D\wedge\delta Q$ from (17) then yields

$$\begin{align}
X_h Q&=\frac{\sigma}{2}(A_+-A_-),& X_h D&=\frac{\sigma}{2}\left[A_+'+A_-'+(h_++h_-)F\right].
\end{align}$$

Varying (16) by $\delta_h f=\sigma h f'$ gives the same $X_h Q$. Its $b_0$ derivative gives $X_hD$, so these vectors preserve $\mathcal E^2$ for smooth circle tests. Using $F'=-2(Q'+\cot\theta)F$ gives

$$\begin{align}
X_h W_\epsilon&=\sigma\epsilon\left[A_\epsilon'+\frac{1}{2}(h_++h_-)F\right],& X_h F&=-\sigma F(A_+-A_-),\\
X_h T_\epsilon&=\sigma\epsilon \left[h_\epsilon T_\epsilon'+2h_\epsilon'T_\epsilon-\frac12(h_\epsilon'''+h_\epsilon')\right].
\end{align}$$

The opposite endpoint cancels in the last line. On integrating against a second test $k$, the cut term is proportional to $[\sum_\epsilon\epsilon k_\epsilon h_\epsilon T_\epsilon]_0^\pi=0$. Thus

$$\begin{align}
\{H_\sigma[k],H_\sigma[h]\} &=\sigma H_\sigma[k\partial_z h-h\partial_z k] -\frac{\sigma}{\kappa^2}\oint\mathrm dz\, k(\partial_z^3+\partial_z)h.
\end{align}$$
The two copies commute. In particular $h=1$ gives $X_h W_\epsilon=0$ on the vacuum at both ends of the ordered pair. The factor $\epsilon$ on $A_\epsilon'$ follows from $X_h W_\epsilon=(X_h Q)'+\epsilon X_h D$.

## 8. The AdS family as a surface

The spatial development need not use the surface swept out by the chords. On the AdS vacuum orbit that family nevertheless gives a spacelike disk. Use unit radius here.

Pull the problem to global AdS. The image of the original boundary cut is a smooth acausal circle. A chord is the intersection of the hyperboloid in $\mathbb R^{2,2}$ with the plane of its two null endpoint rays $P_\pm$, with $P_+\cdot P_-<0$. A unit parametrization is
$$
X(s)=\frac{e^sP_++e^{-s}P_-}{\sqrt{-2P_+\cdot P_-}} .
$$
The plane orthogonal to the chord plane has signature $(-,+)$. Project the separation field for increasing $\theta$ onto it. The result is a positive linear combination of the projected endpoint derivatives. Each derivative has positive square, since projecting a derivative of a null ray orthogonal to that ray only subtracts a multiple of the ray. The two vectors are in the same spacelike cone at the vacuum. This persists along any smooth isotopy of the two increasing boundary maps from the identity. Thus the transverse separation is everywhere spacelike and nonzero.

For an embedding check, bring any one chord to the diameter at target time zero. The endpoints of a second chord are on one and the same open arc of the acausal boundary cut between the first two points. Their projections to the normal plane lie in one open spacelike cone. In the diameter frame the inequalities are $|\sin T|<|\sin\varphi|$ with the sign of $\sin\varphi$ fixed on the arc, by spacelike separation from the two endpoints. The projected second chord stays in that cone and cannot meet the first. The construction uses the continuous global-time lift.

Projection of this spacelike surface along global time to the open spatial disk is a local diffeomorphism. It is proper. On compact subintervals in $\theta$ the arclength ends escape to the boundary. At either tip the null rays coalesce, the denominator above is of order $w$, and the norm of the two target time components of the numerator is bounded below by a constant times $\cosh s$ for unit cylinder representatives. Hence the global radius tends to infinity uniformly there, independently of the arclength origin. A proper local diffeomorphism onto the connected disk has open and closed image and is a covering. The disk is simply connected and the strip is connected, so this is a single graph.

The same normal projection for increasing $\tau$ gives two future timelike vectors and their positive linear combination. Removing its component along the spacelike transverse separation leaves the future side of the cap. The time of the graph at fixed target spatial point therefore increases strictly. Advancing $\tau$ by $2\pi$ advances the graph by a global time period on the cover. This also gives a foliation by the caps on the stated orbit. None of this argument extends automatically to a change of holonomy or to matter.
