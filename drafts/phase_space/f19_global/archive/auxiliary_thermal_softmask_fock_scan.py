"""Single-thread exploration of two auxiliary F19 conjectures on pure states.
No certification of global sup; coefficient arrays are physical Fock states.
E=integrated thermal conditional ratio via exact balanced-splitter coefficients.
I=soft chi-square via exact Laguerre Wigner and positive amplitude convolution.
Numerical quadrature only, refine any suspicious result independently."""
import os
for k in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"]:os.environ[k]="1"
import numpy as np
from scipy.special import roots_laguerre,eval_genlaguerre,gammaln
from scipy.signal import fftconvolve
from pathlib import Path
import math,json,time,functools
pi=np.pi
@functools.lru_cache(None)
def beam(n,m):
    N=n+m
    return np.array([sum((-1)**v*math.comb(n,k-v)*math.comb(m,v) for v in range(max(0,k-n),min(k,m)+1))*math.exp(.5*(math.lgamma(N-k+1)+math.lgamma(k+1)-math.lgamma(n+1)-math.lgamma(m+1))-N*math.log(2)/2) for k in range(N+1)])
def BS(c):
    ids=np.flatnonzero(abs(c)>0);d=len(c)-1;B=np.zeros((2*d+1,2*d+1),complex)
    for n in ids:
        for m in ids:
            if n<=m:
                N=n+m;b=beam(int(n),int(m));k=np.arange(N+1)
                if n<m:
                    b=b*(1+(-1)**k)
                B[N-k,k]+=c[n]*c[m]*b
    B[:,1::2]=0
    return B
@functools.lru_cache(None)
def Esetup(d,nr,nt):
    t,wt=roots_laguerre(nr);z=np.sqrt(2*t[:,None])*np.exp(2j*pi*np.arange(nt)/nt)
    v=np.ones((nr*nt,2*d+1),complex)
    for n in range(1,2*d+1):v[:,n]=v[:,n-1]*z.ravel()/np.sqrt(n)
    weights=np.repeat(2*wt/nt,nt)
    return v,weights
def evalE(c,nr=64,nt=96):
    B=BS(c);d=len(c)-1
    q=np.sum(abs(B)**2)
    assert abs(q-np.sum(abs(c)**2)**2)<1e-8,(d,q)
    v,weights=Esetup(d,nr,nt)
    kk=np.flatnonzero(np.any(abs(B)>0,axis=0))
    beta=v@B[:,kk]
    abs2=abs(beta)**2;mass=abs2.sum(axis=1)
    rat=abs2@(2.**(-kk))/np.sqrt(np.maximum(mass,1e-300))
    return float(weights@rat)
def evalI(c,h=.115,extra=6):
    d=len(c)-1;R=math.ceil((math.sqrt(d+1)+extra)/h)
    r=np.arange(-R,R+1)*h;x,y=np.meshgrid(r,r,indexing='xy');z=x+1j*y;t=abs(z)**2
    v=np.exp(-t/2).astype(complex);a=c[0]*v
    ids=np.flatnonzero(abs(c)>0)
    for n in range(1,len(c)):
        v=v*z/np.sqrt(n);a=a+c[n]*v
    a=abs(a)
    mass=float(np.sum(a*a)*h*h/pi);H=float(np.sum(a)*h*h/(2*pi))
    K=fftconvolve(a,a,mode='full')[::2,::2]*h*h/pi
    w=np.zeros_like(t)
    # e^-2r² times normalized generalized Laguerre, exact signed W for finite Fock.
    for n in ids:
        w+=abs(c[n])**2*((-1)**int(n))*eval_genlaguerre(int(n),0,4*t)*np.exp(-2*t)
        for m in ids:
            if m>=n:continue
            p=int(n-m);w+=2*np.real(c[n]*c[m].conjugate()*(2*z)**p)*((-1)**int(m))*np.exp(-2*t+.5*(gammaln(m+1)-gammaln(n+1)))*eval_genlaguerre(int(m),p,4*t)
    # Positive convolution tail below roundoff: omit its tiny mass; record diagnostics.
    mask=K>1e-12
    I=float(np.sum(w[mask]**2/K[mask])*h*h/pi)
    J=float(np.sum(abs(w))*2*h*h/pi);M=float(np.sum(abs(c)**2))
    return dict(I=I,T=H*H,J=J,Mnum=mass,Wmass=float(np.sum(w)*2*h*h/pi),purity=float(np.sum(w*w)*4*h*h/pi),smallK_Wmass=float(np.sum(abs(w[~mask]))*h*h/pi),Kmass=float(np.sum(K)*h*h/pi),gapI=(I-M/3)/(H*H-M) if H*H-M>1e-9 else None)
def norm(c):
    c=np.array(c,complex);return c/np.linalg.norm(c)
def cases():
    out={}
    for n in list(range(1,11))+[16,24,40]:
        c=np.zeros(n+1,complex);c[-1]=1;out[f'number{n}']=c
    for n in [1,2,3,5,8,12,20]:
        for t in [.18,.5,1.3,3.]:
            c=np.zeros(n+1,complex);c[0]=1;c[n]=t;out[f'vac_n{n}_{t}']=norm(c)
    for n in [1,2,4,8,16,32]:
        for t in [.4,1.0,2.5]:
            c=np.zeros(n+4,complex);c[n]=1;c[n+3]=t;out[f'n_n3_{n}_{t}']=norm(c)
    rng=np.random.default_rng(998121)
    for d in [4,8,12,20]:
        for k in range(4):
            x=np.arange(d+1);env=np.exp(-.5*((x-(0 if k==0 else d*.5))/(.33*d+.7))**2)
            if k==0:c=env*np.exp(.37j*x**3);c[1]=0
            elif k==1:c=env*np.exp(1j*rng.uniform(-pi,pi,d+1))
            elif k==2:c=env*np.exp(1j*(np.sin(x)+x**2*.2));c[x%2==1]=0
            else:c=env*(rng.normal(size=d+1)+1j*rng.normal(size=d+1))
            out[f'dense{d}_{k}']=norm(c)
    return out
if __name__=='__main__':
    out=[];tic=time.monotonic()
    for name,c in cases().items():
        e=evalE(c);v=evalI(c)
        row=dict(case=name,E=e,elapsed=time.monotonic()-tic,**v,c=np.stack([c.real,c.imag],axis=1).tolist())
        out.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='c'}),flush=True)
    p=Path(__file__).with_name('AUXILIARY_THERMAL_SOFTMASK_FOCK_SCAN.json')
    p.write_text(json.dumps(out,indent=2),encoding='utf-8')
    print('MAX E',sorted(out,key=lambda r:r['E'],reverse=True)[:1]);print('MAX c',sorted([r for r in out if r['T']>1.02],key=lambda r:r['gapI'],reverse=True)[:1])
