(* Checks for regional-cps.md. Run with:
   wolframscript -file regional-geometry.wl *)

(* 1. General one-shift double-null metric. *)
ClearAll[a, f, c, h, p, q];
qmetric = {{f, c}, {c, h}};
U = {p, q};
coframe = {{1, 0, 0, 0}, {0, 1, 0, 0}, {0, -p, 1, 0}, {0, -q, 0, 1}};
nullblock = {{0, -a}, {-a, 0}};
thetaMetric = ArrayFlatten[{{nullblock, 0}, {0, qmetric}}];
coordMetric = Transpose[coframe].thetaMetric.coframe;
coordInverse = Simplify[Inverse[coframe].Inverse[thetaMetric].Inverse[Transpose[coframe]]];
inverseResidual = Simplify[coordMetric.coordInverse - IdentityMatrix[4]];
Print["g^{uu} = ", Simplify[coordInverse[[1, 1]]]];
Print["g^{vv} = ", Simplify[coordInverse [[2, 2]]]];
Print["inverse residual zero = ", inverseResidual == ConstantArray[0, {4, 4}]];

(* 2. Horizontal rotation generator on a flat cut. *)
x = x0; y = y0;
divRotation = D[-y, x] + D[x, y];
Print["rotation divergence = ", divRotation];

(* 3. Minkowski finite-region area scheme. *)
R = R0; T = T0; G = G0;
areaDifference = 4 Pi ((R + T)^2 + (R - T)^2 - 2 R^2);
Print["area difference = ", Simplify[areaDifference]];
Print["(area difference)/(8 Pi G) = ", Simplify[areaDifference/(8 Pi G)]];

(* 4. Corner brackets following Omega = delta mu wedge delta eta/(8 Pi G).
   In coordinates (mu,eta), Omega has matrix {{0,c},{-c,0}} and the Poisson
   matrix is its inverse, so {mu,eta}=-1/c. *)
c = 1/(8 Pi G);
omegaMat = {{0, c}, {-c, 0}};
poissonMat = Inverse[omegaMat];
Print["corner bracket {mu,eta} = ", Simplify[poissonMat[[1, 2]]]];
Print["symplectic/Poisson product = ", Simplify[omegaMat.poissonMat]];

(* 5. Nonzero-shear vacuum Raychaudhuri check for (5.4). *)
u = u0;
qVac = DiagonalMatrix[{(1 + u)^2, (1 - u)^2}];
muVac = Sqrt[Det[qVac]];
thetaVac = D[Log[muVac], u];
sigmaMixedVac = Inverse[qVac].D[qVac, u]/2 - thetaVac IdentityMatrix[2]/2;
rayResidual = Simplify[D[thetaVac, u] + thetaVac^2/2 + Tr[sigmaMixedVac.sigmaMixedVac]];
Print["nonzero-shear Raychaudhuri residual = ", rayResidual];

(* 6. Linearized one-form Lie derivative: delta k enters exactly once. *)
x = x0; y = y0;
omega = {1, 0}; deltaU = {h[y], 0};
(* (L_{delta U} omega)_A = delta U^B partial_B omega_A + omega_B partial_A delta U^B. *)
linearizedOneForm = Table[
  Sum[deltaU[[b]] D[omega[[a]], {x, y}[[b]]] + omega[[b]] D[deltaU[[b]], {x, y}[[a]]], {b, 2}],
  {a, 2}];
Print["linearized one-form Lie derivative = ", linearizedOneForm];
Print["expected = ", {0, D[h[y], y]}];
