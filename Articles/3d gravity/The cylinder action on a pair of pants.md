# The cylinder action on a pair of pants

Sew the folded left end of a cylinder to leg $a$ of a marked pair of pants. There is a local formula in the periodic cylinder fields $A,D$ and the free field $u$ of the leg. With primes in the common increasing argument, it is
$$
\boxed{\quad U=u-2\log\!\left[e^A(p+u'+A'-D)\right],\qquad p_{\rm out}=p .\quad} \tag{1}
$$
It applies on the stress matching surface. The logarithm has positive argument there. The other two legs do not change. The constant of $U$, which is not determined by its stress, is part of the formula.

## 1. The two reduced systems

Use the [marked-surface Einstein problem](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–3, and [cylinder sewing](<Classical sewing of two AdS cylinders.md>), §§1–5. The off-shell action in the fixed frame $g=\xi^{-2}b+C$, $b=-\lambda\,\mathrm du_{\rm clock}^2+2\,\mathrm du_{\rm clock}\,\mathrm d\xi+\mathrm d\phi^2$, $\xi=1/\rho$, is
$$
\kappa^2 S=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+\sum_i\int_{\Gamma_{i,R}}(2\lambda R^2-\mathcal B_i)\,\mathrm du_{\rm clock}\,\mathrm d\phi_i\right],\qquad
\mathcal B=C_{ab}b^{a\xi}b^{b\xi}+\lambda b^{ab}C_{ab} .
$$
Here $\lambda=\ell^{-2}$, $\kappa^2=16\pi G$, $C$ is smooth and varied, $\mathrm d\xi\wedge\mathrm d\phi_i>0$, and the two caps have identical translated profiles $u_{\rm clock}=t+\beta\xi$, $0<\lambda\beta<2$. The outward potential cancels the wall variation without a corner integration by parts. There is no added joint action. The first-order cap potential is $\kappa^{-2}(\int p^{ij}\delta h_{ij}+\delta G^{\rm sub})$, $G=2\int\sqrt h\,\operatorname{tr}K$, with independent momentum. Use its [spatial proper quotient](<Global realization and connected fibers of the AdS constraint map.md>) at $\lambda+\det K^i{}_j>0$, before the time equations and without dividing by mapping classes. In particular the shifts of the ideal circles are physical. We work below on the reduced spaces only.

For one real factor a funnel is $\mathcal E=\{p>0,f\in\mathcal D\}$, where $\mathcal D=\widetilde{\mathrm{Diff}}^+(S^1)$ consists of smooth increasing degree-one lifts with positive derivative. On the pants the origin on each base geodesic is a marked seam foot. The three lengths fix the two hexagons of the core. There is no internal cuff and **no** common translation quotient of the three lifts. In the coordinates of (8)–(11) of the surface calculation,
$$\begin{align}
\mathcal P&=\mathcal E_a\times\mathcal E_b\times\mathcal E_c,\qquad u_f=\log f'+p(f-\theta),\qquad j_f=p+u_f',\\
m_p(f)&=p^2 f'^2-2\{f,\theta\}_{\rm Sch}=j_f^2-2j_f',\\
\vartheta_p(u)&=\tfrac14\oint(u'+2p)\delta u\,\mathrm d\theta,\qquad \mathfrak b_{\mathcal P}=\sum_i\delta\vartheta_{p_i}(u_i) . \tag{2}
\end{align}$$
The field $u$ is unrestricted: $e^{p(f-\theta)}$ is the unique positive periodic solution of $v'+pv=p e^u$. For later use write $r=\overline u=(2\pi)^{-1}\oint u$, $q=u-r$. Then
$$
\vartheta_p(u)=\tfrac14\oint q'\delta q\,\mathrm d\theta+\pi p\,\delta r . \tag{3}
$$
In particular $r$ is not a choice of gauge. The stress determines $(p,q)$ uniquely in this sector. Indeed two currents of positive mean with equal stresses satisfy $2(j_1-j_2)'=(j_1+j_2)(j_1-j_2)$. A nonzero solution has multiplier $e^{\pi(p_1+p_2)}>1$, so cannot be periodic. The inverse is smooth, for instance by the simple positive Floquet solutions in §4 of the cylinder calculation.

An arrow is $C=[p,x,y]$, with $x=f_R$, $y(\theta)=-f_L(-\theta)$, modulo $(x,y)\mapsto(x+c,y+c)$. Its source and target are $m_p(y),m_p(x)$. Apply (2) to the **folded lift** $y$: $j_y=p f_L'(-\theta)-(\log f_L')'(-\theta)$, not the reflected original current. The cylinder potential can be taken to be
$$
\vartheta_{\mathcal C}=\vartheta_p(u_x)-\vartheta_p(u_y) . \tag{4}
$$
Indeed the potential $\lambda_p(f)=\tfrac14\oint(p^2 f'\delta f+\delta f''/f')\,\mathrm d\theta$ of cylinder sewing (9) satisfies
$$
4(\vartheta_p(u_f)-\lambda_p(f))=\delta\oint\left[p(1-f')\log f'+p^2(f-\theta)\right]\mathrm d\theta .
$$
To see the terms involving $\delta p$, integrate $(f-\theta)(\log f')'$ by parts and use $\oint(f'-1)(f-\theta)=0$. The $\delta f$ terms use $\oint f'\delta\log f'=0$. A common translation shifts both free fields by $pc$; their difference of potentials is basic even for varying $p,c$.

Thus an equivalent global chart for the cylinder is
$$
C=(p,q_t,q_s,d),\qquad (q_t,q_s)=(q_x,q_y),\qquad d=r_x-r_y . \tag{5}
$$
Here $q_t,q_s$ are arbitrary smooth mean-zero functions, $d\in\mathbb R$. Its two-form is $\omega(q_t)-\omega(q_s)+\pi\delta p\wedge\delta d$, where $\omega(q)=\tfrac14\oint\delta q'\wedge\delta q$. Multiplication identifies the middle mean-zero fields at the same $p$ and adds the two $d$'s. This is the pair groupoid of the mean-zero fields times the additive cotangent fibers of the positive length parameter (cotangent momentum $-\pi d$).

## 2. The interface constraint can be made linear

The gravitational form is $2\ell\sum_\sigma\sigma\mathfrak b_\sigma/\kappa^2$. We first use $\mathfrak b$ and $\iota_{X_H}\mathfrak b=-\delta H$ for one factor. Write $(p_a,f)$ for leg $a$, $u=u_f$. The moment map on this leg is its stress, with pairing $Q[v]=\tfrac14\oint v m_{p_a}(f)$. Indeed
$$
\delta Q[v]=\tfrac12\oint (v'+j_f v)\delta j_f\,\mathrm d\theta,\qquad X_{Q[v]}u=v'+j_fv,\qquad X_{Q[v]}p_a=0 .
$$
This is $\Delta f=vf'$. Its bracket is $\{Q[v],Q[w]\}=Q[vw'-v'w]-\tfrac12\oint vw'''$. The folded source of the cylinder has the opposite sign. Freeing the common label $\phi_{CL}=-\theta,\ \phi_a=\theta$ with no charge on the interface therefore gives
$$
J[v]=\tfrac14\oint v(m_{p_a}(f)-m_p(y))\,\mathrm d\theta . \tag{6}
$$
The two central terms and the two vacuum shifts cancel. This is a change of the variational problem at the two removed walls, not a proper transformation of five independent physical ends.

In fact the Virasoro matching constraint can be replaced by a globally equivalent commuting family:
$$\begin{align}
\chi[w]&=\tfrac12\oint w(j_f-j_y)\,\mathrm d\theta,\qquad
J[v]=\chi\left[v'+\tfrac12(j_f+j_y)v\right] . \tag{7}
\end{align}$$
This identity holds **off** the matching surface. The first-order operator on $v$ is invertible on periodic functions: the homogeneous multiplier is $e^{-\pi(p_a+p)}<1$, so the initial value for any periodic forcing is fixed uniquely by periodicity. The change of arbitrary multipliers is field dependent but nonsingular. From (2) and (4), $X_{\chi[w]}$ shifts $u_f,u_y$ by the same $w$ at fixed $p_a,p,u_x$. Thus $\{\chi[w],\chi[z]\}=0$ strongly. On the matching surface $w=v'+j_fv$ spans all shifts. The finite Virasoro relabellings and these additive shifts have the same orbits there, not the same group law off shell.

The mean of the constraint gives $p_a=p$. The remaining equations give $q_f=q_y$, with no constraint on $r_f-r_y$. In particular both the zero mode of the multiplier and the constant shift it generates must be retained.

## 3. The action and its uniqueness

The cylinder acts at leg $a$ by
$$
\boxed{\ (p,q_t,q_s,d)\triangleright (p,q_s,r)=(p,q_t,r+d)\ } \tag{8}
$$
with the other legs unchanged. To derive this, set $U=u_f+u_x-u_y$. It is invariant under both the common cylinder translation and the interface shifts. Each matched pair is specified uniquely by the output pants and the arbitrary middle field $u_f$: in the representative $u_y=u_f$ take $u_x=U$. The matching surface is therefore $\mathcal P\times C^\infty(S^1)$ in these coordinates. Setting $w=u_x-u_y$ brings a pair to the unit cylinder over the output.

In increasing lifts, equality of the currents gives $y=f+c$. Translating the cylinder by $-c$ gives $[p,X,f]$ with
$$
X=x-c=f\circ(y^{-1}\circ x),\qquad U=u_X . \tag{9}
$$
This is also the hyperbolic sewing: in logarithmic height along the cylinder axis the middle feet are at $p y$, and those measured from the marked pants foot are at $p f$. The alignment translates the cylinder axis by $-pc$. The retained half supplies the ideal marking $X$ on the same base geodesic. The old compact core and its other marked feet are unchanged.

For the action map $\mu_a$ the exact potentials obey
$$
(\vartheta_{\mathcal C}+\vartheta_{\mathcal P})|_{J=0}=\mu_a^*\vartheta_{\mathcal P} . \tag{10}
$$
This follows by cancellation of the two mean-zero contributions at $q_s$ and addition of $\pi p\,\delta d$ to $\pi p\,\delta r$, including varying $p$. Nondegeneracy of the pants form makes the kernel precisely the middle shifts. Hence
$$
J^{-1}(0)/\mathcal D\ \simeq\ \mathcal P,\qquad J^{-1}(0)\subset\mathcal C\times\mathcal P .
$$
The action graph equals its symplectic orthogonal for $\mathfrak b_{\mathcal C}+\mathfrak b_{\mathcal P}-\mathfrak b_{\rm out}$. Indeed (10) gives isotropy. Testing an orthogonal vector against the interface shifts puts its first two components in $\ker\delta\chi$, the tangent of the matching surface by (7). Subtract the corresponding graph tangent. The remaining output component vanishes since $\mu_a$ is a submersion and the output form is nondegenerate.

The anchor is the stress of leg $a$. The output stress is the target stress. Units act identically, reversing a cylinder undoes the action, and composing two cylinders before acting gives exactly the sum of shifts in (8). Actions at distinct legs commute. In particular this is a symplectic groupoid action, not just a bijection of the quotient with a pants space. A single arrow acts on the fiber over its source, not on the whole symplectic manifold. A fixed $h\in\mathcal D$ defines a family of arrows $[p,f\circ h,f]$ over all source stresses and acts by the canonical transformation $f\mapsto f\circ h$.

There is no freedom to add a residual twist to (8) once the unit law and the symplectic action condition are imposed. For any such action $\nu$, $(C,P)\mapsto(C^{-1},\nu(C,P))$ is a smooth involution on matched pairs. Thus $\nu$ is a submersion, being the second projection after this involution. The two-form identity forces $\ker\mathrm d\nu$ to be the same interface kernel as in (10). Its connected leaves each contain a unit representative, on which the unit law fixes the answer. This proves uniqueness with the prescribed anchor and cylinder convention.

For example $x=y+\alpha$ leaves the stress unchanged but acts by $f\mapsto f+\alpha$, $r\mapsto r+p\alpha$. Its generator for unit $\alpha$ is $\pi p^2/2$ in one real form. A full turn is not the identity on the marked pants. More generally the unique arrow taking a leg $f$ to another leg $X$ of the same $p$ is $[p,X,f]$; the three actions together are free and transitive at fixed triple of lengths. This is not a prescription to quotient the physical outer legs.

## 4. Local action on the periodic fields

Let $W_\pm=A'\pm D$. Match directly in the original fields:
$$
j^2-2j'=W_-^2+2W_-'+e^{-2A},\qquad j=p+u' . \tag{11}
$$
Here $p$ on the left is the leg parameter; equality to the cylinder exponent follows from matching, not an extra equation. Put $\rho=j+W_-$. Then $2\rho'=(j-W_-)\rho-e^{-2A}$. A zero would be a strict downward crossing, impossible for a periodic function all of whose zeros have this sign. If $\rho<0$ everywhere, integrating $2(\log|\rho|)'=2j-\rho-e^{-2A}/\rho$ contradicts $\oint j=2\pi p>0$. Thus $\rho>0$.

To determine the output **including its constant**, write the matched arrow as $[p,X,f]$. From cylinder sewing (10), with $v=p(X-f)/2$,
$$\begin{align}
A&=\log\frac{\cosh v}{p\sqrt{X'f'}},&
W_-&=-p f'\tanh v-f''/f',\\
e^A(j+W_-)&=e^{-v}\sqrt{f'/X'}=e^{(u_f-u_X)/2} . \tag{12}
\end{align}$$
This proves (1) without an integration constant. In the cylinder product one needs a Floquet line of the middle stress. Here the leg itself supplies it: $e^{-(p\theta+u)/2}/\sqrt p$ solves $Z''=m Z/4$ with its normalization fixed by the foot. Thus (1) is local in the **matched mixed variables**, although multiplication of two unframed periodic Liouville pairs is not local in their jets.

Set $b=(u-U)/2=\log(e^A\rho)$, $a=(u+U)/2$. Differentiating $b$ using (11) gives
$$
D=b'-e^{-A}\sinh b,\qquad p+a'=-A'+e^{-A}\cosh b . \tag{13}
$$
Consequently $j_{\rm out}=p+U'=e^{-A-b}-W_+$ satisfies $j_{\rm out}^2-2j_{\rm out}'=W_+^2+2W_+'+e^{-2A}$. The inverse cylinder $(A,-D)$ replaces $b$ by $-b$ in (1), recovering $u$ pointwise.

### A local generating functional for the action graph

Now let $p_i,p_o$ be independent positive parameters and $A,D,u,U$ arbitrary periodic fields. Keep $a=(u+U)/2$, $b=(u-U)/2$ without imposing (11) or (13). Define
$$
\mathcal G[A,u,U]=\oint\left[e^{-A}\sinh b-b(A'+a'/2)\right]\mathrm d\theta . \tag{14}
$$
In the difference of the two free potentials the coefficients of $\delta a,\delta b$ are $(b'+p_i-p_o)/2$ and $(a'+p_i+p_o)/2$. Integrating the $b\,\delta A'$ and $b\,\delta a'$ terms of $\delta\mathcal G$ by parts therefore gives
$$\begin{align}
&\oint D\delta A\,\mathrm d\theta+\vartheta_{p_i}(u)-\vartheta_{p_o}(U)-\delta\mathcal G\\
&\quad=\oint\left[(D-b'+e^{-A}\sinh b)\delta A+\tfrac{p_i-p_o}{2}\delta a
+\left(\tfrac{p_i+p_o}{2}+a'+A'-e^{-A}\cosh b\right)\delta b\right]\mathrm d\theta .
\end{align}$$
The zero locus of this one-form on the ambient product is exactly the action graph. The constant variation of $a$ enforces $p_i=p_o$; the remaining coefficients give (13). Conversely (13) gives $j+W_-=e^{b-A}$ and by differentiation (11), hence stress matching, equality to the cylinder exponent, and (1). No length was frozen. The pullback of the kinetic difference is thus $\delta\mathcal G$. This functional compares polarizations, not an independent wall action.

For prescribed $u,U$ at the same $p$, the unique arrow in §3 can also be recovered without reconstructing the lifts. The second equation of (13) is linear in $e^A$:
$$
(e^A)'+(p+a')e^A=\cosh b,\qquad
e^{A(\theta)}=\frac{\int_{\theta-2\pi}^\theta e^{p(s-\theta)+a(s)-a(\theta)}\cosh b(s)\,\mathrm ds}{1-e^{-2\pi p}} .
$$
It is positive; the first equation then determines $D$. Unlike acting on a given matched leg, finding the arrow from its input and output generally uses the entire circle.

### Relation to the Liouville Bäcklund transformation

Remove the common constant of $u$ and $U$ to describe the cylinder alone. Put $Q=-b$ and $\Pi=p+a'$. They run over arbitrary periodic functions with $\overline\Pi=p>0$: conversely $a$ is recovered up to that constant. Equation (13) becomes
$$
D=e^{-A}\sinh Q-Q',\qquad \Pi=e^{-A}\cosh Q-A',\qquad j_{\rm out,in}=\Pi\pm Q' .
$$
Direct variation and squaring give
$$\begin{align}
\oint(D\delta A-\Pi\delta Q)\,\mathrm d\theta&=\delta\oint(QA'-e^{-A}\sinh Q)\,\mathrm d\theta,\\
D^2+A'^2+e^{-2A}&=\Pi^2+Q'^2-2(e^{-A}\cosh Q)' .
\end{align}$$
Thus in the free-field description of the cylinder the leg fixes the incoming current and the action supplies the outgoing one. The mean shift of the free leg is $d=2\overline Q$, not determined by the two currents. The positive mean condition and the retained shift are both needed for the marked groupoid.

## 5. The three external clocks

Restore both real factors, with $\sigma=\pm1$. The energy of a physical end with unit future clock is
$$
E_i=\frac1{2\kappa^2}\sum_\sigma\left[2\pi(1+p_{i,\sigma}^2)+\oint(u'_{i,\sigma})^2\,\mathrm d\theta\right] .
$$
In the new first-order problem use $H_{\rm ext}=E_{CR}+E_b+E_c$ plus $2\ell\sum_\sigma\sigma\chi_\sigma[w_\sigma]/\kappa^2$. The external Hamiltonian commutes with the constraints and descends to the pants energy with $u_a$ replaced by $U$. The original five-clock evolution does not: the two middle stresses at equality have velocities $-\sigma m_*'/\ell$ and $+\sigma m_*'/\ell$. Their sum of energies is $H_{\rm U}=\kappa^{-2}\sum_\sigma\oint(m_{*,\sigma}+1)\,\mathrm d\theta$, the energy of the discarded unit cylinder, not a field-independent constant.

In the periodic cylinder and free pants polarizations, on every matched path,
$$
S_{\mathcal C}+S_{\mathcal P}-S_{\rm U}=S_{\rm out}+\left[\frac{2\ell}{\kappa^2}\sum_\sigma\sigma\mathcal G_\sigma\right]_i^f,\qquad S_{\rm U}=-\int H_{\rm U}\,\mathrm dt . \tag{15}
$$
Writing $u_a^{\rm out}=U$, $u_{b,c}^{\rm out}=u_{b,c}$, one finds
$$
S_{\rm out}=\int\mathrm dt\left[\frac{\ell}{2\kappa^2}\sum_{i,\sigma}\sigma\oint\big((u^{\rm out}_{i,\sigma})'+2p_{i,\sigma}\big)\dot u^{\rm out}_{i,\sigma}\,\mathrm d\theta-\sum_i E_i^{\rm out}\right] . \tag{16}
$$
This is the independently reduced pants action. No bulk filling or time equation enters (6)–(16). The endpoint (14) is between reduced potentials; the comparison to the constrained ADM potential still uses the lifted-patch endpoint of the surface calculation. We have not asserted a common finite spacetime cut for arbitrary Einstein representatives.

For a nonconstant check take $f=\theta+\alpha$, $C=[p,h,\mathrm{id}]$ with $h=\theta+\delta+\epsilon\sin n\theta$, $n\ge1$, $|n\epsilon|<1$. The result is
$$
U=p(\alpha+\delta)+p\epsilon\sin n\theta+\log(1+n\epsilon\cos n\theta) .
$$
The change of $2\kappa^2 E_a$ in this factor is $\pi p^2 n^2\epsilon^2+2\pi n^2[(1-n^2\epsilon^2)^{-1/2}-1]$: the mixed term integrates to zero and the other two are squares. Thus the action transports the leg marking and its charges; it need not preserve the unit-clock Hamiltonian. Only the common interface relabelling is removed.
