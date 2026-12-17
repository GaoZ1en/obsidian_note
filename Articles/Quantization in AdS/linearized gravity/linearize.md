---
title: "Linearized Einstein gravity around AdS3"
date: 2026-06-15
summary: "Organizes the perturbative expansion of the Einstein-Hilbert action around AdS3, the linearized equation of motion, the gauge-fixed quadratic action, the symplectic form, and the large-radius boundary action."
---

# Linearized Einstein Gravity Around AdS3

## Background Conventions

We set the AdS radius to one and take the global background

$$\begin{align}
g^{(0)}_{\mu\nu}\mathrm d x^\mu\mathrm d x^\nu &=-(1+r^2)\mathrm d t^2+\frac{\mathrm d r^2}{1+r^2}+r^2\mathrm d\phi^2, & \phi&\sim\phi+2\pi.
\end{align}$$

Our curvature conventions are

$$\begin{align}
R^{(0)}_{\mu \nu \rho \sigma} & =g^{(0)}_{\mu \sigma}g^{(0)}_{\nu \rho}-g^{(0)}_{\mu \rho}g^{(0)}_{\nu \sigma} \\
R^{(0)}_{\mu \nu} & =-2g^{(0)}_{\mu \nu} \\
R^{(0)} & =-6
\end{align}$$

The perturbation is defined by

$$\begin{align}
g_{\mu \nu} & =g^{(0)}_{\mu \nu}+h_{\mu \nu}
\end{align}$$

All indices on $h_{\mu\nu}$ are raised with $g^{(0)\mu\nu}$, and $h=g^{(0)\mu\nu}h_{\mu\nu}$. We use $a,b=t,\phi$ and distinguish the background metric on a finite cylinder from the metric on the conformal boundary:

$$\begin{align}
\gamma^{(0)}_{ab}&=g^{(0)}_{ab}=r^2\eta_{ab}-\delta_a^t\delta_b^t, & \eta_{ab}&=\mathrm{diag}(-1,1).
\end{align}$$

We require regularity at the center and impose the Brown--Henneaux boundary conditions

$$\begin{align}
h_{ab}&=\mathcal O(1), & h_{ra}&=\mathcal O(r^{-3}), & h_{rr}&=\mathcal O(r^{-4}).
\end{align}$$

The same estimates hold for allowed variations and after applying $\partial_t,\partial_\phi,r\partial_r$ as needed below.

## Action and Boundary Conditions

Let $M_R$ be the region between $\Sigma_i$ and $\Sigma_f$ with $r\le R$. The timelike cylinder $\Gamma_R$ at $r=R$ regulates the asymptotic boundary. We keep its embedding fixed under variations and do not impose Dirichlet data at finite $R$. With $n$ the outward unit normal, $\varepsilon_{tr\phi}=\sqrt{-g}$ and $\varepsilon_\Gamma=\iota_n\varepsilon$, the action is

$$\begin{align}
S_R&=\int_{M_R}\mathbf L+\int_{\Gamma_R}\ell_\Gamma, & \mathbf L&=\frac{1}{16\pi G}(R[g]+2)\varepsilon, & \ell_\Gamma&=\frac{1}{8\pi G}(K-1)\varepsilon_\Gamma,\\
\gamma_{\mu\nu}&=g_{\mu\nu}-n_\mu n_\nu, & K_{\mu\nu}&=\gamma_\mu{}^\rho\gamma_\nu{}^\sigma\nabla_\rho n_\sigma, & K&=\gamma^{\mu\nu}K_{\mu\nu}.
\end{align}$$

For $v_{\mu\nu}=\delta g_{\mu\nu}$, varying the bulk Lagrangian off shell gives

$$\begin{align}
\delta\mathbf L&=-\frac{1}{16\pi G}\mathcal E^{\mu\nu}[g]v_{\mu\nu}\varepsilon+\mathrm d\Theta_{\mathrm{EH}}[g;v], & \mathcal E_{\mu\nu}[g]&=G_{\mu\nu}[g]-g_{\mu\nu},\\
\Theta_{\mathrm{EH}}[g;v]&=\frac{1}{16\pi G}\iota_{V_g[v]}\varepsilon, & V_g^\mu[v]&=g^{\mu\alpha}g^{\nu\beta}(\nabla_\nu v_{\alpha\beta}-\nabla_\alpha v_{\nu\beta}).
\end{align}$$

To combine the radial terms, take Gaussian normal coordinates for the unvaried metric near $\Gamma_R$. Write $v_\parallel=\gamma^{ab}v_{ab}$, $v_{nn}=n^\mu n^\nu v_{\mu\nu}$ and $W^\mu=\gamma^{\mu\nu}n^\rho v_{\nu\rho}$. With $D$ the intrinsic derivative on $\Gamma_R$, we have

$$\begin{align}
n_\mu V_g^\mu[v]&=D_aW^a-K^{ab}v_{ab}+K v_{nn}-\partial_n v_\parallel,\\
2\delta K&=\partial_n v_\parallel-2D_aW^a-Kv_{nn}, & \delta\varepsilon_\Gamma&=\tfrac12 v_\parallel\varepsilon_\Gamma.
\end{align}$$

Thus the normal derivative of the variation cancels, leaving

$$\begin{align}
\left.(\Theta_{\mathrm{EH}}+\delta\ell_\Gamma)\right|_{\Gamma_R} &=\frac{1}{16\pi G}\left[-K^{ab}+(K-1)\gamma^{ab}\right]v_{ab}\,\varepsilon_\Gamma+\mathrm d C_\Gamma,\\
C_\Gamma[g;v]&=-\frac{1}{16\pi G}\iota_W\varepsilon_\Gamma.
\end{align}$$

Since $\partial\Gamma_R=-\partial\Sigma_{f,R}+\partial\Sigma_{i,R}$, we obtain

$$\begin{align}
\delta S_R&=-\frac{1}{16\pi G}\int_{M_R}\mathcal E^{\mu\nu}v_{\mu\nu}\varepsilon +\left.\theta_R\right|_{\Sigma_f}-\left.\theta_R\right|_{\Sigma_i} +\frac{1}{16\pi G}\int_{\Gamma_R}\left[-K^{ab}+(K-1)\gamma^{ab}\right]v_{ab}\,\varepsilon_\Gamma,\\
\theta_R&=\int_{\Sigma_R}\Theta_{\mathrm{EH}}-\int_{\partial\Sigma_R}C_\Gamma.
\end{align}$$

We evaluate the last integral in $\delta S_R$ below before taking $R\to\infty$.

## Bulk Perturbative Expansion

### Inverse Metric and Volume Element

Write $g^{\mu\nu}=g^{(0)\mu\nu}-h^{\mu\nu}+\Delta^{\mu\nu}$, where $\Delta^{\mu\nu}=\mathcal O(h^2)$. Iterating $g^{\mu\nu}g_{\nu\rho}=\delta^\mu_\rho$ gives

$$\begin{align}
g^{\mu \nu}g_{\nu \rho} & = \delta^\mu_\rho \\
\implies g^{\mu \nu}(g^{(0)}_{\nu \rho}+h_{\nu \rho}) & = \delta^\mu_\rho  \\
\implies (g^{(0)\mu \nu}-h^{\mu \nu}+\Delta^{\mu \nu})(g^{(0)}_{\nu \rho}+h_{\nu \rho}) & =\delta ^{\mu}_{\rho} \\
\implies \delta ^{\mu}_{~\rho}-h^{\mu \nu}h_{\nu \rho}+\Delta^{\mu \nu}g_{\nu \rho}^{(0)}+\Delta^{\mu \nu}h_{\nu \rho} & =\delta ^{\mu}_{\rho} \\
\implies \Delta^{\mu \nu} & = h^{\mu \alpha}h_{\alpha}^{~\nu}-\Delta^{\mu \alpha}h_{\alpha}^{~\nu} \\
 & =h^{\mu \alpha}h_{\alpha}^{~\nu}-h_{\alpha}^{~\nu}(h^{\mu \beta}h_{\beta}^{~\alpha}-\Delta^{\mu \beta}h_{\beta}^{~\alpha}) \\
 & =h^{\mu \alpha}h_{\alpha}^{~\nu}-h^{\mu \beta}h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}+h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}(h^{\mu \gamma}h_{\gamma}^{~\beta}-\Delta^{\mu \gamma}h_{\gamma}^{~\beta}) \\
 & =h^{\mu \alpha}h_{\alpha}^{~\nu}-h^{\mu \beta}h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}+h^{\mu \gamma}h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}h_{\gamma}^{~\beta}+\mathcal{O}(h^{5})
\end{align}$$

Thus

$$\begin{align}
g^{\mu \nu} & =g^{(0)\mu \nu}-h^{\mu \nu}+h^{\mu \alpha}h_{\alpha}^{~\nu}-h^{\mu \beta}h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}+h^{\mu \gamma}h_{\alpha}^{~\nu}h_{\beta}^{~\alpha}h_{\gamma}^{~\beta}+\mathcal{O}(h^{5}) \\
h^{\mu \nu} & =g^{(0)\mu \alpha}g^{(0)\nu \beta}h_{\alpha \beta}
\end{align}$$

$$\begin{align}
g & =g^{(0)}\left( 1+h+ \frac{1}{2}h^{2}-\frac{1}{2}h_{\mu \nu}h^{\mu \nu}+\mathcal{O}(h^{3}) \right) \\
\sqrt{ -g } & =\sqrt{ -g^{(0)} }\left( 1+\frac{h}{2}-\frac{1}{4}h_{\mu \nu}h^{\mu \nu}+\frac{1}{8}h^{2}+\mathcal{O}(h^{3}) \right)
\end{align}$$

### Connection and Ricci Tensor

The full connection is

$$\begin{align}
\Gamma ^{\rho}_{~\mu \nu} & =\frac{1}{2}g^{\rho \sigma}(\partial _{\mu}g_{\sigma \nu}+\partial _{\nu}g_{\mu \sigma}-\partial _{\sigma}g_{\mu \nu})
\end{align}$$

Expanded around the background, this gives

$$\begin{align}
\Gamma ^{\rho}_{~\mu \nu} & ={\Gamma ^{(0)}}^{\rho}_{~\mu \nu}+\frac{1}{2}g^{(0)\rho \sigma}(\nabla ^{(0)}_{\mu}h_{\sigma \nu}+\nabla _{\nu}^{(0)}h_{\mu \sigma}-\nabla ^{(0)}_{\sigma}h_{\mu \nu}) \\
 & +\frac{1}{2}h^{\rho \alpha}(\nabla ^{(0)}_{\alpha}h_{\mu \nu}-\nabla ^{(0)}_{\mu}h_{\alpha \nu}-\nabla ^{(0)}_{\nu}h_{\mu \alpha}) \\
 & +\frac{1}{2}h_{\alpha}^{~\beta}h^{\rho \alpha}(\nabla ^{(0)}_{\mu}h_{\beta \nu}+\nabla ^{(0)}_{\nu}h_{\mu \beta}-\nabla ^{(0)}_{\beta}h_{\mu \nu})+\mathcal{O}(h^{4})
\end{align}$$

The Ricci tensor is computed from

$$\begin{align}
R_{\mu \nu} & =\partial _{\rho}\Gamma ^{\rho}_{~\mu \nu}-\partial _{\nu}\Gamma ^{\rho}_{~\mu \rho}+\Gamma ^{\rho}_{~\rho \lambda}\Gamma ^{\lambda}_{~\mu \nu}-\Gamma ^{\rho}_{~\nu \lambda}\Gamma ^{\lambda}_{~\mu \rho}
\end{align}$$

Equivalently, with $P^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\mu\nu}-{\Gamma^{(0)}}^\rho{}_{\mu\nu}$,

$$\begin{align}
R_{\mu\nu}&=R^{(0)}_{\mu\nu}+\nabla^{(0)}_\rho P^\rho{}_{\mu\nu}-\nabla^{(0)}_\nu P^\rho{}_{\mu\rho} +P^\rho{}_{\rho\lambda}P^\lambda{}_{\mu\nu}-P^\rho{}_{\nu\lambda}P^\lambda{}_{\mu\rho},\\
R&=g^{\mu\nu}R_{\mu\nu}, &G_{\mu\nu}&=R_{\mu\nu}-\tfrac12 g_{\mu\nu}R.
\end{align}$$

The perturbative expression before using the AdS$_3$ curvature identities is

$$\begin{align}
R_{\mu \nu} & =R^{(0)}_{\mu \nu}+\frac{1}{2}(h_{\nu}^{~\alpha}R_{\mu \alpha}^{(0)}+h_{\mu}^{~\alpha}R^{(0)}_{\nu \alpha}-2h^{\alpha \beta}R^{(0)}_{\mu \alpha \nu \beta}-\nabla^{(0)}_{\alpha}\nabla^{(0)\alpha}h_{\mu \nu}+\nabla_{\mu}^{(0)}\nabla^{(0)}_{\alpha}h_{\nu}^{~\alpha}+\nabla^{(0)}_{\nu}\nabla^{(0)}_{\alpha}h_{\mu}^{~\alpha}-\nabla_{\nu}^{(0)}\nabla_{\mu}^{(0)}h) \\
 & +\frac{1}{4}(-2h^{\beta \gamma}h_{\nu}^{~\alpha}R_{\mu \beta \alpha \gamma}^{(0)}+4h_{\alpha}^{~\gamma}h^{\alpha \beta}R^{(0)}_{\mu \beta \nu \gamma}-2h^{\beta \gamma}h_{\mu}^{~\alpha}R^{(0)}_{\nu \beta \alpha \gamma}-\nabla^{(0)}_{\alpha}h\nabla^{(0)\alpha}h_{\mu \nu}+2\nabla^{(0)\alpha}h_{\mu \nu}\nabla^{(0)}_{\beta}h_{\alpha}^{~\beta}+2h^{\alpha \beta}\nabla^{(0)}_{\beta}\nabla^{(0)}_{\alpha}h_{\mu \nu} \\
 & -2\nabla^{(0)}_{\alpha}h_{\nu \beta}\nabla^{(0)\beta}h_{\mu}^{~\alpha}+2\nabla^{(0)}_{\beta}h_{\nu \alpha}\nabla^{(0)\beta}h_{\mu}^{~\alpha}+\nabla^{(0)}_{\alpha}h\nabla^{(0)}_{\mu}h_{\nu}^{~\alpha}-2\nabla^{(0)}_{\beta}h_{\alpha}^{~\beta}\nabla^{(0)}_{\mu}h_{\nu}^{~\alpha}-2h^{\alpha \beta}\nabla^{(0)}_{\mu}\nabla^{(0)}_{\beta}h_{\nu \alpha}+\nabla^{(0)}_{\mu}h^{\alpha \beta}\nabla^{(0)}_{\nu}h_{\alpha \beta} \\
 & +\nabla^{(0)}_{\alpha}h\nabla^{(0)}_{\nu}h_{\mu}^{\alpha}-2\nabla^{(0)}_{\beta}h_{\alpha}^{\beta}\nabla^{(0)}_{\nu}h_{\mu}^{~\alpha}-2h^{\alpha \beta}\nabla^{(0)}_{\nu}\nabla^{(0)}_{\beta}h_{\mu \alpha}+2h^{\alpha \beta}\nabla^{(0)}_{\nu}\nabla^{(0)}_{\mu}h_{\alpha \beta})+\mathcal{O}(h^{3})
\end{align}$$

Using the AdS$_3$ background curvature conventions, this reduces to

$$\begin{align}
R_{\mu\nu} & =-2g^{(0)}_{\mu \nu}+g^{(0)}_{\mu \nu}h-3h_{\mu \nu}-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu}+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\alpha}h_{\nu}^{~\alpha}+\frac{1}{2}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\alpha}h_{\mu}^{~\alpha}-\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h \\
 & -g^{(0)}_{\mu \nu}h_{\alpha \beta}h^{\alpha \beta}+hh_{\mu \nu}-\frac{1}{4}\nabla ^{(0)}_{\alpha}h\nabla ^{(0)\alpha}h_{\mu \nu}+\frac{1}{2}\nabla ^{(0)\rho}h_{\mu \nu}\nabla ^{(0)}_{\sigma}h_{\rho}^{~\sigma}+\frac{1}{2}h^{\rho \sigma}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h_{\mu \nu} \\
 & -\frac{1}{2}\nabla ^{(0)}_{\rho}h_{\nu \sigma}\nabla ^{(0)\sigma}h_{\mu}^{~\rho}+\frac{1}{2}\nabla ^{(0)}_{\sigma}h_{\nu \rho}\nabla ^{(0)\sigma}h_{\mu}^{~\rho}+\frac{1}{4}\nabla ^{(0)}_{\rho}h\nabla ^{(0)}_{\mu}h_{\nu}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\sigma}h_{\rho}^{~\sigma}\nabla ^{(0)}_{\mu}h_{\nu}^{~\rho} \\
 & -\frac{1}{2}h^{\rho \sigma}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\sigma}h_{\nu \rho}+\frac{1}{4}\nabla ^{(0)}_{\mu}h^{\rho \sigma}\nabla ^{(0)}_{\nu}h_{\rho \sigma}+\frac{1}{4}\nabla ^{(0)}_{\rho}h\nabla ^{(0)}_{\nu}h_{\mu}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\sigma}h_{\rho}^{~\sigma}\nabla ^{(0)}_{\nu}h_{\mu}^{~\rho} \\
 & -\frac{1}{2}h^{\rho \sigma}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\sigma}h_{\mu \rho}+\frac{1}{2}h^{\rho \sigma}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h_{\rho \sigma}+\mathcal{O}(h^{3})
\end{align}$$

### Scalar Curvature

Contracting the algebraic curvature terms through second order gives

$$\begin{align}
 & (g^{(0)\mu \nu}-h^{\mu \nu}+h^{\mu \alpha}h_{\alpha}^{~\nu})(-2g_{\mu \nu}^{(0)}+g^{(0)}_{\mu \nu}h-3h_{\mu \nu}-g^{(0)}_{\mu \nu}h_{\rho \sigma}h^{\rho \sigma}+hh_{\mu \nu}) \\
= & -6+3h-3h-3h_{\mu \nu}h^{\mu \nu}+h^{2}+2h-h^{2}+3h_{\mu \nu}h^{\mu \nu}-2h_{\mu \nu }h^{\mu \nu} \\
+\mathcal O(h^3) = & -6+2h-2h_{\mu \nu}h^{\mu \nu}+\mathcal O(h^3)
\end{align}$$

Before specializing to AdS, the scalar curvature with the two derivatives in the order shown below is

$$\begin{align}
R & =R^{(0)}-h^{\mu \nu}R^{(0)}_{\mu \nu}+\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)2}h \\
 & +2R^{(0)}_{\mu \nu}h^{\mu \alpha}h^{\nu}_{~\alpha}-R^{(0)}_{\mu \nu \rho \sigma}h^{\mu \rho}h^{\nu \sigma}+\frac{1}{4}(-\nabla ^{(0)}_{\alpha}h\nabla ^{(0)\alpha}h \\
 & +4\nabla ^{(0)\alpha}h\nabla ^{(0)}_{\beta}h_{\alpha}^{~\beta}+4h^{\alpha \beta}\nabla ^{(0)}_{\alpha}\nabla ^{(0)}_{\beta}h-2\nabla ^{(0)}_{\alpha}h_{\mu\beta}\nabla ^{(0)\beta}h^{\mu\alpha} \\
 & +3\nabla ^{(0)}_{\mu}h^{\alpha \beta}\nabla ^{(0)\mu}h_{\alpha \beta} \\
 & -4\nabla ^{(0)}_{\beta}h_{\alpha}^{~\beta}\nabla ^{(0)\mu}h_{\mu}^{~\alpha}-8h^{\alpha \beta}\nabla ^{(0)\mu}\nabla ^{(0)}_{\beta}h_{\mu \alpha}+4h^{\alpha \beta}\nabla ^{(0)2}h_{\alpha \beta})+\mathcal{O}(h^{3})
\end{align}$$

To compare the two contractions on AdS, use

$$\begin{align}
2R^{(0)}_{\mu\nu}h^{\mu\alpha}h^\nu{}_\alpha-R^{(0)}_{\mu\nu\rho\sigma}h^{\mu\rho}h^{\nu\sigma} &=h^2-5h_{\mu\nu}h^{\mu\nu},\\
[\nabla^{(0)\rho},\nabla^{(0)}_\nu]h_{\mu\rho} &=g^{(0)}_{\mu\nu}h-3h_{\mu\nu}.
\end{align}$$

Commuting the derivatives in one of the two identical terms gives

$$\begin{align}
-2h^{\mu\nu}\nabla^{(0)\rho}\nabla^{(0)}_\nu h_{\mu\rho} &=-h^{\mu\nu}\nabla^{(0)}_\nu\nabla^{(0)\rho}h_{\mu\rho}-h^{\mu\nu}\nabla^{(0)\rho}\nabla^{(0)}_\nu h_{\mu\rho}\\
&\quad-h^2+3h_{\mu\nu}h^{\mu\nu}.
\end{align}$$

Hence, without integrating by parts,

$$\begin{align}
R & =-6+2h-2h^{\mu \nu}h_{\mu \nu}+\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)2}h+h^{\mu \nu}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h-\frac{1}{4}\nabla ^{(0)}_{\mu}h\nabla ^{(0)\mu}h \\
 & -\nabla ^{(0)}_{\mu}h^{\mu \nu}\nabla ^{(0)\rho}h_{\nu \rho}+\nabla ^{(0)\mu}h\nabla ^{(0)}_{\nu}h_{\mu}^{~\nu}-h^{\mu \nu}\nabla ^{(0)}_{\nu}\nabla ^{(0)\rho}h_{\mu \rho}-h^{\mu \nu}\nabla ^{(0)\rho}\nabla ^{(0)}_{\nu}h_{\mu \rho}+h^{\mu \nu}\nabla ^{(0)2}h_{\mu \nu} \\
 & -\frac{1}{2}\nabla ^{(0)}_{\nu}h_{\mu \rho}\nabla ^{(0)\rho}h^{\mu \nu}+\frac{3}{4}\nabla ^{(0)}_{\rho}h_{\mu \nu}\nabla ^{(0)\rho}h^{\mu \nu}+\mathcal O(h^3)
\end{align}$$

## Linearized Einstein Equation

The linearized equation follows from expanding the Einstein tensor with cosmological term:

$$\begin{align}
R_{\mu \nu}-\frac{1}{2}Rg_{\mu \nu}-g_{\mu \nu} & =-h_{\mu \nu}-\frac{1}{2}h_{\mu \nu}R^{(0)}-\frac{1}{2}g^{(0)}_{\mu \nu}\left( -h^{\alpha \beta}R^{(0)}_{\alpha \beta}-\nabla ^{(0)2}h+\nabla ^{(0)}_{\alpha}\nabla ^{(0)}_{\beta}h^{\alpha \beta} \right) \\
 & +\frac{1}{2}(h_{\nu}^{~\alpha}R^{(0)}_{\mu \alpha}+h_{\mu}^{~\alpha}R^{(0)}_{\nu \alpha}-2h^{\alpha \beta}R^{(0)}_{\mu \alpha \nu \beta}-\nabla ^{(0)2}h_{\mu \nu}+\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\alpha}h_{\nu}^{~\alpha}+\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\alpha}h_{\mu}^{~\alpha}-\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h)+\mathcal O(h^2) \\
 & =-h_{\mu \nu}+\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)2}h-\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu}+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\frac{1}{2}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\rho}h_{\mu}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h+\mathcal{O}(h^{2})
\end{align}$$

## Bulk Lagrangian

$$\begin{align}
L & =\sqrt{ -g }(R+2) \\
 & =\sqrt{ -g^{(0)} }\left( -4 \right)+\sqrt{ -g^{(0)} }(\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)2}h) \\
 & +\sqrt{ -g^{(0)} }\left(\frac{1}{2}h^{2}-h_{\mu \nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h-\frac{1}{4}\nabla ^{(0)}_{\mu}h\nabla ^{(0)\mu}h\right. \\
 & -\nabla ^{(0)}_{\mu}h^{\mu \nu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\nabla ^{(0)\mu}h\nabla ^{(0)}_{\nu}h_{\mu}^{~\nu}-h^{\mu \nu}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\rho}h_{\mu}^{~\rho}-h^{\mu \nu}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\nu}h_{\mu}^{~\rho}+\frac{1}{2}h\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu} \\
 & \left.+h^{\mu \nu}\nabla ^{(0)2}h_{\mu \nu}-\frac{1}{2}h\nabla ^{(0)2}h-\frac{1}{2}\nabla ^{(0)}_{\mu}h_{\nu \rho}\nabla ^{(0)\rho}h^{\mu \nu}+\frac{3}{4}\nabla ^{(0)}_{\rho}h_{\mu \nu}\nabla ^{(0)\rho}h^{\mu \nu}+\mathcal{O}(h^{3})\right) \\
 & := \sqrt{ -g^{(0)} }\mathcal{L}
\end{align}$$

The linearized equation of motion reads

$$\begin{align}
-h_{\mu \nu}-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu}-\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}+\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)2}h+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\frac{1}{2}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\rho}h_{\mu}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h=0
\end{align}$$

Taking the trace gives

$$\begin{align}
-h+\frac{1}{2}\nabla ^{(0)2}h-\frac{1}{2}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}=0 \\
\implies \nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}=\nabla ^{(0)2}h-2h
\end{align}$$

Substituting the trace equation back into the equation of motion gives

$$\begin{align}
-h_{\mu \nu}+g^{(0)}_{\mu \nu}h-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu}+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\frac{1}{2}\nabla ^{(0)}_{\nu}\nabla ^{(0)}_{\rho}h_{\mu}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h & =0 \\
\implies -h_{\mu \nu}+g^{(0)}_{\mu \nu}h-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu}+\nabla ^{(0)}_{(\mu}(\nabla ^{(0)}_{\rho}h_{\nu)}^{~\rho}-\frac{1}{2}\nabla ^{(0)}_{\nu)}h) & =0
\end{align}$$

## Cutoff Boundary Action

### Induced Metric and Unit Normal

In the radial decomposition, write

$$\begin{align}
\mathrm d s^2&=N^2\mathrm d r^2+\gamma_{ab}(\mathrm d x^a+N^a\mathrm d r)(\mathrm d x^b+N^b\mathrm d r),\\
\gamma_{ab}&=r^2\eta_{ab}-\delta_a^t\delta_b^t+h_{ab}, & N_a&=h_{ra}, & N^a&=\gamma^{ab}N_b, & N^2&=g_{rr}-N_aN^a.
\end{align}$$

Here $\gamma^{ab}$ is the inverse of the two-dimensional block $\gamma_{ab}$. Since $g^{(0)ra}=0$, we have $h^{ab}=\gamma^{(0)ac}\gamma^{(0)bd}h_{cd}=\mathcal O(r^{-4})$. Expanding the inverse and determinant of the same block gives

$$\begin{align}
\gamma^{ab}&=\gamma^{(0)ab}-h^{ab}+\mathcal O(r^{-6})\\
&=\frac{\eta^{ab}}{r^2}+\frac{1}{r^4}\left(\delta^a_t\delta^b_t-\eta^{ac}\eta^{bd}h_{cd}\right)+\mathcal O(r^{-6}),\\
-\gamma&=(1+r^2-h_{tt})(r^2+h_{\phi\phi})+h_{t\phi}^2,\\
\sqrt{-\gamma}&=r^2+\frac12(1+\eta^{ab}h_{ab})+\mathcal O(r^{-2})\\
&=r^2+\frac12(1+r^2g^{(0)}_{ab}h^{ab})+\mathcal O(r^{-2}).
\end{align}$$

The outward unit normal is $n_\mu\mathrm d x^\mu=N\mathrm d r$, $n^\mu\partial_\mu=N^{-1}(\partial_r-N^a\partial_a)$. Thus

$$\begin{align}
n_r&=\frac1r+\frac r2h_{rr}-\frac{1}{2r^3}+\mathcal O(r^{-5}), & n_a&=0,\\
n^r&=r-\frac{r^3}{2}h_{rr}+\frac{1}{2r}+\mathcal O(r^{-3}), & n^a&=-\frac{1}{r}\eta^{ab}h_{rb}+\mathcal O(r^{-6}).
\end{align}$$

The spacetime projector $\gamma_{\mu\nu}=g_{\mu\nu}-n_\mu n_\nu$ has components

$$\begin{align}
\gamma_{rr}&=N_aN^a=\frac{1}{r^2}\eta^{ab}h_{ra}h_{rb}+\mathcal O(r^{-10}), & \gamma_{ra}&=N_a,\\
\gamma^r{}_\mu&=\gamma_\mu{}^r=0, & \gamma^a{}_b&=\delta^a_b,\\
\gamma^a{}_r&=\gamma_r{}^a=N^a=\frac{1}{r^2}\eta^{ab}h_{rb}+\frac{1}{r^4}(\delta^a_t\delta^b_t-\eta^{ac}\eta^{bd}h_{cd})h_{rb}+\mathcal O(r^{-9}), & \gamma^{r\mu}&=0.
\end{align}$$

### Extrinsic Curvature

Since $K_{\mu\nu}=\tfrac12\mathcal L_n\gamma_{\mu\nu}$ and $n_\mu K^{\mu\nu}=0$, we obtain

$$\begin{align}
K_{ab}&=\frac{1}{2N}(\partial_r\gamma_{ab}-D_aN_b-D_bN_a)\\
&=\left(r^2+\frac12-\frac{r^4}{2}h_{rr}\right)\eta_{ab}+\frac r2\partial_r h_{ab}+\mathcal O(r^{-2}),\\
K_{ra}&=N^b K_{ba}=h_{ra}+\mathcal O(r^{-5}),\\
K_{rr}&=N^aN^b K_{ab}=\frac{1}{r^2}\eta^{ab}h_{ra}h_{rb}+\mathcal O(r^{-10}).
\end{align}$$

In contrast to the covariant radial components, $K^{r\mu}$ vanishes identically because $n_\mu=N\delta_\mu^r$. Raising both tangential indices gives

$$\begin{align}
K^{rr}&=K^{ra}=0,\\
K^{ab}&=\gamma^{ac}\gamma^{bd}K_{cd}\\
&=\frac{\eta^{ab}}{r^2}+\frac{1}{r^4}\left[2\delta_t^a\delta_t^b+\frac{1-r^4h_{rr}}{2}\eta^{ab} +\eta^{ac}\eta^{bd}\left(-2h_{cd}+\frac r2\partial_r h_{cd}\right)\right]+\mathcal O(r^{-6}),\\
K&=\gamma^{ab}K_{ab}=\frac1N\left(\partial_r\log\sqrt{-\gamma}-D_aN^a\right)\\
&=2+\frac{1}{r^2}\left(-\eta^{ab}h_{ab}+\frac r2\eta^{ab}\partial_r h_{ab}-r^4h_{rr}\right)+\mathcal O(r^{-4}).
\end{align}$$

### Cancellation of the Radial Terms

The boundary density through its finite part is

$$\begin{align}
S_{\Gamma_R}&=\frac{1}{8\pi G}\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}(K-1),\\
\sqrt{-\gamma}(K-1)&=r^2+\frac12-\frac12\eta^{ab}h_{ab}+\frac r2\eta^{ab}\partial_r h_{ab}-r^4h_{rr}+\mathcal O(r^{-2}).
\end{align}$$

Indeed, $D_aN^a=\mathcal O(r^{-5})$ and $N_aN^a=\mathcal O(r^{-8})$, so the shift first enters the density at order $r^{-2}$. On the background the exact density is $1+2r^2-r\sqrt{1+r^2}$. Combining both integrals gives

$$\begin{align}
S_R[g^{(0)}]&=\frac{t_f-t_i}{8G}\left[-4\int_0^R r\,\mathrm d r+2(1+2R^2-R\sqrt{1+R^2})\right] \longrightarrow \frac{t_f-t_i}{8G}.
\end{align}$$

Let $S_R^{(j)}$, $\mathcal L^{(j)}$ and $\ell^{(j)}$ denote the coefficients of $\lambda^j$ in $S_R$, $\mathcal L$ and $\sqrt{-\gamma}(K-1)$ along $g_\lambda=g^{(0)}+\lambda h$. At first order,

$$\begin{align}
\mathcal L^{(1)}&=\nabla^{(0)}_\mu V^\mu_{g^{(0)}}[h],\\
r V^r_{g^{(0)}}[h]&=\eta^{ab}h_{ab}-r\eta^{ab}\partial_r h_{ab}+2r^4h_{rr}+\mathcal O(r^{-2}) =-2\ell^{(1)}+\mathcal O(r^{-2}).
\end{align}$$

Thus $S^{(1)}$ is an endpoint difference. Its contribution to $\theta$ is an exact variation. At second order $\ell^{(2)}=\mathcal O(r^{-2})$, while $\sqrt{-g^{(0)}}\mathcal L^{(2)}=\mathcal O(r^{-3})$ since $h_{\mu\nu}$ and its first two background covariant derivatives are $\mathcal O(r^{-2})$ in an orthonormal frame.

For the variational problem, $K_{ab}-\gamma_{ab}=\mathcal O(1)$ and $K-2=\mathcal O(r^{-2})$ give

$$\begin{align}
\sqrt{-\gamma}\left[-K^{ab}+(K-1)\gamma^{ab}\right]v_{ab}&=\mathcal O(r^{-2}), & \left.C_\Gamma[g;v]\right|_{\partial\Sigma_R}&=\mathcal O(r^{-2})\,\mathrm d\phi.
\end{align}$$

The radial variation therefore vanishes in the limit for all allowed $v$, without using the field equations or a gauge condition.

## TT Gauge and Gauge-Fixed Action

Restrict the linearized equation to a TT representative,

$$\begin{align}
\nabla ^{(0)}_{\mu}h^{\mu \nu}=0 \\
g^{(0)}_{\mu \nu}h^{\mu \nu}=0
\end{align}$$

The trace and divergence terms vanish, leaving

$$\begin{align}
-h_{\mu \nu}-\frac{1}{2}\nabla ^{(0)2}h_{\mu \nu} & =0
\end{align}$$

For a TT field the commutator in the scalar curvature expansion gives

$$\begin{align}
-h^{\mu\nu}\nabla^{(0)\rho}\nabla^{(0)}_\nu h_{\mu\rho} &=-h^{\mu\nu}[\nabla^{(0)\rho},\nabla^{(0)}_\nu]h_{\mu\rho}=3h^{\mu\nu}h_{\mu\nu}.
\end{align}$$

Combining this term with $-h^{\mu\nu}h_{\mu\nu}$ and taking the boundary limit gives the restriction of the quadratic action,

$$\begin{align}
\left.S^{(2)}\right|_{\mathrm{TT}}&=\frac{1}{16\pi G}\int_M\mathrm d^3x\sqrt{-g^{(0)}}\left(2h_{\mu\nu}h^{\mu\nu}+h^{\mu\nu}\nabla^{(0)2}h_{\mu\nu}\right.\\
&\qquad\left.-\frac12\nabla^{(0)}_\mu h_{\nu\rho}\nabla^{(0)\rho}h^{\mu\nu}+\frac34\nabla^{(0)}_\rho h_{\mu\nu}\nabla^{(0)\rho}h^{\mu\nu}\right).
\end{align}$$

## Symplectic Potential and Symplectic Form

We expand the potential of the full action before restricting the variations to TT gauge. For $v_{\mu\nu}=\delta h_{\mu\nu}$ define

$$\begin{align}
V^{(2)\mu}[h;v]&=\left.\frac{\mathrm d}{\mathrm d\lambda}\left(\frac{\sqrt{-g_\lambda}}{\sqrt{-g^{(0)}}}V^\mu_{g_\lambda}[v]\right)\right|_{\lambda=0}, & C_\Gamma^{(2)}[h;v]&=\left.\frac{\mathrm d}{\mathrm d\lambda}C_\Gamma[g_\lambda;v]\right|_{\lambda=0}.
\end{align}$$

On a constant-$t$ slice the background normals and measures satisfy

$$\begin{align}
\tau^{(0)}_\mu&=(-\sqrt{1+r^2},0,0), & n^{(0)}_\mu&=(0,1/\sqrt{1+r^2},0),\\
\sqrt{\sigma^{(0)}}\tau^{(0)}_t&=-r, & \mathrm d s^2_{\partial\Sigma_R}&=R^2\mathrm d\phi^2.
\end{align}$$

With $v=g^{(0)\mu\nu}v_{\mu\nu}$ and $\bar\nabla=\nabla^{(0)}$, varying the volume density, the inverse metrics and the connection gives

$$\begin{align}
V^{(2)\mu}[h;v]&=\tfrac12 h V^\mu_{g^{(0)}}[v]+h^{\mu\nu}(\bar\nabla_\nu v-\bar\nabla^\rho v_{\nu\rho}) +h^{\nu\rho}(\bar\nabla^\mu v_{\nu\rho}-\bar\nabla_\rho v^\mu{}_\nu)\\
&\quad+\tfrac12 v^{\nu\rho}\bar\nabla^\mu h_{\nu\rho}+v^{\mu\nu}(\tfrac12\bar\nabla_\nu h-\bar\nabla^\rho h_{\nu\rho}),\\
\theta_R^{(2)}[h;v]&=-\frac{1}{16\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau^{(0)}_\mu V^{(2)\mu}[h;v]-\int_{\partial\Sigma_R}C_\Gamma^{(2)}[h;v].
\end{align}$$

For $h$ and $v$ both TT this reduces to

$$\begin{align}
V^{(2)\mu}[h;v]\big|_{\mathrm{TT}} &=h^{\nu\rho}\bar\nabla^\mu v_{\nu\rho}+\tfrac12v^{\nu\rho}\bar\nabla^\mu h_{\nu\rho}-h^{\nu\rho}\bar\nabla_\rho v^\mu{}_\nu.
\end{align}$$

Varying the restricted bulk density instead gives $-v^{\nu\rho}\bar\nabla_\rho h^\mu{}_\nu$ in the last term. The difference is a divergence:

$$\begin{align}
v^{\nu\rho}\bar\nabla_\rho h^\mu{}_\nu-h^{\nu\rho}\bar\nabla_\rho v^\mu{}_\nu &=\bar\nabla_\nu(h^\mu{}_\rho v^{\nu\rho}-v^\mu{}_\rho h^{\nu\rho}).
\end{align}$$

Taking $\omega_R=\delta\theta_R^{(2)}$ from the full variation and using transversality,

$$\begin{align}
\delta h^{\nu\rho}\wedge\bar\nabla_\rho\delta h^\mu{}_\nu &=-\bar\nabla_\nu(\delta h^\mu{}_\rho\wedge\delta h^{\nu\rho}),\\
\left.\omega_R\right|_{\mathrm{TT}} &=-\frac{1}{16\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau^{(0)}_\mu\left(\tfrac12\delta h^{\nu\rho}\wedge\bar\nabla^\mu\delta h_{\nu\rho}-\delta h^{\nu\rho}\wedge\bar\nabla_\rho\delta h^\mu{}_\nu\right)-\int_{\partial\Sigma_R}\delta C_\Gamma^{(2)}\\
&=-\frac{1}{32\pi G}\int_{\Sigma_R}\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau^{(0)}_\mu\delta h^{\nu\rho}\wedge\bar\nabla^\mu\delta h_{\nu\rho}\\
&\quad-\frac{1}{16\pi G}\int_{\partial\Sigma_R} R\,\mathrm d\phi\,\tau^{(0)}_\mu n^{(0)}_\nu\delta h^\mu{}_\rho\wedge\delta h^{\nu\rho}-\int_{\partial\Sigma_R}\delta C_\Gamma^{(2)}.
\end{align}$$

For the last term, $\delta n^\rho=-v^{\rho\sigma}n_\sigma+\tfrac12 v_{nn}n^\rho$. Antisymmetrizing the variation of $\sqrt{-\gamma}\,\gamma^{ab}n^\rho v_{b\rho}$ cancels the two terms involving one tangential and one mixed variation. With $h_\parallel=\gamma^{(0)ab}h_{ab}$ and normal contractions evaluated on the background,

$$\begin{align}
-\int_{\partial\Sigma_R}\delta C_\Gamma^{(2)} &=\frac{1}{32\pi G}\int_{\partial\Sigma_R} R\,\mathrm d\phi\,\delta(h_\parallel-h_{nn})\wedge\delta h_{\tau n}\\
&=\frac{1}{16\pi G}\int_{\partial\Sigma_R} R\,\mathrm d\phi\,\delta h_{\tau n}\wedge\delta h_{nn}\qquad (h_\parallel+h_{nn}=0).
\end{align}$$

In the background orthonormal frame $h_{\tau n},h_{\hat\phi n}=\mathcal O(R^{-3})$ and the other components are $\mathcal O(R^{-2})$. Both circle integrals are $\mathcal O(R^{-4})$. Regularity excludes an inner contribution. Hence the pre-symplectic form on TT representatives is

$$\begin{align}
\left.\omega\right|_{\mathrm{TT}}&=-\frac{1}{32\pi G}\int_\Sigma\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau^{(0)}_\mu\delta h^{\nu\rho}\wedge\nabla^{(0)\mu}\delta h_{\nu\rho}.
\end{align}$$

The physical phase space is obtained by quotienting the degeneracies of $\omega$ on the space of solutions, not by quotienting all diffeomorphisms that preserve the falloffs.

### Corner Contribution to the Noether Charge

For a field-independent vector $\xi$ set $X_\xi\cdot\delta g=\mathcal L_\xi g$, $f=n_\mu\xi^\mu$ and $\xi_\parallel^\mu=\gamma^\mu{}_\nu\xi^\nu$. The induced metric and mean curvature vary at fixed embedding as

$$\begin{align}
X_\xi\cdot\delta\gamma_{ab}&=2D_{(a}\xi_{\parallel b)}+2f K_{ab},\\
X_\xi\cdot\delta\varepsilon_\Gamma&=(D_a\xi_\parallel^a+fK)\varepsilon_\Gamma,\\
X_\xi\cdot\delta K&=\xi_\parallel^aD_aK-D^2 f-f(K_{ab}K^{ab}+R_{\mu\nu}n^\mu n^\nu).
\end{align}$$

Combining the tangential divergence with $-D^2 f$ and using $R[g]-2R_{\mu\nu}n^\mu n^\nu=\mathcal R[\gamma]-K^2+K_{ab}K^{ab}$ gives the off-shell identity

$$\begin{align}
\left.(\iota_\xi\mathbf L+X_\xi\cdot\delta\ell_\Gamma)\right|_{\Gamma_R}&=\mathrm d\mu_\xi+\nu_\xi,\\
\mu_\xi&=\frac{1}{8\pi G}\left[(K-1)\xi_\parallel^\mu-D^\mu f\right]\varepsilon^\Gamma_{\mu\mu_1}\mathrm d x^{\mu_1},\\
\nu_\xi&=\frac{f}{16\pi G}\left[\mathcal R[\gamma]+K^2-K_{ab}K^{ab}-2K+2\right]\varepsilon_\Gamma\\
&=\frac{f}{16\pi G}\left[\mathcal R[\gamma]+2\det(K^a{}_b-\delta^a_b)\right]\varepsilon_\Gamma.
\end{align}$$

The last equality uses the two-dimensional determinant identity. For a Brown--Henneaux asymptotic symmetry $f=\mathcal O(1)$. The flat boundary source gives $\mathcal R[\gamma]=\mathcal O(R^{-4})$, and $K^a{}_b-\delta^a_b=\mathcal O(R^{-2})$. Thus $\int_{\Gamma_R}\nu_\xi=\mathcal O(R^{-2})$ on a fixed time interval. At finite $R$ the residual term must be retained:

$$\begin{align}
X_\xi\cdot\delta S_R&=\left.\alpha_{\xi,R}\right|_{\Sigma_f}-\left.\alpha_{\xi,R}\right|_{\Sigma_i}+\int_{\Gamma_R}\nu_\xi, & \alpha_{\xi,R}&=\int_{\Sigma_R}\iota_\xi\mathbf L-\int_{\partial\Sigma_R}\mu_\xi.
\end{align}$$

For these asymptotic symmetries $H_\xi=\lim_{R\to\infty}(X_\xi\cdot\theta_R-\alpha_{\xi,R})$. Keeping the two surface contributions at the same cutoff, the corner part is

$$\begin{align}
H_{\xi,\Gamma} &=\int_{\partial\Sigma_R}\left(\mu_{\xi}-X_{\xi}\cdot C_{\Gamma}\right) =\int_{\partial\Sigma_R}\mathcal J_{\xi,\Gamma}^{\mu} \varepsilon^{\Gamma}_{\mu\mu_{1}}\mathrm d x^{\mu_{1}},\\
\mathcal J_{\xi,\Gamma}^{\mu} &=\frac{1}{16\pi G}\left[-K^{\mu}{}_{\nu}\xi^{\nu} +2(K-1)\gamma^{\mu}{}_{\nu}\xi^{\nu} -D^{\mu}(n_{\nu}\xi^{\nu}) +\gamma^{\mu\nu}n^{\rho}\nabla_{\rho}\xi_{\nu}\right].
\end{align}$$

In the last line one uses only the projected product rule

$$\begin{align}
\gamma^{\mu\nu}n^{\rho}\nabla_{\nu}\xi_{\rho} &=D^{\mu}(n_{\rho}\xi^{\rho})-K^{\mu}{}_{\nu}\xi^{\nu}.
\end{align}$$

For the bulk part, commuting the derivatives in $V_g[\mathcal L_\xi g]$ gives

$$\begin{align}
V_g^\mu[\mathcal L_\xi g]-\xi^\mu(R[g]+2) &=\nabla_\nu(\nabla^\nu\xi^\mu-\nabla^\mu\xi^\nu)+2\mathcal E^\mu{}_\nu\xi^\nu.
\end{align}$$

The divergence contributes the surface current

$$\begin{align}
\mathcal J_{\xi,\mathrm{EH}}^{\mu} &=\frac{1}{16\pi G}\left[-K^{\mu}{}_{\nu}\xi^{\nu} +D^{\mu}(n_{\nu}\xi^{\nu}) -\gamma^{\mu\nu}n^{\rho}\nabla_{\rho}\xi_{\nu}\right].
\end{align}$$

Their sum is the Brown-York current,

$$\begin{align}
\mathcal J_{\xi,\mathrm{EH}}^{\mu}+\mathcal J_{\xi,\Gamma}^{\mu} &=\frac{1}{8\pi G}\left(-K^{\mu}{}_{\nu}+(K-1)\gamma^{\mu}{}_{\nu}\right)\xi^{\nu} =:\mathcal J_{\xi,T}^{\mu}.
\end{align}$$

The cancellation of the normal derivative of $\xi$ and of $D^\mu f$ is off shell. On solutions the remaining bulk constraint vanishes. For pure gravity the charge then reduces to

$$\begin{align}
H_\xi&\approx\lim_{R\to\infty}\int_{\partial\Sigma_R}\mathcal J_{\xi,T}^\mu\,\varepsilon^\Gamma_{\mu\mu_1}\mathrm d x^{\mu_1}.
\end{align}$$

Although $C_\Gamma[g;\mathcal L_\xi g]$ vanishes in the limit, $\mu_\xi$ must be included before combining the surface currents. For example, on global AdS the unshifted charge is $H_{\partial_t}=-1/(8G)$.
