# Minimally Coupled Scalar with $\displaystyle{\dfrac{1}{2}<\Delta<1}$

We consider the following regulated action

$$\begin{align}
S_{R} & = \dfrac{1}{16\pi G}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)+\dfrac{1}{8\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( K^{\Gamma}-1-\dfrac{1}{2}\log R \tilde{R} \right) \\
 & -\dfrac{1}{8\pi G}\int _{\Sigma _{f,R}-\Sigma _{i,R}} \mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }(\eta+\log RK^{H}) \\
 & +\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }\left( -\dfrac{1}{2}\nabla _{\mu}\phi \nabla ^{\mu}\phi-\dfrac{1}{2}\Delta(\Delta-2)\phi ^{2} \right)-\dfrac{\Delta}{2}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\phi ^{2}
\end{align}$$

we restrict the conformal dimension to the range $\displaystyle{\dfrac{1}{2}<\Delta<1}$.

In global coordinates $\displaystyle{(t,r,\varphi)}$, we impose the off-shell boundary conditions

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+o(r^{-3}), & g_{ra} & =o(r^{-1/2}), & g_{ab} & =r^{2}g^{(0)}_{ab}+o(r^{1}), \\
\phi & =r^{-\Delta}\psi(t,\varphi)+o(r^{-1})
\end{align}$$

taking a variation of the action, we obtain

$$\begin{align}
\delta S_{R} & =\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(E^{\mu \nu}_{g}\delta g_{\mu \nu}+E_{\phi}\delta \phi) \\
 & +\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }(F_{g}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi)+\theta|_{\Sigma _{f,R}}-\theta|_{\Sigma _{i,R}}
\end{align}$$

where

$$\begin{align}
E^{\mu \nu}_{g} & =-\dfrac{1}{16\pi G}(G^{\mu \nu}-g^{\mu \nu}-8\pi GT^{\mu \nu}) \\
T_{\mu \nu} & =\nabla _{\mu}\phi \nabla _{\nu}\phi-\dfrac{1}{2}g_{\mu \nu}(\nabla _{\rho}\phi \nabla ^{\rho}\phi+\Delta(\Delta-2)\phi ^{2}) \\
E_{\phi} & =\nabla ^{2}\phi-\Delta(\Delta-2)\phi \\
F^{ab}_{g} & =\dfrac{1}{16\pi G}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab}-\gamma ^{ab})-\dfrac{\Delta}{4}\gamma ^{ab}\phi ^{2} \\
F_{\phi} & =-n^{\mu}\nabla _{\mu}\phi-\Delta \phi \\
\theta|_{\Sigma _{R}} & =\dfrac{1}{16\pi G}\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta \sigma _{ij} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{R}}\mathrm{d}x\eta \delta \sqrt{ h }+\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi \delta \phi
\end{align}$$

from the bulk terms, we read off the bulk eoms

$$\begin{align}
G^{\mu \nu}-g^{\mu \nu} & =8\pi G T^{\mu \nu} \\
\nabla ^{2}\phi-\Delta(\Delta-2)\phi& =0
\end{align}$$

solutions of the scalar equation have the asymptotic form

$$\begin{align}
\phi & =r^{-\Delta}\psi+r^{-(2-\Delta)}\beta+o(r^{-(2-\Delta)})
\end{align}$$

uponing imposing the bulk eoms and taking the asymptotic limit, the boundary variation becines

$$\begin{align}
\delta S|_{\Gamma,\text{bulk eom}} & =(2-2\Delta)\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\beta \delta \psi
\end{align}$$

since $\displaystyle{\psi}$ is allowed to vary freely, the boundary variation vanishes when $\displaystyle{\beta=0}$. The pre-phase space $\displaystyle{\mathcal{\tilde{P}}}$ is defined as the set of smooth field configurations $\displaystyle{(g_{\mu \nu},\phi)}$ satisfying the asymptotic conditions above, the bulk eoms, and the boundary equation $\displaystyle{\beta=0}$. In particular, when restricting to representatives

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+o(r^{-3}), & g_{ra} & =\mathcal{O}(r^{-1}), & g_{ab} & =r^{2}g^{(0)}_{ab}+\mathcal{O}(r^{0})
\end{align}$$

the radial Einstein constraint fixes the leading correction to $\displaystyle{g_{rr}}$, as

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}-8\pi G\Delta \psi ^{2}r^{-2-2\Delta}+\mathcal{O}(r^{-4})
\end{align}$$

The presymplectic form is obtained by taking another variation of the presymplectic potential $\displaystyle{\theta}$, and restricting to the pre-phase space $\displaystyle{\mathcal{\tilde{P}}}$:

$$\begin{align}
\Omega|_{\Sigma _{\varepsilon}} & =\delta \theta|_{\Sigma _{\varepsilon},\tilde{\mathcal{P}}}
\end{align}$$

$$\begin{align}
\xi ^{r} & =-\dfrac{r}{2}D^{(0)}_{a}\xi ^{(0)a}+o(r^{0}), & \xi ^{a} & =\xi ^{(0)a}+o(r^{-3/2})
\end{align}$$

acting with $\displaystyle{X_{\xi}}$ on the action gives

$$\begin{align}
\delta _{\xi}S_{R} & =\alpha _{\xi}|_{\Sigma _{f,R}}-\alpha _{\xi}|_{\Sigma _{i,R}}+\beta _{\xi}|_{\Gamma _{R}}
\end{align}$$

where

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{R}} & =-\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\mathcal{L}-\int _{\partial \Sigma _{R}}\mathrm{d}x\sqrt{ h }\tau ^{(1)}_{a}\mu _{\xi}^{a}+X_{\xi}\cdot \delta B_{\Sigma,R}, \\
\beta _{\xi}|_{\Gamma _{R}} & =\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}(\mathcal{V}_{g}+\mathcal{V}_{\phi})
\end{align}$$

here $\displaystyle{\mathcal{L}}$ is the minimally coupled bulk Lagrangian, and

$$\begin{align}
\mu _{\xi}^{a} & =\dfrac{1}{8\pi G}[(K^{\Gamma}-1)\xi _{\parallel}^{a}-D^{a}(n_{\mu}\xi ^{\mu})]-\dfrac{\Delta}{2}\phi ^{2}\xi _{\parallel}^{a} \\
B_{\Sigma,R} & =-\dfrac{1}{8\pi G}\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{R}}\mathrm{d}x\sqrt{ h }\eta \\
\mathcal{V}_{g} & =\dfrac{1}{16\pi G}[\tilde{R}+(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})] \\
\mathcal{V}_{\phi} & =-\dfrac{1}{2}(n^{\mu}\nabla _{\mu}\phi+\Delta \phi)^{2}-\dfrac{1}{2}D_{a}\phi D^{a}\phi-\dfrac{\Delta}{2}(K^{\Gamma}-2)\phi ^{2}
\end{align}$$

since

$$\begin{align}
\lim_{ R \to \infty }\beta _{\xi}|_{\Gamma _{R}} & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }D^{(0)}_{a}\xi ^{(0)a} R^{(0)}
\end{align}$$

does not depend on configurations, $\displaystyle{X_{\xi}}$ is indeed a symmetry when the regulator is removed, and the corresponding Noether charge is defined as

$$\begin{align}
H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} & =\lim_{ R \to \infty }(X_{\xi}\cdot \theta-\alpha _{\xi})|_{\Sigma _{R},\tilde{\mathcal{P}}} \\
 & =\lim_{ R \to \infty }\int _{\partial \Sigma _{R}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\xi _{\parallel}^{b}\mathcal{T}_{ab} \\
\mathcal{T}_{ab} & =\dfrac{1}{8\pi G}(K^{\Gamma}\gamma _{ab}-K^{\Gamma}_{ab}-\gamma _{ab})-\dfrac{\Delta}{2}\phi ^{2}\gamma _{ab}
\end{align}$$

The Poisson bracket between $\displaystyle{H_{\xi}}$ and $\displaystyle{H_{\zeta}}$ is defined as

$$\begin{align}
\left\{H_{\xi},H_{\zeta}\right\}|_{\Sigma,\tilde{\mathcal{P}}} & =X_{\zeta}\cdot \delta H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} \\
& =H_{[\xi,\zeta]}+K(\xi,\zeta) \\
K(\xi,\zeta) & =\dfrac{1}{32\pi G}\lim_{ \varepsilon \to 0 } \int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\left(D^{(0)}_{b}\xi ^{(0)b}(D^{(0)}_{a}D^{(0)}_{c}\zeta ^{(0)c}+R^{(0)}\zeta ^{(0)}_{a})\right. \\
 & \qquad\qquad\qquad\qquad\qquad\qquad \left.-D^{(0)}_{b}\zeta ^{(0)b}(D^{(0)}_{a}D^{(0)}_{c}\xi ^{(0)c}+R^{(0)}\xi ^{(0)}_{a})\right)
\end{align}$$

### Conservation and Hamilton Equation for Noether Charges

We will explicitly show that the Noether charge $\displaystyle{H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}}}$ satisfies

$$\begin{align}
H_{\xi}|_{\Sigma _{f},\tilde{\mathcal{P}}}-H_{\xi}|_{\Sigma _{i},\tilde{\mathcal{P}}} & =\beta _{\xi}|_{\Gamma} \\
X_{\xi}\cdot \Omega|_{\Sigma,\tilde{\mathcal{P}}} & =-\delta H_{\xi}|_{\tilde{\mathcal{P}}}
\end{align}$$

$$\begin{align}
D_{a}\mathcal{T}^{a}_{~~~b} & =F_{\phi}D_{b}\phi \\
2\kappa ^{2}\mathcal{T}^{a}_{~~~a} & =\tilde{R}+\kappa ^{2}[(n^{\mu}\nabla _{\mu}\phi)^{2}-\Delta ^{2}\phi ^{2}-D_{a}\phi D^{a}\phi] \\
 & -(K^{\Gamma}-2)^{2}+(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})
\end{align}$$

therefore

$$\begin{align}
H_{\xi}|_{\Sigma _{f},\tilde{\mathcal{P}}}-H_{\xi}|_{\Sigma _{i},\tilde{\mathcal{P}}} & = \left.\lim_{ R \to \infty }\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\xi _{\parallel}^{b}\mathcal{T}_{ab}\right|_{\tilde{\mathcal{P}}} \\
 & =-\left.\lim_{ R \to \infty } \int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }D_{a}(\mathcal{T}^{a}_{~~~b}\xi _{\parallel}^{b})\right|_{\tilde{\mathcal{P}}} \\
 & =-\left.\lim_{ R \to \infty } \int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( D_{a}\mathcal{T}^{a}_{~~~b}\xi _{\parallel}^{b}+\dfrac{1}{2}\mathcal{T}^{ab}(D_{a}\xi _{\parallel b}+D_{b}\xi _{\parallel a}) \right)\right|_{\tilde{\mathcal{P}}} \\
 & =\left.-\lim_{ R \to \infty } \int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left(F_{\phi}\xi _{\parallel}^{b}D_{b}\phi+\dfrac{1}{2}\mathcal{T}^{ab}\left(\gamma _{ab}D_{c}^{(0)}\xi ^{(0)c}+o(R)\right)\right)\right|_{\tilde{\mathcal{P}}} \\
 & =-\dfrac{1}{4\kappa ^{2}}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }R^{(0)}D^{(0)}_{a}\xi ^{(0)a} \\
 & =\beta _{\xi}
\end{align}$$

---

对于 Einstein–Scalar，可以按照这个逻辑直接计算。下面保留原文的几何记号，其中 $n^{(1)\mu}$ 是原 Noether charge 文章中定义的 $\partial\Sigma_R$ 在 $\Sigma_R$ 内的单位法向量。

首先，

$$\begin{align}
-X_\xi\cdot\omega|_{\Sigma_R} &=\frac{1}{16\pi G}\int_{\Sigma_R}\mathrm d^2x \left[ \delta(\sqrt{\sigma}(K^{\Sigma ij}-K^\Sigma\sigma^{ij})) \mathcal L_\xi\sigma_{ij} \right.\\
&\qquad\left. -\delta_\xi(\sqrt{\sigma}(K^{\Sigma ij}-K^\Sigma\sigma^{ij})) \delta\sigma_{ij} \right]\\
&\quad+\int_{\Sigma_R}\mathrm d^2x \left[ \delta(\sqrt{\sigma}\tau^\mu\nabla_\mu\phi) \mathcal L_\xi\phi -\delta_\xi(\sqrt{\sigma}\tau^\mu\nabla_\mu\phi)\delta\phi \right]\\
&\quad+\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx (\delta\eta\,\delta_\xi\sqrt h-\delta_\xi\eta\,\delta\sqrt h).
\end{align}$$

接下来直接代入以下变换公式：

$$\begin{align}
\delta_\xi\sigma_{ij} &=\tilde\nabla_i(\sigma_{j\mu}\xi^\mu) +\tilde\nabla_j(\sigma_{i\mu}\xi^\mu) -2\tau_\mu\xi^\mu K^\Sigma_{ij},\\
\delta_\xi K^\Sigma_{ij} &=\mathcal L_{\sigma\cdot\xi}K^\Sigma_{ij} -\tilde\nabla_i\tilde\nabla_j(\tau_\mu\xi^\mu)\\
&\quad-\tau_\rho\xi^\rho \left( \sigma_i^\mu\sigma_j^\nu R_{\mu\nu} -R^\Sigma_{ij} -K^\Sigma K^\Sigma_{ij} +2K^{\Sigma k}_{~~i}K^\Sigma_{kj} \right),\\
\delta_\xi\phi &=\sigma^\mu_{~~\nu}\xi^\nu\nabla_\mu\phi -\tau_\mu\xi^\mu\tau^\nu\nabla_\nu\phi,\\
\delta_\xi(\sqrt{\sigma}\tau^\mu\nabla_\mu\phi) &=\partial_i(\sqrt{\sigma}\sigma^i_{~~\nu}\xi^\nu \tau^\mu\nabla_\mu\phi)\\
&\quad-\partial_i(\sqrt{\sigma}\tau_\mu\xi^\mu \tilde\nabla^i\phi)\\
&\quad+\sqrt{\sigma}\tau_\mu\xi^\mu \Delta(\Delta-2)\phi.
\end{align}$$

最后一个等式使用了 scalar EOM。

与之前 Proca 中的计算相比，这里分部积分之后，bulk contributions 应当被组织成 Einstein constraints 的变分。具体而言，利用

$$\begin{align}
\delta R^\Sigma &=-R^{\Sigma ij}\delta\sigma_{ij}\\
&\quad+\tilde\nabla^i (\tilde\nabla^j\delta\sigma_{ij} -\sigma^{jk}\tilde\nabla_i\delta\sigma_{jk}),\\
\delta[(K^\Sigma)^2-K^\Sigma_{ij}K^{\Sigma ij}] &=2(K^\Sigma\sigma^{ij}-K^{\Sigma ij}) \delta K^\Sigma_{ij}\\
&\quad+2(K^{\Sigma i}_{~~k}K^{\Sigma kj} -K^\Sigma K^{\Sigma ij})\delta\sigma_{ij},
\end{align}$$

bulk contributions 可以合并为

$$\begin{align}
2\delta\int_{\Sigma_R}\mathrm d^2x \sqrt{\sigma}\tau_\mu\xi_\nu E_g^{\mu\nu},
\end{align}$$

它在 pre-phase space 上为零。这里 gravitational contribution 中额外出现的 $T^{ij}\delta\sigma_{ij}$ 项，恰好与 scalar contribution 中的相应项抵消。

保留分部积分产生的所有端点项，得到

$$\begin{align}
&-X_\xi\cdot\omega|_{\Sigma_R,\tilde{\mathcal P}}\\
&=\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx \left[ \tau_\mu\xi^\mu \delta(\sqrt h\,h^{ij}\tilde\nabla_i n^{(1)}_j) -n^{(1)i}\tilde\nabla_i(\tau_\mu\xi^\mu)\delta\sqrt h \right.\\
&\qquad+\sigma^j_{~~\mu}\xi^\mu \delta\left( \sqrt h\,n^{(1)i}(K^\Sigma_{ij}-K^\Sigma\sigma_{ij}) \right)\\
&\qquad\left. -\frac12\sqrt h\,n^{(1)}_\mu\xi^\mu (K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij} \right]\\
&\quad+\int_{\partial\Sigma_R}\mathrm dx\sqrt h \left[ \tau_\mu\xi^\mu n^{(1)\nu}\nabla_\nu\phi -n^{(1)}_\mu\xi^\mu\tau^\nu\nabla_\nu\phi \right]\delta\phi\\
&\quad+\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx (\delta\eta\,\delta_\xi\sqrt h-\delta_\xi\eta\,\delta\sqrt h).
\end{align}$$

其中整理 intrinsic curvature 的变分所产生的端点项时，用到了

$$\begin{align}
&n^{(1)i} (\tilde\nabla^j\delta\sigma_{ij} -\sigma^{jk}\tilde\nabla_i\delta\sigma_{jk})\\
&=-2\delta(h^{ij}\tilde\nabla_i n^{(1)}_j) -h^{ij}\delta\sigma_{ij} h^{kl}\tilde\nabla_k n^{(1)}_l\\
&\quad-\tilde D_i(h^{ij}n^{(1)k}\delta\sigma_{jk}).
\end{align}$$

这个等式已经将整个 symplectic contraction 化为 cut 上的几何量，而且没有使用任何 gauge fixing。

剩下的计算是将上述结果中的 $(\tau,n^{(1)})$ 换成 $(\tau^{(1)},n)$。这里恰好可以用原文章 §4.5 中已有的 boost relations：

$$\begin{align}
\tau^\mu &=\cosh\eta\,\tau^{(1)\mu}+\sinh\eta\,n^\mu,\\
n^{(1)\mu} &=\sinh\eta\,\tau^{(1)\mu}+\cosh\eta\,n^\mu.
\end{align}$$

相应地，

$$\begin{align}
h^{ij}\tilde\nabla_i n^{(1)}_j &=\cosh\eta\,h^{ab}K^\Gamma_{ab} +\sinh\eta\,K^H,\\
h^{ij}K^\Sigma_{ij} &=\sinh\eta\,h^{ab}K^\Gamma_{ab} +\cosh\eta\,K^H,\\
h^\rho_{~~\mu}n^{(1)\nu}K^\Sigma_{\rho\nu} &=-h^\rho_{~~\mu}\tau^{(1)\nu}K^\Gamma_{\rho\nu} +h^\rho_{~~\mu}\nabla_\rho\eta.
\end{align}$$

在逐项可微的原渐近条件下，将端点项重新组织为

$$\begin{align}
-X_\xi\cdot\omega|_{\Sigma_R} &=\frac{1}{8\pi G}\delta \int_{\partial\Sigma_R}\mathrm dx\sqrt h \left[ -\tau_\mu\xi^\mu \left(1+4\pi G\Delta\phi^2 -h^{ij}\tilde\nabla_i n^{(1)}_j\right) \right.\\
&\qquad\left. +n^{(1)i}(K^\Sigma_{ij}-K^\Sigma\sigma_{ij}) \sigma^j_{~~\mu}\xi^\mu \right]\\
&\quad+\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\, h^{ij}K^\Sigma_{ij}(-\tau_\mu\xi^\mu) n^{(1)\rho}\tau^\nu\delta g_{\rho\nu}\\
&\quad-\int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \tau_\mu\xi^\mu F_\phi\delta\phi\\
&\quad+\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx (\delta\eta\,\delta_\xi\sqrt h-\delta_\xi\eta\,\delta\sqrt h) +o(1).
\end{align}$$

值得注意的是，这里的第二个积分不能单独扔掉，因为在 relaxed boundary conditions 下，含 $\delta g_{ra}$ 的贡献未必分别趋于零。

使用上述 boost relations，第一个积分与原来的 Noether charge 表达式之差为

$$\begin{align}
\frac{1}{8\pi G}\delta\int_{\partial\Sigma_R} \mathrm dx\sqrt h \left[ (\tau^{(1)}_\mu-\tau_\mu)\xi^\mu (1+4\pi G\Delta\phi^2) -n_\mu\xi^\mu K^H +h^\mu_{~~\nu}\xi^\nu\nabla_\mu\eta \right].
\end{align}$$

再利用 Hayward angle 的变分

$$\begin{align}
\delta\eta &=-\cosh^2\eta\,n^{(1)\mu}\tau^\nu\delta g_{\mu\nu}\\
&\quad+\frac12\sinh\eta\cosh\eta (n^{(1)\mu}n^{(1)\nu}+\tau^\mu\tau^\nu) \delta g_{\mu\nu},
\end{align}$$

将这一项与第二个积分合并，并在 closed cut 上分部积分，所得可能不消失的贡献为

$$\begin{align}
&-\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \delta\eta \left[ n_\mu\xi^\mu h^{ab}K^\Gamma_{ab} -\tau^{(1)}_\mu\xi^\mu K^H +\tilde D_\mu(h^\mu_{~~\nu}\xi^\nu) \right]\\
&=-\frac{1}{8\pi G}\int_{\partial\Sigma_R}\mathrm dx\, \delta\eta\,\delta_\xi\sqrt h.
\end{align}$$

这恰好与原 symplectic form 中的 corner contribution 的一部分抵消。剩余的 $\delta_\xi\eta\,\delta\sqrt h=o(R^{-1/2})$。

因此最终得到

$$\begin{align}
-X_\xi\cdot\Omega_\Sigma &=\delta\lim_{R\to\infty} \int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \tau^{(1)a}\xi_\parallel^b\mathcal T_{ab}\\
&\quad-\lim_{R\to\infty} \int_{\partial\Sigma_R}\mathrm dx\sqrt h\, \tau^{(1)}_a\xi_\parallel^a F_\phi\delta\phi\\
&=\delta H_\xi|_\Sigma -(2-2\Delta)\int_{\partial\Sigma}\mathrm dx \sqrt{h^{(0)}}u^{(0)}_a\xi^{(0)a}\beta\,\delta\psi.
\end{align}$$

施加 boundary EOM $\beta=0$，即有

$$\begin{align}
\boxed{ X_\xi\cdot\Omega_\Sigma|_{\tilde{\mathcal P}} =-\delta H_\xi|_{\Sigma,\tilde{\mathcal P}}. }
\end{align}$$

这条路线和你 Proca 笔记中的计算是同一种逻辑。真正增加的技术内容只是 gravitational constraints 的变分，以及原本在 Proca 笔记中直接丢掉的 total derivatives，现在需要与 Hayward corner contribution 一起仔细处理。

---

## Finiteness

### Action

We first specify the boundary conditions

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+o(r^{-3}), & g_{ra} & =o(r^{-1/2}), & g_{ab} & =r^{2}g^{(0)}_{ab}+o(r^{1}), \\
\phi & =r^{-\Delta}\psi(t,\varphi)+o(r^{-1})
\end{align}$$

and write

$$\begin{align}
S_{R} & =S_{R,1}+S_{R,2}+S_{R,3}+S_{R,4}+S_{R,5} \\
S_{R,1} & =\dfrac{1}{16\pi G}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)-\dfrac{1}{2}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }\left(\nabla _{\mu}\phi \nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2}\right) \\
S_{R,2} & =\dfrac{1}{8\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( K^{\Gamma}-1-\dfrac{1}{2}\log R \tilde{R} \right)-\dfrac{\Delta}{2}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\phi ^{2} \\
S_{R,3} & =-\dfrac{1}{8\pi G}\int _{\Sigma _{f,R}-\Sigma _{i,R}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma} \\
S_{R,4} & =\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }\log R K^{H} \\
S_{R,5} & =\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }\eta
\end{align}$$

where

$$\begin{align}
S_{R,1} & =\dfrac{1}{16\pi G}\int _{M_{r_{0}}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)-\dfrac{1}{2}\int _{M_{r_{0}}}\mathrm{d}^{3}x\sqrt{ -g }(\nabla _{\mu}\phi \nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2}) \\
 & -\dfrac{1}{8\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\left( r^{2}-r^{4}(g_{rr}-r^{-2})-\dfrac{1}{2}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab})\right. \\
 & \left.\left.+\dfrac{r}{2}g^{(0)ab}\partial _{r}(g_{ab}-r^{2}g^{(0)}_{ab})-rg^{(0)ab}D^{(0)}_{a}g_{rb}+r^{2}g^{(0)ab}g_{ra}g_{rb} \right)\right|_{r=r_{0}}^{r=R} \\
 & +\dfrac{1}{8\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\int _{r_{0}}^{R}\mathrm{d}rg^{(0)ab}D^{(0)}_{a}g_{rb}+\int _{\Gamma}\mathrm{d}^{2}x \int ^{R}_{r_{0}}\mathrm{d}r(o(r^{-2})+o(r^{-1})) \\
 & +\left.\dfrac{\Delta}{2}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }(r^{2-2\Delta}\psi ^{2}+2r^{2-\Delta}\psi(\phi-r^{-\Delta}\psi))\right|^{r=R}_{r=r_{0}} \\
 & +\int _{\Gamma}\mathrm{d}^{2}x \int ^{R}_{r_{0}}\mathrm{d}r(o(r^{-1})+\mathcal{O}(r^{-1-2\Delta})+\mathcal{O}(r^{-2\Delta}))
\end{align}$$

$$\begin{align}
S_{R,2} & =\dfrac{1}{8\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\left( r^{2}-r^{4}(g_{rr}-r^{-2})-\dfrac{1}{2}g^{(0)ab}(g_{ab}-r^{2}g^{(0)}_{ab}) \right. \\
 & \left.\left.+\dfrac{r}{2}g^{(0)ab}\partial _{r}(g_{ab}-r^{2}g^{(0)}_{ab})-rg^{(0)ab}D^{(0)}_{a}g_{rb}+r^{2}g^{(0)ab}g_{ra}g_{rb}\right)\right|_{r=R}+o(R^{0}) \\
 & \left.-\dfrac{\Delta}{2}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }(r^{2-2\Delta}\psi ^{2}+2r^{2-\Delta}\psi(\phi-r^{-\Delta}\psi))\right|_{r=R}+o(R^{0})+o(R^{1-2\Delta}) \\
 & -\dfrac{\log R}{16\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\tilde{R}
\end{align}$$

$$\begin{align}
S_{R,3} & =-\dfrac{1}{8\pi G}\int _{\Sigma _{f,r_{0}}-\Sigma _{i,r_{0}}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma} \\
 & +\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h^{(0)} }\int ^{R}_{r_{0}}\mathrm{d}ru^{(0)a}(2g_{ra}+r\partial _{r}g_{ra}) \\
 & +\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x \int ^{R}_{r_{0}}\mathrm{d}r(o(r^{-3/2})+o(r^{-2}))
\end{align}$$

$$\begin{align}
S_{R,4} & =\dfrac{\log R}{16\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }\tilde{R}
\end{align}$$

by Gauss-Bonnet

$$\begin{align}
S_{R,5} & =\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}\varphi ru^{(0)a}g_{ra}|_{r=R}+o(R^{-1/2})
\end{align}$$

then we can combine these terms to obtain the total renormalized action

$$\begin{align}
S_{\mathrm{ren}} & =\lim_{R\to\infty}\left(S_{R,1}+S_{R,2}+S_{R,3}+S_{R,4}+S_{R,5}\right), \\
 & =(\text{terms supporting on }M_{r_{0}}\text{ and }\Gamma _{r_{0}}) \\
 & +\lim_{ R \to \infty } \int _{\Gamma}\mathrm{d}^{2}x \int _{r_{0}}^{R}\mathrm{d}r(o(r^{-2})+o(r^{-1}))+\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}\varphi \int _{r_{0}}^{R}\mathrm{d}r(o(r^{-3/2})+o(r^{-2}))+o(R^{0})+o(R^{-1}\log R) \\
 & +\int _{\Gamma}\mathrm{d}^{2}x \int _{r_{0}}^{R}(o(r^{-1})+o(r^{-1-2\Delta})+o(r^{-2\Delta}))+o(R^{0})+o(R^{1-2\Delta}) \\
 & =\text{finite}
\end{align}$$

### Variation of the Action

We take

$$\begin{align}
\delta g_{rr} & =o(r^{-3}), & \delta g_{ra} & =o(r^{-1/2}), & \delta g_{ab} & =o(r^{1}), \\
\delta \phi & =r^{-\Delta}\delta \psi+o(r^{-1})
\end{align}$$

then in the bulk

$$\begin{align}
\sqrt{ -g }E^{\mu \nu}_{g}\delta g_{\mu \nu} & =-\dfrac{\sqrt{ -g }}{16\pi G}(G^{\mu \nu}-g^{\mu \nu})\delta g_{\mu \nu}+\dfrac{\sqrt{ -g }}{2}T^{\mu \nu}\delta g_{\mu \nu} \\
 & =-\dfrac{1}{16\pi G}(o(r^{-1})+o(r^{-3/2})+o(r^{-1}))+o(r^{-2\Delta}) \\
\implies \lim_{ R \to \infty } \int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }E^{\mu \nu}_{g}\delta g_{\mu \nu} & =(\text{finite}) \\
\sqrt{ -g }E_{\phi}\delta \phi & =\sqrt{ -g^{(0)} }\delta \psi \partial _{r}(r^{3-\Delta}\partial _{r}(\phi-r^{-\Delta}\psi)+\Delta r^{2-\Delta}(\phi-r^{-\Delta}\psi)) \\
 & +o(r^{-1})+\mathcal{O}(r^{-1-2\Delta})+o(r^{-2\Delta}) \\
\implies \int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }E_{\phi}\delta \phi & =\int _{M_{r_{0}}}\mathrm{d}^{3}x\sqrt{ -g }E_{\phi}\delta \phi+\left.\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\delta \psi(r^{3-\Delta}\partial _{r}\phi+\Delta r^{2-\Delta}\phi)\right|_{r_{0}}^{R} \\
 & +\int _{\Gamma}\mathrm{d}^{2}x \int ^{R}_{r_{0}}\mathrm{d}r(o(r^{-1})+\mathcal{O}(r^{-1-2\Delta})+o(r^{-2\Delta}))
\end{align}$$

only the upper endpoint can obstruct the limit. This term cancels against the scalar variation on $\displaystyle{\Gamma _{R}}$, as shown below

On $\displaystyle{\Gamma _{R}}$, we have

$$\begin{align}
\sqrt{ -\gamma }F^{ab}_{g}\delta \gamma _{ab} & =o(R^{0}) \\
\implies \lim_{ R \to \infty } \int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }F^{ab}_{g}\delta \gamma _{ab} & =0 \\
\sqrt{ -\gamma }F_{\phi}\delta \phi & =-\sqrt{ -g^{(0)} }\delta \psi\left.(r^{3-\Delta}\partial _{r}\phi+\Delta r^{2-\Delta}\phi)\right|_{r=R}+o(r^{1-2\Delta})
\end{align}$$

thus the boundary term on $\Gamma_R$ exactly cancels the upper-endpoint contribution from the bulk integral, leaving a finite bulk and timelike-boundary variation.

On $\displaystyle{\Sigma}$ and $\displaystyle{\partial \Sigma}$, we have

$$\begin{align}
\theta|_{\Sigma _{R}} & =\dfrac{1}{16\pi G}\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta \sigma _{ij}+\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi \delta \phi \\
 & +\int _{\partial \Sigma}\mathrm{d}\varphi\left(\dfrac{1}{8\pi G}\eta \delta \sqrt{ h }+\dfrac{1}{16\pi G}\int _{r_{0}}^{R}\mathrm{d}r\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta \sigma _{ij}+\int _{r_{0}}^{R}\mathrm{d}r\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi \delta \phi\right) \\
 & =(\text{finite})+\int _{\partial \Sigma}\mathrm{d}\varphi\left(o(R^{-1/2})+\int _{r_{0}}^{R}\mathrm{d}r o(r^{-1})+\int _{r_{0}}^{R}\mathrm{d}r(o(r^{-1/2-2\Delta})+\mathcal{O}(r^{-1-2\Delta}))\right) \\
\implies \lim_{ R \to \infty } \theta|_{\Sigma _{R}} & =(\text{finite})
\end{align}$$

as for the symplectic form

$$\begin{align}
\omega|_{\Sigma _{R}} & =\delta \theta|_{\Sigma _{R}} \\
 & =\dfrac{1}{16\pi G}\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\delta[\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})]\wedge \delta \sigma _{ij}+\int _{\Sigma _{R_{0}}}\mathrm{d}^{2}x\delta(\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi)\wedge \delta \phi \\
 & +\int _{\partial \Sigma}\mathrm{d}\varphi\left(\dfrac{1}{8\pi G}\delta \eta \wedge \delta \sqrt{ h }+\dfrac{1}{16\pi G}\int _{r_{0}}^{R}\mathrm{d}r \delta[\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})]\wedge \delta \sigma _{ij}+\int _{r_{0}}^{R}\mathrm{d}r \delta(\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi)\wedge \delta \phi \right) \\
 & =(\text{finite})+\int _{\partial \Sigma}\mathrm{d}\varphi\left(o(R^{-1/2})+\int _{r_{0}}^{R}\mathrm{d}ro(r^{-1})+\int _{r_{0}}^{R}\mathrm{d}r(o(r^{-1/2-2\Delta})+\mathcal{O}(r^{-1-2\Delta})) \right) \\
\implies \lim_{ R \to \infty } \omega|_{\Sigma _{R}} & =(\text{finite})
\end{align}$$

### Noether Charges

Consider

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{R}} & =-\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\mathcal{L}-\int _{\partial \Sigma _{R}}\mathrm{d}x\sqrt{ h }\tau ^{(1)}_{a}\mu _{\xi}^{a}+X_{\xi}\cdot \delta B_{\Sigma,R}, \\
\mathcal{L} & =\dfrac{1}{16\pi G}(R+2)-\dfrac{1}{2}(\nabla _{\mu}\phi \nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2}) \\
\mu _{\xi}^{a} & =\dfrac{1}{8\pi G}[(K^{\Gamma}-1)\xi _{\parallel}^{a}-D^{a}(n_{\mu}\xi ^{\mu})]-\dfrac{\Delta}{2}\phi ^{2}\xi _{\parallel}^{a} \\
B_{\Sigma,R} & =-\dfrac{1}{8\pi G}\int _{\Sigma _{R}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{R}}\mathrm{d}x\sqrt{ h }\eta
\end{align}$$

which implies

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{R}} & =-\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\mathcal{L}-\dfrac{1}{8\pi G}\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\delta _{\xi}(\sqrt{ \sigma }K^{\Sigma}) \\
 & +\left.\int _{\partial \Sigma}\mathrm{d}\varphi\left(-\dfrac{1}{8\pi G}\sqrt{ h }\tau ^{(1)}_{a}[(K^{\Gamma}-1)\xi _{\parallel}^{a}-D^{a}(n_{\mu}\xi ^{\mu})]+\dfrac{\Delta}{2}\sqrt{ h }\phi ^{2}\tau ^{(1)}_{a}\xi _{\parallel}^{a}+\dfrac{1}{8\pi G}\delta _{\xi}(\sqrt{ h }\eta)\right)\right|_{r=R} \\
 & +\int _{\partial \Sigma}\mathrm{d}\varphi \int _{r}^{R}\mathrm{d}r\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\left(-\dfrac{1}{16\pi G}(R+2)+\dfrac{1}{2}(\nabla _{\mu}\phi \nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2}) \right) \\
 & +\int _{\partial \Sigma}\mathrm{d}\varphi \int _{r}^{R}\mathrm{d}r \delta _{\xi}\left( -\dfrac{1}{8\pi G}\sqrt{ \sigma }K^{\Sigma} \right)
\end{align}$$

where

$$\begin{align}
-\dfrac{\sqrt{ h }}{8\pi G}\tau ^{(1)}_{a}(K^{\Gamma}-1)\xi _{\parallel}^{a} & =-\dfrac{\sqrt{ h }}{8\pi G}\tau ^{(1)}_{a}(K^{\Gamma}-1)\xi ^{(0)a}+\dfrac{R\sqrt{ h^{(0)} }}{16\pi G}D^{(0)}_{b}\xi ^{(0)b}u^{(0)a}g_{ra}+o(R^{-1/2}) \\
\dfrac{\sqrt{ h }}{8\pi G}\tau ^{(1)}_{a}D^{a}(n_{\mu}\xi ^{\mu}) & =-\dfrac{\sqrt{ h^{(0)} }}{16\pi G}u^{(0)a}D^{(0)}_{a}D^{(0)}_{b}\xi ^{(0)b}+o(R^{-1}) \\
\dfrac{\Delta}{2}\sqrt{ h }\phi ^{2}\tau ^{(1)}_{a}\xi _{\parallel}^{a} & =\dfrac{\Delta}{2} \sqrt{ h^{(0)} }u_{a}^{(0)}\xi ^{(0)a}R^{2}\phi ^{2}+o(R^{1-2\Delta}) \\
\dfrac{1}{8\pi G}\delta _{\xi}(\sqrt{ h }\eta) & =-\dfrac{R\sqrt{ h^{(0)} }}{8\pi G}u^{(0)a}\delta _{\xi}g_{ra}+o(R^{-1/2}) \\
\delta _{\xi}g_{ra} & =\xi ^{(0)b}D^{(0)}_{b}g_{ra}+g_{rb}D^{(0)}_{a}\xi ^{(0)b}-\dfrac{1}{2}D^{(0)}_{b}\xi ^{(0)b}\partial _{r}(rg_{ra})-\dfrac{1}{2r}D^{(0)}_{a}D^{(0)}_{b}\xi ^{(0)b}+o(r^{-2}) \\
-\dfrac{\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}}{16\pi G}(R+2) & =\dfrac{1}{8\pi G}\partial _{r}(\sqrt{ h }\tau ^{(1)}_{a}(K^{\Gamma}-1)\xi ^{(0)a})-\dfrac{\sqrt{ h^{(0)} }u^{(0)}_{a}\xi ^{(0)a}}{8\pi G}D_{b}^{(0)}(g^{(0)bc}g_{rc}) \\
 & -\dfrac{\sqrt{ h^{(0)} }u^{(0)}_{a}\xi ^{(0)a}}{16\pi Gr}R+o(r^{-1})+o(r^{-2}) \\
\dfrac{\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}}{2}(\nabla _{\nu}\phi \nabla ^{\nu}\phi+\Delta(\Delta-2)\phi ^{2}) & =-\dfrac{\Delta}{2}\sqrt{ h^{(0)} }u^{(0)}_{a}\xi ^{(0)a}\partial _{r}(r^{2}\phi ^{2})+o(r^{-1})+\mathcal{O}(r^{-1-2\Delta})+o(r^{-2\Delta}) \\
-\dfrac{1}{8\pi G}\delta _{\xi}(\sqrt{ \sigma }K^{\Sigma}) & =\dfrac{\sqrt{ h^{(0)} }u^{(0)a}}{8\pi G}(\partial _{r}(r \delta _{\xi}g_{ra})+\delta _{\xi}g_{ra})+o(r^{-3/2})+o(r^{-2})
\end{align}$$

then

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{R}} & -\left(-\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\mathcal{L}-\dfrac{1}{8\pi G}\int _{\Sigma _{r_{0}}}\mathrm{d}^{2}x\delta _{\xi}(\sqrt{ \sigma }K^{\Sigma})\right) \\
 & =\left.\int _{\partial \Sigma}\mathrm{d}\varphi\left(-\dfrac{\sqrt{ h }}{8\pi G}\tau ^{(1)}_{a}(K^{\Gamma}-1)\xi ^{(0)a}+\dfrac{\Delta}{2}\sqrt{ h^{(0)} }u_{a}^{(0)}\xi ^{(0)a}r^{2}\phi ^{2}-\dfrac{r\sqrt{ h^{(0)} }}{8\pi G}u^{(0)a}\delta _{\xi}g_{ra}+\dfrac{r\sqrt{ h^{(0)} }}{16\pi G}D^{(0)}_{b}\xi ^{(0)b}u^{(0)a}g_{ra}  \right)\right|_{r=r_{0}} \\
 & -\dfrac{1}{16\pi G}\int _{\partial \Sigma}\mathrm{d}\varphi \sqrt{ h^{(0)} }u^{(0)a}D^{(0)}_{a}D^{(0)}_{b}\xi ^{(0)b}+\int _{\partial \Sigma}\mathrm{d}\varphi \int _{r_{0}}^{R}\mathrm{d}r\left(o(r^{-1})+\mathcal{O}(r^{-1-2\Delta})+o(r^{-2\Delta}) \right) \\
 & +o(R^{-1/2})+o(R^{-1})+o(R^{1-2\Delta}) \\
\implies \lim_{ R \to \infty } \alpha _{\xi}|_{\Sigma _{R}} & =(\text{finite})
\end{align}$$

consider

$$\begin{align}
\beta _{\xi}|_{\Gamma _{R}} & =\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}(\mathcal{V}_{g}+\mathcal{V}_{\phi}) \\
\mathcal{V}_{g} & =\dfrac{1}{16\pi G}[\tilde{R}+(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})] \\
\mathcal{V}_{\phi} & =-\dfrac{1}{2}(n^{\mu}\nabla _{\mu}\phi+\Delta \phi)^{2}-\dfrac{1}{2}D_{a}\phi D^{a}\phi-\dfrac{\Delta}{2}(K^{\Gamma}-2)\phi ^{2}
\end{align}$$

where

$$\begin{align}
n_{\mu}\xi ^{\mu} & =-\dfrac{1}{2}D^{(0)}_{a}\xi ^{(0)a}+o(R^{-1}) \\
\sqrt{ -\gamma }\tilde{R} & =\sqrt{ -g^{(0)} }R^{(0)}+o(R^{-1}) \\
\sqrt{ -\gamma }[(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})] & =o(R^{0}) \\
\sqrt{ -\gamma }(n^{\mu}\nabla _{\mu}\phi+\Delta \phi)^{2} & =o(R^{0}) \\
\sqrt{ -\gamma }D_{a}\phi D^{a}\phi & =\mathcal{O}(R^{-2\Delta}) \\
\sqrt{ -\gamma }(K^{\Gamma}-2)\phi ^{2} & =o(R^{1-2\Delta})
\end{align}$$

then

$$\begin{align}
\beta _{\xi}|_{\Gamma _{R}} & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }R^{(0)}D^{(0)}_{a}\xi ^{(0)a} \\
 & +\dfrac{1}{16\pi G}(o(R^{-1})+o(R^{0})+o(R^{0})+\mathcal{O}(R^{-2\Delta})+o(R^{1-2\Delta})) \\
\implies \lim_{ R \to \infty } \beta _{\xi}|_{\Gamma _{R}} & =-\dfrac{1}{32\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }R^{(0)}D^{(0)}_{a}\xi ^{(0)a}
\end{align}$$

the Noether charge

$$\begin{align}
H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} & =\lim_{ R \to \infty } (X_{\xi}\cdot \theta-\alpha _{\xi})|_{\Sigma _{R},\tilde{\mathcal{P}}}
\end{align}$$

since $\displaystyle{X_{\xi}}$ preserves the asymptotic conditions, the same esitimates show that $\displaystyle{X_{\xi}\cdot \theta}$ has a finite limit, so $\displaystyle{H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}}}$ is finite.

---

# Minimally Coupled Scalar with $\displaystyle{0<\Delta< \dfrac{1}{2}}$

Suppose $\displaystyle{\Delta\neq \dfrac{1}{n},n\in \mathbb{N}}$. We take the following asymptotic boundary conditions

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+\sum _{k\geqslant 1,k\Delta<1} A_{k}(\Delta)\kappa ^{2k}\psi ^{2k}r^{-2-2k\Delta}+\mathcal{O}(r^{-4}) \\
g_{ra} & =\mathcal{O}(r^{-1}),\quad g_{ab}=r^{2}g^{(0)}_{ab}+\mathcal{O}(r^{0}) \\
\phi & =\sum _{k\geqslant0,(k+1)\Delta<1}c_{k}(\Delta)\kappa ^{2k}\psi ^{2k+1}r^{-(2k+1)\Delta}+r^{-(2-\Delta)}\chi+o(r^{-(2-\Delta)}), & c_{0}=1
\end{align}$$

with $\displaystyle{\kappa ^{2}=8\pi G}$. Here $\displaystyle{A_{k}(\Delta)}$ and $\displaystyle{c_{k}(\Delta)}$ are constants that depend only on $\displaystyle{\Delta}$, which will be determined later. For future convenience, we denote $\displaystyle{N=\lfloor 1/\Delta \rfloor}$.

The regulated action is chosen to be

$$\begin{align}
S_{R} & =\dfrac{1}{2\kappa ^{2}}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)+\dfrac{1}{\kappa ^{2}}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }(K^{\Gamma}-1) \\
 & -\dfrac{1}{\kappa ^{2}}\int _{\Sigma _{f,R}-\Sigma _{i,R}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }\eta \\
 & +\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }\left(-\dfrac{1}{2} \nabla _{\mu}\phi \nabla ^{\mu}\phi-\dfrac{1}{2}\Delta(\Delta-2)\phi ^{2}\right) \\
 & -\dfrac{1}{\kappa ^{2}}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }U_{N}(\kappa \phi) \\
U_{N}(x) & =\sum ^{N}_{k=1}a_{k}(\Delta)x^{2k}
\end{align}$$

We take the expansions to be differentiable term by term. To determine $\displaystyle{A_k}$ and $\displaystyle{c_k}$, we impose the bulk eoms near the boundary. The radial Einstein equation and the scalar equation give

$$\begin{align}
r\partial _r\log(r^{2}g_{rr}) & =2\kappa^{2}(r\partial _r\phi)^{2}+\mathcal{O}(r^{-2}), \\
\left[(r\partial _r)^{2}+2r\partial _r-\Delta(\Delta-2)\right]\phi & =\kappa^{2}(r\partial _r\phi)^{3}+\Delta(\Delta-2)(r^{2}g_{rr}-1)\phi+\mathcal{O}(r^{-2-\Delta}).
\end{align}$$

Equating the coefficients of $\displaystyle{r^{-2k\Delta}}$ and $\displaystyle{r^{-(2k+1)\Delta}}$, respectively, we obtain

$$\begin{align}
kA_k & =-\Delta\sum_{i+j+m=k-1}(2i+1)(2j+1)c_i c_j A_m, & 1\leqslant k\leqslant N, \\
4k\Delta\big((k+1)\Delta-1\big)c_k & =\Delta(\Delta-2)\sum_{j=1}^{k}A_j c_{k-j} \\
 & \quad-\Delta^{3}\sum_{i+j+m=k-1}(2i+1)(2j+1)(2m+1)c_i c_j c_m, & 1\leqslant k<N,
\end{align}$$

where $\displaystyle{A_0=c_0=1}$ and $\displaystyle{i,j,m\geqslant0}$. The first equation gives $\displaystyle{A_k}$ in terms of $\displaystyle{A_0,\ldots,A_{k-1}}$ and $\displaystyle{c_0,\ldots,c_{k-1}}$. Substituting $\displaystyle{A_k}$ in the second equation gives $\displaystyle{c_k}$ for $\displaystyle{k<N}$.

We choose $\displaystyle{a_k}$ so that $\displaystyle{1+U_N(\kappa\phi)=(r^2g_{rr})^{-1/2}+\mathcal O(r^{-2})}$. Taking a radial derivative and using the first Einstein equation above gives

$$\begin{align}
\dfrac{\kappa r\partial_r\phi}{\sqrt{r^{2}g_{rr}}} & =-U_N'(\kappa\phi)+\mathcal{O}(r^{-(2-\Delta)}).
\end{align}$$

The radial Einstein constraint then gives

$$\begin{align}
\dfrac{1-\frac{1}{2}\kappa^{2}(r\partial_r\phi)^2}{r^{2}g_{rr}} & =1-\dfrac{1}{2}\Delta(\Delta-2)(\kappa\phi)^2+\mathcal{O}(r^{-2}),\\
(1+U_N(x))^{2}-\dfrac{1}{2}U_N'(x)^{2} & =1-\dfrac{1}{2}\Delta(\Delta-2)x^{2}+\mathcal{O}(x^{2N+2}).
\end{align}$$

For $\displaystyle{\phi=r^{-\Delta}\psi+o(r^{-\Delta})}$, the coefficients of $\displaystyle{x^2}$ and $\displaystyle{x^{2k}}$ give

$$\begin{align}
a_1 & =\dfrac{\Delta}{2}, \\
2(1-k\Delta)a_k & =2\sum_{i=2}^{k-1}i(k+1-i)a_i a_{k+1-i}-\sum_{i=1}^{k-1}a_i a_{k-i}, & 2\leqslant k\leqslant N.
\end{align}$$

In particular,

$$\begin{align}
A_1 & =-\Delta, & c_1 & =-\dfrac{\Delta(1-\Delta)}{2(1-2\Delta)}, \\
A_2 & =\dfrac{\Delta^{2}(4-5\Delta)}{2(1-2\Delta)}, & a_2 & =-\dfrac{\Delta^{2}}{8(1-2\Delta)}.
\end{align}$$

## CPS Analysis

Taking a variation of the action, we obtain

$$\begin{align}
\delta S_R &=\int_{M_R}\mathrm d^3x\sqrt{-g}(E_g^{\mu\nu}\delta g_{\mu\nu}+E_\phi\delta\phi) +\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}(F_g^{ab}\delta\gamma_{ab}+F_\phi\delta\phi)+\theta|_{\Sigma_{f,R}}-\theta|_{\Sigma_{i,R}},\\
F_g^{ab} &=\dfrac1{2\kappa^2}\left[(K^\Gamma-1-U_N(\kappa\phi))\gamma^{ab}-K^{\Gamma ab}\right].
\end{align}$$

The bulk terms and $\displaystyle{\theta|_{\Sigma_R}}$ are the same as for $\displaystyle{1/2<\Delta<1}$. On $\displaystyle{\Gamma_R}$ the slow powers in $\displaystyle{F_\phi}$ cancel, leaving

$$\begin{align}
F_\phi &=-n^\mu\nabla_\mu\phi-\dfrac1\kappa U_N'(\kappa\phi)=(2-2\Delta)\chi r^{-(2-\Delta)}+o(r^{-(2-\Delta)}).
\end{align}$$

Upon imposing the bulk eoms and taking the asymptotic limit at fixed $\displaystyle{g^{(0)}_{ab}}$, the boundary variation becomes

$$\begin{align}
\delta S|_{\Gamma,\mathrm{bulk\ eom}} &=(2-2\Delta)\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\chi\,\delta\psi .
\end{align}$$

Since $\displaystyle{\psi}$ is allowed to vary freely, the boundary equation is $\displaystyle{\chi=0}$. We restrict to the pre-phase space $\displaystyle{\tilde{\mathcal P}}$ defined by the asymptotic boundary conditions, the bulk eoms and $\displaystyle{\chi=0}$. Then

$$\begin{align}
\Omega|_{\Sigma_R}&=\delta\theta|_{\Sigma_R,\tilde{\mathcal P}}, & (2-2\Delta)\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\delta\chi\wedge\delta\psi\big|_{\tilde{\mathcal P}}&=0.
\end{align}$$

## Asymptotic Symmetries

At fixed $\displaystyle{g^{(0)}_{ab}}$, the asymptotic Killing vectors satisfy

$$\begin{align}
\xi^r &=-r\sigma_\xi+\mathcal O(r^{-1}), & \xi^a &=\xi^{(0)a}+\mathcal O(r^{-2}),\\
D^{(0)}_a\xi^{(0)}_b+D^{(0)}_b\xi^{(0)}_a &=2\sigma_\xi g^{(0)}_{ab}, & \sigma_\xi &=\dfrac12 D^{(0)}_a\xi^{(0)a}.
\end{align}$$

Acting on the scalar field with $\displaystyle{\delta_\xi\phi=\mathcal L_\xi\phi}$ gives

$$\begin{align}
\delta_\xi\psi &=\xi^{(0)a}\partial_a\psi+\Delta\sigma_\xi\psi, & \delta_\xi\chi &=\xi^{(0)a}\partial_a\chi+(2-\Delta)\sigma_\xi\chi .
\end{align}$$

In $\displaystyle{\mathcal L_\xi g_{rr}}$, the radial terms at order $\displaystyle{r^{-2-2k\Delta}}$ give $\displaystyle{((2+2k\Delta)\sigma_\xi-2\sigma_\xi)\psi^{2k}=2k\Delta\sigma_\xi\psi^{2k}}$. This is the radial contribution to $\displaystyle{\delta_\xi(\psi^{2k})}$. Similarly the coefficient of $\displaystyle{r^{-(2k+1)\Delta}}$ in $\displaystyle{\mathcal L_\xi\phi}$ varies as $\displaystyle{\psi^{2k+1}}$. Thus $\displaystyle{X_\xi}$ preserves the boundary conditions and $\displaystyle{\chi=0}$.

Acting with $\displaystyle{X_\xi}$ on the regulated action gives

$$\begin{align}
\delta_\xi S_R &=\alpha_\xi|_{\Sigma_{f,R}}-\alpha_\xi|_{\Sigma_{i,R}}+\beta_\xi|_{\Gamma_R},\\
\alpha_\xi|_{\Sigma_R} &=-\int_{\Sigma_R}\mathrm d^2x\sqrt\sigma\,\tau_\mu\xi^\mu\mathcal L-\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\tau^{(1)}_a\mu_\xi^a+X_\xi\cdot\delta B_{\Sigma,R},\\
\mu_\xi^a &=\dfrac1{\kappa^2}\left[(K^\Gamma-1-U_N(\kappa\phi))\xi_\parallel^a-D^a(n_\mu\xi^\mu)\right],\\
\beta_\xi|_{\Gamma_R} &=\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\,n_\mu\xi^\mu(\mathcal V_g+\mathcal V_\phi),
\end{align}$$

where

$$\begin{align}
B_{\Sigma,R}&=-\dfrac1{\kappa^2}\int_{\Sigma_R}\mathrm d^2x\sqrt\sigma K^\Sigma+\dfrac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\eta,\\
2\kappa^2(\mathcal V_g+\mathcal V_\phi)&=\tilde R\\
 & \quad+\left[K^{\Gamma}-2(1+U_N(\kappa\phi))\right]^2 -\left[K^{\Gamma}_{ab}-(1+U_N(\kappa\phi))\gamma_{ab}\right]\left[K^{\Gamma ab}-(1+U_N(\kappa\phi))\gamma^{ab}\right] \\
 & \quad-\left[\kappa n^\mu\nabla_\mu\phi+U_N'(\kappa\phi)\right]^2-\kappa^2D_a\phi D^a\phi \\
 & \quad+U_N'(\kappa\phi)^2-2(1+U_N(\kappa\phi))^2+2-\Delta(\Delta-2)(\kappa\phi)^2 .
\end{align}$$

Substituting the boundary conditions gives

$$\begin{align}
2\kappa^2\sqrt{-\gamma}(\mathcal V_g+\mathcal V_\phi) &=\sqrt{-\gamma}\,\tilde R+\mathcal O(R^{-2})+\mathcal O(R^{-2+2\Delta})+\mathcal O(R^{-2\Delta})+\mathcal O(R^{2-2(N+1)\Delta}).
\end{align}$$

Since $\displaystyle{n_\mu\xi^\mu=-\sigma_\xi+\mathcal O(R^{-2\Delta})}$ and $\displaystyle{(N+1)\Delta>1}$, we obtain

$$\begin{align}
\lim_{R\to\infty}\beta_\xi|_{\Gamma_R} &=-\dfrac{1}{2\kappa^2}\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\sigma_\xi R^{(0)} .
\end{align}$$

This does not depend on the configuration, so $\displaystyle{X_\xi}$ is a symmetry when the regulator is removed.

### Noether Charges

The corresponding Noether charge is

$$\begin{align}
H_\xi|_{\Sigma,\tilde{\mathcal P}} &=\lim_{R\to\infty}(X_\xi\cdot\theta-\alpha_\xi)|_{\Sigma_R,\tilde{\mathcal P}}\\
 &=\lim_{R\to\infty}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,\tau^{(1)a}\xi_\parallel^b\mathcal T_{ab},\\
\mathcal T_{ab} &=\dfrac1{\kappa^2}\left[(K^\Gamma-1-U_N(\kappa\phi))\gamma_{ab}-K^\Gamma_{ab}\right].
\end{align}$$

Here $\displaystyle{K^\Gamma_{ab}-(1+U_N(\kappa\phi))\gamma_{ab}=\mathcal O(1)}$ and $\displaystyle{\sqrt h\,\tau^{(1)a}\to\sqrt{h^{(0)}}u^{(0)a}}$. In particular, $\displaystyle{H_\xi=0}$ for $\displaystyle{\xi^{(0)a}=0}$.

#### Charge Difference Between Two Cuts

On $\displaystyle{\tilde{\mathcal P}}$, the tangential Einstein constraint gives $\displaystyle{D^{(0)}_a\mathcal T_{\rm ren}^{ab}=0}$ and the radial constraint gives $\displaystyle{g^{(0)}_{ab}\mathcal T_{\rm ren}^{ab}=R^{(0)}/(2\kappa^2)}$, where $\displaystyle{\mathcal T^{\rm ren}_{ab}=\lim_{R\to\infty}\mathcal T_{ab}}$. Taking the difference of the two surface integrals with the future unit normal at both cuts gives

$$\begin{align}
H_\xi|_{\Sigma_f,\tilde{\mathcal P}}-H_\xi|_{\Sigma_i,\tilde{\mathcal P}} &=-\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,D^{(0)}_a(\mathcal T_{\rm ren}^{ab}\xi_b^{(0)})\\
&=-\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\mathcal T_{\rm ren}^{ab}D^{(0)}_{(a}\xi^{(0)}_{b)} =-\frac1{2\kappa^2}\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\sigma_\xi R^{(0)}=\int_\Gamma\beta_\xi .
\end{align}$$

#### Variation of the Charge on One Cut

To compare the surface integral with the contraction of the symplectic form, take a bulk solution and a linearized solution $\displaystyle{\delta}$ at fixed $\displaystyle{g^{(0)}_{ab}}$ and $\displaystyle{\xi^{(0)a}}$. Keep $\displaystyle{\chi}$ until the last step. Near the cut choose $\displaystyle{g_{ra}=0}$ and representatives preserving this gauge. Then $\displaystyle{n}$ lies in $\displaystyle{\Sigma}$, $\displaystyle{\tau=\tau^{(1)}}$, and the joint term $\displaystyle{\delta\eta\wedge\delta\sqrt h}$ vanishes. Decompose $\displaystyle{\xi=L\tau+V}$, with $\displaystyle{L=-\tau\cdot\xi}$ and $\displaystyle{V=V^r\partial_r+V^A\partial_A}$, where $\displaystyle{A}$ labels the cut coordinate. Write $\displaystyle{k=n(\log\sqrt h)}$ and $\displaystyle{W=1+U_N(\kappa\phi)}$. The two projections of the wall stress tensor give the regulated surface integral

$$\begin{align}
\kappa^2\mathcal T_{\tau\tau}&=W-k, & \kappa^2\mathcal T_{\tau A}&=K^\Sigma_{nA},\\
H_{\xi,R}&=\frac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,[L(W-k)+V^A K^\Sigma_{nA}].
\end{align}$$

For the other side use $\displaystyle{\pi^{ij}=\sqrt\sigma(K^{\Sigma ij}-K^\Sigma\sigma^{ij})/(2\kappa^2)}$, $\displaystyle{p_\phi=\sqrt\sigma\,\tau(\phi)}$, and $\displaystyle{q_{ij}=\delta\sigma_{ij}}$, $\displaystyle{q=\sigma^{ij}q_{ij}}$. Contracting the two canonical terms in $\displaystyle{\omega_{\Sigma_R}}$ gives

$$\begin{align}
-\omega_{\Sigma_R}(X_\xi,\delta)=\int_{\Sigma_R}\mathrm d^2x\,[\delta\pi^{ij}\,\delta_\xi\sigma_{ij}-\delta_\xi\pi^{ij}\,q_{ij}+\delta p_\phi\,\delta_\xi\phi-\delta_\xi p_\phi\,\delta\phi].
\end{align}$$

Integrate the ADM evolution terms by parts, keeping the lapse and shift fixed in the smearing of the constraints. The volume terms are $\displaystyle{L\delta\mathcal H+V^i\delta\mathcal H_i}$ and vanish by the linearized **total** Einstein–scalar constraints. With $\displaystyle{D_i}$ the covariant derivative of $\displaystyle{\sigma_{ij}}$, the spatial Ricci scalar and the scalar gradient energy leave the lapse terms

$$\begin{align}
B_L^g&=\frac1{2\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,[L n^i(D^jq_{ij}-D_iq)-n^i(D^jL)q_{ij}+n(L)q],\\
B_L^\phi&=-\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,L n(\phi)\delta\phi .
\end{align}$$

For the unit tangent $\displaystyle{e}$ to the cut, $\displaystyle{q_{ne}=0}$ and $\displaystyle{q_{ee}=2\delta\sqrt h/\sqrt h}$. Thus $\displaystyle{n^i(D^jq_{ij}-D_iq)=k(q_{nn}-q_{ee})-n(q_{ee})}$ and $\displaystyle{2\delta k=n(q_{ee})-kq_{nn}}$, so that

$$\begin{align}
B_L^g=\frac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\,[-L\,\delta(\sqrt h\,k)+n(L)\,\delta\sqrt h].
\end{align}$$

The shift contributes

$$\begin{align}
B_V&=\int_{\partial\Sigma_R}\mathrm dx\,[2V^i\delta\pi^r{}_i-V^r(\pi^{ij}q_{ij}+p_\phi\delta\phi)] =\frac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\,V^A\delta(\sqrt h\,K^\Sigma_{nA})+o(1).
\end{align}$$

Indeed, $\displaystyle{2\pi^r{}_A=\sqrt h\,K^\Sigma_{nA}/\kappa^2}$ and $\displaystyle{2\pi^r{}_r=-\sqrt{g_{rr}}\sqrt h\,K^\Sigma_{ee}/\kappa^2}$. The leading value of $\displaystyle{\sqrt h\,K^\Sigma_{ee}}$ is fixed by $\displaystyle{g^{(0)}}$, while $\displaystyle{\sqrt{g_{rr}}V^r=\mathcal O(1)}$ and $\displaystyle{\delta\log g_{rr}=\mathcal O(R^{-2\Delta})}$. Hence the radial momentum variation tends to zero. The last two terms multiplied by $\displaystyle{V^r}$ are $\displaystyle{\mathcal O(R^{-2\Delta})}$. Also $\displaystyle{\delta V^A=\mathcal O(R^{-2})}$ at fixed boundary label, so the tangential shift agrees with the variation of the momentum term in $\displaystyle{H_{\xi,R}}$ up to $\displaystyle{o(1)}$.

Subtracting the variation of the surface integral now gives

$$\begin{align}
-\omega_{\Sigma_R}(X_\xi,\delta)-\delta H_{\xi,R} &=\frac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\,[(n(L)-LW)\delta\sqrt h-\sqrt h(W-k)\delta L]\\
&\quad-\int_{\partial\Sigma_R}\mathrm dx\sqrt h\,L\left[n(\phi)+\frac1\kappa U_N'(\kappa\phi)\right]\delta\phi+o(1).
\end{align}$$

Write $\displaystyle{L=R L^{(0)}+\mathcal O(R^{-1})}$, with $\displaystyle{L^{(0)}=-u^{(0)}\cdot\xi^{(0)}}$. Since $\displaystyle{W=(r^2g_{rr})^{-1/2}+\mathcal O(r^{-2})}$, we have $\displaystyle{n(L)-LW=\mathcal O(R^{-1})}$ and $\displaystyle{W-k=\mathcal O(R^{-2})}$. Both $\displaystyle{\delta\sqrt h}$ and $\displaystyle{\delta L}$ are $\displaystyle{\mathcal O(R^{-1})}$, so the first line vanishes in the limit. In the second line the slow powers in $\displaystyle{-n(\phi)}$ from the symplectic form cancel those in $\displaystyle{-U_N'(\kappa\phi)/\kappa}$ from the charge. Their sum is $\displaystyle{F_\phi=(2-2\Delta)\chi R^{-(2-\Delta)}+o(R^{-(2-\Delta)})}$. Therefore

$$\begin{align}
\lim_{R\to\infty}[-\omega_{\Sigma_R}(X_\xi,\delta)-\delta H_{\xi,R}] &=(2-2\Delta)\int_{\partial\Sigma}\mathrm dx\sqrt{h^{(0)}}\,L^{(0)}\chi\,\delta\psi .
\end{align}$$

The radial gauge does not restrict the test variation: to remove $\displaystyle{\delta g_{ra}}$ at $\displaystyle{g_{ra}=0}$ one can take $\displaystyle{v^r=0}$, $\displaystyle{\partial_r v^a=-\gamma^{ab}\delta g_{rb}}$, $\displaystyle{v^a(\infty)=0}$. Then $\displaystyle{v^a=\mathcal O(R^{-2})}$. In the unreduced lapse and shift surface terms its orthonormal components and first derivatives are $\displaystyle{\mathcal O(R^{-1})}$, while $\displaystyle{q_{ij}}$ and its first derivatives in that frame are $\displaystyle{\mathcal O(R^{-2\Delta})}$. Even after multiplication by the cut length the gravitational and scalar terms are $\displaystyle{o(1)}$, and the joint two-form is $\displaystyle{\mathcal O(R^{-2})}$. Thus the compensating direction pairs to zero; being tangent to the wall with zero boundary value, it also leaves the limiting stress tensor integral unchanged. Imposing $\displaystyle{\chi=0}$ finally gives, for every tangent variation on $\displaystyle{\tilde{\mathcal P}}$,

$$\begin{align}
X_\xi\cdot\Omega_\Sigma\big|_{\tilde{\mathcal P}}=-\delta H_\xi\big|_{\Sigma,\tilde{\mathcal P}} .
\end{align}$$

### Poisson Algebra

Denote the limiting stress tensor by $\displaystyle{\mathcal T^{\mathrm{ren}}_{ab}=\lim_{R\to\infty}\mathcal T_{ab}}$. On $\displaystyle{\tilde{\mathcal P}}$ the tangential and radial Einstein constraints give, respectively,

$$\begin{align}
D^{(0)a}\mathcal T^{\mathrm{ren}}_{ab} &=0, & g^{(0)ab}\mathcal T^{\mathrm{ren}}_{ab} &=\dfrac{R^{(0)}}{2\kappa^2}.
\end{align}$$

Taking $\displaystyle{g_{ra}=0}$ and $\displaystyle{\zeta^r=-r\sigma_\zeta}$, we have

$$\begin{align}
\mathcal L_\zeta g_{ra}=0\quad &\implies\quad \partial_r\zeta^a=-g_{rr}\gamma^{ab}\partial_b\zeta^r,\\
\zeta^a&=\zeta^{(0)a}-\dfrac{1}{2r^2}D^{(0)a}\sigma_\zeta+\mathcal O(r^{-2-2\Delta}).
\end{align}$$

Acting on $\displaystyle{r^2g^{(0)}_{ab}}$, the second term gives $\displaystyle{-D^{(0)}_a D^{(0)}_b\sigma_\zeta}$ at order $\displaystyle{r^0}$. Substituting in the stress tensor gives

$$\begin{align}
\delta_\zeta\mathcal T^{\mathrm{ren}}_{ab} &=\mathcal L_{\zeta^{(0)}}\mathcal T^{\mathrm{ren}}_{ab}-\dfrac1{\kappa^2}\left(D^{(0)}_aD^{(0)}_b\sigma_\zeta-g^{(0)}_{ab}D^{(0)c}D^{(0)}_c\sigma_\zeta\right).
\end{align}$$

The Poisson bracket is defined by $\displaystyle{\{H_\xi,H_\zeta\}=X_\zeta\cdot\delta H_\xi}$ with $\displaystyle{\xi^{(0)a}}$ held fixed. Using the divergence and trace equations in the Lie derivative term, we obtain

$$\begin{align}
\{H_\xi,H_\zeta\}-H_{[\xi,\zeta]} &=\dfrac1{\kappa^2}\int_{\partial\Sigma}\mathrm dx\sqrt{h^{(0)}}u^{(0)a}\left[\dfrac{R^{(0)}}2\sigma_\xi\zeta^{(0)}_a-\xi^{(0)b}D^{(0)}_aD^{(0)}_b\sigma_\zeta+\xi^{(0)}_a D^{(0)b}D^{(0)}_b\sigma_\zeta\right],
\end{align}$$

where $\displaystyle{[\xi,\zeta]}$ has boundary value $\displaystyle{[\xi^{(0)},\zeta^{(0)}]}$. Integrating by parts on the closed cut and using $\displaystyle{R^{(0)}_{ab}=\tfrac12R^{(0)}g^{(0)}_{ab}}$ gives

$$\begin{align}
\{H_\xi,H_\zeta\}|_{\tilde{\mathcal P}} &=H_{[\xi,\zeta]}+K(\xi,\zeta),\\
K(\xi,\zeta) &=\dfrac1{\kappa^2}\int_{\partial\Sigma}\mathrm dx\sqrt{h^{(0)}}\,u^{(0)a}\left[\sigma_\xi D^{(0)}_a\sigma_\zeta-\sigma_\zeta D^{(0)}_a\sigma_\xi+\dfrac{R^{(0)}}2\left(\sigma_\xi\zeta^{(0)}_a-\sigma_\zeta\xi^{(0)}_a\right)\right].
\end{align}$$

The central term is the same as for $\displaystyle{1/2<\Delta<1}$. Comparing the trace with $\displaystyle{cR^{(0)}/(24\pi)}$ gives $\displaystyle{c=12\pi/\kappa^2=3/(2G)}$.

## Finiteness

### Action

We impose the boundary conditions above without imposing the bulk eoms. Adding the two logarithmic terms whose sum vanishes by Gauss-Bonnet, we write

$$\begin{align}
S_{R} & =S_{R,1}+S_{R,2}+S_{R,3}+S_{R,4}+S_{R,5} \\
S_{R,1} & =\dfrac{1}{2\kappa ^{2}}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{-g}(R+2)-\dfrac{1}{2}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{-g}\left(\nabla _{\mu}\phi\nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2}\right) \\
S_{R,2} & =\dfrac{1}{\kappa ^{2}}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{-\gamma}\left(K^{\Gamma}-1-U_N(\kappa\phi)-\dfrac{1}{2}\log R\,\tilde R\right) \\
S_{R,3} & =-\dfrac{1}{\kappa ^{2}}\int _{\Sigma _{f,R}-\Sigma _{i,R}}\mathrm{d}^{2}x\sqrt{\sigma}K^{\Sigma} \\
S_{R,4} & =\dfrac{\log R}{\kappa ^{2}}\int _{\partial\Sigma _{f,R}-\partial\Sigma _{i,R}}\mathrm{d}x\sqrt{h}K^{H} \\
S_{R,5} & =\dfrac{1}{\kappa ^{2}}\int _{\partial\Sigma _{f,R}-\partial\Sigma _{i,R}}\mathrm{d}x\sqrt{h}\eta .
\end{align}$$

The Gauss equation gives

$$\begin{align}
\mathcal L&=\mathcal V_g+\mathcal V_\phi-\dfrac1{\kappa^2}\nabla_\mu\left[(K^\Gamma-1-U_N(\kappa\phi))n^\mu-n^\nu\nabla_\nu n^\mu\right].
\end{align}$$

Since $\displaystyle{\sqrt{-g}=\mathcal O(r)}$, the terms in $\displaystyle{\sqrt{-g}(\mathcal V_g+\mathcal V_\phi-\tilde R/(2\kappa^2))}$ have orders $\displaystyle{\mathcal O(r^{-3})}$, $\displaystyle{\mathcal O(r^{-3+2\Delta})}$, $\displaystyle{\mathcal O(r^{-1-2\Delta})}$ and $\displaystyle{\mathcal O(r^{1-2(N+1)\Delta})}$, respectively. Integrating between $\displaystyle{r_0}$ and $\displaystyle{R}$, we obtain

$$\begin{align}
S_{R,1} & =S_{r_0,1}-\left.\dfrac{1}{\kappa^2}\int_{\Gamma_r}\mathrm d^2x\sqrt{-\gamma}\big(K^{\Gamma}-1-U_N(\kappa\phi)\big)\right|_{r=r_0}^{r=R} \\
 & \quad+\dfrac{1}{\kappa^2}\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}\int_{r_0}^{R}\mathrm dr\left(g^{(0)ab}D^{(0)}_a g_{rb}+\dfrac{R^{(0)}}{2r}\right) \\
 & \quad+\int_{\Gamma}\mathrm d^2x\int_{r_0}^{R}\mathrm dr\left(\mathcal O(r^{-3})+\mathcal O(r^{-3+2\Delta})+\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{1-2(N+1)\Delta})\right).
\end{align}$$

Where $\displaystyle{[x^{2k}]}$ denotes the coefficient of $\displaystyle{x^{2k}}$ and the radial endpoint is given by

$$\begin{align}
\dfrac{\sqrt{-\gamma}}{\sqrt{-g^{(0)}}}\big(K^{\Gamma}-1-U_N(\kappa\phi)\big) & =r^2+\sum_{k=1}^N\left([x^{2k}]\left(1+\sum_{j=1}^N A_j x^{2j}\right)^{-1/2}\right)\kappa^{2k}\psi^{2k}r^{2-2k\Delta} \\
 & \quad-r^4\left(g_{rr}-\dfrac{1}{r^2}-\sum_{k=1}^N A_k\kappa^{2k}\psi^{2k}r^{-2-2k\Delta}\right)-\Delta\kappa^2\psi\chi \\
 & \quad-\dfrac{1}{2}g^{(0)ab}(g_{ab}-r^2g^{(0)}_{ab})+\dfrac{r}{2}g^{(0)ab}\partial_r(g_{ab}-r^2g^{(0)}_{ab}) \\
 & \quad-rg^{(0)ab}D^{(0)}_a g_{rb}+r^2g^{(0)ab}g_{ra}g_{rb}+o(r^0).
\end{align}$$

On $\displaystyle{\Gamma_R}$, we have

$$\begin{align}
S_{R,2} & =\dfrac{1}{\kappa^2}\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}\left[r^2+\sum_{k=1}^N\left([x^{2k}]\left(1+\sum_{j=1}^N A_j x^{2j}\right)^{-1/2}\right)\kappa^{2k}\psi^{2k}r^{2-2k\Delta}\right.\\
 & \qquad-r^4\left(g_{rr}-\dfrac{1}{r^2}-\sum_{k=1}^N A_k\kappa^{2k}\psi^{2k}r^{-2-2k\Delta}\right)-\Delta\kappa^2\psi\chi \\
 & \qquad-\dfrac{1}{2}g^{(0)ab}(g_{ab}-r^2g^{(0)}_{ab})+\dfrac{r}{2}g^{(0)ab}\partial_r(g_{ab}-r^2g^{(0)}_{ab}) \\
 & \qquad\left.{}-rg^{(0)ab}D^{(0)}_a g_{rb}+r^2g^{(0)ab}g_{ra}g_{rb}\right]_{r=R} -\dfrac{\log R}{2\kappa^2}\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}R^{(0)}+o(R^0).
\end{align}$$

On $\displaystyle{\Sigma_{f,R}-\Sigma_{i,R}}$, expanding $\displaystyle{K^\Sigma=\nabla_\mu\tau^\mu}$ gives

$$\begin{align}
S_{R,3} & =S_{r_0,3}+\dfrac{1}{\kappa^2}\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt{h^{(0)}}\int_{r_0}^{R}\mathrm dr\left[u^{(0)a}(2g_{ra}+r\partial_r g_{ra})-\dfrac{1}{r}D^{(0)}_a u^{(0)a}\right] \\
 & \quad+\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\int_{r_0}^{R}\mathrm dr\,\mathcal O(r^{-1-2\Delta}).
\end{align}$$

By Gauss-Bonnet, $\displaystyle{\int_{\Gamma_R}\mathrm d^2x\sqrt{-\gamma}\tilde R=2\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt h K^H}$. Thus

$$\begin{align}
S_{R,4} & =\dfrac{\log R}{2\kappa^2}\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}R^{(0)}+\mathcal O(R^{-2}\log R).
\end{align}$$

At the joint, $\displaystyle{\eta=\mathrm{arsinh}(\tau\cdot n)=-u^{(0)a}g_{ra}+\mathcal O(r^{-1-2\Delta})}$, so

$$\begin{align}
S_{R,5} & =-\left.\dfrac{1}{\kappa^2}\int_{\partial\Sigma_{f,R}-\partial\Sigma_{i,R}}\mathrm dx\sqrt{h^{(0)}}\,r u^{(0)a}g_{ra}\right|_{r=R}+\mathcal O(R^{-2\Delta}).
\end{align}$$

To combine the radial integrals in $\displaystyle{S_{R,1}}$ and $\displaystyle{S_{R,3}}$, we use

$$\begin{align}
\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}R^{(0)} & =2\int_{\partial\Sigma_f-\partial\Sigma_i}\mathrm dx\sqrt{h^{(0)}}D^{(0)}_a u^{(0)a},\\
\int_{\Gamma}\mathrm d^2x\sqrt{-g^{(0)}}g^{(0)ab}D^{(0)}_a g_{rb} & =-\int_{\partial\Sigma_f-\partial\Sigma_i}\mathrm dx\sqrt{h^{(0)}}u^{(0)a}g_{ra}.
\end{align}$$

The $\displaystyle{R^{(0)}/r}$ terms cancel. The remaining cut integrand is $\displaystyle{\partial_r(ru^{(0)a}g_{ra})}$, whose upper endpoint cancels $\displaystyle{S_{R,5}}$. Then

$$\begin{align}
S_{\mathrm{ren}} & =\lim_{R\to\infty}\left(S_{R,1}+S_{R,2}+S_{R,3}+S_{R,4}+S_{R,5}\right) \\
 & =(\text{terms at }r_0)+\int_{\Gamma}\mathrm d^2x\int_{r_0}^{\infty}\mathrm dr\left(\mathcal O(r^{-3})+\mathcal O(r^{-3+2\Delta})+\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{1-2(N+1)\Delta})\right) \\
 & \quad+\int_{\partial\Sigma_f-\partial\Sigma_i}\mathrm dx\int_{r_0}^{\infty}\mathrm dr\,\mathcal O(r^{-1-2\Delta}) \\
 & =\text{finite},
\end{align}$$

since $\displaystyle{0<\Delta<1/2}$ and $\displaystyle{(N+1)\Delta>1}$.

### Variation of the Action

We take $\displaystyle{\delta g^{(0)}_{ab}=0}$ and

$$\begin{align}
\delta g_{rr} &=\sum_{k=1}^N 2kA_k\kappa^{2k}\psi^{2k-1}\delta\psi\,r^{-2-2k\Delta}+\mathcal O(r^{-4}),\\
\delta g_{ra} &=\mathcal O(r^{-1}), & \delta g_{ab}&=\mathcal O(1),\\
\delta\phi &=\sum_{k=0}^{N-1}(2k+1)c_k\kappa^{2k}\psi^{2k}\delta\psi\,r^{-(2k+1)\Delta}+r^{-(2-\Delta)}\delta\chi+o(r^{-(2-\Delta)}).
\end{align}$$

In the bulk, the radial coefficient equations cancel the powers $\displaystyle{r^{-2k\Delta}}$ for $\displaystyle{k\leqslant N}$ in the normal-normal and tangential Einstein equations. Their unit-frame components are $\displaystyle{\mathcal O(r^{-2})}$. In the mixed equation both $\displaystyle{D_a U_N(\kappa\phi)}$ and $\displaystyle{\kappa^2(n^\mu\nabla_\mu\phi)D_a\phi}$ are $\displaystyle{\mathcal O(r^{-1-2\Delta})}$ in a unit tangential direction. Contracting with the normal-normal, mixed and tangential variations of orders $\displaystyle{\mathcal O(r^{-2\Delta}),\mathcal O(r^{-1}),\mathcal O(r^{-2})}$ gives

$$\begin{align}
\sqrt{-g}E_g^{\mu\nu}\delta g_{\mu\nu} &=\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3}), & \lim_{R\to\infty}\int_{M_R}\mathrm d^3x\sqrt{-g}E_g^{\mu\nu}\delta g_{\mu\nu}&=\text{finite}.
\end{align}$$

In the scalar equation the slow powers through $\displaystyle{r^{-(2N-1)\Delta}}$ cancel. Integrating the leading radial operator $\displaystyle{(r\partial_r)^2+2r\partial_r-\Delta(\Delta-2)}$ on the remaining terms gives

$$\begin{align}
\int_{M_R}\mathrm d^3x\sqrt{-g}E_\phi\delta\phi &=\int_{M_{r_0}}\mathrm d^3x\sqrt{-g}E_\phi\delta\phi \\
 &\quad+\left.\int_\Gamma\mathrm d^2x\sqrt{-g^{(0)}}\,\delta\psi\left(r^{3-\Delta}\partial_r+\Delta r^{2-\Delta}\right) \left(\phi-\sum_{k=0}^{N-1}c_k\kappa^{2k}\psi^{2k+1}r^{-(2k+1)\Delta}\right)\right|_{r_0}^{R}\\
 &\quad+\int_\Gamma\mathrm d^2x\int_{r_0}^{R}\mathrm dr\left[\mathcal O(r^{1-2(N+1)\Delta})+\mathcal O(r^{-1-2\Delta})\right].
\end{align}$$

At the upper endpoint we have

$$\begin{align}
\lim_{R\to\infty}\left.\left(r^{3-\Delta}\partial_r+\Delta r^{2-\Delta}\right)\left(\phi-\sum_{k=0}^{N-1}c_k\kappa^{2k}\psi^{2k+1}r^{-(2k+1)\Delta}\right)\right|_{r=R}&=-(2-2\Delta)\chi .
\end{align}$$

On $\displaystyle{\Gamma_R}$, we have

$$\begin{align}
\sqrt{-\gamma}F_g^{ab}\delta\gamma_{ab} &=\dfrac12\sqrt{-\gamma}\,\gamma^{ac}\gamma^{bd}\mathcal T_{cd}\delta\gamma_{ab}=\mathcal O(R^{-2}),\\
\sqrt{-\gamma}F_\phi\delta\phi &=(2-2\Delta)\sqrt{-g^{(0)}}\,\chi\,\delta\psi+o(1).
\end{align}$$

Thus the scalar boundary term cancels the upper endpoint and the bulk and timelike-boundary variation is finite.

On $\displaystyle{\Sigma_R}$, take unit directions normal and tangent to $\displaystyle{\partial\Sigma_r}$ in the slice, in this order. The components entering the gravitational potential have orders

$$\begin{align}
K^\Sigma_{ij}&=\begin{pmatrix}\mathcal O(r^{-1})&\mathcal O(r^{-2})\\
\mathcal O(r^{-2})&\mathcal O(r^{-1})\end{pmatrix}, &
\delta\sigma_{ij}&=\begin{pmatrix}\mathcal O(r^{-2\Delta})&\mathcal O(r^{-1})\\
\mathcal O(r^{-1})&\mathcal O(r^{-2})\end{pmatrix}.
\end{align}$$

Since $\displaystyle{\sqrt\sigma=\mathcal O(1)}$ and $\displaystyle{\tau^\mu\nabla_\mu\phi=\mathcal O(r^{-1-\Delta})}$, we have

$$\begin{align}
\sqrt\sigma(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\delta\sigma_{ij} &=\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3}),\\
\sqrt\sigma\,\tau^\mu\nabla_\mu\phi\,\delta\phi &=\mathcal O(r^{-1-2\Delta}), & \eta\,\delta\sqrt h&=\mathcal O(R^{-2}).
\end{align}$$

Where $\displaystyle{\eta=\mathcal O(R^{-1})}$ and $\displaystyle{\delta\sqrt h=\mathcal O(R^{-1})}$. Then

$$\begin{align}
\theta|_{\Sigma_R} &=\theta|_{\Sigma_{r_0}}+\int_{\partial\Sigma}\mathrm dx\int_{r_0}^R\mathrm dr\left[\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3})\right]+\left.\dfrac1{\kappa^2}\int_{\partial\Sigma_r}\mathrm dx\,\eta\,\delta\sqrt h\right|_{r_0}^R,\\
\lim_{R\to\infty}\theta|_{\Sigma_R}&=\text{finite}.
\end{align}$$

Taking a second variation and antisymmetrizing gives

$$\begin{align}
\omega|_{\Sigma_R}=\delta\theta|_{\Sigma_R} &=\dfrac1{2\kappa^2}\int_{\Sigma_R}\mathrm d^2x\,\delta\!\left[\sqrt\sigma(K^{\Sigma ij}-K^\Sigma\sigma^{ij})\right]\wedge\delta\sigma_{ij} +\int_{\Sigma_R}\mathrm d^2x\,\delta(\sqrt\sigma\,\tau^\mu\nabla_\mu\phi)\wedge\delta\phi\\
 &\quad+\dfrac1{\kappa^2}\int_{\partial\Sigma_R}\mathrm dx\,\delta\eta\wedge\delta\sqrt h .
\end{align}$$

The same estimates hold for the two antisymmetrized variations, with $\displaystyle{\delta\eta\wedge\delta\sqrt h=\mathcal O(R^{-2})}$ at the joint. Thus

$$\begin{align}
\omega|_{\Sigma_R}&=(\text{terms at }r_0)+\int_{\partial\Sigma}\mathrm dx\int_{r_0}^R\mathrm dr\left[\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{-3})\right]+\mathcal O(R^{-2}),\\
\lim_{R\to\infty}\omega|_{\Sigma_R}&=\text{finite}, & \lim_{R\to\infty}\Omega|_{\Sigma_R}&=\text{finite}.
\end{align}$$

### Noether Charges

Consider

$$\begin{align}
\kappa^2\big(\alpha_\xi|_{\Sigma_R}-\alpha_\xi|_{\Sigma_{r_0}}\big) &=\int_{\partial\Sigma}\mathrm d\varphi\int_{r_0}^R\mathrm dr\left[-\kappa^2\sqrt\sigma\,\tau_\mu\xi^\mu\mathcal L-\delta_\xi(\sqrt\sigma K^\Sigma)\right]\\
 &\quad+\left.\int_{\partial\Sigma_r}\mathrm d\varphi\left[-\sqrt h\,\tau^{(1)}_a\xi_\parallel^a(K^\Gamma-1-U_N(\kappa\phi))+\sqrt h\,\tau^{(1)a}D_a(n_\mu\xi^\mu)+\delta_\xi(\sqrt h\,\eta)\right]\right|_{r_0}^R .
\end{align}$$

Since $\displaystyle{-\sqrt\sigma\,\tau_\mu\xi^\mu=\sqrt{-g}\,\xi^t}$ and $\displaystyle{\sqrt h\,\tau^{(1)}_a\xi^a=-\sqrt{-\gamma}\,\xi^t}$ on a cut at fixed $\displaystyle{t}$, the radial derivative in $\displaystyle{S_{R,1}}$ gives

$$\begin{align}
-\kappa^2\sqrt\sigma\,\tau_\mu\xi^\mu\mathcal L &=\partial_r\!\left[\sqrt h\,\tau^{(1)}_a\xi^a(K^\Gamma-1-U_N(\kappa\phi))\right]-\sqrt{h^{(0)}}\,r^2u^{(0)}_a\partial_r\xi^a\\
 &\quad-\sqrt{h^{(0)}}\,u^{(0)}_a\xi^{(0)a}\left(g^{(0)bc}D^{(0)}_b g_{rc}+\dfrac{R^{(0)}}{2r}\right)\\
 &\quad+\mathcal O(r^{-3})+\mathcal O(r^{-3+2\Delta})+\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{1-2(N+1)\Delta}).
\end{align}$$

Here the counterterm enters the radial primitive as $\displaystyle{-\sqrt h\,\tau^{(1)}_a\xi^a\sum_{k=1}^N a_k(\kappa\phi)^{2k}}$. On $\displaystyle{\partial\Sigma_r}$, $\displaystyle{\xi_\parallel^a=\xi^a+\gamma^{ab}g_{rb}\xi^r}$, so

$$\begin{align}
-\sqrt h\,\tau^{(1)}_a\xi_\parallel^a(K^\Gamma-1-U_N(\kappa\phi)) &=-\sqrt h\,\tau^{(1)}_a\xi^a(K^\Gamma-1-U_N(\kappa\phi)) +\sqrt{h^{(0)}}\,r\sigma_\xi u^{(0)a}g_{ra}+o(1),\\
\sqrt h\,\tau^{(1)a}D_a(n_\mu\xi^\mu)&=-\sqrt{h^{(0)}}\,u^{(0)a}D^{(0)}_a\sigma_\xi+o(1).
\end{align}$$

The first term cancels the radial endpoint, including all powers $\displaystyle{r^{2-2k\Delta}}$ with $\displaystyle{k\leqslant N}$. Varying the time-slice and joint terms gives

$$\begin{align}
-\delta_\xi(\sqrt\sigma K^\Sigma)&=\sqrt{h^{(0)}}\,u^{(0)a}\big[\partial_r(r\delta_\xi g_{ra})+\delta_\xi g_{ra}\big]+\mathcal O(r^{-1-2\Delta}),\\
\delta_\xi(\sqrt h\,\eta)&=-\sqrt{h^{(0)}}\,r u^{(0)a}\delta_\xi g_{ra}+\mathcal O(r^{-2\Delta}),\\
\delta_\xi g_{ra}&=\xi^{(0)b}D^{(0)}_b g_{ra}+g_{rb}D^{(0)}_a\xi^{(0)b}-\sigma_\xi\partial_r(rg_{ra}) -\dfrac1r D^{(0)}_a\sigma_\xi+r^2g^{(0)}_{ab}\partial_r\xi^b+\mathcal O(r^{-1-2\Delta}).
\end{align}$$

The joint cancels the endpoint in $\displaystyle{r\delta_\xi g_{ra}}$. In the remaining $\displaystyle{u^{(0)a}\delta_\xi g_{ra}}$, the last displayed derivative of $\displaystyle{\xi^b}$ cancels the term in $\displaystyle{r^2u^{(0)}_b\partial_r\xi^b}$ in the bulk. The integral of $\displaystyle{-\sigma_\xi u^{(0)a}\partial_r(rg_{ra})}$ cancels the endpoint from $\displaystyle{\xi_\parallel^a-\xi^a}$.

On the closed cut the conformal Killing equation gives

$$\begin{align}
\int_{\partial\Sigma}\mathrm d\varphi\sqrt{h^{(0)}}\,u^{(0)a} \left(\xi^{(0)b}D^{(0)}_b g_{ra}+g_{rb}D^{(0)}_a\xi^{(0)b}-\xi^{(0)}_a D^{(0)b}g_{rb}\right)&=0,\\
D^{(0)}_a\sigma_\xi+\dfrac{R^{(0)}}2\xi^{(0)}_a&=D^{(0)b}D^{(0)}_{[a}\xi^{(0)}_{b]} .
\end{align}$$

In the first line the integrand is the normal flux of $\displaystyle{D^{(0)b}(\xi^{(0)}_b g_{ra}-\xi^{(0)}_a g_{rb})}$. The second line is also a divergence of an antisymmetric tensor, so its normal flux integrates to zero. Thus neither the remaining $\displaystyle{g_{ra}}$ terms nor the curvature term gives a logarithm. Combining the terms, we obtain

$$\begin{align}
\alpha_\xi|_{\Sigma_R}&=(\text{terms at }r_0)-\dfrac1{\kappa^2}\int_{\partial\Sigma}\mathrm d\varphi\sqrt{h^{(0)}}\,u^{(0)a}D^{(0)}_a\sigma_\xi+o(1)\\
 &\quad+\int_{\partial\Sigma}\mathrm d\varphi\int_{r_0}^R\mathrm dr\left[\mathcal O(r^{-3})+\mathcal O(r^{-3+2\Delta})+\mathcal O(r^{-1-2\Delta})+\mathcal O(r^{1-2(N+1)\Delta})\right],\\
\lim_{R\to\infty}\alpha_\xi|_{\Sigma_R}&=\text{finite}.
\end{align}$$

For the timelike boundary term, $\displaystyle{\sqrt{-\gamma}(\mathcal V_g+\mathcal V_\phi)\to\sqrt{-g^{(0)}}R^{(0)}/(2\kappa^2)}$ and $\displaystyle{n_\mu\xi^\mu\to-\sigma_\xi}$, so $\displaystyle{\beta_\xi|_{\Gamma_R}}$ also has a finite limit. Since $\displaystyle{X_\xi}$ preserves the asymptotic conditions, the estimates for $\displaystyle{\theta|_{\Sigma_R}}$ apply to $\displaystyle{X_\xi\cdot\theta}$. Then

$$\begin{align}
H_\xi|_{\Sigma,\tilde{\mathcal P}}&=\lim_{R\to\infty}(X_\xi\cdot\theta-\alpha_\xi)|_{\Sigma_R,\tilde{\mathcal P}}=\text{finite}.
\end{align}$$

---

# Non-Minimally Coupled Scalar

## Setup

Consider the following regulated action

$$\begin{align}
S_{\varepsilon} & =\dfrac{1}{16\pi G}\int _{M_{\varepsilon}}\mathrm{d}^{3}x\sqrt{ -g }\left(R+2\right)+\dfrac{1}{8\pi G}\int _{\Gamma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left( K^{\Gamma}-1+\dfrac{1}{2}\log \varepsilon \tilde{R} \right) \\
 & -\dfrac{1}{8\pi G}\int _{\Sigma _{f,\varepsilon}-\Sigma _{i,\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,\varepsilon}-\partial \Sigma _{i,\varepsilon}}\mathrm{d}x\sqrt{ h }(\eta-\log \varepsilon K^{H}) \\
 & +\int _{M_{\varepsilon}}\mathrm{d}^{3}x\sqrt{ -g }\left(-\dfrac{1}{2}\nabla _{\mu}\phi \nabla ^{\mu}\phi-\dfrac{1}{2}\Delta(\Delta-2)\phi ^{2}+\lambda(R+6)\phi ^{2}\right) \\
 & +\int _{\Gamma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ -\gamma }\left(-\dfrac{\Delta}{2}\phi ^{2}+2\lambda(K^{\Gamma}-2)\phi ^{2}\right)-2\lambda\int _{\Sigma _{f,\varepsilon}-\Sigma _{i,\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }\phi ^{2}K^{\Sigma}+2\lambda\int _{\partial \Sigma _{f,\varepsilon}-\partial \Sigma _{i,\varepsilon}}\mathrm{d}x\sqrt{ h }\phi ^{2}\eta
\end{align}$$

with $\displaystyle{0<\Delta<1,\lambda=-\dfrac{\Delta}{4(2\Delta+1)}}$. Here $\displaystyle{M_{\varepsilon}}$ is the bulk region, whose boundary $\displaystyle{\partial M_{\varepsilon}}$ consists of three pieces: the timelike boundary $\displaystyle{\Gamma _{\varepsilon}}$, the final spacelike surface $\displaystyle{\Sigma _{f,\varepsilon}}$ and the initial spacelike surface $\displaystyle{\Sigma _{i,\varepsilon}}$. The outward-pointing unit normal to $\displaystyle{\Gamma _{\varepsilon}}$ is denoted by $\displaystyle{n}$, and its induced metric on $\displaystyle{\Gamma _{\varepsilon}}$ is $\displaystyle{\gamma _{\mu \nu}=g_{\mu \nu}-n_{\mu}n_{\nu}}$. Similarly for $\displaystyle{\Sigma _{\varepsilon}}$, the future-pointing unit normal is denoted by $\displaystyle{\tau}$, with induced metric $\displaystyle{\sigma _{\mu \nu}=g_{\mu \nu}+\tau _{\mu}\tau _{\nu}}$.

The intersection $\displaystyle{\partial \Sigma _{\varepsilon}=\Gamma _{\varepsilon}\cap \Sigma _{\varepsilon}}$ has the angle $\displaystyle{\eta=\mathrm{arsinh}(\tau \cdot n)}$. Viewed as a curve inside $\displaystyle{\Gamma _{\varepsilon}}$, it has a future-pointing unit normal $\displaystyle{\tau ^{(1)}}$ and induced metric $\displaystyle{h_{\mu \nu}=\gamma _{\mu \nu}+\tau ^{(1)}_{\mu}\tau ^{(1)}_{\nu}}$. Viewed instead as a curve inside $\displaystyle{\Sigma _{\varepsilon}}$, it has an outward-pointing unit normal $\displaystyle{n^{(1)}}$. These normals are related by

$$\begin{align}
\tau ^{(1)} & =\dfrac{\tau-\sinh \eta n}{\cosh \eta}, & n^{(1)} & =\dfrac{n+\sinh \eta \tau}{\cosh \eta}
\end{align}$$

the induced metrics obtained from the two descriptions agree:

$$\begin{align}
h & =\gamma+\tau ^{(1)}\tau ^{(1)}=\sigma-n^{(1)}n^{(1)}
\end{align}$$

taking the global coordinates $\displaystyle{(t,r,\varphi)}$, the asymptotic boundary conditions are chosen to be

$$\begin{align}
g_{rr} & =\dfrac{1}{r^{2}}+\mathcal{O}(r^{-4}), & g_{ra} & =\mathcal{O}(r^{-1}), & g_{ab} & =r^{2}g^{(0)}_{ab}+\mathcal{O}(r^{0}), & a\in(t,\varphi) \\
\phi & =r^{\Delta}\psi(t,\varphi)+o(r^{-1})
\end{align}$$

here the $\displaystyle{\mathcal{O}}$ and $\displaystyle{o}$ symbols mean that if functions $\displaystyle{f(r)=\mathcal{O}(r^{p})}$ and $\displaystyle{g(r)=o(r^{q})}$, we have

$$\begin{align}
\lim_{ r \to \infty }r^{-p}f(r) & <\infty, \\
\lim_{ r \to \infty }r^{-q}g(r) & =0
\end{align}$$

and their derivatives satisfy

$$\begin{align}
\partial _{r}^{m}f(r) & =\begin{cases}
\mathcal{O}(r^{p-m}), & p\leqslant m \\
o(r^{p-m}), & p\geqslant m
\end{cases} \\
\partial _{r}^{m}g(r) & =o(r^{q-m})
\end{align}$$

allowed variations satisfy

$$\begin{align}
\delta g_{rr} & =\mathcal{O}(r^{-4}), & \delta g_{ra} & =\mathcal{O}(r^{-1}), & \delta g_{ab} & =\mathcal{O}(r^{0}), & \delta g^{(0)}_{ab} & =0 \\
\delta \phi & =r^{-\Delta}\delta \psi+o(r^{-1})
\end{align}$$

with the asymptotic boundary conditions specified above, the off-shell action is finite and the variational principle is well defined.

## CPS Analysis

Take a variation of the action, we obtain

$$\begin{align}
\delta S_{\varepsilon} & =\int _{M_{\varepsilon}}\mathrm{d}^{3}x\sqrt{ -g }\left(E_{g}^{\mu \nu}\delta g_{\mu \nu}+E_{\phi}\delta \phi\right)+\int _{\Gamma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ -\gamma }(F_{g}^{ab}\delta \gamma _{ab}+F_{\phi}\delta \phi)+\theta|_{\Sigma _{f,\varepsilon}}-\theta|_{\Sigma _{i,\varepsilon}}
\end{align}$$

where

$$\begin{align}
E_{g}^{\mu \nu} & =-\dfrac{1}{16\pi G}\left( G^{\mu \nu}-g^{\mu \nu}-8\pi GT^{\mu \nu} \right), \\
T_{\mu \nu} & =\nabla _{\mu}\phi \nabla _{\nu}\phi-\dfrac{1}{2}g_{\mu \nu}(\nabla _{\rho}\phi \nabla ^{\rho}\phi+\Delta(\Delta-2)\phi ^{2})+2\lambda(\nabla _{\mu}\nabla _{\nu}(\phi ^{2})-g_{\mu \nu}\nabla _{\rho}\nabla ^{\rho}(\phi ^{2})-G_{\mu \nu}\phi ^{2}+3g_{\mu \nu}\phi ^{2}) \\
E_{\phi} & =\nabla ^{2}\phi-\Delta(\Delta-2)\phi+2\lambda(R+6)\phi, \\
F^{ab}_{g} & =\dfrac{1}{16\pi G}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab}-\gamma ^{ab})-\dfrac{\Delta}{4}\phi ^{2}\gamma ^{ab}+\lambda(\phi ^{2}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab})+\gamma ^{ab}n^{\mu}\nabla _{\mu}(\phi ^{2})-2\phi ^{2}\gamma ^{ab}), \\
F_{\phi} & =-n^{\mu}\nabla _{\mu}\phi-\Delta \phi+4\lambda(K^{\Gamma}-2)\phi, \\
\theta|_{\Sigma _{\varepsilon}} & =\dfrac{1}{16\pi G}\int _{\Sigma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})\delta \sigma _{ij}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\eta \delta \sqrt{ h } \\
 & +\int _{\Sigma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau ^{\mu}\nabla _{\mu}\phi \delta \phi \\
 & +\lambda \int _{\Sigma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }((\phi ^{2}(K^{\Sigma ij}-K^{\Sigma}\sigma ^{ij})-\sigma ^{ij}\tau ^{\mu}\nabla _{\mu}(\phi ^{2}))\delta \sigma _{ij}-4K^{\Sigma}\phi \delta \phi) \\
 & +2\lambda \int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\eta \delta(\sqrt{ h }\phi ^{2})
\end{align}$$

from the bulk terms, we read off the bulk eoms

$$\begin{align}
G^{\mu \nu}-g^{\mu \nu} & =8\pi T^{\mu \nu} \\
\nabla ^{2}\phi-\Delta(\Delta-2)\phi+2\lambda(R+6)\phi & =0
\end{align}$$

solutions of the scalar equation have the asymptotic form

$$\begin{align}
\phi & =r^{-\Delta}\psi+r^{-(2-\Delta)}\beta+\dots
\end{align}$$

uponing imposing the bulk eoms and taking the asymptotic limit, the boundary variation becines

$$\begin{align}
\delta S|_{\Gamma,\text{bulk eom}} & =(2-2\Delta)\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\beta \delta \psi
\end{align}$$

since $\displaystyle{\psi}$ is allowed to vary freely, the boundary variation vanishes when $\displaystyle{\beta=0}$. The pre-phase space $\displaystyle{\mathcal{\tilde{P}}}$ is defined as the set of smooth field configurations $\displaystyle{(g_{\mu \nu},\phi)}$ satisfying the asymptotic conditions above, the bulk eoms, and the boundary equation $\displaystyle{\beta=0}$. The presymplectic form is obtained by taking another variation of the presymplectic potential $\displaystyle{\theta}$, and restricting to the pre-phase space $\displaystyle{\mathcal{\tilde{P}}}$:

$$\begin{align}
\Omega|_{\Sigma _{\varepsilon}} & =\delta \theta|_{\Sigma _{\varepsilon},\tilde{\mathcal{P}}}
\end{align}$$

## Asymptotic Symmetries

Asymptotic Killing vectors $\displaystyle{\xi}$ generate diffeomorphisms that preserve the asymptotic conditions. Write

$$\begin{align}
\xi ^{r} & =-r\sigma+\mathcal{O}(r^{-1}), & \xi ^{a} & =\xi ^{(0)a}+\mathcal{O}(r^{-2})
\end{align}$$

and package the transformations induced by asymptotic Killing vectors into a vector on the configuration space

$$\begin{align}
X_{\xi} & =\int \mathrm{d}^{3}x\left(\mathcal{L}_{\xi}g_{\mu \nu} \dfrac{\delta}{\delta g_{\mu \nu}}+\mathcal{L}_{\xi}\phi \dfrac{\delta}{\delta \phi}\right).
\end{align}$$

For simplicity, we write $\displaystyle{\delta _{\xi}(\cdot)=X_{\xi}\cdot \delta(\cdot)}$. For fixed $\displaystyle{g^{(0)}_{ab}}$, we require

$$\begin{align}
0=\delta _{\xi} g^{(0)}_{ab} & =\mathcal{L}_{\xi ^{(0)}}g^{(0)}_{ab}-2\sigma g^{(0)}_{ab} \\
\implies D^{(0)}_{a}\xi ^{(0)}_{b}+D^{(0)}_{b}\xi ^{(0)}_{a} & =2\sigma g^{(0)}_{ab},\quad \sigma=\dfrac{1}{2}D^{(0)}_{a}\xi ^{(0)a}
\end{align}$$

which means $\displaystyle{\xi ^{(0)}}$ is the conformal Killing vector for $\displaystyle{g^{(0)}}$. In addition,

$$\begin{align}
\delta _{\xi}\phi\implies & \delta _{\xi}\psi =\xi ^{(0)a}\partial _{a}\psi+\Delta \sigma \psi \\
 & \delta _{\xi}\beta=\xi ^{(0)a}\partial _{a}\beta+(2-\Delta)\sigma \beta \approx 0
\end{align}$$

act with $\displaystyle{X_{\xi}}$ on the action, we obtain

$$\begin{align}
\delta _{\xi}S_{\varepsilon} & =\alpha _{\xi}|_{\Sigma _{f,\varepsilon}}-\alpha _{\xi}|_{\Sigma _{i,\varepsilon}}+\beta _{\xi}|_{\Gamma _{\varepsilon}}
\end{align}$$

where

$$\begin{align}
\alpha _{\xi}|_{\Sigma _{\varepsilon}} & =-\int _{\Sigma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }\tau _{\mu}\xi ^{\mu}\mathcal{L}-\int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\tau ^{(1)}_{a}\mu ^{a} _{\xi}+X_{\xi}\cdot \delta B_{\Sigma,\varepsilon} \\
\beta _{\xi}|_{\Gamma _{\varepsilon}} & =\int _{\Gamma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ -\gamma }n_{\mu}\xi ^{\mu}(\mathcal{V}_{g}+\mathcal{V}_{\phi}) \\
\mathcal{L} & =\dfrac{1}{16\pi G}(R+2)-\dfrac{1}{2}(\nabla _{\mu}\phi \nabla ^{\mu}\phi+\Delta(\Delta-2)\phi ^{2})
\end{align}$$

$\displaystyle{\mathcal{L}}$ is the bulk Lagrangian density and

$$\begin{align}
\mu ^{a} _{\xi} & =\dfrac{1}{8\pi G}((K^{\Gamma}-1)\xi _{\parallel}^{a}-D^{a}(n_{\mu}\xi ^{\mu}))-\dfrac{\Delta}{2}\phi ^{2}\xi _{\parallel}^{a}+2\lambda((K^{\Gamma}-2)\phi ^{2}\xi _{\parallel}^{a}-\phi ^{2}D^{a}(n_{\mu}\xi ^{\mu})+n_{\mu}\xi ^{\mu}D^{a}(\phi ^{2})) \\
B_{\Sigma,\varepsilon} & =-\int _{\Sigma _{\varepsilon}}\mathrm{d}^{2}x\sqrt{ \sigma }\left(\dfrac{1}{8\pi G}+2\lambda \phi ^{2}\right)K^{\Sigma}+\int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\left( \dfrac{1}{8\pi G}+2\lambda \phi ^{2} \right)\eta \\
\mathcal{V}_{g} & =\dfrac{1}{16\pi G}(\tilde{R}^{\Gamma}+(K^{\Gamma}-2)^{2}-(K^{\Gamma}_{ab}-\gamma _{ab})(K^{\Gamma ab}-\gamma ^{ab})) \\
\mathcal{V}_{\phi} & =-\dfrac{1}{2}(n^{\mu}\nabla _{\mu}\phi+\Delta \phi)^{2}-\dfrac{1}{2}D_{a}\phi D^{a}\phi-\dfrac{\Delta}{2}(K^{\Gamma}-2)\phi ^{2} \\
 & +\lambda((K^{\Gamma})^{2}-K^{\Gamma}_{ab}K^{\Gamma ab}+\tilde{R}^{\Gamma}+6-4K^{\Gamma})\phi ^{2}+2\lambda(K^{\Gamma}-2)n^{\mu}\nabla _{\mu}(\phi ^{2})-2\lambda D_{a}D^{a}(\phi ^{2})
\end{align}$$

when the regulator is removed, the boundary term $\displaystyle{\beta _{\xi}|_{\Gamma}}$ is then indepent from configurations

$$\begin{align}
\lim_{ \varepsilon \to 0 } \beta _{\xi}|_{\Gamma _{\varepsilon}} & =-\dfrac{1}{16\pi G}\int _{\Gamma}\mathrm{d}^{2}x\sqrt{ -g^{(0)} }\sigma R^{(0)}
\end{align}$$

and therefore $\displaystyle{X_{\xi}}$ is indeed a symmetry of the action. The corresponding Noether charge is then defined as

$$\begin{align}
H_{\xi}|_{\Sigma _{\varepsilon},\tilde{\mathcal{P}}} & =(X_{\xi}\cdot \theta-\alpha _{\xi})|_{\Sigma _{\varepsilon},\tilde{\mathcal{P}}} \\
 & =\int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\tau _{a}^{(1)}\xi _{\parallel b}\left(\dfrac{1}{8\pi G}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab}-\gamma ^{ab})-\dfrac{\Delta}{2}\phi ^{2}\gamma ^{ab}\right. \\
 & \left.\left.+2\lambda(\phi ^{2}(K^{\Gamma}\gamma ^{ab}-K^{\Gamma ab})+(n^{\mu}\nabla _{\mu}(\phi ^{2})-2\phi ^{2})\gamma ^{ab})\right)\right|_{\tilde{\mathcal{P}}} \\
\implies H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} & =\lim_{ \varepsilon \to 0 } H_{\xi}|_{\Sigma _{\varepsilon},\tilde{\mathcal{P}}} \\
 & =\lim_{ \varepsilon \to 0 } \int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\xi _{\parallel}^{b}\mathcal{T}_{ab} \\
\mathcal{T}_{ab} & =\dfrac{1}{8\pi G}\left(K^{\Gamma}\gamma_{ab}-K^{\Gamma}_{ab}-\gamma_{ab}\right)
\end{align}$$

the Poisson bracket between two Noether charges corresponding to asymptotic Killing vectors $\displaystyle{\xi}$ and $\displaystyle{\zeta}$ is defined as

$$\begin{align}
\left\{H_{\xi},H_{\zeta}\right\}|_{\Sigma,\tilde{\mathcal{P}}} & =X_{\zeta}\cdot \delta H_{\xi}|_{\Sigma,\tilde{\mathcal{P}}} \\
 & =H_{[\xi,\zeta]}+K(\xi,\zeta) \\
K(\xi,\zeta) & =\dfrac{1}{32\pi G}\lim_{ \varepsilon \to 0 } \int _{\partial \Sigma _{\varepsilon}}\mathrm{d}x\sqrt{ h }\tau ^{(1)a}\left(D^{(0)}_{b}\xi ^{(0)b}(D^{(0)}_{a}D^{(0)}_{c}\zeta ^{(0)c}+R^{(0)}\zeta ^{(0)}_{a})\right. \\
 & \qquad\qquad\qquad\qquad\qquad\qquad \left.-D^{(0)}_{b}\zeta ^{(0)b}(D^{(0)}_{a}D^{(0)}_{c}\xi ^{(0)c}+R^{(0)}\xi ^{(0)}_{a})\right)
\end{align}$$

## Finiteness

In this subsection we will explicitly check that every quantities appearing in the CPS formalism is well-defined and finite when the regulator is removed.

---

# Fractional Scalar

Consider the following regulated action

$$\begin{align}
S_{R} & =\dfrac{1}{16\pi G}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(R+2)+\dfrac{1}{8\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }(K^{\Gamma}-1) \\
 & -\dfrac{1}{8\pi G}\int _{\Sigma _{f,R}-\Sigma _{i,R}}\mathrm{d}^{2}x\sqrt{ \sigma }K^{\Sigma}+\dfrac{1}{8\pi G}\int _{\partial \Sigma _{f,R}-\partial \Sigma _{i,R}}\mathrm{d}x\sqrt{ h }\eta \\
 & -\dfrac{1}{2}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }\phi(-\nabla ^{2}+m^{2})^{\alpha}\phi+(\dots)
\end{align}$$
