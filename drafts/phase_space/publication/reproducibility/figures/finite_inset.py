"""Exact folded-normal phase for finite-defect two-packet states, hbar=1."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri, roots_legendre


def phase_bins(sigma, theta):
    """Fold sigma Y into [0,pi]; retain winding j=-8,...,8."""
    weights = np.zeros(len(theta)-1)
    for j in range(-8, 9):
        for reverse, edges in enumerate((2*np.pi*j+theta, 2*np.pi*j-theta[::-1])):
            left, right = edges[:-1]/sigma, edges[1:]/sigma
            mass = np.where(left > 0, ndtr(-left)-ndtr(-right), ndtr(right)-ndtr(left))
            weights += mass[::-1] if reverse else mass
    return weights, 2*ndtr(-17*np.pi/sigma)


def overlap(s, cos_theta, a, L):
    v = a*s+a*a/2-L
    h = np.exp(-np.abs(v))
    return 2*(1-cos_theta)*np.exp(-np.maximum(v, 0))/(1+h+np.sqrt((1-h)**2+2*h*(1+cos_theta)))


def cell_bounds(a, L, eta=None, n=1024, k=512):
    s = ndtri(np.linspace(0, 1, n+1))
    th = np.linspace(0, np.pi, k+1)
    c = np.cos(th)[None, :]
    sigma = a if eta is None else a*np.sqrt(eta)
    w, omitted = phase_bins(sigma, th)
    if eta is None:
        lo = overlap(s[1:, None], c[:, :-1], a, L)
        hi = overlap(s[:-1, None], c[:, 1:], a, L)
    else:
        base = np.exp(-(2*eta-1)*a*a/2)
        nearest = np.clip(L/sigma, s[:-1], s[1:])
        rlo = base*np.cosh(sigma*nearest-L)
        rhi = base*np.cosh(np.maximum(abs(sigma*s[:-1]-L), abs(sigma*s[1:]-L)))
        lo = np.maximum(0., -rhi[:, None]-c[:, :-1])
        hi = np.maximum(0., -rlo[:, None]-c[:, 1:])
    return max(0., lo.mean(axis=0)@w-1e-10), hi.mean(axis=0)@w+2*omitted+1e-10


def direct(a, L, eta, order):
    # Independent Gauss-Legendre angular quadrature and adaptive axial quadrature.
    # Use the wrapped-normal Fourier series, splitting exactly at negative-part kinks.
    xx, ww = roots_legendre(order)
    b = a if eta is None else a*np.sqrt(eta)
    harmonics = np.arange(1, 13)
    coeff = 2*np.exp(-0.5*(harmonics*b)**2)
    def axial(s):
        if eta is None:
            lower, r = 0., None
        else:
            r = np.exp(-(2*eta-1)*a*a/2)*np.cosh(b*s-L)
            if r >= 1:
                return 0.
            lower = np.arccos(-r)
        theta = lower+0.5*(np.pi-lower)*(1+xx)
        density = (1+coeff@np.cos(harmonics[:, None]*theta))/np.pi
        f = overlap(s, np.cos(theta), a, L) if eta is None else -r-np.cos(theta)
        return np.exp(-s*s/2)/np.sqrt(2*np.pi)*0.5*(np.pi-lower)*(ww@(f*density))
    splits = [-11., 11.]
    if eta is None:
        splits.append((L-a*a/2)/a)
    else:
        half = np.arccosh(np.exp((2*eta-1)*a*a/2))/b
        splits.extend([L/b-half, L/b, L/b+half])
    splits = sorted(set(x for x in splits if -11 <= x <= 11))
    return sum(quad(axial, x, y, epsabs=1e-12, epsrel=1e-10)[0] for x,y in zip(splits,splits[1:]))


def make_table(directory):
    rows = []
    for alpha in (1.32, 1.76):
        a = 2*alpha
        energy = a*a/2
        L = brentq(lambda v: v+v**0.75-energy, 0, energy)
        t = np.exp(-L)
        m = 1+t*t+2*t*np.exp(-energy)
        def defect(o):
            return (2*(1-o)-2*np.exp(-energy)+t*((1-o)**2-1))*t/m
        olo, ohi = cell_bounds(a,L)
        d, dlo, dhi = defect(direct(a,L,None,96)), defect(ohi), defect(olo)
        assert 0 < dlo <= d <= dhi
        for eta in np.linspace(0.5,1.,11):
            q = np.exp(-(1-eta)*energy)
            scale = 2*np.pi*t*q/m
            nlo,nhi = cell_bounds(a,L,eta)
            n = direct(a,L,eta,96)
            r,lo,hi = scale*n/d, scale*nlo/dhi, scale*nhi/dlo
            if eta == 0.5:
                lo=hi=r=0.
            cross = scale*direct(a,L,eta,48)/defect(direct(a,L,None,48))
            assert lo-1e-14 <= r <= hi+1e-14
            rows.append(dict(alpha_symmetric=alpha,a=a,L=L,t=t,eta=eta,defect=d,
                             defect_lo=dlo,defect_hi=dhi,lambda_physical=-(1-eta)*np.log(d),
                             negativity=4*t*q*n/m,scaled_ratio=r,ratio_lo=lo,ratio_hi=hi,
                             independent_order48=cross))
    with (Path(directory)/"fig2_experimental_scale.csv").open("w",newline="",encoding="utf8") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    return rows

