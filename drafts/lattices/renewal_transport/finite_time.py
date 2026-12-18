"""Passive survival and pooled displacement for the infinite Hatano-Nelson chain.

Units: spacing = hbar = J = mean waiting time = 1. The source is site 0
at a fresh renewal. Independent kicks completely dephase sites. Each
clock schedule supplies the same incident intensity. Boundary returns,
extra optical losses and detector backgrounds are absent.
"""
import numpy as np
from scipy.special import i0e, i1e, gammainc


def clock(t, law):
    if law == "exponential":
        return np.exp(-t), np.exp(-t)
    if law != "inverse-gamma":
        raise ValueError(law)
    f = np.zeros_like(t)
    survival = np.ones_like(t)
    x = t[1:]
    f[1:] = 4 * np.exp(-2 / x) / x**4
    survival[1:] = gammainc(3, 2 / x)
    return f, survival


def solve(g, law, dt, end, cap=None):
    t = np.arange(round(end / dt) + 1) * dt
    q = 4 * np.sinh(g)  # g > 0
    dq_ds = 2 * np.cosh(g)  # s = 2g, hold physical uniform loss fixed
    f, psi = clock(t, law)
    free = i0e(q * t)
    free_deriv = dq_ds * t * i1e(q * t)
    kernel = f * free
    derivative = f * free_deriv
    survival, first = psi * free, psi * free_deriv
    # Capping a draw at c creates an atom of probability psi(c) at c.
    if cap is not None:
        at = round(cap / dt)
        if not 0 < at < len(t) or not np.isclose(t[at], cap):
            raise ValueError("choose a cap on the interior of the grid")
        atom, atom_deriv = survival[at], first[at]
        survival[at:] = 0.
        first[at:] = 0.
    # Convolution trapezoid endpoints: unknown S(t) is on the left.
    diag = 1 - dt * kernel[0] / 2
    for j in range(1, len(t)):
        stop = j if cap is None else min(j, at)
        prior = survival[j-stop+1:j][::-1]
        prev_first = first[j-stop+1:j][::-1]
        old = j - stop
        survival[j] += dt * (kernel[1:stop] @ prior + kernel[stop] * survival[old] / 2)
        first[j] += dt * (kernel[1:stop] @ prev_first + derivative[1:stop] @ prior
                          + (derivative[stop] * survival[old] + kernel[stop] * first[old]) / 2)
        if cap is not None and j >= at:
            survival[j] += atom * survival[j-at]
            first[j] += atom * first[j-at] + atom_deriv * survival[j-at]
        survival[j] /= diag
        first[j] /= diag
    idx = np.rint(np.array([10, 15, 20, 30, 40]) / dt).astype(int)
    return np.stack((survival[idx], first[idx] / (t[idx] * survival[idx])), axis=1)


def two_point_clock(g, end):
    # Wait 1/2 with probability 4/5 or 3 with probability 1/5.
    # Mean = 1 and second moment = 2, exactly as for both continuous clocks.
    # All renewals line up on this grid, so the recurrence has no quadrature error.
    t = np.arange(2 * end + 1) / 2
    free = i0e(4*np.sinh(g)*t)
    deriv = 2*np.cosh(g)*t*i1e(4*np.sinh(g)*t)
    s = np.zeros_like(t)
    first = np.zeros_like(t)
    for n in range(len(t)):
        for wait, weight in ((1, .8), (6, .2)):
            if n < wait:
                s[n] += weight*free[n]
                first[n] += weight*deriv[n]
            else:
                s[n] += weight*free[wait]*s[n-wait]
                first[n] += weight*(deriv[wait]*s[n-wait] + free[wait]*first[n-wait])
    return s[-1], first[-1]/(end*s[-1])


if __name__ == "__main__":
    for law in ("exponential", "inverse-gamma"):
        print(law, "J=rate=1, g=0.25; t, S, pooled centroid/t")
        coarse = solve(.25, law, .01, 40)
        fine = solve(.25, law, .005, 40)
        for t, (p, v) in zip((10, 15, 20, 30, 40), fine):
            print(f"{t:2d}   {p:.7g}   {v:.7f}")
        print("max relative survival and absolute velocity grid changes:",
              max(abs(coarse[:, 0] / fine[:, 0] - 1)),
              max(abs(coarse[:, 1] - fine[:, 1])))
    for cap in (5, 10, 15):
        print(f"inverse-gamma capped at {cap}, t=20, [S, centroid/t]:",
              solve(.25, "inverse-gamma", .005, 40, cap=cap)[2])
    print("matched two-point clock, t=20, [S, centroid/t]:",
          two_point_clock(.25, 20))
