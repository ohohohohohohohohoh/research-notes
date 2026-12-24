"""Exact bounds for all cardinalities in LACUNARY_SQUARE_GLOBAL_BOUND.md."""
from fractions import Fraction as F
pi0=F(314159,100000); r=F(1415,1000)
assert r*r>2
assert F(257,512)/pi0 < F(41,100)**2
assert 4*257*F(2)**-255 < F(1,1000)**2
v=F(5,8)**64
assert 2*v/(1-v)<F(1,1000)
w=F(1,1000)
c1=F(41,100)+4/pi0+2*w+2*r*w*w+r*w
c2=F(96,100)+2*r*w*w+3*r*w
assert c1<F(171,100) and c2<F(97,100)
assert 4*r/pi0<2*F(96,100)
print("PASS: uniform Schur/collective vacuum constants and margins",float(c1),float(c2))

