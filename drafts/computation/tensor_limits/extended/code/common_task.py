"""Four implementations of one task and every optimal write curve point.
Every group receives exactly 32 values. The keys, counts and order are public.
Each of s cells is a vector, independently updated. A=127 I + J.
For a cap of r cells per query, construct updates B and reads C with C @ B=A.
These are upper witnesses. Optimality uses the cut argument in the report.
"""
import os
os.environ.update(MKL_NUM_THREADS="3",OPENBLAS_NUM_THREADS="3")
from read_models import np, json_save

E=128; M=32; T=E*M; D=128; G=127
A=np.full((E,E),1,dtype=np.int64)+G*np.eye(E,dtype=np.int64)
DEN=M*(G+E)

def construct(r):
    if r not in range(1,E+1):raise ValueError('Read cap must be 1..128')
    eye=np.eye(E,dtype=np.int64)
    if r==1:return A.copy(),eye
    if r==E:return eye,A.copy()
    if r<=64:
        # Cells 0..k-1 are singletons. A common aggregate covers the rest.
        k=r-2
        B=np.vstack([eye,np.r_[np.zeros(k,dtype='i8'),np.ones(E-k,dtype='i8')]])
        C=np.c_[G*eye,np.ones(E,dtype='i8')]
        C[:,:k]+=1
    else:
        # One primary cell per host; each guest is paired with one host.
        k=r-1
        B=eye.copy()
        C=np.zeros((E,E),dtype='i8')
        C[:,:k]=1
        C[:k,:k]+=G*np.eye(k,dtype='i8')
        for guest in range(k,E):
            host=guest-k
            B[host,guest]=1
            C[host,guest]=-G
            C[guest,guest]=G
    return B,C

def expected(r):
    if r==1:return E*T
    if r==E:return T
    return 2*T-M*(r-2 if r<=E//2 else r-1)

def run():
    rng=np.random.default_rng(65521)
    labels=rng.permutation(np.repeat(np.arange(E),M))
    values=rng.uniform(-1,1,size=(T,D))
    # Standard attention at h=128 with 128 public queries.
    keys=np.eye(E)[labels]*np.log(128.0)
    queries=np.eye(E)*np.sqrt(E)
    weights=np.exp((queries@keys.T)/np.sqrt(E))
    true=(weights@values)/weights.sum(axis=1,keepdims=True)
    assert np.max(np.abs(weights.sum(1)-DEN))<1e-10
    sums=np.zeros((E,D))
    np.add.at(sums,labels,values)
    discrete=rng.integers(0,65536,size=(T,D),dtype=np.int64)
    words=np.zeros((E,D),dtype=np.int64)
    np.add.at(words,labels,discrete)
    target=(A[:,labels]@discrete)%65536
    out=[];worst=0.
    for r in range(1,E+1):
        B,C=construct(r)
        assert B.shape[0]==C.shape[1] and np.array_equal(C@B,A)
        assert np.array_equal((C@((B@words)%65536))%65536,target)
        assert np.count_nonzero(C,axis=1).max()==r
        err=float(np.abs((C@(B@sums))/DEN-true).max())
        worst=max(err,worst)
        W=int(M*np.count_nonzero(B))
        assert W==expected(r)
        out.append(dict(r=r,s=int(len(B)),w=int(np.count_nonzero(B,axis=0).max()),W=W))
    assert worst<1e-12
    # Direct simulation, in stream order, of four representative cases.
    for r in [1,2,65,128]:
        B,C=construct(r)
        mem=np.zeros((len(B),D),dtype=np.int64)
        loc=[np.flatnonzero(col) for col in B.T]
        paid=0
        for i,x in zip(labels,discrete):
            idx=loc[i]
            mem[idx]=(mem[idx]+B[idx,i,None]*x)%65536
            paid+=len(idx)
        assert paid==expected(r)
        for j in range(E):
            idx=np.flatnonzero(C[j])
            assert len(idx)<=r
            assert np.array_equal((C[j,idx]@mem[idx])%65536,target[j])
    return dict(task='public-key normalized attention and integer numerator mod 65536',
                E=E,d=D,t=T,gamma=G,denominator=DEN,seed=65521,
                max_float64_error=worst,integer_mismatches=0,streamed_caps=[1,2,65,128],
                all_caps=out)
if __name__=='__main__':
    obj=run()
    json_save('common_task.json',obj)
    print('all 128 cap constructions passed; worst absolute error',obj['max_float64_error'])
    for i in (1,2,3,16,32,64,65,127,128):print(obj['all_caps'][i-1])
