# AI-assisted scientific reanalysis by Wenrui Ma. No hardware required.
# Source: I. Vorreiter et al., https://doi.org/10.5281/zenodo.21065931 (CC BY 4.0).
# Companion article: https://doi.org/10.1038/s41467-026-76231-x Fig 5b.
import urllib.request as u, struct,io,zlib,hashlib,json,binascii
from scipy.io import whosmat,loadmat
import numpy as np
base='https://zenodo.org/api/records/21065931/files/Main_and_Supplementary.zip/content'
def fetch(lo,hi):
 req=u.Request(base,headers={'Range':f'bytes={lo}-{hi}'})
 with u.urlopen(req,timeout=25) as r:
  if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {lo}-{hi}/6507869': raise ValueError((r.status,r.headers.get('Content-Range')))
  d=r.read(hi-lo+2)
 if len(d)!=hi-lo+1:raise ValueError('range length')
 return d
def member(lo,clen,name):
 raw=fetch(lo,lo+30+len(name)+clen-1)
 c=struct.unpack_from('<4s5H3I2H',raw);fn,ex=c[-2:]
 if ex!=0:raw=fetch(lo,lo+30+fn+ex+clen-1)
 assert c[0]==b'PK\x03\x04' and c[3]==8 and raw[30:30+fn].decode()==name
 plain=zlib.decompress(raw[30+fn+ex:],-15)
 assert len(plain)==2640 and binascii.crc32(plain)==c[6]
 return plain
members=[(1149729,2118,'Figure5/Figure5b_i.mat'),(1151899,2143,'Figure5/Figure5b_ii.mat')]

def run(b):
 obj=loadmat(io.BytesIO(b))
 assert {k for k in obj if not k.startswith('__')}=={'xvec','yvec'}
 x=np.asarray(obj['xvec'],dtype=float).ravel(); y=np.asarray(obj['yvec'],dtype=float).ravel()
 assert len(x)==len(y)
 OK=np.isfinite(x)&np.isfinite(y)
 tx=np.unique(x[OK]);yy=np.array([y[OK&(x==v)].mean() for v in tx]); assert len(tx)>=18 and (tx>=0).all() and ((yy>=0)&(yy<=1)).all()
 out={'n':len(x),'n_unique':len(tx),'n_finite':int(OK.sum()),'x_minmax':[tx.min(),tx.max()],'splits':[]}
 for k in [2*len(tx)//3,len(tx)//2]:
  tr=tx[:k]; va=tx[k:]; yt=yy[:k]; yv=yy[k:];span=np.ptp(tr)
  Ts=np.geomspace(max(np.diff(tr).min()/2,1e-6*span),10*span,301)
  sig=lambda z,A,T,p,off:off+A*np.exp(-np.power(z/T,p))
  def fit(ps):
   best=None
   for p in ps:
    for T in Ts:
     phi=np.exp(-np.power(tr/T,p));D=np.column_stack((np.ones(k),phi));(off,A),*_=np.linalg.lstsq(D,yt,rcond=None)
     rss=np.sum((yt-D@np.array([off,A]))**2)
     if best is None or rss<best[0]:best=(rss,off,A,T,p)
   rss,off,A,T,p=best; pred=sig(va,A,T,p,off)
   return {'b':off,'A':A,'T':T,'p':p,'train_mse':rss/k,'test_mse':np.mean(np.square(pred-yv)),'test_prediction_minmax':[min(pred),max(pred)],'outside':int(((pred<0)|(pred>1)).sum())}
  a=fit([1.]); z=fit([.5,1.,1.5,2.,3.])
  mean=np.mean((yt.mean()-yv)**2);last=np.mean((yt[-1]-yv)**2)
  out['splits'].append(dict(n_train=k,n_test=len(va),train_x_max=max(tr),holdout_x_min=min(va),delay_sum_fraction=sum(tr)/sum(tx),mono=a,flex=z,mean_test_mse=mean,last_test_mse=last,relative_reduction_vs_mono=1-z['test_mse']/a['test_mse'],relative_reduction_vs_mean=1-z['test_mse']/mean,relative_reduction_vs_last=1-z['test_mse']/last))
 return out
results=[]
for m in members:
 b=member(*m); results.append({'member':m[-1],'sha256':hashlib.sha256(b).hexdigest(),'result':run(b)})
print(json.dumps(results,ensure_ascii=True,allow_nan=False))
