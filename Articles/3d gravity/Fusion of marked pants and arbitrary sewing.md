# Fusion of marked pants and arbitrary sewing

For the four-holed sphere let $(x,s)=(L_s,\tau_s)$ be the length and displacement of the $12|34$ curve. We want $(y,t)=(L_t,\tau_t)$ for a specified $13|24$ curve and the accompanying change of the four funnel fields. There are two difficulties with a generating function of $x,y$ alone. The projection to the two lengths folds at zero displacement, and a function determined at each fixed set of outer lengths is ambiguous by a function of those lengths. The latter ambiguity acts on the physical zero modes.

We give a smooth mixed generating function of $x,t$ and the port lengths, both for this move and for changing the nonseparating curve of a one-holed torus. A port is a boundary of the subsurface on which the move is performed; it need not be an external end of the whole surface. These two moves, with the marking data, suffice for arbitrary changes of pants decomposition.

## 1. The reduced variables and the meaning of a port displacement

Use the [marked-surface variational problem](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–3, and [sewing two pairs of pants](<Sewing two pairs of pants from the asymptotic fields.md>), §§1–4. At $\Lambda=-\lambda=-\ell^{-2}$, $\kappa^2=16\pi G$, the fixed-frame off-shell action is
$$
\kappa^2 S=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+
 \sum_i\int_{\Gamma_{i,R}}(2\lambda R^2-\mathcal B_i)\,\mathrm du_{\rm clock}\,\mathrm d\phi_i\right],\qquad
\mathcal B=C_{ab}b^{a\xi}b^{b\xi}+\lambda b^{ab}C_{ab} .
$$
Here $g=\xi^{-2}b+C$, $b=-\lambda\,\mathrm du_{\rm clock}^2+2\,\mathrm du_{\rm clock}\,\mathrm d\xi+\mathrm d\phi^2$, $\xi=1/\rho$ increases inward, $\mathrm d\xi\wedge\mathrm d\phi_i>0$, and $C$ is smooth and varied. The caps have identical translated profiles $u_{\rm clock}=t_{\rm phys}+\beta\xi$, $0<\lambda\beta<2$. The wall variation cancels without a tangential integration by parts; no extra joint is added. The independent-momentum reduction retains $\kappa^{-2}(\int p^{ij}\delta h_{ij}+\delta G^{\rm sub})$, $G=2\int\sqrt h\,\operatorname{tr}K$. We use its [proper quotient](<Global realization and connected fibers of the AdS constraint map.md>) at $\lambda+\det K^i{}_j>0$ with real lifts of the markings and without a mapping class quotient. Artificial cuts carry no wall action. The fusion calculation below uses no metric filling and no time equation.

Work in one real factor. At a true end put $l_i=2\pi p_i>0$, $u_i=\log f_i'+p_i(f_i-\phi_i)=r_i+q_i$, with $r_i=\overline{u_i}$ and $\overline{q_i}=0$. In decomposition $P$ use the potential in the length polarization
$$\begin{align}
\Theta_P&=\tfrac12\sum_e\tau_e\,\delta L_e-\tfrac12\sum_i r_i\,\delta l_i+\tfrac14\sum_i\oint q_i'\delta q_i\,\mathrm d\phi_i,\\
\Theta_P^{\rm free}&=\Theta_P+\tfrac12\delta\sum_i l_i r_i . \tag{1}
\end{align}$$
The second line uses the original free potential at the outer ends. Both follow by applying the two-leg reduction at every internal edge, as detailed in §4. Our generating function convention is **old potential minus new potential**. Gravitational potentials and generating functions are $2\ell\sum_\sigma\sigma(\cdot)_\sigma/\kappa^2$ with the same topological marking in the two real factors.

Let $d_i$ be the position of the new reference foot minus that of the old one on port $i$, in its own increasing angle, measured in dimensionless arclength. The same point has its coordinate decreased by $d_i$. Hence
$$
 p_i f_i^{\rm new}=p_i f_i^{\rm old}-d_i,\qquad r_i^{\rm new}=r_i^{\rm old}-d_i,\qquad q_i^{\rm new}=q_i^{\rm old}. \tag{2}
$$
For an already sewn port, $\tau_e=-p_e(f_A(\theta)+f_B(-\theta))$ gives instead $\tau_e^{\rm new}=\tau_e^{\rm old}+d_A+d_B$, with $d=0$ on any side left untouched. Thus in either case the required differential for one move is
$$
\boxed{\quad 2\,\delta W=s\,\delta x-t\,\delta y-\sum_i d_i\,\delta l_i .\quad} \tag{3}
$$
This also explains why knowing only the canonical transformation at fixed $l_i$ is insufficient. In the free potential add $\tfrac12\sum_{i\ {\rm true\ end}}l_i d_i$ to $W$.

## 2. The four-holed sphere: the A-move

### Which crossing curve?

In the $s$ decomposition put the feet of the $1$ and $3$ perpendiculars at signed separation $s$, in the convention of two-pants sewing (14). Join legs $1,3$ by these perpendiculars and a bridge in the collar using the specified two lifted feet, without an additional deck turn. The new curve is the geodesic representative of the third boundary of a regular neighborhood of these two legs and the joining arc. Use the companion arc between $2,4$ with **both** feet shifted by $x/2$ in the same common axis coordinate. An extra turn in the bridge gives a different marked move even at the same partition of the four labels.

At $s=0$ the two hexagons on one side of the common reflection join to a right-angled octagon; the surface is its double. The $13$ and $24$ perpendiculars run straight through the old cut. In the reverse decomposition use the $1,2$ feet on the new cuff, with the lifts that coincide on the $12$ perpendicular at this reflection point. Then $t=0$ there and the reverse bridge recovers the original $12$ arc. This identifies the reverse homotopy class throughout the deformation. On each outer port take the old origin at the perpendicular to the old cuff, the new origin at the perpendicular to the new partner. These coincide at the reflection point. Opposite choices on both charts give the same displacement when lifted compatibly.

### Length, sign and the four changing origins

Write
$$\begin{align}
X&=\cosh(x/2),& H_x&=\sinh(x/2),&Y&=\cosh(y/2),&H_y&=\sinh(y/2),\\
c_i&=\cosh(l_i/2), & h_i&=\sinh(l_i/2), & D_{ij}(Z)&=Z^2+2c_i c_j Z+c_i^2+c_j^2-1 .
\end{align}$$
Use $M=c_1c_2+c_3c_4$, $N=c_1c_3+c_2c_4$, $J=c_1c_4+c_2c_3$, and
$$
 R_s=\sqrt{D_{12}(X)D_{34}(X)},\qquad R_t=\sqrt{D_{13}(Y)D_{24}(Y)} .
$$
If $a_i$ is the distance of axis $i$ to the old cuff and $i_s$ its old partner, the right-angled hexagon gives
$$
\cosh a_i=\frac{c_{i_s}+c_i X}{h_i H_x},\qquad \sinh a_i=\frac{\sqrt{D_{i,i_s}(X)}}{h_i H_x} .
$$
The distance $D$ between the chosen $1,3$ axes is exactly the $13$ perpendicular in the new pant. Evaluating it first across the old cuff as in two-pants sewing (15), then in the new hexagon, gives
$$
\cosh a_1\cosh a_3+\sinh a_1\sinh a_3\cosh s=\cosh D=\frac{Y+c_1c_3}{h_1 h_3} .
$$
Consequently the length equation and its reverse are
$$
 H_x^2 Y=N+JX+R_s\cosh s,\qquad H_y^2 X=M+JY+R_t\cosh t . \tag{4}
$$
To fix the sign, use the hyperboloid with $V(z)=(\cosh z,\sinh z,0)$ on the old axis and unit normal $n=(0,0,1)$. The outer normals are $N_1=\sinh a_1 V(s)+\cosh a_1 n$, $N_3=\sinh a_3 V(0)-\cosh a_3 n$. The new foot on $1$ is $(N_3+\cosh D\,N_1)/\sinh D$. Its inner product with the positive tangent $-V'(s)$ at the old foot gives $\sinh d_1=\sinh a_3\sinh s/\sinh D$. On $3$ the positive tangent is $V'(0)$. The other two axes give the same rule with the simultaneous half-turn. In the reverse calculation the two respective choices of foot on each pant differ by half a period; the reverse displacement is $-d_i$ by the aligned reflection lifts. Thus the signed variable $U=R_s\sinh s/H_x$ becomes $-U$ on reversal. The full map is
$$\begin{align}
Y&=\frac{N+JX+R_s\cosh s}{H_x^2},\qquad y=2\operatorname{arcosh}Y,\qquad U=\frac{R_s}{H_x}\sinh s,\\
t&=-\operatorname{arsinh}\frac{H_y U}{R_t},\qquad
d_i=\operatorname{arsinh}\frac{h_i U}{\sqrt{D_{i,i_s}(X)D_{i,i_t}(Y)}} . \tag{5}
\end{align}$$
Here $i_t$ is the new partner. The inverse exchanges $2,3$ and the roles of $x,y$ and $s,t$, with compatible feet. Equation (2) completes the map on the full periodic fields. No oscillator profile needs to be evolved.

### Direct check of canonicity, including varying outer lengths

Put $P=H_x^2Y-N-JX$, $Q=H_y^2X-M-JY$. Expanding the two numerators gives
$$\begin{align}
\mathcal D&=\frac{P^2-R_s^2}{H_x^2}=\frac{Q^2-R_t^2}{H_y^2}=U^2\\
&=X^2Y^2-X^2-Y^2-2JXY-2MX-2NY+1-\sum_i c_i^2+(c_1c_4-c_2c_3)^2 . \tag{6}
\end{align}$$
In particular $Q$ cannot vanish on (5) and is positive at large $|s|$. On either open sheet in $(x,y)$, (4)–(6) give
$$
 \partial_y s=-\partial_x t=\frac{H_xH_y}{2U}. \tag{7}
$$
One further derivative suffices to fix all four port terms. For leg $1$ put $K=D_{12}(X)$, $B=D_{13}(Y)$, and $Z_1=c_1XY+c_2Y+c_3X+c_4+c_1 c_2 c_3-c_1^2 c_4$. Substituting (6) gives the two factorizations
$$\begin{align}
KB+h_1^2\mathcal D&=Z_1^2,\\
\tfrac{H_x^2}{2}(K\partial_X\mathcal D-\mathcal D\partial_X K)
&=Z_1\big[(c_3+c_4X)K+P(c_1+c_2X)\big].
\end{align}$$
Here $Z_1>0$ by continuity from large $Y$ since the first line is positive. Differentiating (5) at fixed $y$ and (4) at fixed $x,y$ respectively gives
$$
\partial_x d_1=\frac{h_1}{2H_x U}\left[c_3+c_4X+\frac{P(c_1+c_2X)}{K}\right]=-\partial_{l_1}s . \tag{8}
$$
Relabel the old and new partners for the other legs. This check does not assume that the change of hexagons preserves the full form.

### The generating function and the fold

For $s=0$ let $y=y_0(x)$, with inverse $x=x_0(y)$ specified by (4) at $t=0$. Both are strictly decreasing bijections of the positive half-line: in the first equation $(N+JX)/(X^2-1)$ decreases to zero and each $D_{ij}(X)/(X^2-1)$ decreases to one. At fixed $x$ the admissible region is $y\ge y_0(x)$. For $y>y_0(x)$ there are **two** sheets $\epsilon=\operatorname{sgn}s$. A length generating function on each sheet is
$$
W_\epsilon(x,y;\mathbf l)=\frac{\epsilon}{2}\int_{x_0(y)}^x
\operatorname{arcosh}\frac{\sinh^2(z/2)Y-N-J\cosh(z/2)}{\sqrt{D_{12}(\cosh(z/2))D_{34}(\cosh(z/2))}}\,\mathrm dz . \tag{9}
$$
The lower-end integrand vanishes. Differentiation in $y$ or $l_i$ gives at worst an integrable inverse square root. Equations (7)–(8), with $t=d_i=0$ at the lower end, prove (3). In particular the choice of zero at the reflection configuration fixes the possible function of the outer lengths. The equality extends smoothly on the graph, not as one function of $x,y$ through the fold.

There is a **single mixed generating function**. At fixed $x,t$ solve the second equation of (4) for $y=y_A(x,t;\mathbf l)$. Its right hand side after division by $H_y^2$ decreases strictly from infinity to $\cosh t$. Hence there is exactly one positive $y$ on $|t|<x/2$, the whole mixed image. The derivative with respect to $y$ is strictly negative there, also at $t=0$. Set
$$
\boxed{\quad K_A(x,t;\mathbf l)=\tfrac12\int_0^t y_A(x,v;\mathbf l)\,\mathrm dv,\qquad W=K_A-ty/2 .\quad} \tag{10}
$$
Indeed adding $ty/2$ to (9) gives $2\delta K_A=s\,\delta x+y\,\delta t-\sum d_i\delta l_i$ and vanishes at $t=0$. Thus $s=2\partial_x K_A$, $y=2\partial_t K_A$, $d_i=-2\partial_{l_i}K_A$. As a generating family take $K_A(x,\eta;\mathbf l)-\eta y/2$ with independent $\eta$. Stationarity in $\eta$ fixes $y=y_A(x,\eta)$, with $t=\eta$. At the fold this equation still defines a smooth graph since the coefficient of $y$ is nonzero; solving it for $\eta$ is what fails.

## 3. Changing the cut on a handle: the S-move

Self-sew two legs of a pant with lengths $(x,x,c)$. Choose the two ends of their mutual perpendicular as the twist origins. Its length $h$ satisfies $\sinh(h/2)=g=\cosh(c/4)/H_x$; put $r=\cosh(h/2)=\sqrt{1+g^2}$. Use Möbius matrices acting on $(z,1)^t$, with
$$
 D_v=\operatorname{diag}(e^{v/2},e^{-v/2}),\qquad H=\begin{pmatrix}r&-g\\-g&r\end{pmatrix},\qquad A=D_x,\qquad B=H D_s .
$$
The first axis is vertical, positive upward; the core is on its left. The second is its image by $H$. The point at coordinate $-s$ on the first axis is sent by $B$ to the perpendicular foot on the second, giving the signed sewing convention. The closing letter $B$ is required even though the two glued legs belonged to the same pant. The commutator $C=[A,B]$ is independent of $s$, with $\operatorname{tr}C=-2\cosh(c/2)$.

Use the lift $(A',B')=(ABA^{-1},A^{-1})$, which preserves $C$, and take the foot from the outer axis $C^{-1}$ to $A$, then to $A'$. The half trace of $B$ and the equality $\operatorname{tr}(A'B')=\operatorname{tr}(BA^{-1})$ give
$$
\boxed{\quad Y=r\cosh(s/2),\qquad
\tanh(y/2)\tanh(t/2)=-\tanh(x/2)\tanh(s/2) .\quad} \tag{11}
$$
For the second equality, $\operatorname{tr}(AB)/2=XY+H_x r\sinh(s/2)$ whereas $\operatorname{tr}(BA^{-1})/2=XY-H_x r\sinh(s/2)$. The reversed length equation is $X=\sqrt{1+\cosh^2(c/4)/H_y^2}\cosh(t/2)$.

The external foot displacement for this lift is
$$
 d_c=-c/4+\operatorname{artanh}\big[\tanh(c/4)\tanh(x/2)\tanh(s/2)\big] . \tag{12}
$$
To compute it, the fixed points of $C$ are $u,v=-e^{x/2}(Xg\pm\sinh(c/4))/r$, with $u<v<0$. Put $F(z)=(z-u)/(v-z)$ so the $C^{-1}$ axis is upward. The endpoints of $A'$ are $e^x z_\pm$ with $z_\pm$ solving $z^2+(r/g)(1-e^{-s})z-e^{-s}=0$. The height of the perpendicular foot of an axis with endpoints $a,b$ in this frame is $\sqrt{|F(a)F(b)|}$. Substitution of the root sum and product gives
$$
 e^{2d_c}=\left|\frac{F(e^x z_+)F(e^x z_-)}{F(0)F(\infty)}\right|=e^{-c/2}\frac{1+\xi}{1-\xi},\qquad \xi=\tanh(c/4)\tanh(x/2)\tanh(s/2) .
$$
In particular the two origins differ by a quarter-period even at zero twist. Dropping this term would choose a different boundary frame.

For $|t|<x$ the mixed length and generator are
$$\begin{align}
y_S(x,t;c)&=2\operatorname{arsinh}\frac{\cosh(c/4)\cosh(t/2)}{\sqrt{H_x^2-\sinh^2(t/2)}},\\
K_S(x,t;c)&=\frac{c^2}{16}+\tfrac12\int_0^t y_S(x,v;c)\,\mathrm dv,\qquad W=K_S-ty/2 . \tag{13}
\end{align}$$
To check (3), set $U=H_x r\sinh(s/2)$. The reverse signed quantity equals $-U$ by (11); $\partial_s y=U/(H_x H_y)=-\partial_t x$ in the respective input coordinates. Off $s=0$ the inverse Jacobian therefore has determinant one, so $\partial_t s|_x=\partial_x y|_t$. The mixed coordinates are smooth through $s=t=0$ by (11) and (13), so the equality extends there. Now $s(x,0)=0$ gives $2\partial_x K_S=s$. With $D=\sinh(c/4)$ one has
$$
\int_0^t\partial_c y_S\,\mathrm dv=
\operatorname{arsinh}\frac{D\sinh(t/2)}{\sqrt{X^2+D^2}}=-\operatorname{artanh}\xi .
$$
Thus $2\partial_c K_S=-d_c$. The lift matters: two applications restore the inner length and displacement but add $c/2$ to the external mean. Four add $c$, i.e. $f\mapsto f+2\pi$, in agreement with $S^2(A,B)=(CA^{-1},B^{-1}C^{-1})$ and hence $S^4(A,B)=(CAC^{-1},CBC^{-1})$. The length-polarized graph primitive of the four moves is $c^2/4$, not zero. This path is not the identity of the fully marked problem.

## 4. Arbitrary sewing in one reduction

Let the input be labelled pants with a prescribed pairing of half-edges, allowing loops and repeated edges. Fix the oriented angular identifications and the lifts of the feet. At each pair $e$ take $u=u_A(\theta)$, $v=u_B(-\theta)$ and use the coordinates of [two-pants sewing](<Sewing two pairs of pants from the asymptotic fields.md>), (4)–(9):
$$\begin{align}
a_e&=(u+v)/2,\quad b_e=(u-v)/2,\quad P_e=(p_A+p_B)/2,\quad \Delta_e=(p_A-p_B)/2,\\
L_e&=2\pi P_e,\qquad \tau_e=-2\log\overline{e^{a_e}},\qquad
k_e=P_e+b_e'-P_e e^{a_e}/\overline{e^{a_e}},\quad z_e=\bar b_e,\quad q_e=a_e-\bar a_e .
\end{align}$$
These are defined before matching. The two original leg potentials add to
$$
\tfrac12\tau_e\delta L_e+\oint k_e\delta q_e\,\mathrm d\theta+2\pi\Delta_e\delta z_e+\delta B_e,\qquad B_e=-\tfrac12\oint a_e b_e'\,\mathrm d\theta-L_e\tau_e/2 . \tag{14}
$$
Indeed the sum before integrating by parts is $\oint[(P_e+b_e'/2)\delta a_e+(\Delta_e+a_e'/2)\delta b_e]$. Use $\delta\log\overline{e^{a_e}}=\overline{e^{a_e}\delta a_e}/\overline{e^{a_e}}$. The constraints $k_e=0,\Delta_e=0$ are the common-frame stress matching conditions in an invertible multiplier basis. They translate precisely the mean-zero $q_e$ and constant $z_e$. No two edges use the same half-edge; their constraint systems therefore form a direct product even when the two half-edges are on the same vertex. This proves order independence, including self-sewing. No symmetry factor occurs for labelled legs.

For a connected stable surface with $2g-2+n>0$, there are $V=2g-2+n$ pants and $E=(3V-n)/2=3g-3+n$ internal edges. Every output lifts: for example choose $q_e=z_e=0$ on all pairs and keep the prescribed external fields. The kernel is exactly the product of the interface directions. Thus the real quotient is
$$
 \left(\prod_{i=1}^{n}\mathcal E_i\right)\times
 \left(\prod_{e=1}^{E}T^*\mathbb R_{>0}\right),\qquad
 \mathfrak b=\sum_i\delta\vartheta_i+\tfrac12\sum_e\delta\tau_e\wedge\delta L_e,
\qquad \vartheta_i=\tfrac14\oint(u_i'+2p_i)\delta u_i\,\mathrm d\phi_i . \tag{15}
$$
For a local generating family before matching one may sum (11) of the two-pants calculation over edges with independent output pairs. Surfaces already sewn can be used as inputs by leaving their old internal pairs untouched. Cylinders on legs act by the separate [unit and transport rule](<The cylinder action on a pair of pants.md>), (8); a cylinder is not a trivalent vertex.

The physical variation frees the paired rates, not the external sources. On a matching path the original sum of actions plus $\int H_{\rm removed}\,\mathrm dt_{\rm phys}$ equals the output action in $\Theta^{\rm free}$ plus the endpoint of $2\ell\sum_\sigma\sigma\sum_e B_{e,\sigma}/\kappa^2$. Here $H_{\rm removed}=\kappa^{-2}\sum_{e,\sigma}\oint(m_{e,*,\sigma}+1)\,\mathrm d\theta$ at equal stresses. This is a comparison of first-order trial histories. The common external Hamiltonian in all channels is
$$
 H=\frac1{2\kappa^2}\sum_{i,\sigma}\left[2\pi(1+p_{i,\sigma}^2)+\oint(q_{i,\sigma}')^2\,\mathrm d\phi_i\right] . \tag{16}
$$
It vanishes with no ends. Neither change of origin in (2) nor a change of internal decomposition changes (16). The relative endpoints here are between reduced polarizations; the ADM comparison retains its separate lifted-patch endpoint.

## 5. Arbitrary changes of decomposition

### A finite set of rules

Use the connectivity theorem for the pants graph of a compact oriented surface: [Hatcher, *Pants Decompositions of Surfaces*, arXiv:math/9906084v1, PDF and printed pp. 1–3, Fig. 1 and the theorem on p. 3](https://arxiv.org/pdf/math/9906084v1#page=1). Keep the oriented marking and external angle coordinates fixed; a change of pants decomposition is not an arbitrary outer reparametrization. Applied to the compact core, the moves replace one curve inside a four-holed sphere (intersection two) or a one-holed torus (intersection one). The theorem concerns curve systems, not parametrized ends. To use it on the marked variables:

1. Cut temporarily at all ports of the move. Label the two pant partners and the chosen crossing arc, or the closing letter of the handle. Relabel the four ports in (5) for the desired partition. Curves with extra winding require the corresponding lifted change of origin on the cut. In the cut pants the simple connecting arcs are fixed up to isotopy with sliding endpoints; the remaining integer turns are in the collar. On the sphere the two choices of pairing across it are accounted for by the two partner choices. On the handle use $B\mapsto BA^k$, leaving $C$ fixed. Both a positive $k$-turn bridge on the sphere and this change on the handle use the pretransformation $s\mapsto s+kx$ with primitive $-kx^2/4$.
2. Apply (5) or (11)–(12), including each $d_i$. If the marking uses different feet, a shift of one reference foot by $a l$ in its positive orientation adds $a l$ to the adjacent displacement or subtracts $a l$ from the true-end mean. A change to the other foot or a full lift has $a\in\tfrac12\mathbb Z$. In length polarization its old-minus-new primitive is $-a l^2/4$. Handle quarter-period offsets for the stated lift are already included in (12)–(13). A relabelling merely permutes the corresponding entries.
3. Restore the port pairings. Add the shifts on the two incident sides to each spectator twist, identifying their length variables. This is exactly (2) applied before the sewing formula (14), hence fusion commutes with sewing on these ports. The rule works if two ports of the same block are paired with one another. No extra determinant or symplectic factor is introduced.

Consequently all the transformations are finite-dimensional on the lengths, twists and external means, with the identity on the external oscillators up to relabelling. This does not mean that the final external stress functions determine the core. The internal pairs in (15) and the marking are indispensable. Nor is fusion a consequence of the abstract cylinder action alone: the hyperbolic geometry of a marked pant, specifically the metric content of the right-angled hexagons, supplied (4) and the closing letter in §3. For instance, composing a candidate fusion with $t\mapsto t+g(y)$ for an arbitrary smooth $g$ preserves the reduced symplectic form, the outer cylinder actions and (16). It changes the reading of a specified lifted perpendicular. The marking and its measurement rule remove precisely this kind of ambiguity.

### Direct evaluation from a marked graph

One need not search the pants graph to evaluate a specified target marking. For each pant of lengths $a,b,c$ take $A=D_a$, $B=H D_{-b}H^{-1}$, $C=(AB)^{-1}$, using the matrix $H$ of §3 with $r=\cosh(h/2),g=\sinh(h/2)$ and the perpendicular length $h$ between the $a,b$ axes. Indeed $\operatorname{tr}(AB)/2=\cosh(a/2)\cosh(b/2)-\cosh h\sinh(a/2)\sinh(b/2)=-\cosh(c/2)$. Put the selected foot at height one in each oriented port frame. In these frames the transition from side $B$ to side $A$ of a sewn cuff is $z\mapsto-e^{-\tau}/z$, since the signed log heights have sum $-\tau$. Compose along a spanning tree and retain a closing matrix for every remaining edge, including loops.

The words for the target curves now give $2\cosh(L'/2)=|\operatorname{tr}M|$. Use the marked arcs to select neighboring axis lifts; with the target axis vertical the log height of the foot from endpoints $a',b'$ is $\tfrac12\log|a'b'|$. Take the two heights in a single oriented frame and subtract as in two-pants sewing (14). Repeating on the external axes gives (2). This finite construction uses the input lengths, twists and topological words. It also fixes which lifts an elementary-move path must reproduce; taking the nearest image instead would give a different operation. Once the map is known, integrating the closed difference of (1) from a marked reference along a straight segment in the old length–twist chart gives the graph primitive up to a constant. The segment stays in the positive-length domain. The move formulas below avoid differentiating a long matrix word.

### A generator for any path, even through folds

For a move $P\to Q$ let $\Phi_{PQ}$ denote its full map. On its graph the primitive (3) can be evaluated directly from the input by
$$
 W=W_0-\tfrac12\int_0^s t(x,v)\,\partial_v y(x,v)\,\mathrm dv,
 \qquad W_0=0\ \text{for A},\qquad W_0=c^2/16\ \text{for S}. \tag{17}
$$
Equation (17) follows by integrating (3) at fixed $x$ and port lengths, starting at the aligned inner feet. It is smooth through $s=0$. For a sequence $P_0,\ldots,P_N$ evaluate successive data $Z_{j+1}=\Phi_{P_jP_{j+1}}Z_j$. The sum $\sum_j W_{P_jP_{j+1}}(Z_j)$ has differential $\Theta_{P_0}-\Phi^*\Theta_{P_N}$ by cancellation of intermediate potentials. Alternatively sum the mixed generating families $K-\eta y/2$ and marking corrections, making every replaced intermediate length stationary. The two incident derivatives give its outgoing and incoming twists with opposite signs, including all port corrections accumulated while it was a spectator. Unchanged lengths are identified. This construction does not assume that the full list of initial and final lengths is a coordinate system on the graph.

There is also one generating functional with independent boundary data on the two decomposed sides. Use (17) with the true-end correction after (3) to form $W^{\rm free}$ for the whole path. Let $Z$ be the input reduced coordinates, $\hat Z=\Phi(Z)$ and $Z_o$ independent output coordinates. In the affine fields $(L,\tau,l,r,q)$ define
$$
 \mathcal G(Z,Z_o)=W^{\rm free}(Z)+\Theta_Q^{\rm free}(\hat Z)[\hat Z-Z_o] . \tag{18}
$$
The bracket evaluates the one-form on the coordinate difference. For each internal pair the residual $\Theta_P^{\rm free}-\Theta_Q^{\rm free}(Z_o)-\delta\mathcal G$ contains
$$
 \tfrac12\big[(\hat\tau-\tau_o)\delta L_o+(L_o-\hat L)\delta\hat\tau\big].
$$
The outer pair gives the same expression with $(\tau,L)$ replaced by $(l,r)$. The oscillator residual is $\tfrac14\oint(\hat q'-q_o')(\delta\hat q+\delta q_o)\,\mathrm d\phi$, so testing $\delta q_o$ gives $q_o=\hat q$ by zero mean. Since $\Phi$ is invertible, the zero set is exactly $Z_o=\Phi(Z)$.

Finally let $D_P,D_Q$ denote the original lists of *unmatched* pant fields. The projection $R_P$ defined by (14) keeps $(L_e,\tau_e)$ at all pairs and the true-end variables, and forgets $(q_e,k_e,z_e,\Delta_e)$; define $R_Q$ similarly. Then
$$
\boxed{\quad \mathcal F(D_P,D_Q)=\sum_{e\in P} B_e(D_P)+
\mathcal G(R_PD_P,R_QD_Q)-\sum_{e\in Q} B_e(D_Q) .\quad} \tag{19}
$$
Subtracting $\delta\mathcal F$ from the original input minus output potentials leaves the residual of (18) and the opposite signed copies of $\oint k_e\delta q_e+2\pi\Delta_e\delta z_e$ from (14). The zero locus therefore imposes both sets of matching equations and precisely the fusion map, leaving the two sets of interface representatives arbitrary. There is no need to solve a new spatial Einstein problem for a different graph.

### Relations and normalization

Each move was obtained by remeasuring the same marked hyperbolic structures. A return to the same curves, feet and lifts on the same marked surface is the identity map. A path returning only the abstract graph need not be, as §3 shows. For two paths inducing exactly the same marked change, their graph primitives differ by at most a constant: (3) holds with all lengths varying and the coordinate space is connected. If needed, choose one reference marked structure with all its chart descriptions and subtract the value of each edge primitive there. Then path sums agree exactly for chart changes on that marked space. This normalization need not be local in the graph or invariant under mapping classes.

For the planar pentagon the aligned local normalization already gives zero. Number the five external boundaries cyclically, $i\in\mathbb Z/5$, and let $e_i$ surround $i,i+1$. In the decomposition $(e_i,e_{i+2})$ apply the A-move with ports $(i,i+1,i-1,e_{i+2})$. The next ordered pair is $(e_{i+2},e_{i-1})$, with the first twist increased by $d_4$. Choose all lifts from the double of a right-angled decagon with alternating boundary and perpendicular sides. The five decompositions at that reflection configuration have aligned feet (the two choices of paired feet differ by a simultaneous half-turn). If $p_i$ is the perpendicular side between outer sides $i,i+1$, the cut $e_i$ doubles the common perpendicular from $p_{i-1}$ to $p_{i+1}$. Fix the same endpoint of each outer side throughout. This gives matching lifts on the five flips. Any remaining half- or full-turn discrepancy is discrete and vanishes at this reflection configuration, hence vanishes throughout. Every local primitive vanishes there. The path of five flips returns the same marked diagonals and origins, so the derivative of the sum vanishes and its value is zero throughout. This argument permits the outer lengths to vary.

The accompanying [reference calculation](<checks/marked_fusion.py>) evaluates both moves and (17). It checks the full differential for positive, negative and zero twist, the inverse A-move, the five-holed-sphere pentagon with changing spectator twist, and the lifted fourth power of S. These are classical relations. No assertion about a quantum integration measure, operator ordering, or phases of quantum fusion kernels follows from the endpoint normalization.
