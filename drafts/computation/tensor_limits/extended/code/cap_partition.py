"""A second integer lower certificate for capped placements.
Enumerate heavy partitions, discharge the expensive ones by a cut price bound,
then use LP-generated *integer* inequalities for each remaining partition.
No floating-point solver decision enters the final lower bound. All inequalities
are recomputed on replay. Solver infeasibility alone is never used for pruning."""
import sys, time, json, itertools, zlib, base64
from cover_paths import Paths,Q2,DATA,np,sp,json_save,linprog
from check_optimum import metrics
Q3=100000
class Complete:
    def __init__(self,y,cert):
        self.y=y
        self.c=c=Paths(y,cert['depth'],cert['limit'])
        self.depth=c.depth
        self.a=c.active
        self.n=c.n
        self.load=list(map(int,c.loads))
        self.w=c.w
        self.resid=c.ind[:,self.depth:]
        self.tokens=[tuple(np.flatnonzero(row)) for row in c.ind]
        c.verify(cert)
        p=np.array(cert['prices'],dtype=np.int64)
        self.frac=int(p.sum())
        self.gcost={}
        self.options=[[] for _ in range(self.depth)]
        for j,b in enumerate(c.branches[:c.hc]):
            val,S=c.cut(p,cert['slots'][j],cert['load'][j],b,True)
            must=b[0]
            self.gcost[must]=-int(val)
            self.options[must[0]].append(must)
    def partitions(self):
        def rec(rem,cost,h):
            if not rem:
                yield -((-cost)//Q2),tuple(h)
                return
            if len(h)==8:return
            for s in self.options[min(rem)]:
                if not set(s)-rem:yield from rec(rem-set(s),cost+self.gcost[s],h+[s])
        return sorted(rec(set(range(self.depth)),self.frac,[]))
    def relax(self,H,k=None,old=None,keep=False,forbid=frozenset()):
        if k is None:k=self.depth
        # H fixes k experts (the first depth and possibly more).
        H=tuple(H)+((),)*(8-len(H))
        n=self.n; load=self.load
        fixed=list(itertools.chain.from_iterable(H))
        assert len(fixed)==k==len(set(fixed)) and set(fixed)<=set(range(n))
        remaining=sorted(set(range(n))-set(fixed))
        base=0;vals=[];xgate=[[] for _ in range(n)];ii=[];jj=[];vv=[];rhs=[];yrow=[];owner=[]
        def add(data,r,yy=-1):
            q=len(rhs)
            for j,v in data:ii.append(q);jj.append(j);vv.append(v)
            rhs.append(r);yrow.append(yy)
        for g,S in enumerate(H):
            limit=5120-sum(load[i] for i in S)
            cap=16-len(S)
            assert min(limit,cap)>=0
            ids=[i for i in remaining if load[i]<=limit and cap>0 and (i,g) not in forbid]
            var={}
            available=np.zeros(n,dtype=bool)
            available[ids]=True
            for i in ids:
                var[i]=len(vals);xgate[i].append(len(vals));vals.append(0);owner.append(g)
            if len(ids)>cap:add([(var[i],1) for i in ids],cap)
            if sum(load[i] for i in ids)>limit:add([(var[i],load[i]) for i in ids],limit)
            # For an item heavier than half the residual budget all heavier items
            # form a clique. Add all maximal cliques with at most one light item.
            cl=[]
            if ids and cap>1:
                for idx,i in enumerate(ids):
                    sub=tuple(j for j in ids[:idx] if load[j]+load[i]>limit)+(i,)
                    if len(sub)>=2:
                        if cl and set(cl[-1]).issubset(sub):cl.pop()
                        cl.append(sub)
            for sub in cl:add([(var[i],1) for i in sub],1)
            hit=self.c.ind[:,S].any(axis=1)
            base+=int(self.w[hit].sum())
            if not ids:continue
            # Compact equal token sets as integer bit masks.
            counts={}
            av=np.sum((1<<np.arange(n,dtype=np.int64))[ids],dtype=np.int64)
            if not hasattr(self,'masks'):
                self.masks=self.c.ind.astype(np.int64)@(1<<np.arange(n,dtype=np.int64))
            m,inv=np.unique(self.masks[~hit]&av,return_inverse=True)
            wt=np.bincount(inv.ravel(),weights=self.w[~hit],minlength=len(m)).astype(np.int64)
            for mask,ww in zip(m,wt):
                if not mask:continue
                mask=int(mask);tok=[]
                while mask:
                    h=mask&-mask;tok.append(h.bit_length()-1);mask-=h
                if len(tok)==1:
                    vals[var[tok[0]]]+=int(ww);continue
                if cap==1 or load[tok[-2]]+load[tok[-1]]>limit:
                    for i in tok:vals[var[i]]+=int(ww)
                    continue
                yy=len(vals);vals.append(int(ww));owner.append(-1)
                for i in tok:add([(var[i],1),(yy,-1)],0,yy)
                skip=set()
                for group in cl:
                    sub=tuple(i for i in tok if i in group)
                    if len(sub)>1 and sub not in skip:
                        add([(var[i],1) for i in sub]+[(yy,-1)],0,yy);skip.add(sub)
        if any(not xgate[i] for i in remaining):return 10**8,None,None
        if not remaining:return base,{},'direct'
        cost=np.array(vals,dtype='i8');rows=len(rhs)
        A=sp.csr_matrix((np.array(vv,dtype='i8'),(ii,jj)),shape=(rows,len(cost)))
        rhs=np.array(rhs,dtype='i8');prim=None
        if old is None:
            rid=[];col=[]
            for r,i in enumerate(remaining):
                col+=xgate[i];rid+=[r]*len(xgate[i])
            E=sp.csr_matrix((np.ones(len(col)),(rid,col)),shape=(n-k,len(cost)))
            res=linprog(cost,A_ub=A,b_ub=rhs,A_eq=E,b_eq=np.ones(n-k),method='highs')
            if not res.success:
                # Permit a dummy (unserved) item with a large objective penalty to
                # get finite multipliers even for an infeasible branch.
                t=n-k
                res=linprog(np.r_[cost,np.full(t,50000.)],A_ub=sp.hstack([A,sp.csr_matrix((rows,t))]),b_ub=rhs,
                    A_eq=sp.hstack([E,sp.eye(t)]),b_eq=np.ones(t),method='highs')
                if not res.success:return -1,None,None
            mult=np.maximum(0,np.floor(-res.ineqlin.marginals*Q3)).astype('i8')
            prim={i:[(owner[b],res.x[b]) for b in xgate[i] if res.x[b]>1.e-6] for i in remaining}
        else:
            mult=np.frombuffer(zlib.decompress(base64.b64decode(old)),dtype='<i8').copy()
        assert len(mult)==rows and mult.min(initial=0)>=0 and mult.max(initial=0)<10**10 and mult.sum()<10**13
        rc=cost*Q3+A.T@mult
        assert np.all(rc>=0)
        bound=base*Q3-int(rhs@mult)+sum(int(rc[xgate[i]].min()) for i in remaining)
        if old is None:assert bound<=Q3*(base+res.fun)+1
        saved=base64.b64encode(zlib.compress(mult.astype('<i8').tobytes(),7)).decode('ascii') if keep else None
        return -((-bound)//Q3),prim,saved
def calc(target,limit=20000):
    label='cn_test'
    y=np.load(DATA/'routes.npz')[label]
    d=json.loads((DATA/('path_'+label+'_d12.json')).read_text())
    obj=Complete(y,d);parts=obj.partitions()
    print('heavy layouts',len(parts),'below target',sum(a<target for a,H in parts),flush=True)
    start=time.perf_counter()
    out=[];qs=[]
    for m,(a,H) in enumerate(parts):
        if a>=target or m>=limit:break
        lb,pr,stored=obj.relax(H,keep=True)
        out.append((max(lb,a),H,a,lb))
        if a<target and lb>a:qs.append((m,lb,stored))
        if m%100==0 or m+1==limit:
            print(m,'sec',round(time.perf_counter()-start,1),'minimum',min(x[0] for x in out),
                 'cases below',[(r,sum(x[0]<r for x in out)) for r in (19700,19800,19900,19975)],flush=True)
    assert out
    print('worst cases',sorted(out)[:3],flush=True)
    if len(out)==sum(a<target for a,H in parts):
        json_save('partitions.json',dict(target=target,count=len(parts),Q3=Q3,checked=len(out),minimum=min(x[0] for x in out),
          records=out,proofs=qs))
if __name__=='__main__':
    calc(19975,int(sys.argv[1]) if len(sys.argv)>1 else 50000)
