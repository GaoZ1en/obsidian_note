For an arbitrary onshell configuration $\displaystyle{h_{\mu \nu}}$, which satisfies the linearized eom

$$\begin{align}
\mathcal{E}_{\mu \nu}^{(1)}[h] & =0
\end{align}$$

and the Brown-Henneaux boundary condition

$$\begin{align}
h_{tt},h_{t\varphi},h_{\varphi \varphi} & =\mathcal{O}(r^{0}), & h_{rt},h_{r\varphi} & =\mathcal{O}(r^{-3}), & h_{rr} & =\mathcal{O}(r^{-4})
\end{align}$$

We will prove that there exists a gauge transformation $\displaystyle{h\to h'=h+\mathcal{L}_{\eta}g^{(0)}}$ such that the transformed condiguration satisfies the de Donder gauge

$$\begin{align}
\nabla _{\mu}^{(0)}h^{\mu \nu}-\dfrac{1}{2}\nabla ^{(0)\nu}h & =0
\end{align}$$

and therefore the transverse-traceless gauge

$$\begin{align}
\nabla ^{(0)}_{\mu}h^{\mu \nu} & =0, & h=0
\end{align}$$

by the residual gauge symmetry

$$\begin{align}
h^{\mathrm{dD}}\to h^{\mathrm{TT}} & =h^{\mathrm{dD}}+\mathcal{L}_{\eta'}g^{(0)} \\
\eta'_{\mu} & =-\dfrac{1}{8}\nabla _{\mu}h^{\mathrm{dD}}
\end{align}$$

where $\displaystyle{h=g^{(0)}_{\mu \nu}h^{\mu \nu}}$.

We work on a finite global-time interval, with a smooth center and the differentiated Brown–Henneaux falloffs. The gauge transformations are proper: their contravariant components obey $\eta^r=O(r^{-1})$ and $\eta^a=O(r^{-4})$.

---

The background spacetime metric is given by

$$\begin{align}
\mathrm{d}s^{2} & =-f(r)\mathrm{d}t^{2}+\dfrac{\mathrm{d}r^{2}}{f(r)}+r^{2}\mathrm{d}\phi ^{2}, & f(r) & =1+r^{2}
\end{align}$$

we first consider the gauge transformation vector

$$\begin{align}
\eta ^{r}(r,x) & =\dfrac{\sqrt{ f(r) }}{2}\int _{r}^{\infty}\mathrm{d}s\sqrt{ f(s) }h_{rr}(s,x)=\mathcal{O}(r^{-1}) \\
\eta ^{a}(r,x) & =\int _{r}^{\infty}\mathrm{d}sg^{(0)ab}(s)\left(h_{rb}(s,x)+\dfrac{1}{f(s)}\partial _{b}\eta ^{r}(s,x)\right)=\mathcal{O}(r^{-4}), & a,b=t,\varphi
\end{align}$$

then we have

$$\begin{align}
(h+\mathcal{L}_{\eta}g^{(0)})_{rr} & =(h+\mathcal{L}_{\eta}g^{(0)})_{ra}=0
\end{align}$$

in sufficiently large $\displaystyle{r}$. This radial gauge is only needed near the boundary in the following proof, without concerning regularity at the center. We can multiply $\displaystyle{\eta}$ by a smooth cutoff which equal to 1 near infinity and zero near the center, and continue to call the resulting global vector $\eta$.

Expand

$$\begin{align}
(h_{\mathrm{c}})_{ab} & =(h+\mathcal{L}_{\eta}g^{(0)})_{ab} \\
 & =b_{ab}(t,\varphi)+\sum _{n\geqslant 1}r^{-2n}b^{[n]}_{ab}
\end{align}$$

the radial Einstein equations imply

$$\begin{align}
b_{tt} & =b_{\varphi \varphi}, & \partial _{t}b_{\varphi \varphi} & =\partial _{\varphi}b_{t\varphi}, & \partial _{t}b_{t\varphi} & =\partial _{\varphi}b_{tt}
\end{align}$$

Define the de Donder functional and its gauge operator by

$$\begin{align}
C_{\nu}[h] & =\nabla ^{(0)\mu}h_{\mu \nu}-\dfrac{1}{2}\nabla ^{(0)}_{\nu}h \\
C_{\nu}[h+\mathcal{L}_{\xi}g^{(0)}] & =C_{\nu}[h]+Q\xi _{\nu}, & Q\xi _{\nu} & =(\nabla ^{(0)2}-2)\xi _{\nu}
\end{align}$$

to prove the existence of the gauge transformation, we solve the equation $\displaystyle{Q\xi=-C[h_{\mathrm{c}}]}$ for $\displaystyle{\xi}$.

In the radial collar, we have

$$\begin{align}
C_{a}[h_{\mathrm{c}}] & =\mathcal{O}(r^{-4}), & C_{r}[h_{\mathrm{c}}] & =\mathcal{O}(r^{-5})
\end{align}$$

and in all orders

$$\begin{align}
-C_{a}[h_{\mathrm{c}}] & =\sum _{s=4,6,8,\dots}F_{a,s}(t,\varphi)r^{-s} \\
-C_{r}[h_{c}] & =\sum _{4,6,8,\dots}F_{r,s}(t,\varphi)r^{-s-1}
\end{align}$$

we want a vector with powers

$$\begin{align}
\xi _{a} & =\sum _{s=4,6,8,\dots}a_{a,s}r^{-s} \\
\xi _{r} & =\sum _{s=4,6,8,\dots}a_{r,s}r^{-s-1}
\end{align}$$

at a fixed power $\displaystyle{s}$, the leading action of $\displaystyle{Q}$ is

$$\begin{align}
[Q\xi]_{r}|_{r^{-s-1}} & =(s^{2}-2s-4)a_{r,s}+(\text{lower-order terms}) \\
[Q\xi]_{a}|_{r_{-s}} & =(s^{2}-4)a_{a_{s}}+2\partial _{a}a_{r,s}+(\text{lower-order terms})
\end{align}$$

then we solves

$$\begin{align}
a_{r,s} & =\dfrac{F_{r,s}}{s^{2}-2s-4} \\
a_{a,s} & =\dfrac{F_{a,s}-2\partial _{a}a_{r,s}}{s^{2}-4}
\end{align}$$

we impose the same smooth cutoff for $\displaystyle{\xi _{\mu}}$ as for $\eta$, so that $\xi_\mu$ is smooth and compactly supported away from the center. We need another gauge transformation to remove the residual error

$$\begin{align}
F_{\nu} & =-C_{\nu}[h_{\mathrm{c}}]-Q\xi _{\nu}
\end{align}$$

which compactly supported near the center. We solve the equation

$$\begin{align}
Q\zeta & =F
\end{align}$$

define

$$\begin{align}
(\mathcal{P}v)_{\nu} & =\nabla ^{(0)\mu}(\nabla ^{(0)}_{\mu}v_{\nu}-\nabla ^{(0)}_{\nu}v_{\mu})-4v_{\nu} \\
\implies (Qv)_{\nu} & =(\mathcal{P}v)_{\nu}+\nabla ^{(0)}_{\nu}(\nabla ^{(0)}_{\rho}v^{\rho}) \\
\nabla ^{(0)}_{\mu}(\mathcal{P}v)^{\mu} & =-4\nabla ^{(0)}_{\mu}v^{\mu} \\
Q\nabla ^{(0)}u & =\nabla ^{(0)}(\nabla ^{(0)2}-4)u
\end{align}$$

therefore $\displaystyle{Q\zeta=F}$ factorize into

$$\begin{align}
\mathcal{P}v & =F, & (\nabla ^{(0)2}-4)u & =\nabla ^{(0)}_{\mu}F^{\mu} \\
\implies (Qv)_{\mu} & =F_{\mu}-\dfrac{1}{4}\nabla ^{(0)}_{\mu}(\nabla ^{(0)}_{\nu}F^{\nu}) \\
(Q\nabla ^{(0)}u)_{\mu} & =\nabla _{\mu}^{(0)}\left(\nabla ^{(0)}_{\nu}F^{\nu}\right) \\
\implies \zeta & =v+\dfrac{1}{4}\nabla ^{(0)}u
\end{align}$$

by well-posedness of IBVP problem of massive vector, $\displaystyle{v}$ and $\displaystyle{u}$ are smooth and compactly supported away from the boundary, so that $\zeta$ is as well-defined. Hence de Donder gauge is imposed

$$\begin{align}
h^{\mathrm{dD}} & =h_{\mathrm{c}}+\mathcal{L}_{\xi+\zeta}g^{(0)}
\end{align}$$

finally consider the following vector

$$\begin{align}
\eta'_{\mu} & =-\dfrac{1}{8}\nabla ^{(0)}_{\mu}h^{\mathrm{dD}}
\end{align}$$

and we have

$$\begin{align}
Q\eta _{\mu}' & =-\dfrac{1}{8}\nabla ^{(0)}_{\mu}(\nabla ^{(0)2}-4)h^{\mathrm{dD}}=0 \\
g^{(0)}_{\mu \nu}(h^{\mu \nu}+\mathcal{L}_{\eta'}g^{(0)\mu \nu}) & =h^{\mathrm{dD}}+2\nabla ^{(0)\mu}\eta'_{\mu} \\
 & =-\dfrac{1}{4}(\nabla ^{(0)2}-4)h^{\mathrm{dD}}=0
\end{align}$$

hence for an arbitrary onshell configuration $\displaystyle{h}$, it is possible to gauge away de Donder functional and trace, leaving a transverse and traceless metric perturbation $\displaystyle{h^{\mathrm{TT}}}$.

---

*Another proof of the accessibility of the TT gauge*

For a smooth solution $\displaystyle{h_{\mu\nu}}$ of the linearized vacuum Einstein equation on global $\displaystyle{\mathrm{AdS}_3}$, we can construct a TT representative directly, without solving the initial boundary value problem for $\displaystyle{Q}$. We take $\displaystyle{\phi\sim\phi+2\pi}$ and impose the same differentiated Brown--Henneaux falloffs as above. We do not require the gauge parameter to vanish on the initial and final time slices.

Taking the trace of the Einstein equation gives $\displaystyle{R=-6}$. Since in three dimensions the Ricci tensor determines the Riemann tensor, we have

$$\begin{align}
\delta_h(R_{\mu\nu}+2g_{\mu\nu})&=0,\\
\delta_h(R_{\mu\nu\rho\sigma}+g_{\mu\rho}g_{\nu\sigma}-g_{\mu\sigma}g_{\nu\rho})&=0.
\end{align}$$

We first show that $\displaystyle{h=\mathcal{L}_{\zeta}g^{(0)}}$ for some smooth vector $\displaystyle{\zeta}$. Consider the cone cover the spacetime with metric

$$\begin{align}
\hat{g} & =-\mathrm{d}\rho ^{2}+\rho ^{2}g_{\mu \nu}\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}, & \rho> 0.
\end{align}$$

All curvature components with a radial $\displaystyle{\rho}$ index vanish, while

$$\begin{align}
\hat{R}_{\mu \nu \rho \sigma} & =\rho ^{2}(R_{\mu \nu \rho \sigma}+g_{\mu \rho}g_{\nu \sigma}-g_{\mu \sigma}g_{\nu \rho}).
\end{align}$$

Thus the cone over $\displaystyle{g^{(0)}}$ is flat, and the linearized contant curvature equation gives

$$\begin{align}
H & =\rho ^{2}h_{\mu \nu}\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}, & \hat{R}^{(1)}_{ABCD}[H]=0.
\end{align}$$

Introduce the Cartesian coordinates

$$\begin{align}
(X^{-1},X^{0}) & =\rho \sqrt{ 1+r^{2} }(\cos t,\sin t), & (X^{1},X^{2}) & =\rho r(\cos \phi,\sin \phi), \\
\hat{g}^{(0)} & =\eta _{AB}\mathrm{d}X^{A}\mathrm{d}X^{B}, & \eta _{AB} & =\mathrm{diag}(-1,-1,1,1).
\end{align}$$

Thus the cone over $\displaystyle{g^{(0)}}$ is flat, and the linearized constant curvature equation above gives

$$\begin{align}
H&=\delta_h\widehat g=\rho^2h_{\mu\nu}\,\mathrm dx^\mu\mathrm dx^\nu, & \widehat R^{(1)}_{ABCD}[H]&=0.
\end{align}$$

Define $\displaystyle{K_{CAB}=\partial _{A}H_{BC}-\partial _{B}H_{AC}}$. Then

$$\begin{align}
\partial _{D}K_{CAB}-\partial _{C}K_{DAB} & =2\hat{R}^{(1)}_{ABCD}[H]=0
\end{align}$$

for each pair $\displaystyle{A,B}$ the one form $\displaystyle{K_{CAB}\mathrm{d}X^{C}}$ is therefore closed. Since $\displaystyle{(0,\infty)\times M}$ is simply connected, we can integrate it from a fixed point $\displaystyle{q_{0}}$ along any path to $\displaystyle{q}$,

$$\begin{align}
W_{AB}(q) & =\int _{q_{0}}^{q}K_{CAB}\mathrm{d}X^{C}
\end{align}$$

note that $\displaystyle{E=X^{A}\partial _{A}=\rho \partial _{\rho}}$.

$$\begin{align}
\iota _{E}H & =0 & \implies X^{A}H_{AC} & =0 \\
\mathcal{L}_{E}H & =2E & \implies X^{A}\partial _{A}H_{BC} & =0
\end{align}$$

take $\displaystyle{V_{B}=X^{A}W_{AB}/2}$. Then

$$\begin{align}
2\partial _{C}V_{B} & =W_{CB}+X^{A}\partial _{A}H_{BC}-X^{A}\partial _{B}H_{AC} \\
 & =W_{CB}-\partial _{B}(X^{A}H_{AC})+H_{BC} \\
 & =W_{CB}+H_{BC}, \\
(\mathcal{L}_{V}\hat{g}^{(0)})_{BC} & =H_{BC}.
\end{align}$$

Moreover $\displaystyle{-\rho V^{\rho}=X^{B}V_{B}=X^{A}X^{B}W_{AB}/2=0}$, so $\displaystyle{V}$ is tangent to every surface of constant $\displaystyle{\rho}$. Restricting to  $\displaystyle{\rho=0}$ gives

$$\begin{align}
\zeta & =V|_{\rho=1}, & h_{\mu \nu} & =\mathcal{L}_{\zeta}g^{(0)}_{\mu \nu}.
\end{align}$$

We then look for another vector $\displaystyle{Z}$ with the same boundary values as $\displaystyle{\zeta}$ such that $\displaystyle{\mathcal{L}_{Z}g^{(0)}}$ is TT.

To determine which components we need to match, consider

$$\begin{align}
h_{rr}&=\dfrac2{\sqrt f}\partial_r\left(\dfrac{\zeta^r}{\sqrt f}\right)=\mathcal O(r^{-4}),\\
h_{ra}&=g^{(0)}_{ab}\partial_r\zeta^b+\dfrac1f\partial_a\zeta^r=\mathcal O(r^{-3}), & a,b&=t,\phi.
\end{align}$$

The first equation gives $\displaystyle{\zeta^r=r\sigma(t,\phi)+\mathcal O(r^{-1})}$. Substituting it into the second equation and integrating in $\displaystyle{r}$, we find

$$\begin{align}
\zeta ^{t} & =T(t,\phi)-\dfrac{\dot{\sigma}}{2r^{2}}+\mathcal{O}(r^{-4}), \\
\zeta ^{\phi} & =P(t,\phi)+\dfrac{\sigma'}{2r^{2}}+\mathcal{O}(r^{-4}).
\end{align}$$

Substituting these into $\displaystyle{h_{ab}}$, the $\displaystyle{r^{2}}$ terms in $\displaystyle{h_{ab}}$ must vanish. Thus

$$\begin{align}
-\sigma & =\dot{T}=P', & T' & =\dot{P}, \\
\implies T\pm P & =F_{\pm}(x^{\pm}), & x^{\pm} & =t\pm \phi
\end{align}$$

hence two vectors whose Lie derivatives satisfy the Brown-Henneaux falloffs differ by a proper vector if they have the same two functions $\displaystyle{F_{\pm}}$.

Consider one of the two branches $\displaystyle{x=t\pm \phi}$ and set

$$\begin{align}
z & =\dfrac{r}{\sqrt{ f }}e^{-ix}.
\end{align}$$

We write the metric as

$$\begin{align}
\mathrm{d}s^{2} & =\alpha ^{2}+f^{2}\mathrm{d}z\mathrm{d}\bar{z}, & \alpha & =\mathrm{d}t+\dfrac{i}{2}f(\bar{z}\mathrm{d}z-z\mathrm{d}\bar{z})
\end{align}$$

in the coordinates $\displaystyle{(t,z,\bar{z})}$ take a complex vector $\displaystyle{Z_{B}}$ independent of $\displaystyle{t}$, with $\displaystyle{Z^{z}_{B}=B(z)}$ holomorphic and smooth up to the boundary. We require $\displaystyle{\mathcal{L}_{Z_{B}}\alpha=0}$, i.e.,

$$\begin{align}
\mathrm{d}(\iota _{Z_{B}}\alpha) & =-\iota _{Z_{B}}\mathrm{d}\alpha=if^{2}(B\mathrm{d}\bar{z}-Z^{\bar{z}}_{B}\mathrm{d}z)
\end{align}$$

integrating the $\displaystyle{\mathrm{d}\bar{z}}$ component and then using the $\displaystyle{\mathrm{d}z}$ component gives

$$\begin{align}
\iota _{Z_{B}}\alpha & =i(f\bar{z}B+A(z)) \\
Z^{\bar{z}}_{B} & =\dfrac{i}{f^{2}}\partial _{z}(\iota _{Z_{B}}\alpha)=-\bar{z}^{2}B-\dfrac{\bar{z}}{f}B'-\dfrac{1}{f^{2}}A' \\
Z^{t}_{B} & =i\left( \dfrac{\bar{z}B}{2}+A-\dfrac{z\bar{z}}{2}B'-\dfrac{z}{2f}A' \right)
\end{align}$$

at $\displaystyle{r\to \infty}$ we have $\displaystyle{z\bar{z}\to 1}$ and

$$\begin{align}
Z^{x}_{B} & =\dfrac{i}{2}\left(\dfrac{Z_{B}^{z}}{z}-\dfrac{Z^{\bar{z}}_{B}}{\bar{z}}\right)\to \dfrac{iB}{\bar{z}} \\
2Z^{t}_{B}-Z^{x}_{B} & \to i(2A-B')
\end{align}$$

we take $\displaystyle{A=B'/2}$ so that the component along the other null coordinate vanishes at infinity. Since $\displaystyle{\mathcal{L}_{Z_{B}}\mathrm{d}\alpha=0}$,

$$\begin{align}
\partial _{z}Z_{B}^{z}+\partial _{\bar{z}}Z^{\bar{z}}_{B}+2f(\bar{z}Z^{z}_{B}+zZ^{\bar{z}}_{B})=0
\end{align}$$

this cancels the $\displaystyle{\mathrm{d}z\mathrm{d}\bar{z}}$ term in the Lie derivative of the metric. The $\displaystyle{\mathrm{d}\bar{z}^{2}}$ term vanishes since $\displaystyle{\partial _{\bar{z}}Z^{z}_{B}=0}$. Thus

$$\begin{align}
\mathcal{L}_{Z_{B}}g^{(0)} & =f^{2}\partial _{z}\left( -\bar{z}^{2}B-\dfrac{\bar{z}}{f}B'-\dfrac{1}{2f^{2}}B'' \right)\mathrm{d}z^{2} \\
 & =-\dfrac{1}{2}B'''\mathrm{d}z^{2}
\end{align}$$

notice that $\displaystyle{(\nabla z)^{2}=\nabla ^{2}z=0}$. the trace therefore vanishes, and for any holomorphic $\displaystyle{H(w)}$,

$$\begin{align}
\nabla ^{\mu}(H\nabla _{\mu}z\nabla _{\nu}z) & =[H'(\nabla z)^{2}+H\nabla ^{2}z]\nabla _{\nu}z+\dfrac{H}{2}\nabla _{\nu}(\nabla z)^{2}=0
\end{align}$$

hence $\displaystyle{\mathcal{L}_{Z_{B}}g^{(0)}}$ is TT. 

---

For the Fourier mode $\displaystyle{e^{-iNx}}$ with $\displaystyle{N\geqslant2}$ we take $\displaystyle{B=-iw^{N+1}}$. Then

$$\begin{align}
\lim_{r\to\infty}Z_B^x&=e^{-iNx}, & \mathcal L_{Z_B}g^{(0)}&=\dfrac i2 N(N^2-1)w^{N-2}\,\mathrm dw^2.
\end{align}$$

For $\displaystyle{N=0,\pm1}$ the same choice gives a Killing vector since $\displaystyle{B'''=0}$. For $\displaystyle{N\leqslant-2}$ take the complex conjugate of the vector for $\displaystyle{-N}$. Denote these vectors by $\displaystyle{Z_{\pm,N}}$ for $\displaystyle{x=x^\pm}$ and set

$$\begin{align}
F_\pm(x^\pm)&=\sum_{N\in\mathbb Z}F_{\pm,N}e^{-iNx^\pm}, & Z&=\sum_{N\in\mathbb Z}\left(F_{+,N}Z_{+,N}+F_{-,N}Z_{-,N}\right).
\end{align}$$

The Fourier coefficients of the smooth periodic functions $\displaystyle{F_\pm}$ decrease faster than any power of $\displaystyle{|N|}$. In each disk coordinate system the components of the corresponding vectors and any fixed number of their derivatives grow at most polynomially in $\displaystyle{|N|}$ on the closed disk. Thus the two series of vectors and their derivatives converge uniformly in these coordinates. For real $\displaystyle{h}$ we take the real part of $\displaystyle{Z}$.

Since $\displaystyle{Z}$ and $\displaystyle{\zeta}$ have the same $\displaystyle{F_\pm}$, the desired gauge transformation is

$$\begin{align}
\eta&=Z-\zeta, & \eta^r&=\mathcal O(r^{-1}), & \eta^a&=\mathcal O(r^{-4}),\\
h^{\mathrm{TT}}_{\mu\nu}&=h_{\mu\nu}+\mathcal L_\eta g^{(0)}_{\mu\nu}=\mathcal L_Zg^{(0)}_{\mu\nu}.
\end{align}$$

In particular, $\displaystyle{Q\eta=-C[h]}$ and $\displaystyle{2\nabla_\mu\eta^\mu=-h}$ hold simultaneously.
