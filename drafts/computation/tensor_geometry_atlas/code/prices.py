"""Exact minimax factor for deterministic layout selection from co-occurrences.
Python >=3.10. Pure standard library. No floating point is used for a decision.
Run 'python code/prices.py 8 4' for a custom arity and observation order.
"""
from fractions import Fraction as F
from pathlib import Path
from math import prod,comb,lcm
from itertools import combinations,product
import json,sys

D=Path(__file__).resolve().parents[1]/'data'
if not __debug__:raise RuntimeError('Assertions must be enabled.')

def multiply_linear(poly,s,t):
    return [a*s+b*t for a,b in zip(poly+[0],[0]+poly)]

def calc(co,x):
    v=0
    for term in reversed(co):v=v*x+term
    return v

def lagrange(nodes):
    return [prod(F(xj,xj-xi) for j,xj in enumerate(nodes) if j!=i)
            for i,xi in enumerate(nodes)]

def interpolate(nodes,values):
    # Polynomial coefficients in increasing powers.
    result=[F(0)]*len(nodes)
    for xi,yi in zip(nodes,values):
        partial=[yi]
        for xj in nodes:
            if xj!=xi:partial=multiply_linear(partial,F(xj,xj-xi),F(1,xi-xj))
        result=[a+b for a,b in zip(result,partial)]
    return result

def solve(k,r):
    if min(k,r)<2:raise ValueError('Use k>=2 and r>=2.')
    n=k//2;d=r//2
    x=[i*(k-i) for i in range(1,n+1)]
    if d>=n:
        poly=[F(1)]
        for xi in x:poly=multiply_linear(poly,1,F(-1,xi))
        poly=[1-poly[0]]+[-a for a in poly[1:]]
        assert all(calc(poly,z)==1 for z in x)
        return F(1),poly,[],[],0
    # Discrete alternation with an exact dual certificate. Match the order of
    # the active constraint replacing an endpoint of a violated interval.
    piv=[(i*(n-1))//d for i in range(d+1)]
    it=0;ratio=F(0)
    while True:
        z=[x[i] for i in piv]
        w=lagrange(z)
        assert sum(w)==1 and all(a*(-1)**j>0 for j,a in enumerate(w))
        last=ratio
        ratio=sum(w[::2])/(-sum(w[1::2]))
        assert ratio>last
        it+=1
        poly=interpolate(z,[F(1) if i%2==0 else ratio for i in range(d+1)])
        assert poly[0]==0
        gap,j,sign=max((v,i,b) for i,xi in enumerate(x)
                         for y in (calc(poly,xi),) for b,v in enumerate((1-y,y-ratio)))
        if gap<=0:break
        assert j not in piv
        h=sum(i<j for i in piv)
        m=h if h%2==sign else h-1
        assert 0<=m<=d
        piv[m]=j
        assert sorted(piv)==piv
    # Check both feasible primal and objective-matching dual distributions.
    assert all(1<=calc(poly,z)<=ratio for z in x)
    high=F(0);low=F(0)
    for u in range(d+1):
        a=sum(w[i]*z[i]**u for i in range(0,d+1,2))
        b=-sum(w[i]*z[i]**u for i in range(1,d+1,2))
        assert a-b==(1 if u==0 else 0)
        if u==0:high,low=a,b
    assert high/low==ratio
    return ratio,poly,[i+1 for i in piv],w,it

def integer_witness(k,r):
    factor,co,piv,w,it=solve(k,r)
    if not w:return {},{}
    hc=sum(w[::2])
    h={};l={0:F(1,hc)}
    for i,val in zip(piv,w):
        (h if val>0 else l)[i]=abs(val)/hc
    def expand(table):
        single={}
        for t,wt in table.items():
            mult=1 if 2*t==k else 2
            single[t]=single[k-t]=wt/(mult*comb(k,t))
        return single
    a,b=map(expand,(h,l))
    den=lcm(*(z.denominator for dic in (a,b) for z in dic.values()))
    a={i:int(v*den) for i,v in a.items()};b={i:int(v*den) for i,v in b.items()}
    for order in range(min(k,r)+1):
        # Any ordered choice of s binary coordinates with j ones.
        for j in range(order+1):
            matches=lambda f:sum(comb(k-order,i-j)*v for i,v in f.items() if 0<=i-j<=k-order)
            assert matches(a)==matches(b)
    bad=den-a.get(0,0)-a.get(k,0)
    good=den-b.get(0,0)-b.get(k,0)
    assert bad==den and F(bad,good)==factor
    return a,b

def parity():
    # Four A/B/C/D positions choose one of two distinct agents each.
    sides=[{0,*s} for s in combinations(range(1,8),3)]
    assert len(sides)==35
    q=[[set(2*i+b for i,b in enumerate(bits)) for bits in product(range(2),repeat=4)
        if sum(bits)%2==par] for par in range(2)]
    for h in range(4):
        for s in combinations(range(8),h):
            assert sum(set(s)<=a for a in q[0])==sum(set(s)<=a for a in q[1])
    val=lambda e,a:sum(0<len(a&t)<len(t) for t in e)
    pairs=[tuple(val(e,a) for e in q) for a in sides]
    assert (pairs.count((6,8)),pairs.count((8,6)),pairs.count((8,8)))==(4,4,27)
    return [{'left':sorted(a),'costs':v} for a,v in zip(sides,pairs)]

def main():
    if len(sys.argv)==3:
        k,r=map(int,sys.argv[1:]);ratio,co,piv,w,it=solve(k,r)
        print('worst ratio',ratio,float(ratio),'P low-to-high',list(map(str,co)))
        print('support min(t,k-t)',piv,'interpolation weights',list(map(str,w)))
        print('integer witnesses per Hamming weight H,L',integer_witness(k,r))
        return
    report={'parity':parity(),'tables':{},'witnesses':{}}
    for k in (4,6,8,12,16,32,64,128,256):
        rows={}
        for r in range(2,min(k,16)+1,2):
            q,co,piv,w,it=solve(k,r)
            rows[r]={'R':str(q),'ratio':float(q),'poly':list(map(str,co)),'support':piv,'dual':list(map(str,w)),'steps':it}
            if k<=16:integer_witness(k,r)
        report['tables'][k]=rows
        print(k,'R at orders 2..8',[z['R'] for z in list(rows.values())[:4]])
    for r in (2,4,6):
        a,b=integer_witness(8,r)
        report['witnesses'][r]={'H':a,'L':b}
        print('arity 8, order',r,a,b)
    # Additional checks on arities between displayed rows.
    count=0
    for n in range(2,33):
        for d in range(1,min(n//2,7)+1):
            u=solve(n,2*d)[0]
            assert solve(n,2*d+1)[0]==u
            if d==1:assert u==F(n*n//4,n-1)
            if n%2==0 and 2*d==n-2:assert u==F(2**(n-2),2**(n-2)-1)
            assert u>=1
            count+=1
    print('checked even/odd pairs',count,'and 35 balanced partitions')
    (D/'prices.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
