"""Full rank certificates for projected, continuous-input attention with fixed weights.

Float32 weights are interpreted EXACTLY as dyadic rationals AFTER dequantization.
A square minor with a modular inverse suffices. Binary64 only stores exact integers
during BLAS products: all entries have magnitude <=65520, every dot product <=
4096*65520**2 < 2**45, so no integer digits are lost. A separate integer check
covers samples; every entry of the inverse identity is checked.
"""
import os,sys,time,math,hashlib
os.environ['MKL_NUM_THREADS']=os.environ.get('RANK_THREADS','5')
os.environ['OPENBLAS_NUM_THREADS']=os.environ['MKL_NUM_THREADS']
from read_models import GG, marian, np, DATA, json_save, MM
from numba import njit

PRIMES=[65521, 65519, 65497, 65479]
assert all(all(p%d for d in range(2,math.isqrt(p)+1)) for p in PRIMES)

def field_image(weights,p):
    a=np.require(weights,dtype=np.float32,requirements='C')
    assert np.isfinite(a).all()
    # frexp(x) = (mantissa, exponent). mantissa*2**24 always integral for f32.
    m,e=np.frexp(a)
    nums=np.ldexp(m,24).astype(np.int64)
    assert e.min()>=-148 and e.max()<=128
    tbl=np.array([pow(2,i-24,p) for i in range(-148,129)],dtype=np.int64)
    residue=nums*tbl[e+148] % p
    for idx in {0,a.size//5,a.size-1}:
        numer,denom=float(a.flat[idx]).as_integer_ratio()
        assert residue.flat[idx]==(numer*pow(denom,-1,p))%p
    return residue.astype(np.float64)

@njit
def inv_base(a,p):
    n=a.shape[0]
    out=np.eye(n,dtype=np.int64)
    for i in range(n):
        row=i
        while row<n and a[row,i]%p==0: row+=1
        if row==n: raise ValueError("zero pivot")
        if row!=i:
            for j in range(n):
                a[i,j],a[row,j]=a[row,j],a[i,j]
                out[i,j],out[row,j]=out[row,j],out[i,j]
        z=a[i,i]%p
        k=p-2
        r=1
        while k>0:
            if k%2==1:r=(r*z)%p
            z=(z*z)%p
            k=k//2
        for j in range(n):
            a[i,j]=(a[i,j]*r)%p
            out[i,j]=(out[i,j]*r)%p
        for row in range(n):
            if row==i: continue
            factor=a[row,i]
            for j in range(n):
                a[row,j]=(a[row,j]-factor*a[i,j])%p
                out[row,j]=(out[row,j]-factor*out[i,j])%p
    return out

def red(a,p):
    return a - np.rint(a/p)*p

def inverse(a,p):
    n=len(a)
    if n<=48:return inv_base(a.astype(np.int64),p).astype(np.float64)
    j=n//2
    ai=inverse(a[:j,:j],p)
    ab=red(ai @ a[:j,j:],p)
    ca=red(a[j:,:j] @ ai,p)
    si=inverse(red(a[j:,j:]-a[j:,:j]@ab,p),p)
    u=red(-ab@si,p)
    v=red(-si@ca,p)
    return np.block([[red(ai-u@ca,p),u],[v,si]])

def cert(minor):
    sz=minor.shape[0]
    assert minor.shape==(sz,sz) and sz<=4096
    for p in PRIMES:
        a=field_image(minor,p)
        try:b=inverse(a,p)
        except ValueError:continue
        assert np.isfinite(b).all() and abs(b).max()<p
        assert np.array_equal(b,np.rint(b))
        # Full identity, not probabilistic and not a condition-number threshold.
        for j in range(0,sz,256):
            rr=a[j:j+256] @ b
            rr[np.arange(len(rr)),np.arange(j,j+len(rr))]-=1
            assert np.count_nonzero(red(rr,p))==0
        for i,j in ((0,0),(sz-1,0),(sz//2,sz//2),(1,sz-1)):
            assert int(a[i].astype(np.int64)@b[:,j].astype(np.int64))%p==int(i==j)
        return {'minor':sz,'p':p,'inverse_mod_p_sha256':hashlib.sha256(
            (b.astype(np.int64)%p).astype('<u2').tobytes()).hexdigest()}
    raise ArithmeticError("No certificate from requested primes; this is inconclusive, not rank deficiency.")

def small_test():
    for n in (2,5,48,51,105):
        x=np.random.default_rng(n).normal(size=(n,n)).astype('f4')
        cert(x)
        x[-1]=x[0]
        try:cert(x)
        except ArithmeticError:continue
        raise AssertionError("singular matrix accepted")
    print('invertible and singular control cases passed',flush=True)

def do_marian():
    s=marian()
    rows=[]
    for layer in range(6):
        pref=f'model.decoder.layers.{layer}.self_attn.'
        def w(q):return s.get_tensor(pref+q+'_proj.weight')
        row={'layer':layer,'O':cert(w('out')),'V':cert(w('v'))}
        row['QKV_head']=[cert(np.vstack([w(l)[64*j:64*j+64,:192] for l in 'qkv'])) for j in range(8)]
        rows.append(row)
        print(f'Marian {layer}: O,V invertible and 8 head minors full',flush=True)
    json_save('marian_rank.json',{'hash':MM['marian'],'all_layers':rows})

def do_qwen(layers):
    g=GG('qwen3')
    rows=[]
    for layer in layers:
        start=time.perf_counter()
        pref=f'blk.{layer}.attn_'
        def w(q,rows=None):return g.get(pref+q+'.weight',rows)
        vals=np.concatenate([w('q_norm'),w('k_norm')])
        assert np.all(np.isfinite(vals)) and np.min(abs(vals))>0
        row={'layer':layer,'min_abs_QK_scale':float(np.min(abs(vals)))}
        # Use the first of four queries per KV group. All K,V and these 8 Q
        # projections have 3072 independent rows (hence every required triple is onto).
        keep=np.arange(4096).reshape(8,4,128)[:,0].reshape(-1)
        joint=np.vstack((w('k'),w('v'),w('q',keep)))[:,:3072]
        row['KVQ8']=cert(joint)
        print(f'Qwen3 {layer:02}: joint minor full, starting O',flush=True)
        row['O']=cert(w('output'))
        rows.append(row)
        print(f'Qwen3 {layer:02}: O full, seconds={time.perf_counter()-start:.1f}',flush=True)
        json_save('qwen3_rank.json' if len(layers)==36 else 'qwen3_trial.json',
          {'hash':MM['qwen3'],'eps':g.meta['qwen3.attention.layer_norm_rms_epsilon'],'layers':rows})

if __name__=='__main__':
    small_test()
    if '--qwen-only' not in sys.argv:do_marian()
    if '--marian-only' not in sys.argv:do_qwen([0] if '--trial' in sys.argv else range(36))
