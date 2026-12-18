"""Search for alternative critical-lattice branches at rational mixed slopes."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from round2_counter_search import BOX, det, gradient, integer_vectors, random_basis, reduce_basis


DEFAULT_SLOPES = ("1/10000", "1/1000", "1/100", "1/50", "1/25", "1/12", "1/8",
                  "1/6", "1/5", "1/4", "3/10", "1/3", "3/8", "2/5", "9/20",
                  "49/100", "499/1000")
PRISM_BASE = np.array([[1, 0, 0], [0, 2, 1], [0, 1, 2]], dtype=float)
DIRECT = np.array([[1, 0, 0], [-1, 0, 0]], dtype=float)
HEX_FORMS = np.array([[1, 0], [0, 1], [1, -1], [-1, 0], [0, -1], [-1, 1]]) / 2


def normals(slope):
    return np.vstack((DIRECT, np.column_stack((np.repeat([slope, -slope], 6), np.tile(HEX_FORMS, (2, 1))))))


def endpoint_branch(slope):
    c = 2 * slope
    difference = 2 * (2-c) / (12 - 5*c + np.sqrt(144 - 96*c + 13*c*c))
    x, y = (1+difference)/2, (1-difference)/2
    z = 1-c/2
    return np.array([[1,x,y], [c*(1-2*x),2-c*x,z], [c*(1-2*y),2-2*c*y-z,2-c*y]])


def shortest(basis, support):
    upper = (basis.T @ support.T).max(axis=1).min()
    bounds = np.floor(np.abs(np.linalg.inv(basis)) @ (upper * BOX) + 1e-8).astype(int)
    if max(bounds) > 12:
        return None
    rows = integer_vectors(tuple(bounds))
    scores = (rows @ basis.T @ support.T).max(axis=1)
    return float(scores.min())


def normalize(basis, support):
    if abs(np.linalg.det(basis)) < 0.03:
        return None
    basis = reduce_basis(basis)
    length = shortest(basis, support)
    return None if length is None else basis / length


def initial_matrix(index, rng, slope, reference):
    if index == 0:
        return reference
    family = index % 10
    if family >= 6:
        value = PRISM_BASE.copy()
        if family in (6, 7):
            value[0, 1:] = rng.uniform(-0.5, 0.5, 2)
        else:
            value[1:, 0] = value[1:, 1:] @ rng.uniform(-0.5, 0.5, 2)
        amplitude = rng.choice([0, min(slope, 0.07), 0.05])
        return value + amplitude * rng.normal(size=(3, 3))
    distort = rng.choice([0, 0.12, 0.28, 0.43, 0.6])
    return random_basis(rng, family, distort)


def solve_cell(basis, rows, support):
    directions = support[np.argmax(rows @ basis.T @ support.T, axis=1)]
    coefficients = np.einsum("ki,kj->kij", directions, rows).reshape((-1, 9))
    center = basis.ravel()
    result = minimize(
        det, center, jac=gradient, method="SLSQP",
        bounds=list(zip(center - 0.8, center + 0.8)),
        constraints={
            "type": "ineq", "fun": lambda x: coefficients @ x - 1,
            "jac": lambda x: coefficients,
        },
        options={"maxiter": 70, "ftol": 1e-11},
    )
    return normalize(result.x.reshape((3, 3)), support)


def trial(slope_string, trials, seed):
    slope = float(Fraction(slope_string))
    rng = np.random.default_rng(seed)
    support = normals(slope)
    branch = endpoint_branch(slope)
    expected = np.linalg.det(branch)
    branch_gauge = shortest(branch, support)
    rows = integer_vectors((2, 2, 2))
    distribution = Counter()
    best = None
    best_det = np.inf
    at_branch = 0
    margin = min(slope * 1e-4, 1e-8)
    for index in range(trials):
        base = normalize(initial_matrix(index, rng, slope, branch), support)
        if base is None:
            continue
        for _ in range(4):
            improved = solve_cell(base, rows, support)
            if improved is None:
                break
            difference = np.linalg.det(base) - np.linalg.det(improved)
            if difference < -1e-7:
                break
            base = improved
            if difference < 1e-8:
                break
        value = np.linalg.det(base)
        if abs(value - expected) < 2e-7:
            at_branch += 1
        distribution[f"{value:.8f}"] += 1
        if value < best_det:
            best_det, best = value, base
        if value < expected - margin:
            print(f"potential improvement at lambda={slope_string} trial={index}:", value, base.tolist(), flush=True)
            break
    report = {"lambda": slope_string, "branch_det": float(expected), "branch_gauge": branch_gauge,
              "best": float(best_det), "best_normalized_basis": best.tolist(), "starts": distribution.total(),
              "near_branch": at_branch, "frequent": distribution.most_common(5),
              "improvement": bool(best_det < expected - margin)}
    print(json.dumps(report), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slopes", nargs="+", default=DEFAULT_SLOPES)
    parser.add_argument("--seed", type=int, default=410269)
    parser.add_argument("--trials", type=int, default=500)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = [trial(slope, args.trials, args.seed+i) for i, slope in enumerate(args.slopes)]
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
