# Classical sewing of two AdS cylinders

Sew the left end of the first cylinder to the right end of the second. Keep the lifts of the angular identifications, including full turns. On each of the two real factors the rule will be
$$
[p,x,\gamma]\,[p,\gamma,y]=[p,x,y] . \tag{1}
$$
Here the middle parametrization is arbitrary. Its elimination is a Hamiltonian reduction by **one** common change of parametrization per real factor. The product of the four future-clock evolutions does not admit this reduction. The two removed clocks have precisely the action of the cylinder $[p,\gamma,\gamma]$ on the unit section, up to the choice of kinetic potential.

## 1. The input from Einstein gravity

Use $\Lambda=-\lambda=-\ell^{-2}$, $\kappa^2=16\pi G$, $\iota_{X_H}\Omega=-\delta H$. The [fixed-frame action](<Boundary charges and the flat limit on the disk.md>), §§1–2, on either cylinder is
$$\begin{align}
\kappa^2 S&=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+\sum_i\int_{\Gamma_{i,R}}(2\lambda R^2-\mathcal B_i)\,\mathrm du_i\,\mathrm d\phi_i\right],\\
g&=\xi^{-2}b+C,\qquad b=-\lambda\,\mathrm du^2+2\,\mathrm du\,\mathrm d\xi+\mathrm d\phi^2,\qquad \mathcal B=C_{ab}b^{a\xi}b^{b\xi}+\lambda b^{ab}C_{ab} .
\end{align}$$
Here $\xi=1/\rho$ increases inward, $\mathrm d\xi\wedge\mathrm d\phi_i>0$ at both ends. The six smooth components of $C$ may vary. The caps have $u=t+\beta\xi$ with $0<\lambda\beta<2$; take $\lambda\beta=1$ in the spatial construction below. The outward potential is $\delta\mathcal B+o(1)$, without a tangential integration by parts. There is no added cap or joint action. With independent $p^{ij}=\sqrt h(K^{ij}-h^{ij}\operatorname{tr}K)$ the [first-order reduction](<Einstein action on the vacuum disk.md>), §§1–2, retains
$$
\kappa^2\Theta_{\rm con}=\int_\Sigma p^{ij}\delta h_{ij}\,\mathrm d^2z+\delta G^{\rm sub},\qquad G=2\int_\Sigma\sqrt h\,\operatorname{tr} K\,\mathrm d^2z .
$$
The spatial constraints are $R[h]/2=-\lambda-\det K^i{}_j$, $D_i K_{jk}=D_j K_{ik}$. No time equation identifying $K$ with the extrinsic curvature of a trial metric history is imposed. Work in the [marked proper quotient](<Global realization and connected fibers of the AdS constraint map.md>), $\lambda+\det K^i{}_j>0$, with ordinary hyperbolic holonomy in each factor. The end symmetries are not proper deformations of these input problems.

Fold the two spatial arguments as in the [annulus calculation](<Geodesic reduction on the two-ended annulus.md>), (1)–(9), but change the sign of the left **lift** too. For one real factor set
$$
\mathcal D=\{z\in C^\infty(\mathbb R):z'>0,\ z(\theta+2\pi)=z(\theta)+2\pi\},\qquad x(\theta)=f_R(\theta),\qquad y(\theta)=-f_L(-\theta) .
$$
Thus $\mathcal D=\widetilde{\mathrm{Diff}}^+(S^1)$, and the marked phase space and the two stresses are
$$\begin{align}
\mathcal C&=\big(\mathbb R_{>0}\times\mathcal D\times\mathcal D\big)/\mathbb R,\qquad (x,y)\sim(x+c,y+c),\\
m_p(z)&=p^2z'^2-2\{z,\theta\}_{\rm Sch},\qquad m_R(\theta)=m_p(x),\qquad m_L(-\theta)=m_p(y) . \tag{2}
\end{align}$$
The projective coordinates are $e^{px},-e^{py}$, respectively. The same $p$ occurs at both ends. With $A,D$ the periodic reading and its center derivative, put
$$
W_\pm=A'\pm D,\qquad m_{R,L}^{\rm folded}=W_\pm^2+2W_\pm'+e^{-2A},\qquad \mathfrak b=\oint\delta D\wedge\delta A\,\mathrm d\theta . \tag{3}
$$
The signs here distinguish ends. Restoring the chirality $\sigma$ gives
$$\begin{align}
\Omega&=\frac{2\ell}{\kappa^2}\sum_\sigma\sigma\mathfrak b_\sigma,\\
H[Y,F]&=\frac{\ell}{2\kappa^2}\sum_{i,\sigma}\sigma\oint V_{i,\sigma}(m_{i,\sigma}+1)\,\mathrm d\phi_i,\qquad V_{i,\sigma}=Y_i+\sigma F_i/\ell . \tag{4}
\end{align}$$
Each real wall with $F_i=1,Y_i=0$ contributes positively to the sum of unit-clock energies. The two copies of $\mathcal C$ are independent; the angular marking of the underlying surface is common.

## 2. Freeing the common frame

Use the identification $\phi_{1L}=-\theta$, $\phi_{2R}=\theta$. A variation of the common label by $v(\theta)$ acts by
$$
\Delta y_1=v y_1',\qquad \Delta x_2=v x_2',\qquad \Delta x_1=\Delta y_2=\Delta p_i=0 .
$$
In the original increasing arguments it is $V_{1L}(-\theta)=-v(\theta)$, $V_{2R}(\theta)=v(\theta)$. Applying the annulus contraction (8) to both ends therefore gives
$$
\iota_{\Delta}(\mathfrak b_1+\mathfrak b_2)=-\delta J[v],\qquad J[v]=\tfrac14\oint v\big[m_{p_2}(x_2)-m_{p_1}(y_1)\big]\,\mathrm d\theta . \tag{5}
$$
The same difference follows from (4), including cancellation of the two shifts by one. The Schwarzian in $m_p(z\circ h)=h'^2 m_p(z)\circ h-2\{h,\theta\}_{\rm Sch}$ cancels in this difference. In particular $\Delta_w m=w m'+2w'm-2w'''$ gives $\{J[v],J[w]\}=J[vw'-v'w]$ with no central term.

To remove the two physical sources, retain only a common arbitrary rate $v_\sigma(t,\theta)$ at the interface. Its action is fixed by (5) if it generates that relabelling and there is no interface charge. The Hamiltonian in the new first-order variational problem is
$$
H_{\rm ext}+\frac{2\ell}{\kappa^2}\sum_\sigma\sigma J_\sigma[v_\sigma],\qquad H_{\rm ext}=\frac1{2\kappa^2}\sum_{i=1R,2L}\sum_\sigma\oint (m_{i,\sigma}+1)\,\mathrm d\phi_i . \tag{6}
$$
Varying the rates imposes $m_{p_1}(y_1)=m_{p_2}(x_2)$ pointwise. No dynamical interface variable has been added. The choice to free this frame is the sewing prescription. In terms of the original generators it pairs both $F$ and $Y$ with their negatives under reflection. These multipliers are not a pair of positive lapses at two unchanged asymptotic walls. Section 6 gives a spatial check with positive lapse at every actual end.

### The full matching surface

Equal stresses imply equal Schwarzians of $e^{p_1 y_1}$ and $e^{p_2 x_2}$. Both are increasing bijections onto $(0,\infty)$. The Möbius transformation relating them fixes $0,\infty$ separately and is a positive dilation. Comparing periods then gives exactly
$$
p_1=p_2=p,\qquad y_1=x_2+c,\qquad c\in\mathbb R . \tag{7}
$$
The converse is immediate. Equality of the two lengths alone does not give (7) in a prescribed interface frame. If the identification $\phi_{2R}=h(\theta)$ is free to be chosen instead, match to $h'^2m_{p_2}(x_2)\circ h-2\{h,\theta\}_{\rm Sch}$. For equal $p$ all choices are $h=x_2^{-1}\circ (y_1-c)$, with one undetermined real displacement $c$. This statement is per real factor; independent identifications for the two chiral arguments need not come from one spatial change of angle. Choosing the identification between two given markings is distinct from relabelling the two sides together after they match.

Translate the second representative by $c$. The two representatives are now $(x_1,\gamma),(\gamma,y_2+c)$, where $\gamma=y_1$. Changing the initial representatives by $a,b$ sends $c$ to $c+a-b$. Consequently the output
$$
\mu\big([p,x_1,y_1],[p,x_2,y_2]\big)=[p,x_1,y_2+c] \tag{8}
$$
is well defined. Fix $x_1(0)=0$ before aligning. This gives global coordinates $(\mu,\gamma)\in\mathcal C\times\mathcal D$ on the matching surface: in the inverse direction use (1) with $x(0)=0$. The group acts just by $\gamma\mapsto\gamma\circ h$, freely and transitively on each fiber. Even a stabilizer of the middle stress, $h=\gamma^{-1}\circ (\gamma+b)$, acts on the fiber. A full turn transfers opposite windings between the two input cylinders. It does not identify two different total windings.

In the upper half-plane a point $X$ of the ideal boundary projects normally to height $|X|$ on the vertical axis. The two discarded funnels thus label their axis feet by $s_1=p y_1$, $s_2=p x_2$ in logarithmic height. Precisely (7) allows *all* like-labelled feet to be identified by one lifted isometry $s_1=s_2+pc$. With this choice the two remaining half-cylinders meet smoothly in $\mathrm dr^2+\cosh^2 r\,\mathrm ds^2$ and have the ideal markings (8). If no correspondence of feet is specified, equal lengths admit a choice of isometry, not a preferred one. For example using $\phi_{2R}=\theta+d$ instead amounts to replacing $x_2$ in (7) by $x_2(\theta+d)$. For translations $f_i(\phi)=\phi+a_i$, $\alpha=a_R+a_L$, the resulting displacement is $\alpha_{12}=\alpha_1+\alpha_2+d$. We use $d=0$ below.

## 3. Multiplication of the kinetic potential

A convenient primitive for a cylinder is
$$
\lambda_p(z)=\tfrac14\oint\left(p^2 z'\delta z+\frac{\delta z''}{z'}\right)\mathrm d\theta,\qquad \beta_{xy}=\lambda_p(x)-\lambda_p(y) . \tag{9}
$$
The sign comes from the reflected left argument. For a field-dependent constant $c$, $\lambda_p(z+c)=\lambda_p(z)+\pi p^2\delta c/2$. Thus $\beta$ is basic for the common translation. We compare it directly to the periodic Liouville potential, without fixing the holonomy.

For this calculation only, write
$$
u=\tfrac p2(x+y),\qquad v=\tfrac p2(x-y),\qquad P=\log(p\sqrt{x'y'}),\qquad Q=\tfrac12\log(x'/y'),\qquad h=\log\cosh v .
$$
Only $u$ has a period increment. The two readings and the differentiated lifts obey
$$
A=h-P,\qquad D=u'\tanh v-Q',\qquad u'=e^P\cosh Q,\qquad v'=e^P\sinh Q . \tag{10}
$$
In the first term of (9) integrate $v'(\delta u-u\delta\log p)$ by parts: the parenthesis is periodic. In the second use $\log(x',y')=P\pm Q-\log p$ entrywise and $\oint Q'=0$. They give
$$
\beta_{xy}=\tfrac12\oint (u'\delta v-v\delta u'+P'\delta Q+Q'\delta P)\,\mathrm d\theta .
$$
Since $\delta u'=u'\delta P+v'\delta Q$, expanding $D\delta A$ gives
$$
\oint D\delta A\,\mathrm d\theta=\oint(u'\delta v+Q'\delta P)\,\mathrm d\theta-\delta\oint(u'\tanh v+h Q')\,\mathrm d\theta .
$$
The $v'\tanh v\,\delta Q$ term cancels against $h'\delta Q$. Hence on the entire marked reduced space
$$\begin{align}
\oint D\delta A\,\mathrm d\theta&=\beta_{xy}+\delta\mathcal F_{xy},\\
\mathcal F_{xy}&=\oint\left[u'(v/2-\tanh v)+(P/2-h)Q'\right]\mathrm d\theta . \tag{11}
\end{align}$$
This is an endpoint between two reduced potentials. It does not require a global primitive comparing all lifts of the ADM potential.

On the matching surface the two middle terms in (9) cancel, as one-forms:
$$
\beta_{x\gamma}+\beta_{\gamma y}=\beta_{xy},\qquad (\mathfrak b_1+\mathfrak b_2)|_{J=0}=\mu^*\mathfrak b . \tag{12}
$$
Because $\mathfrak b$ is nondegenerate on arbitrary smooth $(A,D)$, the kernel in the product coordinates of §2 is precisely the $\gamma$ directions. This proves the global weak symplectic reduction, including variations of the common $p$. In particular no internal length and twist pair is added. For constant lifts the surviving form is $\tfrac\pi2\delta(p^2)\wedge\delta(\alpha_1+\alpha_2)$ per real factor. A quotient by the two stabilizers separately would lose this pair.

The rates in (6) also work away from the matching surface. For fixed $h\in\mathcal D$ acting on the two middle lifts, the change in the sum of (9) is $\delta B_h$, where
$$
B_h=\tfrac14\oint (\log h')'\left[\log(x_2'/y_1')\circ h\right]\mathrm d\theta .
$$
For $h=h(t)$, put $w=\dot h\circ h^{-1}$. The extra kinetic term besides $\mathrm d B_h/\mathrm dt$ is $J[w]$: for a single lift $4\lambda_p(z)(wz')=\oint w(m_p(z)+(\log z')'')$, and differentiating $B_h$ removes the difference of the two second derivatives. The field-independent terms cancel. With $v^h=(v\circ h+\dot h)/h'$ the transformed multiplier term is $J[v+w]$. Thus the action in this potential changes only at the time ends, where $B_h$ vanishes for matched data.

## 4. The unit and the periodic field product

Regard $[p,x,y]$ as an arrow from $m_p(y)$ to $m_p(x)$. A unit at $m=m_p(\gamma)$ is $[p,\gamma,\gamma]$, independent of the choice of common translation, and inversion exchanges $x,y$. The composition (1) is associative by alignment of consecutive lifts. In periodic variables
$$
\mathbf 1_m:\quad A_*=-\log(p\gamma'),\quad D_*=0;\qquad (A,D)^{-1}=(A,-D) . \tag{13}
$$
In fact the whole $D=0$ section consists of units: take $p=(2\pi)^{-1}\oint e^{-A}$ and $\gamma'=e^{-A}/p$. The unit over a given stress is unique by (7). Equal stresses at the ends of one cylinder need not make it a unit, since a relative translation may remain. Equations (1), (12) and (13) give the marked cylinder a weak symplectic groupoid structure over these hyperbolic stresses. There is a unit for each stress, not one cylinder serving as the identity at every stress.

### A formula acting on the Liouville data alone

Use (3) to match $m_{1L}(-\theta)=m_{2R}(\theta)=m_*(\theta)$. Define
$$
K[A,D]=e^A\begin{pmatrix}W_+&W_+W_--e^{-2A}\\-1&-W_-\end{pmatrix},\qquad \det K=-1 .
$$
To compute the middle unit let $M_*(\theta)$ be the transport from $\theta$ to $\theta+2\pi$ with initial identity for the right evolution
$$
T'=T\begin{pmatrix}0&m_*/2\\1/2&0\end{pmatrix},\qquad J_*(\theta)=\frac{\cosh(\pi p)\mathbf 1-M_*(\theta)}{\sinh(\pi p)},\qquad 2\cosh(\pi p)=\operatorname{tr}M_* .
$$
Then $J_*=K[A_*,0]$ and
$$
\boxed{\quad K_{12}=K_1 J_* K_2,\qquad A_{12}=\log[-(K_{12})_{21}],\qquad D_{12}=\tfrac12 e^{-A_{12}}\operatorname{tr}K_{12} .\quad} \tag{14}
$$
Indeed set $H_0=\operatorname{diag}(1,-1)$ and
$$
Z_z=(e^{-p z/2},e^{p z/2})^t/\sqrt{p z'},\qquad F_z=(Z_z,2Z_z') .
$$
The Wronskian gives $\det F_z=2$, and $Z_z''=m_p(z) Z_z/4$ gives the displayed right evolution of $F_z$. The period is $F_z(\theta+2\pi)=e^{-\pi p H_0}F_z(\theta)$. Inverting $F_x$ in (10) gives
$$
K[A,D]=F_x^{-1}H_0 F_y,\qquad J_*=F_\gamma^{-1}H_0 F_\gamma .
$$
The product (14) is therefore $F_x^{-1}H_0 F_y$ for the outer pair, with strictly negative lower left entry. Equivalently $K[A,D]J_{m_p(y)}=F_x^{-1}F_y$ multiplies as an ordinary $SL(2,\mathbb R)$ matrix. This construction uses only a spatial ODE on the common circle. Apply it to each chirality: the sewn through-going geodesic has renormalized length $A_{12,+}+A_{12,-}$ in radius units and boost $A_{12,-}-A_{12,+}$.

The use of the whole circle is essential in these variables. Start with $x=\gamma=y=\theta$. On a small arc replace
$$
e^{p x}=e^{p y}=e^{p\theta}-\epsilon,\qquad e^{p\gamma}=e^{p\theta}+\epsilon .
$$
Extend the changes of the lifts smoothly to zero outside a slightly larger arc of one period and then by the lift rule. Small $\epsilon$ preserves strict increase. On the first arc (10) gives exactly $A_1=A_2=-\log p$, $D_1=D_2=0$ as before, but $A_{12}=-\log p+\log(1-\epsilon e^{-p\theta})$. No formula in local jets of the two Liouville pairs, even supplied with $p$, can give this product.

### Regularity of the composition relation

The base of stresses is open in $C^\infty(S^1)$. At $m_p(z)$ the two entries of $Z_z$ are strictly positive Floquet solutions with simple multipliers $e^{\mp\pi p}$. For nearby stresses the two real eigenlines and the solutions on one period depend smoothly on the data and stay positive after normalization. Normalize the decaying and growing solutions $Z_1,Z_2$ by $Z_1 Z_2'-Z_2 Z_1'=1$. Then $z=p^{-1}\log(Z_2/Z_1)$ recovers the increasing lift up to translation. In particular the two stress maps are submersions: with $y(0)=0$, the coordinates are the source stress and the arbitrary lift $x$; exchange the two ends for the target.

The graph of (8) equals its symplectic orthogonal for $\mathfrak b_1+\mathfrak b_2-\mathfrak b_{12}$. Isotropy is (12). Pairing an orthogonal vector with the common relabellings, whose output is zero, gives $\delta J[v]=0$ for every $v$. Its first two components are therefore tangent to the matching surface. Subtract their graph lift; the remaining output component pairs to zero with every variation because $\mu$ is a submersion. It vanishes by the nondegeneracy of (3).

## 5. Which action descends?

Under the original four unit clocks the matched stresses have derivatives $-\sigma m_*'/\ell$ on the folded left and $+\sigma m_*'/\ell$ on the right. Thus even tangency fails in general. Equivalently the sum of the two removed energies on the matching surface,
$$
H_{\rm U}=\frac1{\kappa^2}\sum_\sigma\oint(m_{*,\sigma}+1)\,\mathrm d\theta , \tag{15}
$$
is not invariant under the arbitrary precomposition of $\gamma$. For translations it is $2\pi(1+p_\sigma^2)/\kappa^2$ per chirality, still not a constant when the holonomy varies.

In contrast $H_{\rm ext}$ commutes with (5) and is the unit-clock Hamiltonian of the output. The action (6) in the $\beta$ potential reduces exactly to that of (1). Equivalently, with all cylinders in the periodic first-order potential $2\ell\sum_\sigma\sigma\oint D_\sigma\delta A_\sigma/\kappa^2$, the original actions on any matching path satisfy
$$\begin{align}
S_1+S_2-S_{\rm U}&=S_{12}+\left[\frac{2\ell}{\kappa^2}\sum_\sigma\sigma(\mathcal F_{1,\sigma}+\mathcal F_{2,\sigma}-\mathcal F_{12,\sigma})\right]_i^f,\\
S_{\rm U}&=S[\gamma,\gamma]=-\int H_{\rm U}\,\mathrm dt . \tag{16}
\end{align}$$
The unit section is being evaluated on trial histories, not asserted to be invariant under two future clocks. In particular $\mathcal F_{\gamma\gamma}=0$. The subtracted action in (16) belongs to the discarded halves; it is not a wall term on the output. The formula for $S_{12}$ is, dropping the subscript on its fields,
$$
S_{12}=\frac1{\kappa^2}\sum_\sigma\int\mathrm dt\oint\mathrm d\theta\left[2\ell\sigma D_\sigma\dot A_\sigma-D_\sigma^2-(A'_\sigma)^2-e^{-2A_\sigma}-1\right] . \tag{17}
$$
Here (3) fixes the energy density up to a periodic derivative. The section $\gamma=\mathrm{id}$ lifts every output path, even with $\dot p\ne0$. Eliminating $D_\sigma=\ell\sigma\dot A_\sigma$ now gives the two periodic Liouville actions of the independently reduced cylinder. Sewing the time derivatives of the original four-clock solutions instead would not implement this variational problem.

## 6. A spatial realization of the discarded cylinder

One can check (16) on the metric side without interpreting a physical infinity as a finite seam. We construct representatives of the four marked pairs
$$
(x,\gamma),\quad (\gamma,y),\quad (x,y),\quad (\gamma,\gamma)
$$
with an identical spatial collar of a finite closed geodesic. Each letter now stands for **both** chiral lifts. Use the aligned representatives of (1) in each chirality and the cap slope $\lambda\beta=1$. The construction is a check on the boundary operation, not an input to (14).

### Half-cylinders with a common neck

In the AdS matrix model $-\det(X/\ell)=-1$ take
$$
\frac X\ell=\begin{pmatrix}\cosh r\,e^{-s}&\sinh r\,e^{-\eta}\\ \sinh r\,e^\eta&\cosh r\,e^s\end{pmatrix},\qquad
\frac{\mathrm ds^2_{\rm AdS}}{\ell^2}=\mathrm dr^2+\cosh^2r\,\mathrm ds^2-\sinh^2 r\,\mathrm d\eta^2 . \tag{18}
$$
Use $r>0$ at the right end and $r<0$ at the left. The coordinates degenerate at $r=0$, but the embedding of each graph below is smooth across the axis. For a half with folded end data $z_\pm$ prescribe
$$
s_z(\theta)\pm\eta_b(s_z(\theta))=p_\pm z_\pm(\theta),\qquad \bar p=\tfrac12(p_++p_-),\qquad a=\frac{p_+-p_-}{p_++p_-} . \tag{19}
$$
The deck map adds $2\pi\bar p$ to $s$ and $2\pi\bar p a$ to $\eta$. Thus $\eta_b-as$ is periodic in $s$ and $|\eta_b'|<1$ by strict increase of both lifts. The leading matrices at the two ends of (18) are proportional to the prescribed $Z_{i,+}Z_{i,-}^t$, with both off-diagonal entries changing sign on the left. In particular the two factors share one spatial parametrization even when their individual displacements differ.

Set $\eta=\psi(r,s)$ with
$$
\psi=as+\chi(\log|r|)(\eta_b(s)-as) . \tag{20}
$$
Choose $0\le\chi\le1$, equal to zero near the axis, one for $|r|\ge r_0$, and $|\chi'|+|\chi''|\le\epsilon$ by making the interval in $\log|r|$ sufficiently long. The common inner graph $\eta=as$ is smooth in (18) and has axis circumference $2\pi\ell\bar p$. The deck boost of its normal plane is $2\pi\bar p a$ before closing by the inverse deck map. In the spatial parametrization interpolate $s_z(\theta)$ to $\bar p\theta$ near the axis by a convex combination of the real lifts with a radial cutoff. This is a diffeomorphism at each radius, and retains their relative full turns.

We check the curvature condition through the interpolation. Put $w=\sinh r$, $C_r=\cosh r$, $q=\mathrm dr^2+C_r^2\mathrm ds^2$, $\Delta=1-w^2|\mathrm d\psi|_q^2$. The induced dimensionless metric is $I=q-w^2\mathrm d\psi^2$. The unit normal in radius units is $(w^{-1}\partial_\eta+w\nabla_q\psi)/\sqrt\Delta$, with **signed** $w$ so the normal continues across the axis. For $B=\ell K^i{}_j$, differentiating the normal gives
$$
b_{ij}=I_{ik}B^k{}_j=\frac w{\sqrt\Delta}\left[(\nabla_q^2\psi)_{ij}+\frac{w_i\psi_j+w_j\psi_i}{w}-w C_r\psi_r\psi_i\psi_j\right] . \tag{21}
$$
Indeed $\Gamma^r_{\eta\eta}=w C_r$, $\Gamma^\eta_{r\eta}=C_r/w$. When $\psi_r$ vanishes identically, $b_{rr}=0$, $b_{rs}=\psi_s/(C_r\sqrt\Delta)$, and
$$
\det B=-\frac{\psi_s^2}{(C_r^2-w^2\psi_s^2)^2}>-1 .
$$
In the transition $|\psi_s|\le 1-\delta$ for some $\delta>0$, $\psi_{ss}$ is bounded, and $|r\psi_r|+|r^2\psi_{rr}|+|r\psi_{rs}|=O(\epsilon)$. Thus $\Delta=1+O(\epsilon^2+r^2)$, and (21) yields
$$
b_{rr}=O(\epsilon/|r|),\qquad b_{rs}=\psi_s+O(\epsilon+r^2),\qquad b_{ss}=O(|r|) .
$$
Since $\det I=C_r^2\Delta$, $1+\det B=1-\psi_s^2+O(\epsilon+r_0^2)>0$ for small $r_0,\epsilon$. The $rr$ component need not be small. Control of the determinant, rather than a bound by one on both principal curvatures, is what allows an arbitrary relative clock displacement.

### The ideal collars and the metric action

Near either end write $P_i=Z_{i,+} Z_{i,-}^t$. With the dimensionless defining coordinate $b_0=2e^{-|r|}/\sqrt{p_+p_- z_+'z_-'}$, (18) is $P_i/b_0+b_0 C_i$ with $P_i\cdot C_i=-1/2$. As in the [annulus end repair](<Geodesic reduction on the two-ended annulus.md>), §4, replace the far tail by
$$
P_i/b_0+b_0(P_i''/2-\mathcal M_i P_i/4),\qquad \mathcal M_i=-P_i''{}^2 .
$$
Interpolate the matrices on $b_0\in[\epsilon_0,2\epsilon_0]$ and normalize to determinant one. The two compactified embeddings agree to first order, and the determinant is $1+O(\epsilon_0^2)$. The change of compactified first derivatives is $O(\epsilon_0)$ with bounded second derivatives. Both meet infinity orthogonally, so the mixed shape is $O(\epsilon_0)$ through the transition and $O(b_0^2)$ on the exact tail. This preserves spacelikeness and $1+\det B>0$. The complete induced data obey both spatial constraints by immersion and realize the marked ends by their boundary rays and deck map. The estimates are uniform along a smooth path on a compact time interval; use the same cutoffs, spatial gauges and parametrizations whenever a half is reused.

Choose the corresponding end lapse and shift jets by the [first-order collar equations](<Einstein action on the vacuum disk.md>), (4)–(6), and extend with a common positive lapse and zero shift near the axis. No velocity of a lift or a holonomy is restricted by that choice. Cut and recombine **the same halves** on the fixed spatial domains. The volume terms, outer wall terms and $G^{\rm sub}$ of the first-order action are additive separately. Any radial divergence across the auxiliary cut cancels between its two sides because the fields agree on an open collar. No independent joint or wall has been put at $r=0$. Consequently on these representatives
$$
S_{1,\rm con}^{\rm sub}[x,\gamma]+S_{1,\rm con}^{\rm sub}[\gamma,y]
=S_{1,\rm con}^{\rm sub}[x,y]+S_{1,\rm con}^{\rm sub}[\gamma,\gamma] . \tag{22}
$$
This comparison can already be made with paired finite outer regulators. It uses the first-order cap $G$ of the independent momentum.

For the last cylinder use reflection-related gauges, tail repairs and regulators. The fixed spatial reflection $\mathcal R:(r,\theta)\mapsto(-r,\theta)$ is induced on the embeddings by $X\mapsto H_0 X H_0$, a time-reversing ambient isometry. Thus $\mathcal R^*h=h$ and $\mathcal R^*K=-K$. The two halves of $\int p^{ij}\delta h_{ij}$ cancel as densities, as do those of $G$; the leading cap subtraction vanishes at this slope. Hence $S_{1,\rm con}^{\rm sub}[\gamma,\gamma]=-\int H_{\rm U}\,\mathrm dt$ exactly. Equation (22) explains the clock subtraction in (16) without a proposed new seam action. On other lifted patches the usual time endpoint between the constrained potential and a chosen reduced potential must still be kept.

The construction gives compatible representatives of every matched spatial path, not a cut that works on all representatives. In particular the graph family through a fixed axis is not being used as a positive-lapse foliation of one BTZ spacetime. At stationary paths of the **output** action, the spacetime lift is the usual one for that cylinder. Neither (6) nor (22) glues the original four future-directed wall histories into a solution, or puts a physical infinity at finite distance.
