"""Strengthen the capped-load certificate by partitioning the heaviest experts.
Allow every feasible heavy subset a separate base charge. Bellman inequalities
enforce exact partition of these experts into <=8 sets. A single integer min-cut
per branch verifies the charge for ALL optional light subsets in the branch.
Certificates can be verified without the LP search. Requires scipy>=1.11.
"""
from cap_bound import LoadCover,Q2,DATA,np,sp,json,json_save,linprog
import sys,functools,time
class Paths(LoadCover):
    def __init__(self,y,depth,limit):
        super().__init__(y,depth,limit)
        self.hc=len(self.branches)-(self.n-depth)
        self.masks=[sum(1<<i for i in br[0]) for br in self.branches[:self.hc]]
        self.nextp=[[j for j,u in enumerate(self.masks) if u&-u==1<<i] for i in range(depth)]
        self.rels=[]
        self.state={}
        self.used=set()
        def value(x,k):
            if x==0:return -1
            if k==0:return -2
            if (x,k) in self.state:return self.state[(x,k)]
            i=(x&-x).bit_length()-1
            outgoing=[]
            for j in self.nextp[i]:
                u=self.masks[j]
                if x&u==u:
                    z=value(x^u,k-1)
                    if z!=-2:outgoing.append((j,z))
            if not outgoing:return -2
            a=len(self.state)
            self.state[x,k]=a
            for j,z in outgoing:
                self.rels.append((a,j,z));self.used.add(j)
            return a
        self.root=value((1<<depth)-1,8)
        assert self.root>=0
    def check_value(self,weights):
        @functools.lru_cache(None)
        def dp(x,k):
            if not x:return 0
            if not k:return 10**18
            return min(int(weights[j])+dp(x^self.masks[j],k-1)
              for j in self.nextp[(x&-x).bit_length()-1] if x&self.masks[j]==self.masks[j])
        return dp((1<<self.depth)-1,8)
    def verify(self,cert):
        assert (cert['active'],cert['Q2'],cert['depth'],cert['limit'])==(self.active.tolist(),Q2,self.depth,self.limit)
        p=np.array(cert['prices'],dtype='i8')
        assert np.all(p[:self.depth]==0)
        for j,branch in enumerate(self.branches):
            lam,mu=cert['slots'][j],cert['load'][j]
            assert lam>=0 and mu>=0
            diff,S=self.cut(p,lam,mu,branch,True)
            assert diff+(cert['base'][j] if j<self.hc else 0)<=0
        units=int(p.sum())+self.check_value(cert['base'])
        assert -((-units)//Q2)==cert['lower']
        print('verified partition bound',cert['lower'],flush=True)
    def fit(self,name,iters=115):
        bc=self.hc
        n=self.n;nb=len(self.branches);ns=len(self.state);size=n+2*nb+bc+ns
        print('classes',nb,'head',bc,'DP vars',ns,'transitions',len(self.rels),flush=True)
        lifted=n+2*nb;pot=lifted+bc
        weights=np.zeros(size);weights[:n]=-1;weights[pot+self.root]=-1
        bounds=[(0,int(t) if j>=self.depth else 0) for j,t in enumerate(self.loads)]+[(0,None)]*nb+[(0,1)]*nb+[(-32768,4096)]*bc+[(None,None)]*ns
        ii=[];jj=[];vv=[];rhs=[]
        def row(pairs,r):
            for j,w in pairs:ii.append(len(rhs));jj.append(j);vv.append(w)
            rhs.append(r)
        for a,j,z in self.rels:
            terms=[(pot+a,1),(lifted+j,-1)]
            if z!=-1:terms.append((pot+z,-1))
            row(terms,0)
        added=set()
        def append(j,S):
            S=tuple(sorted(S))
            if (j,S) in added:return False
            added.add((j,S))
            terms=[(i,1) for i in S if i>=self.depth]
            terms.extend([(n+j,16-len(S)),(n+nb+j,self.limit-int(self.loads[list(S)].sum()))])
            if j<bc:terms.append((lifted+j,1))
            row(terms,self.cost(S))
            return True
        for j,(must,tail,wt,inc,rem) in enumerate(self.branches):
            append(j,must)
            append(j,must+tuple(tail))
            append(j,must+tuple(tail[:16-len(must)]))
            for x in tail[:6]:append(j,must+(x,))
        best=0;tic=time.perf_counter()
        for step in range(iters):
            A=sp.csr_matrix((vv,(ii,jj)),shape=(len(rhs),size))
            lp=linprog(weights,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
            assert lp.success,lp.message
            rnd=np.rint(lp.x*Q2).astype('i8')
            p=rnd[:n];la=rnd[n:n+nb];mu=rnd[n+nb:lifted];base=rnd[lifted:pot]
            trial=p.copy()
            added_count=0
            for j,branch in enumerate(self.branches):
                if j<bc and j not in self.used:
                    base[j]=-32768*Q2
                    la[j]=mu[j]=0
                    continue
                diff,S=self.cut(p,la[j],mu[j],branch,details=j<bc)
                g=int(diff)+int(base[j] if j<bc else 0)
                if g>0:
                    added_count+=int(append(j,S))
                    if j<bc:base[j]-=g
                    else:
                        f=branch[0][0]
                        trial[f]=min(trial[f],p[f]-g)
            units=int(trial.sum())+self.check_value(base)
            lower=-((-units)//Q2)
            if lower>best:
                best=lower
                data=dict(lower=best,active=self.active.tolist(),depth=self.depth,
                  Q2=Q2,limit=self.limit,prices=trial.tolist(),base=base.tolist(),slots=la.tolist(),load=mu.tolist())
                json_save('path_'+name+'_d'+str(self.depth)+'.json',data)
            if step%5==0 or not added_count:
                print(name,step,'best',best,'trial',round(-lp.fun,2),'added',added_count,'sec',round(time.perf_counter()-tic,1),flush=True)
            if not added_count:break
        self.verify(data)
if __name__=='__main__':
    trace=np.load(DATA/'routes.npz')
    depth=int(sys.argv[1]) if len(sys.argv)>1 else 12
    name=sys.argv[2] if len(sys.argv)>2 else 'cn_test'
    p=Paths(trace[name],depth,5120)
    p.fit(name)
