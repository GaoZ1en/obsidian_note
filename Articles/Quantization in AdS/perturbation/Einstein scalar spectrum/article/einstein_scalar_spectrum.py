"""Order-G scalar spectrum in global AdS3, for rational Delta > 1.

sage -python article/einstein_scalar_spectrum.py 2 3 8 0
Arguments are Delta, N, free energy and signed angular momentum.
Use --primary to restrict to primaries at the specified energy and spin.
The polynomial variable g is the energy shift divided by G.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations
from sage.all import QQ, ZZ, binomial, factorial, matrix, prod, rising_factorial


def shift(d, k, l):
    """Coefficient of G for an identical pair of chiral degrees k,l."""
    if (k + l) % 2:
        return QQ(0)  # symmetric projection on the labelled product
    n, spin = min(k, l), abs(k - l)
    h = d + n
    u = -4 * (d*d + 2*n*(2*d+n-1))
    if spin == 0:
        if n == 0:
            return -2*d*d*(8*d*d-2*d-7)/(4*d*d-1)
        return (u*(2*h-2)/(2*h-1)
                - 2*(h*(h-1)+d*(d-2))**2/((2*h-3)*(2*h-1)*(2*h+1)))
    if spin == 2:
        return u + (n+1)*(n+2)*(2*d+n-1)*(2*d+n)/((2*h-1)*(2*h+1)*(2*h+3))
    return u


@lru_cache(None)
def chiral(d, P):
    """Columns are (L_-1)^(P-k) (z_2-z_1)^k in the monomial basis."""
    columns = []
    for k in range(P+1):
        v = [(-1)**i * binomial(k, i) for i in range(k+1)]
        for m in range(k, P):
            w = [QQ(0)]*(m+2)
            for i, v_i in enumerate(v):
                w[i+1] += (d+i)*v_i
                w[i] += (d+m-i)*v_i
            v = w
        columns.append(v)
    U = matrix(QQ, columns).transpose()
    return U, U.inverse()


@lru_cache(None)
def pair(d, P, Q):
    """Labelled two-body action, first particle at row p*(Q+1)+q."""
    L, Li = chiral(d, P)
    R, Ri = chiral(d, Q)
    values = [shift(d, k, l) for k in range(P+1) for l in range(Q+1)]
    return L.tensor_product(R) * matrix.diagonal(QQ, values) * Li.tensor_product(Ri)


@lru_cache(None)
def states(n, p, q, first=(0, 0)):
    """Sorted occupation lists. The vacuum is the empty tuple."""
    if min(n, p, q) < 0:
        return ()
    if n == 0:
        return ((),) if p == q == 0 else ()
    if n == 1:
        return (((p, q),),) if (p, q) >= first else ()
    return tuple(((i, j),) + rest
                 for i in range(first[0], p//n+1)
                 for j in range(first[1] if i == first[0] else 0, q+1)
                 for rest in states(n-1, p-i, q-j, (i, j)))


def lowering(basis, n, p, q, side):
    target = states(n, p-(side == 0), q-(side == 1))
    row = {s: i for i, s in enumerate(target)}
    A = matrix(QQ, len(target), len(basis))
    for j, state in enumerate(basis):
        for i, mode in enumerate(state):
            if mode[side]:
                v = list(mode)
                v[side] -= 1
                t = tuple(sorted(state[:i]+(tuple(v),)+state[i+1:]))
                A[row[t], j] += mode[side]
    return A


def block(delta, N, energy, spin, primary=False):
    """Return the occupation lists, inclusion matrix, physical Gram and W.

    Each list represents the product of b_pq^dagger/sqrt(w_p w_q) on
    the vacuum. Columns of the inclusion matrix give the basis used in W.
    """
    d, n = QQ(delta), ZZ(N)
    if d <= 1 or n < 0:
        raise ValueError("Require Delta > 1 and N >= 0")
    excitation = QQ(energy) - n*d
    p, q = (excitation+ZZ(spin))/2, (excitation-ZZ(spin))/2
    if min(p, q) < 0 or p not in ZZ or q not in ZZ:
        raise ValueError("P and Q must be nonnegative integers")
    n, p, q = int(n), int(p), int(q)
    basis = states(n, p, q)
    index = {s: i for i, s in enumerate(basis)}
    W = matrix(QQ, len(basis), len(basis))
    for j, state in enumerate(basis):
        for a, b in combinations(range(n), 2):
            i, l = state[a]
            P, Q = i+state[b][0], l+state[b][1]
            others = state[:a]+state[a+1:b]+state[b+1:]
            column = pair(d, P, Q).column(i*(Q+1)+l)
            for h, value in column.dict().items():
                r, s = divmod(h, Q+1)
                t = tuple(sorted(others+((r, s), (P-r, Q-s))))
                W[index[t], j] += value
    weights = [rising_factorial(d, i)/ZZ(factorial(i)) for i in range(max(p,q)+1)]
    gram = matrix.diagonal(QQ, [
        prod(ZZ(factorial(count))/(weights[r]*weights[s])**count
             for (r,s), count in Counter(state).items()) for state in basis])
    if gram*W != W.transpose()*gram:
        raise ArithmeticError("The Hamiltonian is not self-adjoint in the physical norm")
    B = matrix.identity(QQ, len(basis))
    if primary:
        B = lowering(basis, n, p, q, 0).stack(
            lowering(basis, n, p, q, 1)).right_kernel().basis_matrix().transpose()
        if B.ncols():
            g = B.transpose()*gram*B
            reduced = g.solve_right(B.transpose()*gram*W*B)
            if W*B != B*reduced:
                raise ArithmeticError("The primary space is not invariant")
            gram, W = g, reduced
        else:
            gram, W = matrix(QQ, 0, 0), matrix(QQ, 0, 0)
    return basis, B, gram, W


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("Delta", type=QQ)
    parser.add_argument("N", type=int)
    parser.add_argument("energy", type=QQ)
    parser.add_argument("spin", type=int)
    parser.add_argument("--primary", action="store_true")
    args = parser.parse_args()
    try:
        basis, B, gram, W = block(args.Delta, args.N, args.energy, args.spin, args.primary)
    except ValueError as error:
        parser.error(str(error))
    print("Occupation lists", *basis, sep="\n")
    if args.primary:
        print("Primary columns in the occupation basis", B, sep="\n")
    print("Physical Gram matrix", gram, "W", W, sep="\n")
    print("Characteristic polynomial", W.charpoly("g").factor())


if __name__ == "__main__":
    main()
