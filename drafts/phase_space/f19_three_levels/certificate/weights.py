"""Outward one-dimensional quadrature. Python integers and Fraction only."""
from fractions import Fraction as F
from math import comb, isqrt
from functools import lru_cache
BITS=60
S=1<<BITS
Z=1<<272

def require(ok,why):
    if not ok: raise ArithmeticError(why)

class I:
    def __init__(self,a,b=None):
        self.a=F(a)
        self.b=self.a if b is None else F(b)
        require(self.a<=self.b,'reversed interval')
    def __neg__(self): return I(-self.b,-self.a)
    def __add__(self,o):
        o=box(o)
        return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __sub__(self,o): return self+(-o)
    def __rsub__(self,o): return o+(-self)
    def __mul__(self,o):
        if not isinstance(o,I):
            return I(self.a*o,self.b*o) if o>=0 else I(self.b*o,self.a*o)
        v=(self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b)
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=box(o)
        require(o.a>0,'denominator')
        return self*I(1/o.b,1/o.a)
    def __rtruediv__(self,o): return box(o)/self
    def fixed(self):
        l,h=int(self.a*S//1),int(-((-self.b*S)//1))
        require(-3*S<l<=h<3*S and h-l<=2,'coarse integral')
        return [l,h]

def box(x): return x if isinstance(x,I) else I(x)
def sqrtbox(x):
    x=box(x)
    return I(F(isqrt(x.a*Z*Z//1),Z),F(isqrt(x.b*Z*Z//1)+1,Z))

@lru_cache(None)
def small_atan(x):
    if x<0: return -small_atan(-x)
    require(x<=F(1,2),'atan range')
    # Alternating sum through term 159. Bracket termwise flooring
    # (including signed terms), and the positive next term.
    p,q=x.numerator,x.denominator
    num,den=p*Z,q
    a=0
    for k in range(160):
        a+=num//(den*(2*k+1))
        num*=-p*p
        den*=q*q
    require(0<=num<den*321,'atan residual')
    return I(F(a,Z),F(a+161,Z))

PI=16*small_atan(F(1,5))-4*small_atan(F(1,239))
SQ=sqrtbox(2*PI)
def atan(x):
    return small_atan(x) if x<=F(1,2) else PI/4+small_atan((x-1)/(1+x))

@lru_cache(None)
def gauss(x):
    """e^(-x^2/2), integral_0^x e^(-u^2/2) du by signed floor division."""
    require(0<=x<=8,'Gaussian range')
    if not x: return I(1),I(0)
    y=-x*x/2
    num,den=Z,1
    a=b=0
    for k in range(257):
        a+=num//den
        b+=num//(den*(2*k+1))
        num*=y.numerator
        den*=y.denominator*(k+1)
    require(-den<num<=0,'Gaussian residual')
    return I(F(a-1,Z),F(a+257,Z)),I(F(b-1,Z),F(b+257,Z))*x

def bern(ms,x,h):
    loc=[sum(f*comb(i,j)*(-x)**(i-j) for j,f in enumerate(ms[:i+1]))/h**i
         for i in range(5)]
    w=[comb(4,i)*sum(loc[i+j]*((-1)**j*comb(4-i,j)) for j in range(5-i))
       for i in range(5)]
    require(all(t.a>0 for t in w),'negative Bernstein mass')
    return w

def pack(row):
    return [v for u in row for v in box(u).fixed()]

def gauss_table(d,polar):
    h=F(1,d)
    out=[]
    for i in range(8*d):
        x=i*h; y=x+h
        ex,ax=gauss(x); ey,ay=gauss(y)
        ms=[ay-ax,ex-ey]
        for k in range(2,6):
            ms.append(ms[k-2]*(k-1)+ex*x**(k-1)-ey*y**(k-1))
        if polar:
            ms=ms[1:]
            r=min(max(F(1),x),y)
            peak=gauss(r)[0]*r*h
        else:
            ms=[m/SQ for m in ms[:5]]
            peak=0
        out.append(ms[:3]+bern(ms,x,h)+[peak])
    if not polar:
        out=[[r[0],-r[1],r[2]]+r[3:8][::-1]+[0] for r in reversed(out)]+out
    return [pack(row) for row in out]

def anti(t):
    d=1+t*t
    a=atan(t)
    b=t/(2*d)+a/2
    c=t/(4*d*d)+3*b/4
    return [c,I(-1/(4*d*d)),b-c,I(-1/(2*d)+1/(4*d*d)),a-2*b+c]

def angular(d):
    table=[]
    h=F(1,d)
    for rot in range(4):
        for j in range(d):
            x=j*h; y=x+h
            p=(atan(y)-atan(x))/PI
            re=(y/(1+y*y)-x/(1+x*x))/PI
            im=((1-x*x)/(1+x*x)-(1-y*y)/(1+y*y))/(2*PI)
            for _ in range(rot): re,im=-im,re
            ms=[(v-u)/PI for u,v in zip(anti(x),anti(y))]
            table.append(pack([p,re,im]+bern(ms,x,h)+[0]))
    return table

if __name__=='__main__':
    for d in [2,4,8,16,32]:
        for f in (False,True):
            rows=gauss_table(d,f)
            if f: angular(d)
            print('tables',d,f,len(rows),flush=True)
