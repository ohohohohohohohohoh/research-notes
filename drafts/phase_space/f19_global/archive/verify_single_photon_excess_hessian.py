"""Exact rational checks for the single-photon excess second variation."""
from fractions import Fraction as R
from math import factorial, comb

def alt_exp_half(k):
    return sum((R(-1,2)**i)/factorial(i) for i in range(k+1))
def atan_partial(x,k):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(k+1))
def pi_bounds():
    a,b = R(1,5),R(1,239)
    return 16*atan_partial(a,9)-4*atan_partial(b,10),16*atan_partial(a,10)-4*atan_partial(b,9)
p0,p1 = pi_bounds()
h0,h1 = alt_exp_half(13), alt_exp_half(14)
assert 3 < p0 < p1 < 4 and R(60653,100000) < h0 < h1 < R(60654,100000)
e0,e1=(4*h0-2)/(p1/2-1),(4*h1-2)/(p0/2-1)
l0_min = -2+3*h0+e0*(1-p1/4)
l0_max = -2+3*h1+e1*(1-p0/4)
assert R(-21,1000)<l0_min<=l0_max<R(-19,1000)
assert e0 > 0 and e0*(35*p0/32-1)>R(9,5)>1+R(3,8)
# I_k is a pair p+q exp(-1/2); integral moments obey T_j=2j T_(j-1)-2 exp(-1/2).
mom=[(R(2),R(-2))]
for j in range(1,4):
    p,q=mom[-1]; mom.append((2*j*p,2*j*q-2))
def lag_int(k):
    return tuple(sum(R((-1)**j*comb(k,j),factorial(j))*mom[j][c] for j in range(k+1)) for c in [0,1])
assert lag_int(0)==(2,-2) and lag_int(2)==(2,-3) and lag_int(3)==(-2,R(10,3))
assert R(comb(6,3),4*2**3)==R(5,8) and R(comb(8,4),4*2**4)==R(35,32)
print("PASS rational constants, nodal integrals I_0,I_2,I_3; L0 in",float(l0_min),float(l0_max))

