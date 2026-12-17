Take the Einstein action with the $\sqrt{-\gamma}(K-1)/(8\pi G)$ boundary term, as written below. Its bulk terms of degrees one and two in $h$ are

$$\begin{align}
S & =\int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }\mathcal{L} \\
\mathcal{L} & =\frac{1}{16\pi G}\left(\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)2}h+\frac{1}{2}h^{2}-h_{\mu \nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h-\frac{1}{4}\nabla ^{(0)}_{\mu}h\nabla ^{(0)\mu}h\right. \\
 & -\nabla ^{(0)}_{\mu}h^{\mu \nu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\nabla ^{(0)}_{\mu}h\nabla ^{(0)}_{\nu}h^{\mu \nu}-h^{\mu \nu}\nabla ^{(0)}_{\nu}\nabla ^{(0)\rho}h_{\mu \rho}-h^{\mu \nu}\nabla ^{(0)\rho}\nabla ^{(0)}_{\nu}h_{\mu \rho} \\
 & \left.+\frac{1}{2}h\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)2}h_{\mu \nu}-\frac{1}{2}h\nabla ^{(0)2}h-\frac{1}{2}\nabla ^{(0)}_{\mu}h_{\nu \rho}\nabla ^{(0)\rho}h^{\mu \nu}+\frac{3}{4}\nabla ^{(0)}_{\rho}h_{\mu \nu}\nabla ^{(0)\rho}h^{\mu \nu}\right)
\end{align}$$

take a variation of the action, we have

$$\begin{align}
\delta S & =\int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }E_{\mu \nu}\delta h^{\mu \nu}+\theta|_{\Sigma _{f}}-\theta|_{\Sigma _{i}} \\
E_{\mu \nu} & =\frac{1}{16\pi G}\left( g^{(0)}_{\mu \nu}h-2h_{\mu \nu}+\frac{1}{2}\nabla ^{2}h_{\mu \nu}-\frac{1}{2}\nabla _{\rho}\nabla _{\mu}h_{\nu}^{~\rho}-\frac{1}{2}\nabla _{\rho}\nabla _{\nu}h_{\mu}^{~\rho}\right. \\
 & \left.+\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}-\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)2}h+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h \right) \\
\theta & =\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}\theta ^{\mu} \\
\theta ^{\mu} & =-\frac{1}{16\pi G}\left(\nabla ^{(0)} _{\nu}\delta h^{\mu \nu}-\nabla ^{(0)\mu}\delta h+h^{\mu \nu}\nabla ^{(0)} _{\nu}\delta h-\frac{1}{2}h\nabla ^{(0)\mu}\delta h\right. \\
 & +h^{\nu \rho}\nabla ^{(0)\mu}\delta h_{\nu \rho}-h^{\nu \rho}\nabla ^{(0)}_{\rho}\delta h^{\mu}_{~\nu}-h^{\mu \nu}\nabla ^{(0)}_{\rho}\delta h_{\nu}^{~\rho}+\frac{1}{2}h\nabla ^{(0)}_{\nu}\delta h^{\mu \nu} \\
 & \left.+\frac{1}{2}\nabla ^{(0)\mu}h_{\nu \rho}\delta h^{\nu \rho}+\frac{1}{2}\nabla ^{(0)}_{\nu}h\delta h^{\mu \nu}-\nabla ^{(0)} _{\rho}h^{\nu \rho}\delta h^{\mu}_{~\nu}\right)
\end{align}$$

For the full metric the diffeomorphism acts by

$$\begin{align}
X_{\xi} & =\int \mathrm{d}^{3}x\left(\mathcal{L}_{\xi}g^{(0)}_{\mu \nu} +\mathcal{L}_{\xi}h_{\mu \nu}\right) \frac{\delta}{\delta h_{\mu \nu}}
\end{align}$$

For a fixed Brown--Henneaux vector $\xi$, let $f=n_\mu\xi^\mu$ and $\xi_\parallel=\xi-fn$. With $\varepsilon_\Gamma=\iota_n\varepsilon$ the boundary variation and the off-shell symmetry identity give

$$\begin{align}
\theta_R&=\int_{\Sigma_R}\Theta_{\mathrm{EH}}-\int_{\partial\Sigma_R}C_\Gamma, & C_\Gamma&=-\frac{1}{16\pi G}\iota_W\varepsilon_\Gamma, & W^\mu&=\gamma^{\mu\nu}n^\rho\delta g_{\nu\rho},\\
X_\xi\cdot\delta S_R&=\left.\alpha_{\xi,R}\right|_{\Sigma_i}^{\Sigma_f}+\frac{1}{16\pi G}\int_{\Gamma_R} f\left[\mathcal R[\gamma]+2\det(K^a{}_b-\delta^a_b)\right]\varepsilon_\Gamma,\\
\alpha_{\xi,R}&=\int_{\Sigma_R}\iota_\xi\mathbf L-\int_{\partial\Sigma_R}\mu_\xi, & \mu_\xi&=\frac{1}{8\pi G}\iota_{(K-1)\xi_\parallel-D f}\varepsilon_\Gamma.
\end{align}$$

Here $\mathbf L=(R[g]+2)\varepsilon/(16\pi G)$ and $D f$ is the tangential gradient. For the fixed flat source, $\mathcal R[\gamma]=\mathcal O(R^{-4})$, $K^a{}_b-\delta^a_b=\mathcal O(R^{-2})$ and $f=\mathcal O(1)$. Thus the residual integral is $\mathcal O(R^{-2})$ on a finite time interval. The corner $C_\Gamma$ is also $\mathcal O(R^{-2})$ for allowed variations. The bulk contribution to $\alpha_\xi$ after vacuum subtraction is

$$\begin{align}
\alpha_{\xi,\mathrm{bulk}}&=\int_\Sigma\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau_\mu^{(0)}\alpha_{\xi,\mathrm{bulk}}^\mu,\\
\alpha_{\xi,\mathrm{bulk}}^\mu&=-\xi^\mu\mathcal L\\
&=-\frac{1}{16\pi G}\xi^\mu\left(\nabla^{(0)}_\rho\nabla^{(0)}_\sigma h^{\rho\sigma}-\nabla^{(0)2}h+\mathcal O(h^2)\right).
\end{align}$$

The endpoint terms from the timelike boundary must be combined with this bulk contribution before taking the limit.

The unshifted charge is $\mathcal Q_\xi=\lim_{R\to\infty}(X_\xi\cdot\theta_R-\alpha_{\xi,R})$. Subtracting its value at $g^{(0)}$ gives $H_\xi$, with $\delta H_\xi=\delta\mathcal Q_\xi$. For its Einstein--Hilbert surface contribution, write $q_\xi^{\mu\nu}=(\nabla^\mu\xi^\nu-\nabla^\nu\xi^\mu)/(16\pi G)$. The future-directed normal gives a minus sign when pulling the bulk current back to $\Sigma$. In the background measure the surface contribution is therefore

$$\begin{align}
H_{\xi,\mathrm{EH}}^{\mathrm{surf}}&=-\int_\Sigma\mathrm d^2x\sqrt{\sigma}\,\tau_\mu\nabla_\nu q_\xi^{\nu\mu}\\
&=\int_\Sigma\mathrm d^2x\sqrt{\sigma^{(0)}}\,\tau^{(0)}_\mu\frac{1}{\sqrt{-g^{(0)}}}\partial_\nu(\sqrt{-g}\,q_\xi^{\mu\nu})\\
&=\int_{\partial\Sigma}\mathrm d x\sqrt{h^{(0)}}\,\tau^{(0)}_\mu n^{(0)}_\nu Q_\xi^{\mu\nu}, & Q_\xi^{\mu\nu}&=\frac{\sqrt{-g}}{\sqrt{-g^{(0)}}}q_\xi^{\mu\nu}.
\end{align}$$

Using

$$\begin{align}
\dfrac{\sqrt{ -g }}{\sqrt{ -g^{(0)} }} & =1+\dfrac{1}{2}h+\mathcal{O}(h^{2}) \\
\Gamma ^{\mu}_{~\nu \rho} & =\Gamma ^{(0)}{}^{\mu}_{~\nu \rho}+\dfrac{1}{2}g^{(0)\mu \sigma}(\nabla ^{(0)}_{\nu}h_{\rho \sigma}+\nabla ^{(0)}_{\rho}h_{\nu \sigma}-\nabla ^{(0)}_{\sigma}h_{\nu \rho})+\mathcal{O}(h^{2})
\end{align}$$

we obtain

$$\begin{align}
\dfrac{\sqrt{ -g }}{\sqrt{ -g^{(0)} }}(\nabla ^{\mu}\xi ^{\nu}-\nabla ^{\nu}\xi ^{\mu}) & =\left( 1+\dfrac{1}{2}h+\mathcal{O}(h^{2}) \right)\left(\nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu}+\dots\right) \\
 & =\nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu} \\
 & -h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}+\xi ^{\rho}(\nabla ^{(0)\mu}h^{\nu}_{~\rho}-\nabla ^{(0)\nu}h^{\mu}_{~\rho})+\dfrac{1}{2}h(\nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu})+\mathcal{O}(h^{2}) \\
 & =A_{\xi}^{(0)\mu \nu}+A_{\xi}^{(1)\mu \nu}+\dfrac{1}{2}hA_{\xi}^{(0)\mu \nu}+\mathcal{O}(h^{2}) \\
A_{\xi}^{(0)\mu \nu} & =\nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu} \\
A_{\xi}^{(1)\mu \nu} & =-h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}+\xi ^{\rho}(\nabla ^{(0)\mu}h^{\nu}_{~\rho}-\nabla ^{(0)\nu}h^{\mu}_{~\rho}) \\
Q^{\mu \nu}_{\xi} & =\dfrac{1}{16\pi G}\left( A_{\xi}^{(0)\mu \nu}+A_{\xi}^{(1)\mu \nu}+\dfrac{1}{2}hA_{\xi}^{(0)\mu \nu} \right)+\mathcal{O}(h^{2})
\end{align}$$

Keep $\xi^\mu$ fixed. Since $\sqrt{h^{(0)}}\tau^{(0)}_t n^{(0)}_r=-r$ and $16\pi G\,\theta^\mu=-V^\mu$ at the background, the two terms in the surface variation there are

$$\begin{align}
16\pi G\sqrt{h^{(0)}}\tau^{(0)}_\mu n^{(0)}_\nu k_\xi^{\mu\nu} &=\delta(\sqrt{-g}A_\xi^{rt})+r(\xi^tV^r-\xi^rV^t),\\
A_\xi^{rt}&=\nabla^r\xi^t-\nabla^t\xi^r, & V^\mu&=\nabla^{(0)}_\rho\delta h^{\mu\rho}-\nabla^{(0)\mu}\delta h.
\end{align}$$

This is the circle integrand derived below from the symplectic pairing. Thus in the Brown--Henneaux limit

$$\begin{align}
\delta H_{\xi} & \approx \int _{\partial\Sigma}\mathrm{d}x\sqrt{ h^{(0)} }\tau ^{(0)}_{\mu}n^{(0)}_{\nu}(\delta Q_{\xi}^{\mu \nu}+2\xi ^{[\mu}\theta ^{\nu]}) \\
 & =\int _{\partial \Sigma}\mathrm{d}x\sqrt{ h^{(0)} }\tau ^{(0)}_{\mu}n^{(0)}_{\nu} k _{\xi}^{\mu \nu}
\end{align}$$

where $\displaystyle{\xi ^{[\mu}\theta ^{\nu]}=\frac{1}{2}(\xi ^{\mu}\theta ^{\nu}-\xi ^{\nu}\theta ^{\mu})}$, and

$$\begin{align}
k _{\xi}^{\mu \nu} & =\delta Q_{\xi}^{\mu \nu}+2\xi ^{[\mu}\theta ^{\nu]} \\
 & =\frac{1}{16\pi G}\left[\xi ^{\rho}\left( \nabla ^{(0)\mu}\delta h^{\nu}{}_{\rho}-\nabla ^{(0)\nu}\delta h^{\mu}{}_{\rho} \right)+\frac{1}{2}\delta h\left( \nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu} \right)\right. \\
&\qquad-\delta h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+\delta h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}-\xi ^{\mu}\left( \nabla ^{(0)}_{\rho}\delta h^{\nu \rho}-\nabla ^{(0)\nu}\delta h \right) \\
&\qquad\left.+\xi ^{\nu}\left( \nabla ^{(0)}_{\rho}\delta h^{\mu \rho}-\nabla ^{(0)\mu}\delta h \right)\right]+O(h\delta h)
\end{align}$$

For variations tangent to the transverse traceless slice, impose $\displaystyle{h=0}$ and $\displaystyle{\nabla _{\mu}^{(0)}h^{\mu \nu}=0}$ on both the field and its variation. Then

$$\begin{align}
k _{\xi}^{\mu \nu} & =\frac{1}{16\pi G}\left[\xi ^{\rho}\left( \nabla ^{(0)\mu}\delta h^{\nu}{}_{\rho}-\nabla ^{(0)\nu}\delta h^{\mu}{}_{\rho} \right)-\delta h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+\delta h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}\right]+O(h\delta h)
\end{align}$$

*The charge algebra*

For the vectors defined in [[Articles/Quantization in AdS/linearized gravity/Virasoro algebra|Virasoro algebra]], the pairing at $g^{(0)}$ computed below gives the bracket of the two linear charges. This bracket is constant since the linearized symplectic form is constant. To obtain the Witt term, evaluate the charge on the full Einstein solution space. Assume a smooth center, no inner boundary and a smooth Fefferman--Graham expansion near infinity.

Projecting $n^\rho\nabla_\nu\xi_\rho=\nabla_\nu f-\xi_\rho\nabla_\nu n^\rho$ tangentially gives the two surface currents, the second from $\mu_\xi-X_\xi\cdot C_\Gamma$:

$$\begin{align}
16\pi G\,\mathcal J_{\xi,\mathrm{EH}}^a&=-K^a{}_b\xi_\parallel^b+D^a f-\gamma^{a\nu}n^\rho\nabla_\rho\xi_\nu,\\
16\pi G\,\mathcal J_{\xi,\Gamma}^a&=-K^a{}_b\xi_\parallel^b+2(K-1)\xi_\parallel^a-D^a f+\gamma^{a\nu}n^\rho\nabla_\rho\xi_\nu.
\end{align}$$

The normal derivatives cancel before imposing the Einstein constraint on the remaining bulk term. Thus, with $u$ the future unit normal to the circle in the cutoff surface and $s$ its induced metric determinant,

$$\begin{align}
\mathcal Q_\xi[g]&=\lim_{R\to\infty}(X_\xi\cdot\theta_R-\alpha_{\xi,R})
\approx\frac{1}{8\pi G}\lim_{R\to\infty}\int_0^{2\pi}\mathrm d\phi\,\sqrt s\,u^a\xi_\parallel^b\Pi_{ab},\\
\Pi_{ab}&=-K_{ab}+(K-1)\gamma_{ab}, & H_\xi[g]&=\mathcal Q_\xi[g]-\mathcal Q_\xi[g^{(0)}].
\end{align}$$

In Fefferman--Graham coordinates with $x^\pm=t\pm\phi$,

$$\begin{align}
\mathrm ds^2&=\frac{\mathrm d\rho^2}{\rho^2}+\gamma_{ab}\mathrm dx^a\mathrm dx^b, & \gamma_{ab}&=\rho^2\eta_{ab}+g_{(2)ab}+\mathcal O(\rho^{-2}), & \eta_{ab}\mathrm dx^a\mathrm dx^b&=-\mathrm dx^+\mathrm dx^-,\\
K_{ab}&=\frac{\rho}{2}\partial_\rho\gamma_{ab}=\rho^2\eta_{ab}+\mathcal O(\rho^{-2}), & K^a{}_b&=\delta^a_b-\rho^{-2}\eta^{ac}g_{(2)cb}+\mathcal O(\rho^{-4}).
\end{align}$$

Since $\mathcal R[\gamma]=\mathcal O(\rho^{-4})$, the $\rho^{-2}$ terms of $K^2-K^a{}_bK^b{}_a=2+\mathcal R[\gamma]$ and $D_aK^a{}_b=D_bK$ give

$$\begin{align}
\eta^{ab}g_{(2)ab}&=0, & \partial^a g_{(2)ab}&=0, & \Pi_{ab}&=g_{(2)ab}+\mathcal O(\rho^{-2}).
\end{align}$$

Thus $g_{(2)+-}=0$ and $\partial_\mp g_{(2)\pm\pm}=0$. For global AdS, $r=\rho-1/(4\rho)$ gives $g^{(0)}_{(2)tt}=g^{(0)}_{(2)\phi\phi}=-1/2$, hence $g^{(0)}_{(2)\pm\pm}=-1/4$. In either sector let $x=x^\pm$ and denote the generator with boundary value $Y(x)\partial_x$ by its coefficient $Y$. Since $\sqrt s\,u^a\to\delta^a_t$,

$$\begin{align}
H_Y&=\frac{1}{8\pi G}\int_0^{2\pi}\mathrm d\phi\,Y q_x, & q_x&=g_{(2)xx}+\frac14.
\end{align}$$

Take a second boundary vector $F(x)\partial_x$. The leading metric is fixed if $\mathcal L_{F\partial_x}\eta=2\sigma\eta$, with $\sigma=F'/2$. The equations $(\mathcal L_{\xi_F}g)_{\rho\mu}=0$ give

$$\begin{align}
\xi_F^\rho&=-\rho\sigma, & \partial_\rho\xi_F^a&=\rho^{-1}\gamma^{ab}\partial_b\sigma, & \xi_F^a&=F\delta^a_x-\frac{1}{2\rho^2}\partial^a\sigma+\mathcal O(\rho^{-4}).
\end{align}$$

Only the displayed coefficients enter $\delta_F g_{(2)}$. One can use a fixed Brown--Henneaux extension with these coefficients: the field-dependent completion restoring exact radial gauge differs by a proper vector with zero charge. On the quotient we hold $Y,F$ fixed. At order $\rho^0$, the tangential correction acts on $\rho^2\eta_{ab}$, giving

$$\begin{align}
\delta_F g_{(2)ab}&=\mathcal L_{F\partial_x}g_{(2)ab}-\partial_a\partial_b\sigma,\\
\delta_F q_x&=Fq_x'+2F'(q_x-\tfrac14)-\tfrac12 F'''=Fq_x'+2F'q_x-\tfrac12(F'''+F').
\end{align}$$

The opposite chiral component is unchanged. On the reduced phase space $X_Y\cdot\omega=-\delta H_Y$, so $\{H_Y,H_F\}=\omega(X_F,X_Y)$. Using $Y(Fq_x'+2F'q_x)=(YFq_x)'+(YF'-FY')q_x$ and periodicity in either sector,

$$\begin{align}
\{H_Y,H_F\}&=X_F\cdot\delta H_Y=\frac{1}{8\pi G}\int_0^{2\pi}\mathrm d\phi\,Y\left(Fq_x'+2F'q_x-\tfrac12(F'''+F')\right)\\
&=H_{YF'-FY'}-\frac{1}{16\pi G}\int_0^{2\pi}\mathrm d\phi\,Y(F'''+F').
\end{align}$$

For $Y=e^{inx}$ and $F=e^{imx}$, $YF'-FY'=-i(n-m)e^{i(n+m)x}$ and $F'''+F'=-im(m^2-1)e^{imx}$. The vacuum subtraction accounts for the term linear in $n$ in the central extension, which vanishes on the exact isometries. With $H_n$ for $x^-$ and $\bar H_n$ for $x^+$, the classical brackets have $c=3/(2G)$ in each sector:

$$\begin{align}
\left\{H_{n},H_{m}\right\} & =-i(n-m)H_{n+m}-\frac{i}{8G}n(n^{2}-1)\delta _{n+m,0} \\
\left\{\bar{H}_{n},\bar{H}_{m}\right\} & =-i(n-m)\bar{H}_{n+m}-\frac{i}{8G}n(n^{2}-1)\delta _{n+m,0} \\
\left\{H_{n},\bar{H}_{m}\right\} & =0
\end{align}$$

---

[[Articles/Quantization in AdS/gravitational energy/article/2_formalism|2_formalism]] derived the Noether charge correspond to the quadratic action (up to a $\displaystyle{\kappa ^{2}}$ factor)

$$\begin{align}
H_{\xi}^{[0]} & \approx \int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}^{(0)}(\xi _{\nu}T_{h}^{\mu \nu}+\nabla _{\nu}^{(0)}S_{\xi,h}^{[0],\mu \nu})
\end{align}$$

expand it using normal modes derived in [[Articles/Quantization in AdS/linearized gravity/solving modes|solving modes]], we have

$$\begin{align}
H_{\xi_{0}}^{[0]} & =\sum ^{\infty}_{\bar{n}=0} (\bar{n}+2)a^{\dagger}_{-,\bar{n}}a_{-,\bar{n}} \\
H_{\bar{\xi}_{0}}^{[0]} & =\sum ^{\infty}_{n=0}(n+2)a^{\dagger}_{+,n}a_{+,n}
\end{align}$$

which is consistent with the partition function

$$\begin{align}
Z_{1\text{-loop}} & =\prod ^{\infty}_{m=2} \dfrac{1}{|1-q^{m}|^{2}}
\end{align}$$

where $\displaystyle{q=e^{-\beta+i\alpha}}$.

---

$$\begin{align}
S & =\dfrac{1}{16\pi G}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g }(R+2) \\
 & +\dfrac{1}{8\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\sqrt{ -\gamma }(K-1)
\end{align}$$

expand

$$\begin{align}
g_{\mu \nu} & =g^{(0)}_{\mu \nu}+h_{\mu \nu} \\
g^{(0)}_{\mu \nu}\mathrm{d}x^{\mu}\mathrm{d}x^{\nu} & =-(1+r^{2})\mathrm{d}t^{2}+\dfrac{\mathrm{d}r^{2}}{1+r^{2}}+r^{2}\mathrm{d}\phi ^{2}
\end{align}$$

where $\displaystyle{h}$ satisfies

$$\begin{align}
h_{rr} & =\mathcal{O}(r^{-4}), & h_{ra} & =\mathcal{O}(r^{-3}), & h_{ab} & =\mathcal{O}(r^{0})
\end{align}$$

then

$$\begin{align}
S_{R} & =S^{(0)}_{R}+S^{(1)}_{R}+S^{(2)}_{R}+\mathcal{O}(h^{3}) \\
S^{(i)}_{R} & =\dfrac{1}{16\pi G}\int _{M_{R}}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }\mathcal{L}^{(i)}+\dfrac{1}{8\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\ell^{(i)} \\
\mathcal{L}^{(0)} & =-4 \\
\mathcal{L}^{(1)} & =\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)2}h \\
\mathcal{L}^{(2)} & =\dfrac{1}{2}h^{2}-h_{\mu \nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h-\dfrac{1}{4}\nabla ^{(0)}_{\mu}h\nabla ^{(0)\mu}h \\
 & -\nabla ^{(0)}_{\mu}h^{\mu \nu}\nabla ^{(0)}_{\rho}h_{\nu}^{~\rho}+\nabla _{\mu}^{(0)}h\nabla ^{(0)}_{\nu}h^{\mu \nu}-h^{\mu \nu}\nabla ^{(0)}_{\nu}\nabla ^{(0)\rho}h_{\mu \rho}-h^{\mu \nu}\nabla ^{(0)\rho}\nabla ^{(0)}_{\nu}h_{\mu \rho} \\
 & +\dfrac{1}{2}h\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)2}h_{\mu \nu}-\dfrac{1}{2}h\nabla ^{(0)2}h-\dfrac{1}{2}\nabla ^{(0)}_{\mu}h_{\nu \rho}\nabla ^{(0)\rho}h^{\mu \nu}+\dfrac{3}{4}\nabla ^{(0)}_{\rho}h_{\mu \nu}\nabla ^{(0)\rho}h^{\mu \nu} \\
\ell^{(0)} & = r^{2}+\dfrac{1}{2}+\mathcal{O}(r^{-2}) \\
\ell^{(1)} & =-\dfrac{r^{2}}{2}\gamma ^{(0)ab}h_{ab}+\dfrac{r^{3}}{2}\gamma ^{(0)ab}\partial _{r}h_{ab}-r^{4}h_{rr}-r^{3}D^{(0)a}h_{ra}+\mathcal{O}(r^{-2}) \\
\ell^{(2)} & =\mathcal{O}(r^{-2})
\end{align}$$

Here $\gamma^{(0)}_{ab}=\mathrm{diag}(-(1+r^2),r^2)$ at the cutoff, so the displayed shift term is itself $\mathcal O(r^{-2})$. We have $\displaystyle{\lim_{ R \to \infty }S^{(0)}_{R}=\dfrac{t_{f}-t_{i}}{8G}}$, and we can omit its contribution. For $\displaystyle{S^{(1)}_{R}}$, we have

$$\begin{align}
S^{(1)}_{R} & =-\dfrac{1}{16\pi G}\int _{\Sigma _{f,R}-\Sigma _{i,R}}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}^{(0)}(\nabla _{\nu}^{(0)}h^{\mu \nu}-\nabla ^{(0)\mu}h) \\
 & +\dfrac{1}{16\pi G}\int _{\Gamma _{R}}\mathrm{d}^{2}x\mathcal{O}(r^{-2}) \\
\implies \lim_{ R \to \infty } S^{(1)}_{R} & =-\dfrac{1}{16\pi G}\int _{\Sigma _{f}-\Sigma _{i}}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}^{(0)}(\nabla ^{(0)}_{\nu}h^{\mu \nu}-\nabla ^{(0)\mu}h) \\
\lim_{ R \to \infty } S^{(2)}_{R} & =\dfrac{1}{16\pi G}\int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }\mathcal{L}^{(2)}
\end{align}$$

Vary the action through quadratic order. Write $\mathcal E_{\mu\nu}=R_{\mu\nu}-\frac12g_{\mu\nu}R-g_{\mu\nu}$ and raise the indices of its linearization with $g^{(0)}$. All derivatives in the following expansion are background derivatives:

$$\begin{align}
\delta(S^{(1)}+S^{(2)}) & =\int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }E^{\mu \nu}_{(1)}[h]\delta h_{\mu \nu}+\theta|_{\Sigma _{f}}-\theta|_{\Sigma _{i}} \\
E^{\mu\nu}_{(1)}[h]&=-\frac{1}{16\pi G}g^{(0)\mu\alpha}g^{(0)\nu\beta}\mathcal E^{(1)}_{\alpha\beta}[h],\\
-\mathcal E^{(1)}_{\mu\nu}[h] & = g^{(0)}_{\mu \nu}h-2h_{\mu \nu}+\frac{1}{2}\nabla ^{2}h_{\mu \nu}-\frac{1}{2}\nabla _{\rho}\nabla _{\mu}h_{\nu}^{~\rho}-\frac{1}{2}\nabla _{\rho}\nabla _{\nu}h_{\mu}^{~\rho} \\
 & +\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)}_{\rho}\nabla ^{(0)}_{\sigma}h^{\rho \sigma}-\frac{1}{2}g^{(0)}_{\mu \nu}\nabla ^{(0)2}h+\frac{1}{2}\nabla ^{(0)}_{\mu}\nabla ^{(0)}_{\nu}h  \\
\theta & =-\dfrac{1}{16\pi G}\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau ^{(0)}_{\mu}(\nabla ^{(0)}_{\nu}\delta h^{\mu \nu}-\nabla ^{(0)\mu}\delta h)+\dfrac{1}{16\pi G}\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau ^{(0)}_{\mu}\theta ^{(2)\mu}[h;\delta h] \\
\theta ^{(2)\mu}[h;\delta h] & =-h^{\mu \nu}\nabla ^{(0)}_{\nu}\delta h+\dfrac{1}{2}h\nabla ^{(0)\mu}\delta h-h^{\nu \rho}\nabla ^{(0)\mu}\delta h_{\nu \rho}+h^{\nu \rho}\nabla ^{(0)}_{\rho}\delta h^{\mu}_{~\nu} \\
 & +h^{\mu \nu}\nabla ^{(0)}_{\rho}\delta h_{\nu}^{~\rho}-\dfrac{1}{2}h\nabla ^{(0)}_{\nu}\delta h^{\mu \nu}-\dfrac{1}{2}\nabla ^{(0)\mu}h_{\nu \rho}\delta h^{\nu \rho}-\dfrac{1}{2}(\nabla ^{(0)}_{\nu}h)\delta h^{\mu \nu}+\nabla ^{(0)}_{\rho}h^{\nu \rho}\delta h^{\mu}_{~\nu} \\
\implies \omega & =\delta \theta \\
\end{align}$$

For the linearized theory take the shift generated by a fixed Brown--Henneaux vector $\xi$:

$$\begin{align}
v_{\mu\nu}&=\mathcal L_\xi g^{(0)}_{\mu\nu}, & X_{\xi}\cdot\delta h_{\mu\nu}&=v_{\mu\nu}, & \mathcal E^{(1)}[v]&=\mathcal L_\xi\mathcal E[g^{(0)}]=0.
\end{align}$$

Write $\theta_\Sigma[h;v]=\theta^{(1)}_\Sigma[v]+\theta^{(2)}_\Sigma[h;v]$ for the two integrals above. By polarization of the quadratic action, $\delta_v S^{(2)}[h]=\delta_h S^{(2)}[v]$. The bulk term in the latter vanishes for arbitrary $h$ because $v$ solves the linearized equation. Thus off shell in $h$,

$$\begin{align}
X_\xi\cdot\delta(S^{(1)}+S^{(2)})&=\left.\alpha_\xi\right|_{\Sigma_i}^{\Sigma_f}, & \alpha_\xi&=\theta^{(1)}_\Sigma[v]+\theta^{(2)}_\Sigma[v;h].
\end{align}$$

The linear charge is therefore

$$\begin{align}
H_{\xi}^{(1)} & =X_{\xi}\cdot \theta-\alpha _{\xi} \\
 & =\dfrac{1}{16\pi G}\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau ^{(0)}_{\mu}(\theta ^{(2)\mu}[h;v]-\theta ^{(2)\mu}[v;h])
\end{align}$$

For an exact Killing vector the shift vanishes. In this case the action on the linearized field is

$$\begin{align}
Y_{\xi} & =\int _{M}\mathrm{d}^{3}x\mathcal{L}_{\xi}h_{\mu \nu} \dfrac{\delta}{\delta h_{\mu \nu}}
\end{align}$$

For general $\xi$, covariance gives $\mathcal E^{(1)}[\mathcal L_\xi h]+2\mathcal E^{(2)}[v,h]=\mathcal L_\xi\mathcal E^{(1)}[h]$, so $Y_\xi$ alone need not preserve the linearized equation. For an exact isometry, expand the full off-shell generator on $g^{(0)}+\lambda h$. The surface density has no surviving quadratic term since each additional perturbation in an orthonormal frame costs $\mathcal O(R^{-2})$ against a background density of order $R^2$. In the bulk constraint $-\tau^\mu\xi^\nu\mathcal E_{\mu\nu}/(8\pi G)$ the measure and normal corrections multiply $\mathcal E^{(0)}$ or $\mathcal E^{(1)}[h]$. Hence on linearized solutions

$$\begin{align}
H_{\xi}^{[0]} & \approx \int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau ^{(0)\mu}\xi ^{\nu}T_{\mu \nu}[h] \\
T_{\mu \nu} & =-\dfrac{1}{8\pi G}\mathcal{E}^{(2)}_{\mu \nu}[h,h]
\end{align}$$

---

*Bounding the frequency and angular momentum of the linearized gravity modes*

For a non-zero physical mode on global $\displaystyle{\mathrm{AdS}_{3}}$ we will find

$$\begin{align}
\omega & =\omega ^{*}, & \omega ^{2} & =m^{2}, & |m| & \geqslant 2.
\end{align}$$

We follow the argument in Sec. 5.3.3 of `canonical5.pdf`. The difference here is that either of the two Killing charges can vanish on a physical mode. We take $\displaystyle{G>0}$, $\displaystyle{\phi\sim\phi+2\pi}$ and require smoothness at the center of the disk. We assume the falloffs above also hold after applying $\displaystyle{\partial _t,\partial _\phi,r\partial _r}$ as needed below.

*The quadratic Noether charges*

Take $\displaystyle{g_\lambda=g^{(0)}+\lambda h}$ and read $\displaystyle{S_R^{(j)},\mathcal L^{(j)},\ell^{(j)}}$ as the coefficients of $\displaystyle{\lambda^j}$ in the action above. In particular the divergence $\displaystyle{\nabla^{(0)}_\mu\nabla^{(0)}_\nu h^{\mu\nu}-\nabla^{(0)2}h}$ occurs only at first order. To keep track of the endpoint terms, write

$$\begin{align}
V^\mu_g[v] & =g^{\mu\alpha}g^{\nu\beta}(\nabla_\nu v_{\alpha\beta}-\nabla_\alpha v_{\nu\beta}), \\
\dfrac{\sqrt{-g_\lambda}}{\sqrt{-g^{(0)}}}V^\mu_{g_\lambda}[v] & =V^\mu_{g^{(0)}}[v]+\lambda V^{(2)\mu}[h;v]+\mathcal O(\lambda^2).
\end{align}$$

Thus $\displaystyle{\theta^{(2)\mu}[h;v]=-V^{(2)\mu}[h;v]}$ with the trace derivative term $\displaystyle{-\frac12(\nabla^{(0)}_\nu h)v^{\mu\nu}}$. Varying the bulk density gives

$$\begin{align}
\delta_v\mathcal L^{(2)}[h] & =-\mathcal E^{(1)\mu\nu}[h]v_{\mu\nu}+\nabla^{(0)}_\mu V^{(2)\mu}[h;v], \\
\mathcal E_{\mu\nu}[g] & =R_{\mu\nu}-\dfrac12 g_{\mu\nu}R-g_{\mu\nu}.
\end{align}$$

Here $\displaystyle{\mathcal E^{(1)}}$ is the coefficient of $\displaystyle{\lambda}$ in $\displaystyle{\mathcal E[g_\lambda]}$, with indices raised by $\displaystyle{g^{(0)}}$. On $\displaystyle{\Gamma_R}$ we use $\displaystyle{K=N^{-1}(\partial_r\log\sqrt{-\gamma}-D_aN^a)}$, where $\displaystyle{N_a=g_{ra}}$ and $\displaystyle{N^2=g_{rr}-N_aN^a}$. Expanding the density $\displaystyle{\sqrt{-\gamma}(K-1)}$ gives

$$\begin{align}
2\ell^{(1)} & =-r^2\gamma^{(0)ab}h_{ab}+r^3\gamma^{(0)ab}\partial_r h_{ab}-2r^4h_{rr}+\mathcal O(r^{-2}) \\
 & =-rV^r_{g^{(0)}}[h]+\mathcal O(r^{-2}).
\end{align}$$

The shift term $\displaystyle{-2r^3D^{(0)a}h_{ra}}$ in $\displaystyle{2\ell^{(1)}}$ is already $\displaystyle{\mathcal O(r^{-2})}$. In an orthonormal frame both the perturbation and its first covariant derivative are $\displaystyle{\mathcal O(r^{-2})}$, so $\displaystyle{\ell^{(2)},rV^{(2)r}[h;v]=\mathcal O(r^{-2})}$. The corner from integrating the shift term by parts also vanishes in the limit. Hence $\displaystyle{S^{(1)}}$ is an endpoint difference and adds an exact variation to $\displaystyle{\theta}$. Denote the integrated two-form $\displaystyle{\omega}$ by $\displaystyle{\Omega}$ to distinguish it from the frequency. Since $\displaystyle{\sqrt{\sigma^{(0)}}\tau^{(0)}_t=-r}$, we have

$$\begin{align}
\theta^{(2)}_\Sigma[h;v] & =\dfrac{1}{16\pi G}\int_\Sigma\mathrm{d}r\mathrm{d}\phi\,r V^{(2)t}[h;v], \\
\Omega[u,v] & =\theta^{(2)}_\Sigma[u;v]-\theta^{(2)}_\Sigma[v;u].
\end{align}$$

For $\displaystyle{\xi_0=\frac12(\partial_t-\partial_\phi)}$ and $\displaystyle{\bar\xi_0=\frac12(\partial_t+\partial_\phi)}$, $\displaystyle{X_\xi\cdot\delta h=\mathcal L_\xi g^{(0)}=0}$. The symmetry acting on the linearized field is $\displaystyle{Y_\xi\cdot\delta h=\mathcal L_\xi h}$. Off shell, $\displaystyle{Y_\xi\cdot\delta\mathcal L^{(2)}[h]}$ is just $\displaystyle{\xi^a\partial_a\mathcal L^{(2)}[h]}$, and similarly for the boundary density. By periodicity and $\displaystyle{\xi^r=0}$,

$$\begin{align}
Y_\xi\cdot\delta S^{(2)} & =\alpha_\xi^{(2)}|_{\Sigma_f}-\alpha_\xi^{(2)}|_{\Sigma_i}, & \alpha_\xi^{(2)} & =\dfrac{1}{16\pi G}\int_\Sigma\mathrm{d}r\mathrm{d}\phi\,r\xi^t\mathcal L^{(2)}.
\end{align}$$

The endpoint term from $\displaystyle{S^{(1)}}$ cancels between $\displaystyle{Y_\xi\cdot\theta}$ and $\displaystyle{\alpha_\xi}$. Now set $\displaystyle{v=h}$ in the bulk variation. By homogeneity $\displaystyle{\delta_h\mathcal L^{(2)}[h]=2\mathcal L^{(2)}[h]}$, so on shell

$$\begin{align}
2r\mathcal L^{(2)} & \approx\partial_\mu(rV^{(2)\mu}[h;h]), \\
2\alpha_\xi^{(2)} & \approx \xi^t\partial_t\theta^{(2)}_\Sigma[h;h] \\
 & =\theta^{(2)}_\Sigma[\mathcal L_\xi h;h]+\theta^{(2)}_\Sigma[h;\mathcal L_\xi h].
\end{align}$$

The radial term vanishes at infinity by the estimate above and at the center by regularity. The angular derivative integrates to zero. Thus, setting the charge of the vacuum to zero,

$$\begin{align}
H^{[0]}_\xi[h] & =\theta^{(2)}_\Sigma[h;\mathcal L_\xi h]-\alpha_\xi^{(2)}
 \approx \dfrac12\Omega[h,\mathcal L_\xi h].
\end{align}$$

Antisymmetrizing two variations of $\displaystyle{S^{(2)}}$ on solutions gives $\displaystyle{\Omega_{\Sigma_f}[u,v]=\Omega_{\Sigma_i}[u,v]}$ since the flux on $\displaystyle{\Gamma_R}$ vanishes. Hence $\displaystyle{\Omega[\mathcal L_\xi u,v]+\Omega[u,\mathcal L_\xi v]=\xi^t\partial_t\Omega[u,v]=0}$. Polarizing the charge as in (4.25), with $\displaystyle{H^{[0]}_\xi[u;u]=2H^{[0]}_\xi[u]}$, gives

$$\begin{align}
H^{[0]}_\xi[u;v] & \equiv H^{[0]}_\xi[u+v]-H^{[0]}_\xi[u]-H^{[0]}_\xi[v] \\
 & =-\Omega[\mathcal L_\xi u,v]=\Omega[u,\mathcal L_\xi v].
\end{align}$$

Extend $\displaystyle{\Omega}$ by complex bilinearity and take a mode $\displaystyle{f_{\mu\nu}=e^{-i\omega t+im\phi}\tilde f_{\mu\nu}(r)}$, $\displaystyle{m\in\mathbb Z}$, allowing $\displaystyle{\omega}$ to be complex. Substituting $\displaystyle{u=f,v=f^*}$ into the two slots gives

$$\begin{align}
2H^{[0]}_{\xi_0}[f;f^*] & =i(\omega+m)\Omega[f,f^*]=i(\omega^*+m)\Omega[f,f^*], \\
2H^{[0]}_{\bar\xi_0}[f;f^*] & =i(\omega-m)\Omega[f,f^*]=i(\omega^*-m)\Omega[f,f^*].
\end{align}$$

We now determine the signs of these two charges. At this point $\displaystyle{i\Omega[f,f^*]}$ is real by antisymmetry, but we do not yet know whether it vanishes.

*Reduction to the boundary circle*

Taking the trace of the Einstein equation gives $\displaystyle{R=-6}$, so the linearized eom is $\displaystyle{\delta_h(R_{\mu\nu}+2g_{\mu\nu})=0}$. In three dimensions the Ricci tensor determines the Riemann tensor, hence

$$\begin{align}
\delta_h(R_{\mu\nu\rho\sigma}+g_{\mu\rho}g_{\nu\sigma}-g_{\mu\sigma}g_{\nu\rho}) & =0.
\end{align}$$

This is the compatibility condition for $\displaystyle{h_{\mu\nu}=\nabla^{(0)}_\mu\zeta_\nu+\nabla^{(0)}_\nu\zeta_\mu}$. The local solutions for $\displaystyle{\zeta}$ differ by Killing vectors on overlaps. On the simply connected global AdS cover the first cohomology of the Killing sheaf vanishes, so they can be chosen to agree globally (see [Khavkine, Proposition 9 and Theorem 13](https://arxiv.org/pdf/1409.7212)). We can therefore write every smooth solution as $\displaystyle{h=\mathcal L_\zeta g^{(0)}}$. We have placed no restriction on the boundary value of $\displaystyle{\zeta}$ in this step.

To evaluate $\displaystyle{\Omega[u,\mathcal L_\zeta g^{(0)}]}$, keep $\displaystyle{\zeta^\mu}$ fixed and use

$$\begin{align}
V^\mu_g[\mathcal L_\zeta g]-\zeta^\mu(R+2) & =\nabla_\nu A_\zeta^{\nu\mu}+2\mathcal E^\mu{}_\nu\zeta^\nu, & A_\zeta^{\nu\mu} & =\nabla^\nu\zeta^\mu-\nabla^\mu\zeta^\nu.
\end{align}$$

Indeed, commuting the derivatives in $\displaystyle{\nabla_\nu\nabla^\mu\zeta^\nu}$ gives $\displaystyle{R^\mu{}_\nu\zeta^\nu}$ once in $\displaystyle{V^\mu_g}$ and with the opposite sign in $\displaystyle{\nabla_\nu A_\zeta^{\nu\mu}}$. Multiply by $\displaystyle{\sqrt{-g}}$ and vary along a solution $\displaystyle{u}$ at $\displaystyle{g^{(0)}}$. Writing $\displaystyle{V^\mu=V^\mu_{g^{(0)}}[u]}$, covariance of the potential density and the background eom give

$$\begin{align}
\mathcal L_\zeta(rV^\mu) & =r V^{(2)\mu}[\mathcal L_\zeta g^{(0)};u]+rV^\mu_{g^{(0)}}[\mathcal L_\zeta u], \\
\delta_u(\sqrt{-g}(R+2)) & =\partial_\nu(rV^\nu), \\
\mathcal L_\zeta(rV^\mu)-\zeta^\mu\partial_\nu(rV^\nu) & =\partial_\nu\left[r(\zeta^\nu V^\mu-\zeta^\mu V^\nu)\right].
\end{align}$$

In the variation of the current the second slot contributes $\displaystyle{rV^\mu_{g^{(0)}}[\mathcal L_\zeta u]}$. Using the first line and moving the divergence in the last line to the other side, we obtain

$$\begin{align}
& r\left(V^{(2)\mu}[u;\mathcal L_\zeta g^{(0)}]-V^{(2)\mu}[\mathcal L_\zeta g^{(0)};u]\right) \\
& \qquad =\partial_\nu\left[\delta_u(\sqrt{-g}A_\zeta^{\nu\mu})-r(\zeta^\nu V^\mu-\zeta^\mu V^\nu)\right].
\end{align}$$

Taking $\displaystyle{\mu=t}$, only the outer circle contributes since $\displaystyle{u,\zeta}$ are regular at the center. Thus

$$\begin{align}
16\pi G\,\Omega[u,\mathcal L_\zeta g^{(0)}] & =\lim_{R\to\infty}\int_0^{2\pi}\mathrm{d}\phi\left[\delta_u(\sqrt{-g}A_\zeta^{rt})-r(\zeta^r V^t-\zeta^t V^r)\right]_{r=R}.
\end{align}$$

We next solve for the boundary values of $\displaystyle{\zeta}$. From $\displaystyle{h_{rr}=2(1+r^2)^{-1/2}\partial_r(\zeta^r/\sqrt{1+r^2})}$ we have $\displaystyle{\zeta^r=rZ(t,\phi)+\mathcal O(r^{-1})}$. Then $\displaystyle{h_{ra}=\mathcal O(r^{-3})}$ implies $\displaystyle{\partial_r\zeta^a=\mathcal O(r^{-3})}$, so the limits $\displaystyle{T=\lim_{r\to\infty}\zeta^t}$ and $\displaystyle{P=\lim_{r\to\infty}\zeta^\phi}$ exist. The $\displaystyle{r^2}$ terms in $\displaystyle{h_{tt},h_{\phi\phi},h_{t\phi}}$ give

$$\begin{align}
-Z & =\partial_t T=\partial_\phi P, & \partial_t P & =\partial_\phi T, \\
T-P & =F_-(x^-), & T+P & =F_+(x^+), & x^\pm & =t\pm\phi.
\end{align}$$

Integrating $\displaystyle{\gamma^{(0)}_{ab}\partial_r\zeta^b+(1+r^2)^{-1}\partial_a\zeta^r=\mathcal O(r^{-3})}$ then gives, with dots denoting time derivatives,

$$\begin{align}
\zeta^t & =T+\dfrac{\ddot T}{2r^2}+\mathcal O(r^{-4}), \\
\zeta^\phi & =P-\dfrac{\ddot P}{2r^2}+\mathcal O(r^{-4}), \\
\zeta^r & =-r\dot T+\dfrac{s(t,r,\phi)}{r},\qquad s=\mathcal O(1).
\end{align}$$

Set $\displaystyle{u=\mathcal L_{\zeta_1}g^{(0)}}$ and $\displaystyle{\zeta=\zeta_2}$. Using $\displaystyle{A_\zeta^{rt}=g^{r\alpha}g^{t\beta}(\partial_\alpha\zeta_\beta-\partial_\beta\zeta_\alpha)}$ with $\displaystyle{\delta_u\zeta_\beta=u_{\beta\rho}\zeta^\rho}$, the two terms in the surface integral are

$$\begin{align}
\delta_u(\sqrt{-g}A_{\zeta_2}^{rt}) & =T_2(u_{tt}-r\partial_r u_{tt}-r^4u_{rr}+u_{\phi\phi}) \\
 & \quad +P_2(2u_{t\phi}-r\partial_r u_{t\phi})+\mathcal O(r^{-2}), \\
r(\zeta_2^t V^r-\zeta_2^r V^t) & =T_2(-u_{tt}+r\partial_r u_{tt}+2r^4u_{rr}+u_{\phi\phi}-r\partial_r u_{\phi\phi})+\mathcal O(r^{-2}).
\end{align}$$

In the sum the coefficient of $\displaystyle{T_2}$ is $\displaystyle{r^4u_{rr}+2u_{\phi\phi}-r\partial_r u_{\phi\phi}}$. Substituting

$$\begin{align}
r^4u_{rr} & =-2\dot T_1-4s_1+2r\partial_r s_1+\mathcal O(r^{-2}), \\
u_{\phi\phi} & =2s_1-\dddot T_1+\mathcal O(r^{-2}), & u_{t\phi} & =-\dot P_1-\dddot P_1+\mathcal O(r^{-2}),
\end{align}$$

we see that both $\displaystyle{s_1}$ and $\displaystyle{\partial_r s_1}$ cancel. Thus, for $\displaystyle{h_i=\mathcal L_{\zeta_i}g^{(0)}}$,

$$\begin{align}
\Omega[h_1,h_2] & =-\dfrac{1}{8\pi G}\int_0^{2\pi}\mathrm{d}\phi\left[T_2(\dddot T_1+\dot T_1)+P_2(\dddot P_1+\dot P_1)\right] \\
 & =-\dfrac{1}{16\pi G}\int_0^{2\pi}\mathrm{d}\phi\sum_{\pm}F_{2,\pm}(F_{1,\pm}'''+F_{1,\pm}').
\end{align}$$

Here primes denote derivatives with respect to the corresponding $\displaystyle{x^\pm}$. For any smooth periodic $\displaystyle{F_\pm}$ we may set $\displaystyle{s=0}$, drop the $\displaystyle{\mathcal O(r^{-4})}$ remainders and multiply the resulting vector by a smooth radial cutoff equal to one near infinity and zero near the center. The resulting Lie derivative solves the linearized eom everywhere. Hence testing against arbitrary $\displaystyle{F_{2,\pm}}$ gives

$$\begin{align}
h_1\in\ker\Omega & \iff F_{1,\pm}'''+F_{1,\pm}'=0
 \iff F_{1,\pm}\in\mathrm{span}\{1,e^{ix^\pm},e^{-ix^\pm}\}.
\end{align}$$

These are precisely the boundary values of the six exact Killing vectors. Subtracting the corresponding Killing vector leaves a proper diffeomorphism. We quotient by this kernel before bounding the physical modes.

*Positivity and the bound*

Since $\displaystyle{\mathcal L_\xi\mathcal L_\zeta g^{(0)}=\mathcal L_{[\xi,\zeta]}g^{(0)}}$ for a Killing vector $\displaystyle{\xi}$, the actions on the boundary data are

$$\begin{align}
\mathcal L_{\xi_0} & \colon (F_-,F_+)\longmapsto(F_-',0), & \mathcal L_{\bar\xi_0} & \colon (F_-,F_+)\longmapsto(0,F_+').
\end{align}$$

For any complex solution $\displaystyle{f}$, expand its boundary data as $\displaystyle{F_\pm(x^\pm)=\sum_{n\in\mathbb Z}F_{\pm,n}e^{-inx^\pm}}$. Using periodicity to integrate by parts, we obtain

$$\begin{align}
H^{[0]}_{\xi_0}[f;f^*] & =-\dfrac{1}{16\pi G}\int_0^{2\pi}\mathrm{d}\phi\, (F_-')^*(F_-'''+F_-') \\
 & =\dfrac{1}{16\pi G}\int_0^{2\pi}\mathrm{d}\phi\left(|F_-''|^2-|F_-'|^2\right) =\dfrac{1}{8G}\sum_{|n|\geqslant2}n^2(n^2-1)|F_{-,n}|^2, \\
H^{[0]}_{\bar\xi_0}[f;f^*] & =\dfrac{1}{16\pi G}\int_0^{2\pi}\mathrm{d}\phi\left(|F_+''|^2-|F_+'|^2\right) =\dfrac{1}{8G}\sum_{|n|\geqslant2}n^2(n^2-1)|F_{+,n}|^2.
\end{align}$$

Both charges are positive semidefinite. Their sum vanishes precisely on $\displaystyle{\ker\Omega}$. For a non-zero physical mode, adding the two identities for $\displaystyle{(\omega,m)}$ gives

$$\begin{align}
0 & <H^{[0]}_{\partial_t}[f;f^*]=i\omega\Omega[f,f^*]=i\omega^*\Omega[f,f^*].
\end{align}$$

Therefore $\displaystyle{i\Omega[f,f^*]\neq0}$, $\displaystyle{\omega=\omega^*\neq0}$ and $\displaystyle{\mathrm{sgn}(i\Omega[f,f^*])=\mathrm{sgn}(\omega)}$. Comparing the two charges separately gives

$$\begin{align}
\omega>0 & \implies \omega+m\geqslant0,\quad\omega-m\geqslant0, \\
\omega<0 & \implies \omega+m\leqslant0,\quad\omega-m\leqslant0.
\end{align}$$

This proves $\displaystyle{|\omega|\geqslant|m|}$. To see why equality holds, act successively with the two Killing vectors. The action of $\displaystyle{\mathcal L_{\bar\xi_0}}$ leaves only the $\displaystyle{x^+}$ data, which $\displaystyle{\mathcal L_{\xi_0}}$ annihilates. Denoting the physical equivalence class by $\displaystyle{[f]}$, we have

$$\begin{align}
0 & =[\mathcal L_{\xi_0}\mathcal L_{\bar\xi_0}f]=-\dfrac14(\omega+m)(\omega-m)[f].
\end{align}$$

Thus exactly one of the two charges vanishes. Since $\displaystyle{e^{-inx^\mp}=e^{-int\pm in\phi}}$ and the harmonics $\displaystyle{n=0,\pm1}$ lie in the kernel, the allowed pairs are

$$\begin{align}
(\omega,m) & =(N,N),\ (N,-N) && \text{for positive frequency}, \\
(\omega,m) & =(-N,-N),\ (-N,N) && \text{for negative frequency}, \qquad N=2,3,\dots.
\end{align}$$

For $\displaystyle{(\omega,m)=(N,N)}$ it is $\displaystyle{H^{[0]}_{\bar\xi_0}[f;f^*]}$ that vanishes, and for $\displaystyle{(N,-N)}$ it is $\displaystyle{H^{[0]}_{\xi_0}[f;f^*]}$. The positive frequency modes thus lie on the boundary of the region (5.36).
