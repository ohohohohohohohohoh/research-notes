"""Exact scalar checks only for the local proof; source circle lemma is separate."""
from fractions import Fraction as Q
from math import factorial
s=256; pi_lo=Q(314,100);pi_hi=Q(315,100)
# log 2 > 3/5, e.g. log 2=2 sum ((1/3)^(2k+1)/(2k+1))>2/3
assert 655360*Q(3,5)>=6*s*s
assert Q(4*373,s*s)*(1+Q(1415,1000))*Q(1415,1000)<Q(78,1000)
# exp(-x)<=1/(1+x+x*x/2) for x>=0.  These bounds are deliberately crude.
def e(x): return 1/(1+x+x*x/2)
r=Q(s*s); eps=e(r); sqrt_a=e(3*r);a=e(6*r)
assert eps<Q(1,1000)
assert 2*eps + e(Q(11,2)*r) < 1
assert 8*Q(33,10)*(Q(15,10)*sqrt_a +Q(18,10)*e(r/16))<Q(1,1000)
assert 2*(Q(15,10)*sqrt_a +Q(18,10)*e(r/8))<Q(1,1000)
coef=2/pi_lo+Q(1,1000)+Q(78,1000)+Q(4,1000)/pi_lo
assert coef<Q(72,100) and 4/(pi_hi*Q(1001,1000))>Q(72,100)
print('Explicit local scalar checks passed; conditional on circle-comparison lemma.')
