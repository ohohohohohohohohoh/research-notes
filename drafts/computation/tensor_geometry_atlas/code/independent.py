"""Check the relocation Pareto boundary without running the original enumeration.
For each 8+8 split, independently form two decompositions into 4+4. Each
4x4 placement occurs three times. Group scores are reconstructed using only
up to order-four statistics per projected arity. No expert identifiers are used
by the optimization after the subset tallies are computed.
"""
from itertools import combinations
from collections import Counter
from fractions import Fraction
from pathlib import Path
from math import lcm
import numpy as np,json
D=Path(__file__).resolve().parents[1]/'data'
def subsets(mask,k):
    return (sum(1<<v for v in row) for row in combinations([j for j in range(16) if (mask>>j)&1],k))
def counts(records):
    touch=Counter();inside=Counter()
    for m,weight in records:
        a=m.bit_count()
        if a>=2:
            for k in range(1,min(a,4)+1):
                for p in subsets(m,k):touch[p]+=weight
            if a<=4:inside[m]+=weight
    def score(g):
        return sum((1 if k%2 else -1)*touch[p]-inside[p] for k in range(1,5) for p in subsets(g,k))
    return score
def main():
    if not __debug__:raise RuntimeError('Enable asserts.')
    inputs=json.loads((D/'trace.json').read_text())
    target=json.loads((D/'robust.json').read_text())
    names=['cn_fit','code','single','cn_test']
    check=[counts(inputs['profiles'][k]) for k in names]
    V=2**16-1
    costs=np.zeros((V+1,4),dtype='int64')
    for g in subsets(V,4):
        costs[g]=[f(g) for f in check]
        assert list(costs[g])==[sum(w for m,w in inputs['profiles'][k] if 0<(g&m)<m) for k in names]
    base=target['cases']['cn_fit']['masks']
    pairs=list(combinations(range(4),2))
    keep=np.array([[(v&w).bit_count() for w in base] for v in range(V+1)],dtype='i2')
    def half(rows):
        splits=np.array([[g for g in subsets(row,4) if g&(row&-row)] for row in rows],dtype='i4')
        other=np.array(rows)[:,None]^splits
        a,b=keep[splits],keep[other]
        stay=[np.maximum(a[:,:,i]+b[:,:,j],a[:,:,j]+b[:,:,i]) for i,j in pairs]
        assert splits.shape[1]==35
        return costs[splits]+costs[other],stay
    left=[x for x in subsets(V,8) if x&1]
    assert len(left)==6435
    best=[int(target['oracle'][k]) for k in names]
    L=lcm(*best[:3]);factors=np.array([L//x for x in best[:3]],dtype='i8')
    assert 16384*L<2**63
    curve=np.full(17,2**62,dtype='i8')
    lows=np.full(4,10**8,dtype='i8')
    count=0;ties=0
    for i in range(0,len(left),70):
        chunk=left[i:i+70]
        a,ka=half(chunk)
        b,kb=half([V-x for x in chunk])
        # Complement of pairs[j] is pairs[5-j] in lexicographic order.
        kept=np.maximum.reduce([w[:,:,None]+z[:,None,:] for w,z in zip(ka,kb[::-1])])
        c=a[:,:,None,:]+b[:,None,:,:]
        reg=np.max(c[:,:,:,:3]*factors,axis=3)
        lows=np.minimum(lows,c.min(axis=(0,1,2)))
        for nm in np.unique(kept):
            m=16-int(nm);curve[m]=min(curve[m],int(reg[kept==nm].min()))
        ties+=int((reg==Fraction(target['cases']['cn_fit+code+single']['ratio'])*L).sum())
        count+=reg.size
    assert count==3*target['n'] and ties==3 and list(lows)==best
    got={i:str(Fraction(int(v),L)) for i,v in enumerate(curve) if not i or v<min(curve[:i])}
    assert got=={row['moves']:row['ratio'] for row in target['relocation']}
    from itertools import permutations
    for row in target['relocation']:
        assert row['moves']==16-max(sum((a&b).bit_count() for a,b in zip(v,base)) for v in permutations(row['masks']))
        assert list(costs[row['masks']].sum(axis=0))==[row['actual'][n] for n in names]
    res=dict(group_count=1820,partitions_with_repeats=count,unique_placements=count//3,minima=list(map(int,lows)),recovered_frontier=got)
    print(res)
    (D/'independent.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
