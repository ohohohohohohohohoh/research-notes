"""Optimize shared-message placements using only low-order co-occurrence counts.
Logically identical once a payload crosses a tree edge. Fixed topology, no coding
assumption is required for optimality under the independent-payload model.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import itertools as it
import math,json
import numpy as np

D=Path(__file__).resolve().parents[1]/'data'
N=16
M=1<<N
SITES=np.arange(M)
PC=np.array([i.bit_count() for i in range(M)],dtype='i8')
ORDERS=(2,4,6,8)
if not __debug__:raise RuntimeError('Do not disable verification with -O')

def score(k,r,t):
    if t==0 or t==k:return F(0)
    x=t*(k-t)
    if r>=2*(k//2):return F(1)
    if r==2:return F(x,k-1)
    if r==4:
        lo=k-1;hi=k*k//4
        return F(x*(lo+hi-x),lo*hi)
    if r==6 and k==8:return F(x*(804-71*x+2*x*x),2835)
    raise ValueError((k,r,t))

def newton(k,r):
    v=[score(k,r,t) for t in range(k+1)]
    a=[]
    while v:
        a.append(v[0])
        v=[y-x for x,y in zip(v,v[1:])]
    assert all(z==0 for z in a[r+1:])
    return a

def zeta(a,superset):
    b=a.copy()
    for i in range(N):
        view=b.reshape((-1,2,1<<i))
        j=0 if superset else 1
        view[:,j,:]+=view[:,1-j,:]
    return b

def tables(trace):
    freq=np.zeros(M,dtype='i8')
    for mask,v in trace:freq[mask]=v
    assert freq.sum()==4096 and int(PC[freq>0].max())<=8
    bysize=np.zeros((9,M),dtype='i8')
    bysize[PC[PC<=8],SITES[PC<=8]]=freq[PC<=8]
    stats=zeta(bysize,True)
    assert int(stats[:,0].sum())==4096
    res=[];units=[]
    for r in ORDERS:
        cf={k:newton(k,r) for k in range(2,9)}
        unit=math.lcm(*(v.denominator for l in cf.values() for v in l))
        buf=np.zeros(M,dtype='i8')
        # All terms with more than r sites are discarded before scoring.
        for k in range(2,9):
            for j in range(1,min(k,r)+1):
                c=cf[k][j]*unit
                assert c.denominator==1
                take=PC==j
                buf[take]+=int(c)*stats[k,take]
        assert int(np.abs(buf).sum())<2**60
        pred=zeta(buf,False)
        assert np.all(pred>=0) and np.array_equal(pred,pred[::-1])
        res.append(pred);units.append(unit)
    arr=np.stack(res)
    for j in range(4):
        assert np.all(arr[j]*units[-1]>=arr[-1]*units[j])
    assert units[-1]==1
    # Independently validate all 65,536 exact costs by direct intersection.
    measured=np.zeros(M,dtype='i8')
    for mask,v in trace:
        part=SITES&mask
        measured+=v*((part!=0)&(part!=mask))
    assert np.array_equal(arr[-1],measured)
    return arr,units,stats[:,0].tolist()

@lru_cache(None)
def subsets(mask,r):
    sites=[1<<i for i in range(N) if (mask>>i)&1]
    return tuple(sum(s) for s in it.combinations(sites,r))

def balanced(scores,mode):
    # Two rooms of eight, four rooms of four on an unweighted star, or a
    # binary hierarchy with clusters of 2 and 4, plus an 8 vs 8 central link.
    c=tuple(map(int,scores))
    @lru_cache(None)
    def star(mask):
        if not mask:return 0,(),1
        pin=mask&(-mask)
        best=None; count=0
        for u in subsets(mask^pin,3):
            s=u|pin;w,p,n=star(mask^s);obj=c[s]+w
            if best is None or obj<best:
                best=obj;path=(s,)+p;count=n
            elif obj==best:count+=n
        return best,path,count
    @lru_cache(None)
    def rec(mask):
        if mask.bit_count()==2:return c[mask],(mask,),1
        pin=mask&(-mask);best=None;count=0
        for u in subsets(mask^pin,mask.bit_count()//2-1):
            left=pin|u;right=mask^left
            a,p,na=rec(left);b,q,nb=rec(right)
            obj=a+b+(c[mask] if mask.bit_count()==4 else 0)
            if best is None or obj<best:
                best=obj;path=((mask,) if mask.bit_count()==4 else ())+p+q;count=na*nb
            elif obj==best:count+=na*nb
        return best,path,count
    if mode=="star4":return star(M-1)
    best=None; count=0
    for s in subsets(M-1,8):
        if not s&1:continue
        if mode=="two":
            obj=c[s];p=q=();n=1
        elif mode=="binary":
            a,p,na=rec(s);b,q,nb=rec(M-1-s)
            obj=c[s]+a+b;n=na*nb
        else:raise ValueError(mode)
        if best is None or obj<best:
            best=obj;path=(s,)+p+q;count=n
        elif obj==best:count+=n
    return best,path,count

def actual(trace,path):
    return sum(w*sum(0<s&mask<mask for s in path) for mask,w in trace)
def run():
    data=json.loads((D/'trace.json').read_text(encoding="utf-8"))
    names=list(data['profiles']); traces=data['profiles']
    T={k:tables(traces[k]) for k in names}
    result={'experts':data['experts'],'profiles':{k:T[k][2] for k in T},'modes':{}}
    for mode in ('two','star4','binary'):
        print('Topology',mode,flush=True)
        out=result['modes'][mode]={}
        for k in names:
            a,u,_=T[k]
            out[k]={}
            for i,r in enumerate(ORDERS):
                best,path,n=balanced(a[i],mode)
                meas={j:actual(traces[j],path) for j in T}
                assert int(sum(a[i,s] for s in path))==best
                assert all(int(sum(T[j][0][-1,s] for s in path))==meas[j] for j in T)
                if r==8:assert meas[k]==best
                ratio=max(score(v,r,w) for v in range(2,9) for w in range(v+1))
                assert u[i]*meas[k]<=best<=u[i]*ratio*meas[k]
                out[k][str(r)]=dict(price=str(F(best,u[i])),path=path,ties=n,real=meas)
            opt=out[k]['8']['real'][k]
            for r in ORDERS:assert out[k][str(r)]['real'][k]>=opt
            print(k,'within',[out[k][str(r)]['real'][k] for r in ORDERS],
                  'ties',[out[k][str(r)]['ties'] for r in ORDERS],
                  'fit deployed',[out['cn_fit'][str(r)]['real'][k] for r in ORDERS],flush=True)
    (D/'plans.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
if __name__=="__main__":run()
