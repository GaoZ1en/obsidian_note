---
paper id: 2612.15784v1
title: Superradiant instability of a Lorentz-violating scalar overtone on the rotating BTZ black hole
authors:
  - Ramón Bécar
  - Felipe Moncada
publication date: 2026-12-09T21:02
abstract: |-
  A massive scalar with a direct kinetic coupling to a prescribed aether on rotating BTZ has its own effective horizon. In the Breitenlohner–Freedman window and with fixed Neumann quantization, a causal bound excludes growing modes up to a critical coupling. Beyond that bound, the paper finds synchronized clouds and verifies crossings of the fundamental and first overtone for azimuthal number four. A formal large-azimuthal-number expansion gives the accumulation at the causal threshold.
comments: "20 pages, 6 figures, 5 tables"
url: https://arxiv.org/abs/2612.15784v1
summary: "A fixed-Neumann AdS3 benchmark separating the asymptotic symplectic flux, the horizon flux, and changes in the bulk kinetic operator."
tags: []
---

# A scalar characteristic horizon with the same AdS polarization

Can the Neumann spectrum become unstable without either changing the boundary condition or changing the BTZ metric? Here the change is in the quadratic kinetic operator; the aether and metric are fixed. This is useful for the vault's slow-scalar quantization because the two asymptotic coefficients and the condition on them are unchanged, but the generator and the horizon flux are those of a different metric. A vanishing AdS flux does not make an ingoing quasinormal spectrum a basis of a closed CPS.

## Effective operator, horizon, and the two radial data

Use the paper's signature $(+,-,-)$ and $M=L=1$. Take $0<J<1$, $\beta\ge0$. The BTZ lapse is $f=r^2-1+J^2/(4r^2)$, with angular shift $\Omega=J/(2r^2)$. The prescribed stationary covector is $u=U\,\mathrm dt+(S/f)\mathrm dr$, $U^2=f+S^2$, $u^r=-S$. Since $\sqrt{|g|}=r$, maximality gives $(rS)'=0$. The double zero of $U^2=r^2-1+(J^2/4+a_u^2)/r^2$ occurs for $a_u^2=(1-J^2)/4$, with $S=a_u/r$ and $U=(r^2-1/2)/r$. Use the volume density $\sqrt{|g|}$ (the displayed $\sqrt{-g}$ in (6) is not a real density for the stated odd-dimensional signature).

Varying the action of §2.2 at fixed $g,u$ gives

$$
\delta S_\Phi=-\int\mathrm d^3x\sqrt{|g|}(\nabla_a[G^{ab}\nabla_b\Phi]+\mu^2\Phi)\delta\Phi
+\int\mathrm d^3x\,\partial_a(\sqrt{|g|}G^{ab}\partial_b\Phi\,\delta\Phi),
\qquad G^{ab}=g^{ab}+\beta u^a u^b.
$$

For $D=1+\beta$ the tensor inverse is $G_{ab}=g_{ab}-(\beta/D)u_a u_b$; xAct checked their contraction at $u^au_a=1$. In the aether frame the contravariant time entry is $D$, so the determinant ratio is $1/D$ for the covariant metrics. The operator is exactly the Klein–Gordon operator of $G$, whereas the action (and thus the symplectic current with the same normalization of $\Phi$) is $\sqrt D$ times the effective-metric action. Characteristics have aether-frame speed $c_\Phi=D^{-1/2}$.

The inverse radial entry is $-f+\beta S^2=-F$, and the time-radial cross term can be removed by radial shifts of $t,\varphi$ preserving $\mathrm d\varphi-\Omega\mathrm dT$. In that chart (10) gives $\mathrm ds_G^2=(F/D)\mathrm dT^2-\mathrm dr^2/F-r^2(\mathrm d\varphi-\Omega\mathrm dT)^2$ with

$$
y=r^2,\quad y_\pm=\frac{1\pm\delta}{2},\quad \delta=\sqrt{D(1-J^2)},\quad r^2F=(y-y_+)(y-y_-),\quad h=\sqrt{y_+},\quad \Omega_h=\Omega(h).
$$

For $\Phi=e^{-i\omega T+ik\varphi}R(r)$ the angular and time pieces combine as $D(\omega-k\Omega)^2/F$, leaving

$$
(rF R')'+r\left[\frac{D(\omega-k\Omega)^2}{F}-\frac{k^2}{r^2}-\mu^2\right]R=0.
$$

The polynomial in the horizon exponent at the simple outer root is $\rho^2+D(\omega-k\Omega_h)^2/F'(h)^2=0$. The ingoing choice is $\rho=-i\sqrt D(\omega-k\Omega_h)/F'(h)$. At $\omega=k\Omega_h$ the second solution is logarithmic and excluded. At infinity $F\sim r^2$ yields $\Delta(\Delta-2)=\mu^2$, so in the strict BF window $-1<\mu^2<0$ one has $\nu=\sqrt{1+\mu^2}\in(0,1)$ and $R=A r^{-\Delta_-}+B r^{-\Delta_+}+\cdots$, $\Delta_\pm=1\pm\nu$. The Neumann condition is $B=0$, not the vanishing of a raw radial derivative. The $O(r^{-2})$ descendants of the leading branch arrive after the independent fast branch in this window. The paper's $\beta=0$ check is $\omega_{n,L}=k-i\sqrt{1-J}(2n+1-\nu)$, with the right tower $-k-i\sqrt{1+J}(2n+1-\nu)$.

## The boundary subtraction in the causal exclusion proof

The effective norm of $\chi=\partial_T+\Omega_h\partial_\varphi$ satisfies

$$
r^2G(\chi,\chi)=(y-y_+)\left[\frac{(1-v_H^2)y-y_-}{D}+\Omega_h^2 y_+\right],\qquad v_H=\sqrt D\,\Omega_h=\frac{\sqrt D J}{1+\sqrt{D(1-J^2)}}.
$$

The square bracket starts at $\delta/D$ and has slope $(1-v_H^2)/D$. Solving $v_H=1$ gives $\beta_c=[J-\sqrt{1-J^2}]^{-2}-1$ only if $J>1/\sqrt2$; otherwise $v_H<1$ at every finite coupling. The nonnegative slope controls the whole exterior, including $v_H=1$ where the norm is still positive at every finite $r>h$.

It is not enough to invoke timelikeness for a negative mass squared. In §4 (PDF/printed p. 7) set $R=p\psi$ with $p=(r^2-y_-)^{-\Delta_-/2}$. First calculate $rF p'=-\Delta_-(r^2-y_+)p$, hence

$$
\frac{(rFp')'}{rp}=-2\Delta_-+\Delta_-^2\frac{r^2-y_+}{r^2-y_-}=\mu^2-\frac{\Delta_-^2\delta}{r^2-y_-}.
$$

It follows that the equation for $\psi$ has the same frequency term but the kinetic coefficient becomes $rFp^2$ and the potential becomes $W=k^2/r^2+\Delta_-^2\delta/(r^2-y_-)>0$:

$$
(rFp^2\psi')'+rp^2\left[\frac{D(\omega-k\Omega)^2}{F}-W\right]\psi=0.
$$

At infinity the Green boundary term tends to $-2\nu\bar A B$, which is zero for fast coefficient $B=0$. Ingoing behavior makes the horizon term vanish for $\operatorname{Im}\omega>0$; the radial integrals there behave no worse than $(r-h)^{2\operatorname{Re}\rho-1}$. Let $\varpi=\omega-k\Omega_h$, $g(r)=k(\Omega_h-\Omega)$. Multiply by $\bar\psi$, integrate, and move the derivative term to the left. Multiply the resulting equality by $\bar\varpi$ and take its imaginary part, using $\operatorname{Im}[\bar\varpi(\varpi+g)^2]=\operatorname{Im}\omega(|\varpi|^2-g^2)$. For a growing mode this would imply

$$
0=\int_h^\infty\mathrm dr\,rFp^2|\psi'|^2
+\int_h^\infty\mathrm dr\,rp^2\left[W-\frac{Dg^2}{F}+\frac{D|\varpi|^2}{F}\right]|\psi|^2.
$$

For $k\ne0$, timelikeness gives $Dg^2/F<k^2/r^2$, leaving the positive term $\Delta_-^2\delta/(r^2-y_-)$. For $k=0$, $g=0$ for all couplings. A synchronized regular solution gives the same contradiction directly with $\varpi=0$ and no logarithmic horizon term. Mathematica reproduced the norm factorization and the two decisive radial and frequency identities. This excludes every growing ingoing mode and every cloud under the stated conditions; it does not prove growth above the threshold or uniform decay at it.

## The cloud as a zero of the ingoing spectral problem

For $J=0.999$, $\nu=1/2$, the analytic exclusion threshold is $\beta_c=0.0980937408862$. For $k=4$ and the same parameters, a separate Mathematica shooting calculation at real synchronized frequency gives $\beta=0.155570413671$ (zero nodes), $0.571375390981$ (one node), and $\omega=3.783925270547$ for the second. In this computation write $R=\zeta^{1/2}Y$, $\zeta=h/r$, $q=y_-/y_+$, $P=(1-\zeta^2)(1-q\zeta^2)$. After division by the leading asymptotic power the static equation has derivative terms $(PY')'$ and potential

$$
-\frac{1+q}{4}+\frac{5q}{4}\zeta^2+\frac{k^2}{h^2}\left[v_H^2\frac{1-\zeta^2}{1-q\zeta^2}-1\right].
$$

Use the regular series at $\zeta=1$ through second order and solve $Y'(0)=0$; reducing the starting offset from $10^{-9}$ to $10^{-10}$ leaves the displayed roots consistent. The node counts use sign changes of the real profiles. This shooting does not require subtracting two large asymptotic powers at a finite outer radius.

For complex detuning the ingoing phase is necessary. App. C (PDF/printed p. 17) uses $V=T+\int^r\sqrt D\,\mathrm dr/F$ and $\Psi=\varphi+\int^r\sqrt D\Omega\,\mathrm dr/F$, plus the factor $\zeta^{1/2}$. Calling the adapted amplitude $Y$ in this case, its equation is

$$
P Y''+\left[P'+\frac{2i\sqrt D}{h}(\omega-k\Omega_h\zeta^2)\right]Y'
+\left[-\frac{1+q}{4}+\frac{5q}{4}\zeta^2-\frac{k^2}{h^2}-\frac{2i\sqrt D}{h}k\Omega_h\zeta\right]Y=0.
$$

The phase returning to $R$ is $\exp(i\sqrt D\omega\zeta/h+O(\zeta^3))$ at infinity; therefore the same Neumann condition now reads $Y'(0)=-i\sqrt D\omega Y(0)/h$. Imposing $Y'(0)=0$ in ingoing coordinates would change the original boundary problem. In App. C the resulting operator and endpoint equations give a linear Chebyshev pencil; App. D instead uses series solutions and matches them in the overlap. Direct complex integration of this ingoing equation reproduced Table 3 at $\beta_*\mp0.01$: $3.78897255577-8.80759\cdot10^{-7}i$ and $3.77886933777+6.34453\cdot10^{-7}i$. The sign of the real-energy flux combination $\operatorname{Re}[\bar\omega(\omega-k\Omega_h)]$ changes from positive to negative. Taking offsets $\pm10^{-5}$ gives slope $-0.50519258+7.42082\cdot10^{-5}i$. I checked the local crossing, not the entire continuation; the identification of its parent at $\beta=0$ as the first overtone, and the ordering of its crossing after the fundamental, are the paper's global continuation results. The two- and three-node solutions in Table 2 do not by themselves label global overtone branches.

The local identity (App. A) explains why this growth is so small. Differentiate the self-adjoint radial equation at the *real* cloud. The $\delta R$ terms combine into $[rF(R\delta R'-R'\delta R)]_h^\infty$; the upper term vanishes at fixed $B=0$. Near $h$, the log term of $\delta R$ is $-i\sqrt D\,R(h)\delta(\omega-k\Omega_h)\log(r-h)/F'(h)$, so subtracting the lower endpoint leaves $+iH\delta(\omega-k\Omega_h)$, $H=h\sqrt D R(h)^2$. The variation of $(rF R')'$ gives the extra real lower term $h S(h)^2 R(h)R'(h)$, using $F'(h)h'=S(h)^2$. With $V=D(\omega-k\Omega)^2/F-k^2/r^2-\mu^2$, put $\mathcal A=\int_h^\infty r(\partial_\omega V) R^2\mathrm dr$. The real driving coefficient is

$$
\mathcal S=h S(h)^2R(h)R'(h)+k\Omega_h'\mathcal A+\int_h^\infty\mathrm dr\,r\left[S(r)^2 R'^2+(\partial_\beta V)_\omega R^2\right].
$$

The detuning satisfies $(\omega-k\Omega_h)'=-\mathcal S/(\mathcal A+iH)$; its imaginary slope is $\mathcal SH/(\mathcal A^2+H^2)$. A nonzero $H$ prevents the frequency derivative of the matching determinant from vanishing at the cloud. Where the two endpoint solutions are analytic this proves a local QNM branch, without a global node-to-overtone rule. At large $k$ the wave is concentrated far from the horizon, suppressing $H$ relative to the bulk integral. The paper's very small slopes at large $k$ come from the real-cloud identity, not direct frequency roots at those imaginary-part accuracies.

## Why the thresholds accumulate at $v_H=1$

At synchronization use $x=k\sqrt\delta/r^2$, $\eta=1/(k\sqrt\delta)$ and $v_H^2-1=\eta\delta\lambda_0+\eta^2\delta\lambda_1+\cdots$. This looks at $r\sim k^{1/2}$, with the horizon tending to $x=\infty$. In the Sturm–Liouville form in $x$ the derivative term starts as $[(1-\eta x)R_x]_x$, and the potential through $O(\eta)$ is

$$
-\frac{\mu^2}{4x^2}+\frac{\lambda_0}{4x}-\frac14+\frac{\eta}{4}\left(\frac{\lambda_1}{x}-\lambda_0\delta-y_-x\right).
$$

The leading Whittaker equation with $R=x^{(1-\nu)/2}e^{-x/2}L$ becomes $xL''+(1-\nu-x)L'+[\lambda_0/4-(1-\nu)/2]L=0$. Neumann at zero selects the slow series and decay at large $x$ requires polynomial termination. Hence $L=L_n^{(-\nu)}$, $\lambda_0=2(2n+1-\nu)$. Multiply the first-order equation by $R_0$ and integrate: the leading operator annihilates $R_0$ and the perturbed derivative gives $+\int x R_0'^2\mathrm dx$. The endpoint term for this perturbation behaves as $x^{1-\nu}$ at zero. Thus (40) gives

$$
\lambda_1=-\frac{4\int x R_0'^2\mathrm dx-\lambda_0\delta_c\int R_0^2\mathrm dx-y_{-,c}\int x R_0^2\mathrm dx}{\int R_0^2\mathrm dx/x}.
$$

At $n=0$ the moments of $R_0^2=x^{1-\nu}e^{-x}$ reduce to Gamma integrals. Mathematica verified the expanded operator and gives $\lambda_1=(\nu-1)[\nu+(3\nu-2)\delta_c]/2$, which is $(\delta_c-1)/8$ when $\nu=1/2$. In converting to $\beta$, $\mathrm dv_H^2/\mathrm d\beta=J^2/(1+\delta)^3$, while $\sqrt\delta$ in the leading numerator also varies with $\beta$. Keeping both terms gives the paper's $C_1=JD_c^{3/2}\sqrt{\delta_c}\lambda_0$ and $C_2=JD_c^{3/2}[\lambda_1+\lambda_0^2\delta_c(1+4\delta_c)/4]$, $D_c=1+\beta_c$. The reference values are $0.248821363088$ and $-0.120972554407$. App. B obtains the same solvability condition in $k/r^2$ or its square-root coordinate; the Gaussian zero-node moment method is equivalent after changing variables. The source tests the two terms to $k=1024$ for zero nodes; no uniform remainder estimate or large-$k$ spectrum of growing modes follows from this formal rescaling.

## Source–response split in the vault convention

The paper's radial operator is already the one needed to compute the Green flux in the vault sign convention $(-,+,+)$: take $\bar g_{ab}=-g_{ab}$ and $\bar G^{ab}=-G^{ab}=\bar g^{ab}-\beta u^au^b$ using the same vector $u^a$ (now of norm $-1$). The off-shell action is $-\tfrac12\int\sqrt{|g|}(\bar G^{ab}\partial_a\Phi\partial_b\Phi+\mu^2\Phi^2)$. With $\omega=\delta\Theta$, the outward radial current density in the diagonal chart is $rF(\delta_1\Phi\partial_r\delta_2\Phi-\delta_2\Phi\partial_r\delta_1\Phi)$, whose finite slow–fast part is $-2\nu(\delta_1 A\delta_2 B-\delta_2 A\delta_1 B)$. At a large radial cutoff the leading scalar term in $\Theta^r$ is exactly varied by the leading counterterm; the finite Dirichlet response has potential $2\nu B\delta A$ in these units. Subtract the exact variation of $2\nu AB$ to use the Neumann source $B$. No tangential derivative counterterm is forced by a divergence in the strict window, so this scalar subtraction does not itself yield a corner symplectic term; other finite boundary terms or moving cuts must be accounted for separately. The Green identity shows directly why the AdS contribution vanishes for both allowed variations. At the effective horizon it is an open ingoing problem: if the region is only the exterior, the symplectic balance still includes the horizon term. This example can test a slow-falloff inner product or a perturbative resolvent with boundary conditions held fixed, but it provides neither a closed, positive-frequency quantization basis nor a backreacted instability of BTZ gravity.
