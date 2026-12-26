# Boundary charges and the flat limit on the disk

Take $\Lambda=-\lambda\leq 0$, $\kappa^2=16\pi G$, $\ell=1/\sqrt\lambda$ at positive $\lambda$, with $G$ fixed. We use the retarded clock $u$ and the angle $\phi$ on the boundary cylinder. For $\lambda>0$ the dimensionless cylinder time is $\tau=\sqrt\lambda\,u$, up to a choice of origin. At $\lambda=0$ the cylinder is future null infinity. We restrict the reduction to the smooth vacuum images of the universal cover of global AdS or of Minkowski space, on a disk without inner boundaries.

Two limits have to be distinguished. The unit normal to a timelike regulator does not give a uniform prescription as $\lambda\to0$. There is, however, a choice of asymptotic boundary action for the fixed frame which agrees with the AdS variational problem at each $\lambda>0$ and is regular at zero. We derive the charges from this action. We use $\iota_{X_H}\omega=-\delta H$, $\{A,H\}=X_H A$. The [Hamiltonian reduction](<Einstein action on the vacuum disk.md>) starts from the same action, imposing only the spatial constraints before varying the geometric fields. Here we also compute the charges from the metric symmetry identity and compare the solution spaces.

## 1. The metric action in a fixed boundary frame

Use a collar with $x=1/\rho$, $\phi\sim\phi+2\pi$, oriented by $\mathrm du\wedge\mathrm d\rho\wedge\mathrm d\phi$. Impose off shell
$$\begin{align}
g&=x^{-2}b+C, & b&=-\lambda\,\mathrm du^2+2\,\mathrm du\,\mathrm dx+\mathrm d\phi^2, & C_{ab}&=C_{ab}(u,x,\phi) . \tag{1}
\end{align}$$
All six components of $C$ in $(u,x,\phi)$ are arbitrary smooth functions up to $x=0$. In the interior we vary the full metric. The frame, defining function and $\lambda$ are fixed in the variation. We do not impose the radial Einstein equations or exact Bondi gauge in the action. Set
$$
n^a=b^{ax}=(1,\lambda,0),\quad J=b^{ab}C_{ab},\quad L=C_{ab}n^a n^b,\quad P=C_{\phi\phi},\quad \mathcal B=L+\lambda J .
$$
We use these contractions at the regulator when it is present and otherwise at $x=0$. In particular $n$ is not a unit normal.

Take two caps $\Sigma_i,\Sigma_f$ ending on constant clock cuts. Near the end choose $u=U_i(\rho),U_f(\rho)$ with $U_j=u_j+\beta/\rho$, $\beta>0$, $\lambda\beta<2$. They are asymptotically spacelike since $b$ induces $(2\beta-\lambda\beta^2)\mathrm dx^2+\mathrm d\phi^2$ there. The equal profiles keep the regulated time interval fixed. We retain the endpoint potential of the bulk action, with variations supported away from the caps for the stationary action problem. We add no cap or joint action. Write $M_R$ for the part up to $\rho=R$ and integrate the wall density with positive $\mathrm du\,\mathrm d\phi$ measure. Our action is
$$\begin{align}
\kappa^2 S_\lambda=\lim_{R\to\infty}\left\{\int_{M_R}\sqrt{-g}\,(R[g]+2\lambda)\,\mathrm d^3x
+\int_{U_i(R)}^{U_f(R)}\mathrm du\oint\mathrm d\phi\,(2\lambda R^2-\mathcal B)\right\}. \tag{2}
\end{align}$$
This is an asymptotic variational problem, not Dirichlet data on a finite cutoff. In particular it does not require a non-null induced metric on the regulator at $\lambda=0$.

### The divergent and finite terms

Put $\bar g=x^2g$, $v=\sqrt{-\det\bar g}$ in the $x$ coordinates, $p^a=\bar g^{ax}$, $A=\bar g^{xx}$ and $D=\bar\Box x$. Expansion of the inverse and determinant gives
$$\begin{align}
v&=1+\tfrac12 x^2 J+O(x^3),& A&=\lambda-x^2L+O(x^3),\\
D&=v^{-1}\partial_a(vp^a)=x(\lambda J-2L)+O(x^2),&
R[\bar g]&=2(L-\lambda J)+O(x).
\end{align}$$
In the last equality the first derivatives of $\bar g$ vanish at $x=0$ and the only second derivative is $\partial_x^2\bar g=2C$ there. Thus
$$\begin{align}
R[g]&=x^2R[\bar g]+4xD-6A=-6\lambda+2\lambda J x^2+O(x^3),\\
\sqrt{-g}_{(\rho)}(R[g]+2\lambda)&=\frac v x(R[g]+2\lambda)=-4\lambda\rho+O(\rho^{-2}). \tag{3}
\end{align}$$
The potential logarithmic divergence cancels before imposing the constraints. The first wall term in (2) subtracts the integral of the leading term in (3).

For fixed $\lambda>0$ the outward unit normal is $-xp^a/\sqrt A$. Taking its divergence gives the exact identity
$$\begin{align}
2\sqrt{-\gamma}(K-\sqrt\lambda)
&=\frac{2v}{x^2}\left(2A-xD+\frac{x p^a\partial_a A}{2A}-\sqrt{\lambda A}\right)\\
&=2\lambda R^2-(L+\lambda J)+O_\lambda(R^{-1}). \tag{4}
\end{align}$$
This recovers the AdS wall action in [the metric calculation](<../Quantization in AdS/linearized gravity/reconsider the Noether charge.md>), including its first variation in the limit. The remainder in (4) is **not** uniform at zero. For example take only $C_{uu}=M<0$ constant in the collar. The difference of the first line of (4) and the wall density in (2) is exactly
$$
\left(\sqrt{\lambda R^2}-\sqrt{\lambda R^2-M}\right)^2 . \tag{5}
$$
At fixed positive $\lambda$ it tends to zero as $R\to\infty$. At fixed $R$ it tends to $-M$ as $\lambda\to0$. Even the variation would be different. At zero curvature the wall term in (2) is simply $-C_{uu}$, whose coefficient can be determined without (4).

### The variation and the corner

For $h_{ab}=\delta g_{ab}$ use the Einstein potential $\Theta$ with vector density $V^a=\sqrt{-g}(\nabla_b h^{ab}-\nabla^a h^b{}_b)$, omitting $\kappa^{-2}$ from both $\Theta$ and the Lagrangian form $\mathbf L=(R[g]+2\lambda)\varepsilon_g$. In the following formula alone let $H^{ab}=\bar g^{ac}\bar g^{bd}h_{cd}$ and $H=\bar g^{ab}h_{ab}$. Substitution of $\Gamma[g]^a{}_{bc}-\Gamma[\bar g]^a{}_{bc}=-x^{-1}(\delta^a_b\partial_c x+\delta^a_c\partial_b x-\bar g_{bc}p^a)$ gives
$$\begin{align}
V^a_{(x)}&=v\left[-H^{ax}-p^a H+x(\bar\nabla_b H^{ab}-\bar\nabla^a H)\right],\\
V^\rho_{(\rho)}&=-V^x_{(x)}=\delta\mathcal B+O(R^{-1}),& V^u_{(\rho)}&=x^2 V^u_{(x)}=O(R^{-2}). \tag{6}
\end{align}$$
The wall variation cancels pointwise, without a tangential integration by parts. Thus the wall corner potential for (2) is zero in this representative. On a cap the density is $V^u_{(\rho)}-U'_j V^\rho_{(\rho)}=O(\rho^{-2})$ near the end. With the cap orientation $\mathrm d\rho\wedge\mathrm d\phi$ the complete variation is
$$\begin{align}
\delta S_\lambda&=-\frac{1}{\kappa^2}\int_M (G^{ab}-\lambda g^{ab})h_{ab}\,\varepsilon_g+\theta_{\Sigma_f}-\theta_{\Sigma_i},\\
\theta_\Sigma&=\frac{1}{\kappa^2}\lim_{R\to\infty}\int_{\Sigma_R}\Theta, & \omega&=\delta\theta_\Sigma . \tag{7}
\end{align}$$
In particular $\delta V^\rho_{(\rho)}\to0$ as a field-space two-form. On solutions the integrated form is independent of the homologous cap. At null infinity this argument uses densities and the regulated variation, not a unit normal to the limiting boundary. A disk approaching a finite retarded cut need not be Cauchy for all of Minkowski space; nondegeneracy on the chosen sector will follow from its orbit tangents.

For families smooth in $\lambda$ in the collar and on the compact interior, with the same cap prescription, (3) and (6) and their field variations have uniform integrable tails after the subtraction in (2). The inverse of $b$ has no $1/\lambda$ pole. Thus (2) and (7) admit the flat limit for such families. This assertion does not concern the finite regulator in (4) or caps whose asymptotic slopes grow without bound.

## 2. The metric generators

Let a dot denote $\partial_u$ and a prime here denote $\partial_\phi$. For fixed smooth periodic initial data $F(0,\phi)=T(\phi)$, $Y(0,\phi)=Y_0(\phi)$ take
$$\begin{align}
\dot F=Y',\qquad \dot Y=\lambda F',\qquad
\xi=F\partial_u+(-\rho Y'+F'')\partial_\rho+(Y-F'/\rho)\partial_\phi . \tag{8}
\end{align}$$
Use any fixed smooth interior extension. In $x$ coordinates $\xi^x=xY'-x^2F''$. The Lie derivative of $x^{-2}b$ is exactly $-2Y'''\mathrm du^2-2F'''\mathrm du\,\mathrm d\phi$, so (8) preserves (1) without a field-dependent completion. On $C$ the other term is just $\mathcal L_\xi C$. Contracting at $x=0$ gives
$$
\Delta_\xi\mathcal B=(F\partial_u+Y\partial_\phi+2Y')\mathcal B-2Y'''=\partial_u(F\mathcal B)+\partial_\phi(Y\mathcal B-2Y''). \tag{9}
$$
The radial flux of $\iota_\xi\mathbf L$ in the positive wall measure is $4\lambda R^2Y'-4\lambda R F''+O(R^{-1})$. Both displayed terms integrate to zero on each circle. Combining this with (9) gives the **off-shell** identity
$$\begin{align}
X_\xi\cdot\delta S_\lambda&=\alpha_\xi|_{\Sigma_i}^{\Sigma_f},\\
\kappa^2\alpha_\xi&=\lim_{R\to\infty}\left[\int_{\Sigma_R}\iota_\xi\mathbf L+\oint_{\partial\Sigma_R} F(2\lambda R^2-\mathcal B)\,\mathrm d\phi\right]. \tag{10}
\end{align}$$
We used $\partial_u\oint F=0$ to subtract the same field-independent divergence at both caps. Indeed the coefficient of the bulk density on the cap is $F-U'_j\xi^\rho$; its circle integral is exactly $\oint T$. Although (7) has no wall corner potential, the second term in (10) cannot be dropped.

The unshifted generator is $\mathcal Q_\xi=X_\xi\cdot\theta_\Sigma-\alpha_\xi$. To check its Hamiltonian sign, covariance for fixed $\xi$ gives on shell
$$
\kappa^2\mathcal L_{X_\xi}\theta_\Sigma=\lim_{R\to\infty}\left(\int_{\Sigma_R}\iota_\xi\delta\mathbf L+\oint_{\partial\Sigma_R}\iota_\xi\Theta\right)=\kappa^2\delta\alpha_\xi,
$$
since $(\iota_\xi\Theta)_\phi=\xi^\rho V^u-FV^\rho=-F\delta\mathcal B+o(1)$. Hence $\iota_{X_\xi}\omega=-\delta\mathcal Q_\xi$.

In the bulk current $\Theta(g,\mathcal L_\xi g)-\iota_\xi\mathbf L$, commuting covariant derivatives gives the constraint $2(G^a{}_b-\lambda\delta^a_b)\xi^b$ and the divergence $\nabla_b(\nabla^b\xi^a-\nabla^a\xi^b)$. There is only one boundary circle. Its surface density on shell is
$$\begin{align}
K_\xi&=\sqrt{-g}_{(\rho)}(\nabla^\rho\xi^u-\nabla^u\xi^\rho)
=\sqrt{-g}_{(x)}g^{ua}g^{xb}(\mathrm d\xi^\flat)_{ab}\\
&=2\lambda R^2 F-2R Y'+\lambda F(2P-J)+2Y C_{u\phi}+O(R^{-1}). \tag{11}
\end{align}$$
For instance, with $A_\xi=(x^{-2}b)_{ab}\xi^b\mathrm dx^a$ the components of $\mathrm d A_\xi$ are $2\lambda F/x^3-2Y'/x^2$ in the $xu$ slot and $-2Y/x^3$ in the $x\phi$ slot, while the $u\phi$ component is $O(x^{-2})$. In (11) the $ux$ inverse minor of $\bar g$ is $-1+x^2(J-P)+O(x^3)$ and the coefficient of the $x\phi$ component is $-x^2 C_{u\phi}+O(x^3)$. The derivative of $C_{ab}\xi^b$ contributes $O(x)$ after contraction. In particular one must keep the determinant and inverse corrections to the divergent term.

Subtracting the cut term of (10) from (11), integrating $Y'$ and subtracting the vacuum $C_{uu}=-1$, $C_{ab}=0$ otherwise, we obtain
$$\begin{align}
\mathcal M&=L+2\lambda P, & \mathcal N&=C_{u\phi},\\
H[Y,F]&=\frac1{\kappa^2}\oint\left[F(\mathcal M+1)+2Y\mathcal N\right]\mathrm d\phi . \tag{12}
\end{align}$$
The second slot in $H[Y,F]$ is the clock displacement. At $\lambda=0$ the entire field-dependent supertranslation term comes from (10), not from the finite part of (11). For $F=T+uY'$ and $\mathcal N=\mathcal N_0+u\mathcal M'/2$ the explicit $u$ terms in (12) integrate to zero, so $H[Y,F]=\kappa^{-2}\oint[T(\mathcal M+1)+2Y\mathcal N_0]\,\mathrm d\phi$.

### Proper changes of collar

For a boundary-trivial vector preserving (1), the $xx,x\phi,\phi\phi$ equations imply $\eta^a=x^3 v^a$ with $v$ smooth: the first fixes $\partial_x\eta^u=O(x^2)$, the second $\partial_x\eta^\phi=O(x^2)$ and the third $\eta^x/x=O(x^2)$. At the end, with $a=v^x|_0$ and $v^\flat$ formed with $b$,
$$
\Delta_\eta C=3(\mathrm dx\otimes v^\flat+v^\flat\otimes\mathrm dx)-2a b,\quad
\Delta_\eta J=0,\quad \Delta_\eta L=4\lambda a,\quad \Delta_\eta P=-2a,\quad \Delta_\eta\mathcal N=0 .
$$
Both aspects in (12) are invariant. The flux $\eta^\rho\sqrt{-g}_{(\rho)}(R[g]+2\lambda)=4\lambda a+o(1)$ cancels $-\Delta_\eta\mathcal B$ off shell. Only the bulk cap term remains in $\alpha_\eta$, and $K_\eta=O(x)$, so $\mathcal Q_\eta=0$ on shell. This also accounts for the proper correction to (8) if one restores an exact radial gauge after acting.

## 3. The solutions and the vacuum orbit

One may reach exact Bondi gauge in a collar by a proper transformation. Solve the null eikonal equation for $\tilde u$ with $\tilde u|_{x=0}=u$, taking the branch $\partial_x\tilde u|_0=0$. The derivative of $\bar g^{ab}\partial_a\tilde u\partial_b\tilde u$ with respect to $\partial_x\tilde u$ is $2$ there, and the error for $\tilde u=u$ is $O(x^2)$. Thus $\tilde u=u+O(x^3)$. Transporting $\tilde\phi$ along $\bar\nabla\tilde u$ similarly gives $\tilde\phi=\phi+O(x^3)$. Taking $\tilde\rho=\sqrt{g_{\tilde\phi\tilde\phi}}$ gives $\tilde x=x+O(x^3)$. No continuation of this gauge through a caustic is required.

In that gauge write $g=-B W\mathrm du^2-2B\mathrm du\,\mathrm d\rho+\rho^2(\mathrm d\phi+U\mathrm du)^2$. The $\rho\rho$ equation is $(\partial_\rho\log B)/\rho=0$, hence $B=1$. The $\rho\phi$ equation then gives $\partial_\rho(\rho^3\partial_\rho U)=0$, hence $U=\mathcal N/\rho^2$. The angular equation is
$$
\rho\partial_\rho W=2\lambda\rho^2-\partial_\phi\partial_\rho(\rho^2 U)-\tfrac12\rho^4(\partial_\rho U)^2=2\lambda\rho^2-2\mathcal N^2/\rho^2.
$$
Thus $W=\lambda\rho^2-\mathcal M+\mathcal N^2/\rho^2$. Substitution in the remaining Einstein equations gives
$$\begin{align}
g&=(\mathcal M-\lambda\rho^2)\mathrm du^2-2\,\mathrm du\,\mathrm d\rho+2\mathcal N\mathrm du\,\mathrm d\phi+\rho^2\mathrm d\phi^2,\\
\dot{\mathcal M}&=2\lambda\mathcal N',& 2\dot{\mathcal N}&=\mathcal M'. \tag{13}
\end{align}$$
Indeed $R_{u\phi}+2\lambda g_{u\phi}=(\mathcal M'/2-\dot{\mathcal N})/\rho$ and after setting this to zero $R_{uu}+2\lambda g_{uu}=(\lambda\mathcal N'-\dot{\mathcal M}/2)/\rho$. Equations (8) and (13) make (12) independent of the cut.

### A single real algebra for the two signs of chirality

Introduce $j^2=\lambda$ and keep both real coefficients of $a+j b$. Write $[j](a+j b)=b$. At positive $\lambda$ this is the algebra of the two evaluations $j=\pm\sqrt\lambda$; at zero it is the algebra of dual numbers. Set
$$
\mathbf V=Y+jF,\qquad \mathbf M=\mathcal M+2j\mathcal N .
$$
The time equations are $\dot{\mathbf V}=j\mathbf V'$, $\dot{\mathbf M}=j\mathbf M'$. The fixed vector (8) need not preserve exact Bondi gauge. Evaluated at (13), the Lie derivative gives
$$\begin{align}
\Delta C_{uu}&=(F\partial_u+Y\partial_\phi+2Y')\mathcal M+2\lambda F'\mathcal N-2Y''',\\
\Delta C_{ux}&=-F'\mathcal N, & \Delta C_{xx}&=0, & \Delta P&=2F'\mathcal N .
\end{align}$$
By (12), $\mathcal M=C_{uu}+2\lambda C_{ux}+\lambda^2 C_{xx}+2\lambda P$. The last three variations add $2\lambda F'\mathcal N$ to the first line. Independently, at this metric one may restore the gauge by adding $\eta^\rho=-\mathcal N F'/\rho$, $\eta^u=\eta^\phi=0$. It cancels the $\rho u$ and $\phi\phi$ variations and contributes $2\lambda F'\mathcal N$ to the finite $uu$ component. This proper compensation is not needed in the off-shell derivation of the charge. Thus
$$\begin{align}
\Delta\mathcal M&=(F\partial_u+Y\partial_\phi+2Y')\mathcal M+4\lambda F'\mathcal N-2Y''',\\
\Delta\mathcal N&=(F\partial_u+Y\partial_\phi+2Y')\mathcal N+F'\mathcal M-F''',\\
\Delta\mathbf M&=\mathbf V\mathbf M'+2\mathbf V'\mathbf M-2\mathbf V''' . \tag{14}
\end{align}$$
At a fixed cut the boundary maps are written as $\mathbf f=f+jh$. For positive $\lambda$, $f_\pm=f\pm\sqrt\lambda h$ are increasing degree-one circle lifts in the arguments $\phi\pm\sqrt\lambda u$. At zero, $f$ is such a lift and $h$ is arbitrary smooth periodic. In fact $\mathbf f(\phi+ju)=f(\phi)+j(h(\phi)+u f'(\phi))$ at zero, giving exactly $(\phi,u)\mapsto(f,h+uf')$. Variations by precomposition are $\Delta\mathbf f=\mathbf V\mathbf f'$. Starting at $\mathbf M=-1$ the Schwarzian chain rule integrates (14):
$$\begin{align}
\mathbf M&=-\mathbf f'^2-2\{\mathbf f,\phi\}_{\rm Sch}, &
H[Y,F]&=\frac1{\kappa^2}[j]\oint\mathbf V(\mathbf M+1)\,\mathrm d\phi . \tag{15}
\end{align}$$
In particular at zero $2\mathcal N(0)=\partial_h\mathcal M[f]$, where $\partial_h$ differentiates $f$ in the direction $h$. The bracket $\{H_1,H_2\}=\Delta_2 H_1$ yields the parameter $\mathbf V_1\mathbf V_2'-\mathbf V_2\mathbf V_1'$ and the constant term $-2\kappa^{-2}[j]\oint\mathbf V_1(\mathbf V_2'''+\mathbf V_2')\,\mathrm d\phi$. At zero these are the vacuum-subtracted Einstein $\mathrm{BMS}_3$ charges with $c_1=0$, $c_2=3/G$.

All these boundary maps occur on the vacuum orbit: interpolate the lifts from the identity, using the path velocity in the composed frame as a time-dependent symmetry parameter. Extend (8) with a smooth cutoff away from the end. The flows over a compact interpolation interval exist: for fixed $\lambda>0$ the angular data and their derivatives are bounded, and at zero the clock and radial velocities grow at most linearly in $|u|+\rho$. The lift can be chosen trivial on an interior neighborhood of the axis. Two vacuum pullbacks are equivalent modulo boundary-trivial diffeomorphisms precisely when their boundary maps differ by the action of a target isometry. This follows by composing the two bulk maps with the putative gauge transformation and testing whether the result preserves the vacuum metric. We take the connected, orientation and time-orientation preserving sector, with the usual lift identifications on the cylinder.

Writing $\mathcal P=\mathrm{PSL}(2,\mathbb R)\backslash\mathrm{Diff}^+(S^1)$, the two quotients are $\mathcal P\times\mathcal P$ and $T\mathcal P$. Indeed the stabilizer of $-1$ is projective, as follows by comparing the Schwarzians of $\tan(f/2)$ and $\tan(\phi/2)$. At zero its tangent adds the three target translations, since $h=\alpha\circ f$ gives $\partial_h\mathcal M=-2f'^2(\alpha'+\alpha''')\circ f$. This determines the quotient of the vacuum images, not a classification by local equations or by holonomy alone.

### The boundary maps and their lifts

For a map extending smoothly with $\tilde x=a x+O(x^2)$, $a>0$, and boundary values $(U,\Phi)$, the leading tangential equation is $\mathrm d\Phi^2-\lambda\mathrm dU^2=a^2(\mathrm d\phi^2-\lambda\mathrm du^2)$. At positive $\lambda$ it splits into the two oriented null maps. At zero it gives $\Phi=f(\phi)$, $a=f'$, and the $ux$ equation gives $U_u=a$. This explains why (8) has not omitted boundary labels of the connected vacuum images.

For the flat side the extension of a global isometry is proved below. On the AdS side suppose only that the interior is globally isometric to the vacuum cover. Project this isometry into the quadric $X\cdot X=-\ell^2$ in $\mathbb R^{2,2}$. In the exact Bondi collar the radial curves are affine null geodesics. Their ambient acceleration vanishes because their intrinsic acceleration and their norm both vanish. Write $X=\rho K+B$, with $K$ nonzero null. Comparing the leading terms of (13) gives
$$
K=A(\cos\tau,\sin\tau,\cos\Phi,\sin\Phi),\qquad A^2(-\mathrm d\tau^2+\mathrm d\Phi^2)=-\lambda\mathrm du^2+\mathrm d\phi^2 .
$$
Here $A>0$, the target inverse radius is $x/A+O(x^2)$ and the target time angle has a continuous real lift from the cover. The angular variables of $K+xB$ extend smoothly, so the boundary map is a local diffeomorphism. In the oriented sector $\Phi\pm\tau=f_\pm(\phi\pm\sqrt\lambda\,u)$. The lifts have the same positive winding $m$ since $\tau$ is single-valued. Both increasing real lifts are onto. If $m>1$, adding $2\pi$ to both target null arguments and applying their two inverses would produce a different source point mapping to the same boundary point. The images of two half-neighborhoods would overlap inside, contradicting the injectivity of the global isometry on the cover. Hence $m=1$.

With the two increasing spatial arguments a common integer shift of the two lifts acts trivially on the boundary cylinder. Independent integer shifts need not act trivially but are target isometries. The connected target action is the product of the two lifted projective groups divided by the common central $\mathbb Z$. After dividing by that action no extra integer remains in $\mathcal P^2$. In the flat case a target Lorentz transformation $g$ followed by a translation acts by $(f,h)\mapsto(g\circ f,(g'\circ f)h+\alpha\circ g\circ f)$, where $\alpha$ is a linear combination of $1,\cos,\sin$. This is the tangent projective action giving $T\mathcal P$.

## 4. What is measured on a cut

For a single lift put $w=\sin\theta$, $0<\theta<\pi$, and
$$\begin{align}
Q_f(c,\theta)&=\log\frac{\sin[(f(c+\theta)-f(c-\theta))/2]}{w\sqrt{f'(c+\theta)f'(c-\theta)}} ,& D_f&=\partial_c Q_f .
\end{align}$$
Apply the same formula to $\mathbf f$ at center $c+ju$. Write
$$
\mathbf Q=q+jr,\qquad \mathbf D=d+js=\partial_c\mathbf Q. \tag{16}
$$
In AdS, using the vacuum-subtracted length in units of $\ell$ and the oriented twist in [the Hamiltonian reduction, §5](<Einstein action on the vacuum disk.md>), $2q=\mathcal L$, $2r=-\ell\zeta$. The center derivatives are taken on the same cut. Here $h$ refers to the cut $u=0$; the full displacement at time $u$ is denoted by $h_b$ in the Hamiltonian reduction.

At zero let $H=h+uf'$ and $\phi_{1,2}=c\pm\theta$. Then
$$
2r=(H_1-H_2)\cot\frac{f_1-f_2}{2}-\frac{H'_1}{f'_1}-\frac{H'_2}{f'_2}. \tag{17}
$$
There is a direct bulk verification of both aspects and both measurements. In target Minkowski coordinates take $k(f)=(1,\cos f,\sin f)$, $e=\partial_f k$, $e_0=(1,0,0)$ and $K=k/f'$. Define
$$\begin{align}
X&=\rho K+B_0, & B_0&=H e_0-\frac{H'}{f'}e+\frac1{f'}\left(\frac{H'}{f'}\right)' k . \tag{18}
\end{align}$$
The first two terms in $B_0$ fix $k\cdot X=-H$ and $k\cdot\partial_\phi X=0$. The last chooses the origin of the affine coordinate by making $B_0'$ parallel to $K$. In detail, $K'^2=1$ and
$$\begin{align}
B_0'&=f'\left[H'+\left(\frac1{f'}\left(\frac{H'}{f'}\right)'\right)'\right]K=-\tfrac12\partial_H\mathcal M[f]\, K,\\
\dot B_0&=K''-\mathcal M K, & -K''{}^2&=-f'^2-2\{f,\phi\}_{\rm Sch}=\mathcal M .
\end{align}$$
The first identity follows by writing $H=\alpha\circ f$; the other two use $\dot H=f'$ and $\partial_f e=e_0-k$. Consequently $K\cdot\dot B_0=-1$, $K'\cdot\dot B_0=0$ and $\dot B_0^2=\mathcal M$. The pullback of the Minkowski metric is exactly (13) with $2\mathcal N=\partial_H\mathcal M$. Only the collar must be a coordinate chart. The complete affine lines in (18) make sense even where the congruence develops caustics.

Put $a=(f_1-f_2)/2$, $b_0=(f_1+f_2)/2$, and $N=(\cot a,\cos b_0/\sin a,\sin b_0/\sin a)$. Then $N^2=1$, $N\cdot K_i=0$, and $N\cdot e(f_{1,2})=\mp1$. Thus
$$
2q=\log\frac{-K_1\cdot K_2}{2w^2},\qquad 2r=N\cdot(X_2-X_1). \tag{19}
$$
The signed separation passes smoothly through a crossing. The cut, not just the endpoint at infinity, fixes the transverse offset of each line. This is a comparison of renormalized observables; (19) does not identify the flat lines with a limit of a spacelike geodesic at fixed radial cutoff.

### When completeness implies the flat vacuum sector

One can replace the vacuum-image hypothesis on the flat side by simple connectivity and geodesic completeness, with the same boundary collar for all finite $u$ and the same orientations. In three dimensions the vacuum metric is flat. Parallel transport gives a global parallel frame, complete because its integral curves are geodesics. Its commuting flows act transitively with discrete stabilizer. Simple connectivity makes the stabilizer trivial, giving a global isometry $X$ to Minkowski space.

In the Bondi collar $\Gamma^a_{\rho\rho}=0$, so the isometry has the form $X=\rho K+B_0$. From (13) we get $K^2=0$, $K\cdot\dot B_0=-1$, $K\cdot B_0'=0$, $K'^2=1$ and $\dot K^2=0$. A null vector orthogonal to $K$ is proportional to $K$. The linear coefficient of $g_{uu}$ gives $\dot K\cdot\dot B_0=0$, hence $\dot K=0$. With the chosen orientations, $K'^2=1$ now gives $K=k(f)/f'$ for a local increasing angle map. Define $H=-k\cdot B_0$. Then $\dot H=f'$, and $K\cdot B_0'=0$ fixes $e\cdot B_0=-H'/f'$. The linear coefficient of $g_{\phi\phi}$ gives $K'\cdot B_0'=0$, fixing the last term of (18).

In the target retarded coordinates the map extends as
$$
(X^0-|\vec X|,\arg\vec X,|\vec X|^{-1})=(H+O(x), f+O(x),f'x+O(x^2)).
$$
It is a local diffeomorphism at the boundary. If $f$ covered a target angle twice, one could choose a finite $u$ on each sheet giving the same $H$. The images of the two half-neighborhoods would overlap in the interior, contradicting injectivity of the global isometry. Thus $f$ has degree one; since $H=h+uf'$ the boundary map is onto. This places the metric on precisely the orbit used above. Smoothness of a disk or trivial holonomy without a global assumption was not used as a substitute for completeness.

### Width of the exact Bondi chart

The collar in which one uses an exact Bondi coordinate system need only exist on each compact interval of $u$; a single lower radial bound for all retarded times is too strong. Take $h=0$, $f=\phi+a\sin2\phi$, $0<a<1/2$. At $\phi=\pm\pi/2$ one has $f'=p=1-2a$, $f''=0$, $f'''=8a$. Equation (18) gives
$$
X=up\,e_0+\left(\frac{\rho}{p}+\frac{8a u}{p^2}\right)k(\pm\pi/2).
$$
The two generators cross at $\rho=-8au/p$, unbounded as $u\to-\infty$. The chart fails to be one-to-one there, not the individual affine lines or the fixed-frame boundary problem (1).

### The inverse and the gravitational form

We use the smooth one-copy inverse and the circle identities in [the Hamiltonian reduction, §5](<Einstein action on the vacuum disk.md>). Explicitly the data space is
$$
\mathcal E=\{\sin^2\theta\,a(-\cos\theta):a\in C^\infty([-1,1],\mathbb R)\},\qquad [f]\longleftrightarrow(Q_f,D_f)\in\mathcal E^2 .
$$
The inverse solves a regular linear frame equation on the closed interval, with the only frame freedom a constant target $\mathrm{SL}(2,\mathbb R)$. For positive $\lambda$ apply the inverse to $(q\pm\sqrt\lambda r,d\pm\sqrt\lambda s)$ independently. At zero the real equation recovers $[f]$ and its derivative recovers $[h]$ from $(r,s)$. The initial frame variation is precisely the tangent of the target freedom. Hence the four functions in (16) range **independently over $\mathcal E^4$ for every $\lambda\geq0$**. This also follows by solving the frame equation over $j^2=\lambda$. Near zero the real and $j$ coefficients of analytic operations on the data are smooth in $\lambda$; at the tips the divided difference $(e^{-\mathbf Q}-1)/w^2$ is regular. With an initial frame fixed, ordinary parameter dependence of the linear ODE gives smooth dependence of the inverse, using a continuous angle lift.

For one copy define $B_f(\delta_1 f,\delta_2 f)=\oint X_1(X_2'''+X_2')\,\mathrm dz$ with $X_i=\delta_i f\circ f^{-1}$. Since $\delta\mathcal M=-2 f'^2(X'''+X')\circ f$, changing variables to $z=f(\phi)$ gives
$$
\iota_{V f'} B_f=-\tfrac12\delta\oint V\mathcal M\,\mathrm d\phi,\qquad B_f=2\int_0^\pi\delta D_f\wedge\delta Q_f\,\mathrm d\theta . \tag{20}
$$
The second identity is the splitting of the circle preceding (17) there. Its endpoint primitive vanishes at both ends for all smooth data and hence so does its tangent. The first identity applied to (15) and the metric contraction following (10) now fix the entire symplectic form: the vectors $\mathbf V\mathbf f'$ span the tangent space, since $\mathbf f'$ is invertible. Using the second identity gives
$$\begin{align}
\omega_\lambda&=\frac2{\kappa^2}[j]B_{\mathbf f}
=\boxed{\frac4{\kappa^2}\int_0^\pi(\delta s\wedge\delta q+\delta d\wedge\delta r)\,\mathrm d\theta} . \tag{21}
\end{align}$$
In particular no additional degeneracy appears at $\lambda=0$: compactly supported interior variations already test every smooth component. The flat pairing identifies $T\mathcal P$ with the regular cotangent space with base $(q,d)$ and momenta $4(s,-r)/\kappa^2$, not with a space of arbitrary distributional momenta.

## 5. The physical clock and the reduced action

For a single lift the integrated identity used in (18) of the Hamiltonian reduction reads
$$
\oint(\mathcal M[f]+1)\,\mathrm d\phi=2\int_0^\pi\left[D_f^2+(Q_f')^2+\frac{e^{-2Q_f}-1+2Q_f}{w^2}\right]\mathrm d\theta .
$$
Here and below a prime on an interval field denotes $\partial_\theta$. The discarded endpoint term is proportional to $[Q_f'+Q_f\cot\theta]_0^\pi=0$. In (15) the unit clock displacement has $\mathbf V=j$, so it picks the **real** coefficient of $\mathbf M+1$. In the common chart its charge is
$$\begin{align}
E_\lambda=H[0,1]&=\frac2{\kappa^2}\int_0^\pi\left[d^2+\lambda s^2+q'^2+\lambda r'^2+\frac{e^{-2q}\cosh(2\sqrt\lambda r)-1+2q}{w^2}\right]\mathrm d\theta . \tag{22}
\end{align}$$
At positive $\lambda$ it vanishes only at the vacuum. At zero the minimum is the entire fiber $q=d=0$. Its points need not be gauge equivalent; (21) pairs their variations with those transverse to the fiber. The first curvature correction at fixed data is
$$
\left.\partial_\lambda E_\lambda\right|_{0}=\frac2{\kappa^2}\int_0^\pi\left(s^2+r'^2+\frac{2e^{-2q}r^2}{w^2}\right)\mathrm d\theta .
$$
On the minimum fiber this is independent of the chosen smooth continuation of the data in $\lambda$, since $\delta E_0=0$ there. To evaluate it directly in the metric, set $f_\pm=\phi\pm\sqrt\lambda h$. Equation (15) and periodicity give $\oint(\mathcal M[f]+1)=\oint[1-f'^2+(f''/f')^2]$. Averaging the two chiral values and taking the linear coefficient in $\lambda$ thus yields
$$
\left.\partial_\lambda E_\lambda\right|_{0,\,q=d=0}=\frac{1}{\kappa^2}\oint[(h'')^2-(h')^2]\,\mathrm d\phi .
$$
Its Fourier weights $n^2(n^2-1)$ vanish precisely for the three target translations. Every other supertranslated minimum acquires a positive energy at order $\ell^{-2}$.

Removing the endpoint functional in (19)–(22) of the Hamiltonian reduction gives
$$
S_{\mathrm{red},\lambda}=\int\mathrm du\left[\frac4{\kappa^2}\int_0^\pi(s\dot q+d\dot r)\,\mathrm d\theta-E_\lambda\right]. \tag{23}
$$
The identity is on constrained first-order histories; it is not a substitution into the unconstrained metric Lagrangian. The cut term fixes $q,r$ for endpoint variations. On the interval the spatial boundary term vanishes since $q',r'=O(w)$ and $\delta q,\delta r=O(w^2)$. The equations are
$$\begin{align}
\dot q&=\lambda s, & \dot r&=d,\\
\dot s&=q''+\frac{e^{-2q}\cosh(2\sqrt\lambda r)-1}{w^2}, &
\dot d&=\lambda r''-\sqrt\lambda\,\frac{e^{-2q}\sinh(2\sqrt\lambda r)}{w^2}. \tag{24}
\end{align}$$
They also follow by moving the center in (16): $\partial_u\mathbf Q=j\mathbf D$, $\partial_u\mathbf D=j[\mathbf Q''+(e^{-2\mathbf Q}-1)/w^2]$. Both right-hand sides preserve the endpoint conditions; for example the constant term in $q''$ at an end cancels that in $-2q/w^2$.

For $\lambda>0$ eliminating $s,d$ gives kinetic density $2(\dot q^2/\lambda+\dot r^2)/\kappa^2$, precisely the two AdS strip theories in physical time. This elimination cannot be taken through zero. Instead (23) at zero gives
$$\begin{align}
q(u)&=q_0, & d(u)&=d_0,\\
r(u)&=r_0+u d_0, & s(u)&=s_0+u\left(q_0''+\frac{e^{-2q_0}-1}{w^2}\right). \tag{25}
\end{align}$$
Every solution in the stated class comes from a vacuum image. For positive $\lambda$ this follows from the two one-copy inverses and uniqueness of the smooth strip evolution in §6 of the Hamiltonian reduction. At zero invert the initial data by the tangent frame equation and use $H=h+uf'$ in (17); (25) gives uniqueness directly. At fixed smooth initial data the two evaluations of the frame and the shift of center have smooth even and divided odd parts in $\sqrt\lambda$ on compact $u$ intervals. Thus the solutions as well as the first-order actions have a regular limit. No uniform assertion on times of order $\ell$ is needed.

These fixed data also admit smooth families of **metric representatives** of the kind used after (7). Interpolate the reconstructed lifts by $\mathbf f_\tau=(1-\tau)\mathrm{id}+\tau\mathbf f$ at $u=0$. The generator for left composition is $(\partial_\tau\mathbf f_\tau)\circ\mathbf f_\tau^{-1}$. Its two real coefficients are smooth in $\lambda$ down to zero by the inverse function theorem and the even and divided odd evaluations. Propagate them by (8) and use a fixed radial cutoff to extend the resulting vector into the bulk. Its flow is smooth in $\lambda$ on compact sets, including at $x=0$ in the compactified coordinates. For the background take (13) with $\mathcal M=-1$, $\mathcal N=0$ and use $u+\int_0^\rho(1+\lambda z^2)^{-1}\mathrm dz$ as regular time near the axis. Pulling back by the flow preserves (1) smoothly because the source term in $\mathcal L_\xi(x^{-2}b)$ is smooth and the remaining $C$ is transported as a tensor. There is no need to extend the Bondi radial congruence to the center.

For example, at $c=0$ take $f(\phi)=\phi$ and $h(\phi)=b_2\cos 2\phi$ at zero curvature. Then $q=d=r=0$ for all $u$ and $s=-4b_2\sin^2\theta$. Its charge with $F=0$, $Y=\sin2\phi$ on the initial cut is $-12\pi b_2/\kappa^2$, since $2\mathcal N=-2(h'+h''')$. Continuing the same initial $(q,r,d,s)$, (22) gives exactly $E_\lambda=12\pi\lambda b_2^2/\kappa^2$. Thus a nonzero degree of freedom can be invisible to both readings and all their time derivatives at one center in flat space while remaining measurable on the same cut. The missing datum is the angular derivative of the signed separation, not an extra bulk mode.

## 6. Convergence of orbit data and of representatives

### A converse for the reduced data

Section 5 constructs good representatives from fixed initial data. In the other direction there is no need to assume that a particular choice of lifts $f_\pm$ approaches the diagonal. At a fixed cut on the vacuum orbits, convergence of both aspects $(\mathcal M_\lambda,\mathcal N_\lambda)$ in $C^\infty(S^1)$ is equivalent to convergence of $(q_\lambda,r_\lambda,d_\lambda,s_\lambda)$ in the weighted space $\mathcal E^4$. This concerns the orbit data, not completeness of a limiting metric.

Indeed, over $j^2=\lambda$ solve the linear equation
$$\begin{align}
Z''&=\tfrac14(\mathcal M_\lambda+2j\mathcal N_\lambda) Z, & Z(0)&=(\sqrt2,0)^t, & Z'(0)&=(0,1/\sqrt2)^t . \tag{26}
\end{align}$$
This is the normalized projective lift equation of the Hamiltonian reduction. In the two real components the multiplication matrix of the coefficient before the $1/4$ is $\left(\begin{smallmatrix}\mathcal M&2\lambda\mathcal N\\2\mathcal N&\mathcal M\end{smallmatrix}\right)$. Consequently the normalized solutions and all circle derivatives converge on compact lift intervals. Each positive-$\lambda$ evaluation is antiperiodic and has determinant $\det(Z,Z')=1$, so these identities survive in both coefficients at zero. The limiting real part has nonvanishing norm and projective degree one by convergence from either evaluation. Its dual part is tangent to the normalized lift; explicitly $h=2\det(Z_0,Z_1)/|Z_0|^2$ for $Z=Z_0+jZ_1$ at zero. The differentiated Wronskian gives the radial normalization of this variation.

Now form
$$
q+jr=\log\left[-\frac{\det(Z(c+\theta),Z(c-\theta))}{2\sin\theta}\right],\qquad d+js=\partial_c(q+jr).
$$
At $\pi$ use antiperiodicity. The quotient is even at either end, with value one by the Wronskian; the limiting real quotient is positive on the closed interval. Smooth division by the endpoint zeros and the logarithm are continuous here. Dividing the resulting fields by $w^2$ and passing to $y=-\cos\theta$ gives convergence in $\mathcal E$. Conversely the folded stress identity $\mathbf M_\epsilon=\mathbf W_\epsilon^2+2\mathbf W_\epsilon'+e^{-2\mathbf Q}/w^2$, $\mathbf W_\epsilon=\mathbf Q'+\cot\theta+\epsilon\mathbf D$, recovers both aspects. The singular terms cancel by writing their sum as $-1+(e^{-2\mathbf Q}-1)/w^2$ plus regular terms including $2\cot\theta(\mathbf Q'+\epsilon\mathbf D)$. The two arcs match smoothly by the inverse. The same argument gives smooth parameter dependence for data smooth in $\lambda$. In particular convergence of individual Fourier charges with no control of high derivatives is not the hypothesis of this converse.

### The energy of a supertranslated minimum

The derivative in §5 assumes a continuation smooth in $\lambda$, not merely in $\ell^{-1}$. On the minimum fiber the first curvature coefficient is then intrinsic. Allow instead $f_\pm=\phi+\ell^{-1}(k\pm h)$ with smooth real periodic $k,h$. All such families give the same flat point $[\mathrm{id},h]$. The integrated Schwarzian gives
$$
\lim_{\ell\to\infty}\ell^2E_\lambda=\frac{1}{\kappa^2}\oint[(h'')^2-(h')^2+(k'')^2-(k')^2]\,\mathrm d\phi . \tag{27}
$$
For instance $k=a\cos2\phi$ adds $12\pi a^2/\kappa^2$. This is not a counterexample to differentiability in $\lambda$: the common displacement of the base is in general only $O(\sqrt\lambda)$.

There is a sharp statement under mere convergence in $\mathcal E^4$. If the limit has $q=d=0$, split (22) into $E_0(q_\lambda,d_\lambda)\geq0$ and the remainder. Dividing the latter by $\lambda$ and using $r=O(w^2)$ gives
$$
\liminf_{\ell\to\infty}\ell^2 E_\lambda\ \geq\ \frac{2}{\kappa^2}\int_0^\pi\left[s^2+(r')^2+\frac{2r^2}{w^2}\right]\mathrm d\theta . \tag{28}
$$
Fixed data attain equality. The scaled energy converges to the right hand side precisely when $E_0(q_\lambda,d_\lambda)=o(\lambda)$. Thus the intrinsic quadratic form is the least cost, not a universal coefficient for all converging families.

## 7. Limits of metric representatives

### A proper diffeomorphism can escape to infinity

First omit control of the asymptotic collar and take smooth convergence on interior compact sets only. Let $h=b_2\cos2\phi$ with $b_2\ne0$, let $\chi_0(\rho)$ vanish near the axis and be one for large $\rho$, and take $\psi$ smooth, one below one and zero above two. Pull back the vacuum by the time-one flow of
$$
\xi_\lambda=\chi_0(\rho)\psi(\lambda\rho^2)
\left(h\partial_u+h''\partial_\rho-\frac{h'}{\rho}\partial_\phi\right).
$$
For each positive $\lambda$ this vector vanishes near the boundary; it need not have the form (8) away from that end. It generates a proper transformation with zero reduced data for the resulting vacuum representative. On a fixed interior compact set the flows converge to the flow without $\psi$, since the radial velocity is bounded on the finite flow interval. At zero this is an actual supertranslation at infinity. The limit is complete but has $s=-4b_2\sin^2\theta$ at $c=0$ and $H[\sin2\phi,0]=-12\pi b_2/\kappa^2$ on the initial cut. Thus even completeness does not repair loss of control at infinity. The aspects of the sequence do not converge to those of the limiting metric. Joint smoothness at $(\lambda,x)=(0,0)$ in the fixed frame excludes this example.

### A smooth end does not imply a complete filling

The vacuum-image condition in §3 is essential if one wants to reconstruct the **whole spacetime**, not just its end. Even smooth convergence of the compactified collar on every finite clock interval together with smooth convergence on interior compact sets need not preserve geodesic completeness.

Write the global AdS vacuum as
$$
g_\lambda^{(0)}=-(1+\lambda\rho^2)\mathrm dT^2+\frac{\mathrm d\rho^2}{1+\lambda\rho^2}+\rho^2\mathrm d\phi^2,\qquad T=u+\int_0^\rho\frac{\mathrm dz}{1+\lambda z^2} .
$$
Choose a smooth increasing diffeomorphism $P:\mathbb R\to(0,\infty)$ equal to the identity for $T\geq1$ in fixed units. Such a function is obtained by integrating a positive smooth function equal to one near and above $1$, whose integral from $-\infty$ to $1$ is one. Let $0\leq\chi\leq1$ be smooth, one near zero and zero for argument at least two. With a fixed length $L_*>0$ put
$$
a_\lambda(\rho)=\frac{\chi(\lambda\rho^2)}{1+\lambda L_*^2},\qquad
\Phi_\lambda:(T,\rho,\phi)\mapsto((1-a_\lambda)T+a_\lambda P(T),\rho,\phi).
$$
For each $\lambda>0$ the time derivative is positive, the map is onto, smooth at the axis, and the identity near the entire boundary. It is a proper diffeomorphism connected to the identity. Thus $\Phi_\lambda^*g_\lambda^{(0)}$ gives exactly zero reduced data. On every compact interior set the limit is the pullback of Minkowski by $T\mapsto P(T)$. At the corner $x\to0$, $\lambda\to0$, the integral in $T$ is at least $\tfrac12\min(\rho,1/\sqrt\lambda)$, so for $u$ in any fixed compact set the map is actually the identity near that corner. The collar is jointly smooth there.

Nevertheless the limiting spacetime is isometric only to $T_{\rm target}>0$ in Minkowski. A past-going timelike geodesic reaches the missing end in finite proper time. It has the same boundary aspects as the complete vacuum. The limiting map is not a proper diffeomorphism of the full spacetime because it is not onto. This is a counterexample to taking arbitrary representatives and inferring global completeness from convergence; it does not contradict the construction of good representatives in §5. One must keep the vacuum sector, impose completeness on the limit, or specify a separate rule for taking an extension.

Nor does convergence of the readings require convergence of a bulk spacelike chord on compact interior regions. In the vacuum the equal-clock chord is at $T=u+\pi\ell/2$ and has minimum radius $\ell|\cot\theta|$. Even the diameter is displaced in $T$ in the retarded limit. The finite observables are compared after radial renormalization.

## Appendix. Which local measurements have canonical velocities?

There are two distinct uniqueness questions. Does a local measurement at the ends of one geodesic have its **physical velocity** as its canonical momentum, up to a fixed normalization? Does a **relative** measurement add under successive changes of boundary frame? The second question makes sense even without a timelike boundary. The first has different answers on the Brown–Henneaux and Minkowski vacuum orbits.

Work on the phase spaces of (21)–(25), with distributional identities tested on smooth functions supported inside $(0,\pi)$. The formulas in this appendix use separate numbering.

### The AdS vacuum orbit

Set the radius to one and denote cylinder time by $t$.

Write $w=\sin\theta$ and define the one-copy measurement with center $c$ and half-opening $\theta$ by
$$\begin{align}
Q_f(c,\theta)&=\log\frac{\sin[(f(c+\theta)-f(c-\theta))/2]}{w\sqrt{f'(c+\theta)f'(c-\theta)}},& D_f&=\partial_c Q_f . \tag{A.1}
\end{align}$$
Here $f$ is an increasing circle lift of degree one, modulo target projective transformations. For the two maps in increasing spatial arguments, $Q_\sigma=Q_{f_\sigma}(\sigma t,\theta)=(\mathcal L-\sigma\zeta)/2$. Use the orthonormal variables
$$
X=(\mathcal L,\zeta)^t,\qquad V=\dot X,\qquad \omega=\kappa^{-2}\int_0^\pi\delta V^t\wedge\delta X\,\mathrm d\theta .
$$
The four entries of $(X,V)$ range independently over $\mathcal E=w^2 C^\infty(-\cos\theta)$, where the functions of $-\cos\theta$ are smooth on the closed interval. The field equations and their linearization are
$$\begin{align}
\ddot Q_\sigma&=Q_\sigma''+(e^{-2Q_\sigma}-1)/w^2,\\
\delta\dot V&=-K_X\delta X,\qquad K_X=-\partial_\theta^2\mathbf1+U_X,\\
U_X&=S\operatorname{diag}(2e^{-2Q_+}/w^2,2e^{-2Q_-}/w^2)S^t,\qquad S=\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix} . \tag{A.2}
\end{align}$$
Here and below a prime on an interval field differentiates $\theta$.

**Proposition.** Let $Y$ be two real smooth fields, zero on the vacuum, with no explicit dependence on time. Allow dependence on $\theta$ and any finite number of $\theta$ derivatives of $X,V$ at that $\theta$. If
$$
\{Y_i(\theta),\dot Y_j(\theta')\}=\kappa^2\delta_{ij}\delta(\theta-\theta'), \tag{A.3}
$$
then $Y=O(\theta)X$ for a state-independent orthogonal matrix. Conversely every such matrix preserving the data domain gives canonical pairs. Requiring $Y_1$ even and $Y_2$ odd under reflection about the center leaves only two constant signs. Matching the linear measurements fixes both. Equivalently, in the normalized chiral basis, requiring each new component to involve just its own chirality leaves only the signs, up to relabeling.

**Proof.** Write $\delta Y=A\delta X+B\delta V$ with matrix differential operators in $\theta$. The derivative along solutions of the coefficients is denoted by a dot. Then
$$\begin{align}
\delta\dot Y&=(\dot A-BK_X)\delta X+(A+\dot B)\delta V,\\
\kappa^{-2}\{Y,\dot Y\}&=AA^*+BK_XB^*+A\dot B^*-B\dot A^* . \tag{A.4}
\end{align}$$
The second line is an identity of operators on tests, with formal adjoint $*$. The dotted coefficients may involve higher derivatives of the background but not of the test. Put $m=\max(\operatorname{ord}A,1+\operatorname{ord}B)$, counting an absent operator as order $-\infty$. If $m>0$, the last two terms have order at most $2m-1$. At a nonzero frequency $k$ the order $2m$ symbol is
$$
a_m(k)a_m(k)^\dagger+k^2 b_{m-1}(k)b_{m-1}(k)^\dagger , \tag{A.5}
$$
where missing coefficients are zero. Its trace is a sum of squares. It must vanish by (A.3), contradicting a nonzero leading coefficient. One may apply this argument starting with the maximal allowed orders and descending, since all interior finite jets can be varied independently by compactly supported data. Thus $B=0$ and $A$ acts by multiplication.

Now $Y=F(\theta,X)$, with $F_X F_X^t=\mathbf1$. At each $\theta$ differentiate $\partial_iF\cdot\partial_jF=\delta_{ij}$ in the two field coordinates. Taking the cyclic combinations gives $\partial_i\partial_jF\cdot\partial_k F=0$ for all $i,j,k$. Hence $F$ is affine, and its constant term vanishes in the vacuum. Orthogonal multiplication preserves the full two-form. Reflection interchanges the chiral copies, so it acts on $X$ by $\operatorname{diag}(1,-1)$. Commutation with this matrix and continuity give the signs. $\square$

Without reflection or chirality there really are rotations, for example through the angle $\cos\theta$. Forbidding first spatial derivative couplings in the transformed wave equations would eliminate $O'(\theta)$ but not a constant rotation. If momenta need not be velocities, even an invertible nonlinear point transformation with its cotangent lift is possible.

### Why locality at the two ends suffices

The proposition includes smooth invariants of arbitrary finite jets of $f_\sigma$ at the **same two endpoints**, under the two target projective groups. To see this for one chirality take the normalized lift $Z=\sqrt{2/f'}(\cos(f/2),\sin(f/2))^t$ and $M=(Z(c+\theta),-Z(c-\theta))$. The endpoint Wronskians give
$$\begin{align}
\det M&=2we^Q,\\
2M'&=M\begin{pmatrix}Q'+\cot\theta+D&e^{-Q}/w\\ e^{-Q}/w&Q'+\cot\theta-D\end{pmatrix} . \tag{A.6}
\end{align}$$
Repeated differentiation expresses every endpoint vector jet as $M$ times coefficients in finite jets of $Q,D$. At fixed determinant any two such frames differ by a left $SL(2,\mathbb R)$ transformation. The lifted vectors determine the map jets locally; simultaneous lift signs do not enter a projective invariant. Since $D=\sigma\dot Q_\sigma$, no integration is needed to apply (A.4). This does not include a change of the endpoint pair, an arbitrary special choice of target frame, or a functional using other arcs of the circle.

### Additive relative measurements

For a boundary change $F$ and an ordered pair $p=(a,b)$ impose
$$
C(F\circ G;p)=C(F;Gp)+C(G;p),\qquad C(P;p)=0\quad\text{for projective }P. \tag{A.7}
$$
This is an extra measurement law. It holds for the logarithm of a ratio of the same two-point kernel in successive frames. It is not a consequence of diffeomorphism invariance. The pair must be allowed to move in (A.7), even if a single fixed-center family suffices for reconstruction.

In local projective coordinates put
$$
\mathcal Q(F;a,b)=\frac12\log\frac{(F(a)-F(b))^2}{(a-b)^2 F'(a)F'(b)} . \tag{A.8}
$$
Use a branch continuous at the identity. The real circle version, in the chart $x=\tan(\phi/2)$, is (A.1). The chain rule proves (A.7). Consider the following two classes of maps:

* two independent real projective lines with independent orientation-preserving changes (AdS);
* the line over $\mathbb D=\mathbb R[\epsilon]/(\epsilon^2)$, with $F(\phi+\epsilon u)=f(\phi)+\epsilon(h(\phi)+u f'(\phi))$ in angular coordinates (flat).

For dual numbers require distinct base points. The groups are the product of two real projective groups and the tangent group of the real projective group respectively.

**Proposition.** For smooth finite endpoint jet functions satisfying (A.7), the real scalar measurements are precisely the real linear combinations of the two real components of (A.8). Two independent such readings are unique up to a constant $GL(2,\mathbb R)$ change of basis.

**Proof.** Use projective transformations of source and target to move the ordered pairs to $(0,\infty)$. By (A.7) this preserves the value provided the input pair is moved with its source. The restriction to the stabilizer of $(0,\infty)$ is now a smooth additive character. In coordinates $x,1/x$ its jet group is a product of the two groups of jets fixing zero: germs at distinct points can be varied independently. For real circle diffeomorphisms the prescribed positive local germs can be joined by monotone arcs; for the tangent part one interpolates smooth functions.

At a single endpoint conjugating $g(x)=x+O(x^2)$ to $s^{-1}g(sx)$ sends its finite jet to the identity as $s\to0^+$. Conjugation does not change a character, so all higher jets with unit derivative drop out. The character therefore factors through the two invertible derivatives $d_1,d_2$. Locally it is linear in their logarithms. The residual projective dilation has derivatives $(d,d^{-1})$, so the two linear functionals agree. In these coordinates (A.8) is $-\tfrac12(\log d_1+\log d_2)$ using reciprocal coordinates at infinity. For a dual derivative $d=d_0+\epsilon d_1$ its logarithm is $\log d_0+\epsilon d_1/d_0$. Moving back proves the claim. $\square$

The character condition alone does not choose a symplectic normalization. On the Minkowski orbit the two components of (A.8) on an equal-clock cut are $q,r$. For comparison, in the notation of [Merbis and Riegler, (5.21)](https://arxiv.org/pdf/1912.08207v3#page=28) the logarithm of the vacuum bilocal divided by its Minkowski value is $-2\Delta q-2\xi r$ at equal Bondi times.

### The flat velocity bracket

In physical time $u$, at finite radius $\partial_u q=\ell^{-2}s$, $\partial_u r=d$. Thus the velocity bracket in the $(q,r)$ basis is $\kappa^2\operatorname{diag}(\ell^{-2},1)/4$ times the delta function. The symplectic form itself in (21) is independent of $\ell$.

Suppose two real time-independent prescriptions $Y$ use finite jets of $(q,d,s,r)$ and require a nonsingular constant matrix times $\delta(\theta-\theta')$ for $\{Y,\partial_u Y\}$ at zero curvature. At the stationary vacuum write
$$
\delta Y=A\delta q+B\delta d+C\delta s+D\delta r,\qquad K_0=-\partial_\theta^2+2/w^2 .
$$
Here $A,B,C,D$ are two-component columns of differential operators. From (25), $\delta(\partial_u Y)=-C K_0\delta q+D\delta d$. Hence by (21),
$$
\left.\frac4{\kappa^2}\{Y,\partial_u Y\}\right|_{\rm vac}=C K_0 C^*+D D^* . \tag{A.9}
$$
The sum of squares of the leading symbols as in (A.5) forces $C=0$ and $D$ of order at most zero. The right hand side then has rank at most one. This excludes any such local pair regular at the vacuum. The dual version of (A.6) includes finite endpoint jet invariants in this class. A nonlocal spectral square root or an explicitly moving measuring frame is outside the statement.
