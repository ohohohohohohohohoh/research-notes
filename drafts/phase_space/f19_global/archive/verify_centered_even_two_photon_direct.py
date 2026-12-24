"""Exact outward fixed-point certificate for F(z)=z^2+c: physical J<T and N<D.
Only standard library and numpy. No network, files, or binary transcendental used in proof.
Run python verify_centered_even_two_photon_direct.py. All real parameter cells included.
"""
from fractions import Fraction
from math import isqrt,factorial
import numpy as np
Q=2**20; E=2**46; GRAN=4096; UPLIM=55; NC=512; ANG=1024
def ceildiv(a,b):return -((-a)//b)
def ml(a,b):return a*b//Q
def mu(a,b):return ceildiv(a*b,Q)
def dl(a,b):return a*Q//b
def du(a,b):return ceildiv(a*Q,b)
def sqlo(x):
    q=np.sqrt(x*Q).astype(np.int64)
    q=np.where(q*q>x*Q,q-1,q)
    q=np.where((q+1)*(q+1)<=x*Q,q+1,q)
    assert np.all(q*q<=x*Q) and np.all((q+1)*(q+1)>x*Q)
    return q
def sqhi(x):
    q=sqlo(x); return q+(q*q<x*Q)
# dyadic cos grid, exact interval half-angle recursion and reflection.
def coss(n,j):
    if 2*j>n:
        l,h=coss(n,n-j);return -h,-l
    if j==0:return Q,Q
    if 2*j==n:return 0,0
    l,h=coss(n//2,j)
    return isqrt(((Q+l)*Q)//2),isqrt(ceildiv((Q+h)*Q,2))+1
cs=[coss(ANG,j) for j in range(ANG+1)]
yl=np.array([p[0] for p in cs[1:]],dtype=np.int64)
yh=np.array([p[1] for p in cs[:-1]],dtype=np.int64)
# Table bounds at j/GRAN; exp(-1/GRAN) alternating Taylor and integer recurrence.
g=Fraction(-1,GRAN)
lower=sum(g**i/factorial(i) for i in range(8));higher=lower+g**8/factorial(8)
elbase=int(E*lower);ehbase=ceildiv((E*higher).numerator,(E*higher).denominator)
elines=np.empty(GRAN*UPLIM+4,dtype=np.int64);ehines=elines.copy()
l=h=E
for i in range(len(elines)):
    elines[i]=l*Q//E; ehines[i]=ceildiv(h*Q,E)
    l=l*elbase//E;h=ceildiv(h*ehbase,E)
def exlo(x):return elines[ceildiv(x*GRAN,Q)]
def exhi(x):return ehines[x*GRAN//Q]
def calc(a,b):
    # Exact conservative finite negative interval [um,up] over each angular cell.
    cylo=np.minimum(ml(a,yl),ml(b,yl)); cyhi=np.maximum(mu(a,yh),mu(b,yh))
    hl=2*Q-cyhi;hh=2*Q-cylo
    kl=ml(a,a)+2*Q;kh=mu(b,b)+2*Q
    possibility=(hh>0)&(mu(np.maximum(hh,0),np.maximum(hh,0))>=kl)
    certain=(hl>0)&(ml(np.maximum(hl,0),np.maximum(hl,0))>=kh)
    ll=np.maximum(hl,int(sqlo(np.int64(kl)))); rr=np.maximum(hh,ll)
    # For potentially missing interval, extension with zero below handles both signs.
    dm=sqlo(np.maximum(0,ml(ll,ll)-kh));dp=sqhi(np.maximum(0,mu(rr,rr)-kl))
    upl=ll+dm;uph=rr+dp
    uml=dl(kl,uph);umh=du(kh,upl)
    epl=exlo(ceildiv(uph,2)); eph=exhi(upl//2)
    eml=exlo(ceildiv(umh,2)); emh=exhi(uml//2)
    # E[(8+4d)e^-up/2-(8-4d)e^-um/2]
    cmin=8*Q-4*dp
    ng=mu(8*Q+4*dp,eph)-np.minimum(ml(cmin,eml),ml(cmin,emh))
    # E[4d(up e^-up/2 + um e^-um/2) + 8 c cos(theta) (e^-up/2-e^-um/2)].
    # exponent difference is nonpositive; products use all corners.
    edl=epl-emh;edh=np.minimum(0,eph-eml)
    cp=np.maximum.reduce([mu(x,y) for x in [cylo,cyhi] for y in [edl,edh]])
    nu=4*mu(dp,mu(uph,eph)+mu(umh,emh))+8*cp
    nu=np.where(possibility,np.where(certain,nu,np.maximum(nu,0)),0)
    ng=np.where(possibility,np.maximum(ng,0),0)
    N=ceildiv(int(np.sum(nu)),ANG); neg=ceildiv(int(np.sum(ng)),ANG)
    # H0(c)=c+2 exp(-c/2) increasing. V(c)=8(1-exp(-c/2))/c decreasing.
    h0=a+2*int(exlo(ceildiv(a,2)))
    v=dl(8*(Q-int(exhi(b//2))),b);D=ml(h0,v)
    # Integral up to c of u^2 e^-u/2 /2 increases; Jensen on u>c exponential tail.
    ec=int(exhi(a//2)); eh=int(exlo(ceildiv(b,2)))
    trunc=max(0,Q-mu(ec,Q+ceildiv(a,2)+ceildiv(mu(a,a),8)))
    H=h0+dl(2*trunc,b)+dl(ml(ml(a,a),eh),4*(b+2*Q))
    return D-N,ml(H,H)-(mu(b,b)+2*Q+2*neg),N
def main():
    # Adaptive c grid; no discarded failure; prove conservative target slacks.
    stack=[(j*Q,(j+1)*Q) for j in range(40)]
    mins=[10**10]*2;maxN=0; cells=0
    while stack:
        a,b=stack.pop();Dn,Jd,N=calc(a,b)
        if min(Dn,Jd)>Q//20:
            cells+=1; mins=[min(mins[0],Dn),min(mins[1],Jd)]; maxN=max(maxN,N);continue
        if b-a<=Q//NC:
            raise RuntimeError(('unresolved',a/Q,b/Q,Dn/Q,Jd/Q,N/Q))
        m=(a+b)//2;stack.extend([(a,m),(m,b)])
    print('Q=%d angle_cells=%d certified_parameter_cells=%d D_minus_N>=%.6f T_minus_J>=%.6f N_upper<=%.6f'%(Q,ANG,cells,mins[0]/Q,mins[1]/Q,maxN/Q))
if __name__=='__main__':main()

