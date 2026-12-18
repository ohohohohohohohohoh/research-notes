"""Synthetic co-use tomography. Only the simulator sees the replay.
The solver observes one integer per cut into two or three nonempty blocks.
Packets are independent and copied over equal-price point-to-point links.
No origin, membership, rank order, or message content is given to recover().
Singleton events cannot be detected and are deliberately excluded.
"""
from pathlib import Path
from itertools import product
from collections import Counter
from math import comb
import json,hashlib

D=Path(__file__).resolve().parents[1]/'data'
if not __debug__:raise RuntimeError("Run with assertions.")
def bits(mask):
    while mask:
        low=mask&-mask
        yield low
        mask^=low

class Replay:
    # A private bitset per participant speeds up the oracle. The same data
    # structure is instantiated empty by the solver for already recovered items.
    def __init__(self,n):
        self.events=[0]*n
        self.total=0
    def add(self,mask,multiplicity):
        assert multiplicity>0 and mask.bit_count()>=2
        block=((1<<multiplicity)-1)<<self.total
        self.total+=multiplicity
        for i in bits(mask):self.events[i.bit_length()-1]|=block
    def touches(self,side):
        u=0
        for i in bits(side):u|=self.events[i.bit_length()-1]
        return u.bit_count()
    def measure(self,partition):
        assert 2<=len(partition)<=3 and min(partition)>0
        assert sum(partition)==(1<<len(self.events))-1
        assert not any(a&b for i,a in enumerate(partition) for b in partition[i+1:])
        return sum(map(self.touches,partition))-self.total

def recover(n,meter):
    full=(1<<n)-1
    seen=Replay(n)
    observed={};recovered={}
    def read(*parts):
        key=tuple(sorted(filter(int,parts)))
        if len(key)<=1:return 0
        if key not in observed:observed[key]=meter(key)
        return observed[key]-seen.measure(key)
    def b(mask):return read(mask,full^mask)
    def delta(i,T):
        if T==i:return 0
        rest=T^i
        return b(i)+b(rest)-read(i,rest,full^T)
    for i in bits(full):
        while (wt:=b(i))>0:
            T=full
            def thin(block):
                nonlocal T,wt
                # Try discarding this whole block before splitting it.
                if not block:return
                v=delta(i,T^block)
                assert 0<=v<=wt
                if v:
                    T^=block;wt=v
                elif block.bit_count()>1:
                    L=sum(list(bits(block))[:block.bit_count()//2])
                    thin(L);thin(block^L)
            thin(full^i)
            assert T not in recovered and wt>0 and T.bit_count()>=2
            recovered[T]=wt
            seen.add(T,wt)
    counts=Counter(map(len,observed))
    digest=hashlib.sha256(json.dumps(sorted(observed.items()),separators=(',',':')).encode()).hexdigest()
    return recovered,dict(binary=counts[2],ternary=counts[3],total=len(observed),readings_sha256=digest)

def full_inversion(n,meter):
    V=(1<<n)-1; rest=V>>1
    inside=[0]*(V+1);reads={}
    def read(*parts):
        key=tuple(sorted(parts))
        if key not in reads:reads[key]=meter(key)
        return reads[key]
    def b(s):return read(s,V^s)
    for u in range(1,rest+1):
        if u.bit_count()<2:continue
        a=u&(-u);r=u^a
        inside[u]=inside[r]+b(a)+b(r)-read(a,r,V^u)
    total=b(rest)+inside[rest];inside[V]=total
    for u in range(1,rest+1):inside[V^u]=total-b(u)-inside[u]
    for i in range(n):
        for s in range(V+1):
            if s>>i&1:inside[s]-=inside[s^(1<<i)]
    assert len(reads)==2**n-n-1
    assert Counter(map(len,reads))==Counter({2:2**(n-1)-1,3:2**(n-1)-n})
    return {i:z for i,z in enumerate(inside) if z},len(reads)

def make(n,weights):
    r=Replay(n)
    for code,v in weights.items():r.add(code,v)
    return r.measure

def blind():
    multisets=[{sum(1<<(2*i+y) for i,y in enumerate(x)):1 for x in product((0,1),repeat=3) if sum(x)%2==p} for p in (0,1)]
    probes=[make(6,s) for s in multisets]
    # Every binary split and every Euclidean configuration are blind.
    q=[tuple(f((m,63^m)) for f in probes) for m in range(1,32)]
    assert all(a==b for a,b in q)
    sides=(1,4|16,2|8|32)
    assert [f(sides) for f in probes]==[4,5]
    for weights,fn in zip(multisets,probes):
        assert full_inversion(6,fn)==(weights,57)
        assert recover(6,fn)[0]==weights
    return dict(binary_cuts_equal=len(q),three_prices=[f(sides) for f in probes])

def run(tag,n,truth):
    truth={m:w for m,w in truth.items() if m.bit_count()>=2}
    guess,cost=recover(n,make(n,truth))
    assert guess==truth
    cost.update(sites=n,distinct=len(guess),requests=sum(guess.values()))
    if n<=16:
        direct,num=full_inversion(n,make(n,truth))
        assert truth==direct
        cost['nonadaptive']=num
    else:
        cost['potential_eight_sets']=comb(n,8)
    print(tag,cost,flush=True)
    return cost

def main():
    x=json.loads((D/'whole.json').read_text())
    s=json.loads((D/'trace.json').read_text())
    out={'six':blind()}
    for k in range(3,10):
        z={m:1+(13*m+23)%17 for m in range(1<<k) if m.bit_count()>=2}
        assert full_inversion(k,make(k,z))[0]==recover(k,make(k,z))[0]==z
    for k,loss in s['profiles'].items():
        out[k]=run(k,16,dict(loss))
    out['full']=run('full',x['sites'],{int(m,16):w for m,w in x['sets']})
    (D/'tomography.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
