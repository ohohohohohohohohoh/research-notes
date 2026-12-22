"""Exactly enclose a fixed seven-exposure, freely phased design after any one loss.
No external packages. Run: python fixed_free_check.py
"""
from fractions import Fraction as Q

def inverse(matrix):
    n = len(matrix)
    a = [list(row) + [Q(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for j in range(n):
        p = next(i for i in range(j,n) if a[i][j])
        a[j], a[p] = a[p], a[j]
        d = a[j][j]
        a[j] = [x / d for x in a[j]]
        for i in range(n):
            if i != j:
                d = a[i][j]
                a[i] = [u-d*v for u,v in zip(a[i],a[j])]
    return [row[n:] for row in a]

def row(t,q):
    c,s = (1-q*q)/(1+q*q), 2*q/(1+q*q)
    return [Q(1),c,s,Q(t),t*c,t*s]

def target(X):
    M = [[sum(x[i]*x[j] for x in X) for j in range(6)] for i in range(6)]
    v = inverse(M)
    return v[1][1],v[1][2],v[2][2]

def leq(v,bound):
    a,h,c = v
    return bound >= a and bound >= c and (bound-a)*(bound-c)>=h*h

qs = list(map(Q, ['0','7/8','39/5','-8/7','39/5','7/8','0']))
X = [row(t,q) for t,q in zip(range(-3,4),qs)]
risks = [target(X[:i]+X[i+1:]) for i in range(7)]
scale = 10**12
# Binary-search a rational upper bound on max(lambda_max), using 2x2 PSD tests.
lo,hi=0,scale
assert all(leq(v,Q(hi,scale)) for v in risks)
while hi-lo>1:
    m=(lo+hi)//2
    if all(leq(v,Q(m,scale)) for v in risks): hi=m
    else: lo=m
assert any(not leq(v,Q(lo,scale)) for v in risks)
assert all(leq(v,Q(hi,scale)) for v in risks)
assert Q(6,7) < Q(lo,scale)
print("worst fixed-design variance lies in", (lo,hi), "/ 10^12")
print("limiting erasures (time slots):", [i-3 for i,v in enumerate(risks) if not leq(v,Q(lo,scale))])

# Independent exact check of the full-data/deleted-data rank-one identity
# over a nonuniform-precision design as well as the unit-weight design.
for w in ([Q(1)]*7,[Q(t,4) for t in [2,5,4,7,3,3,4]]):
    def weighted(skip=-1):
        return inverse([[sum(w[k]*x[i]*x[j] for k,x in enumerate(X) if k!=skip)
                         for j in range(6)] for i in range(6)])
    V = weighted()
    ds=[]
    for k,x in enumerate(X):
        g=[sum(a*b for a,b in zip(r,x)) for r in V]
        d=1-w[k]*sum(a*b for a,b in zip(g,x))
        assert d>0
        ds.append(d)
        U=weighted(k)
        for i in (1,2):
            for j in (1,2):
                assert U[i][j]==V[i][j]+w[k]*g[i]*g[j]/d
    assert sum(ds)==1
print("exact leave-one-out checks: equal and unequal precision (sum 7 each)")
