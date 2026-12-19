# Minimally Coupled Scalar

## Setup

We consider the following regulated action

$$\begin{align}
S_R &=\frac{1}{16\pi G}\int_{M_R}\mathrm d^3x\sqrt{-g}(R+2) +\frac{1}{8\pi G}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma} \left(K^\Gamma-1-\frac{1}{2}\log R\,\tilde R\right)\\
&\quad-\frac{1}{8\pi G}\int_{\Sigma_{f,R}-\Sigma_{i,R}}\mathrm d^2x\sqrt{\sigma}\,K^\Sigma +\frac{1}{8\pi G}\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt h\,(\eta+\log R\,K^H)\\
&\quad-\frac{1}{2}\int_{M_R}\mathrm d^3x\sqrt{-g} \left(\nabla_\mu\phi\nabla^\mu\phi+\Delta(\Delta-2)\phi^2\right) -\frac{1}{8\pi G}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\,U(\sqrt{8\pi G}\phi),\\
U(x)&=\sum_{\substack{k\geq1\\
k\Delta<1}}a_k(\Delta)x^{2k}, \qquad 0<\Delta<1,\qquad 1/\Delta\notin\mathbb N .
\end{align}$$

The outward-pointing unit normal to $\Gamma_R$ is $n$, and the future-pointing unit normal to $\Sigma_R$ is $\tau$. The induced metrics are $\gamma_{\mu\nu}=g_{\mu\nu}-n_\mu n_\nu$ and $\sigma_{\mu\nu}=g_{\mu\nu}+\tau_\mu\tau_\nu$. At $\partial\Sigma_R=\Gamma_R\cap\Sigma_R$, the angle is $\eta=\mathrm{arsinh}(\tau\cdot n)$. The future-pointing unit normal within $\Gamma_R$ and the outward-pointing unit normal within $\Sigma_R$ satisfy

$$\begin{align}
\tau^{(1)}&=\frac{\tau-\sinh\eta\,n}{\cosh\eta},& n^{(1)}&=\frac{n+\sinh\eta\,\tau}{\cosh\eta},\\
h_{\mu\nu}&=\gamma_{\mu\nu}+\tau^{(1)}_\mu\tau^{(1)}_\nu =\sigma_{\mu\nu}-n^{(1)}_\mu n^{(1)}_\nu,& K^H&=h^{\mu\nu}\nabla_\mu\tau^{(1)}_\nu .
\end{align}$$

In global coordinates $(t,r,\varphi)$, we impose the following off-shell asymptotic conditions. The restriction of $g(\partial_r,\cdot)$ to $\Gamma_r$ denotes its pullback to the cylinder at fixed $r$.

$$\begin{align}
g(\partial_r,\partial_r) &=\frac{1}{r^2} +\sum_{\substack{k\geq1\\
k\Delta<1}} A_k(\Delta)(8\pi G)^k\psi^{2k}r^{-2-2k\Delta} +\mathcal O(r^{-4}),\\
g(\partial_r,\cdot)|_{\Gamma_r}&=\mathcal O(r^{-1}),& \gamma_{ab}&=r^2g^{(0)}_{ab}+\mathcal O(1),\\
\phi&=\sum_{\substack{k\geq0\\
(k+1)\Delta<1}} c_k(\Delta)(8\pi G)^k\psi^{2k+1}r^{-(2k+1)\Delta} +r^{-(2-\Delta)}\beta+o(r^{-(2-\Delta)}),& c_0&=1 .
\end{align}$$

The boundary coefficients are smooth functions of $(t,\varphi)$. The expansions are in pure powers with a locally finite set of exponents and can be differentiated term by term. The estimates hold uniformly on the time interval for the fields and their allowed variations. We fix $g^{(0)}_{ab}$ and allow $\psi$ and $\beta$ to vary.

For $1/2<\Delta<1$, the scalar boundary term reduces to $-\frac{\Delta}{2}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\phi^2$. In this range the original off-shell conditions can also be used,

$$\begin{align}
g(\partial_r,\partial_r)&=r^{-2}+o(r^{-3}),& g(\partial_r,\cdot)|_{\Gamma_r}&=o(r^{-1/2}),\\
\gamma_{ab}&=r^2g^{(0)}_{ab}+o(r),& \phi&=r^{-\Delta}\psi+o(r^{-1}).
\end{align}$$

In that case $\beta$ is read from the on-shell scalar expansion, and the first set of metric falloffs above gives the representatives used to evaluate the charges.

Expanding the counterterm equation

$$\begin{align}
 U'(x)^2-2(1+U(x))^2 &=-2+\Delta(\Delta-2)x^2+\mathcal O(x^{2(\lfloor1/\Delta\rfloor+1)})
\end{align}$$

through the powers retained in $U$ gives

$$\begin{align}
a_1&=\frac{\Delta}{2},\\
(k\Delta-1)a_k&= \frac{1}{2}\sum_{i=1}^{k-1}a_i a_{k-i} -\sum_{i=2}^{k-1}i(k+1-i)a_i a_{k+1-i}, \qquad k\geq2,\quad k\Delta<1.
\end{align}$$

In the representatives with $\gamma_{ab}=r^2g^{(0)}_{ab}+\mathcal O(1)$, the radial equations through the required orders are

$$\begin{align}
r\partial_r\log\big(r^2g(\partial_r,\partial_r)\big) &=16\pi G(r\partial_r\phi)^2+\mathcal O(r^{-2}),\\
\big[(r\partial_r)^2+2r\partial_r-\Delta(\Delta-2)\big]\phi &=8\pi G(r\partial_r\phi)^3 +\Delta(\Delta-2)\big[r^2g(\partial_r,\partial_r)-1\big]\phi +\mathcal O(r^{-2-\Delta}).
\end{align}$$

Equating the coefficients of the slow powers and using $A_0=c_0=1$, we obtain

$$\begin{align}
k A_k&=-\Delta\sum_{i+j+m=k-1}(2i+1)(2j+1)c_i c_j A_m, \qquad k\geq1,\quad k\Delta<1,\\
4k\Delta((k+1)\Delta-1)c_k &=\Delta(\Delta-2)\sum_{j=1}^{k}A_jc_{k-j}\\
&\quad-\Delta^3\sum_{i+j+m=k-1}(2i+1)(2j+1)(2m+1)c_i c_j c_m, \qquad k\geq1,\quad (k+1)\Delta<1.
\end{align}$$

The sums over $i+j+m=k-1$ run over nonnegative integers.

## CPS Analysis

Taking a variation of the action, we obtain

$$\begin{align}
\delta S_R&=\int_{M_R}\mathrm d^3x\sqrt{-g} (E_g^{\mu\nu}\delta g_{\mu\nu}+E_\phi\delta\phi) +\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma} (F_g^{ab}\delta\gamma_{ab}+F_\phi\delta\phi) +\theta|_{\Sigma_{f,R}}-\theta|_{\Sigma_{i,R}},
\end{align}$$

where

$$\begin{align}
E_g^{\mu\nu}&=-\frac{1}{16\pi G}(G^{\mu\nu}-g^{\mu\nu}-8\pi G T^{\mu\nu}),\\
T_{\mu\nu}&=\nabla_\mu\phi\nabla_\nu\phi-\frac{1}{2}g_{\mu\nu} (\nabla_\rho\phi\nabla^\rho\phi+\Delta(\Delta-2)\phi^2),\\
E_\phi&=\nabla^2\phi-\Delta(\Delta-2)\phi,\\
F_g^{ab}&=\frac{1}{16\pi G} \left[(K^\Gamma-1-U)\gamma^{ab}-K^{\Gamma ab}\right],\\
F_\phi&=-n^\mu\nabla_\mu\phi-\frac{U'}{\sqrt{8\pi G}},\\
\theta|_{\Sigma_R} &=\frac{1}{16\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma} (K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij} +\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\,\eta\,\delta\sqrt h\\
 &\quad+\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma}\,\tau^\mu\nabla_\mu\phi\,\delta\phi .
\end{align}$$

Here and below $U$ and $U'$ in field expressions are evaluated at $\sqrt{8\pi G}\phi$. The two Euler terms have zero total variation on the cylindrical time interval. The bulk equations are

$$\begin{align}
G^{\mu\nu}-g^{\mu\nu}&=8\pi G T^{\mu\nu},& \nabla^2\phi-\Delta(\Delta-2)\phi&=0 .
\end{align}$$

Upon imposing the bulk equations and taking the asymptotic limit, the boundary variation becomes

$$\begin{align}
\delta S|_{\Gamma,\mathrm{bulk\ eom}} &=(2-2\Delta)\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\beta\,\delta\psi .
\end{align}$$

Since $\psi$ varies freely, the boundary equation is $\beta=0$. The pre-phase space $\tilde{\mathcal P}$ consists of the smooth field configurations satisfying the asymptotic conditions, the bulk equations and $\beta=0$. The presymplectic form and the flux through the timelike boundary are

$$\begin{align}
\Omega|_{\Sigma,\tilde{\mathcal P}} &=\lim_{R\to\infty}\delta\theta|_{\Sigma_R,\tilde{\mathcal P}},\\
(2-2\Delta)\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\, \delta\beta\wedge\delta\psi\big|_{\tilde{\mathcal P}}&=0 .
\end{align}$$

Thus $\Omega|_{\Sigma_f,\tilde{\mathcal P}}=\Omega|_{\Sigma_i,\tilde{\mathcal P}}$.

## Asymptotic Symmetries

Asymptotic Killing vectors preserve the asymptotic conditions. In the representatives above their radial action and their action on the boundary coordinates are

$$\begin{align}
\xi(r)&=-r\sigma+\mathcal O(r^{-1}),& \xi^a&=\xi^{(0)a}+\mathcal O(r^{-2}),& \sigma&=\frac{1}{2}D^{(0)}_a\xi^{(0)a}.
\end{align}$$

For the weaker conditions at $1/2<\Delta<1$, the corresponding remainders can be taken as $o(1)$ in $\xi(r)$ and $o(r^{-3/2})$ in $\xi^a$. The vector on the configuration space is

$$\begin{align}
X_\xi&=\int\mathrm d^3x\left( \mathcal L_\xi g_{\mu\nu}\frac{\delta}{\delta g_{\mu\nu}} +\mathcal L_\xi\phi\frac{\delta}{\delta\phi}\right),& \delta_\xi(\cdot)&=X_\xi\cdot\delta(\cdot).
\end{align}$$

For fixed $g^{(0)}_{ab}$, the transformations of the boundary data give

$$\begin{align}
D^{(0)}_a\xi^{(0)}_b+D^{(0)}_b\xi^{(0)}_a&=2\sigma g^{(0)}_{ab},\\
\delta_\xi\psi&=\xi^{(0)a}\partial_a\psi+\Delta\sigma\psi,\\
\delta_\xi\beta&=\xi^{(0)a}\partial_a\beta+(2-\Delta)\sigma\beta .
\end{align}$$

In particular, $\delta_\xi\beta|_{\tilde{\mathcal P}}=0$. Acting with $X_\xi$ on the regulated action gives

$$\begin{align}
\delta_\xi S_R&=\alpha_\xi|_{\Sigma_{f,R}}-\alpha_\xi|_{\Sigma_{i,R}}+\beta_\xi|_{\Gamma_R},\\
\alpha_\xi|_{\Sigma_R} &=-\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma}\,\tau_\mu\xi^\mu\mathcal L -\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\tau^{(1)}_a\mu_\xi^a +X_\xi\cdot\delta B_{\Sigma,R},\\
\beta_\xi|_{\Gamma_R} &=\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\,n_\mu\xi^\mu (\mathcal V_g+\mathcal V_\phi).
\end{align}$$

Here

$$\begin{align}
\mathcal L&=\frac{R+2}{16\pi G} -\frac{1}{2}\left(\nabla_\mu\phi\nabla^\mu\phi+\Delta(\Delta-2)\phi^2\right),\\
\mu_\xi^a&=\frac{1}{8\pi G} \left[(K^\Gamma-1-U)\xi_\parallel^a-D^a(n_\mu\xi^\mu)\right],\\
B_{\Sigma,R}&=-\frac{1}{8\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma}\,K^\Sigma +\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\eta,\\
\mathcal V_g&=\frac{1}{16\pi G}\left[\tilde R+(K^\Gamma-2)^2 -(K^\Gamma_{ab}-\gamma_{ab})(K^{\Gamma ab}-\gamma^{ab})\right],\\
\mathcal V_\phi&=-\frac{1}{2}\left(n^\mu\nabla_\mu\phi+\frac{U'}{\sqrt{8\pi G}}\right)^2 -\frac{1}{2}D_a\phi D^a\phi-\frac{1}{2}\Delta(\Delta-2)\phi^2 +\frac{U'^2-2K^\Gamma U}{16\pi G}.
\end{align}$$

Removing the regulator gives

$$\begin{align}
\lim_{R\to\infty}\beta_\xi|_{\Gamma_R} &=-\frac{1}{16\pi G}\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\sigma R^{(0)}.
\end{align}$$

This expression depends only on the fixed boundary metric and the asymptotic vector field. The corresponding charge is

$$\begin{align}
H_\xi|_{\Sigma,\tilde{\mathcal P}} &=\lim_{R\to\infty}(X_\xi\cdot\theta-\alpha_\xi)|_{\Sigma_R,\tilde{\mathcal P}}\\
 &=\lim_{R\to\infty}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \tau^{(1)a}\xi_\parallel^b\mathcal T_{ab},\\
\mathcal T_{ab}&=\frac{1}{8\pi G}\left[(K^\Gamma-1-U)\gamma_{ab}-K^\Gamma_{ab}\right].
\end{align}$$

The Poisson bracket between two charges is

$$\begin{align}
\{H_\xi,H_\zeta\}|_{\Sigma,\tilde{\mathcal P}}&=X_\zeta\cdot\delta H_\xi|_{\Sigma,\tilde{\mathcal P}} =H_{[\xi,\zeta]}+K(\xi,\zeta),\\
K(\xi,\zeta)&=\frac{1}{32\pi G}\int_{\partial\Sigma}\mathrm dx\sqrt{h^{(0)}}\,u^{(0)a} \left[D^{(0)}_b\xi^{(0)b}\left(D^{(0)}_aD^{(0)}_c\zeta^{(0)c}+R^{(0)}\zeta^{(0)}_a\right)\right.\\
 &\quad\left.-D^{(0)}_b\zeta^{(0)b}\left(D^{(0)}_aD^{(0)}_c\xi^{(0)c}+R^{(0)}\xi^{(0)}_a\right)\right].
\end{align}$$

Here $\sqrt{h^{(0)}}u^{(0)a}=\lim_{R\to\infty}\sqrt h\,\tau^{(1)a}$. On the flat global boundary cylinder the two families of periodic conformal Killing vectors give two commuting Virasoro algebras. The inhomogeneous third derivative has coefficient $-1/(16\pi G)$ in the transformation of the stress tensor. Both central charges equal $3/(2G)$.

## Finiteness

### Action

The asymptotic conditions of the setup give

$$\begin{align}
\frac{r^2}{\nabla_\mu r\nabla^\mu r} &=1+\sum_{\substack{k\geq1\\
k\Delta<1}}A_k(8\pi G)^k\psi^{2k}r^{-2k\Delta} +\mathcal O(r^{-2}),\\
\gamma_{ab}&=r^2g^{(0)}_{ab}+\mathcal O(1),& \eta&=\mathcal O(r^{-1}),\\
\phi&=\sum_{\substack{k\geq0\\
(k+1)\Delta<1}} c_k(8\pi G)^k\psi^{2k+1}r^{-(2k+1)\Delta} +\beta r^{-(2-\Delta)}+o(r^{-(2-\Delta)}).
\end{align}$$

Write the regulated action as

$$\begin{align}
S_R&=S_{R,1}+S_{R,2}+S_{R,3}+S_{R,4}+S_{R,5},\\
S_{R,1} &=\frac{1}{16\pi G}\int_{M_R}\mathrm d^3x\sqrt{-g}(R+2) -\frac{1}{2}\int_{M_R}\mathrm d^3x\sqrt{-g} \big(\nabla_\mu\phi\nabla^\mu\phi+\Delta(\Delta-2)\phi^2\big),\\
S_{R,2} &=\frac{1}{8\pi G}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma} \big(K^\Gamma-1-U-\frac{1}{2}\log R \tilde R\big),\\
S_{R,3} &=-\frac{1}{8\pi G}\int_{\Sigma_{f,R}-\Sigma_{i,R}}\mathrm d^2x\sqrt{\sigma}K^\Sigma,\\
S_{R,4} &=\frac{\log R}{8\pi G}\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt h K^H,\\
S_{R,5} &=\frac{1}{8\pi G}\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt h \eta .
\end{align}$$

On the collar between $r_0$ and $R$, the Gauss equation and $\nabla_\mu n^\mu=K^\Gamma$ give

$$\begin{align}
\mathcal L ={}&\mathcal V_g+\mathcal V_\phi -\frac{1}{8\pi G}\nabla_\mu \big[(K^\Gamma-1-U)n^\mu-n^\nu\nabla_\nu n^\mu\big],\\
16\pi G(\mathcal V_g+\mathcal V_\phi) ={}&\tilde R+ \big(K^\Gamma-2(1+U)\big)^2\\
&-\big(K^\Gamma_{ab}-(1+U)\gamma_{ab}\big)
  \big(K^{\Gamma ab}-(1+U)\gamma^{ab}\big)\\
&-8\pi G\big(n^\mu\nabla_\mu\phi+ \frac{U'}{\sqrt{8\pi G}}\big)^2 -8\pi G D_a\phi D^a\phi\\
&+U'^2-2(1+U)^2 +2-8\pi G\Delta(\Delta-2)\phi^2 .
\end{align}$$

Integrating the divergence over the collar gives

$$\begin{align}
S_{R,1}-S_{r_0,1} ={}&\int_{r_0}^R\mathrm dr\int_{\Gamma_r}\mathrm d^2x \frac{\sqrt{-\gamma}}{\sqrt{\nabla_\mu r\nabla^\mu r}} (\mathcal V_g+\mathcal V_\phi)\\
&-\frac{1}{8\pi G}
\bigg[\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}
(K^\Gamma-1-U)\bigg]_{r_0}^{R}\\
&+\frac{1}{8\pi G}
\bigg[\int_{\Sigma_{f,r}-\Sigma_{i,r}}\mathrm d^2x\sqrt\sigma
\big((K^\Gamma-1-U)\sinh\eta -\tau_\mu n^\nu\nabla_\nu n^\mu\big)\bigg]_{r_0}^{R},\\
S_{R,2}-S_{r_0,2} ={}&\frac{1}{8\pi G} \bigg[\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma} (K^\Gamma-1-U)\bigg]_{r_0}^{R} -\frac{1}{16\pi G}\bigg[\log r\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}\tilde R\bigg]_{r_0}^{R}.
\end{align}$$

At the two ends of the collar, $K^H=h^{\mu\nu}\nabla_\mu\tau^{(1)}_\nu$. Contracting $\nabla_\mu n_\nu$ with $\gamma^{\mu\nu}=h^{\mu\nu}-\tau^{(1)\mu}\tau^{(1)\nu}$ and $\nabla_\mu\tau_\nu$ with $\sigma^{\mu\nu}=h^{\mu\nu}+n^{(1)\mu}n^{(1)\nu}$ gives

$$\begin{align}
h^{\mu\nu}\nabla_\mu(n_\nu\sinh\eta-\tau_\nu) &=-\cosh\eta K^H,\\
-\sinh\eta \tau^{(1)\mu}\tau^{(1)\nu}\nabla_\mu n_\nu -\tau_\mu n^\nu\nabla_\nu n^\mu -n^{(1)\mu}n^{(1)\nu}\nabla_\mu\tau_\nu &=-n^{(1)\mu}\nabla_\mu\eta .
\end{align}$$

The second equality follows by differentiating $\tau\cdot n=\sinh\eta$ along $n^{(1)}$. The third term in the action thus reads

$$\begin{align}
S_{R,3}-S_{r_0,3} ={}&\frac{1}{8\pi G}\bigg[\int_{\Sigma_{f,r}-\Sigma_{i,r}}\mathrm d^2x\sqrt\sigma \big(-K^\Gamma\sinh\eta+\tau_\mu n^\nu\nabla_\nu n^\mu -\cosh\eta K^H-n^{(1)\mu}\nabla_\mu\eta\big)\bigg]_{r_0}^{R}.
\end{align}$$

The fourth term follows from Gauss–Bonnet on the cylinder $\Gamma_r$,

$$\begin{align}
\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}\tilde R =2\int_{\partial\Sigma_{f,r}-\partial\Sigma_{i,r}}\mathrm dx\sqrt h K^H.
\end{align}$$

Applying the divergence theorem to $\eta n^{(1)}$ on the two spacelike collars then gives

$$\begin{align}
S_{R,4}-S_{r_0,4} &=\frac{1}{16\pi G}\bigg[\log r\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}\tilde R\bigg]_{r_0}^{R},\\
S_{R,5}-S_{r_0,5} &=\frac{1}{8\pi G}\bigg[\int_{\Sigma_{f,r}-\Sigma_{i,r}}\mathrm d^2x\sqrt\sigma \big(n^{(1)\mu}\nabla_\mu\eta+\eta h^{\mu\nu}\nabla_\mu n^{(1)}_\nu\big)\bigg]_{r_0}^{R}.
\end{align}$$

Adding the five terms cancels the values of $K^\Gamma-1-U$ at both radii, the explicit logarithms, and the normal derivative of $\eta$. The induced measures obey

$$\begin{align}
\int_{\Sigma_{f,R}-\Sigma_{i,R}}\mathrm d^2x\sqrt\sigma\cosh\eta K^H -\int_{\Sigma_{f,r_0}-\Sigma_{i,r_0}}\mathrm d^2x\sqrt\sigma\cosh\eta K^H &=\int_{r_0}^R\mathrm dr\int_{\partial\Sigma_{f,r}-\partial\Sigma_{i,r}}\mathrm dx \frac{\sqrt h K^H}{\sqrt{\nabla_\mu r\nabla^\mu r}},
\end{align}$$

since $n^{(1)\mu}\nabla_\mu r=\cosh\eta\sqrt{\nabla_\mu r\nabla^\mu r}$. Subtracting $1/r$ times the Gauss–Bonnet identity on each $\Gamma_r$ now yields

$$\begin{align}
S_R-S_{r_0} ={}&\int_{r_0}^R\mathrm dr\int_{\Gamma_r}\mathrm d^2x \frac{\sqrt{-\gamma}}{\sqrt{\nabla_\mu r\nabla^\mu r}} \big(\mathcal V_g+\mathcal V_\phi-\frac{\tilde R}{16\pi G}\big)\\
&+\frac{1}{16\pi G}\int_{r_0}^R\mathrm dr\int_{\Gamma_r}\mathrm d^2x
\big(\frac{1}{\sqrt{\nabla_\mu r\nabla^\mu r}}-\frac{1}{r}\big)\sqrt{-\gamma}\tilde R\\
&-\frac{1}{8\pi G}\int_{r_0}^R\mathrm dr
\int_{\partial\Sigma_{f,r}-\partial\Sigma_{i,r}}\mathrm dx
\big(\frac{1}{\sqrt{\nabla_\mu r\nabla^\mu r}}-\frac{1}{r}\big)\sqrt h K^H\\
&+\frac{1}{8\pi G}\bigg[\int_{\Sigma_{f,r}-\Sigma_{i,r}}\mathrm d^2x\sqrt\sigma
\big(\eta h^{\mu\nu}\nabla_\mu n^{(1)}_\nu-(1+U)\sinh\eta\big)\bigg]_{r_0}^{R}.
\end{align}$$

The prescribed coefficients $A_k$ and $c_k$ give

$$\begin{align}
K^\Gamma_{ab}-(1+U)\gamma_{ab}&=\mathcal O(1),\\
n^\mu\nabla_\mu\phi+\frac{U'}{\sqrt{8\pi G}} &=-(2-2\Delta)\beta r^{-(2-\Delta)}+o(r^{-(2-\Delta)}),\\
D_a\phi D^a\phi&=\mathcal O(r^{-2-2\Delta}),\\
U'^2-2(1+U)^2+2-8\pi G\Delta(\Delta-2)\phi^2 &=\mathcal O(r^{-2(\lfloor1/\Delta\rfloor+1)\Delta}).
\end{align}$$

The last estimate follows by equating the coefficient of each power $\phi^{2k}$ with $k\Delta<1$ to zero in the defining equation for $a_k$. Since $\sqrt{-\gamma}/\sqrt{\nabla_\mu r\nabla^\mu r}=\mathcal O(r)$, the four contributions to the first radial integral have orders

$$\begin{align}
\mathcal O(r^{-3}),\qquad \mathcal O(r^{-3+2\Delta}),\qquad \mathcal O(r^{-1-2\Delta}),\qquad \mathcal O(r^{1-2(\lfloor1/\Delta\rfloor+1)\Delta}).
\end{align}$$

Each exponent is strictly below $-1$. The curvature terms satisfy

$$\begin{align}
\frac{1}{\sqrt{\nabla_\mu r\nabla^\mu r}}-\frac{1}{r}&=\mathcal O(r^{-1-2\Delta}),& \sqrt{-\gamma}\tilde R&=\mathcal O(1),& \sqrt h K^H&=\mathcal O(1).
\end{align}$$

Finally, $n^{(1)}=n\cosh\eta+\tau^{(1)}\sinh\eta$, $\eta=\mathcal O(r^{-1})$, and $K^H=\mathcal O(r^{-1})$ give

$$\begin{align}
h^{\mu\nu}\nabla_\mu n^{(1)}_\nu &=\cosh\eta h^{\mu\nu}K^\Gamma_{\mu\nu}+\sinh\eta K^H =1+U+\mathcal O(r^{-2}),\\
\sqrt\sigma\big(\eta h^{\mu\nu}\nabla_\mu n^{(1)}_\nu -(1+U)\sinh\eta\big) &=\mathcal O(r^{-3}).
\end{align}$$

Thus the limit $S_{\rm ren}=\lim_{R\to\infty}S_R$ exists for every off-shell configuration satisfying the prescribed expansions.

For the alternative off-shell falloffs given above for $1/2<\Delta<1$, the same five-term decomposition gives

$$\begin{align}
K^\Gamma_{ab}-\gamma_{ab}&=o(r),& n^\mu\nabla_\mu\phi+\Delta\phi&=o(r^{-1}),\\
\frac{1}{\sqrt{\nabla_\mu r\nabla^\mu r}}-\frac{1}{r}&=o(r^{-2}),& \eta&=o(r^{-1/2}),\\
\frac{\sqrt{-\gamma}}{\sqrt{\nabla_\mu r\nabla^\mu r}} \left(\mathcal V_g+\mathcal V_\phi-\frac{\tilde R}{16\pi G}\right) &=o(r^{-1})+\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{1-4\Delta}),\\
\sqrt{\sigma}\left[\eta h^{\mu\nu}\nabla_\mu n^{(1)}_\nu-(1+U)\sinh\eta\right] &=o(r^{-3/2})+o(r^{-1/2-2\Delta}).
\end{align}$$

In the pure-power expansions specified above, the first nonzero power in each $o(r^{-1})$ remainder is strictly below $-1$. These radial integrals also converge.

### Variation of the Action

The allowed variations satisfy

$$\begin{align}
\delta g(\partial_r,\partial_r) &=\sum_{\substack{k\geq1\\
k\Delta<1}}2kA_k(8\pi G)^k \psi^{2k-1}\delta\psi\,r^{-2-2k\Delta}+\mathcal O(r^{-4}),\\
\delta g(\partial_r,\cdot)|_{\Gamma_r}&=\mathcal O(r^{-1}),\\
\delta\gamma_{ab}&=\mathcal O(1),\qquad \delta g^{(0)}_{ab}=0,\\
\delta\phi&=\sum_{\substack{k\geq0\\
(k+1)\Delta<1}}(2k+1)c_k(8\pi G)^k \psi^{2k}\delta\psi\,r^{-(2k+1)\Delta} +\delta\beta\,r^{-(2-\Delta)}+o(r^{-(2-\Delta)}).
\end{align}$$

In the bulk, the slow powers in the Einstein and scalar equations cancel by the coefficient equations in the setup. In unit normal and unit tangential directions the remaining Einstein equation is $\mathcal O(r^{-2})$. The normal-normal metric variation is $\mathcal O(r^{-2\Delta})$, the mixed variation is $\mathcal O(r^{-1})$, and the tangential variation is $\mathcal O(r^{-2})$ in the same frame. The coefficient of $\beta$ in $E_\phi$ at order $r^{-(2-\Delta)}$ vanishes since $(2-\Delta)((2-\Delta)-2)=\Delta(\Delta-2)$. Thus

$$\begin{align}
\sqrt{-g}E_g^{\mu\nu}\delta g_{\mu\nu} &=\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-2}),\\
E_\phi&=o(r^{-(2-\Delta)}),& \sqrt{-g}E_\phi\delta\phi&=o(r^{-1}),\\
\lim_{R\to\infty}\int_{M_R}\mathrm d^3x\sqrt{-g}
 (E_g^{\mu\nu}\delta g_{\mu\nu}+E_\phi\delta\phi)&=\mathrm{finite}.
\end{align}$$

On $\Gamma_R$, we have

$$\begin{align}
\sqrt{-\gamma}F_g^{ab}\delta\gamma_{ab}&=\mathcal O(R^{-2}),\\
F_\phi&=(2-2\Delta)\beta R^{-(2-\Delta)}+o(R^{-(2-\Delta)}),\\
\sqrt{-\gamma}F_\phi\delta\phi&=(2-2\Delta)\sqrt{-g^{(0)}}\,\beta\,\delta\psi+o(1).
\end{align}$$

For the weaker off-shell conditions at $1/2<\Delta<1$, one must retain the radial endpoint of the scalar bulk variation. Differentiating the leading radial kinetic term and using the indicial equation gives

$$\begin{align}
\sqrt{-g}E_\phi\delta\phi &=\sqrt{-g^{(0)}}\,\delta\psi\,\partial_r \left(r^{3-\Delta}\partial_r\phi+\Delta r^{2-\Delta}\phi\right) +o(r^{-1})+\mathcal O(r^{-1-2\Delta})+o(r^{-2\Delta}),\\
\sqrt{-\gamma}F_\phi\delta\phi &=-\sqrt{-g^{(0)}}\,\delta\psi \left(r^{3-\Delta}\partial_r\phi+\Delta r^{2-\Delta}\phi\right)\big|_{r=R}+o(1),\\
\sqrt{-g}E_g^{\mu\nu}\delta g_{\mu\nu}&=o(r^{-1})+o(r^{-2\Delta}),\\
\sqrt{-\gamma}F_g^{ab}\delta\gamma_{ab}&=o(1).
\end{align}$$

The upper endpoint of the bulk integral cancels the corresponding term on the timelike boundary. On shell the scalar expansion is $\phi=r^{-\Delta}\psi+r^{-(2-\Delta)}\beta+o(r^{-(2-\Delta)})$, and the timelike boundary term again has the limit given above.

On $\Sigma_R$ the contraction in the gravitational potential can be written using the two projections onto $n^{(1)}$ and the cutoff circle,

$$\begin{align}
(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij} ={}&-(h^{ij}K^\Sigma_{ij})n^{(1)k}n^{(1)l}\delta\sigma_{kl} -(K^\Sigma_{ij}n^{(1)i}n^{(1)j})h^{kl}\delta\sigma_{kl}\\
 &+2 h^{ik}n^{(1)j}K^\Sigma_{ij}n^{(1)l}\delta\sigma_{kl}.
\end{align}$$

In unit directions the two diagonal projections of $K^\Sigma_{ij}$ are $\mathcal O(r^{-1})$, and the mixed projection is $\mathcal O(r^{-2})$. Taking the corresponding projections of the allowed variations gives

$$\begin{align}
\sqrt{\sigma}(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij} &=\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3}),\\
\sqrt{\sigma}\,\tau^\mu\nabla_\mu\phi\,\delta\phi&=\mathcal O(r^{-1-2\Delta}),& \eta\,\delta\sqrt h&=\mathcal O(R^{-2}).
\end{align}$$

Consequently

$$\begin{align}
\theta|_{\Sigma_R} &=\theta|_{\Sigma_{r_0}} +\int_{\partial\Sigma}\mathrm dx\int_{r_0}^R\mathrm dr \left[\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3})\right] +\frac{1}{8\pi G}\left[\int_{\partial\Sigma_r}\mathrm dx\,\eta\,\delta\sqrt h\right]_{r_0}^{R},\\
\lim_{R\to\infty}\theta|_{\Sigma_R}&=\mathrm{finite}.
\end{align}$$

Taking a second variation gives

$$\begin{align}
\omega|_{\Sigma_R}=\delta\theta|_{\Sigma_R} &=\frac{1}{16\pi G}\int_{\Sigma_R}\mathrm d^2x\, \delta\left[\sqrt{\sigma}(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\right] \wedge\delta\sigma_{ij} +\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\,\delta\eta\wedge\delta\sqrt h\\
 &\quad+\int_{\Sigma_R}\mathrm d^2x\,\delta(\sqrt{\sigma}\,\tau^\mu\nabla_\mu\phi) \wedge\delta\phi,\\
\omega|_{\Sigma_R} &=\omega|_{\Sigma_{r_0}} +\int_{\partial\Sigma}\mathrm dx\int_{r_0}^R\mathrm dr \left[\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3})\right] +\frac{1}{8\pi G}\left[\int_{\partial\Sigma_r}\mathrm dx\,\delta\eta\wedge\delta\sqrt h\right]_{r_0}^{R},\\
\lim_{R\to\infty}\omega|_{\Sigma_R}&=\mathrm{finite}.
\end{align}$$

For the weaker conditions at $1/2<\Delta<1$, the two diagonal projections of $K^\Sigma_{ij}$ in unit directions are $o(r^{-1/2})+\mathcal O(r^{-1})$, and the mixed projection is $o(r^{-1})$. The gravity density in $\theta$ is therefore $o(r^{-3/2})$. The scalar density is $o(r^{-1/2-2\Delta})+\mathcal O(r^{-1-2\Delta})$, and $\eta\,\delta\sqrt h=o(R^{-1/2})$. The same bounds hold after antisymmetrizing two variations. Hence $\theta$ and $\omega$ have finite limits on this off-shell domain as well.

### Noether Charges

At finite cutoff the diffeomorphism variation has the off-shell decomposition

$$\begin{align}
\delta_\xi S_R &=\alpha_\xi|_{\Sigma_{f,R}}-\alpha_\xi|_{\Sigma_{i,R}}+\beta_\xi|_{\Gamma_R},\\
\alpha_\xi|_{\Sigma_R} &=-\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma}\,\tau_\mu\xi^\mu\mathcal L -\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\tau^{(1)}_a\mu_\xi^a + X_\xi\cdot\delta B_{\Sigma,R},\\
\mu_\xi^a &=\frac{1}{8\pi G}\big[(K^\Gamma-1-U)\xi_\parallel^a-D^a(n_\mu\xi^\mu)\big],\\
B_{\Sigma,R} &=-\frac{1}{8\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt\sigma\,K^\Sigma +\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\eta,\\
\beta_\xi|_{\Gamma_R} &=\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\, n_\mu\xi^\mu (\mathcal V_g+\mathcal V_\phi).
\end{align}$$

Using the expression for $\mathcal V_g+\mathcal V_\phi$ in the calculation of $S_{R,1}$ gives

$$\begin{align}
\sqrt{-\gamma}\,[K^\Gamma-2(1+U)]^2&=\mathcal O(R^{-2}),\\
\sqrt{-\gamma}\,[K^\Gamma_{ab}-(1+U)\gamma_{ab}][K^{\Gamma ab}-(1+U)\gamma^{ab}]&=\mathcal O(R^{-2}),\\
\sqrt{-\gamma}\left(n^\mu\nabla_\mu\phi+\frac{U'}{\sqrt{8\pi G}}\right)^2 &=\mathcal O(R^{-2+2\Delta}),& \sqrt{-\gamma}\,D_a\phi D^a\phi&=\mathcal O(R^{-2\Delta}),\\
\sqrt{-\gamma}\,[U'^2-2(1+U)^2+2-8\pi G\Delta(\Delta-2)\phi^2] &=\mathcal O(R^{2-2(\lfloor1/\Delta\rfloor+1)\Delta}).
\end{align}$$

Since $n_\mu\xi^\mu=-\sigma+o(1)$ and $\sqrt{-\gamma}\,\tilde R\to\sqrt{-g^{(0)}}R^{(0)}$, it follows that

$$\begin{align}
\lim_{R\to\infty}\beta_\xi|_{\Gamma_R} &=-\frac{1}{32\pi G}\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\, R^{(0)}D^{(0)}_a\xi^{(0)a}=0
\end{align}$$

on the flat global cylinder. Under the weaker pure-power conditions at $1/2<\Delta<1$, the two curvature products with the volume density are $o(1)$, the scalar square with the volume density is $o(1)$, and the potential remainder is $\mathcal O(R^{2-4\Delta})$. This gives the same limit.

Separating the radial endpoints in $\alpha_\xi$ gives

$$\begin{align}
\alpha_\xi|_{\Sigma_R}-\alpha_\xi|_{\Sigma_{r_0}} ={}&-\int_{\Sigma_R\setminus\Sigma_{r_0}}\mathrm d^2x\sqrt{\sigma}\,\tau_\mu\xi^\mu\mathcal L -\frac{1}{8\pi G}\int_{\Sigma_R\setminus\Sigma_{r_0}}\mathrm d^2x\,\delta_\xi(\sqrt{\sigma}K^\Sigma)\\
&-\frac{1}{8\pi G}\bigg[\int_{\partial\Sigma_r}\mathrm dx\sqrt h\, \tau^{(1)}_a(K^\Gamma-1-U)\xi_\parallel^a\bigg]_{r_0}^R\\
&+\frac{1}{8\pi G}\bigg[\int_{\partial\Sigma_r}\mathrm dx\, \left(\sqrt h\,\tau^{(1)a}D_a(n_\mu\xi^\mu)+\delta_\xi(\sqrt h\,\eta)\right)\bigg]_{r_0}^R .
\end{align}$$

In the representatives of the setup the last line has a finite limit, since

$$\begin{align}
\sqrt h\,\tau^{(1)a}D_a(n_\mu\xi^\mu) &=-\sqrt{h^{(0)}}\,u^{(0)a}D^{(0)}_a\sigma+o(1),& \delta_\xi(\sqrt h\,\eta)&=\mathcal O(1).
\end{align}$$

To control $\alpha_\xi$ at a single cut, choose a smooth function $f$ of time that is zero near the initial cut and one near the chosen final cut. The finite-cutoff identity gives

$$\begin{align}
\alpha_\xi|_{\Sigma_{f,R}}=\delta_{f\xi}S_R-\beta_{f\xi}|_{\Gamma_R}.
\end{align}$$

The integrand of $\beta_{f\xi}$ is $f$ times that of $\beta_\xi$. On the time interval where $f$ changes, the leading metric varies by

$$\begin{align}
\delta_{f\xi}g^{(0)}_{ab} =\xi^{(0)}_aD^{(0)}_b f+\xi^{(0)}_bD^{(0)}_a f.
\end{align}$$

The radial weights used in the action calculation persist under this variation. Indeed, multiplying $\mathcal L_\xi g$ by $f$ adds only $\xi_\mu\nabla_\nu f+\xi_\nu\nabla_\mu f$ to form $\mathcal L_{f\xi}g$. Its two tangential projections give the displayed leading variation and bounded subleading terms, its projection on two copies of $\partial_r$ vanishes, and its mixed projection is $\mathcal O(r^{-1})$. In the weaker domain these additional mixed terms are $o(r^{-1/2})$ and the additional tangential remainder is $o(r)$. Also $\mathcal L_{f\xi}\phi=f\mathcal L_\xi\phi$. Thus the differentiated volume remainders have the same integrable radial bounds as in the action calculation. The coefficient of the radial curvature logarithm combines with the two cut terms into the Euler integral. Its variation vanishes by Gauss–Bonnet. The cap and joint cancellations in the action calculation apply on those collars. Consequently $\delta_{f\xi}S_R$ and $\alpha_\xi|_{\Sigma_{f,R}}$ have finite limits off shell.

On $\tilde{\mathcal P}$ the scalar response vanishes, and $X_\xi\cdot\theta$ is finite by the estimates for the first variation. The same switched variation relates the Hamiltonian to the boundary stress tensor,

$$\begin{align}
\mathcal T_{ab} &=\frac{1}{8\pi G}\big[(K^\Gamma-1-U)\gamma_{ab}-K^\Gamma_{ab}\big],\\
H_\xi|_{\Sigma,\tilde{\mathcal P}} &=\lim_{R\to\infty}(X_\xi\cdot\theta-\alpha_\xi)|_{\Sigma_R,\tilde{\mathcal P}}\\
 &=\lim_{R\to\infty}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \tau^{(1)a}\xi_\parallel^b\mathcal T_{ab}.
\end{align}$$

The variation at the timelike boundary on $\tilde{\mathcal P}$ is

$$\begin{align}
\delta_{f\xi}S|_{\Gamma,\tilde{\mathcal P}} &=\frac{1}{2}\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\, g^{(0)ac}g^{(0)bd}\big(\lim_{R\to\infty}\mathcal T_{ab}\big)\delta_{f\xi}g^{(0)}_{cd}.
\end{align}$$

The two radial Einstein constraints give

$$\begin{align}
D^a\mathcal T_{ab}&=F_\phi D_b\phi,\\
(K^\Gamma)^2-K^\Gamma_{ab}K^{\Gamma ab}-\tilde R &=2+8\pi G\big[(n^\mu\nabla_\mu\phi)^2-D_a\phi D^a\phi-\Delta(\Delta-2)\phi^2\big],\\
8\pi G\gamma^{ab}\mathcal T_{ab}&=K^\Gamma-2(1+U).
\end{align}$$

In the second equation, substituting the expansion of $n^\mu\nabla_\mu\phi+U'/\sqrt{8\pi G}$ leaves the curvature term and the cross term proportional to $\psi\beta$ at order $r^{-2}$. Thus on bulk solutions

$$\begin{align}
D^{(0)a}\lim_{R\to\infty}\mathcal T_{ab} &=(2-2\Delta)\beta D^{(0)}_b\psi,\\
g^{(0)ab}\lim_{R\to\infty}\mathcal T_{ab} &=\frac{R^{(0)}}{16\pi G}+\Delta(2-2\Delta)\psi\beta .
\end{align}$$

For $\beta=0$ on the flat cylinder the divergence and trace vanish. Inserting the leading-metric variation and integrating its derivative of $f$ yields the negative of the final circle integral with future normal $u^{(0)a}$. The cap produces $X_\xi\cdot\theta$ with the orientation in the finite-cutoff identity. The circle integral is therefore independent of the cut. For fixed $\xi$ the charge is integrable, with $X_\xi\cdot\Omega=-\delta H_\xi$.

To display the shift contribution, pull back $g(\partial_r,\cdot)$ to $\Gamma_r$. The defining identity for the extrinsic curvature reads

$$\begin{align}
2g(n,\partial_r)K^\Gamma_{ab} &=\mathcal L_{\partial_r}\gamma_{ab} -D_a\big[g(\partial_r,\cdot)|_{\Gamma_r}\big]_b -D_b\big[g(\partial_r,\cdot)|_{\Gamma_r}\big]_a .
\end{align}$$

The differentiated pure-power expansion gives $r\mathcal L_{\partial_r}(\gamma_{ab}-r^2g^{(0)}_{ab})=o(1)$. Thus on the flat global cylinder

$$\begin{align}
H_\xi|_{\Sigma,\tilde{\mathcal P}} &=\frac{1}{8\pi G}\int_{\partial\Sigma}\mathrm dx\sqrt{h^{(0)}}\, u^{(0)a}\xi^{(0)b}
 \lim_{r\to\infty}\bigg\{ \gamma_{ab}-r^2g^{(0)}_{ab} -\frac{1}{2}g^{(0)}_{ab}g^{(0)cd}(\gamma_{cd}-r^2g^{(0)}_{cd})\\
 &\qquad+\frac{1}{2}D^{(0)}_a\big[r\,g(\partial_r,\cdot)|_{\Gamma_r}\big]_b +\frac{1}{2}D^{(0)}_b\big[r\,g(\partial_r,\cdot)|_{\Gamma_r}\big]_a\\
 &\qquad-\frac{1}{2}g^{(0)}_{ab}D^{(0)c}\big[r\,g(\partial_r,\cdot)|_{\Gamma_r}\big]_c
 \bigg\}.
\end{align}$$

All quantities inside the limit have an expansion starting at order $r^0$. If $\xi^{(0)}=0$, the circle integral vanishes. On global AdS the time translation has charge $-1/(8G)$ and the rotation has charge zero.

For the Poisson bracket, take a second asymptotic Killing vector $\zeta$. The derivative terms in the variation of the extrinsic curvature under its normal displacement are $-D_aD_b(n_\mu\zeta^\mu)$. In the trace-reversed combination entering $\mathcal T_{ab}$ they give

$$\begin{align}
\delta_\zeta\lim_{R\to\infty}\mathcal T_{ab} &=\mathcal L_{\zeta^{(0)}}\lim_{R\to\infty}\mathcal T_{ab}\\
&\quad-\frac{1}{16\pi G} \left(D^{(0)}_aD^{(0)}_b-g^{(0)}_{ab}D^{(0)c}D^{(0)}_c\right)
 D^{(0)}_d\zeta^{(0)d}.
\end{align}$$

Inserting this variation in the circle integral and integrating by parts on the periodic circle gives $X_\zeta\cdot\delta H_\xi=H_{[\xi,\zeta]}+K(\xi,\zeta)$ with the central term above. Both the charge and its variation have finite limits.
