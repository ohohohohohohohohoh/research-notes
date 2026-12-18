"""Independent two-split lower bound for the 8 x 16 layout. Does not use prices.
Any layout with cost < C must have a first group A containing a chosen pivot;
for the remaining active experts it must also have a group B containing a new pivot.
The cost is at least N + cut(A,rest) + cut(B,rest minus B).
If no such two splits satisfy this inequality, a matching packing certifies C.
"""
from read_models import np,DATA,json_save
import json,time
def require(flag):
    if not flag:raise ArithmeticError("proof verification failed")
def fill(groups):
    nodes=[[] for _ in range(8)]
    for g in sorted(groups,key=lambda a:-len(a)):
        b=next(i for i,h in enumerate(nodes) if len(h)+len(g)<=16)
        nodes[b]+=g
    ordered=[j for j in range(128) if all(j not in g for g in groups)]
    out=np.full(128,-1,dtype=int)
    tail=iter(ordered)
    for b,a in enumerate(nodes):
        a=a+[next(tail) for _ in range(16-len(a))]
        out[a]=b
    require(np.all(out>=0) and np.all(np.bincount(out)==16))
    return out
def metrics(trace,layout):
    requests=np.zeros((len(trace),8),int)
    np.add.at(requests,(np.arange(len(trace))[:,None],layout[trace]),1)
    payload=int(np.count_nonzero(requests))
    return {'packets':payload,'mean_nodes':payload/len(trace),'kib_per_token':payload/len(trace)*11,
       'peak_over_mean':float(requests.sum(axis=0).max()/(trace.size/8)),
       'loads':requests.sum(axis=0).tolist(),'contact_counts':(requests>0).sum(axis=0).tolist()}

def disprove_less_than(y,opt):
    cap=16
    active=np.unique(y)
    edges={int(i):sum(1<<int(j) for j in np.where((y==i).any(axis=1))[0]) for i in active}
    items=sorted(edges,key=lambda i:(-edges[i].bit_count(),i))
    top=0;inner=0;seen_first=0
    def splits(keys,limit,second):
        nonlocal top,inner
        # Independent implementation: pick exactly the members of A, in increasing
        # index order, skipping every omitted key. A can end after any member.
        n=len(keys)
        m=[edges[i] for i in keys]
        tail=[0]*(n+1)
        for j in reversed(range(n)):tail[j]=tail[j+1]|m[j]
        def more(j,used,left,not_in):
            nonlocal top,inner
            if second:inner+=1
            else:top+=1
            x=(left & (not_in | tail[j])).bit_count()
            if x<=limit:yield used,x
            if len(used)==cap:return
            for l in range(j,n):
                if (left&not_in).bit_count()>limit:break
                new=left|m[l]
                if (new&not_in).bit_count()<=limit:
                    yield from more(l+1,used+(keys[l],),new,not_in)
                not_in |= m[l]
        return more(1,(keys[0],),m[0],0)
    for a,cut in splits(items,opt-1-len(y),False):
        seen_first+=1
        rest=[i for i in items if i not in a]
        require(len(rest)>0)
        # Pick high-connectivity vertex, with no reliance on the partition solver's order.
        many=one=0
        for j in rest:
            many|=one&edges[j]
            one|=edges[j]
        rest.sort(key=lambda i:(-(edges[i]&many).bit_count(),-i))
        result=next(splits(rest,opt-1-len(y)-cut,True),None)
        require(result is None)
    return {'first_candidates':seen_first,'outer_nodes':top,'inner_nodes':inner,'two_splits_below':0}
def run():
    tr=np.load(DATA/'routes.npz')
    out={'layouts':{},'evidence':{},'performance':{}}
    places={'id':np.arange(128)//16}
    for name in ['cn_test','cn_fit']:
        sol=json.loads((DATA/('exact_'+name+'.json')).read_text())
        layout=fill(sol['groups'])
        c=metrics(tr[name],layout)['packets']
        require(c==sol['min_cost_unlimited'])
        ev=disprove_less_than(tr[name],c)
        print(name,c,ev,flush=True)
        places[name+'_optimal']=layout
        out['evidence'][name]=dict(cost=c,**ev)
    for tag,assign in places.items():
        out['layouts'][tag]=assign.tolist()
        out['performance'][tag]={k:metrics(tr[k],assign) for k in ['cn_fit','cn_test','code','single']}
        print(tag,out['performance'][tag]['cn_test'],flush=True)
    json_save('confirmed_placement.json',out)
if __name__=='__main__':run()
