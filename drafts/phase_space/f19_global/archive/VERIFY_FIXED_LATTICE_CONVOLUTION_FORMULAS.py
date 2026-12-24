"""Independent direct 1D quadrature vs signed lattice convolution (not optimization)."""
import os
for key in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"]:
    os.environ[key]="1"
import numpy as np
import math,json
k=l=math.sqrt(2*math.pi)
N=8
idx=np.arange(-7*N,7*N)
h=k/N
q=idx*h;p=idx*h
j=idx//N;i=idx//N
q0=(idx%N)*h;p0=(idx%N)*h
Q=q[:,None];P=p[None,:]
S=(-1.)**(j[:,None]*i[None,:])
t=np.arange(-27.,27.+.02,.04)
dt=.04
G=lambda x:np.pi**(-.25)*np.exp(-x*x/2.)
Fourier=np.exp(-1j*t[:,None]*p[None,:])
cases={"coherent":{(1,-1):1.0+.2j},"cat":{(0,0):1.0,(1,0):.31-.57j},
       "small_array":{(-1,0):.27+.11j,(0,0):.8-.23j,(0,1):-.18+.44j,(1,-1):.21+.19j}}
def check(e):
    def f(x):
        out=np.zeros_like(x,dtype=complex)
        for (m,n),c in e.items():
            out+=c*np.exp(1j*m*k*x)*G(x-n*l)
        return out
    # Independent numerical inner products on a fine uniform physical-coordinate grid.
    A_direct=(G(Q-t[None,:])*f(t)[None,:])@Fourier*dt*np.exp(.5j*Q*P)
    B_direct=(f(Q/2+t[None,:])*np.conj(f(Q/2-t[None,:])))@Fourier*dt
    # Exact coefficient convolution with parity-twisted Gaussian K, sampled on same grid.
    C={(m,n):c*np.exp(.5j*(m*k*q0[:,None]-n*l*p0[None,:])) for (m,n),c in e.items()}
    def KC(X):
        result=np.zeros((len(q),len(p)),dtype=complex)
        for (m,n),c in X.items():
            residual=(-1.)**((j[:,None]-n)*(i[None,:]-m))
            env=np.exp(-((Q-n*l)**2+(P-m*k)**2)/4.)
            result+=c*residual*env
        return S*result
    CC={}
    for (m,n),z in C.items():
        for (M,L),w in C.items():
            key=(m+M,n+L)
            CC[key]=CC.get(key,0)+z*np.conj(w)
    A=KC(C);B=KC(CC)
    def ratio(a,b):
        h2=float(np.sum(abs(a))*h*h/(2*math.pi))
        j2=float(np.sum(abs(b))*h*h/(2*math.pi))
        return 2*j2/h2**2,h2,j2
    d=ratio(A_direct,B_direct);c=ratio(A,B)
    return dict(max_abs_A=float(np.max(abs(A-A_direct))),max_abs_B=float(np.max(abs(B-B_direct))),
        max_imag_B=float(np.max(abs(B.imag))),ratio_direct=d[0],ratio_convolution=c[0],
        integral_h=c[1],integral_b=c[2])
for n,e in cases.items():
    r=check(e);print(json.dumps(dict(case=n,**r)))
    assert r["max_abs_A"]<1e-10 and r["max_abs_B"]<1e-10
    if n=="coherent": assert abs(r["ratio_convolution"]-1)<1e-9
