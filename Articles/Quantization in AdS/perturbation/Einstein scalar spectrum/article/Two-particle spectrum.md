# Perturbative Quantization of Einstein Gravity Minimally Coupled to a Scalar Field in Global $\displaystyle{\mathrm{AdS}_{3}}$ and the Two-Particle Spectrum

## Abstract

We consider Einstein gravity minimally coupled to a real scalar field in global $\displaystyle{\mathrm{AdS}_{3}}$ with Brown–Henneaux boundary conditions for the metric and fast-falloff boundary conditions for the scalar field. We compute the energies of the two-scalar states to first order in Newton's constant, keeping the lowest one-particle energy fixed. For a given radial quantum number, all the two-particle primary states with the absolute value of the angular momentum greater than or equal to four receive the same energy correction. We also obtain the corrections for angular momenta zero and $\displaystyle{\pm 2}$.

## Introduction

Consider two identical scalar particles in global $\displaystyle{\mathrm{AdS}_{3}}$. In the absence of gravity, if both particles are in the lowest energy state, their total energy is twice the energy of one particle. We would like to compute the difference between these two energies when we turn on the gravitational interaction. More generally, we would like to compute the energies of all the excited states of the two particles.

There are two complications in this calculation. Firstly, the energy of a one-particle state itself receives corrections. We therefore compare the energies of the two-particle states at the same physical mass of the scalar particle. Secondly, even if we are only interested in states of two scalar particles, a state containing boundary gravitons can have the same energy and angular momentum. For example, when the lowest scalar energy is two, two scalar particles in the lowest state and two boundary gravitons of angular momenta $\displaystyle{2}$ and $\displaystyle{-2}$ both have energy four and angular momentum zero. We have to consider the mixing of these states in perturbation theory.

We first obtain the Hamiltonian as the Noether charge associated with time translation. We then compute the correction to the Hamiltonian between states of the same free energy. We will see that, to the order considered here, the two-scalar states form an invariant subspace of this correction. To evaluate its matrix elements, we solve the linearized Einstein equation with the energy-momentum tensor of the free scalar field as the source.

For example, when the physical one-particle energy is two, we find that the lowest two-particle energy is $\displaystyle{4-56G/5+o(G)}$. We will also see why the energy correction becomes independent of the angular momentum for sufficiently large spin. One term in the interaction involves the matrix element of the energy-momentum tensor between the vacuum and the two-particle state. For a primary state this tensor is determined by its value at the center of AdS. A rank-two tensor at the center cannot carry angular momentum greater than two in absolute value. We will compute the remaining term for all angular momenta.

## Setup

We set the AdS radius to one and use the signature $\displaystyle{(-,+,+)}$. The background metric and scalar field are given by

$$\begin{align}
g^{(0)}_{\mu\nu}\mathrm{d}x^\mu\mathrm{d}x^\nu
&= -f\mathrm{d}t^2+\dfrac{\mathrm{d}r^2}{f}+r^2\mathrm{d}\varphi^2,
& f&=1+r^2,\qquad \varphi\sim\varphi+2\pi,\\
\phi_{\mathrm{background}}&=0.
\end{align}$$

We denote the spacetime region between two Cauchy surfaces $\displaystyle{\Sigma_i}$ and $\displaystyle{\Sigma_f}$ by $\displaystyle{M}$ and introduce a cutoff surface $\displaystyle{\Gamma_R}$ at $\displaystyle{r=R}$. We require regularity at the center and impose the following asymptotic boundary conditions, with $\displaystyle{a,b=t,\varphi}$,

$$\begin{align}
g_{ab}-g^{(0)}_{ab}&=\mathcal O(1),&
g_{ra}&=\mathcal O(r^{-3}),&
g_{rr}-g^{(0)}_{rr}&=\mathcal O(r^{-4}),\\
\phi&=\mathcal O(r^{-\Delta_0}),&
m_0^2&=\Delta_0(\Delta_0-2),&\Delta_0&>1.
\end{align}$$

We keep the boundary metric $\displaystyle{-\mathrm{d}t^2+\mathrm{d}\varphi^2}$ fixed. We use $\displaystyle{\Delta_0}$ for the parameter in the free action and $\displaystyle{\Delta}$ for the physical one-particle energy at rest.

Denote the outward-pointing unit normal to $\displaystyle{\Gamma_R}$ and the future-pointing unit normal to $\displaystyle{\Sigma}$ by $\displaystyle{n^\mu}$ and $\displaystyle{\tau^\mu}$, respectively. We denote the corresponding induced metrics by $\displaystyle{\gamma_{\mu\nu}}$ and $\displaystyle{\sigma_{\mu\nu}}$. We take $\displaystyle{K^\Gamma_{\mu\nu}=\gamma_\mu{}^\rho\gamma_\nu{}^\lambda\nabla_\rho n_\lambda}$ and similarly define $\displaystyle{K^\Sigma_{\mu\nu}}$ with $\displaystyle{\tau_\mu}$. On $\displaystyle{\partial\Sigma_R}$ we denote the induced metric by $\displaystyle{h}$ and define $\displaystyle{\sinh\eta=n_\mu\tau^\mu}$.

Writing $\displaystyle{\kappa^2=16\pi G}$, we take the action to be

$$\begin{align}
S_R={}&\dfrac{1}{\kappa^2}\int_{M_R}\mathrm{d}^3x\sqrt{-g}(R[g]+2)
+\dfrac{2}{\kappa^2}\int_{\Gamma_R}\mathrm{d}^2x\sqrt{-\gamma}(K^\Gamma-1)\\
&+\dfrac{2}{\kappa^2}\left[
-\int_{\Sigma_R}\mathrm{d}^2x\sqrt{\sigma}K^\Sigma
+\int_{\partial\Sigma_R}\mathrm{d}\varphi\sqrt h\,\eta\right]_{\Sigma_i}^{\Sigma_f}\\
&-\dfrac12\int_{M_R}\mathrm{d}^3x\sqrt{-g}
\left(\nabla_\mu\phi\nabla^\mu\phi+m_0^2\phi^2\right).
\end{align}$$

Here and below we take the limit $\displaystyle{R\to\infty}$ after combining the terms at the cutoff. We do not add a scalar self-interaction of order $\displaystyle{G}$.

### The Hamiltonian

Taking a variation of the action, we obtain

$$\begin{align}
\delta S_R={}&\int_{M_R}\mathrm{d}^3x\sqrt{-g}\left[
-\dfrac{1}{\kappa^2}\left(\mathcal E^{\mu\nu}-\dfrac{\kappa^2}{2}T^{\mu\nu}\right)\delta g_{\mu\nu}
+(\nabla^2\phi-m_0^2\phi)\delta\phi\right]\\
&+\int_{\Gamma_R}\mathrm{d}^2x\sqrt{-\gamma}\left(
\dfrac12\mathcal T^{ab}\delta\gamma_{ab}-n^\mu\nabla_\mu\phi\,\delta\phi\right)
+\left[\theta|_{\Sigma_R}\right]_{\Sigma_i}^{\Sigma_f},
\end{align}$$

where

$$\begin{align}
\mathcal E_{\mu\nu}&=R_{\mu\nu}-\dfrac12g_{\mu\nu}R[g]-g_{\mu\nu},\\
T_{\mu\nu}&=\nabla_\mu\phi\nabla_\nu\phi-\dfrac12g_{\mu\nu}
(\nabla_\rho\phi\nabla^\rho\phi+m_0^2\phi^2),\\
\mathcal T^{ab}&=\dfrac{2}{\kappa^2}(K^\Gamma\gamma^{ab}-K^{\Gamma ab}-\gamma^{ab}),\\
\theta|_{\Sigma_R}&=\int_{\Sigma_R}\mathrm{d}^2x\sqrt{\sigma}
\left[\dfrac{1}{\kappa^2}(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij}
+\tau^\mu\nabla_\mu\phi\,\delta\phi\right]
+\dfrac{2}{\kappa^2}\int_{\partial\Sigma_R}\mathrm{d}\varphi\,\eta\,\delta\sqrt h .
\end{align}$$

The two terms on $\displaystyle{\Gamma_R}$ are of orders $\displaystyle{R^{-2}}$ and $\displaystyle{R^{2-2\Delta_0}}$, respectively. The pre-symplectic form on the space of solutions is $\displaystyle{\omega=\delta\theta}$. We quotient out its degenerate directions. In particular, a diffeomorphism with a nonvanishing variation of its asymptotic charge cannot be quotiented out in this way.

For $\displaystyle{\xi=\partial_t,\partial_\varphi}$, consider the transformation

$$\begin{align}
X_\xi\cdot\delta g_{\mu\nu}&=\mathcal L_\xi g_{\mu\nu},&
X_\xi\cdot\delta\phi&=\mathcal L_\xi\phi.
\end{align}$$

Both vector fields are tangent to the cutoff surface. Translating the integration region by $\displaystyle{\xi}$ changes the action only at the initial and final surfaces. In particular, for constant-$\displaystyle{t}$ slices, if $\displaystyle{S_R=\int_{t_i}^{t_f}\mathrm{d}t\,L_R(t)}$ with the last surface terms included as total time derivatives, we have off shell

$$\begin{align}
X_{\partial_t}\cdot\delta S_R&=L_R(t_f)-L_R(t_i),&
X_{\partial_\varphi}\cdot\delta S_R&=0.
\end{align}$$

Writing the right hand side as $\displaystyle{[\alpha_\xi]_{\Sigma_i}^{\Sigma_f}}$, we define $\displaystyle{H_\xi=X_\xi\cdot\theta-\alpha_\xi}$. Integrating the spatial derivatives of $\displaystyle{\xi}$ by parts gives, with $\displaystyle{\tau^{(1)}}$ the future-pointing unit normal to $\displaystyle{\partial\Sigma_R}$ within $\displaystyle{\Gamma_R}$,

$$\begin{align}
H_\xi={}&\lim_{R\to\infty}\left[
\int_{\Sigma_R}\mathrm{d}^2x\sqrt{\sigma}\,\tau^\mu\xi^\nu
\left(T_{\mu\nu}-\dfrac{2}{\kappa^2}\mathcal E_{\mu\nu}\right)
+\int_{\partial\Sigma_R}\mathrm{d}\varphi\sqrt h\,\tau^{(1)a}\xi^b\mathcal T_{ab}\right]\\
={}&\lim_{R\to\infty}\int_{\partial\Sigma_R}\mathrm{d}\varphi\sqrt h\,\tau^{(1)a}\xi^b\mathcal T_{ab}.
\end{align}$$

In the second equality we have used the constraint equations. The scalar field enters the last expression through the metric. We denote the vacuum-subtracted $\displaystyle{H_{\partial_t}}$ by $\displaystyle{H}$ and take $\displaystyle{J=-H_{\partial_\varphi}}$, so that a positive-frequency mode proportional to $\displaystyle{e^{ij\varphi}}$ carries angular momentum $\displaystyle{j}$.

## Perturbation Theory

### Free Solutions

We expand the metric and the scalar field as

$$\begin{align}
g_{\mu\nu}&=g^{(0)}_{\mu\nu}+\kappa h_{\mu\nu}+\kappa^2 k_{\mu\nu}+\cdots,\\
\phi&=\phi^{(0)}+\kappa\phi^{(1)}+\kappa^2\phi^{(2)}+\cdots .
\end{align}$$

In the following, unless otherwise specified, we raise and lower indices and take covariant derivatives with respect to $\displaystyle{g^{(0)}}$. Denote the coefficients linear and quadratic in the metric perturbation in $\displaystyle{\mathcal E_{\mu\nu}}$ by $\displaystyle{\mathcal E^{(1)}_{\mu\nu}}$ and $\displaystyle{\mathcal E^{(2)}_{\mu\nu}}$, respectively. The equations of motion give

$$\begin{align}
\mathcal E^{(1)}_{\mu\nu}[h]&=0,&(\nabla^2-m_0^2)\phi^{(0)}&=0,\\
\mathcal E^{(1)}_{\mu\nu}[k]&=\dfrac12T_{\mu\nu}[\phi^{(0)}]-\mathcal E^{(2)}_{\mu\nu}[h,h],\\
(\nabla^2-m_0^2)\phi^{(1)}&=h^{\mu\nu}\nabla_\mu\nabla_\nu\phi^{(0)}
+\left(\nabla_\mu h^{\mu\nu}-\dfrac12\nabla^\nu h^\mu{}_\mu\right)\nabla_\nu\phi^{(0)}.
\end{align}$$

For the scalar field it will be convenient to use two nonnegative integers $\displaystyle{p,q}$. The radial quantum number is $\displaystyle{n=\min(p,q)}$, the angular momentum is $\displaystyle{p-q}$ and we write $\displaystyle{j=|p-q|}$. The regular positive-frequency solutions are

$$\begin{align}
u_{pq}&=\sqrt{\dfrac{(\Delta_0+n)_j}{2\pi(n+1)_j}}\,
e^{-i\omega_{pq}t+i(p-q)\varphi} r^j f^{-(\Delta_0+j)/2}
P_n^{(\Delta_0-1,j)}\left(\dfrac{r^2-1}{r^2+1}\right),\\
\omega_{pq}&=\Delta_0+p+q.
\end{align}$$

Here $\displaystyle{(a)_n=a(a+1)\cdots(a+n-1)}$ and $\displaystyle{P_n^{(\alpha,\beta)}(1)=(\alpha+1)_n/n!}$. The scalar part of $\displaystyle{\delta\theta}$ gives

$$\begin{align}
i\omega^{(0)}[u_{pq},u_{p'q'}^*]
&=i\int_\Sigma\mathrm{d}r\,\mathrm{d}\varphi\,\dfrac r f
\left(u_{p'q'}^*\partial_tu_{pq}-u_{pq}\partial_tu_{p'q'}^*\right)
=\delta_{pp'}\delta_{qq'}.
\end{align}$$

For the metric perturbation, we use the [free solutions in transverse traceless gauge](<../../../linearized gravity/eom.md#Explicit Form>). With the factor $\displaystyle{\kappa}$ taken out of the metric perturbation, the two sets of normalized modes are

$$\begin{align}
h_{m s,\mu\nu}&=\sqrt{\dfrac{m(m^2-1)}{8\pi}}\,e^{-imt+ism\varphi}r^m f^{-m/2}v^s_\mu v^s_\nu,
&v^s_\mu\mathrm{d}x^\mu&=\mathrm{d}t+\dfrac{i}{rf}\mathrm{d}r-s\,\mathrm{d}\varphi,\\
i\omega^{(0)}[h_{ms},h_{m's'}^*]&=\delta_{mm'}\delta_{ss'},&
m&=2,3,\ldots,\qquad s=\pm1 .
\end{align}$$

The transformations with mode numbers $\displaystyle{0,\pm1}$ are isometries of the background. They do not give independent metric perturbations. Substituting

$$\begin{align}
\phi^{(0)}&=\sum_{p,q\geqslant0}(b_{pq}u_{pq}+b^\dagger_{pq}u_{pq}^*),\\
h_{\mu\nu}&=\sum_{m\geqslant2,\,s=\pm1}(a_{ms}h_{ms,\mu\nu}+a^\dagger_{ms}h_{ms,\mu\nu}^*)
\end{align}$$

into the symplectic form and the free charges, we obtain

$$\begin{align}
\omega^{(0)}&=i\sum_{p,q}\delta b^\dagger_{pq}\wedge\delta b_{pq}
+i\sum_{m,s}\delta a^\dagger_{ms}\wedge\delta a_{ms},\\
H_0&=\sum_{p,q}\omega_{pq}b^\dagger_{pq}b_{pq}+\sum_{m,s}m a^\dagger_{ms}a_{ms},\\
J_0&=\sum_{p,q}(p-q)b^\dagger_{pq}b_{pq}+\sum_{m,s}sm a^\dagger_{ms}a_{ms}.
\end{align}$$

For example, $\displaystyle{\{b^\dagger_{pq},b_{p'q'}\}_{\mathrm P}=i\delta_{pp'}\delta_{qq'}}$. Upon quantization we have

$$\begin{align}
[b_{pq},b^\dagger_{p'q'}]&=\delta_{pp'}\delta_{qq'},&
[a_{ms},a^\dagger_{m's'}]&=\delta_{mm'}\delta_{ss'} .
\end{align}$$

We denote the state annihilated by all the $\displaystyle{a_{ms}}$ and $\displaystyle{b_{pq}}$ by $\displaystyle{\ket{0}}$.

### States with the Same Free Energy

We write the Hamiltonian in canonical coordinates as

$$\begin{align}
H&=H_0+\kappa V_1+\kappa^2 V_2+\cdots .
\end{align}$$

We use Weyl ordering in the physical canonical coordinates of Appendix A, with the counterterms specified in Appendix B. At the classical level $\displaystyle{V_1}$ is cubic and $\displaystyle{V_2}$ is quartic. Denote the projection onto the space of all the free states of energy $\displaystyle{E}$ by $\displaystyle{P_E}$. We can further fix the angular momentum since the interaction preserves rotations.

To see which terms of $\displaystyle{V_1}$ contribute to the energy, consider a charge $\displaystyle{Q_s}$ satisfying $\displaystyle{[H,Q_s]=sQ_s}$ at $\displaystyle{t=0}$. For example, $\displaystyle{L_{-m}}$ of the Brown–Henneaux algebra increases the energy by $\displaystyle{m}$. Its leading term is linear in the metric perturbation. Since the charge contains a factor $\displaystyle{\kappa^{-2}}$, we have, up to a choice of phases,

$$\begin{align}
L_{-m}&=\dfrac{\sqrt{2\pi m(m^2-1)}}{\kappa}a^\dagger_{m,+}+\mathcal O(1),&
L_m&=L_{-m}^\dagger,\qquad m\geqslant2 .
\end{align}$$

The barred charges give the other set of oscillators. The normalization follows from $\displaystyle{[L_m,L_{-m}]=2mL_0+c\,m(m^2-1)/12}$, with the vacuum value subtracted from $\displaystyle{L_0}$ and $\displaystyle{c=24\pi/\kappa^2+\mathcal O(1)}$.

Write $\displaystyle{Q_s=\kappa^{-1}Q_{-1,s}+Q_{0,s}+\cdots}$. To zeroth order in $\displaystyle{\kappa}$, we obtain

$$\begin{align}
[H_0,Q_{0,s}]-sQ_{0,s}+[V_1,Q_{-1,s}]&=0.
\end{align}$$

Taking the matrix element of this equation between states of energies $\displaystyle{E+s}$ and $\displaystyle{E}$, the first two terms cancel. Since $\displaystyle{Q_{-1,s}}$ changes the free energy by $\displaystyle{s}$, summing over $\displaystyle{E}$ gives

$$\begin{align}
\left[\sum_E P_EV_1P_E,Q_{-1,s}\right]&=0 .
\end{align}$$

Thus the cubic term which preserves the energy is independent of all the $\displaystyle{a_{ms}}$ and $\displaystyle{a^\dagger_{ms}}$. A term cubic in the scalar field is forbidden by $\displaystyle{\phi\to-\phi}$. Consequently $\displaystyle{P_EV_1P_E=0}$.

We can now choose an anti-Hermitian operator $\displaystyle{S_1}$ such that $\displaystyle{V_1=[H_0,S_1]}$. Between different free energies its matrix element is $\displaystyle{\bra{A}V_1\ket{B}/(E_A-E_B)}$. We set its matrix elements between equal free energies to zero. Expanding the transformed Hamiltonian gives

$$\begin{align}
e^{\kappa S_1}He^{-\kappa S_1}
&=H_0+\kappa^2\left(V_2+\dfrac12[S_1,V_1]\right)+\cdots,\\
\bra{A}\left(V_2+\dfrac12[S_1,V_1]\right)\ket{B}
&=\bra{A}V_2\ket{B}
+\sum_{E_C\ne E}\dfrac{\braket{A|V_1|C}\braket{C|V_1|B}}{E-E_C},
\qquad E_A=E_B=E .
\end{align}$$

Here $\displaystyle{\ket C}$ runs over an orthonormal basis of intermediate states. In particular, a virtual boundary graviton can contribute to the energy even when both $\displaystyle{\ket A}$ and $\displaystyle{\ket B}$ contain only scalar particles.

Let $\displaystyle{W^{(4)}}$ be the part of $\displaystyle{V_2+[S_1,V_1]/2}$ of degree four in the oscillators, and let $\displaystyle{\overline W^{(4)}=\sum_E P_EW^{(4)}P_E}$. We transform the charges by the same transformation. To order $\displaystyle{\kappa}$, the terms cubic in the oscillators in the charge equation give

$$\begin{align}
[H_0,\widetilde Q^{(3)}_{1,s}]-s\widetilde Q^{(3)}_{1,s}
+[W^{(4)},Q_{-1,s}]&=0,\\
\implies [\overline W^{(4)},Q_{-1,s}]&=0 .
\end{align}$$

As in the cubic calculation, $\displaystyle{\overline W^{(4)}}$ only depends on the scalar oscillators. In obtaining these two identities we only need the classical charge algebra. Indeed, commuting with a linear oscillator differentiates a Weyl ordered polynomial once. In the commutator of two cubic polynomials the term with three contractions is a constant and drops out of the energy difference.

As an example, consider the two states mentioned in the Introduction,

$$\begin{align}
\ket{ss}&=\dfrac{1}{\sqrt2}(b^\dagger_{00})^2\ket{0},&
\ket{gg}&=a^\dagger_{2,+}a^\dagger_{2,-}\ket{0} .
\end{align}$$

In the coordinates of Appendix A the [direct evaluation of the matrix element](<../Einstein audits and phi4 comparison.md#最低完整混合矩阵元>) gives

$$\begin{align}
\dfrac{\pi}{\sqrt2}\bra{gg}V_2\ket{ss}
&=\left(\dfrac{3067}{180}-\dfrac{74}{3}\log 2\right)
+\left(\dfrac{56}{3}\log 2-\dfrac{116}{9}\right)
=\dfrac{83}{20}-6\log 2,\\
\dfrac{\pi}{\sqrt2}\sum_{E_C\ne4}\dfrac{\braket{gg|V_1|C}\braket{C|V_1|ss}}{4-E_C}
&=\sum_{n=0}^\infty\dfrac{27}{(n+2)(2n+1)(2n+3)^2(2n+5)^2(2n+7)}\\
&=6\log 2-\dfrac{83}{20}.
\end{align}$$

The two contributions cancel. Keeping only the lowest intermediate radial mode would give a nonvanishing mixing matrix element.

For the six Killing vectors of global AdS, the charges start at order $\displaystyle{\kappa^0}$. Applying the same energy projection at order $\displaystyle{\kappa^2}$ gives

$$\begin{align}
[\overline W^{(4)},L^{(0)}_{0,\pm1}]
=[\overline W^{(4)},\bar L^{(0)}_{0,\pm1}]&=0 .
\end{align}$$

The free generators preserve the number of particles. Thus the part of $\displaystyle{\overline W^{(4)}}$ containing three creation operators and one annihilation operator commutes separately with these generators. Acting on $\displaystyle{b^\dagger_{00}\ket{0}}$ it gives zero since $\displaystyle{3\Delta_0>\Delta_0}$. All one-particle states can be obtained by acting with the raising operators on this state. Therefore this part annihilates every one-particle state. Since it contains only one annihilation operator, all its coefficients vanish. The Hermitian conjugate vanishes as well.

The terms with four creation or four annihilation operators change the energy. Of the quadratic terms, scalar parity excludes a term containing one scalar and one graviton. A quadratic graviton term preserving the energy annihilates the graviton vacuum after normal ordering. The remaining scalar quadratic term contributes once for each particle and will be considered in Appendix B. Thus we can compute the energy corrections within the two-scalar subspace. In the original variables the component of the perturbed state outside the free energy eigenspace is $\displaystyle{-\kappa(1-P_E)S_1\ket{A}}$ to first order in $\displaystyle{\kappa}$, where $\displaystyle{\ket{A}}$ is the zeroth-order eigenvector selected by the correction matrix.

## The Gravitational Field Produced by Two Scalar Modes

In computing the part of the Hamiltonian with four external scalar fields we can set the independent free metric perturbation $\displaystyle{h_{\mu\nu}}$ to zero. With no independent correction to the free scalar data, $\displaystyle{\phi^{(1)}=0}$. We still need the metric perturbation $\displaystyle{k_\phi}$ satisfying

$$\begin{align}
\mathcal E^{(1)}_{\mu\nu}[k_\phi]&=\dfrac12T_{\mu\nu}[\phi^{(0)}].
\end{align}$$

For two solutions $\displaystyle{a,b}$ of the free scalar equation, define

$$\begin{align}
T_{\mu\nu}[a,b]&=\nabla_{(\mu}a\nabla_{\nu)}b
-\dfrac12g^{(0)}_{\mu\nu}(\nabla_\rho a\nabla^\rho b+m_0^2ab),\\
\mathcal E^{(1)}_{\mu\nu}[k[a,b]]&=\dfrac12T_{\mu\nu}[a,b].
\end{align}$$

We use the same linear equation for a general source $\displaystyle{T_{\mu\nu}}$ and denote its solution by $\displaystyle{k[T]}$. We require the same regularity and boundary conditions as for the metric and add no independent gravitational excitation. We will need only finite sums of free modes. We treat the products of modes of opposite and equal frequency signs separately.

### Modes of Opposite Frequency Signs

We first compute $\displaystyle{k[u_{00},u_{00}^*]}$. The source is static and circularly symmetric. Choosing $\displaystyle{r}$ to be the circumference divided by $\displaystyle{2\pi}$, we write

$$\begin{align}
k_{tt}&=M+2fD,& k_{rr}&=\dfrac{M}{f^2},&
k_{tr}&=k_{\mu\varphi}=0 .
\end{align}$$

The equations for $\displaystyle{M}$ and $\displaystyle{D}$ become

$$\begin{align}
M'&=\dfrac r2\left(\dfrac{\Delta_0^2}{f}|u_{00}|^2+f|\partial_ru_{00}|^2+m_0^2|u_{00}|^2\right)
=\dfrac{\Delta_0(\Delta_0-1)}{2\pi}r f^{-\Delta_0},\\
D'&=-\dfrac r2\left(|\partial_ru_{00}|^2+\dfrac{\Delta_0^2}{f^2}|u_{00}|^2\right)
=-\dfrac{\Delta_0^2}{4\pi}r f^{-\Delta_0-1}.
\end{align}$$

Regularity gives $\displaystyle{M(0)=0}$ and fixing the boundary time gives $\displaystyle{D(\infty)=0}$. Therefore

$$\begin{align}
M&=\dfrac{\Delta_0}{4\pi}(1-f^{1-\Delta_0}),&
D&=\dfrac{\Delta_0}{8\pi}f^{-\Delta_0},&
k_{tt}&=\dfrac{\Delta_0}{4\pi}.
\end{align}$$

To obtain the remaining solutions, consider the Killing vectors

$$\begin{align}
R_s&=\dfrac{e^{-it+is\varphi}}2\left(\dfrac{ir}{\sqrt f}\partial_t-\sqrt f\,\partial_r
-\dfrac{is\sqrt f}{r}\partial_\varphi\right),&
D_s&=-R_s^*,\qquad s=\pm1 .
\end{align}$$

Their Lie derivatives act as the raising and lowering operators. For example,

$$\begin{align}
\mathcal L_{R_+}u_{pq}&=\sqrt{(p+1)(\Delta_0+p)}\,u_{p+1,q},&
\mathcal L_{D_+}u_{pq}&=\sqrt{p(\Delta_0+p-1)}\,u_{p-1,q}.
\end{align}$$

The other two equations follow by interchanging $\displaystyle{p,q}$ and reversing the sign of $\displaystyle{\varphi}$. Since $\displaystyle{\mathcal E^{(1)}}$ commutes with these Lie derivatives, we can choose

$$\begin{align}
\sqrt{(p+1)(\Delta_0+p)}\,k[u_{p+1,q},u_{ab}^*]
&=\mathcal L_{R_+}k[u_{pq},u_{ab}^*]
+\sqrt{a(\Delta_0+a-1)}\,k[u_{pq},u_{a-1,b}^*].
\end{align}$$

The plus sign follows from $\displaystyle{\mathcal L_{R_+}u_{ab}^*=-(\mathcal L_{D_+}u_{ab})^*}$. First keeping the second mode at $\displaystyle{(0,0)}$, then using complex conjugation and the two raising equations, we obtain every required solution. In particular, the time dependence is always $\displaystyle{e^{-i(p+q-a-b)t}}$.

### Modes of the Same Frequency Sign

The raising operators $\displaystyle{L_{-1},\bar L_{-1}}$ increase $\displaystyle{p,q}$, respectively, and the lowering operators $\displaystyle{L_1,\bar L_1}$ decrease them. The corresponding weights are $\displaystyle{(\omega_{pq}\pm(p-q))/2}$. We call a state annihilated by both total lowering operators a primary state. Applying the total raising operators to it gives its descendants.

Consider first two distinguishable particles. Keeping only the $\displaystyle{p}$ labels for the moment, we distribute $\displaystyle{k}$ units of excitation between the two particles. The condition that their total lowering operator annihilate the state gives

$$\begin{align}
\ket{k}&=\sum_{p=0}^k v^{(k)}_p\ket{p,k-p},\\
0&=\sqrt{(p+1)(\Delta+p)}\,v^{(k)}_{p+1}
+\sqrt{(k-p)(\Delta+k-p-1)}\,v^{(k)}_p .
\end{align}$$

Hereafter in computing a coefficient already multiplied by $\displaystyle{G}$ we replace $\displaystyle{\Delta_0}$ by $\displaystyle{\Delta}$ and write $\displaystyle{m^2=\Delta(\Delta-2)}$. Normalizing the state, we obtain

$$\begin{align}
v^{(k)}_p&=\dfrac{(-1)^p(\Delta)_k}
{\sqrt{\mathcal N_k\,p!(k-p)!(\Delta)_p(\Delta)_{k-p}}},&
\mathcal N_k&=\sum_{p=0}^k\dfrac{(\Delta)_k^2}{p!(k-p)!(\Delta)_p(\Delta)_{k-p}}
=\dfrac{(2\Delta+k-1)_k}{k!}.
\end{align}$$

At level $\displaystyle{P}$ there are $\displaystyle{P+1}$ states. Raising each of the primary states with $\displaystyle{0\leqslant k\leqslant P}$ to level $\displaystyle{P}$ gives $\displaystyle{P+1}$ states with different eigenvalues $\displaystyle{(\Delta+k)(\Delta+k-1)}$ of the total Casimir. Thus we have obtained all the states.

Restoring the other copy and imposing Bose symmetry, we obtain the normalized primary states

$$\begin{align}
\ket{P_{kl}}&=\dfrac1{\sqrt2}\sum_{p=0}^k\sum_{q=0}^l
v^{(k)}_p v^{(l)}_q b^\dagger_{pq}b^\dagger_{k-p,l-q}\ket{0},& k+l&\ \text{even}.
\end{align}$$

Indeed, interchanging the two particles multiplies the coefficient by $\displaystyle{(-1)^{k+l}}$. The energy and angular momentum are $\displaystyle{2\Delta+k+l}$ and $\displaystyle{k-l}$, respectively.

For any bilinear expression $\displaystyle{B[a,b]}$ we write

$$\begin{align}
B_{kl}&=\sum_{p=0}^k\sum_{q=0}^l v^{(k)}_p v^{(l)}_q B[u_{pq},u_{k-p,l-q}],\\
\tau_{kl,\mu\nu}&=\bra{0}{:T_{\mu\nu}[\phi^{(0)}]:}\ket{P_{kl}}
=\sqrt2\, (T_{\mu\nu})_{kl}.
\end{align}$$

We first ask for which values of $\displaystyle{k,l}$ this energy-momentum tensor can be nonzero. Since the lowering operators annihilate the state, we have

$$\begin{align}
\mathcal L_{D_+}\tau_{kl}&=\mathcal L_{D_-}\tau_{kl}=0.
\end{align}$$

The time dependence is fixed. The spatial parts of the two vector fields span the complexified tangent space of a constant-time slice, including the origin in Cartesian coordinates. The two equations therefore determine the derivatives of all the components in terms of their values. In particular, if the tensor vanishes at the origin, it vanishes everywhere. At the origin, under rotations, the components of a symmetric tensor have angular momenta $\displaystyle{0,\pm1,\pm2}$. Since $\displaystyle{k-l}$ is even, we need only consider $\displaystyle{0,\pm2}$.

For $\displaystyle{k=l=n}$, take $\displaystyle{F[a,b]=ab}$ and write $\displaystyle{h=\Delta+n}$, $\displaystyle{C=h(h-1)}$. Only $\displaystyle{p=q}$ contributes at the origin. Using $\displaystyle{u_{pp}(t,0)=(-1)^p e^{-i(\Delta+2p)t}/\sqrt{2\pi}}$ and solving the lowering equations, we obtain

$$\begin{align}
F_{nn}&=\dfrac{(-1)^n}{2\pi}e^{-2iht}f^{-h},&
\nabla^2 F_{nn}&=4C F_{nn},\\
(\nabla_\rho a\nabla^\rho b)_{nn}&=\left(\dfrac12\nabla^2-m^2\right)F_{nn},&
\tau_{nn}{}^\mu{}_\mu&=-\sqrt2(C+m^2)F_{nn}.
\end{align}$$

There are two independent rotationally invariant components at the origin, the time-time component and the spatial trace. The tensors $\displaystyle{g^{(0)}_{\mu\nu}F_{nn}}$ and $\displaystyle{\nabla_\mu\nabla_\nu F_{nn}}$ give two independent choices for these components. Using conservation and taking the trace, we obtain

$$\begin{align}
\tau_{nn,\mu\nu}&=\nabla_\mu\nabla_\nu S-g^{(0)}_{\mu\nu}(\nabla^2-2)S,\\
-2(\nabla^2-3)S&=-\sqrt2(C+m^2)F_{nn},&
S&=\dfrac{\sqrt2(C+m^2)}{2(4C-3)}F_{nn}.
\end{align}$$

Substituting a conformal perturbation into the linearized Einstein equation gives

$$\begin{align}
2\mathcal E^{(1)}_{\mu\nu}[-g^{(0)}S]
&=\nabla_\mu\nabla_\nu S-g^{(0)}_{\mu\nu}(\nabla^2-2)S,&
k[\tau_{nn}]_{\mu\nu}&=-g^{(0)}_{\mu\nu}S .
\end{align}$$

For $\displaystyle{n=0}$ the coefficient of $\displaystyle{\sqrt2 F_{00}}$ in $\displaystyle{S}$ reduces to $\displaystyle{\Delta/[2(2\Delta+1)]}$. This expression also gives the solution at $\displaystyle{\Delta=3/2}$ by continuity of the original mode product.

For angular momentum two, it will be convenient to introduce the following tensors of ranks one and two,

$$\begin{align}
W^{(E,s)}_{\mu_1\cdots\mu_s}
&=e^{-iEt+is\varphi}r^s f^{-E/2}v^+_{\mu_1}\cdots v^+_{\mu_s},\qquad s=1,2 .
\end{align}$$

They are annihilated by both lowering operators. They have vanishing divergence, and the rank-two tensor is traceless. Differentiating gives

$$\begin{align}
\nabla^2 W^{(E,s)}&=[E(E-2)-s]W^{(E,s)},\\
\int_0^{2\pi}\mathrm{d}\varphi\int_0^\infty r\mathrm{d}r\, W^{(E,s)*}\cdot W^{(E,s)}
&=2\pi\,2^s\int_0^\infty r\mathrm{d}r\,f^{-E-s}=\dfrac{2^s\pi}{E+s-1}.
\end{align}$$

Here we have used $\displaystyle{v^+_\mu v^{+*\mu}=2/(r^2 f)}$. There is only one component of angular momentum two at the origin. Consequently

$$\begin{align}
\tau_{n+2,n}&=A_2 W^{(2h+2,2)},&
2\mathcal E^{(1)}[k]&=-(\nabla^2+2)k\quad\text{for transverse traceless }k,\\
k[\tau_{n+2,n}]&=-\dfrac{\tau_{n+2,n}}{4h(h+1)} .
\end{align}$$

To determine $\displaystyle{A_2}$, evaluate the $\displaystyle{xx}$ component at $\displaystyle{t=r=0}$, with $\displaystyle{x=r\cos\varphi}$. Both scalar modes have to carry angular momentum one. Using

$$\begin{align}
\partial_x u_{q+1,q}(0,0)&=(-1)^q\sqrt{\dfrac{(q+1)(\Delta+q)}{2\pi}},\\
v_{q+1}^{(n+2)}\sqrt{(q+1)(\Delta+q)(n-q+1)(\Delta+n-q)}
&=-h(h+1)\sqrt{\dfrac{\mathcal N_n}{\mathcal N_{n+2}}}\,v_q^{(n)},
\end{align}$$

and summing over $\displaystyle{q}$ gives

$$\begin{align}
|A_2|^2&=\dfrac{h^2(h+1)^2}{2\pi^2}\dfrac{\mathcal N_n}{\mathcal N_{n+2}}
=\dfrac{h(h+1)(n+1)(n+2)(2\Delta+n-1)(2\Delta+n)}
{8\pi^2(2h-1)(2h+1)} .
\end{align}$$

Reflection in $\displaystyle{\varphi}$ gives the solution of angular momentum minus two. Acting with the two raising operators and resolving the products of free modes in the basis obtained above gives the solutions for any two positive-frequency modes. Complex conjugation gives the negative-frequency solutions.

## The Energy of Two Scalar Particles

### The Interaction Hamiltonian

Since the metric produced by the scalar field depends on the scalar initial data, substituting it into the charge also changes the symplectic form. We compute these two contributions together.

For a finite sum of free scalar modes, let $\displaystyle{[A]_0}$ denote the part of $\displaystyle{A}$ independent of time. Equivalently,

$$\begin{align}
[A]_0&=\lim_{T\to\infty}\dfrac1{2T}\int_{-T}^T\mathrm{d}t\,A(t).
\end{align}$$

We take the coefficient of the appropriate power of $\displaystyle{\kappa}$ before performing the average. This is the projection onto equal free energies in finite-time perturbation theory. In particular, it requires no assumption about the evolution of the interacting solution for arbitrarily long times.

Write $\displaystyle{q=\phi}$ and $\displaystyle{p_0=r\partial_t\phi/f}$ on the initial surface. On the scalar data with the metric just found, write the potential, Hamiltonian and time translation vector field as

$$\begin{align}
\theta&=\theta_0+\kappa^2\theta_2+\cdots,&
\theta_0&=\int_\Sigma\mathrm{d}r\,\mathrm{d}\varphi\,p_0\delta q,\\
H&=H_0+\kappa^2 H_2+\cdots,&
X_{\partial_t}&=X_0+\kappa^2 X_2+\cdots .
\end{align}$$

Since $\displaystyle{X_{\partial_t}q=fp_0/r}$, we have $\displaystyle{X_2\cdot\theta_0=0}$. Choose a change of variables generated at order $\displaystyle{\kappa^2}$ by $\displaystyle{Y}$ such that $\displaystyle{Y\cdot\delta\theta_0=-\theta_2}$. The pullback of the symplectic form is then $\displaystyle{\delta\theta_0}$ to this order. Using $\displaystyle{X_0\cdot\delta\theta_0=-\delta H_0}$ we obtain the quartic scalar term in canonical variables,

$$\begin{align}
K_4&=H_2+Y\cdot\delta H_0=H_2-X_0\cdot\theta_2
=-\alpha_{\partial_t,2}.
\end{align}$$

An exact variation added to $\displaystyle{\theta_2}$ changes this expression by a free time derivative.

We now evaluate the action on the free scalar history with $\displaystyle{g=g^{(0)}+\kappa^2 k_\phi}$. The term quadratic in the metric perturbation and the term linear in the metric perturbation in the scalar action give, up to time endpoint terms,

$$\begin{align}
S^{(4)}&=\kappa^2\int_M\mathrm{d}^3x\sqrt{-g^{(0)}}\left(
-\dfrac12 k_\phi^{\mu\nu}\mathcal E^{(1)}_{\mu\nu}[k_\phi]
+\dfrac12 k_\phi^{\mu\nu}T_{\mu\nu}[\phi^{(0)}]\right)\\
&=\dfrac{\kappa^2}{4}\int_M\mathrm{d}^3x\sqrt{-g^{(0)}}\,T^{\mu\nu}[\phi^{(0)}]k_{\phi,\mu\nu}.
\end{align}$$

A correction to the scalar history multiplies the free scalar equation in the bulk. For the solutions constructed above, the perturbations in an orthonormal frame are $\displaystyle{\mathcal O(r^{-2})}$ and the stress tensor is $\displaystyle{\mathcal O(r^{-2\Delta})}$. The radial boundary term from interchanging the two metric perturbations in the second variation is $\displaystyle{\mathcal O(R^{-2})}$. The time endpoint terms are bounded sums of oscillatory terms. Consequently, denoting the integral over $\displaystyle{r\mathrm{d}r\,\mathrm{d}\varphi}$ by $\displaystyle{\int_\Sigma\sqrt{-g^{(0)}}\,\mathrm{d}^2x}$, we have

$$\begin{align}
[K_4]_0&=-\dfrac14\left[\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\,T^{\mu\nu}[\phi^{(0)}]k_{\phi,\mu\nu}\right]_0,\\
\left[\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\, T_1^{\mu\nu}k[T_2]_{\mu\nu}\right]_0
&=\left[\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\, T_2^{\mu\nu}k[T_1]_{\mu\nu}\right]_0 .
\end{align}$$

In the last equation both sources are conserved. Replacing either solution by its sum with $\displaystyle{2\nabla_{(\mu}\zeta_{\nu)}}$ adds a divergence since $\displaystyle{\nabla_\mu T^{\mu\nu}=0}$. For a bounded time dependence and Brown–Henneaux asymptotics the radial integral of the flux at the cutoff is at most $\displaystyle{\mathcal O(R^{2-2\Delta})}$. This also explains why the freedom to add a regular, source-free boundary graviton to a particular solution does not affect this matrix element. Such a perturbation of global $\displaystyle{\mathrm{AdS}_3}$ is locally a diffeomorphism with a smooth representative on the disk. It still represents a physical state in the free Hilbert space.

### Annihilation of Two Particles

We normal order the quartic expression, reserving the terms with fewer oscillators for Appendix B. There are two ways of obtaining two creation and two annihilation operators. First, both annihilation operators can occur in the same energy-momentum tensor. There are two choices of this tensor. Thus the contribution $\displaystyle{G s_{kl}}$ to the energy of the primary state is

$$\begin{align}
G s_{kl}&=-\dfrac{\kappa^2}{2}\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\,
\tau_{kl}^{*\mu\nu} k[\tau_{kl}]_{\mu\nu}.
\end{align}$$

For $\displaystyle{k=l=n}$, using $\displaystyle{\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\,|F_{nn}|^2=1/[4\pi(2h-1)]}$, we find

$$\begin{align}
s_{nn}&=-8\pi\,\dfrac{(C+m^2)^2}{4C-3}\dfrac1{4\pi(2h-1)}
=-\dfrac{2(C+m^2)^2}{(2h-3)(2h-1)(2h+1)} .
\end{align}$$

For $\displaystyle{k=n+2,l=n}$ we have

$$\begin{align}
s_{n+2,n}=s_{n,n+2}
&=\dfrac{8\pi}{4h(h+1)}\dfrac{4\pi|A_2|^2}{2h+3}
=\dfrac{(n+1)(n+2)(2\Delta+n-1)(2\Delta+n)}{(2h-1)(2h+1)(2h+3)} .
\end{align}$$

All the other $\displaystyle{s_{kl}}$ vanish.

### Exchange Between the Two Particles

We next take one creation and one annihilation operator from each energy-momentum tensor. Label the particles temporarily and define an operator $\displaystyle{X}$ on the tensor product by

$$\begin{align}
G\bra{c,d}X\ket{a,b}
&=-2\kappa^2\left[\int_\Sigma\mathrm{d}^2x\sqrt{-g^{(0)}}\,
T^{\mu\nu}[a,c^*]k[b,d^*]_{\mu\nu}\right]_0 .
\end{align}$$

Here $\displaystyle{a,b,c,d}$ denote normalized positive-frequency modes. Each mixed term occurs twice in the expansion of $\displaystyle{T}$, and we can assign the two particles to the two tensors in two ways. This gives the factor $\displaystyle{2^3/4}$. Restricting this operator to symmetric states includes the exchange of the final particles.

The integral commutes with the simultaneous action of the isometries on both particles. Indeed, the Lie derivative of the integrand including the volume form is a divergence, and the possible homogeneous solution drops out as above. Since each primary occurs once, $\displaystyle{X}$ is diagonal on the primary states and has the same eigenvalue $\displaystyle{x_{kl}}$ on all their descendants. We will first determine $\displaystyle{x_{k0}}$.

Put one particle in the ground state and the other in $\displaystyle{u_{J0}}$, where $\displaystyle{J\geqslant0}$. Its radial wave function and the two combinations of derivatives which enter the integral are

$$\begin{align}
R_J&=c_J r^J f^{-(\Delta+J)/2},&c_J^2&=\dfrac{(\Delta)_J}{2\pi J!},\\
K_J&=R_J'^2+\dfrac{(\Delta+J)^2}{f^2}R_J^2
=\left(\Delta^2+\dfrac{J^2}{r^2}\right)\dfrac{R_J^2}{f},\\
e_J&=f K_J+\left(\dfrac{J^2}{r^2}+m^2\right)R_J^2 .
\end{align}$$

Using the static solution and interchanging the two sources, we obtain

$$\begin{align}
\bra{00,J0}X\ket{00,J0}
&=-64\pi^2\int_0^\infty r\mathrm{d}r\,(D e_J+M K_J)\\
&=-8\pi\Delta c_J^2\left[\Delta^2 B(\Delta,J+1)+J^2 B(\Delta+1,J)
-\Delta B(2\Delta-1,J+1)\right]\\
&=-4\Delta^2+\dfrac{4\Delta^2}{2\Delta-1}\dfrac{(\Delta)_J}{(2\Delta)_J}.
\end{align}$$

Here $\displaystyle{B}$ denotes the beta function. We omit the middle term for $\displaystyle{J=0}$. The squared overlap of $\displaystyle{\ket{00,J0}}$ with the normalized level-$\displaystyle{J}$ descendant of the lowest primary is $\displaystyle{(\Delta)_J/(2\Delta)_J}$, as follows by applying the sum of the raising operators $\displaystyle{J}$ times. The squared overlap with the new primary is $\displaystyle{|v_0^{(J)}|^2>0}$. Starting with $\displaystyle{J=0}$ and increasing $\displaystyle{J}$ by one, we therefore obtain

$$\begin{align}
x_{00}&=-4\Delta^2\dfrac{2\Delta-2}{2\Delta-1},&
x_{k0}&=-4\Delta^2,\qquad k\geqslant1 .
\end{align}$$

### Radial Excitations

We would like to use the Einstein equation to eliminate the metric perturbation in the integral defining $\displaystyle{X}$. Acting with an isometry on both particles leaves the integral unchanged. Acting on the second particle alone differentiates just the metric perturbation. We can therefore obtain the second derivatives in the Einstein equation by acting twice on this particle.

Denote its left raising, lowering and weight operators by $\displaystyle{\ell_+,\ell_-,\ell_0}$, with $\displaystyle{[\ell_-,\ell_+]=2\ell_0}$. Define

$$\begin{align}
\mathcal C_2 X={}&[\ell_0,[\ell_0,X]]
-\dfrac12[\ell_+,[\ell_-,X]]-\dfrac12[\ell_-,[\ell_+,X]]
+\text{the barred terms}.
\end{align}$$

For example, the commutator with $\displaystyle{\ell_+}$ replaces the two arguments of the metric perturbation by the sum of their Lie derivatives with an overall minus sign. The sign cancels in the double commutator. Commuting each Lie derivative through the field equation, we can act directly on the tensor $\displaystyle{k_{\mu\nu}}$ in the integral. Substituting the Killing vectors gives the sum of the two Casimirs on this tensor,

$$\begin{align}
(\mathcal C k)_{\mu\nu}&=\dfrac12(\nabla^2+6)k_{\mu\nu}-g^{(0)}_{\mu\nu}k^\rho{}_\rho .
\end{align}$$

Taking the trace of the linearized Einstein equation to eliminate the variation of the Ricci scalar, we obtain

$$\begin{align}
[(\mathcal C-2)k]_{\mu\nu}
&=-\dfrac12(T_{\mu\nu}-g^{(0)}_{\mu\nu}T^\rho{}_\rho)
+\nabla_{(\mu}\left(\nabla^\rho k_{\nu)\rho}-\dfrac12\nabla_{\nu)}k^\rho{}_\rho\right).
\end{align}$$

The last term drops out upon integration against the other conserved energy-momentum tensor. Thus

$$\begin{align}
\bra{c,d}(\mathcal C_2-2)X\ket{a,b}
&=16\pi\left[\int_\Sigma \mathrm{d}^2x\sqrt{-g^{(0)}}\,\mathcal K\right]_0,\\
\mathcal K&=T^{\mu\nu}[a,c^*]T_{\mu\nu}[b,d^*]
-T^\mu{}_\mu[a,c^*]T^\nu{}_\nu[b,d^*].
\end{align}$$

We evaluate both sides between primary states. For the left hand side, fix $\displaystyle{l}$ and suppress it temporarily. Let $\displaystyle{L_-}$ be the sum of the two lowering operators. Since $\displaystyle{[L_-,\ell_-]=0}$, $\displaystyle{\ell_-\ket{k}}$ is itself a primary. From the coefficients of $\displaystyle{\ket{k}}$ we obtain

$$\begin{align}
\ell_-\ket{k}&=\alpha_k\ket{k-1},&
\alpha_k^2&=(\Delta+k-1)^2\dfrac{\mathcal N_{k-1}}{\mathcal N_k},\quad k\geqslant1 .
\end{align}$$

Also $\displaystyle{L_-\ell_0\ket{k}=\ell_-\ket{k}}$ and $\displaystyle{L_-\ell_+\ket{k}=2\ell_0\ket{k}}$. Consequently the only primaries whose descendants occur are those with labels $\displaystyle{k-1,k,k+1}$. With $\displaystyle{H_k=\Delta+k}$, the squared norms of the projections of $\displaystyle{\ell_-\ket{k},\ell_0\ket{k},\ell_+\ket{k}}$ onto the states generated from $\displaystyle{\ket{k-1}}$ are, respectively,

$$\begin{align}
\alpha_k^2,\qquad
\dfrac{\alpha_k^2}{2H_k-2},\qquad
\dfrac{2\alpha_k^2}{(2H_k-2)(2H_k-1)} .
\end{align}$$

Expanding the double commutators, these three terms multiply $\displaystyle{x_{k-1,l}-x_{kl}}$ with coefficients $\displaystyle{1,-2,1}$. Only $\displaystyle{\ell_+\ket{k}}$ contributes to $\displaystyle{x_{k+1,l}-x_{kl}}$, with squared projection $\displaystyle{\alpha_{k+1}^2}$. We find

$$\begin{align}
(\mathcal L_k x)_{kl}&=a_k(x_{k+1,l}-x_{kl})+c_k(x_{k-1,l}-x_{kl}),\\
a_k&=\dfrac{(k+1)(\Delta+k)(2\Delta+k-1)}{2(2\Delta+2k-1)},&
c_k&=\dfrac{k(\Delta+k-1)(2\Delta+k-2)}{2(2\Delta+2k-1)} .
\end{align}$$

At $\displaystyle{k=0}$ the term with $\displaystyle{c_0}$ is absent. The barred terms give $\displaystyle{\mathcal L_l}$.

To evaluate the right hand side, write $\displaystyle{J_\mu=a\nabla_\mu b-b\nabla_\mu a}$ and denote the same expressions for $\displaystyle{c^*,d^*}$ by a tilde. Expanding the two products and collecting derivatives acting on the incoming particles, we obtain

$$\begin{align}
\mathcal K={}&\dfrac12(\nabla_\mu a\nabla^\mu b)(\nabla_\nu c^*\nabla^\nu d^*)
-\dfrac1{16}(\mathrm{d}J)_{\mu\nu}(\mathrm{d}\widetilde J)^{\mu\nu}\\
&-\dfrac{m^2}{4}(\nabla_\mu F\nabla^\mu\widetilde F+J_\mu\widetilde J^\mu)
-\dfrac32 m^4 F\widetilde F .
\end{align}$$

The scalar $\displaystyle{F_{kl}}$ can only have $\displaystyle{k=l}$. The vector is antisymmetric under particle exchange and hence can only have $\displaystyle{|k-l|=1}$. Here we need the odd states of the labelled tensor product even though the physical particles are bosons. Evaluating the vector at the origin as for the rank-two tensor, we have

$$\begin{align}
v^{(n+1)}_{q+1}\sqrt{(q+1)(\Delta+q)}
&=-h\sqrt{\dfrac{\mathcal N_n}{\mathcal N_{n+1}}}\,v^{(n)}_q,\\
J_{n+1,n}&=A_1 W^{(2h+1,1)},&
|A_1|^2&=\dfrac{h^2\mathcal N_n}{\pi^2\mathcal N_{n+1}}
=\dfrac{h(n+1)(2\Delta+n-1)}{2\pi^2(2h-1)}.
\end{align}$$

For the scalar we use $\displaystyle{\nabla^2 F_{nn}=4C F_{nn}}$. For the vector, $\displaystyle{\nabla_\mu(\mathrm{d}J)^{\mu\nu}=4h^2J^\nu}$, so that integrating by parts replaces $\displaystyle{(\mathrm{d}J)_{\mu\nu}(\mathrm{d}J^*)^{\mu\nu}}$ by $\displaystyle{-8h^2 J_\mu J^{*\mu}}$ in the integral. Combining the two sides gives

$$\begin{align}
(\mathcal L_k+\mathcal L_l-2)x_{kl}&=S_{kl},\\
S_{nn}&=16\pi(C-m^2)(2C+m^2)\dfrac1{4\pi(2h-1)}
=\dfrac{4(C-m^2)(2C+m^2)}{2h-1},\\
S_{n+1,n}=S_{n,n+1}&=16\pi\,\dfrac{2h^2-m^2}{4}\dfrac{2\pi|A_1|^2}{2h+1}
=\dfrac{4h(n+1)(2\Delta+n-1)(2h^2-m^2)}{(2h-1)(2h+1)},\\
S_{kl}&=0,\qquad |k-l|\geqslant2 .
\end{align}$$

Since $\displaystyle{a_l>0}$, the values of $\displaystyle{x_{k0}}$ determine each successive row. Suppose $\displaystyle{x_{kn}=u_n}$ for every $\displaystyle{k\geqslant n+1}$ and similarly for the preceding row. For $\displaystyle{k\geqslant n+2}$, the source and $\displaystyle{\mathcal L_k x}$ both vanish. Thus $\displaystyle{x_{k,n+1}}$ is independent of $\displaystyle{k}$ in this range and

$$\begin{align}
a_n(u_{n+1}-u_n)+c_n(u_{n-1}-u_n)&=2u_n,& u_0&=-4\Delta^2 .
\end{align}$$

Using $\displaystyle{\mathcal L_n C=2C-m^2}$, we find

$$\begin{align}
u_n&=4m^2-8C=-4[\Delta^2+2n(2\Delta+n-1)].
\end{align}$$

On the diagonal we have

$$\begin{align}
-2(a_n+c_n+1)x_{nn}&=S_{nn}-2a_nu_n-2c_nu_{n-1},\\
\implies x_{nn}&=\dfrac{2h-2}{2h-1}u_n .
\end{align}$$

These values also give $\displaystyle{S_{n+1,n}}$ upon substitution into the equation for $\displaystyle{k=n+1,l=n}$. Reflection fixes the other half of the matrix.

## The Two-Particle Spectrum

Let $\displaystyle{n=\min(k,l)}$ and $\displaystyle{\ell=k-l=0,\pm2,\pm4,\ldots}$ be the radial quantum number and angular momentum of the primary state. Adding the two contributions and using the physical one-particle energy determined in Appendix B, we obtain

$$\begin{align}
E&=2\Delta+2n+|\ell|+r_L+r_R+G g_{n,\ell}+o(G),&
J&=\ell+r_L-r_R,\\
g_{n,\ell}&=
\begin{cases}
\dfrac{2h-2}{2h-1}u_n-\dfrac{2[C+m^2]^2}{(2h-3)(2h-1)(2h+1)},&\ell=0,\\[6pt]
u_n+\dfrac{(n+1)(n+2)(2\Delta+n-1)(2\Delta+n)}{(2h-1)(2h+1)(2h+3)},&|\ell|=2,\\[6pt]
u_n,&|\ell|\geqslant4,
\end{cases}\\
h&=\Delta+n,\qquad C=h(h-1),\qquad m^2=\Delta(\Delta-2),\\
u_n&=-4[\Delta^2+2n(2\Delta+n-1)] .
\end{align}$$

Here $\displaystyle{r_L,r_R=0,1,\ldots}$ count the applications of the two global raising operators. The lowest pair has energy

$$\begin{align}
E_{00}&=2\Delta-\dfrac{2G\Delta^2(8\Delta^2-2\Delta-7)}{4\Delta^2-1}+o(G).
\end{align}$$

This expression is regular at $\displaystyle{\Delta=3/2}$. For example, for a massless scalar with $\displaystyle{\Delta=2}$, the energy of the lowest pair is $\displaystyle{4-56G/5+o(G)}$.

For the first radially excited scalar primary, there are two free states at the same energy and angular momentum in the two-scalar subspace. In the ordered basis $\displaystyle{b_{00}^\dagger b_{11}^\dagger\ket{0},b_{10}^\dagger b_{01}^\dagger\ket{0}}$ the sum is a descendant of the lowest pair and the difference is the new primary. At $\displaystyle{\Delta=2}$ the correction is

$$\begin{align}
\dfrac G2
\begin{pmatrix}
g_{0,0}+g_{1,0}&g_{0,0}-g_{1,0}\\
g_{0,0}-g_{1,0}&g_{0,0}+g_{1,0}
\end{pmatrix}
&=G\begin{pmatrix}-176/7&488/35\\488/35&-176/7\end{pmatrix}.
\end{align}$$

The two energies are $\displaystyle{6-56G/5+o(G)}$ and $\displaystyle{6-1368G/35+o(G)}$. In the [many-particle calculation](<Many-particle spectrum.md>) we will need precisely such matrices in the basis of free scalar modes.

## Appendix A. The Interaction in Canonical Variables

We give the Hamiltonian calculation of the same quartic term. This also specifies the canonical variables in which we perform the quantization. We choose a maximal slice, $\displaystyle{\sigma_{ij}\pi^{ij}=0}$, and first hold the spatial coordinates of the boundary fixed. Write

$$\begin{align}
\sigma_{ij}&=e^{2\Psi}\sigma^{(0)}_{ij},&
\pi^{ij}&=\sqrt{\sigma^{(0)}}e^{-2\Psi}t^{ij},&
\chi&=\dfrac{\pi_\phi}{\sqrt{\sigma^{(0)}}},\\
y&=\sqrt{1+r^2},& z&=\dfrac r{1+y},&
\rho&=\dfrac12\left(\chi^2+D_i\phi D^i\phi+m_0^2\phi^2\right).
\end{align}$$

Spatial indices and $\displaystyle{D_i}$ refer to the background spatial metric. The bulk term $\displaystyle{\pi^{ij}\delta\sigma_{ij}}$ vanishes on this slice. Restoring the boundary spatial coordinate adds its conjugate momentum to the symplectic potential. Indeed, varying the pullback by a spatial vector field $\displaystyle{\xi^i}$, we obtain

$$\begin{align}
\int_\Sigma\mathrm{d}^2x\,(\pi^{ij}\mathcal L_\xi\sigma_{ij}+\pi_\phi\mathcal L_\xi\phi)
&=2\lim_{R\to\infty}\int_{r=R}\mathrm{d}\varphi\,\pi^r{}_i\xi^i .
\end{align}$$

The volume terms cancel by the momentum constraint. We keep the boundary canonical pair. On the section of zero independent boundary momentum we require the Fourier coefficients of $\displaystyle{\pi^r{}_\varphi}$ with $\displaystyle{|j|\geqslant2}$ to vanish at infinity. This fixes the regular homogeneous solution of the momentum constraint in each of these harmonics.

The Hamiltonian and momentum constraints on this section are

$$\begin{align}
0={}&\kappa^2e^{-2\Psi}t^{ij}t_{ij}
+\dfrac2{\kappa^2}(1+D^2\Psi-e^{2\Psi})
+\dfrac12(e^{-2\Psi}\chi^2+D_i\phi D^i\phi+m_0^2 e^{2\Psi}\phi^2),\\
D_j t^j{}_i&=\dfrac12\chi\partial_i\phi .
\end{align}$$

Substituting $\displaystyle{\Psi=\kappa^2u+\kappa^4v+\cdots}$, we have

$$\begin{align}
(-D^2+2)u&=\dfrac12\rho,&
2(-D^2+2)v&=t^{ij}t_{ij}-u\chi^2+m_0^2u\phi^2-4u^2 .
\end{align}$$

We require regularity and $\displaystyle{u,v=\mathcal O(r^{-2})}$. Multiplying by $\displaystyle{y}$ and integrating by parts, the bulk term with $\displaystyle{(-D^2+2)y}$ vanishes. The surface term reproduces the expansion of the vacuum-subtracted charge,

$$\begin{align}
H\big|_{\mathrm{section}}&=\dfrac2{\kappa^2}\lim_{R\to\infty}\int_{r=R}\mathrm{d}\varphi
\left[ry(e^\Psi-1)-rf\partial_r\Psi\right]
=H_\phi+\kappa^2 H_4^{\mathrm{con}}+\cdots,\\
H_\phi&=\int_\Sigma\mathrm{d}^2x\sqrt{\sigma^{(0)}}\,y\rho,\\
H_4^{\mathrm{con}}&=\int_\Sigma\mathrm{d}^2x\sqrt{\sigma^{(0)}}\,y
(t^{ij}t_{ij}-u\chi^2+m_0^2u\phi^2-4u^2).
\end{align}$$

There is a further contribution from the excitation of the boundary oscillators. The regular solution of $\displaystyle{(-D^2+2)(p_m e^{ism\varphi})=0}$ with $\displaystyle{p_m/y\to1}$ is $\displaystyle{p_m=z^m(y+m)}$. For a boundary oscillator of frequency $\displaystyle{m}$ put

$$\begin{align}
D_{ms}&=\dfrac1{\sqrt{8\pi m(m^2-1)}}\int_\Sigma\mathrm{d}^2x\sqrt{\sigma^{(0)}}\,
p_m e^{-ism\varphi}:\rho: .
\end{align}$$

The variation of the boundary energy under the spatial displacement gives $\displaystyle{mD_{ms}}$. For the cross term between the free gravitational momentum and $\displaystyle{t^{ij}}$, integrating by parts and using $\displaystyle{\partial_t\rho=y^{-1}D_i(y^2\chi D^i\phi)}$ gives $\displaystyle{-i\partial_t D_{ms}}$ for a creation mode. The angular surface term vanishes by the momentum condition above. Thus, with the [boundary mode phases on the maximal slice](<../supporting material/Unreduced OFPT calculation.md#16.4 The Cubic in This Canonical Chart>),

$$\begin{align}
V_{g\phi^2}&=\sum_{m,s}(a^\dagger_{ms}F_{ms}+F^\dagger_{ms}a_{ms}),&
F_{ms}&=mD_{ms}+[H_\phi,D_{ms}] .
\end{align}$$

For two scalar states $\displaystyle{\ket A,\ket B}$ of energy $\displaystyle{E}$, let $\displaystyle{\ket{\beta}}$ be a scalar intermediate state of energy $\displaystyle{\epsilon_\beta}$. We find

$$\begin{align}
\bra{\beta}F_{ms}\ket B&=(m+\epsilon_\beta-E)\bra{\beta}D_{ms}\ket B,\\
\sum_{\epsilon_\beta+m\ne E}
\dfrac{\braket{A|F^\dagger_{ms}|\beta}\braket{\beta|F_{ms}|B}}{E-\epsilon_\beta-m}
&=-\dfrac12\bra A(D^\dagger_{ms}F_{ms}+F^\dagger_{ms}D_{ms})\ket B .
\end{align}$$

After cancellation of the denominator, the omitted terms have zero coefficient. Using $\displaystyle{D_{m,-}=D_{m,+}^\dagger}$ and writing $\displaystyle{D_m=D_{m,+}}$, the sum over the two signs gives

$$\begin{align}
-m\{D_m^\dagger,D_m\}
-\dfrac12\left([D_m^\dagger,[H_\phi,D_m]]+[D_m,[H_\phi,D_m^\dagger]]\right).
\end{align}$$

The double commutators are at most quadratic. The quartic part is therefore obtained by adding $\displaystyle{-\sum_{m\geqslant2}m\{D_m^\dagger,D_m\}}$ to $\displaystyle{H_4^{\mathrm{con}}}$.

One can also see this directly in the classical solution. Along the free scalar history $\displaystyle{F_{ms}=mD_{ms}-i\partial_tD_{ms}}$, so that a particular solution of $\displaystyle{i\partial_t a_{ms}=m a_{ms}+\kappa F_{ms}}$ is $\displaystyle{a_{ms}=-\kappa D_{ms}}$. The two signs give opposite contributions to $\displaystyle{i\delta a^*_{ms}\wedge\delta a_{ms}}$. Substitution in the free oscillator energy and the cubic vertex gives $\displaystyle{-2\kappa^2m|D_m|^2}$ for the two signs together. The remaining metric variables obey the constraints just used, with the lapse and shift fixed by preservation of the slicing and the boundary time. This gives a representative of the same sourced solution used in the action calculation. A change of canonical variables at this order adds a free time derivative whose average vanishes for bounded mode polynomials. A [direct integration of the canonical matrix elements](<../supporting material/Direct K4 two-particle energy shifts.md>) gives the initial row used in the text independently.

## Appendix B. The One-Particle Energy

We use the canonical phase space measure and the midpoint prescription, which gives Weyl ordering. We subtract the vacuum energy at the same regulator. In particular the one-particle correction includes the difference between the second-order sums starting from one particle and from the vacuum.

For $\displaystyle{I=(p,q)}$ write $\displaystyle{u_I=e^{-i\omega_I t+ij_I\varphi}R_I(y)/\sqrt{2\pi}}$, with $\displaystyle{j_I=p-q}$. The contraction of the two gravitational oscillators in the quartic vertex and the double commutators in Appendix A have to be added. Using the [separate mode sums](<../Direct ofpt calculation.md#Appendix B One Body Contact Cancellation and Common Regulators>), their sum in units of $\displaystyle{G}$ is

$$\begin{align}
3\int_1^\infty\mathrm{d}y\left[(y-1)^2(2y+1)(R_I')^2
+\left(m_0^2(2y-1)-\dfrac{\omega_I^2}{y^2}
+\dfrac{j_I^2}{(y+1)^2}\right)R_I^2\right]&=0 .
\end{align}$$

To obtain the last equality, multiply the radial equation

$$\begin{align}
-\partial_y[y(y^2-1)R_I']+
\left(m_0^2 y+\dfrac{j_I^2 y}{y^2-1}-\dfrac{\omega_I^2}y\right)R_I&=0
\end{align}$$

by $\displaystyle{-2(y-1)R_I'}$ and integrate by parts. The endpoint term vanishes by regularity at $\displaystyle{y=1}$ and is $\displaystyle{\mathcal O(y^{2-2\Delta_0})}$ at infinity.

Let $\displaystyle{\delta H_{22}}$ be the normal-ordered connected part of the interaction with two creation and two annihilation operators, including $\displaystyle{G}$. Wick contraction of one pair in the corresponding Weyl ordered expression gives the remaining scalar contribution, with the external regulator weight temporarily omitted,

$$\begin{align}
T_I(\tau)&=\dfrac1{2G}\sum_J e^{-\tau\omega_J}
\bra{0} b_J b_I\,\delta H_{22}\, b_I^\dagger b_J^\dagger\ket{0} .
\end{align}$$

The summand contains an extra factor of two when $\displaystyle{I=J}$ compared with a normalized pair. We multiply each scalar oscillator by $\displaystyle{e^{-\tau\omega_I/2}}$, $\displaystyle{\tau>0}$, both in the interaction and in the counterterms.

Contraction of the two fields in the same source gives the vacuum stress $\displaystyle{T_\tau^{\mu\nu}}$. To keep the background fixed we include the linear metric counterterm

$$\begin{align}
S_{\mathrm{ct}}^{\mathrm{vac}}&=-\dfrac12\int_M\mathrm{d}^3x\sqrt{-g^{(0)}}\,
T_\tau^{\mu\nu}(g_{\mu\nu}-g^{(0)}_{\mu\nu}).
\end{align}$$

This cancels the source before solving the constraint, including its lapse and spatial variations. We remove the radial cutoff at fixed $\displaystyle{\tau}$. For the remaining contractions denote the contribution by $\displaystyle{s_I(\tau)}$. For instance the [sum over internal scalar modes for the lowest state](<../Direct ofpt calculation.md#Evaluated Ground Exchange>) gives, with $\displaystyle{x=e^{-\tau}}$,

$$\begin{align}
s_{00}(\tau)&=\dfrac{\Delta_0^2 x^{\Delta_0}}{4\Delta_0^2-1}
\left[-2(4\Delta_0^2-5)+8x-4(2\Delta_0-3)\dfrac{x^2}{1-x}\right]\\
&=-\dfrac{4\Delta_0^2(2\Delta_0-3)}{(4\Delta_0^2-1)\tau}+\mathcal O(\tau).
\end{align}$$

The absence of a constant term has to be checked also for the excited states. We use the [arbitrary-mode sum and its small-time expansion](<../Direct ofpt calculation.md#Appendix D Scalar Trace and Local Subtraction>). In that calculation the two internal levels are first weighted separately by $\displaystyle{e^{-t_L(\Delta_0/2+P)-t_R(\Delta_0/2+Q)}}$. Acting on the ground-state sum with the two Casimirs gives the sum for $\displaystyle{p,q}$. In each variable the differential operator is

$$\begin{align}
\mathscr D_t&=2(\cosh t-1)\left[\partial_t^2+\dfrac{\Delta_0}{2}\left(1-\dfrac{\Delta_0}{2}\right)\right]+2\sinh t\,\partial_t,\\
\Pi_p(\mathscr D_t)&=\sum_{a=0}^p\dfrac{\binom pa}{a!(\Delta_0)_a}
\prod_{b=0}^{a-1}[\mathscr D_t-b(b+1)] .
\end{align}$$

One applies $\displaystyle{\Pi_p(\mathscr D_{t_L})\Pi_q(\mathscr D_{t_R})}$ before setting $\displaystyle{t_L=t_R=\tau}$. These operators preserve degree parity in the joint expansion, whose singular part has degree minus one and whose constant term vanishes. The result for fixed external labels is

$$\begin{align}
s_I(\tau)&=-\dfrac{C_I}{\tau}+o(1),&
C_I&=\int_1^\infty\mathrm{d}y\left(4m_0^2+2+\dfrac2{y^2}\right)R_I^2 .
\end{align}$$

This pole is canceled by a single local kinetic term. Its coefficient depends on the background lapse because the regulator uses the boundary time. At fixed scalar momentum the Legendre transform gives

$$\begin{align}
S_{\mathrm{ct}}^{\mathrm{kin}}&=-\dfrac12\int_M\mathrm{d}^3x\sqrt{-g}\, Z_\tau g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi,
&Z_\tau&=-\dfrac{4G}{\tau y},\\
H_{\mathrm{ct}}^{\mathrm{kin}}&=\dfrac{2G}{\tau}\int_\Sigma\mathrm{d}^2x\sqrt{\sigma^{(0)}}\,
(\chi^2-D_i\phi D^i\phi).
\end{align}$$

Using the radial equation, the vacuum-subtracted matrix element of the last line is $\displaystyle{GC_I/\tau}$ before weighting the external legs. Hence the sum is $\displaystyle{G e^{-\tau\omega_I}(s_I+C_I/\tau)\to0}$. Applying the weight to only one term would change the finite part.

Finally, a finite mass insertion $\displaystyle{G\delta m^2}$ gives

$$\begin{align}
\delta E_I&=G\delta m^2\int_1^\infty y\,\mathrm{d}y\,R_I^2
=\dfrac{G\delta m^2}{2(\Delta_0-1)},\\
\Delta&=\Delta_0+\dfrac{G\delta m^2}{2(\Delta_0-1)}+o(G),&
E_{pq}^{(1)}&=\Delta+p+q+o(G).
\end{align}$$

The integral follows also by differentiating the free radial equation with respect to $\displaystyle{m_0^2}$ at fixed $\displaystyle{p,q}$ and using the symplectic normalization. Thus fixing the lowest gap removes the same correction from every scalar particle. This conclusion uses the ordering and subtractions specified here.
