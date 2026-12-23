"""Restricted O9 two late waits, no target read. Synthetic certs, exact stdlib rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

lo, hi = F(1,4), F(7,8)
# Each line: mobile fraction A, [(X, normalized mobile probability)].
left = (F(19,20), ((lo,F(1,2)),(F(4,5),F(1,2))))
right = (F(39,40), ((F(3,5),F(9,10)),(hi,F(1,10))))
def mobile(world,j):
    return sum(w*x**j for x,w in world[1])
def observed(world,j):
    A = world[0]
    return 1-A+A*mobile(world,j)
box = {2:(observed(left,2),observed(right,2)),4:(observed(right,4),observed(left,4))}
assert all(0<L<U<1 for L,U in box.values())
klo, khi = 1/right[0], 1/left[0]
def Q(a,c): # ascending coefficient array of Q(y): signed Hermite interpolant to sqrt(y).
    d=2*c*(a+c)**2
    return (a*c*c*(a+2*c)/d,(a*a+2*a*c+3*c*c)/d,-1/d)
def evalq(ac,y):
    return sum(co*y**j for j,co in enumerate(Q(*ac)))
for a,c in [(lo,F(4,5)),(hi,F(3,5))]:
    for j in range(101):
        x=lo+(hi-lo)*j/100
        assert x-evalq((a,c),x*x)==(x-a)*(x-c)**2*(x+a+2*c)/(2*c*(a+c)**2)
def corner_value(ac,k,f2,f4):
    h0,h1,h2=Q(*ac)
    return h0+h1*(1-k*(1-f2))+h2*(1-k*(1-f4))
cs=list(product((klo,khi),box[2],box[4]))
low = min(corner_value((lo,F(4,5)),*c) for c in cs)
high = max(corner_value((hi,F(3,5)),*c) for c in cs)
assert low == mobile(left,1) == F(21,40)
assert high == mobile(right,1) == F(251,400)
q2lo,q2hi=mobile(left,2),mobile(right,2)
assert q2lo == min(1-k*(1-f2) for k in (klo,khi) for f2 in box[2])
assert q2hi == max(1-k*(1-f2) for k in (klo,khi) for f2 in box[2])
outerlo=(q2lo+lo*hi)/(lo+hi)
assert outerlo<low and high**2<q2hi
assert isqrt(q2hi.numerator)**2!=q2hi.numerator or isqrt(q2hi.denominator)**2!=q2hi.denominator
print('F(2), F(4) bands:',box)
print('sharp T(1):',low,high,'width',high-low)
print('mean-only T(1):',outerlo,'sqrt('+str(q2hi)+')','width (display only)',float(q2hi)**.5-float(outerlo))
print('relative width contraction (display only)',1-float(high-low)/(float(q2hi)**.5-float(outerlo)))
# For each band constructed above, fixed-N centered Hoeffding at least 1-4 exp(-5)>0.97.
for j in [2,4]:
    L,U=box[j]
    p=(1+(L+U)/2)/2
    e=(U-L)/2
    K0,N0=p.numerator,p.denominator
    multiplier=(F(10,1)/(N0*e*e)).__ceil__() # ceil(10/(N0 e^2))
    N,K=multiplier*N0,multiplier*K0
    assert N*e*e>=10 and F(2*K-N,N)==(L+U)/2 and p==F(K,N)
    print('fixture only, wait, N,K:',j,N,K)
# More modest fixed design, ordinary symmetric Hoeffding bands nested in the fixture box.
# Reported [low,high] is an enclosure for these nested bands, not their sharp endpoints.
for j,N,e in [(2,50_000,F(1,64)),(4,20_000,F(1,40))]:
    L,U=box[j]; p=(1+(L+U)/2)/2
    K=round(p*N); m=F(2*K-N,N)
    assert L<=m-e<m+e<=U and N*e*e>=10
    print('nested synthetic symmetric bands wait,N,K,rad:',j,N,K,e)
def ev2(a,b,mu,s):
    if a==b: return a**s
    return ((b-mu)*a**s+(mu-a)*b**s)/(b-a)
# Independent checks with 3,4,5,7 movers and rational targets s=3,4 in Y=X notation.
trials=0
for m in (3,4,5,7):
    for seed in range(1,19):
        ys=[F(2+j*(12//(m-1)),18) for j in range(m)]
        weights=[F((j*11+seed*3)**2%31+1) for j in range(m)]
        weights=[w/sum(weights) for w in weights]
        u=sum(w*y for y,w in zip(ys,weights))
        v=sum(w*y*y for y,w in zip(ys,weights))-u*u
        a,b=F(1,18),F(17,18)
        ul=u+v/(u-a); ur=u-v/(b-u)
        for s in (3,4):
            val=sum(w*y**s for y,w in zip(ys,weights))
            assert ev2(a,ul,u,s) <= val <= ev2(ur,b,u,s)
            assert ev2(a,ul,u,2) == ev2(ur,b,u,2) == u*u+v
            trials+=1
print('exact multi-mode extremal tests:',trials,'PASS')
