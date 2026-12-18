"""Joint search over complex Fock coefficients and a continuous squeeze.
The input phases include arbitrary rotations before the real-axis squeeze.
Use --output for an npz of endpoints to re-evaluate on independent STFT grids.
"""
import argparse
from math import factorial,pi,sqrt
import numpy as np
import torch
from scipy.special import eval_genlaguerre


def search(d,seed,batch,steps,dx):
    rng=np.random.default_rng(seed)
    device="cuda" if torch.cuda.is_available() else "cpu"
    def arr(x):
        return torch.as_tensor(x,device=device,dtype=torch.float32)
    line=np.arange(-9+dx*.29,9,dx)
    x,y=np.meshgrid(line,line)
    z=(x+1j*y).ravel()
    u=abs(z)**2
    weight=dx**2/(2*pi)*np.exp(-u/2)
    ix,jx=np.tril_indices(d+1)
    terms=np.array([(-1)**j*sqrt(factorial(j)/factorial(i))*z**(i-j)*
                    eval_genlaguerre(j,i-j,u)*weight*(1 if i==j else 2)
                    for i,j in zip(ix,jx)])
    mat=arr(np.concatenate((terms.real,-terms.imag)))
    x,y,w=arr(z.real),arr(z.imag),arr(weight)
    c0=rng.normal(size=(batch,d+1))+1j*rng.normal(size=(batch,d+1))
    c0[0]=0
    c0[0,1]=1
    c0[1::4,0::2]=0
    coeff=torch.tensor(c0,dtype=torch.complex64,device=device,requires_grad=True)
    par=arr(rng.uniform(-.6,.6,(batch,1))).requires_grad_()
    opt=torch.optim.Adam([coeff,par],lr=.018)
    best=np.zeros(batch)
    saved=c0.copy()
    opt_r=np.zeros(batch)
    for t in range(steps+1):
        c=coeff/torch.linalg.vector_norm(coeff,dim=1,keepdim=True)
        pair=c[:,ix]*c[:,jx].conj()
        dens=torch.cat([pair.real,pair.imag],dim=1)@mat
        neg=2*torch.relu(-dens).sum(1)
        r=1.4*par.tanh()
        tau=r.tanh()
        v=(1+tau).sqrt()*x+1j*(1-tau).sqrt()*y
        prev=torch.zeros_like(v)
        h=torch.ones_like(v)
        poly=c[:,0:1]*h
        for n in range(d):
            prev,h=h,(v*h-tau*sqrt(n)*prev)/sqrt(n+1)
            poly=poly+c[:,n+1:n+2]*h
        b=(poly.abs()@w)**2*r.cosh().ravel()
        score=neg/(b-1).clamp_min(.02)
        sv=score.detach().cpu().numpy()
        mask=(sv>best)&(b.detach().cpu().numpy()>1.025)
        saved[mask]=c.detach().cpu().numpy()[mask]
        opt_r[mask]=r.detach().ravel().cpu().numpy()[mask]
        best=np.maximum(best,np.where(mask,sv,0))
        if t==steps:
            break
        opt.zero_grad()
        (-score.sum()).backward()
        opt.step()
    return best,saved,opt_r


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--output",required=True)
    a.add_argument("--steps",type=int,default=340)
    args=a.parse_args()
    result={}
    for d in (3,5,7):
        scores,coeffs,rs=search(d,7112+d,12,args.steps,.20)
        result.update({f"c{d}":coeffs,f"r{d}":rs,f"score{d}":scores})
        print("degree",d,"coarse best",scores.max(),flush=True)
    np.savez(args.output,**result)
