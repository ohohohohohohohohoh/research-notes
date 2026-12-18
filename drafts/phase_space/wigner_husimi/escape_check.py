"""Directed checks for escape_variation.tex. No sampling of random states.

Exact portion uses rational endpoint sums and integer roots, never gamma or exp
of floating point numbers. The optional finite-L quadrature is diagnostic.
"""
from fractions import Fraction as F
from math import comb, factorial
import argparse


def atan_bounds(q):
    terms = [F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(25)]
    return sum(terms[:-1]), sum(terms)


def root_bounds(x, n):
    scale = 10**11
    value = x.numerator * scale**n // x.denominator
    lo, hi = 0, 1 << ((value.bit_length()+n-1)//n + 1)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**n <= value:
            lo = mid
        else:
            hi = mid
    return F(lo, scale), F(hi, scale)


def power_bounds(x, p):
    return root_bounds(x**p.numerator, p.denominator)


def cosine_integral(p, panels=8192):
    lows, highs = F(0), F(0)
    for j in range(panels+1):
        t = F(j, panels)
        # theta=2 arctan(t), integral on [0,pi/2]. Round to fixed
        # denominator after multiplication to keep the exact sums small.
        lo, hi = power_bounds((1-t*t)/(1+t*t), p)
        scale = 10**11
        if j:
            lows += (lo*2/(1+t*t)*scale).__floor__()
        if j < panels:
            highs += (hi*2/(1+t*t)*scale).__ceil__()
    return lows/(panels*scale), highs/(panels*scale)


def coefficient(b, pi_lo, pi_hi):
    p = 1/b
    lows, highs = cosine_integral(p)
    fac_lo, fac_hi = power_bounds(2*(1-b), p)
    sqrt_lo = root_bounds(pi_lo, 2)[0]
    sqrt_hi = root_bounds(pi_hi, 2)[1]
    factor = 2*b/(1-b)
    return (factor*lows*fac_lo/(pi_hi*sqrt_hi*(pi_hi/2-1)),
            factor*highs*fac_hi/(pi_lo*sqrt_lo*(pi_lo/2-1)))


def vacuum_ring(pi_lo, pi_hi):
    # Angular binomial series, split radial integral at one and invert r>1.
    s, J = F(3,2), 80
    radial = 1/(s-1)-1/s
    binomial = F(1)
    for j in range(1,J+1):
        binomial *= (F(3,2)-j)/j
        radial += binomial**2*(1/(2*j-s)+1/(2*j+s-1))
    lo, hi = cosine_integral(s)
    pow_lo,pow_hi = power_bounds(F(2),s)
    # |binom(1/2,j)|<=1/(2j), positive omitted sum <=1/(4J^2).
    lower = pow_lo*lo/(pi_hi*(s-1)*s*(radial+F(1,4*J**2)))
    upper = pow_hi*hi/(pi_lo*(s-1)*s*radial)
    print("vacuum ring limit at s=3/2",enclosure(lower,upper))
    assert upper < 2/pi_hi


def finite_squeeze(lo, hi):
    # beta=3/4, L=10^6; page 4 bounds. For x>=L^2/8,
    # exp(-x)<=4!/x^4<L^-7. All arithmetic here is rational.
    L = 10**6
    assert 24*8**4 < L
    small = F(1,L**7)
    e_num = F(50,L)+F(700,L**2)+1100*L*small+10*small
    e_denom_scaled = F(22,L)
    diff = (e_num+e_denom_scaled+hi*22*small)/(F(57,100)-22*small)
    assert lo-diff > F(6820,10000) and hi+diff < F(6826,10000)
    print("finite beta=3/4 L=10^6: 0.6820 < (R-R1)/S < 0.6826")


def enclosure(lo, hi, digits=5):
    den = 10**digits
    a, b = (lo*den).__floor__(), (hi*den).__ceil__()
    def dec(i):
        return f"{i//den}.{i%den:0{digits}d}"
    return f"[{dec(a)}, {dec(b)}]"


def asymmetric_ring():
    # P=z^2+(1+i)z+2i, U+14 <= u <= U+15. Bounds hold for every phase.
    n = 2**20
    U = 3*n//2
    m = (n-2)//2
    assert 1200**2 < U
    symbol = F(1,9)-F(n,U**2)
    residual = F(2,1200)+F(2,U)
    background = (1+residual)**2+F(2,U**2)
    amplification = sum(comb(m,j)*F(14,U)**j for j in range(3))
    margin = 2*amplification*(F(3,4)*symbol-residual)-background
    assert margin > 1
    print("Asymmetric annulus: T_cross_only/u^2 < -1; strict rational margin",
          enclosure(margin, margin))


def exact_checks():
    a, A = atan_bounds(5)
    b, B = atan_bounds(239)
    pi_lo, pi_hi = 16*a-4*B, 16*A-4*b
    assert F(3141592653589793,10**15) < pi_lo < pi_hi < F(3141592653589794,10**15)
    for beta in (F(3,5), F(2,3), F(3,4), F(9,10)):
        lo, hi = coefficient(beta, pi_lo, pi_hi)
        assert hi-lo < F(1,2000)
        print("beta", beta, "K/d0", enclosure(lo, hi))
        if beta == F(3,4):
            finite_squeeze(lo, hi)
    exp_half_upper = sum(F((-1)**j,2**j*factorial(j)) for j in range(15))
    delta = F(1,64)
    a_hi = root_bounds(pi_hi/2,2)[1]
    gap = pi_lo/2+1-4*exp_half_upper-6*a_hi*delta-delta**2
    upper = 1-gap/(a_hi+delta)**2
    assert gap > F(1,40) and upper < F(99,100)
    print("Multi-scale gap >", enclosure(gap,gap)[1:8],
          "and R <", enclosure(upper,upper)[-8:-1])
    asymmetric_ring()
    vacuum_ring(pi_lo, pi_hi)
    cos_lo, cos_hi = cosine_integral(F(1,2))
    root_lo, root_hi = root_bounds(F(2),2)
    sep_lo = 4*root_lo*cos_lo/pi_hi**2
    sep_hi = 4*root_hi*cos_hi/pi_lo**2
    assert sep_hi < F(69,100)
    print("sharp separated Gaussian packet bound",enclosure(sep_lo,sep_hi))


def quadrature():
    import numpy as np
    from scipy.special import gamma
    # Compute the exact cross-only kernel on the escaping (r>2) component.
    # The compact sign-change circle and the squeezed diagonal are not included.
    for b in (2/3, 3/4, 9/10):
        constant = b*(2*(1-b))**(1/b)*gamma((1+1/b)/2)/(np.pi*(1-b)*gamma(1+1/(2*b)))
        for L in (8,16,32):
            results = []
            for div in (48,96):
                C = np.log(32/3)/b
                ts = np.linspace(-C, 32/(1-b), int((32/(1-b)+C)*div)+1)
                ys = np.linspace(0,8,int(div*L*2)+1)
                pieces = []
                for block in np.array_split(ts, (len(ts)+39)//40):
                    t, y = block[:,None], ys[None,:]
                    x = np.sqrt(L*L+2*t)
                    phase = b*x*y
                    signed = 2*np.exp(-(1-b)*t-(1+b)*y*y/2)*(
                        (1-b)*np.cos(phase)+(1+b)*y/x*np.sin(phase))
                    base = np.exp(-t-y*y/2)*abs(x*x+y*y-1)/(L*x)
                    pieces.extend(np.trapz(np.maximum(0,abs(signed)-base),ys,axis=1))
                results.append(2*np.trapz(pieces,ts)/np.pi)
            print("diagnostic beta %.5f L %2d: %.8f %.8f; limit %.8f" %
                  (b,L,*results,constant))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quadrature", action="store_true")
    args = parser.parse_args()
    exact_checks()
    if args.quadrature:
        quadrature()
