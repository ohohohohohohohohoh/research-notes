"""Generate rational inequality certificates for the Type II support claim."""

from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog


def main():
    cross_normals = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    normals = np.array(
        [(1, 0, 0), (-1, 0, 0)]
        + [(sign, *normal) for sign in (1, -1) for normal in cross_normals],
        dtype=int,
    )
    support = np.array([1, 1] + [2] * 12, dtype=int)
    axes = np.eye(3, dtype=int)
    contacts = np.concatenate((axes, 1 - axes), axis=0)
    body_rows = np.array(
        [np.outer(vector, normal).reshape(-1) for vector in contacts for normal in normals]
    )
    body_rhs = np.tile(support, len(contacts))
    body_count = len(body_rows)
    multiplier_bounds = [(0, None)] * body_count + [(None, None)] * 3
    objective = [1] * body_count + [0] * 3
    certificates = []

    for outer in (0, 2):
        target = np.tile(normals[outer], 3)
        for triple in combinations_with_replacement(range(14), 3):
            equations = [
                np.outer(axis, normals[face]).reshape(-1)
                for axis, face in zip(axes, triple)
            ]
            rows = np.vstack((body_rows, equations))
            rhs = np.concatenate((body_rhs, support[list(triple)]))
            result = linprog(
                objective,
                A_eq=rows.T,
                b_eq=target,
                A_ub=[rhs],
                b_ub=[support[outer]],
                bounds=multiplier_bounds,
                method="highs",
            )
            if not result.success:
                raise RuntimeError((outer, triple, result.message))

            coefficients = [Fraction(float(value)).limit_denominator(10000) for value in result.x]
            exact_row = [
                sum(coefficient * int(row[j]) for coefficient, row in zip(coefficients, rows))
                for j in range(9)
            ]
            exact_rhs = sum(coefficient * int(value) for coefficient, value in zip(coefficients, rhs))
            if (
                any(coefficient < 0 for coefficient in coefficients[:body_count])
                or exact_row != target.tolist()
                or exact_rhs > int(support[outer])
            ):
                raise RuntimeError(("Rational verification failed", outer, triple))

            sparse = [
                [i, coefficient.numerator, coefficient.denominator]
                for i, coefficient in enumerate(coefficients, 1)
                if coefficient
            ]
            certificates.append([outer + 1, *(face + 1 for face in triple), sparse])

    destination = Path(__file__).with_name("round2_type2_farkas.json")
    with destination.open("w", encoding="utf-8") as stream:
        stream.write("[\n")
        stream.write(",\n".join(json.dumps(row, separators=(",", ":")) for row in certificates))
        stream.write("\n]\n")
    print(f"Exact rational verification passed for all {len(certificates)} certificates")


if __name__ == "__main__":
    main()
