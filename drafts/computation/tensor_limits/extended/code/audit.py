"""Offline cross-check of the detailed results. No model weights required.
Replays small numerical checks, verifies timing summaries and packing, and
audits the metadata of the rank certificates. Does not authenticate weights or
replace the two placement proof verifiers. Run without Python -O.
"""
import os,sys
os.environ['MKL_NUM_THREADS']='3'
os.environ['OPENBLAS_NUM_THREADS']='3'
import hashlib,math,json,re,subprocess,collections
from read_models import BASE, DATA, np, MM
from check_optimum import metrics
from packing import greedy
from numba import njit
if not __debug__:raise RuntimeError('Run Python without -O')
def read(f):return json.loads((DATA/f).read_text(encoding='utf-8'))
def records():
    q=read('qwen3_rank.json')
    m=read('marian_rank.json')
    a=read('query_minors.json')
    assert q['hash']==a['hashes']['qwen3']==MM['qwen3']
    assert m['hash']==a['hashes']['marian']==MM['marian']
    assert q['eps']>0
    powers=collections.Counter()
    def check(d,n):
        assert d['minor']==n and d['p']==65521
        assert re.fullmatch('[a-f0-9]{64}',d['inverse_mod_p_sha256'])
        powers[n]+=1
    for k,n,d in [('qwen3',36,4096),('marian',6,512)]:
        assert [r['index'] for r in a[k]]==list(range(n))
        for r in a[k]:check(r,d)
    assert [r['layer'] for r in q['layers']]==list(range(36))
    for r in q['layers']:
        assert r['min_abs_QK_scale']>0
        check(r['KVQ8'],3072); check(r['O'],4096)
    assert [r['layer'] for r in m['all_layers']]==list(range(6))
    for r in m['all_layers']:
        check(r['O'],512);check(r['V'],512)
        assert len(r['QKV_head'])==8
        for z in r['QKV_head']:check(z,192)
    assert dict(powers)=={192:48,512:18,3072:36,4096:72}
    print('Logged inverse identities by square size:',dict(powers), 'total',sum(powers.values()))
def symbolic():
    counts={'batch_validation':22,'rnn_validation':32,'circuits_validation':14,'scalar_validation':33,'validation':38,'metrics_validation':19,'common_validation':26}
    for name,n in counts.items():
        lines=(DATA/(name+'.txt')).read_text(encoding='utf-8-sig').splitlines()
        assert lines[0].startswith('15.0.1') and sum(z.startswith('PASS ') for z in lines)==n
        assert not any('FAIL' in l or '::' in l for l in lines)
        assert any(l.startswith('DONE '+str(n)+' ') for l in lines)
    print('Logged Wolfram checks:',sum(counts.values()), 'in',len(counts),'runs')
def timing():
    rows=0
    for name in ('marian_bench','cuda_graph','static_graph'):
        j=read(name+'.json')
        key='timing' if name=='marian_bench' else 'times'
        t=j[key]
        assert [l['t'] for l in t]==[16,64,128,256,511]
        for r in t:
            assert len({w['argmax'] for w in r['schemes'].values()})==1
            for method,count in [('kv',24576),('latent',12288),('ids',2)]:
                w=r['schemes'][method]
                assert w['past_bytes']==r['t']*count
                if name=='static_graph':assert w['slot_bytes']==(count if method!='ids' else 0)
                assert len(w['ms'])=={'marian_bench':39,'static_graph':45,'cuda_graph':27}[name]
                assert min(w['ms'])>0 and w.get('diff',w.get('max_abs_diff'))<1.5e-5
                assert np.allclose(np.percentile(w['ms'],[10,50,90]),[w['p10_ms'],w['median_ms'],w['p90_ms']],rtol=0,atol=1e-9)
                rows+=1
    print('Recalculated timing rows:',rows)
@njit
def sep(a,d):
    # Completely recheck a packed set in sorted order by an alternative column.
    idx=np.argsort(a[:,15])
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[idx[j],15]-a[idx[i],15]>=d:break
            for k in range(a.shape[1]-1,-1,-1):
                if abs(a[idx[j],k]-a[idx[i],k])>=d:break
            else:return False
    return True
def packing():
    m=read('marian_probe.json');z=np.load(DATA/'marian_grid.npz')
    grid=z['grid']
    assert m['hash']==MM['marian'] and grid.shape==(64999,32)
    assert np.array_equal(z['cols'],np.linspace(1,64999,32,dtype=np.int64))
    assert hashlib.sha256(grid.astype('<i4').tobytes()).hexdigest()==m['probe']['grid_hash']
    grid=grid.astype('i8')
    for row in read('packing.json'):
        k=row['min_grid']
        assert k==math.ceil(8192*row['error'])+1
        ok,_=greedy(grid,k)
        assert row['packed']==int(ok.sum()) and (row['packed']-1).bit_length()==row['lower_bits']
        if row['error']<=.05:
            assert row['lower_bits']==16 and sep(grid[ok],k)
        if k==10:assert np.array_equal(np.flatnonzero(ok),np.load(DATA/'probe_subset.npz')['rows'])
    print('Packed sets re-derived; independent separation test at .001, .01, .05 passed')
def routes():
    a=np.load(DATA/'routes.npz')
    info=read('gemma_probe.json')
    assert info['hash']==MM['gemma4']
    for key,o in info['inputs'].items():
        y=a[key]
        assert y.shape==(4096,8) and y.min()>=0 and y.max()<128
        assert hashlib.sha256(y.astype('u1').tobytes()).hexdigest()==o['rank_hash']
        assert np.all(np.diff(np.sort(y.astype(int),axis=1),axis=1)>0)
        assert len(np.unique(y))==o['unique_experts'] and o['float32_same_set_rate']==1
        assert o['torch_float64_prefix_residual']<3e-14 and o['min_score_gap']>0
        assert a[key+'_ids'].size==4096
    y=a['cn_test']
    un=read('confirmed_placement.json')
    base=read('placement.json')['layouts']
    branches=read('branch_proof.json')
    layouts=[un['layouts']['id'],un['layouts']['cn_test_optimal'],un['layouts']['cn_fit_optimal'],
             branches['layout'],base['balanced_fit']]
    for slot,(A,target) in enumerate(zip(layouts,(21018,6760,6777,19916,20042))):
        layout=np.array(A)
        assert np.all(np.bincount(layout,minlength=8)==16)
        o=metrics(y,layout)
        assert target==o['packets']==sum(len({A[v] for v in token}) for token in y)
        assert (o['peak_over_mean']<=1.25)==(slot>=3)
        print('layout',slot,'test',target,'peak',round(o['peak_over_mean'],6),'KiB',round(o['kib_per_token'],6))
    assert metrics(a['cn_fit'],np.array(layouts[2]))['packets']==6721
    assert round(metrics(a['code'],np.array(layouts[4]))['peak_over_mean'],3)==2.106
def numeric():
    # Recompute functional checks independently from saved numbers without
    # overwriting data. Modules only write JSON through this small save hook.
    import tiles,approx_examples as sample,common_task
    expected=read('common_task.json');current=common_task.run()
    assert expected.pop('max_float64_error')<1e-12 and current.pop('max_float64_error')<1e-12
    assert expected==current
    print('Common task: 128 exact integer constructions, real-valued samples and 4 complete streams passed.')
    def no_write(name,d):
        log=read(name)
        for k in log:
            if k!='max_abs_diff':assert log[k]==d[k]
        assert d['max_abs_diff']<1e-11
    tiles.json_save=no_write
    tiles.trial()
    for mode in ('random','corners','interior'):
        me=sample.stream(mode)
        assert me<9e-5 and abs(me-read('approx_examples.json')['max_abs_error'][mode])<1e-10
    assert sample.boundary()['largest_loss']<.25
    print(sample.codebook())
    assert (8444**(4096*128)).bit_length()==6838662 and (10000**(4096*128)).bit_length()==6966589
    print('Bit counts, recurrence, codebook and blocked products passed')
if __name__=='__main__':
    symbolic();records();timing();packing()
    have_routes = (DATA/'routes.npz').is_file()
    if have_routes:
        routes()
    else:
        print('SKIP routes and placements (local data/routes.npz required)')
    numeric()
    print('Offline audit complete. Use check_optimum.py and replay_cap.py for the placement proofs.' if have_routes
          else 'Public subset complete. Routing checks skipped.')
