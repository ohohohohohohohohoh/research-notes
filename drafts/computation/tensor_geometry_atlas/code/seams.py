"""Exact certificates for D3IL three-piece compatibility tensors.
Numerical LP proposes an ordered flag and a list of bases. Every rank,
nonnegative rational mixture, and block slope is rechecked using integers;
the LP's objective/status is not an optimality certificate.
"""
from pathlib import Path
from itertools import permutations,product
from math import factorial,log,exp,prod
from fractions import Fraction as F
import numpy as np, json
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
D=Path(__file__).resolve().parents[1]/'data'
if not __debug__:raise RuntimeError("Keep assertions on.")
# Prime 2^127-1 exceeds the Hadamard bound 32^16 on all 0/1 minors of order <=32.
# Consequently ranks of these matrices agree over Q and this finite field.
P=2**127-1
def base(vectors,idx):
    piv={};out=[]
    for i in idx:
        v=list(vectors[i])
        for col,row in piv.items():
            if (c:=v[col]):v=[(x-c*y)%P for x,y in zip(v,row)]
        if not any(v):continue
        col=next(t for t,x in enumerate(v) if x)
        mul=pow(v[col],-1,P)
        piv[col]=[(z*mul)%P for z in v]
        out.append(i)
    return out
def r(A,S):return len(base(A,S))
def inc(S,b):return [int(j in b) for j in S]
def rangebasis(A,pre,S,w):
    pivot=base(A,pre)
    return tuple(sorted(base(A,pivot+[i for _,i in sorted(zip(-w,S))])[len(pivot):]))
def separate(A,B,pre,S,post):
    a=r(A,pre+S)-r(A,pre);b=r(B,post+S)-r(B,post)
    assert min(a,b)>0
    n=len(S)
    # min b*L(x)+a*R(1-x) on a cube via separation of linear constraints.
    I=set();J=set();x=np.full(n,.5)
    for it in range(300):
        li=rangebasis(A,pre,S,x);ri=rangebasis(B,post,S,1-x)
        if li in I and ri in J:break
        I.add(li);J.add(ri)
        L=[inc(S,g)+[-1,0] for g in sorted(I)]
        R=[[-z for z in inc(S,g)]+[0,-1] for g in sorted(J)]
        res=linprog([0]*n+[b,a],A_ub=L+R,b_ub=[0]*len(L)+[-b]*len(R),
                    bounds=[(0,1)]*n+[(0,None)]*2,method='highs')
        assert res.success
        x=res.x[:n]
    else:raise RuntimeError("separation did not terminate")
    if res.fun<a*b-1.e-6:
        for v in sorted(set(x),reverse=True):
            H=[j for j,z in zip(S,x) if z>=v]
            T=sorted(set(S)-set(H))
            if b*(r(A,pre+H)-r(A,pre))+a*(r(B,post+T)-r(B,post))<a*b:
                return None,H,T
        raise AssertionError('separation')
    # Fractional common base distributions in the two quotients.
    assert len(li)==a and len(ri)==b
    v=-res.ineqlin.marginals
    lp=[(list(h),F(float(z)/b).limit_denominator(10**8)) for h,z in zip(sorted(I),v[:len(I)]) if z>1.e-8]
    rp=[(list(h),F(float(z)/a).limit_denominator(10**8)) for h,z in zip(sorted(J),v[len(I):]) if z>1.e-8]
    for data,kk,mat,head in ((lp,a,A,pre),(rp,b,B,post)):
        assert sum(wt for _,wt in data)==1 and min(wt for _,wt in data)>0
        for which,_ in data:
            assert set(which)<=set(S) and len(which)==kk and r(mat,head+which)==r(mat,head)+kk
    for j in S:
        assert sum(wt/a for G,wt in lp if j in G)==sum(wt/b for G,wt in rp if j in G)
    rec=lambda m:[[g,w.numerator,w.denominator] for g,w in m]
    return dict(middle=S,a=a,b=b,left_bases=rec(lp),right_bases=rec(rp)),None,None
def flag(A,B,pre,S,post):
    block,H,T=separate(A,B,pre,S,post)
    if block:return [block]
    return flag(A,B,pre,H,T+post)+flag(A,B,pre+H,T,post)
def capacity(ab,n):
    out={(1,1):1}
    for _ in range(n):
        nxt={}
        for (x,y),count in out.items():
            for a,b in ab:
                pair=(x*a,y*b);nxt[pair]=nxt.get(pair,0)+count
        out=nxt
    return sum(min(x,y)*count for (x,y),count in out.items())
def constant(ab):
    deriv=lambda t:sum((x**t)*(y**(1-t))*log(x/y) for x,y in ab)
    if deriv(0)>=0:h=0.
    elif deriv(1)<=0:h=1.
    else:
        lo,hi=0,1
        for _ in range(80):
            h=(lo+hi)/2
            if deriv(h)<0:lo=h
            else:hi=h
        h=(lo+hi)/2
    return h,sum((x**h)*(y**(1-h)) for x,y in ab)
def verify_flow(A,B):
    g=np.zeros((130,130),dtype='int64')
    g[0,1:33]=1;g[1:33,33:65]=A;g[33:65,65:97]=np.eye(32,dtype=int)
    g[65:97,97:129]=B;g[97:129,129]=1
    sol=maximum_flow(csr_matrix(g),0,129);v=sol.flow.toarray()
    real=[]
    for i in np.flatnonzero(v[0]>0):
        j,=np.flatnonzero(v[i]>0);k,=np.flatnonzero(v[j+32]>0)
        real.append(list(map(int,(i-1,j-33,k-97))))
    assert all(A[i,j] and B[j,k] for i,j,k in real)
    assert len(real)==sol.flow_value and all(len({row[t] for row in real})==len(real) for t in range(3))
    reach={0}
    while True:
        q=reach|set(np.flatnonzero((g-v)[list(reach)].max(axis=0)>0))
        if q==reach:break
        reach=q
    assert 129 not in reach and g[np.ix_(list(reach),sorted(set(range(130))-reach))].sum()==len(real)
    return real,sorted(map(int,reach))
def residuals(t):
    ans={}
    for order in permutations(range(3)):
        a=t.transpose(*order,*range(3,t.ndim))
        q=[]
        for m in [1,2]:
            table=a.reshape(32**m,-1)
            _,ids=np.unique(table,axis=0,return_inverse=True)
            ids=ids.ravel()
            assert np.array_equal(np.unique(table,axis=0)[ids],table)
            q.append(int(ids.max()+1))
        ans[''.join('ABC'[j] for j in order)]=q
    return ans
def main():
    s=json.loads((D/'seams.json').read_text(encoding='utf8'))
    res={};ts=[]
    for k,lists in s['seams'].items():
        A,B=(np.array([[int(i in row) for i in range(32)] for row in mask]) for mask in lists)
        T=A[:,:,None]*B[None,:,:];ts.append(T)
        left,right=A.T.tolist(),B.tolist()
        active=[j for j in range(32) if any(left[j]) and any(right[j])]
        good,reach=verify_flow(A,B)
        item=dict(nonzero=int(T.sum()),flow=len(good),triples=good,source_side=reach,states=residuals(T))
        if active:
            seq=flag(left,right,[],active,[])
            ab=[(row['a'],row['b']) for row in seq]
            assert sorted(ab,key=lambda z:F(*z))==ab
            item.update(flag=seq,blocks=ab,Q=[capacity(ab,n) for n in range(1,6)],limit_numerical=constant(ab))
            print(k,len(good),'a,b',ab,'subranks',item['Q'],'minimizer/value',item['limit_numerical'])
        res[k]=item
    res['all_tolerances']=residuals(np.stack(ts,axis=-1))
    assert [res[k]['flow'] for k in ('1','2','4')]==[0,11,24]
    assert [res[k]['Q'][0] for k in ('2','4')]==[10,18]
    (D/'seams_proof.json').write_text(json.dumps(res,indent=1)+'\n',encoding='utf8')
    print(res['4']['states'],res['all_tolerances'])
if __name__=='__main__':main()
