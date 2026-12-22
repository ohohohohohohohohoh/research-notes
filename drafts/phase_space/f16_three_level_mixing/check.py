#!/usr/bin/env python3
"""Reproduce the positivity boundaries and rigorous entropy intervals. Requires Python 3, SymPy."""
import sympy as S
from math import factorial, comb
s,x,R=S.symbols("s x R")
Z=S.Rational
f=Z(1,2)-(s*s-1)**2

def thickness(e):
    d=S.sqrt(e); N=1+2*e+e**2/2
    D=2*(1-d*s)**4-4*d*d*(1-d*s)**2+d**4
    C=S.Poly(S.diff(f,s)*D-f*S.diff(D,s),s).clear_denoms()[1].primitive()[1]
    assert C.count_roots(Z(1,2),Z(4,3))==1
    zz=S.nsolve(C.as_expr(),1,prec=60); lm=e**4*(f/D).subs(s,zz)
    t_star_est=lm/(N+lm)
    print("epsilon:",e,"critical numerator:",C.as_expr())
    print("s* (approx):",zz.evalf(36),"minimum admixture (approx):",t_star_est.evalf(36))
    den=10**32
    lo=Z(int(t_star_est*den),den); hi=lo+Z(1,den)
    def H(t): return S.Poly((N*t/(1-t))*D-e**4*f,s)
    # The interval [1/2,4/3] contains the negative annulus radii;
    # for the upper bound strict positivity follows from no roots and H(1)>0.
    assert H(hi).count_roots(Z(1,2),Z(4,3))==0 and H(hi).eval(1)>0
    # The lower number fails at an explicitly rational point inside the annulus.
    sg=Z(int(zz*10**18),10**18)
    assert f.subs(s,sg)>0 and H(lo).eval(sg)<0
    assert hi < e**4
    print("verified enclosure:",lo,hi)
    return hi

def entropy(e,t,K=17,verbose=True):
    assert K>=3 and K%2==1
    d=S.sqrt(e); N=1+2*e+e**2/2
    U=(1-t)/N*((1+2*d*x+e*R-e)**2-e**2/2)+t*(1-4*R+2*R**2)-1
    U=S.Poly(U,x,R); base=U.clear_denoms(convert=True)
    den,A=base
    def moment(j,B):
        return sum((c*factorial(i//2+k)*Z(comb(i,i//2),4**(i//2)) for ((i,k),c) in B.terms() if i%2==0),S.Integer(0)) / den**j
    B=A
    assert moment(1,B)==0
    partial=S.Integer(0)
    for i in range(2,K+2):
        B=B*A; m=moment(i,B)
        if i<=K: partial+=(-1)**i*m*Z(1,i*(i-1))
    two_n=(1-t)*(4*e+2*e*e)/N+4*t
    lower=two_n-partial-m/K; upper=two_n-partial
    if verbose: print("h-h0 lower, upper (rounded for display only; use fractions to compare):",lower.evalf(22),upper.evalf(22))
    return lower,upper

if __name__=="__main__":
    thickness(Z(1,100))
    e=Z(1,10000); t=thickness(e)
    lo,hi=entropy(e,t)
    lo0,hi0=entropy(e,e**4)
    assert hi<0 and hi<lo0
    print("Strict comparisons certified with rational arithmetic: optimized admixture h < paper's admixture h < vacuum h." if hi0<0 else "Diagnostic only")
    print("Certified gain [h(paper)-h(near-threshold)]:", (lo0-hi).evalf(16), (hi0-lo).evalf(16))
