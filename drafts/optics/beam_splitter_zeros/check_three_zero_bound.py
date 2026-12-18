"""Independent four-photon local certificate. Run with plain Python 3.

Reconstruct the projection sextic from the integer determinants in
check_six_zero_certificate.py. No CAS, cached resultant or factorizations
are inputs. A sparse key records powers of (output, parameter, parameter).
"""
from collections import Counter, defaultdict
from math import comb, factorial

from check_six_zero_certificate import residual_coefficients, times_linear


def interpolate(values):
    coefficients = [0] * len(values)
    basis = [1]
    for k in range(len(values)):
        multiple, remainder = divmod(values[0], factorial(k))
        assert not remainder
        for degree, coefficient in enumerate(basis):
            coefficients[degree] += multiple * coefficient
        basis = times_linear(basis, k)
        values = [b - a for a, b in zip(values, values[1:])]
    return coefficients


def reconstruct():
    # The 7 x 7 Sylvester matrix has entries of parameter degree <= 3.
    # Dividing by the fixed base polynomial preserves the degree bound 21.
    nodes = range(22)
    grid = [[residual_coefficients(u, v) for v in nodes] for u in nodes]
    out = {}
    for a in range(7):
        rows = [interpolate([grid[u][v][a] for v in nodes]) for u in nodes]
        for j in nodes:
            for i, z in enumerate(interpolate([row[j] for row in rows])):
                if z:
                    out[a, i, j] = z
    return out


def substitute(poly, axis, shift, scale):
    """Replace one variable by shift + scale times that variable."""
    out = defaultdict(int)
    for key, coefficient in poly.items():
        n = key[axis]
        if shift == 0:
            out[key] += coefficient * scale**n
            continue
        for k in range(n + 1):
            index = key[:axis] + (k,) + key[axis + 1:]
            out[index] += coefficient * comb(n, k) * shift**(n-k) * scale**k
    return {key: z for key, z in out.items() if z}


def valuation(z, p):
    n = 0
    while z % p == 0:
        z //= p
        n += 1
    return n


def root_cap(poly, p, depth=0):
    """A uniform upper bound on p-adically integral roots with multiplicity."""
    level = min(valuation(z, p) for z in poly.values())
    reduced = [key for key, z in poly.items() if (z // p**level) % p]
    degree = max(key[0] for key in reduced)
    counts = Counter(key[0] for key in reduced)
    if not any(i == j == 0 and counts[k] == 1 for k, i, j in reduced):
        return 6
    if degree <= 2 or depth == 0:
        return degree
    return min(degree, sum(root_cap(substitute(poly, 0, c, p), p, depth-1)
                           for c in range(p)))


def ball(poly, x, w, modulus):
    return substitute(substitute(poly, 1, x, modulus), 2, w, modulus)


def certify_dyadic_third(poly):
    counts = Counter()

    def visit(x, w, modulus):
        if root_cap(ball(poly, x, w, modulus), 2, 2) <= 2:
            counts["bounded"] += 1
            return
        if modulus >= 64 and x % 64 == 0:
            counts["slope"] += 1
            return
        assert modulus < 64
        for i in range(2):
            for j in range(2):
                visit(x + i*modulus, w + j*modulus, 2*modulus)

    visit(0, 1, 2)
    assert counts == {"bounded": 48, "slope": 4}
    print("Dyadic chart III:", dict(counts))


def verify_charts(h):
    g1 = {(a, i+j-4, i): z for (a,i,j),z in h.items()}
    g2 = {(a, i+2*j-6, i+j-4): z for (a,i,j),z in h.items()}
    g3 = {(a, i+2*j-6, j): z for (a,i,j),z in h.items()}
    assert all(min(key) >= 0 for g in (g1, g2, g3) for key in g)
    assert all(i >= a for a,i,j in g3)
    assert [[root_cap(ball(g1,x,w,4),2) for w in range(4)] for x in (0,2)] == [
        [2,0,2,0], [2,6,2,6]]
    assert [[root_cap(ball(g2,x,w,4),2) for w in (0,2)] for x in (0,2)] == [
        [0,6], [0,6]]
    certify_dyadic_third(g3)
    assert sorted(root_cap(ball(g2,x,w,9),3) for x in (0,3,6)
                  for w in (0,3,6)) == [0,0,0,2,2,2,2,2,2]
    assert all(root_cap(ball(g3,x,w,9),3) == 0 for x in (0,3,6) for w in (4,7))
    assert all(root_cap(ball(h,u,v,9),3) == 0 for u in (2,5,8) for v in (1,4,7)
               if (u*u-4*v) % 9 == 0)


def linear_count(u, v, p):
    coefficients = [z % p for z in residual_coefficients(u, v)]
    assert coefficients[-1]
    for root in range(p):
        while len(coefficients) > 1:
            quotient = coefficients[1:].copy()
            for k in range(len(quotient)-2,-1,-1):
                quotient[k] = (quotient[k] + root * quotient[k+1]) % p
            if (coefficients[0] + root * quotient[0]) % p:
                break
            coefficients = quotient
    return 7 - len(coefficients)


def verify_inert(p, expected):
    caps = {(u,v):linear_count(u,v,p) for u in range(p) for v in range(p)
            if pow((u*u-4*v) % p,(p-1)//2,p) == p-1}
    counts = Counter()
    for (u,v), n in caps.items():
        inv = pow(v,-1,p)
        other = pow((1+u+v) % p,-1,p)
        counts[min(n,caps[u*inv % p,inv],caps[-(2+u)*other % p,other])] += 1
    assert counts == expected
    print("Inert prime", p, ":", dict(sorted(counts.items())))


if __name__ == "__main__":
    verify_charts(reconstruct())
    verify_inert(5, {0:1,1:6,2:3})
    verify_inert(13, {0:12,1:24,2:36,3:6})
    print("All local certificates passed.")
