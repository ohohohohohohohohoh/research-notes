"""Exact rational checks of the conservative sparse-Fock constant (stdlib only)."""
from fractions import Fraction as Q
from math import factorial

def reciprocal_exp_upper(x, degree=30):
    return 1 / sum(x**i / factorial(i) for i in range(degree+1))

def P(m): return 70*m**4+140*m**3+170*m**2+100*m+24
def moment_from_Jacobi(m):
    row=(m*(m-1),-4*m*m,6*m*m+6*m+2,-4*(m+1)**2,(m+1)*(m+2))
    return sum(v*v for v in row)
# Two degree-four polynomials agree if they agree at five distinct points.
assert all(moment_from_Jacobi(m)==P(m) for m in range(5))
assert Q(71,10)**2<51
p=reciprocal_exp_upper(Q(568,111))+reciprocal_exp_upper(Q(8))
assert p<Q(64,10000)
A=Q(949615,10**6)
assert Q(P(100),108*100**4)<A**8
# pi>3.14 suffices for the angular bound.
assert (Q(2)/Q(314,100))**4*Q(20201,10000)<Q(760,1000)**4
assert Q(760,1000)<A
assert A/(1-p)**2 < Q(962,1000)
assert 6**2 > 16*Q(204,100)
print('All sparse-subspace scalar checks passed.')
print('Rational upper bounds: p =',float(p),' ; ratio =',float(A/(1-p)**2))
