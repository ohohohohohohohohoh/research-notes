"""Enclose the pure coarea-isoperimetric proxy on the squeezed one-photon state.
Standard IEEE 754 binary64 +-*/ and sqrt enclosures via outward nextafter.
SciPy Lambert W is used ONLY to suggest brackets, all subsequently certified.
"""
import numpy as np, math
from scipy.special import lambertw
def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
 def __init__(s,l,h=None):
  s.l=np.asarray(l,dtype=float);s.h=s.l if h is None else np.asarray(h,dtype=float)
 def __add__(a,b):
  b=iv(b);return I(dn(a.l+b.l),up(a.h+b.h))
 __radd__=__add__
 def __neg__(a):return I(-a.h,-a.l)
 def __sub__(a,b):return a+-iv(b)
 def __rsub__(a,b):return iv(b)+-a
 def __mul__(a,b):
  b=iv(b);p=[a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h];p=np.broadcast_arrays(*p);return I(dn(np.minimum.reduce(p)),up(np.maximum.reduce(p)))
 __rmul__=__mul__
 def __truediv__(a,b):
  b=iv(b);assert np.all(b.l>0)
  return a*I(dn(1/b.h),up(1/b.l))
 def __rtruediv__(a,b):return iv(b)/a
 def pos(a):return I(np.maximum(0,a.l),np.maximum(0,a.h))
 def sq(a):
  a=a.pos();return I(np.maximum(0,dn(a.l*a.l)),up(a.h*a.h))
 def sqrt(a):
  a=a.pos();return I(np.maximum(0,dn(np.sqrt(a.l))),up(np.sqrt(a.h)))
 def cut01(a):return I(np.clip(a.l,0,1),np.clip(a.h,0,1))
def iv(x):return x if isinstance(x,I) else I(x)
def exp1(x): # -1<=x<=1. Rational Taylor remainder 3/19! < 3e-17.
 assert np.max(np.abs(x.l))<=1 and np.max(np.abs(x.h))<=1
 s=iv(1)
 for j in range(18,0,-1):s=1+x*s/j
 return s+I(-3e-17,3e-17)
def testw(w):
 b=exp1((1-iv(w))/32)
 for i in range(5):b=b.sq()
 return iv(w)*b
def root(q,low):
 # each point q is an exact binary rational. Entire envelope certified by monotonicity.
 e=np.exp(1.); w=-lambertw(-q/e,0 if low else -1).real
 w=np.nan_to_num(w,nan=1.);delta=2e-7*np.maximum(1,w)
 for k in range(30):
  l=np.maximum(0,w-delta) if low else np.maximum(1,w-delta)
  h=np.minimum(1,w+delta) if low else (w+delta)
  l=np.where(q==1,1,l);h=np.where(q==1,1,h)
  assert np.min(l)>=0 and np.max(h)<32
  fl=testw(l);fh=testw(h)
  if low: ok=((fl.h<=q)|(l==0))&((fh.l>=q)|(h==1))
  else: ok=((fl.l>=q)|(l==1))&(fh.h<=q)
  ok|=(q==1)
  if np.all(ok):return l,h
  delta=np.where(ok,delta,2*delta)
 raise ArithmeticError('bracketing failed')
def wr(q):
 # exact monotonicity on each side of its peak.
 L=root(q.l,True)[0];U=root(q.h,True)[1]
 R=root(q.h,False)[0];V=root(q.l,False)[1]
 return I(L,U),I(R,V)
# sum of boundary bins: pairwise manually outward; pads to next power of two only if needed.
def sum_axis(a):
 l,h=a.l.copy(),a.h.copy()
 if l.ndim==1:l=l[None,:];h=h[None,:]
 while l.shape[-1]>1:
  if l.shape[-1]%2:
   l=np.pad(l,((0,0),(0,1)));h=np.pad(h,((0,0),(0,1)))
  l=dn(l[:,::2]+l[:,1::2]);h=up(h[:,::2]+h[:,1::2])
 return I(l[:,0],h[:,0])
t=iv(1)/10;C=2*t/(1-t);PI=I(3.141592653589792,3.141592653589794)
K=256
cc=iv(0)
for _ in range(K.bit_length()-1):cc=((1+cc)/2).sqrt()
ss=(1-cc.sq()).sqrt();xy=[];a=iv(1);b=iv(0)
for j in range(K+1):
 if j==K:a=iv(0);b=iv(1)
 xy.append((a,b))
 a,b=(a*cc-b*ss).pos(),(a*ss+b*cc).pos()
co=I(np.array([xy[i+1][0].l for i in range(K)]),np.array([xy[i][0].h for i in range(K)]))
si=I(np.array([xy[i][1].l for i in range(K)]),np.array([xy[i+1][1].h for i in range(K)]))
dh=PI/(2*K)
def measure(vl,vh,lobe):
 v=I(np.array(vl)[:,None],np.array(vh)[:,None]);vv=v.sq()
 if lobe:
  p=((1/vv-1)/C).sqrt();p2=p.sq()
  fac=p*co/(1-p2*si.sq()).sqrt()
  q=(1-(1-vv)*co.sq()).cut01()
 else:
  p=p2=fac=iv(1);q=(vv*(1+C*si.sq())).cut01()
 core=1+C*p2*si.sq();z=(1-t)*core
 lo,hi=wr(q);a=lo/z;b=hi/z
 area=2*sum_axis((b-a).pos()*fac*dh)
 def arc(w,rad,inner):
  # bound factor cos(phi)·w/|1-w|. Division with zero lower
  # returns +inf upper until the analytic removable-singularity bound is used.
  den=(1-w) if inner else (w-1)
  alt=up(up(co.h*w.h)/np.maximum(0,den.l))
  if lobe:
   alt2=(iv(np.maximum(1,w.h))/(2*(1-vv)).sqrt()).h
   alt=np.minimum(alt,alt2)
  assert np.all(np.isfinite(alt))
  D=(C*p2*si/core)*I(0,alt)
  return rad.sqrt()*(fac.sq()+D.sq()).sqrt()
 per=4*sum_axis((arc(lo,a,True)+arc(hi,b,False))*dh)
 return area,per
# On a regular band l<=v<=h, integral (p-I)dv equals
# [l A(l)-h A(h)]/(2 pi)+integral [A/(2pi)-L²/(4pi A)]dv.
# Elsewhere p-I>=0.
def band(l,h,lobe,N):
 assert (not lobe and h<.9045) or (lobe and l>.9046)
 vol=iv(0); bins=int(round((h-l)*N));grid=np.arange(bins+1)/N+l
 assert grid[0]==l and grid[-1]==h
 for i in range(0,bins,24):
  x=grid[i:min(i+24,bins)];y=grid[i+1:min(i+24,bins)+1]
  A,L=measure(x,y,lobe);w=A/(2*PI)-L.sq()/(4*PI*A)
  # signed w, exactly dyadic cell widths.
  vol=vol+sum_axis(I(w.l[None,:],w.h[None,:])*(1/iv(N)))
 left=measure([l],[l],lobe)[0];right=measure([h],[h],lobe)[0]
 return vol+(l*left-h*right)/(2*PI)
if __name__=='__main__':
 np.seterr(divide='ignore');N=2048
 # all cutoffs exact dyadic; skipped bands are harmless by coarea.
 d1=band(16/1024,918/1024,False,N);d2=band(936/1024,1018/1024,True,N)
 M=(1-t.sq())*(1-t.sq()).sqrt()/(exp1(iv(1))*(1-t))
 loss=M.sqrt()*(d1+d2)
 # Jensen angular bound for exactly known squeezed one-photon H.
 Hmax=(PI/2/(1-t.sq()).sqrt()).sqrt()
 exactJ=4*exp1(iv(-.5))-1
 proxy=(Hmax-loss).sq()
 print('loss lower',loss.l,'H upper',Hmax.h,'proxy squared upper',proxy.h,'actual J lower',exactJ.l)
 assert proxy.h < exactJ.l

