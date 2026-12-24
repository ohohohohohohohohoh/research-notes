"""F19 exploratory monotone quadratic-surrogate solver; discrete runs cannot certify unrestricted F19."""
import numpy as np
import scipy.linalg as la
from scipy.special import eval_genlaguerre,gammaln
import sys
from numpy.polynomial.legendre import leggauss
def quad(stop,num):
    r,w=leggauss(3); count=max(1,int(num//3)); dx=stop/count
    return (((np.arange(count)[:,None]+(r[None,:]+1)/2)*dx).ravel(),np.tile(w*dx/2,count))
class Run:
 def __init__(self,D,nt=80,factor=1):
    self.D=D; self.nt=nt; n=np.arange(D); self.u,self.w=quad(4*D+80,(160+4*D)*factor); self.a,self.v=quad(2*D+80,(160+4*D)*factor)
    self.w*=.5; self.v*=.5
    self.K=[]; self.h=np.exp(-self.a[:,None]/2 +.5*(n[None,:]*np.log(self.a[:,None])-gammaln(n[None,:]+1)))
    for l in range(D):
      i=n[:D-l]; j=i+l
      self.K.append(((-1.)**i)*np.exp(-self.u[:,None]/2+.5*(l*np.log(self.u[:,None])+gammaln(i+1)-gammaln(j+1)))*eval_genlaguerre(i,l,self.u[:,None]))
    self.theta=2*np.pi*(np.arange(nt)+.371)/nt; self.phase=np.exp(1j*n[:,None]*self.theta)
 def calc(self,c,advance=False):
    D=self.D; cm=c/np.linalg.norm(c); z=np.array([kl@(cm[:D-l].conj()*cm[l:]) for l,kl in enumerate(self.K)]).T
    wf=2*np.real(z@self.phase)-z[:,[0]].real
    J=self.w @ abs(wf).mean(axis=1)
    af=abs((self.h*cm[None,:])@self.phase); H=self.v @ af.mean(axis=1)
    res=((J-1)/(H*H-1+1e-15),J,H*H)
    if not advance: return res
    # Positive floor produces a valid Cauchy-Schwarz upper surrogate; for nonzero floor tangency is approximate.
    afp=af+1e-11*np.max(self.h,axis=1)[:,None]
    Hmass=self.v@afp.mean(axis=1)
    # Underflow-prone far contribution in inverse weights is reweighted by the small radial coherent kernels.
    signh=(np.sign(wf)@self.phase.T)/self.nt
    invh=((1/afp)@self.phase.T)/self.nt
    T=np.empty((D,D),complex);B=np.empty((D,D),complex)
    for l,kl in enumerate(self.K):
       i=np.arange(D-l);j=i+l
       T[i,j]=(self.w*signh[:,l])@kl
       B[i,j]=Hmass*((self.v*invh[:,l])@(self.h[:,:D-l]*self.h[:,l:]))
       T[j,i]=T[i,j].conj();B[j,i]=B[i,j].conj()
    eye=np.eye(D); T=(T+T.conj().T)/2-eye;B=(B+B.conj().T)/2-eye
    # Ridge for conditioning only; reported objective always re-evaluated directly.
    try:
        v,g=la.eigh(T,B+1e-8*eye,subset_by_index=[D-1,D-1],driver='gvx',check_finite=False)
    except la.LinAlgError: return res,cm
    y=g[:,-1];return res,y/np.linalg.norm(y)
if __name__=='__main__':
 D=int(sys.argv[1]) if len(sys.argv)>1 else 20; num=int(sys.argv[2]) if len(sys.argv)>2 else 60; reps=int(sys.argv[3]) if len(sys.argv)>3 else 42
 sol=Run(D);rng=np.random.default_rng(238042);ns=np.arange(D);rec=[]
 for k in range(num):
   c=(rng.normal(size=D)+1j*rng.normal(size=D))
   if k==0:c=np.eye(D)[1].astype(complex)
   elif k%5==0:c*=np.exp(-ns/3)
   elif k%5==1:c=c*(rng.random(D)<.3)+np.eye(D)[min(1+k//5,D-1)]*.5
   elif k%5==2:c*=np.exp(-((ns-rng.uniform(1,D-2))/2)**2/2)
   elif k%5==3:c*=np.where(ns%2,1,.05)
   c/=np.linalg.norm(c); best=(-10,None);start=sol.calc(c)[0]
   for j in range(reps):
       (R,J,B),g=sol.calc(c,True)
       if np.isfinite(R) and B>1.025 and R>best[0]:best=(R,c.copy())
       if abs(np.vdot(c,g))>1-3e-13: break
       c=g
   if best[1] is not None: rec.append((best[0],k,best[1],start,j))
 rec.sort(key=lambda x:-x[0]);hi=Run(D,258,6)
 print('D=',D,'initializations',len(rec),'iterations per seed',reps)
 for a,k,c,start,j in rec[:6]:print(k,'initial,coarse,refined,iterations:',round(start,8), round(a,8), hi.calc(c),j,flush=True)
 if rec:print('best coefficients:',repr(rec[0][2].tolist()))
