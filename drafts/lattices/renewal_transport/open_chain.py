"""Independent finite-open-chain calculation for the proposed two-clock test.

Construct the exact one-segment matrix exponential for the asymmetric
Hamiltonian with passive uniform loss. Complete dephasing then gives the
site-to-site intensity matrix |U|^2. Integrate the spatial renewal equation
by a trapezoid rule, retaining the absorbing effects of the passive model
and coherent reflections from open ends. All inputs are in J=rate=1 units.
"""
import numpy as np
from scipy.linalg import expm
from threadpoolctl import threadpool_limits
from finite_time import clock


def detectors(radius, dt, end=15, g=.25):
    sites = np.arange(-radius, radius+1)
    grid = np.arange(round(end/dt)+1) * dt
    if not np.isclose(grid[-1], end):
        raise ValueError("end must coincide with a grid point")
    n = len(sites)
    hop = np.diag(np.full(n-1, np.exp(g)), -1) + np.diag(np.full(n-1, np.exp(-g)), 1)
    step = expm((-1j*hop - 2*np.sinh(g)*np.eye(n))*dt)
    propagator = np.eye(n, dtype=complex)
    kernels = np.empty((len(grid), n, n))
    for i in range(len(grid)):
        kernels[i] = np.abs(propagator)**2
        propagator = step @ propagator
    result = []
    for law in ("exponential", "inverse-gamma"):
        density, no_pulse = clock(grid, law)
        # Condition on the age of the final segment (convolutions commute
        # in time, but the intensity matrices need not commute). The causal
        # flux of *completed* intervals includes an initial impulse.
        runs = kernels * density[:,None,None]
        source = runs[:,:,radius].copy()
        flux = np.zeros((len(grid), n))
        flux[0] = source[0]
        for m in range(1, len(grid)):
            inside = np.einsum("lxj,lj->x", runs[1:m], flux[m-1:0:-1])
            flux[m] = (source[m] + dt*(inside + runs[m] @ flux[0] / 2)) / (1-dt*density[0]/2)
        last = kernels * no_pulse[:,None,None]
        interior = np.einsum("lxj,lj->x", last[1:-1], flux[-2:0:-1])
        p = last[-1,:,radius] + dt*(interior + (last[-1]@flux[0] + flux[-1])/2)
        result.append((p.sum(), sites@p/(end*p.sum())))
    return result


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        for radius, dt in ((24,.05), (32,.05), (40,.05), (40,.025)):
            print("sites, dt, (S, centroid/t) for exponential and inverse-gamma:",
                  2*radius+1, dt, detectors(radius, dt))
