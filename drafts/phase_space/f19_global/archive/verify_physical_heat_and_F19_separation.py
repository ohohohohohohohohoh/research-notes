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

# Independent extra check: the same physical state is NOT an F19 counterexample.
# Sharpen H by angular submean for B<=1 and by the first Fourier coefficient
# for large B. Squared radius x~Exp(1).
k=F(16,20100);hpoly=zeros();hpoly[4]=k;h2=zeros();h2[8]=k*k/4
Hnumlo=1+integ(add(hpoly,scale(one,-1)),6,None)[0]+integ(h2,0,5)[0]
assert F(16,20000)*5**4<1 # true B<1 throughout [0,5]
Tlo=Hnumlo**2/den
# Certified exp(-x) with grid unit 1/16.
el16=sum((F((-1)**j,16**j*fac(j)) for j in range(21)),F())-F(1,16**21*fac(21))
eh16=el16+F(1,16**21*fac(21))
def ex16(x):
    if x is None:return (F(0),F(0))
    y=16*x;assert int(y)==y;return el16**int(y),eh16**int(y)
def tail16(p,a):
    if a is None:return F(),F()
    c=sum(y*fac(j)*sum(F(a**k,fac(k)) for k in range(j+1)) for j,y in enumerate(p) if y)
    z=ex16(a);return tuple(sorted((c*z[0],c*z[1])))
def coeff_at(p,a,width):
    return [sum(p[j]*comb(j,k)*a**(j-k)*width**k for j in range(k,len(p)) if p[j]) for k in range(len(p))]
def bern(p,a,b):
    d=coeff_at(p,a,b-a);n=len(p)-1
    return [sum(F(comb(j,k),comb(n,k))*d[k] for k in range(j+1) if d[k]) for j in range(n+1)]
pA=A[:9]; Bhi=zeros()[:9];Bhi[4]=F(32,20000)
assert min(coeff_at(pA,16,1))>=0
assert min(min(bern(pA,F(j,16),F(j+1,16))) for j in range(256))>=0
def plusup(sc):
    p=add(scale(Bhi,sc),scale(pA,-1))
    assert max(coeff_at(p,16,1))<=0
    total=0
    for j in range(256):
        a,b=F(j,16),F(j+1,16);v=bern(p,a,b)
        if max(v)<=0:continue
        if min(v)>=0: total+=tail16(p,a)[1]-tail16(p,b)[0]
        else:total+=max(v)*(ex16(a)[1]-ex16(b)[0])
    return total
# For c=|cos theta| interpolate convex max(A,Bc) at 0,1/2,1.
# nonzero lag weights w1=2sqrt3/pi-2/3<0.44, w_half=4/pi-2w1<0.41.
# 3.14<pi<22/7 and 1.732<sqrt3<1.733 suffice for these two outward bounds.
Jhi=1+(F(44,100)*plusup(1)+F(41,100)*plusup(F(1,2)))/den
assert Tlo>F(10067,10000) and Jhi<F(10057,10000) and Jhi<Tlo
print("PASS sharp inequality for THIS state: J <",float(Jhi),"<",float(Tlo),"< T.")
