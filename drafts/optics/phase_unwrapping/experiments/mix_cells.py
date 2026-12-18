"""Exact joint contact cells in (three scaled columns, r), 0 < r < 1.

The hull computation retains both closed endpoints. Tests on a joint cell
ignore it only when its projection misses the open interval. Bound uses
the polarized cubic sign*det(B)-3r+r^2. All arithmetic is integral or GMP.
"""
import argparse
import csv
import itertools
import json
from collections import Counter
from pathlib import Path

from round2_cells import (
    ADJ, EXTRA, FACETS, VECTORS, det, enumerate_vertices, neg, triple, value
)

HERE = Path(__file__).resolve().parent
DOMAIN = [(0, *(0,)*9, 1), (1, *(0,)*9, -1)]


def row(n, f):
    a, b, c, h = FACETS[f]
    cap = f < 2
    return (0 if cap else h, *(-i*k for i in n for k in (a,b,c)), int(cap))


def has_interior_parameter(vs):
    return any(v[-1] > 0 for v in vs) and any(v[-1] < v[0] for v in vs)


def outside(eq, ge, vs, remaining):
    if not has_interior_parameter(vs):
        return
    if not remaining:
        yield tuple(vs)
        return
    n, *rest = remaining
    choices = []
    for f in range(14):
        cut = neg(row(n, f))
        vals = [value(cut, v) for v in vs]
        if min(vals) >= 0:
            yield from outside(eq, ge, vs, rest)
            return
        if max(vals) >= 0:
            choices.append((cut, vals))
    for cut, vals in choices:
        section = ([v for v, x in zip(vs, vals) if x == 0] if max(vals) == 0
                   else enumerate_vertices(eq, ge+[cut]))
        yield from outside(eq, ge+[cut], section, rest)


def bernstein(vs, sign):
    for a,b,c in itertools.combinations_with_replacement(vs, 3):
        mixed = sum(triple(p[1:4], q[4:7], u[7:10])
                    for p,q,u in itertools.permutations((a,b,c)))
        ai,bi,ci = a[0],b[0],c[0]
        x,y,z = a[-1],b[-1],c[-1]
        threshold = 6*(x*bi*ci + y*ai*ci + z*ai*bi) - 2*(x*y*ci+x*z*bi+y*z*ai)
        if sign*mixed < threshold:
            return False
    return True


def analyze(kind, labels):
    eq = [row(n,f) for n,f in zip(VECTORS[kind],labels)]
    ge = DOMAIN + list(dict.fromkeys(row(n,j) for n,f in zip(VECTORS[kind],labels)
                                    for j in ADJ[f]))
    vs = enumerate_vertices(eq,ge)
    rec = dict(joint=has_interior_parameter(vs), singular=0, bound=0, pending=[])
    if rec["joint"]:
        for cell in sorted(set(outside(eq,ge,vs,EXTRA[kind]))):
            v = next(v for v in cell if v[-1] > 0)
            oriented = det(v)
            if oriented == 0:
                rec["singular"] += 1
            elif bernstein(cell, 1 if oriented>0 else -1):
                rec["bound"] += 1
            else:
                rec["pending"].append(cell)
    return rec


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("kind",choices=VECTORS)
    args = p.parse_args()
    kind = args.kind
    with (HERE/f"mix_orbits_{kind}.csv").open(encoding="utf-8-sig",newline="") as stream:
        rows = list(csv.reader(stream))[1:]
    stats = Counter()
    with (HERE/f"mix_cells_{kind}.jsonl").open("w",encoding="utf-8",buffering=1) as out:
        for i, labels in enumerate(rows):
            labels = list(map(int, labels))
            rec = analyze(kind, [x-1 for x in labels])
            rec.update(id=i, labels=labels)
            out.write(json.dumps(rec,separators=(",",":"))+"\n")
            stats.update({k:rec[k] for k in ["joint","bound","singular"]})
            stats["pending"] += len(rec["pending"])
    print(kind, len(rows), dict(stats))
