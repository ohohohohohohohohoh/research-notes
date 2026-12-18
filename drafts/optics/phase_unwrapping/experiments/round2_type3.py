import csv
import itertools
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path


CROSS_NORMALS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
NORMALS = ((1, 0, 0), (-1, 0, 0)) + tuple(
    (sign, *normal) for sign in (1, -1) for normal in CROSS_NORMALS
)
SUPPORT = (1, 1) + (2,) * 12
ROOTS = ((1, 0, 0), (0, 1, 0), (0, 0, 1),
         (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1))
OPPOSITE = tuple(NORMALS.index(tuple(-a for a in f)) for f in NORMALS)
ROW = tuple(tuple(tuple(c * n for c in root for n in normal)
                  for normal in NORMALS) for root in ROOTS)
BODY_MAPS = []
for signs in (1, -1):
    for i in range(6):
        for step in (1, -1):
            BODY_MAPS.append((0 if signs == 1 else 1, 1 if signs == 1 else 0) + tuple(
                2 + (old_sign != signs) * 6 + (i + step * j) % 6
                for old_sign in (1, -1) for j in range(6)
            ))
SUPERBASE = ROOTS[:3] + ((-1, -1, -1),)
BASIS_MAPS = []
for perm in itertools.permutations(SUPERBASE):
    table = []
    for root in ROOTS:
        image = tuple(sum(coefficient * vector[j] for coefficient, vector in zip(root, perm))
                      for j in range(3))
        flip = image not in ROOTS
        table.append((ROOTS.index(tuple(-x for x in image) if flip else image), flip))
    BASIS_MAPS.append(tuple(table))
assert len(set(BODY_MAPS)) == len(set(BASIS_MAPS)) == 24

FIRST_BODY_MAPS = tuple(tuple(group for group in BODY_MAPS
                              if group[index] == (0 if index < 2 else 2))
                        for index in range(len(NORMALS)))


def canonical(assignment):
    for change in BASIS_MAPS:
        reordered = tuple(OPPOSITE[assignment[i]] if flip else assignment[i] for i, flip in change)
        for symmetry in FIRST_BODY_MAPS[reordered[0]]:
            if tuple(symmetry[index] for index in reordered) < assignment:
                return False
    return True


def enumerate_orbits(directory):
    targets = {}
    with (directory / "packing_global_faces.csv").open(newline="", encoding="utf-8-sig") as file:
        for i, j, sums, _ in list(csv.reader(file))[1:]:
            targets[int(i) - 1, int(j) - 1] = tuple(int(k) - 1 for k in sums.split())
    for a in (0, 2):
        for b, c in itertools.product(range(14), repeat=2):
            for d, e, f in itertools.product(targets[b, c], targets[a, c], targets[a, b]):
                possible = set(targets[a, d]).intersection(targets[b, e], targets[c, f])
                for g in sorted(possible):
                    assignment = a, b, c, d, e, f, g
                    if canonical(assignment):
                        yield assignment


def integer_rref(assignment):
    rows = [list(ROW[i][facet]) + [SUPPORT[facet]] for i, facet in enumerate(assignment)]
    pivot_columns = []
    for column in range(9):
        rank = len(pivot_columns)
        pivot = next((i for i in range(rank, 7) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_columns.append(column)
        base = rows[rank]
        for i, row in enumerate(rows):
            if i != rank and row[column]:
                diff = [base[column] * a - row[column] * b for a, b in zip(row, base)]
                factor = math.gcd(*diff)
                rows[i] = [x // factor for x in diff] if factor else diff
    rank = len(pivot_columns)
    if any(row[9] for row in rows[rank:]):
        return None
    denom = math.lcm(*(rows[i][col] for i, col in enumerate(pivot_columns)))
    free = tuple(i for i in range(9) if i not in pivot_columns)
    variables = [None] * 9
    for j, variable in enumerate(free):
        variables[variable] = tuple(denom if i == j else 0 for i in range(len(free))) + (0,)
    for i, col in enumerate(pivot_columns):
        row = rows[i]
        scale = denom // row[col]
        variables[col] = tuple(-scale * row[j] for j in free) + (scale * row[9],)
    assert all(item is not None for item in variables)
    return free, denom, variables


def inequalities(affine, denom):
    constraints = {}
    for root in ROW:
        for coeffs, bound in zip(root, SUPPORT):
            affine_form = [sum(coefficient * a for coefficient, a in zip(coeffs, coordinate))
                           for coordinate in zip(*affine)]
            maximum = sum(abs(a) for a in affine_form[:-1]) * 2
            rhs = denom * bound - affine_form[-1]
            if rhs < -maximum:
                return None
            if rhs >= maximum:
                continue
            divisor = math.gcd(*affine_form[:-1])
            lhs = tuple(a // divisor for a in affine_form[:-1])
            cap = Fraction(rhs, divisor)
            if lhs not in constraints or cap < constraints[lhs]:
                constraints[lhs] = cap
    for lhs, cap in constraints.items():
        negative_cap = constraints.get(tuple(-a for a in lhs))
        if negative_cap is not None and cap + negative_cap < 0:
            return None
    return [(tuple(a * cap.denominator for a in lhs), cap.numerator)
            for lhs, cap in sorted(constraints.items())]


def det3(args):
    a, b, c, d, e, f, g, h, i = args
    return a * (e * i - f * h) + b * (f * g - d * i) + c * (d * h - e * g)


def point_matrix(point, affine, denom):
    return tuple(Fraction(sum(c * x for c, x in zip(row[:-1], point)) + row[-1]) / denom
                 for row in affine)


def clip_polygon(rows):
    vertices = [(Fraction(x), Fraction(y)) for x, y in
                ((-2, -2), (2, -2), (2, 2), (-2, 2))]
    for (a, b), cap in rows:
        if not vertices:
            break
        new_vertices = []
        last = vertices[-1]
        last_residual = cap - a * last[0] - b * last[1]
        for here in vertices:
            residual = cap - a * here[0] - b * here[1]
            if last_residual * residual < 0:
                weight = last_residual / (last_residual - residual)
                new_vertices.append(tuple(x + weight * (y - x) for x, y in zip(last, here)))
            if residual >= 0:
                new_vertices.append(here)
            last, last_residual = here, residual
        vertices = list(dict.fromkeys(new_vertices))
    return vertices


def fourier_motzkin_empty(rows, dim):
    box = [(tuple(sign if i == j else 0 for j in range(dim)), 2)
           for i in range(dim) for sign in (-1, 1)]
    rows = rows + box
    for _ in range(dim):
        lower = [(lhs, rhs) for lhs, rhs in rows if lhs[-1] < 0]
        upper = [(lhs, rhs) for lhs, rhs in rows if lhs[-1] > 0]
        collapsed = [(lhs[:-1], rhs) for lhs, rhs in rows if lhs[-1] == 0]
        for lo, lonum in lower:
            for hi, hinum in upper:
                collapsed.append((tuple(hi[-1] * a - lo[-1] * b for a, b in zip(lo[:-1], hi[:-1])),
                                  hi[-1] * lonum - lo[-1] * hinum))
        compact = {}
        for lhs, rhs in collapsed:
            divisor = math.gcd(*lhs)
            if not divisor:
                if rhs < 0:
                    return True
                continue
            direction = tuple(a // divisor for a in lhs)
            cap = Fraction(rhs, divisor)
            if direction not in compact or cap < compact[direction]:
                compact[direction] = cap
        rows = [(tuple(a * cap.denominator for a in lhs), cap.numerator)
                for lhs, cap in compact.items()]
    return False


def check_orbit(assignment):
    system = integer_rref(assignment)
    if system is None:
        return "inconsistent equations", None, None
    free, denom, affine = system
    dim = len(free)
    rows = inequalities(affine, denom)
    if rows is None:
        return "constant or opposed inequalities", dim, None
    if dim > 2:
        if not fourier_motzkin_empty(rows, dim):
            raise AssertionError(f"Unexpected feasible high-dimensional assignment {assignment}")
        return "empty by Fourier-Motzkin", dim, None
    assert dim == 2
    points = clip_polygon(rows)
    if not points:
        return "empty by exact clipping", dim, None
    if len(points) != 1:
        raise AssertionError(f"Lens expected to be a point for assignment {assignment}")
    basis = point_matrix(points[0], affine, denom)
    determinant = det3(basis)
    if abs(determinant) != 2:
        raise AssertionError(f"Unexpected determinant {determinant} for assignment {assignment}")
    return "singleton", dim, tuple(str(x) for x in basis)


def main():
    directory = Path(__file__).resolve().parent
    independent = set(enumerate_orbits(directory))
    with (directory / "round2_orbits_U3.csv").open(newline="", encoding="utf-8-sig") as file:
        shared = {tuple(int(item) - 1 for item in row) for row in list(csv.reader(file))[1:]}
    assert independent == shared and len(shared) == 3612
    results = Counter()
    audit_rows = []
    for assignment in sorted(shared):
        status, dim, evidence = check_orbit(assignment)
        results[dim, status] += 1
        labels = tuple(index + 1 for index in assignment)
        if status in ("empty by Fourier-Motzkin", "singleton"):
            audit_rows.append((*labels, status))
        if evidence is not None:
            print("singleton", labels, "basis rows", evidence, "absolute determinant 2")
    assert results[2, "singleton"] == 2 and len(audit_rows) == 25
    print("Independent exact orbit list equals shared list:", len(shared))
    print("Counts by ambient free dimension and exact check:", sorted(results.items(), key=str))
    with (directory / "round2_type3_cases.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([f"f{i}" for i in range(1, 8)] + ["status"])
        writer.writerows(audit_rows)


if __name__ == "__main__":
    main()
