---
paper id: 2611.39230v1
title: "Non-Linear Schrödinger and Korteweg–de Vries from 4d Chern–Simons Theory"
authors:
  - "Roland Bittleston"
publication date: 2026-11-29T01:49
abstract: |-
  The nonlinear Schrödinger and Korteweg–de Vries actions arise by reducing four-dimensional Chern–Simons theory with singular boundary conditions and compensating sources at a double pole. A class of such variational problems has a local normal form, subject to reality, nondegeneracy and holomorphic triviality.
comments: "33 pages + 1 page appendix (arXiv comments); 39 PDF pages"
url: https://arxiv.org/abs/2611.39230v1
summary: "A tractable CPS testbed for fixed singular sources, boundary jet polarizations, and reduced symplectic forms."
tags: []
---

# A Lagrangian space of boundary jets need not kill the boundary potential

At the double pole of $dz$ on $\mathbb{CP}^1$, the **fixed leading field** is semisimple for NLS and nilpotent for KdV. The allowed regular fluctuations form a Lagrangian subspace of the residue pairing, but the affine translate by the fixed singular connection has a nonzero, exact presymplectic potential. Its primitive supplies a source action; omitting it gives the wrong reduced action. For koishi this is a small, exact test of distinguishing vanishing symplectic flux from a differentiable action before sewing. It also isolates a role for boundary holomorphic frames that are not among allowed gauge redundancies.

## Variation on the excised spectral curve (§2)

Take an oriented $\Sigma$ with $dt\wedge dx$, trivial $SL_2(\mathbb C)$ bundle over $\Sigma\times C$, $C=\mathbb{CP}^1$, $w=-1/z$, $\omega=dz=dw/w^2$. A partial connection $a=a_tdt+a_xdx+a_{\bar w}d\bar w$ has $\tilde d=d_\Sigma+\bar\partial_C$, $f=\tilde da+[a,a]/2$. Use the fundamental trace with $h=\mathrm{diag}(1,-1)$, $e=E_{12}$, $f_{\mathfrak g}=E_{21}$ (write $f_{\mathfrak g}$ here for the paper's Lie-algebra $f$), $[h,e]=2e$, $[h,f_{\mathfrak g}]=-2f_{\mathfrak g}$, $[e,f_{\mathfrak g}]=h$. Since $\omega$ is closed away from the puncture, varying $\frac{i}{2\pi}\int\omega\wedge\operatorname{tr}(a\wedge\tilde da+a\wedge[a,a]/3)$ gives the bulk equation $\omega\wedge f=0$ and $\Theta=-\int_\Sigma\operatorname{Res}_0 (dw/w^2)\operatorname{tr}(a\wedge\delta a)$. This convention integrates the spectral circle **counterclockwise**, opposite to the inner boundary orientation. The field-space/exterior signs as in (2.9)–(2.10) give

$$
\Omega=2\int_\Sigma dt\wedge dx\,\operatorname{Res}_{0}\frac{dw}{w^2}\operatorname{tr}(\delta a_t\wedge\delta a_x).
$$

The residue of a smooth $F$ against $dw/w^k$ picks $\partial_w^{k-1}F(0)/(k-1)!$ even when $F$ depends on $\bar w$: only $w^m\bar w^n$ with $m-n=k-1$ survives angle integration and then it scales as $\epsilon^{2n}$. All orders below mean **divisibility by $w$ to the stated power** with smooth quotient. Write $a=a_0+b$, $a_0$ fixed and flat away from the pole. If the jets of $b$ annihilate the residue pairing, $\Theta|_{\rm bc}=-\int_\Sigma\operatorname{Res}(dw/w^2)\operatorname{tr}(a_0\wedge\delta b)$, not zero. Add

$$
S_{\rm source}=-\int_\Sigma\operatorname{Res}\frac{dw}{w^2}\operatorname{tr}(a_0\wedge b).
$$

Note the field-space grading of the paper: this is the sign in its regulated action; one can also fix it directly by expanding the bulk CS expression, whose transgression boundary contribution cancels this term. The resulting integrand is $\operatorname{tr}[b\wedge(\tilde d+\operatorname{ad}a_0)b+b\wedge[b,b]/3]$. On each allowed jet space $b_{\bar w}=O(w)$ while the bracket of the leading pole generator with $b_x+w b_t$ is $O(w^2)$; thus the least convergent term after dividing by $w^4$ grows at most like $|w|^{-1}$, integrable on the spectral disc. All statements here neglect boundaries of $\Sigma$ or impose vanishing integrated total derivatives. With a cut in $\Sigma$, keep those terms and rederive corner data.

## Cartan pole: NLS from the unfixed transverse one-jet (§3, Appendix A)

Set $a_0=ih(dt-wdx)/w^2$, $b_x=O(w)$, $b_t^h=O(w)$, $(b_x+w b_t)^{e,f}=O(w^2)$. In the leading $e,f$ terms $\delta b_x=-w\delta b_t+O(w^2)$ pairs a symmetric trace with an antisymmetric field-space wedge, so vanishes at residue order. Pairing against arbitrary allowed jets forces precisely these same conditions on the annihilator (in the formal Laurent residue space). Infinitesimal gauge parameters and $b_{\bar w}$ belong to $w\mathbb C h+O(w^2)$: their bracket closes, and $[a_{0,t},\varepsilon]$ has no Cartan part and is regular; $[a_{0,x},\varepsilon]=-w[a_{0,t},\varepsilon]$. In $\delta_\varepsilon S_{\rm source}$, the $d_\Sigma\varepsilon$ term is exact on $\Sigma$ and the residue of $\operatorname{tr}[ih[b_x+w b_t,\varepsilon]]/w^4$ vanishes by the orders $w^2\cdot w^2$.

In the holomorphically trivial sector write $a_{\bar w}=g^{-1}\partial_{\bar w}g$, $g(0)=1$. The allowed gauge can remove the Cartan part of $g^{-1}\partial_wg|_0$, not its $e,f$ projection $X=-i(\psi e-\widetilde\psi f_{\mathfrak g})/2$. App. A solves the local frame equation by $g=1+w(X+H+O(w))$, $H$ Cartan, and uses a bump-supported correction to make the representative $g=\exp(wX)$ near $0$. Thus the two complex fields are surviving jets, not a declaration that $a_{\bar w}=0$ by an allowed transformation. The equations with one spectral leg make $a=g^{-1}(\tilde d+L)g$ with $L_{\bar w}=0$ and $L_t,L_x$ holomorphic away from the pole. An at-most-simple correction to $L_t$ and constant correction to $L_x$ suffice, by global meromorphicity with only the prescribed pole. Expand $g^{-1}a_0g=e^{-w\operatorname{ad}X}a_0$. Finiteness of $b_t$ fixes the compensating residue $-P/w$ with $P=-[X,ih]=\psi e+\widetilde\psi f_{\mathfrak g}$; $b_x|_0=0$ fixes $L_x-a_{0,x}=P$. The order-$w$ off-diagonal constraint on $b_x+w b_t$ and the constant Cartan constraint on $b_t$ then give

$$
L_x=-ih/w+P,\qquad L_t=-L_x/w+\tfrac i2(\psi\widetilde\psi h+\psi_x e-\widetilde\psi_x f_{\mathfrak g}).
$$

In $F_{tx}=\partial_tL_x-\partial_xL_t+[L_t,L_x]$, the $1/w$ and Cartan terms cancel. Off diagonal the equations are $i\psi_t=-\psi_{xx}/2+\widetilde\psi\psi^2$ and $-i\widetilde\psi_t=-\widetilde\psi_{xx}/2+\psi\widetilde\psi^2$.

For the action, the paper's $\rho=-\tilde dg\,g^{-1}$ gives the bulk residue $\operatorname{tr}(\rho_xL_t-\rho_tL_x)$ against $dw/w^2$. The $CS(L)$ term vanishes since there is no $\bar w$ leg/derivative; for $g=\exp[w B(|w|)X]$, the cubic Maurer–Cartan term has angular weight at least three, which cannot cancel the weight $-1$ of $\omega$. Expanding $\rho_j=-wX_j-w^2[X,X_j]/2-w^3[X,[X,X_j]]/6$ and the left derivative $g^{-1}\partial_jg$ with alternating adjoint signs, the bulk residue is $\widetilde\psi_x\psi_x/2-i(\widetilde\psi\psi_t-\psi\widetilde\psi_t)/4$. The source residue adds the same first-order-in-time piece and $\widetilde\psi^2\psi^2/2$: the background conjugation term is zero because both legs are proportional to $dt-wdx$. Thus, up to a time-boundary derivative,

$$
S_{\rm CNLS}=\int dt\,dx\,[-i\widetilde\psi\psi_t+\widetilde\psi_x\psi_x/2+\widetilde\psi^2\psi^2/2].
$$

The equal-time potential is $-i\int dx\,\widetilde\psi\delta\psi$. Spectral conjugation paired with $Y\mapsto-\gamma^{-1}Y^\dagger\gamma$ fixes the background. $\gamma=1$ gives $\widetilde\psi=-\bar\psi$ (focusing, $\kappa=-1$); $\gamma=\mathrm{diag}(1,-1)$ gives $\widetilde\psi=+\bar\psi$ (defocusing, $\kappa=+1$), with an overall negative sign relative to the standard defocusing real action. Do not lose this sign when comparing phase spaces rather than equations of motion.

## Nilpotent pole: KdV and the first Poisson structure (§4)

Now $a_0=-(f_{\mathfrak g}-we)(dt-wdx)/w^2$. The conditions are $b_t^e=O(w)$, $b_t^f,b_t^h=O(1)$; $b_x^e=O(w^2)$, $b_x^{f,h}=O(w)$ and $(b_x+w b_t)^h=O(w^2)$. Isotropy pairs $b_t^e$ with $b_x^f$ and $b_t^f$ with $b_x^e$, each $O(w^2)$; the Cartan piece is symmetric in its two trace slots and therefore drops at first order. Independent low jets give the same conditions on the annihilator. The strict gauge algebra is now $w\mathbb C f_{\mathfrak g}+O(w^2)$, also used for $b_{\bar w}$, and the same source construction gives finite action. In this case $[b_x+w b_t,\varepsilon]^e=O(w^4)$, $[b_x+w b_t,\varepsilon]^f=O(w^3)$, exactly what is needed when the $e$-part of $a_0$ carries one fewer pole. The weaker transformation $\varepsilon=\beta(t)(we-f_{\mathfrak g})+O(w)$ with the precise graded orders in (4.20) implements a residual symmetry, rather than being in the strict gauge algebra.

Trivialize the fibre again; the quotient by the $f_{\mathfrak g}$ line keeps $B=ve-rh$. Expand $e^{-w\operatorname{ad}B}$: $[B,f_{\mathfrak g}]=2rf_{\mathfrak g}+vh$, which sets both the compensating residue and the finite correction to $L_x$. The $O(w^2)$ constraint on $b_x^e$ gives $v_x+v^2-2r=0$. The remaining conditions determine the constant $e,h$ legs of $L_t$, leaving $c$ unfixed at this point:

$$
L_x=f_{\mathfrak g}/w-e+vh+2rf_{\mathfrak g},\qquad
L_t=-L_x/w-v_xe+r_xh+cf_{\mathfrak g}.
$$

Protect the order of eliminations: with $2r=v_x+v^2$ the upper component of flatness is identically zero; the diagonal gives $c=-v_t+r_{xx}+2rv_x$. The lower component $2r_t-c_x+2cv-4rr_x=0$ then reduces to $u_t-u_{xxx}/4-3u u_x=0$ with $u=v_x$. The weaker gauge transformation acts on the quotient by $\delta v=\beta(t)$, $\delta r=v\beta(t)$ (4.52–53), explaining the shift zero mode. Real KdV uses elementwise conjugation giving $\mathfrak{sl}_2(\mathbb R)$.

Expanding the same two Maurer–Cartan jets as above gives, after integration by parts on $\Sigma$ (4.63, 4.67, 4.71), bulk density $2rv_t+2r_x^2-2r^2v_x-cv_x$ and source pieces $2rv_t+r^2v_x$ and $c(2r-v^2)-3r^2v_x$. Before those integrations their sum differs from the sum in (4.72) by $-2\partial_t(vr)+(4/3)\partial_x(vr^2)$. Thus $c$ multiplies $2r-v_x-v^2$ and drops when the fibre solution for $r$ is used, not because its own flatness equation has been substituted. The resulting density differs from

$$
2v_tv_x+\tfrac12 v_{xx}^2-2v_x^3
$$

by $\partial_t(2v^3/3)+\partial_x(vv_x^2-v^5/5)$. Variation of the reduced density gives $-4\partial_xv_t+v_{xxxx}+12v_xv_{xx}$. In equal-time CPS conventions $\Omega=\delta\Theta$, $\Theta=2\int v_x\delta v\,dx$, $i_{X_H}\Omega=-\delta H$, this reduction gives $H=\int(2u^3-u_x^2/2)dx$ and $u_t=(\partial_x/4)\delta H/\delta u$, assuming no spatial boundary flux, fixing the global sector of the potential and removing the shift kernel. This is a first Poisson structure, not the Virasoro one; §1.1 compares different spectral $\omega$ and Hamiltonians of affine Gaudin realizations. For nonperiodic endpoint data, the recorded exact terms are part of the candidate corner changes, not license to discard them.

## Local equivalence of variational problems, not just field equations (§5)

A rank-one $N:T^*\Sigma\to T^*\Sigma$ with $N^2=0$ is locally $dt\otimes\partial_x$. Its image is a line $L\subset T^*\Sigma$; the nowhere-zero second-order pole defines the Lie-algebra line $\mathfrak t$ and $\mathfrak s=\mathfrak t^\perp$ for the trace. A flat singular background $\alpha$ has $w\alpha_t+\alpha_x=O(1)$, $w\alpha_x=O(1)$. Regular $\beta$ satisfies $\beta_\Sigma\in L\otimes\mathfrak s+O(w)$, $(w\mathrm{id}+N)\lrcorner\beta\in w L\otimes\mathfrak t+O(w^2)$, and $\beta_{\bar w},\varepsilon\in w\mathfrak t+O(w^2)$ (5.8–9). The leading vectors annihilate the trace cross-terms. Notice that for nilpotent $\mathfrak t$ it lies inside $\mathfrak s$, so this is not a direct-sum splitting. In a holomorphically trivial fibre take $L_{0,t}=Q/w^2-P/w+A_t$, $L_{0,x}=-Q/w+A_x$. Taking trace with $Q$ of the $w^{-2}$ equation gives $\partial_x\operatorname{tr}Q^2=0$; on the $w^{-1}$ equation, replace $[Q,A_x]$ via the $w^{-2}$ equation to get $\partial_x\operatorname{tr}(PQ)=\tfrac12\partial_t\operatorname{tr}Q^2$.

The Mason–Sparling normal form invoked by the author needs the indicated real structure and nondegeneracy: $\operatorname{tr}Q^2\ne0$ in the NLS case (explicitly $SU(2)$, with analogous split case); $\operatorname{tr}Q^2=0,\ \operatorname{tr}(PQ)>0$ in the $SL_2(\mathbb R)$ KdV case. It first puts $\alpha$ in on-shell Lax form; a further transformation, built from the background solution jet and a radial bump, moves that data into a regular fluctuation $b_0$ around the standard singular $a_0$. On full fluctuating fields $b=b_0+\theta\beta\theta^{-1}$; trace invariance gives background covariance of the relative action, then transgression gives $S[\beta;\alpha]=S[b;a_0]-S[b_0;a_0]$. The cross transgression has vanishing residue since both regular directions obey the isotropic conditions. This is stronger than having similar zero-curvature equations but is only local in $\Sigma$ and only in the stated fibre sector.

**Verified:** Recomputed the residue pairing and source cancellation with fixed $\delta a_0=0$; Mathematica evaluated exact Lax curvatures, both bulk and source residues, the displayed total derivatives and both reduced Euler–Lagrange equations. Sage checked the $\mathfrak{sl}_2$ brackets, trace and nilpotent/semisimple distinctions in the fundamental representation. **Assumptions:** one spectral pole, holomorphic triviality, local normal coordinates and appropriate real structures; discard total derivatives only on closed/support-controlled $\Sigma$. **Not verified:** global gauge/topological sectors, Mason–Sparling classification beyond the quoted local hypotheses, a full derived BFV calculation or a finite-region corner charge algebra. The actionable next comparison is to keep the $\Sigma$-boundary terms and see which polarizations make the interface potential cancel between oppositely oriented regions.
