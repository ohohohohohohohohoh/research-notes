"""Targeted numerical search for P=(b+z^d/sqrt(2^d d!))^2.

The average of the negative part in angle is analytic. Only the radial
integral is approximated. This file is independent of the integer certificate.
"""
from math import comb, factorial, sqrt, pi
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_genlaguerre, roots_laguerre


def negative_angle(c, a, h):
    """Average [-c-a*cos(t)-h*cos(2t)]_+ for h>=0, a real."""
    if np.all(h == 0):
        if np.all(a == 0):
            return np.maximum(-c,0.)
        raise ValueError("unexpected zero second harmonic")
    h=np.maximum(h,np.finfo(float).tiny)
    discr=a*a-8*h*(c-h)
    root=np.sqrt(np.maximum(discr,0.))
    # The stable quadratic formula keeps the small root for large b.
    tmp=-.5*(a+np.copysign(root,a))
    with np.errstate(divide="ignore",invalid="ignore",over="ignore"):
        r1=tmp/(2*h)
        r2=np.divide(c-h,tmp,out=np.zeros_like(tmp),where=tmp!=0)
    lo=np.arccos(np.clip(np.maximum(r1,r2),-1,1))
    hi=np.arccos(np.clip(np.minimum(r1,r2),-1,1))
    val=-(c*(hi-lo)+a*(np.sin(hi)-np.sin(lo))+.5*h*(np.sin(2*hi)-np.sin(2*lo)))/pi
    return np.where(discr>0,np.maximum(val,0),0.)


def radial_data(d,u):
    g=sqrt(comb(2*d,d))/2**d
    t=2**(1-d/2)
    f=sqrt(factorial(d))
    j=sqrt(factorial(2*d))
    ud=u**(d/2)
    return (g*g*eval_genlaguerre(2*d,0,u),
            t*t*(-1)**d*eval_genlaguerre(d,0,u),2*t*ud/f,
            2*g*t*(-1)**d*f/j*ud*eval_genlaguerre(d,d,u),
            2*g*ud*ud/j)


def integrand(data,b):
    c0,c2,a3,a1,h2=data
    return negative_angle(c0+c2*b*b+b**4,a3*b**3+a1*b,h2*b*b)


def gap(d,b):
    return 1-comb(2*d,d)/4**d+(2-2**(2-d))*b*b


if __name__ == "__main__":
    points=np.r_[0,np.geomspace(.025,30,60)]
    def scan(n):
        y,weights=roots_laguerre(n)
        results=[]
        for d in range(1,17):
            data=radial_data(d,2*y)
            for b in points:
                v=2*(weights@integrand(data,b))/gap(d,b)
                results.append((v,d,b))
        return sorted(results,reverse=True)
    fine=scan(240)
    print("coarse/fine maxima",scan(120)[0],fine[0])
    for d in (1,2,4,8,16):
        _,_,b=next(row for row in fine if row[1]==d)
        def density(y):
            return np.exp(-y)*float(integrand(radial_data(d,np.array([2*y])),b)[0])
        value,err=quad(density,0,160,points=np.arange(1,160),limit=1600,epsabs=1e-9,epsrel=2e-8)
        print(d,f"b={b:.5g}",f"adaptive ratio={2*value/gap(d,b):.8f}",f"quadrature est.={2*err/gap(d,b):.2g}")
