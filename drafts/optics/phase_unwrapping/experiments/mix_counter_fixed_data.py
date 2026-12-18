"""Slice the exact joint contact polytopes at selected rational mixed slopes."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json

from round2_final_cells import HERE, affine_cell, wolfram
from round2_cells import cdd, det, integer_vertex, triple


def section(joint, slope):
    points = [(Fraction(v[-1], v[0]), tuple(Fraction(a, v[0]) for a in v[1:10])) for v in joint]
    on = {p for c, p in points if c == slope}
    below = [(c, p) for c, p in points if c < slope]
    above = [(c, p) for c, p in points if c > slope]
    for (low, lower), (high, upper) in product(below, above):
        fraction = (slope - low) / (high - low)
        on.add(tuple(left + fraction * (right - left) for left, right in zip(lower, upper)))
    if not on:
        return []
    matrix = cdd.matrix_from_array(
        [[1, *p] for p in sorted(on)], rep_type=cdd.RepType.GENERATOR
    )
    cdd.matrix_canonicalize(matrix)
    return sorted(integer_vertex(tuple(point)) for point in matrix.array)


def at_least(vertices, sign, threshold):
    columns = [(v[1:4], v[4:7], v[7:10]) for v in vertices]
    for indices in combinations_with_replacement(range(len(vertices)), 3):
        i, j, k = indices
        den = vertices[i][0] * vertices[j][0] * vertices[k][0]
        left, mid, right = [columns[n] for n in indices]
        total = (
            triple(left[0], mid[1], right[2]) + triple(left[0], right[1], mid[2])
            + triple(mid[0], left[1], right[2]) + triple(mid[0], right[1], left[2])
            + triple(right[0], left[1], mid[2]) + triple(right[0], mid[1], left[2])
        )
        if sign * total * threshold.denominator < 6 * den * threshold.numerator:
            return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("c", nargs="*", default=["1/50", "1/2", "4/5", "49/50"])
    args = parser.parse_args()
    output = ["(* Generated from exact slices of joint contact cells. *)"]
    records = []
    for kind in ("U1", "U2", "U3"):
        path = HERE / f"mix_cells_{kind}.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            assert row["singular"] == 0
            for i, cell in enumerate(row["pending"]):
                records.append((f"{kind}.{row['id']}.{i}", cell))
    for c_string in args.c:
        slope = Fraction(c_string)
        # Scaled determinant at d=1/6, a rational upper bound on the branch.
        d = Fraction(1, 6)
        bound = slope * (6 - 2 * slope + slope * d) * (2 - slope * d + 2 * slope * d * d) / 4
        statistics = Counter()
        for identifier, cell in records:
            vertices = section(cell, slope)
            if not vertices:
                statistics["empty"] += 1
                continue
            determinant = det(vertices[0])
            if determinant == 0:
                statistics["singular"] += 1
                continue
            if at_least(vertices, 1 if determinant > 0 else -1, bound):
                statistics["Bernstein"] += 1
                continue
            xs, forms, f = affine_cell(vertices)
            conditions = " && ".join(f"({wolfram(form)} >= 0)" for form in forms) or "True"
            variables = "{" + ",".join(str(x) for x in xs) + "}"
            output.append(f'decide["{identifier}",{c_string},{variables},{conditions},{wolfram(f)}];')
            statistics["Wolfram"] += 1
        message = f"{c_string}: {len(records)} cells {dict(statistics)}"
        print(message, flush=True)
        output.append(f'Print["{message}"];')
    (HERE / "mix_counter_fixed_cells.wl").write_text("\n".join(output) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
