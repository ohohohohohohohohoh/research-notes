"""Integer enclosure for the sharp one-mode Wigner-Husimi conjecture on the
entire Gaussian-unitary orbit of any a|0>+|1>, compact residual 0 <= a <= 6.
No scipy/numpy/mpmath; every proof computation below is integer arithmetic.
Run: python stellar_one_polygon_cert.py
"""
from math import isqrt
from collections import Counter
D=1<<80
class I:
 __slots__=('l','h')
 def __init__(self,l,h=None): self.l=l;self.h=l if h is None else h
 def __add__(x,y):
  y=val(y);return I(x.l+y.l,x.h+y.h)
 __radd__=__add__
 def __neg__(x):return I(-x.h,-x.l)
 def __sub__(x,y):return x+-val(y)
 def __rsub__(x,y):return val(y)+-x
 def __mul__(x,y):
  y=val(y);p=[x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h];return I(min(p)//D,-((-max(p))//D))
 __rmul__=__mul__
 def __truediv__(x,y):
  y=val(y);assert y.l>0
  return x*I((D*D)//y.h,-((-D*D)//y.l))
 def __rtruediv__(x,y):return val(y)/x
 def sq(x):
  lo=0 if x.l<=0<=x.h else min(abs(x.l),abs(x.h))
  hi=max(abs(x.l),abs(x.h))
  return I(lo*lo//D,-((-hi*hi)//D))
 def root(x):
  assert x.l>=0
  b=isqrt(x.h*D)
  return I(isqrt(x.l*D),b+(b*b<x.h*D))
 def nonneg(x):return I(max(0,x.l),max(0,x.h))
 def lo(x):return I(x.l)
 def hi(x):return I(x.h)
def val(k):return k if isinstance(k,I) else I(k*D)
O=val(0);J=val(1)
def q(n,d):return val(n)/d
def expneg(x):
 # alternating exponential on [0,1], then 5 squarings. Neighbor parities enclose.
 assert x.l>=0 and x.h<=32*D
 y=x/32;p=J;u=J
 for j in range(1,17):
  p=p*y/j;u=u+(-p if j%2 else p)
 p=p*y/17;v=u-p
 w=I(v.l,u.h)
 for j in range(5):w=w.sq()
 return w
K=512
C=O
for _ in range(K.bit_length()-2):C=((1+C)/2).root()
S=(1-C.sq()).nonneg().root()
omega=((1-C)/2).root()
xy=[];x=J;y=O
for j in range(K//2+1):
 if j==K//2:x,y=O,J
 x=x.nonneg();y=y.nonneg()
 wt=omega*(1 if j in (0,K//2) else 2)
 xy.append((x,x.sq(),y.sq(),wt))
 x,y=x*C-y*S,x*S+y*C
# f(v)=exp(-v*v/2) and int_0^v f and universal bound |f''|<=1.
# Exact tables via f_{n+1}=r_n f_n with r_{n+1}/r_n=exp(-h^2).
N=1024;h=J/N;h2=h.sq();r=expneg(h2/2);rr=expneg(h2);dens=[J];cdf=[O]
for j in range(8*N+4):
 nxt=dens[-1]*r
 cdf.append(cdf[-1]+(dens[-1]+nxt)*h/2-h2*h/12)
 dens.append(nxt);r=r*rr
# 355/113 > pi (classical Archimedean refinement; can also use Machin)
c0=q(226,355).root().lo()
def normal_support(z):
 z=z.nonneg()
 k=(z.l*N)//D;assert k<len(dens)-1
 dx=I(z.l-k*(D//N))
 er=c0*(cdf[k]+dx*dens[k+1])
 k=(z.h*N)//D;assert k<len(dens)-1
 d=I(z.h*N-k*D)
 pe=c0*((1-d)*dens[k]+d*dens[k+1]-h2/8)
 return er.lo(),pe.lo()
def du(a):
 z=a.sq()/2;x=z/2;p=J;s=O
 for j in range(32):
  s=s+p/((j+1)*(j+2));p=p*x/((j+1)**2)
 # sum j>=32 <= 2 p32 as x<=9 and coefficient ratios <1/2.
 return (expneg(z)*(s+2*p)).hi()
def gap(al,ar,vl,vr):
 a=(al+ar)/2;v=(vl+vr)/2;b=1/v;v2=v.sq();b2=b.sq()
 k=((v2+b2)/2).root();kp=(v-b*b2)/(2*k);u=a*k
 gu=O;gv=O;gw=O
 for cc,cc2,ss2,w in xy:
  sig=(v2*cc2+b2*ss2).root();z=u*cc/sig
  er,pe=normal_support(z);e=w*pe/sig
  gu=gu+w*cc*er;gv=gv+e*v*cc2;gw=gw+e*b*ss2
 gu=gu.lo();gv=gv.lo();gw=gw.lo()
 assert min(gu.l,gv.l,gw.l)>=0
 rhs=1+du(al);out=[]
 for x in (vl,vr):
  dx=x-v;kt=k+kp*dx;bt=b-b2*dx
  assert kt.l>0 and bt.l>0
  for aa in (al,ar):
   lb=gu*aa*kt+gv*x+gw*bt
   assert lb.l>=0
   out.append((lb.sq()-aa.sq()-rhs).l)
 return min(out)
count=Counter();smallest=100*D;sample=None
def rec(al,ar,vl,vr,n=0):
 global smallest,sample
 low=gap(al,ar,vl,vr)
 if low>D//100000:
  count[n]+=1
  if low<smallest:smallest=low;sample=(al.l,ar.l,vl.l,vr.l)
  return
 assert n<23,(n,al.l/D,ar.l/D,vl.l/D,vr.l/D,low/D)
 if 5*(ar.l-al.l)>=18*(vr.l-vl.l):
  x=(al+ar)/2;rec(al,x,vl,vr,n+1);rec(x,ar,vl,vr,n+1)
 else:
  x=(vl+vr)/2;rec(al,ar,vl,x,n+1);rec(al,ar,x,vr,n+1)
if __name__=='__main__':
 rec(O,val(6),J,val(2))
 print('certified leaves:',sum(count.values()),'depth_counts:',sorted(count.items()))
 print('minimum corner slack >=',smallest,'/',D,'; approx',smallest/D)
 print('worst box (dyadic numerator / denominator):',sample,D)

