"""Deterministic one-worker discovery on genuine one-mode sinusoidal phase words.
Usage: python PHASE_WORD_DISCOVERY.py [--fine]. No claim of rigorous spatial quadrature."""
import os
for n in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"]:
    os.environ[n]="1"
import sys,math,json
import numpy as np
from scipy.special import jv
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import factorial,pi
fine="--fine" in sys.argv
def cutoff(amp):
    x=abs(amp)/2
    for m in range(max(0,int(x)),100):
        b=2*x**(m+1)/factorial(m+1)/(1-x/(m+2))
        if b<1e-12: return m
def addshift(out,old,coef,s,axis):
    n=old.shape[axis]
    if abs(s)>=n: return
    z,y=(slice(s,n),slice(0,n-s)) if s>0 else ((slice(0,n+s),slice(-s,n)) if s<0 else (slice(None),slice(None)))
    if axis==1: out[:,z]+=coef[:,None]*old[:,y]
    else: out[z,:]+=coef[None,:]*old[y,:]
def calc(word,h,R):
    v=np.arange(-round(R/h),round(R/h)+1)*h; r=v[:,None]**2+v[None,:]**2
    w=np.exp(-r)/pi
    A=np.exp(-r/4).astype(complex)
    for name,t,k,theta in word:
        axis=1 if name=="Q" else 0; sign=1 if axis==1 else -1
        z=sign*int(round(k/(2*h)))
        assert abs(abs(z)*2*h-k)<1e-8
        W=np.zeros_like(w); B=np.zeros_like(A)
        x=-2*t*np.sin(k*v+theta)
        N=cutoff(2*t); K=cutoff(t)
        for s in range(-N,N+1):
            addshift(W,w,jv(s,x),z*s,axis)
        for s in range(-K,K+1):
            c=(1j**s)*jv(s,t)*np.exp(1j*s*(theta+k*v/2))
            addshift(B,A,c,2*z*s,axis)
        w,A=W,B
    gain=h*h
    normA=float(np.sum(abs(A)**2)*gain/(2*pi))
    H=float(np.sum(abs(A))*gain/(4*pi));J=float(np.sum(abs(w))*gain)
    wm=float(np.sum(w)*gain); pw=float(np.sum(w*w)*gain*2*pi)
    return dict(Ratio=J/H**2,Excess=(J-1)/(H**2-1) if H*H>1.0000001 else None,J=J,T=H*H,normA=normA,massW=wm,purityW=pw)
# Two nontrivial axial amplitudes. Coherent/displacement-like cases do not
# compete in the moderate-area ranking unless T>=1.1.
def cases():
    out={}
    # Rank gradients: at small grating period sin/cos quadratures and commutation phases differ.
    for k,l in [(1.2,1.2),(1.2,2.0),(2.0,2.0),(2.0,2.8),(2.8,2.8)]:
        for t,u,ph,ps in [(.8,1.25,0,0),(1.25,.8,pi/2,pi/3),(1.8,1.2,pi/4,-pi/4)]:
            out[f"two_{k}_{l}_{t}"]=[("Q",t,k,ph),("P",u,l,ps)]
    # Exact/near group commutator, reverse curvature, and matched mixed-valence echo.
    for k,l in [(1.2,2.0),(2.0,2.0),(2.4,2.4),(2.0,3.2)]:
        for t,u in [(.8,1.2),(1.6,1.1)]:
            x=("Q",t,k,pi/5);y=("P",u,l,-pi/7)
            xx=("Q",-t,k,pi/5);yy=("P",-u,l,-pi/7)
            out[f"comm_{k}_{l}_{t}"]=[x,y,xx,yy]
            out[f"echo_{k}_{l}_{t}"]=[x,y,("Q",-.8*t,1.6,pi/5)]
    return out
out=cases()
if fine:
    shortlist=sys.argv[sys.argv.index("--fine")+1:]
    for key in shortlist:
        for h,R in [(.10,37.0),(.05,39.0)]:
            print(json.dumps(dict(case=key,h=h,R=R,word=out[key],**calc(out[key],h,R))),flush=True)
else:
    for key,word in out.items():
        print(json.dumps(dict(case=key,h=.2,R=27,word=word,**calc(word,.2,27))),flush=True)
