"""Necessary arithmetic contact spectra in a maximal contact triple frame."""

from collections import Counter
from itertools import combinations, product
from math import gcd


AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ZERO = (0, 0, 0)
SIGNS = tuple(product((1, -1), repeat=3))


def representative(vector):
    return vector if next((x for x in vector if x), 1) > 0 else tuple(-x for x in vector)


def determinant(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2]) + a[2]*(b[0]*c[1]-b[1]*c[0])


def lattice_members(order, group):
    return [
        v for v in product(range(-order, order+1), repeat=3)
        if v != ZERO and v == representative(v) and tuple(x % order for x in v) in group
    ]


def primitive(vector, order, group):
    for factor in range(2, gcd(*vector)+1):
        if all(x % factor == 0 for x in vector) and tuple(x//factor % order for x in vector) in group:
            return False
    return True


def midpoint_closure(contacts, order, group):
    for a, b in combinations(contacts, 2):
        for sign in (1,-1):
            total = tuple(x+sign*y for x,y in zip(a,b))
            if any(x % 2 for x in total):
                continue
            half = tuple(x//2 for x in total)
            if tuple(x % order for x in half) in group and representative(half) not in contacts:
                return False
    return True


def test_set(contacts, order):
    contacts = set(contacts)
    for a,b,c in combinations(contacts,3):
        if abs(determinant(a,b,c)) != order**2:
            continue
        for signs in SIGNS:
            basis = [tuple(s*x for x in v) for s,v in zip(signs,(a,b,c))]
            for relation, kind in [(-1,"U1"),(1,"U2")]:
                deps = [representative(tuple(x+relation*y for x,y in zip(first,second)))
                        for first,second in combinations(basis,2)]
                if all(v in contacts for v in deps):
                    if kind == "U2" and representative(tuple(map(sum,zip(*basis)))) in contacts:
                        return "U3"
                    return kind
    return None


def enumerate_group(order, group):
    vectors = lattice_members(order, group)
    mandatory = [v for v in vectors if sum(map(abs,v)) <= order]
    threshold = order**3
    if any(abs(determinant(*triple)) > threshold for triple in combinations(mandatory,3)):
        return
    optional = [v for v in vectors if v not in mandatory and primitive(v,order,group)
                and all(abs(determinant(v,a,b)) <= threshold for a,b in combinations(mandatory,2))]
    print("index",order,"group",sorted(group),"mandatory",len(mandatory),
          "optional",len(optional),flush=True)
    statistics = Counter()
    examples = []

    def visit(contacts, available):
        if len(contacts) + len(available) < 6:
            return
        if len(contacts) >= 6:
            if midpoint_closure(contacts,order,group):
                kind = test_set(contacts,order)
                statistics[(len(contacts),kind)] += 1
                if kind is None:
                    examples.append(tuple(sorted(contacts)))
        for k, vector in enumerate(available):
            remaining = [v for v in available[k+1:]
                         if all(abs(determinant(v,vector,a)) <= threshold for a in contacts)]
            visit(contacts+[vector],remaining)

    visit(mandatory,optional)
    print("contact counts and recognized tests:",dict(statistics),flush=True)
    print("missing-test examples:",len(examples),examples[:3],flush=True)
    return order, sorted(group), examples


if __name__ == "__main__":
    import json
    from pathlib import Path

    models = ((1,{ZERO}),(2,{ZERO,(0,1,1)}),(2,{ZERO,(1,1,1)}))
    output = [enumerate_group(order,group) for order,group in models]
    path = Path(__file__).resolve().with_name("uniq_counter_arithmetic.json")
    path.write_text(json.dumps(output,separators=(",",":"))+"\n",encoding="utf-8")
