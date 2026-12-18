"""A check of the five-feature recurrence, the rounding construction, and the
4096-vector code. Fixed inputs for reproducibility. These numerical checks are
illustrative; verification of the uniform margins is in the Wolfram scripts."""
import os
os.environ['MKL_NUM_THREADS']='3'
os.environ['OPENBLAS_NUM_THREADS']='3'
from read_models import np, json_save
rng=np.random.default_rng(30120071)
def stream(mode):
    nodes=np.array([-.96,-.6,0.,.6,.96])
    G=np.exp(np.outer(nodes,nodes))
    steps=4096
    if mode=='random':
        q,k=rng.uniform(-1,1,(2,steps))
        v=rng.uniform(-1,1,(steps,128))
    elif mode=='corners':
        q=np.full(steps,1.)
        k=np.where(np.arange(steps)%8==0,1.,-1.)
        v=np.repeat(k[:,None],128,axis=1)
    else:
        q=np.full(steps,0.829)
        k=np.where(np.arange(steps)%5==0,0.829,-0.829)
        v=np.repeat((k[:,None]>0)*2.-1.,128,axis=1)
    simple=np.zeros((5,128));z=np.zeros(4);ymax=0
    use=[0,1,3,4]
    for i in range(steps):
        key=np.exp(k[i]*nodes)
        simple+=np.outer(key,v[i])
        z+=key[use]
        if (i+1)%64:continue
        full=np.empty(5);full[2]=i+1;full[use]=z
        a=np.linalg.solve(G,np.exp(q[i]*nodes))
        y=(a@simple)/(a@full)
        w=np.exp(q[i]*k[:i+1])
        target=(w@v[:i+1])/w.sum()
        ymax=max(ymax,np.max(abs(y-target)))
    assert 0<=ymax<9e-5
    return float(ymax)
def boundary():
    x=np.array([-1,-.7,0,.7,1])
    n=np.array([480.,1024,1088,1024,480])
    A=np.exp(np.outer(x,x))
    lossmax,minimum=0,1
    for k in range(140):
        v=rng.normal(size=5);v-=n@v/4096
        v/=abs(v).max()
        both=[]
        for sg in (1,-1):
            counts=(13/16)*n*(1+.99*sg*v)
            cum=np.cumsum(counts)
            left=np.arange(3328)[:,None]
            wt=np.minimum(cum,left+1)-np.maximum(left,np.r_[0,cum[:-1]])
            wt=np.maximum(0,wt)
            assert abs(wt.sum(1)-1).max()<1e-9
            keys=wt@x
            actual=np.exp(np.outer(x,keys)).sum(1)
            loss=A@counts-actual
            assert min(loss)>-1e-8 and max(loss)<.25
            lossmax=max(lossmax,max(loss))
            both.append(actual+A@(3*n/16))
        bar=sum(both)/2
        delta=(both[0]-both[1])/2
        c=np.ceil(bar)
        response=max(c*abs(delta)/((bar+c)**2-delta**2))
        minimum=min(minimum,response)
    assert minimum>1e-4
    return dict(rounding_trials=140,largest_loss=float(lossmax),smallest_mass_margin=float(minimum))
def codebook():
    def times(a,b):
        r=0
        while a:
            if a&1:r^=b
            a>>=1;b<<=1
            if b>=128:b^=0b10000011
        return r
    cube=[times(i,times(i,i)) for i in range(128)]
    M=np.array([[1 if ((a&cube[i]).bit_count()+(b&i).bit_count())%2==0 else -1 for i in range(128)]
      for a in range(32) for b in range(128)],dtype=np.float64)
    assert np.all(M.T@M==4096*np.eye(128))
    for i in range(0,4096,512):
        dots=M[i:i+512]@M.T
        assert all(np.all((dots==a).sum(1)==v) for a,v in ((128,1),(16,1116),(0,2111),(-16,868)))
    return '4096 x 4096 inner products checked'
if __name__=='__main__':
    x=dict(max_abs_error={m:stream(m) for m in ['random','corners','interior']},
           boundary=boundary(),code=codebook())
    print(x);json_save('approx_examples.json',x)
