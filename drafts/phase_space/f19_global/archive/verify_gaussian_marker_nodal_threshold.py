"""Outward rational check of the n=1050 high-variance threshold; stdlib only."""
from fractions import Fraction as F
from math import factorial
q=F(19,20); m=2/(1+q); c=(1+q)/(1-q); v=4*q*q/(1-q*q)
rt=F(141421357,100000000); assert rt*rt>2
pi_lo,pi_hi=F(3141592653,10**9),F(3141592654,10**9)
# Machin pi=16 atan(1/5)-4 atan(1/239), both interval-bracketed by alternating series.
def atan_br(x):
    terms=[(-1)**k*x**(2*k+1)/(2*k+1) for k in range(14)]
    return sum(terms),sum(terms[:-1])
a0,a1=atan_br(F(1,5)); b0,b1=atan_br(F(1,239))
assert pi_lo<16*a0-4*b1 and pi_hi>16*a1-4*b0
# log 2=2 atanh(1/3), geometric tail.
x=F(1,3); s=sum(2*x**(2*k+1)/(2*k+1) for k in range(13))
log_hi=s+2*x**27/(27*(1-x*x))
a=2*rt/pi_lo; C=4/pi_lo*(pi_hi**2/24+log_hi-F(1,2))
E=1/sum((c/v)**k/factorial(k) for k in range(15))
u=2*c-2*v*(1-E); base=8+2*v-2*c; assert base>0
A=m*m*a
B=m*m/4*(a*base+(a+rt)*u)+C*m*m*(4+4/(1-q*q))
assert A<F(947079,10**6) and B<F(55532,1000)
assert 1050*(1-A)>B
print('Certified: A < 0.947079, B < 55.532; 1050*(1-A)-B >',float(1050*(1-A)-B))

