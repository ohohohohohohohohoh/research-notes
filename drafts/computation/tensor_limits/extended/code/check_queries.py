"""Test the sufficient cross-head independence condition: W_Q has full row rank.
No model execution or weight modification. Use in addition to weights_rank.py."""
from weights_rank import cert, GG, MM, marian, json_save, time, np
def run():
    s=marian()
    info={'hashes':{k:MM[k] for k in ('marian','qwen3')},'marian':[],'qwen3':[]}
    for i in range(6):
        matrix=s.get_tensor(f'model.decoder.layers.{i}.self_attn.q_proj.weight')
        entry=cert(matrix)
        print('Marian',i,entry['minor'],entry['p'],flush=True)
        info['marian'].append({'index':i,**entry})
    g=GG('qwen3')
    for i in range(36):
        start=time.perf_counter()
        matrix=g.get(f'blk.{i}.attn_q.weight')
        entry=cert(matrix)
        print('Qwen3',i,entry['minor'],entry['p'],'seconds',round(time.perf_counter()-start,2),flush=True)
        info['qwen3'].append({'index':i,**entry})
        json_save('query_minors.json',info)
if __name__=='__main__':run()
