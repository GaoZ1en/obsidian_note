# AGENTS.md — Quantization in AdS

Keep topic folders distinct, exploratory calculations with their topics, and manuscript structures intact. Keep the project index accurate and notation consistent across related notes.

## Formulation Discipline

- Audit the formulation when a problem accumulates ad hoc repairs, model-specific exceptions, or circular definitions. Test whether the question or basic object is wrong before adding machinery, and prefer the least structured formulation that resolves the concrete obstruction; do not escalate abstraction for novelty or generality alone.

## CPS Convention Anchors

`perturbation/formalism.md` is the reference for CPS, charges, free-field quantization, and perturbation theory. Key conventions:

- Spacetime signature is $\displaystyle{(-,+,+,\dots)}$, with Cauchy surfaces $\displaystyle{\Sigma_i,\Sigma_f}$ and spatial boundary $\displaystyle{\Gamma}$.
- The action retains the boundary Lagrangian. Allowed boundary conditions make the action finite and the variational problem well-defined.
- The integrated pre-symplectic potential retains the $\displaystyle{\partial\Sigma}$ corner contribution. Terms on $\displaystyle{\Gamma}$ vanish on allowed variations or are integrated by parts to the corner.
- Use pre-phase space before quotienting gauge degeneracies and physical phase space after the quotient.
- Define a symmetry through the off-shell identity for $\displaystyle{X_\lambda\cdot\delta S}$; do not use the equations of motion in this step. The generator is $\displaystyle{H_\lambda=X_\lambda\cdot\theta-\alpha_\lambda}$.
- Normalize physical positive-frequency modes with the integrated symplectic form before expanding the field.
- With $\displaystyle{\{a^\dagger,a\}=i}$, use $\displaystyle{[\mathcal O_1,\mathcal O_2]=i\{\mathcal O_1,\mathcal O_2\}_{\mathrm P}}$, hence $\displaystyle{[a,a^\dagger]=1}$.
- Preserve the formalism note's field, mode, Green-function, and Hamiltonian notation. Do not introduce parallel concepts or symbols without necessity.

For interacting theory, use the formalism note's finite-time Dyson/OFPT construction and its separate asymptotically flat and AdS endpoints; do not infer an ordinary global-AdS in/out S-matrix.
