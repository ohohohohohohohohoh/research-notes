"""Finite part of the local-solubility proof. Standard Python 3."""
from math import isqrt

from check_six_zero_certificate import residual_coefficients


def primes_up_to(bound):
    return [n for n in range(2, bound + 1)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def reciprocal_witness(p):
    """Return a smooth point in the radical model, or None if none exists."""
    if 42 % p == 0:
        return None
    roots = {i*i % p: i for i in range(1, (p + 1)//2)}
    for z in range(1, (p + 1)//2):
        w = 21*z*z % p
        if w == 1:
            continue
        q0 = (w*w - 6*w + 6) % p
        q1 = (2*w*w - 4*w + 3) % p
        if q0 not in roots or q1 not in roots:
            continue
        for k in (roots[q1], -roots[q1]):
            ell = (3 + 7*w - 5*w*w - 3*w*k) * pow(2*w, -1, p) % p
            if ell in roots:
                return z, w, roots[q0], k, roots[ell]
    return None


def count_linear(coefficients, p):
    while coefficients[-1] % p == 0:
        coefficients.pop()
    degree = len(coefficients) - 1
    for root in range(p):
        while len(coefficients) > 1:
            quotient = coefficients[1:]
            for j in range(len(quotient)-2, -1, -1):
                quotient[j] = (quotient[j] + root*quotient[j+1]) % p
            if (coefficients[0] + root*quotient[0]) % p:
                break
            coefficients = quotient
    return degree + 1 - len(coefficients)


def check_mod_49():
    rows = []
    for s in (1, 2, 4):
        for k in range(7):
            x, w = 7*s, -1 + 7*k
            h = residual_coefficients(x*w, x)
            scale = 7*x**4
            assert all(z % scale == 0 for z in h)
            if count_linear([z//scale % 7 for z in h], 7) >= 3:
                rows.append((s, w % 49))
    assert sorted(rows) == [(1,48),(2,13),(2,34),(4,13),(4,34),(4,48)]
    print("Mod-49 survivors:", sorted(rows))


if __name__ == "__main__":
    check_mod_49()
    primes = primes_up_to(10_000)
    exceptions = []
    for p in primes:
        witness = reciprocal_witness(p)
        if witness is None:
            exceptions.append(p)
            continue
        z, w, y, k, d = witness
        assert w not in (0,1) and y*k*d % p
        assert (21*z*z-w) % p == (y*y-w*w+6*w-6) % p == 0
        assert (k*k-2*w*w+4*w-3) % p == 0
        assert (2*w*d*d-3-7*w+5*w*w+3*w*k) % p == 0
    assert len(primes) == 1229 and exceptions == [2,3,5,7,13]
    print("Verified reciprocal witnesses:", len(primes)-len(exceptions))
    print("Primes handled by the explicit local disks:", exceptions)
