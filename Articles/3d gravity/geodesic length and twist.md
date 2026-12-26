# Geodesic Length and Twist on the Global AdS$_3$ Vacuum Orbit

Consider the spacelike geodesic from $(t,-\theta)$ to $(t,\theta)$ for each $0<\theta<\pi$. Denote its vacuum-subtracted length by $\mathcal L$ and its signed twist by $\zeta$. A dot moves both endpoints forward in cylinder time at fixed $\theta$.

On the smooth Brown–Henneaux orbit of global AdS$_3$, a single time cut gives the canonical pairs

$$\begin{align}
\left(\mathcal L,\frac{\dot{\mathcal L}}{\kappa^2}\right),\qquad \left(\zeta,\frac{\dot\zeta}{\kappa^2}\right),\qquad \kappa^2=16\pi G .
\end{align}$$

Each of $\mathcal L,\dot{\mathcal L},\zeta,\dot\zeta$ can independently be chosen to be $\sin^2\theta\,a(-\cos\theta)$ with $a\in C^\infty([-1,1],\mathbb R)$. We first reconstruct the metric modulo proper diffeomorphisms from these four functions. We then evaluate the gravitational symplectic form and the charge of $\partial_t$ on them. Finally we check the converse for the equations of the reduced action.

## The Vacuum Orbit

Use the unit AdS radius, the fixed boundary metric $-\mathrm dt^2+\mathrm d\phi^2$, and the metric action and integrated potential of [the Noether charge calculation](<../Quantization in AdS/linearized gravity/reconsider the Noether charge.md>),

$$\begin{align}
S_R&=\frac{1}{\kappa^2}\int_{M_R}\mathrm d^3x\sqrt{-g}\,(R[g]+2) +\frac{2}{\kappa^2}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\,(K^\Gamma-1),\\
\Theta_R&=\int_{\Sigma_R}\Theta_{\rm EH}-\int_{\partial\Sigma_R}C_\Gamma,\qquad \omega=\lim_{R\to\infty}\delta\Theta_R,\qquad X_\xi\cdot\omega=-\delta H_\xi .
\end{align}$$

Here $R$ denotes the radial cutoff. We use the off-shell symmetry identity and the vacuum subtraction of that calculation. The cap and joint terms of an equivalent choice of potential contribute an exact field-space variation on each cut.

In [the all-order calculation](<../Quantization in AdS/linearized gravity/all order perturbation result.md>) we wrote $g[a]=e^{\kappa\mathcal L_{\zeta[a]}}g^{(0)}$ near the vacuum. Here we allow any smooth finite Brown–Henneaux image $g=\Phi^*g^{(0)}$ on the universal cover, with a regular disk and no inner boundary. We use $\zeta$ below for the twist. There is no need to represent $\Phi$ by a single exponential.

After quotienting the proper diffeomorphisms, specify $\Phi$ by its two boundary maps. We use increasing spatial arguments for both maps,

$$\begin{align}
x_R=t+\phi&\longmapsto f_+(x_R),& x_L=t-\phi&\longmapsto -f_-(-x_L),\\
f_\sigma(z+2\pi)&=f_\sigma(z)+2\pi,& f_\sigma'(z)&>0 .
\end{align}$$

Postcomposing either map with a target projective transformation leaves the vacuum metric unchanged up to proper gauge. This identifies the sector under consideration with two copies of the smooth vacuum orbit. We will use this identification as input. The argument does not classify other holonomy sectors.

## Measuring a Geodesic

At the equal-radius cutoff define

$$\begin{align}
w=\sin\theta,\qquad \mathcal L(t,\theta)=\lim_{R\to\infty} \left[\operatorname{length}_R(t,\theta)-2\log(2Rw)\right].
\end{align}$$

Use the boundary clock at each end to fix the future timelike normal. Parallel transport the first frame along the oriented geodesic and compare it with the second frame. We take the spatial normal to approach the direction of increasing $\phi$ at the first end and decreasing $\phi$ at the second. The rapidity of the transported first clock relative to the second in this frame is $\zeta$.

The geodesic in $g$ is carried by $\Phi$ to one in global AdS. In a projective patch of the target take null coordinates $U,V$ increasing with $x_L,x_R$, respectively, and the bulk metric $(\mathrm dZ^2-\mathrm dU\,\mathrm dV)/Z^2$. Choose the projective poles outside the two boundary spans. Write

$$\begin{align}
A=U_1-U_2>0,\qquad B=V_2-V_1>0,\qquad Z_i=\frac{\sqrt{U'_i V'_i}}{R}+o(R^{-1}),
\end{align}$$

where the primes are derivatives with respect to the corresponding physical null coordinates. The cutoff relation follows by matching the leading cylinder metric. The boost $(U,V)\mapsto(e^\lambda U,e^{-\lambda}V)$ with $2\lambda=\log(B/A)$ brings the endpoints to equal target time. The resulting semicircle has diameter $\sqrt{AB}$, so its length is $\log(AB/(Z_1 Z_2))+o(1)$.

In the boosted coordinates the inherited clock has normalized null components $(e^{\eta_i},e^{-\eta_i})$ with $\eta_i=\lambda+\frac12\log(U'_i/V'_i)$. Its spatial component is $-\sinh\eta_i$. The time normal and the oriented spatial normal of the semicircle are parallel along it. Because the spatial normal points in opposite coordinate directions at the ends, the two clocks have rapidities $-\eta_1,+\eta_2$ in this parallel frame. Hence

$$\begin{align}
A^U&=\log\frac{A}{\sqrt{U'_1 U'_2}},& A^V&=\log\frac{B}{\sqrt{V'_1 V'_2}},\\
\operatorname{length}_R&=2\log R+A^U+A^V+o(1),& \zeta&=-\eta_1-\eta_2=A^U-A^V .
\end{align}$$

This fixes the sign used in [Wang and Wu, Eqs. (4.47)–(4.48) and (4.61)](https://arxiv.org/html/2312.10751v2#S4.SS2). Each ratio is invariant under projective changes of patch. Taking the tangent of half the target angle and using the sine subtraction formula gives $A^U=\log(2w)+Q_-$ and $A^V=\log(2w)+Q_+$, where

$$\begin{align}
u&=\sigma t+\theta,\qquad v=\sigma t-\theta,\qquad \sigma=\pm1,\\
Q_\sigma(t,\theta) &=\log\frac{\sin\big((f_\sigma(u)-f_\sigma(v))/2\big)} {w\sqrt{f_\sigma'(u) f_\sigma'(v)}} . \tag{1}
\end{align}$$

The chosen lift gives $0<f_\sigma(u)-f_\sigma(v)<2\pi$. Thus

$$\begin{align}
\boxed{\mathcal L=Q_++Q_-,\qquad \zeta=Q_--Q_+.} \tag{2}
\end{align}$$

The length gives the sum of the contributions from the two null directions. The comparison of clocks supplies their difference. To see what the velocities measure, move the center of the pair from $0$ to $\phi_0$. Both $u$ and $v$ increase by $\phi_0$. Consequently $\partial_t Q_\sigma=\sigma\partial_{\phi_0}Q_\sigma$ and

$$\begin{align}
\dot{\mathcal L}=-\partial_{\phi_0}\zeta,\qquad \dot\zeta=-\partial_{\phi_0}\mathcal L . \tag{3}
\end{align}$$

In particular a time derivative supplies the variation transverse to the family of fixed-center pairs. The following inverse only uses individual geodesics and their endpoint variations. Whether their union is a Cauchy surface will play no role.

## Reconstructing the Solution from a Single Cut

Fix one chirality, absorb the value of $\tau=\sigma t$ on the cut into the origin of $f$, and put

$$\begin{align}
Q=\frac{\mathcal L-\sigma\zeta}{2},\qquad D=\partial_\tau Q=\frac{\sigma\dot{\mathcal L}-\dot\zeta}{2},\qquad y=-\cos\theta .
\end{align}$$

In (1) the ratio of the sine of the half-difference to $\sin\theta$ is smooth and even at $\theta=0$ by the smooth divided difference of $f$. At $\theta=\pi$ use $f(z+2\pi)=f(z)+2\pi$ and the complementary arc. At either end the ratio tends to the common endpoint derivative, which cancels the denominator $\sqrt{f'(u)f'(v)}$. Thus $Q$ and $\partial_\tau Q$ vanish to second order and are even in the distance to each end. Equivalently,

$$\begin{align}
Q=(1-y^2)q(y),\qquad D=(1-y^2)p(y),\qquad q,p\in C^\infty([-1,1],\mathbb R). \tag{4}
\end{align}$$

We now start with arbitrary $q,p$ in (4) and reconstruct $f$. The point of the calculation is to check whether closing the two semicircles places a further condition on these data.

### The Two Endpoint Vectors

For a circle map the normalized projective vector

$$\begin{align}
Z_f(\phi)=\sqrt{\frac2{f'(\phi)}}
\begin{pmatrix}\cos(f(\phi)/2)\\
\sin(f(\phi)/2)\end{pmatrix}
\end{align}$$

obeys $\det(Z_f,Z_f')=1$. Set $U=Z_f(\theta)$ and $V=-Z_f(-\theta)$ on the chosen cut. Then

$$\begin{align}
\det(U,U_\theta)=1,\qquad \det(V,V_\theta)=-1,\qquad \det(U,V)=2w e^Q .
\end{align}$$

Varying $\theta$ differentiates both factors of the determinant. Varying $\tau$ differentiates the second one with the opposite sign. Therefore

$$\begin{align}
\frac{\det(U_\theta,V)+\det(U,V_\theta)}{\det(U,V)}&=Q_\theta+\cot\theta,\\
\frac{\det(U_\theta,V)-\det(U,V_\theta)}{\det(U,V)}&=D .
\end{align}$$

The two Wronskians fix the other two coefficients in the expansion of the derivatives in the basis $U,V$. This gives

$$\begin{align}
2U_\theta&=(Q_\theta+\cot\theta+D)U+\frac{e^{-Q}}{w}V,\\
2V_\theta&=\frac{e^{-Q}}{w}U+(Q_\theta+\cot\theta-D)V .
\end{align}$$

### A Regular Equation on the Closed Interval

Factor out the zeros of the sum and the difference at the corresponding ends,

$$\begin{align}
U+V&=2\sqrt2\,e^{Q/2}\sin(\theta/2)\,\alpha(y),\\
U-V&=2\sqrt2\,e^{Q/2}\cos(\theta/2)\,\beta(y).
\end{align}$$

Using $\partial_\theta=w\partial_y$, $\cot(\theta/2)=(1-y)/w$ and $\tan(\theta/2)=(1+y)/w$ gives

$$\begin{align}
2\partial_y\alpha&=d\alpha+(1-y)p\beta,\qquad 2\partial_y\beta=(1+y)p\alpha-d\beta, \tag{5}\\
d&=\frac{e^{-Q}-1}{1-y^2}=-q\int_0^1 e^{-\lambda Q}\,\mathrm d\lambda .
\end{align}$$

This is a smooth linear equation on $[-1,1]$. Choose $\det(\beta,\alpha)=1$ at any one point. The trace in (5) is zero, so this determinant is preserved. Different initial frames differ by a constant $SL(2,\mathbb R)$ acting on the target.

Define a single vector on the whole circle lift by

$$\begin{align}
Z(\phi)&=\sqrt2\,e^{Q(y)/2} \left[\cos(\phi/2)\beta(y)+\sin(\phi/2)\alpha(y)\right], \qquad y=-\cos\phi. \tag{6}
\end{align}$$

It is smooth across both ends and satisfies $Z(\phi+2\pi)=-Z(\phi)$. The half-angle derivatives contribute $e^Q$ to $\det(Z,Z')$. The $p$ terms from (5) cancel since $(1+y)\cos^2(\phi/2)=(1-y)\sin^2(\phi/2)$. The remaining terms give

$$\begin{align}
\det(Z,Z')=e^Q[1+(1-y^2)d]=1,\qquad f=2\arg Z,\qquad f'=\frac{2}{|Z|^2}>0 .
\end{align}$$

Antiperiodicity alone would allow higher odd winding. Scale $(q,p)$ to $(0,0)$ continuously with the initial frame fixed. The determinant stays one, so the degree of $[Z]\colon S^1\to\mathbb{RP}^1$ cannot change. At zero data (6) is a constant oriented linear image of the vacuum lift, of degree one.

At $\phi=\pm\theta$ the sum and difference reproduce $U,V$ and $\det(U,V)=2w e^Q$. Substituting (5) back into their derivatives gives $\det(U_\theta,V)-\det(U,V_\theta)=2w e^Q D$. Both initial readings have therefore been recovered. The arbitrary frame is exactly the target isometry freedom. Smooth dependence follows from the linear initial value problem on a compact interval.

Doing this for each sign gives the two boundary maps and hence $[\Phi^*g^{(0)}]$. In particular (4) is sufficient. Neither an integral constraint nor a separate monodromy test relates the four real functions on the interval.

## The Gravitational Symplectic Form

The reconstruction used no symplectic structure. We now compute the form on these initial data using the vacuum pairing in [Exact Symplectic Form](<../Quantization in AdS/linearized gravity/all order perturbation result.md#Exact Symplectic Form>),

$$\begin{align}
B(\xi_m,\xi_n)&=iD_m\delta_{m+n,0},\qquad D_m=2\pi m(m^2-1),\\
B(X_1,X_2)&=\oint \mathrm dz\,X_1(\partial_z^3+\partial_z)X_2 .
\end{align}$$

The second line follows by setting $X_i=e^{im_i z}$. Transporting $\delta g$ by $(\Phi^*)^{-1}$ gives the Lie derivative of the vacuum with boundary vector $X=\delta f\circ f^{-1}$ in the increasing argument. There is no symplectic flux through the fixed cylinder. Reversing the argument of $x_L$ changes the sign of the odd differential operator. Hence in one copy

$$\begin{align}
\omega_\sigma(\delta_1,\delta_2)&=\frac{\sigma}{\kappa^2} B(X_1,X_2),\\
\omega_\sigma&=\frac{\sigma}{2\kappa^2}\oint\mathrm dz \left[\frac{\delta f''\wedge\delta f'}{f'^2}-\delta f'\wedge\delta f\right]. \tag{7}
\end{align}$$

In the first line integrate the third derivative by parts once and antisymmetrize on the full circle. Then change the integration variable to the argument of $f$, using $(\partial X)\circ f=\delta f'/f'$. Terms at the cut of the circle cancel by periodicity.

To split (7) at the two ends of the geodesic family, write

$$\begin{align}
a&=\delta f(u),& b&=\delta f(v),& l&=\delta\log f'(u),& r&=\delta\log f'(v),& k&=\cot\frac{f(u)-f(v)}2 .
\end{align}$$

Here primes on $l,r$ denote their own argument derivatives. By (1),

$$\begin{align}
2\delta Q&=k(a-b)-l-r,\\
2\delta D&=k(f'(u)l-f'(v)r) -\frac12(1+k^2)(f'(u)-f'(v))(a-b)-l'-r'.
\end{align}$$

Use $\partial_\theta a=f'(u)l$, $\partial_\theta b=-f'(v)r$ and $\partial_\theta k=-(1+k^2)(f'(u)+f'(v))/2$. Taking the wedge product gives

$$\begin{align}
4\delta D\wedge\delta Q &=l'\wedge l-f'(u)l\wedge a+r'\wedge r-f'(v)r\wedge b +\partial_\theta\mathcal B,\\
\mathcal B&=l\wedge r-k(l-r)\wedge(a-b)+a\wedge b .
\end{align}$$

At each end $a-b,l-r=O(w)$ and $k=O(w^{-1})$. At $\pi$ we used the periodicity of the variations across a $2\pi$ difference of arguments. Thus $\mathcal B$ vanishes at each end. The two densities in the first line integrate over the whole circle once. Since $D=\sigma\dot Q$, the signs in the two copies now agree,

$$\begin{align}
\omega&=\frac{2}{\kappa^2}\sum_{\sigma=\pm1} \int_0^\pi\mathrm d\theta\,\delta\dot Q_\sigma\wedge\delta Q_\sigma\\
&=\boxed{\frac{1}{\kappa^2}\int_0^\pi\mathrm d\theta\, \left(\delta\dot{\mathcal L}\wedge\delta\mathcal L+ \delta\dot\zeta\wedge\delta\zeta\right)} . \tag{8}
\end{align}$$

For smooth tests compactly supported in $(0,\pi)$ the corresponding translations preserve (4). In particular $\{\mathcal L(\theta),\dot{\mathcal L}(\theta')\}=\{\zeta(\theta),\dot\zeta(\theta')\}=\kappa^2\delta(\theta-\theta')$ and the mixed brackets vanish in this sense. Values of the asymptotic coefficients at an end require a separate test of Hamiltonian differentiability.

## Time Evolution and the Noether Charge

There are two calculations of the dynamics. First move the geodesic endpoints in the vacuum metric. Then compute the Hamiltonian from the gravitational charges and compare the two vector fields.

Write $W=\log(w e^Q)$. Only the sine of the half-difference in (1) contributes to its mixed derivative,

$$\begin{align}
4\partial_u\partial_v W &=\frac{f'(u)f'(v)}{\sin^2((f(u)-f(v))/2)}=e^{-2W},\\
\ddot Q-Q_{\theta\theta}&=\frac{e^{-2Q}-1}{w^2}. \tag{9}
\end{align}$$

For the second calculation let $T$ be the vacuum-subtracted coefficient of the chiral metric component at order $r^0$ in Fefferman–Graham gauge. Its vacuum value before subtraction is $-1/4$. The infinitesimal change of the unsubtracted coefficient $b$ is $h b'+2h'b-h'''/2$. Integrating by the Schwarzian chain rule gives

$$\begin{align}
T(z)&=\frac14(1-f'(z)^2)-\frac12\{f,z\}_{\rm Sch},& \{f,z\}_{\rm Sch}&=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2 .
\end{align}$$

The [metric Noether charge](<../Quantization in AdS/linearized gravity/reconsider the Noether charge.md>) gives the density $2T/\kappa^2$. Indeed, on the wall $\gamma_{ab}=R^2\eta_{ab}+g_{(2)ab}+o(1)$, $\operatorname{tr}_\eta g_{(2)}=0$ and $K^\Gamma_{ab}=R^2\eta_{ab}+o(1)$. The finite part of $-K^\Gamma_{ab}+(K^\Gamma-1)\gamma_{ab}$ is $g_{(2)ab}$.

To express the charge entirely in the new data, differentiate the normalized lift twice. One finds $Z_f''=(T-1/4)Z_f$. Since $w e^Q=-\det(Z_f(u),Z_f(v))/2$,

$$\begin{align}
T(u)&=\frac{\partial_u^2(w e^Q)}{w e^Q}+\frac14,& T(v)&=\frac{\partial_v^2(w e^Q)}{w e^Q}+\frac14 .
\end{align}$$

Put $z_\epsilon=\sigma t+\epsilon\theta$, with $\epsilon=\pm1$ labeling the two endpoints independently of $\sigma$. In the next formulas a prime denotes $\partial_\theta$ on the interval. Using (9) to evaluate the second derivatives on the gravitational solution gives

$$\begin{align}
W_\epsilon&=Q'+\cot\theta+\epsilon D,\qquad F=\frac{e^{-2Q}}{w^2},\\
4T_\epsilon&=W_\epsilon^2+2W_\epsilon'+F+1,\qquad T_\epsilon=T(z_\epsilon). \tag{10}
\end{align}$$

In particular the poles cancel on each arc. At either end $T_\epsilon\to\frac32\lim Q/w^2$. The two arcs join to a single smooth function by the reconstruction. For a smooth periodic $h$ in the increasing argument define

$$\begin{align}
H_\sigma[h]&=\frac{2}{\kappa^2}\int_0^\pi\mathrm d\theta\sum_{\epsilon=\pm1} h(z_\epsilon)T_\epsilon,\\
H_n&=H_-[e^{-inz}],& \bar H_n&=H_+[e^{inz}] .
\end{align}$$

For $h=1$, add the two expressions in (10) and integrate the derivative terms after the vacuum subtraction,

$$\begin{align}
H_\sigma[1]&=\frac1{\kappa^2}\int_0^\pi\mathrm d\theta \left[\dot Q^2+Q'^2+\frac{e^{-2Q}-1+2Q}{\sin^2\theta}\right] +\frac{2}{\kappa^2}[Q'+Q\cot\theta]_0^\pi . \tag{11}
\end{align}$$

The last term vanishes by (4). For $H_{\partial_t}=H_0+\bar H_0$, (8) and $X_H\cdot\omega=-\delta H$ give $X_H Q=\dot Q$ and $X_H\dot Q=Q''+(e^{-2Q}-1)/w^2$, in agreement with (9). The vacuum has zero energy and minimizes (11) since $e^{-2Q}-1+2Q\geqslant0$.

## Reduced Action and the Converse

Using $2\dot Q_\sigma/\kappa^2$ as the momentum and (11) as the Hamiltonian of one copy, the Legendre transform gives

$$\begin{align}
S_{\rm red} &=\frac1{\kappa^2}\sum_{\sigma=\pm1}\int\mathrm dt\int_0^\pi\mathrm d\theta \left[\dot Q_\sigma^2-(\partial_\theta Q_\sigma)^2- \frac{e^{-2Q_\sigma}-1+2Q_\sigma}{\sin^2\theta}\right]\\
&=\frac1{2\kappa^2}\int\mathrm dt\int_0^\pi\mathrm d\theta\, \left[\dot{\mathcal L}^2+\dot\zeta^2-(\partial_\theta\mathcal L)^2 -(\partial_\theta\zeta)^2 -\frac{4(e^{-\mathcal L}\cosh\zeta-1+\mathcal L)}{\sin^2\theta}\right]. \tag{12}
\end{align}$$

The spatial boundary variation is proportional to $[Q_\theta\delta Q]_0^\pi=0$. In one copy the field $\varphi=-Q-\log(2\mu\sin\theta)$, $\mu>0$, obeys $\varphi_{\tau\tau}-\varphi_{\theta\theta}+4\mu^2 e^{2\varphi}=0$ with $e^{-\varphi}$ vanishing at both ends. The identification of this Dirichlet Liouville solution space with a single vacuum orbit and its symplectic form is given in [Dorn and Jorjadze, §2.1 and Appendix A.1](https://arxiv.org/pdf/hep-th/0610197#page=4). Here the two copies are fixed by the length and the comparison of clocks in (2).

We have shown that measurements on a vacuum image solve (12). To exclude additional smooth solutions, take arbitrary initial data in (4) for the two copies. Reconstruct $f_\sigma$ by (5)–(6). Formula (1) gives a solution for all $t$, smooth at the two ends in the weighted sense of (4) and periodic with period $2\pi$.

Let $Q_1,Q_2$ be two solutions of (9) in this class with the same initial data. Their difference $h=Q_1-Q_2$ satisfies

$$\begin{align}
h_{tt}-h_{\theta\theta}+\frac{2h}{w^2}&=V h,& V&=\frac2{w^2}\left[1-\int_0^1 e^{-2(Q_2+s h)}\,\mathrm ds\right].
\end{align}$$

The function $V$ is bounded on every compact time interval. The flux $[h_t h_\theta]_0^\pi$ vanishes. Hence

$$\begin{align}
E_h&=\frac12\int_0^\pi\mathrm d\theta\left(h_t^2+h_\theta^2+2h^2/w^2\right),& \dot E_h&=\int_0^\pi\mathrm d\theta\,Vh h_t,\qquad |\dot E_h|\leqslant \|V\|_\infty E_h .
\end{align}$$

Since $E_h$ vanishes initially, the two solutions coincide. Thus (12) on this smooth domain has exactly the solutions of the two vacuum orbits, the gravitational symplectic form (8), and the physical Hamiltonian (11). This equivalence uses the fixed boundary clock. Pointwise Dirichlet conditions alone would specify a different initial-data problem.

## Checks in the Original Gravitational Variables

### Poisson Brackets of the Charges

For $h_\epsilon=h(z_\epsilon)$ write $A_\epsilon=h_\epsilon W_\epsilon-h_\epsilon'$. Varying (10) gives

$$\begin{align}
\kappa^2\delta H_\sigma[h] &=\left[\sum_\epsilon\left\{h_\epsilon(\delta Q'+\epsilon\delta D) +A_\epsilon\delta Q\right\}\right]_0^\pi\\
&\quad+\int_0^\pi\mathrm d\theta\sum_\epsilon \left[\epsilon A_\epsilon\delta D-(A_\epsilon'+h_\epsilon F)\delta Q\right].
\end{align}$$

Since $\delta Q'=O(w)$, $\delta Q,\delta D=O(w^2)$ and $A_\epsilon=O(w^{-1})$, the endpoint variation vanishes. Equation (8) then yields

$$\begin{align}
X_h Q&=\frac{\sigma}{2}(A_+-A_-),& X_h D&=\frac{\sigma}{2}\left[A_+'+A_-'+(h_++h_-)F\right].
\end{align}$$

Varying (1) by $\delta_h f=\sigma h f'$ gives the same $X_h Q$. Its $\tau$ derivative gives $X_hD$, so these vectors preserve (4) for smooth circle tests. Using $F'=-2(Q'+\cot\theta)F$ gives

$$\begin{align}
X_h W_\epsilon&=\sigma\left[A_\epsilon'+\frac{\epsilon}{2}(h_++h_-)F\right],& X_h F&=-\sigma F(A_+-A_-),\\
X_h T_\epsilon&=\sigma\epsilon \left[h_\epsilon T_\epsilon'+2h_\epsilon'T_\epsilon-\frac12(h_\epsilon'''+h_\epsilon')\right].
\end{align}$$

The opposite endpoint cancels in the last line. On integrating against a second test $k$, the cut term is proportional to $[\sum_\epsilon\epsilon k_\epsilon h_\epsilon T_\epsilon]_0^\pi=0$. Thus

$$\begin{align}
\{H_\sigma[k],H_\sigma[h]\} &=\sigma H_\sigma[k\partial_z h-h\partial_z k] -\frac{\sigma}{\kappa^2}\oint\mathrm dz\, k(\partial_z^3+\partial_z)h,\\
\{H_m,H_n\}&=-i(m-n)H_{m+n} -i\frac{c}{12}m(m^2-1)\delta_{m+n,0},\qquad c=\frac{24\pi}{\kappa^2}.
\end{align}$$

The barred modes have the same bracket and $\{H_m,\bar H_n\}=0$.

### Normalized Linearized Modes

For the mode of frequency $N\geqslant2$ in [the all-order calculation](<../Quantization in AdS/linearized gravity/all order perturbation result.md>), let $q_N=-(-i)^{N-1}/\sqrt{D_N}$, $D_N=2\pi N(N^2-1)$. The complex perturbation of the increasing map is $\delta f_\sigma(z)=\kappa\sigma q_N e^{-i\sigma N z}$, corresponding to $\kappa q_N\xi_{-N}$ for $\sigma=-1$ and $\kappa q_N\bar\xi_{-N}$ for $\sigma=+1$. Varying (1) at the identity gives

$$\begin{align}
\delta Q_\sigma &=\frac12\left[\cot\theta(\delta f_\sigma(u)-\delta f_\sigma(v)) -\delta f_\sigma'(u)-\delta f_\sigma'(v)\right]\\
&=-i\kappa q_N e^{-iNt} M_N(\theta),\qquad M_N(\theta)=\cot\theta\sin(N\theta)-N\cos(N\theta).
\end{align}$$

With $A=-\partial_\theta+\cot\theta$, $M_N=A\sin(N\theta)$. Integration by parts has zero boundary term and gives

$$\begin{align}
A^\dagger A&=-\partial_\theta^2-1,& AA^\dagger&=-\partial_\theta^2+2\csc^2\theta-1,\\
(-\partial_\theta^2+2\csc^2\theta)M_N&=N^2 M_N,& \int_0^\pi M_N M_M\,\mathrm d\theta&=\frac{\pi}{2}(N^2-1)\delta_{NM}.
\end{align}$$

The three global variations $N=0,\pm1$ vanish in the measured field. For a mode with its complex conjugate included, the coefficient of $i\,\delta a^\dagger\wedge\delta a$ in (8) is

$$\begin{align}
4N|q_N|^2\int_0^\pi M_N^2\,\mathrm d\theta =\frac{2\pi N(N^2-1)}{D_N}=1 .
\end{align}$$

We recover the two sets of gravitational oscillators with precisely the normalization of the metric calculation. The absence of the three global modes is the infinitesimal counterpart of the arbitrary target frame in (5).
