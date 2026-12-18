"""Search for optima outside the six fixed-coordinate lattices."""

from collections import Counter
from fractions import Fraction
from itertools import product
import argparse
import json

import numpy as np

from mix_counter_search import (
    BOX, endpoint_branch, initial_matrix, integer_vectors, normals, normalize, solve_cell
)


def body_symmetries():
    hex_forms = {(1, 0), (0, 1), (1, -1), (-1, 0), (0, -1), (-1, 1)}
    rows = np.array(sorted(hex_forms))
    result = []
    for entries in product(range(-1, 2), repeat=4):
        matrix = np.array(entries).reshape((2,2))
        if abs(round(np.linalg.det(matrix))) != 1 or {tuple(v) for v in rows @ matrix} != hex_forms:
            continue
        for sign in (1, -1):
            change = np.eye(3,dtype=int)
            change[0,0] = sign
            change[1:,1:] = matrix
            result.append(change)
    assert len(result) == 24
    return result


def reference_orbit(basis):
    representatives = {}
    cap = basis[:,0]
    for symmetry in body_symmetries():
        direction = (symmetry @ cap)[1:] * symmetry[0,0] / cap[2]
        key = tuple(int(x) for x in np.rint(direction))
        representatives.setdefault(key,symmetry @ basis)
    assert len(representatives) == 6
    return representatives


def distance_to_orbit(basis, orbit):
    best = (float("inf"), None)
    for direction, member in orbit.items():
        integer_change = np.rint(np.linalg.solve(member,basis)).astype(int)
        if abs(round(np.linalg.det(integer_change))) == 1:
            residual = np.max(np.abs(member @ integer_change - basis))
            best = min(best,(float(residual),direction))
    return best


def contact_spectrum(basis, support, tol):
    box = np.floor((1+tol) * (np.abs(np.linalg.inv(basis)) @ BOX) + 1e-8).astype(int)
    vectors = integer_vectors(tuple(box))
    vals = vectors @ basis.T @ support.T
    maxima = vals.max(axis=1)
    subset = np.abs(maxima - 1) < tol
    used = vectors[subset]
    max_ids = (np.abs(vals[subset] - 1) < tol).sum(axis=1)
    distinct_classes = len({tuple(n % 2) for n in used})
    return len(used), tuple(sorted(int(n) for n in max_ids)), distinct_classes


def run(slope_text, attempts, seed):
    slope = float(Fraction(slope_text))
    rng = np.random.default_rng(seed)
    support = normals(slope)
    reference = endpoint_branch(slope)
    orbit = reference_orbit(reference)
    rows = integer_vectors((2,2,2))
    target = np.linalg.det(reference)
    groups = Counter()
    spectra = Counter()
    near = 0
    max_gap = 0.0
    suspects = []
    for index in range(attempts):
        start = initial_matrix(index+1,rng,slope,reference)
        basis = normalize(start,support)
        if basis is None:
            continue
        for _ in range(5):
            next_basis = solve_cell(basis,rows,support)
            if next_basis is None:
                break
            improvement = np.linalg.det(basis) - np.linalg.det(next_basis)
            if improvement < -1e-7:
                break
            basis = next_basis
            if improvement < 1e-10:
                break
        value = np.linalg.det(basis)
        if value < target - 1e-8:
            suspects.append({"basis":basis.tolist(),"det_error":float(value-target),"spectrum":None})
            continue
        if value > target + 1e-8:
            continue
        near += 1
        distance, direction = distance_to_orbit(basis,orbit)
        spectrum = contact_spectrum(basis,support,2e-5)
        if distance < 1e-4:
            groups[str(direction)] += 1
            max_gap = max(max_gap,distance)
        else:
            suspects.append({"basis":basis.tolist(),"det_error":float(value-target),"spectrum":spectrum})
        spectra[str(spectrum)] += 1
    print(json.dumps({"lambda":slope_text,"attempts":attempts,"near":near,"directions":groups,
                      "spectra":spectra,"max_residual":max_gap,"suspects":suspects}),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--attempts",type=int,default=250)
    parser.add_argument("--slopes",nargs="+",default=["1/100","1/8","1/4","3/8","49/100","1/2"])
    args = parser.parse_args()
    for index, slope in enumerate(args.slopes):
        run(slope,args.attempts,262753+index)
