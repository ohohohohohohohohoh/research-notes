"""Independent exact verifier for the peak-load optimum.
Only NumPy (reading the route matrix) and NetworkX (integer network flow) needed.
No SciPy, LP, optimization-guidance files, restricted candidate log or float bound.
Expert ranks here use frequency order, with expert ID breaking ties."""
from pathlib import Path
from collections import Counter,defaultdict
import itertools, json, base64, zlib, struct
import numpy as np
import networkx as nx
D=Path(__file__).resolve().parent.parent/'data'
def read(s):return json.loads((D/s).read_text(encoding='utf-8'))
def insist(x):
    if not x:raise ValueError('certificate rejected')
def verify():
    t=np.load(D/'routes.npz')['cn_test'].tolist()
    insist(len(t)==4096 and all(len(set(q))==8 and min(q)>=0 and max(q)<128 for q in t))
    final=read('branch_proof.json')
    opt=final['cost']
    placement=final['layout']
    insist(len(placement)==128 and Counter(placement)==Counter({j:16 for j in range(8)}))
    routed=[[placement[i] for i in row] for row in t]
    loads=Counter(itertools.chain.from_iterable(routed))
    insist(max(loads.values())<=5120 and sum(len(set(row)) for row in routed)==opt)
    load0=Counter(itertools.chain.from_iterable(t))
    active=sorted(load0,key=lambda a:(-load0[a],a))
    w=[load0[i] for i in active]
    n=len(active)
    rank={a:i for i,a in enumerate(active)}
    rows=Counter(frozenset(rank[i] for i in row) for row in t)
    cert=read('path_cn_test_d12.json')
    depth=12;Q=cert['Q2'];p=cert['prices']
    insist(cert['active']==active and len(p)==n and not any(p[:depth]) and Q>0)
    head=[s for k in range(1,depth+1) for s in itertools.combinations(range(depth),k)
             if sum(w[j] for j in s)<=5120]
    price={}
    def closure(must,tails,lam,mu):
        insist(lam>=0 and mu>=0)
        free=5120-sum(w[i] for i in must)
        fixed=set(must)
        base=sum(ct for s,ct in rows.items() if s&fixed)
        left=sum(p[i] for i in must)+lam*(16-len(must))+mu*free-Q*base
        if len(must)==16:return left
        profit={i:p[i]-lam-mu*w[i] for i in tails if w[i]<=free and p[i]>lam+mu*w[i]}
        if not profit:return left
        graph=nx.DiGraph()
        bound=sum(profit.values())
        graph.add_nodes_from(['src','sink'])
        for i,v in profit.items():graph.add_edge('src',i,capacity=v)
        for q,(s,ct) in enumerate(rows.items()):
            if s&fixed:continue
            a=s&profit.keys()
            if a:
                for j in a:graph.add_edge(j,n+q,capacity=bound+1)
                graph.add_edge(n+q,'sink',capacity=Q*ct)
        flow=nx.maximum_flow_value(graph,'src','sink',flow_func=nx.algorithms.flow.preflow_push)
        return left+bound-flow
    for j,s in enumerate(head+[(i,) for i in range(depth,n)]):
        tails=range(depth if j<len(head) else s[0]+1,n)
        d=closure(s,tails,cert['slots'][j],cert['load'][j])
        if j<len(head):price[s]=-d
        else:insist(d<=0)
    print('Independent integer closure verification:',len(head),n-depth,flush=True)
    # Different partition enumeration: process each expert and add it to an
    # existing feasible group, or open one new group, with canonical first index.
    def partitions(j=0,groups=()):
        if j==depth:yield groups;return
        for g,group in enumerate(groups):
            if sum(w[k] for k in group)+w[j]<=5120:
                yield from partitions(j+1,groups[:g]+(group+(j,),)+groups[g+1:])
        if len(groups)<8:yield from partitions(j+1,groups+((j,),))
    master=read('partitions.json')
    index={tuple(map(tuple,row[1])):i for i,row in enumerate(master['records'])}
    dual={i:raw for i,unused,raw in master['proofs']}
    unit=master['Q3'];insist(unit>0)
    # A row in the certificate gives a nonnegative price. Rebuild the cost
    # allocation directly. Negative offsets only arise from explicit upper bounds.
    def verify_partial(H,ban,encoded):
        assigned=set(itertools.chain.from_iterable(H))
        rest=[i for i in range(n) if i not in assigned]
        if not rest:
            exact=sum(ct*sum(bool(s.intersection(g)) for g in H) for s,ct in rows.items())
            insist(exact>=opt);return
        if encoded is None:
            insist(any(not any((i,g) not in ban and len(h)<16 and sum(w[j] for j in h)+w[i]<=5120
                for g,h in enumerate(H)) for i in rest));return
        buf=zlib.decompress(base64.b64decode(encoded,validate=True))
        values=iter(struct.unpack('<'+str(len(buf)//8)+'q',buf))
        def take():
            value=next(values);insist(value>=0);return value
        base=0;rates=defaultdict(list)
        for g,h in enumerate(H):
            free=16-len(h);limit=5120-sum(w[i] for i in h)
            allowed=[i for i in rest if (i,g) not in ban and w[i]<=limit and free]
            slots=take() if len(allowed)>free else 0
            loadprice=take() if sum(w[j] for j in allowed)>limit else 0
            base-=slots*free+loadprice*limit
            cost={i:slots+loadprice*w[i] for i in allowed}
            cliques=[]
            if free>1:
                for i in allowed:
                    clique=tuple(j for j in allowed if j<i and w[j]+w[i]>limit)+(i,)
                    if len(clique)>1:
                        if cliques and set(cliques[-1])<=set(clique):cliques.pop()
                        cliques.append(clique)
            def compatible_subset_for_charge(s):
                return free==1 or all(w[i]+w[j]>limit for i,j in itertools.combinations(s,2))
            for C in cliques:
                insist(compatible_subset_for_charge(C))
                z=take();base-=z
                for i in C:cost[i]+=z
            requests=Counter()
            allowedset=set(allowed)
            for s,number in rows.items():
                if not s.isdisjoint(h):base+=unit*number
                else:
                    subset=tuple(sorted(s&allowedset))
                    if subset:requests[subset]+=number
            for members in sorted(requests,key=lambda items:sum(1<<i for i in items)):
                budget=unit*requests[members]
                if compatible_subset_for_charge(members):
                    for i in members:cost[i]+=budget
                    continue
                chosen={(i,) for i in members}
                for i in members:
                    z=take();budget-=z;cost[i]+=z
                for C in cliques:
                    q=tuple(i for i in members if i in C)
                    if q and q not in chosen:
                        insist(compatible_subset_for_charge(q))
                        z=take();budget-=z;chosen.add(q)
                        for i in q:cost[i]+=z
                insist(budget>=0)
            for i,c in cost.items():rates[i].append(c)
        insist(next(values,None) is None)
        bound=base+sum(min(rates[i]) for i in rest)
        insist(bound>(opt-1)*unit)
    tally=Counter()
    def split(H,ban,tree):
        if len(tree)==2:
            verify_partial(H,ban,tree[1])
            tally['branch_leaves']+=1;return
        i,g,left,right=tree
        insist(0<=i<n and 0<=g<8 and (i,g) not in ban and all(i not in s for s in H))
        new=tuple(sorted(H[g]+(i,)))
        insist(len(new)<=16 and sum(w[i] for i in new)<=5120)
        tally['splits']+=1
        split(H[:g]+(new,)+H[g+1:],ban,left)
        split(H,ban|{(i,g)},right)
    for H in partitions():
        tally['all']+=1
        if sum(p)+sum(price[h] for h in H)>(opt-1)*Q:
            tally['cuts']+=1;continue
        idx=index[H];filled=H+((),)*(8-len(H))
        if str(idx) in final['proof']:
            split(filled,set(),final['proof'][str(idx)])
            tally['branches']+=1
        else:
            verify_partial(filled,set(),dual[idx])
            tally['linear']+=1
        if (tally['linear']+tally['branches'])%150==0:print(dict(tally),flush=True)
    print('Certificate accepted',opt,'loads',[loads[i] for i in range(8)],dict(tally),flush=True)
    return opt,dict(tally)
if __name__=='__main__':verify()
