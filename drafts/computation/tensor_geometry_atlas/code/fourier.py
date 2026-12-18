"""Synthesize and execute tree protocols for F_17, N=16.
The test evaluates all 16 basis vectors simultaneously, hence verifies the linear
circuit on every input. Also solve the cut-rank tree DP over every shape and
placement for these sizes; for N<=8 check arbitrary independent output slots.
No floats, external weights, network, or circuit library.
"""
from pathlib import Path
from functools import lru_cache
from itertools import combinations,permutations
import json,numpy as np

D=Path(__file__).resolve().parents[1]/'data'
if not __debug__:raise RuntimeError('Enable asserts')
P=17

def fourier(n):
    assert n in (2,4,8,16)
    z=pow(3,16//n,P)
    assert pow(z,n,P)==1 and pow(z,n//2,P)==16
    return np.array([[pow(z,i*j,P) for j in range(n)] for i in range(n)],dtype=np.int64)

def rref(a):
    # Input submatrices are at most 16 x 16. All entries kept in [0,16].
    a=np.asarray(a).copy()%P
    k=0;piv=[]
    for j in range(a.shape[1]):
        w=np.flatnonzero(a[k:,j])
        if not len(w):continue
        i=k+int(w[0]); a[[k,i]]=a[[i,k]]
        a[k]=(a[k]*pow(int(a[k,j]),-1,P))%P
        q=a[:,j].copy();q[k]=0
        a=(a-q[:,None]*a[k,:])%P
        piv.append(j);k+=1
        if k==a.shape[0]:break
    out=a[:k]
    assert np.array_equal(out[:,piv],np.eye(k,dtype=np.int64))
    return out,piv

def lab(n,rev):
    m=n.bit_length()-1
    return [int(f'{i:0{m}b}'[::-1],2) if rev else i for i in range(n)]

def build(n,rev):
    a=fourier(n);nodes={}
    def add(label):
        nodes[len(nodes)]={'edges':[],'leaf':label}
        return len(nodes)-1
    def link(p,q):
        nodes[p]['edges'].append(q)
        nodes[q]['edges'].append(p)
    def grow(order):
        if len(order)==1:return add(order[0])
        root=add(None);half=len(order)//2
        link(root,grow(order[:half]));link(root,grow(order[half:]))
        return root
    order=lab(n,rev)
    root1=grow(order[:n//2]);root2=grow(order[n//2:])
    link(root1,root2)
    @lru_cache(None)
    def leaves(u,v):
        if nodes[u]['leaf'] is not None:return (nodes[u]['leaf'],)
        return tuple(sorted(x for t in nodes[u]['edges'] if t!=v for x in leaves(t,u)))
    basis={};piv={};ops=[];packets={};sizes={}
    source=np.eye(n,dtype='i8')
    for u,v in sorted(((u,v) for u in nodes for v in nodes[u]['edges']),key=lambda e:len(leaves(*e))):
        key=f'{u}>{v}'
        S=list(leaves(u,v));T=list(leaves(v,u))
        B,cols=rref(a[np.ix_(T,S)])
        piv[key]=[S[j] for j in cols]
        basis[key]=np.zeros((len(B),n),dtype='i8');basis[key][:,S]=B
        arguments={}
        if len(S)==1:
            start='in'+str(S[0])
            packets[start]=source[S]
            arguments[start]=B
        else:
            for w in nodes[u]['edges']:
                if w==v:continue
                incoming=f'{w}>{u}'
                arguments[incoming]=basis[key][:,piv[incoming]]
        packets[key]=sum(c@packets[q] for q,c in arguments.items())%P
        assert np.array_equal(packets[key],basis[key])
        ops.append({'to':key,'length':len(B),'from':{q:c.tolist() for q,c in arguments.items()}})
        sizes[(u,v)]=len(B)
    for u in nodes:
        i=nodes[u]['leaf']
        if i is None:continue
        t=nodes[u]['edges'][0];k=f'{t}>{u}'
        weights={k:a[[i]][:,piv[k]],'in'+str(i):a[i:i+1,i:i+1]}
        y=sum(c@packets[q] for q,c in weights.items())%P
        assert np.array_equal(y,a[[i]])
        ops.append({'to':'out'+str(i),'length':1,'from':{q:c.tolist() for q,c in weights.items()}})
    return dict(N=n,prime=P,order=order,nodes=nodes,transmissions=ops,
               charged=sum(sizes.values()),central_each_direction=sizes[root1,root2])

def replay(code):
    # Use only the serialized operations and a simple matrix interpreter.
    n=code['N'];batches={f'in{i}':np.eye(n,dtype=np.int64)[[i]] for i in range(n)}
    billed=0
    for op in code['transmissions']:
        name=op['to']
        assert name not in batches
        batches[name]=sum(np.asarray(matrix)@batches[parent] for parent,matrix in op['from'].items())%code['prime']
        assert batches[name].shape==(op['length'],n)
        if '>' in name:billed+=op['length']
    assert np.array_equal(np.vstack([batches['out'+str(i)] for i in range(n)]),fourier(n))
    assert billed==code['charged']

def sweep(n):
    # Exact subset DP for one input and its matching indexed output at the
    # same leaf. Pin sample n-1 at the root. Every split considered once.
    a=fourier(n); b=(1<<(n-1))-1
    cost=[0]*(b+1);ways=[0]*(b+1);total=[0]*(b+1)
    min_by_size=[n]*(n-1);max_by_size=[0]*(n-1)
    for s in range(1,b+1):
        small=[i for i in range(n) if (s>>i)&1]
        other=[i for i in range(n) if not ((s>>i)&1)]
        w=min(len(small),len(other));r=len(rref(a[np.ix_(small,other)])[0])
        assert r>=w-(w*w//n)
        min_by_size[w-1]=min(min_by_size[w-1],r)
        max_by_size[w-1]=max(max_by_size[w-1],r)
        if len(small)==1:
            cost[s]=2*r;ways[s]=1;total[s]=1;continue
        # Choose a non-empty subset missing the lowest set bit. The
        # complementary child contains that bit. No double counting.
        stay=s&(s-1); left=stay;v=10**8;ct=0
        while left:
            right=s^left
            z=cost[left]+cost[right]
            total[s]+=total[left]*total[right]
            if z<v:v=z;ct=ways[left]*ways[right]
            elif z==v:ct+=ways[left]*ways[right]
            left=(left-1)&stay
        cost[s]=v+2*r;ways[s]=ct
    import math
    assert total[b]==math.prod(range(1,2*n-4,2))
    return dict(n=n,minimum=cost[b],trees=total[b],optimal_trees=ways[b],
                minima=min_by_size[:n//2],maxima=max_by_size[:n//2])

def independent(n):
    A=fourier(n)
    count=0
    for s in range(1,n//2+1):
        for B in combinations(range(n),s):
            for C in combinations(range(n),n-s):
                assert len(rref(A[np.ix_(C,B)])[0])>=s-s*s//n
                count+=1
    return count

def main():
    info=[]
    for n in (4,8,16):
        naive,smart=[build(n,b) for b in (False,True)]
        for c in [naive,smart]:replay(json.loads(json.dumps(c)))
        d=sweep(n)
        assert d['minimum']==smart['charged'] and naive['charged']==(2*(n.bit_length()-1)-1)*n
        d.update(contiguous=naive['charged'],central=[naive['central_each_direction'],smart['central_each_direction']])
        if n<=8:d['general_cuts_tested']=independent(n)
        info.append(d);print(d,flush=True)
    (D/'fourier16.json').write_text(json.dumps(smart,indent=1)+'\n',encoding='utf8')
    (D/'fourier_trees.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
    print('All 16 basis columns reconstructed exactly from the serialized protocol.')
if __name__=='__main__':main()
