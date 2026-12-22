"""Validated rational enclosures of Gaussian-shifted polynomial moments."""
from check import *
y=S.symbols("y")
def exp_encl(z,J=150):
    assert z>=0 and z<J+2
    term=tot=S.Integer(1)
    for k in range(1,J+1):
        term*=z/k; tot+=term
    return tot,tot+term*z/(J+1)/(1-z/(J+2))
def pairsum(cs, intervals):
    lo=hi=S.Integer(0)
    for c,(a,b) in zip(cs,intervals):
        if c>=0:lo+=c*a; hi+=c*b
        else:lo+=c*b;hi+=c*a
    return lo,hi
def normal_moms(mu,n):
    m=[S.Integer(1),mu]
    for k in range(2,n+1):m.append(mu*m[-1]+(k-1)*m[-2]/2)
    return m
def shifted(e,t,K=7):
    assert K%2==1
    d=S.sqrt(e); N=1+2*e+e**2/2; a=2*d
    RR=x*x+y*y
    P=S.Poly((1-t)/N*((1+2*d*x+e*RR-e)**2-e**2/2)+t*(1-4*RR+2*RR**2),x,y)
    den,A=P.clear_denoms(convert=True)
    B=S.Poly(1,x,y,domain=A.domain); base=[(S.Integer(1),S.Integer(1))]
    for j in range(1,K+2):
        B*=A; mx=normal_moms(-(j-1)*a,4*j); my=normal_moms(S.Integer(0),4*j)
        b=sum(c*mx[i]*my[k] for ((i,k),c) in B.terms())/den**j
        assert b>0
        el,eu=exp_encl(j*(j-1)*a**2)
        base.append((b*el,b*eu))
    moments=[pairsum([comb(k,j)*(-1)**(k-j) for j in range(k+1)],base[:k+1]) for k in range(K+2)]
    cl,cu=pairsum([(-1)**j*Z(1,j*(j-1)) for j in range(2,K+1)],moments[2:K+1])
    meanx=sum(c*normal_moms(S.Integer(0),i+1)[i+1]*normal_moms(S.Integer(0),k)[k] for ((i,k),c) in P.terms())
    two_n=(1-t)*(4*e+2*e*e)/N+4*t
    offset=two_n-2*a*meanx+a*a
    L,U=offset-cu-moments[K+1][1]/K,offset-cl
    print("shifted result K =",K," entropy diff endpoints:", L.evalf(17),U.evalf(17),flush=True)
    return L,U
if __name__=="__main__":
    e=Z(1,100); t=thickness(e); lo,hi=shifted(e,t,13); lo0,hi0=shifted(e,e**4,13)
    assert Z("-6.41620520e-7") < lo <= hi < Z("-6.41620509e-7")
    assert Z("-6.16781682e-7") < lo0 <= hi0 < Z("-6.16781671e-7")
    assert hi<lo0 and hi0<0
    print("certified gain", (lo0-hi).evalf(16),(hi0-lo).evalf(16))
