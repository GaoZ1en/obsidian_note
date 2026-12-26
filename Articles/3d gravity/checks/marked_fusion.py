"""Classical A and S moves, one real factor. Run with Python 3, no dependencies.

A ports: (1,2|3,4) -> (1,3|2,4), compatible lifted feet as in the note.
S port: commutator-preserving lift. Positive foot means new origin minus old
in the port's increasing direction. At a true end subtract it from u; at an
adjacent internal cuff add it to the twist, once per incident port.
G is the graph primitive (old minus new) in the length polarization.
These are floating point checks, for moderate lengths, not a cusp algorithm.
"""
from math import acosh, asinh, atanh, cosh, fsum, hypot, isclose, isfinite, sinh, sqrt, tanh
from typing import NamedTuple


class Move(NamedTuple):
    y: float
    t: float
    feet: tuple
    G: float


def _integrate(f, end, atol=2e-13):
    if end == 0:
        return 0.0

    def refine(a, b, fa, fm, fb, total, eps, depth):
        m = (a+b)/2
        left, right = f((a+m)/2), f((m+b)/2)
        l = (m-a)*(fa+4*left+fm)/6
        r = (b-m)*(fm+4*right+fb)/6
        error = l+r-total
        if abs(error) < 15*eps:
            return l+r+error/15
        if depth == 0:
            raise ArithmeticError('quadrature tolerance not reached')
        return (refine(a, m, fa, left, fm, l, eps/2, depth-1)
                + refine(m, b, fm, right, fb, r, eps/2, depth-1))

    fa, fm, fb = f(0), f(end/2), f(end)
    return refine(0, end, fa, fm, fb, end*(fa+4*fm+fb)/6, atol, 26)


def _domain(x, s, ports, count):
    if len(ports) != count or not isfinite(s) or not all(isfinite(b) and b > 0 for b in (x, *ports)):
        raise ValueError('expected positive lengths, finite twist, and the indicated port count')


def a_move(x, s, ports):
    _domain(x, s, ports, 4)
    a, b, c, d = [cosh(l/2) for l in ports]
    X, H = cosh(x/2), sinh(x/2)

    def k(z, i, j):
        return z*z+2*z*i*j+i*i+j*j-1

    k12, k34 = k(X, a, b), k(X, c, d)
    root = sqrt(k12*k34)
    base = (a*c+b*d+X*(a*d+b*c))/(H*H)

    def data(v):
        Y = base+root*cosh(v)/(H*H)
        hy = sqrt((Y-1)*(Y+1))
        U = root*sinh(v)/H
        k13, k24 = k(Y, a, c), k(Y, b, d)
        t = -asinh(hy*U/sqrt(k13*k24))
        return Y, t, U, k13, k24, 2*U/(H*hy)

    def density(v):
        _, t, *_, dy = data(v)
        return -t*dy/2

    Y, t, U, k13, k24, _ = data(s)
    feet = tuple(asinh(sinh(l/2)*U/sqrt(ks*kt)) for l, ks, kt in
                 zip(ports, (k12, k12, k34, k34), (k13, k24, k13, k24)))
    return Move(2*acosh(Y), t, feet, _integrate(density, s))


def s_move(x, s, ports):
    _domain(x, s, ports, 1)
    c, = ports
    X, H = cosh(x/2), sinh(x/2)
    C = cosh(c/4)
    r = hypot(1, C/H)

    def data(v):
        Y = r*cosh(v/2)
        hy = sqrt((Y-1)*(Y+1))
        t = -2*atanh(H/X*tanh(v/2)*Y/hy)
        return Y, t, r*sinh(v/2)/hy

    def density(v):
        _, t, dy = data(v)
        return -t*dy/2

    Y, t, _ = data(s)
    foot = -c/4+atanh(tanh(c/4)*tanh(x/2)*tanh(s/2))
    return Move(2*acosh(Y), t, (foot,), c*c/16+_integrate(density, s))


def mixed_a(x, t, ports):
    """Return y and the global mixed generator K_A(x,t;ports)."""
    _domain(x, t, ports, 4)
    if abs(t) >= x/2:
        raise ValueError('A mixed chart needs |t| < x/2')
    X = cosh(x/2)
    a, b, c, d = (cosh(l/2) for l in ports)

    def length(v):
        # Invert the decreasing reverse equation, in Y = cosh(y/2).
        def above(Y):
            kac = Y*Y+2*a*c*Y+a*a+c*c-1
            kbd = Y*Y+2*b*d*Y+b*b+d*d-1
            return a*b+c*d+(a*d+b*c)*Y+sqrt(kac*kbd)*cosh(v) > X*(Y*Y-1)
        lo, hi = 1.0, 2.0
        while above(hi):
            hi *= 2
            if hi > 1e30:
                raise ArithmeticError('outside reliable range of binary64 inverse')
        for _ in range(65):
            mid = (hi+lo)/2
            if mid == lo or mid == hi:
                break
            if above(mid):
                lo = mid
            else:
                hi = mid
        return 2*acosh((hi+lo)/2)
    return length(t), _integrate(length, t)/2


def mixed_s(x, t, ports):
    """Return y and K_S(x,t;c) in the commutator-preserving lift."""
    _domain(x, t, ports, 1)
    if abs(t) >= x:
        raise ValueError('S mixed chart needs |t| < x')
    c, = ports
    def length(v):
        return 2*asinh(cosh(c/4)*cosh(v/2)/sqrt(sinh((x-v)/2)*sinh((x+v)/2)))
    return length(t), c*c/16+_integrate(length, t)/2


def _check(a, b, tol=1e-10):
    if not isclose(a, b, abs_tol=tol, rel_tol=tol):
        raise AssertionError((a, b))


def check_differential(move, z):
    x, s, *ports = z
    result = move(x, s, ports)
    coeff = [s, 0, *(-d for d in result.feet)]
    residual = []
    for i, prescribed in enumerate(coeff):
        def shifted(step):
            q = list(z)
            q[i] += step
            w = move(q[0], q[1], q[2:])
            return 2*w.G+result.t*w.y
        h = 0.0004
        val = (shifted(-2*h)-8*shifted(-h)+8*shifted(h)-shifted(2*h))/(12*h)
        residual.append(abs(val-prescribed))
        _check(val, prescribed, 2e-8)
    return max(residual)


def pentagon(x, s, z, t, legs, update_neighbor=True):
    # e_i surrounds i,i+1 in the cyclic order. The state lists e_i,e_{i+2}.
    r = [0.0]*5
    G = []
    for i in (0, 2, 4, 1, 3):
        ports = [i, (i+1) % 5, (i-1) % 5]
        w = a_move(x, s, [legs[j] for j in ports]+[z])
        for j, foot in zip(ports, w.feet):
            r[j] -= foot
        x, s, z, t = z, t+(w.feet[-1] if update_neighbor else 0), w.y, w.t
        G.append(w.G)
    return [x, s, z, t, *r, fsum(G)]


def run_checks():
    ext = [4/3, 2, 3, 2.5]
    for move, mixed, ports in [(a_move, mixed_a, ext), (s_move, mixed_s, [2.3])]:
        err = max(check_differential(move, [3.1, v, *ports]) for v in (0, -0.9, 0.9))
        print(move.__name__, 'max derivative error:', err)
        for v in (0, -0.9, 0.9, 2.1):
            w = move(3.1, v, ports)
            y, K = mixed(3.1, w.t, ports)
            _check(y, w.y)
            _check(K-y*w.t/2, w.G)
        print(mixed.__name__, 'length and Legendre transform OK')
    a = a_move(3.1, .9, ext)
    print('A example:', a)
    perm = [0, 2, 1, 3]
    inv = a_move(a.y, a.t, [ext[i] for i in perm])
    _check(inv.y, 3.1); _check(inv.t, .9); _check(inv.G+a.G, 0)
    for j, i in enumerate(perm):
        _check(inv.feet[j]+a.feet[i], 0)
    for sign in (1, -1):
        z = [2.2, sign*.48, 3.5, -sign*.31]
        legs = [1.2, 1.5, 1.8, 2.3, 1.1]
        expected = z+[0.0]*6
        actual = pentagon(*z, legs)
        error = max(abs(i-j) for i, j in zip(actual, expected))
        print('pentagon max error including free means and G:', error)
        _check(error, 0)
        bad = pentagon(*z, legs, update_neighbor=False)
        print('omitting the spectator twist, internal error:', max(abs(i-j) for i, j in zip(bad, z)))
    x, s, c = 2.2, .48, 2.3
    r = G = 0.0
    for _ in range(4):
        w = s_move(x, s, [c])
        x, s, r, G = w.y, w.t, r-w.feet[0], G+w.G
    _check(x, 2.2); _check(s, .48); _check(r, c); _check(G, c*c/4)
    print('S^4: x,s,mean shift,G:', x, s, r, G)


if __name__ == '__main__':
    run_checks()
