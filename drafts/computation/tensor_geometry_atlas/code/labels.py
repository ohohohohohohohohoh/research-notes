"""Select actual triples without false cross-combinations. One-copy results
exhaust all admissible middle subsets. Double-copy results are certified
constructions, not upper bounds. Triangular restrictions certify a growth rate.
"""
import json
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
from random import Random
D=Path(__file__).resolve().parents[1]/'data'
def sets(x):
    return [i for i in range(x.bit_length()) if (x>>i)&1]
def pairmask(x,y):
    return sum(y<<(32*i) for i in sets(x))
def all_private(A,B):
    record=Counter();win=[]
    def extend(S,i):
        nonlocal win
        record[len(S)]+=1
        if len(S)>len(win):win=S
        for j in range(i,32):
            a,b=A[j],B[j]
            T=[]
            for vi,x,y in S:
                if not (x&~a and y&~b):break
                T.append((vi,x&~a,y&~b))
            else:
                for vi,x,y in S:
                    a&=~A[vi];b&=~B[vi]
                if a and b:extend(T+[(j,a,b)],j+1)
    extend([],0)
    return [j for j,a,b in win],list(record.values())
def triangle(M,S):
    L=S.copy();out=[]
    while L:
        for j in L:
            other=0
            for x in L:
                if j!=x:other|=M[x]
            v=M[j]&~other
            if v:
                p=(v&-v).bit_length()-1
                L.remove(j);out.append([j,p]);break
        else:raise AssertionError('nontriangular')
    for i,(j,v) in enumerate(out):
        assert (M[j]>>v)&1 and not any((M[h]>>v)&1 for h,t in out[i+1:])
    return out
def witness(A,B,S):
    C=[]
    for j in S:
        a=A[j];b=B[j]
        for t in S:
            if t!=j:a&=~A[t];b&=~B[t]
        assert a and b
        C.append([(a&-a).bit_length()-1,j,(b&-b).bit_length()-1])
    assert len(S)==len(set(S))
    assert all(sum(A[t]>>x&1 for t in S)==sum(B[t]>>y&1 for t in S)==1 for x,j,y in C)
    return C
def construct(A,B,seed,rng):
    keys=[i for i in range(len(A)) if A[i] and B[i]]
    seq=keys[:];rng.shuffle(seq)
    opts=seed+[j for j in seq if j not in seed]
    S=[];aa=bb=0
    for j in opts:
        a=A[j]&~aa;b=B[j]&~bb
        if not a or not b:continue
        if all(x&~A[j] and y&~B[j] for i,x,y in S):
            S=[(i,x&~A[j],y&~B[j]) for i,x,y in S]+[(j,a,b)]
            aa|=A[j];bb|=B[j]
    return [i for i,x,y in S]
def squarecase(M1,M2,center):
    rng=Random(38209)
    A,B=([pairmask(i,j) for i in M for j in M] for M in [M1,M2])
    seed=[i*32+j for i in center for j in center];best=seed
    for t in range(200):
        init=rng.sample(best,int(len(best)*(0.9 if t%7 else 0.6)))
        S=construct(A,B,init,rng)
        if len(S)>len(best):best=S
    return witness(A,B,sorted(best))
def main():
    if not __debug__:raise RuntimeError("Do not disable assertions.")
    data=json.loads((D/'seams.json').read_text(encoding='utf8'))
    chains={'2':[1,3,8,11,12,16,19,23,25,27],'4':[2,3,5,10,12,14,15,16,17,19,21,22,23,24,25]}
    output={}
    for k in chains:
        a,b=data['seams'][k]
        A=[sum(1<<i for i,row in enumerate(a) if j in row) for j in range(32)]
        B=[sum(1<<j for j in row) for row in b]
        opt,num=all_private(A,B)
        tri=[triangle(M,chains[k]) for M in [A,B]]
        pair=squarecase(A,B,opt)
        assert len(pair)>len(opt)**2
        output[k]=dict(counts_by_size=num,one_copy=witness(A,B,opt),triangular=tri,two_copies=pair)
        print(k,num,'single',len(opt),'pair',len(pair),'triangular',len(tri[0]),flush=True)
    (D/'labels.json').write_text(json.dumps(output,separators=(',',':'))+'\n',encoding='utf8')
if __name__=='__main__':main()
