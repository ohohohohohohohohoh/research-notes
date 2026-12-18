"""Stronger cardinality-constrained union lower bound with verifiable integer cuts.
Given membership lists T_i, a server S has cost |union(T_i)|. Use expert prices p.
Classify each nonempty S by its earliest expert r. At that anchor, price the
remaining c-1 slots at a multiplier lambda. The maximum pricing violation is one
weighted maximum-closure problem (a directed min cut) with integer capacities.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_flow,breadth_first_order
from scipy.optimize import linprog
from read_models import DATA,json_save
import json,time

Q=10000
class Cover:
    def __init__(self,y,capacity=16):
        self.capacity=capacity
        users=np.bincount(y.ravel(),minlength=128)
        self.active=np.argsort(-users,kind='stable')[:np.count_nonzero(users)]
        lookup=np.zeros(128,int)
        lookup[self.active]=np.arange(len(self.active))
        self.n=len(self.active)
        self.y,self.w=np.unique(np.sort(lookup[y],axis=1),axis=0,return_counts=True)
        self.ind=np.zeros((len(self.w),self.n),bool)
        self.ind[np.arange(len(self.w))[:,None],self.y]=1
        self.loads=self.w@self.ind
        self.costs={}
    def cost(self,group):
        if group not in self.costs:
            mask=self.ind[:,group].any(axis=1)
            self.costs[group]=int(self.w[mask].sum())
        return self.costs[group]
    def violation(self,price,lamb,must,tail,details=False):
        """Exact integer violation over any subset of tail, even those over capacity.
        A witness is the source side of a residual cut. The large edge never binds.
        """
        cap=self.capacity-len(must)
        gain=price[tail]-int(lamb)
        use=np.array(tail)[gain>0]; gain=gain[gain>0]
        const=int(price[list(must)].sum()+cap*int(lamb)-Q*self.cost(must))
        if gain.size==0:return const,must
        if not details and const+gain.sum()<=0:return 0,must
        avail=np.flatnonzero(~self.ind[:,must].any(axis=1)&self.ind[:,use].any(axis=1))
        j,i=np.nonzero(self.ind[avail][:,use])
        s=len(use)+len(avail);t=s+1
        # Q=10000 and <=32768 total incident token assignments.
        large=int(gain.sum())+1
        assert large<2**31 and self.w.max()*Q<2**31
        rows=np.r_[np.full(len(use),s),i,len(use)+np.arange(len(avail))]
        cols=np.r_[np.arange(len(use)),j+len(use),np.full(len(avail),t)]
        weights=np.r_[gain,np.full(len(i),large),self.w[avail]*Q]
        graph=sp.csr_matrix((weights,(rows,cols)),shape=(t+1,t+1),dtype=np.int64)
        mf=maximum_flow(graph,s,t,method='dinic')
        residual=graph-mf.flow
        residual.eliminate_zeros()
        assert residual.data.min(initial=0)>=0
        reach=breadth_first_order(residual,s,return_predecessors=False)
        full=tuple(sorted(must+tuple(use[reach[reach<len(use)]])))
        val=const+int(gain.sum())-int(mf.flow_value)
        assert t not in reach
        assert val==int(price[list(full)].sum()+lamb*(self.capacity-len(full))-Q*self.cost(full))
        return val,full
    def fit(self,depth=0,rounds=200,tag='cn_test'):
        n=self.n;branches=[]
        # Split each anchor into cases on membership of the next 'depth' experts.
        for r in range(n):
            count=min(depth,n-r-1)
            for code in range(1<<count):
                fixed=(r,)+tuple(r+1+j for j in range(count) if (code>>j)&1)
                branches.append((fixed,list(range(r+1+count,n))))
        b=len(branches)
        constraints={}
        def add(j,group):
            if (j,group) in constraints:return False
            constraints[j,group]=self.cost(group)
            return True
        for j,(must,tail) in enumerate(branches):
            add(j,must)
            add(j,must+tuple(tail[:self.capacity-len(must)]))
            add(j,must+tuple(tail))
        best=-1
        for step in range(rounds):
            ii=[];jj=[];vv=[]
            for row,(j,group) in enumerate(constraints):
                ii.extend([row]*len(group));jj.extend(group);vv.extend([1]*len(group))
                if len(group)!=self.capacity:
                    ii.append(row);jj.append(n+j);vv.append(self.capacity-len(group))
            A=sp.csr_matrix((vv,(ii,jj)),shape=(len(constraints),n+b))
            result=linprog(np.r_[-np.ones(n),np.zeros(b)],A_ub=A,b_ub=list(constraints.values()),
                  bounds=[(0,x) for x in self.loads]+[(0,None)]*b,method='highs')
            assert result.success
            rnd=np.rint(result.x*Q).astype('i8')
            p,rates=rnd[:n],rnd[n:]
            valid=p.copy()
            added=0
            for j,(must,tail) in enumerate(branches):
                val,group=self.violation(p,rates[j],must,tail)
                if val>0:
                    valid[must[0]]=min(valid[must[0]],p[must[0]]-val)
                    added+=int(add(j,group))
            lb=-((-int(valid.sum()))//Q)
            if lb>best:
                best=lb
                print(tag,'depth',depth,'step',step,'lower',best,'candidate',round(-result.fun,2),'new',added,flush=True)
                cert=dict(min_packets=lb,active=self.active.tolist(),Q=Q,capacity=self.capacity,
                          depth=depth,prices=valid.tolist(),multipliers=rates.tolist())
                json_save('cover_'+tag+'_d'+str(depth)+'.json',cert)
            if not added:break
        print(tag,'dual done',best,step,flush=True)
        return best

    def verify(self,cert):
        assert cert['active']==self.active.tolist() and cert['Q']==Q and cert['capacity']==self.capacity
        p=np.array(cert['prices'],dtype='i8')
        rates=iter(cert['multipliers'])
        for r in range(self.n):
            count=min(cert['depth'],self.n-r-1)
            for code in range(1<<count):
                fixed=(r,)+tuple(r+1+j for j in range(count) if (code>>j)&1)
                rate=next(rates);assert rate>=0
                tail=list(range(r+1+count,self.n))
                val,_=self.violation(p,rate,fixed,tail,details=True)
                assert val<=0,(r,val)
        assert -((-int(p.sum()))//Q)==cert['min_packets']
        print('checked integer bound',cert['min_packets'],flush=True)

if __name__=='__main__':
    import sys
    data=np.load(DATA/'routes.npz')
    for tag in ('cn_test','cn_fit'):
        c=Cover(data[tag])
        depth=int(sys.argv[1]) if len(sys.argv)>1 else 0
        c.fit(depth=depth,tag=tag)
        c.verify(json.loads((DATA/('cover_'+tag+'_d'+str(depth)+'.json')).read_text()))
