"""Continuous Gaussian-window search. Units [x,p]=i. A window exp(-(u+iv)x²/2)
with u>0 runs over squeeze strength and orientation, up to the irrelevant
output rotation. A seed wavefunction is never reprojected after squeezing.
"""
import argparse
from math import pi, sqrt

import numpy as np
from scipy.integrate import trapezoid
from scipy.optimize import minimize
from scipy.special import eval_hermite, factorial


def fock_wave(x, coeff):
    h=np.exp(-x*x/2)/pi**.25
    values=coeff[0]*h+0j
    prev=np.zeros_like(h)
    for n,c in enumerate(coeff[1:]):
        prev,h=h,sqrt(2/(n+1))*x*h-sqrt(n/(n+1))*prev
        values+=c*h
    return values


def measurements(psi_fun,step=.22,extent=9.,fft=256):
    k=int(np.ceil(extent/step))
    x=np.arange(-k,k+1)*step
    psi=psi_fun(x)
    psi=psi/(step*np.sum(abs(psi)**2))**.5
    def norm(window):
        rows=np.lib.stride_tricks.sliding_window_view(np.pad(window,(2*k,2*k)),len(x))
        return np.abs(np.fft.fft(psi[None,:]*rows.conj(),n=fft,axis=1)).sum()*step/fft
    w=norm(psi[::-1])/2
    def b(params):
        logu,v=params
        u=np.exp(logu)
        g=(u/pi)**.25*np.exp(-(u+1j*v)*x*x/2)
        return (norm(g)/2)**2
    return w,b


def test_case(name,fun):
    w,b=measurements(fun)
    start=min(((s,v) for s in (-1.,0.,1.) for v in (-1.,0.,1.)),key=b)
    fit=minimize(b,start,method="Nelder-Mead",bounds=((-2,2),(-4,4)),
                 options={"xatol":.002,"fatol":2e-7,"maxiter":100})
    # A second physical grid is used for every reported ratio.
    w,b=measurements(fun,.080,13.,1024)
    plain=b((0.,0.))
    best=b(fit.x)
    print(name,*(f"{v:.7f}" for v in (w,plain,best,(w-1)/(plain-1),(w-1)/(best-1),*fit.x)),flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--coeff",nargs="+",type=complex)
    parser.add_argument("--endpoints",help="npz from squeeze_seeds.py")
    args=parser.parse_args()
    if args.endpoints:
        data=np.load(args.endpoints)
        for d in (3,5,7):
            rows=[]
            for i,(c,r) in enumerate(zip(data[f"c{d}"],data[f"r{d}"])):
                wave=lambda x:fock_wave(x,c)
                w,b=measurements(wave,.060,12,1024)
                plain=b((0,0))
                best=b((2*r,0))
                rows.append(((w-1)/(best-1),i,r,(w-1)/(plain-1)))
            score,i,r,r0=max(rows)
            wave=lambda x:fock_wave(x,data[f"c{d}"][i])
            w,b=measurements(wave,.030,13,2048)
            best=b((2*r,0))
            print(d,i,r,"grid .060, .030, unsqueezed:",score,(w-1)/(best-1),r0,
                  "W, B:",w,best,flush=True)
        return
    if args.coeff:
        test_case("specified",lambda x:fock_wave(x,args.coeff))
        return
    print("seed W B0 Bopt R0 Ropt log(u) v")
    for sep,amp in [(1.,-1.),(1.8,-1.),(2.8,-1.),(2.3,1.),(2.7,.35j),(3.4,-.2)]:
        test_case(f"cat({sep},{amp})",lambda x:np.exp(-(x-sep)**2/2)+amp*np.exp(-(x+sep)**2/2))
    for gamma in (.12,.25,.5,.85):
        fun=lambda x:np.exp(-x*x/2+1j*gamma*x**3)
        test_case(f"cubic({gamma})",fun)
        x=np.linspace(-12,12,4097)
        coeff=np.array([trapezoid(eval_hermite(n,x)*np.exp(-x*x/2)*fun(x),x)
                        /sqrt(2**n*factorial(n)) for n in range(16)])
        test_case(f"cubic15({gamma})",lambda y:fock_wave(y,coeff))
    rng=np.random.default_rng(271127)
    for d in (3,5,7):
        for i in range(6):
            c=rng.normal(size=d+1)+1j*rng.normal(size=d+1)
            test_case(f"asym({d},{i})",lambda y:fock_wave(y,c))


if __name__=="__main__":
    main()
