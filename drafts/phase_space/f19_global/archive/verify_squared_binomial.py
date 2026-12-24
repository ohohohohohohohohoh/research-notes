"""Rational checks; analytic inequalities and all n>=25 monotonicity in companion note."""
from fractions import Fraction as F
n=25
pi0,pi1 = F(314159,100000), F(314160,100000)
assert F(64*(n+1),n*n)/(2*pi0) < F(66,100)**2
# (2^(1-n/2) (pi(n+1)/2)^1/4)^4
assert F(2)**(4-2*n)*pi1*(n+1)/2 < F(1,1000)**4
v = (1120+F(1120,n)+F(680,n*n)+F(200,n**3)+F(24,n**4))/1728
assert v < F(96,100)**8
assert F(66,100)+4/pi0+F(1,1000)**2+F(1415,1000)*F(1,1000)<F(194,100)
assert F(96,100)+F(1415,1000)*F(1,1000)<F(962,1000)
assert F(1415,1000)**2>2
print("PASS: all rounded bounds certified by rationals; analytic n>=25 and all-amplitudes proof in note.")

