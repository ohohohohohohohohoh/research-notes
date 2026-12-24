"""Exact rational quartic coefficients of the soft-chi-square generator.
F=1+eps*z**3+d*eps**2*z**6, d real.  Sympy is used only for exact
polynomial expansion and rational integration; no grids/floating passes.
See SOFT_GENERATOR_THRESHOLD_CUBIC_QUARTIC_RESONANCE.md.
"""
import sympy as s
z,Z,b,B,d,c=s.symbols('z Z b B d c')
Q=s.Rational
t=z*Z
N=5

def mul(a,b):
    return [s.expand(sum(a[j]*b[i-j] for j in range(i+1)
                         if j<len(a) and i-j<len(b)))
            for i in range(N)]

def add(*args):
    return [s.expand(sum(a[i] if i<len(a) else 0 for a in args))
            for i in range(N)]

def scale(a,k):
    return [s.expand(k*x) for x in a]

def inv(a):
    out=[Q(1)/a[0]]
    for i in range(1,N):
        out.append(s.expand(-sum(a[j]*out[i-j] for j in range(1,i+1))/a[0]))
    return out

def marg(p,j=0):
    # Integral of b^m bar(b)^n against CN(0,1); B moment inserts |b|^2.
    poly=s.Poly(s.expand(p),z,Z,b,B)
    return s.expand(sum(co*s.factorial(m+j)*z**i*Z**k
                        for (i,k,m,n),co in poly.terms() if m==n))

def radial(p,alpha):
    # Integral of z^i bar(z)^j exp(-alpha |z|^2) d^2z/pi.
    poly=s.Poly(s.expand(p),z,Z)
    return s.expand(sum(co*s.factorial(i)/s.Integer(alpha)**(i+1)
                        for (i,j),co in poly.terms() if i==j))

# K=e^-|z|^2 K_poly, B=e^-|z|^2 B_poly.
# Square modulus of the analytic pair product; binomial sqrt to order 4.
P=mul([1,(z+b)**3,d*(z+b)**6,0,0],
      [1,(z-b)**3,d*(z-b)**6,0,0])
Pbar=mul([1,(Z+B)**3,d*(Z+B)**6,0,0],
         [1,(Z-B)**3,d*(Z-B)**6,0,0])
tseries=mul(P,Pbar); tseries[0]-=1
sq=[1,0,0,0,0]; power=[1,0,0,0,0]
for k in range(1,N):
    power=mul(power,tseries)
    sq=add(sq,scale(power,s.binomial(Q(1,2),k)))
K=[marg(p) for p in sq]
Bpoly=[marg(p,1) for p in sq]
Ki=inv(K)
Ki2=mul(Ki,Ki)

# w=e^-2|z|^2 W_poly. Derivative with respect to original F argument
# evaluated at 2z equals 2^-k times derivative of F(2z).
F2=[1,(2*z)**3,d*(2*z)**6,0,0]
Fbar2=[1,(2*Z)**3,d*(2*Z)**6,0,0]
W=[0]*N
for k in range(7):
    W=add(W,scale(mul([s.diff(f,z,k)/2**k for f in F2],
                      [s.diff(f,Z,k)/2**k for f in Fbar2]),
                  (-1)**k/s.factorial(k)))

def D(f):
    return s.expand(s.diff(f,z,Z)-2*z*s.diff(f,z)-2*Z*s.diff(f,Z)+(4*t-2)*f)
def Uz(f):
    return s.expand(s.diff(f,z)-2*Z*f)
def UZ(f):
    return s.expand(s.diff(f,Z)-2*z*f)

R1=mul(mul(W,W),Ki)
R2=mul(mul(mul(W,W),Bpoly),Ki2)
R3=mul(mul(W,list(map(D,W))),Ki)
R4=mul(mul(list(map(Uz,W)),list(map(UZ,W))),Ki)

# Phi'(0)=c(T-B_tot)+I-int s^2 B-1/4 int s Delta w-1/8 int |grad w|^2/K.
# Each w-factor has e^-2t, each K or B e^-t, so the last four terms use e^-3t.
coefs=[]
for k in range(N):
    vals=[radial(K[k]-Bpoly[k],1),radial(R1[k],3),
          radial(R2[k],3),radial(R3[k],3),radial(R4[k],3)]
    result=s.expand(c*vals[0]+vals[1]-vals[2]-vals[3]-vals[4]/2)
    coefs.append(result)
    print("order",k,"individual",vals,"total",result)
assert coefs[0]==coefs[1]==coefs[3]==0
assert s.expand(coefs[2]-(Q(28,3)-36*c))==0
q=s.expand(coefs[4].subs(c,Q(7,27)))
assert q==(-1199360*d*d+842240*d-159296)/81
assert s.expand(q.subs(d,0))==-Q(159296,81)
arg=s.solve(s.diff(q,d),d)[0]
maximum=q.subs(d,arg)
assert arg==Q(329,937) and maximum==-Q(396736,2811)<0
print("threshold quartic",q,"max",maximum,"at d",arg)
print("PASS exact rational quartic coefficients")
