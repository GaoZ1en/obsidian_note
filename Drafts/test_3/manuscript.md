# Null and non-null Hopf deformations of the eleven-dimensional AdS₃ product

We give three local families of solutions of eleven-dimensional supergravity deforming $\widetilde{\mathrm{AdS}}_3\times S^3_+\times S^3_-\times\mathbb R^2$. The spacelike and timelike families have eight real Killing spinors and one $\mathfrak d(2,1;\alpha)$ factor. A two-step null deformation with both spheres squashed has four real Killing spinors, whose squares generate the null translation. The equations force a common sphere squashing in the non-null flux sector considered here, not for arbitrary invariant flux: a tilted deformation provides a counterexample with two unequal, nonzero squashes. On the unquotiented space the compact M2 and M5 periods vanish; the nonzero conserved quantities computed below are their translation densities.

## 1. Conventions and seed

Use mostly-plus signature, $|F|^2=F_{MNPQ}F^{MNPQ}/4!$ and

$$
dF=0,\qquad d*F+\tfrac12 F\wedge F=0,\qquad
\operatorname{Ric}_{MN}=\tfrac12\langle\iota_M F,\iota_N F\rangle-\tfrac16 g_{MN}|F|^2 .
$$

For a form $\omega$, $\not\!\omega=\omega_{a_1\cdots a_p}\Gamma^{a_1\cdots a_p}/p!$. The supersymmetry connection is $\mathcal D_M=\nabla_M+(\Gamma_M\not F-3\not\!\iota_M F)/12$. Choose the oriented upper Clifford volume to act by $-1$. Orient the manifold by $v_0v_+v_-dy\,dx$, with $v_i$ the oriented volume three-forms (juxtaposition of differential forms denotes wedge product). The undeformed flat coordinates $x,y$ have length normalization $dx^2+dy^2$ in the seed. Set

$$
F^{(0)}=\sum_{i=0,+,-} A_i v_i^{(0)}dy,\quad
(A_0,A_+,A_-)=\left(\frac{2}{L},\frac{2}{R_+},\frac{2}{R_-}\right),\qquad A_0^2=A_+^2+A_-^2,
$$

where $L,R_+,R_-$ are the round curvature radii. Write $\lambda=(-1,1,1)$ for the signatures of the three volume forms. For a non-null Hopf presentation use $g_i=h_i+\sigma_i p_i^2$, $v_i=J_ip_i$, $dp_i=f_iJ_i$, where $J_i$ is the signed base volume form, $\sigma=(E,1,1)$ and $E=\pm1$ is the sign of the AdS fiber. The Gaussian curvature of $h_i$ is $\kappa_i$. At the seed, choose the Hopf action with $f_i^{(0)}=\sigma_i A_i$ and $\kappa_i^{(0)}=\lambda_i A_i^2$. This choice makes the three selected Hopf actions trivial on the same eight-dimensional seed summand. The opposite actions define the active $SL(2,\mathbb R)\times SU(2)_+\times SU(2)_-$ of that summand.

The Hopf curvature formulas used below follow from the torsion-free connection with $dp=fJ$: if $P$ is the unit fiber vector and $a,b$ are horizontal,

$$
\operatorname{Ric}(P,P)=\sigma\lambda f^2/2,\qquad
\operatorname{Ric}_{ab}=(\kappa-\lambda f^2/2)h_{ab},\qquad \operatorname{Ric}(P,a)=0.
$$

The round metric has $f^2=|\kappa|$. We use $f^2/|\kappa|$ as the squashing ratio: it equals the fiber length squared relative to the round metric with the same base.

## 2. Spacelike and timelike families

For $E=+1$ (spacelike) or $E=-1$ (timelike), take a real $\beta$ and $G=(1+E\beta^2)^{-1}>0$. Define $r=\sqrt G$, $c=\beta r$, $a_i=G^{1/6}A_i$. The complete fields are

$$
\begin{split}
g={}& G^{-1/3}\left(dx^2+dy^2+\sum_i h_i^{(0)}\right)+G^{2/3}\sum_i \sigma_i(p_i^{(0)})^2,\\
p_i={}&G^{1/3}p_i^{(0)},\quad J_i=G^{-1/3}J_i^{(0)},\quad X=G^{-1/6}dy,\quad Y=G^{-1/6}dx,\\
F={}&\sum_i a_i J_ip_iX+\beta\,d(p_0p_+p_-).
\end{split}
$$

Thus $f_i=\sigma_i r a_i$, $\kappa_i=\lambda_i a_i^2$ and all three squashing ratios equal $G$. The timelike branch requires $|\beta|<1$; no timelike duality is needed. At $\beta=0$ both fields return to the seed. A common squashing does not impose equality of the base radii.

**Why the equations impose equality in this sector.** Keep all three $f_i,\kappa_i$ independent and allow the flux

$$
F=\sum_i a_i J_ip_iX+\sum_{i=0}^2(-1)^i b_i J_i p_jp_k,\qquad j<k,\quad \{i,j,k\}=\{0,1,2\},
$$

where $1=+$ and $2=-$. Bianchi holds and $F\wedge F=0$: any distinct flux monomials share at least one form. The $YY$ and $XX$ equations give $|F|^2=\sum_i\lambda_i a_i^2=0$, hence $\sum_i\lambda_i b_i^2=0$. In this normalization the vertical Einstein equation, after dividing by $\sigma_i$, reads $\lambda_i f_i^2/2=\lambda_i(a_i^2-Eb_i^2)/2$, while the horizontal equation is $\kappa_i-\lambda_i f_i^2/2=\lambda_i(a_i^2+Eb_i^2)/2$. The only Maxwell condition is $\sum_i\lambda_i b_i f_i=0$ (the derivative of the dual of the second flux sum is proportional to $J_0 J_+ J_-XY$). Off-diagonal contractions vanish. In particular,

$$
f_i^2=a_i^2-Eb_i^2,\qquad \kappa_i=\lambda_i a_i^2,\qquad
\sum_i\lambda_i f_i^2=0.
$$

Two orthogonal real null vectors in signature $(-++)$ are collinear. Thus $b_i=\beta f_i$ for nonzero $f$, and $f_i^2/a_i^2=G$ on all three Hopf factors with $a_i\ne0$. The displayed solution selects the seed-connected signs.

## 3. Lightlike family

First squash the spheres without warping AdS. Take $t\in\mathbb R$, $s=(1+t^2)^{-1}$. In this section $X=s^{-1/6}dy$, $Y=s^{1/3}dx$; $p_\pm=s^{1/3}p_\pm^{(0)}$, $J_\pm=s^{-1/3}J_\pm^{(0)}$ and $v_\pm=J_\pm p_\pm$. Use

$$
\begin{split}
g_1={}&s^{-1/3}\left(g^{(0)}_{\rm AdS}+dy^2+\sum_{i=\pm}h_i^{(0)}\right)+s^{2/3}\left(dx^2+\sum_{i=\pm}(p_i^{(0)})^2\right),\\
a_0={}&s^{2/3}A_0,\quad a_\pm=s^{1/6}A_\pm,\quad a=s^{1/6}A_0=2/L_1,\quad L_1=s^{-1/6}L,\\
f_\pm={}&\sqrt{s}\,a_\pm,\quad h=-t a_0,\quad U=p_+p_-,\quad W=dU=f_+J_+p_--f_-J_-p_+,\\
F_1={}&a_0 v_0 X+I,
\qquad I=\sum_{i=\pm}a_i v_i X-t YW+hJ_+J_- .
\end{split}
$$

Here $v_0$ is the volume form of the rescaled round AdS metric, with sphere base curvatures $a_\pm^2$. In particular $f_+^2+f_-^2=a_0^2$, and $a^2=a_0^2(1+t^2)=a_+^2+a_-^2$. The two ratios are $s$. The Maxwell coefficients, in a common signed basis, reduce to $t\sum f_i^2+a_0 h=0$ and $h f_i+a_0 t f_i=0$. The norm is $3t^2a_0^2$; the two flat contractions are $t^2a_0^2$ and the AdS contraction is $-a_0^2g_{1,\rm AdS}$. The sphere contractions are $a_i^2+t^2f_j^2$ on fiber $i$ and $a_i^2+t^2 f_i^2+h^2$ on its horizontal plane ($j\ne i$). These give the Hopf Ricci tensors and $-a^2g_{1,\rm AdS}/2$ with no mixed stress. Bianchi follows from the invariant forms.

Choose a nonzero null Killing vector $N$ of the active round AdS $\mathfrak{sl}_2$ in §1. Set $\eta=g_{1,\rm AdS}(N,\cdot)$, $\chi=\iota_N v_0=*_{3}\eta$ and use the chirality $d\eta=-a\chi$. For $b\in\mathbb R$ the null branch is

$$
g_2=g_1-b^2\eta^2,\qquad F_2=F_1+b\big[d(\eta U)+h\chi XY\big].
$$

Locally one can choose $(z,u,v)$ with $N=\partial_v$, $g_{1,\rm AdS}=L_1^2z^{-2}(dz^2-2du\,dv)$, so $g_{2,\rm AdS}$ acquires $-b^2L_1^4 z^{-4}du^2$. Its Ricci tensor is $-a^2g_{2,\rm AdS}/2+b^2a^2\eta^2$; the determinant and the Hodge action on $\eta,\chi$ are unchanged. A round AdS boost rescales $N$, relating all nonzero warp magnitudes locally, and reversal of both null coordinates flips $N$ in this patch. A fixed global normalization or quotient may prevent these identifications.

To check the flux equations, write the extra flux as $b(\chi P+\eta Q)$, $P=-aU+hXY$, $Q=-W$. With internal orientation $v_+v_-XY$, $*_8P=-aJ_+J_-XY+hU J_+J_-$ and $*_8Q=(f_+p_+J_-+f_-J_+p_-)XY$. Bianchi follows from $d\chi=0$. Since $(\chi P+\eta Q)^2=0$ as a wedge square and $*_3\chi=-\eta$, the Maxwell residual reduces to $d*_8P+IQ=0$ and $a*_8P+d*_8Q+IP=0$. The first vanishes termwise; the second is $(-a^2+f_+^2+f_-^2+h^2)J_+J_-XY=0$. The flux norm and internal stress are unchanged because $\eta,\chi$ are null. The only possible mixed stress is proportional to $(a_0h+t\sum f_i^2)\eta Y=0$. The extra AdS stress is $b^2(|P|^2+|Q|^2)\eta^2/2=b^2a^2\eta^2$. These equations hold for finite $b$, not just to linear order. The four-supercharge stratum below has $bt\ne0$; the single null shift at $t=0$ leaves the spheres round and is not used for that count.

With this minimal null flux ansatz the equality is also necessary. Keep the coefficients in $F_1$, $h$, and $f_\pm$ independent and write $K^2=f_+^2+f_-^2$. The flat equations give $t^2 K^2=-a_0^2+a_+^2+a_-^2=|F_1|^2/3$, hence $h^2=t^2 K^2$. Maxwell gives $h=-ta_0$ (nonzero sphere curvatures) and $tK^2+a_0h=0$. For $t\ne0$ this implies $K^2=a_0^2$. The sphere equations then give $\kappa_i=a_i^2=(1+t^2)f_i^2$, independently for each sphere. Adding the pure-null flux with the metric above leaves these equations unchanged; it modifies only the null component once the mixed equation is imposed.

## 4. Killing spinors

### Non-null case: exact count without duality

In this subsection use $X,Y$ also for the gamma matrices of the corresponding one-forms. Set $P_i=\not p_i$, $U_i=\not J_i$, $V_i=P_i U_i$, $T=P_0P_+P_-$ and $H=XT$. Then $H^2=E$, $V_i^2=-\lambda_i$, and $\mathcal A=\sum_i a_i V_i$ is nilpotent of rank 16. In fact $\mathcal A^2=0$ and an anticommutator with any $V_i$ is a nonzero scalar. The flux is $\not F=\mathcal A(X+cT)$. Put $Q=r+X-cT$ and $S=X+cT-r$. In a fiber-invariant base frame let $M_M=\mathcal D_M-E_M$, where $E_M$ is the frame derivative (the subscript $P_i$ denotes derivative along the unit fiber). Along $X$ and the fibers,

$$
M_X=\frac{\mathcal A(2-cH)}{12},\qquad
M_{P_i}=-\frac{a_i U_i Q}{4}+\frac{\sigma_i P_i\mathcal A(X-2cT)}{12} .
$$

Taking their commutator gives $-a_i U_i\mathcal A[(4-Ec^2)X+3cT]/72$. The frame vectors commute and the matrix coefficients are constant. Moving $\mathcal A$ to the right gives an invertible factor, since the resulting bracket squares to $(1-Ec^2)(16-Ec^2)$ and $1-Ec^2=r^2>0$. Thus every Killing spinor satisfies $\mathcal A\epsilon=0$, with no assumed fiber invariance.

On $\ker\mathcal A$, the horizontal operators in an oriented frame $(u_i,v_i)$ are

$$
\mathcal D_{u_i}=\bar\nabla_{u_i}+\frac{a_i}{4}P_i\Gamma^{v_i}S,
\qquad
\mathcal D_{v_i}=\bar\nabla_{v_i}-\frac{a_i}{4}P_i\Gamma^{u_i}S .
$$

Here $\bar\nabla$ is the base spin connection evaluated on horizontal lifts. With $B_i=P_i\Gamma^{v_i}$, the mixed fiber–horizontal curvature on $\ker\mathcal A$ is $-a_i^2 U_iB_i S Q/16$. This follows from $B_i$ anticommuting with $T,U_i$ and commuting with $X$, and $(X+cT+r)S=0$. For $c\ne0$, $\operatorname{im}Q$ and $\ker S$ are the $+r$ eigenspaces of $X-cT$ and $X+cT$ respectively. Their intersection is zero, since $T$ is invertible. Hence $Q\epsilon=0$. The joint kernel has rank eight: $X-cT$ is conjugate to $rX$ by an invertible function of $H$ preserving $\ker\mathcal A$, and $X$ has equal multiplicities on $\ker\mathcal A$ (it anticommutes with the invertible $Y$ preserving that kernel).

To see that all eight initial values integrate, choose the real matrix $M=\exp(\vartheta H)$ with $M^2=(1+cH)/r$ continuously from $c=0$. Then $MXM^{-1}=(X-cT)/r$ and $M$ maps the seed conditions $\mathcal A\epsilon_0=0,\ X\epsilon_0=-\epsilon_0$ to the two deformed conditions. On this seed subspace

$$
M^{-1} B_i S M= B_i(X+cT-1-cH)=-2 B_i .
$$

The same identity holds with $\Gamma^{u_i}$ in place of $\Gamma^{v_i}$. The deformed horizontal derivatives and $a_i$ scale by the same $G^{1/6}$ compared to the seed. The fiber and flat equations reduce to bare derivatives on the respective projected subspaces. Consequently $\epsilon=M\epsilon_0$ with unchanged coordinate dependence solves every equation; the eight seed solutions used here are exactly those neutral under the three selected Hopf isometries. In particular the timelike result uses the same Clifford proof with $H^2=-1$.

### Null case: existence and exclusion of additional spinors

For existence we use the Abelian reduction–T-duality–shift–T-duality–lift transformation (the eleven-dimensional three-isometry form of the Lunin–Maldacena deformation [1]). For commuting orthogonal generators $K_i$, write $q_i=K_i^\flat$, $s_i=|K_i|^2$, $\Delta=\prod_i s_i$, and $G_\gamma=(1+\gamma^2\Delta)^{-1}$. In a gauge with no seed potential components on two or three of the chosen fibers (locally available here since $F$ has at most one such leg), the map is

$$
\begin{split}
g'&=G_\gamma^{-1/3}\left(g-\gamma^2 G_\gamma\sum_i\left(\prod_{j\ne i}s_j\right)q_i^2\right),\\
F'&=F+\gamma\,\iota_{K_3}\iota_{K_2}\iota_{K_1}*F+\gamma d(G_\gamma q_1q_2q_3).
\end{split}
$$

The spinor rule used is preservation of spinors with vanishing spinorial Lie derivative along the isometries used for reduction, T-duality and the shift [2]. In a Lie-invariant orthonormal frame this is the independence of the reduction and duality coordinates; T-duality acts by an invertible local Clifford transformation on the circle-independent supersymmetry parameters. This rule supplies a lower bound, not an upper bound on all Killing spinors of the transformed solution.

The first triple is $(\partial_x,K_+,K_-)$ with unit seed sphere fibers. Its Hodge term is $-t A_0 J_+^{(0)}J_-^{(0)}$, giving $F_1$ after the stated frame rescalings. It preserves the eight seed spinors neutral under the sphere Hopf generators, since both flat translations act trivially on the seed spinors. The second ordered triple is $(N,P_+,P_-)$, with unit fibers of $g_1$, so $\Delta=0$. The contraction term comes only from $hJ_+J_-$ and is $h\chi XY$. The transformation is implemented **without dualizing the null direction**: reduce on one sphere fiber, T-dualize the other sphere fiber, shift along $N$ by the dual coordinate, dualize back, and lift. After the first duality there is no mixed dual-circle–AdS term: the reduced NS three-form has no AdS component and one can choose the NS potential independent of AdS without AdS legs. The shifted duality generator has its original positive norm since $N$ is null and orthogonal to that circle. This justifies the null transformation on the invariant spinors, rather than inferring them by continuity from a non-null isometry. The intermediate eight transform as a real form of $(\mathbf2,\mathbf2,\mathbf2)$ of the active simple factors. A nonzero nilpotent $N$ annihilates one line in the AdS doublet, giving four spinors for $g_2,F_2$.

For an upper bound, first compute the intermediate supercurvature. Let $U_A=\not v_0$, $V=(a_+\not v_++a_-\not v_-)/a$, $T=YP_+P_-$, $H=XT$, $J=VU_A$, $D=JX$, $r=\sqrt s$, and $c=tr$. These symbols are local to this calculation. They give $\not F_1=a[V(X+cT)+rU_AX+cU_AH]$ using the oriented Clifford volume. The AdS part of $\mathcal D$ is $\nabla_q+\Gamma_q\mathcal L/12$, where $\mathcal L/a=V(X+cT)-2rU_AX+cU_AH$. Passing $\mathcal L$ through an AdS gamma matrix replaces $-2rU_AX$ by $+2rU_AX$, defining $\mathcal L^*$. The round curvature then gives $(\mathcal L^*\mathcal L-9a^2)\epsilon=0$. Multiplying out and dividing by $2a^2$ gives

$$
\big[-2-c^2(1+D)+c(1-D)H+2rJ\big]\epsilon=0.
$$

$D$ is an involution with two 16-dimensional eigenspaces (it anticommutes with $Y$), commuting with $H,J$. For $t\ne0$ the $D=+1$ block is invertible. On $D=-1$ the equation is $(cH+rJ)\epsilon=\epsilon$; $H,J$ are anticommuting involutions and $c^2+r^2=1$, so this gives eight initial values. The first transformation already supplies all eight.

For $b\ne0$ the connected local AdS isometry algebra is $\mathfrak{sl}_2^{\rm opp}\oplus\mathbb R N$. Indeed the Ricci excess determines $\eta$ up to a discrete sign, so a connected isometry preserves the round metric as well as $N$ and therefore belongs to the centralizer of $N$ in the round algebra. The AdS projection of a full product Killing vector, at fixed internal coordinates, must itself be AdS Killing. Suppose more than four spinors survived for a sequence of nonzero $b\to0$. At a basepoint, take a converging subsequence of five-dimensional spaces of spinor initial values. Parallel transport by $\mathcal D$ depends smoothly on $b$, so the limiting space gives five intermediate spinors, whose bilinear AdS vectors still lie in $\mathfrak{sl}_2^{\rm opp}\oplus\mathbb R N$. But the intermediate odd bracket projected to the active AdS algebra is the symmetric doublet pairing contracted with a definite inner product on the real $(\mathbf2,\mathbf2)$ sphere module (see §5). In a real doublet basis $(e_+,e_-)$ with $Ne_-=e_+$, the coefficient of the opposite root in the square of $e_+v+e_-w$ is a nonzero constant times $\|w\|^2$. This rules out any spinor outside $\ker N$, of dimension four. Finally the round boost identifying all positive magnitudes of $b$ acts on the full fields; the argument also applies for negative $b$. This gives exactly four for all $bt\ne0$ in the stated chirality. Choosing the null generator in the opposite, already inactive, chirality instead gives eight: the second shift then retains all eight, and smooth transport to $b=0$ bounds the count above by eight, again using the boost. The chirality choice, not just the existence of a null Killing vector, is essential.

## 5. Killing superalgebras

Use the Killing superalgebra with even part all flux-preserving local Killing fields, action on spinors by the spinorial Lie derivative, and odd bracket the polarized Majorana Dirac current. This is not a central extension by brane Page charges. Each nonround Hopf metric has precisely the lifted three base isometries and the fiber generator: its Ricci eigenspaces distinguish the fiber from the base, and any base isometry lifts locally preserving the connection curvature. There are no additional continuous isometries mixing product factors. In the product Killing equation the derivative of a factor's Killing component with respect to another coordinate is both Killing and locally a gradient, hence parallel. The curved factors admit no parallel vectors (for the non-null Hopf metrics the fiber–horizontal curvature is proportional to $f_i^2\ne0$; for null AdS the Ricci endomorphism is invertible). Flat rotations are broken by the distinguished seed flux leg. The remaining even generators preserve the flux forms displayed above.

**Non-null bracket.** The even algebra is $\mathfrak{sl}_2\oplus\mathfrak{su}_{2,+}\oplus\mathfrak{su}_{2,-}\oplus\mathbb R^5$, with the five commuting directions the three inactive fibers and two translations. The abelian directions act trivially on the eight spinors. To extract the relative bracket coefficients, it suffices to evaluate the currents on the seed spinors selected in §4. The Majorana pairing is skew, with $\Gamma^a$ skew-adjoint and $H$ self-adjoint. In a horizontal or $Y$ direction $h$ transverse to $H$, the conjugation of the current inserts $M\Gamma^h M=\Gamma^h(1+cH)/r$. The term $\Gamma^h H$ commutes with $X$, and its pairing vanishes on two spinors satisfying $X=-1$. The inverse horizontal/flat frame adds $G^{1/6}$, giving an overall $G^{-1/3}$ compared to the seed. The fiber gamma matrices anticommute with $H$, so their currents are unchanged in orthonormal components and their inverse frame gives that same factor. The $X$ current vanishes both before and after the map. Thus the coordinate currents are a common $G^{-1/3}$ times the seed currents, not independently rescaled in each simple factor.

For the seed coefficient computation let $\mathcal A_0=\sum_i A_i V_i$, and let $\mathcal B(\epsilon,\epsilon')=\langle\xi,\epsilon'\rangle$ for $\mathcal A_0\xi=\epsilon$, with brackets here the Majorana pairing. Since $\operatorname{im}\mathcal A_0=\ker\mathcal A_0$ and $\mathcal A_0$ is self-adjoint, $\mathcal B$ is well-defined and nondegenerate on that kernel; it is skew and $X$ is $\mathcal B$-self-adjoint. Write $S_i^a=\Gamma_i^a V_i$. The Clifford relation $\{\mathcal A_0,V_i\}=-2\lambda_i A_i$ gives the $i$ block of the seed current at the identity,

$$
K_i^a=\langle\epsilon,\Gamma_i^a\epsilon'\rangle=2A_i\mathcal B(\epsilon,S_i^a\epsilon').
$$

For an active generator $w$ in the $i$ block, $d w^\flat=-A_i\iota_w v_i^{(0)}$ and the seed spinor derivative is $\nabla_w\epsilon=-A_i\Gamma_w V_i\epsilon/4$ on $X=-1$. The spinorial Lie derivative is $\rho(w)=-A_i\Gamma_w V_i/2$. In the fundamental factor $\frac12\operatorname{tr}_2(S_i^a S_i^b)=-\lambda_i\eta_i^{ab}$. Consequently the coefficient of the moment map defined by $(m_i,Z)=\mathcal B(\epsilon,Z\epsilon')$, using this trace form, is $\lambda_i A_i^2$: this follows by lowering the current index in $\rho(K_i)=-A_i K_{i,a}S_i^a/2$. The three coefficients have ratio $-L^{-2}:R_+^{-2}:R_-^{-2}$ and sum to zero. All other components vanish also by representation theory: the abelian singlet does not occur in $\operatorname{Sym}^2(\mathbf2,\mathbf2,\mathbf2)$. With the convention $\alpha=c_-/c_+$ for the sphere coefficients, the result (for $\beta\ne0$) is

$$
\mathfrak d(2,1;\alpha)\oplus\mathbb R^5,\qquad \alpha=R_+^2/R_-^2.
$$

**Null bracket.** At the intermediate stage, both AdS simple factors act geometrically, but only the active one acts on the eight spinors. The component of their square along the active AdS factor is nonzero: by equivariance the opposite AdS component vanishes, and without the active component the diagonal current would be entirely internal and spacelike, contrary to the nonzero causal Majorana current. On the real sphere module $(\mathbf2,\mathbf2)$ the invariant symmetric form is unique up to scale and definite by compactness. Thus the intermediate AdS bracket has exactly the definite doublet form used in the upper bound of §4.

For $bt\ne0$ in the four-spinor branch the full even algebra is $\mathfrak{sl}_2^{\rm opp}\oplus\mathfrak{su}_{2,+}\oplus\mathfrak{su}_{2,-}\oplus\mathbb R^5$. The last five directions are $N$, two sphere fibers and two translations. The odd space is the real $(\mathbf2,\mathbf2)$ sphere module. The opposite AdS factor acts trivially, as do the five abelian directions (the retained spinors are invariant under the shifts, fibers and translations). Its symmetric square is $(\mathbf3,\mathbf3)\oplus(\mathbf1,\mathbf1)$; hence the current takes values in the five-dimensional even center. There the metric is null precisely along $N$ and positive definite on the other four directions, with no mixed terms with $N$. A nonzero causal diagonal current in this subspace must be proportional to $N$. Polarization therefore gives, after an odd rescaling and a choice of sign of $N$,

$$
\{Q_A,Q_B\}=\delta_{AB}N,\qquad
\mathfrak k_{\rm null}=\big[(\mathfrak{su}_{2,+}\oplus\mathfrak{su}_{2,-})\ltimes\mathfrak h_{1|4}\big]\oplus\mathfrak{sl}_2^{\rm opp}\oplus\mathbb R^4,
$$

where $\mathfrak h_{1|4}$ denotes the four odd generators and the single even central generator in this bracket. There is no exceptional simple superalgebra in this four-supercharge stratum.

## 6. Unrestricted sphere equality fails

The equal-squashing relation in §§2–3 depends on the flux sector. For a counterexample, use the seed non-null fibers $K_0,K_+,K_-$ and deform along $(K_0,K_++u\partial_x,K_-)$ with $u\ne0$ by the map of §4. These three vector fields are mutually orthogonal, their signed determinant is $E(1+u^2)$, and $F^{(0)}$ has at most one selected fiber leg. Use $G=(1+E(1+u^2)\gamma^2)^{-1}>0$, and omit superscript $(0)$ on the seed forms in the next two equations. The explicit flux is

$$
F'=F^{(0)}+\gamma u A_+ J_0 J_-+\gamma G E\,d[p_0(p_++u\,dx)p_-].
$$

In $G^{1/3}g'$ the $(p_+,dx)$ block is $A p_+^2+2C p_+dx+D_xdx^2$, where

$$
A=\frac{u^2+G}{1+u^2},\qquad C=\frac{u(G-1)}{1+u^2},\qquad D_x=\frac{1+Gu^2}{1+u^2},\qquad AD_x-C^2=G.
$$

It diagonalizes as $A(p_++C\,dx/A)^2+(G/A)dx^2$; the shifted sphere fiber coordinate is a smooth Hopf rotation depending on the noncompact $x$. The other two fibers have coefficient $G$ times their seed signs, and the base coefficients are unchanged in $G^{1/3}g'$. Hence the metric is still a product, and the two sphere squashing ratios are $(A,G)$, which are unequal and both nontrivial for $u\gamma\ne0$. The spacelike example preserves at least eight spinors because the added translation in the torus acts trivially on the spinors of the three-Hopf invariant subspace. The same construction can be implemented for timelike $K_0$ by reducing and first dualizing along the two positive directions, then shifting along $K_0$: the shifted direction for the second T-duality stays spacelike on the stated $G>0$ domain. This exhibits an additional invariant flux sector even with product metric and supersymmetry. No classification of all such sectors is claimed.

## 7. Conserved M2 and M5 densities

Assume the unquotiented product topology with contractible AdS cover and flat plane, and no sources. Then $H^4=H^7=0$ over $\mathbb R$, so there is a global de Rham potential $F=dC$ and the Page form $*F+\frac12 C F$ is closed and exact. In particular all compact M5 and M2 Page integrals on this space vanish. An unsmeared asymptotic gravitational energy or angular momentum is not specified by the local fields: it requires a global end, boundary conditions, a generator normalization and a charge prescription.

For a translation $k$ preserving $g,F$, the closed form $\iota_k F$ defines a magnetic period density on either sphere, $m_i(k)=\int_{S_i^3}\iota_k F$. If both magnetic periods vanish, take $d\lambda_k=\iota_k F$ and define the electric period density on $B=S_+^3\times S_-^3$ by

$$
q_2(k)=\int_B (\iota_k*F-\lambda_k F) .
$$

Indeed $d\iota_k *F=(\iota_k F)F$, so the integrand is closed; changing $\lambda_k$ by a closed form changes it by an exact term because $F=dC$. In a translation-invariant potential gauge one can take $\lambda_k=-\iota_k C$; the integrand differs from the contraction of the Page form by an exact form. The vanishing magnetic periods are precisely the condition for existence of $\lambda_k$ on this topology. For the solutions above, $k_x=\partial_x$ is in this kernel. Use sphere orientations from $v_i$, their product order $(+,-)$ on $B$, and $V_i^{(0)}=2\pi^2R_i^3$ for the round volumes. In the seed coordinate normalization, in all three families and the tilted example the answer is

$$
\begin{split}
m_i(k_y)&=-A_i V_i^{(0)}, &m_i(k_x)&=0,\\
q_2(k_x)&=-A_0 V_+^{(0)}V_-^{(0)} .
\end{split}
$$

The signs refer to the contraction and orientation conventions above. Physical Page densities in Planck units divide the displayed periods by $(2\pi\ell_p)^3$ and $(2\pi\ell_p)^6$, respectively. Integration along a compact translation direction, if introduced separately, multiplies a density by its coordinate period; M2 can be defined this way along $x$ where the induced $F$ class still vanishes. No such quotient is assumed here.

For the magnetic answer, only the terms $A_i v_i^{(0)}dy$ survive contraction with $k_y$ and sphere pullback, where the minus sign comes from passing $dy$ across $v_i^{(0)}$. In the non-null case $\lambda_{k_x}=0$; only $* (a_0 v_0 X)$ contributes to $\iota_{k_x}*F$ on $B$, giving $-a_0 G^{-1/6}v_+v_-=-A_0 v_+^{(0)}v_-^{(0)}$. In the null family use

$$
\lambda_{k_x}=s^{1/3}\big[-t U+(b h/a)\eta X\big],\qquad
F_2|_B=hJ_+J_- .
$$

The first term in the electric density is $-s^{1/3}a_0 v_+v_-$; the correction $-\lambda_{k_x}F_2|_B$ contributes $s^{1/3}t h v_+v_-$. The sum is $-s^{1/3}a_0(1+t^2)v_+v_-=-A_0 v_+^{(0)}v_-^{(0)}$. The Chern–Simons contribution is essential in that cancellation. Finally, in the tilted example $\lambda_{k_x}=\gamma G E u\,p_0p_-$, whose pullback to $B$ vanishes. In the Hodge term the volume scale relative to the seed is $G^{-1/3}$ and the four inverse-metric factors for $v_0dy$ multiply to $G^{1/3}$, so the same electric density results.

The constancy just obtained refers to *coordinate* densities at fixed seed radii and fixed generators. A density per unit deformed proper length rescales by the reciprocal norm of its translation. None of these flux results determines the gravitational charges for a specified warped AdS boundary problem.

## References

1. O. Lunin and J. Maldacena, *Deforming field theories with $U(1)\times U(1)$ global symmetry and their gravity duals*, JHEP **05** (2005) 033, arXiv:hep-th/0502086.
2. S. F. Hassan, *T-duality, space-time spinors and R-R fields in curved backgrounds*, Nucl. Phys. B **568** (2000) 145–161, arXiv:hep-th/9907152.
