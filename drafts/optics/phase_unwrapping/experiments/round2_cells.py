"""Certified whole-contact-polytope exclusion, using GMP cddlib 3.0.2.

Input CSV is one-based. B is column-stacked. Output is one record per orbit;
unresolved admissible polytopes are saved as exact homogeneous vertex lists.
Uses the GMP back end of pycddlib==3.0.2 in the active Python environment.
"""
import argparse
import csv
import itertools
import json
import math
from collections import Counter
from pathlib import Path

import cdd.gmp as cdd

HERE = Path(__file__).resolve().parent
TRANS = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
FACETS = [(1, 0, 0, 1), (-1, 0, 0, 1)] + [
    (s, x, y, 2) for s in [1, -1] for x, y in TRANS
]
CROSS = [(2, 0), (2, 2), (0, 2), (-2, 0), (-2, -2), (0, -2)]
KVERT = [(t, x // (1 + abs(t)), y // (1 + abs(t)))
         for t in [-1, 0, 1] for x, y in CROSS]
ON = [{v for v in KVERT if sum(a*b for a,b in zip(f,v)) == f[3]} for f in FACETS]
ADJ = [[j for j in range(14) if i != j and len(ON[i] & ON[j]) == 2]
       for i in range(14)]
assert [len(s) for s in ADJ] == [6,6]+[4]*12
UNIT = [(1,0,0),(0,1,0),(0,0,1)]
VECTORS = {
    "U1": UNIT+[(0,1,-1),(-1,0,1),(1,-1,0)],
    "U2": UNIT+[(0,1,1),(1,0,1),(1,1,0)],
    "U3": UNIT+[(0,1,1),(1,0,1),(1,1,0),(1,1,1)]
}
EXTRA = {"U1":[(-1,1,1),(1,-1,1),(1,1,-1)], "U2":[(1,1,1)], "U3":[]}

def row(n, f):
    a,b,c,h = FACETS[f]
    return (h, *(-i*k for i in n for k in (a,b,c)))

def neg(r):
    return tuple(-x for x in r)

def integer_vertex(v):
    assert v[0] == 1
    den = math.lcm(*(x.denominator for x in v))
    return tuple(int(x*den) for x in v)

def enumerate_vertices(eq, ge):
    mat = cdd.matrix_from_array(eq+ge, lin_set=set(range(len(eq))),
                                rep_type=cdd.RepType.INEQUALITY)
    poly = cdd.polyhedron_from_matrix(mat)
    return sorted(set(integer_vertex(v) for v in cdd.copy_generators(poly).array))

def value(r, v):
    return sum(a*b for a,b in zip(r,v))

def triple(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))

def det(v):
    return triple(v[1:4],v[4:7],v[7:10])

def beats_target(n,d):
    # n/d >= (901 - 61 sqrt(61))/216, with d > 0
    v = 901*d-216*n
    return v<=0 or v*v<=61**3*d*d

def bernstein(vertices, sign):
    # Symmetric determinant polar form on convex combinations of arbitrary vertices.
    cols = [(v[1:4],v[4:7],v[7:10]) for v in vertices]
    for i,j,k in itertools.combinations_with_replacement(range(len(vertices)),3):
        di,dj,dk = vertices[i][0],vertices[j][0],vertices[k][0]
        a,b,c = cols[i],cols[j],cols[k]
        s = (triple(a[0],b[1],c[2])+triple(a[0],c[1],b[2])
             +triple(b[0],a[1],c[2])+triple(b[0],c[1],a[2])
             +triple(c[0],a[1],b[2])+triple(c[0],b[1],a[2]))
        if not beats_target(sign*s,6*di*dj*dk):
            return False
    return True

def outside(eq, ge, vertices, remaining):
    if not remaining:
        yield vertices
        return
    v, *rest = remaining
    choices=[]
    for i in range(14):
        constraint = neg(row(v,i))
        vals = [value(constraint,p) for p in vertices]
        if min(vals)>=0:
            yield from outside(eq,ge,vertices,rest)
            return
        if max(vals)>=0:
            choices.append((constraint,vals))
    for constraint, vals in choices:
        if max(vals)==0:
            new_vertices = [p for p,x in zip(vertices,vals) if x==0]
        else:
            new_vertices = enumerate_vertices(eq,ge+[constraint])
        if new_vertices:
            yield from outside(eq,ge+[constraint],new_vertices,rest)

def analyze(kind, labels):
    eq = [row(n,f) for n,f in zip(VECTORS[kind],labels)]
    ge = list(dict.fromkeys(row(n,j) for n,f in zip(VECTORS[kind],labels) for j in ADJ[f]))
    vertices = enumerate_vertices(eq,ge)
    result = {"root_vertices":len(vertices),"singular":0,"bound":0,"pending":[]}
    if not vertices:
        return result
    seen=set()
    for cell in outside(eq,ge,vertices,EXTRA[kind]):
        key = tuple(cell)
        if key in seen: continue
        seen.add(key)
        determinant = det(cell[0])
        # All nonsingular bases in this convex cell are admissible by Lemma 2.3.
        # A singular vertex thus forces every determinant to vanish by continuity
        # and the positive Minkowski bound. This does not apply to the uncut root.
        if determinant==0:
            result["singular"]+=1
        elif bernstein(cell,1 if determinant>0 else -1):
            result["bound"]+=1
        else:
            result["pending"].append(cell)
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("kind",choices=VECTORS)
    p.add_argument("--start",type=int,default=0)
    p.add_argument("--stop",type=int)
    args=p.parse_args()
    kind=args.kind
    with (HERE/f"round2_orbits_{kind}.csv").open(encoding="utf-8-sig",newline="") as f:
        cases=list(csv.reader(f))[1:]
    stop=min(args.stop or len(cases),len(cases))
    out=HERE/f"round2_cells_{kind}_{args.start}_{stop}.jsonl"
    counts=Counter()
    with out.open("w",encoding="utf-8",buffering=1) as f:
        for idx in range(args.start,stop):
            labels=list(map(int,cases[idx]))
            result=analyze(kind,[i-1 for i in labels])
            result.update(id=idx,labels=labels)
            f.write(json.dumps(result,separators=(",",":"))+"\n")
            counts["orbits"]+=1
            counts["pending"]+=len(result["pending"])
            counts["bound"]+=result["bound"]
            if counts["orbits"]%1000==0: print(idx,counts,flush=True)
    print(out.name,counts,flush=True)

if __name__=="__main__": main()
