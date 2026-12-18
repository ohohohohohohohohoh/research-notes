"""Find feasible 8 x 16 placements with a per-destination cap. No optimality claim.
Each move is a swap between slots. Costs use exact bitsets on the fixed sample.
The two seeds use their own trace only. Measurements on other distributions are
evaluations, never constraints or selection criteria in the search."""
import numpy as np
from numba import njit
from read_models import DATA,json_save
from check_optimum import metrics
import time,json
def initial(y):
    e=np.bincount(y.ravel(),minlength=128)
    w=np.zeros((128,64),dtype=np.uint64)
    for i in np.unique(y):
        w[i]=np.packbits((y==i).any(axis=1),bitorder="little").view("uint64")
    fill=np.zeros(8,int)
    slots=np.zeros(128,dtype=np.int64)
    work=np.zeros(8,dtype=np.int64)
    for i in np.argsort(-e,kind='stable'):
        j=int(np.argmin(work+(fill==16)*10**6))
        work[j]+=e[i];slots[16*j+fill[j]]=i;fill[j]+=1
    assert max(work)<=5120
    return w,e.astype("int64"),slots,work
@njit(inline='always')
def pop64(x):
    x=x-((x>>np.uint64(1))&np.uint64(0x5555555555555555))
    x=(x&np.uint64(0x3333333333333333))+((x>>np.uint64(2))&np.uint64(0x3333333333333333))
    x=(x+(x>>np.uint64(4)))&np.uint64(0x0F0F0F0F0F0F0F0F)
    return int((x*np.uint64(0x0101010101010101))>>np.uint64(56))
@njit
def group(w,load,slots,h,id1,id2):
    b=np.zeros(64,dtype=np.uint64)
    for j in range(h*16,h*16+16):
        i=slots[j] if j!=id1 else id2
        if load[i]:
            for k in range(64):b[k]|=w[i,k]
    ans=0
    for k in range(64):ans+=np.int64(pop64(b[k]))
    return ans
@njit
def run(w,e,start,init,seed,restarts,cycles):
    np.random.seed(seed)
    best=100000
    sol=start.copy()
    for it in range(restarts):
        slots=start.copy()
        work=init.copy()
        costs=np.array([group(w,e,slots,i,-1,-1) for i in range(8)],dtype=np.int64)
        value=costs.sum()
        for step in range(cycles):
            p=np.random.randint(128);r=np.random.randint(128)
            a=p//16;b=r//16
            if a==b:continue
            i=slots[p];j=slots[r]
            if e[i]==0 and e[j]==0:continue
            diff=e[j]-e[i]
            if work[a]+diff>5120 or work[b]-diff>5120:continue
            ca=group(w,e,slots,a,p,j)
            cb=group(w,e,slots,b,r,i)
            delta=ca+cb-costs[a]-costs[b]
            if delta>0:
                temp=(180+(it%6)*55)*np.exp(-7.5*step/cycles)
                if np.random.random()>=np.exp(-delta/temp):continue
            costs[a]=ca;costs[b]=cb
            value+=delta
            slots[p],slots[r]=j,i
            work[a]+=diff;work[b]-=diff
            if value<best:
                best=value
                sol[:]=slots
    ans=np.empty(128,dtype=np.int64)
    for j,i in enumerate(sol):ans[i]=j//16
    return best,ans
if __name__=='__main__':
    y=np.load(DATA/'routes.npz')
    layouts={}
    results={}
    for t,seed in [('cn_fit',99889),('cn_test',7223)]:
        tic=time.perf_counter()
        w,e,start,init=initial(y[t])
        val,sol=run(w,e,start,init,seed,100,450000)
        ev=metrics(y[t],sol)
        print(t,'val',val,ev,'seconds',time.perf_counter()-tic,flush=True)
        assert np.array_equal(np.bincount(sol),np.full(8,16)) and ev['packets']==val and max(ev['loads'])<=5120
        layouts[t]=sol.tolist()
        results[t]={k:metrics(y[k],sol) for k in ('cn_fit','cn_test','code','single')}
        json_save('capped_solutions.json',dict(layouts=layouts,stats=results))
