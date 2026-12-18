"""Exact Taylor coefficients of the primary negative disk in root coordinates."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial


def mul(a,b,k):
    c=[F(0)]*(k+1)
    for i,x in enumerate(a[:k+1]):
        for j,y in enumerate(b[:k+1-i]):
            c[i+j]+=x*y
    return c


@lru_cache(None)
def boundary(l,b,m):
    k=l+b-2
    p=[comb((l+m)//2,i) for i in range((l+m)//2+1)]
    p=mul(p,[comb(l,i)*(-1)**(l-i) for i in range(l+1)],k)
    # Expand (v^2-2v-1)^b.
    for _ in range(b):
        p=mul(p,[-1,-2,1],k)
    return (F((-1)**(m+l+b)*2**l*factorial(k),factorial(m)*factorial(l)*factorial(b))
            *sum(p[k-j]*F((-1)**j,2**j*factorial(j)) for j in range(k+1)))


def radmom(k):
    a=2**(k+1)*factorial(k)
    return (F(a),-a*sum(F(1,2**j*factorial(j)) for j in range(k+1)))


def coeffs(n):
    # Keys (t degree, cos(theta) degree, (X cos(theta)+Y sin(theta)) degree).
    # Values: exact constant + exact rational times exp(-1/2).
    out={}
    for p in range(n+1):
        m=n-p
        for b in range(p//2+1):
            l=p-2*b
            if (l+m)%2: continue
            k=l+b
            if k>=2:
                out[p,l,m]=(0,boundary(l,b,m))
            else:
                pol=([1,-1] if k==0 else ([4,-2] if l else [-2,4,-1]))
                v=[radmom((m+l)//2+j) for j in range(len(pol))]
                out[p,l,m]=tuple(F((-1)**m,factorial(m))*sum(c*w[i] for c,w in zip(pol,v)) for i in (0,1))
    return out


def high_bounds(last):
    # Rigorous rational enclosure from the alternating exponential series.
    s_hi=sum(F((-1)**j,2**j*factorial(j)) for j in range(121))
    s_lo=s_hi-F(1,2**121*factorial(121))
    levels=[]
    for k in range(0,last+1,2):
        level={}
        for (p,l,m),(a,b) in coeffs(k).items():
            for i in range(m+1):
                j=(l+m)//2-i
                if not 0<=j<=l: continue
                w=F(comb(m,i)*comb(l,j),2**(l+m))
                key=(p,i,m-i)
                u,v=level.get(key,(0,0))
                level[key]=(u+w*a,v+w*b)
        levels.append(level)
    norms=[]
    for k in range(len(levels)):
        combined={}
        for j,level in enumerate(levels[:k+1]):
            e=k-j; w=F(1,2**e*factorial(e))
            for (p,i,l),(a,b) in level.items():
                key=(p,i+e,l+e)
                u,v=combined.get(key,(0,0))
                combined[key]=u+w*a,v+w*b
        norms.append(sum(max(abs(a+b*s_hi),abs(a+b*s_lo)) for a,b in combined.values()))
    return norms


def low_polys():
    import sympy as s
    t,x,y,ss,pi,rr=s.symbols('t x y ss pi rr',real=True)
    d2=x*x+y*y
    def mean(i,j):
        if i%2 or j%2: return 0
        return F(factorial(i)*factorial(j),4**((i+j)//2)*factorial(i//2)*factorial(j//2)*factorial((i+j)//2))
    def coef(k):
        return sum((a+b*ss)*t**p*sum(comb(m,j)*x**(m-j)*y**j*mean(l+m-j,j)
                   for j in range(m+1)) for (p,l,m),(a,b) in coeffs(k).items())
    n0,n2,n4=[coef(k) for k in (0,2,4)]
    a2=3*((t-x)**2+y*y)/4
    amp=t*t*(-1)/8-t*(x-s.I*y)/4+(x-s.I*y)**2/8
    a4=15*s.expand_complex(amp*s.conjugate(amp))
    mass2=d2-4*t*x+2*t*t
    mass4=-2*t*x*d2+4*t*t*d2
    f2=s.expand(n2+d2*n0/2-rr*(pi*a2-mass2-d2))
    f4=s.expand(n4+d2*n2/2+d2**2*n0/8-rr*(pi*(a4+a2**2/2)-mass4-d2*mass2-d2**2/2))
    return (t,x,y,ss,pi,rr),f2,f4


if __name__=="__main__":
    norms=high_bounds(28)
    m=F(1,9)
    h=sum(norms[j]*m**(2*j-4) for j in range(3,len(norms)))
    tail=70*(m*5)**30/(1-(m*5)**2)/m**4
    assert h<F(16,1000) and tail<F(15,1000)
    (t,x,y,ss,pi,rr),f2,f4=low_polys()
    # Independently match the polynomial used by the Wolfram certificate,
    # exactly, for indeterminates exp(-1/2), pi and R1 after substituting
    # the defining identity R1*(pi/2-1)=4*ss-2.
    import sympy as sy
    pi_sub=2+2*(4*ss-2)/rr
    k0=(3*ss-2)-rr*(pi/4-1)
    assert sy.simplify((f2-k0*((t-x)**2+y*y)).subs(pi,pi_sub))==0
    monoms=[t**4,t**3*x,t*t*x*x,t*t*y*y,t*x**3,t*x*y*y,x**4,x*x*y*y,y**4]
    # Interval arithmetic for the rational quartic upper polynomial.
    import mpmath as mp
    iv=mp.iv; iv.dps=80
    vs=iv.exp(-iv.mpf(1)/2); vp=iv.pi; vr=(4*vs-2)/(vp/2-1)
    centers=[-564870,288116,-219804,68312,75746,75746,-18937,-37874,-18937]
    poly=sy.Poly(f4,t,x,y)
    assert len(poly.terms())==len(monoms)
    for monom,center in zip(monoms,centers):
        cp=sy.Poly(poly.coeff_monomial(monom),ss,pi,rr)
        acc=iv.mpf(0)
        for (i,j,k),v in cp.terms():
            val=iv.mpf(int(v.p))/int(v.q)
            acc+=val*vs**i*vp**j*vr**k
        assert abs(acc-iv.mpf(center)/10**6)<iv.mpf(1)/10**5
    print("degree 2 identity and all 9 quartic coefficients verified")
    print("degrees 6..28 / m^4 <=",float(h),"; analytic tail / m^4 <=",float(tail))
