"""Generate rational certificates uniform in the closed parameter interval."""

from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog

EXCEPTIONS = {(3, 1, 2, face) for face in (4, 8, 10, 14)}


def main():
    cross_normals = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    normals = np.array(
        [(1, 0, 0), (-1, 0, 0)]
        + [(sign, *normal) for sign in (1, -1) for normal in cross_normals],
        dtype=int,
    )
    constant = np.array([0, 0] + [2] * 12, dtype=int)
    slope = np.array([1, 1] + [0] * 12, dtype=int)
    axes = np.eye(3, dtype=int)
    contacts = np.concatenate((axes, 1 - axes), axis=0)
    body_rows = np.array(
        [
            np.append(np.outer(vector, normal).reshape(-1), -derivative)
            for vector in contacts
            for normal, derivative in zip(normals, slope)
        ]
        + [[0] * 9 + [1], [0] * 9 + [-1]]
    )
    body_rhs = np.concatenate((np.tile(constant, len(contacts)), [1, 0]))
    body_count = len(body_rows)
    bounds = [(0, None)] * body_count + [(None, None)] * 3
    objective = [1] * body_count + [0] * 3
    certificates = []
    counts = {"bound": 0, "zero_r": 0, "exception": 0}

    for outer in (0, 2):
        for triple in combinations_with_replacement(range(14), 3):
            key = (outer + 1, *(face + 1 for face in triple))
            equations = [
                np.append(np.outer(axis, normals[face]).reshape(-1), -slope[face])
                for axis, face in zip(axes, triple)
            ]
            rows = np.vstack((body_rows, equations))
            rhs = np.concatenate((body_rhs, constant[list(triple)]))
            target = np.append(np.tile(normals[outer], 3), -slope[outer])
            plans = [("bound", target, int(constant[outer])), ("zero_r", [0] * 9 + [1], 0)]
            if key in EXCEPTIONS:
                target[-1] = 2
                plans = [("exception", target, 3)]

            for mode, target_row, limit in plans:
                result = linprog(
                    objective,
                    A_eq=rows.T,
                    b_eq=target_row,
                    A_ub=[rhs],
                    b_ub=[limit],
                    bounds=bounds,
                    method="highs",
                )
                if result.success:
                    break
            else:
                raise RuntimeError(("No certificate", key))

            coefficients = [Fraction(float(value)).limit_denominator(10000) for value in result.x]
            exact_row = [
                sum(coefficient * int(row[j]) for coefficient, row in zip(coefficients, rows))
                for j in range(10)
            ]
            exact_rhs = sum(coefficient * int(value) for coefficient, value in zip(coefficients, rhs))
            if (
                any(coefficient < 0 for coefficient in coefficients[:body_count])
                or exact_row != list(target_row)
                or exact_rhs > limit
            ):
                raise RuntimeError(("Rational verification failed", key, mode))

            sparse = [
                [index, coefficient.numerator, coefficient.denominator]
                for index, coefficient in enumerate(coefficients, 1)
                if coefficient
            ]
            certificates.append([*key, mode, sparse])
            counts[mode] += 1

    destination = Path(__file__).with_name("mix_type2_farkas.json")
    with destination.open("w", encoding="utf-8") as stream:
        stream.write("[\n")
        stream.write(",\n".join(json.dumps(row, separators=(",", ":")) for row in certificates))
        stream.write("\n]\n")
    print(f"Exact rational verification passed for all {len(certificates)} certificates: {counts}")


if __name__ == "__main__":
    main()
