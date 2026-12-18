"""Exact contact feasibility and cheap short-vector exclusion for K.

SciPy is used only to suggest certificates. All accepted witnesses and
Farkas certificates are checked with integer or rational arithmetic.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path


NORMALS = ((1, 0, 0), (-1, 0, 0)) + tuple(
    (sign, *normal)
    for sign in (1, -1)
    for normal in ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
)
SUPPORTS = (1, 1) + (2,) * 12
UNITS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
SUMS = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
CONTACTS = {
    "U1": UNITS + ((0, 1, -1), (-1, 0, 1), (1, -1, 0)),
    "U2": UNITS + SUMS,
    "U3": UNITS + SUMS + ((1, 1, 1),),
}
GRID_POWER = 16
GRID = 1 << GRID_POWER


def rref(rows, dimension):
    """Return exact reduced rows and pivot columns of an augmented system."""
    rows = [list(map(Fraction, row)) for row in rows]
    pivots = []
    for column in range(dimension):
        pivot = next(
            (index for index in range(len(pivots), len(rows)) if rows[index][column]),
            None,
        )
        if pivot is None:
            continue
        index = len(pivots)
        rows[index], rows[pivot] = rows[pivot], rows[index]
        pivot_row = rows[index]
        diagonal = pivot_row[column]
        if diagonal != 1:
            pivot_row[column:] = [value / diagonal for value in pivot_row[column:]]
        for other, row in enumerate(rows):
            coefficient = row[column]
            if other != index and coefficient:
                row[column:] = [
                    value - coefficient * pivot_value
                    for value, pivot_value in zip(row[column:], pivot_row[column:])
                ]
        pivots.append(column)
    return rows, pivots


def consistent(rows, rank):
    return all(row[-1] == 0 for row in rows[rank:])


def unique_solution(rows, dimension):
    reduced, pivots = rref(rows, dimension)
    if len(pivots) != dimension or not consistent(reduced, dimension):
        return None
    return tuple(row[-1] for row in reduced[:dimension])


@dataclass(frozen=True, order=True)
class Row:
    coefficients: tuple[int, ...]
    numerator: int
    denominator: int = 1

    @property
    def rhs(self):
        return Fraction(self.numerator, self.denominator)

    def negate(self):
        return Row(tuple(-value for value in self.coefficients), -self.numerator, self.denominator)


def normalized_row(coefficients, rhs):
    divisor = gcd(*coefficients) if coefficients else 0
    if divisor:
        coefficients = tuple(value // divisor for value in coefficients)
        rhs = Fraction(rhs, divisor)
    else:
        rhs = Fraction(rhs)
    return Row(tuple(coefficients), rhs.numerator, rhs.denominator)


def consolidate(rows):
    tightest = {}
    for row in rows:
        previous = tightest.get(row.coefficients)
        if previous is None or row.numerator * previous.denominator < previous.numerator * row.denominator:
            tightest[row.coefficients] = row
    return tuple(sorted(tightest.values()))


@dataclass(frozen=True)
class ContactPolytope:
    kind: str
    labels: tuple[int, ...]
    free: tuple[int, ...]
    affine: tuple[tuple[int, ...], ...]
    denominator: int
    rows: tuple[Row, ...]

    @property
    def dimension(self):
        return len(self.free)

    def basis(self, point):
        entries = tuple(
            Fraction(affine[-1] + sum(value * coordinate for value, coordinate in zip(affine, point)),
                     self.denominator)
            for affine in self.affine
        )
        return tuple(entries[index:index + 3] for index in range(0, 9, 3))

    def row(self, vector, facet):
        normal = NORMALS[facet]
        terms = tuple(
            (coefficient * coordinate, self.affine[3 * axis + column])
            for axis, coefficient in enumerate(normal) if coefficient
            for column, coordinate in enumerate(vector) if coordinate
        )
        combination = tuple(
            sum(value * affine[index] for value, affine in terms)
            for index in range(self.dimension + 1)
        )
        return normalized_row(combination[:-1], self.denominator * SUPPORTS[facet] - combination[-1])


def contact_polytope(kind, labels):
    vectors = CONTACTS[kind]
    labels = tuple(labels)
    if len(labels) != len(vectors) or any(not 1 <= facet <= 14 for facet in labels):
        raise ValueError(f"{kind} requires {len(vectors)} labels from 1 to 14")
    equalities = [
        tuple(coefficient * coordinate for coefficient in NORMALS[facet - 1] for coordinate in vector)
        + (SUPPORTS[facet - 1],)
        for vector, facet in zip(vectors, labels)
    ]
    reduced, pivots = rref(equalities, 9)
    if not consistent(reduced, len(pivots)):
        return None
    free = tuple(index for index in range(9) if index not in pivots)
    affine = [tuple(Fraction(int(index == var)) for var in free) + (Fraction(0),) for index in range(9)]
    for index, row in zip(pivots, reduced):
        affine[index] = tuple(-row[var] for var in free) + (row[-1],)
    denominator = lcm(*(value.denominator for row in affine for value in row))
    integer_affine = tuple(tuple(int(value * denominator) for value in row) for row in affine)
    polytope = ContactPolytope(kind, labels, free, integer_affine, denominator, ())
    rows = consolidate(polytope.row(vector, facet) for vector in vectors for facet in range(14))
    return ContactPolytope(kind, labels, free, integer_affine, denominator, rows)


def initial_box(polytope):
    base = tuple((1 if index < 3 else 2) * GRID for index in polytope.free)
    return tuple(-coordinate for coordinate in base), base


def ceil_div(numerator, denominator):
    return -((-numerator) // denominator)


def contract(rows, box, passes=4):
    """Apply exact linear interval propagation with outward dyadic rounding."""
    lower, upper = map(list, box)
    for _ in range(passes):
        changed = False
        for row in rows:
            coefficients = row.coefficients
            minimum_components = [
                coefficient * (lower[index] if coefficient >= 0 else upper[index])
                for index, coefficient in enumerate(coefficients)
            ]
            minimum = sum(minimum_components)
            rhs = row.numerator * GRID
            denominator = row.denominator
            if denominator * minimum > rhs:
                return None
            for index, coefficient in enumerate(coefficients):
                if not coefficient:
                    continue
                other = minimum - minimum_components[index]
                numerator = rhs - denominator * other
                if coefficient > 0:
                    bound = ceil_div(numerator, denominator * coefficient)
                    if bound < upper[index]:
                        upper[index] = bound
                        changed = True
                else:
                    bound = numerator // (denominator * coefficient)
                    if bound > lower[index]:
                        lower[index] = bound
                        changed = True
                if lower[index] > upper[index]:
                    return None
        if not changed:
            break
    return tuple(lower), tuple(upper)


def verify_point(rows, point):
    return all(
        sum(coefficient * coordinate for coefficient, coordinate in zip(row.coefficients, point))
        <= row.rhs
        for row in rows
    )


def verify_farkas(rows, weighted):
    """Check an exact nonnegative linear combination 0 <= negative."""
    if not weighted or any(index < 0 or index >= len(rows) or weight <= 0 for index, weight in weighted):
        return False
    return all(
        sum(rows[index].coefficients[column] * weight for index, weight in weighted) == 0
        for column in range(len(rows[0].coefficients))
    ) and sum(rows[index].rhs * weight for index, weight in weighted) < 0


def numeric_lp(rows):
    """Discover one exact certificate, or report inconclusive."""
    import numpy as np
    from scipy.optimize import linprog

    dimension = len(rows[0].coefficients)
    if not dimension:
        return ("point", ()) if verify_point(rows, ()) else (
            "farkas", ((next(index for index, row in enumerate(rows) if row.numerator < 0), Fraction(1)),)
        )
    coefficients = np.array([row.coefficients for row in rows], dtype=float)
    rhs = np.array([float(row.rhs) for row in rows])
    primal = linprog(
        np.zeros(dimension), A_ub=coefficients, b_ub=rhs, bounds=(None, None), method="highs-ds"
    )
    if primal.success:
        point = tuple(Fraction(float(value)).limit_denominator(65536) for value in primal.x)
        if verify_point(rows, point):
            return "point", point
        active = np.flatnonzero(np.abs(coefficients @ primal.x - rhs) < 1e-7)
        independent = []
        for index in active:
            trial = independent + [index]
            if np.linalg.matrix_rank(coefficients[trial, :]) == len(trial):
                independent = trial
                if len(trial) == dimension:
                    break
        point = unique_solution(
            [rows[index].coefficients + (rows[index].rhs,) for index in independent], dimension
        )
        if point is not None and verify_point(rows, point):
            return "point", point
    elif primal.status == 2:
        dual = linprog(
            rhs, A_eq=np.vstack((coefficients.T, np.ones(len(rows)))), b_eq=np.r_[np.zeros(dimension), 1.0],
            bounds=(0, None), method="highs-ds"
        )
        if dual.success and dual.fun < 0:
            indices = tuple(int(index) for index in np.flatnonzero(dual.x > 1e-9))
            weighted = tuple((index, Fraction(float(dual.x[index])).limit_denominator(65536)) for index in indices)
            if verify_farkas(rows, weighted):
                return "farkas", weighted
            system = [
                tuple(rows[index].coefficients[column] for index in indices) + (0,)
                for column in range(dimension)
            ]
            weights = unique_solution(system + [(1,) * (len(indices) + 1)], len(indices))
            if weights is not None:
                weighted = tuple(zip(indices, weights))
                if verify_farkas(rows, weighted):
                    return "farkas", weighted
    return "inconclusive", None


def canonical_vector(vector):
    return vector if next(value for value in vector if value) > 0 else tuple(-value for value in vector)


@lru_cache(maxsize=None)
def short_vectors(kind, radius):
    contacts = {canonical_vector(vector) for vector in CONTACTS[kind]}
    vectors = {
        vector
        for vector in itertools.product(range(-radius, radius + 1), repeat=3)
        if any(vector) and gcd(*vector) == 1 and vector == canonical_vector(vector) and vector not in contacts
    }
    return tuple(sorted(vectors, key=lambda vector: (sum(abs(value) for value in vector), vector)))


def upper_strict_below(row, box, support):
    """Is a·x < b certified on the box or directly by a matching row?"""
    direct = support.get(row.coefficients)
    if direct is not None and direct.numerator * row.denominator < row.numerator * direct.denominator:
        return True
    lower, upper = box
    box_maximum = sum(
        coefficient * (upper[index] if coefficient >= 0 else lower[index])
        for index, coefficient in enumerate(row.coefficients)
    )
    return row.denominator * box_maximum < row.numerator * GRID


def short_precheck(polytope, radius=1, branch_depth=0, box=None, rows=None):
    """Check closed disjunctions a_f·Bn >= b_f with dyadic bounds."""
    required = tuple(
        tuple(polytope.row(vector, facet) for facet in range(14))
        for vector in short_vectors(polytope.kind, radius)
    )
    visited = 0

    def search(rows, box, depth):
        nonlocal visited
        visited += 1
        while True:
            box = contract(rows, box)
            if box is None:
                return True
            support = {row.coefficients: row for row in rows}
            force = []
            branch = None
            for arms in required:
                choices = []
                for arm in arms:
                    lower = support.get(arm.negate().coefficients)
                    if lower is not None and lower.rhs <= -arm.rhs:
                        break
                    if not upper_strict_below(arm, box, support):
                        choices.append(arm.negate())
                else:
                    if not choices:
                        return True
                    if len(choices) == 1:
                        force.append(choices[0])
                    elif branch is None or len(choices) < len(branch):
                        branch = choices
            if not force:
                break
            updated = consolidate(rows + tuple(force))
            if updated == rows:
                break
            rows = updated
        if depth and branch is not None:
            return all(search(consolidate(rows + (arm,)), box, depth - 1) for arm in branch)
        return False

    excluded = search(polytope.rows if rows is None else rows,
                      initial_box(polytope) if box is None else box, branch_depth)
    return excluded, visited


def classify(kind, labels, short_radius, branch_depth):
    polytope = contact_polytope(kind, labels)
    if polytope is None:
        return {"decision": "equalities_empty"}
    result = {"dimension": polytope.dimension}
    if contract(polytope.rows, initial_box(polytope)) is None:
        return result | {"decision": "box_empty"}
    decision, certificate = numeric_lp(polytope.rows)
    if decision == "farkas":
        return result | {"decision": "linear_empty", "farkas": [(index, str(weight)) for index, weight in certificate]}
    if short_radius:
        excluded, visited = short_precheck(polytope, short_radius, branch_depth)
        result["short_nodes"] = visited
        if excluded:
            return result | {"decision": "short_empty"}
    if decision == "point":
        return result | {"decision": "witness", "point": [str(value) for value in certificate]}
    return result | {"decision": "unresolved"}


def verify_record(record):
    kind, labels, decision = (record[key] for key in ("kind", "labels", "decision"))
    polytope = contact_polytope(kind, labels)
    if decision == "equalities_empty":
        return polytope is None
    if polytope is None or polytope.dimension != record.get("dimension"):
        return False
    if decision == "box_empty":
        return contract(polytope.rows, initial_box(polytope)) is None
    if decision == "linear_empty":
        return verify_farkas(polytope.rows, [(index, Fraction(weight)) for index, weight in record["farkas"]])
    if decision == "short_empty":
        return short_precheck(polytope, record["short_radius"], record["branch_depth"])[0]
    if decision == "witness":
        point = tuple(Fraction(value) for value in record["point"])
        if len(point) != polytope.dimension or not verify_point(polytope.rows, point):
            return False
        basis = polytope.basis(point)
        for vector, facet in zip(CONTACTS[kind], labels):
            product = tuple(sum(value * coordinate for value, coordinate in zip(row, vector)) for row in basis)
            values = tuple(sum(value * coordinate for value, coordinate in zip(normal, product)) for normal in NORMALS)
            if values[facet - 1] != SUPPORTS[facet - 1] or any(value > support for value, support in zip(values, SUPPORTS)):
                return False
        return True
    return decision == "unresolved"


def input_cases(args):
    if args.facets:
        yield tuple(map(int, args.facets.split(",")))
        return
    path = args.csv or Path(__file__).with_name(f"round2_orbits_{args.kind}.csv")
    with path.open(newline="", encoding="utf-8-sig") as file:
        rows = csv.DictReader(file)
        columns = [f"f{index + 1}" for index in range(len(CONTACTS[args.kind]))]
        if rows.fieldnames is None or not set(columns) <= set(rows.fieldnames):
            raise ValueError(f"expected CSV columns {', '.join(columns)}")
        end = args.start + args.limit if args.limit is not None else None
        for row in itertools.islice(rows, args.start, end):
            yield tuple(int(row[column]) for column in columns)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", choices=CONTACTS)
    parser.add_argument("--facets", help="Comma-separated, 1-based facet labels")
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--short-radius", type=int, default=0)
    parser.add_argument("--branch-depth", type=int, default=0)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    counts = Counter()
    if args.verify:
        with args.verify.open(encoding="utf-8") as file:
            certificates = enumerate(file, args.start)
            if args.kind:
                aligned = itertools.zip_longest(certificates, input_cases(args))
            else:
                aligned = ((certificate, None) for certificate in certificates)
            for certificate, labels in aligned:
                if certificate is None or (args.kind and labels is None):
                    raise RuntimeError("certificate and input CSV have different lengths")
                index, line = certificate
                record = json.loads(line)
                if args.kind and (record["kind"] != args.kind or
                                  tuple(record["labels"]) != labels or record["index"] != index):
                    raise RuntimeError(f"case mismatch at index {index}")
                if not verify_record(record):
                    raise RuntimeError(f"invalid certificate at index {index}")
                counts[record["decision"]] += 1
        print("Checked with exact arithmetic:", dict(sorted(counts.items())))
        return
    if args.kind is None or min(args.start, args.short_radius, args.branch_depth) < 0:
        parser.error("select a kind and use nonnegative limits")
    output = args.output.open("w", encoding="utf-8", newline="\n") if args.output else None
    dimensions = Counter()
    try:
        for index, labels in enumerate(input_cases(args), args.start):
            result = classify(args.kind, labels, args.short_radius, args.branch_depth)
            record = result | {
                "index": index, "kind": args.kind, "labels": labels,
                "short_radius": args.short_radius, "branch_depth": args.branch_depth,
            }
            counts[result["decision"]] += 1
            dimensions[result.get("dimension", "inconsistent")] += 1
            if output:
                output.write(json.dumps(record, separators=(",", ":")) + "\n")
            elif args.facets:
                print(json.dumps(record))
    finally:
        if output:
            output.close()
    print("Counts:", dict(sorted(counts.items())))
    print("Affine dimensions:", dict(dimensions))


if __name__ == "__main__":
    main()
