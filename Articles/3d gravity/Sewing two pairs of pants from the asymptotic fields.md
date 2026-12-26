# Sewing two pairs of pants from the asymptotic fields

Take one leg on each of two marked pairs of pants $A,B$. Use $\phi_A=\theta$, $\phi_B=-\theta$ on the two legs and write $\overline{g}=(2\pi)^{-1}\oint g\,\mathrm d\theta$. In each real AdS factor the internal length and signed displacement of the resulting four-holed sphere are
$$
\boxed{\qquad L=2\pi p_A=2\pi p_B,\qquad
\tau=-2\log\overline{\exp\!\big[(u_A(\theta)+u_B(-\theta))/2\big]} .\qquad} \tag{1}
$$
The $u_i$ are the original periodic free fields of the two pants, including their constants. The formula holds on the stress matching surface. The exponential in (1) is a density of weight one under the common relabelling. Its integral retains the displacement of the two marked origins even when the interface fields are far from constant.

## 1. The input and the change of clocks

Use the [fixed-frame Einstein problem on marked surfaces](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–3, and the [cylinder action on a pair of pants](<The cylinder action on a pair of pants.md>), §§1–3. At $\Lambda=-\lambda=-\ell^{-2}$, $\kappa^2=16\pi G$, the off-shell action for either input is
$$\begin{align}
\kappa^2 S&=\lim_{R\to\infty}\left[\int_{M_R}(R[g]+2\lambda)\varepsilon_g+
\sum_i\int_{\Gamma_{i,R}}(2\lambda R^2-\mathcal B_i)\,\mathrm du_{\rm clock}\,\mathrm d\phi_i\right],\\
g&=\xi^{-2}b_0+C,\quad b_0=-\lambda\,\mathrm du_{\rm clock}^2+2\,\mathrm du_{\rm clock}\,\mathrm d\xi+\mathrm d\phi^2,\qquad
\mathcal B=C_{ab}b_0^{a\xi}b_0^{b\xi}+\lambda b_0^{ab}C_{ab} .
\end{align}$$
The frame is fixed, $\xi=1/\rho$ increases inward, $\mathrm d\xi\wedge\mathrm d\phi_i>0$, and all smooth components of $C$ may vary. The caps have $u_{\rm clock}=t+\beta\xi$, $0<\lambda\beta<2$. The outward potential cancels the wall variation without a tangential integration by parts. There is no added joint action. The first-order spatial reduction keeps independent momentum and the cap potential $\kappa^{-2}(\int p^{ij}\delta h_{ij}+\delta G^{\rm sub})$, $G=2\int\sqrt h\,\operatorname{tr} K$. Use the [marked proper quotient](<Global realization and connected fibers of the AdS constraint map.md>) at $\lambda+\det K^i{}_j>0$. We use only the two pants as inputs, not the internal part of the four-holed-sphere form.

In one real factor the three legs of a pant have independent coordinates $(p_i,f_i)$, $p_i>0$, $f_i\in\mathcal D=\widetilde{\mathrm{Diff}}^+(S^1)$. Their origins are fixed by chosen perpendicular seams of the compact core. In particular there is no quotient by translations of either of the two feet about to be joined. With primes here in each leg's own increasing argument,
$$\begin{align}
u_i&=\log f_i'+p_i(f_i-\phi_i),\qquad j_i=p_i+u_i',\qquad m_i=j_i^2-2j_i',\\
\vartheta_i&=\tfrac14\oint (u_i'+2p_i)\delta u_i\,\mathrm d\phi_i,\qquad \mathfrak b_i=\delta\vartheta_i . \tag{2}
\end{align}$$
All smooth periodic $u_i$ occur. The lifts are recovered from $v_i=e^{p_i(f_i-\phi_i)}$ by $v_i'+p_i v_i=p_i e^{u_i}$ with the unique positive periodic solution. The gravitational form is $2\ell\sum_\sigma\sigma\mathfrak b_\sigma/\kappa^2$, $\iota_{X_H}\Omega=-\delta H$.

Keep the four external clocks. Replace the independent rates at the two removed ends by the rate $h$ of their common label. In each factor the original parameters $V=Y+\sigma F/\ell$ are $h(\theta)$ at $A$ and $-h(\theta)$ at $B$ in the indicated pairing. With no interface charge their generator in the real form is
$$
J[h]=\tfrac14\oint h(\theta)\,[m_A(\theta)-m_B(-\theta)]\,\mathrm d\theta . \tag{3}
$$
This uses the end contraction $\iota_{\Delta f=V f'}\mathfrak b_i=-\tfrac14\delta\oint V m_i$. The two vacuum shifts cancel, as do the Schwarzian central terms. Varying the common rates imposes $J=0$; the allowed variations include the constant rate. The change to arbitrary common multipliers is the sewing prescription, not a gauge choice for six physical future clocks.

## 2. Matching in the original free fields

From now on all primes are in $\theta$. Reflect just the argument of the second free field:
$$\begin{align}
u&=u_A(\theta),\qquad v=u_B(-\theta),\qquad a=(u+v)/2,\qquad b=(u-v)/2,\\
P&=(p_A+p_B)/2,\qquad \Delta=(p_A-p_B)/2,\qquad s=P+b' .
\end{align}$$
In particular $v$ is not the free field constructed from the folded lift $-f_B(-\theta)$. The currents are $j_A=s+a'+\Delta$, $j_B(-\theta)=s-a'-\Delta$. The derivative in $m_B(-\theta)$ has the opposite sign, so
$$
m_A(\theta)-m_B(-\theta)=4\big[(a'+\Delta)s-s'\big]. \tag{4}
$$
Matching implies $s'=(a'+\Delta)s$. Since $\bar s=P>0$, $s$ never vanishes, and periodicity forces $\Delta=0$. The full set of equations becomes
$$
p_A=p_B=P,\qquad s=P n,\qquad n=\frac{e^a}{\overline{e^a}} . \tag{5}
$$
The common infinitesimal relabelling gives $\delta_h a=h'+(a'+\Delta)h$, $\delta_h b=sh$. Thus $\delta_h e^a=(he^a)'$ on (5). The two invariant data are $P$ and $R=\log\overline{e^a}$. For now use the coordinates $L=2\pi P$, $\tau=-2R$; §4 fixes the normalization by the marked geometry.

The complete matched family is
$$\begin{align}
g(\theta)&=\theta+b(\theta)/P,\qquad g'=n>0,\\
u_A(\theta)&=\log g'+P(g-\theta)-\tau/2,\\
u_B(-\theta)&=\log g'-P(g-\theta)-\tau/2 . \tag{6}
\end{align}$$
Here $g$ is an arbitrary real lift, transformed by $g\mapsto g\circ h$ for a finite $h\in\mathcal D$. The group acts freely and transitively on the $g$ coordinate. In particular $g=\mathrm{id}$ is a global section, not an assumption of homogeneous input fields. If $g=\theta+\epsilon\sin n_0\theta$, $0<|n_0\epsilon|<1$ with $n_0$ a positive integer, then $-(\bar u+\bar v)=\tau-2\overline{\log g'}>\tau$. Simply keeping the two original free-field means would give a gauge-dependent answer.

## 3. Separating the canonical pair before imposing the constraints

The input one-form on the two legs is
$$\begin{align}
\vartheta_{AB}&=\tfrac14\oint\big[(u'+2p_A)\delta u+(-v'+2p_B)\delta v\big]\mathrm d\theta\\
&=\oint\big[(P+b'/2)\delta a+(\Delta+a'/2)\delta b\big]\mathrm d\theta\\
&=\oint s\,\delta a\,\mathrm d\theta+2\pi\Delta\,\delta\bar b-\tfrac12\delta\oint a b'\,\mathrm d\theta . \tag{7}
\end{align}$$
All integrations by parts here are on periodic fields, including for varying $p_A,p_B$. Introduce
$$
q=a-\bar a,\qquad k=s-Pn,\qquad z=\bar b .
$$
Both $q$ and $k$ have mean zero. The coordinates $(L,\tau,q,k,z,\Delta)$ are global on $P>|\Delta|$: recover $a=q-\log\overline{e^q}-\tau/2$, then integrate $b'=k+P(n-1)$ with mean $z$. This construction does not require $s$ to be positive off the constraint surface. Since $\overline{n\delta a}=\delta R$ and $\bar k=0$, (7) becomes
$$
\boxed{\quad \vartheta_{AB}=-\tfrac L2\delta\tau+\oint k\,\delta q\,\mathrm d\theta+2\pi\Delta\,\delta z-\tfrac12\delta\oint a b'\,\mathrm d\theta .\quad} \tag{8}
$$
The two constraints are precisely $k=0$ and $\Delta=0$. In fact the change of multipliers is nonsingular on the whole product. Inserting $s=k+Pn$ in (4) gives
$$\begin{align}
J[h]&=\chi[w,w_0]=\oint w k\,\mathrm d\theta+2\pi w_0\Delta,\\
w&=(1-\mathrm{mean})\big[h'+(a'+\Delta)h\big],\qquad w_0=P\overline{n h} . \tag{9}
\end{align}$$
For prescribed mean-zero $w$ and real $w_0$, put $nh=w_0/P+t$, $\bar t=0$. Then
$$
(\partial_\theta+\Delta)t=n(w-\overline{nw})+\Delta(w_0/P)(n-1).
$$
The right hand side has zero mean. The operator is invertible on this space for all real $\Delta$, including zero, by its Fourier multipliers $i m+\Delta$, $m\ne0$. This proves smooth invertibility of (9). At fixed $w,w_0$ the generators $\chi$ strongly commute and translate $q,z$ by $w,w_0$. The field-dependent change of basis preserves the gauge distribution on the constraint surface, not the off-shell group law.

Taking the curl of (8) and restricting to (5) leaves
$$
\mathfrak b_{AB}|_{J=0}=\tfrac12\delta\tau\wedge\delta L . \tag{10}
$$
The kernel on the two legs is exactly the $q,z$ directions. An independent normalization check uses (2): $L=\pi(p_A+p_B)$ generates $\delta_L u_A=\delta_L u_B=1$, so (1) gives $\delta_L\tau=-2$. The opposite constant shifts are null on the matching surface; the equal shifts are not. The quotient of the full pants product in one real factor is the product of the four original external funnels with $T^*\mathbb R_{>0}$, with base $L$ and cotangent momentum $\tau/2$. There are no cross terms with the external lengths. This agrees with the internal term in (9) of the marked-surface calculation.

### A generating functional on independent input and output data

Take independent $L_o>0,\tau_o\in\mathbb R$ on the candidate output, with the external legs identified. Put $E=e^{a+\tau_o/2}$ and
$$
\mathcal F=-\tfrac12\oint a b'\,\mathrm d\theta+L_o\left(\overline E-1-\tfrac{\tau_o}2\right) . \tag{11}
$$
Direct variation using (7) gives
$$\begin{align}
\vartheta_{AB}-\tfrac{\tau_o}2\delta L_o-\delta\mathcal F
&=\oint\left(s-\frac{L_o}{2\pi}E\right)\delta a\,\mathrm d\theta+\Delta\oint\delta b\,\mathrm d\theta\\
&\quad+(1-\overline E)(\delta L_o+\tfrac{L_o}2\delta\tau_o).
\end{align}$$
Its zero locus as a one-form on the ambient product gives $\Delta=0$, $s=L_o E/(2\pi)$, $\overline E=1$. Averaging fixes $L_o=2\pi P$ and the normalization fixes $\tau_o=-2R$. Conversely these conditions are (5) and the output map. This is a local generating functional for the reduction relation, not an extra interface action. On the graph it evaluates to
$$
\mathcal F_*=-\tfrac12\oint a b'\,\mathrm d\theta-L\tau/2 . \tag{12}
$$
The original potential need not be basic; it is the potential after this endpoint correction that descends in the length polarization.

## 4. The marked sign and origin of the twist

Recovering the lifts in (6) gives
$$
f_A(\theta)=g(\theta)-\frac{\tau}{2P},\qquad f_B(-\theta)=-g(\theta)-\frac{\tau}{2P} . \tag{13}
$$
In the upper half-plane a point $X$ on the ideal circle projects normally onto the vertical axis at height $|X|$. With the chosen perpendicular foot at height one, $P f_i$ is thus the signed axis arclength of the projected point measured from that foot in the leg's own direction. The period is $2\pi P$, in curvature $-1$ units.

Take a collar coordinate $v_c$ increasing from the $B$ core to the $A$ core, and $x_c$ of period one with $\mathrm dv_c\wedge\mathrm dx_c>0$. The common axis coordinate $S=L x_c$ increases with the positive angle of $A$ and against that of $B$. If $S_A,S_B$ are the two chosen lifted feet, matching like-labelled projections means
$$
S=S_A+P f_A(\theta)=S_B-P f_B(-\theta) .
$$
By (13) there is one such identification for the entire circle, with
$$
S_A-S_B=-P[f_A(\theta)+f_B(-\theta)]=\tau . \tag{14}
$$
The positive pullback $x_c\mapsto x_c+\tau\eta(v_c)/L$ of the surface calculation, $\eta$ increasing from zero to one, keeps the $B$ development fixed and moves the $A$ foot by $+\tau$. This fixes the sign independently of (10). At $\tau=0$ the chosen lifts of the feet coincide, excluding an arbitrary length-dependent shift of the momentum. Gluing the two cores along this axis is smooth in $\mathrm dv_c^2+\cosh^2 v_c\,\mathrm dS^2$. Conversely cutting the marked four-holed sphere in this channel recovers the two cores; their hexagons are fixed by the cuff and external lengths. Equation (6) then realizes every $L>0,\tau\in\mathbb R$ and all the original external fields.

Changing only $f_A$ by $2\pi$ shifts $\tau$ by $-L$, whereas the common interface turn shifts $f_A,f_B$ by opposite full turns and leaves $\tau$ invariant. Changing to the other perpendicular foot on a pant changes the convention by a half-period. We keep the feet and lifts fixed and do not take $\tau$ modulo $L$. The input required in (1) is the full marked leg, not just its Virasoro stress.

### Interpretation by the cylinder groupoid

The same reduction can be taken in two stages. Put $x=f_A$, $y=-f_B(-\theta)$. The two unfurled lift potentials $\lambda_{p_i}(f_i)$ of [cylinder sewing](<Classical sewing of two AdS cylinders.md>), (9), sum to $\lambda_{p_A}(x)-\lambda_{p_B}(y)$. The common translation of $x,y$ has moment map $\pi(p_A^2-p_B^2)/2$ and commutes with (3). Its zero level and quotient give the cylinder $[P,x,y]$. On the final matching surface this translation is already an interface direction: $x'=y'$ and a simultaneous shift by one has infinitesimal label $h=1/x'$. No additional quotient is being taken.

The remaining condition is equality of source and target stress. In the cylinder coordinates of [the action on pants](<The cylinder action on a pair of pants.md>), (5), it selects the isotropy arrows $(P,q_*,q_*,d)$, not just the units. Changing the common label conjugates these arrows, replacing the base $q_*$ and preserving
$$
d=\overline{u_x-u_y}=P(x-y)=-\tau .
$$
Indeed on $x-y=$ constant the derivative terms in $u_x-u_y$ cancel. Conjugation is transitive on the base at fixed $P$ by the cylinder multiplication law. The remaining form $\pi\delta P\wedge\delta d$ is (10). Equating an isotropy arrow with the unit would impose $d=0$ and lose the twist. In the section $g=\mathrm{id}$ this auxiliary cylinder has constant Liouville readings $A_{\rm cyl}=\log[\cosh(\tau/2)/P]$, $D_{\rm cyl}=-P\tanh(\tau/2)$.

## 5. A measurement across the seam

A check insensitive to the choice of interface labels uses two outer axes, one on each pant, whose common perpendiculars to the sewn cuff define the chosen feet. Write their distances to the cuff as $h_A,h_B$. They are fixed by lengths: for the chosen outer length $l_i$ and the other outer length $l_i'$ on pant $i$, the right-angled hexagon gives
$$
\cosh h_i=\frac{\cosh(l_i'/2)+\cosh(l_i/2)\cosh(L/2)}{\sinh(l_i/2)\sinh(L/2)} .
$$
Let $D_k$ be the distance between the lifted outer axes after moving the $A$ lift by $k$ positive deck translations of the internal cuff. In the hyperboloid model put $X(S)=(\cosh S,\sinh S,0)$ and $N=(0,0,1)$. The outer axes have unit spacelike normals
$$
N_A=\sinh h_A\,X(\tau+kL)+\cosh h_A\,N,\qquad N_B=\sinh h_B\,X(0)-\cosh h_B\,N .
$$
Their negative inner product is
$$\begin{align}
\cosh D_k&=\cosh h_A\cosh h_B+\sinh h_A\sinh h_B\cosh(\tau+kL),\\
\sinh\tau&=\frac{\cosh D_{+1}-\cosh D_{-1}}{2\sinh h_A\sinh h_B\sinh L} . \tag{15}
\end{align}$$
Thus $D_0$ alone loses the sign. The two marked winding classes distinguish it. The distances can be obtained from the cross ratios of the lifted axis endpoints: for disjoint axes $(a,b),(c,d)$ set $R=|(a-c)(b-d)/((a-d)(b-c))|$, then $\cosh D=(1+R)/|1-R|$ by taking the first axis to $(0,\infty)$. Endpoint cross ratios follow from the marked boundary determinants of §5 of the surface calculation, taking outer deck iterates to the fixed points. These are measurements in each real hyperbolic structure, not distances minimized over images. Reading them from spacetime chords requires the relevant branches to exist in the chosen development.

## 6. The four external clocks

Restore the two independent real factors with the same underlying marking. In the sewn variational problem take the external energy plus $2\ell\sum_\sigma\sigma J_\sigma[h_\sigma]/\kappa^2$, equivalently using (9) with arbitrary multipliers. The external energy commutes with these generators. For $i=1,\ldots,4$ the remaining legs, the reduced system is
$$\begin{align}
\Omega_{0,4}&=\frac{2\ell}{\kappa^2}\sum_\sigma\sigma\left[\tfrac12\delta\tau_\sigma\wedge\delta L_\sigma+\sum_i\delta\vartheta_{i,\sigma}\right],\\
H_{0,4}&=\frac1{2\kappa^2}\sum_{i,\sigma}\left[2\pi(1+p_{i,\sigma}^2)+\oint(u'_{i,\sigma})^2\,\mathrm d\phi_i\right],\\
S_{0,4}&=\int\mathrm dt\left\{\frac{2\ell}{\kappa^2}\sum_\sigma\sigma\left[\tfrac12\tau_\sigma\dot L_\sigma+\sum_i\vartheta_{i,\sigma}(\partial_t)\right]-H_{0,4}\right\}. \tag{16}
\end{align}$$
The two inner clocks of the original actions contribute $H_{\rm mid}=\kappa^{-2}\sum_\sigma\oint(m_{*,\sigma}+1)\,\mathrm d\theta$ at matched stress $m_*$. This depends on the representative, and the two original folded evolutions translate the matched stresses in opposite directions. On arbitrary matched paths in the original free potentials,
$$
S_A+S_B+\int H_{\rm mid}\,\mathrm dt=S_{0,4}+\left[\frac{2\ell}{\kappa^2}\sum_\sigma\sigma\mathcal F_{*,\sigma}\right]_i^f . \tag{17}
$$
Thus both the clock change and the polarization endpoint are needed. Subtract the latter for the displayed length polarization or fix the interface representative at the time ends in the original variation. The comparison to the ADM potential retains its separate lifted-patch endpoint. No bulk time equation, physical infinity at finite distance or independent seam wall has entered the sewing rule.

In particular $\{L_\sigma,\tau_{\sigma'}\}=\sigma\kappa^2\delta_{\sigma\sigma'}/\ell$, while $\dot L_\sigma=\dot\tau_\sigma=0$. The cuff is absent from the Hamiltonian, not from the physical symplectic form. The chiral lengths encode the closed length and inverse-deck normal boost $(L_++L_-)/2,(L_--L_+)/2$ in the conventions of the surface calculation. Neither boost nor a single open chord twist is the gluing displacement $\tau_\sigma$.
