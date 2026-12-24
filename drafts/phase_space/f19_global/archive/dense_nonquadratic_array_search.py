"""Exploration only: arbitrary complex critical-lattice arrays (F19).
No interval quadrature or global bound. Exact sampled discrete convolution,
FFT gradients, deterministic nonlinear-phase starts and anti-coherence penalty.
Run single-thread; no GPU."""
import os
for k in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"]:
    os.environ[k]="1"
import numpy as np, scipy.fft as ff
from scipy.optimize import minimize, check_grad
from pathlib import Path
import math,json,time
pi=np.pi
L=np.sqrt(2*pi)
rng=np.random.default_rng(682214)
class Eval:
    def __init__(self,R,ns,K=5):
        self.R,self.ns,self.K=R,ns,K
        a=np.arange(-R,R+1)
        self.m,self.n=(x.ravel() for x in np.meshgrid(a,a,indexing='ij'))
        b=np.arange(-K,K+1)
        r,u=np.meshgrid(b,b,indexing='ij')
        self.P=ff.next_fast_len(4*R+2*K+1)
        self.d=len(self.m)
        self.ix=self.m%self.P;self.iy=self.n%self.P
        s=((np.arange(ns)+.5)/ns-.5)*L
        q,p=(x.ravel()[:,None] for x in np.meshgrid(s,s,indexing='ij'))
        self.phase=np.exp(.5j*L*(q*self.m-p*self.n))
        ker=np.zeros((ns*ns,self.P,self.P))
        ker[:,r%self.P,u%self.P]=(-1.)**(r*u)[None,:,:]*np.exp(-((p[:,:,None]+r*L)**2+(q[:,:,None]+u*L)**2)/4)
        self.kf=ff.fft2(ker)
        dm=self.m[:,None]-self.m[None,:];dn=self.n[:,None]-self.n[None,:]
        self.G=(-1.)**(dm*(self.n[:,None]+self.n[None,:]))*np.exp(-pi/2*(dm*dm+dn*dn))
    def calc(self,z,grad=False):
        c=np.zeros(self.kf.shape,dtype=complex)
        c[:,self.ix,self.iy]=z[None,:]*self.phase
        cf=ff.fft2(c);df=ff.fft2(c.conj())
        a=ff.ifft2(self.kf*cf);b=ff.ifft2(self.kf*cf*df).real
        X=np.abs(a).sum(axis=(-2,-1)).mean()
        Y=np.abs(b).sum(axis=(-2,-1)).mean()
        T=X*X/4;J=Y/2;M=np.vdot(z,self.G@z).real
        ratio=J/T;area=T/M
        if not grad:return dict(Ratio=float(ratio),J_over_M=float(J/M),T_over_M=float(area),negativity=float((J/M-1)/2))
        sa=a/np.maximum(abs(a),1e-300);sb=np.sign(b)
        gx=(np.conj(self.phase)*ff.ifft2(np.conj(self.kf)*ff.fft2(sa))[:,self.ix,self.iy]).mean(axis=0)
        gy=2*(np.conj(self.phase)*ff.ifft2(np.conj(self.kf*df)*ff.fft2(sb))[:,self.ix,self.iy]).mean(axis=0)
        gr=2*gy/(X*X)-4*Y*gx/(X**3)
        ga=(X/(2*M))*gx-(2*T/M**2)*(self.G@z)
        return ratio,area,gr,ga
    def objective(self,x,amin=1.15):
        z=x[:self.d]+1j*x[self.d:]
        r,a,gr,ga=self.calc(z,True)
        low=max(0,amin-a)
        value=r-8*low*low
        g=gr+16*low*ga
        return -value,-np.r_[g.real,g.imag]
    def init(self,k):
        m,n=self.m,self.n
        # All nonconstant phases; broad support and arbitrary complex optimization.
        envelope=np.exp(-(m*m+n*n)/(2*(.5*self.R+0.8)**2))
        if k==0:z=envelope*np.exp(1j*(.23*m*n*n-.31*n*m*m+.1*m**3))
        elif k==1:z=envelope*np.exp(1j*(.67*np.sin(.75*m+.65*n)+1.1*np.cos(1.4*m-.6*n)))
        elif k==2:z=envelope*np.exp(1j*rng.uniform(-pi,pi,len(m)))
        elif k==3:z=envelope*(-1.)**(m+n)*np.exp(.1j*(m**3+n**3+.7*m*n*n))
        elif k==4:z=(.4+rng.random(len(m)))*envelope*np.exp(1j*(.3*m*n*n+1.2*np.sin(m+n)))
        else:z=envelope*np.exp(1.5j*np.sin(1.1*m*n)+.4j*(m+n)**3)
        return z/np.linalg.norm(z)
if __name__=='__main__':
    out=[];tic=time.monotonic()
    plans=[(2,0),(2,1),(2,2),(3,3),(3,4),(4,5)]
    for R,k in plans:
        ev=Eval(R,6)
        z=ev.init(k)
        x=np.r_[z.real,z.imag]
        # Directional gradient check (not finite-difference every coordinate).
        v=rng.normal(size=x.shape);v/=np.linalg.norm(v)
        g=ev.objective(x)[1]@v
        fd=(ev.objective(x+1e-6*v)[0]-ev.objective(x-1e-6*v)[0])/2e-6
        assert abs(g-fd)<1e-4,(R,k,g,fd)
        ini=ev.calc(z)
        result=minimize(ev.objective,x,jac=True,method='L-BFGS-B',options={'maxiter':48,'ftol':1e-10,'gtol':1e-6,'maxls':20})
        z=result.x[:ev.d]+1j*result.x[ev.d:]
        # Remove irrelevant overall scaling, keep exact saved complex parameters.
        z=z/np.linalg.norm(z)
        ev2=Eval(R,12);ev3=Eval(R,24)
        row=dict(R=R,start=k,initial=ini,coarse=ev.calc(z),medium=ev2.calc(z),fine=ev3.calc(z),iterations=int(result.nit),evals=int(result.nfev),elapsed=time.monotonic()-tic,coefficients=np.stack([z.real,z.imag],axis=1).tolist(),gradient_check=abs(g-fd))
        out.append(row);print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
        Path(__file__).with_name('DENSE_NONQUADRATIC_ARRAY_SEARCH_RESULTS.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
