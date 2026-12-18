"""Exact small-workload hypergraph partition proof. Clusters of inactive experts
can fill empty slots. The recurrence permits any number of nonempty servers, which
is a relaxation; a packing into <=8 servers proves exactness if costs coincide.
"""
from read_models import DATA,np,json_save
from functools import lru_cache
import json,sys,time

class Partition:
    def __init__(self,top,c=16):
        self.c=c
        self.experts=np.flatnonzero(np.bincount(top.ravel(),minlength=128))
        self.load={}
        for i in self.experts:
            self.load[int(i)]=int.from_bytes(np.packbits((top==i).any(axis=1)).tobytes(),'big')
        self.active=tuple(sorted(self.load,key=lambda i:-self.load[i].bit_count()))
        self.n=len(top)
        self.nodes=[0]*len(self.active)
        self.subs=[0]*len(self.active)
        self.pruned=[0]*len(self.active)
        self.allset=(1<<len(top))-1
        self.edges=top
        self.opt=None
        self.inc=None
        self.start=time.perf_counter()
    def union(self,R):
        u=0
        for i in R:u|=self.load[i]
        return u
    def groups(self,R,limit,lev=0):
        """Enumerate every S with pivot, size<=c, and <= limit crossing hyperedges.
        At every binary decision, L and B are the forced inside and outside parts.
        Crossings between them are irrevocable. Intersections with still undecided
        incident columns give an additional necessary test for the remaining slots.
        """
        c=self.c;dem=self.load
        # For the first split the highest absolute count is a strong pivot.
        # Later ignore tokens with a single remaining expert in their route.
        seen=0;common=0
        for i in R:
            common|=seen&dem[i];seen|=dem[i]
        ids=sorted(R,key=lambda i:-(common&dem[i]).bit_count())
        n=len(ids)
        cols=[dem[i]&common for i in ids]
        suffix=[0]*(n+1)
        for j in range(n-1,-1,-1):suffix[j]=suffix[j+1]|cols[j]
        take=[ids[0]];leave=[]
        def rec(j,left,right):
            self.nodes[lev]+=1
            if (left&right).bit_count()>limit:return
            if j==n or len(take)==c:
                cut=(left & (right|suffix[j])).bit_count()
                if cut<=limit:
                    self.subs[lev]+=1
                    yield tuple(take),tuple(leave+ids[j:]),cut
                return
            if len(take)+(n-j)<=c and not leave:
                # All would fit here, so no cheaper partition can be obtained.
                yield tuple(take+ids[j:]),(),0
                return
            x=cols[j]
            take.append(ids[j]);yield from rec(j+1,left|x,right);take.pop()
            leave.append(ids[j]);yield from rec(j+1,left,right|x);leave.pop()
        yield from rec(1,cols[0],0)
    def audit_start(self,budget):
        t=time.perf_counter();n=0;hist={}
        for a,b,c in self.groups(self.active,budget):
            n+=1;hist[c]=hist.get(c,0)+1
            if n%500000==0:print(n,c,round(time.perf_counter()-t,2),flush=True)
        print('root splits',self.nodes[0],n,sorted(hist.items())[:6],round(time.perf_counter()-t,2),flush=True)
    def search(self,budget,tag):
        # solve whether any tree partition can save at least one more packet
        start=time.perf_counter()
        hist=[]
        # Disconnected components can be solved independently when the number
        # of nonempty groups is initially unrestricted: splitting them is free.
        adj={i:sum(1<<j for j in self.active if self.load[i]&self.load[j]) for i in self.active}
        def components(R):
            rem=sum(1<<i for i in R)
            res=[]
            while rem:
                new=rem&-rem;comp=[]
                while new:
                    flag=new&-new;new^=flag;rem^=flag
                    v=flag.bit_length()-1;comp.append(v);new|=adj[v]&rem
                res.append(tuple(comp))
            return sorted(res,key=len,reverse=True)
        def sub(R,allow,lev):
            if not R:return 0,[]
            if allow<0:return None,[]
            if len(R)<=self.c:return 0,[tuple(R)]
            cc=components(R)
            if len(cc)>1:
                paid=0;out=[]
                for comp in cc:
                    val,part=sub(comp,allow-paid,lev)
                    if val is None:return None,[]
                    paid+=val;out+=part
                return paid,out
            local=None;gs=[]
            for a,b,c in self.groups(R,allow,lev):
                if c>allow:continue
                extra,tail=sub(b,allow-c,lev+1)
                if extra is not None:
                    local=c+extra;gs=[a]+tail
                    if lev==0:
                        print('feasible',local+self.n,'active group sizes',list(map(len,gs)),round(time.perf_counter()-start,2),flush=True)
                        hist.append(local+self.n)
                    if local==0:break
                    allow=local-1
            return local,gs
        cost,gs=sub(self.active,budget-self.n,0)
        print('finished',cost,'nodes',self.nodes[:6],'subsets',self.subs[:6],flush=True)
        if cost is not None:
            assert sum(self.union(g).bit_count() for g in gs)==self.n+cost
            assert sorted(sum((list(g) for g in gs),[]))==sorted(self.active)
            assert max(map(len,gs))<=self.c
        result={'limit':budget,'active':list(self.active),'groups':gs,'min_cost_unlimited':self.n+cost if cost is not None else None,
                'nodes':self.nodes,'tested_subsets':self.subs,'incumbents':hist}
        json_save('exact_'+tag+'.json',result)
        return result
if __name__=='__main__':
    y=np.load(DATA/'routes.npz')
    for tag,cap in [('cn_test',6762),('cn_fit',6736)]:
        opt=Partition(y[tag])
        if '--count' in sys.argv:opt.audit_start(cap-4096)
        else:opt.search(cap,tag)
