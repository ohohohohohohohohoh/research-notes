"""Even-parity structures, all separated in fidelity from every displaced |1>.
Runs the zero-padded continuous Gaussian-window search from squeeze_orbits.py.
Square factors are represented in the Fock basis before multiplication.
"""
from math import comb, sqrt, factorial
import numpy as np
from scipy.optimize import minimize
from squeeze_orbits import measurements, fock_wave


def spectrum(coeff):
    coeff=np.asarray(coeff,dtype=complex)
    coeff/=np.linalg.norm(coeff)
    return lambda x:fock_wave(x,coeff)


def square(h):
    p=np.zeros(2*len(h)-1,complex)
    for i,a in enumerate(h):
        for j,b in enumerate(h):
            p[i+j]+=sqrt(comb(i+j,i))*a*b
    return spectrum(p)


def seeds():
    for spacing in (1.4,2.4,3.4):
        for width in (.35,.75):
            for chirp in (0.,1.17):
                def wave(x,d=spacing,w=width,ch=chirp):
                    return sum(np.exp(-.28*j*j+1j*ch*j*j-(x-j*d)**2/(2*w*w))
                               for j in range(-3,4))
                yield f"comb-{spacing}-{width}-{chirp}",wave
    for count in (4,6,8):
        for rad in (1.5,2.5,3.5):
            for tag in (0,2):
                ids=np.arange(46)
                c=np.array([rad**n/sqrt(factorial(int(n))) if n%count==tag else 0 for n in ids],dtype=complex)
                yield f"ring-{count}-{rad}-{tag}",spectrum(c)
    for kerr in (.07,.2,.42,.78):
        for radius in (1.5,2.6,3.4):
            c=np.array([radius**n*np.exp(1j*kerr*n*n)/sqrt(factorial(n))
                        if n%2==0 else 0 for n in range(46)])
            yield f"Kerr-{kerr}-{radius}",spectrum(c)
    rng=np.random.default_rng(11272026)
    for d in (3,5,8,11):
        for j in range(6):
            h=(rng.normal(size=d+1)+1j*rng.normal(size=d+1))*2.**(-np.arange(d+1)/2)
            h[1-d%2::2]=0
            yield f"square-{d}-{j}",square(h)


if __name__=="__main__":
    results=[]
    for name,wave in seeds():
        w,b=measurements(wave,.17,15,512)
        start=min(((u,v) for u in (-.9,0,.9) for v in (-.8,0,.8)),key=b)
        opt=minimize(b,start,method="Nelder-Mead",bounds=[(-2,2),(-3,3)],
                     options={"maxiter":80,"xatol":.004,"fatol":3e-7})
        w,b=measurements(wave,.07,17,1024)
        ratio=(w-1)/(b(opt.x)-1)
        results.append((name,ratio,opt.x,wave))
    for family in ("comb","ring","Kerr","square"):
        group=[v for v in results if v[0].startswith(family)]
        name,first,uv,wave=max(group,key=lambda a:a[1])
        w,b=measurements(wave,.035,19,4096)
        print(family,len(group),name,uv,first,(w-1)/(b(uv)-1),flush=True)
