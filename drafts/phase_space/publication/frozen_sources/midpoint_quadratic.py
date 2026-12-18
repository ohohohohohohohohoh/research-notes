"""Integer certificate for all centered quadratics P(z)=z^2-b, b complex.

A phase rotation makes b>=0. For b>=14 an analytic tail bound suffices.
On 0<=b<=14, intervals in b, |Z|^2 and argument cover the entire continuum.
"""
from fractions import Fraction
from math import isqrt
import numpy as np
from midpoint_certificate import SCALE, ceildiv, exp_minus


def cos_grid(size, unit):
    vals=[(unit,unit),(-unit,-unit)]
    while len(vals)-1<size:
        half=len(vals)-1
        nxt=[None]*(2*half+1)
        for j in range(half+1):
            if j==half:
                nxt[j]=(0,0)
            else:
                lo,hi=vals[j]
                a=isqrt((unit+lo)*unit//2)
                b=isqrt(ceildiv((unit+hi)*unit,2))+1
                nxt[j]=(a,min(unit,b))
        for j in range(half):
            lo,hi=nxt[j]
            nxt[2*half-j]=(-hi,-lo)
        vals=nxt
    return np.array([v[1] for v in vals[:-1]],dtype=np.int64)


if __name__=="__main__":
    H,K,T=64,64,32
    prob=1<<30
    amp=1<<16
    cos_unit=1<<20
    survival=[exp_minus(i,2*H) for i in range(T*H+1)]
    wl=np.array([(survival[i][0]-survival[i+1][1])*prob//SCALE
                 for i in range(T*H)],dtype=np.int64)
    wh=np.array([ceildiv((survival[i][1]-survival[i+1][0])*prob,SCALE)
                 for i in range(T*H)],dtype=np.int64)
    assert np.all(wl>=0) and int(wh.sum())<=prob+T*H
    dc=cos_unit-cos_grid(K,cos_unit)
    i=np.arange(T*H,dtype=np.int64)
    # Bounds for the integer intermediates below, including weighted sums.
    assert 2*14*H*(T*H)*(2*cos_unit)<2**63
    assert (prob+T*H)*K*(4*T*H**2)<2**63
    assert (prob+T*H)*2*T*amp<2**63
    worst=None
    for j in range(14*H):
        # E_angle |u exp(it)-b| >= max(u,b)+min(u,b)^2/(4 max(u,b)).
        large=np.maximum(i,j)
        small=np.minimum(i,j)
        lower=large*amp//H+(small**2*amp)//(4*np.maximum(1,large)*H)
        mean=Fraction(int(wl@lower),prob*amp)
        # Intervals are [i,i+1]/H and [j,j+1]/H. Use the exact distance
        # between the intervals and the left angular endpoint in each sector.
        dist=np.maximum(0,np.maximum(i-j-1,j-i-1))
        intercept=4*(i+1)*H-2*H**2-dist**2
        values=intercept[:,None]-(2*j*i[:,None]*dc[None,:])//cos_unit
        angle_sum=np.maximum(values,0).sum(axis=1)
        neg=Fraction(int(wh@angle_sum),prob*H**2*K)
        margin=mean**2-2-Fraction((j+1)**2,H**2)-2*neg
        assert margin>0,(j,float(margin))
        worst=margin if worst is None else min(worst,margin)
    print("Certified all",14*H,"closed parameter intervals.")
    print("Uniform LHS-to-RHS additive slack on [0,14] exceeds",
          (worst.numerator*1000//worst.denominator)/1000)
