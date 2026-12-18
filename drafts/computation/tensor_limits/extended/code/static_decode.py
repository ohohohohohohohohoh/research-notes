"""A separate trial with a preallocated one-token slot, avoiding cache concatenation.
Each CUDA graph answers the same suffix repeatedly. Report retained history only.
A spare slot and the returned logits are scratch, charged separately from history.
The IDs version stores uint16, casts and recomputes, exactly as in cuda_decode.py.
"""
from marian_eval import *
def padded(s,kind):
    if kind=='ids':return s
    if kind=='latent':return [F.pad(x,(0,0,0,1)) for x in s]
    return [tuple(F.pad(y,(0,0,0,1)) for y in kv0) for kv0 in s]
def once(dec,state,last,n,kind):
    if kind=='ids':return dec.query(state,last,n,'ids')
    x=dec.embed(last,n)
    for i,ly in enumerate(dec.dec.layers):
        if kind=='kv':
            k,v=state[i]
            nk,nv=kv(ly.self_attn,x)
            k[:,:,n:].copy_(nk)
            v[:,:,n:].copy_(nv)
        else:
            state[i][:,n:].copy_(x)
            k,v=kv(ly.self_attn,state[i])
        x=dec.rest(x,mix(ly.self_attn,x,k,v,False),i)
    return dec.model.lm_head(x[:,-1])+dec.model.final_logits_bias

def run():
    assert dev=='cuda'
    stream=t.cuda.Stream()
    sync()
    result={'device':t.cuda.get_device_name(0),'torch':t.__version__,'batch_size':1,
        'measurement':'spare slots, CUDA event per graph replay, 5 replays per sample, balanced rotation',
        'times':[]}
    rng=np.random.default_rng(20981)
    with t.cuda.stream(stream):
        hf=build()
        dec=Decode(hf)
        result['reference']=validate(hf,dec)
        for n in (16,64,128,256,511):
            print('capture',n,flush=True)
            ids=t.tensor([[65000]+(TARGET*40)[:n]],device=dev)
            old=ids[:,:-1].contiguous()
            last=ids[:,-1:].contiguous()
            ref=dec.prefill(ids)[0]
            states={'ids':old.to(t.uint16),'kv':dec.prefill(old,'kv')[1],'latent':dec.prefill(old,'latent')[1]}
            padded_states={k:padded(s,k) for k,s in states.items()}
            sync()
            graphs={};outs={};entries={}
            for k,state in padded_states.items():
                for _ in range(5):once(dec,state,last,n,k)
                sync()
                graph=t.cuda.CUDAGraph()
                with t.cuda.graph(graph,stream=stream):
                    outs[k]=once(dec,state,last,n,k)
                graphs[k]=graph
                graph.replay();sync()
                err=float(abs(outs[k]-ref).max())
                assert err<1e-3 and ref.argmax()==outs[k].argmax()
                entries[k]={'ms':[],'diff':err,'argmax':int(outs[k].argmax()),'past_bytes':retained(states[k]),
                            'slot_bytes':retained(state)-retained(states[k])}
            for _ in range(5):
                for g in graphs.values():g.replay()
            sync()
            for _ in range(15):
                order=list(rng.permutation(list(graphs)))
                for j in range(3):
                    for key in order[j:]+order[:j]:
                        a=t.cuda.Event(enable_timing=True);b=t.cuda.Event(enable_timing=True)
                        g=graphs[key]
                        a.record()
                        for _ in range(5):g.replay()
                        b.record();b.synchronize()
                        entries[key]['ms'].append(a.elapsed_time(b)/5)
            for k in entries:
                row=entries[k]
                row['p10_ms'],row['median_ms'],row['p90_ms']=map(float,np.percentile(row['ms'],[10,50,90]))
                assert float(abs(outs[k]-ref).max())==row['diff']
            print([(k,round(r['median_ms'],4),r['diff']) for k,r in entries.items()],flush=True)
            result['times'].append({'t':n,'schemes':entries})
            del g,graph,graphs,outs,state,states,padded_states
            sync()
    json_save('static_graph.json',result)
if __name__=='__main__':run()
