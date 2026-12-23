# Offline real-model latency profiling; use explicit input and output directories.
from pathlib import Path
import os, sys, random, math, time, hashlib, json, csv, platform, statistics as st
from datetime import datetime, timezone
os.environ.update(HF_HUB_OFFLINE="1",HF_HUB_DISABLE_PROGRESS_BARS="1",TRANSFORMERS_OFFLINE="1")
import numpy as np,torch,transformers
from transformers import MarianConfig,MarianMTModel,GenerationConfig
import argparse
parser=argparse.ArgumentParser(description='Offline Marian fixed-budget latency sampler')
parser.add_argument('--config-dir',required=True,type=Path)
parser.add_argument('--weights-dir',required=True,type=Path)
parser.add_argument('--format',choices=['bin','safe'],default='bin')
parser.add_argument('--out',required=True,type=Path)
args=parser.parse_args()
HERE=args.out
if HERE.exists() and (not HERE.is_dir() or any(HERE.iterdir())): raise RuntimeError('Non-overwrite: specify a new or empty output folder.')
HERE.mkdir(parents=True,exist_ok=True)
PROTOCOL={'model':'Helsinki-NLP/opus-mt-en-zh','model_type':'MarianMT real 77.9M parameter encoder-decoder, synthetic token-id workload, offline and batch isolated','cfg_rev':'408d9bc410a388e1d9aef112a2daba955b945255','weights_rev':'68e1208cb5c05563fa24b83785b660c65ba7b047','budget_s':1.5,'seeds':[1703,1721,1753],'split_seed':642035,'lengths':list(range(20,253,8)),'batches':[1,2,4,8],'holdout_lengths':[108,116,124,132,140],'fixed_count':20,'common_anchor':[2,92],'query_repeats':3,'test_repeats':7,'primary':'equally weighted held-out MAE of CUDA event interval from input-ready to first decoder logits. Secondary: cached next decode and joint synchronized CPU wall; no sampling/search endpoint or tokenizer included. Inputs are synthetic token IDs. GPU elapsed intervals may include CPU dispatch stalls.','selection':'common central anchor (2,92), then random permutation or greedy maximin over normalized log2 batch and log2 length; seeded tie breaks. Complete labels only before budget. Deadline tested after synchronized measurement; last non-interruptible point reported, excluded if late. Twenty held-out shapes for all six arms. Second prespecified equal-count estimate takes first 20 completed labels, including anchor. Keep collecting only if necessary for that estimate; never count late labels in budget estimate.','prediction':'same inverse distance weighted 3NN. Arm order random/coverage, coverage/random, random/coverage. Scrambled separate reference pass after collection.'}
def save(name,x): (HERE/name).write_text(json.dumps(x,indent=2,allow_nan=False),encoding='utf-8')
save('protocol.json',PROTOCOL)
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
budget=PROTOCOL['budget_s']; t0=time.perf_counter()
torch.set_num_threads(1); torch.cuda.set_per_process_memory_fraction(.43,device=0)
torch.manual_seed(330805)
cfg=args.config_dir; w=args.weights_dir
weightfile=w/('model.safetensors' if args.format=='safe' else 'pytorch_model.bin')
expected={'safe':'2faa8895e5a0427c2ff8b9b692b1198975964d8143bb84f55193587ab62314f2','bin':'69a1d6ec829cee349360b3b677ac0aa99a7d88822d1a6578370029efffdca3f5'}
assert sha(weightfile)==expected[args.format], 'Unexpected weight bytes'
assert sha(cfg/'config.json')=='bcae8ed74fed77fb51c58462b62397fee6b1a1a34aece79183a0dd02ad329e71', 'Unexpected model config'
c=MarianConfig.from_pretrained(str(cfg),local_files_only=True)
g=GenerationConfig.from_pretrained(str(cfg),local_files_only=True)
m=MarianMTModel.from_pretrained(str(w),config=c,generation_config=g,local_files_only=True,use_safetensors=(args.format=='safe'),dtype=torch.float16)
if args.format=='bin':
 # The .bin explicitly carries two equal embedding aliases. Transformers 5.2
 # loads these as separate tensors; restore the measured safetensors tying.
 for emb in (m.model.encoder.embed_tokens,m.model.decoder.embed_tokens):
  assert torch.equal(emb.weight,m.model.shared.weight)
  emb.weight=m.model.shared.weight
m=m.to('cuda').eval()
torch.cuda.synchronize()
assert sum(x.numel() for x in m.parameters())==77943296
gpu=torch.cuda.get_device_properties(0)
meta={'start_utc':datetime.now(timezone.utc).isoformat(),'torch':torch.__version__,'transformers':transformers.__version__,'numpy':np.__version__,'python':sys.version.split()[0],'device':gpu.name,'gpu_bytes':gpu.total_memory,'runtime':torch.version.cuda,'params':sum(x.numel() for x in m.parameters()),'weights_sha256':sha(weightfile),'config_sha256':sha(cfg/'config.json'),'protocol_sha256':sha(HERE/'protocol.json'),'code_sha256':sha(Path(__file__)),'model_load_s':time.perf_counter()-t0}
batches=PROTOCOL['batches']; lens=PROTOCOL['lengths']; r=random.Random(PROTOCOL['split_seed'])
hold=[]; anchor=(2,92)
for b in batches: hold.extend((b,l) for l in PROTOCOL['holdout_lengths'])
pool=[(b,l) for b in batches for l in lens if (b,l) not in hold]
assert len(set(hold))==20 and len(pool)==100
def xy(s): return (math.log2(s[0])/3,(math.log2(s[1])-4)/4)
def dist(s,t): return math.dist(xy(s),xy(t))
# Generated offline on CPU from a fixed seed; inputs are ready on GPU before collection clock starts.
# An actual acquisition includes indexing, selection and timing runs but not model loading/common setup.
inputs={}
for b in batches:
 for l in lens:
  ri=torch.Generator().manual_seed(431000+b*1000+l)
  x=torch.randint(3,c.vocab_size-2,(b,l),generator=ri).to('cuda');x[:,-1]=c.eos_token_id
  inputs[(b,l)]=(x, torch.ones_like(x),torch.full((b,1),c.decoder_start_token_id,device='cuda',dtype=torch.long))
torch.cuda.synchronize()
@torch.inference_mode()
def query(s,k):
 x,mask,dc=inputs[s]; rows=[]
 for j in range(k):
  e0,e1,e2,e3=[torch.cuda.Event(enable_timing=True) for _ in range(4)]
  t=time.perf_counter()
  e0.record(); a=m(input_ids=x,attention_mask=mask,decoder_input_ids=dc,use_cache=True); e1.record()
  n=a.logits[:,-1,:].argmax(dim=-1,keepdim=True)
  e2.record(); out=m(encoder_outputs=(a.encoder_last_hidden_state,),attention_mask=mask,decoder_input_ids=n,past_key_values=a.past_key_values,use_cache=True);e3.record()
  e3.synchronize(); host=(time.perf_counter()-t)*1000
  rows.append([float(e0.elapsed_time(e1)),float(e2.elapsed_time(e3)),host])
  del a,out,n
 return rows
# Warmup distinct from test labels, discarded.
for s in [(1,20),(2,92),(4,164),(8,252)]: query(s,3)
raw=[];arms=[]
def add(s,k,stage,seed,method,lab,lat,ok):
 for j,v in enumerate(lab):
  raw.append([stage,seed,method,s[0],s[1],j,*v,lat,ok])
for ii,seed in enumerate(PROTOCOL['seeds']):
 for mth in (['random','coverage'] if ii%2==0 else ['coverage','random']):
  R=random.Random(seed); order=pool.copy(); R.shuffle(order); seen=[]; labels=[]; over=0.0;start=time.perf_counter()
  while len(seen)<len(pool) and (len(seen)<20 or time.perf_counter()-start<budget):
   if not seen:s=anchor
   elif mth=='random':s=next(p for p in order if p not in seen)
   else:s=max((p for p in order if p not in seen),key=lambda p:min(dist(p,z) for z in seen))
   if len(seen)>=20 and time.perf_counter()-start>=budget: break
   vals=query(s,3)
   spent=time.perf_counter()-start; ok=spent<=budget
   add(s,3,'train',seed,mth,vals,spent,ok)
   if not ok:over=spent-budget
   seen.append(s);labels.append(np.median(vals,axis=0).tolist())
  elapsed=time.perf_counter()-start
  records=[z for z in raw if z[0]=='train' and z[1]==seed and z[2]==mth and z[5]==0]
  nwall=sum(z[-1] for z in records); assert len(seen)>=20 and 3<=nwall<=len(seen)
  for metric,n in [('equal_wall',nwall),('equal_count',20)]:
   arms.append(dict(seed=seed,method=mth,metric=metric,accepted=n,prefix_end_s=records[n-1][-2],total_acquisition_s=elapsed,post_deadline_labels=sum(not z[-1] for z in records),late_query_s=over,shape=seen[:n],label=labels[:n]))
  print('COLLECT',mth,seed,len(seen),'finished',round(elapsed,4),flush=True)
assert all(a['accepted']>0 for a in arms)
r.shuffle(hold);refs={}
for s in hold:
 vals=query(s,7);add(s,7,'evaluation',0,'reference',vals,0,True);refs[s]=np.median(vals,axis=0)
predrows=[]
for a in arms:
 errs=[]
 for s in hold:
  sh=a['shape']; ids=sorted(range(len(sh)),key=lambda j:dist(s,sh[j]))[:3]
  wt=[1/max(dist(s,sh[j]),1e-9) for j in ids]
  p=np.average([a['label'][j] for j in ids],axis=0,weights=wt); gt=refs[s]; errs.append(np.abs(p-gt))
  predrows.append([a['seed'],a['method'],a['metric'],*s,*p.tolist(),*gt.tolist()])
 a['mae_ms']=np.mean(errs,axis=0).tolist()
def writecsv(name,head,tab):
 with (HERE/name).open('w',newline='',encoding='utf8') as f:
  wri=csv.writer(f);wri.writerow(head);wri.writerows(tab)
writecsv('raw.csv',['stage','seed','method','batch','length','repeat','prefill_event_ms','decode_event_ms','joint_host_ms','finished_s_from_arm_start','within_budget'],raw)
writecsv('predictions.csv',['seed','method','metric','batch','length','pred_prefill','pred_decode','pred_host','ref_prefill','ref_decode','ref_host'],predrows)
meta.update(memory_alloc_peak_MiB=torch.cuda.max_memory_allocated()/2**20,memory_reserved_peak_MiB=torch.cuda.max_memory_reserved()/2**20,elapsed_s=time.perf_counter()-t0)
assert meta['memory_reserved_peak_MiB']<4096
assert all(row[9]<=budget for row in raw if row[0]=='train' and row[10])
assert len(predrows)==240
assert all(np.min(np.asarray(v))>0 for v in refs.values())
summary={'environment':meta,'arms':[{k:v for k,v in a.items() if k not in ('shape','label')} for a in arms],'heldout':len(hold),'train_pool':len(pool),'raw_repeats':len(raw),'first_holdout':[list(hold[0]),refs[hold[0]].tolist()],'mean_mae':{m:{k:np.mean([a['mae_ms'] for a in arms if a['method']==k and a['metric']==m],axis=0).tolist() for k in ('coverage','random')} for m in ('equal_wall','equal_count')},'hashes':{f:sha(Path(__file__) if f=='run.py' else HERE/f) for f in ('raw.csv','predictions.csv','protocol.json','run.py')}}
save('summary.json',summary); print('RESULT',json.dumps(summary['mean_mae']),flush=True)

