"""Conservative rational bounds for the even H^2 >= 2M auxiliary counterexample.
Uses Archimedean 314/100 < pi < 22/7. No numerical quadrature."""
from fractions import Fraction as Q
from math import factorial

p_lo, p_hi = Q(314,100), Q(22,7)
b_lo, b_hi = Q(1), Q(13,10)
assert 2*b_lo**2 < p_lo < p_hi < 2*b_hi**2
def exp_upper(x,N=36):
    terms = [x**j/factorial(j) for j in range(N+1)]
    r=x/(N+2); assert r<1
    return sum(terms)+terms[-1]*x/(N+1)/(1-r)
def exp_lower(x,N=36):
    return sum(x**j/factorial(j) for j in range(N+1))
assert exp_upper(p_hi)<25 and exp_lower(p_lo)>21
assert exp_upper(p_hi) < Q(47,2)
assert exp_upper(Q(13,1000)) < Q(102,100)
assert b_hi*exp_upper(p_hi/4)<3
t,r=Q(1,10**6),Q(1,100)
u_lo,u_hi=1/(4*b_hi),1/(4*b_lo)
q_lo=Q(1,25)
err=t/(4*r*r) + 2*b_hi*exp_upper(b_hi*r)*r*r
assert err<Q(3,1000)<q_lo*u_lo/2
d_upper=-20*t*q_lo*u_lo + t*t*(Q(3,2)*u_hi)**2
assert d_upper < -Q(15,10**8)
# H(F_0)=2sinh(pi)<47/2 ; H(G)<47/2+t*3<24
assert Q(47,2)+3*t<24
k=25
first=2*(4*p_hi)**k*factorial(k)/factorial(2*k)
tail=first/(1-2*p_hi/(2*k+1))
assert tail<Q(4,10**12)
err_poly=3*(48+tail)*tail
assert err_poly<Q(1,10**9)
print("PASS: d(H^2-2M) bound, finite perturbation, and degree-48 polynomial reduction.")
print("Upper H(G)^2-2M(G):",float(d_upper))
print("H-tail, polynomial-difference bounds:",float(tail),float(err_poly))