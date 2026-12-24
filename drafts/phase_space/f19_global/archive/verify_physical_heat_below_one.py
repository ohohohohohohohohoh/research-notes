"""Exact Fraction/BigInt certificate: physical marginal heat increment < 1.
Only python standard library. The parameter epsilon is exactly 1/100."""
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt
eps=F(1,100); den=1+eps**2
HI=2**90
def zeros():return [F(0)]*17
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,k):return [x*k for x in a]
def exp1bound(n):
    return sum((F((-1)**j,fac(j)) for j in range(n+1)),F())
elo,ehi=exp1bound(55),exp1bound(56)
assert 0<elo<ehi<1
def ex(x):
    return (F(),F()) if x is None else (elo**x,ehi**x)
def tail(p,a):
    if a is None: return (F(),F())
    c=sum(y*fac(j)*sum(F(a**k,fac(k)) for k in range(j+1)) for j,y in enumerate(p))
    e0,e1=ex(a); return tuple(sorted((c*e0,c*e1)))
def integ(p,a,b):
    lo,hi=tail(p,a); l,r=tail(p,b)
    return lo-r,hi-l
def srootup(x):
    z=x*HI*HI;return F(isqrt(z.numerator//z.denominator)+1,HI)
one=zeros();one[0]=1
A=zeros();A[0]=1
for j in range(9):A[j]+=eps**2*((-2)**j)*F(comb(8,j),fac(j))
B=zeros();B[4]=2*eps*2**4/201
# Six equal arcs in theta. Their first harmonic means are
# +/- (3/pi) and twice +/- 3/(2pi); 3/pi > 21/22.
K=F(21,22)
l1=integ(add(scale(B,K),scale(A,-1)),5,15)[0]
l2=integ(add(scale(B,K/2),scale(A,-1)),6,14)[0]
Jlo=1+(l1+2*l2)/(3*den)
assert Jlo>F(10048,10000)
S=zeros()
for k in range(0,9,2):
    # Cross of |8,0> and |0,8> after splitter
    S[8-k]+=4*eps**2*F(comb(8,k)**2*fac(k)*2**(8-k),2**8*fac(8))
for j in range(9):
    # Split |8,8> has relative mode 2j and sum mode 16-2j.
    S[16-2*j]+=eps**4*F(comb(8,j)**2*fac(2*j)*2**(16-2*j),2**16*fac(8)**2)
P=add(one,S)
# Integrate angular RMS on each radial bin by Cauchy-Schwarz,
# including the entire infinite tail exactly via gamma moments.
sumup=F()
for a in range(0,41,2):
    b=a+2 if a<40 else None
    w=integ(one,a,b)[1]; ws=integ(P,a,b)[1]
    sumup+=srootup(w*ws)
m2hi=2*(sumup/den)**2
assert m2hi<F(14172,10000)**2
Dhi=m2hi-Jlo**2
assert Dhi<F(999,1000)
print("PASS: J >",float(Jlo),"m^2 <",float(m2hi),"m^2-J^2 <",float(Dhi),"< 0.999")
