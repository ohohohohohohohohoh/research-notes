"""One-step decoding on an actual encoder-decoder model, local weights only.

Benchmark a fixed FP32 model. Input token streams are constructed independently of
the user's files. Retained state excludes the common source, weights, source cross
attention, and transient workspace. This is a single-token query, not cache update.
"""
import os,sys,time,hashlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',MKL_NUM_THREADS='4')
import numpy as np
import torch as t
from torch.nn import functional as F
from read_models import marian,MM,BASE,DATA,json_save
dev=os.environ.get('TEST_DEVICE','cuda' if t.cuda.is_available() else 'cpu')
t.set_num_threads(4)
t.backends.cuda.matmul.allow_tf32=False
t.backends.cudnn.allow_tf32=False
t.set_float32_matmul_precision('highest')
t.set_grad_enabled(False)
SOURCE=[26,47135,5585,13,7356,2849,4857,6,0]
TARGET=[12873,13866,2,6553,3274,19158,1326,82,4155,6069,3763,4012,10]
def source():return t.tensor([SOURCE],device=dev)
def hidden(model,tokens):
    c=model.model.encoder(input_ids=tokens,return_dict=True)
    return c.last_hidden_state.contiguous()

def build():
    from transformers import MarianConfig,MarianMTModel
    cfg=MarianConfig(vocab_size=65001,decoder_vocab_size=65001,d_model=512,
        encoder_layers=6,decoder_layers=6,encoder_attention_heads=8,decoder_attention_heads=8,
        encoder_ffn_dim=2048,decoder_ffn_dim=2048,max_position_embeddings=512,
        pad_token_id=65000,eos_token_id=0,bos_token_id=0,decoder_start_token_id=65000,
        scale_embedding=True,activation_function='swish',share_encoder_decoder_embeddings=True,
        tie_word_embeddings=True)
    cfg._attn_implementation="eager"
    hf=MarianMTModel(cfg)
    st=marian()
    state={k:t.from_numpy(st.get_tensor(k)) for k in st.keys()}
    for key in ['model.encoder.embed_tokens.weight','model.decoder.embed_tokens.weight','lm_head.weight']:
        state[key]=state['model.shared.weight']
    hf.load_state_dict(state,strict=True)
    hf=hf.eval().to(dev)
    assert hf.lm_head.weight.data_ptr()==hf.model.shared.weight.data_ptr()
    return hf

def split(x):
    b,n,_=x.shape
    return x.view(b,n,8,64).transpose(1,2)
def kv(mod,x):return (split(mod.k_proj(x)),split(mod.v_proj(x)))

def mix(mod,x,k,v,causal):
    q=split(mod.q_proj(x))
    z=F.scaled_dot_product_attention(q,k,v,is_causal=causal,scale=0.125)
    return mod.out_proj(z.transpose(1,2).reshape(*x.shape))

class Decode:
    def __init__(self,hf):
        self.model=hf
        self.dec=hf.model.decoder
        self.enc=hidden(hf,source())
        self.cross=[kv(ly.encoder_attn,self.enc) for ly in self.dec.layers]
    def embed(self,ids,pos=0):
        return self.dec.embed_tokens(ids.long())*self.dec.embed_scale + self.dec.embed_positions.weight[pos:pos+ids.size(1)]
    def rest(self,x,z,i):
        ly=self.dec.layers[i]
        x=ly.self_attn_layer_norm(x+z)
        x=ly.encoder_attn_layer_norm(x+mix(ly.encoder_attn,x,*self.cross[i],False))
        return ly.final_layer_norm(x+ly.fc2(F.silu(ly.fc1(x))))
    def prefill(self,ids,keep='none',readout=None):
        x=self.embed(ids)
        state=[]
        for i,ly in enumerate(self.dec.layers):
            k,v=kv(ly.self_attn,x)
            if keep=='kv':state.append((k.contiguous(),v.contiguous()))
            if keep=='latent':state.append(x.contiguous())
            x=self.rest(x,mix(ly.self_attn,x,k,v,True),i)
        if readout is None:logits=self.model.lm_head(x[:,-1])+self.model.final_logits_bias
        else:logits=F.linear(x[:,-1],readout[0],readout[1])
        return logits,state
    def query(self,state,last,t0,scheme):
        if scheme=='ids':
            return self.prefill(t.cat([state.long(),last],dim=1))[0]
        x=self.embed(last,t0)
        for i,ly in enumerate(self.dec.layers):
            if scheme=='latent':
                k,v=kv(ly.self_attn,t.cat([state[i],x],dim=1))
            else:
                k1,v1=kv(ly.self_attn,x)
                k=t.cat((state[i][0],k1),dim=2)
                v=t.cat((state[i][1],v1),dim=2)
            x=self.rest(x,mix(ly.self_attn,x,k,v,False),i)
        return self.model.lm_head(x[:,-1])+self.model.final_logits_bias

def retained(s):
    if isinstance(s,(tuple,list)):return sum(retained(k) for k in s)
    return s.numel()*s.element_size()

def sync():
    if dev.startswith('cuda'): t.cuda.synchronize()

def validate(hf,dec):
    ids=t.tensor([[65000]+TARGET],device=dev)
    base=hf(input_ids=source(),decoder_input_ids=ids,use_cache=False,return_dict=True).logits[:,-1]
    got=dec.prefill(ids)[0]
    err=float(t.max(abs(got-base)))
    assert err<1e-3 and base.argmax()==got.argmax()
    return err

def benchmark(dec):
    # Repeated Latin-square ordering limits drift, each call ends with an explicit sync.
    result=[]
    rng=np.random.default_rng(925)
    for n in [16,64,128,256,511]:
        print("benchmark",n,flush=True)
        ids=t.tensor([[65000]+(TARGET*40)[:n]],device=dev)
        old=ids[:,:-1].contiguous()
        last=ids[:,-1:].contiguous()
        direct=dec.prefill(ids)[0]
        states={'ids':old.to(t.uint16),'kv':dec.prefill(old,'kv')[1],'latent':dec.prefill(old,'latent')[1]}
        assert {k:retained(s) for k,s in states.items()}=={'ids':2*n,'kv':6*1024*4*n,'latent':6*512*4*n}
        row={}
        names=list(states)
        for k,s in states.items():
            o=dec.query(s,last,n,k)
            err=float(t.max(abs(o-direct)))
            assert err<1e-3 and direct.argmax()==o.argmax()
            row[k]={'past_bytes':retained(s),'max_abs_diff':err,'argmax':int(o.argmax()),'ms':[]}
        for i in range(7):
            for k in names:dec.query(states[k],last,n,k)
        sync()
        for k in names:
            if dev.startswith('cuda'):
                t.cuda.reset_peak_memory_stats()
                baseline=t.cuda.memory_allocated()
                out=dec.query(states[k],last,n,k)
                sync()
                row[k]['scratch_bytes']=int(t.cuda.max_memory_allocated()-baseline)
                del out
        for block in range(13):
            base=list(rng.permutation(names))
            for off in range(3):
                for k in base[off:]+base[:off]:
                    sync();start=time.perf_counter_ns()
                    y=dec.query(states[k],last,n,k)
                    sync();end=time.perf_counter_ns()
                    row[k]['ms'].append((end-start)/1e6)
                    del y
        for k in names:
            pct=np.percentile(row[k]['ms'],[10,50,90])
            row[k]['p10_ms'],row[k]['median_ms'],row[k]['p90_ms']=map(float,pct)
        print({k:np.round([row[k]['p10_ms'],row[k]['median_ms'],row[k]['p90_ms']],3).tolist() for k in names},flush=True)
        result.append({'t':n,'schemes':row})
    return result

def witness(dec):
    """All 64,999 non-special choices for the first variable ID after decoder-start.
    The next token is a fixed probe. Read 32 of 65,001 logits with tied LM weights.
    A checked dyadic grid avoids dependence on floating distances in the packing test.
    """
    columns=np.linspace(1,64999,32,dtype=np.int64)
    sel=t.tensor(columns,device=dev)
    readout=(dec.model.lm_head.weight[sel].contiguous(),dec.model.final_logits_bias[0,sel].contiguous())
    ids=np.arange(1,65000,dtype=np.int64)
    bsz=256
    raw=[]
    for start in range(0,len(ids),bsz):
        ix=ids[start:start+bsz]
        seq=np.tile(np.array([65000,1,TARGET[0]],dtype=np.int64),(bsz,1))
        seq[:len(ix),1]=ix
        tok=t.from_numpy(seq).to(dev)
        out=dec.prefill(tok,readout=readout)[0]
        if start==0:
            base=dec.model(input_ids=source().expand(8,-1),decoder_input_ids=tok[:8],use_cache=False,
                 return_dict=True).logits[:,-1,sel]
            sample_diff=float(abs(base-out[:8]).max())
            assert sample_diff<1e-3
            mirrored=dec.prefill(tok.flip(0),readout=readout)[0].flip(0)
            assert t.equal(out,mirrored)
        raw.append(out[:len(ix)].cpu())
    vals=t.cat(raw).numpy().astype(np.float64)
    assert vals.shape==(64999,32) and np.isfinite(vals).all()
    grid=np.floor(4096*vals).astype(np.int32)
    assert np.max(np.abs(grid))<2**28
    np.savez_compressed(DATA/'marian_grid.npz',grid=grid,cols=columns)
    print('Probe grid',grid.shape,'HF on eight prefixes',sample_diff,flush=True)
    return {'scale':4096,'fixed_ids':[65000,TARGET[0]],'vocab_probe_count':len(ids),
     'logit_count':len(columns),'hf_eight_max_diff':sample_diff,'batch_size':bsz,
     'grid_hash':hashlib.sha256(grid.astype('<i4').tobytes()).hexdigest()}

def main():
    import transformers
    print('torch',t.__version__,dev,transformers.__version__,flush=True)
    hf=build()
    dec=Decode(hf)
    val=validate(hf,dec)
    print('HF full logit residual',val,flush=True)
    meta={'hash':MM['marian'],'torch':t.__version__,'device':dev,'transformers':transformers.__version__,
      'hardware':t.cuda.get_device_name() if dev.startswith('cuda') else 'cpu','source':SOURCE,
      'prefix_repetition':TARGET,'hf_full_max_diff':val}
    if '--timing-only' not in sys.argv:
        meta['probe']=witness(dec)
        json_save('marian_probe.json',meta)
    if '--witness-only' not in sys.argv:
        meta['timing']=benchmark(dec)
        json_save('marian_bench.json',meta)
if __name__=='__main__':main()
