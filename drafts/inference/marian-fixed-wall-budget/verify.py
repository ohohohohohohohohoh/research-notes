from pathlib import Path
import csv,json,hashlib,statistics,itertools,math
from collections import defaultdict
import sys
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
s=json.loads((r/'summary.json').read_text()); p=json.loads((r/'protocol.json').read_text())
raw=list(csv.DictReader((r/'raw.csv').open())); cols=('prefill_event_ms','decode_event_ms','joint_host_ms')
groups=defaultdict(list); ev=defaultdict(list); late=0
for row in raw:
 shape=(int(row['batch']),int(row['length']))
 if row['stage']=='evaluation': ev[shape].append([float(row[c]) for c in cols]);continue
 ok=row['within_budget']=='True'
 assert ok==(float(row['finished_s_from_arm_start'])<=p['budget_s'])
 if not ok: late+=1;continue
 groups[(int(row['seed']),row['method'],shape)].append([float(row[c]) for c in cols])
ref={k:[statistics.median(vv) for vv in zip(*a)] for k,a in ev.items()}
lab={k:[statistics.median(vv) for vv in zip(*a)] for k,a in groups.items()}
assert all(len(a)==3 for a in groups.values()) and all(len(a)==7 for a in ev.values())
assert len(ref)==24 and not (set(ref)&{s0 for seed,m,s0 in lab})
pr=list(csv.DictReader((r/'predictions.csv').open())); assert len(pr)==144
out=defaultdict(list)
for a in s['arms']:
 seed,m=a['seed'],a['method']
 train=[k for k in lab if k[:2]==(seed,m)]
 assert len(train)==a['accepted']
 vals=[]
 for sh,truth in ref.items():
  # Equivalent distances can be ordered differently under algebraically equivalent formulae on symmetric grids.
  # Validate recorded predictions and errors, with original tie-break encoded by original norm/scaling.
  def same_d(k): return math.dist((math.log2(sh[0])/3,(math.log2(sh[1])-4)/4),(math.log2(k[2][0])/3,(math.log2(k[2][1])-4)/4))
  nn=sorted(train,key=same_d)[:3];ws=[1/same_d(k) for k in nn]
  y=[sum(w*lab[k][j] for w,k in zip(ws,nn))/sum(ws) for j in range(3)]
  rr=next(q for q in pr if (int(q['seed']),q['method'],int(q['batch']),int(q['length']))==(seed,m,*sh))
  assert max(abs(float(rr['pred_'+key])-v) for key,v in zip(['prefill','decode','host'],y))<1e-8
  vals.append([abs(x-y0) for x,y0 in zip(y,truth)])
 mae=[statistics.mean(vv) for vv in zip(*vals)];assert max(abs(x-y0) for x,y0 in zip(mae,a['mae_ms']))<1e-8
 out[m].append(mae)
for k,vals in out.items(): assert max(abs(statistics.mean(v)-t) for v,t in zip(zip(*vals),s['mean_mae'][k]))<1e-8
for file,h in s['hashes'].items():assert hashlib.sha256((r/file).read_bytes()).hexdigest()==h
print(f'PASS: {len(raw)} repeats, {len(ref)} held-out shapes, 144 complete predictions, six MAEs reconstructed, {late//3} late shapes excluded, file hashes match')

