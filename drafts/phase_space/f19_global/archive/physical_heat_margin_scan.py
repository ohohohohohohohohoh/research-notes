"""Exploratory, not a proof. Test linear and quadratic finite-time heat margins
for rank-one single-mode Fock states. Only normalized pure amplitudes.
No Monte Carlo integration and no official F19 result is claimed.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'): os.environ[key]='1'
import math, itertools, json, pathlib
import numpy as np
from scipy.special import eval_genlaguerre, roots_legendre
from numpy.polynomial.legendre import leggauss
from math import comb, factorial as fac

def build(N, panels, angels):
    # Integrate e^-x over x via Gaussian-weighted Legendre panels up to x=80.
    gx,gw=leggauss(6)
    cuts=np.linspace(0,80,panels+1); t=np.concatenate([(a+b)/2+(b-a)/2*gx for a,b in zip(cuts[:-1],cuts[1:])])
    wt=np.concatenate([(b-a)/2*gw for a,b in zip(cuts[:-1],cuts[1:])])*np.exp(-t)
    theta=np.arange(angels)*2*np.pi/angels; W,basis=[],[]
    w=np.sqrt(2*t)[:,None]*np.exp(1j*theta)[None,:]
    for j in range(2*N+1): basis.append((w**j/np.sqrt(float(fac(j)))).ravel())
    B=np.asarray(basis).T.copy()
    for j in range(N+1):
        for k in range(j+1):
            W.append((((-1)**k)*np.sqrt(fac(k)/fac(j))*(w**(j-k))*eval_genlaguerre(k,j-k,2*t)[:,None]).ravel())
    W=np.asarray(W).T.copy()
    U={}
    for j in range(N+1):
        for k in range(N+1):
            for ell in range(0,j+k+1,2):
                a=sum(comb(j,a)*comb(k,ell-a)*(-1)**(ell-a) for a in range(max(0,ell-k),min(j,ell)+1))
                U[j,k,ell]=a*2**(-(j+k)/2)*np.sqrt(float(fac(j+k-ell)*fac(ell)/(fac(j)*fac(k))))
    weights=np.repeat(wt/angels,angels)
    def evaluate(d):
        d=d/np.linalg.norm(d); Z=np.zeros((2*N+1,N+1),complex)
        V=np.array([d[j]*d[k].conjugate()*(1 if j==k else 2) for j in range(N+1) for k in range(j+1)])
        for (j,k,l),a in U.items(): Z[j+k-l,l//2]+=a*d[j]*d[k]
        assert abs(np.sum(abs(Z)**2)-1)<1e-9
        J=np.dot(weights,abs(np.real(W@V)))
        m=2**.5*np.dot(weights,np.linalg.norm(B@Z,axis=1))
        H=np.dot(weights,abs(B[:,:N+1]@d))
        dm=m-2**.5; D=m*m-J*J
        return dict(J=float(J),m=float(m),T=float(H*H),D=float(D),
                    linear=float((D-1)/dm) if dm>1e-7 else None,
                    quadratic=float((D-1)/(m*m-2)) if dm>1e-7 else None)
    return evaluate

def run():
    N=8;rng=np.random.default_rng(189618);cands=[];calc=build(N,36,48)
    for j in range(N+1):
        d=np.eye(N+1)[j];cands.append(('fock_'+str(j),d))
    for j in range(1,N+1):
        for v in (.01,.1,.25,.5,1.,2.,5.):
            d=np.eye(N+1)[0]+v*np.eye(N+1)[j];cands.append((f'vac_{j}_{v}',d))
    for j in range(120):
        d=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
        d*=np.exp(-rng.uniform(0,.7)*np.arange(N+1))
        if j%3==0: d[1::2]=0
        if j%3==1: d[rng.uniform(size=N+1)>.45]=0
        if np.linalg.norm(d)>0: cands.append((f'random_{j}',d))
    results=[(desc,d,calc(d)) for desc,d in cands]
    subset=[rr for rr in results if rr[2]['linear'] is not None and rr[2]['m']>2**.5+1e-4]
    selected=set(rr[0] for key in ['linear','quadratic'] for rr in sorted(subset,key=lambda rr:rr[2][key])[:5])
    final=build(N,100,112); checks=[]
    for desc,d,r in subset:
        if desc in selected:
            a=final(d);checks.append(dict(name=desc,coarse=r,fine=a,coefficients=[(float(z.real),float(z.imag)) for z in d]))
    out=dict(normalization="m=M_Q/(2sqrt(pi)), D=m^2-J^2, linear=(D-1)/(m-sqrt2), quadratic=(D-1)/(m^2-2)",tested=len(results),coarse_min={k:min(rr[2][k] for rr in subset) for k in ['linear','quadratic']},finalists=checks,method="noncertified deterministic quadrature; no proof")
    p=pathlib.Path(__file__).with_suffix('.json');p.write_text(json.dumps(out,indent=2),encoding='utf8')
    print(out['tested'],out['coarse_min']);print([(x['name'],x['fine']['linear'],x['fine']['quadratic']) for x in checks])
if __name__=='__main__': run()