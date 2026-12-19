# Applying Noether's Theorem to Asymptotically AdS Einstein Gravity with a Free Slow-Falloff Scalar for Asymptotic Symmetries

## Authors, E-Mails and Affiliation

Zhe Feng, Zi-en Gao, Weizhen Jia, Jin-dong Pan, Jie-qiang Wu

fengzhe@itp.ac.cn, gaozien@itp.ac.cn, weizhenjia@cuhk.edu.cn, panjindong@itp.ac.cn, jieqiangwu@itp.ac.cn

Institute of Theoretical Physics, Chinese Academy of Sciences, Beijing 100190, China School of Physical Sciences, University of Chinese Academy of Sciences, Beijing 100049, China Department of Physical Sciences, The Chinese University of Hong Kong, Shatin, New Territories, Hong Kong, China

## Abstract

Recently, a formalism for applying Noether's theorem to systems with asymptotic boundaries was developed. In this paper, we apply Noether's theorem to the asymptotic symmetries of Einstein gravity minimally coupled to a free scalar field with slow-falloff boundary conditions in asymptotically global $\displaystyle{\mathrm{AdS}_{d+1}}$ spacetimes. Starting from a finite off-shell action, we derive the corresponding Noether charges and their Poisson brackets. We also discuss the role of the bulk equations of motion in defining the set of configurations.

## Introduction

Recently, a formalism for applying Noether's theorem to systems with asymptotic boundaries was developed (cite). The formalism has been applied to pure $\displaystyle{\mathrm{AdS}_{3}}$ gravity (cite), $\displaystyle{\mathrm{AdS}_{3}}$ topologically massive gravity (cite), and the free scalar field in global AdS spacetime with slow-falloff asymptotic boundary conditions (cite).

Given this progress, it is interesting to explore to what extent we can apply Noether's theorem to systems with asymptotic boundaries. In particular, we would like to study systems in which the interactions between different fields affect their asymptotic behaviors. A natural example of such systems is Einstein gravity minimally coupled to a scalar field with slow-falloff asymptotic boundary conditions. For sufficiently slow falloff, the backreaction of the scalar field needs to be taken into account already when specifying the asymptotic boundary conditions of the metric.

In this paper, we start from defining the system in Lagrangian formalism, imposing appropriate asymptotic boundary conditions and boundary terms such that the action is finite off-shell. We then show that the asymptotic symmetries are indeed symmetries in the sense of Noether's theorem, compute the associated Noether charges, and compute the Poisson brackets between these Noether charges.

## Setup

### Geometry and Notations

We consider a $\displaystyle{(d+1)}$-dimensional spacetime with the topology of global $\displaystyle{\mathrm{AdS}_{d+1}}$ spacetime, equipped with a dynamical Lorentzian metric $\displaystyle{g_{\mu \nu}}$ of signature $\displaystyle{(-,+,\dots,+)}$. We denote the associated covariant derivative by $\displaystyle{\nabla _{\mu}}$. Near the asymptotic boundary, we introduce a coordinate system $\displaystyle{(r,x^{a})}$, where $\displaystyle{r}$ is the radial coordinate with the asymptotic boundary located at $\displaystyle{r\to \infty}$, and $\displaystyle{x^{a}}$ are the boundary coordinates.

We foliate the spacetime by spacelike Cauchy surfaces $\displaystyle{\Sigma}$, labeled by a configuration-independent time function $\displaystyle{t}$. Near the asymptotic boundary, we require $\displaystyle{t}$ to be independent of $\displaystyle{r}$.

We define $\displaystyle{M}$ as the spacetime region sandwiched between an initial Cauchy surface $\displaystyle{\Sigma _{i}}$ and a final Cauchy surface $\displaystyle{\Sigma _{f}}$, and denote the part of its boundary at infinity by $\displaystyle{\Gamma}$. We introduce a cutoff surface at $\displaystyle{r=r_{\infty}}$, and define the following submanifolds:

$$\begin{align}
M_{r_{\infty}} & =M\cap\left\{r\leqslant r_{\infty}\right\}, \\
\Gamma _{r_{\infty}} & =M\cap\left\{r=r_{\infty}\right\}, \\
\Sigma _{f/i,r_{\infty}} & =\Sigma _{f/i}\cap\left\{r\leqslant r_{\infty}\right\}, \\
\partial \Sigma _{f/i,r_{\infty}} & =\Sigma _{f/i}\cap \left\{r=r_{\infty}\right\}. \tag{2.1}\label{eq:cutoff}
\end{align}$$

The orientations of these submanifolds are chosen such that

$$\begin{align}
\partial M_{r_{\infty}} & =\Gamma _{r_{\infty}}+\Sigma _{f,r_{\infty}}-\Sigma _{i,r_{\infty}}, \\
\partial \Gamma _{r_{\infty}} & =\partial \Sigma _{i,r_{\infty}}-\partial \Sigma _{f,r_{\infty}}. \tag{2.2}\label{eq:orientation}
\end{align}$$

We now introduce some geometric quantities associated with these submanifolds. On a constant-$\displaystyle{r}$ surface, we denote the outward-pointing unit normal vector by $\displaystyle{n^{\mu}}$, the induced metric by $\displaystyle{\gamma _{\mu \nu}}$, and the extrinsic curvature by $\displaystyle{K^{\Gamma}_{\mu \nu}}$, with

$$\begin{align}
n_{\mu} & =\dfrac{\partial _{\mu}r}{\sqrt{ g^{\rho \sigma}\partial _{\rho}r\partial _{\sigma}r }}, \\
\gamma _{\mu \nu} & =g_{\mu \nu}-n_{\mu}n_{\nu}, \\
K^{\Gamma}_{\mu \nu} & =\gamma _{\mu}^{~\rho}\gamma _{\nu}^{\sigma}\nabla _{\rho}n_{\sigma}. \tag{2.3}\label{eq:radial-normal}
\end{align}$$

We denote the covariant derivative and the Ricci scalar associated with $\displaystyle{\gamma _{\mu \nu}}$ by $\displaystyle{D}$ and $\displaystyle{R^{\Gamma}}$, respectively. Similarly, on a Cauchy surface $\displaystyle{\Sigma}$, we denote the future-pointing unit normal vector by $\displaystyle{\tau ^{\mu}}$, the induced metric by $\displaystyle{\sigma _{\mu \nu}}$, and the extrinsic curvature by $\displaystyle{K^{\Sigma}_{\mu \nu}}$, with

$$\begin{align}
\tau _{\mu} & =-\dfrac{\partial _{\mu}t}{\sqrt{ -g^{\rho \sigma}\partial _{\rho}t\partial _{\sigma}t }}, \\
\sigma _{\mu \nu} & =g_{\mu \nu}+\tau _{\mu}\tau _{\nu}, \\
K^{\Sigma}_{\mu \nu} & =\sigma _{\mu}^{~\rho}\sigma _{\nu}^{~\sigma}\nabla _{\rho}\tau _{\sigma}. \tag{2.4}\label{eq:cauchy-normal}
\end{align}$$

We denote the covariant derivative and the Ricci scalar associated with $\displaystyle{\sigma _{\mu \nu}}$ by $\displaystyle{\mathscr{D}}$ and $\displaystyle{R^{\Sigma}}$, respectively. On the intersection $\displaystyle{\partial \Sigma _{r_{\infty}}}$ of a Cauchy surface and the cutoff surface, we introduce the hyperbolic angle $\displaystyle{\eta}$ through

$$\begin{align}
\sinh \eta & =n_{\mu}\tau ^{\mu}. \tag{2.5}\label{eq:angle}
\end{align}$$

We denote the future-pointing unit normal vector within the cutoff surface $\displaystyle{\Gamma _{r_{\infty}}}$ and the outward-pointing unit normal vector within the Cauchy surface $\displaystyle{\Sigma}$ by $\displaystyle{\tau ^{(1)\mu}}$ and $\displaystyle{n^{(1)\mu}}$, respectively. They are related to $\displaystyle{n^{\mu}}$ and $\displaystyle{\tau ^{\mu}}$ through

$$\begin{align}
\tau ^{(1)\mu} & =\dfrac{\tau ^{\mu}-\sinh \eta n^{\mu}}{\cosh \eta}, \\
n^{(1)\mu} & =\dfrac{n^{\mu}+\sinh \eta \tau ^{\mu}}{\cosh \eta}. \tag{2.6}\label{eq:joint-normals}
\end{align}$$

We denote the induced metric on $\displaystyle{\partial \Sigma _{r_{\infty}}}$ by $\displaystyle{h_{\mu \nu}}$, and the extrinsic curvature of $\displaystyle{\partial \Sigma _{r_{\infty}}}$ within the cutoff surface $\displaystyle{\Gamma _{r_{\infty}}}$ by $\displaystyle{K^{H}_{\mu \nu}}$, with

$$\begin{align}
h_{\mu \nu} & =\gamma _{\mu \nu}+\tau ^{(1)}_{\mu}\tau ^{(1)}_{\nu} \\
 & =\sigma _{\mu \nu}-n^{(1)}_{\mu}n^{(1)}_{\nu}, \\
K^{H}_{\mu \nu} & =h_{\mu}^{~\rho}h_{\nu}^{~\sigma}\nabla _{\rho}\tau ^{(1)}_{\sigma}. \tag{2.7}\label{eq:joint-metric}
\end{align}$$

We denote the traces of the extrinsic curvatures by $\displaystyle{K^{\Gamma}}$, $\displaystyle{K^{\Sigma}}$ and $\displaystyle{K^{H}}$, respectively.

Finally, we introduce the asymptotic notations $\displaystyle{o(r^{\lambda})}$ and $\displaystyle{\mathcal{O}(r^{\lambda})}$. Following our conventions in the previous work (cite), for $\displaystyle{f=o(r^{\lambda})}$, we require that, for any choice of nonnegative integers $\displaystyle{m}$ and $\displaystyle{p}$, there exists a positive number $\displaystyle{\epsilon}$ such that

$$\begin{align}
\lim_{ r \to \infty } r^{-\lambda+m+\epsilon}\partial _{a_{1}}\dots\partial _{a_{p}}\partial _{r}^{m}f=0. \tag{2.8}\label{eq:little-o}
\end{align}$$

For $\displaystyle{f=\mathcal{O}(r^{\lambda})}$, we understand it as

$$\begin{align}
f=r^{\lambda}f^{(\lambda)}(x^{a})+o(r^{\lambda}), \tag{2.9}\label{eq:big-o}
\end{align}$$

where $\displaystyle{f^{(\lambda)}}$ only depends on the boundary coordinates。

### The Model

In the main text, we restrict ourselves to the case $\displaystyle{d=2}$. We consider Einstein gravity minimally coupled to a free scalar field with slow-falloff asymptotic boundary conditions. Throughout the following discussion, we set the AdS radius to one and parameterize the squared mass of the scalar field as

$$\begin{align}
m^{2} & =\Delta(\Delta-2), \tag{2.10}\label{eq:mass}
\end{align}$$

with

$$\begin{align}
\dfrac{1}{2}<\Delta<1. \tag{2.11}\label{eq:mass-range}
\end{align}$$

We first specify the set of configurations, denoted by $\displaystyle{\mathcal{C}}$. Specifically, $\displaystyle{\mathcal{C}}$ consists of all smooth configurations $\displaystyle{(g_{\mu \nu},\phi)}$ satisfying the following asymptotic boundary conditions

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+o(r^{-3}), \\
g_{ra} & =o(r^{-1/2}), \\
g_{ab} & =r^{2}g^{(0)}_{ab}+o(r), \\
\phi & =r^{-\Delta}\psi+o(r^{-1}). \tag{2.12}\label{eq:falloffs}
\end{align}$$

Here, $\displaystyle{g^{(0)}_{ab}}$ and $\displaystyle{\psi}$ only depend on the boundary coordinates $\displaystyle{x^{a}}$. We view $\displaystyle{g^{(0)}_{ab}}$ as the metric of the asymptotic boundary and fix it in the set of configurations, while we allow $\displaystyle{\psi}$ to vary freely. We require that the constant-$\displaystyle{t}$ surfaces on the asymptotic boundary be spacelike with respect to $\displaystyle{g^{(0)}_{ab}}$. We denote the covariant derivative and the Ricci scalar associated with $\displaystyle{g^{(0)}_{ab}}$ by $\displaystyle{D^{(0)}}$ and $\displaystyle{R^{(0)}}$, respectively.

We now specify the action. Following the prescription of the holographic renormalization, we define the action as

$$\begin{align}
S & =\lim_{ r_{\infty} \to \infty } S_{r_{\infty}}, \tag{2.13}\label{eq:action-limit}
\end{align}$$

where the regulated action $\displaystyle{S_{r_{\infty}}}$ is given by

$$\begin{align}
S_{r_{\infty}} & =\dfrac{1}{16\pi G}\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)+\dfrac{1}{8\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }(K^{\Gamma}-1) \\
 & -\dfrac{1}{8\pi G}\int _{\Sigma _{f,r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\Sigma _{i,r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,r_{\infty}}}\mathrm{d}x\sqrt{ h }\eta-\dfrac{1}{8\pi G}\int _{\partial \Sigma _{i,r_{\infty}}}\mathrm{d}x\sqrt{ h }\eta \\
 & +\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }\left(-\dfrac{1}{2}\nabla _{\mu}\phi \nabla ^{\mu}\phi-\dfrac{1}{2}\Delta(\Delta-2)\phi ^{2}\right)-\dfrac{\Delta}{2}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }\phi ^{2}.
\tag{2.14}\label{eq:action}
\end{align}$$

As we show in Appendix B, the limit defining the action exists for any smooth configuration satisfying the above asymptotic boundary conditions. Therefore, the action is finite off-shell.

### Asymptotic Symmetries

We now introduce the asymptotic symmetries of our model. Specifically, we consider infinitesimal diffeomorphisms generated by configuration-independent vector fields $\displaystyle{\xi ^{\mu}}$, which preserve the asymptotic boundary conditions specified above. We represent the transformation generated by $\displaystyle{\xi ^{\mu}}$ by a vector field $\displaystyle{X_{\xi}}$ on the set of configurations $\displaystyle{\mathcal{C}}$ as

$$\begin{align}
X_{\xi} & =\int \mathrm{d}^{3}x\left(\mathcal{L}_{\xi}g_{\mu \nu} \dfrac{\delta}{\delta g_{\mu \nu}}+\mathcal{L}_{\xi}\phi \dfrac{\delta}{\delta \phi}\right). \tag{2.15}\label{eq:symmetry-vector}
\end{align}$$

Under which the dynamical fields transform as

$$\begin{align}
X_{\xi}\cdot \delta g_{\mu \nu} & =\mathcal{L}_{\xi}g_{\mu \nu}, \\
X_{\xi}\cdot \delta \phi & =\mathcal{L}_{\xi}\phi. \tag{2.16}\label{eq:lie-fields}
\end{align}$$

We take $\displaystyle{\xi ^{\mu}}$ to have the following asymptotic behavior:

$$\begin{align}
\xi ^{r} & =-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}+o(r^{0}), \\
\xi ^{a} & =\xi ^{(0)a}+o(r^{-3/2}). \tag{2.17}\label{eq:generators}
\end{align}$$

Where $\displaystyle{\xi ^{(0)a}}$ only depends on the boundary coordinates and satisfies the conformal Killing equation

$$\begin{align}
D^{(0)}_{a}\xi ^{(0)}_{b}+D^{(0)}_{b}\xi ^{(0)}_{a} & =g^{(0)}_{ab}D^{(0)}_{c}\xi ^{(0)c}. \tag{2.18}\label{eq:cke}
\end{align}$$

Under such a transformation, the asymptotic boundary condition of the scalar field is also preserved, with

$$\begin{align}
X_{\xi}\cdot \delta \psi & =\xi ^{(0)a}D^{(0)}_{a}\psi+\dfrac{\Delta}{2}\psi D^{(0)}_{a}\xi ^{(0)a}. \tag{2.19}\label{eq:slow-weight}
\end{align}$$

## Analysis via Covariant Phase Space

Taking a variation of the regulated action, we obtain

$$\begin{align}
\delta S_{r_{\infty}} & =\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }(E_{g}^{\mu \nu}\delta g_{\mu \nu}+E_{\phi}\delta \phi) \\
 & +\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( \dfrac{1}{2}\mathcal{T}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi \right)+\theta|_{\Sigma _{f,r_{\infty}}}-\theta|_{\Sigma _{i,r_{\infty}}}, \tag{3.1}\label{eq:variation}
\end{align}$$

with

$$\begin{align}
E_{g}^{\mu \nu} & =-\dfrac{1}{16\pi G}\left( R^{\mu \nu}-\dfrac{1}{2}g^{\mu \nu}R-g^{\mu \nu}-8\pi GT^{\mu \nu} \right), \\
T_{\mu \nu} & =\nabla _{\mu}\phi \nabla _{\nu}\phi-\dfrac{1}{2}g_{\mu \nu}(\nabla _{\rho}\phi \nabla ^{\rho}\phi+\Delta(\Delta-2)\phi ^{2}), \\
E_{\phi} & =\nabla ^{2}\phi-\Delta(\Delta-2)\phi, \\
\mathcal{T}^{ab} & =\dfrac{1}{8\pi G}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab}-\gamma ^{ab})-\dfrac{\Delta}{2}\gamma ^{ab}\phi ^{2}, \\
F_{\phi} & =-n^{\mu}\nabla _{\mu}\phi-\Delta \phi, \\
\theta|_{\Sigma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta \sigma _{ij} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\eta \delta \sqrt{ h }+\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi \delta \phi.
\tag{3.2}\label{eq:coefficients}
\end{align}$$

Here we have used $\eqref{eq:radial-trace-variation}$ and $\eqref{eq:slice-trace-variation}$ and integrated the two tangential divergences by parts. At the final joint, by $\eqref{eq:angle-variation}$,

$$\begin{align}
&\sqrt{ h }(\tau ^{(1)\mu}n^{\nu}+n^{(1)\mu}\tau ^{\nu})\delta g_{\mu\nu}+2\delta(\sqrt{ h }\eta)=2\eta\delta\sqrt{ h },
\end{align}$$

with the opposite sign at the initial joint. As shown in Appendix B, the limit

$$\begin{align}
\lim_{ r_{\infty} \to \infty } \left[\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }(E_{g}^{\mu \nu}\delta g_{\mu \nu}+E_{\phi}\delta \phi)+\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( \dfrac{1}{2}\mathcal{T}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi \right)\right], \tag{3.3}\label{eq:joint-limit}
\end{align}$$

is finite, as is the pre-symplectic potential

$$\begin{align}
\theta|_{\Sigma} & =\lim_{ r_{\infty} \to \infty } \theta|_{\Sigma _{r_{\infty}}}. \tag{3.4}\label{eq:theta-limit}
\end{align}$$

Therefore, the variation of the action

$$\begin{align}
\delta S & =\lim_{ r_{\infty} \to \infty } \delta S_{r_{\infty}}, \tag{3.5}\label{eq:delta-limit}
\end{align}$$

is well-defined. From the bulk terms in the variation of the action, we obtain the bulk equations of motion

$$\begin{align}
R_{\mu \nu}-\dfrac{1}{2}g_{\mu \nu}R-g_{\mu \nu} & =8\pi GT_{\mu \nu}, \\
\nabla ^{2}\phi-\Delta(\Delta-2)\phi & =0. \tag{3.6}\label{eq:eom}
\end{align}$$

To obtain the boundary equation, we evaluate the terms supported on the cutoff surface $\Gamma_{r_\infty}$ in the asymptotic limit. Using $\eqref{eq:boundary-endpoint}$, we have

$$\begin{align}
\dfrac{1}{2}\sqrt{ -\gamma }\mathcal{T}^{ab}\delta\gamma _{ab} & =o(r^{0}). \tag{3.7}\label{eq:stress-decay}
\end{align}$$

Thus, we only need to evaluate the scalar contribution. As discussed in Appendix B.6, for $\frac{1}{2}<\Delta<1$, the on-shell asymptotic behavior of the scalar field is given by

$$\begin{align}
\phi & =r^{-\Delta}\psi+r^{-(2-\Delta)}\chi+o(r^{-(2-\Delta)}). \tag{3.8}\label{eq:scalar-solution}
\end{align}$$

Using the above asymptotic behavior of $\displaystyle{\phi}$ and $\eqref{eq:fast-momentum}$, we obtain

$$\begin{align}
\sqrt{ -\gamma }F_{\phi}\delta \phi & =(2-2\Delta)\sqrt{ -g^{(0)} }\chi \delta \psi+o(r^{0}). \tag{3.9}\label{eq:scalar-flux}
\end{align}$$

Therefore, upon imposing the bulk equations of motion, the contribution to the variation of the action from the asymptotic boundary is given by

$$\begin{align}
\delta S|_{\Gamma} & =(2-2\Delta)\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\chi \delta \psi. \tag{3.10}\label{eq:boundary-variation}
\end{align}$$

Since $\displaystyle{\psi}$ is allowed to vary freely, we obtain the boundary equation

$$\begin{align}
\chi|_{\tilde{\mathcal{P}}} & =0. \tag{3.11}\label{eq:boundary-equation}
\end{align}$$

We define the pre-phase space $\displaystyle{\tilde{\mathcal{P}}}$ as the set of configurations in $\displaystyle{\mathcal{C}}$ satisfying both the bulk equations of motion and the boundary equation. We define the pre-symplectic form as the variation of the pre-symplectic potential pulled back to $\displaystyle{\tilde{\mathcal{P}}}$

$$\begin{align}
\Omega|_{\Sigma,\tilde{\mathcal{P}}} & =\delta \theta|_{\Sigma,\tilde{\mathcal{P}}}. \tag{3.12}\label{eq:omega}
\end{align}$$

Moreover, it is independent of the choice of the Cauchy surface,

$$\begin{align}
\Omega|_{\Sigma _{f},\tilde{\mathcal{P}}}-\Omega|_{\Sigma _{i},\tilde{\mathcal{P}}} & =\delta ^{2}S|_{\tilde{\mathcal{P}}}=0, \tag{3.13}\label{eq:omega-conservation}
\end{align}$$

where we have used $\displaystyle{\delta \chi|_{\tilde{\mathcal{P}}}=0}$. The finiteness of the pre-symplectic form follows from the finiteness of $\displaystyle{\theta|_{\Sigma}}$.

## Noether's Theorem and Noether Charges for Asymptotic Symmetries

### Acting the Asymptotic Symmetries on the Action

Acting with $\displaystyle{X_{\xi}}$ on the regulated action, we obtain

$$\begin{align}
X_{\xi}\cdot \delta S_{r_{\infty}} & =\alpha _{\xi}|_{\Sigma _{f,r_{\infty}}}-\alpha _{\xi}|_{\Sigma _{i,r_{\infty}}}+\beta _{\xi}|_{\Gamma _{r_{\infty}}}, \tag{4.1}\label{eq:symmetry-variation}
\end{align}$$

with

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{r_{\infty}}} & =-\dfrac{1}{16\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\left(R^{\Sigma}+K_{ij}^{\Sigma}K^{\Sigma ij}-(K^{\Sigma})^{2}+2\right) \\
 & +\dfrac{1}{2}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\left(\nabla _{\rho}\phi \nabla ^{\rho}\phi+\Delta(\Delta-2)\phi ^{2}\right) \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\left(\tau ^{(1)\mu}(K^{\Gamma}_{\mu \nu}-K^{\Gamma}\gamma _{\mu \nu}+\gamma _{\mu \nu})\xi ^{\nu}+n^{(1)\mu}(K_{\mu \nu}^{\Sigma}-K^{\Sigma}\sigma _{\mu \nu})\xi ^{\nu}\right) \\
 & +\dfrac{\Delta}{2}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\phi ^{2}\tau ^{(1)}_{\mu}\xi ^{\mu}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\eta X_{\xi}\cdot \delta \sqrt{ h } \\
\beta _{\xi}|_{\Gamma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}[R^{\Gamma}+(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})] \\
 & -\dfrac{1}{2}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}[(n^{\rho}\nabla _{\rho}\phi+\Delta \phi)^{2}+D_{a}\phi D^{a}\phi+\Delta(K^{\Gamma}-2)\phi ^{2}]
\tag{4.2}\label{eq:alpha-beta}
\end{align}$$

Here we have used $\eqref{eq:induced-lie}$, $\eqref{eq:trace-lie}$ and $\eqref{eq:hypersurface-constraints}$. After integration by parts, the two Laplacians in $\eqref{eq:trace-lie}$ give $\displaystyle{\tau ^{(1)a}D_{a}(n_{\mu}\xi ^{\mu})+n^{(1)i}\mathscr{D}_{i}(\tau _{\mu}\xi ^{\mu})}$ at the final joint. By $\eqref{eq:geo-joint-derivatives}$ the terms containing $\displaystyle{\nabla _{\mu}\xi _{\nu}}$ cancel $\displaystyle{X_{\xi}\cdot\delta\eta}$.

As shown in Appendix B, the limit

$$\begin{align}
\alpha _{\xi}|_{\Sigma} & =\lim_{ r_{\infty} \to \infty } \alpha _{\xi}|_{\Sigma _{r_{\infty}}}, \tag{4.3}\label{eq:alpha-limit}
\end{align}$$

is finite, and

$$\begin{align}
\beta _{\xi}|_{\Gamma} & =\lim_{ r_{\infty} \to \infty } \beta _{\xi}|_{\Gamma _{r_{\infty}}} \\
 & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }D^{(0)}_{a}\xi ^{(0)a}R^{(0)} \tag{4.4}\label{eq:anomaly}
\end{align}$$

Therefore, we obtain

$$\begin{align}
X_\xi\cdot\delta S&=\alpha_\xi|_{\Sigma_f}-\alpha_\xi|_{\Sigma_i}+\beta_\xi|_\Gamma. \tag{4.5}\label{eq:noether-symmetry}
\end{align}$$

Since $\beta_\xi|_\Gamma$ is configuration-independent, the asymptotic symmetries are indeed symmetries in the sense of Noether's theorem.

### Computation of the Noether Charges

According to Noether's theorem (cite), Using $\eqref{eq:coefficients}$ and $\eqref{eq:alpha-beta}$, the Noether charge corresponding to the asymptotic symmetries generated by $\displaystyle{\xi}$ is defined as

$$\begin{align}
H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} & =(X_{\xi}\cdot \theta-\alpha _{\xi})|_{\Sigma,\tilde{\mathcal{P}}} \\
 & =\lim_{ r_{\infty} \to \infty } \left(-\dfrac{1}{8\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\sigma _{j\mu}\xi ^{\mu}(\mathscr{D}_{i}K^{\Sigma ij}-\mathscr{D}^{j}K^{\Sigma})\right. \\
 & +\dfrac{1}{16\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}(R^{\Sigma}-K_{ij}^{\Sigma}K^{\Sigma ij}+(K^{\Sigma})^{2}+2) \\
 & +\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau ^{\mu}\xi ^{\nu}T_{\mu \nu} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)\mu}(K^{\Gamma}\gamma _{\mu \nu}-K^{\Gamma}_{\mu \nu}-\gamma _{\mu \nu})\xi ^{\nu} \\
 & \left.\left.-\dfrac{\Delta}{2}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\phi ^{2}\tau ^{(1)}_{\mu}\xi ^{\mu}\right)\right|_{\tilde{\mathcal{P}}} \\
 & =\lim_{ r_{\infty} \to \infty } \left.\left(2\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi _{\nu}E_{g}^{\mu \nu}+\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}\right)\right|_{\tilde{\mathcal{P}}} \\
 & =\lim_{ r_{\infty} \to \infty } \left.\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}\right|_{\tilde{\mathcal{P}}} \tag{4.6}\label{eq:charge}
\end{align}$$

Here we have integrated the $\displaystyle{\mathscr{D}_{i}(\sigma _{j\mu}\xi ^{\mu})}$ term in $\eqref{eq:induced-lie}$ by parts and used $\eqref{eq:hypersurface-constraints}$. The finiteness of the Noether charge follows from the finiteness of $\displaystyle{\theta|_{\Sigma}}$ and $\displaystyle{\alpha _{\xi}|_{\Sigma}}$.

### Time Dependence and Hamiltonian Equation of the Noether Charges

We first compute the difference between the Noether charges evaluated on $\displaystyle{\Sigma _{f}}$ and $\displaystyle{\Sigma _{i}}$. Using the bulk equations of motion, we have

$$\begin{align}
D_{a}\mathcal{T}^{a}_{~b} & =\dfrac{1}{8\pi G}(D_{b}K^{\Gamma}-D_{a}K^{\Gamma a}_{~b})-\Delta\phi D_{b}\phi \\
 & =-(n^{\mu}\nabla _{\mu}\phi+\Delta\phi)D_{b}\phi \\
 & =F_{\phi}D_{b}\phi, \\
16\pi G\mathcal{T}^{a}_{~a} & =2(K^{\Gamma}-2)-16\pi G\Delta\phi^{2} \\
 & =R^{\Gamma}-(K^{\Gamma}-2)^{2}+(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab}) \\
 & +8\pi G\left[(n^{\mu}\nabla _{\mu}\phi)^{2}-\Delta^{2}\phi^{2}-D_{a}\phi D^{a}\phi\right].
\tag{4.7}\label{eq:ward-trace}
\end{align}$$

Upon imposing the boundary equation $\displaystyle{\chi=0}$, we have

$$\begin{align}
F_{\phi} & =o(r^{-(2-\Delta)}), \\
(n^{\mu}\nabla _{\mu}\phi)^{2}-\Delta^{2}\phi^{2} & =-F_{\phi}(n^{\mu}\nabla _{\mu}\phi-\Delta\phi)=o(r^{-2}). \tag{4.8}\label{eq:fast-decay}
\end{align}$$

Therefore, using the asymptotic behaviors of the geometric quantities given in Appendix B, we obtain

$$\begin{align}
D_{a}\mathcal{T}^{a}_{~b}|_{\tilde{\mathcal{P}}} & =o(r^{-2}), \\
\mathcal{T}^{a}_{~a}|_{\tilde{\mathcal{P}}} & =\dfrac{1}{16\pi G}R^{\Gamma}+o(r^{-2}) \\
 & =\dfrac{1}{16\pi G r^{2}}R^{(0)}+o(r^{-2}). \tag{4.9}\label{eq:ward-limit}
\end{align}$$

Using Stokes' theorem and the conformal Killing equation, we obtain

$$\begin{align}
&H_{\xi}|_{\Sigma _{f},\tilde{\mathcal{P}}}-H_{\xi}|_{\Sigma _{i},\tilde{\mathcal{P}}} \\
 & =\lim_{ r_{\infty} \to \infty }\left.\int _{\partial\Sigma _{f,r_{\infty}}-\partial\Sigma _{i,r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}\right|_{\tilde{\mathcal{P}}} \\
 & =-\lim_{ r_{\infty} \to \infty }\left.\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }D_{a}(\mathcal{T}^{a}_{~b}\gamma ^{b}_{~\mu}\xi ^{\mu})\right|_{\tilde{\mathcal{P}}} \\
 & =-\lim_{ r_{\infty} \to \infty }\left.\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left[F_{\phi}\gamma ^{b}_{~\mu}\xi ^{\mu}D_{b}\phi+\dfrac{1}{2}\mathcal{T}^{ab}(D_{a}(\gamma _{b\mu}\xi ^{\mu})+D_{b}(\gamma _{a\mu}\xi ^{\mu}))\right]\right|_{\tilde{\mathcal{P}}} \\
 & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }R^{(0)}D^{(0)}_{a}\xi ^{(0)a} \\
 & =\beta _{\xi}|_{\Gamma}, \tag{4.10}\label{eq:charge-evolution}
\end{align}$$

where we have used

$$\begin{align}
D_{a}(\gamma _{b\mu}\xi ^{\mu})+D_{b}(\gamma _{a\mu}\xi ^{\mu}) & =\gamma _{ab}D^{(0)}_{c}\xi ^{(0)c}+o(r), \\
\mathcal{T}^{ab} & =o(r^{-3}). \tag{4.11}\label{eq:projected-cke}
\end{align}$$

Since $\displaystyle{g^{(0)}_{ab}}$ is fixed, the difference between the two Noether charges is configuration-independent.

We now show that the Noether Charge $\displaystyle{H_{\xi}}$ satisfies the Hamiltonian equation

$$\begin{align}
X_{\xi}\cdot \Omega|_{\Sigma,\tilde{\mathcal{P}}} & =-\delta H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} \tag{4.12}\label{eq:hamiltonian}
\end{align}$$

Substituting $\eqref{eq:slice-trace-variation}$ into $\eqref{eq:coefficients}$ and integrating by parts, we use $\eqref{eq:angle-variation}$ to combine the corner terms. Taking another variation, the exact variations of $\displaystyle{\sqrt{ \sigma }K^{\Sigma}}$ and $\displaystyle{\sqrt{ h }\eta}$ drop out. By $\eqref{eq:normal-densities}$, we obtain

$$\begin{align}
\delta \theta|_{\Sigma _{r_{\infty}}} & =\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x \dfrac{\sqrt{ \sigma }\tau _{\mu}}{\sqrt{ -g }}\left[\delta (\sqrt{ -g }\nabla ^{\mu}\phi)\wedge \delta \phi\right. \\
 & \left.-\dfrac{1}{16\pi G}\delta(\sqrt{ -g }(g^{\mu \rho}\nabla ^{\sigma}\delta g_{\rho \sigma}-g^{\rho \sigma}\nabla ^{\mu}\delta g_{\rho \sigma}))\right] \\
 & +\dfrac{1}{16\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\delta(\sqrt{ h }\tau ^{(1)\mu}n^{\nu})\wedge \delta g_{\mu \nu}.
\tag{4.13}\label{eq:covariant-omega}
\end{align}$$

For the bulk potential density

$$\begin{align}
\theta ^{\mu} & =\sqrt{ -g }\left[\nabla ^{\mu}\phi\,\delta\phi-\dfrac{1}{16\pi G}(g^{\mu\rho}\nabla ^{\sigma}\delta g_{\rho\sigma}-g^{\rho\sigma}\nabla ^{\mu}\delta g_{\rho\sigma})\right],
\end{align}$$

Cartan's formula gives

$$\begin{align}
X_{\xi}\cdot\delta\theta ^{\mu} & =\partial _{\nu}(\xi ^{\nu}\theta ^{\mu}-\xi ^{\mu}\theta ^{\nu})+\xi ^{\mu}\partial _{\nu}\theta ^{\nu}-\delta(X_{\xi}\cdot\theta ^{\mu}) \\
 & =\partial _{\nu}\left[\xi ^{\nu}\theta ^{\mu}-\xi ^{\mu}\theta ^{\nu}-\dfrac{1}{16\pi G}\delta\left(\sqrt{ -g }(\nabla ^{\mu}\xi ^{\nu}-\nabla ^{\nu}\xi ^{\mu})\right)\right] \\
 & \quad-2\delta(\sqrt{ -g }E_{g}^{\mu\nu}\xi _{\nu})+\sqrt{ -g }\xi ^{\mu}(E_{g}^{\rho\sigma}\delta g_{\rho\sigma}+E_{\phi}\delta\phi).
\end{align}$$

Here we have used $\displaystyle{[\nabla _{\nu},\nabla ^{\mu}]\xi ^{\nu}=R^{\mu\nu}\xi _{\nu}}$. The variations of the bulk Lagrangian density in the last two terms of the first line cancel. By $\eqref{eq:normal-densities}$ and $\eqref{eq:geo-joint-derivatives}$, the total variation in the divergence and the corner term in $\eqref{eq:covariant-omega}$ give, omitting a common factor of $\displaystyle{1/(16\pi G)}$,

$$\begin{align}
&X_{\xi}\cdot\left[\delta(\sqrt{ h }\tau ^{(1)\mu}n^{\nu})\wedge\delta g_{\mu\nu}\right]-\delta\left[\sqrt{ h }\tau ^{(1)\mu}n^{\nu}(\nabla _{\mu}\xi _{\nu}-\nabla _{\nu}\xi _{\mu})\right] \\
 & =(X_{\xi}\cdot\delta(\sqrt{ h }\tau ^{(1)\mu}n^{\nu}))\delta g_{\mu\nu}+\sqrt{ h }\tau ^{(1)\mu}n^{\nu}\mathcal{L}_{\xi}\delta g_{\mu\nu} \\
 & \quad-2\delta\left[\sqrt{ h }\tau ^{(1)a}\left(D_{a}(n_{\mu}\xi ^{\mu})-K^{\Gamma}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}\right)\right].
\end{align}$$

We now add the flux of $\displaystyle{\xi ^{\nu}\theta ^{\mu}-\xi ^{\mu}\theta ^{\nu}}$. In $\eqref{eq:normal-derivatives}$ the two $\displaystyle{\partial _{\rho}\delta g_{a\rho}}$ terms cancel, while

$$\begin{align}
\delta g_{\rho\rho}D_{a}\xi ^{\rho}+\xi ^{\rho}D_{a}\delta g_{\rho\rho} & =2D_{a}\delta(n_{\mu}\xi ^{\mu})
\end{align}$$

cancels the variation of $\displaystyle{D_{a}(n_{\mu}\xi ^{\mu})}$ above. By $\eqref{eq:normal-densities}$, $\eqref{eq:projection-variation}$ and $\eqref{eq:radial-trace-variation}$, the terms involving $\displaystyle{n^{\nu}\delta g_{a\nu}}$, including the variation of $\displaystyle{\gamma ^{b}_{~\mu}\xi ^{\mu}}$ above, combine into

$$\begin{align}
\sqrt{ h }\tau ^{(1)}_{a}D_{b}\left[(\gamma ^{b}_{~\mu}\gamma ^{a\rho}-\gamma ^{a}_{~\mu}\gamma ^{b\rho})\xi ^{\mu}n^{\sigma}\delta g_{\rho\sigma}\right],
\end{align}$$

which integrates to zero by $\eqref{eq:closed-cut}$. Restoring the common factor and using $\eqref{eq:coefficients}$, we obtain

$$\begin{align}
X_{\xi}\cdot \delta \theta|_{\Sigma _{r_{\infty}}} & =-2\delta \int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi _{\nu}E_{g}^{\mu \nu}+\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}(E_{g}^{\rho \sigma}\delta g_{\rho \sigma}+E_{\phi}\delta \phi) \\
 & -\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\delta(\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu})+\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T_{ab}}\delta(\gamma ^{b}_{~\mu}\xi ^{\mu}) \\
 & +\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\left(\tau ^{(1)}_{\mu}\xi ^{\mu}\left( \dfrac{1}{2}\mathcal{T}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi \right)+n_{\mu}\xi ^{\mu}\tau ^{(1)a}D_{a}\phi \delta \phi\right) \\
 & +\dfrac{1}{16\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\left[(\delta \gamma _{ab}-\gamma _{ab}\gamma ^{cd}\delta \gamma _{cd})D^{b}(n_{\mu}\xi ^{\mu})-n_{\mu}\xi ^{\mu}(D^{b}\delta \gamma _{ab}-D_{a}(\gamma ^{bc}\delta \gamma _{bc}))\right].
\tag{4.14}\label{eq:contraction}
\end{align}$$

On $\displaystyle{\tilde{\mathcal{P}}}$ the first two integrals vanish. By $\eqref{eq:falloffs}$, $\eqref{eq:generator-projection}$ and $\eqref{eq:projection-variation}$, $\displaystyle{\delta(\gamma ^{a}_{~\mu}\xi ^{\mu})=o(r^{-3/2})}$ and $\displaystyle{D^{a}(n_{\mu}\xi ^{\mu})=\mathcal{O}(r^{-2})}$. Using $\eqref{eq:fast-decay}$ and $\eqref{eq:projected-cke}$, the last three integrals are $\displaystyle{o(r^{-1/2})}$, $\displaystyle{o(r^{0})}$ and $\displaystyle{o(r^{-1})}$, respectively. Removing the regulator, we obtain

$$\begin{align}
X_{\xi}\cdot \Omega|_{\Sigma,\tilde{\mathcal{P}}} & =-\left.\lim_{ r_{\infty} \to \infty } \int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\delta(\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu})\right|_{\tilde{\mathcal{P}}} \\
 & =-\delta H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} \tag{4.15}\label{eq:charge-variation}
\end{align}$$

### Poisson Brackets Between the Noether Charges

We consider two asymptotic symmetries generated by $\displaystyle{\xi _{1}^{\mu}}$ and $\displaystyle{\xi _{2}^{\mu}}$. Using the expression for the Noether charge, we have

$$\begin{align}
\left\{H_{\xi_{1}},H_{\xi_{2}}\right\}|_{\Sigma,\tilde{\mathcal{P}}} & =X_{\xi_{2}}\cdot \delta H_{\xi_{1}}|_{\Sigma,\tilde{\mathcal{P}}} \\
 & =\left.\lim_{ r_{\infty} \to \infty }\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}X_{\xi_{2}}\cdot \delta \mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi_{1}^{\mu}\right|_{\tilde{\mathcal{P}}}. \tag{4.16}\label{eq:bracket}
\end{align}$$

Here $\displaystyle{\delta(\sqrt{ h }\tau ^{(1)a}\gamma ^{b}_{~\mu}\xi _{1}^{\mu})=o(r^{-1})}$ and $\displaystyle{\mathcal{T}_{ab}=o(r)}$. Using $\eqref{eq:eom}$ in three dimensions and $\displaystyle{\dim\Gamma=2}$, we have

$$\begin{align}
R_{\mu\nu} & =(-2+8\pi Gm^{2}\phi ^{2})g_{\mu\nu}+8\pi G\nabla _{\mu}\phi\nabla _{\nu}\phi, & R^{\Gamma}_{ab} & =\dfrac{1}{2}R^{\Gamma}\gamma _{ab}.
\end{align}$$

Substituting into $\eqref{eq:curvature-ricci}$ and using $\eqref{eq:coefficients}$ and $\eqref{eq:induced-lie}$, we obtain

$$\begin{align}
&X_{\xi}\cdot\delta\mathcal{T}_{ab}-\mathcal{L}_{\gamma \cdot \xi}\mathcal{T}_{ab} \\
 & =\dfrac{1}{8\pi G}(D_{a}D_{b}-\gamma _{ab}D_{c}D^{c})(n_{\mu}\xi ^{\mu}) \\
 & \quad+n_{\mu}\xi ^{\mu}\left[(2K^{\Gamma}_{ac}-K^{\Gamma}\gamma _{ac})\mathcal{T}^{c}_{~b}+D_{a}\phi D_{b}\phi\right] \\
 & \quad+n_{\mu}\xi ^{\mu}\gamma _{ab}\left[\dfrac{R^{\Gamma}}{16\pi G}-\mathcal{T}^{c}_{~c}+\Delta\phi F_{\phi}-\dfrac{\Delta}{2}(K^{\Gamma}-2)\phi ^{2}-D_{c}\phi D^{c}\phi\right].
\end{align}$$

The $\displaystyle{2K^{\Gamma}_{ac}\mathcal{T}^{c}_{~b}}$ term comes from varying the metric when lowering the index. Since $\displaystyle{2K^{\Gamma}_{ac}-K^{\Gamma}\gamma _{ac}=o(r)}$ and $\displaystyle{\mathcal{T}^{c}_{~b}=o(r^{-1})}$, the first square bracket is $\displaystyle{o(r^{0})}$. The second is $\displaystyle{o(r^{-2})}$ by $\eqref{eq:fast-decay}$, $\eqref{eq:ward-limit}$ and $\displaystyle{2\Delta>1}$. Thus, by $\eqref{eq:generator-projection}$,

$$\begin{align}
X_{\xi}\cdot \delta\mathcal{T}_{ab} & =\mathcal{L}_{\gamma \cdot \xi}\mathcal{T}_{ab}-\dfrac{1}{16\pi G}(D^{(0)}_{a}D^{(0)}_{b}-g^{(0)}_{ab}D^{(0)}_{c}D^{(0)c})D^{(0)}_{d}\xi ^{(0)d}+o(r^{0}) \tag{4.17}\label{eq:stress-transform}
\end{align}$$

By $\eqref{eq:generator-projection}$, replacing $\displaystyle{\gamma ^{a}_{~\mu}\xi _{i}^{\mu}}$ by $\displaystyle{\xi _{i}^{(0)a}}$ in $\eqref{eq:bracket}$ and $\eqref{eq:stress-transform}$ changes the integral by $\displaystyle{o(r^{0})}$. Using $\eqref{eq:projected-cke}$ and $\eqref{eq:ward-limit}$, we have

$$\begin{align}
\gamma ^{ac}(\mathcal{L}_{\xi _{2}^{(0)}}\mathcal{T}_{cb})\xi _{1}^{(0)b} & =D_{b}\left[(\xi _{2}^{(0)b}\mathcal{T}^{a}_{~c}-\xi _{2}^{(0)a}\mathcal{T}^{b}_{~c})\xi _{1}^{(0)c}\right]+\mathcal{T}^{a}_{~b}[\xi _{1}^{(0)},\xi _{2}^{(0)}]^{b} \\
 & \quad+\xi _{2}^{(0)a}D_{b}(\mathcal{T}^{b}_{~c}\xi _{1}^{(0)c})+o(r^{-2}), \\
D_{b}(\mathcal{T}^{b}_{~c}\xi _{1}^{(0)c}) & =\dfrac{R^{(0)}}{32\pi G r^{2}}D^{(0)}_{b}\xi _{1}^{(0)b}+o(r^{-2}).
\end{align}$$

For any conformal Killing vector $\displaystyle{Y^{a}}$ and scalar $\displaystyle{f}$ on the two-dimensional conformal boundary, suppressing the superscript $\displaystyle{(0)}$, we have

$$\begin{align}
2Y^{b}(D^{a}D_{b}-\delta ^{a}_{b}D_{c}D^{c})f & =D_{b}\left[2(Y^{b}D^{a}f-Y^{a}D^{b}f)-(D^{a}Y^{b}-D^{b}Y^{a})f\right] \\
 & \quad+f(D^{a}D_{b}Y^{b}+RY^{a})-D_{b}Y^{b}D^{a}f.
\end{align}$$

Taking $\displaystyle{Y^{a}=\xi _{1}^{(0)a}}$, $\displaystyle{f=D^{(0)}_{b}\xi _{2}^{(0)b}}$ and using $\displaystyle{r^{-2}\sqrt{ h }\tau ^{(1)}_{a}\to-\sqrt{ -g^{(0)} }\partial _{a}t}$, we obtain

$$\begin{align}
\left\{H_{\xi_{1}},H_{\xi_{2}}\right\}|_{\Sigma,\tilde{\mathcal{P}}} & =H_{[\xi_{1},\xi_{2}]}|_{\Sigma,\tilde{\mathcal{P}}} \\
 & -\dfrac{1}{32\pi G}\int _{\partial \Sigma}\mathrm{d}x\sqrt{ -g^{(0)} }g^{(0)at}\left[D^{(0)}_{b}\xi ^{(0)b}_{1}(D^{(0)}_{a}D^{(0)}_{c}\xi ^{(0)c}_{2}+R^{(0)}\xi ^{(0)}_{2a})\right. \\
 & \left.-D^{(0)}_{b}\xi _{2}^{(0)b}(D^{(0)}_{a}D^{(0)}_{c}\xi ^{(0)c}_{1}+R^{(0)}\xi ^{(0)}_{1a})\right]
\tag{4.18}\label{eq:algebra}
\end{align}$$

where both antisymmetric divergences integrate to zero since

$$\begin{align}
\tau ^{(1)}_{a}D_{b}S^{ab} & =\tau ^{(1)}_{a}D_{b}\left[(h^{a}_{~c}-\tau ^{(1)a}\tau ^{(1)}_{c})(h^{b}_{~d}-\tau ^{(1)b}\tau ^{(1)}_{d})S^{cd}\right] \\
 & =\tau ^{(1)}_{a}D_{b}\left[(h^{a}_{~c}h^{b}_{~d}-h^{a}_{~c}\tau ^{(1)b}\tau ^{(1)}_{d}-h^{b}_{~d}\tau ^{(1)a}\tau ^{(1)}_{c})S^{cd}\right] \\
 & =-K^{H}_{dc}S^{cd}-\tau ^{(1)}_{a}\tau ^{(1)b}D_{b}(h^{a}_{~c}\tau ^{(1)}_{d}S^{cd})+D_{b}(h^{b}_{~d}\tau ^{(1)}_{c}S^{cd}) \\
 & =-h^{b}_{~a}D_{b}(h^{a}_{~c}\tau ^{(1)}_{d}S^{cd}) \tag{4.19}\label{eq:closed-cut}
\end{align}$$

for any smooth antisymmetric tensor $\displaystyle{S^{ab}}$ on $\displaystyle{\Gamma _{r_{\infty}}}$ and the asymptotic boundary.

## Discussion

In this paper, we have derived the Noether charges and their Poisson brackets for Einstein gravity minimally coupled to a free scalar field with slow-falloff boundary conditions in asymptotically global $\displaystyle{\mathrm{AdS}_{3}}$ spacetime.

In our formalism, we would like to define the set of configurations $\displaystyle{\mathcal{C}}$ before deriving the equations of motion by varying the action. For $\displaystyle{1/2<\Delta<1}$, we can proceed in this order. For $\displaystyle{0<\Delta<1/2}$, however, we have not been able to do so. The action in Appendix A is finite off-shell, but to define $\displaystyle{\mathcal{C}}$ we have already used the bulk equations of motion to relate the asymptotic coefficients of the metric and the scalar field. This is the limitation of our present formalism.

## Appendix A. The Case $\displaystyle{0<\Delta<\dfrac{1}{2}}$

### A.1. Asymptotic Behaviors of the Bulk Solutions

We first consider whether the asymptotic boundary conditions in the main text are compatible with the bulk equations of motion for $\displaystyle{0<\Delta<\dfrac{1}{2}}$. We keep the asymptotic boundary condition on $\displaystyle{\phi}$ in $\eqref{eq:falloffs}$ and assume that

$$\begin{align}
g_{rr} & =r^{-2}+o(r^{-2}), \\
g_{ra} & =\mathcal{O}(r^{-1}), \\
g_{ab} & =r^{2}g^{(0)}_{ab}+\mathcal{O}(r^{0}). \tag{A.1}\label{eq:initial-falloffs}
\end{align}$$

From the normal component of the Einstein equation, we obtain

$$\begin{align}
r^{2}g_{rr} & =1-8\pi G\Delta \psi ^{2}r^{-2\Delta}+o(r^{-2\Delta}). \tag{A.2}\label{eq:radial-leading}
\end{align}$$

Since $\displaystyle{2\Delta<1}$, the asymptotic boundary condition $\displaystyle{g_{rr}=r^{-2}+o(r^{-3})}$ would imply $\displaystyle{\psi=0}$ on shell. For the falloffs $\eqref{eq:falloffs}$ of the main text, the same conclusion follows from $\eqref{eq:geometry}$ and the normal component of the Einstein equation:

$$\begin{align}
o(r^{-1}) & =\dfrac{1}{2}\left[(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}-R^{\Gamma}\right]-1 \\
 & =8\pi G T_{\mu\nu}n^{\mu}n^{\nu}=8\pi G\Delta\psi^{2}r^{-2\Delta}+o(r^{-2\Delta}).
\end{align}$$

We now return to $\eqref{eq:initial-falloffs}$. Assuming only that $\displaystyle{\phi=r^{-\Delta}\psi+o(r^{-\Delta})}$ and substituting $\eqref{eq:radial-leading}$ into the scalar equation, we obtain

$$\begin{align}
((r\partial _{r})^{2}+2r\partial _{r}-\Delta(\Delta-2))\phi & =16\pi G\Delta ^{2}(1-\Delta)\psi ^{3}r^{-3\Delta}+o(r^{-3\Delta}). \tag{A.3}\label{eq:cubic-source}
\end{align}$$

Integrating the above equation, we obtain

$$\begin{align}
\phi & =r^{-\Delta}\psi-\dfrac{4\pi G\Delta(1-\Delta)}{1-2\Delta}\psi ^{3}r^{-3\Delta}+o(r^{-3\Delta}). \tag{A.4}\label{eq:cubic-mode}
\end{align}$$

For $\displaystyle{\dfrac{1}{3}<\Delta<\dfrac{1}{2}}$, this correction of order $\displaystyle{r^{-3\Delta}}$ is included in the $\displaystyle{o(r^{-1})}$ remainder in $\eqref{eq:falloffs}$. For $\displaystyle{0<\Delta\leqslant \dfrac{1}{3}}$, the asymptotic boundary condition $\displaystyle{\phi=r^{-\Delta}\psi+o(r^{-1})}$ would again imply $\displaystyle{\psi=0}$. We write $\displaystyle{x=\sqrt{ 8\pi G }\psi r^{-\Delta}}$ for simplicity and denote the coefficient of $\displaystyle{x^{3}}$ in the expansion of $\displaystyle{\sqrt{ 8\pi G }\phi}$ by $\displaystyle{c_{1}}$. Substituting $\eqref{eq:cubic-mode}$ back into the normal component of the Einstein equation, we obtain

$$\begin{align}
r^{2}g_{rr} & =1-\Delta x^{2}+\dfrac{\Delta ^{2}(4-5\Delta)}{2(1-2\Delta)}x^{4}+o(r^{-4\Delta}). \tag{A.5}\label{eq:radial-quartic}
\end{align}$$

Thus for $\displaystyle{0<\Delta\leqslant\dfrac{1}{4}}$, even after including the first correction $\eqref{eq:radial-leading}$, we cannot require $\displaystyle{r^{2}g_{rr}=1-\Delta x^{2}+o(r^{-1})}$ for nonzero $\displaystyle{\psi}$. We denote the coefficient in $\eqref{eq:radial-quartic}$ of $\displaystyle{x^{4}}$ by $\displaystyle{A_{2}}$. Substituting $\eqref{eq:cubic-mode}$ and $\eqref{eq:radial-quartic}$ into the scalar equation, we obtain

$$\begin{align}
((r\partial _{r})^{2}+2r\partial _{r}-\Delta(\Delta-2))(\sqrt{ 8\pi G }\phi-x-c_{1}x^{3}) & =-\dfrac{\Delta ^{3}(10-26\Delta+15\Delta ^{2})}{2(1-2\Delta)}x^{5}+o(r^{-5\Delta}). \tag{A.6}\label{eq:quintic-source}
\end{align}$$

For $\displaystyle{0<\Delta\leqslant\dfrac{1}{5}}$, we must therefore also allow for a term of order $\displaystyle{r^{-5\Delta}}$ in $\displaystyle{\phi}$. Continuing this procedure, we find that each time we determine a term of order $\displaystyle{r^{-(2j-1)\Delta}}$ in $\displaystyle{\phi}$, its product with $\displaystyle{r^{-\Delta}\psi}$ enters the normal component of the Einstein equation at order $\displaystyle{r^{-2j\Delta}}$. The resulting term in $\displaystyle{r^{2}g_{rr}}$ enters the scalar equation at order $\displaystyle{r^{-(2j+1)\Delta}}$. Each nonvanishing term with decay exponent at most one must be accounted for explicitly if we keep the $\displaystyle{o(r^{-1})}$ remainders in $\displaystyle{r^{2}g_{rr}}$ and $\displaystyle{\phi}$, which we require in the main text to ensure the finiteness of the off-shell action.

Thus, for $\displaystyle{0<\Delta< \dfrac{1}{2}}$, the asymptotic boundary conditions in the main text are incompatible with bulk solutions with a nonzero $\displaystyle{\psi}$. Unlike in the main text, we shall make use of the bulk equations of motion in specifying the set of configurations $\displaystyle{\mathcal{C}}$.

We assume henceforth that $\displaystyle{1/\Delta}$ is not an integer. Let $\displaystyle{N}$ be the integer satisfying $\displaystyle{N\Delta<1<(N+1)\Delta}$. We define $\displaystyle{\mathcal{C}}$ to consist of all smooth configurations $\displaystyle{(g_{\mu \nu},\phi)}$ satisfying the asymptotic boundary conditions

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+\sum _{k=1}^{N}A_{k}(8\pi G)^{k}\psi^{2k}r^{-2-2k\Delta}+\mathcal{O}(r^{-4}), \\
g_{ra} & =\mathcal{O}(r^{-1}), \\
g_{ab} & =r^{2}g^{(0)}_{ab}+\mathcal{O}(r^{0}), \\
\phi & =\sum _{j=0}^{N-1}c_{j}(8\pi G)^{j}\psi^{2j+1}r^{-(2j+1)\Delta}+r^{-(2-\Delta)}\chi+o(r^{-(2-\Delta)}), \tag{A.7}\label{eq:slow-falloffs}
\end{align}$$

where $\displaystyle{A_{k}}$ and $\displaystyle{c_{j}}$ are constants determined below. We fix $\displaystyle{g^{(0)}_{ab}}$ and allow $\displaystyle{\psi}$, $\displaystyle{\chi}$ and the remainders to vary freely.

Write

$$\begin{align}
r^{2}g_{rr} & =A(x)+\mathcal{O}(r^{-2}), & A(x) & =1+\sum ^{N}_{k=1}A_{k}x^{2k}, \\
\phi & =\dfrac{C(x)}{\sqrt{ 8\pi G }}+\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}), & C(x) & =x+\sum ^{N-1}_{j=1}c_{j}x^{2j+1}. \tag{A.8}\label{eq:radial-polynomials}
\end{align}$$

For a solution, the normal component of the Einstein equation and the scalar equation give, respectively,

$$\begin{align}
(2-8\pi G\Delta(\Delta-2)\phi ^{2})r^{2}g_{rr} & =2-8\pi G(r\partial _{r}\phi)^{2}+\mathcal{O}(r^{-2}), \\
((r\partial _{r})^{2}+2r\partial _{r}-\Delta(\Delta-2))\phi & =\Delta(\Delta-2)(r^{2}g_{rr}-1)\phi+\dfrac{1}{2}(r\partial _{r}\log(r^{2}g_{rr}))r\partial _{r}\phi+\mathcal{O}(r^{-2-\Delta}). \tag{A.9}\label{eq:radial-equations}
\end{align}$$

Substitute $\eqref{eq:radial-polynomials}$ into the two equations, we obtain

$$\begin{align}
(2-\Delta(\Delta-2)C^{2})A & =2-\Delta ^{2}x^{2}(C')^{2}+\mathcal{O}(x^{2N+2}) \\
\Delta x^{2}C''+(\Delta-2)xC'-(\Delta-2)C & =(\Delta-2)(A-1)C+\dfrac{\Delta x^{2}}{2} \dfrac{A'}{A}C'+\mathcal{O}(x^{2N+1}) \tag{A.10}\label{eq:matching}
\end{align}$$

denoting the corfficient of $\displaystyle{x^{\ell}}$ by $\displaystyle{[x^{\ell}]}$, we have

$$\begin{align}
2A_{k} & =[x^{2k}](\Delta(\Delta-2)AC^{2}-\Delta ^{2}x^{2}(C')^{2}], & 1\leqslant k\leqslant N, \\
4j((j+1)\Delta-1)c_{j} & =[x^{2j+1}]\left[ (\Delta-2)(A-1)C+\dfrac{\Delta x^{2}}{2}\dfrac{A'}{A}C' \right], & 1\leqslant j<N. \tag{A.11}\label{eq:recursion}
\end{align}$$

Starting with $\displaystyle{c_{0}=1}$, we determine $\displaystyle{A_{k}}$ and $\displaystyle{c_{j}}$ recursively from the above equations.

### A.2. Off-Shell Action

We consider the action without counterterms,

$$\begin{align}
S^{\mathrm{bare}}_{r_{\infty}} & =\dfrac{1}{16\pi G}\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)-\dfrac{1}{2}\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }\left(\nabla _{\mu}\phi\nabla ^{\mu}\phi+\Delta(\Delta-2)\phi^{2}\right) \\
 & +\dfrac{1}{8\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }K^{\Gamma} \\
 & -\dfrac{1}{8\pi G}\int _{\Sigma _{f,r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\Sigma _{i,r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma} \\
 & +\dfrac{1}{8\pi G}\int _{\partial\Sigma _{f,r_{\infty}}}\mathrm{d}x\sqrt{ h }\eta-\dfrac{1}{8\pi G}\int _{\partial\Sigma _{i,r_{\infty}}}\mathrm{d}x\sqrt{ h }\eta.
\tag{A.12}\label{eq:bare-action}
\end{align}$$

We introduce another cutoff surface at $\displaystyle{r=r_{0}}$, where $\displaystyle{r_{0}<r_{\infty}}$ is sufficiently large but fixed. Since $\displaystyle{S^{\mathrm{bare}}_{r_{0}}}$ is finite, we only need to consider the difference $\displaystyle{S^{\mathrm{bare}}_{r_{\infty}}-S^{\mathrm{bare}}_{r_{0}}}$. Using the Gauss equation,

$$\begin{align}
R & =R^{\Gamma}+(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}-2\nabla _{\mu}(K^{\Gamma}n^{\mu}-n^{\nu}\nabla _{\nu}n^{\mu}), \tag{A.13}\label{eq:gauss-scalar}
\end{align}$$

and integrating by parts as in Appendix B.2, we obtain

$$\begin{align}
S^{\mathrm{bare}}_{r_{\infty}}-S^{\mathrm{bare}}_{r_{0}} & =\dfrac{1}{16\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -g }\left[R^{\Gamma}+(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}+2\right. \\
 & \left.-8\pi G((n^{\mu}\nabla _{\mu}\phi)^{2}+D_{a}\phi D^{a}\phi+\Delta(\Delta-2)\phi ^{2})\right] \\
 & +\dfrac{1}{8\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\partial \Sigma _{f,r}}\mathrm{d}x \dfrac{\sqrt{ h }}{\sqrt{ g^{rr} }}[\eta h^{ab}K^{\Gamma}_{ab}-(1-\eta \tanh \eta)K^{H}] \\
 & -\dfrac{1}{8\pi G}\int ^{r_{\infty}}_{r_{0}}\mathrm{d}r\int _{\partial \Sigma _{i,r}}\mathrm{d}x \dfrac{\sqrt{ h }}{\sqrt{ g^{rr} }}[\eta h^{ab}K^{\Gamma}_{ab}-(1-\eta \tanh \eta)K^{H}].
\tag{A.14}\label{eq:bare-shell}
\end{align}$$

For any configuration in $\displaystyle{\mathcal{C}}$, the integrands in the last two lines are $\displaystyle{\mathcal{O}(r^{-1})}$ by Appendix C.1. Furthermore, we have

$$\begin{align}
\sqrt{ -g }R^{\Gamma} & =\mathcal{O}(r^{-1}), \\
\sqrt{ -g }D_{a}\phi D^{a}\phi & =\mathcal{O}(r^{-1-2\Delta}). \tag{A.15}\label{eq:bare-orders}
\end{align}$$

Thus only the remaining terms can give rise to power divergences. On $\displaystyle{\Gamma _{r}}$, substituting $\eqref{eq:radial-polynomials}$ and $\eqref{eq:slow-geometry}$ And using $\eqref{eq:matching}$, we obtain

$$\begin{align}
 & \sqrt{ -g }[(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}+2-8\pi G((n^{\mu}\nabla _{\mu}\phi)^{2}+\Delta(\Delta-2)\phi ^{2})] \\
= & 2r\sqrt{ -g^{(0)} } \dfrac{2-\Delta ^{2}x^{2}(C')^{2}}{\sqrt{ A }}+\mathcal{O}(r^{-1}). \tag{A.16}\label{eq:power-density}
\end{align}$$

Ignoring the overall coefficients, consider the integration

$$\begin{align}
\int\mathrm{d}r \dfrac{r}{\sqrt{ A }}(2-\Delta ^{2}x^{2}(C')^{2}) & =\dfrac{r^{2}}{\sqrt{ A }}-\int \mathrm{d}r \dfrac{\Delta rx}{2\sqrt{ A }}\left[ \dfrac{A'}{A}+2\Delta x(C')^{2} \right]. \tag{A.17}\label{eq:radial-primitive}
\end{align}$$

Differentiating the first equation of $\eqref{eq:matching}$ and eliminating $\displaystyle{C''}$ using the second equation of $\eqref{eq:matching}$, we obtain

$$\begin{align}
\dfrac{A'}{A} & =-2\Delta x(C')^{2}+\mathcal{O}(x^{2N+1}) \tag{A.18}\label{eq:logarithmic-derivative}
\end{align}$$

substituting back into the integration, we obtain

$$\begin{align}
\int \mathrm{d}r \dfrac{r}{\sqrt{ A }}(2-\Delta ^{2}x^{2}(C')^{2}) & =\dfrac{r^{2}}{\sqrt{ A }}-\int \mathrm{d}r \mathcal{O}(rx^{2N+2}) \\
 & =\dfrac{r^{2}}{\sqrt{ A }}-\int \mathrm{d}r o(r^{-1}) \\
 & =\dfrac{r^{2}}{\sqrt{ A }}+(\text{finite}) \tag{A.19}\label{eq:power-integral}
\end{align}$$

therefore, at the upper endpoint, $\eqref{eq:power-density}$ gives

$$\begin{align}
\dfrac{1}{8\pi G} \int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -g^{(0)} } \dfrac{r_{\infty}^{2}}{\sqrt{ A(x) }}
\tag{A.20}\label{eq:power-endpoint}
\end{align}$$

to write the counterterm as a local functional of the induced metric and the scalar field on $\displaystyle{\Gamma _{r_{\infty}}}$, we define the polynomial $\displaystyle{U_{N}(z)=\sum ^{N}_{k=1}a_{k}z^{2k}}$ by

$$\begin{align}
1+U_{N}(C(x)) & =\dfrac{1}{\sqrt{ A(x) }}+\mathcal{O}(x^{2N+2}). \tag{A.21}\label{eq:counterterm}
\end{align}$$

Then

$$\begin{align}
U_{N}(\sqrt{ 8\pi G }\phi) & =U_{N}(C)+\mathcal{O}(r^{-2}) \\
\sqrt{ -\gamma }[1+U_{N}(\sqrt{ 8\pi G }\phi)] & =\sqrt{ -g^{(0)} } \dfrac{r^{2}}{\sqrt{ A }}+\mathcal{O}(r^{0}) \tag{A.22}\label{eq:counterterm-density}
\end{align}$$

We therefore define the regulated action by

$$\begin{align}
S_{r_{\infty}} & =S^{\mathrm{bare}}_{r_{\infty}}-\dfrac{1}{8\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }[1+U_{N}(\sqrt{ 8\pi G }\phi)] \tag{A.23}\label{eq:slow-action}
\end{align}$$

As shown in Appendices C.2 and C.3, the action $\displaystyle{S=\lim_{ r_{\infty} \to \infty }S_{r_{\infty}}}$ and its variation are finite off-shell.

### A.3. Covariant Phase Space Analysis and Noether's Theorem

Taking a variation of the regulated action, we obtain

$$\begin{align}
\delta S_{r_{\infty}} & =\int _{M_{r_{\infty}}}\mathrm{d}^{3}x\sqrt{ -g }(E_{g}^{\mu \nu}\delta g_{\mu \nu}+E_{\phi}\delta \phi) \\
 & +\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( \dfrac{1}{2}\mathcal{T}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi \right)+\theta|_{\Sigma _{f,r_{\infty}}}-\theta|_{\Sigma _{i,r_{\infty}}}, \tag{A.24}\label{eq:slow-variation}
\end{align}$$

where $\displaystyle{E_{g}^{\mu \nu}}$, $\displaystyle{E_{\phi}}$ and $\displaystyle{\theta|_{\Sigma}}$ are as in the main text $\eqref{eq:coefficients}$, and the boundary terms are given by

$$\begin{align}
\mathcal{T}^{ab} & =\dfrac{1}{8\pi G}[(K^{\Gamma}-1-U_{N}(\sqrt{ 8\pi G }\phi))\gamma ^{ab}-K^{\Gamma ab}], \\
F_{\phi} & =-n^{\mu}\nabla _{\mu}\phi-\dfrac{1}{\sqrt{ 8\pi G }}U'_{N}(\sqrt{ 8\pi G }\phi). \tag{A.25}\label{eq:slow-coefficients}
\end{align}$$

Unlike in the main text, the bulk and timelike boundary contributions to the variation of the action are separately finite off-shell, as shown in Appendix C.3. In particular, by Appendices C.1 and C.2, we have

$$\begin{align}
\mathcal{T}^{a}_{~b} & =\mathcal{O}(r^{-2}) \\
F_{\phi} & =(2-2\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}), \tag{A.26}\label{eq:slow-momenta}
\end{align}$$

and thus, after removing the regulator, we have

$$\begin{align}
\delta S|_{\Gamma} & =(2-2\Delta)\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\chi \delta \psi. \tag{A.27}\label{eq:slow-boundary-variation}
\end{align}$$

since $\displaystyle{\psi}$ is allowed to vary freely, we obtain the same boundary equation $\displaystyle{\chi|_{\tilde{\mathcal{P}}}=0}$ as in the main text.

Again we define the pre-phase space $\displaystyle{\tilde{\mathcal{P}}}$ as the set of configurations in $\displaystyle{\mathcal{C}}$ satisfying both the bulk equations of motion and the boundary equation. The pre-symplectic form is defined as the variation of the pre-symplectic potential pulled back to $\displaystyle{\tilde{\mathcal{P}}}$

$$\begin{align}
\Omega|_{\Sigma,\tilde{\mathcal{P}}} & =\delta \theta|_{\Sigma,\tilde{\mathcal{P}}}. \tag{A.28}\label{eq:slow-omega}
\end{align}$$

the pre-symplectic form is independent of the choice of the Cauchy surface,

$$\begin{align}
\Omega|_{\Sigma _{f},\tilde{\mathcal{P}}}-\Omega|_{\Sigma _{i},\tilde{\mathcal{P}}} & =\delta ^{2}S|_{\tilde{\mathcal{P}}}=0, \tag{A.29}\label{eq:slow-conservation}
\end{align}$$

The finiteness of the pre-symplectic form follows from the finiteness of $\displaystyle{\theta|_{\Sigma}}$.

We consider configuration-independent vector fields $\displaystyle{\xi ^{\mu}}$ satisfying

$$\begin{align}
\xi ^{r} & =-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}+\mathcal{O}(r^{-1}), \\
\xi ^{a} & =\xi ^{(0)a}+\mathcal{O}(r^{-2}), \tag{A.30}\label{eq:slow-generators}
\end{align}$$

where $\displaystyle{\xi ^{(0)a}}$ satisfies the conformal Killing equation. Under the diffeomorphism generated by $\displaystyle{\xi ^{\mu}}$, the falloffs of $\displaystyle{g_{ra}}$ and $\displaystyle{g_{ab}}$ are preserved. For $\displaystyle{g_{rr}}$ and $\displaystyle{\phi}$, we must also check that the relations among their asymptotic coefficients $\eqref{eq:slow-falloffs}$ and $\eqref{eq:recursion}$ are preserved. We have

$$\begin{align}
r^{2}\mathcal{L}_{\xi}g_{rr} & =\left( \xi ^{(0)a}\partial _{a}-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}\partial _{r} \right)(r^{2}g_{rr})+\mathcal{O}(r^{-2}), \\
\mathcal{L}_{\xi}\phi & =\left( \xi ^{(0)a}\partial _{a}-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}\partial _{r} \right)\phi+\mathcal{O}(r^{-2-\Delta}). \tag{A.31}\label{eq:slow-lie-fields}
\end{align}$$

Comparing the coefficients of $\displaystyle{r^{-\Delta}}$ and $\displaystyle{r^{-(2-\Delta)}}$ in the second equation, we obtain

$$\begin{align}
X_{\xi}\cdot\delta\psi & =\xi ^{(0)a}D^{(0)}_{a}\psi+\dfrac{\Delta}{2}\psi D^{(0)}_{a}\xi ^{(0)a}, \\
X_{\xi}\cdot\delta\chi & =\xi ^{(0)a}D^{(0)}_{a}\chi+\dfrac{2-\Delta}{2}\chi D^{(0)}_{a}\xi ^{(0)a}. \tag{A.32}\label{eq:slow-weights}
\end{align}$$

For each positive integer $\displaystyle{k}$, it follows from $\displaystyle{x=\sqrt{8\pi G}\psi r^{-\Delta}}$ that

$$\begin{align}
\left(\xi ^{(0)a}\partial _{a}-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}\partial _{r}\right)x^{k} & =kx^{k-1}\sqrt{8\pi G}r^{-\Delta}(X_{\xi}\cdot\delta\psi). \tag{A.33}\label{eq:power-variation}
\end{align}$$

thus the variations of $\displaystyle{A(x)}$ and $\displaystyle{C(x)}$ are precisely those induced by the variation of $\displaystyle{\psi}$ at fixed $\displaystyle{A_{k}}$ and $\displaystyle{c_{j}}$. Hence the relations among the asymptotic coefficients of $\displaystyle{g_{rr}}$ and $\displaystyle{\phi}$ are preserved. The transformation of $\displaystyle{\chi}$ also preserves the boundary equation $\displaystyle{\chi|_{\tilde{\mathcal{P}}}=0}$.

Acting with $\displaystyle{X_{\xi}}$ on the regulated action $\displaystyle{S_{r_{\infty}}}$, we obtain

$$\begin{align}
X_{\xi}\cdot \delta S_{r_{\infty}} & =\alpha _{\xi}|_{\Sigma _{f,r_{\infty}}}-\alpha _{\xi}|_{\Sigma _{i,r_{\infty}}}+\beta _{\xi}|_{\Gamma _{r_{\infty}}} \tag{A.34}\label{eq:slow-symmetry}
\end{align}$$

with

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{r_{\infty}}} & =-\dfrac{1}{16\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\left(R^{\Sigma}+K_{ij}^{\Sigma}K^{\Sigma ij}-(K^{\Sigma})^{2}+2\right) \\
 & +\dfrac{1}{2}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}(\nabla _{\rho}\phi \nabla ^{\rho}\phi+\Delta(\Delta-2)\phi ^{2}) \\
 & -\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }n^{(1)\mu}(K^{\Sigma}_{\mu \nu}-K^{\Sigma}\sigma _{\mu \nu})\xi ^{\nu} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\eta X_{\xi}\cdot \delta \sqrt{ h }, \\
\beta _{\xi}|_{\Gamma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}[R^{\Gamma}+(8\pi G)^{2}((\mathcal{T}{}^{a}_{~a})^{2}-\mathcal{T}^{ab}\mathcal{T}_{ab})-8\pi G(F^{2}_{\phi}+D_{a}\phi D^{a}\phi) \\
 & \left.+2-2(1+U_{N})^{2}+(U'_{N})^{2}-8\pi G\Delta(\Delta-2)\phi ^{2}\right].
\tag{A.35}\label{eq:slow-alpha-beta}
\end{align}$$

As shown in Appendix C.4, the limits

$$\begin{align}
\alpha _{\xi}|_{\Sigma} & =\lim_{ r_{\infty} \to \infty } \alpha _{\xi}|_{\Sigma _{r_{\infty}}}, \\
\beta _{\xi}|_{\Gamma} & =\lim_{ r_{\infty} \to \infty } \beta _{\xi}|_{\Gamma _{r_{\infty}}} \tag{A.36}\label{eq:slow-limits}
\end{align}$$

are finite, with

$$\begin{align}
\beta _{\xi}｜_{\Gamma} & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }D^{(0)}_{a}\xi ^{(0)a}R^{(0)}. \tag{A.37}\label{eq:slow-anomaly}
\end{align}$$

since $\displaystyle{\beta _{\xi}|_{\Gamma}}$ is configuration-independent, the asymptotic symmetries are again symmetries in the sense of Noether's theorem. The corresponding Noether charge is given by

$$\begin{align}
H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} & =(X_{\xi}\cdot \theta-\alpha _{\xi})|_{\Sigma,\tilde{\mathcal{P}}} \\
 & =\left.\lim_{ r_{\infty} \to \infty } \int _{\partial \Sigma _{r_{\infty}}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}\right|_{\tilde{\mathcal{P}}}, \tag{A.38}\label{eq:slow-charge}
\end{align}$$

with $\displaystyle{\mathcal{T}_{ab}}$ given above.

## Appendix B. Asymptotic Analysis for $\displaystyle{\dfrac{1}{2}<\Delta<1}$

### B.1. Asymptotic Behaviors of the Geometric Quantities

We take the estimates in $\eqref{eq:falloffs}$ to hold uniformly on compact regions of $\displaystyle{\Gamma}$. In the coordinates $\displaystyle{(r,x^{a})=(r,t,\varphi)}$, we obtain from $\eqref{eq:falloffs}$

$$\begin{align}
g^{rr} & =r^{2}-r^{4}(g_{rr}-r^{-2})+r^{2}g^{(0)ab}g_{ra}g_{rb}+o(r^{0}), \\
g^{ra} & =-g^{(0)ab}g_{rb}+r^{2}(g_{rr}-r^{-2})g^{(0)ab}g_{rb} \\
 & +r^{-2}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})g_{rb}-g^{(0)ab}g_{rb}g^{(0)cd}g_{rc}g_{rd}+o(r^{-5/2}), \\
g^{ab} & =r^{-2}g^{(0)ab}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd}) \\
 & +r^{-2}g^{(0)ac}g^{(0)bd}g_{rc}g_{rd}+o(r^{-4}). \tag{B.1}\label{eq:asym-radial-metri}
\end{align}$$

The volume element is given by

$$\begin{align}
\sqrt{ -g } & =r\sqrt{ -g^{(0)} }\left[1+\dfrac{r^{2}}{2}(g_{rr}-r^{-2})+\dfrac{1}{2r^{2}}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab})\right. \\
 & \hspace{24mm}\left.-\dfrac{1}{2}g^{(0)ab}g_{ra}g_{rb}+o(r^{-2})\right]. \tag{B.2}\label{eq:asym-volume}
\end{align}$$

On a constant-$\displaystyle{r}$ surface, we obtain from $\eqref{eq:radial-normal}$

$$\begin{align}
n^{r} & =r-\dfrac{r^{3}}{2}(g_{rr}-r^{-2})+\dfrac{r}{2}g^{(0)ab}g_{ra}g_{rb}+o(r^{-1}), \\
n^{a} & =\dfrac{g^{ra}}{r}\left[ 1+\dfrac{r^{2}}{2}(g_{rr}-r^{-2})-\dfrac{1}{2}g^{(0)bc}g_{rb}g_{rc} \right]+o(r^{-7/2}). \tag{B.3}\label{eq:asym-normal}
\end{align}$$

The induced metric $\displaystyle{\gamma _{\mu\nu}}$ is given by

$$\begin{align}
\gamma _{rr} & =g_{rr}-\dfrac{1}{g^{rr}}=r^{-2}g^{(0)ab}g_{ra}g_{rb}+o(r^{-4}), \\
\gamma _{ra} & =g_{ra}, \\
\gamma _{ab} & =g_{ab}. \tag{B.4}\label{eq:asym-induced}
\end{align}$$

The projection onto $\displaystyle{\Gamma _{r}}$ is given by

$$\begin{align}
\gamma ^{r}_{~\mu} & =0, \\
\gamma ^{a}_{~b} & =\delta ^{a}_{~b}, \\
\gamma ^{a}_{~r} & =r^{-2}g^{(0)ab}g_{rb}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})g_{rb}+o(r^{-9/2}). \tag{B.5}\label{eq:asym-projector}
\end{align}$$

The inverse induced metric is given by

$$\begin{align}
\gamma ^{r\mu} & =0, \\
\gamma ^{ab} & =r^{-2}g^{(0)ab}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})+o(r^{-4}). \tag{B.6}\label{eq:asym-induced-inverse}
\end{align}$$

The induced volume element is given by

$$\begin{align}
\sqrt{ -\gamma } & =r^{2}\sqrt{ -g^{(0)} }\left[1+\dfrac{1}{2r^{2}}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab})+o(r^{-2})\right]. \tag{B.7}\label{eq:asym-induced-volume}
\end{align}$$

Substituting $\eqref{eq:asym-normal}$ into

$$\begin{align}
K^{\Gamma}_{ab} & =\dfrac{\sqrt{g^{rr}}}{2}(\partial _{r}g_{ab}-D_{a}g_{rb}-D_{b}g_{ra}), \tag{B.8}\label{eq:radial-split}
\end{align}$$

we obtain

$$\begin{align}
K^{\Gamma}_{ab} & =r^{2}g^{(0)}_{ab}+\dfrac{r}{2}\partial _{r}(g_{ab}-r^{2}g^{(0)}_{ab})-\dfrac{r}{2}(D^{(0)}_{a}g_{rb}+D^{(0)}_{b}g_{ra}) \\
 & -\dfrac{r^{4}}{2}g^{(0)}_{ab}(g_{rr}-r^{-2})+\dfrac{r^{2}}{2}g^{(0)}_{ab}g^{(0)cd}g_{rc}g_{rd}+o(r^{0}), \\
K^{\Gamma} & =2+\dfrac{r}{2}g^{(0)ab}\partial _{r}(r^{-2}g_{ab})-r^{-1}g^{(0)ab}D^{(0)}_{a}g_{rb} \\
 & -r^{2}(g_{rr}-r^{-2})+g^{(0)ab}g_{ra}g_{rb}+o(r^{-2}).
\tag{B.9}\label{eq:extrinsic-expansion}
\end{align}$$

Raising an index and computing the intrinsic curvature, we have

$$\begin{align}
K^{\Gamma a}_{~b} & =\gamma ^{a}_{~b}+o(r^{-1}), \\
R^{\Gamma} & =r^{-2}R^{(0)}+o(r^{-3}). \tag{B.10}\label{eq:geometry}
\end{align}$$

On a Cauchy surface, we obtain from $\eqref{eq:cauchy-normal}$

$$\begin{align}
\tau ^{r} & =-\dfrac{rg^{rt}}{\sqrt{-g^{(0)tt}}}+o(r^{-1/2}), \\
\tau ^{a} & =-\dfrac{g^{(0)at}}{r\sqrt{-g^{(0)tt}}}+o(r^{-2}). \tag{B.11}\label{eq:asym-time-normal}
\end{align}$$

The induced metric is given by

$$\begin{align}
\sigma _{rr} & =r^{-2}+o(r^{-3}), \\
\sigma _{r\varphi} & =o(r^{-1/2}), \\
\sigma _{\varphi\varphi} & =r^{2}g^{(0)}_{\varphi\varphi}+o(r), \tag{B.12}\label{eq:asym-sigma}
\end{align}$$

and

$$\begin{align}
\sigma ^{rr} & =r^{2}-r^{4}(g_{rr}-r^{-2})+r^{2}\dfrac{g^{2}_{r\varphi}}{g^{(0)}_{\varphi \varphi}}+o(r^{0}), \\
\sigma ^{r\varphi} & =-\dfrac{g_{r\varphi}}{g^{(0)}_{\varphi \varphi}}\left[1-r^{2}(g_{rr}-r^{-2})-\dfrac{g_{\varphi \varphi}-r^{2}g^{(0)}_{\varphi \varphi}}{r^{2}g^{(0)}_{\varphi \varphi}}+\dfrac{g^{2}_{r\varphi}}{g^{(0)}_{\varphi \varphi}}\right]+o(r^{-5/2}), \\
\sigma ^{\varphi \varphi} & =\dfrac{1}{r^{2}g^{(0)}_{\varphi \varphi}}-\dfrac{g_{\varphi \varphi}-r^{2}g^{(0)}_{\varphi \varphi}}{r^{4}(g^{(0)}_{\varphi \varphi})^{2}}+\dfrac{g^{2}_{r\varphi}}{r^{2}(g^{(0)}_{\varphi \varphi})^{2}}+o(r^{-4}). \tag{B.13}\label{eq:asym-sigma-inverse}
\end{align}$$

From $\eqref{eq:asym-sigma}$ and $\eqref{eq:asym-sigma-inverse}$, we obtain the volume element and the Ricci scalar on $\displaystyle{\Sigma}$:

$$\begin{align}
\sqrt{\sigma} & =\sqrt{g^{(0)}_{\varphi\varphi}}+o(r^{-1}), \\
R^{\Sigma}+2 & =-(r\partial _{r}+2)\left[\dfrac{r}{g^{(0)}_{\varphi \varphi}}\partial _{r}(r^{-2}g_{\varphi \varphi})-r^{2}(g_{rr}-r^{-2})+\dfrac{g^{2}_{r\varphi}}{g^{(0)}_{\varphi \varphi}}\right. \\
 & \left.-\dfrac{2}{r\sqrt{ g^{(0)}_{\varphi \varphi} }}\partial _{\varphi}\left( \dfrac{g_{r\varphi}}{\sqrt{ g^{(0)}_{\varphi \varphi} }} \right)\right]+o(r^{-2})\tag{B.14}\label{eq:asym-sigma-volume}
\end{align}$$

for extrinsic curvatures, we obtain

$$\begin{align}
r^{2}K^{\Sigma}_{rr} & =(r\partial _{r}+1)\dfrac{g^{(0)ta}g_{ra}}{\sqrt{-g^{(0)tt}}}+o(r^{-3/2}), \\
K^{\Sigma}_{r\varphi} & =o(r^{-1}), \\
\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}} & =\dfrac{g^{(0)ta}g_{ra}}{\sqrt{-g^{(0)tt}}}+\dfrac{\Gamma ^{(0)}{}^{t}_{~\varphi\varphi}}{rg^{(0)}_{\varphi\varphi}\sqrt{-g^{(0)tt}}}+o(r^{-3/2}), \\
K^{\Sigma} & =o(r^{-1/2}). \tag{B.16}\label{eq:slice-curvature}
\end{align}$$

Finally, on $\displaystyle{\partial\Sigma _{r}}$, we have

$$\begin{align}
\tau ^{(1)a} & =-\dfrac{\gamma ^{at}}{\sqrt{-\gamma ^{tt}}}=-\dfrac{g^{(0)at}}{r\sqrt{ -g^{(0)tt} }}+o(r^{-2}), \\
\sinh \eta & =-\dfrac{g^{rt}}{\sqrt{-g^{rr}g^{tt}}}=\dfrac{g^{(0)ta}g_{ra}}{\sqrt{-g^{(0)tt}}}+o(r^{-3/2}), \\
\sqrt{ h } & =\sqrt{g_{\varphi\varphi}}=r\sqrt{ g^{(0)}_{\varphi \varphi} }+o(r^{0}). \tag{B.17}\label{eq:cut-geometry}
\end{align}$$

Moreover, we have

$$\begin{align}
\sqrt{ \sigma } & =\dfrac{\sqrt{ h }}{\sqrt{ g^{rr} }\cosh \eta}.
\end{align}$$

The extrinsic curvature of $\displaystyle{\partial\Sigma _{r}}$ within $\displaystyle{\Gamma _{r}}$ is given by

$$\begin{align}
K^{H} & =\dfrac{\Gamma ^{(0)}{}^{t}_{~\varphi\varphi}}{rg^{(0)}_{\varphi\varphi}\sqrt{-g^{(0)tt}}}+o(r^{-2}). \tag{B.18}\label{eq:asym-joint-curvature}
\end{align}$$

### B.2. Finiteness of the Action

We introduce another cutoff surface at $\displaystyle{r=r_{0}}$, where $\displaystyle{r_{0}<r_{\infty}}$ is sufficiently large but fixed. Since $\displaystyle{S_{r_{0}}}$ is finite, we only need to consider $\displaystyle{S_{r_{\infty}}-S_{r_{0}}}$.

We first consider the action without counterterms $\eqref{eq:bare-action}$. Substituting $\eqref{eq:gauss-scalar}$ and integrating by parts using $\eqref{eq:stokes}$, we obtain

$$\begin{align}
S^{\mathrm{bare}}_{r_{\infty}}-S^{\mathrm{bare}}_{r_{0}} & =\dfrac{1}{16\pi G}\int _{M_{r_{\infty}}-M_{r_{0}}}\mathrm{d}^{3}x\sqrt{-g}\left[R^{\Gamma}+(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}+2\right] \\
 & -\dfrac{1}{2}\int _{M_{r_{\infty}}-M_{r_{0}}}\mathrm{d}^{3}x\sqrt{-g}\left(\nabla _{\mu}\phi\nabla ^{\mu}\phi+m^{2}\phi^{2}\right) \\
 & +\dfrac{1}{8\pi G}\left[\int _{\Sigma _{r_{\infty}}-\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{\sigma}\left(\tau _{\mu}(K^{\Gamma}n^{\mu}-n^{\nu}\nabla _{\nu}n^{\mu})-K^{\Sigma}\right)\right]_{i}^{f} \\
 & +\dfrac{1}{8\pi G}\left[\int _{\partial\Sigma _{r_{\infty}}-\partial\Sigma _{r_{0}}}\mathrm{d}\varphi\sqrt{h}\,\eta\right]_{i}^{f}. \tag{B.19}\label{eq:bare-shell-faces}
\end{align}$$

We next compute the last two terms in $\eqref{eq:bare-shell-faces}$. By $\eqref{eq:joint-normals}$,

$$\begin{align}
\tau ^{\mu} & =\cosh\eta\,\tau ^{(1)\mu}+\sinh\eta\,n^{\mu}, \\
n^{(1)\mu} & =\cosh\eta\,n^{\mu}+\sinh\eta\,\tau ^{(1)\mu}. \tag{B.20}\label{eq:inverse-boost}
\end{align}$$

Taking a covariant derivative and using $\eqref{eq:joint-metric}$, we have

$$\begin{align}
n^{(1)\nu}\nabla _{\mu}\tau _{\nu} & =\partial _{\mu}\eta-\tau ^{(1)\nu}\nabla _{\mu}n_{\nu}, \\
h^{\mu\nu}K^{\Sigma}_{\mu\nu} & =\cosh\eta K^{H}+\sinh\eta\,h^{ab}K^{\Gamma}_{ab}, \\
n^{(1)\mu}n^{(1)\nu}K^{\Sigma}_{\mu\nu} & =n^{(1)\mu}\partial _{\mu}\eta-\tau _{\mu}n^{\nu}\nabla _{\nu}n^{\mu} -\sinh\eta\,K^{\Gamma}_{\mu\nu}\tau ^{(1)\mu}\tau ^{(1)\nu}. \tag{B.21}\label{eq:slice-projections}
\end{align}$$

Taking the trace and using $\displaystyle{\sigma ^{\mu\nu}=h^{\mu\nu}+n^{(1)\mu}n^{(1)\nu}}$, we obtain

$$\begin{align}
K^{\Sigma} & =\sinh\eta K^{\Gamma}+\cosh\eta K^{H}-\tau _{\mu}n^{\nu}\nabla _{\nu}n^{\mu}+n^{(1)\mu}\partial _{\mu}\eta, \\
\mathscr{D}_{i}n^{(1)i} & =\cosh\eta\,h^{ab}K^{\Gamma}_{ab}+\sinh\eta K^{H}. \tag{B.22}\label{eq:slice-traces}
\end{align}$$

Integrating by parts on $\displaystyle{\Sigma}$, we obtain

$$\begin{align}
&\int _{\Sigma _{r_{\infty}}-\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{\sigma}\left[\tau _{\mu}(K^{\Gamma}n^{\mu}-n^{\nu}\nabla _{\nu}n^{\mu})-K^{\Sigma}\right] \\
 & =-\int _{\Sigma _{r_{\infty}}-\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{\sigma}\left(\cosh\eta K^{H}+n^{(1)i}\mathscr{D}_{i}\eta\right) \\
 & =-\int _{\partial\Sigma _{r_{\infty}}-\partial\Sigma _{r_{0}}}\mathrm{d}\varphi\sqrt{h}\,\eta+\int _{\Sigma _{r_{\infty}}-\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{\sigma}\left(\eta\mathscr{D}_{i}n^{(1)i}-\cosh\eta K^{H}\right). \tag{B.23}\label{eq:shell-flux}
\end{align}$$

Substituting $\eqref{eq:slice-traces}$ and $\eqref{eq:shell-flux}$ into $\eqref{eq:bare-shell-faces}$ and using $\eqref{eq:cut-geometry}$, we obtain

$$\begin{align}
S^{\mathrm{bare}}_{r_{\infty}}-S^{\mathrm{bare}}_{r_{0}} & =\dfrac{1}{16\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -g }\left[R^{\Gamma}+(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}+2\right. \\
 & \hspace{11mm}\left.-8\pi G\left((n^{\mu}\nabla _{\mu}\phi)^{2}+D_{a}\phi D^{a}\phi+m^{2}\phi^{2}\right)\right] \\
 & +\dfrac{1}{8\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{ h }}{\sqrt{g^{rr}}}\left[\eta h^{ab}K^{\Gamma}_{ab}-(1-\eta\tanh\eta)K^{H}\right].
\tag{B.24}\label{eq:shell-action}
\end{align}$$

For the counterterms, integrating $\displaystyle{\nabla _{\mu}(fn^{\mu})}$ over $\displaystyle{M_{r_{\infty}}-M_{r_{0}}}$ gives

$$\begin{align}
\left.\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -\gamma }f\right|_{r_{0}}^{r_{\infty}} & =\int _{M_{r_{\infty}}-M_{r_{0}}}\mathrm{d}^{3}x\sqrt{-g}\,\nabla _{\mu}(fn^{\mu}) \\
 & +\left[\int _{\Sigma _{r_{\infty}}-\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{\sigma}\,f\sinh\eta\right]_{i}^{f} \\
 & =\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -g }(f K^{\Gamma}+n^{\mu}\nabla _{\mu}f) \\
 & +\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{ h }}{\sqrt{g^{rr}}}f\tanh\eta.
\tag{B.25}\label{eq:surface-identity}
\end{align}$$

Taking $\displaystyle{f=1+4\pi G\Delta\phi^{2}}$ in $\eqref{eq:surface-identity}$ and completing the squares in $\eqref{eq:action}$, we obtain

$$\begin{align}
S_{r_{\infty}}-S_{r_{0}} & =\dfrac{1}{16\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -g }\left[R^{\Gamma}+(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})\right. \\
 & \hspace{11mm}\left.-8\pi G\left((n^{\mu}\nabla _{\mu}\phi+\Delta\phi)^{2}+D_{a}\phi D^{a}\phi+\Delta(K^{\Gamma}-2)\phi^{2}\right)\right] \\
 & +\dfrac{1}{8\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{ h }}{\sqrt{g^{rr}}}\left[\eta h^{ab}K^{\Gamma}_{ab}-(1+4\pi G\Delta\phi^{2})\tanh\eta\right. \\
 & \hspace{11mm}\left.-(1-\eta\tanh\eta)K^{H}\right].
\tag{B.26}\label{eq:completed-action}
\end{align}$$

We first consider the terms proportional to $\displaystyle{R^{\Gamma}}$ and $\displaystyle{-K^{H}}$ in $\eqref{eq:completed-action}$. For the timelike unit normal $\displaystyle{\tau ^{(1)a}}$ to the constant-$\displaystyle{t}$ circles in $\displaystyle{\Gamma _{r}}$, the analogue of $\eqref{eq:gauss-scalar}$ reads

$$\begin{align}
R^{\Gamma} & =2D_{a}\left(K^{H}\tau ^{(1)a}-\tau ^{(1)b}D_{b}\tau ^{(1)a}\right), \tag{B.27}\label{eq:asym-cylinder}
\end{align}$$

where we have used $\displaystyle{K^{H}_{ab}=K^{H}h_{ab}}$. Integrating over $\displaystyle{\Gamma _{r}}$, we obtain

$$\begin{align}
\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{ -\gamma }R^{\Gamma} -2\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\sqrt{ h }K^{H} & =0. \tag{B.28}\label{eq:cylinder}
\end{align}$$

Thus, by $\eqref{eq:asym-normal}$, $\eqref{eq:geometry}$ and $\eqref{eq:asym-joint-curvature}$,

$$\begin{align}
&\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{-g}\,R^{\Gamma}-2\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{h}}{\sqrt{g^{rr}}}K^{H} \\
 & =\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{-\gamma}\left(\dfrac{1}{\sqrt{g^{rr}}}-\dfrac{1}{r}\right)R^{\Gamma} \\
 & -2\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\sqrt{h}\left(\dfrac{1}{\sqrt{g^{rr}}}-\dfrac{1}{r}\right)K^{H}=o(r^{-2}). \tag{B.29}\label{eq:weighted-cylinder}
\end{align}$$

For the remaining bulk terms, we have

$$\begin{align}
(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab}) & =o(r^{-2}), \\
n^{\mu}\nabla _{\mu}\phi+\Delta\phi & =(r\partial _{r}+\Delta)\phi+o(r^{-1-\Delta})=o(r^{-1}), \\
D_{a}\phi D^{a}\phi & =\mathcal{O}(r^{-2-2\Delta}), \\
(K^{\Gamma}-2)\phi^{2} & =o(r^{-1-2\Delta}). \tag{B.30}\label{eq:action-orders}
\end{align}$$

On $\displaystyle{\partial\Sigma _{r}}$, $\displaystyle{h^{ab}K^{\Gamma}_{ab}=1+o(r^{-1})}$ and $\displaystyle{\eta=o(r^{-1/2})}$ give

$$\begin{align}
\eta h^{ab}K^{\Gamma}_{ab}-(1+4\pi G\Delta\phi^{2})\tanh\eta & =o(r^{-3/2}), \\
\eta\tanh\eta K^{H} & =o(r^{-2}). \tag{B.31}\label{eq:endpoint-orders}
\end{align}$$

Substituting $\eqref{eq:weighted-cylinder}$–$\eqref{eq:endpoint-orders}$ into $\eqref{eq:completed-action}$ and using $\displaystyle{2\Delta>1}$, we obtain

$$\begin{align}
S_{r_{\infty}}-S_{r_{0}} & =\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\,o(r^{-1}). \tag{B.32}\label{eq:action-tail}
\end{align}$$

By $\eqref{eq:little-o}$, the integral converges as $\displaystyle{r_{\infty}\to\infty}$.

### B.3. Finiteness of the Variation of the Action and the Pre-Symplectic Form

We first compute the terms proportional to $\displaystyle{\delta\phi}$ in $\eqref{eq:variation}$. By $\eqref{eq:coefficients}$,

$$\begin{align}
E_{\phi} & =\nabla _{\mu}(n^{\mu}n^{\nu}\nabla _{\nu}\phi+D^{\mu}\phi)-\Delta(\Delta-2)\phi \\
 & =(n^{\mu}\nabla _{\mu}+K^{\Gamma})(n^{\nu}\nabla _{\nu}\phi)+\sqrt{g^{rr}}D_{a}\left(\dfrac{D^{a}\phi}{\sqrt{g^{rr}}}\right)-\Delta(\Delta-2)\phi. \tag{B.33}\label{eq:scalar-normal}
\end{align}$$

Using $\eqref{eq:asym-normal}$, $\eqref{eq:geometry}$, we obtain

$$\begin{align}
E_{\phi} & =(r\partial _{r}+2-\Delta)(r\partial _{r}+\Delta)\phi+o(r^{-1-\Delta}) \\
 & =r^{\Delta-1}\partial _{r}\left[r^{2-\Delta}(r\partial _{r}+\Delta)\phi\right]+o(r^{-1-\Delta}), \\
F_{\phi} & =-(r\partial _{r}+\Delta)\phi+o(r^{-1-\Delta}). \tag{B.34}\label{eq:scalar-operator}
\end{align}$$

Since $\displaystyle{(r\partial _{r}+\Delta)\phi=o(r^{-1})}$ and $\displaystyle{\delta\phi=r^{-\Delta}\delta\psi+o(r^{-1})}$, we have

$$\begin{align}
\sqrt{-g}E_{\phi}\delta\phi & =\sqrt{-g^{(0)}}\delta\psi\,\partial _{r}\left[r^{2-\Delta}(r\partial _{r}+\Delta)\phi\right]+o(r^{-1})+o(r^{-2\Delta}). \tag{B.35}\label{eq:scalar-endpoint}
\end{align}$$

On $\displaystyle{\Gamma _{r}}$, $\eqref{eq:coefficients}$ and $\eqref{eq:geometry}$ give

$$\begin{align}
\sqrt{ -\gamma }F_{\phi}\delta\phi & =-\sqrt{ -g^{(0)} }\delta\psi\,r^{2-\Delta}(r\partial _{r}+\Delta)\phi+o(r^{0}), \\
\mathcal{T}^{ab} & =o(r^{-3}),\qquad \dfrac{1}{2}\sqrt{-\gamma}\mathcal{T}^{ab}\delta\gamma _{ab}=o(r^{0}). \tag{B.36}\label{eq:boundary-endpoint}
\end{align}$$

Integrating $\eqref{eq:scalar-endpoint}$ and adding $\eqref{eq:boundary-endpoint}$, we obtain

$$\begin{align}
&\int _{M_{r_{\infty}}-M_{r_{0}}}\mathrm{d}^{3}x\sqrt{-g}E_{\phi}\delta\phi+\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{-\gamma}F_{\phi}\delta\phi \\
 & =-\left.\int _{\Gamma}\mathrm{d}^{2}x\sqrt{-g^{(0)}}\delta\psi\,r^{2-\Delta}(r\partial _{r}+\Delta)\phi\right|_{r=r_{0}}+\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\,o(r^{-1})+o(r_{\infty}^{0}). \tag{B.37}\label{eq:scalar-combined}
\end{align}$$

By $\eqref{eq:little-o}$, the radial integral in $\eqref{eq:scalar-combined}$ converges. Thus the sum of the $\displaystyle{E_{\phi}\delta\phi}$ and $\displaystyle{F_{\phi}\delta\phi}$ integrals in $\eqref{eq:joint-limit}$ has a finite limit.

Substituting the asymptotic expansions in Appendix B.1 and $\displaystyle{\phi=r^{-\Delta}\psi+o(r^{-1})}$ into the expression for $\displaystyle{E_{g}^{\mu\nu}}$ in $\eqref{eq:coefficients}$, we obtain

$$\begin{align}
E_{g}^{rr} & =o(r), \\
E_{g}^{ra} & =o(r^{-3/2}), \\
E_{g}^{ab} & =o(r^{-3}). \tag{B.38}\label{eq:gravity-projections}
\end{align}$$

Thus, by $\eqref{eq:falloffs}$ and $\eqref{eq:asym-volume}$,

$$\begin{align}
\sqrt{-g}E_{g}^{\mu\nu}\delta g_{\mu\nu} & =o(r^{-1}). \tag{B.39}\label{eq:gravity-orders}
\end{align}$$

By $\eqref{eq:gravity-orders}$, the bulk integral of $\displaystyle{E_{g}^{\mu\nu}\delta g_{\mu\nu}}$ converges. The boundary integral of $\displaystyle{\mathcal{T}^{ab}\delta\gamma _{ab}/2}$ vanishes in the limit by $\eqref{eq:boundary-endpoint}$. Together with $\eqref{eq:scalar-combined}$, this proves that the limit in $\eqref{eq:joint-limit}$ is finite.

We next compute the pre-symplectic potential in $\eqref{eq:coefficients}$. Using $\eqref{eq:asym-time-normal}$–$\eqref{eq:asym-sigma-volume}$, $\eqref{eq:slice-curvature}$ and $\eqref{eq:cut-geometry}$, we obtain

$$\begin{align}
\sqrt{\sigma}(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta\sigma _{ij} & =o(r^{-3/2}), \\
\sqrt{\sigma}\tau ^{\mu}\nabla _{\mu}\phi\,\delta\phi & =o(r^{-1/2-2\Delta})+\mathcal{O}(r^{-1-2\Delta}), \\
\eta\delta\sqrt{h} & =o(r^{-1/2}). \tag{B.40}\label{eq:potential-orders}
\end{align}$$

Thus the limit in $\eqref{eq:theta-limit}$ is finite, and so is $\displaystyle{\lim_{r_{\infty}\to\infty}\delta S_{r_{\infty}}}$ by $\eqref{eq:variation}$. Taking a variation at fixed $\displaystyle{r_{\infty}}$, we obtain

$$\begin{align}
\delta\theta|_{\Sigma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\,\delta\left[\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\right]\wedge\delta\sigma _{ij} \\
 & +\dfrac{1}{8\pi G}\int _{\partial\Sigma _{r_{\infty}}}\mathrm{d}\varphi\,\delta\eta\wedge\delta\sqrt{ h } +\int _{\Sigma _{r_{\infty}}}\mathrm{d}^{2}x\,\delta(\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi)\wedge\delta\phi.
\tag{B.41}\label{eq:canonical-omega}
\end{align}$$

The two integrands on $\displaystyle{\Sigma _{r_{\infty}}}$ obey the same bounds as in $\eqref{eq:potential-orders}$, and $\displaystyle{\delta\eta\wedge\delta\sqrt{h}=o(r^{-1/2})}$. After removing the regulator and pulling back to $\displaystyle{\tilde{\mathcal{P}}}$, we obtain the finite pre-symplectic form $\eqref{eq:omega}$.

### B.4. Asymptotic Symmetries

We now show that the vector fields satisfying $\eqref{eq:generators}$ and $\eqref{eq:cke}$ preserve the asymptotic boundary conditions $\eqref{eq:falloffs}$. Substituting $\eqref{eq:falloffs}$ and $\eqref{eq:generators}$ into $\eqref{eq:lie-fields}$, we obtain

$$\begin{align}
\mathcal{L}_{\xi}g_{rr} & =o(r^{-3}), \\
\mathcal{L}_{\xi}g_{ra} & =o(r^{-1/2}), \\
\mathcal{L}_{\xi}g_{ab} & =r^{2}\left(\mathcal{L}_{\xi ^{(0)}}g^{(0)}_{ab}-g^{(0)}_{ab}D^{(0)}_{c}\xi ^{(0)c}\right)+o(r) \\
 & =o(r), \\
\mathcal{L}_{\xi}\phi & =r^{-\Delta}\left(\xi ^{(0)a}D^{(0)}_{a}\psi+\dfrac{\Delta}{2}\psi D^{(0)}_{a}\xi ^{(0)a}\right)+o(r^{-1}). \tag{B.42}\label{eq:generator-falloffs}
\end{align}$$

Here we have used $\eqref{eq:cke}$ to cancel the $\displaystyle{r^{2}}$ terms in $\displaystyle{\mathcal{L}_{\xi}g_{ab}}$.

For the tangential and normal projections of $\displaystyle{\xi ^{\mu}}$, we have

$$\begin{align}
\gamma ^{a}_{~\mu}\xi ^{\mu} & =\xi ^{(0)a}+o(r^{-3/2}), \\
n_{\mu}\xi ^{\mu} & =-\dfrac{1}{2}D^{(0)}_{a}\xi ^{(0)a}+o(r^{-1}), \\
\mathcal{L}_{\gamma \cdot \xi}\gamma _{ab} & =\gamma _{ab}D^{(0)}_{c}\xi ^{(0)c}+o(r). \tag{B.43}\label{eq:generator-projection}
\end{align}$$

Together with $\eqref{eq:boundary-endpoint}$, this gives $\eqref{eq:projected-cke}$.

### B.5. Finiteness of the Variation of the Action Under Asymptotic Symmetries

Substituting $\eqref{eq:geometry}$, $\eqref{eq:action-orders}$ and $\eqref{eq:generator-projection}$ into the expression for $\displaystyle{\beta _{\xi}|_{\Gamma _{r_{\infty}}}}$ in $\eqref{eq:alpha-beta}$, we obtain

$$\begin{align}
\beta _{\xi}|_{\Gamma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{-\gamma}\,n_{\mu}\xi ^{\mu}\left[R^{\Gamma}+o(r_{\infty}^{-2})\right] \\
 & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{-g^{(0)}}D^{(0)}_{a}\xi ^{(0)a}R^{(0)}+o(r_{\infty}^{0}). \tag{B.44}\label{eq:anomaly-limit}
\end{align}$$

Since $\displaystyle{g^{(0)}_{ab}}$ and $\displaystyle{\xi ^{\mu}}$ are fixed, $\displaystyle{\delta\beta _{\xi}|_{\Gamma}=0}$.

We next consider the scalar terms in $\displaystyle{\alpha _{\xi}|_{\Sigma _{r}}}$ in $\eqref{eq:alpha-beta}$. Using $\eqref{eq:asym-volume}$, $\eqref{eq:generators}$ and $\eqref{eq:action-orders}$, we obtain

$$\begin{align}
 & \sqrt{-g}\,\xi ^{t}(\nabla _{\mu}\phi\nabla ^{\mu}\phi+\Delta(\Delta-2)\phi^{2}) \\
= & \sqrt{-g^{(0)}}\,\xi ^{(0)t}r\left[(r\partial _{r}\phi)^{2}+\Delta(\Delta-2)\phi^{2}\right]+o(r^{-1}) \\
= & \sqrt{-g^{(0)}}\,\xi ^{(0)t}\left[r(r\partial _{r}\phi+\Delta\phi)^{2}-\Delta\partial _{r}(r^{2}\phi^{2})\right]+o(r^{-1}) \\
= & -\Delta\partial _{r}(\sqrt{-\gamma}\,\xi ^{t}\phi^{2})+o(r^{-1}). \tag{B.45}\label{eq:alpha-scalar}
\end{align}$$

Since $\displaystyle{\sqrt{\sigma}\,\tau _{\mu}\xi ^{\mu}=-\sqrt{-g}\,\xi ^{t}}$ and $\displaystyle{\sqrt{h}\,\tau ^{(1)}_{\mu}\xi ^{\mu}=-\sqrt{-\gamma}\,\xi ^{t}}$, the upper endpoint of the radial integral cancels the scalar boundary term.

For the gravitational terms, $\eqref{eq:cut-geometry}$ and $\eqref{eq:asym-joint-curvature}$ give

$$\begin{align}
g^{(0)ab}g_{ra}g_{rb} & =\dfrac{g_{r\varphi}^{2}}{g^{(0)}_{\varphi\varphi}}-\eta^{2}+o(r^{-2}), \\
\dfrac{D^{(0)}_{\varphi}g_{r\varphi}}{rg^{(0)}_{\varphi\varphi}} & =\dfrac{1}{r\sqrt{g^{(0)}_{\varphi\varphi}}}\partial _{\varphi}\left(\dfrac{g_{r\varphi}}{\sqrt{g^{(0)}_{\varphi\varphi}}}\right)+\eta K^{H}+o(r^{-2}).
\end{align}$$

Substituting these relations into $\eqref{eq:asym-sigma-volume}$ and using the $\displaystyle{\varphi\varphi}$ component of $\eqref{eq:extrinsic-expansion}$, we obtain

$$\begin{align}
R^{\Sigma}+2 & =-(r\partial _{r}+2)\left[2\left(\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-1\right)+\eta^{2}+2\eta K^{H}\right]+o(r^{-2}), \\
K^{\Sigma}_{ij}K^{\Sigma ij}-(K^{\Sigma})^{2} & =-2\dfrac{K^{\Sigma}_{rr}K^{\Sigma}_{\varphi\varphi}-(K^{\Sigma}_{r\varphi})^{2}}{\det\sigma} \\
 & =-(r\partial _{r}+2)(\eta^{2}+2\eta K^{H})+o(r^{-2}). \tag{B.46}\label{eq:alpha-slice-square}
\end{align}$$

By $\eqref{eq:slice-curvature}$–$\eqref{eq:asym-joint-curvature}$, $\displaystyle{r^{2}K^{\Sigma}_{rr}=(r\partial _{r}+1)\eta+o(r^{-3/2})}$ and $\displaystyle{K^{\Sigma}_{\varphi\varphi}/g_{\varphi\varphi}=\eta+K^{H}+o(r^{-3/2})}$. Adding the two expressions in $\eqref{eq:alpha-slice-square}$ and using $\eqref{eq:asym-volume}$ and $\eqref{eq:asym-induced-volume}$, we obtain

$$\begin{align}
 & \sqrt{-g}\,\xi ^{t}\left[R^{\Sigma}+K^{\Sigma}_{ij}K^{\Sigma ij}-(K^{\Sigma})^{2}+2\right] \\
= & -2\partial _{r}\left[\sqrt{-\gamma}\,\xi ^{t}\left(\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-1+\eta^{2}+2\eta K^{H}\right)\right]+o(r^{-1}). \tag{B.47}\label{eq:alpha-slice-derivative}
\end{align}$$

On $\displaystyle{\partial\Sigma _{r}}$, $\eqref{eq:joint-metric}$ and $\eqref{eq:slice-projections}$ give

$$\begin{align}
\tau ^{(1)\mu}K^{\Gamma}_{\mu\varphi}+n^{(1)\mu}K^{\Sigma}_{\mu\varphi} & =\partial _{\varphi}\eta, \\
X_{\xi}\cdot\delta\sqrt{h} & =\partial _{\varphi}\left(\dfrac{\xi _{\varphi}}{\sqrt{h}}\right)+\sqrt{h}\left(\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}n_{\mu}\xi ^{\mu}-K^{H}\tau ^{(1)}_{\mu}\xi ^{\mu}\right). \tag{B.48}\label{eq:alpha-tangent}
\end{align}$$

The integral of $\displaystyle{\partial _{\varphi}(\eta\xi _{\varphi}/\sqrt{h})}$ around the circle vanishes. Using $\eqref{eq:inverse-boost}$, we obtain for the sum of the gravitational boundary terms in $\displaystyle{\alpha _{\xi}|_{\Sigma _{r}}}$

$$\begin{align}
 & \dfrac{1}{8\pi G}\int _{\partial\Sigma _{r}}\mathrm{d}\varphi\sqrt{-\gamma}\,\xi ^{t}\left[\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-1+\sinh\eta\,\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}}+\eta K^{H}\right] \\
 & +\dfrac{1}{8\pi G}\int _{\partial\Sigma _{r}}\mathrm{d}\varphi\sqrt{h}\,n_{\mu}\xi ^{\mu}\left[\eta\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-\cosh\eta\,\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}}\right] \\
= & \dfrac{1}{8\pi G}\int _{\partial\Sigma _{r}}\mathrm{d}\varphi\sqrt{-\gamma}\,\xi ^{t}\left[\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-1+\eta^{2}+2\eta K^{H}\right] \\
 & -\dfrac{1}{8\pi G}\int _{\partial\Sigma _{r}}\mathrm{d}\varphi\sqrt{h}\,K^{H}n_{\mu}\xi ^{\mu}+o(r^{0}). \tag{B.49}\label{eq:alpha-circle}
\end{align}$$

The first integral in the last two lines cancels the upper endpoint from $\eqref{eq:alpha-slice-derivative}$. The last integral has a finite limit by $\eqref{eq:cut-geometry}$, $\eqref{eq:asym-joint-curvature}$ and $\eqref{eq:generator-projection}$. The remainders in $\eqref{eq:alpha-scalar}$ and $\eqref{eq:alpha-slice-derivative}$ are integrable by $\eqref{eq:little-o}$. Thus $\displaystyle{\alpha _{\xi}|_{\Sigma}}$ is finite on either Cauchy surface.

## Appendix C. Asymptotic Analysis for $\displaystyle{0<\Delta<\dfrac{1}{2}}$

### C.1. Asymptotic Behaviors of the Geometric Quantities

We now impose $\eqref{eq:slow-falloffs}$. We use the coordinates $\displaystyle{(r,t,\varphi)}$ and write $\displaystyle{A=A(x)}$ and $\displaystyle{C=C(x)}$ as in $\eqref{eq:radial-polynomials}$.

For the inverse metric, we obtain

$$\begin{align}
g^{rr} & =\dfrac{r^{2}}{A}-\dfrac{r^{2}}{A^{2}}(r^{2}g_{rr}-A-g^{(0)ab}g_{ra}g_{rb})+\mathcal{O}(r^{-2}), \\
g^{ra} & =-\dfrac{1}{A}g^{(0)ab}g_{rb}+\dfrac{1}{A^{2}}g^{(0)ab}g_{rb}(r^{2}g_{rr}-A-g^{(0)cd}g_{rc}g_{rd}) \\
 & +\dfrac{1}{r^{2}A}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})g_{rb}+\mathcal{O}(r^{-5}), \\
g^{ab} & =r^{-2}g^{(0)ab}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd}) \\
 & +\dfrac{1}{r^{2}A}g^{(0)ac}g^{(0)bd}g_{rc}g_{rd}+\mathcal{O}(r^{-6}). \tag{C.1}\label{eq:slow-inverse}
\end{align}$$

The volume element is given by

$$\begin{align}
\sqrt{-g} & =r\sqrt{-g^{(0)}}\sqrt{A}\left[1+\dfrac{1}{2A}(r^{2}g_{rr}-A-g^{(0)ab}g_{ra}g_{rb})\right. \\
 & \hspace{30mm}\left.+\dfrac{1}{2r^{2}}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab})+\mathcal{O}(r^{-4})\right]. \tag{C.2}\label{eq:slow-volume}
\end{align}$$

On a constant-$\displaystyle{r}$ surface, we obtain from $\eqref{eq:radial-normal}$

$$\begin{align}
n^{r} & =\dfrac{r}{\sqrt{A}}-\dfrac{r}{2A^{3/2}}(r^{2}g_{rr}-A-g^{(0)ab}g_{ra}g_{rb})+\mathcal{O}(r^{-3}), \\
n^{a} & =\dfrac{\sqrt{A}}{r}g^{ra}\left[1+\dfrac{1}{2A}(r^{2}g_{rr}-A-g^{(0)bc}g_{rb}g_{rc})\right]+\mathcal{O}(r^{-6}). \tag{C.3}\label{eq:slow-radial-normal}
\end{align}$$

The induced metric is given by

$$\begin{align}
\gamma _{rr} & =g_{rr}-\dfrac{1}{g^{rr}}=r^{-2}g^{(0)ab}g_{ra}g_{rb}+\mathcal{O}(r^{-6}), \\
\gamma _{ra} & =g_{ra}, \\
\gamma _{ab} & =g_{ab}. \tag{C.4}\label{eq:slow-induced}
\end{align}$$

For the projection onto $\displaystyle{\Gamma _{r}}$, we have

$$\begin{align}
\gamma ^{r}_{~\mu} & =0,\qquad \gamma ^{a}_{~b}=\delta ^{a}_{~b}, \\
\gamma ^{a}_{~r} & =r^{-2}g^{(0)ab}g_{rb}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})g_{rb}+\mathcal{O}(r^{-7}). \tag{C.5}\label{eq:slow-projector}
\end{align}$$

The inverse induced metric is given by

$$\begin{align}
\gamma ^{r\mu} & =0, \\
\gamma ^{ab} & =r^{-2}g^{(0)ab}-r^{-4}g^{(0)ac}g^{(0)bd}(g_{cd}-r^{2}g^{(0)}_{cd})+\mathcal{O}(r^{-6}). \tag{C.6}\label{eq:slow-induced-inverse}
\end{align}$$

The induced volume element is given by

$$\begin{align}
\sqrt{-\gamma} & =r^{2}\sqrt{-g^{(0)}}\left[1+\dfrac{1}{2r^{2}}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab})+\mathcal{O}(r^{-4})\right]. \tag{C.7}\label{eq:slow-induced-volume}
\end{align}$$

Substituting $\eqref{eq:slow-radial-normal}$ into $\eqref{eq:radial-split}$, we obtain

$$\begin{align}
K^{\Gamma}_{ab} & =\dfrac{r^{2}}{\sqrt{A}}g^{(0)}_{ab}+\dfrac{r}{2\sqrt{A}}\partial _{r}(g_{ab}-r^{2}g^{(0)}_{ab})-\dfrac{r}{2\sqrt{A}}(D^{(0)}_{a}g_{rb}+D^{(0)}_{b}g_{ra}) \\
 & -\dfrac{r^{2}}{2A^{3/2}}g^{(0)}_{ab}(r^{2}g_{rr}-A-g^{(0)cd}g_{rc}g_{rd})+\mathcal{O}(r^{-2}), \\
K^{\Gamma} & =\dfrac{2}{\sqrt{A}}+\dfrac{r}{2\sqrt{A}}g^{(0)ab}\partial _{r}(r^{-2}g_{ab})-\dfrac{1}{r\sqrt{A}}g^{(0)ab}D^{(0)}_{a}g_{rb} \\
 & -\dfrac{1}{A^{3/2}}(r^{2}g_{rr}-A-g^{(0)ab}g_{ra}g_{rb})+\mathcal{O}(r^{-4}). \tag{C.8}\label{eq:slow-extrinsic}
\end{align}$$

Raising an index and computing the intrinsic curvature, we have

$$\begin{align}
K^{\Gamma a}_{~b} & =\dfrac{1}{\sqrt{A}}\gamma ^{a}_{~b}+\mathcal{O}(r^{-2}), \\
R^{\Gamma} & =r^{-2}R^{(0)}+\mathcal{O}(r^{-4}). \tag{C.9}\label{eq:slow-geometry}
\end{align}$$

On a Cauchy surface, we obtain from $\eqref{eq:cauchy-normal}$

$$\begin{align}
\tau ^{r} & =\dfrac{rg^{(0)ta}g_{ra}}{A\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-2}), \\
\tau ^{a} & =-\dfrac{g^{(0)at}}{r\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-3}). \tag{C.10}\label{eq:slow-time-normal}
\end{align}$$

The induced metric is given by

$$\begin{align}
\sigma _{rr} & =\dfrac{A}{r^{2}}+\mathcal{O}(r^{-4}), \\
\sigma _{r\varphi} & =\mathcal{O}(r^{-1}), \\
\sigma _{\varphi\varphi} & =r^{2}g^{(0)}_{\varphi\varphi}+\mathcal{O}(r^{0}). \tag{C.11}\label{eq:slow-sigma}
\end{align}$$

For the inverse metric on $\displaystyle{\Sigma}$, we obtain

$$\begin{align}
\sigma ^{rr} & =\dfrac{r^{2}}{A}-\dfrac{r^{2}}{A^{2}}\left(r^{2}g_{rr}-A-\dfrac{g_{r\varphi}^{2}}{g^{(0)}_{\varphi\varphi}}\right)+\mathcal{O}(r^{-2}), \\
\sigma ^{r\varphi} & =-\dfrac{g_{r\varphi}}{Ag^{(0)}_{\varphi\varphi}}\left[1-\dfrac{r^{2}g_{rr}-A}{A}-\dfrac{g_{\varphi\varphi}-r^{2}g^{(0)}_{\varphi\varphi}}{r^{2}g^{(0)}_{\varphi\varphi}}+\dfrac{g_{r\varphi}^{2}}{Ag^{(0)}_{\varphi\varphi}}\right]+\mathcal{O}(r^{-5}), \\
\sigma ^{\varphi\varphi} & =\dfrac{1}{r^{2}g^{(0)}_{\varphi\varphi}}-\dfrac{g_{\varphi\varphi}-r^{2}g^{(0)}_{\varphi\varphi}}{r^{4}(g^{(0)}_{\varphi\varphi})^{2}}+\dfrac{g_{r\varphi}^{2}}{r^{2}A(g^{(0)}_{\varphi\varphi})^{2}}+\mathcal{O}(r^{-6}). \tag{C.12}\label{eq:slow-sigma-inverse}
\end{align}$$

The volume element is given by

$$\begin{align}
\sqrt{\sigma} & =\sqrt{Ag^{(0)}_{\varphi\varphi}}\left[1+\dfrac{r^{2}g_{rr}-A}{2A}+\dfrac{g_{\varphi\varphi}-r^{2}g^{(0)}_{\varphi\varphi}}{2r^{2}g^{(0)}_{\varphi\varphi}}-\dfrac{g_{r\varphi}^{2}}{2Ag^{(0)}_{\varphi\varphi}}+\mathcal{O}(r^{-4})\right]. \tag{C.13}\label{eq:slow-sigma-volume}
\end{align}$$

For the Ricci scalar, we have

$$\begin{align}
R^{\Sigma} & =-(r\partial _{r}+2)\left[\dfrac{1}{A}+\dfrac{r}{g^{(0)}_{\varphi\varphi}}\partial _{r}(r^{-2}g_{\varphi\varphi})-(r^{2}g_{rr}-A)+\dfrac{g_{r\varphi}^{2}}{g^{(0)}_{\varphi\varphi}}\right. \\
 & \hspace{25mm}\left.-\dfrac{2}{r\sqrt{g^{(0)}_{\varphi\varphi}}}\partial _{\varphi}\left(\dfrac{g_{r\varphi}}{\sqrt{g^{(0)}_{\varphi\varphi}}}\right)\right]+o(r^{-2}) \\
 & =-(r\partial _{r}+2)\dfrac{1}{A}+o(r^{-2}). \tag{C.14}\label{eq:slow-alpha-slice}
\end{align}$$

In the last line we used $\eqref{eq:big-o}$, since all the terms in brackets except $\displaystyle{1/A}$ are $\displaystyle{\mathcal{O}(r^{-2})}$.

For the extrinsic curvature, we obtain

$$\begin{align}
r^{2}K^{\Sigma}_{rr} & =(r\partial _{r}+1)\dfrac{g^{(0)ta}g_{ra}}{\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-1-2\Delta})=o(r^{-1}), \\
K^{\Sigma}_{r\varphi} & =\mathcal{O}(r^{-2}), \\
\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}} & =\dfrac{g^{(0)ta}g_{ra}}{A\sqrt{-g^{(0)tt}}}+\dfrac{\Gamma ^{(0)}{}^{t}_{~\varphi\varphi}}{rg^{(0)}_{\varphi\varphi}\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-3}), \\
K^{\Sigma} & =\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}}+o(r^{-1}). \tag{C.15}\label{eq:slow-slice-curvature}
\end{align}$$

Finally, on $\displaystyle{\partial\Sigma _{r}}$, we have

$$\begin{align}
\tau ^{(1)a} & =-\dfrac{g^{(0)at}}{r\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-3}), \\
\sinh\eta & =\dfrac{g^{(0)ta}g_{ra}}{\sqrt{A}\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-3}), \\
\sqrt{h} & =r\sqrt{g^{(0)}_{\varphi\varphi}}+\dfrac{g_{\varphi\varphi}-r^{2}g^{(0)}_{\varphi\varphi}}{2r\sqrt{g^{(0)}_{\varphi\varphi}}}+\mathcal{O}(r^{-3}). \tag{C.16}\label{eq:slow-cut-geometry}
\end{align}$$

The extrinsic curvature of $\displaystyle{\partial\Sigma _{r}}$ within $\displaystyle{\Gamma _{r}}$ is given by

$$\begin{align}
K^{H} & =\dfrac{\Gamma ^{(0)}{}^{t}_{~\varphi\varphi}}{rg^{(0)}_{\varphi\varphi}\sqrt{-g^{(0)tt}}}+\mathcal{O}(r^{-3}). \tag{C.17}\label{eq:slow-joint-curvature}
\end{align}$$

### C.2. Finiteness of the Action

We first compute $\displaystyle{\mathcal{T}^{a}_{~b}}$ in $\eqref{eq:slow-coefficients}$. Unless otherwise specified, we evaluate $\displaystyle{U_{N}}$ and its derivatives at $\displaystyle{\sqrt{8\pi G}\phi}$. By $\eqref{eq:counterterm}$ and $\eqref{eq:counterterm-density}$,

$$\begin{align}
1+U_{N} & =\dfrac{1}{\sqrt{A}}+\mathcal{O}(r^{-2}). \tag{C.18}\label{eq:slow-counterterm-value}
\end{align}$$

Substituting $\eqref{eq:slow-geometry}$, we obtain

$$\begin{align}
8\pi G\mathcal{T}^{a}_{~b} & =(K^{\Gamma}-1-U_{N})\gamma ^{a}_{~b}-K^{\Gamma a}_{~b} \\
 & =\left(\dfrac{1}{\sqrt{A}}-1-U_{N}\right)\gamma ^{a}_{~b}+\mathcal{O}(r^{-2})=\mathcal{O}(r^{-2}). \tag{C.19}\label{eq:slow-stress}
\end{align}$$

For $\displaystyle{F_{\phi}}$, we obtain from $\eqref{eq:radial-polynomials}$ and $\eqref{eq:slow-radial-normal}$

$$\begin{align}
n^{\mu}\nabla _{\mu}\phi & =\dfrac{r}{\sqrt{A}}\partial _{r}\phi+\mathcal{O}(r^{-2-\Delta}) \\
 & =-\dfrac{\Delta xC'}{\sqrt{8\pi G}\sqrt{A}}-(2-\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}). \tag{C.20}\label{eq:slow-scalar-normal}
\end{align}$$

Differentiating $\eqref{eq:counterterm}$ with respect to $\displaystyle{x}$ and using $\eqref{eq:logarithmic-derivative}$, we obtain

$$\begin{align}
U_{N}'(C)C' & =-\dfrac{1}{2\sqrt{A}}\dfrac{A'}{A}+\mathcal{O}(x^{2N+1}) \\
 & =\dfrac{\Delta x(C')^{2}}{\sqrt{A}}+\mathcal{O}(x^{2N+1}). \tag{C.21}\label{eq:counterterm-derivative}
\end{align}$$

Since $\displaystyle{C'(0)=1}$, we have $\displaystyle{U_{N}''(0)=\Delta}$. Using $\displaystyle{(2N+1)\Delta>2-\Delta}$, we obtain

$$\begin{align}
\dfrac{U_{N}'}{\sqrt{8\pi G}} & =\dfrac{U_{N}'(C)}{\sqrt{8\pi G}}+U_{N}''(C)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}) \\
 & =\dfrac{\Delta xC'}{\sqrt{8\pi G}\sqrt{A}}+\Delta\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}). \tag{C.22}\label{eq:slow-scalar-counterterm}
\end{align}$$

Thus

$$\begin{align}
F_{\phi} & =-n^{\mu}\nabla _{\mu}\phi-\dfrac{U_{N}'}{\sqrt{8\pi G}} \\
 & =(2-2\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}). \tag{C.23}\label{eq:slow-scalar-flux}
\end{align}$$

Substituting $\eqref{eq:counterterm}$ and $\eqref{eq:counterterm-derivative}$ into the first equation of $\eqref{eq:matching}$, we obtain

$$\begin{align}
2(1+U_{N}(C))^{2}-(U_{N}'(C))^{2} & =\dfrac{2-\Delta^{2}x^{2}(C')^{2}}{A}+\mathcal{O}(x^{2N+2}) \\
 & =2-\Delta(\Delta-2)C^{2}+\mathcal{O}(x^{2N+2}). \tag{C.24}\label{eq:square-matching}
\end{align}$$

Since $\displaystyle{C(x)=x+\mathcal{O}(x^{3})}$ has a local inverse at zero,

$$\begin{align}
2-2(1+U_{N}(z))^{2}+(U_{N}'(z))^{2}-\Delta(\Delta-2)z^{2} & =\mathcal{O}(z^{2N+2}). \tag{C.25}\label{eq:polynomial-identity}
\end{align}$$

We take $\displaystyle{f=1+U_{N}}$ in $\eqref{eq:surface-identity}$. Combining the counterterm with $\eqref{eq:bare-shell}$ and completing the squares, we have

$$\begin{align}
 & (K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}-2(1+U_{N})K^{\Gamma} \\
= & (8\pi G)^{2}\left((\mathcal{T}^{a}_{~a})^{2}-\mathcal{T}^{ab}\mathcal{T}_{ab}\right)-2(1+U_{N})^{2}, \\
 & -8\pi G(n^{\mu}\nabla _{\mu}\phi)^{2}-2n^{\mu}\nabla _{\mu}U_{N} \\
= & -8\pi G F_{\phi}^{2}+(U_{N}')^{2}. \tag{C.26}\label{eq:slow-squares}
\end{align}$$

Substituting into $\eqref{eq:slow-action}$, we obtain

$$\begin{align}
S_{r_{\infty}}-S_{r_{0}} & =\dfrac{1}{16\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{-g}\left[R^{\Gamma}+(8\pi G)^{2}\left((\mathcal{T}^{a}_{~a})^{2}-\mathcal{T}^{ab}\mathcal{T}_{ab}\right)\right. \\
 & \hspace{9mm}\left.-8\pi G(F_{\phi}^{2}+D_{a}\phi D^{a}\phi)+2-2(1+U_{N})^{2}+(U_{N}')^{2}-8\pi G\Delta(\Delta-2)\phi^{2}\right] \\
 & +\dfrac{1}{8\pi G}\int _{r_{0}}^{r_{\infty}}\mathrm{d}r\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{h}}{\sqrt{g^{rr}}}\left[\eta h^{ab}K^{\Gamma}_{ab}-(1+U_{N})\tanh\eta\right. \\
 & \hspace{9mm}\left.-(1-\eta\tanh\eta)K^{H}\right]. \tag{C.27}\label{eq:slow-completed-action}
\end{align}$$

For the curvature terms, we obtain from $\eqref{eq:cylinder}$

$$\begin{align}
 & \int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{-g}\,R^{\Gamma}-2\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\dfrac{\sqrt{h}}{\sqrt{g^{rr}}}K^{H} \\
= & \int _{\Gamma _{r}}\mathrm{d}^{2}x\sqrt{-\gamma}\,R^{\Gamma}\left(\dfrac{1}{\sqrt{g^{rr}}}-\dfrac{1}{r}\right) \\
 & -2\int _{\partial\Sigma _{f,r}-\partial\Sigma _{i,r}}\mathrm{d}\varphi\sqrt{h}\,K^{H}\left(\dfrac{1}{\sqrt{g^{rr}}}-\dfrac{1}{r}\right) \\
= & \mathcal{O}(r^{-1-2\Delta}), \tag{C.28}\label{eq:curvature-weights}
\end{align}$$

where we used $\displaystyle{1/\sqrt{g^{rr}}-1/r=(\sqrt{A}-1)/r+\mathcal{O}(r^{-3})=\mathcal{O}(r^{-1-2\Delta})}$.

For the remaining terms on $\displaystyle{\Gamma _{r}}$, $\eqref{eq:slow-stress}$, $\eqref{eq:slow-scalar-flux}$ and $\eqref{eq:polynomial-identity}$ give

$$\begin{align}
(\mathcal{T}^{a}_{~a})^{2}-\mathcal{T}^{ab}\mathcal{T}_{ab} & =\mathcal{O}(r^{-4}), \\
F_{\phi}^{2} & =\mathcal{O}(r^{-4+2\Delta}), \\
D_{a}\phi D^{a}\phi & =\mathcal{O}(r^{-2-2\Delta}), \\
2-2(1+U_{N})^{2}+(U_{N}')^{2}-8\pi G\Delta(\Delta-2)\phi^{2} & =\mathcal{O}(r^{-2(N+1)\Delta}). \tag{C.29}\label{eq:slow-action-orders}
\end{align}$$

Since $\displaystyle{(N+1)\Delta>1}$, each of these terms multiplied by $\displaystyle{\sqrt{-g}}$ is $\displaystyle{o(r^{-1})}$.

On $\displaystyle{\partial\Sigma _{r}}$, we have

$$\begin{align}
 & \eta h^{ab}K^{\Gamma}_{ab}-(1+U_{N})\tanh\eta+\eta\tanh\eta K^{H} \\
= & \eta\left(\dfrac{K^{\Gamma}_{\varphi\varphi}}{g_{\varphi\varphi}}-1-U_{N}\right)+(1+U_{N})(\eta-\tanh\eta)+\eta\tanh\eta K^{H} \\
= & \mathcal{O}(r^{-3}). \tag{C.30}\label{eq:slow-action-cut}
\end{align}$$

Since $\displaystyle{\sqrt{h}/\sqrt{g^{rr}}=\mathcal{O}(r^{0})}$, the radial integral in $\eqref{eq:slow-completed-action}$ converges by $\eqref{eq:little-o}$.

### C.3. Finiteness of the Variation of the Action and the Pre-Symplectic Form

We first compute the terms proportional to $\displaystyle{\delta\phi}$ in $\eqref{eq:slow-variation}$. Differentiating $\eqref{eq:polynomial-identity}$ with respect to $\displaystyle{z}$, we obtain

$$\begin{align}
U_{N}'(z)U_{N}''(z)-2(1+U_{N}(z))U_{N}'(z)-\Delta(\Delta-2)z & =\mathcal{O}(z^{2N+1}). \tag{C.31}\label{eq:slow-polynomial-derivative}
\end{align}$$

Substituting $\eqref{eq:slow-coefficients}$ into $\eqref{eq:scalar-normal}$ and using $\displaystyle{K^{\Gamma}=2(1+U_{N})+\mathcal{O}(r^{-2})}$, we obtain

$$\begin{align}
E_{\phi} & =\dfrac{1}{\sqrt{8\pi G}}\left[U_{N}'U_{N}''-2(1+U_{N})U_{N}'-\sqrt{8\pi G}\Delta(\Delta-2)\phi\right] \\
 & -(n^{\mu}\nabla _{\mu}+2(1+U_{N})-U_{N}'')F_{\phi}+\mathcal{O}(r^{-2-\Delta}) \\
 & =-(r\partial _{r}+2-\Delta)F_{\phi}+\mathcal{O}(r^{-(2N+1)\Delta})+\mathcal{O}(r^{-2-\Delta}) \\
 & =o(r^{-(2-\Delta)}). \tag{C.32}\label{eq:scalar-residual-order}
\end{align}$$

In the last line we used $\eqref{eq:slow-scalar-flux}$ and $\displaystyle{(2N+1)\Delta>2-\Delta}$. Thus

$$\begin{align}
\sqrt{-g}\,E_{\phi}\delta\phi & =o(r^{-1}), \\
\sqrt{-\gamma}\,F_{\phi}\delta\phi & =(2-2\Delta)\sqrt{-g^{(0)}}\chi\delta\psi+o(r^{0}). \tag{C.33}\label{eq:slow-surface-limit}
\end{align}$$

For the gravitational terms, substituting $\eqref{eq:slow-geometry}$ and $\eqref{eq:slow-counterterm-value}$ into $\eqref{eq:hypersurface-constraints}$, we obtain

$$\begin{align}
G_{\mu\nu}n^{\mu}n^{\nu} & =\dfrac{1}{2}\left[(K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}-R^{\Gamma}\right] \\
 & =(1+U_{N})^{2}+\mathcal{O}(r^{-2}), \\
G_{\mu a}n^{\mu} & =D_{b}K^{\Gamma b}_{~a}-D_{a}K^{\Gamma}=-D_{a}U_{N}+\mathcal{O}(r^{-2}). \tag{C.34}\label{eq:slow-einstein-normal}
\end{align}$$

For the tangential components, the Gauss and Ricci equations give

$$\begin{align}
\gamma ^{a\mu}R_{\mu b} & =-\left[2(1+U_{N})^{2}+n^{\mu}\nabla _{\mu}U_{N}\right]\gamma ^{a}_{~b}+\mathcal{O}(r^{-2}), \\
R & =-6(1+U_{N})^{2}-4n^{\mu}\nabla _{\mu}U_{N}+\mathcal{O}(r^{-2}). \tag{C.35}\label{eq:slow-ricci}
\end{align}$$

Thus

$$\begin{align}
\gamma ^{a\mu}G_{\mu b} & =\left[(1+U_{N})^{2}+n^{\mu}\nabla _{\mu}U_{N}\right]\gamma ^{a}_{~b}+\mathcal{O}(r^{-2}). \tag{C.36}\label{eq:slow-einstein}
\end{align}$$

By $\eqref{eq:slow-coefficients}$ and $\eqref{eq:slow-scalar-flux}$,

$$\begin{align}
n^{\mu}\nabla _{\mu}U_{N} & =-(U_{N}')^{2}-\sqrt{8\pi G}\,U_{N}'F_{\phi}=-(U_{N}')^{2}+\mathcal{O}(r^{-2}), \\
8\pi G(n^{\mu}\nabla _{\mu}\phi)^{2} & =(U_{N}'+\sqrt{8\pi G}F_{\phi})^{2}=(U_{N}')^{2}+\mathcal{O}(r^{-2}). \tag{C.37}\label{eq:counterterm-order}
\end{align}$$

Substituting into $\eqref{eq:coefficients}$ and using $\eqref{eq:polynomial-identity}$, we obtain

$$\begin{align}
8\pi G T_{\mu\nu}n^{\mu}n^{\nu} & =\dfrac{1}{2}\left[(U_{N}')^{2}-8\pi G\Delta(\Delta-2)\phi^{2}\right]+\mathcal{O}(r^{-2}) \\
 & =(1+U_{N})^{2}-1+\mathcal{O}(r^{-2}), \\
8\pi G T_{\mu a}n^{\mu} & =-D_{a}U_{N}-8\pi G F_{\phi}D_{a}\phi=-D_{a}U_{N}+\mathcal{O}(r^{-2}), \\
8\pi G\gamma ^{a\mu}T_{\mu b} & =-\dfrac{1}{2}\left[(U_{N}')^{2}+8\pi G\Delta(\Delta-2)\phi^{2}\right]\gamma ^{a}_{~b}+\mathcal{O}(r^{-2}) \\
 & =\left[(1+U_{N})^{2}-1+n^{\mu}\nabla _{\mu}U_{N}\right]\gamma ^{a}_{~b}+\mathcal{O}(r^{-2}). \tag{C.38}\label{eq:slow-matter}
\end{align}$$

Thus $\displaystyle{n_{\mu}n_{\nu}E_{g}^{\mu\nu}}$, $\displaystyle{n_{\mu}\gamma _{a\nu}E_{g}^{\mu\nu}}$ and $\displaystyle{\gamma ^{a}_{~\mu}\gamma _{b\nu}E_{g}^{\mu\nu}}$ are all $\displaystyle{\mathcal{O}(r^{-2})}$. In the coordinates $\displaystyle{(r,t,\varphi)}$, we have

$$\begin{align}
E_{g}^{rr} & =\mathcal{O}(r^{0}), \\
E_{g}^{ra} & =\mathcal{O}(r^{-3}), \\
E_{g}^{ab} & =\mathcal{O}(r^{-4}). \tag{C.39}\label{eq:slow-gravity-components}
\end{align}$$

Since $\displaystyle{\delta g_{rr}=\mathcal{O}(r^{-2-2\Delta})}$, $\displaystyle{\delta g_{ra}=\mathcal{O}(r^{-1})}$ and $\displaystyle{\delta g_{ab}=\mathcal{O}(r^{0})}$, we obtain

$$\begin{align}
\sqrt{-g}\,E_{g}^{\mu\nu}\delta g_{\mu\nu} & =\mathcal{O}(r^{-1-2\Delta}), \\
\dfrac{1}{2}\sqrt{-\gamma}\,\mathcal{T}^{ab}\delta\gamma _{ab} & =\mathcal{O}(r^{-2}). \tag{C.40}\label{eq:slow-gravity-orders}
\end{align}$$

Thus the bulk and timelike boundary integrals in $\eqref{eq:slow-variation}$ have separate finite limits off-shell.

We next compute the pre-symplectic potential in $\eqref{eq:coefficients}$. By $\eqref{eq:slow-sigma}$ and $\eqref{eq:slow-slice-curvature}$,

$$\begin{align}
 & \sqrt{\sigma}(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta\sigma _{ij} \\
= & -\dfrac{1}{\sqrt{\sigma}}\left(K^{\Sigma}_{\varphi\varphi}\delta g_{rr}-2K^{\Sigma}_{r\varphi}\delta g_{r\varphi}+K^{\Sigma}_{rr}\delta g_{\varphi\varphi}\right) \\
= & \mathcal{O}(r^{-1-2\Delta}). \tag{C.41}\label{eq:slow-potential-orders}
\end{align}$$

For the scalar term, $\eqref{eq:slow-time-normal}$ gives

$$\begin{align}
\sqrt{\sigma}\,\tau ^{\mu}\nabla _{\mu}\phi\,\delta\phi & =\sqrt{\sigma}\left(\tau ^{r}\partial _{r}\phi+\tau ^{a}\partial _{a}\phi\right)\delta\phi=\mathcal{O}(r^{-1-2\Delta}). \tag{C.42}\label{eq:slow-potential-scalar}
\end{align}$$

On $\displaystyle{\partial\Sigma _{r}}$, we have

$$\begin{align}
\eta\delta\sqrt{h} & =\dfrac{\eta}{2\sqrt{h}}\delta g_{\varphi\varphi}=\mathcal{O}(r^{-2}). \tag{C.43}\label{eq:slow-potential-cut}
\end{align}$$

Thus $\displaystyle{\theta|_{\Sigma}}$ is finite, and so is $\displaystyle{\lim_{r_{\infty}\to\infty}\delta S_{r_{\infty}}}$ by $\eqref{eq:slow-variation}$. Taking a variation at fixed $\displaystyle{r_{\infty}}$, we obtain for the integrands in $\eqref{eq:canonical-omega}$

$$\begin{align}
\delta\left[\sqrt{\sigma}(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\right]\wedge\delta\sigma _{ij} & =\mathcal{O}(r^{-1-2\Delta}), \\
\delta(\sqrt{\sigma}\,\tau ^{\mu}\nabla _{\mu}\phi)\wedge\delta\phi & =\mathcal{O}(r^{-1-2\Delta}), \\
\delta\eta\wedge\delta\sqrt{h} & =\mathcal{O}(r^{-2}). \tag{C.44}\label{eq:slow-omega-orders}
\end{align}$$

After removing the regulator and pulling back to $\displaystyle{\tilde{\mathcal{P}}}$, we obtain the finite pre-symplectic form $\eqref{eq:slow-omega}$.

### C.4. Finiteness of the Variation of the Action Under Asymptotic Symmetries

For the generators $\eqref{eq:slow-generators}$, we obtain from $\eqref{eq:slow-radial-normal}$ and $\eqref{eq:slow-projector}$

$$\begin{align}
n_{\mu}\xi ^{\mu} & =\dfrac{\xi ^{r}}{\sqrt{g^{rr}}}=-\dfrac{\sqrt{A}}{2}D^{(0)}_{a}\xi ^{(0)a}+\mathcal{O}(r^{-2}), \\
\gamma ^{a}_{~\mu}\xi ^{\mu} & =\xi ^{(0)a}+\mathcal{O}(r^{-2}). \tag{C.45}\label{eq:slow-generator-projection}
\end{align}$$

Substituting $\eqref{eq:slow-geometry}$ and $\eqref{eq:slow-action-orders}$ into the expression for $\displaystyle{\beta _{\xi}|_{\Gamma _{r_{\infty}}}}$ in $\eqref{eq:slow-alpha-beta}$, we obtain

$$\begin{align}
\beta _{\xi}|_{\Gamma _{r_{\infty}}} & =\dfrac{1}{16\pi G}\int _{\Gamma _{r_{\infty}}}\mathrm{d}^{2}x\sqrt{-\gamma}\,n_{\mu}\xi ^{\mu}\left[R^{\Gamma}+o(r_{\infty}^{-2})\right] \\
 & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{-g^{(0)}}D^{(0)}_{a}\xi ^{(0)a}R^{(0)}+o(r_{\infty}^{0}). \tag{C.46}\label{eq:slow-anomaly-limit}
\end{align}$$

Since $\displaystyle{g^{(0)}_{ab}}$ and $\displaystyle{\xi ^{\mu}}$ are fixed, $\displaystyle{\delta\beta _{\xi}|_{\Gamma}=0}$.

We next compute the terms on $\displaystyle{\Sigma _{r}}$ in $\displaystyle{\alpha _{\xi}|_{\Sigma _{r}}}$. By $\eqref{eq:slow-counterterm-value}$ and $\eqref{eq:big-o}$,

$$\begin{align}
(r\partial _{r}+2)\left[\dfrac{1}{A}-(1+U_{N})^{2}\right] & =o(r^{-2}). \tag{C.47}\label{eq:slow-alpha-weight}
\end{align}$$

Using $\displaystyle{n^{r}=r(1+U_{N})+\mathcal{O}(r^{-1})}$ and $\displaystyle{n^{a}\partial _{a}U_{N}=\mathcal{O}(r^{-2-2\Delta})}$ in $\eqref{eq:slow-alpha-slice}$, we obtain

$$\begin{align}
R^{\Sigma} & =-(r\partial _{r}+2)(1+U_{N})^{2}+o(r^{-2}) \\
 & =-2(1+U_{N})^{2}-2n^{\mu}\nabla _{\mu}U_{N}+o(r^{-2}). \tag{C.48}\label{eq:slow-alpha-curvature}
\end{align}$$

For the extrinsic curvature, $\eqref{eq:slow-slice-curvature}$ gives

$$\begin{align}
K^{\Sigma}_{ij}K^{\Sigma ij}-(K^{\Sigma})^{2} & =-2\dfrac{K^{\Sigma}_{rr}K^{\Sigma}_{\varphi\varphi}-(K^{\Sigma}_{r\varphi})^{2}}{\det\sigma}=o(r^{-2}). \tag{C.49}\label{eq:slow-alpha-extrinsic}
\end{align}$$

Completing the square as in $\eqref{eq:slow-squares}$, we have

$$\begin{align}
 & \sqrt{\sigma}\,\tau _{\mu}\xi ^{\mu}\left[R^{\Sigma}+K^{\Sigma}_{ij}K^{\Sigma ij}-(K^{\Sigma})^{2}+2-8\pi G\left(\nabla _{\mu}\phi\nabla ^{\mu}\phi+\Delta(\Delta-2)\phi^{2}\right)\right] \\
= & -\sqrt{-g}\,\xi ^{t}\left[2-2(1+U_{N})^{2}+(U_{N}')^{2}-8\pi G\Delta(\Delta-2)\phi^{2}\right. \\
 & \left.-8\pi G(F_{\phi}^{2}+D_{a}\phi D^{a}\phi)\right]+o(r^{-1}) \\
= & o(r^{-1}), \tag{C.50}\label{eq:slow-alpha-square}
\end{align}$$

where the last equality follows from $\eqref{eq:slow-action-orders}$.

On $\displaystyle{\partial\Sigma _{r}}$, we obtain from $\eqref{eq:slow-stress}$ and $\eqref{eq:slow-generator-projection}$

$$\begin{align}
\sqrt{h}\,\tau ^{(1)a}\mathcal{T}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu} & =\sqrt{h}\,\tau ^{(1)a}\mathcal{T}_{ab}\xi ^{(0)b}+\mathcal{O}(r^{-2})=\mathcal{O}(r^{0}). \tag{C.51}\label{eq:slow-alpha-stress}
\end{align}$$

By $\eqref{eq:inverse-boost}$ and $\eqref{eq:slow-sigma-inverse}$,

$$\begin{align}
n^{(1)}_{\mu}\xi ^{\mu} & =\cosh\eta\,n_{\mu}\xi ^{\mu}+\sinh\eta\,\tau ^{(1)}_{\mu}\xi ^{\mu}=\mathcal{O}(r^{0}), \\
n^{(1)i}K^{\Sigma}_{i\varphi} & =\dfrac{\sigma ^{rr}K^{\Sigma}_{r\varphi}+\sigma ^{r\varphi}K^{\Sigma}_{\varphi\varphi}}{\sqrt{\sigma ^{rr}}}=\mathcal{O}(r^{-1}). \tag{C.52}\label{eq:slow-alpha-normal}
\end{align}$$

Thus

$$\begin{align}
 & \sqrt{h}\,n^{(1)\mu}(K^{\Sigma}_{\mu\nu}-K^{\Sigma}\sigma _{\mu\nu})\xi ^{\nu} \\
= & \dfrac{\xi _{\varphi}}{\sqrt{h}}n^{(1)i}K^{\Sigma}_{i\varphi}-\sqrt{h}\,n^{(1)}_{\mu}\xi ^{\mu}\dfrac{K^{\Sigma}_{\varphi\varphi}}{g_{\varphi\varphi}}=\mathcal{O}(r^{0}). \tag{C.53}\label{eq:slow-alpha-boundary}
\end{align}$$

Finally, since $\displaystyle{\mathcal{L}_{\xi}g_{\varphi\varphi}=\mathcal{O}(r^{0})}$, we have

$$\begin{align}
\eta X_{\xi}\cdot\delta\sqrt{h} & =\dfrac{\eta}{2\sqrt{h}}\mathcal{L}_{\xi}g_{\varphi\varphi}=\mathcal{O}(r^{-2}). \tag{C.54}\label{eq:slow-alpha-corner}
\end{align}$$

Thus the bulk and boundary contributions to $\displaystyle{\alpha _{\xi}|_{\Sigma _{r}}}$ have separate finite limits by $\eqref{eq:little-o}$ and $\eqref{eq:big-o}$.

## Appendix D. Variations of Geometric Quantities

### D.1. Variations of the Metric and the Unit Normals

By $\eqref{eq:radial-normal}$ and $\eqref{eq:cauchy-normal}$, we have

$$\begin{align}
\delta g^{\mu\nu} & =-g^{\mu\rho}g^{\nu\sigma}\delta g_{\rho\sigma}, \\
\delta n_{\mu} & =\dfrac{1}{2}n_{\mu}n^{\rho}n^{\sigma}\delta g_{\rho\sigma}, \\
\delta\tau _{\mu} & =-\dfrac{1}{2}\tau _{\mu}\tau ^{\rho}\tau ^{\sigma}\delta g_{\rho\sigma}, \\
\delta n^{\mu} & =-g^{\mu\rho}n^{\sigma}\delta g_{\rho\sigma}+\dfrac{1}{2}n^{\mu}n^{\rho}n^{\sigma}\delta g_{\rho\sigma}, \\
\delta\tau ^{\mu} & =-g^{\mu\rho}\tau ^{\sigma}\delta g_{\rho\sigma}-\dfrac{1}{2}\tau ^{\mu}\tau ^{\rho}\tau ^{\sigma}\delta g_{\rho\sigma}. \tag{D.1}\label{eq:normal-variation}
\end{align}$$

The variations of the volume elements are

$$\begin{align}
\delta\sqrt{ -g } & =\dfrac{1}{2}\sqrt{ -g }g^{\mu\nu}\delta g_{\mu\nu}, \\
\delta\sqrt{ -\gamma } & =\dfrac{1}{2}\sqrt{ -\gamma }\gamma ^{ab}\delta\gamma _{ab}, \\
\delta\sqrt{ \sigma } & =\dfrac{1}{2}\sqrt{ \sigma }\sigma ^{ij}\delta\sigma _{ij}, \\
\delta\sqrt{ h } & =\dfrac{1}{2}\sqrt{ h }h^{\mu\nu}\delta g_{\mu\nu}. \tag{D.2}\label{eq:volume-variation}
\end{align}$$

It follows that

$$\begin{align}
\delta\left(\dfrac{\sqrt{ \sigma }\tau _{\mu}}{\sqrt{ -g }}\right) & =0, \\
\delta\left(\dfrac{\sqrt{ h }\tau ^{(1)}_{[\mu}n_{\nu]}}{\sqrt{ -g }}\right) & =-\delta(\partial _{[\mu}t\,\partial _{\nu]}r)=0, \\
\delta(\sqrt{ h }\tau ^{(1)}_{a}) & =\dfrac{1}{2}\sqrt{ h }\tau ^{(1)}_{a}\gamma ^{bc}\delta\gamma _{bc}, \\
\delta(\sqrt{ h }\tau ^{(1)a}) & =\sqrt{ h }\left(\dfrac{1}{2}\tau ^{(1)a}\gamma ^{bc}-\gamma ^{ab}\tau ^{(1)c}\right)\delta\gamma _{bc}. \tag{D.3}\label{eq:normal-densities}
\end{align}$$

For fixed $\displaystyle{\xi ^{\mu}}$, we have

$$\begin{align}
\delta(n_{\mu}\xi ^{\mu}) & =\dfrac{1}{2}n_{\mu}\xi ^{\mu}n^{\rho}n^{\sigma}\delta g_{\rho\sigma}, \\
\delta(\gamma ^{a}_{~\mu}\xi ^{\mu}) & =n_{\mu}\xi ^{\mu}\gamma ^{a\rho}n^{\sigma}\delta g_{\rho\sigma}. \tag{D.4}\label{eq:projection-variation}
\end{align}$$

### D.2. Variations of the Extrinsic Curvatures and the Joint Angle

Varying $\displaystyle{K^{\Gamma}}$ and using $\eqref{eq:normal-variation}$, we obtain

$$\begin{align}
2\delta K^{\Gamma} & =2\nabla _{\mu}\delta n^{\mu}+n^{\mu}g^{\rho\sigma}\nabla _{\mu}\delta g_{\rho\sigma} \\
 & =n^{\mu}(g^{\rho\sigma}\nabla _{\mu}\delta g_{\rho\sigma}-\nabla ^{\nu}\delta g_{\mu\nu})-\nabla _{\mu}(\gamma ^{\mu\rho}n^{\sigma}\delta g_{\rho\sigma})-(\nabla ^{\rho}n^{\sigma})\delta g_{\rho\sigma} \\
 & =n^{\mu}(g^{\rho\sigma}\nabla _{\mu}\delta g_{\rho\sigma}-\nabla ^{\nu}\delta g_{\mu\nu})-K^{\Gamma ab}\delta\gamma _{ab}-D_{a}(\gamma ^{a\mu}n^{\nu}\delta g_{\mu\nu}), \tag{D.5}\label{eq:radial-trace-variation}
\end{align}$$

Similarly,

$$\begin{align}
2\delta K^{\Sigma} & =\tau ^{\mu}(g^{\rho\sigma}\nabla _{\mu}\delta g_{\rho\sigma}-\nabla ^{\nu}\delta g_{\mu\nu})-K^{\Sigma ij}\delta\sigma _{ij}-\mathscr{D}_{i}(\sigma ^{i\mu}\tau ^{\nu}\delta g_{\mu\nu}). \tag{D.6}\label{eq:slice-trace-variation}
\end{align}$$

Varying $\eqref{eq:angle}$ and using $\eqref{eq:joint-normals}$, we have

$$\begin{align}
2\delta\eta & =\dfrac{\sinh\eta(n^{\mu}n^{\nu}-\tau ^{\mu}\tau ^{\nu})-2n^{\mu}\tau ^{\nu}}{\cosh\eta}\delta g_{\mu\nu} \\
 & =-(\tau ^{(1)\mu}n^{\nu}+n^{(1)\mu}\tau ^{\nu})\delta g_{\mu\nu}. \tag{D.7}\label{eq:angle-variation}
\end{align}$$

### D.3. Variations Under Diffeomorphisms

Substituting $\displaystyle{X_{\xi}\cdot\delta g_{\mu\nu}=\nabla _{\mu}\xi _{\nu}+\nabla _{\nu}\xi _{\mu}}$ into the variations of the induced metrics, we obtain

$$\begin{align}
X_{\xi}\cdot\delta\gamma _{ab} & =D_{a}(\gamma _{b\mu}\xi ^{\mu})+D_{b}(\gamma _{a\mu}\xi ^{\mu})+2K^{\Gamma}_{ab}n_{\mu}\xi ^{\mu}, \\
X_{\xi}\cdot\delta\sigma _{ij} & =\mathscr{D}_{i}(\sigma _{j\mu}\xi ^{\mu})+\mathscr{D}_{j}(\sigma _{i\mu}\xi ^{\mu})-2K^{\Sigma}_{ij}\tau _{\mu}\xi ^{\mu}. \tag{D.8}\label{eq:induced-lie}
\end{align}$$

In Gaussian normal coordinates $\displaystyle{\mathrm{d}s^{2}=\mathrm{d}\rho ^{2}+\gamma _{ab}\mathrm{d}x^{a}\mathrm{d}x^{b}}$ for the unvaried metric, with $\displaystyle{n=\partial _{\rho}}$, we have

$$\begin{align}
2\delta K^{\Gamma}_{ab} & =\partial _{\rho}\delta g_{ab}-D_{a}\delta g_{b\rho}-D_{b}\delta g_{a\rho}-K^{\Gamma}_{ab}\delta g_{\rho\rho}, \\
X_{\xi}\cdot\delta g_{a\rho} & =\gamma _{ab}\partial _{\rho}\xi ^{b}+D_{a}\xi ^{\rho}, \qquad X_{\xi}\cdot\delta g_{\rho\rho}=2\partial _{\rho}\xi ^{\rho}. \tag{D.9}\label{eq:gaussian-variation}
\end{align}$$

The coordinates are held fixed under the variation. The terms containing $\displaystyle{\partial _{\rho}\xi ^{\mu}}$ cancel, and $\displaystyle{\partial _{\rho}K^{\Gamma}_{ab}=K^{\Gamma}_{ac}K^{\Gamma c}_{~b}-R_{a\rho b\rho}}$. Thus, raising one index and using the Gauss equation,

$$\begin{align}
X_{\xi}\cdot\delta K^{\Gamma}_{ab} & =\mathcal{L}_{\gamma \cdot \xi}K^{\Gamma}_{ab}-D_{a}D_{b}(n_{\mu}\xi ^{\mu}) +n_{\mu}\xi ^{\mu}(K^{\Gamma}_{ac}K^{\Gamma c}_{~b}-R_{a\rho b\sigma}n^{\rho}n^{\sigma}), \\
X_{\xi}\cdot\delta K^{\Gamma a}_{~b} & =\mathcal{L}_{\gamma \cdot \xi}K^{\Gamma a}_{~b}-D^{a}D_{b}(n_{\mu}\xi ^{\mu}) \\
 & +n_{\mu}\xi ^{\mu}(R^{\Gamma a}_{~b}-\gamma ^{a\mu}\gamma _{b}^{~\nu}R_{\mu\nu}-K^{\Gamma}K^{\Gamma a}_{~b}). \tag{D.10}\label{eq:curvature-ricci}
\end{align}$$

Similarly, using $\displaystyle{\mathrm{d}s^{2}=-\mathrm{d}\rho ^{2}+\sigma _{ij}\mathrm{d}x^{i}\mathrm{d}x^{j}}$ with $\displaystyle{\tau=\partial _{\rho}}$ and $\displaystyle{\xi ^{\rho}=-\tau _{\mu}\xi ^{\mu}}$, we obtain

$$\begin{align}
X_{\xi}\cdot\delta K^{\Sigma}_{ij} & =\mathcal{L}_{\sigma\cdot\xi}K^{\Sigma}_{ij}-\mathscr{D}_{i}\mathscr{D}_{j}(\tau _{\mu}\xi ^{\mu}) \\
 & -\tau _{\mu}\xi ^{\mu}(K^{\Sigma}_{ik}K^{\Sigma k}_{~j}-R_{i\rho j\sigma}\tau ^{\rho}\tau ^{\sigma}). \tag{D.11}\label{eq:slice-curvature-lie}
\end{align}$$

Taking the traces and using $\eqref{eq:induced-lie}$, we have

$$\begin{align}
X_{\xi}\cdot\delta K^{\Gamma} & =\gamma ^{a}_{~\mu}\xi ^{\mu}D_{a}K^{\Gamma}-D_{a}D^{a}(n_{\mu}\xi ^{\mu}) -n_{\mu}\xi ^{\mu}(R_{\rho\sigma}n^{\rho}n^{\sigma}+K^{\Gamma}_{ab}K^{\Gamma ab}), \\
X_{\xi}\cdot\delta K^{\Sigma} & =\sigma ^{i}_{~\mu}\xi ^{\mu}\mathscr{D}_{i}K^{\Sigma}-\mathscr{D}_{i}\mathscr{D}^{i}(\tau _{\mu}\xi ^{\mu}) +\tau _{\mu}\xi ^{\mu}(R_{\rho\sigma}\tau ^{\rho}\tau ^{\sigma}+K^{\Sigma}_{ij}K^{\Sigma ij}). \tag{D.12}\label{eq:trace-lie}
\end{align}$$

Here the contracted Gauss and Codazzi equations read

$$\begin{align}
R-2R_{\mu\nu}n^{\mu}n^{\nu} & =R^{\Gamma}-(K^{\Gamma})^{2}+K^{\Gamma}_{ab}K^{\Gamma ab}, \\
R_{\mu\nu}n^{\mu}\gamma _{b}^{~\nu} & =D_{a}K^{\Gamma a}_{~b}-D_{b}K^{\Gamma}, \\
R+2R_{\mu\nu}\tau ^{\mu}\tau ^{\nu} & =R^{\Sigma}+(K^{\Sigma})^{2}-K^{\Sigma}_{ij}K^{\Sigma ij}, \\
R_{\mu\nu}\tau ^{\mu}\sigma _{j}^{~\nu} & =\mathscr{D}_{i}K^{\Sigma i}_{~j}-\mathscr{D}_{j}K^{\Sigma}. \tag{D.13}\label{eq:hypersurface-constraints}
\end{align}$$

On $\displaystyle{\Gamma _{r_{\infty}}}$, in the coordinates of $\eqref{eq:gaussian-variation}$, we also have

$$\begin{align}
&(X_{\xi}\cdot\delta n^{\nu})\delta g_{a\nu}+n^{\nu}(\mathcal{L}_{\xi}\delta g)_{a\nu} \\
 & =\mathcal{L}_{\gamma \cdot \xi}(n^{\nu}\delta g_{a\nu})+\xi ^{\rho}\partial _{\rho}\delta g_{a\rho}+\delta g_{\rho\rho}D_{a}\xi ^{\rho}-\delta\gamma _{ab}D^{b}\xi ^{\rho}, \\
&\nabla ^{\nu}\delta g_{a\nu}-g^{\mu\nu}\nabla _{a}\delta g_{\mu\nu} \\
 & =\partial _{\rho}\delta g_{a\rho}+K^{\Gamma}\delta g_{a\rho}+D^{b}\delta\gamma _{ab}-D_{a}(\gamma ^{bc}\delta\gamma _{bc}+\delta g_{\rho\rho}). \tag{D.14}\label{eq:normal-derivatives}
\end{align}$$

Finally, by $\eqref{eq:angle-variation}$, on $\displaystyle{\partial\Sigma _{r_{\infty}}}$ we have

$$\begin{align}
\tau ^{(1)a}D_{a}(n_{\mu}\xi ^{\mu}) & =\tau ^{(1)a}K^{\Gamma}_{ab}\gamma ^{b}_{~\mu}\xi ^{\mu}+\tau ^{(1)\mu}n^{\nu}\nabla _{\mu}\xi _{\nu}, \\
n^{(1)i}\mathscr{D}_{i}(\tau _{\mu}\xi ^{\mu}) & =n^{(1)i}K^{\Sigma}_{ij}\sigma ^{j}_{~\mu}\xi ^{\mu}+n^{(1)\mu}\tau ^{\nu}\nabla _{\mu}\xi _{\nu}, \\
(\tau ^{(1)\mu}n^{\nu}+n^{(1)\mu}\tau ^{\nu})\nabla _{\mu}\xi _{\nu} & =-X_{\xi}\cdot\delta\eta. \tag{D.15}\label{eq:geo-joint-derivatives}
\end{align}$$
