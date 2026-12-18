"""Reconstruct only the first attention and top-8 selection of local Gemma 4.
No real user input. Character token IDs in synthetic sequences are explicit,
not an attempt to emulate segmentation. No generated output/model data needed.
"""
import os
os.environ['MKL_NUM_THREADS']=os.environ.get('TEST_THREADS','4')
os.environ['OPENBLAS_NUM_THREADS']=os.environ['MKL_NUM_THREADS']
from read_models import GG, MM, DATA, np, json_save
import hashlib, time

def workloads(model):
    rng=np.random.default_rng(144711)
    lookup={tok:i for i,tok in enumerate(model.meta['tokenizer.ggml.tokens'])}
    def ids(s):return [lookup[c.encode()] for c in s]
    def make(n):
        out=[]
        for _ in range(n):
            a,b,c,d=rng.integers(100,1000,size=4)
            p,q=rng.choice(['+','-','*'],size=2)
            # Fixed-size prefixes. Each template supplies explicit character-token IDs.
            s=f'请计算{a}{p}{b}等于多少？请计算{c}{q}{d}。请计算{d}{p}{a}等于多少？'
            out.append(ids(s[:32]))
        return np.asarray(out,dtype=np.int32)
    def make_code(n):
        out=[]
        for _ in range(n):
            a,b,c,d=rng.integers(100,1000,size=4)
            p,q=rng.choice(['+','-','*'],size=2)
            s=f'a={a}\nb={b}\nc=(a{p}b){q}{c}\nd=c{p}{d}\na=b+c\n'
            out.append(ids(s[:32]))
        return np.asarray(out,dtype=np.int32)
    return {'cn_fit':make(128),'cn_test':make(128),'code':make_code(128),
            'single':rng.choice(np.arange(1024,262144),size=(4096,1),replace=False).astype(np.int32)}

def norm(x,w=1,ep=1e-6):
    return x * (1/np.sqrt(np.mean(x*x,axis=-1,keepdims=True)+ep))*w

def rotate(x):
    # NEOX half rotation, sliding layers use the unscaled base of 10000.
    h=x.shape[-1]//2
    angle=(np.arange(x.shape[1])[:,None]*10000.0**(-np.arange(h)/h)).astype(x.dtype)[None,:,None,:]
    a,b=np.split(x,2,axis=-1)
    return np.concatenate((a*np.cos(angle)-b*np.sin(angle),b*np.cos(angle)+a*np.sin(angle)),axis=-1)

def forward(g,w,ids,dtype=np.float64,chunk=8):
    ep=g.meta['gemma4.attention.layer_norm_rms_epsilon']
    D=2816
    rows,idx=np.unique(ids.ravel(),return_inverse=True)
    idx=idx.reshape(ids.shape)
    z=g.get('token_embd.weight',rows).astype(dtype)*np.sqrt(dtype(D))
    wt={k:v.astype(dtype,copy=False) for k,v in w.items()}
    x=norm(z,wt['attn_norm'],ep)
    v=norm((x@wt['attn_v'].T).reshape(-1,8,256),ep=ep)
    if ids.shape[1]>1:
        q=norm((x@wt['attn_q'].T).reshape(-1,16,256),wt['attn_q_norm'],ep)
        k=norm((x@wt['attn_k'].T).reshape(-1,8,256),wt['attn_k_norm'],ep)
    else:chunk=256
    scores=[]
    for start in range(0,len(idx),chunk):
        ii=idx[start:start+chunk];m,n=ii.shape
        vals=np.repeat(v[ii],2,axis=2)
        if n==1: mixed=vals
        else:
            qs=rotate(q[ii]).transpose(0,2,1,3)
            ks=rotate(np.repeat(k[ii],2,axis=2)).transpose(0,2,3,1)
            a=qs@ks # Gemma4 score scale is exactly 1
            a=np.where(np.tri(n,dtype=bool),a,-np.inf)
            a=np.exp(a-a.max(axis=-1,keepdims=True))
            a=a/a.sum(axis=-1,keepdims=True)
            mixed=(a@vals.transpose(0,2,1,3)).transpose(0,2,1,3)
        y=mixed.reshape(m*n,-1)@wt['attn_output'].T
        res=z[ii.ravel()]+norm(y,wt['post_attention_norm'],ep)
        r=norm(res,wt['scale'],ep)/np.sqrt(dtype(D))
        scores.append(r@wt['ffn_gate_inp'].T)
    return np.concatenate(scores).reshape(*ids.shape,128)

def check_torch(g,w,ids,ref):
    """Independent torch computation for two prefixes with causal SDPA."""
    import torch as th
    import torch.nn.functional as F
    th.set_num_threads(3)
    ep=g.meta['gemma4.attention.layer_norm_rms_epsilon']
    t=lambda a:th.tensor(a,dtype=th.float64)
    W={k:t(v) for k,v in w.items()}
    n=ids.shape[-1]
    x=t(g.get('token_embd.weight',ids.reshape(-1))).reshape(*ids.shape,2816)*(2816**.5)
    h=F.rms_norm(x,(2816,),W['attn_norm'],ep)
    q,k,v=[F.linear(h,W['attn_'+c]).view(*ids.shape,-1,256) for c in 'qkv']
    q=F.rms_norm(q,(256,),W['attn_q_norm'],ep)
    k=F.rms_norm(k,(256,),W['attn_k_norm'],ep)
    v=F.rms_norm(v,(256,),None,ep)
    phases=th.outer(th.arange(n,dtype=th.float64),10000.**(-th.arange(128,dtype=th.float64)/128))
    st=th.polar(th.ones_like(phases),phases).view(1,n,1,-1)
    def rope(z):
        r=th.complex(*z.chunk(2,dim=-1))*st
        return th.cat([r.real,r.imag],dim=-1)
    out=F.scaled_dot_product_attention(rope(q).transpose(1,2),rope(k).transpose(1,2).repeat_interleave(2,1),
        v.transpose(1,2).repeat_interleave(2,1),is_causal=True,scale=1.0)
    y=F.linear(out.transpose(1,2).reshape(*ids.shape,-1),W['attn_output'])
    r=F.rms_norm(x+F.rms_norm(y,(2816,),W['post_attention_norm'],ep),(2816,),W['scale'],ep)
    y=F.linear(r*(2816**-.5),W['ffn_gate_inp'])
    worst=float(np.max(np.abs(y.numpy()-ref)))
    assert worst<1e-8
    return worst

def run():
    g=GG('gemma4',tokens=True)
    assert g.meta['gemma4.attention.sliding_window_pattern'][0] and g.meta['gemma4.rope.freq_base_swa']==10000
    assert g.meta['gemma4.expert_count']==128 and g.meta['gemma4.expert_used_count']==8
    cols=['attn_norm','attn_q','attn_q_norm','attn_k','attn_k_norm','attn_v','attn_output',
          'post_attention_norm','ffn_gate_inp']
    wt={k:g.get('blk.0.'+k+'.weight') for k in cols}
    wt['scale']=g.get('blk.0.ffn_gate_inp.scale')
    tests=workloads(g)
    report={'hash':MM['gemma4'],'token_policy':'character IDs or fixed-seed singleton IDs, no BOS','inputs':{}}
    outputs={}
    for label,ids in tests.items():
        print(label,ids.shape,flush=True)
        t=time.perf_counter()
        assert ids.size==4096
        logit=forward(g,wt,ids)
        top9=np.argsort(-logit,axis=-1,kind='stable')[...,:9]
        top=top9[...,:8]
        diff=-np.diff(np.take_along_axis(logit,top9[...,7:9],axis=-1),axis=-1)
        check=check_torch(g,wt,ids[:2],logit[:2])
        s32=forward(g,wt,ids,dtype=np.float32)
        top32=np.argsort(-s32,axis=-1,kind='stable')[...,:8]
        same=np.all(np.sort(top32,axis=-1)==np.sort(top,axis=-1),axis=-1)
        assert np.isfinite(logit).all() and diff.min()>0
        rec={'sequences':len(ids),'length':ids.shape[-1],'distinct_tokens':int(len(np.unique(ids))),
             'unique_experts':int(len(np.unique(top))),'min_score_gap':float(diff.min()),
             'float32_same_set_rate':float(same.mean()),'torch_float64_prefix_residual':check,
             'rank_hash':hashlib.sha256(top.astype('uint8').tobytes()).hexdigest()}
        report['inputs'][label]=rec
        outputs[label]=top.astype('uint8').reshape(-1,8)
        outputs[label+'_ids']=ids
        print(rec,round(time.perf_counter()-t,1),flush=True)
    json_save('gemma_probe.json',report)
    np.savez_compressed(DATA/'routes.npz',**outputs)
if __name__=='__main__':run()
