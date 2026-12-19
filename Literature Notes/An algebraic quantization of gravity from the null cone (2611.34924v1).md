---
paper id: 2611.34924v1
title: An algebraic quantization of gravity from the null cone
authors: [Venkatesa Chandrasekaran]
publication date: 2026-11-25T18:58
abstract: "We propose a background independent quantization of vacuum general relativity on four dimensional Lorentzian spacetimes. Starting from first order gravity, we solve the gravitational constraints on intersecting null cones of a bulk subregion and obtain the reduced phase space at finite $G_N$. We promote its canonical Poisson brackets to commutation relations and use deformations of the reduced action to define an algebra of observables. Equipped with this, we use Gaussian wavefunctions of canonical pairs to construct a nonperturbative Hilbert space representation, for which this algebra generates a type I factor. By composing amplitudes between states prepared on null cones, we then obtain a Lorentzian path integral in which each sum over intermediate states converges absolutely. As a check, we compute the amplitude for graviton pair creation and annihilation on a null cone nonperturbatively in $G_N$ and find a finite closed form expression, even though expanding first in $G_N$ yields a logarithmic divergence. We next use diffeomorphism invariance of the path integral to show that a macroscopic causal diamond with a given maximum size has a finite dimensional Hilbert space. From the Lorentzian trace we obtain the Bekenstein Hawking entropy for marginally trapped surfaces and calculate its logarithmic correction for large Schwarzschild black holes, recovering at one loop the coefficient Sen obtained through Euclidean methods. We end by deriving the semiclassical Einstein equations to one loop as the low energy limit of this theory."
comments: "54 pages + appendices, 34 figures"
pdf: "[[Attachments/Assets/An algebraic quantization of gravity from the null cone (2611.34924v1).pdf]]"
url: https://arxiv.org/abs/2611.34924v1
tags: []
---

# JT Prototype

![[Attachments/截屏2026-12-01 15.20.46.png]]

Consider a 2d Lorentzian causal diamond $\displaystyle{\mathscr{D}}$, whose past and future tips are excised by two spacelike hypersurfaces $\displaystyle{\Sigma _{0}}$ and $\displaystyle{\Sigma _{1}}$, respectively. The boundary of $\displaystyle{\mathscr{D}}$ consists of

$$\begin{align}
\partial \mathscr{D} & =\Sigma _{0}\cup \mathscr{H}_{p}\cup \mathscr{H}_{q}\cup \Sigma _{1}
\end{align}$$

where $\displaystyle{\mathscr{H}_{p}}$ and $\displaystyle{\mathscr{H}_{q}}$ are the incoming and outgoing null cones, respectively. They intersect at the two corners

$$\begin{align}
S & =\mathscr{H}_{p}\cap \mathscr{H}_{q} \\
 & =(S_{L},S_{R})
\end{align}$$

let $\displaystyle{\Sigma}$ be the spacelike geodesic (ensured by eom of JT gravity) joining $\displaystyle{S_{L}}$ and $\displaystyle{S_{R}}$, with proper length $\displaystyle{w}$.

Consider JT gravity coupled to a massless real scalar field $\displaystyle{\varphi}$ (corresponding to gravitational radiation polarizations in the 4d theory), with action

$$\begin{align}
S[e,\omega,Y,\Phi,\varphi] & =\int _{\mathscr{D}}\left(Y_{\mu}T^{\mu}+\Phi(\mathrm{d}\omega ^{01}+L^{-2}_{\mathrm{AdS}}\epsilon _{g})-\dfrac{1}{2}\mathrm{d}\varphi \wedge \star \mathrm{d}\varphi\right)+S_{\partial \mathscr{D}}
\end{align}$$

where $\displaystyle{e^{\mu}_{a}}$ is the zweibein, $\displaystyle{\omega _{a}^{~\mu \nu}}$ is the spin connection, $\displaystyle{\Phi}$ is the dilaton, and $\displaystyle{Y_{\mu}}$ is the Lagrange multiplier imposing the torsion free condision

$$\begin{align}
T^{\mu} & =\mathrm{d}e^{\mu}+\omega ^{\mu}_{~\nu}\wedge e^{\nu}=0
\end{align}$$

$\displaystyle{L_{\mathrm{AdS}}}$ is the AdS radius, $\displaystyle{\epsilon _{g}=e^{0}\wedge e^{1}}$ is the spacetime volume 2-form. The variation of the dilaton gives

$$\begin{align}
\mathrm{d}\omega ^{01}+L^{-2}\epsilon _{g} & =0 \\
\implies R & =-\dfrac{2}{L_{\mathrm{AdS}}^{2}}
\end{align}$$

---

Eliminating the independent spin connection and Lagrange multiplier, we obtain the usual second order action

$$\begin{align}
S_{\mathrm{JT}} & =\int _{\mathscr{D}}\mathrm{d}^{2}x\sqrt{ -g }\Phi(R+2L^{-2}_{\mathrm{AdS}})-\dfrac{1}{2}\int _{\mathscr{D}} \mathrm{d}\varphi \wedge \star \mathrm{d}\varphi+S_{\partial \mathscr{D}}
\end{align}$$

---

With the curvature fixed (partially onshell, eom of $\displaystyle{Y_{\mu}}$ and $\displaystyle{\Phi}$ are imposed), we use global coordinates $\displaystyle{\tau,\sigma}$ centered at the midpoint of $\displaystyle{\Sigma}$,

$$\begin{align}
\mathrm{d}s^{2} & =L_{\mathrm{AdS}}^{-2}\sec ^{2}\sigma(-\mathrm{d}\tau ^{2}+\mathrm{d}\sigma ^{2})
\end{align}$$

the corners and hypersurfaces are located at

$$\begin{align}
S_{L}: & (\tau,\sigma)=(0,-\sigma _{S}) \\
S_{R}: & (\tau,\sigma)=(0,\sigma _{S}) \\
\mathscr{H}_{p}: & \tau=|\sigma|-\sigma _{S} \\
\mathscr{H}_{q}: & \tau=\sigma _{S}-|\sigma|
\end{align}$$

let $\displaystyle{\lambda}$ denote the signed proper distance from the spatial midpoint along a constant-$\displaystyle{\tau}$ slice

$$\begin{align}
\lambda(\sigma) & =L_{\mathrm{AdS}}\int _{0}^{\sigma}\sec s\mathrm{d}s \\
 & =L_{\mathrm{AdS}}\mathrm{arsinh}(\tan \sigma)
\end{align}$$

consequently

$$\begin{align}
w & =2\lambda(\sigma _{S}) \\
 & =2L_{\mathrm{AdS}}\mathrm{arsinh}(\tan \sigma _{S})
\end{align}$$

for a fixed parameter $\displaystyle{0<\epsilon<1}$, the endpoints of the past cap $\displaystyle{\Sigma _{0}}$ are located at

$$\begin{align}
\lambda & =\pm \lambda _{c}, & \lambda _{c} & =\dfrac{\epsilon w}{2}
\end{align}$$

along the right incoming null generator, take the affine parameter $\displaystyle{u}$ normalized by

$$\begin{align}
u|_{\Sigma _{0}} & =0 \\
\partial _{u}\lambda|_{\Sigma _{0}} & =1
\end{align}$$

then the affine distance from $\displaystyle{\Sigma _{0}}$ to $\displaystyle{S _{R}}$ is given by

$$\begin{align}
u_{*} & := u|_{S_{R}} \\
 & = L_{\mathrm{AdS}} \dfrac{\sinh(w/2L_{\mathrm{AdS}})-\sinh(\lambda _{c}/L_{\mathrm{AdS}})}{\cosh(\lambda _{c}/L_{\mathrm{AdS}})}
\end{align}$$

we introduce a dimensionless parameter on either incoming null generator

$$\begin{align}
v & =\dfrac{2|\lambda|}{w}, & v\in[\epsilon,1]
\end{align}$$

so that the parameter range remains fixed under variations of $\displaystyle{w}$.

Take a variation of the second order action with respect to $\displaystyle{g^{ab}}$

$$\begin{align}
g_{ab}\nabla ^{2}\Phi-\nabla _{a}\nabla _{b}\Phi-\dfrac{\Phi}{L_{\mathrm{AdS}}^{2}}g_{ab} & =\nabla _{a}\varphi \nabla _{b}\varphi-\dfrac{1}{2}g_{ab}\nabla _{c}\varphi \nabla ^{c}\varphi
\end{align}$$

and contracting the eom with null generators (supposed to be $\displaystyle{\ell ^{a}}$, which satisfies $\displaystyle{g_{ab}\ell ^{a}\ell ^{b}=0,\ell ^{a}\nabla _{a}\ell ^{b}=0}$, and $\displaystyle{\ell ^{a}\nabla _{a}=\partial _{u}}$), we obtain

$$\begin{align}
\partial _{u}^{2}\Phi & =-(\partial _{u}\varphi)^{2}, & \implies \Phi(u) & =\Phi(0)+u \partial _{u}\Phi(0)-\int _{0}^{u}\mathrm{d}u'(u-u')(\partial _{u'}\varphi)^{2}
\end{align}$$

the auther formally defines the symplectic potential

$$\begin{align}
\Theta & =p_{u_{*}}\delta u_{*}+\sum _{i=L,R}\int _{\epsilon}^{1}(\partial _{v}\varphi _{i})\delta \varphi _{i}\mathrm{d}v+\int _{\Sigma _{0}}\pi _{\varphi}\delta \varphi\mathrm{d}x+\sum _{i=L,R}\Phi(S_{i})\delta \Gamma _{i}
\end{align}$$

here $\displaystyle{p_{u_{*}}}$ and $\displaystyle{\pi _{\varphi}}$ are the canonical momenta conjugate to $\displaystyle{u_{*}}$ and $\displaystyle{\varphi|_{\Sigma _{0}}}$, $\displaystyle{\Gamma _{i}}$ is the repidity of the local Lorentz frame at each corner $\displaystyle{S_{i}}$. We shall take this expression as an input for the subsequent discussion.

---

Gpt gives an quantatitive derivation as follows. The symplectic potential density of the first order action reads

$$\begin{align}
\theta & =Y_{\mu}\delta e^{\mu}+\Phi \delta \omega ^{01}-\star \mathrm{d}\varphi \delta \varphi
\end{align}$$

integrating from $\displaystyle{S_{L}}$ to $\displaystyle{S_{R}}$, the third term gives

$$\begin{align}
\Theta|_{\varphi} & =\sum _{i=L,R}\int _{\epsilon}^{1}\partial _{v}\varphi _{i}\delta \varphi _{i}\mathrm{d}v+\int _{\Sigma _{0}}\pi _{\varphi}\delta \varphi _{0}\mathrm{d}x
\end{align}$$

take a reference zweibein $\displaystyle{\bar{e}^{i}}$ and express a general zweibein as

$$\begin{align}
e^{0} & =\cosh \beta \bar{e}^{0}+\sinh \beta \bar{e}^{1} \\
e^{1} & =\sinh \beta \bar{e}^{0}+\cosh \beta \bar{e}^{0}
\end{align}$$

here $\displaystyle{\beta}$ is the rapidity of the local Lorentz frame, which is allowed to vary. The corresponding spin connection is

$$\begin{align}
\omega ^{01} & =\bar{\omega}^{01}-\mathrm{d}\beta
\end{align}$$

then

$$\begin{align}
\delta e^{0} & =\cosh \beta \delta \bar{e}^{0}+\sinh \beta \delta \bar{e}^{1}+e^{1}\delta \beta \\
\delta e^{1} & =\sinh \beta \delta \bar{e}^{0}+\cosh \beta \delta \bar{e}^{1}+e^{0}\delta \beta \\
\delta \omega ^{01} & =\delta \bar{\omega}^{01}-\mathrm{d}\delta \beta
\end{align}$$

substituting these into the symplectic potential

$$\begin{align}
Y_{\mu}\delta e^{\mu} & =\bar{Y}_{\mu}\delta \bar{e}^{\mu}+(Y_{0}e^{1}+Y_{1}e^{0})\delta \beta \\
\implies \theta & =\bar{Y}_{\mu}\delta \bar{e}^{\mu}+\Phi \delta \bar{\omega}^{01}-\star \mathrm{d}\varphi \delta \varphi+(Y_{0}e^{1}+Y_{1}e^{0})\delta \beta-\Phi \mathrm{d}\delta \beta \\
 & \overset{\text{eom for } \omega ^{01}}{\approx}\bar{Y}_{\mu}\delta \bar{e}^{\mu}+\Phi \delta \bar{\omega}^{01}-\star \mathrm{d}\varphi \delta \varphi-\mathrm{d}(\Phi \delta \beta)
\end{align}$$

in the last step we use the eom for $\displaystyle{\omega ^{01}}$

$$\begin{align}
\mathrm{d}\Phi+Y_{0}e^{1}+Y_{1}e^{0} & =0
\end{align}$$

the integration of the last term contributes the $\displaystyle{\sum _{i=L,R}\Phi(S_{i})\delta \Gamma _{i}}$. Take

$$\begin{align}
\bar{e}^{0} & =L_{\mathrm{AdS}}\sec \sigma \mathrm{d}\tau \\
\bar{e}^{1} & =L_{\mathrm{AdS}}\sec \sigma \mathrm{d}\sigma \\
\bar{\omega}^{01} & =\tan \sigma \mathrm{d}\tau
\end{align}$$

then

$$\begin{align}
\delta \bar{e}^{0} & =L_{\mathrm{AdS}}\sec \sigma\left(\tan \sigma \delta \sigma \mathrm{d}\tau+\mathrm{d}\delta \tau\right) \\
\delta \bar{e}^{1} & =L_{\mathrm{AdS}}\sec \sigma\left(\tan \sigma \delta \sigma \mathrm{d}\sigma+\mathrm{d}\delta \sigma\right) \\
\delta \bar{\omega}^{01} & =\sec ^{2}\sigma \delta \sigma \mathrm{d}\tau+\tan \sigma \mathrm{d}\delta \tau
\end{align}$$

restricting the eom for $\displaystyle{\omega ^{01}}$ to the reference zweibein, we obtain

$$\begin{align}
\bar{Y}_{0} & =-\dfrac{\cos \sigma}{L_{\mathrm{AdS}}}\partial _{\sigma}\Phi \\
\bar{Y}_{1} & =-\dfrac{\cos \sigma}{L_{\mathrm{AdS}}}\partial _{\tau}\Phi
\end{align}$$

therefore

$$\begin{align}
\bar{Y}_{\mu}\delta \bar{e}^{\mu}+\Phi \delta \bar{\omega}^{01} & =\mathrm{d}[(\Phi \tan \sigma-\partial _{\sigma}\Phi)\delta \tau-\partial _{\tau}\Phi \delta \sigma] \\
 & -(T_{\tau \sigma}\mathrm{d}\tau+T_{\sigma \sigma}\mathrm{d}\sigma)\delta \tau-(T_{\tau \tau}\mathrm{d}\tau+T_{\tau \sigma}\mathrm{d}\sigma)\delta \sigma
\end{align}$$

here we have used the eom for the metric. Integrating over $\displaystyle{\mathscr{H}_{p}\cup \Sigma _{0}}$, since

$$\begin{align}
\delta \tau|_{S_{L},S_{R}}=0,\quad \delta \sigma|_{S_{L/R}}=\mp \delta \sigma _{S},
\end{align}$$

we have

$$\begin{align}
\int _{\mathscr{H}_{p}\cup \Sigma _{0}}(\bar{Y}_{\mu}\delta \bar{e}^{\mu}+\Phi \delta \bar{\omega}^{01}) & =p_{w}\delta w=p_{u_{*}}\delta u_{*} \\
p_{w} & =-\dfrac{\cos \sigma _{S}}{2L_{\mathrm{AdS}}}(\partial _{\tau}\Phi(S_{L})+\partial _{\tau}\Phi(S_{R})) \\
 & -\int _{\mathscr{H}_{p}\cup \Sigma _{0}}(T_{\tau \sigma}\mathrm{d}\tau+T_{\sigma \sigma}\mathrm{d}\sigma) \dfrac{\partial \tau}{\partial w} \\
 & -\int _{\mathscr{H}_{p}\cup \Sigma _{0}}(T_{\tau \tau}\mathrm{d}\tau+T_{\tau \sigma}\mathrm{d}\sigma) \dfrac{\partial \sigma}{\partial w} \\
p_{u_{*}} & =p_{w} \dfrac{\mathrm{d}w}{\mathrm{d}u_{*}}
\end{align}$$

---

The sympectic form

$$\begin{align}
\Omega & =\delta \Theta \\
 & =\delta p_{u_{*}}\wedge\delta u_{*}+\sum _{i=L,R}\int _{\epsilon}^{1}\delta(\partial _{v}\varphi _{i})\wedge\delta \varphi _{i}\mathrm{d}v+\int _{\Sigma _{0}}\delta\pi _{\varphi}\wedge\delta \varphi\mathrm{d}x+\sum _{i=L,R}\delta\Phi(S_{i})\wedge\delta \Gamma _{i}
\end{align}$$

we first quantize the sector in which the corner values of the dilaton are fixed, i.e.,

$$\begin{align}
\delta \Phi(S_{i}) & =0, & i=L,R
\end{align}$$

and quotient out the degenerate directions generated by $\displaystyle{\dfrac{\delta}{\delta \Gamma _{i}}}$. The reduced symplectic form is the

$$\begin{align}
\Omega|_{\delta \Phi(S_{i})=0} & =\delta p_{u_{*}}\wedge \delta u_{*}+(\varphi \text{ part})
\end{align}$$

here the $\displaystyle{\delta p_{u_{*}}\wedge \delta u_{*}}$ is independent of the $\displaystyle{\varphi}$ part (2.8/9 in the paper), therefore we can quantize each part separately.

For the clock sector, $\displaystyle{\Omega _{\mathrm{clock}}=\delta p_{u_{*}}\wedge \delta u_{*}}$ here $\displaystyle{u_{*}\in(0,+\infty),p_{u_{*}}\in \mathbb{R}}$. The Hilbert space is chosen to be $\displaystyle{\mathcal{H}_{\mathrm{clock}}=L^{2}(\mathbb{R}_{+},\mathrm{d}u_{*})}$, wave function $\displaystyle{\psi(u_{*})}$ and operator $\displaystyle{\hat{u}_{*}}$ is defined as

$$\begin{align}
\hat{u}_{*}\psi(u_{*}) & =u_{*}\psi(u_{*})
\end{align}$$

since translation generated by $\displaystyle{p_{u_{*}}}$ does not preserve the domain $u_{*}\in(0,+\infty)$, the momentum operator must be defined as

$$\begin{align}
\mathcal{Q}(u_{*}p_{u_{*}}) & =\dfrac{1}{2}(\hat{u}_{*}\hat{p}_{u_{*}}+\hat{p}_{u_{*}}\hat{u}_{*}) \\
 & =-i\hbar\left( u_{*}\dfrac{\partial}{\partial u_{*}}+\dfrac{1}{2} \right)
\end{align}$$

for the matter sector, there exists a single constant mode on $\displaystyle{\mathscr{H}_{p}\cup \Sigma _{0}}$, which can be taken to be

$$\begin{align}
q_{1} & =\int _{\Sigma _{0}}\rho(x)\varphi _{0}(x)\mathrm{d}x, & \int _{\Sigma _{0}}\rho(x)\mathrm{d}x=1
\end{align}$$

with canonical momentum

$$\begin{align}
p_{1} & =\int _{\Sigma _{0}}\pi _{\varphi}\mathrm{d}x+\sum _{i=L,R}(\varphi _{i}(1)-\varphi _{i}(\varepsilon))
\end{align}$$

for other oscillator modes, we formally introduce the Darboux coordinates $\displaystyle{(q_{n},p_{n}), n\geqslant 2}$, satisfying

$$\begin{align}
[\hat{q}_{j},\hat{p}_{k}] & =i\hbar \delta _{jk}
\end{align}$$

we choose a pure Gaussian state $\displaystyle{\ket{\Omega _{\varphi}}}$, and arbitrarily choose the central values $\displaystyle{q_{j}^{0},p_{j}^{0}}$ and width $\displaystyle{\Delta q_{j}>0}$ (actually different choices may lead to unitarily inequivalent theories). Define the annihilation operator

$$\begin{align}
\mathfrak{a}_{j} & =\dfrac{\hat{q}_{j}-q^{0}_{j}}{2\Delta q_{j}}+\dfrac{i\Delta q_{j}}{\hbar}(\hat{p}_{j}-p^{0}_{j}), & j=1,2,\dots \\
\implies \ket{n}  & =\prod _{n_{j}>0}\dfrac{(\mathfrak{a}_{j}^{\dagger})^{n_{j}}}{\sqrt{ n_{j}! }}\ket{\Omega _{\varphi}}  \\
\implies \mathcal{H}_{\varphi} & \simeq \bigoplus^{\infty}_{m=0} \mathrm{Sym}^{m}\ell ^{2}(\mathbb{N}),\quad m=\sum _{j}n_{j}
\end{align}$$

put these two sectors together

$$\begin{align}
\mathcal{H}_{\Sigma} & =L^{2}(\mathbb{R}_{+},\mathrm{d}u_{*})\otimes \mathcal{H}_{\varphi}
\end{align}$$

and then restricting the size of the causal diamond to be finite, i.e.,

$$\begin{align}
P_{\mathscr{D}} & =\mathbf{1}_{[0,\ell(\mathscr{D})]}(\hat{u}_{*}) \\
\implies \mathcal{H}_{\mathscr{D}} & =P_{\mathscr{D}}\mathcal{H}_{\Sigma} \\
 & \simeq L^{2}([0,\ell(\mathscr{D})],\mathrm{d}u_{*})\otimes \mathcal{H}_{\varphi}
\end{align}$$

although the size of the causal diamond is bounded, the resulting Hilbert space $\displaystyle{\mathcal{H}_{\mathscr{D}}}$ is still infinite-dimensional, even if the matter sector is restricted to a single state.

# 4d Gravity

![[Attachments/截屏2026-12-02 15.13.05.png]]

The geometric setup is quite similar as the JT gravity case. The Plebański action is given by

$$\begin{align}
I[B,\omega,\Phi] & =\dfrac{1}{16\pi G}\int _{\mathscr{D}}\left( B_{\mu \nu}\wedge F^{\mu \nu}-\dfrac{1}{2}\Phi _{\mu \nu \rho \sigma}B^{\mu \nu}\wedge B^{\rho \sigma} \right)+I_{\partial \mathscr{D}}
\end{align}$$

where $\displaystyle{\omega}$ is the spin connection, $\displaystyle{B}$ is a Lie-algebra-valued 2-form, $\displaystyle{F}$ is the curvature of the spin connection

$$\begin{align}
F^{\mu \nu}{}_{ab} & =\nabla _{a}\omega _{b}^{~\mu \nu}-\nabla _{b}\omega _{a}^{~\mu \nu}+\omega _{a~\rho}^{~\mu}\omega _{b}^{~\rho \nu}-\omega _{b~\rho}^{\mu}\omega _{a}^{~\rho \nu}
\end{align}$$

and the Lagrangian multiplier $\displaystyle{\Phi _{\mu \nu}}$ satisfies the same symmetry properties as Riemann tensor, and $\displaystyle{\epsilon ^{\mu \nu \rho \sigma}\Phi _{\mu \nu \rho \sigma}=4\Lambda}$. Here $\displaystyle{\epsilon _{0123}=1}$. Varying the tracefree part of $\displaystyle{\Phi}$ imposes (which is called the *simplicity constraint* in the literature)

$$\begin{align}
\mathfrak{S}^{\mu \nu \rho \sigma} & =B^{\mu \nu}\wedge B^{\rho \sigma}+\dfrac{1}{24}\epsilon ^{\mu \nu \rho \sigma}\epsilon _{\alpha \beta \gamma \delta}B^{\alpha \beta}\wedge B^{\gamma \delta}=0
\end{align}$$

we choose the following solution

$$\begin{align}
B^{\mu \nu} & =\dfrac{1}{2}\epsilon ^{\mu \nu}{}_{\rho \sigma}e^{\rho}\wedge e^{\sigma}
\end{align}$$

with $\displaystyle{g_{ab}=\eta _{\mu \nu}e^{\mu}_{~a}e^{\nu}_{~b}}$. Plug back into the action, we obtain the Palatini action (which is the real starting point)

$$\begin{align}
I & =\dfrac{1}{32\pi G_{N}}\int _{\mathscr{D}}\epsilon _{\mu \nu \rho \sigma}e^{\mu}\wedge e^{\nu}\wedge\left( F^{\rho \sigma}-\dfrac{\Lambda}{6}e^{\rho}\wedge e^{\sigma} \right)+I_{\partial \mathscr{D}}
\end{align}$$

---

With the assumption of nondegeneracy, the simplicity constraint has four branches

$$\begin{align}
\mathrm{I}^{\pm}: & &  B^{\mu \nu} & =\pm e^{\mu}\wedge e^{\nu} \\
\mathrm{II}^{\pm}: &  & B^{\mu \nu} & =\pm \dfrac{1}{2}\epsilon ^{\mu \nu}{}_{\rho \sigma}e^{\rho}\wedge e^{\sigma}
\end{align}$$

the author explicitly chooses the branch II⁺. For branch I, plug the solution to the action and we obtain

$$\begin{align}
I_{\mathrm{I}^{\pm}} & =\dfrac{1}{16\pi G_{N}}\int _{\mathscr{D}}\left(\pm e_{\mu}\wedge e_{\nu}\wedge F^{\mu \nu}+2\Lambda \epsilon _{g}\right)+I_{\partial \mathscr{D}}
\end{align}$$

its symplectic potential

$$\begin{align}
\theta _{\mathrm{I}^{\pm}} & =\mp \dfrac{1}{16\pi G_{N}}\mathrm{d}(e_{\mu}\wedge \delta e^{\mu})
\end{align}$$

therefore there is no local propagating dofs, and $\displaystyle{\mathrm{I}^{\pm}}$ are called topological branches. For branch $\displaystyle{\mathrm{II}^{-}}$

$$\begin{align}
I_{\mathrm{II}^{-}} & =\dfrac{1}{32\pi G_{N}}\int _{\mathscr{D}}\epsilon _{\mu \nu \rho \sigma}e^{\mu}\wedge e^{\nu}\wedge\left(-F^{\rho \sigma}-\dfrac{\Lambda}{6}e^{\rho}\wedge e^{\sigma}\right)+I_{\partial \mathscr{D}} \\
\xrightarrow{\text{eliminating }\omega} & =-\dfrac{1}{16\pi G_{N}}\int(R+2\Lambda)\epsilon _{g}+I_{\partial \mathscr{D}}
\end{align}$$

For $\Lambda=0$, the two gravitational branches have opposite bulk actions. Including both branches in the path integral may give rise to the so-called cosine problem.

---

To eliminate the boundary terms proportional to $\displaystyle{\delta \omega}$ in the variation of the total action, we choose the following boundary action

$$\begin{align}
I_{\partial \mathscr{D}} & =\sum _{s=p,q}I_{\mathscr{H}_{s}}+\dfrac{1}{8\pi G_{N}}\left(\int _{\Sigma _{0}}\epsilon _{\Sigma}K_{0}-\int _{\Sigma _{1}}\epsilon _{\Sigma}K_{1}+\int _{\partial \Sigma _{0}}\mu \log(-n_{0}\cdot \ell _{p})+\int _{\partial \Sigma _{1}}\mu \log(-n_{1}\cdot \ell _{q})-\int _{S}\mu \log(-\ell _{p}\cdot \ell _{q}/2)\right) \\
I_{\mathscr{H}_{p}} & =\dfrac{1}{8\pi G_{N}}\left(\int _{\mathscr{H}_{p}}\eta _{p}(\kappa _{p}+\Theta _{(\ell _{p})})-\int _{S}\mu+\int _{\partial \Sigma _{0}}\mu\right) \\
I_{\mathscr{H}_{q}} & =-\dfrac{1}{8\pi G_{N}}\left(\int _{\mathscr{H}_{q}}\eta _{q}(\kappa _{q}+\Theta _{(\ell _{q})})-\int _{\partial \Sigma _{1}}\mu+\int _{S}\mu\right)
\end{align}$$

here $\displaystyle{\epsilon _{\Sigma}}$ is the volume form of the spatial slice, $\displaystyle{n_{i}}$ are the future-directed unit normal to the spatial slices $\displaystyle{\Sigma _{i}}$, with $\displaystyle{K_{i}}$ the trace of the extrinsic curvature of $\displaystyle{\Sigma _{i}}$. For each null boundary $\displaystyle{\mathscr{H}_{s},s=p,q}$, we introduce a future-directed null generator $\displaystyle{\ell _{s}^{\mu}=\partial _{u_{s}}}$ with $\displaystyle{u_{s}}$ the parameter, a foliation by spacelike cuts, and a null normal $\displaystyle{n_{s}}$ so that $\displaystyle{n_{s}}$ is orthogonal to these cuts and normalized by $\displaystyle{n_{s}\cdot \ell _{s}=-1}$. For $\displaystyle{\mathscr{H}_{s}}$ and $\displaystyle{\Sigma _{i}}$, we define the projectors

$$\begin{align}
q^{a}_{~b} & =\delta ^{a}_{~b}+\ell ^{a}_{s}n_{sb}+n^{a}_{s}\ell _{sb},\quad \ell _{s}^{a}=e^{~a}_{\mu}\ell ^{\mu}_{s},n^{a}_{s}=e^{~a}_{\mu}n^{\mu}_{s} \\
h^{a}_{~b} & =\delta ^{a}_{~b}+n^{a}_{i}n_{ib}
\end{align}$$

and the projected inverse tetrad

$$\begin{align}
E_{\mu}^{~a} & =q^{a}_{~b}e_{\mu}^{~b}
\end{align}$$

then the inaffinity, expansion and extrinsic curvature

$$\begin{align}
\kappa _{s} & =-n_{s\mu}\ell _{s}^{a}\nabla _{a}\ell ^{\mu}_{s} \\
\Theta _{(\ell _{s})} & =E_{\mu}^{~a}\nabla _{a}\ell ^{\mu}_{s} \\
K_{i} & =h_{i}^{ab}e_{b\mu}\nabla _{a}n_{i}^{\mu}
\end{align}$$

here the covariant derivative is defined with respect to the spin connection $\displaystyle{\omega}$ (torsion-free condition not imposed yet)

$$\begin{align}
\nabla _{a}\ell _{s}^{\mu} & =\partial _{a}\ell ^{\mu}_{s}+\omega _{a~\nu}^{~\mu}\ell ^{\nu}_{s}
\end{align}$$

we introduce the area element $\displaystyle{\mu}$ for $\displaystyle{S}$ (and spacelike cuts on $\displaystyle{\mathscr{H}_{s}}$) as

$$\begin{align}
\mu|_{\mathscr{H_{s}}} & =\dfrac{\epsilon _{s}}{2}\epsilon _{\mu \nu \rho \sigma}n_{s}^{\mu}\ell _{s}^{\nu}e^{\rho}\wedge e^{\sigma} \\
 & =\epsilon _{s}n_{s}^{\mu}\ell _{s}^{\nu}B_{\mu \nu}|_{\mathscr{H}_{s}}
\end{align}$$

(here $\displaystyle{\epsilon _{p}=-\epsilon _{q}=1}$) and for $\displaystyle{\partial \Sigma}$ as the pull back

$$\begin{align}
\mu|_{\partial \Sigma} & =\dfrac{1}{2}\epsilon _{\mu \nu \rho \sigma}n_{i}^{\mu}r_{i}^{\nu}e^{\rho}\wedge e^{\sigma}
\end{align}$$

here $\displaystyle{r_{i}}$ is the outward-pointing unit normal to $\displaystyle{\partial \Sigma _{i}}$ within $\displaystyle{\Sigma _{i}}$. The volume form $\displaystyle{\eta _{s}}$ of $\displaystyle{\mathscr{H}_{s}}$

$$\begin{align}
\eta _{s} & =\mathrm{d}u_{s}\wedge \mu
\end{align}$$

---

We fix the spacetime region $\mathscr D$ and restrict the tetrad variations to those preserving the causal character of its boundary hypersurfaces.

Take a variation of the total action with respect to spin connection $\displaystyle{\omega}$ and tetrad $\displaystyle{e}$

$$\begin{align}
\delta I_{\mathrm{bulk}} & =\dfrac{1}{16\pi G_{N}}\int _{\mathscr{D}}\epsilon _{\mu \nu \rho \sigma}\delta e^{\mu}\wedge e^{\nu}\wedge\left(F^{\rho \sigma}-\dfrac{\Lambda}{3}e^{\rho}\wedge e^{\sigma}\right) \\
 & +\dfrac{1}{16\pi G_{N}}\int _{\mathscr{D}}\delta \omega ^{\mu \nu}\wedge DB_{\mu \nu} \\
 & +\dfrac{1}{16\pi G_{N}}\int _{\partial \mathscr{D}}B_{\mu \nu}\wedge \delta \omega ^{\mu \nu}
\end{align}$$

we first consider the variation of the boundary action with respect to $\displaystyle{\omega}$. Define

$$\begin{align}
P_{i\mu}^{~a} & =h_{i}^{ab}e_{b\mu}, & \text{on }\Sigma _{i}, \\
P_{s\mu}^{~a} & =E_{\mu}^{~a}-\ell _{s}^{a}n_{s\mu}, & \text{on }\mathscr{H}_{s}.
\end{align}$$

Then

$$\begin{align}
K_{i} & =P_{i\mu}^{~a}\nabla _{a}n_{i}^{~\mu} \\
\kappa _{s}+\Theta _{(\ell _{s})} & =P_{s\mu}^{~a}\nabla _{a}\ell _{s}^{\mu}
\end{align}$$

therefore

$$\begin{align}
\delta _{\omega}K_{i} & =P_{i\mu}^{~a}\delta \omega _{a~\nu}^{~\mu}n_{i}^{\nu} \\
\delta _{\omega}(\kappa _{s}+\Theta _{(\ell _{s})}) & =P_{s\mu}^{~a}\delta \omega _{a~\nu}^{~\mu}\ell _{s}^{\nu}
\end{align}$$

thus

$$\begin{align}
\int _{\partial \mathscr{D}}B_{\mu \nu}\wedge \delta \omega ^{\mu \nu} & =-2\int _{\Sigma _{0}}\epsilon _{\Sigma}\delta _{\omega}K_{0}+2\int _{\Sigma _{1}}\epsilon _{\Sigma}\delta _{\omega}K_{1} \\
 & -2\int _{\mathscr{H}_{p}}\eta _{p}\delta _{\omega}(\kappa _{p}+\Theta _{(\ell _{p})})+2\int _{\mathscr{H}_{q}}\eta _{q}\delta _{\omega}(\kappa _{q}+\Theta _{(\ell _{q})}) \\
 & =-16\pi G_{N}\delta _{\omega}I_{\partial \mathscr{D}}
\end{align}$$

we only need to consider the variation of the boundary action with respect to the tetrad $\displaystyle{e}$.

$$\begin{align}
\delta _{e}(\epsilon _{\Sigma}K_{i}) & =K_{i}\delta \epsilon _{\Sigma}+\epsilon _{\Sigma}\delta P_{i\mu}^{~a}\nabla _{a}n_{i}^{\mu}+\epsilon _{\Sigma}P_{i\mu}^{~a}\nabla _{a}\delta n_{i}^{\mu}
\end{align}$$

notice that for vector field $\displaystyle{X}$ and oneform $\displaystyle{\alpha}$ defined on three-fold $\displaystyle{\Sigma}$, we have

$$\begin{align}
\iota _{X}(\alpha \wedge \epsilon _{\Sigma}) & =\alpha(X)\epsilon _{\Sigma}-\alpha \wedge\iota _{X}\epsilon _{\Sigma} \\
\implies \alpha(X)\epsilon _{\Sigma} & =\iota _{X}\epsilon _{\Sigma}\wedge \alpha \\
\implies \epsilon _{\Sigma}P_{i\mu}^{~a}\nabla _{a}\delta n_{i}^{\mu} & =\epsilon _{\Sigma}D\delta n_{i}^{\mu}(P_{i\mu}) \\
 & =\iota _{P_{i\mu}}\epsilon _{\Sigma}\wedge D\delta n_{i}^{\mu} \\
 & =\mathrm{d}(\iota _{P_{i\mu}}\epsilon _{\Sigma}\delta n_{i}^{\mu})-D(\iota _{P_{i\mu}}\epsilon _{\Sigma})\delta n_{i}^{\mu} \\
\implies \delta _{e}\int _{\Sigma _{i}}\epsilon _{\Sigma}K_{i} & =\int _{\Sigma _{i}}\mathcal{R}_{\Sigma _{i}}+\int _{\partial \Sigma _{i}}\mu r_{i\mu}\delta n_{i}^{\mu},\quad \text{since }\iota _{P_{i\mu}}\epsilon _{\Sigma}|_{\partial \Sigma _{i}}=r_{i\mu}\mu \\
\mathcal{R}_{\Sigma _{i}} & =K_{i}\delta \epsilon _{\Sigma}+\epsilon _{\Sigma}\delta P_{i\mu}^{~a}\nabla _{a}n_{i}^{\mu}-D(\iota _{P_{i\mu}}\epsilon _{\Sigma})\delta n_{i}^{\mu}
\end{align}$$

similarly

$$\begin{align}
\delta _{e}[\eta _{s}(\kappa _{s}+\Theta _{(\ell _{s})})] & =(\kappa _{s}+\Theta _{(\ell _{s})})\delta \eta _{s}+\eta _{s}\delta P_{s\mu}^{~a}\nabla _{a}\ell _{s}^{\mu}+\eta _{s}P_{s\mu}^{~a}\nabla _{a}\delta \ell _{s}^{\mu} \\
 & =\mathcal{R}_{\mathscr{H}_{s}}+\mathrm{d}(\iota _{P_{s\mu}}\eta _{s}\delta \ell _{s}^{\mu}) \\
\mathcal{R}_{\mathscr{H}_{s}} & =(\kappa _{s}+\Theta _{(\ell _{s})})\delta \eta _{s}+\eta _{s}\delta P_{s\mu}^{~a}\nabla _{a}\ell _{s}^{\mu}-D(\iota _{P_{s\mu}}\eta _{s})\delta \ell _{s}^{\mu} \\
\implies \delta _{e}\int _{\mathscr{H}_{p}}\eta _{p}(\kappa _{p}+\Theta _{(\ell _{p})}) & =\int _{\mathscr{H}_{p}}\mathcal{R}_{\mathscr{H}_{p}}-\int _{S}(\mu n_{p\mu}\delta \ell _{p}^{\mu}+\delta \mu)+\int _{\partial \Sigma _{0}}(\mu n_{p\mu}\delta \ell _{p}^{\mu}+\delta \mu) \\
\delta _{e}\int _{\mathscr{H}_{q}}\eta _{q}(\kappa _{q}+\Theta _{(\ell _{q})}) & =-\int _{\mathscr{H}_{q}}\mathcal{R}_{\mathscr{H}_{q}}-\int _{S}(\mu n_{q\mu}\delta \ell _{q}^{\mu}+\delta \mu)+\int _{\partial \Sigma _{1}}(\mu n_{q\mu}\delta \ell _{q}^{\mu}+\delta \mu)
\end{align}$$

therefore variations on the corner $\displaystyle{\partial \Sigma _{i}}$

$$\begin{align}
8\pi G_{N}\delta I|_{\partial \Sigma _{i}} & =\int _{\partial \Sigma _{i}}\left[(-1)^{i}\mu r_{i\mu}\delta n_{i}^{\mu}+\mu n_{s\mu}\delta \ell _{s}^{\mu}+\delta \mu+\delta(\mu \log(-n_{i}\cdot \ell _{s}))\right], & (s,i)=(p,0),(q,1)
\end{align}$$

using

$$\begin{align}
\ell _{s}^{\mu} & =(-n_{i}\cdot \ell _{s})(n_{i}^{\mu}+(-1)^{i}r_{i}^{\mu}) \\
n_{i}^{\mu} & =\dfrac{\ell_{s}^{\mu}}{2(-n_{i}\cdot \ell _{s})}+(-n_{i}\cdot \ell _{s})n_{s}^{\mu}
\end{align}$$

then

$$\begin{align}
\delta \log(-n_{i}\cdot \ell _{s}) & =\dfrac{\delta n_{i}\cdot \ell _{s}+n_{i}\cdot \delta \ell _{s}}{n_{i}\cdot \ell _{s}} \\
 & =\dfrac{-(-1)^{i}(n_{i}\cdot \ell _{s})r_{i}\cdot \delta n_{i}-(n_{i}\cdot \ell _{s})n_{s}\cdot \delta \ell _{s}}{n_{i}\cdot \ell _{s}} \\
 & =-(-1)^{i}r_{i}\cdot \delta n_{i}-n_{s}\cdot \delta \ell _{s}
\end{align}$$

therefore

$$\begin{align}
8\pi G_{N}\delta I|_{\partial \Sigma _{i}} & =\int _{\partial \Sigma _{i}}(1+\log(-n_{i}\cdot \ell _{s}))\delta \mu
\end{align}$$

similarly on $\displaystyle{S}$

$$\begin{align}
8\pi G_{N}\delta I|_{S} & =-\int _{S}\left[\mu n_{p\mu}\delta \ell _{p}^{\mu}+\mu n_{q\mu}\delta \ell _{q}^{\mu}+2\delta \mu+\delta(\mu \log(-\ell _{p}\cdot \ell _{q}/2))\right] \\
 & =-\int _{S}\left(2+\log(-\ell _{p}\cdot \ell _{q}/2)\right)\delta \mu
\end{align}$$

add all contributions together

$$\begin{align}
\delta I & =\dfrac{1}{16\pi G_{N}}\int _{\mathscr{D}}\epsilon _{\mu \nu \rho \sigma}\delta e^{\mu}\wedge e^{\nu}\wedge\left( F^{\rho \sigma}-\dfrac{\Lambda}{3}e^{\rho}\wedge e^{\sigma} \right) \\
 & +\dfrac{1}{16\pi G_{N}}\int _{\mathscr{D}}\delta \omega ^{\mu \nu}\wedge DB_{\mu \nu}+\dfrac{1}{8\pi G_{N}}\left(\int _{\Sigma _{0}}\mathcal{R}_{\Sigma _{0}}-\int _{\Sigma _{1}}\mathcal{R}_{\Sigma _{1}}+\int _{\mathscr{H}_{p}}\mathcal{R}_{\mathscr{H}_{p}}-\int _{\mathscr{H}_{q}}\mathcal{R}_{\mathscr{H}_{q}}\right) \\
 & +\dfrac{1}{8\pi G_{N}}\left(\int _{\partial \Sigma _{0}}(1+\log(-n_{0}\cdot \ell _{p}))\delta \mu+\int _{\partial \Sigma _{1}}(1+\log(-n_{1}\cdot \ell _{q}))\delta \mu-\int _{S}(2+\log(-\ell _{p}\cdot \ell _{q}/2))\delta \mu\right)
\end{align}$$

imposing torsion-free condition (eom for spin connection $\displaystyle{\omega ^{\mu \nu}}$, since $\displaystyle{DB_{\mu \nu}=\epsilon _{\mu \nu \rho \sigma}T^{\rho}\wedge e^{\sigma}}$), we have

$$\begin{align}
\mathcal{R}_{\Sigma _{i}} & =K_{i}\delta \epsilon _{\Sigma}+\epsilon _{\Sigma}\delta P_{i\mu}^{~a}\nabla _{a}n_{i}^{\mu}-D(\iota _{P_{i\mu}}\epsilon _{\Sigma})\delta n_{i}^{\mu} \\
 & \approx \dfrac{1}{2}\epsilon _{\Sigma}(K_{i}h_{i}^{ab}-K_{i}^{ab})\delta g_{ab} \\
\mathcal{R}_{\mathscr{H}_{s}} & =(\kappa _{s}+\Theta _{(\ell _{s})})\delta \eta _{s}+\eta _{s}\delta P_{s\mu}^{~a}\nabla _{a}\ell _{s}^{\mu}-D(\iota _{P_{s\mu}}\eta _{s})\delta \ell _{s}^{\mu} \\
 & \approx \dfrac{1}{2}\eta _{s}\left(-\sigma ^{AB}_{s}\delta q_{sAB}+\left( \kappa _{s}+\dfrac{1}{2}\Theta _{(\ell _{s})} \right)q_{s}^{AB}\delta q_{sAB}+2(\varpi_{sa}+\Theta _{(\ell _{s})n_{sa}})\delta \ell _{s}^{a}\right)
\end{align}$$

here

$$\begin{align}
K_{sAB} & =E_{B\mu}\nabla _{A}\ell _{s}^{\mu} \\
\sigma _{sAB} & =K_{sAB}-\dfrac{1}{2}\Theta _{(\ell _{s})}q_{sAB} \\
\varpi_{sa} & =-n_{s\mu}q_{sa}^{~~~b}\nabla _{b}\ell _{s}^{\mu}
\end{align}$$

---

On each null hypersurface (we omit the subscript for simplicity), choose affine parameter $\displaystyle{u}$ and generator labels $\displaystyle{y^{A}}$, so that

$$\begin{align}
\ell ^{a} & =(\partial _{u})^{a} \\
E^{a}_{A} & =(\partial _{y^{A}})^{a} \\
[\ell,E_{A}]^{a} & =0 \\
q_{AB} & =g_{ab}E^{a}_{A}E^{b}_{B}
\end{align}$$

introduce

$$\begin{align}
q_{AB} & =\varrho ^{2}\bar{q}_{AB} \\
\mu & =\varrho ^{2}\epsilon _{0}
\end{align}$$

here $\displaystyle{\epsilon _{0}}$ is a fixed reference area 2-form, with $\displaystyle{\bar{q}_{AB}}$ the corresponding unit-area metric.

For each point $\displaystyle{y\in S}$, let $\displaystyle{\gamma _{y}}$ denote the segment of the integral curve of $\displaystyle{\ell}$ passing through $\displaystyle{y}$, extending from $\displaystyle{\partial \Sigma _{i}}$ to $\displaystyle{S}$. We assume $\displaystyle{\varrho|_{\gamma _{y}}>0}$ for $\displaystyle{y\in S}$ and $\displaystyle{\gamma _{y}\cap \gamma _{y'}=\varnothing}$ for $\displaystyle{y\neq y'}$. We define the reduced phase space as

$$\begin{align}
\mathcal{P}(\mathscr{D}) & =\left\{(e,\omega(e),\mathfrak{e}_{\Sigma})|R_{ab}=\Lambda g_{ab},\mu|_{\partial \Sigma _{i}}=\epsilon ^{2}\mu|_{S}\right\}/\sim
\end{align}$$

here the tetrad $\displaystyle{e}$ is smooth and invertible, and the $\displaystyle{\mathfrak{e}_{\Sigma}}$ collectively denotes the embeddings of the boundary components into spacetime and the associated local Lorentz frames. The precise mathematical specification of the latter and the admissible configurations of $\displaystyle{\mathfrak{e}_{\Sigma}}$ are left implicit in the original article. And $\displaystyle{\sim}$ denotes the equivalence under diffeomorphisms and local Lorentz transformations preserving the both the bulk fields and the boundary data.

Standard null congruence geometry says

$$\begin{align}
K_{AB} & =E_{B\mu}\nabla _{A}\ell ^{\mu}=\dfrac{1}{2}\partial _{u}q_{AB} \\
\Theta _{(\ell)} & =\dfrac{2}{\varrho}\partial _{u}\varrho \\
\sigma _{AB} & =K_{AB}-\dfrac{1}{2}\Theta _{(\ell)}q_{AB} \\
 & =\dfrac{\varrho ^{2}}{2}\partial _{u}\bar{q}_{AB}
\end{align}$$

Raychaudhuri equations read (since $\displaystyle{\ell}$ is affine parameterized and $\displaystyle{R_{ab}=\Lambda g_{ab}}$)

$$\begin{align}
\mathfrak{C}_{\ell}\equiv \partial _{u}\Theta _{(\ell)}+\dfrac{1}{2}\Theta ^{2}_{(\ell)}+\sigma _{AB}\sigma ^{AB} & =0 \\
\iff \partial _{u}^{2}\varrho+ \dfrac{\varrho}{8}\bar{q}^{AC}\bar{q}^{BD}\partial _{u}\bar{q}_{AB}\partial _{u}\bar{q}_{CD} & =0
\end{align}$$

write

$$\begin{align}
p_{\epsilon,y} & =\partial _{u}\varrho(u_{\epsilon},y) \\
\implies (1-\epsilon)\varrho _{S} & =\varrho(u_{S})-\varrho(u_{\epsilon}) \\
 & =\int ^{u_{S}}_{u_{\epsilon}}\partial _{u}\varrho \mathrm{d}u \\
 & \leqslant p_{\epsilon,y}(u_{S}-u_{\epsilon})\implies p_{\epsilon,y}>0
\end{align}$$

define

$$\begin{align}
u_{*}(y) & =p_{\epsilon,y}(u_{S}-u_{\epsilon})\geqslant (1-\epsilon)\varrho _{S}(y) \\
\mathscr{A} & =\int _{S}\epsilon _{0}\varrho _{S}^{2} \\
\bar{u}_{*} & = \dfrac{\int _{S}\epsilon _{0}\varrho _{S}u_{*}}{\int _{S}\epsilon _{0}\varrho _{S}} \\
 & \geqslant (1-\epsilon) \dfrac{\mathscr{A}}{\int _{S}\epsilon _{0}\varrho _{S}} \\
 & \geqslant (1-\epsilon) \sqrt{ \dfrac{\mathscr{A}}{4\pi} } \\
\implies \mathscr{A} & \leqslant \dfrac{4\pi}{(1-\epsilon)^{2}}\bar{u}_{*}^{2}
\end{align}$$

we further assume $\displaystyle{\partial _{u}\varrho|_{S}>0}$ and introduce $\displaystyle{v=\dfrac{\varrho(u,y)}{\varrho _{S}(y)}}$, so that $\displaystyle{v|_{S}=1}$ and $\displaystyle{v|_{\Sigma}=\epsilon}$, and $\displaystyle{\partial _{u}v> 0}$ and $v$ is smooth and monotone in $\displaystyle{[\epsilon,1]}$. the Raychaudhuri equation becomes

$$\begin{align}
\partial _{v}(\partial _{u}\varrho)+\dfrac{v}{8}\partial _{u}\varrho(\partial _{v}\bar{q})^{AB}\partial _{v}\bar{q}_{AB} & =0 \\
\implies \Xi_{y}(v) & =\dfrac{1}{8}\int _{\epsilon}^{v}s(\partial _{s}\bar{q})^{AB}\partial _{s}\bar{q}_{AB}\mathrm{d}s \\
\partial _{u}\varrho & =p_{\epsilon,y}e^{-\Xi_{y}(v)} \\
u(u,v) & =u_{\epsilon}(y)+\dfrac{\varrho _{S}(y)}{p_{\epsilon,y}}\int _{\epsilon}^{v}e^{\Xi_{y}(s)}\mathrm{d}s
\end{align}$$
