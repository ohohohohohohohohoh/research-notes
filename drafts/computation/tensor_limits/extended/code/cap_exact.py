"""Integer-verifiable branch proof for peak-load constrained placements.
A branching record [i,g,left,right] splits on whether i is on g. No LP
answer or search time is evidence. Terminal records give integer dual weights,
an explicit absence of any available destination, or the exact completed cost.
"""
from cap_partition import *
def prep():
    y=np.load(DATA/'routes.npz')['cn_test']
    cert=json.loads((DATA/'path_cn_test_d12.json').read_text())
    ob=Complete(y,cert)
    p=json.loads((DATA/'partitions.json').read_text())
    work=ob.partitions()
    assert len(work)==p['count'] and sum(x[0]<p['target'] for x in work)==p['checked']
    return ob,p,work

def force(H,i,g):
    return H[:g]+(tuple(sorted(H[g]+(i,))),)+H[g+1:]

def save_layout(ob,groups):
    # pad inactive slots in increasing ID order
    a=np.full(128,-1,dtype=int)
    for g,s in enumerate(groups):
        for j in s:a[ob.a[j]]=g
    unset=np.flatnonzero(a<0)
    a[unset]=np.repeat(np.arange(8),16-np.bincount(a[a>=0],minlength=8))
    ev=metrics(ob.y,a)
    assert max(ev['loads'])<=5120 and min(np.bincount(a))==16
    return a,ev

def prove(budget=100000):
    ob,p,work=prep()
    up=np.array(json.loads((DATA/'capped_solutions.json').read_text())['layouts']['cn_test'])
    best=metrics(ob.y,up)['packets']
    assert best<=p['target']
    start=time.perf_counter()
    leaves=0;internal=0;proof={};skips=0;lowest=best
    def branch(H,ban):
        nonlocal best,up,leaves,internal,lowest
        k=sum(map(len,H))
        lower,x,dual=ob.relax(H,k,keep=True,forbid=ban)
        if lower<0:raise ArithmeticError('need a valid bound')
        if lower<best and x is not None:
            rounded=H
            for i,opts in x.items():
                if not opts:break
                j=max(opts,key=lambda a:a[1])[0]
                rounded=force(rounded,i,j)
            else:
                if max(map(len,rounded))<=16 and all(sum(ob.load[e] for e in s)<=5120 for s in rounded):
                    places,ev=save_layout(ob,rounded)
                    assert ev['packets']>=lower
                    if ev['packets']<best:
                        best=ev['packets'];up=places
                        print('new feasible layout',best,ev['loads'],flush=True)
        if lower>=best or internal>=budget:
            lowest=min(lowest,lower)
            leaves+=1
            return [lower,dual]
        # LP fractional variables: prefer uncertain and frequently used experts.
        priority=[(ob.load[i]*min(v,1-v),i,g,v) for i,opts in x.items() for g,v in opts if .000001<v<.999999]
        if not priority:
            # Degenerate rounding case. Split even on an integral primal variable.
            priority=[(ob.load[i],i,g,v) for i,opts in x.items() for g,v in opts]
        _,i,g,v=max(priority)
        if not priority or (i,g) in ban:raise ArithmeticError('no remaining branch')
        internal+=1
        if internal%100==0:print('branch',internal,'best',best,'seconds',round(time.perf_counter()-start,1),flush=True)
        if v>=.5:
            left=branch(force(H,i,g),ban)
            right=branch(H,ban|{(i,g)})
        else:
            right=branch(H,ban|{(i,g)})
            left=branch(force(H,i,g),ban)
        return [i,g,left,right]
    items=sorted((row[0],idx) for idx,row in enumerate(p['records']) if row[0]<p['target'])
    print('candidate partitions',len(items),'prior minimum',items[0],flush=True)
    for z,(base,j) in enumerate(items):
        if base>=best:
            skips+=1;continue
        if internal>=budget:
            lowest=min(lowest,base);continue
        H=work[j][1]
        H=H+((),)*(8-len(H))
        proof[j]=branch(H,frozenset())
        if z%5==0:print('processed',z+1,'of',len(items),'nodes',internal,'leaves',leaves,
                           'cost',best,'sec',round(time.perf_counter()-start,1),flush=True)
    lower=min(best,lowest)
    info=dict(cost=best,lower=lower,layout=up.tolist(),stats=metrics(ob.y,up),splits=internal,leaves=leaves,
              proof=proof)
    json_save('branch_proof.json',info)
    print('interval',lower,best,'nodes',internal,leaves,flush=True)

def verify():
    ob,p,work=prep()
    b=json.loads((DATA/'branch_proof.json').read_text())
    up=np.array(b['layout'])
    target=b['lower']
    assert len(up)==128 and len(np.bincount(up))==8 and np.all(np.bincount(up)==16)
    ev=metrics(ob.y,up)
    assert max(ev['loads'])<=5120 and target<=ev['packets']==b['cost']<=p['target'] and p['Q3']==Q3
    proofs={i:(a,q) for i,a,q in p['proofs']}
    counts=[0,0,0,0]
    def node(H,ban,record):
        fixed=set(itertools.chain.from_iterable(H))
        if len(record)==2:
            lb,dual=record
            assert lb>=target
            assert dual is not None or lb==10**8
            val,_,_=ob.relax(H,len(fixed),old=dual if dual is not None else 'infeasible',forbid=ban)
            assert val==lb
            counts[3]+=1
            return
        i,g,left,right=record
        assert 0<=i<ob.n and i not in fixed and 0<=g<8 and (i,g) not in ban
        assert len(H[g])<16 and ob.load[i]+sum(ob.load[e] for e in H[g])<=5120
        counts[2]+=1
        node(force(H,i,g),ban,left)
        node(H,ban|{(i,g)},right)
    for j,(a,H) in enumerate(work):
        if a>=target:counts[0]+=1;continue
        if str(j) in b['proof']:
            node(H+((),)*(8-len(H)),frozenset(),b['proof'][str(j)])
            continue
        if j not in proofs:raise ValueError('missing proof')
        want,encoded=proofs[j]
        assert encoded
        val,_,_=ob.relax(H,old=encoded)
        assert val==want and val>=target
        counts[1]+=1
    assert counts[2:]==[b['splits'],b['leaves']]
    print('replay (cut-price exclusions, LP exclusions, binary splits, leaves)',counts)
    print('integer proof checked',target,b['cost'],'peak',max(ev['loads']))
if __name__=='__main__':
    if '--verify' in sys.argv:verify()
    else:prove(int(sys.argv[1]) if len(sys.argv)>1 else 100000)
