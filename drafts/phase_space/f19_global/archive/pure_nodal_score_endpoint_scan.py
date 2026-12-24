"""Rank-one pure Fock scans of endpoint nodal-flux / pair-score.
Exploratory quadrature only: sign changes and cusp singularities must be
interval-certified before claiming a counterexample."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
from math import factorial,pi
import numpy as np
import scipy.special as sp
from pathlib import Path
import json
def build(N,panels=25,angles=48):
    g,gw=sp.roots_legendre(5);x=((np.arange(panels)[:,None]+.5+g/2)*max(45,3.5*N)/panels).ravel()
    w=(np.exp(-x)*np.tile(gw*max(45,3.5*N)/(2*panels),panels))
    th=(np.arange(angles)+.137)*2*pi/angles;z=np.sqrt(2*x)[:,None]*np.exp(1j*th)[None,:]
    wr=(w[:,None]*np.ones((1,angles))/angles).ravel();B=np.stack([(z**i/np.sqrt(float(factorial(i)))).ravel() for i in range(N+1)],axis=1)
    P=[];dP=[];inds=[]
    for j in range(N+1):
        for k in range(j+1):
            d=j-k;factor=(-1)**k*np.sqrt(factorial(k)/factorial(j))*z**d
            L=sp.eval_genlaguerre(k,d,2*x);xL1=0 if k==0 else x*sp.eval_genlaguerre(k-1,d+1,2*x)
            P.append((factor*L[:,None]).ravel());dP.append((factor*((k+d/4)*L+xL1)[:,None]).ravel());inds.append((j,k))
    P=np.stack(P,axis=1);dP=np.stack(dP,axis=1)
    def evaluate(a):
        a=a/np.linalg.norm(a);af=B@a;d=B[:,:-1]@(a[1:]*np.sqrt(np.arange(1,N+1)));b=abs(af);xi=d/np.where(b>1e-100,af,1)
        H=wr@b; Ap=.5*(H*(wr@(b*abs(xi)**2))-abs(wr@(b*xi))**2)
        v=np.array([a[j]*a[k].conjugate()*(1 if j==k else 2) for j,k in inds]);p=(P@v).real;dp=(dP@v).real;J=wr@abs(p);Bp=wr@(np.sign(p)*dp)
        return float(Bp/Ap) if Ap>1e-12 else 0.,float(J/H**2),float(Bp),float(Ap)
    return evaluate
def main():
    rng=np.random.default_rng(20261223);N=12;ev=build(N)
    st=[]
    def enter(a):
        sc=ev(a)
        if len(st)<10 or sc[0]>st[-1][0][0]:
            if any(abs(np.vdot(x,a))>0.99999*np.linalg.norm(x)*np.linalg.norm(a) for _,x in st):return
            st.append((sc,a/np.linalg.norm(a)));st.sort(key=lambda e:e[0][0],reverse=True);del st[10:]
    for j in range(1,N+1):enter(np.eye(N+1)[j])
    for j in range(350):
        a=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
        if j%4==0:a*=np.exp(-rng.uniform(.15,1)*np.arange(N+1))
        if j%4==1:a[rng.uniform(size=N+1)>.3]=0
        if j%4==2:a[1::2]=0
        if j%4==3:a[:rng.integers(0,N//2)]=0
        if np.linalg.norm(a)>0:enter(a)
    for k in range(4):
        for j in range(160):
            a=st[rng.integers(len(st))][1];v=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
            if j%2==0: v[rng.uniform(size=N+1)>.3]=0
            enter(a+ .25*2**(-k)*v/np.sqrt(N))
    ev2=build(N,65,112);ev3=build(N,93,176)
    res=[]
    for sc,a in st[:5]:
        res.append(dict(coarse=sc,fine=ev2(a),finer=ev3(a),coefficients=[(z.real,z.imag) for z in a]))
    print([(v['coarse'][:2],v['fine'][:2],v['finer'][:2]) for v in res])
    Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2),encoding='utf8')
if __name__=='__main__':main()