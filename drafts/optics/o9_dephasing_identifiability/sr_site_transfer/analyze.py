"""Reproduce site-held-out readout audit on Barnes et al. Nat Commun 13,2779 (2022).
Dependencies Python, numpy, openpyxl. Existing 45kB XLSX sits here, or fetch it.
Data DOI https://doi.org/10.1038/s41467-022-29977-z ; processed, CC BY 4.0.
"""
import json,hashlib,io,sys
from pathlib import Path
from urllib.request import urlopen
import numpy as np
import openpyxl
d=Path(__file__).resolve().parent
u='https://pmc-oa-opendata.s3.amazonaws.com/PMC9120523.1/41467_2022_29977_MOESM3_ESM.xlsx'
p=d/'source_3_ESM.xlsx';raw=p.read_bytes() if p.exists() else urlopen(u,timeout=15).read(5000001)
assert len(raw)==45379
sha=hashlib.sha256(raw).hexdigest()
w=openpyxl.load_workbook(io.BytesIO(raw),data_only=True,read_only=True)
rows=list(w['Figure 3'].values); assert '3b' in rows[27][0] and 'compensated' in rows[27][0] and 'ms' in rows[30][0]
assert [int(i) for i in rows[29][1::2] if i is not None]==list(range(21))
# Published Figure 3b labels explicitly show 0,1,2 across first row; 3,4,5 second; ...
# "Decreasing artificial detuning" points right; paper says {0.7,1.0,1.3} kHz.
f=np.array([1.3,1.,.7]);sites={}
for site in range(21):
 i=1+2*site
 assert 'Population' in rows[30][i] and 'error' in rows[30][i+1]
 tab=np.array([(a[0],a[i]) for a in rows[31:] if len(a)>i and isinstance(a[0],(float,int)) and isinstance(a[i],(float,int))])
 assert len(np.unique(tab[:,0]))>=5 and np.all(np.isfinite(tab));sites[site]=tab
train=[i for i in sites if i%3!=(i//3)%3];test=[i for i in sites if i not in train]
assert len(train)==14 and len(test)==7
def feat(i,t,kind,sign=1):
 if kind=='flat':return np.ones((len(t),1))
 theta=2*np.pi*f[i%3]*t
 if kind=='design':theta=theta+sign*(i//3)*np.pi/3
 return np.column_stack((np.ones(len(t)),np.cos(theta),np.sin(theta)))
def group(i,kind):return i//3 if kind=='row' else i%3 if kind=='col' else 0
def fit(kind,sign=1):
 par={}
 for g in sorted(set(group(i,kind) for i in train)):
  ids=[i for i in train if group(i,kind)==g]
  X=np.vstack([feat(i,sites[i][:,0],kind,sign)/np.sqrt(len(sites[i])) for i in ids])
  y=np.concatenate([sites[i][:,1]/np.sqrt(len(sites[i])) for i in ids]); c,_,rk,_=np.linalg.lstsq(X,y,rcond=None)
  assert rk==X.shape[1];par[g]=c
 return {i:feat(i,t[:,0],kind,sign)@par[group(i,kind)] for i,t in sites.items()}
def mse(p,i):return float(np.mean((p[i]-sites[i][:,1])**2))
pred={k:fit(k) for k in ('flat','col','row')}
# Extra diagnostic only, not part of frozen primary spec; uniform phase increments across seven rows,
# sign selected by training error only. Not an author-asserted exact command sequence.
pc={s:fit('design',s) for s in (-1,1)}; s=min(pc,key=lambda a:sum(mse(pc[a],i) for i in train));pred['design_extra']=pc[s]
out={'paper':'Katrina Barnes et al., doi:10.1038/s41467-022-29977-z', 'source_url':u,'source_sha256':sha,'xlsx_bytes':len(raw),'train_site_ids':train,'heldout_site_ids':test,'time_ms_limits':[float(min(min(x[:,0]) for x in sites.values())),float(max(max(x[:,0]) for x in sites.values()))],'points_per_site':{str(i):len(sites[i]) for i in sites},'per_test_site_rmse':{str(i):{k:np.sqrt(mse(v,i)).item() for k,v in pred.items()} for i in test},'by_model':{k:{'mean_site_mse':float(np.mean([mse(v,i) for i in test])),'mean_site_mae':float(np.mean([np.mean(abs(v[i]-sites[i][:,1])) for i in test])),'preds_outside_0_1':int(sum(np.count_nonzero((v[i]<0)|(v[i]>1)) for i in test))} for k,v in pred.items()},'wins_row_vs':{k:int(sum(mse(pred['row'],i)<mse(v,i) for i in test)) for k,v in pred.items() if k!='row'},'exploratory_regular_phase_model_training_selected_sign':int(s)}
(d/'RESULTS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:out[k] for k in ('source_sha256','time_ms_limits','heldout_site_ids','by_model','wins_row_vs')}));print([len(sites[i]) for i in test])

