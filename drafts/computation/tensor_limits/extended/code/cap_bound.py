"""Load-constrained dual. Only integer min-cuts certify a lower bound.
Each nonempty group has fixed membership in the heaviest m experts, otherwise
classify by its first active expert. Optional remaining vertices can be selected
at a Lagrange price per slot and per assignment. Other relaxations are unnecessary.
"""
from union_bound import Cover,DATA,np,linprog,sp,json_save,json,Q
import sys
from scipy.sparse.csgraph import maximum_flow,breadth_first_order
import itertools,time
class LoadCover(Cover):
    def __init__(self,y,depth,limit):
        super().__init__(y)
        self.limit=limit
        self.depth=depth
        self.branches=[]
        def add(must,choices):
            rem=limit-sum(int(self.loads[i]) for i in must)
            if rem<0 or len(must)>self.capacity:return
            tail=np.array([i for i in choices if self.loads[i]<=rem and len(must)<self.capacity],dtype=int)
            nt=self.ind[:,must].any(axis=1)
            avail=np.flatnonzero((~nt)&self.ind[:,tail].any(axis=1))
            # Precompute incidence and costs remaining after the anchor
            incidence=self.ind[avail][:,tail]
            if len(tail)>0 and len(avail):
                unique,where=np.unique(incidence,axis=0,return_inverse=True)
                wt=np.zeros(len(unique),int);np.add.at(wt,where.ravel(),self.w[avail])
                incidence=unique
            else:wt=np.array([],int)
            self.branches.append((must,tail,wt,incidence,rem))
        for size in range(1,depth+1):
            for must in itertools.combinations(range(depth),size):
                add(must,range(depth,self.n))
        for j in range(depth,self.n):add((j,),range(j+1,self.n))

    def cut(self,p,lam,mu,branch,details=False):
        # Units are 1/Q2. lam is the per-slot charge and mu is the per-unit load charge.
        must,tail,wt,inc,rem=branch
        gain=p[tail]-lam-mu*self.loads[tail]
        const=int(p[list(must)].sum()+(self.capacity-len(must))*lam+rem*mu-Q2*self.cost(must))
        if not np.any(gain>0):return const,must
        # Early certificate ignoring all further edge costs: fractional knapsack.
        if not details and const+np.maximum(0,gain).sum()<=0:return 0,must
        if not inc.size:
            use=tail[gain>0]
        else:
            # Dinic on a capped-size graph. Edge weights are rounded only for finding a
            # candidate cut in fitting; verification below uses exact 64-bit capacities.
            s=len(tail)+len(wt);t=s+1
            j,i=np.nonzero(inc)
            rows=np.r_[np.full(len(tail),s),i,len(tail)+np.arange(len(wt))]
            cols=np.r_[np.arange(len(tail)),j+len(tail),np.full(len(wt),t)]
            val=np.maximum(0,gain)
            lim=int(val.sum())+1
            if details and lim>=2**31:
                # Exact fallback with Python integers.
                import networkx as nx
                g=nx.DiGraph()
                for u,v,z in zip(rows,cols,np.r_[val,np.full(len(i),lim),wt*Q2]):
                    g.add_edge(int(u),int(v),capacity=int(z))
                flow,(part,_)=nx.minimum_cut(g,s,t)
                use=np.array([tail[h] for h in part if h<len(tail)],dtype=int)
            else:
                weights=np.r_[val,np.full(len(i),lim),wt*Q2]
                assert weights.max()<2**31
                graph=sp.csr_matrix((weights,(rows,cols)),shape=(t+1,t+1),dtype=np.int64)
                mf=maximum_flow(graph,s,t,method='dinic')
                residual=graph-mf.flow;residual.eliminate_zeros()
                assert residual.data.min(initial=0)>=0
                reach=breadth_first_order(residual,s,return_predecessors=False)
                flow=mf.flow_value
                assert t not in reach
                use=tail[reach[reach<len(tail)]]
            bound=const+lim-1-int(flow)
        full=tuple(sorted(must+tuple(use)))
        viol=int(p[list(full)].sum()+lam*(self.capacity-len(full))+
           mu*(self.limit-int(self.loads[list(full)].sum()))-Q2*self.cost(full))
        if inc.size:assert viol==bound
        return viol,full
    def solve(self,tag,rounds=120):
        n=self.n;nb=len(self.branches)
        cuts={}
        def add(k,S):
            if (k,S) in cuts:return False
            cuts[k,S]=(self.cost(S),int(self.loads[list(S)].sum()))
            return True
        for k,(must,tail,wt,inc,rem) in enumerate(self.branches):
            add(k,must)
            add(k,must+tuple(tail))
            add(k,must+tuple(tail[:16-len(must)]))
            for x in tail[:8]:add(k,must+(x,))
        best=-1;tic=time.perf_counter()
        for step in range(rounds):
            ii=[];jj=[];vv=[];rhs=[]
            for row,((k,S),(cost,load)) in enumerate(cuts.items()):
                ii.extend([row]*len(S));jj.extend(S);vv.extend([1]*len(S))
                ii.extend((row,row));jj.extend((n+k,n+nb+k));vv.extend((self.capacity-len(S),self.limit-load))
                rhs.append(cost)
            A=sp.csr_matrix((vv,(ii,jj)),shape=(len(rhs),n+2*nb))
            res=linprog(np.r_[-np.ones(n),np.zeros(2*nb)],A_ub=A,b_ub=rhs,
                bounds=[(0,x) for x in self.loads]+[(0,None)]*nb+[(0,1)]*nb,method='highs')
            assert res.success
            rnd=np.rint(res.x*Q2).astype('i8')
            p=rnd[:n];la=rnd[n:n+nb];mu=rnd[n+nb:]
            valid=p.copy();added=0
            for j,branch in enumerate(self.branches):
                diff,full=self.cut(p,la[j],mu[j],branch)
                if diff>0:
                    pivot=branch[0][0]
                    valid[pivot]=min(valid[pivot],p[pivot]-diff)
                    added+=int(add(j,full))
            lower=-((-int(valid.sum()))//Q2)
            if lower>best:
                best=lower
                data=dict(lower=best,active=self.active.tolist(),depth=self.depth,
                    Q2=Q2,limit=self.limit,prices=valid.tolist(),slot=la.tolist(),work=mu.tolist())
                json_save('cap_'+tag+'.json',data)
            if step%10==0 or not added:
                print(tag,self.depth,'iteration',step,'best',best,'trial',round(-res.fun,1),'new',added,round(time.perf_counter()-tic,1),flush=True)
            if not added:break
        return best
    def verify_cap(self,d):
        assert (d['active'],d['Q2'],d['depth'],d['limit'])==(self.active.tolist(),Q2,self.depth,self.limit)
        p=np.array(d['prices'],dtype='i8')
        for j,branch in enumerate(self.branches):
            slot=d['slot'][j];mu=d['work'][j]
            assert slot>=0 and mu>=0
            val,_=self.cut(p,slot,mu,branch,True)
            assert val<=0
        assert -((-int(p.sum()))//Q2)==d['lower']
        print('verified load-constrained lower bound',d['lower'],flush=True)

Q2=60000
if __name__=='__main__':
    tr=np.load(DATA/'routes.npz')
    for label in ('cn_test','cn_fit'):
        depth=int(sys.argv[1]) if len(sys.argv)>1 else 10
        c=LoadCover(tr[label],depth,5120)
        print(label,'classes',len(c.branches),flush=True)
        c.solve(label,140)
        c.verify_cap(json.loads((DATA/('cap_'+label+'.json')).read_text()))
