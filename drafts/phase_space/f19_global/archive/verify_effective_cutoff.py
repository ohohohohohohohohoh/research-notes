"""One-sided rational arithmetic checker for the explicit F19 coarse-cutoff constants."""
from fractions import Fraction as Q
from math import isqrt, factorial
N=10**8
def rup(x):
    m=isqrt(x.numerator*N*N//x.denominator)
    return Q(m+1,N)
def rdown(x):
    return Q(isqrt(x.numerator*N*N//x.denominator),N)
def recip_exp(x):
    return 1/sum(x**j/factorial(j) for j in range(45))
# Machin pi enclosure
def atanbd(x):
    s=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(16))
    return s,s+x**33/33
lo1,hi1=atanbd(Q(1,5));lo2,hi2=atanbd(Q(1,239))
pi0,pi1=16*lo1-4*hi2,16*hi1-4*lo2
def constants(g,B):
    q=1/(1+g);b=16/rdown(pi0)
    F=(2/(1+q))**2/(pi0*rdown(Q(2)))
    K=pi1**2/24*(4+4*rup(2/g)+(4+pi1)/g)
    lam=4*(F+K/B**2)
    C=3*rup(Q(2))*b+16*rup(Q(2))*(B+rup(pi1*(2+1/g)))
    return b,lam,C
b,lam,C=constants(Q(1,20),80)
assert lam<Q(990,1000) and 2*C <4100
b,lam,C=constants(Q(1,40),160)
assert lam<Q(944,1000) and C<3920
assert C/(1-lam)+3*b<70100
assert 72000000/rdown(Q(2))<51000000
t=Q(1,1000); ep=Q(11,10000)
assert Q(70100,72000000)<t
assert recip_exp(Q(220**2,4))+t < ep
assert lam+16*(t+recip_exp(Q(3600,164))) < Q(961,1000)
beta=Q(961,1000)
assert 125*(2*(1-beta)-13*t)>4+4*beta+4*ep
a=Q(2,1000); K=2/(1-a*a)*(rup(pi1)+2*a)
assert 1-125*a*K>Q(1,10)
print('All two-sided-cutoff and explicit-onset scalar inequalities passed.')
