"""Check the 4096-by-128 causal block construction of the report in binary64.
The NumPy run checks implemented functionality, not mathematical optimality.
Naive work is counted in the scalar gate model, never inferred from run times."""
import os
os.environ['MKL_NUM_THREADS']='3'
os.environ['OPENBLAS_NUM_THREADS']='3'
from read_models import np,json_save

def win(A,B,depth=4):
    if not depth:return A@B
    a,b,c,d=[part for r in np.split(A,2,axis=-2) for part in np.split(r,2,axis=-1)]
    e,f,g,h=[part for r in np.split(B,2,axis=-2) for part in np.split(r,2,axis=-1)]
    s1=c+d;s2=s1-a;s3=a-c;s4=b-s2
    t1=f-e;t2=h-t1;t3=h-f;t4=t2-g
    P=win(np.concatenate((a,b,s4,d,s1,s2,s3)),np.concatenate((e,g,h,t4,t1,t2,t3)),depth-1)
    v,w,x,y,z,l,m=np.split(P,7)
    u2=v+l;u3=u2+m;u4=u2+z
    return np.concatenate((np.concatenate((v+w,u4+x),axis=-1),np.concatenate((u3-y,u3+z),axis=-1)),axis=-2)

def trial():
    T,H=32,128
    N=T*H
    rng=np.random.default_rng(1123080)
    A,B=rng.integers(-5,6,size=(2,6,H,H),dtype=np.int64)
    int_err=np.max(abs(win(A,B)-A@B))
    assert int_err==0
    q,k,v=rng.normal(size=(3,T,H,H))
    q/=np.sqrt(H)
    logits=q.reshape(N,H)@k.reshape(N,H).T
    logits[np.triu_indices(N,1)]=-np.inf
    wall=np.exp(logits)
    ref=wall@v.reshape(N,H)/wall.sum(axis=1,keepdims=True)
    del wall,logits
    # Vectorize all full tiles to the left of one diagonal tile. For the diagonal
    # a masked reference is used. Scalar work counts only allowed entries there.
    got=[];used=0
    for r in range(T):
        tri=np.tril(np.exp(q[r]@k[r].T))
        num=tri@v[r]
        den=tri.sum(axis=1,keepdims=True)
        if r:
            allq=np.broadcast_to(q[r],(r,H,H))
            e=np.exp(win(allq,k[:r].transpose(0,2,1)))
            num+=win(e,v[:r]).sum(axis=0)
            den+=e.sum(axis=(0,2)).reshape(-1,1)
            used+=2*r
        got.append(num/den)
    err=float(abs(np.concatenate(got)-ref).max())
    assert used==992 and err<1e-11
    # independent block-level counting of "+,-,*,/,exp" operations.
    m=8**2*(2*8-1)
    for n in [16,32,64,128]:m=7*m+15*(n//2)**2
    full_tiles=used//2
    direct=(2*H-1)*H*H
    product=full_tiles*2*m+sum(T*((2*H-1)*i+H*(2*i-1)) for i in range(1,H+1))
    product+=full_tiles*H*H
    L=N*(N+1)//2
    rest=N*H+L+(L-N)+N*H
    faster=rest+product
    plain=rest+sum((2*H-1)*i+H*(2*i-1) for i in range(1,N+1))
    assert faster==3127859200 and plain==4304926720
    data=dict(side=N,h=H,full_square_products=used,winograd_tile_gates=m,direct_tile_gates=direct,
      direct_gates=plain,constructed_gates=faster,max_int_diff=int(int_err),max_abs_diff=err)
    print(data);json_save('tiles.json',data)
if __name__=='__main__':trial()
