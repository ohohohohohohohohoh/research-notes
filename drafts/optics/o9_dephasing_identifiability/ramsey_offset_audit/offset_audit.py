"""Independent offset-ablation; Python 3, NumPy. No raw data are redistributed."""
import argparse, csv, hashlib, json, statistics as st, math, sys
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np
SHA = "197424d048c612e5ab8605129a45a46108153758af257ae5b1b63c6436291711"
URL = "https://raw.githubusercontent.com/thmolena/Matrix-Free-Learning-from-Quantum-Measurements/9895bfe2fcc7e2d140253f1f4b8526a08476e2c0/code/src/ctpcpinn/data/ramsey_zenodo15797402.csv"
parser=argparse.ArgumentParser()
parser.add_argument("input",type=Path)
parser.add_argument("output",type=Path,help="existing directory")
a=parser.parse_args()
assert hashlib.sha256(a.input.read_bytes()).hexdigest()==SHA
groups=defaultdict(list)
with a.input.open(newline="") as fh:
 for r in csv.DictReader(fh): groups[int(r['trace_id'])].append(r)
assert len(groups)==177 and sum(map(len,groups.values()))==40787
excluded=Counter(); out=[]
for tid, rows in sorted(groups.items()):
 r=rows[0]; step=int(r['phase_step_deg'])
 ids=np.array([int(x['phase_index']) for x in rows])
 if step not in (1,2) or abs(len(rows)-360//step)>1 or not np.array_equal(ids,np.arange(len(ids))):
  excluded['scan length or grid outside frozen rule']+=1;continue
 assert all(float(x['phase_deg'])==i*step and int(x['phase_step_deg'])==step and x['state']==r['state'] for i,x in enumerate(rows))
 y=np.array([float(x['excitation_probability']) for x in rows])
 if np.any(~np.isfinite(y)) or np.any((y<0)|(y>1)):
  excluded['non-finite or probability out of bounds']+=1;continue
 phi=np.deg2rad(ids*step)
 test=ids%4==1;tr=~test
 for K in [1,10]:
  X=np.column_stack([z for k in range(1,K+1) for z in (np.cos(k*phi),np.sin(k*phi))])
  Xf=np.column_stack([np.ones(len(X)),X])
  b,*_=np.linalg.lstsq(X[tr],y[tr]-0.5,rcond=None)
  bf,*_=np.linalg.lstsq(Xf[tr],y[tr],rcond=None)
  assert np.linalg.matrix_rank(Xf[tr])==Xf.shape[1]
  pred=.5+X[test]@b; pred_f=Xf[test]@bf
  e=float(np.mean((pred-y[test])**2));ef=float(np.mean((pred_f-y[test])**2))
  out.append(dict(trace_id=tid,state=r['state'],delay_ms=float(r['delay_ms']),phase_step_deg=step,K=K,n=len(rows),n_test=int(test.sum()),offset_hat=float(bf[0]),fixed_mse=e,free_mse=ef,delta_fixed_minus_free=e-ef))
s={'source_csv_sha256':SHA,'input_traces':len(groups),'input_rows':sum(map(len,groups.values())),'eligibility_exclusions':dict(excluded),'numpy':np.__version__,'python':sys.version.split()[0],'metrics':{}}
for K in (1,10):
 o=[r for r in out if r['K']==K]
 med=lambda key:st.median(r[key] for r in o)
 mean=lambda key:st.fmean(r[key] for r in o)
 s['metrics'][K]=dict(n_traces=len(o),n_test=sum(r['n_test'] for r in o),states=dict(Counter(r['state'] for r in o)),median_mse_fixed=med('fixed_mse'),median_mse_free=med('free_mse'),median_paired_delta=med('delta_fixed_minus_free'),mean_mse_fixed=mean('fixed_mse'),mean_mse_free=mean('free_mse'),free_lower=sum(r['free_mse']<r['fixed_mse'] for r in o),ties=sum(r['free_mse']==r['fixed_mse'] for r in o),median_offset=med('offset_hat'))
with (a.output/'per_scan_derived.csv').open('w',newline='') as fh:
 w=csv.DictWriter(fh,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
(a.output/'summary.json').write_text(json.dumps(s,indent=2)+'\n')
print(json.dumps(s,indent=2))

