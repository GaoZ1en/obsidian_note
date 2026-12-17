For the Einstein action with the $\sqrt{-\gamma}(K-1)/(8\pi G)$ boundary term, the quadratic boundary density is $\mathcal O(R^{-2})$ along $g^{(0)}+\lambda h$ with Brown--Henneaux falloffs. Restricting the quadratic action to transverse traceless perturbations gives

$$\begin{align}
S & =\frac{1}{16\pi G}\int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }\left(2h_{\mu \nu}h^{\mu \nu}+h^{\mu \nu}\nabla ^{(0)2}h_{\mu \nu}-\frac{1}{2}\nabla ^{(0)}_{\mu}h_{\nu \rho}\nabla ^{(0)\rho}h^{\mu \nu}+\frac{3}{4}\nabla ^{(0)}_{\rho}h_{\mu \nu}\nabla ^{(0)\rho}h^{\mu \nu}\right)
\end{align}$$

take a variation of the action, we have

$$\begin{align}
\delta S & = \int _{M}\mathrm{d}^{3}x\sqrt{ -g^{(0)} }E^{\mu \nu}\delta h_{\mu \nu}+\theta|_{\Sigma _{f}}-\theta|_{\Sigma _{i}} \\
E^{\mu \nu} & =\frac{1}{16\pi G}\left( 4h^{\mu \nu}+\frac{1}{2}\nabla ^{(0)2}h^{\mu \nu}+\frac{1}{2}\nabla ^{(0)\rho}\nabla ^{(0)\mu}h^{\nu}{}_{\rho}+\frac{1}{2}\nabla ^{(0)\rho}\nabla ^{(0)\nu}h^{\mu}{}_{\rho}\right) \\
\theta & =\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}\theta ^{\mu} \\
\theta ^{\mu} & =-\frac{1}{16\pi G}\left( h^{\nu \rho}\nabla ^{(0)\mu}\delta h_{\nu \rho}+\frac{1}{2}\delta h_{\nu \rho}\nabla ^{(0)\mu}h^{\nu \rho}-\delta h_{\nu \rho}\nabla ^{(0)\rho}h^{\mu \nu}\right)
\end{align}$$

Consider first a background Killing vector $\xi$. Its action on $h$ preserves the gauge conditions. With the functional derivative defined relative to the background volume measure,

$$\begin{align}
X_{\xi} & =\int \mathrm{d}^{3}x\sqrt{ -g^{(0)} }\mathcal{L}_{\xi}h_{\mu \nu} \frac{\delta}{\delta h_{\mu \nu}} \\
 & =\int \mathrm{d}^{3}x\sqrt{ -g^{(0)} }\left(\xi ^{\rho}\nabla _{\rho}^{(0)}h_{\mu \nu}+h_{\mu \rho}\nabla ^{(0)}_{\nu}\xi ^{\rho}+h_{\rho \nu}\nabla ^{(0)}_{\mu}\xi ^{\rho}\right) \frac{\delta}{\delta h_{\mu \nu}}
\end{align}$$

The quadratic Lagrangian transforms as a scalar under this isometry. Since the radial flux is $\mathcal O(R^{-2})$, in the boundary limit we have

$$\begin{align}
X_{\xi}\cdot \delta S & =\alpha _{\xi}|_{\Sigma _{f}}-\alpha _{\xi}|_{\Sigma _{i}} \\
\alpha _{\xi} & =\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}\alpha _{\xi}^{\mu} \\
\alpha _{\xi}^{\mu} & =-\frac{1}{16\pi G}\xi ^{\mu}\left( 2h_{\rho \sigma}h^{\rho \sigma}+h^{\rho \sigma}\nabla ^{(0)2}h_{\rho \sigma}-\frac{1}{2}\nabla ^{(0)}_{\rho}h_{\sigma \lambda}\nabla ^{(0)\lambda}h^{\rho \sigma}+\frac{3}{4}\nabla ^{(0)}_{\lambda}h_{\rho \sigma}\nabla ^{(0)\lambda}h^{\rho \sigma}\right)
\end{align}$$

then the corresponding Noether charge is given by

$$\begin{align}
H_{\xi} & =X_{\xi}\cdot \theta-\alpha _{\xi} \\
 & =\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}(X_{\xi}\cdot \theta ^{\mu}-\alpha _{\xi}^{\mu}).
\end{align}$$

Both terms are quadratic in $h$. Indeed $\mathcal L_\xi g^{(0)}=0$, so the linear charge vanishes for an exact Killing vector on the smooth global AdS solution space. For a general asymptotic symmetry the shift $\mathcal L_\xi g^{(0)}$ need not vanish or be transverse traceless.

---

Before gauge fixing, the bulk terms of degrees one and two are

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

Here $\theta^\mu$ is written with the background measure, and the normals in this measure are background normals. For the full diffeomorphism $X_\xi\cdot\delta h=\mathcal L_\xi(g^{(0)}+h)$, first isolate the Einstein--Hilbert surface contribution. The divergence in the bulk current gives

$$\begin{align}
H_{\xi,\mathrm{EH}}^{\mathrm{surf}} & =\int _{\Sigma}\mathrm{d}^{2}x\sqrt{ \sigma ^{(0)} }\tau _{\mu}\nabla ^{(0)}_{\nu}Q_{\xi}^{\nu \mu} \\
 & =\int _{\partial\Sigma}\mathrm{d}x\sqrt{ h^{(0)} }\tau _{\mu}n_{\nu}Q_{\xi}^{\nu \mu}
\end{align}$$

here

$$\begin{align}
Q_{\xi}^{\mu \nu}[g] & =-\frac{1}{16\pi G}\frac{\sqrt{-g}}{\sqrt{-g^{(0)}}}\left( \nabla _{g}^{\mu}\xi ^{\nu}-\nabla _{g}^{\nu}\xi ^{\mu} \right).
\end{align}$$

The density ratio converts the divergence to the background measure. At the same cutoff the full on-shell generator also contains $\int_{\partial\Sigma_R}(\mu_\xi-X_\xi\cdot C_\Gamma)$, where $\mu_\xi$ is the endpoint form from the symmetry variation on the timelike boundary and $C_\Gamma$ is the corner in the potential. The latter vanishes in the Brown--Henneaux limit, but $\mu_\xi$ does not in general. Subtracting the background value and expanding the Einstein--Hilbert potential through second order gives

$$\begin{align}
Q_{\xi}^{\mu \nu}[g]-Q_{\xi}^{\mu \nu}[g^{(0)}] & =Q_{\xi}^{(1)\mu \nu}+Q_{\xi}^{(2)\mu \nu}+\mathcal O(h^3).
\end{align}$$

Define

$$\begin{align}
A_{\xi}^{(0)\mu \nu} & =\nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu} \\
A_{\xi}^{(1)\mu \nu} & =-h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}+\xi ^{\rho}\left( \nabla ^{(0)\mu}h^{\nu}{}_{\rho}-\nabla ^{(0)\nu}h^{\mu}{}_{\rho} \right) \\
A_{\xi}^{(2)\mu \nu} & =h^{\mu}{}_{\rho}h^{\rho \sigma}\nabla ^{(0)}_{\sigma}\xi ^{\nu}-h^{\nu}{}_{\rho}h^{\rho \sigma}\nabla ^{(0)}_{\sigma}\xi ^{\mu} \\
 & \qquad+\xi ^{\lambda}\left[ h^{\mu \rho}\left( \nabla ^{(0)\nu}h_{\rho \lambda}-\nabla ^{(0)}_{\rho}h^{\nu}{}_{\lambda} \right)-h^{\nu \rho}\left( \nabla ^{(0)\mu}h_{\rho \lambda}-\nabla ^{(0)}_{\rho}h^{\mu}{}_{\lambda} \right) \right] \\
D^{(2)} & =\frac{1}{8}h^{2}-\frac{1}{4}h_{\rho \sigma}h^{\rho \sigma}.
\end{align}$$

Then

$$\begin{align}
Q_{\xi}^{(1)\mu \nu} & =-\frac{1}{16\pi G}\left( A_{\xi}^{(1)\mu \nu}+\frac{1}{2}hA_{\xi}^{(0)\mu \nu} \right) \\
Q_{\xi}^{(2)\mu \nu} & =-\frac{1}{16\pi G}\left( A_{\xi}^{(2)\mu \nu}+\frac{1}{2}hA_{\xi}^{(1)\mu \nu}+D^{(2)}A_{\xi}^{(0)\mu \nu} \right).
\end{align}$$

For fixed $\xi^\mu$ and variations tangent to the solution space, the variation of the full generator in the boundary limit is

$$\begin{align}
\delta H_{\xi} & =\int _{\partial \Sigma}\mathrm{d}x\sqrt{ h^{(0)} }\tau _{\mu}n_{\nu}k^{\nu \mu}_{\xi}
\end{align}$$

here

$$\begin{align}
k_{\xi}^{\mu \nu} & =\delta Q_{\xi}^{\mu \nu}-2\xi ^{[\mu}\theta ^{\nu]}(\delta h;h) \\
 & =\delta Q_{\xi}^{(1)\mu \nu}+\delta Q_{\xi}^{(2)\mu \nu}-2\xi ^{[\mu}\theta ^{\nu]}(\delta h;h)+\mathcal O(h^2\delta h).
\end{align}$$

The two variations of the potential are

$$\begin{align}
\delta Q_{\xi}^{(1)\mu \nu} & =-\frac{1}{16\pi G}\left( \delta A_{\xi}^{(1)\mu \nu}+\frac{1}{2}\delta hA_{\xi}^{(0)\mu \nu} \right) \\
\delta Q_{\xi}^{(2)\mu \nu} & =-\frac{1}{16\pi G}\left( \delta A_{\xi}^{(2)\mu \nu}+\frac{1}{2}\delta hA_{\xi}^{(1)\mu \nu}+\frac{1}{2}h\delta A_{\xi}^{(1)\mu \nu}+\delta D^{(2)}A_{\xi}^{(0)\mu \nu} \right),
\end{align}$$

where

$$\begin{align}
\delta A_{\xi}^{(1)\mu \nu} & =-\delta h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}+\delta h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}+\xi ^{\rho}\left( \nabla ^{(0)\mu}\delta h^{\nu}{}_{\rho}-\nabla ^{(0)\nu}\delta h^{\mu}{}_{\rho} \right) \\
\delta A_{\xi}^{(2)\mu \nu} & =\left( \delta h^{\mu}{}_{\rho}h^{\rho \sigma}+h^{\mu}{}_{\rho}\delta h^{\rho \sigma} \right)\nabla ^{(0)}_{\sigma}\xi ^{\nu} -\left( \delta h^{\nu}{}_{\rho}h^{\rho \sigma}+h^{\nu}{}_{\rho}\delta h^{\rho \sigma} \right)\nabla ^{(0)}_{\sigma}\xi ^{\mu} \\
& +\xi ^{\lambda}\left[ \delta h^{\mu \rho}\left( \nabla ^{(0)\nu}h_{\rho \lambda}-\nabla ^{(0)}_{\rho}h^{\nu}{}_{\lambda} \right)+h^{\mu \rho}\left( \nabla ^{(0)\nu}\delta h_{\rho \lambda}-\nabla ^{(0)}_{\rho}\delta h^{\nu}{}_{\lambda} \right) \right. \\
& \left. -\delta h^{\nu \rho}\left( \nabla ^{(0)\mu}h_{\rho \lambda}-\nabla ^{(0)}_{\rho}h^{\mu}{}_{\lambda} \right)-h^{\nu \rho}\left( \nabla ^{(0)\mu}\delta h_{\rho \lambda}-\nabla ^{(0)}_{\rho}\delta h^{\mu}{}_{\lambda} \right) \right] \\
\delta D^{(2)} & =\frac{1}{4}h\delta h-\frac{1}{2}h_{\rho \sigma}\delta h^{\rho \sigma}.
\end{align}$$

For the Virasoro computation it is more convenient to write the leading part of the surface charge variation for a covariant perturbation $\displaystyle{\delta h_{\mu \nu}}$:

$$\begin{align}
k_{\xi}^{(0)\mu \nu}[\delta h] & =\frac{1}{16\pi G}\left[-\xi ^{\rho}\left( \nabla ^{(0)\mu}\delta h^{\nu}{}_{\rho}-\nabla ^{(0)\nu}\delta h^{\mu}{}_{\rho} \right)-\frac{1}{2}\delta h\left( \nabla ^{(0)\mu}\xi ^{\nu}-\nabla ^{(0)\nu}\xi ^{\mu} \right) \right. \\
& \qquad+\xi ^{\mu}\left( \nabla ^{(0)}_{\rho}\delta h^{\nu \rho}-\nabla ^{(0)\nu}\delta h \right)-\xi ^{\nu}\left( \nabla ^{(0)}_{\rho}\delta h^{\mu \rho}-\nabla ^{(0)\mu}\delta h \right) \\
& \left. \qquad-\delta h^{\nu \rho}\nabla ^{(0)}_{\rho}\xi ^{\mu}+\delta h^{\mu \rho}\nabla ^{(0)}_{\rho}\xi ^{\nu}\right].
\end{align}$$

In this index order $16\pi G\,\theta^\mu|_{h=0}=-V^\mu$, where $V^\mu=\nabla^{(0)}_\rho\delta h^{\mu\rho}-\nabla^{(0)\mu}\delta h$. Thus

$$\begin{align}
16\pi G\sqrt{h^{(0)}}\tau_\mu n_\nu k_\xi^{(0)\nu\mu} &=\delta(\sqrt{-g}A_\xi^{rt})+r(\xi^tV^r-\xi^rV^t).
\end{align}$$

For example, take $\xi=\partial_t$, $\zeta=\frac{r}{1+r^2}\partial_r$ and $\delta h_{\mu\nu}=\mathcal L_\zeta g^{(0)}_{\mu\nu}$. The two terms are $4r^2/(1+r^2)$ and $-4r^2/(1+r^2)$, respectively. Their sum vanishes at every radius, as required by $\mathcal L_\xi g^{(0)}=0$.

At the vacuum $k^{(1)}_\xi=\mathcal O(h\delta h)$ drops out. Pairing $k^{(0)}_\xi$ with $\mathcal L_\zeta g^{(0)}$ determines the central term of the vacuum-subtracted algebra. The field-dependent bracket requires the action of $\zeta$ away from the vacuum.

See [[Articles/Quantization in AdS/linearized gravity/reconsider the Noether charge|reconsider the Noether charge]] for more detailed discussion.
