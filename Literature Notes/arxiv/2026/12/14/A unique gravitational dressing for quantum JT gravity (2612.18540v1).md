---
paper id: 2612.18540v1
title: A unique gravitational dressing for quantum JT gravity
authors:
  - Victor Franken
  - Thomas G. Mertens
  - Thomas Tappeiner
  - Bruno de S. L. Torres
publication date: 2026-12-11T14:05:58Z
abstract: |-
  The authors ask which gravitational prescriptions for localizing a bulk point in quantum JT gravity work independently of the boundary clock configuration. Their assumptions select radar dressing by two boundary light-ray times. They study off-shell HKLL reconstruction, covariance, causal order and the exterior operator algebra, give alternative sufficient conditions, and compare spacelike geodesic prescriptions.
comments: "28 pages"
url: https://arxiv.org/abs/2612.18540v1
summary: "In Schwarzian JT gravity a clock-equivariant localization reduces to two evaluations of the clock; comparison with the normal congruence gives an explicit energy-dependent test of the domain of a relational observable."
tags: []
---

# Which gravitational clock fixes a bulk point?

For a fixed pair of boundary readings $v<u$, the past light ray of the point reaches the boundary at $v$, the future one at $u$. The fluctuating Schwarzian clock changes both Poincaré coordinates of the intersection. **The uniqueness result concerns the dependence of this intersection on the clock.** It does not choose the readings, a trajectory through the intersections, or a quantum state. The decisive restriction is covariance under *all* admissible changes of the target time coordinate at fixed labels. Covariance under the gauged isometries alone allows even globally invertible alternatives.

References below use the equation numbers of the [v1 PDF](https://arxiv.org/pdf/2612.18540v1); PDF page $n$ is printed page $n-1$ after the title page. The [v1 HTML](https://arxiv.org/html/2612.18540v1) numbers equations consecutively.

## Boundary data and the two actions on the clock

[§§1–3](https://arxiv.org/html/2612.18540v1#S2), PDF pp. 3–7, printed pp. 2–6, (1.1)–(3.5). After the JT dilaton constraint fixes the local metric to unit-radius $\mathrm{AdS}_2$, the boundary embedding still fluctuates. Write $U=T+Z$, $V=T-Z$ and

$$
 ds^2=\frac{-dT^2+dZ^2}{Z^2}=-\frac{4\,dU\,dV}{(U-V)^2},\qquad U>V.
$$

At the regulator surface $T=F(t)$, $Z=\epsilon F'(t)$ to leading order, with $F'>0$. Indeed $(-\dot T^2+\dot Z^2)/Z^2=-\epsilon^{-2}+O(1)$, so $t$ measures renormalized boundary proper time. The remaining action is

$$
 S[F]=-C\int dt\,\{F,t\}+S_0\chi(\mathcal M),\qquad
 \{F,t\}=\frac{F'''}{F'}-\frac32\left(\frac{F''}{F'}\right)^2,\quad C\sim G_N^{-1}.
$$

The Euler term is constant at fixed topology. “Off shell” below refers to $F$ before imposing its equation of motion, with the bulk already locally AdS. A purely gravitational, boundary-determined prescription for a local point then has the form $p[F;\lambda]=(U[F;\lambda],V[F;\lambda])$. There are no matter reference fields, additional interior data or state averages in its definition.

For $M(x)=(ax+b)/(cx+d)$, $ad-bc=1$, one has

$$
 M'(x)=\frac1{(cx+d)^2},\qquad M(x)-M(y)=\frac{x-y}{(cx+d)(cy+d)}.
$$

Thus simultaneous application of $M$ to $U,V$ preserves the metric; $\{M\circ F,t\}=\{F,t\}$ preserves the action. This left $\mathrm{PSL}(2,\mathbb R)$ is gauged. The stronger prescription in (2.4) is to use the same functional in every boundary-adapted frame. If $\psi$ restricts to $\varphi$ at $U=V$, write $\psi=(\psi\circ\Phi^{-1})\circ\Phi$, $\Phi(U,V)=(\varphi(U),\varphi(V))$. The first factor is the identity on the boundary. On the quotient by such proper diffeomorphisms the remaining condition is

$$
 U[\varphi\circ F;\lambda]=\varphi(U[F;\lambda]),\qquad
 V[\varphi\circ F;\lambda]=\varphi(V[F;\lambda]).
$$

Equations (2.2)–(2.3) must refer to a *relational* point or a gauge-fixed representative. No coordinate point in the interior is fixed by every compactly supported diffeomorphism. Nor does ordinary covariance of a geodesic constructed with the transformed metric imply the displayed functional identity with only $F$ transformed.

Now take $\varphi=F^{-1}$. Then

$$
 F^{-1}(U[F;\lambda])=U[\mathbf1;\lambda]\equiv g(\lambda),\qquad
 F^{-1}(V[F;\lambda])=V[\mathbf1;\lambda]\equiv\tilde g(\lambda).
$$

Consequently, with $u=g(\lambda)$, $v=\tilde g(\lambda)$,

$$
 \boxed{p[F;\lambda]=(F(u),F(v)),\qquad v<u.}
$$

Conversely evaluation at fixed arguments intertwines every such left action. This proof uses transitivity on the chosen class of clocks. For clocks onto a common line this is immediate. For $F_\beta(t)=\frac\beta\pi\tanh(\pi t/\beta)$ the inverse is defined only on $I_F=(F(-\infty),F(+\infty))$. One may work in that diamond with changes of chart between the image interval and the line, or choose a reference clock $F_0$ onto the same interval and use $F_0\circ F^{-1}$ there. If the allowed transformations preserve separate orbits of clocks, the argument alone fixes the labels only orbit by orbit. Strict monotonicity with nonsingular derivative, not merely $\varphi'\geq0$, suffices for the smooth inverse used here.

By contrast the **right** action is a reorientation of the clock:

$$
 p[F\circ\varphi;u,v]=p[F;\varphi(u),\varphi(v)].
$$

It acts on the two readings independently of the configuration. Pulling a given point back to the new labels uses $\varphi^{-1}$ instead. Neither arbitrary right composition nor general left composition is a symmetry of the fixed Schwarzian ensemble.

## The reconstruction interval and its causal order

[§§4.1–4.4](https://arxiv.org/html/2612.18540v1#S4.SS1), PDF pp. 8–11, printed pp. 7–10, (4.1)–(4.14). For the source-free, standard-quantized massless scalar ($d=1$, $\nu=1/2$, so $2\nu=1$ in the canonical extrapolate convention), $\partial_U\partial_V\phi=0$ and $\phi(T,0)=0$ give $\phi=A(U)-A(V)$. Hence $\mathcal O_1^\partial(T)=\lim_{Z\to0}Z^{-1}\phi(T,Z)=2A'(T)$ and

$$\begin{aligned}
 \hat\phi(U,V)&=\frac12\int_V^U dT\,\mathcal O_1^\partial(T)\\
 &=\frac12\int_{F^{-1}(V)}^{F^{-1}(U)}dt\,F'(t)\mathcal O_1^\partial(F(t))
 =\frac12\int_v^u dt\,\mathcal O^\partial(t).
\end{aligned}$$

In the last equality the Jacobian has become the weight-one dressing. In (4.1) the step kernel $\tfrac12\mathbf1_{V<T<U}$ is relative to $dT$; with $dt$ one needs either this Jacobian or the already dressed operator. A general clock-dependent pair $U,V$ still admits a change of integration variables. Requiring the *same interval kernel in the preferred frame* for arbitrary boundary profiles forces both endpoints to be configuration-independent, giving the converse in §5. Off-shell gravity has not removed the matter wave equation. The simple step kernel is specific to $\Delta=1$.

More generally $Z=(F(u)-F(v))/2=F'(u)(u-v)/2+O((u-v)^2)$ and $T\to F(u)$, so for the normalizable falloff $Z^\Delta$,

$$
 \lim_{v\uparrow u}\left(\frac{u-v}{2}\right)^{-\Delta}\hat\phi(F(u),F(v))
 =F'(u)^\Delta\mathcal O_\Delta^\partial(F(u)).
$$

The interval width is the radar depth in boundary time units; large depth requires long boundary time support. It is not the Poincaré distance $Z$ in every configuration. For a thermal trajectory $Z$ can remain bounded as $u-v\to\infty$.

The map from ordered readings onto $\{V<U;\ U,V\in I_F\}$ has determinant $F'(u)F'(v)>0$, inverse $(F^{-1}(U),F^{-1}(V))$, and

$$
 \operatorname{sgn}[(U-U')(V-V')]=\operatorname{sgn}[(u-u')(v-v')].
$$

Positive, negative and zero products describe timelike, spacelike and null separation for distinct points. Thus the sign is sharp before averaging, although the images of the points fluctuate. This bijection is for $(u,v)$, not an arbitrary redundant $\lambda$. It establishes neither a spacelike commutator theorem for dynamical dressings nor an inverse of an averaged position operator.

For the thermal path integral set $F(\tau)=\tan(\pi f(\tau)/\beta)$, $f(\tau+\beta)=f(\tau)+\beta$. Up to the chosen Euclidean continuation the prescription is

$$
 \frac1Z\int_{\mathrm{Diff}S^1/\mathrm{PSL}(2,\mathbb R)}\mathcal DF\,e^{-S[F]}
 \left\langle\prod_i O_i(p[F;\lambda_i])\right\rangle_{\rm QFT}.
$$

The matter correlator is evaluated first. Replacing $F$ by $M\circ F$ moves *every* argument by the same isometry, so the insertion is constant on the gauge orbit for an invariant matter correlator. For example a covariant $U$ component pulls back to $F'(u)O_U$; the transformation $F'\to M'(F)F'$ cancels the inverse Jacobian on the component. Contravariant components use the reciprocal factor. Averaging only the final product over the isometry group would not construct the individual relational operators. General chiral maps preserve the localization rule, but need not preserve the matter state or Schwarzian weight.

## Clock reorientation and the energy in the operator product

[§§4.5–4.7](https://arxiv.org/html/2612.18540v1#S4.SS5), PDF pp. 12–13, printed pp. 11–12, (4.15)–(4.24). For separated insertions transformed by $\mathcal L_{\varphi^{-1}}$, change the integration variable from $F_{\rm old}$ to $F=F_{\rm old}\circ\varphi^{-1}$. Using $(F\circ\varphi)''/(F\circ\varphi)'=\varphi''/\varphi'+\varphi'(F''/F')\circ\varphi$, differentiation and subtraction of half the square give

$$\begin{aligned}
 \{F\circ\varphi,\tau\}&=\{\varphi,\tau\}+\varphi'^2\{F,x\}|_{x=\varphi(\tau)},\\
 S[F\circ\varphi]&=-C\int d\tau\,\{\varphi,\tau\}-\int dx\,C_\varphi(x)\{F,x\}+S_0\chi,\\
 C_\varphi(x)&=C\,\varphi'(\varphi^{-1}(x)).
\end{aligned}$$

Thus the coupling is local in the new time. The normalization in (4.19) needs care. With (1.3) and $e^{-S}$ the unnormalized integrand acquires $e^{+C\int\{\varphi,\tau\}d\tau}$, not the printed $e^{-\int\{\varphi,\tau\}d\tau}$. With the same change of variables in $Z$ this field-independent factor cancels. Equality to the normalized correlator with coupling $C_\varphi$ assumes the reorientation preserves the integration domain and the measure up to a field-independent Jacobian, as implicit in (4.18). The Schwarzian chain rule alone says nothing about a field-dependent measure correction.

**Independent canonical check of $H_R$.** In the convention of the CPS quantization note (`Articles/Quantization in AdS/perturbation/formalism.md`), take $\omega=\delta\theta$ and $\iota_{X_t}\omega=-\delta H_R$. For the reduced one-dimensional action only, put $r=F''/F'$ and keep the endpoint term:

$$
 S-S_0\chi=\int_{t_i}^{t_f}\frac C2 r^2dt-C[r]_{t_i}^{t_f},\qquad
 \delta S=-\int_{t_i}^{t_f}\dot P_0\,\delta F\,dt+[P_0\delta F+P_1\delta F'-C\delta r]_{t_i}^{t_f}.
$$

Indeed $P_1=Cr/F'$ and $P_0=-Cr^2/F'-\dot P_1=-C\dot r/F'$. This split is local in a regular projective chart. Periodic endpoint data cancel the displayed endpoint difference when the representative is regular; for a thermal tangent representative with a pole one must patch charts or keep the unsplit Schwarzian. On a segment one can add $C[r]_{t_i}^{t_f}$ for fixed $F,F'$ at the caps; without it the $\delta r$ term remains. In this one-dimensional reduction the Cauchy surface is a point with empty boundary, so there is no additional spatial corner integral. The exact shift of the endpoint potential does not change $\omega=\delta P_0\wedge\delta F+\delta P_1\wedge\delta F'$. With time translations $X_tF=F'$ the autonomous energy is

$$
 H_R=P_0 F'+P_1 F''-\frac C2 r^2=-C\dot r+\frac C2r^2=-C\{F,t\}.
$$

Indeed the variation of $Cr^2/2$ is $(P_0+\dot P_1)\delta F'+P_1\delta F''$, so on $\dot P_0=0$,

$$
 \delta H_R=F'\delta P_0+F''\delta P_1-\dot P_1\delta F'=-\iota_{X_t}\omega,\qquad \dot H_R=F'\dot P_0=0.
$$

This is a calculation before imposing the full two-sided gauge reduction, not an identification of all null directions of JT gravity with matter. In particular $H_R(t)$ on a trial history need not be constant.

For the unit-normalized identity channel of the boundary OPE take $t_1=t+h$, $t_2=t$, $h>0$. Expanding at fixed smooth $F$ gives

$$\begin{aligned}
 \frac{h^2F'(t+h)F'(t)}{(F(t+h)-F(t))^2}
 &=\frac{1+rh+\frac{F'''}{2F'}h^2+O(h^3)}{(1+\frac r2h+\frac{F'''}{6F'}h^2+O(h^3))^2}\\
 &=1+\left(\frac{F'''}{6F'}-\frac{r^2}{4}\right)h^2+O(h^3),\\
 \left(\frac{F'(t+h)F'(t)}{(F(t+h)-F(t))^2}\right)^\Delta
 &=h^{-2\Delta}\left(1-\frac{\Delta}{6C}H_R(t)h^2+O(h^3)\right).
\end{aligned}$$

For $F_\beta$, $\{F_\beta,t\}=-2\pi^2/\beta^2$: the bilocal base becomes $(\pi/\beta)^2/\sinh^2(\pi h/\beta)$, checking the negative correction at positive energy. The same $H_R$ both appears in this coefficient and transports the boundary operators. This is the mechanism behind including its spectral unitaries in the right exterior algebra.

More explicitly, for $f\in C_c^\infty(\{v<u\})$ the free massless formula gives

$$
 \hat\phi(f)=\int du\,dv\,f(u,v)\hat\phi(u,v)=\int dt\,k_f(t)\mathcal O^\partial(t),\qquad
 k_f(t)=\frac12\int_{u>t}du\int_{v<t}dv\,f(u,v).
$$

This gives one inclusion in the boundary algebra. Conversely $\partial_u\hat\phi(u,v)=\tfrac12\mathcal O^\partial(u)$ distributionally. For any compact test $a(u)$ choose $b(v)$ of integral one supported strictly to its past. Then $\hat\phi(-2a'b)=\mathcal O^\partial(a)$ by integration by parts, without a boundary-limit interchange. With $H_R$ included, the same generators can therefore be written as

$$
 \mathcal A_R=\{e^{iH_Rs},\hat\phi(f)\}''
 =\{e^{iH_Rs},e^{iH_Rs}\mathcal O^\partial e^{-iH_Rs}\}'',
$$

where the last insertions are taken near zero time and translated, and unbounded fields stand for their bounded generating operators. Identifying the full matter algebra requires a generating set of matter fields. Extracting $H_R$ from the fields *alone* further requires isolating this OPE channel, controlling coincident products and obtaining affiliation with the von Neumann algebra. A smooth-clock Taylor coefficient does not by itself establish this operator limit, especially at $\Delta=1$ where it is a finite term.

For JT with matter on a two-ended interval, the type $\mathrm{II}_\infty$ and $\mathcal A_L'=\mathcal A_R$ results for the **boundary algebra including the Hamiltonian** are inputs from [Kolchmeyer](https://arxiv.org/abs/2303.04701v2) and [Penington–Witten](https://arxiv.org/abs/2301.07257v3). Pure JT has only the commutative energy algebra on one side. The type III comparison in §4.6 freezes the clock and retains the ordinary fixed-background matter algebra: even if the saddle energy scales with $C$, the classical value of $H_R/C$ supplies no independent operator. This is not a continuity theorem for factors. The suggested type I completion at nonperturbative order in $S_0$ is conjectural with matter.

## Which weaker conditions determine the same map?

### Geometric time flow

In radar coordinates the pullback of (1.1) is

$$
 ds^2=-\frac{4F'(u)F'(v)}{(F(u)-F(v))^2}du\,dv.
$$

The unnumbered formula in §4.7 drops the factor four; it matters for the radius, not the conformal Killing equation. For $X=X^u\partial_u+X^v\partial_v$, the $uu$ and $vv$ components of $\mathcal L_Xg\propto g$ imply $\partial_uX^v=\partial_vX^u=0$. Requiring $X|_{u=v=t}$ to advance the boundary reading at unit rate fixes both functions to one. Hence $X=\partial_u+\partial_v$, with integral curves $u-v=\mathrm{const}$. Equivalently in the Poincaré chart,

$$
 X=F'(F^{-1}(U))\partial_U+F'(F^{-1}(V))\partial_V.
$$

For example, in the Poincaré chart the flow solves $dF^{-1}(U)/ds=dF^{-1}(V)/ds=1$. Identifying these two null coordinates by their readings at the boundary fixes the radar labels. The vector field alone still permits an arbitrary parametrization of its family of trajectories. Merely requiring a vector tangent to the boundary without specifying its speed would leave a function undetermined. In general $\mathcal L_Xg=(\partial_u+\partial_v)\log|g_{uv}|\,g$ need not vanish. For $F_\beta$ the coefficient $g_{uv}$ depends only on $u-v$ and the flow is Killing. The semiclassical construction using conformal extension of boundary time is discussed in [Mertens–Tappeiner–Torres](https://arxiv.org/abs/2507.20983v2). Conformal symmetry is a [necessary condition for local geometric modular flow](https://arxiv.org/abs/2403.18937v4); it does not construct the modular operator of a specified state or identify a crossed product at finite $C$.

### Möbius covariance without analyticity

[§5 and Appendix A](https://arxiv.org/html/2612.18540v1#A1), PDF pp. 14, 17–20, printed pp. 13, 16–19. Put $x=F(v)$, $y=F(u)$ and $q=(u-v)F'(v)$. Equation (5.1) is

$$
 V=x,\qquad \frac1{U-x}=\frac1{y-x}+\frac1q.
$$

It has $x<U<y$. Under $M$, $q\mapsto q/(cx+d)^2$ and

$$
 \frac1{M(y)-M(x)}=\frac{(cx+d)^2}{y-x}+c(cx+d).
$$

The right side of the defining relation therefore transforms exactly as $1/(M(U)-M(x))$ on a common regular chart. Given $V$, $v$ is fixed; as $u$ increases from $v$ to infinity, both positive denominators $y-x$ and $q$ increase strictly and $q\to\infty$. Thus $U$ covers $(x,F(+\infty))$ once. Yet $F=\mathbf1$ gives $U=(u+v)/2$, whereas for nonlinear $F$ the output generally differs from $F((u+v)/2)$. For $F(t)=t+t^3$, $u=1,v=0$ the two answers are $2/3$ and $5/8$. Thus no fixed relabeling removes the difference. Its $F'(v)$ also prevents simple endpoint reorientation.

The stronger wording after (A.4), “bijective for any value of $\kappa$”, does not hold on this domain. For fixed $\kappa>0$ replace $q$ by $\kappa F'(v)$; already at $F=\mathbf1$, $U-v<\kappa$, so the map misses part of the wedge. At $\kappa=0$ it collapses and negative $\kappa$ can give a pole. Likewise $U=F(u+\{F,u\})$ in (A.3) is Möbius covariant by the Schwarzian chain rule but on $F_\beta$ it violates $U>V$ for $0<u-v\leq 2\pi^2/\beta^2$ in the units of that example. These restrictions leave (5.1) intact.

### A direct proof on a smooth clock interval

Appendix A lifts $F=F_1/F_2$ and $U=U_1/U_2$ to doublets transforming linearly. The intended steps in (A.5)–(A.20) are to show that $U_i$ depends only on $F_i$, that its Euler degree is one, and that the shear $F_1\mapsto F_1+bF_2$ identifies the two linear functionals. If $U_i=\alpha(F_i)$, independence of the local scale $(F_1,F_2)\mapsto e^{s h}(F_1,F_2)$ implies

$$
 \alpha(hF_1)\alpha(F_2)=\alpha(F_1)\alpha(hF_2).
$$

With $F_2=1$, $\alpha/\alpha(1)$ is multiplicative. This variation is of the *ratio*, not of $U_1$ alone as (A.21) reads. One cannot cancel a distributional factor $\alpha(t)$ in (A.22) to obtain (A.23) for every $t$. More basically, differentiating (A.5) with respect to $d$ at fixed $a,b,c$ in (A.10) leaves $ad-bc=1$. The allowed diagonal variation gives $D_1U_1[F_1]-D_2U_1[F_2]=U_1$, not $D_2U_1[F_2]=0$. Projective covariance need not supply a specified linear lift analytic at $F_2=0$ either.

An independent argument avoids the lift. Work on a compact time interval $J$ with smooth clocks extending past the endpoints, all strictly increasing profiles allowed, and an extension of $U$ differentiable at zero with linear derivative $L$ on $C^\infty(J)$. The Möbius identities are needed for sufficiently small transformations on these profiles in regular charts. Dilation $x\mapsto s x$ gives $U[sF]=sU[F]$, so $U[0]=0$ and

$$
 U[F]=\lim_{s\downarrow0}\frac{U[sF]-U[0]}s=L(F).
$$

Translation gives $L(1)=1$. Applying $x\mapsto x/(1-\eta x)$ gives, to first order,

$$
 L(F)+\eta L(F^2)=L(F)+\eta L(F)^2+O(\eta^2).
$$

Here $L$ is continuous, as for an analytic functional. The identity extends from clocks to all smooth $h$: use $F(t)=t+\epsilon h(t)$ and compare coefficients of $\epsilon^2$ for small $\epsilon$. Polarization then gives $L(hk)=L(h)L(k)$. Put $a=L(\mathrm{id})$. If $a\notin J$, $t-a$ has a smooth inverse on $J$, contradicting $L(t-a)=0$. For $a\in J$,

$$
 h(t)-h(a)=(t-a)\int_0^1h'(a+s(t-a))\,ds
 \quad\Longrightarrow\quad L(h)=h(a).
$$

Doing the same for $V$ yields (A.25). This supplies sufficient regularity and a precise clock domain for the alternative proof, not a derivation of those assumptions from a thermal limit. In fact $F_\beta\to0$ uniformly as $\beta\downarrow0$ but $F_\beta'(0)=1$ at every temperature; convergence along that family does not give differentiability on a neighborhood of the zero function.

### Endpoint support and causality

[Appendix B](https://arxiv.org/html/2612.18540v1#A2), PDF pp. 20–22, printed pp. 19–21, (B.1)–(B.7). Assume a configuration-independent right action $p[F\circ\varphi;\lambda]=p[F;\varphi\cdot\lambda]$, no dressing to the horizons, $F(-\infty)<V<U<F(+\infty)$ for all clocks, two nonredundant labels, and left Möbius covariance. The argument uses a smallest *finite* support $Q(\lambda)$: a diffeomorphism equal to the identity near it must stabilize the label.

For clocks $G,F$ agreeing near $Q$ and having the same range, $F^{-1}\circ G$ is such a diffeomorphism, hence $p[G;\lambda]=p[F;\lambda]$. With $v=\min Q$, $u=\max Q$, keep the clock fixed on $[v-\delta,u+\delta]$ and attach increasing tails with limiting values $F(v-\delta)-\delta$, $F(u+\delta)+\delta$. If changing these tails leaves the insertion fixed, the causal inequality for the modified clocks gives, on sending $\delta\downarrow0$,

$$
 F(v)\le V<U\le F(u).
$$

Thus a single support point would force a boundary point. The altered ranges are important: $F^{-1}\circ G$ need not be a diffeomorphism **onto** the original time line in this step. One needs independence of the tails across ranges, not just equivariance under onto relabelings. This is a substantive reading of the no-horizon condition.

For the two-endpoint argument one also needs regularity of the label action or the explicit hypothesis that the two ordered support times are local coordinates on label space. For instance, if labels form a smooth two-manifold and ordered support points vary smoothly on an orbit of fixed cardinality $k$, minimality gives $Q(\varphi\cdot\lambda)=\varphi Q(\lambda)$ by conjugating the stabilizers. Disjoint bump vector fields vary the $k$ support times independently, so the support map has rank $k\leq2$. The inequality gives $k=2$. Then diffeomorphisms connected to the identity fixing both times leave the label fixed, though their derivatives there are arbitrary. Such maps relate increasing germs with the same endpoint values, since $F^{-1}\circ G$ locally fixes the times and can be smoothly extended between and outside their neighborhoods. Under the germ-independence assumption this proves (B.6), $U,V$ depend only on $x=F(v),y=F(u)$ at fixed label. Merely counting two real numbers without conditions on the action does not prove this step.

Finally the Möbius subgroup defined by

$$
 \frac{M_s(z)-x}{y-M_s(z)}=e^s\frac{z-x}{y-z}
$$

fixes $x,y$ and no other projective points for $s\ne0$. Ultralocality leaves the answer unchanged, covariance applies $M_s$ to the answer, and $U>V$ therefore forces $(U,V)=(y,x)$. Only a regular chart near the two supports is needed for this last calculation. The main proof in §3 does not require the finite-support argument.

## A normal geodesic can lose its clock coordinate

[§6 and Appendix C](https://arxiv.org/html/2612.18540v1#A3), PDF pp. 14–15, 23–25, printed pp. 13–14, 22–24, (C.1)–(C.10). For a spacelike-separated bulk point and regulator point $(T_b,Z_b)=(F,\epsilon F')$ the AdS invariant gives

$$
 \cosh L_{\rm reg}=\frac{Z^2+Z_b^2-(T-T_b)^2}{2ZZ_b}.
$$

Subtracting the divergence, $L=\lim_{\epsilon\to0}(L_{\rm reg}+\log\epsilon)$, gives

$$
 e^L=\frac{Z^2-(T-F)^2}{ZF'}=\frac{2(U-F)(F-V)}{(U-V)F'}.
$$

Fixing a vertical line $T=F(t)$ and $e^L=d$ gives $U,V=F\pm dF'$. This prescribes a Poincaré radial direction. For a nonlinear Möbius map, $M(F\pm dF')=M(F)\pm dM'(F)F'+\tfrac12d^2M''(F)F'^2+\cdots$ differs from the radial prescription applied to $M\circ F$. Specifying normality at the conformal boundary has not fixed a covariant geodesic.

Instead impose normality to the **regulated curve** by varying its attachment time at fixed bulk endpoint. Write $U=F(t)+a$, $V=F(t)+b$ and $e^L=\zeta$. The derivative of $(U-F)(F-V)$ is $F'(a+b)$ and the product is $-ab$, so stationarity and the length constraint give

$$
 a+b=-ab\frac{F''}{F'^2},\qquad a-b=-\frac{2ab}{F'\zeta}.
$$

Dividing by $ab$ solves linearly for $1/a,1/b$. With $r=F''/F'$ this is (C.4):

$$
 U=F+\frac{\zeta F'}{1-\zeta r/2},\qquad
 V=F-\frac{\zeta F'}{1+\zeta r/2}.
$$

For $F''\ne0$, $ab+(F'^2/F'')(a+b)=0$ implies $(T-c)^2-Z^2=(F'^2/F'')^2$ with $c=F-F'^2/F''$; $F''=0$ gives the vertical line. The length formula is invariant under simultaneous Möbius transformation by the difference identity above, so its stationary solution is covariant wherever the branch is unique. Direct differentiation gives

$$
 U_\zeta=F'+\zeta F''+O(\zeta^2),\qquad V_\zeta=-F'+\zeta F''+O(\zeta^2).
$$

The separate linear coefficients in (C.6) should both be $F''$, rather than $2F''$ and zero. Their sum still gives (C.7): $(T_\zeta,Z_\zeta)=(\zeta F''+O(\zeta^3),F'+O(\zeta^2))$, orthogonal at leading order to $(F',\epsilon F'')$ at $\zeta=\epsilon$.

An independent way to locate the failure of the coordinate map is to compute its entire pullback metric. The terms linear in $\zeta r$ cancel in both time derivatives:

$$\begin{aligned}
 U_t&=\frac{F'[(1-\zeta r/2)^2+\zeta r(1-\zeta r/2)+\zeta^2\dot r/2]}{(1-\zeta r/2)^2}
 =\frac{F'(1+\zeta^2\{F,t\}/2)}{(1-\zeta r/2)^2},\\
 V_t&=\frac{F'(1+\zeta^2\{F,t\}/2)}{(1+\zeta r/2)^2},\qquad
 U_\zeta=\frac{F'}{(1-\zeta r/2)^2},\qquad V_\zeta=-\frac{F'}{(1+\zeta r/2)^2}.
\end{aligned}$$

Using $U-V=2\zeta F'/(1-\zeta^2r^2/4)$,

$$\begin{aligned}
 \frac{\det\partial(U,V)/\partial(t,\zeta)}{(U-V)^2}
 &=-\frac{1+\zeta^2\{F,t\}/2}{2\zeta^2},\\
 ds^2&=\frac{d\zeta^2}{\zeta^2}-\frac{(1-\zeta^2H_R(t)/(2C))^2}{\zeta^2}\,dt^2.
\end{aligned}$$

Thus $\log\zeta$ is the renormalized length, not $\zeta$. At a regular point of the Poincaré chart with $H_R(t)>0$ the first local focal scale along that normal is

$$
 \zeta_*(t)=\sqrt{\frac{2C}{H_R(t)}}=\sqrt{\frac{-2}{\{F,t\}}}.
$$

For nonpositive energy there is no real positive zero of this Jacobian. Chart poles, leaving the boundary diamond and distinct branches meeting must be checked separately. A zero determinant proves loss of a smooth local inverse, not by itself multiple preimages or a probability-one assertion about the Schwarzian measure.

For $F_\beta(t)=k^{-1}\tanh kt$, $k=\pi/\beta$, one gets $r=-2k\tanh kt$, $H_R=2Ck^2$ and

$$
 U=\frac{\tanh kt+k\zeta}{k(1+k\zeta\tanh kt)},\qquad
 V=\frac{\tanh kt-k\zeta}{k(1-k\zeta\tanh kt)}.
$$

At $\zeta_*=1/k$ **all** finite $t$ give $(1/k,-1/k)$, the bifurcation point. For $0<k\zeta<1$ the radar times of this same point are

$$
 F_\beta^{-1}(U)=t+k^{-1}\operatorname{arctanh}(k\zeta),\qquad
 F_\beta^{-1}(V)=t-k^{-1}\operatorname{arctanh}(k\zeta).
$$

Running the normal rule on the identity clock instead gives $t\pm\zeta$. Even inside the invertible domain the difference starts at $\pm k^2\zeta^3/3$. More generally for $F=F_\beta\circ f$ the addition formula replaces $t$ by $f(t)$ and $\zeta$ in the two inverse hyperbolic tangents by $\zeta f'/(1\mp\zeta f''/(2f'))$, respectively. This reproduces (C.9) versus (C.10): changing the bulk chart after constructing the normal does not commute with applying the same formula to the transformed boundary data. The normal prescription is excluded by (2.4), not by a failure of ordinary proper-gauge invariance.

## Two boundaries and the limits of the one-sided result

[§7](https://arxiv.org/html/2612.18540v1#S7), PDF pp. 15–17, printed pp. 14–16, (7.1)–(7.2) and the table on printed p. 16. A point behind a one-sided horizon is not in the image of the ordered-pair map for that boundary. In the thermofield double the authors use the continuation $F_L(t)=F_R(-t\pm i\beta/2)$. On the thermal saddle $\tanh(z\pm i\pi/2)=\coth z$, so continuation accesses a different real branch. For general path-integral clocks this is a prescription for analytic continuation of appropriate correlators, not analyticity of every real history.

With independent real clocks, assign each null ray to the boundary it reaches. In the orientation of the two-sided table (the right boundary time runs oppositely in the common chart), the assignments are

$$
 (U,V)=\begin{cases}
 (F_L(u_L),F_L(v_L)) & \text{left exterior},\\
 (F_R(v_R),F_R(u_R)) & \text{right exterior},\\
 (F_R(v_R),F_L(v_L)) & \text{future interior},\\
 (F_L(u_L),F_R(u_R)) & \text{past interior}.
 \end{cases}
$$

The future interior receives two past-directed attachments, the past interior two future-directed ones. This extension needs fixed causal incidence and two available rays; overlapping assignments in a traversable geometry need not be unique. The logarithmic divergence of the thermal radar interval at $k\zeta=1$ already explains sensitivity to long boundary times near a regular horizon. Quantitative effects for infallers and finite-$N$ accessibility are extrapolations using other work, not consequences of the sign identity (4.14). The proposals for future-infinity anchoring in dS, AdS$_3$ with Virasoro data, and finite-cutoff dilaton gravity require their own transformation law for boundary data. At finite cutoff even $\varphi(F\pm\epsilon F')$ has an $O(\epsilon^2)$ term absent from $\varphi(F)\pm\epsilon(\varphi\circ F)'$.

## Translation to the gravitational clock and sewing calculations

The distinction between a gauge-invariant insertion and an observable conjugate to a physical wall energy is explicit here. With $\iota_{X_H}\Omega=-\delta H$ the convention is $X_H A=\{A,H\}$. Right translation $F_s(t)=F(t+s)$ gives, at fixed readings,

$$
 \left.\frac{d}{ds}\phi(F_s(u),F_s(v))\right|_0
 =F'(u)\partial_U\phi+F'(v)\partial_V\phi
 =(\partial_u+\partial_v)\hat\phi.
$$

For the free massless field this is $[\mathcal O^\partial(u)-\mathcal O^\partial(v)]/2$, consistent with $i[H_R,\hat\phi]$. In contrast, holding a target event fixed gives $\delta u=-\delta F(u)/F'(u)$, $\delta v=-\delta F(v)/F'(v)$, hence $-(u+v)/2$ shifts by $+s$. A fixed coordinate event alone is not gauge invariant; a relational anchor is required. Indeed for a scalar and simultaneous change $\delta F=\xi\circ F$, $\delta\phi=-(\xi(U)\partial_U+\xi(V)\partial_V)\phi$, the endpoint variations cancel $\delta\phi$ exactly. This is the local distinction between gauge descent and a physical time shift used in the relative boundary clock (`Drafts/Gravitational sewing and relational time/relative-boundary-clock.md`). No self-adjoint time operator follows from the pair of numerical readings.

For the finite-window clock (`Drafts/Gravitational sewing and relational time/windowed-boundary-clock.md`), $\mathcal T_\rho=-\int\rho(\tau)d\tau\int d\mu_i\,\tau_o(e_g(\tau,y))$. An outer-wall pullback changes the hit time by $-s$, giving $X_o\mathcal T_\rho=1$ for $\int\rho=1$. That clock uses an open domain of normal geodesics, not a universal boundary-only relabeling rule. The JT metric above gives an explicit version of the uniform timelike sampling condition of the functional-domain calculation (`Drafts/Gravitational sewing and relational time/clock-functional-domain.md`): on a compact beam $\zeta_{\min}\le\zeta\le\zeta_{\max}$ away from poles, impose

$$
 \frac{\zeta_{\max}^2}{2C}\sup_{t\in\operatorname{supp}\rho}\max(H_R(t),0)\le1-\delta,\qquad 0<\delta<1.
$$

Then $-g(\partial_t,\partial_t)\ge\delta^2/\zeta_{\max}^2$ on the beam. This is a sufficient local estimate, additional to global embedding and transverse-hit conditions. In four dimensions the corresponding quantities are the transported Jacobi fields, not a universal scalar wall-energy bound.

Finally, the endpoint variation of a radar insertion at fixed matter field is supported at exactly two times:

$$
 \frac{\delta\hat\phi(u,v)}{\delta F(s)}=\partial_U\phi\,\delta(s-u)+\partial_V\phi\,\delta(s-v).
$$

For a smooth compact radar smearing the two endpoint sources become $\int_{v<s}dv\,f(s,v)\partial_U\phi(F(s),F(v))$ and $\int_{u>s}du\,f(u,s)\partial_V\phi(F(u),F(s))$ on smooth fields. To compare with regional transport (`Drafts/Gravitational sewing and relational time/regional-clock-transport.md`), let one time label pass through two smooth one-dimensional hit maps $s=B(\chi(A(t)))$, with seam identification $\chi$. At fixed $t$ the full variation is

$$
 \delta s=(\delta B)(\chi(A(t)))+B'(\chi(A(t)))\big[(\delta\chi)(A(t))+\chi'(A(t))\delta A(t)\big].
$$

For a seam relabeling $A\mapsto\eta\circ A$, $\chi\mapsto\chi\circ\eta^{-1}$ the last two terms cancel. Discarding the frame variation loses that cancellation. Each radar ray has this simple composition law when its direction is fixed by the chiral branch. A higher-dimensional normal beam transports the full section data $(q^a,p_a)$ and the backward differential through the cotangent lift; resetting the momentum at the seam is not a clock relabeling. These formulas concern observable transport. They do not give a regional Hilbert-space tensor product or a positive state-sewing measure.
