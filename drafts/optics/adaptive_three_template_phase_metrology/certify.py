"""Rigorous interval certificates for finite minimax values (Python stdlib only).
Each integer pair (l,u) certifies l/10**12 <= risk <= u/10**12.
No finite arithmetic uses floating point. Run: python certify.py
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from itertools import combinations
import json
Q=10**12
# Finite achievable risks in these time grids are <1e4; infinity is explicitly flagged.
INF=(float("inf"),float("inf"))  # exact ordering sentinel, never used in finite arithmetic
def ends(x,y,fn):
    return fn(x[0],y[0]),fn(x[1],y[1])
def risk(q,t):
    v=[]
    for k in range(3):
        w=[s for s,j in zip(t,q) if j==k]
        if w==[0]:
            v.append(F(1));continue
        if len(w)<2:return INF
        m=sum(z*z for z in w)
        v.append(F(m,len(w)*m-sum(w)**2))
    a,b,c=v
    d=((a-b)**2+(a-c)**2+(b-c)**2)/2
    # isqrt(floor(Q**2*d)) = floor(Q*sqrt(d)).
    h=isqrt(Q**2*d.numerator//d.denominator)
    lower=F(2,9)*(Q*sum(v)+h)
    upper=F(2,9)*(Q*sum(v)+h+1)
    return lower.numerator//lower.denominator,-(-upper.numerator//upper.denominator)
def chop(q,e):
    return q[:e]+(-1,)+q[e+1:]
t7=tuple(range(-3,4));t9=tuple(range(-4,5))
@lru_cache(None)
def game(q,e):
    if len(q)==7:return risk(q,t7)
    fail=game(q+(-1,),False) if e else (-1,-1)
    ans=INF
    for k in range(3): ans=ends(ans,ends(fail,game(q+(k,),e),max),min)
    return ans
def fixed(q):
    x=risk(q,t9)
    for i in range(9):x=ends(x,risk(chop(q,i),t9),max)
    return x
best=INF;count=0
for A in combinations(range(9),3):
    R=set(range(9))-set(A)
    for B in combinations(sorted(R),3):
        word=tuple(0 if i in A else 1 if i in B else 2 for i in range(9))
        best=ends(best,fixed(word),min);count+=1
assert count==1680
vals={'unit':'divide both integer endpoints by 10^12','fixed_9_best':best,
      'fixed_9_ABCx3':fixed((0,1,2)*3),'feedback_7_minimax':game((),True)}
assert all(u-l<=2 for (l,u) in list(vals.values())[1:])
print(json.dumps(vals,indent=2))

