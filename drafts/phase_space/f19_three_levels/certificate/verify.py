"""Verify the three-quarter bound. See README.md for build instructions."""
from pathlib import Path
from ctypes import CDLL,c_int,c_void_p,c_int64,c_uint64,POINTER
from collections import Counter,defaultdict
from itertools import product
from math import isqrt
from fractions import Fraction as F
import argparse,sys,hashlib,json,concurrent.futures
from weights import require,gauss_table,angular

ROOT=Path(__file__).resolve().parent
U=2048
S=1<<104                     # 2^(60+44) for support, 2^(66+38) for integration
TARGET=F(3,4)
SIGNS=list(product((-1,1),repeat=3))
VEC=(c_int64*6)
VAR=(c_int64*3)
AXES=((2,4,5),(0,4,5),(2,0,1))
MASS=(1,1,1,1,2,2)
def coeff(c,p):
    b,x,y=p
    return ((U,0,b,0,x,y),(b,0,U,0,x,y),(x,y,b,0,U,0))[c]

def read_tree(txt):
    words=iter(txt.split())
    leaves=[]
    branches=0
    def visit(c,p,h,path):
        nonlocal branches
        word=next(words,None)
        require(word,'incomplete tree '+path)
        if word=='S':
            require(h>=2,'subdivision too deep')
            branches+=1
            for k,sign in enumerate(SIGNS):
                visit(c,tuple(x+t*(h//2) for x,t in zip(p,sign)),h//2,path+str(k))
            return
        b,x,y=p
        if word=='V':
            require(c==0 and 16*(b+h)<=U and
                    256**2*((abs(x)+h)**2+(y+h)**2)<=U**2,'vacuum '+path)
        else:
            require(word[0] in 'LM' and len(word)>1 and
                    abs(int(word[1:])) in (2,4,8,16,32),'leaf tag '+path)
            require(word[0]!='M' or c==0,'midpoint domain')
        leaves.append((c,p,h,word,path))
    for c in range(3):
        for side,x in enumerate((-1024,1024)):
            visit(c,(1024,x,1024),1024,str(c)+str(side)+'.')
    require(next(words,None) is None,'extra token')
    require(len(leaves)==6+7*branches,'tree size')
    return leaves,branches

def int128(a,i=0):
    x=int(a[2*i])+(int(a[2*i+1])<<64)
    return x if x<(1<<127) else x-(1<<128)

def table(rows):
    return (c_int64*(18*len(rows)))(*(x for r in rows for x in r))

def backend(path):
    lib=CDLL(str(path))
    arr=POINTER(c_int64)
    lib.newgrid.argtypes=[c_int,arr,arr]
    lib.newgrid.restype=c_void_p
    lib.release.argtypes=[c_void_p]
    lib.release.restype=None
    for f in (lib.support,lib.numerator):
        f.argtypes=[c_void_p,arr]+([arr] if f==lib.numerator else [])+[POINTER(c_uint64)]
        f.restype=None
    return lib

def lower_norm(x2):
    return F(isqrt(x2*S*S),U*S)

def midpoint(p,h):
    # chart 0. Exact square ranges give a lower bound for |2c-b^2|.
    b,x,y=p
    re=max(0,2*(x-h)*U-(b+h)**2,(b-h)**2-2*(x+h)*U)
    im=2*(y-h)*U
    j0=F(isqrt((re**2+im**2)*S*S),S*U**2)
    c2min=max(0,abs(x)-h)**2+(y-h)**2
    c2max=(abs(x)+h)**2+(y+h)**2
    j=max(j0,F(177,100)*F(b-h,U)*lower_norm(c2min),F(2*c2min,U**2))
    return j*j/(4*(1+F((b+h)**2+4*c2max,U**2)+j))

def block(job):
    dll,mode,leaves,target=job
    lib=backend(dll)
    d=abs(mode)
    r=table(gauss_table(d,mode<0))
    t=table(angular(d)) if mode<0 else r
    grid=lib.newgrid(mode,r,t)
    cache={}
    result=[]
    try:
        for chart,p,h,word,path in leaves:
            axes=AXES[chart]
            var=tuple(h*h*sum(int(j//2==i) for j in axes) for i in range(3))
            if word[0]=='L':
                z=(c_uint64*18)()
                lib.support(grid,VEC(*coeff(chart,p)),z)
                base=[int128(z,k)*(-1 if k%2 else 1) for k in range(6)]
                err=[int128(z,6+k//2) for k in range(6)]
                require(min(err)>=0,'phase error')
                penalty=h*h*sum(max(0,(abs(base[j])+err[j])**2-S*S*MASS[j]) for j in axes)
            else:
                db=midpoint(p,h)
            best=None
            for i,sign in enumerate(SIGNS):
                vertex=tuple(x+h*t for x,t in zip(p,sign))
                a=coeff(chart,vertex)
                key=(a,var)
                if key not in cache:
                    out=(c_uint64*2)()
                    lib.numerator(grid,VEC(*a),VAR(*var),out)
                    n=int128(out)
                    require(n>=0,'negative integral')
                    # Omitted region is contained in r>=8. Factor 2 included.
                    bb=a[2]**2+a[3]**2
                    cc=a[4]**2+a[5]**2
                    u=2*bb+528*cc+var[0]+66*var[1]+4362*var[2]
                    cache[key]=2*(F(n,S)+F(1267*u,10**17*U**2))
                if word[0]=='L':
                    val=max(0,abs(sum(u*v for u,v in zip(a,base)))-sum(abs(u)*v for u,v in zip(a,err)))
                    mass=sum(x*x*m for x,m in zip(a,MASS))
                    db=F(val*val-S*S*mass-penalty,U**2*S*S)
                gap=target*db-cache[key]
                if best is None or gap<best[0]: best=gap,i
            result.append((path,best[0],best[1],word))
    finally:
        lib.release(grid)
    return result

def replay(txt,dll,jobs,save):
    leaves,branches=read_tree(txt)
    target=TARGET
    groups=defaultdict(list)
    for row in leaves:
        if len(row[3])>1: groups[int(row[3][1:])].append(row)
    print('tree',branches,'internal',len(leaves),'leaves',flush=True)
    order=[]
    for mode,rows in groups.items():
        size={-32:600,-16:2000,-8:3500}.get(mode,9000)
        for k in range(0,len(rows),size):
            order.append((dll,mode,rows[k:k+size],target))
    order.sort(key=lambda row:-len(row[2])*row[1]**2*(1 if row[1]<0 else 8))
    results={}
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as pool:
        pending=[pool.submit(block,j) for j in order]
        for fut in concurrent.futures.as_completed(pending):
            batch=fut.result()
            print('mesh',batch[0][-1][1:],'size',len(batch),'min',float(min(r[1] for r in batch)),flush=True)
            for path,gap,k,word in batch:
                require(path not in results,'duplicate')
                results[path]=(gap,k,word)
    require(set(results)=={r[-1] for r in leaves if len(r[3])>1},'missing checks')
    fails=[k for k,v in sorted(results.items()) if v[0]<=0]
    summary={'target':str(target),'tree_sha256':hashlib.sha256(txt.encode('ascii')).hexdigest(),'branches':branches,
             'leaves':len(leaves),'ordinary_vertices':8*len(results),'failed_leaves':fails,
             'by_chart':{},'minima':{}}
    for chart in range(3):
        subset=[r for r in leaves if r[0]==chart]
        summary['by_chart'][chart]=dict(Counter(r[3][0] for r in subset))
        summary['by_chart'][chart]['max_depth']=max(len(r[4])-3 for r in subset)
        for tag in 'LM':
            vals=[(v[0],k,v[1],v[2]) for k,v in results.items() if int(k[0])==chart and v[2][0]==tag]
            if not vals:continue
            g,k,i,m=min(vals)
            summary['minima'][str(chart)+tag]={'path':k,'vertex':i,'test':m,'gap':str(g),'approx':float(g)}
    lines=['path,test,vertex,gap_numerator,gap_denominator']
    for k,(g,i,w) in sorted(results.items()):
        lines.append(f'{k},{w},{i},{g.numerator},{g.denominator}')
    save.mkdir(parents=True,exist_ok=True)
    (save/'margins.csv').write_text('\n'.join(lines)+'\n',encoding='ascii')
    (save/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='ascii')
    print(json.dumps(summary,indent=2),flush=True)
    require(not fails,'one or more leaves failed')
    print('PASS: all vertex gaps are strictly positive. Analytic lemmas needed:', 'V only')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--simple',action='store_true',required=True,help='verify the direct 3/4 certificate')
    ap.add_argument('--lib',type=Path,default=ROOT/('kernel.dll' if sys.platform=='win32' else 'kernel.so'))
    ap.add_argument('--save',type=Path,default=ROOT/'run')
    ap.add_argument('--tree',type=Path)
    a=ap.parse_args()
    tree=a.tree or ROOT/'direct.txt'
    replay(tree.read_text('ascii'),a.lib.resolve(),a.jobs,a.save)
