"""Compare captured CUDA execution of the same three queries in marian_eval."""
from marian_eval import *

def run():
    assert dev=='cuda'
    stream=t.cuda.Stream()
    sync()
    result={'device':t.cuda.get_device_name(0),'torch':t.__version__,'batch_size':1,
        'measurement':'CUDA event per graph replay, 5 replays per sample, rotating order, fixed PCG seed',
        'times':[]}
    rng=np.random.default_rng(120802)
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
            sync()
            graphs={};outs={};entries={}
            for k,state in states.items():
                for _ in range(5):dec.query(state,last,n,k)
                sync()
                graph=t.cuda.CUDAGraph()
                with t.cuda.graph(graph,stream=stream):
                    outs[k]=dec.query(state,last,n,k)
                graphs[k]=graph
                graph.replay();sync()
                err=float(abs(outs[k]-ref).max())
                assert err<1e-3 and ref.argmax()==outs[k].argmax()
                entries[k]={'ms':[],'diff':err,'argmax':int(outs[k].argmax()),'past_bytes':retained(state)}
            for _ in range(5):
                for g in graphs.values():g.replay()
            sync()
            for _ in range(9):
                order=list(rng.permutation(list(graphs)))
                for j in range(3):
                    for key in order[j:]+order[:j]:
                        a=t.cuda.Event(enable_timing=True);b=t.cuda.Event(enable_timing=True)
                        g=graphs[key]
                        a.record()
                        for _ in range(5):g.replay()
                        b.record()
                        b.synchronize()
                        entries[key]['ms'].append(a.elapsed_time(b)/5)
            for k in entries:
                row=entries[k]
                row['p10_ms'],row['median_ms'],row['p90_ms']=map(float,np.percentile(row['ms'],[10,50,90]))
            print([(k,round(r['median_ms'],4),r['diff']) for k,r in entries.items()],flush=True)
            result['times'].append({'t':n,'schemes':entries})
            del g,graph,graphs,outs,state,states
            sync()
    json_save('cuda_graph.json',result)

if __name__=='__main__':run()
