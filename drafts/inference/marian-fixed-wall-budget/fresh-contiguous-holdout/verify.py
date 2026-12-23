"""Independent CPU-only check. No GPU, PyTorch, numpy, or model required."""
from pathlib import Path
from collections import defaultdict
import csv,json,math,statistics as st,hashlib,random
root=Path(__file__).resolve().parent
p=json.loads((root/'protocol.json').read_text()); sm=json.loads((root/'summary.json').read_text())
rows=list(csv.DictReader((root/'raw.csv').open(encoding='utf8')))
pr=list(csv.DictReader((root/'predictions.csv').open(encoding='utf8')))
assert p['seeds']==[1703,1721,1753] and p['budget_s']==1.5 and p['fixed_count']==20 and p['query_repeats']==3 and p['test_repeats']==7
batches=[1,2,4,8];lens=list(range(20,253,8))
test={(b,l) for b in batches for l in (108,116,124,132,140)};pool=[(b,l) for b in batches for l in lens if (b,l) not in test]
old={(b,l) for b in batches for l in range(16,257,8)}
assert len(pool)==100 and len(test)==20 and not (set(pool)|test)&old
groups=defaultdict(lambda:defaultdict(list)); keys=['prefill_event_ms','decode_event_ms','joint_host_ms']
for r in rows:
 s=(int(r['batch']),int(r['length'])); vals=tuple(float(r[k]) for k in keys);assert all(x>0 and math.isfinite(x) for x in vals)
 groups[(r['stage'],int(r['seed']),r['method'])][s].append((int(r['repeat']),float(r['finished_s_from_arm_start']),r['within_budget']=='True',vals))
expected={('train',seed,a) for seed in p['seeds'] for a in ['random','coverage']}|{('evaluation',0,'reference')}
assert set(groups)==expected
ref=groups['evaluation',0,'reference'];assert set(ref)==test
def med(records):return [st.median(x[3][t] for x in records) for t in range(3)]
def xy(s):return (math.log2(s[0])/3,(math.log2(s[1])-4)/4)
def d(s,t):return math.dist(xy(s),xy(t))
def close(a,b):assert math.isclose(a,b,abs_tol=1e-9,rel_tol=1e-9),(a,b)
gt={s:med(recs) for s,recs in ref.items()};assert all([x[0] for x in recs]==list(range(7)) for recs in ref.values())
predmap={(int(r['seed']),r['method'],r['metric'],(int(r['batch']),int(r['length']))):[float(r[x]) for x in ('pred_prefill','pred_decode','pred_host','ref_prefill','ref_decode','ref_host')] for r in pr}
assert len(predmap)==len(pr)==240
scores=defaultdict(list); lines=[]
for seed in p['seeds']:
 for a in ('random','coverage'):
  groups_arm=groups['train',seed,a]; order=list(groups_arm); assert len(order)>=20 and set(order)<=set(pool) and order[0]==(2,92)
  shuffled=pool.copy();random.Random(seed).shuffle(shuffled);prev=[];elapsed=[];ontime=[]
  for s,recs in groups_arm.items():
   assert [x[0] for x in recs]==[0,1,2];t=recs[0][1];ok=t<=1.5
   assert all(x[1]==t and x[2]==ok for x in recs) and (not elapsed or t>elapsed[-1])
   if not prev: expected=(2,92)
   elif a=='random':expected=next(x for x in shuffled if x not in prev)
   else:expected=max((x for x in shuffled if x not in prev),key=lambda x:min(d(x,k) for k in prev))
   assert s==expected
   prev.append(s);elapsed.append(t);ontime.append(ok)
  for metric,subset in [('equal_count',order[:20]),('equal_wall',[s for s,ok in zip(order,ontime) if ok])]:
   arm=next(r for r in sm['arms'] if (r['seed'],r['method'],r['metric'])==(seed,a,metric))
   assert arm['accepted']==len(subset) and arm['post_deadline_labels']==sum(not ok for ok in ontime)
   close(arm['prefix_end_s'],elapsed[len(subset)-1]);assert arm['total_acquisition_s']>=elapsed[-1]
   err=[[] for _ in keys]
   for s,truth in gt.items():
    neighbors=sorted(subset,key=lambda k:d(s,k))[:3]; weights=[1/d(k,s) for k in neighbors]; labels=[med(groups_arm[k]) for k in neighbors]
    vp=[sum(w*lab[i] for w,lab in zip(weights,labels))/sum(weights) for i in range(3)]
    for i,(v,u) in enumerate(zip(vp,truth)):err[i].append(abs(v-u))
    for v,u in zip(vp+truth,predmap[seed,a,metric,s]):close(v,u)
   mae=list(map(st.mean,err));scores[metric,a].append(mae)
   for u,v in zip(arm['mae_ms'],mae):close(u,v)
   lines.append((seed,a,metric,len(subset),round(elapsed[len(subset)-1],4),round(arm['total_acquisition_s'],4),arm['post_deadline_labels'],[round(x,5) for x in mae]))
for (metric,a),vs in scores.items():
 for i in range(3):close(st.mean(v[i] for v in vs),sm['mean_mae'][metric][a][i])
for f,v in sm['hashes'].items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==v
print('PASS: 20-test/100-pool/old disjoint; selection sequence, repeats, 3 seeds, late exclusion, 240 predictions and 12x3 scores independently checked. Raw repeats:',len(rows))
for l in lines:print(*l)
print('Time(s)/peak reserved(MiB):',sm['environment']['elapsed_s'],sm['environment']['memory_reserved_peak_MiB'])

