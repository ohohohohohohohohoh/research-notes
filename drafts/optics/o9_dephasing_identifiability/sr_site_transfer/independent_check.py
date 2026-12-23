"""Independent stdlib-only check: directly read worksheet XML; primary and design baseline.
Run from beside analyze.py/RESULTS.json, or pass path of the source file as argv[1].
No inference beyond this fixed table. Copyright source Barnes et al., CC BY 4.0.
"""
from pathlib import Path
import sys,zipfile,math,statistics,json,hashlib
from xml.etree import ElementTree as ET
d=Path(__file__).resolve().parent; raw=Path(sys.argv[1]) if len(sys.argv)>1 else d/'source_3_ESM.xlsx'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='3a10c0b60ee93d7831b33b2d36a94facdf40e55771f2ab2ec226d2d15fba0efe'
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def xcol(a):
 n=0
 for ch in a:
  if not ch.isalpha():break
  n=n*26+ord(ch)-64
 return n
with zipfile.ZipFile(raw) as archive:
 t=ET.fromstring(archive.read('xl/worksheets/sheet3.xml'))
tab=[]
for r in t.findall('.//'+ns+'row'):
 if int(r.get('r'))<32:continue
 vals={xcol(c.get('r')):float(c.findtext(ns+'v')) for c in r.findall(ns+'c') if c.get('t','n')=='n' and c.findtext(ns+'v') is not None}
 if len(vals)>=43:tab.append(vals)
assert len(tab)==21
# Direct loops and Gaussian elimination instead of the main script's lstsq.
allpos=list(range(21)); test={0,4,8,9,13,17,18}; train=set(allpos)-test; freq=(1.3,1,.7)
def fit(X,Y):
 n=len(X[0]); a=[[sum(x[i]*x[j] for x in X) for j in range(n)]+[sum(x[i]*y for x,y in zip(X,Y))] for i in range(n)]
 for j in range(n):
  i=max(range(j,n),key=lambda ii:abs(a[ii][j]));a[i],a[j]=a[j],a[i];s=a[j][j];assert abs(s)>1e-12;a[j]=[x/s for x in a[j]]
  for i in range(n):
   if i==j:continue
   s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[j])]
 return [r[-1] for r in a]
def model(which,sign=1):
 def gf(i):return i//3 if which=='row' else i%3 if which=='col' else 0
 def x(i,t):
  a=2*math.pi*freq[i%3]*t+(sign*(i//3)*math.pi/3 if which=='design_extra' else 0)
  return [1.] if which=='flat' else [1.,math.cos(a),math.sin(a)]
 B={}
 for g in {gf(i) for i in train}:
  obs=[(x(i,r[1]),r[2*i+2]) for i in train if gf(i)==g for r in tab];B[g]=fit(*zip(*obs))
 err={}
 for i in allpos:
  e=[sum(c*b for c,b in zip(x(i,r[1]),B[gf(i)]))-r[2*i+2] for r in tab];err[i]=statistics.mean(v*v for v in e)
 return err
res={}
for m in ('flat','col','row','design_extra'):
 E=min((model(m,s) for s in (-1,1)),key=lambda e:sum(e[i] for i in train)); res[m]=statistics.mean(E[i] for i in test)
ref=json.loads((d/'RESULTS.json').read_text())
for m,v in res.items():assert abs(v-ref['by_model'][m]['mean_site_mse'])<2e-14
print('Independent stdlib/XML mean squared errors:',res)

