"""Multi-start numerical search for a lattice denser than the known candidate."""

import argparse
from collections import Counter
from functools import lru_cache

import numpy as np
from scipy.optimize import differential_evolution, minimize
from scipy.spatial.transform import Rotation

from packing_search_numeric import BOX, NORMALS, det, gradient, representatives


HEX_COORDINATES = np.array([[1, 0, 0], [0, 1, 1 / np.sqrt(3)], [0, 0, 2 / np.sqrt(3)]])
METRIC = np.diag([1.0, 0.6, 0.6]) @ np.linalg.inv(HEX_COORDINATES)
P = (np.sqrt(61) - 7) / 12
REFERENCE = np.array([[1, 0.5+P, 0.5-P], [-2*P, 1.5-P, 0.5], [2*P, 0.5+2*P, 1.5+P]])
G0 = (901 - 61 * np.sqrt(61)) / 216
SHAPES = np.array([
    np.eye(3),
    [[0, 1, 1], [1, 0, 1], [1, 1, 0]],
    [[-1, 1, 1], [1, -1, 1], [1, 1, -1]],
    METRIC @ REFERENCE,
    [[1, 0.5, 0.5], [0, np.sqrt(3)/2, np.sqrt(3)/6], [0, 0, np.sqrt(2/3)]],
])


def orthogonalize(basis):
    vectors = []
    mu = np.zeros((3, 3))
    lengths = np.zeros(3)
    for col in range(3):
        vector = basis[:, col].copy()
        for i, ortho in enumerate(vectors):
            mu[col, i] = basis[:, col] @ ortho / lengths[i]
            vector -= mu[col, i] * ortho
        vectors.append(vector)
        lengths[col] = vector @ vector
    return mu, lengths


def reduce_basis(basis):
    """Three-dimensional LLL column reduction in the fixed metric."""
    basis = basis.copy()
    col = 1
    for _ in range(60):
        mu, lengths = orthogonalize(METRIC @ basis)
        for i in range(col - 1, -1, -1):
            shift = np.rint(mu[col, i])
            if shift:
                basis[:, col] -= shift * basis[:, i]
                mu, lengths = orthogonalize(METRIC @ basis)
        if lengths[col] >= (0.85 - mu[col, col-1] ** 2) * lengths[col-1]:
            col += 1
            if col == 3:
                break
        else:
            basis[:, [col, col-1]] = basis[:, [col-1, col]]
            col = max(col - 1, 1)
    if np.linalg.det(basis) < 0:
        basis[:, 0] *= -1
    return basis


@lru_cache(maxsize=160)
def integer_vectors(bounds):
    return representatives(bounds)


def shortest_gauge(basis, shortest_upper):
    """Find the shortest gauge using a coefficient box containing all minimizers."""
    bounds = np.floor(np.abs(np.linalg.inv(basis)) @ (shortest_upper * BOX) + 1e-8).astype(int)
    if max(bounds) > 12:
        return None
    indices = integer_vectors(tuple(bounds))
    if indices.size == 0:
        raise RuntimeError("A shortest candidate must be included")
    return (indices @ basis.T @ NORMALS.T).max(axis=1).min()


def normalize(basis):
    if abs(np.linalg.det(basis)) < 0.03:
        return None
    basis = reduce_basis(basis)
    shortest_upper = (basis.T @ NORMALS.T).max(axis=1).min()
    shortest = shortest_gauge(basis, shortest_upper)
    return None if shortest is None else basis / shortest


def random_basis(rng, shape, distort):
    if shape == 5:
        sample = rng.normal(size=(3, 3))
        u, values, vt = np.linalg.svd(sample)
        values = np.clip(values, 0.48, 2.3)
        return np.linalg.inv(METRIC) @ u @ np.diag(values) @ vt
    rotation = Rotation.random(random_state=rng).as_matrix()
    shear = np.eye(3) + distort * np.triu(rng.normal(size=(3, 3)), 1)
    stretches = np.exp(distort * rng.normal(size=3))
    return np.linalg.inv(METRIC) @ rotation @ np.diag(stretches) @ shear @ SHAPES[shape]


def solve_cell(basis, rows):
    normals = NORMALS[np.argmax(rows @ basis.T @ NORMALS.T, axis=1)]
    jacobian = np.einsum("ki,kj->kij", normals, rows).reshape((-1, 9))
    flat = basis.ravel()
    result = minimize(
        det, flat, jac=gradient, method="SLSQP",
        bounds=list(zip(flat - 0.9, flat + 0.9)),
        constraints={
            "type": "ineq", "fun": lambda x: jacobian @ x - 1,
            "jac": lambda x: jacobian,
        },
        options={"maxiter": 60, "ftol": 5e-11},
    )
    return normalize(result.x.reshape((3, 3)))


def search(seed, trials, sweeps):
    rng = np.random.default_rng(seed)
    best_found = np.inf
    rows = integer_vectors((2, 2, 2))
    statistics = Counter()
    basin_sizes = Counter()
    for attempt in range(trials):
        shape = attempt % 6
        distort = rng.choice([0, .12, .28, .43, .6])
        basis = normalize(random_basis(rng, shape, distort))
        if basis is None:
            continue
        statistics[(shape, "starts")] += 1
        for sweep in range(sweeps):
            improved = solve_cell(basis, rows)
            if improved is None:
                break
            previous = np.linalg.det(basis)
            objective = np.linalg.det(improved)
            if objective > previous + 1e-6:
                break
            basis = improved
            if previous - objective < 1e-7:
                break
        objective = np.linalg.det(basis)
        if objective < best_found - 1e-8:
            best_found = objective
            print("new best", attempt, shape, f"{objective:.15g}", basis.tolist(), flush=True)
        if objective < G0 - 1e-7:
            print("POTENTIAL COUNTEREXAMPLE", attempt, shape, f"{objective:.15g}", basis.tolist(), flush=True)
            return
        if abs(objective - G0) < 1e-6:
            statistics[(shape, "known basin")] += 1
        basin_sizes[f"{objective:.7f}"] += 1
    print("starts and hits by family:", sorted(statistics.items()), flush=True)
    print("most frequent terminal determinants:", basin_sizes.most_common(15), flush=True)
    print("strict improvements found: 0; best sampled", f"{best_found:.15g}", flush=True)


def shape_matrices(parameters):
    parameters = np.atleast_2d(parameters)
    rotations = Rotation.from_rotvec(parameters[:, :3]).as_matrix()
    log_stretches = np.column_stack((parameters[:, 3:5], -parameters[:, 3:5].sum(axis=1)))
    stretches = np.exp(log_stretches)
    shears = np.repeat(np.eye(3)[None, :, :], len(parameters), axis=0)
    shears[:, [0, 0, 1], [1, 2, 2]] = parameters[:, 5:]
    return np.linalg.inv(METRIC) @ (rotations * stretches[:, None, :]) @ shears


def evolution(seed, iterations, check_box):
    rows = integer_vectors((2, 2, 2))
    physical_determinant = 1 / np.linalg.det(METRIC)

    def objective(transposed):
        matrices = shape_matrices(transposed.T)
        vectors = np.einsum("pij,kj->pki", matrices, rows)
        abs_t = np.abs(vectors[:, :, 0])
        z1, z2 = vectors[:, :, 1], vectors[:, :, 2]
        horizontal_norm = np.maximum(np.maximum(np.abs(z1), np.abs(z2)), np.abs(z1-z2))
        gauge = np.maximum(abs_t, (abs_t + horizontal_norm) / 2)
        shortest = gauge.min(axis=1)
        estimates = physical_determinant / shortest**3
        if check_box:
            promising = np.flatnonzero(estimates < 2.5)
            bounds = (np.abs(np.linalg.inv(matrices[promising])) @ BOX) * shortest[promising, None]
            for index in promising[np.any(bounds >= 3 - 1e-8, axis=1)]:
                exact = shortest_gauge(matrices[index], shortest[index])
                estimates[index] = 3 if exact is None else physical_determinant / exact**3
        return estimates

    ranges = [(-np.pi, np.pi)] * 3 + [(-0.82, 0.82)] * 2 + [(-0.55, 0.55)] * 3
    result = differential_evolution(
        objective, ranges, seed=seed, maxiter=iterations,
        updating="deferred", vectorized=True, polish=False,
        init="sobol", popsize=10, tol=1e-8,
    )
    basis = normalize(shape_matrices(result.x)[0])
    if basis is None:
        raise RuntimeError("Best evolution candidate could not be normalized")
    print("DE seed", seed, "iterations", result.nit, "box corrected", check_box, "objective", result.fun,
          "validated", np.linalg.det(basis), flush=True)
    for _ in range(5):
        polished = solve_cell(basis, rows)
        if polished is None or np.linalg.det(polished) > np.linalg.det(basis) + 1e-6:
            break
        basis = polished
    value = np.linalg.det(basis)
    if value < G0 - 1e-7:
        print("POTENTIAL COUNTEREXAMPLE", seed, f"{value:.15g}", basis.tolist(), flush=True)
    else:
        print("DE polished", f"{value:.15g}", basis.tolist(), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=52139)
    parser.add_argument("--trials", type=int, default=6000)
    parser.add_argument("--sweeps", type=int, default=4)
    parser.add_argument("--evolution-iterations", type=int)
    parser.add_argument("--check-box", action="store_true")
    args = parser.parse_args()
    if args.evolution_iterations is not None:
        evolution(args.seed, args.evolution_iterations, args.check_box)
    else:
        print(f"seed={args.seed} trials={args.trials} sweeps={args.sweeps} G0={G0:.15g}", flush=True)
        search(args.seed, args.trials, args.sweeps)
