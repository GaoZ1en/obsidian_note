(* Reproducible checks for README equations (2.1)-(2.4).
   Signature (-+++), ds^2 = -2 A du dv + h_ab dx^a dx^b,
   k_i = Partial_i h / 2, theta_i = tr(h^-1 k_i), a = Log A.
   Run: wolframscript -file double-null-ricci.wl *)

ClearAll[u, v, x, y, A0, f0, c0, h0];
coords = {u, v, x, y};
A = A0[u, v, x, y];
f = f0[u, v, x, y];
c = c0[u, v, x, y];
h = h0[u, v, x, y];

metric = {{0, -A, 0, 0}, {-A, 0, 0, 0}, {0, 0, f, c}, {0, 0, c, h}};
inverse = Inverse[metric];

Gamma4[a_, b_, c_] := 1/2 Sum[
  inverse[[a, d]] (D[metric[[d, c]], coords[[b]]] +
      D[metric[[d, b]], coords[[c]]] - D[metric[[b, c]], coords[[d]]]),
  {d, 1, 4}];

Ricci[a_, b_] := Sum[
  D[Gamma4[c, a, b], coords[[c]]] - D[Gamma4[c, a, c], coords[[b]]] +
    Sum[Gamma4[c, c, d] Gamma4[d, a, b] - Gamma4[c, b, d] Gamma4[d, a, c], {d, 1, 4}],
  {c, 1, 4}];

H = {{f, c}, {c, h}};
Hi = Inverse[H];
Gamma2[a_, b_, c_] := 1/2 Sum[
  Hi[[a, d]] (D[H[[d, c]], coords[[b + 2]]] +
      D[H[[d, b]], coords[[c + 2]]] - D[H[[b, c]], coords[[d + 2]]]),
  {d, 1, 2}];

Ricci2[a_, b_] := Sum[
  D[Gamma2[c, a, b], coords[[c + 2]]] - D[Gamma2[c, a, c], coords[[b + 2]]] +
    Sum[Gamma2[c, c, d] Gamma2[d, a, b] - Gamma2[c, b, d] Gamma2[d, a, c], {d, 1, 2}],
  {c, 1, 2}];

ku = D[H, u]/2;
kv = D[H, v]/2;
Ku = Hi.ku;
Kv = Hi.kv;
thetaU = Tr[Ku];
thetaV = Tr[Kv];
kappaU = D[Log[A], u];
kappaV = D[Log[A], v];

(* Covariant derivative of partial_u h, used in R_ua. *)
covDU[i_, j_, k_] := D[D[H, u][[i, j]], coords[[k + 2]]] -
  Sum[Gamma2[d, k, i] D[H, u][[d, j]] + Gamma2[d, k, j] D[H, u][[i, d]], {d, 1, 2}];

RuaTarget[a_] := 1/2 Sum[
    Hi[[b, c]] (covDU[a, b, c] - covDU[b, c, a]), {b, 1, 2}, {c, 1, 2}] -
  1/2 D[kappaU, coords[[a + 2]]] + thetaU/2 D[Log[A], coords[[a + 2]]];

lapA = Sum[
  D[Sqrt[Det[H]] Hi[[a, b]] D[A, coords[[b + 2]]], coords[[a + 2]]],
  {a, 1, 2}, {b, 1, 2}]/Sqrt[Det[H]];

RuvTarget = lapA/2 - D[Log[A], u, v] - D[thetaU, v] - Tr[Ku.Kv];

HessLogA[a_, b_] := D[D[Log[A], coords[[a + 2]]], coords[[b + 2]]] -
  Sum[Gamma2[d, b, a] D[Log[A], coords[[d + 2]]], {d, 1, 2}];

RabTarget[a_, b_] := Ricci2[a, b] - HessLogA[a, b] -
  1/2 D[Log[A], coords[[a + 2]]] D[Log[A], coords[[b + 2]]] +
  (D[kv[[a, b]], u] + D[ku[[a, b]], v] + thetaU kv[[a, b]] +
      thetaV ku[[a, b]] - 2 (ku.Hi.kv + kv.Hi.ku)[[a, b]])/A;

checks = <|
  "Ruu" -> Simplify[Ricci[1, 1] - (-D[thetaU, u] - Tr[Ku.Ku] + kappaU thetaU)],
  "Rvv" -> Simplify[Ricci[2, 2] - (-D[thetaV, v] - Tr[Kv.Kv] + kappaV thetaV)],
  "Rux" -> Simplify[Ricci[1, 3] - RuaTarget[1]],
  "Ruy" -> Simplify[Ricci[1, 4] - RuaTarget[2]],
  "Ruv" -> Simplify[Ricci[1, 2] - RuvTarget],
  "Rxx" -> Simplify[Ricci[3, 3] - RabTarget[1, 1]],
  "Rxy" -> Simplify[Ricci[3, 4] - RabTarget[1, 2]],
  "Ryy" -> Simplify[Ricci[4, 4] - RabTarget[2, 2]]
|>;

Print["Residuals for README (2.1)-(2.4):"];
Print[checks];
Print["AllZero = ", SameQ[Values[checks], {0, 0, 0, 0, 0, 0, 0, 0}]];

(* Minkowski in spherical double-null coordinates: A=1, r=(v-u)/Sqrt[2],
   h=r^2 dOmega^2. This checks R_uv=-partial_v theta_u-Ku:Kv=0. *)
r = (v - u)/Sqrt[2];
ru = D[r, u]; rv = D[r, v];
thetaMink = 2 ru/r;
KuKvMink = 2 ru rv/r^2;
Print["Minkowski R_uv residual = ", Simplify[-D[thetaMink, v] - KuKvMink]];

(* The Wronskian reduction in README (5.1) is an exterior-form identity;
   it is recorded in verification.md rather than using commutative symbols here. *)
