"""F19 exploratory monotone quadratic-surrogate solver; discrete runs cannot certify unrestricted F19."""
import numpy as np
import scipy.linalg as la
from scipy.special import eval_genlaguerre,gammaln
import sys
from numpy.polynomial.legendre import leggauss
def quad(stop,num):
    r,w=leggauss(3); L=int(np.ceil(np.sqrt(stop))); count=max(4,min(24,int(num//50))); dx=1/count
    x=((np.arange(L*count)[:,None]+(r[None,:]+1)/2)*dx).ravel()
    return x*x,2*x*np.tile(w*dx/2,L*count)
class Run:
 def __init__(self,D,nt=80,factor=1):
    self.D=D; self.nt=nt; n=np.arange(D); self.u,self.w=quad(4*D+80,(160+4*D)*factor); self.a,self.v=quad(2*D+80,(160+4*D)*factor)
    self.w*=.5; self.v*=.5
    self.K=[]; self.h=np.exp(-self.a[:,None]/2 +.5*(n[None,:]*np.log(self.a[:,None])-gammaln(n[None,:]+1)))
    for l in range(D):
      i=n[:D-l]; j=i+l
      self.K.append(((-1.)**i)*np.exp(-self.u[:,None]/2+.5*(l*np.log(self.u[:,None])+gammaln(i+1)-gammaln(j+1)))*eval_genlaguerre(i,l,self.u[:,None]))
    self.theta=2*np.pi*(np.arange(nt)+.371)/nt; self.phase=np.exp(1j*n[:,None]*self.theta)
 def calc(self,c,advance=False,support=None):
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
        support=np.arange(D) if support is None else np.asarray(support)
        idx=np.ix_(support,support); M=len(support);v,gg=la.eigh(T[idx],B[idx]+1e-8*np.eye(M),subset_by_index=[M-1,M-1],driver='gvx',check_finite=False)
        g=np.zeros((D,1),complex);g[support,0]=gg[:,-1]
    except la.LinAlgError: return res,cm
    y=g[:,-1];return res,y/np.linalg.norm(y)
if __name__=='__main__':
 rng=np.random.default_rng(45862);D=65
 sets=[np.arange(8,65),np.arange(20,65),np.array([0,3,6,10,14,19,25,32,41,53,64]),np.arange(0,65,3),np.arange(0,65,4),np.arange(5,65,2),np.r_[np.arange(2,12),np.arange(26,36),np.arange(54,65)]]
 sol=Run(D,144,2); hi=Run(D,384,6)
 for ci,T in enumerate(sets):
   best=(-100,None)
   for seed in range(8):
     c=np.zeros(D,complex); t=(rng.normal(size=len(T))+1j*rng.normal(size=len(T)))
     if seed%3==0:t*=np.exp(-np.arange(len(T))/3)
     elif seed%3==1:t*=np.exp(-((np.arange(len(T))-rng.uniform(1,len(T)-1))/(1+.25*rng.random()*len(T)))**2)
     c[T]=t;c/=np.linalg.norm(c)
     for j in range(21):
       (r,J,B),n=sol.calc(c,True,T)
       if r>best[0] and B>1.03:best=(r,c.copy())
       if abs(np.vdot(c,n))>1-1e-12:break
       c=n
   print('set',ci,'range',T[0],T[-1], 'K',len(T), 'best coarse',best[0],'refined',hi.calc(best[1]),flush=True)
