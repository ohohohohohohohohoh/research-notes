"""Exact rational projection of seven-contact cells onto the taper parameter."""

import csv
import itertools
import json
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
from round2_type3 import ROW, SUPPORT, canonical, det3


DIRECTORY = Path(__file__).resolve().parent
VARIABLES = 10
AXIS = 9
FACET_ROWS = tuple(tuple(tuple(coeffs) + (-int(j < 2),)
                         for j, coeffs in enumerate(root)) for root in ROW)
FACET_RHS = (0, 0) + SUPPORT[2:]
LIMITS = tuple((-1, 1) if j in (0, 3, 6) else (0, 1) if j == AXIS else (-2, 2)
               for j in range(VARIABLES))


def integer_rref(rows, count):
    """Reduce augmented rows, preserving exact integer coefficients."""
    rows = [list(row) for row in rows]
    pivot_columns = []
    for column in range(count):
        rank = len(pivot_columns)
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_columns.append(column)
        base = rows[rank]
        for i, row in enumerate(rows):
            if i != rank and row[column]:
                difference = [base[column] * a - row[column] * b for a, b in zip(row, base)]
                factor = math.gcd(*difference)
                rows[i] = [a // factor for a in difference] if factor else difference
    rank = len(pivot_columns)
    if any(row[-1] for row in rows[rank:]):
        return None
    denom = math.lcm(*(rows[i][col] for i, col in enumerate(pivot_columns)))
    free = tuple(i for i in range(count) if i not in pivot_columns)
    affine = [None] * count
    for j, variable in enumerate(free):
        affine[variable] = tuple(denom if i == j else 0 for i in range(len(free))) + (0,)
    for i, col in enumerate(pivot_columns):
        row = rows[i]
        scale = denom // row[col]
        affine[col] = tuple(-scale * row[j] for j in free) + (scale * row[-1],)
    return free, denom, affine


def compact(rows):
    directions = {}
    for lhs, rhs in rows:
        divisor = math.gcd(*lhs)
        if not divisor:
            if rhs < 0:
                return None
            continue
        direction = tuple(a // divisor for a in lhs)
        cap = Fraction(rhs, divisor)
        if direction not in directions or cap < directions[direction]:
            directions[direction] = cap
    for lhs, cap in directions.items():
        opposing = directions.get(tuple(-a for a in lhs))
        if opposing is not None and cap + opposing < 0:
            return None
    return [(tuple(a * cap.denominator for a in lhs), cap.numerator)
            for lhs, cap in directions.items()]


def form_rows(free, denom, affine):
    dims = len(free)
    projected = []
    for root in FACET_ROWS:
        for row, rhs in zip(root, FACET_RHS):
            expression = tuple(sum(c * a for c, a in zip(row, coords))
                               for coords in zip(*affine))
            lhs, cap = expression[:-1], denom * rhs - expression[-1]
            minimum = maximum = 0
            for coefficient, index in zip(lhs, free):
                lo, hi = LIMITS[index]
                ends = coefficient * lo, coefficient * hi
                minimum += min(ends)
                maximum += max(ends)
            if minimum > cap:
                return None
            if maximum > cap:
                projected.append((lhs, cap))
    for j, index in enumerate(free):
        lo, hi = LIMITS[index]
        axis = tuple(int(i == j) for i in range(dims))
        projected.append((axis, hi))
        projected.append((tuple(-x for x in axis), -lo))
    return compact(projected)


def project(rows, free, retain):
    """Exact Fourier-Motzkin elimination, retaining a specified original variable."""
    free = list(free)
    while any(index != retain for index in free):
        current = min((i for i, index in enumerate(free) if index != retain),
                      key=lambda i: sum(lhs[i] > 0 for lhs, _ in rows)
                      * sum(lhs[i] < 0 for lhs, _ in rows))
        lower = [(lhs, rhs) for lhs, rhs in rows if lhs[current] < 0]
        upper = [(lhs, rhs) for lhs, rhs in rows if lhs[current] > 0]
        collapsed = [(lhs[:current] + lhs[current + 1:], rhs)
                     for lhs, rhs in rows if lhs[current] == 0]
        for lo, lonum in lower:
            for hi, hinum in upper:
                lhs = tuple(hi[current] * a - lo[current] * b for j, (a, b) in
                            enumerate(zip(lo, hi)) if j != current)
                collapsed.append((lhs, hi[current] * lonum - lo[current] * hinum))
        rows = compact(collapsed)
        if rows is None:
            return None
        free.pop(current)
    return rows


def parameter_range(rows, free, denom, affine):
    projection = project(rows, free, AXIS)
    if projection is None:
        return None
    if AXIS not in free:
        r = Fraction(affine[AXIS][-1], denom)
        return r, r
    lower, upper = Fraction(0), Fraction(1)
    for (coefficient,), rhs in projection:
        if coefficient > 0:
            upper = min(upper, Fraction(rhs, coefficient))
        else:
            lower = max(lower, Fraction(rhs, coefficient))
    return (lower, upper) if lower <= upper else None


def vertices(rows, dims):
    vertices = set()
    for actives in itertools.combinations(rows, dims):
        system = integer_rref(((*lhs, rhs) for lhs, rhs in actives), dims)
        if system is None:
            continue
        free, denom, affine = system
        if free:
            continue
        numerator = tuple(row[-1] for row in affine)
        if all(sum(a * y for a, y in zip(lhs, numerator)) <= rhs * denom for lhs, rhs in rows):
            vertices.add(tuple(Fraction(n, denom) for n in numerator))
    return sorted(vertices)


def point_on_map(point, affine, denom):
    return tuple(Fraction(sum(c * x for c, x in zip(row[:-1], point)) + row[-1]) / denom
                 for row in affine)


def independently_generate_orbits():
    targets = {(a, b): [] for a, b in itertools.product(range(14), repeat=2)}
    with (DIRECTORY / "mix_orbits_face_intervals.csv").open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 14**3
    for row in rows:
        if (row["plus_lo"], row["plus_hi"]) == ("0", "1"):
            a, b, c = (int(row[label]) - 1 for label in ("i", "j", "k"))
            targets[a, b].append(c)
    assert sum(map(len, targets.values())) == 1068
    for a in (0, 2):
        for b, c in itertools.product(range(14), repeat=2):
            for d, e, f in itertools.product(targets[b, c], targets[a, c], targets[a, b]):
                possible = set(targets[a, d]).intersection(targets[b, e], targets[c, f])
                for g in possible:
                    assignment = a, b, c, d, e, f, g
                    if canonical(assignment):
                        yield assignment


def main():
    file = DIRECTORY / "mix_orbits_U3.csv"
    with file.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        data = [tuple(int(row[f"f{i}"]) - 1 for i in range(1, 8)) for row in reader]
    assert len(data) == len(set(data))
    assert len(data) == 1517 and set(data) == set(independently_generate_orbits())
    counts = Counter()
    survivors = []
    for assignment in data:
        system = integer_rref(((*FACET_ROWS[i][f], FACET_RHS[f]) for i, f in enumerate(assignment)),
                              VARIABLES)
        if system is None:
            counts["inconsistent contact equations"] += 1
            continue
        free, denom, affine = system
        rows = form_rows(free, denom, affine)
        if rows is None:
            counts["constant or opposing bounds"] += 1
            continue
        interval = parameter_range(rows, free, denom, affine)
        if interval is None:
            counts["empty after projection"] += 1
            continue
        if interval[1] <= 0 or interval[0] >= 1:
            counts[f"feasible at parameter endpoint {interval[0]} only"] += 1
            continue
        counts[f"nonempty in (0,1), free dimension {len(free)}"] += 1
        vertex_points = vertices(rows, len(free))
        mapped = [point_on_map(x, affine, denom) for x in vertex_points]
        determinants = [None if not x[-1] else str(det3(x[:-1]) / x[-1]) for x in mapped]
        record = dict(faces=[index + 1 for index in assignment],
                      interval=list(map(str, interval)), vertices=[list(map(str, x)) for x in mapped],
                      determinant_at_vertices=determinants)
        survivors.append(record)
    print("Independently generated orbit set equals", file.name, "of size", len(data))
    print("Exact projection counts:", sorted(counts.items()))
    assert len(survivors) == 21 and all(s["interval"] == ["0", "1/2"] for s in survivors)
    vertex_sets = {frozenset(map(tuple, s["vertices"])) for s in survivors}
    greatest = max(vertex_sets, key=len)
    assert len(greatest) == 5 and all(v <= greatest for v in vertex_sets)
    print("Distinct vertex sets:", len(vertex_sets), "all contained in one five-vertex set")
    print("Maximal cells:", [s["faces"] for s in survivors if set(map(tuple, s["vertices"])) == greatest])
    print("Five vertices of the common maximal cell:")
    for point in sorted(greatest):
        print(point)
    with (DIRECTORY / "mix_type3_cells.json").open("w", encoding="utf-8") as stream:
        json.dump(survivors, stream, indent=2)


if __name__ == "__main__":
    main()
