"""Exhaust all balanced 4 x 4 partitions. No timing, real inputs or model access.
Objective=max over specified calibration sets of cost / each set's own optimum.
The evaluation split 'cn_test' never enters the selection rule.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
from math import factorial
import json,numpy as np

D=Path(__file__).resolve().parents[1]/'data'
def partitions():
    # Generate lexicographic blocks without duplicates. The smallest remaining
    # member always lies in the next block. Store combinations per residual mask.
    from functools import lru_cache
    @lru_cache(None)
    def choices(s):
        pin=s&(-s)
        return tuple(pin+sum(g) for g in combinations([1<<i for i in range(16) if s>>i&1 and (1<<i)!=pin],3))
    full=(1<<16)-1
    for a in choices(full):
        bcd=full-a
        for b in choices(bcd):
            cd=bcd-b
            for c in choices(cd):
                yield a,b,c,cd-c

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    data=json.loads((D/'trace.json').read_text(encoding='utf8'))
    plans=json.loads((D/'plans.json').read_text(encoding='utf8'))['modes']['star4']
    tags=['cn_fit','code','single','cn_test']
    groups=[sum(1<<i for i in g) for g in combinations(range(16),4)]
    gid={mask:j for j,mask in enumerate(groups)}
    # Direct set counting; no estimator, subset transform or dynamic programming.
    values=np.array([[sum(w for t,w in data['profiles'][tag] if t&mask and t&~mask)
                      for tag in tags] for mask in groups],dtype='i8')
    nr=factorial(16)//(factorial(4)**5)
    idx=np.fromiter((gid[x] for p in partitions() for x in p),dtype='u2').reshape(-1,4)
    assert idx.shape==(2627625,4)
    assert np.array_equal(np.sort(np.bincount(idx.ravel())),np.full(len(groups),nr*4//len(groups)))
    costs=sum((values[col] for col in idx.T))
    orig=costs.min(axis=0)
    assert list(orig)==[plans[t]['8']['real'][t] for t in tags]
    assert list(np.sum(costs==orig,axis=0))==[plans[t]['8']['ties'] for t in tags]
    report=dict(n=nr,oracle=dict(zip(tags,orig.tolist())),cases={})
    for k in [1,2,3]:
        # Integer common denominator for all comparisons, overflow guard.
        from math import lcm
        den=lcm(*map(int,orig[:k]))
        assert max(map(int,costs.max(axis=0)))*den<2**63
        vec=np.zeros(nr,dtype='i8')
        for j in range(k):
            vec=np.maximum(vec,costs[:,j]*(den//orig[j]))
        best=int(vec.min());arg=int(vec.argmin())
        path=[int(groups[j]) for j in idx[arg]]
        outs=[[data['experts'][i] for i in range(16) if g>>i&1] for g in path]
        ans=dict(ratio=str(F(best,den)),value=best/den,ties=int((vec==best).sum()),
                 absolute=dict(zip(tags,costs[arg].tolist())),masks=path,groups=outs)
        report['cases']['+'.join(tags[:k])]=ans
        print(tags[:k],ans,flush=True)
    # Which experts would have to change chips from the initial fit optimum?
    # The four physical chip labels can be permuted to keep as many in place as possible.
    from itertools import permutations
    base=report['cases']['cn_fit']['masks']
    lookup=np.array([[(g&b).bit_count() for b in base] for g in groups],dtype='u1')
    moves=np.empty(nr,dtype='u1')
    for lo in range(0,nr,100000):
        batch=lookup[idx[lo:lo+100000]]
        kept=np.zeros(len(batch),dtype='u1')
        for perm in permutations(range(4)):
            q=sum(batch[:,j,s] for j,s in enumerate(perm))
            kept=np.maximum(kept,q)
        moves[lo:lo+len(kept)]=16-kept
    frontier=[];bestreg=None
    for b in range(int(moves.max())+1):
        loc=np.flatnonzero(moves<=b)
        j=int(loc[vec[loc].argmin()]);v=int(vec[j])
        if bestreg is None or v<bestreg:
            rec=dict(moves=int(moves[j]),ratio=str(F(v,den)),value=v/den,
                     actual=dict(zip(tags,costs[j].tolist())),masks=[int(groups[gid0]) for gid0 in idx[j]])
            assert rec['moves']==b
            bestreg=v;frontier.append(rec)
    assert sum(moves==0)==1 and frontier[-1]['ratio']==ans['ratio']
    report['relocation']=frontier
    for rec in frontier:print('moves',rec)
    print('exhaustive',nr,'minima',orig)
    (D/'robust.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
