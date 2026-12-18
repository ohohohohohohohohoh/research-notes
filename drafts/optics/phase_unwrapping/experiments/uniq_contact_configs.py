"""Enumerate six- and seven-pair contact configurations in a contact basis."""

import itertools
import math
from collections import Counter


UNIT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
PARITY = ((1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1))
SIGNS = tuple((1, s, t) for s, t in itertools.product((1, -1), repeat=2))
SIGNED_PERMUTATIONS = tuple(itertools.product(itertools.permutations(range(3)), SIGNS))


def vector_add(a, b, sign=1):
    return tuple(x + sign * y for x, y in zip(a, b))


def canonical(a):
    return a if next((x for x in a if x), 1) > 0 else tuple(-x for x in a)


def cross(a, b):
    return tuple(a[i] * b[(i + 1) % 3] - a[(i + 1) % 3] * b[i] for i in (1, 2, 0))


def determinant(a, b, c):
    return sum(x * y for x, y in zip(cross(a, b), c))


def parity(a):
    return tuple(x % 2 for x in a)


def pair_allowed(a, b):
    return math.gcd(*cross(a, b)) == 1


def triple_constraint(a, b, c):
    """Return false if impossible, true if unconstrained, or a required contact."""
    index = abs(determinant(a, b, c))
    if index == 3:
        sums = [
            vector_add(vector_add(a, b, s), c, t)
            for _, s, t in SIGNS
        ]
        for vector in sums:
            if all(x % 3 == 0 for x in vector):
                return canonical(tuple(x // 3 for x in vector))
        return False
    if index == 0:
        return canonical(c) in (canonical(vector_add(a, b)), canonical(vector_add(a, b, -1)))
    return index <= 2


def test_bases(points):
    types = set()
    for basis in itertools.combinations(points, 3):
        if abs(determinant(*basis)) != 1:
            continue
        for signs in SIGNS:
            oriented = [tuple(sign * x for x in a) for sign, a in zip(signs, basis)]
            pairs = tuple(itertools.combinations(oriented, 2))
            if all(canonical(vector_add(a, b, -1)) in points for a, b in pairs):
                types.add(1)
            if all(canonical(vector_add(a, b)) in points for a, b in pairs):
                total = canonical(vector_add(vector_add(*oriented[:2]), oriented[2]))
                types.add(3 if total in points else 2)
    return tuple(sorted(types))


def equivalence_class(points):
    least = None
    for a, b, c in itertools.combinations(points, 3):
        det = determinant(a, b, c)
        if abs(det) != 1:
            continue
        dual = (cross(b, c), cross(c, a), cross(a, b))
        images = [tuple(sum(x * y for x, y in zip(n, p)) for n in dual) for p in points]
        for permutation, signs in SIGNED_PERMUTATIONS:
            result = tuple(sorted(canonical(tuple(sign * p[j] for j, sign in zip(permutation, signs)))
                                  for p in images))
            if least is None or result < least:
                least = result
    return least


def convex_hull_lattice_points(points):
    signed = points + tuple(tuple(-x for x in p) for p in points)
    facets = set()
    for a, b, c in itertools.combinations(signed, 3):
        n = cross(vector_add(a, b, -1), vector_add(a, c, -1))
        divisor = math.gcd(*n)
        if not divisor:
            continue
        n = tuple(x // divisor for x in n)
        n = n if sum(x * y for x, y in zip(n, a)) > 0 else tuple(-x for x in n)
        offset = sum(x * y for x, y in zip(n, a))
        if offset > 0 and all(sum(x * y for x, y in zip(n, p)) <= offset for p in signed):
            facets.add((n, offset))
    limits = [max(abs(p[j]) for p in signed) for j in range(3)]
    excess = []
    for p in itertools.product(*(range(-limit, limit + 1) for limit in limits)):
        if not any(p) or p != canonical(p):
            continue
        residual = [offset - sum(x * y for x, y in zip(n, p)) for n, offset in facets]
        if min(residual) > 0 or min(residual) == 0 and p not in points:
            excess.append((p, min(residual) > 0))
    return excess


def configs():
    options = {
        cls: [
            n for n in itertools.product(range(-3, 4), repeat=3)
            if parity(n) == cls and canonical(n) == n
            and all(pair_allowed(n, unit) for unit in UNIT)
            and all(triple_constraint(n, a, b) is not False for a, b in itertools.combinations(UNIT, 2))
        ]
        for cls in PARITY
    }
    print("Candidate counts:", {key: len(value) for key, value in options.items()})
    counts = Counter()
    type_counts = Counter()
    missing = []
    seven_without_full_test = []
    for length in (3, 4):
        for selected in itertools.combinations(PARITY, length):
            for added in itertools.product(*(options[cls] for cls in selected)):
                points = frozenset(UNIT + added)
                if not all(pair_allowed(*pair) for pair in itertools.combinations(points, 2)):
                    continue
                valid = all(result is True or (result is not False and result in points)
                            for result in (triple_constraint(*triple) for triple in itertools.combinations(points, 3)))
                if not valid:
                    continue
                types = test_bases(points)
                categories = ("test basis" if types else "no test basis")
                counts[(length + 3, categories)] += 1
                type_counts[(length + 3, types)] += 1
                if categories == "no test basis":
                    missing.append(tuple(sorted(points)))
                if length == 4 and 3 not in types:
                    seven_without_full_test.append(tuple(sorted(points)))
    print("Remaining configurations:", dict(counts))
    print("Types:", sorted(type_counts.items()))
    print("No-test configurations:", len(missing))
    return missing, seven_without_full_test


if __name__ == "__main__":
    missing, seven = configs()
    classes = Counter(map(equivalence_class, missing))
    print("No-test orbits:", len(classes))
    for points, count in sorted(classes.items()):
        print(count, points, "excess lattice points:", convex_hull_lattice_points(points))
    classes = Counter(map(equivalence_class, seven))
    print("Seven-pair orbits without a full test:", len(classes))
    for points, count in sorted(classes.items()):
        print(count, points, "excess lattice points:", convex_hull_lattice_points(points))
        print("Index-three triangles:", [(triple, triple_constraint(*triple))
              for triple in itertools.combinations(points, 3) if abs(determinant(*triple)) == 3])
