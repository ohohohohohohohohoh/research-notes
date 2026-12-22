"""Diagnostic tests. Core verification is verify.py plus the analytic argument."""
import sys,ctypes as ct
from pathlib import Path
from math import comb
from itertools import product
from verify import ROOT,backend,table,read_tree
from weights import gauss_table,angular,require
L=ct.c_int64
class Pair(ct.Structure):
    _fields_=[('a',L),('b',L)]
class Coef(ct.Structure):
    _fields_=[('p',L*9),('wt',Pair)]
class Cell(ct.Structure):
    _fields_=[('lo',L*9),('hi',L*9),('peak',L*5),('v',Coef*25)]
class Grid(ct.Structure):
    _fields_=[('count',ct.c_int),('polar',ct.c_int),('m',ct.POINTER(L*6)),('cells',ct.POINTER(Cell))]

def reject(t):
    try: read_tree(t)
    except (ArithmeticError,ValueError): return
    raise AssertionError('invalid tree was accepted')

def test(lib):
    text=(ROOT/'direct.txt').read_text('ascii')
    tokens=text.split()
    for t in [tokens[1:],tokens[:-1],tokens+['V'],['V']+tokens[1:],
              ['P']+tokens[1:],['S']*12+tokens,['L0']+tokens,['Z']+tokens]:
        reject(' '.join(t))
    print('8 malformed/misplaced-leaf tests rejected')
    # Direct comparison at 25 tensor nodes of each chosen physical cell.
    # Here no formula for the Bernstein power controls is used.
    count=0
    B=[[comb(4,k)*v**k*(4-v)**(4-k) for k in range(5)] for v in range(5)]
    for mode in [2,4,8,16,32,-4,-8,-16,-32]:
        d=abs(mode)
        g1=table(gauss_table(d,mode<0))
        g2=table(angular(d)) if mode<0 else g1
        ptr=lib.newgrid(mode,g1,g2)
        grid=ct.cast(ptr,ct.POINTER(Grid)).contents
        if mode<0:
            rows=[0,d-1,d,3*d+1,8*d-1]
            cols=[r*d+i for r in range(4) for i in (0,d//2,d-1)]
        else:
            rows=[0,3*d,8*d-1,8*d,11*d+1,16*d-1]
            cols=rows
        ncol=(4 if mode<0 else 16)*d
        for i,j in product(rows,cols):
            cell=grid.cells[i*ncol+j]
            arr=[list(c.p) for c in cell.v]
            for u,v in product(range(5),repeat=2):
                z=4*d
                if mode>0:
                    a,b,w,scale=4*(i-8*d)+u,4*(j-8*d)+v,z,1
                else:
                    r=4*i+u
                    t=4*(j%d)+v
                    a,b,w=r*(z*z-t*t),2*r*z*t,z*(z*z+t*t)
                    for _ in range(j//d): a,b=-b,a
                    scale=(z*z+t*t)**2
                r2=a*a+b*b
                target=[w**4,(r2-w*w)*w*w,r2*r2-4*r2*w*w+2*w**4,
                        a*w**3,b*w**3,(a*a-b*b)*w*w,2*a*b*w*w,
                        a*(r2-2*w*w)*w,b*(r2-2*w*w)*w]
                weights=[x*y for x in B[u] for y in B[v]]
                for k,exact in enumerate(target):
                    lo=sum(f[k]*m for f,m in zip(arr,weights))
                    den=w**4*(z**4 if mode<0 else 1)
                    goal=exact*scale*(1<<38)*65536
                    require(lo*den<=goal<=(lo+65536)*den,'Bernstein feature mismatch')
                    count+=1
        lib.release(ptr)
    print('PASS: polynomial enclosures at',count,'component/node pairs')
if __name__=='__main__':test(backend(Path(sys.argv[1]).resolve()))
