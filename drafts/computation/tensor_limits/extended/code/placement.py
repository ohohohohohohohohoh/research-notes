"""Layout experiment. Input is only the top-8 expert IDs in routes.npz.
128 experts, equal slots per remote server, star network. Costs are dispatch/return
payload counts in a fixed protocol. No claim about physical bandwidth or time.
"""
import itertools, sys, time
import numpy as np
import networkx as nx
from numba import njit
from scipy.optimize import linprog, milp, Bounds, LinearConstraint
from scipy import sparse
from read_models import DATA,json_save
D,K,E=2816,8,128

def stats(y,layout):
    group=layout[y]
    count=1+np.count_nonzero(np.diff(np.sort(group,axis=1),axis=1),axis=1)
    loads=np.bincount(group.ravel(),minlength=max(layout)+1)
    per_dest=np.bincount(np.unique(np.arange(len(y))[:,None]*(max(layout)+1)+group)%(max(layout)+1),minlength=max(layout)+1)
    return dict(packets=int(count.sum()),g=float(count.mean()),peak_over_mean=float(loads.max()/loads.mean()),
        peak_destinations_over_mean=float(per_dest.max()/per_dest.mean()),load=loads.tolist(),
        hist=np.bincount(count,minlength=K+1).tolist(),kib=float(count.mean()*D*2*2/1024))

def matching(y):
    """Capacity two. Savings equal maximum-weight perfect matching exactly."""
    a=np.zeros((len(y),E),dtype=np.int64)
    a[np.arange(len(y))[:,None],y]=1
    co=a.T@a
    u,v=np.triu_indices(E,1)
    g=nx.Graph()
    g.add_weighted_edges_from([(int(i),int(j),int(co[i,j])) for i,j in zip(u,v)])
    pairs=nx.algorithms.matching.max_weight_matching(g,maxcardinality=True)
    assert len(pairs)==64
    groups=np.zeros(E,dtype=np.int64)
    for k,(i,j) in enumerate(sorted(tuple(sorted(p)) for p in pairs)):groups[i]=groups[j]=k
    gain=int(sum(co[i,j] for i,j in pairs))
    assert stats(y,groups)['packets']==len(y)*K-gain
    # Independent 0-1 MILP check with one equality per vertex.
    ind=sparse.coo_matrix((np.ones(2*len(u)),(np.r_[u,v],np.tile(np.arange(len(u)),2))),shape=(E,len(u))).tocsc()
    sol=milp(-co[u,v].astype(float),integrality=np.ones(len(u)),bounds=Bounds(0,1),
      constraints=LinearConstraint(ind,1,1),options={'mip_rel_gap':0.0})
    assert sol.success and abs(sol.fun+gain)<1e-6
    return groups,gain

@njit
def improve(y,weight,load,layout,cap,groups):
    """Exact change in group count under a swap, with optional load cap."""
    current=np.zeros(groups,dtype=np.int64)
    for i in range(E):current[layout[i]]+=load[i]
    assert np.max(current)<=cap
    start=-1
    for it in range(150):
        add=np.zeros((E,groups),dtype=np.int64)
        remove=np.zeros(E,dtype=np.int64)
        both=np.zeros((E,E),dtype=np.int64)
        cost=0
        freq=np.empty(groups,dtype=np.int64)
        for t in range(len(y)):
            freq[:]=0
            for i in y[t]:
                h=layout[i]
                if freq[h]==0:cost+=weight[t]
                freq[h]+=1
            for i in y[t]:
                h=layout[i]
                if freq[h]==1:
                    remove[i]+=weight[t]
                    for j in y[t]:both[i,j]+=weight[t]
                for b in range(groups):
                    if freq[b]==0:add[i,b]+=weight[t]
        if it and start!=cost:raise ValueError('swap prediction failed')
        best=0
        bi=-1;bj=-1
        for i in range(E):
            g=layout[i]
            for j in range(i+1,E):
                h=layout[j]
                if h==g:continue
                if current[g]+load[j]-load[i]>cap or current[h]+load[i]-load[j]>cap:continue
                delta=add[i,h]+add[j,g]-remove[i]-remove[j]+both[i,j]+both[j,i]
                if delta<best:
                    best=delta;bi=i;bj=j
        if bi<0:return cost,layout,it
        g=layout[bi];h=layout[bj]
        current[g]+=load[bj]-load[bi]
        current[h]+=load[bi]-load[bj]
        layout[bi]=h;layout[bj]=g
        start=cost+best
    raise ValueError('swap stop not reached')

def fit_layout(y,capacity=16,peak=None,restarts=24,seed=17):
    groups=E//capacity
    rng=np.random.default_rng(seed)
    uniq,weight=np.unique(np.sort(y,axis=1),axis=0,return_counts=True)
    uniq=uniq.astype('i8');weight=weight.astype('i8')
    load=np.bincount(y.ravel(),minlength=E).astype('i8')
    cap=int(K*len(y)*(peak/groups if peak is not None else 1))
    baseline=np.arange(E)//capacity
    best=K*len(y)+1
    for trial in range(restarts):
        if peak is None:
            a=baseline.copy() if trial==0 else rng.permutation(baseline)
        else:
            # Longest first, then scramble by feasible swaps.
            a=np.zeros(E,dtype=np.int64)
            fill=np.zeros(groups,dtype=int)
            work=np.zeros(groups,dtype=int)
            for i in np.argsort(-load,kind='stable'):
                b=np.argmin(work+(fill>=capacity)*1000000)
                a[i]=b;fill[b]+=1;work[b]+=load[i]
            assert work.max()<=cap
            if trial:
                for i,j in rng.integers(0,E,size=(8*E,2)):
                    h,b=a[i],a[j]
                    if h==b:continue
                    diff=load[j]-load[i]
                    if max(work[h]+diff,work[b]-diff)<=cap:
                        work[h]+=diff;work[b]-=diff
                        a[i],a[j]=b,h
        value,ans,it=improve(uniq,weight,load,a,cap,groups)
        assert value==stats(y,ans)['packets'] and np.all(np.bincount(ans)==capacity)
        if value<best:
            best=value;found=ans.copy()
    return found

def traffic_bound(y,capacity=16):
    """A dual bound on minimum packet count, certificate evaluated as integers.
    x_ij=1 if colocated. Vertex degrees c-1. For every integer a from 1..k,
    1[z>0] >= 2z/(a+1)-z(z-1)/(a(a+1)) at nonnegative integer z.
    Every feasible layout bounds the cost of a token by a linear function of x.
    Solve a relaxation for promising multipliers, then round multipliers and use
    an independently valid inequality with all exact integer arithmetic.
    """
    uniq,count=np.unique(np.sort(y,axis=1),axis=0,return_counts=True)
    h=len(uniq)
    u,v=np.triu_indices(E,1);m=len(u)
    pairs=np.zeros((E,E),int);pairs[u,v]=np.arange(m)
    i,j=np.triu_indices(K,1)
    ii=pairs[uniq[:,i],uniq[:,j]]
    co=sparse.coo_matrix((np.ones(ii.size),(np.repeat(np.arange(h),len(i)),ii.ravel())),shape=(h,m)).tocsr()
    vertex=sparse.coo_matrix((np.ones(m*2),(np.r_[u,v],np.tile(np.arange(m),2))),shape=(E,m))
    # Variables x_{ij} in [0,1], packet counts per unique token z free.
    a=np.arange(1,K+1)
    ub=sparse.vstack([sparse.hstack((-2.0/(b*(b+1))*co,-sparse.eye(h))) for b in a]).tocsc()
    rhs=np.repeat(-2*K/(a+1),h)
    eq=sparse.hstack((vertex,sparse.coo_matrix((E,h)))).tocsc()
    lp=linprog(np.r_[np.zeros(m),count],A_ub=ub,b_ub=rhs,A_eq=eq,b_eq=np.full(E,capacity-1),
        bounds=[(0,1)]*m+[(None,None)]*h,method='highs',options={'time_limit':90})
    if not lp.success:
        print('LP did not finish. Using explicit supporting lines.',lp.message,flush=True)
        alpha=np.zeros((K,h));alpha[1]=1
        lamb=np.zeros(E)
    else:
        alpha=np.maximum(0,-lp.ineqlin.marginals.reshape(K,h)/count)
        alpha/=alpha.sum(axis=0)
        lamb=-lp.eqlin.marginals
    Q=10000;fac=2520
    w=np.floor(alpha*Q).astype('i8')
    w[np.argmax(alpha,axis=0),np.arange(h)]+=Q-w.sum(axis=0)
    assert np.all(w>=0) and np.all(w.sum(axis=0)==Q)
    w*=count
    b0=int(((2*K*fac//(a+1))[:,None]*w).sum())
    wt=((2*fac//(a*(a+1)))[:,None]*w).sum(axis=0)
    cost=np.zeros(m,dtype='i8')
    np.add.at(cost,ii.ravel(),np.repeat(wt,ii.shape[1]))
    lam=np.rint(lamb*Q*fac).astype('i8')
    # For any lambdas, sum_ij cost*x <= (c-1) sum_i lam_i + sum_ij [cost-lam_i-lam_j]_+
    for _ in range(10):
        dense=np.zeros((E,E),dtype='i8')
        dense[u,v]=dense[v,u]=cost
        for i0 in range(E):
            z=dense[i0]-lam;z[i0]=-10**17
            left=np.partition(z,E-capacity)
            lam[i0]=(left[E-capacity]+left[E-capacity+1])//2 if capacity>1 else z.max()
    adj=int((capacity-1)*lam.sum()+np.maximum(0,cost-lam[u]-lam[v]).sum())
    lb=-((adj-b0)//(Q*fac))
    assert not lp.success or lb<=np.ceil(lp.fun+1e-4)
    return int(lb),dict(denom=int(Q*fac),Q=Q,fac=fac,coeff=w,lam=lam)

def evaluate():
    a=np.load(DATA/'routes.npz')
    traces={k:a[k].astype('i8') for k in ('cn_fit','cn_test','code','single')}
    y=traces['cn_fit']
    paired,gain=matching(y)
    ptest,gain_test=matching(traces['cn_test'])
    layouts={'pair_id':np.arange(E)//2,'pair_fit':paired,'pair_test_oracle':ptest,
        'id':np.arange(E)//16,'traffic_fit':fit_layout(y),'balanced_fit':fit_layout(y,peak=1.25),
        'test_oracle_candidate':fit_layout(traces['cn_test'],seed=83)}
    report={'protocol':{'experts':E,'d':D,'k':K,'bytes_per_scalar':2},
        'exact_pair_gain_fit':gain,'exact_pair_gain_test':gain_test,
        'layouts':{k:v.tolist() for k,v in layouts.items()},
        'tests':{k:{j:stats(t,l) for j,l in layouts.items()} for k,t in traces.items()}}
    for k,d in report['tests'].items():
        print(k,[(j,round(s['g'],4),round(s['peak_over_mean'],3)) for j,s in d.items()],flush=True)
    json_save('placement.json',report)
    for label in ('cn_fit','cn_test'):
        lo,dual=traffic_bound(traces[label])
        best=min(s['packets'] for k,s in report['tests'][label].items() if not k.startswith('pair'))
        assert 4096<=lo<=best
        np.savez_compressed(DATA/f'dual_{label}.npz',**dual)
        report['tests'][label]['lower_bound_packets']=lo
        print(label,'lower bound',lo,'feasible',best,'ratio',best/lo,flush=True)
        json_save('placement.json',report)
if __name__=='__main__':evaluate()
