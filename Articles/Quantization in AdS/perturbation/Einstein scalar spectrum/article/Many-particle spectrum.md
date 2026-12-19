# The Energy of $\displaystyle{N}$ Scalar Particles in Global $\displaystyle{\mathrm{AdS}_3}$

## Abstract

We compute the first-order gravitational correction to the energies of $\displaystyle{N}$ identical scalar particles in global $\displaystyle{\mathrm{AdS}_3}$. At fixed particle number, free energy and angular momentum, the calculation reduces to diagonalizing a finite matrix. We give its entries in terms of the two-particle energies and work out the first excited states of zero angular momentum for arbitrary $\displaystyle{N}$. For primary states we obtain a lower bound on the energy correction. The bound is first attained at angular momentum $\displaystyle{|J|=2N(N-1)}$. We construct the states attaining the bound and count them at each angular momentum.

## Introduction

Suppose we put three scalar particles in the lowest energy state. To first order in Newton's constant the interaction energy is three times the interaction energy of two particles in the lowest state, since there are three pairs. Now excite one of the particles by two units of energy without changing its angular momentum. The same energy can be obtained by exciting two particles by one unit each, with opposite angular momenta. Which linear combinations of these two states have definite energy?

We consider Einstein gravity minimally coupled to a real scalar field, with the boundary conditions and mass prescription of the [two-particle calculation](<Two-particle spectrum.md>). The AdS radius is one. We denote the energy of one scalar particle at rest by $\displaystyle{\Delta>1}$ and subtract the energy of the vacuum. We fix the free quantum numbers as we take $\displaystyle{G\to0}$. By a primary we mean a state annihilated by both global lowering operators. Applying the global raising operators gives states with the same interaction energy, which we call descendants.

There is a second question suggested by the two-particle spectrum. For a two-particle primary state of given radial quantum number, the energy correction is independent of the angular momentum once its absolute value is at least four. Can we put every pair in an $\displaystyle{N}$-particle state in such a configuration simultaneously? In answering this question it is important that the angular momentum of a pair can have either sign, even when the total angular momentum is positive.

## The Interaction Hamiltonian

A scalar mode $\displaystyle{b^\dagger_{pq}\ket{0}}$ has energy $\displaystyle{\Delta+p+q}$ and angular momentum $\displaystyle{p-q}$, with $\displaystyle{p,q=0,1,\ldots}$. For $\displaystyle{N}$ particles of free energy $\displaystyle{E_0}$ and angular momentum $\displaystyle{J}$ we have

$$\begin{align}
P=\sum_{i=1}^N p_i&=\dfrac{E_0-N\Delta+J}{2},&
Q=\sum_{i=1}^N q_i&=\dfrac{E_0-N\Delta-J}{2}.
\end{align}$$

Thus $\displaystyle{P,Q}$ must be nonnegative integers. To obtain a basis, list the unordered sets of $\displaystyle{N}$ pairs $\displaystyle{(p_i,q_i)}$ satisfying these two equations, allowing repetitions.

In the two-particle calculation we have seen that after eliminating the cubic interaction in perturbation theory, the terms preserving the free energy and acting on scalar states are, up to a constant, of the forms $\displaystyle{b^\dagger b}$ and $\displaystyle{b^\dagger b^\dagger bb}$. The first term has already been included in $\displaystyle{\Delta}$. The two annihilation operators in the second term select a pair of particles. The other particles remain unchanged. Consequently

$$\begin{align}
H\big|_{N,P,Q}&=(N\Delta+P+Q)\mathbf1+G W_N+o(G),&
W_N&=\sum_{1\leqslant i<j\leqslant N}W_{ij},
\end{align}$$

where $\displaystyle{G W_{ij}}$ is the connected two-particle correction acting on particles $\displaystyle{i,j}$. This argument also applies when a state containing boundary gravitons or a different number of scalar particles has the same free energy. The vanishing of the corresponding matrix elements was derived before restricting to the scalar states.

For a pair, let $\displaystyle{k,l}$ denote the left and right excitation levels of its primary state. The eigenvalue of $\displaystyle{W_{ij}}$ is the same for this state and all its global descendants. We reproduce it here to make the calculation of the matrix independent of any radial integrations. With $\displaystyle{n=\min(k,l)}$, $\displaystyle{h=\Delta+n}$ and $\displaystyle{u_n=-4[\Delta^2+2n(2\Delta+n-1)]}$,

$$\begin{align}
g_{n,k-l}&=
\begin{cases}
\dfrac{2h-2}{2h-1}u_n-
\dfrac{2[h(h-1)+\Delta(\Delta-2)]^2}{(2h-3)(2h-1)(2h+1)},&k=l,\\[6pt]
u_n+\dfrac{(n+1)(n+2)(2\Delta+n-1)(2\Delta+n)}{(2h-1)(2h+1)(2h+3)},&|k-l|=2,\\[6pt]
u_n,&|k-l|\geqslant4 .
\end{cases}
\end{align}$$

Only $\displaystyle{k+l}$ even is allowed. For the lowest pair we use $\displaystyle{g_{0,0}=-2\Delta^2(8\Delta^2-2\Delta-7)/(4\Delta^2-1)}$, including at $\displaystyle{\Delta=3/2}$.

## Three Particles with Zero Angular Momentum

Let us first return to the example in the Introduction. We can carry out the calculation for any $\displaystyle{N\geqslant2}$ at once. For $\displaystyle{P=Q=1}$, either the same particle carries the two excitations or two different particles carry them. We take the two unnormalized states

$$\begin{align}
\ket A&=(b^\dagger_{00})^{N-1} b^\dagger_{11}\ket{0},&
\ket B&=(b^\dagger_{00})^{N-2}b^\dagger_{10}b^\dagger_{01}\ket{0} .
\end{align}$$

Their squared norms are $\displaystyle{(N-1)!}$ and $\displaystyle{(N-2)!}$, respectively. For a pair, the sum of the states $\displaystyle{(00,11)}$ and $\displaystyle{(10,01)}$ is a descendant of the lowest primary, and their difference is a primary with $\displaystyle{k=l=1}$. Hence the pair interaction acts as

$$\begin{align}
W_{12}\ket{00,11}&=g_{0,0}\ket{00,11}
+\dfrac{g_{1,0}-g_{0,0}}2(\ket{00,11}-\ket{10,01}),\\
W_{12}\ket{10,01}&=g_{0,0}\ket{10,01}
+\dfrac{g_{1,0}-g_{0,0}}2(\ket{10,01}-\ket{00,11}).
\end{align}$$

Here the pair states are symmetric. The pairs $\displaystyle{(00,00),(00,10),(00,01)}$ all belong to the lowest representation and give $\displaystyle{g_{0,0}}$. In $\displaystyle{\ket A}$ there are $\displaystyle{N-1}$ pairs of the first type in the displayed equations. In $\displaystyle{\ket B}$ there is only one pair of the second type. Therefore, writing the images of the basis vectors as columns, we find

$$\begin{align}
W_N&=\binom N2 g_{0,0}\mathbf1
+\dfrac{g_{1,0}-g_{0,0}}2
\begin{pmatrix}N-1&-1\\-(N-1)&1\end{pmatrix},\\
W_N(\ket A+(N-1)\ket B)&=\binom N2g_{0,0}(\ket A+(N-1)\ket B),\\
W_N(\ket A-\ket B)&=\left[\binom N2g_{0,0}+\dfrac N2(g_{1,0}-g_{0,0})\right](\ket A-\ket B).
\end{align}$$

Acting on the lowest $\displaystyle{N}$-particle state with the left and right raising operators gives the first linear combination. Both lowering operators annihilate the second. Notice that the two vectors are orthogonal with the norms given above.

For $\displaystyle{\Delta=2}$ and $\displaystyle{N=3}$ we have $\displaystyle{g_{0,0}=-56/5}$ and $\displaystyle{g_{1,0}=-1368/35}$. Consequently

$$\begin{align}
W_3&=\dfrac1{35}\begin{pmatrix}-2152&488\\976&-1664\end{pmatrix},\\
E_{\mathrm{descendant}}&=8-\dfrac{168}5G+o(G),&
E_{\mathrm{primary}}&=8-\dfrac{528}7G+o(G).
\end{align}$$

The primary has the lower energy. Keeping only the expectation value in the state with one radially excited particle would miss both energies.

## Matrix Elements for Arbitrary Particle Number

For higher excitations we need a way to change from the basis of single-particle modes to the primary states of any chosen pair and back. To do this we represent the states by polynomials. We use two independent variables $\displaystyle{z,w}$ and make the identification

$$\begin{align}
z^p w^q&\longleftrightarrow
\dfrac{b^\dagger_{pq}}{\sqrt{d_p d_q}}\ket{0},&
d_p&=\dfrac{(\Delta)_p}{p!}.
\end{align}$$

In these variables the left generators are

$$\begin{align}
L_1&=\partial_z,&L_0&=z\partial_z+\dfrac{\Delta}2,&
L_{-1}&=z^2\partial_z+\Delta z ,
\end{align}$$

and similarly for the right generators with $\displaystyle{w}$ in place of $\displaystyle{z}$. For example $\displaystyle{L_{-1}z^p=(\Delta+p)z^{p+1}}$ gives $\displaystyle{\sqrt{(p+1)(\Delta+p)}}$ in the normalized basis. An $\displaystyle{N}$-particle state is symmetric under simultaneous permutations of the pairs $\displaystyle{(z_i,w_i)}$. A product of creation operators corresponds to symmetrizing the product of the monomials. With the average over permutations, the Fock inner product is $\displaystyle{N!}$ times the tensor product inner product. Thus a sorted list containing $\displaystyle{n_{pq}}$ copies of each mode has squared norm

$$\begin{align}
\prod_{p,q}\dfrac{n_{pq}!}{(d_p d_q)^{n_{pq}}}.
\end{align}$$

Choose two entries of a list, say $\displaystyle{(p,q)}$ and $\displaystyle{(a-p,b-q)}$. For the left part of this pair the degree-$\displaystyle{k}$ primary is $\displaystyle{(z_2-z_1)^k}$, since $\displaystyle{(\partial_{z_1}+\partial_{z_2})(z_2-z_1)^k=0}$. Raise it to degree $\displaystyle{a}$ and expand,

$$\begin{align}
\left(z_1^2\partial_{z_1}+z_2^2\partial_{z_2}+\Delta(z_1+z_2)\right)^{a-k}(z_2-z_1)^k
&=\sum_{p=0}^a U^{(a)}_{pk} z_1^p z_2^{a-p}.
\end{align}$$

These columns have distinct Casimir eigenvalues, so the matrix is invertible. For example,

$$\begin{align}
U^{(1)}&=\begin{pmatrix}\Delta&1\\ \Delta&-1\end{pmatrix}.
\end{align}$$

The right part gives $\displaystyle{U^{(b)}}$. In the monomial basis the pair matrix is therefore

$$\begin{align}
W^{(a,b)}&=(U^{(a)}\otimes U^{(b)})\,
\mathrm{diag}_{k,l}\left(\dfrac{1+(-1)^{k+l}}{2}g_{\min(k,l),k-l}\right)
(U^{(a)}\otimes U^{(b)})^{-1}.
\end{align}$$

We set the diagonal entry to zero for odd $\displaystyle{k+l}$. This extends the pair operator to labelled particles by first symmetrizing the pair.

To obtain one column of $\displaystyle{W_N}$, take each of the $\displaystyle{\binom N2}$ pairs of positions in the input list. For every row $\displaystyle{(r,s)}$ of column $\displaystyle{(p,q)}$ of $\displaystyle{W^{(a,b)}}$, replace the two entries by $\displaystyle{(r,s),(a-r,b-s)}$ and sort the new list. Add the matrix entry to the row of this list. When several choices give the same list, their contributions add. This accounts for the occupation numbers without additional factorials. Indeed, the sum over the pairs commutes with symmetrization, so we can apply the sum to a single ordered product and symmetrize its image.

If $\displaystyle{\Gamma}$ is the diagonal matrix of the norms squared given above, the check on the matrix is $\displaystyle{\Gamma W_N=W_N^\dagger\Gamma}$. The eigenvalues $\displaystyle{\lambda}$ give the energies $\displaystyle{E_0+G\lambda+o(G)}$. If we want only the primary states, we first restrict to the simultaneous solutions of

$$\begin{align}
\sum_i\partial_{z_i}\Psi=\sum_i\partial_{w_i}\Psi&=0 .
\end{align}$$

These two equations are linear equations on the coefficients. For example the first derivative replaces one $\displaystyle{(p,q)}$ by $\displaystyle{(p-1,q)}$ with coefficient $\displaystyle{p}$ and sums over all positions. The pair sum preserves the common kernel since it commutes with the two total lowering operators.

The [Sage calculation](<einstein_scalar_spectrum.py>) takes $\displaystyle{\Delta,N,E_0,J}$ in this order. For rational $\displaystyle{\Delta}$ all entries are rational in this basis. From the parent directory of this note, run

```sh
sage -python article/einstein_scalar_spectrum.py 2 3 8 0
sage -python article/einstein_scalar_spectrum.py 2 3 8 0 --primary
```

The two basis vectors printed by the first command are $\displaystyle{\ket A/2,\ket B/2}$. The characteristic polynomial is $\displaystyle{(g+168/5)(g+528/7)}$. The second command keeps only the factor $\displaystyle{g+528/7}$.

## A Lower Bound on the Energy Correction

Consider an $\displaystyle{N}$-particle primary state with $\displaystyle{P\geqslant Q}$ and $\displaystyle{N\geqslant2}$. The case $\displaystyle{P<Q}$ follows by interchanging the two sets of variables. Denote the right Casimir of particles $\displaystyle{i,j}$ by $\displaystyle{\bar C_{ij}}$. Its eigenvalue on a pair with right primary level $\displaystyle{l}$ is $\displaystyle{C_l=(\Delta+l)(\Delta+l-1)}$. We can write the high positive angular momentum result for the pair as

$$\begin{align}
g_{l,k-l}&=4m^2-8C_l,\qquad k\geqslant l+4,\qquad m^2=\Delta(\Delta-2).
\end{align}$$

For every other allowed pair the energy correction is strictly larger than $\displaystyle{4m^2-8C_l}$. To see this, first consider $\displaystyle{k<l}$. Since $\displaystyle{C_k<C_l}$, the term $\displaystyle{4m^2-8C_k}$ is already larger, and the extra term for $\displaystyle{l=k+2}$ is positive. The extra term for $\displaystyle{k=l+2}$ is also positive. For $\displaystyle{k=l=0}$ the difference is

$$\begin{align}
g_{0,0}+4\Delta^2&=\dfrac{2\Delta^2(2\Delta+5)}{4\Delta^2-1}>0 .
\end{align}$$

For $\displaystyle{k=l=n\geqslant1}$, put $\displaystyle{C=C_n}$, $\displaystyle{h=\Delta+n}$. The difference multiplied by $\displaystyle{(2h-3)(2h-1)(2h+1)>0}$ is

$$\begin{align}
30C^2-20Cm^2-24C-2m^4+12m^2 .
\end{align}$$

At fixed $\displaystyle{C}$ this is a concave quadratic in $\displaystyle{m^2}$, and $\displaystyle{-1\leqslant m^2<C}$. The values at the two endpoints are $\displaystyle{30C^2-4C-14}$ and $\displaystyle{4C(2C-3)}$, both positive for $\displaystyle{C>2}$.

Now sum over pairs. Expanding the quadratic Casimir of the sum of the generators gives

$$\begin{align}
\sum_{i<j}\bar C_{ij}
&=\bar C_{\mathrm{total}}+(N-2)\sum_i\bar C_i\\
&=\left(\dfrac{N\Delta}2+Q\right)\left(\dfrac{N\Delta}2+Q-1\right)
+N(N-2)\dfrac\Delta2\left(\dfrac\Delta2-1\right).
\end{align}$$

In the second equality we have used the right primary condition. For any normalized primary state we therefore obtain

$$\begin{align}
\bra{\Psi}W_N\ket{\Psi}
&\geqslant 4m^2\binom N2-8\sum_{i<j}\bra{\Psi}\bar C_{ij}\ket{\Psi}\\
&=-2N(N-1)\Delta^2-8Q(N\Delta+Q-1)\equiv b_N(Q).
\end{align}$$

When is the equality attained? Let $\displaystyle{\mathsf P_{ij;k,l}}$ project onto the states generated from the pair primary $\displaystyle{(k,l)}$, leaving the other particles alone. In the labelled tensor product we have

$$\begin{align}
\bra{\Psi}W_N\ket{\Psi}-b_N(Q)
&=\sum_{i<j}\sum_{\substack{k+l\ \mathrm{even}\\ k\leqslant l+2}}
\left(g_{\min(k,l),k-l}-4m^2+8C_l\right)
\|\mathsf P_{ij;k,l}\Psi\|^2 .
\end{align}$$

All the coefficients in the sum are positive. Thus the bound is attained if and only if every pair has support only on $\displaystyle{k\geqslant l+4}$. In particular, we have not assumed that the Casimirs of two pairs sharing a particle commute. Any state satisfying these conditions is an eigenstate of $\displaystyle{W_N}$ with eigenvalue $\displaystyle{b_N(Q)}$.

## States Attaining the Bound at Finite Angular Momentum

### All Excitations Carry Positive Angular Momentum

Take $\displaystyle{Q=0}$. We want the left primary level of every pair to be at least four. For the pair $\displaystyle{i,j}$, a primary of level $\displaystyle{k}$ is proportional to $\displaystyle{(z_i-z_j)^k}$. Acting with the pair raising operator preserves divisibility by this factor, since

$$\begin{align}
(z_i^2\partial_{z_i}+z_j^2\partial_{z_j})(z_i-z_j)^k
&=k(z_i+z_j)(z_i-z_j)^k .
\end{align}$$

At fixed pair degree $\displaystyle{a}$ the descendants with $\displaystyle{k\geqslant r}$ span a space of dimension $\displaystyle{a-r+1}$ for $\displaystyle{0\leqslant r\leqslant a}$. This is exactly the dimension of the polynomials divisible by $\displaystyle{(z_i-z_j)^r}$. Thus the condition on one pair is precisely a fourth-order zero at $\displaystyle{z_i=z_j}$.

The different factors $\displaystyle{z_i-z_j}$ are distinct irreducible polynomials. Requiring these zeros for every pair gives

$$\begin{align}
\Psi(z)&=\prod_{i<j}(z_i-z_j)^4\,F(z).
\end{align}$$

The product is symmetric and annihilated by the total lowering operator. Hence $\displaystyle{F}$ can be any symmetric polynomial unchanged under $\displaystyle{z_i\to z_i+c}$ for all $\displaystyle{i}$. The least possible angular momentum is $\displaystyle{4\binom N2=2N(N-1)}$, for which $\displaystyle{F}$ is a constant. For $\displaystyle{N=2}$ this gives back the first spin-independent value of the two-particle energy correction.

For example, three scalar particles first attain the bound at $\displaystyle{J=12}$. At $\displaystyle{\Delta=2}$ the state and its energy are

$$\begin{align}
\Psi&=(z_1-z_2)^4(z_2-z_3)^4(z_3-z_1)^4,&
E&=18-48G+o(G).
\end{align}$$

One can check this example by running

```sh
sage -python article/einstein_scalar_spectrum.py 2 3 18 12 --primary
```

The root $\displaystyle{-48}$ has multiplicity one. The other two primary states at this energy and angular momentum have larger energy corrections.

### Excitations of Both Signs

For $\displaystyle{Q>0}$ a fourth-order zero alone no longer suffices. For example, if a pair has right primary level two, its left primary level must be at least six. We first construct a state which has just the required zeros.

Write $\displaystyle{Z_i=z_i-\sum_jz_j/N}$, and let $\displaystyle{U_Q}$ be the space of homogeneous polynomials of degree $\displaystyle{Q}$ in the centered variables, before symmetrization. Choose a real orthonormal basis $\displaystyle{f_\alpha}$ of this space with the single-particle norms given above. Define

$$\begin{align}
K_Q(z,w)&=\sum_\alpha f_\alpha(z)f_\alpha(w).
\end{align}$$

This polynomial is independent of the real orthonormal basis and is invariant under simultaneous permutations. For any chosen pair we can choose the basis to diagonalize its Casimir. Then each summand has the same left and right pair level. Multiplying by the fourth powers of all the differences increases the minimum left pair level by four for each pair. Therefore

$$\begin{align}
\Psi(z,w)&=\prod_{i<j}(z_i-z_j)^4 K_Q(z,w),\\
P&=2N(N-1)+Q,& J&=2N(N-1)
\end{align}$$

gives a state attaining the bound for every $\displaystyle{Q}$. For example $\displaystyle{K_0=1}$ and $\displaystyle{K_1=\Delta\sum_i Z_i(w_i-\sum_jw_j/N)}$.

We show in the Appendix that this is the unique state up to normalization at this angular momentum and that none occur at smaller positive angular momentum. More generally, if $\displaystyle{\kappa_N(P,Q)}$ counts independent primary states attaining the bound for $\displaystyle{P\geqslant Q}$, we find

$$\begin{align}
\sum_{P\geqslant Q\geqslant0}\kappa_N(P,Q)x^P y^Q
&=\dfrac{x^{2N(N-1)}}{\displaystyle\prod_{r=2}^N(1-x^r)
\prod_{a=1}^{N-1}(1-yx^a)} .
\end{align}$$

For instance, for three particles and $\displaystyle{Q=0}$ the additional angular momentum is of the form $\displaystyle{2m_2+3m_3}$ with $\displaystyle{m_2,m_3\geqslant0}$. At $\displaystyle{J=13}$ there is no state attaining the bound, although it is attained at $\displaystyle{J=12}$ and $\displaystyle{J=14}$. The first value of the angular momentum is therefore insufficient to determine the multiplicity at higher spins.

## Comparison with the Large Angular Momentum Spectrum

For $\displaystyle{J\geqslant0}$ the energy of the states just constructed satisfies

$$\begin{align}
E-J&=N\Delta+2Q-2G N(N-1)\Delta^2-8G Q(N\Delta+Q-1)+o(G).
\end{align}$$

It is useful to compare this with the large-spin multi-twist spectrum discussed by [Maxfield, Sec. 3.2, Eqs. (3.4) and (3.6)](https://arxiv.org/html/1906.04416#S3.SS2). Interchanging the two chiralities when necessary, write the smaller conformal weight in terms of a parameter $\displaystyle{\alpha}$,

$$\begin{align}
h(\alpha)&=\alpha(b+b^{-1}-\alpha)=\dfrac{\Delta}{2},&
c&=1+6(b+b^{-1})^2 .
\end{align}$$

The large-spin prediction for this weight is $\displaystyle{h(N\alpha+Qb)}$ in the range $\displaystyle{N\alpha+Qb<(b+b^{-1})/2}$. This condition holds at fixed $\displaystyle{N,\Delta,Q}$ for sufficiently small positive $\displaystyle{b}$ on the small root for $\displaystyle{\alpha}$. We have $\displaystyle{\alpha=b\Delta/2+\mathcal O(b^3)}$ and $\displaystyle{b^2=4G+\mathcal O(G^2)}$ from $\displaystyle{c=3/(2G)+\mathcal O(1)}$. Thus

$$\begin{align}
2h(N\alpha+Qb)
&=N\Delta+2Q+2Q(1-Q)b^2-4NQ\alpha b-2N(N-1)\alpha^2\\
&=N\Delta+2Q+G b_N(Q)+\mathcal O(G^2).
\end{align}$$

The multiplicities can also be compared. At fixed $\displaystyle{Q}$, the coefficient of $\displaystyle{y^Q}$ in the second product of inverse factors in the generating function tends to $\displaystyle{\binom{Q+N-2}{Q}}$ as $\displaystyle{x\to1}$. The first product of inverse factors behaves as $\displaystyle{1/[N!(1-x)^{N-1}]}$. Summing the multiplicities up to spin $\displaystyle{L}$ gives an additional factor $\displaystyle{1/(1-x)}$, so the pole at one determines the leading term,

$$\begin{align}
\sum_{J=0}^L\kappa_N(J+Q,Q)
&\sim\binom{Q+N-2}{Q}\dfrac{L^{N-1}}{(N-1)!N!}.
\end{align}$$

This agrees with the leading cumulative count of the large-spin primaries. The bulk calculation gives the first angular momentum and the multiplicity at each finite spin for the order-$\displaystyle{G}$ coefficient. We have taken the perturbative expansion at fixed quantum numbers. Neither the bound nor its degeneracy has been shown to persist at higher orders.

## Appendix. Counting the States Attaining the Bound

Every state attaining the bound is divisible by $\displaystyle{\prod_{i<j}(z_i-z_j)^4}$. After dividing by this product, the remaining polynomial $\displaystyle{F(z,w)}$ is homogeneous of degrees $\displaystyle{p=P-2N(N-1)}$ and $\displaystyle{Q}$ and is annihilated by both total lowering operators. We may therefore write

$$\begin{align}
F(z,w)&=\sum_\alpha (A f_\alpha)(z)f_\alpha(w),&
A&:U_Q\longrightarrow U_p .
\end{align}$$

This defines a linear map by its action on the real orthonormal basis and complex linear extension. A change of real orthonormal basis leaves the map unchanged.

For a fixed pair, take the basis to diagonalize its right Casimir. If $\displaystyle{f_\alpha}$ has pair level $\displaystyle{l}$, the coefficient multiplying it in the original state must be divisible by $\displaystyle{(z_i-z_j)^{l+4}}$. Exactly four factors were removed for this pair. Using the characterization of pair levels by divisibility in the text, we conclude that for every $\displaystyle{i,j}$ and $\displaystyle{0\leqslant r\leqslant Q}$,

$$\begin{align}
A\left((z_i-z_j)^r U_{Q-r}\right)
&\subseteq (z_i-z_j)^r U_{p-r}.
\end{align}$$

We take $\displaystyle{U_d=0}$ for $\displaystyle{d<0}$. Conversely these conditions on $\displaystyle{A}$ imply all the pair inequalities. Symmetry of the state requires $\displaystyle{A}$ to commute with permutations.

To solve these conditions, choose $\displaystyle{N-1}$ independent linear coordinates $\displaystyle{u_1,\ldots,u_{N-1}}$ on $\displaystyle{\sum_i Z_i=0}$. A linear map on homogeneous polynomials of degree $\displaystyle{Q}$ can be written uniquely as

$$\begin{align}
(Af)(Z)&=\sum_{\sum_i n_i=Q}a_{n_1\cdots n_{N-1}}(Z)
\partial_{u_1}^{n_1}\cdots\partial_{u_{N-1}}^{n_{N-1}}f .
\end{align}$$

Indeed, applying it to $\displaystyle{\prod_i u_i^{n_i}}$ recovers the corresponding coefficient times $\displaystyle{\prod_i n_i!}$. For a chosen pair take $\displaystyle{u_1=Z_i-Z_j}$. The condition above says precisely that each coefficient is divisible by $\displaystyle{u_1^{n_1}}$.

Consider the following $\displaystyle{N-1}$ directions tangent to the centered plane,

$$\begin{align}
Z_i^{(a)}&=Z_i^a-\dfrac1N\sum_j Z_j^a,\qquad a=1,\ldots,N-1 .
\end{align}$$

Their components normal to $\displaystyle{Z_i=Z_j}$ are divisible by $\displaystyle{Z_i-Z_j}$ since $\displaystyle{Z_i^{(a)}-Z_j^{(a)}=Z_i^a-Z_j^a}$. Hence taking $\displaystyle{Q}$ derivatives in these directions with the coefficients outside the derivatives gives maps with the required property. For $\displaystyle{\sum_a\nu_a=Q}$ these maps can equivalently be obtained by extracting the coefficient of $\displaystyle{\prod_a t_a^{\nu_a}}$ in

$$\begin{align}
f\left(\sum_{a=1}^{N-1}t_a Z^{(a)}\right).
\end{align}$$

We show that all the maps are obtained in this way with polynomial coefficients. Adjoining the constant column $\displaystyle{(1,\ldots,1)}$ to the directions gives a determinant equal, up to sign, to $\displaystyle{\prod_{i<j}(Z_i-Z_j)}$ by column subtraction in the Vandermonde determinant. Away from coincident points the directions are independent. Expanding the derivatives in these directions can therefore introduce only powers of the differences in the denominators.

Fix one difference $\displaystyle{u_1=Z_i-Z_j}$ and keep the others nonzero. Divide the first component of each direction by $\displaystyle{u_1}$. The resulting determinant is nonzero also at $\displaystyle{u_1=0}$, since the original determinant contains just one factor of $\displaystyle{u_1}$. In transforming the order-$\displaystyle{Q}$ derivatives to this basis the corresponding coefficients are $\displaystyle{a_{n_1\cdots n_{N-1}}/u_1^{n_1}}$, which are regular by the divisibility condition. Thus this difference cannot remain in a reduced denominator. Repeating the argument for every pair removes all possible factors. This proves polynomiality also where several particles coincide.

Finally these directions transform in the same way as the coordinates under permutations. Uniqueness of the expansion implies that its polynomial coefficients are symmetric. In the centered variables the elementary symmetric polynomials $\displaystyle{e_2,\ldots,e_N}$ freely generate them. We obtain a basis by taking the coefficients of $\displaystyle{\prod_a t_a^{\nu_a}}$ in

$$\begin{align}
\prod_{i<j}(z_i-z_j)^4
\prod_{r=2}^N e_r(Z)^{m_r}\,
K_Q\left(\sum_{a=1}^{N-1}t_a Z^{(a)},w\right).
\end{align}$$

The degrees satisfy

$$\begin{align}
Q&=\sum_{a=1}^{N-1}\nu_a,&
P&=2N(N-1)+\sum_{a=1}^{N-1}a\nu_a+\sum_{r=2}^N r m_r .
\end{align}$$

Summing over all nonnegative integers $\displaystyle{m_r,\nu_a}$ gives the generating function in the text. In particular, $\displaystyle{P-Q\geqslant2N(N-1)}$, with equality only for $\displaystyle{\nu_1=Q}$ and all other integers zero.
