import itertools
import os

import numpy as np
from scipy.optimize import minimize


NORMALS = np.array(
    [(1.0, 0.0, 0.0), (-1.0, 0.0, 0.0)]
    + [
        (s / 2, u * y / 2, u * z / 2)
        for s, u in itertools.product((1, -1), repeat=2)
        for y, z in ((1, 0), (0, 1), (1, -1))
    ]
)
BOX = np.array([1.0, 2.0, 2.0])
BASE = np.array([[1.0, 0.5, 0.5], [0.0, 1.5, 0.5], [0.0, 0.5, 1.5]])


def representatives(bounds):
    return np.array([
        v for v in itertools.product(*(range(-bound, bound + 1) for bound in bounds))
        if v != (0, 0, 0) and next(x for x in v if x) > 0
    ])


def det(data):
    x, y, z = data.reshape((3, 3))
    return np.dot(x, np.cross(y, z))


def gradient(data):
    x, y, z = data.reshape((3, 3))
    return np.r_[np.cross(y, z), np.cross(z, x), np.cross(x, y)]


def validation(matrix):
    if np.linalg.det(matrix) <= 0.1:
        return False, float("nan")
    coeff_bounds = np.floor(np.abs(np.linalg.inv(matrix)) @ BOX + 1e-8).astype(int)
    if max(coeff_bounds) > 12:
        return False, float("nan")
    rows = representatives(coeff_bounds)
    if rows.size == 0:
        return True, float("inf")
    minimum = np.max(rows @ matrix.T @ NORMALS.T, axis=1).min()
    return minimum >= 1 - 1e-7, minimum


def main():
    rng = np.random.default_rng(5017)
    limit = int(os.environ.get("PACKING_SEARCH_TRIALS", "1500"))
    trial_rows = representatives((2, 2, 2))
    best = BASE
    best_det = det(BASE.ravel())
    pool = [BASE]
    print("base", best_det, validation(BASE), flush=True)

    for attempt in range(limit):
        center = pool[int(rng.integers(len(pool)))] if attempt % 3 else best
        scale = rng.choice([0.001, 0.03, 0.1, 0.2, 0.35, 0.6])
        guess = center + rng.normal(scale=scale, size=(3, 3))
        normals = NORMALS[np.argmax(trial_rows @ guess.T @ NORMALS.T, axis=1)]
        jacobian = np.einsum("ki,kj->kij", normals, trial_rows).reshape((-1, 9))
        result = minimize(
            det, guess.ravel(), jac=gradient, method="SLSQP",
            bounds=[(x-1, x+1) for x in center.ravel()],
            constraints={
                "type": "ineq",
                "fun": lambda x: jacobian @ x - 1,
                "jac": lambda x: jacobian
            },
            options={"maxiter": 70, "ftol": 1e-10}
        )
        candidate = result.x.reshape((3, 3))
        if result.fun > 2.8 or not validation(candidate)[0]:
            continue
        if result.fun + 1e-7 < best_det:
            best, best_det = candidate, result.fun
            print("improved", attempt, repr(best_det), flush=True)
            print(best.tolist(), flush=True)
        if len(pool) < 50 and not any(np.linalg.norm(basis-candidate) < 0.05 for basis in pool):
            pool.append(candidate)
    print("best", best_det, best.tolist(), "pool", len(pool), flush=True)


if __name__ == "__main__":
    main()
