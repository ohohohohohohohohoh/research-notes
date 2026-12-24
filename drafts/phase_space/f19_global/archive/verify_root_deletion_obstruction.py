"""Exact coefficients for root deletion obstruction examples (stdlib rationals)."""
from fractions import Fraction as F
from math import factorial, comb

def exact_gap_coeffs(poly, N):
    poly=poly+[F(0)]*(N+1-len(poly))
    b=[F(1)]
    for j in range(1,N+1):
        b.append((poly[j]-sum(b[l]*b[j-l] for l in range(1,j)))/2)
    hs=[(2**j)*factorial(j)*b[j]**2 for j in range(N+1)]
    ds=[sum(hs[l]*hs[k-l] for l in range(k+1))-factorial(k)*poly[k]**2 for k in range(N+1)]
    for k,d in enumerate(ds):
        w=[F(comb(k,j),2**k) for j in range(k+1)]
        xi=[b[j]*b[k-j]/w[j] for j in range(k+1)]
        assert d==factorial(k)*(sum(v*x*x for v,x in zip(w,xi))-sum(v*x for v,x in zip(w,xi))**2)
        assert d>=0
    return ds

for n in range(1,17):
    P=[F(1,factorial(k)) for k in range(n+1)]
    d=exact_gap_coeffs(P,n+3)
    assert all(x==0 for x in d[:n+1])
    assert d[n+1]==F(2**n-1,factorial(n+1))
# F=(1+tz)(1+itz) is obtained by replacing z -> (1+i)z in the n=2 example.
assert exact_gap_coeffs([F(1),F(1),F(1,2)],3)[3]*2**3==4
assert exact_gap_coeffs([F(1),F(1)],2)[2]==F(1,2)
print("PASS exact Gaussian variance and leading coefficients through degree 16; all-factor comparison proved analytically.")

