"""Bounded analytic-gradient refinement of auxiliary E and I. Exploration only."""
from auxiliary_thermal_softmask_fock_scan import *
from scipy.optimize import minimize
class EOpt:
    def __init__(self,d,nr=48,nt=64):
        self.d=d;self.v,self.weights=Esetup(d,nr,nt)
        self.bs=np.zeros((d+1,d+1,2*d+1))
        for n in range(d+1):
            for m in range(d+1):
                b=beam(n,m);b[1::2]=0;self.bs[n,m,:n+m+1]=b
        self.idx=np.arange(d+1)
    def obj(self,x):
        d=self.d;c=x[:d+1]+1j*x[d+1:]
        c=c.copy();c[1]=0
        B=BS(c);beta=self.v@B
        a=abs(beta)**2;mass=a.sum(axis=1);mm=np.sqrt(np.maximum(mass,1e-300));k=2.**(-np.arange(2*d+1))
        ee=a@k
        E=self.weights@(ee/mm)
        gradbeta=(self.weights[:,None]*beta)*(2*k[None,:]/mm[:,None]-(ee/mm**3)[:,None])
        gb=self.v.conj().T@gradbeta
        gc=np.zeros(d+1,complex)
        for n in range(d+1):
            for m in range(d+1):
                k=np.arange(n+m+1)
                gc[n]+=2*c[m].conjugate()*(self.bs[n,m,k]@gb[n+m-k,k])
        M=np.vdot(c,c).real
        # Avoid trivial vacuum; use ratio of signed excess to nonconstant weight.
        N=M-abs(c[0])**2
        if N<1e-10*M:
            # Homogeneous regularized denominator, same sign as E-2M.
            D=.0001*M;gd=.0002*c
        else:
            D=N+.0001*M;gd=2.0002*c;gd[0]=.0002*c[0]
        r=(E-2*M)/D;g=(gc-4*c-r*gd)/D
        g[1]=0
        return -r,-np.r_[g.real,g.imag]
class IOpt:
    def __init__(self,d,h=.17):
        self.d=d;R=math.ceil((math.sqrt(d+1)+5.5)/h);r=np.arange(-R,R+1)*h
        self.sz=(len(r),len(r));self.mu=h*h/pi
        x,y=np.meshgrid(r,r);z=(x+1j*y).ravel();t=abs(z)**2
        self.A=np.empty((d+1,len(z)),dtype=complex);self.A[0]=np.exp(-t/2)
        for n in range(1,d+1):self.A[n]=self.A[n-1]*z/np.sqrt(n)
        self.W=np.empty((d+1,d+1,len(z)),dtype=complex)
        for n in range(d+1):
            self.W[n,n]=(-1)**n*eval_genlaguerre(n,0,4*t)*np.exp(-2*t)
            for m in range(n):
                p=n-m;self.W[n,m]=(-1)**m*(2*z)**p*eval_genlaguerre(m,p,4*t)*np.exp(-2*t+.5*(gammaln(m+1)-gammaln(n+1)))
                self.W[m,n]=self.W[n,m].conj()
    def obj(self,x):
        d=self.d;c=x[:d+1]+1j*x[d+1:]
        c=c.copy();c[1]=0
        A=c@self.A;a=abs(A);a2=a.reshape(self.sz);H=.5*self.mu*a.sum();T=H*H
        K=fftconvolve(a2,a2,mode='full')[::2,::2].ravel()*self.mu
        w=(np.outer(c,c.conj()).ravel()@self.W.reshape((d+1)**2,-1)).real
        M=np.vdot(c,c).real
        mask=K>1e-12*M;s=np.zeros_like(K);s[mask]=w[mask]/K[mask]
        I=self.mu*np.sum(s*w)
        # Real gradient, dI=2<s,dw>-<s²,dK>; exact convolution pullback.
        Wg=(self.W.conj().reshape((d+1)**2,-1)@(4*self.mu*s)).reshape((d+1,d+1))@c
        full=np.zeros((2*self.sz[0]-1,2*self.sz[1]-1));full[::2,::2]=(s*s).reshape(self.sz)
        corr=fftconvolve(full,a2[::-1,::-1],mode='valid').ravel()
        a_phase=A/np.maximum(a,1e-300)
        Ig=Wg+self.A.conj()@(-2*self.mu**2*corr*a_phase)
        Tg=self.A.conj()@(H*self.mu*a_phase);Mg=2*c
        # Smooth denominator regularization keeps derivatives stable near coherence.
        D=T-M+.002*M;gd=Tg-.998*Mg
        C=(I-M/3)/D;g=(Ig-Mg/3-C*gd)/D
        g[1]=0
        return -C,-np.r_[g.real,g.imag]
def main():
    rng=np.random.default_rng(99310);rows=[]
    for metric in ['E','I']:
        for d,k in [(4,0),(6,1),(8,2),(10,3)]:
            opt=EOpt(d) if metric=='E' else IOpt(d)
            x=np.arange(d+1);env=np.exp(-.5*((x-d/2)/(.4*d))**2)
            if k==0:c=env*np.exp(.3j*x**3)
            if k==1:c=env*np.exp(1j*rng.uniform(-pi,pi,d+1));c[0]=.2
            if k==2:c=env*(rng.normal(size=d+1)+1j*rng.normal(size=d+1))
            if k==3:c=env*np.exp(1.1j*np.sin(.9*x)+.13j*x*x)
            c[1]=0;c=norm(c)
            x=np.r_[c.real,c.imag];v=rng.normal(size=x.shape);v/=np.linalg.norm(v)
            val,g=opt.obj(x);chk=(opt.obj(x+1e-6*v)[0]-opt.obj(x-1e-6*v)[0])/2e-6
            assert abs(chk-g@v)<1e-4,(metric,d,chk,g@v)
            res=minimize(opt.obj,x,jac=True,method='L-BFGS-B',options={'maxiter':100,'maxls':20,'ftol':1e-10,'gtol':1e-6})
            c=res.x[:d+1]+1j*res.x[d+1:];c[1]=0;c=norm(c)
            val1=evalE(c,64,96);val2=evalE(c,112,192)
            I1=evalI(c,.115);I2=evalI(c,.0575)
            row=dict(metric=metric,d=d,status=bool(res.success),nit=int(res.nit),initial=float(-val),goal=float(-res.fun),E64=val1,E112=val2,coarse=I1,fine=I2,c=np.stack([c.real,c.imag],axis=1).tolist(),gradient_error=float(abs(chk-g@v)))
            rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='c'}),flush=True)
            Path(__file__).with_name('AUXILIARY_THERMAL_SOFTMASK_OPTIMIZATION.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
