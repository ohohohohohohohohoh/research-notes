"""Independent exact enclosures and a deterministic critical-value diagnostic."""
from fractions import Fraction as F
from math import factorial


def atan_bracket(q):
    terms = [F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(24)]
    return sum(terms), sum(terms[:-1])


def exact():
    a, b = atan_bracket(5)
    c, d = atan_bracket(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    exp_lo = sum(F((-1)**j, 2**j*factorial(j)) for j in range(20))
    exp_hi = exp_lo+F(1, 2**20*factorial(20))
    q_lo, q_hi = 2/hi, 2/lo
    r_lo, r_hi = (4*exp_lo-2)/(hi/2-1), (4*exp_hi-2)/(lo/2-1)
    assert F(63661977,10**8) < q_lo < q_hi < F(63661978,10**8)
    assert F(74654,10**5) < r_lo < r_hi < F(74655,10**5)
    assert r_lo-q_hi > F(1099,10000)
    assert F(33*45,2)/lo < 237
    # At w=-1/2 the curvature-error integral becomes sum (2n+1)^-2.
    # The integral test gives independent rational bounds on its tail.
    n = 260
    partial = sum(F(1,(2*j+1)**2) for j in range(n))
    assert partial+F(1,2*(2*n+1)) < lo**2/8
    assert partial+F(1,2*(2*n-1)) > hi**2/8
    print("Exact outward intervals: 0.63661977 < 2/pi < 0.63661978; "
          "0.74654 < R1 < 0.74655; gap > 0.1099")
    print("Green prefactor < 237; independent odd-series enclosure contains pi^2/8.")


def critical_value():
    # h(z)=-8 z^2 (z-1)^2 has h(0)=h'(0)=0 and h(1/2)=-1/2,
    # with a multiple inverse root on exactly the tested line.
    import numpy as np
    from scipy.integrate import quad
    from scipy.special import exp1
    from numpy.polynomial import chebyshev as ch
    pi = np.pi

    def physical(r):
        # -Re h-1/2 in a real cosine series.
        coeff = np.array([-.5,0,8*r*r,-16*r**3,8*r**4])
        zeros = ch.chebroots(coeff)
        angles = [np.arccos(x.real) for x in zeros
                  if abs(x.imag)<1e-9 and -1<x.real<1]
        cut = sorted([0.,*angles,pi])
        def primitive(t):
            return coeff[0]*t+sum(coeff[k]*np.sin(k*t)/k for k in (2,3,4))
        total = sum(primitive(b)-primitive(a) for a,b in zip(cut,cut[1:])
                    if ch.chebval(np.cos((a+b)/2),coeff)>0)
        return r*np.exp(-r*r/2)*total/pi

    def inverse(v):
        t = np.expm1(v)
        target = -.5*(1+1j*t)
        roots = []
        for u in (np.sqrt(-target/8),-np.sqrt(-target/8)):
            disc = np.sqrt(1+4*u)
            roots.extend(((1+disc)/2,(1-disc)/2))
        return np.exp(v)*sum(exp1(abs(z)**2/2) for z in roots)/(4*pi)

    p = quad(physical,0,14,points=[.5,1,1.5,2],limit=400,
             epsabs=2e-8,epsrel=1e-10)[0]
    inv = quad(inverse,0,18,limit=400,epsabs=1e-9,epsrel=1e-11)[0]
    print(f"Critical-value diagnostic: physical {p:.9f}, inverse {inv:.9f}, "
          f"absolute difference {abs(p-inv):.3g} (floating quadrature).")
    assert abs(p-inv)<1e-6


if __name__ == "__main__":
    exact()
    critical_value()
