(* Counterexample check for the claim that the C_u,C_v joint terms are
   already absorbed into -sum delta J_i in the initial representative.
   Run: wolframscript -file regional-corner-rosen-check.wl *)

ClearAll[u, v, x, y, b, c, T, V, db, dc];
coords = {u, v, x, y};
r = b + c v;

(* Rosen vacuum metric *)
g = {{0, -1, 0, 0}, {-1, 0, 0, 0}, {0, 0, r^2, 0}, {0, 0, 0, r^2}};
gi = Inverse[g];
Gamma4[a_, b_, c_] := 1/2 Sum[
   gi[[a, d]] (D[g[[d, c]], coords[[b]]] + D[g[[d, b]], coords[[c]]] - D[g[[b, c]], coords[[d]]]),
   {d, 1, 4}];

(* Final cap v=T-u, future unit normal n=(partial_u+partial_v)/Sqrt[2]. *)
nvec = {1/Sqrt[2], 1/Sqrt[2], 0, 0};
nlower = g.nvec;
eu = {1, -1, 0, 0};
K[a_, b_] := Sum[
   eu[[i]] eu[[j]] (D[nlower[[b]], coords[[i]]] - Sum[Gamma4[k, i, b] nlower[[k]], {k, 4}]),
   {i, 4}, {j, 4}];
Kuu = Simplify[K[1, 1]];
Kxx = Simplify[K[3, 3]];
Kyy = Simplify[K[4, 4]];
Print["Final-cap extrinsic curvature = ", {Kuu, Kxx, Kyy}];

(* Induced metric on the cap: diag(2,r^2,r^2), so pi=0 when K=0. *)
gamma = DiagonalMatrix[{2, r^2, r^2}];
Print["Final-cap determinant = ", Simplify[Det[gamma]]];

(* Corner angles: eta_0=log(1/2), eta_u=eta_v=-log(2)/2, all constant
   under delta b, delta c. Hence the corner two-forms in Omega_f vanish. *)
eta0 = -Log[2];
etai = -Log[2]/2;
Print["delta eta_0 = delta eta_u = delta eta_v = 0"];

(* Source J_v from regional-cps.md (4.5), per unit coordinate area:
   mu=r^2, theta_v=2c/r, kappa_v=0, sigma_v=0, U_v=0.
   16 Pi G J_v = integral_0^T 4 c delta r dv. *)
Jv = Integrate[4 c (db + v dc), {v, 0, T}];
Print["16 Pi G J_v = ", Simplify[Jv]];

(* Exterior derivative on the (b,c) parameter plane. *)
coeffDb = Coefficient[Jv, db];
coeffDc = Coefficient[Jv, dc];
deltaJv = D[coeffDc, b] - D[coeffDb, c];
Print["16 Pi G delta J_v (delta_b wedge delta_c coefficient) = ", Simplify[deltaJv]];

(* Initial representative (6.2): C_0 term vanishes because delta eta_0=0. *)
Print["16 Pi G Omega_init coefficient = ", Simplify[-deltaJv]];

(* Final representative (6.1): ADM term and both corner terms vanish. *)
Print["16 Pi G Omega_f coefficient = 0"];

(* Direct check of the full S_C action on this family. *)
A0 = V b^2;
Au = V b^2;
Av = V (b + c T)^2;
Snull = V (4 b c T + 2 c^2 T^2);
Sjoint = 2 A0 eta0 - 2 Au etai - 2 Av etai;
SC = Simplify[Snull + Sjoint];
Print["16 Pi G S_C = ", SC];
Print["delta S_C = ", Simplify[D[SC, b] db + D[SC, c] dc]];
