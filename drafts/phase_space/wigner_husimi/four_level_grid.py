"""Positive cubature majorants for cubic Bargmann polynomials, r<=10."""

from functools import lru_cache
from fractions import Fraction
from math import comb, factorial, fsum

import mpmath as mp
import numpy as np
from qutrit_certificate import primitive, binary

PAIRS = [(j, j) for j in range(4)] + [(i, j) for i in range(4) for j in range(i + 1, 4)]


def weights(mom, x, h):
    local = [
        sum(comb(k, i) * (-x) ** (k - i) * mom[i] for i in range(k + 1)) / h**k for k in range(7)
    ]
    ans = [
        comb(6, k) * sum((-1) ** i * comb(6 - k, i) * local[k + i] for i in range(7 - k))
        for k in range(7)
    ]
    assert all(v > 0 for v in ans)
    return np.array([binary(v) for v in ans])


def rational_controls(x, h):
    x, h = Fraction(x), Fraction(h)
    return [
        [
            sum(
                Fraction(comb(k, i) * comb(p, i), comb(6, i)) * x ** (p - i) * h**i
                for i in range(min(k, p) + 1)
            )
            for p in range(7)
        ]
        for k in range(7)
    ]


def controls(x, h):
    return np.asarray(rational_controls(x, h), dtype=float)


def angle_ant(x):
    iv = mp.iv
    u = 1 + x * x
    atan = iv.atan2(x, 1)

    def ant(k, p):
        if k >= 2:
            return ant(k - 2, p - 1) - ant(k - 2, p)
        if k == 1:
            return -1 / (2 * (p - 1) * u ** (p - 1))
        if p == 1:
            return atan
        return x / (2 * (p - 1) * u ** (p - 1)) + (2 * p - 3) * ant(0, p - 1) / (2 * (p - 1))

    return [ant(k, 4) / iv.pi for k in range(7)]


@lru_cache(None)
def make_grid(den, phase):
    """Return weighted real Hermitian entries and complex amplitude moments."""
    iv = mp.iv
    iv.dps = 100
    h = iv.mpf(1) / den
    radial = []
    angular = []
    last = iv.mpf(0)
    for i in range(10 * den):
        x = i * h
        y = x + h
        fx, fy = iv.exp(-x * x / 2), iv.exp(-y * y / 2)
        end = primitive(y)
        rm = [fx - fy, x * fx - y * fy + (end - last) * iv.sqrt(2 * iv.pi)]
        last = end
        for k in range(2, 7):
            rm.append(x**k * fx - y**k * fy + k * rm[k - 2])
        basis = controls(i / den, 1 / den)
        radial.append(
            (
                [binary(v) for v in rm[:4]],
                weights(rm, x, h),
                [
                    sum(
                        (-1) ** l * factorial(l) * comb(n, l) * comb(m, l) * basis[:, n + m - 2 * l]
                        for l in range(n + 1)
                    )
                    for n, m in PAIRS
                ],
            )
        )
    # e^(ij theta)(1+t^2)^3 = (1+it)^(3+j)(1-it)^(3-j).
    angpoly = np.array(
        [
            [
                sum(
                    comb(3 + j, a) * comb(3 - j, k - a) * (1j) ** a * (-1j) ** (k - a)
                    for a in range(k + 1)
                    if a <= 3 + j and 0 <= k - a <= 3 - j
                )
                for k in range(7)
            ]
            for j in range(4)
        ]
    )
    for k in range(4):
        for i in range(den):
            x = i * h
            y = x + h
            w = weights([b - a for a, b in zip(angle_ant(x), angle_ant(y))], x, h)
            angular_control = (angpoly @ controls(i / den, 1 / den).T) * (1j**k) ** np.arange(4)[
                :, None
            ]
            ex = (1 + iv.j * x) ** 2 / (1 + x * x)
            ey = (1 + iv.j * y) ** 2 / (1 + y * y)
            am = []
            for j in range(4):
                n = j - phase
                if n == 0:
                    am.append(binary((iv.atan2(y, 1) - iv.atan2(x, 1)) / iv.pi))
                else:
                    v = (ey**n - ex**n) / (2 * iv.pi * iv.j * n)
                    am.append(complex(binary(v.real), binary(v.imag)) * 1j ** (k * n))
            angular.append((am, w, angular_control))
    out = []
    amps = []
    allw = []
    for rm, rw, rad in radial:
        for am, aw, ang in angular:
            amps.append(np.array(rm) * am)
            wt = 2 * np.outer(rw, aw)
            allw.append(wt.ravel())
            cols = []
            for (n, m), rc in zip(PAIRS, rad):
                ac = ang[m - n]
                cols.append((wt * np.outer(rc, ac.real)).ravel())
                if n != m:
                    cols.append((wt * np.outer(rc, ac.imag)).ravel())
            out.append(np.column_stack(cols))
    return np.ascontiguousarray(np.vstack(out)), np.ascontiguousarray(amps), np.concatenate(allw)


@lru_cache(None)
def cartesian_phase_grid(den):
    """Integrals of z^j X^l Y^k, X/Y the signed local coordinates in [-1,1]."""
    iv = mp.iv
    iv.dps = 100
    h = iv.mpf(1) / den
    bins = []
    last = iv.mpf(0)
    norm = 1 / iv.sqrt(2 * iv.pi)
    for i in range(10 * den):
        x = i * h
        y = x + h
        mid = (x + y) / 2
        fx = norm * iv.exp(-x * x / 2)
        fy = norm * iv.exp(-y * y / 2)
        now = primitive(y)
        raw = [now - last, fx - fy]
        last = now
        for k in range(2, 7):
            raw.append((k - 1) * raw[k - 2] + x ** (k - 1) * fx - y ** (k - 1) * fy)
        bins.append(
            [
                [
                    binary(
                        sum(comb(t, u) * (-mid) ** (t - u) * raw[u + k] for u in range(t + 1))
                        / (h / 2) ** t
                    )
                    for t in range(4)
                ]
                for k in range(4)
            ]
        )
    pos = np.array(bins)
    signs = (-1.0) ** (np.arange(4)[:, None] + np.arange(4))
    m = np.concatenate([pos[::-1] * signs, pos])
    axis = np.arange(-10 + 0.5 / den, 10, 1 / den)
    centers = (axis[:, None] + 1j * axis[None, :]).ravel()
    terms = [(p, k - p) for k in range(4) for p in range(k + 1)]
    v = np.array(
        [
            [
                sum(
                    comb(j, i) * 1j**i * np.outer(m[:, j - i, p], m[:, i, q]) for i in range(j + 1)
                ).ravel()
                for j in range(4)
            ]
            for p, q in terms
        ]
    )
    return centers, terms, v


def audit_controls():
    # Exact binary-rational residuals. The common positive weight is factored
    # out; its relative outward error is covered separately in the dot product.
    max_error = 0.0
    for den in (1, 2, 4, 8, 16):
        radial = np.zeros((len(PAIRS), 2))
        angle = np.zeros((4, 2))
        for ix in range(10 * den):
            rats = rational_controls(ix / den, 1 / den)
            bas = np.array(rats, dtype=float)
            for entry, (n, m) in enumerate(PAIRS):
                co = [(-1) ** l * factorial(l) * comb(n, l) * comb(m, l) for l in range(n + 1)]
                result = sum(c * bas[:, n + m - 2 * l] for l, c in enumerate(co))
                for row, approx in zip(rats, result):
                    exact = sum(c * row[n + m - 2 * l] for l, c in enumerate(co))
                    radial[entry] = np.maximum(
                        radial[entry], [float(abs(exact)), float(abs(exact - Fraction(approx)))]
                    )
            if ix >= den:
                continue
            polys = np.array(
                [
                    [
                        sum(
                            comb(3 + j, a) * comb(3 - j, p - a) * (1j) ** a * (-1j) ** (p - a)
                            for a in range(p + 1)
                            if a <= 3 + j and 0 <= p - a <= 3 - j
                        )
                        for p in range(7)
                    ]
                    for j in range(4)
                ]
            )
            result = polys @ bas.T
            for j in range(4):
                for row, approx in zip(rats, result[j]):
                    for co, num in ((polys[j].real, approx.real), (polys[j].imag, approx.imag)):
                        exact = sum(int(c) * b for c, b in zip(co, row))
                        angle[j] = np.maximum(
                            angle[j], [float(abs(exact)), float(abs(exact - Fraction(num)))]
                        )
        caps = [1, 1.415, 0.708, 0.354]
        bound = 0.0
        for (i, j), (rr, er) in zip(PAIRS, radial):
            aa, ea = angle[j - i]
            # Includes up to one additional unit of diagonal variance.
            factor = (caps[i] ** 2 + 1) if i == j else 4 * caps[i] * caps[j]
            bound += factor * (er * aa + rr * ea + er * ea + 4e-16 * (rr + er) * (aa + ea))
        max_error = max(max_error, bound)
    print("control absolute error per unit weight <", max_error * 1.000001, flush=True)
    assert max_error * 1.000001 < 5e-7


if __name__ == "__main__":
    audit_controls()
    grid, moments, _ = make_grid(4, 1)
    masses = np.r_[2 * np.array([factorial(j) for j in range(4)]), np.zeros(12)]
    signed_error = max(abs(np.array([fsum(col) for col in grid.T]) - masses))
    photon_n = fsum(np.maximum(-grid[:, 1], 0))
    photon_a = fsum(moments[:, 1].real)
    print("signed integral residual", signed_error, "photon N and A", photon_n, photon_a)
    assert signed_error < 1e-12
    assert (
        abs(photon_n - (4 * np.exp(-0.5) - 2)) < 1e-13
        and abs(photon_a - np.sqrt(np.pi / 2)) < 1e-13
    )
