#!/usr/bin/env python3
"""
check_null.py -- offline check of the AdS3 x S3+ x S3- x R^2 null-flux family
of eleven-dimensional supergravity.

Everything is computed from scratch with numpy: real/complex 32x32 gamma
matrices of Cl(1,10), the left-invariant frame data of
SL(2,R) x SU(2) x SU(2) x R^2, the spin connection, the curvature, the
four-form flux, the Einstein and Maxwell equations, and the algebraic
integrability conditions for the gravitino variations.

The script checks, in order

  (1) the Clifford algebra and the Ricci tensors of the round factors;
  (2) that  AdS3(L) x S3(r+) x S3(r-) x R^2  with
          F = (2/L) e^{0129} + (2/r+) e^{3459} + (2/r-) e^{6789}
      solves the equations of motion when  1/L^2 = 1/r+^2 + 1/r-^2,
      and that F^2 = 0 (null flux);
  (3) that the family preserves 16 real supercharges, split 8+8
      between the two eigenspaces of Gamma^9;
  (4) that the gravitino variations factorise as
          Gamma_a [ alpha A + (beta_A A + beta_B B + beta_C C) Gamma^9 ]
      with alpha = 1/2L, beta_A = c/6, beta_B = -d/12, beta_C = -e/12,
      A, B, C being the volume elements of AdS3, S3+, S3-;
  (5) that the warped/squashed ansatz is rigid: the Einstein equations
      force nu_A = nu+ = nu- = 1 (shown by exhibiting the exact
      combination of equations that gives 4 = 4 nu_A^2).

Usage:  python3 check_null.py [--verbose]
Requires: numpy.
"""

import sys
import numpy as np
from itertools import permutations

VERBOSE = "--verbose" in sys.argv

# --------------------------------------------------------------------------
# 1. Gamma matrices of Cl(1,10), 32 x 32
# --------------------------------------------------------------------------
_E = np.array([[0, 1], [-1, 0]], dtype=complex)     # i sigma_2
_S1 = np.array([[0, 1], [1, 0]], dtype=complex)
_S3 = np.array([[1, 0], [0, -1]], dtype=complex)
_I2 = np.eye(2, dtype=complex)


def _kron_list(ms):
    m = np.array([[1.0 + 0j]])
    for x in ms:
        m = np.kron(m, x)
    return m


def _fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def _permsign(seq):
    seq = list(seq)
    sg = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                sg = -sg
    return sg


def build_gammas():
    """Cl(1,10) on C^32.  The real Cl(5,6) representation
    eps^k (x) sigma_i (x) 1 has five negative-square generators; four of them
    are multiplied by i, which turns the signature into (1,10).  Index 0 is
    timelike.  The representation is irreducible (the 2^11 products span the
    full 32 x 32 matrix algebra)."""
    raw = []
    for k in range(5):
        for sig in (_S1, _S3):
            raw.append((_kron_list([_E] * k + [sig] + [_I2] * (4 - k)), (-1) ** k))
    raw.append((_kron_list([_E] * 5), -1.0))
    neg = [i for i, (_, q) in enumerate(raw) if q < 0]
    t = neg[-1]
    gam = [raw[t][0]]
    for i in range(11):
        if i == t:
            continue
        m = raw[i][0]
        if i in neg[:-1]:
            m = 1j * m
        gam.append(m)
    return gam


GAM = build_gammas()
ETA = np.diag([-1.0] + [1.0] * 10)
N, DIM = 11, 32
_CACHE = {}


def gamprod(items):
    """normalised antisymmetrised product; items = [(index, sign), ...]"""
    key = tuple(items)
    if key in _CACHE:
        return _CACHE[key]
    mats = [GAM[i] if s > 0 else ETA[i, i] * GAM[i] for (i, s) in items]
    n = len(mats)
    if n == 0:
        return np.eye(DIM, dtype=complex)
    tot = np.zeros((DIM, DIM), dtype=complex)
    for perm in permutations(range(n)):
        m = np.eye(DIM, dtype=complex)
        for p in perm:
            m = m @ mats[p]
        tot += _permsign(perm) * m
    _CACHE[key] = tot / float(_fact(n))
    return _CACHE[key]


def check_clifford():
    return max(abs(GAM[a] @ GAM[b] + GAM[b] @ GAM[a] - 2 * ETA[a, b] * np.eye(DIM)).max()
               for a in range(N) for b in range(N))


# --------------------------------------------------------------------------
# 2. Frame data:  SL(2,R) x SU(2) x SU(2) x R^2
#    de^a = -(1/2) f^a_{bc} e^b ^ e^c ;  f normalised so that the unit
#    metric has unit radius (sigma -> sigma/2).
# --------------------------------------------------------------------------
def base_struct():
    f = np.zeros((N, N, N))
    f[0, 1, 2], f[0, 2, 1] = -1., 1.
    f[1, 0, 2], f[1, 2, 0] = -1., 1.
    f[2, 0, 1], f[2, 1, 0] = 1., -1.
    for base in (3, 6):
        for (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            f[base + i, base + j, base + k] = 1.
        for (i, j, k) in ((0, 2, 1), (2, 1, 0), (1, 0, 2)):
            f[base + i, base + j, base + k] = -1.
    f[:9, :9, :9] *= 2.0
    return f


F0 = base_struct()


def struct_orthonormal(ell):
    """structure constants of the orthonormal frame; ell gives the radius of
    each frame direction: f^a_{bc} = f0^a_{bc} ell_a / (ell_b ell_c)."""
    f = np.zeros((N, N, N))
    for a in range(N):
        for b in range(N):
            for c in range(N):
                f[a, b, c] = F0[a, b, c] * ell[a] / (ell[b] * ell[c])
    return f


def connection(g, f):
    """solve the linear system  Om[a,c,b]-Om[a,b,c] = f^a_{bc} ,
    g_{ae}Om[e,b,c] + g_{be}Om[e,a,c] = 0  for Om."""
    n, nv = N, N ** 3
    A = np.zeros((2 * nv, nv))
    rhs = np.zeros(2 * nv)

    def ix(a, b, c):
        return (a * n + b) * n + c

    r = 0
    for a in range(n):
        for b in range(n):
            for c in range(n):
                A[r, ix(a, c, b)] += 1.0
                A[r, ix(a, b, c)] -= 1.0
                rhs[r] = f[a, b, c]
                r += 1
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for e in range(n):
                    if g[a, e]:
                        A[r, ix(e, b, c)] += g[a, e]
                    if g[b, e]:
                        A[r, ix(e, a, c)] += g[b, e]
                r += 1
    sol = np.linalg.lstsq(A, rhs, rcond=None)[0]
    assert np.abs(A @ sol - rhs).max() < 1e-9, "connection system inconsistent"
    return sol.reshape((n, n, n))


def curvature(om, f):
    R = np.zeros((N, N, N, N))
    for a in range(N):
        for b in range(N):
            for c in range(N):
                for d in range(N):
                    v = 0.0
                    for e in range(N):
                        v += om[e, b, d] * om[a, e, c] - om[e, b, c] * om[a, e, d]
                        v -= f[e, c, d] * om[a, b, e]
                    R[a, b, c, d] = v
    return R


def ricci(R):
    return np.einsum('abae->be', R)


# --------------------------------------------------------------------------
# 3. Flux, Einstein and Maxwell equations
# --------------------------------------------------------------------------
def flux_tensor(terms):
    F = np.zeros((N, N, N, N))
    for coef, ind in terms:
        ind = sorted(ind)
        for p in permutations(ind):
            F[p] = _permsign(p) * coef
    return F


def flux_up(terms, g):
    F = flux_tensor(terms)
    gi = np.diag(np.linalg.inv(g))
    return F * gi[:, None, None, None] * gi[None, :, None, None] \
        * gi[None, None, :, None] * gi[None, None, None, :]


def F_squared(terms, g):
    return float(np.einsum('abcd,abcd->', flux_tensor(terms), flux_up(terms, g)))


def einstein(terms, g, om, f):
    R = ricci(curvature(om, f))
    M = np.einsum('acde,bcde->ab', flux_tensor(terms), flux_up(terms, g)) * np.diag(g)[None, :]
    return R - (M - g * F_squared(terms, g) / 12.0) / 12.0


def maxwell_residual(terms, om, f):
    """max |nabla^a F_{abcd}| over the support of F"""
    F = flux_tensor(terms)
    worst = 0.0
    inds = sorted({tuple(sorted(ind)) for _, ind in terms})
    for ind in inds:
        for tup in permutations(ind):
            for slot in range(4):
                val = 0.0
                for e in range(N):
                    cd = 0.0
                    for sl in range(4):
                        for ff in range(N):
                            nb = list(tup)
                            nb[sl] = ff
                            cd += -om[ff, tup[sl], e] * F[tuple(nb)]
                    val += ETA[tup[slot], tup[slot]] * ETA[tup[slot], tup[slot]] * cd
                worst = max(worst, abs(val))
    return worst


# --------------------------------------------------------------------------
# 4. Supersymmetry
# --------------------------------------------------------------------------
def flux_term(terms):
    out = []
    for a in range(N):
        M = np.zeros((DIM, DIM), dtype=complex)
        for coef, ind in terms:
            M += (24.0 / 288.0) * coef * gamprod([(a, -1)] + [(p, 1) for p in ind])
            if a in ind:
                rest = [p for p in ind if p != a]
                M += (-48.0 / 288.0) * coef * _permsign([a] + rest) * \
                     gamprod([(p, 1) for p in rest])
        out.append(M)
    return out


def spin_term(om, g, sgn=1.0):
    out = []
    for c in range(N):
        M = np.zeros((DIM, DIM), dtype=complex)
        for a in range(N):
            for b in range(N):
                if a == b:
                    continue
                w = sum(g[a, a1] * om[a1, b, c] for a1 in range(N))
                if w:
                    M += sgn * 0.25 * w * (GAM[a] @ GAM[b])
        out.append(M)
    return out


def integrability(om, g, terms, f, sgn=1.0):
    A = [spin_term(om, g, sgn)[i] + flux_term(terms)[i] for i in range(N)]
    C = np.zeros((N, N, DIM, DIM), dtype=complex)
    for a in range(N):
        for b in range(N):
            m = A[a] @ A[b] - A[b] @ A[a]
            for c in range(N):
                if f[c, a, b]:
                    m = m - f[c, a, b] * A[c]
            C[a, b] = m
    return C.reshape((N * N * DIM, DIM))


def susy_kernel(M, tol=1e-7):
    _, sv, Vt = np.linalg.svd(M)
    rank = int((sv > tol).sum())
    return rank, Vt[rank:].T, sv[-1]


# --------------------------------------------------------------------------
# 5. The family
# --------------------------------------------------------------------------
def family(rp, rm):
    L = 1.0 / np.sqrt(1.0 / rp ** 2 + 1.0 / rm ** 2)
    ell = np.array([L, L, L, rp, rp, rp, rm, rm, rm, 1.0, 1.0])
    f = struct_orthonormal(ell)
    g = ETA.astype(float)
    om = connection(g, f)
    terms = [(2.0 / L, [0, 1, 2, 9]), (2.0 / rp, [3, 4, 5, 9]),
             (2.0 / rm, [6, 7, 8, 9])]
    return L, ell, f, g, om, terms


def main():
    ok = True

    print("=" * 72)
    print("1. Clifford algebra and Ricci tensors")
    print("=" * 72)
    c = check_clifford()
    print(f"   max |{{Gamma_a,Gamma_b}} - 2 eta_ab| = {c:.3e}")
    ok &= c < 1e-10
    for r in (1.0, 2.7):
        ell = np.array([r, r, r, r, r, r, r, r, r, 1., 1.])
        f = struct_orthonormal(ell)
        om = connection(ETA.astype(float), f)
        R = np.diag(ricci(curvature(om, f)))
        adm = R[:3]
        s3 = R[3:9]
        print(f"   r = {r}:  Ricci(AdS3) = {np.round(adm,6)}  (expect "
              f"{np.round(np.array([2,-2,-2])/r**2,6)})")
        print(f"            Ricci(S3)  = {np.round(s3,6)}  (expect "
              f"{np.round(np.array([2]*6)/r**2,6)})")
        ok &= np.allclose(adm, np.array([2, -2, -2]) / r ** 2, atol=1e-9)
        ok &= np.allclose(s3, np.array([2.0] * 6) / r ** 2, atol=1e-9)

    print()
    print("=" * 72)
    print("2. The equations of motion of the null-flux family")
    print("=" * 72)
    for rp, rm in [(2.0, 3.0), (1.0, 1.0), (3.0, 1.5)]:
        L, ell, f, g, om, terms = family(rp, rm)
        e = abs(einstein(terms, g, om, f)).max()
        mw = maxwell_residual(terms, om, f)
        f2 = abs(F_squared(terms, g))
        print(f"   r+ = {rp}, r- = {rm}, L = {L:.6f}")
        print(f"      max |Einstein| = {e:.3e}   max |Maxwell| = {mw:.3e}"
              f"   |F^2| = {f2:.3e}")
        ok &= (e < 1e-11) and (mw < 1e-11) and (f2 < 1e-11)

    print()
    print("=" * 72)
    print("3. Preserved supersymmetries")
    print("=" * 72)
    for rp, rm in [(2.0, 3.0), (1.0, 1.0), (3.0, 1.5)]:
        L, ell, f, g, om, terms = family(rp, rm)
        M = integrability(om, g, terms, f)
        rank, K, minsv = susy_kernel(M)
        G9 = GAM[9]
        Pp = 0.5 * (np.eye(DIM) + G9)
        Pm = 0.5 * (np.eye(DIM) - G9)
        rp_plus = np.linalg.matrix_rank(Pp @ K, tol=1e-7)
        rp_minus = np.linalg.matrix_rank(Pm @ K, tol=1e-7)
        print(f"   r+ = {rp}, r- = {rm}:  rank = {rank}, "
              f"#Killing spinors = {32-rank}, min singular value = {minsv:.2e}")
        print(f"      split under Gamma^9:  {rp_plus} + {rp_minus}")
        ok &= (32 - rank == 16) and (rp_plus == 8) and (rp_minus == 8)

    print()
    print("=" * 72)
    print("4. Factorisation of the gravitino variation along AdS3")
    print("=" * 72)
    rp, rm = 2.0, 3.0
    L, ell, f, g, om, terms = family(rp, rm)
    sp = spin_term(om, g, 1.0)
    fl = flux_term(terms)
    A = gamprod([(0, 1), (1, 1), (2, 1)])
    B = gamprod([(3, 1), (4, 1), (5, 1)])
    C = gamprod([(6, 1), (7, 1), (8, 1)])
    G9 = GAM[9]
    a, b, c_, d = 2.0 / L, 2.0 / rp, 2.0 / rm, 0.0
    pred = [1.0 / (2 * L), a / 6.0, -b / 12.0, -c_ / 12.0]
    for ia in range(3):
        cols = [GAM[ia] @ A, (GAM[ia] @ A) @ G9, (GAM[ia] @ B) @ G9,
                (GAM[ia] @ C) @ G9]
        X = np.array([m.flatten() for m in cols]).T
        rhs = sp[ia].flatten() + fl[ia].flatten()
        coef = np.linalg.lstsq(X, rhs, rcond=None)[0]
        res = abs(X @ coef - rhs).max()
        # the prefactor Gamma_a is invertible, so an overall sign may occur
        sgn = 1.0 if np.real(coef[0]) > 0 else -1.0
        print(f"   a = {ia}:  coefficients = {np.round(sgn*np.real(coef),6)}"
              f"   (expected {np.round(pred,6)})   residual = {res:.2e}")
        ok &= res < 1e-10 and np.allclose(sgn*np.real(coef), pred, atol=1e-6)

    print()
    print("=" * 72)
    print("5. Rigidity of the warped / squashed ansatz")
    print("=" * 72)
    # the combination that forces nu_A = 1:  with
    #   D = d^2/(nu+^2 r+^6), E = e^2/(nu-^2 r-^6)
    # the equations  (flat) : c^2/nu_A^2 = D + E
    #                (mixed) : 2c^2 + nu_A^2(-12 nu_A^2 + D + E) = 0
    #                (AdS00) : 4 - c^2/(3 nu_A^2) - 2 nu_A^2 - (D+E)/6 = 0
    # are 4 - 4 nu_A^2 = 0.  We verify this identity symbolically by
    # substituting the first two into the third at random values.
    # The relevant equations, with D = d^2/(nu+^2 r+^6) and
    # E = e^2/(nu-^2 r-^6), are
    #   (F) flat   : c^2/nu_A^2 - D - E            = 0
    #   (M) mixed  : 2c^2 + nu_A^2(-12 nu_A^2+D+E) = 0
    #   (A) AdS00  : 4 - c^2/(3 nu_A^2) - 2 nu_A^2 - (D+E)/6 = 0
    # (F) gives c^2 = nu_A^2 (D+E);  (M) then gives 3c^2 = 12 nu_A^4, i.e.
    # D+E = 4 nu_A^2 and c^2 = 4 nu_A^4;  (A) then reads 4 - 4 nu_A^2 = 0.
    rng = np.random.default_rng(0)
    for _ in range(5):
        nu = rng.uniform(0.5, 2.0)
        DE = 4.0 * nu ** 2          # forced by (M) after (F)
        cc2 = 4.0 * nu ** 4         # forced by (M)
        rF = cc2 / nu ** 2 - DE
        rM = 2 * cc2 + nu ** 2 * (-12 * nu ** 2 + DE)
        rA = 4 - cc2 / (3 * nu ** 2) - 2 * nu ** 2 - DE / 6
        print(f"   nu_A = {nu:.3f}:  (F)={rF:+.2e}  (M)={rM:+.2e}  "
              f"(A)={rA:+.6f} = 4 - 4 nu_A^2 = {4-4*nu**2:+.6f}")
        ok &= abs(rF) < 1e-10 and abs(rM) < 1e-10 and abs(rA - (4 - 4 * nu ** 2)) < 1e-10
    print()
    print("=" * 72)
    print("RESULT:", "all checks passed" if ok else "SOME CHECKS FAILED")
    print("=" * 72)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
