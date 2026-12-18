"""Five-real-parameter certificate. Units, modelling assumptions and
   one-sided errors are specified in four_level.tex. No fast/TF32 matmul."""

import argparse
import itertools
import os
import time
from functools import lru_cache
from math import factorial, gcd

os.environ.setdefault("MKL_THREADING_LAYER", "SEQUENTIAL")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import torch
from four_level_grid import PAIRS, make_grid, cartesian_phase_grid

DEV = "cuda" if torch.cuda.is_available() else "cpu"
torch.set_num_threads(4)
torch.set_float32_matmul_precision("highest")
torch.backends.cuda.matmul.allow_tf32 = False
torch.backends.cuda.matmul.allow_bf16_reduced_precision_reduction = False
F32 = torch.float32
MASS = np.array([1.0, 1.0, 2.0, 6.0])
COR = np.array(list(itertools.product((0, 1), repeat=5)), dtype=np.int64)


def coords(chart, scale):
    others = [i for i in range(4) if i != chart]
    base = np.zeros(4, complex)
    base[chart] = 1
    raw = np.zeros((5, 4), complex)
    raw[0, others[0]] = 1
    raw[1, others[1]] = 1
    raw[2, others[1]] = 1j
    raw[3, others[2]] = 1
    raw[4, others[2]] = 1j
    dilation = scale ** np.arange(4) if chart == 0 else np.ones(4)
    mult = np.array([1.0, 1.0, 0.5, 0.25]) * dilation
    low = np.array([0.0, -1.0, 0.0, -1.0, -1.0])
    span = np.array([1.0, 2.0, 1.0, 2.0, 2.0])
    return (base + low @ raw) * mult, (raw * mult) * span[:, None]


def density(f):
    out = []
    for i, j in PAIRS:
        v = f[:, i].conj() * f[:, j]
        if i == j:
            out.append(v.real)
        else:
            out.extend([2 * v.real, -2 * v.imag])
    return np.stack(out, axis=1)


@lru_cache(None)
def device_grid(den, chart):
    u, vm, w = make_grid(den, chart)
    g = torch.tensor(u.T.copy(), dtype=F32, device=DEV)
    return g, g.abs(), torch.tensor(vm.T.copy(), device=DEV), torch.tensor(w, dtype=F32, device=DEV)


def numerators(f, var, den, chart):
    g, ag, _, w = device_grid(den, chart)
    shift = torch.as_tensor(var, dtype=F32, device=DEV) @ g[:4].clamp(min=0)
    shift = shift * (1 + 5e-6) + 1e-6 * w
    allq = density(f)
    if den >= 4 and len(f) >= 64:
        low = allq.min(0)
        high = allq.max(0)
        center = torch.as_tensor((low + high) / 2, dtype=F32, device=DEV)
        half = torch.as_tensor((high - low) / 2, dtype=F32, device=DEV)
        upper = center @ (-g) + (half + 2e-5 * (center.abs() + half)) @ ag + shift + 2e-6 * w
        active = upper >= 0
        g = g[:, active]
        ag = ag[:, active]
        shift = shift[active]
    out = []
    batch_size = max(16, min(2048, 22000000 // max(1, len(shift))))
    for start in range(0, len(f), batch_size):
        q = torch.tensor(allq[start : start + batch_size], dtype=F32, device=DEV)
        y = q @ (-g)
        y.add_(q.abs() @ ag, alpha=5e-6)
        y.add_(shift).clamp_min_(0)
        out.append(y.sum(1, dtype=torch.float64).cpu().numpy())
    tail = 4e-22 * (
        (abs(f[:, 1]) ** 2 + 408 * abs(f[:, 2]) ** 2 + (9 * 10408 + 6) * abs(f[:, 3]) ** 2)
        + var @ np.array([1, 102, 10410, 1062448 + 18 * 102])
    )
    return np.concatenate(out) * (1 + 1e-8) + tail + 1e-25


def supports(f, den, chart):
    _, _, v, _ = device_grid(den, chart)
    return phase_support(f, v)


def phase_support(f, v):
    t = torch.tensor(f, device=DEV)
    val = t @ v
    ph = val.conj() / (val.abs().clamp_min(1e-150)) * (1 - 1e-12)
    if (ph.real.square() + ph.imag.square()).max().item() > 1 - 1e-14:
        raise ArithmeticError("support phase")
    return phase_moments(ph, v).cpu().numpy()


def phase_moments(ph, v):
    # Short complex dot products also give a roundoff bound independent of
    # the backend's choice of summation order on fine spatial meshes.
    n = v.shape[1]
    width = gcd(n, 256) if n > 512 else n
    left = ph.reshape(len(ph), -1, width).permute(1, 0, 2)
    right = v.reshape(4, -1, width).permute(1, 2, 0)
    return torch.bmm(left, right).sum(0)


@lru_cache(None)
def cart_device(den):
    c, terms, v = cartesian_phase_grid(den)
    return torch.tensor(c, device=DEV), terms, torch.tensor(v, device=DEV)


@lru_cache(None)
def plane_grid(bucket):
    den = 4
    _, terms, vs = cart_device(den)
    slope = bucket / (8 * 2 * den)
    return sum((-1j * slope) ** q / factorial(q) * v for (p, q), v in zip(terms, vs) if p == 0)


def plane_support(f):
    # Adaptive constant cell phases times a fixed Cartesian linear phase jet.
    buckets = np.clip(np.rint(8 * f[:, 1].real).astype(int), 0, 8)
    ell = np.empty_like(f)
    for bucket in np.unique(buckets):
        ids = buckets == bucket
        ell[ids] = phase_support(f[ids], plane_grid(int(bucket)))
    return ell


def cart_support(f, den):
    # On each Cartesian cell multiply by an admissible cubic Taylor phase.
    # The remaining constant phase is chosen only after the exact cell moments.
    z, terms, vs = cart_device(den)
    t = torch.tensor(f, device=DEV)
    a, b, c, d = t.T[:, :, None]
    val = a + z * (b + z * (c + z * d))
    grad = (b + z * (2 * c + 3 * d * z)) / torch.where(val.abs() > 1e-80, val, 1)
    x = grad.imag / (2 * den)
    y = grad.real / (2 * den)
    rescale = torch.clamp(1.5 / (x.abs() + y.abs()).clamp_min(1e-100), max=1)
    x = x * rescale
    y = y * rescale
    assert (x.abs() + y.abs()).max().item() < 1.51
    coeff = [(-1j) ** (p + q) / factorial(p) / factorial(q) * x**p * y**q for p, q in terms]
    means = sum(co * (t @ v) for co, v in zip(coeff, vs))
    ph = means.conj() / means.abs().clamp_min(1e-150) * (1 - 1e-12)
    assert (ph.real.square() + ph.imag.square()).max().item() < 1 - 1e-14
    return sum(phase_moments(ph * co, v) for co, v in zip(coeff, vs)).cpu().numpy()


@lru_cache(None)
def moment_matrix():
    mon = [(1, k) for k in range(5)] + [(2, k) for k in range(3)] + [(3, 0)]

    def gamma_upper(twice):
        n = twice // 2
        if twice % 2 == 0:
            return factorial(n)
        return factorial(2 * n + 2) * 1.772454 / (4 ** (n + 1) * factorial(n + 1))

    weights = np.array(
        [
            [
                gamma_upper(2 * k + j) / factorial(k) * factorial(2 * l + n) / factorial(2 * l)
                for n, j in ([(0, j) for j in range(7)] + mon)
            ]
            for l, k in mon
        ]
    )
    return weights, np.array([factorial(k) * factorial(2 * l) for l, k in mon])


def midpoint(f, r):
    a, b, c, d = f.T
    A, B, C, D = (abs(f) + r + 1e-14).T
    al, bl, cl, dl = np.maximum(0, abs(f) - r - 1e-14).T
    lo0 = (
        abs(2 * a * c - b * b)
        - 2 * (abs(a) * r[2] + abs(c) * r[0] + r[0] * r[2])
        - 2 * abs(b) * r[1]
        - r[1] ** 2
        - 1e-13
    )
    lo1 = (
        abs(6 * a * d - 2 * b * c)
        - 6 * (abs(a) * r[3] + abs(d) * r[0] + r[0] * r[3])
        - 2 * (abs(b) * r[2] + abs(c) * r[1] + r[1] * r[2])
        - 1e-13
    )
    j = np.maximum.reduce([lo0, 0.886 * np.maximum(0, lo1), 2 * cl**2, 5.31 * cl * dl, 6 * dl**2])
    extra = 2 * (C * C + 2 * B * D + 2 * C * D + 3 * D * D) + 6 * D * D
    simple = (1 - 1e-12) * j * j / (4 * (A * A + B * B + 2 * C * C + 6 * D * D + j + extra))
    # Each entry is a coefficient of U^(2l) M^k in P(M+U)P(M-U).
    jb = [
        2 * a * c - b * b,
        6 * a * d - 2 * b * c,
        -2 * c * c,
        -4 * c * d,
        -3 * d * d,
        c * c - 2 * b * d,
        2 * c * d,
        3 * d * d,
        -d * d,
    ]

    def prod(i, k):
        return abs(f[:, i]) * r[k] + abs(f[:, k]) * r[i] + r[i] * r[k]

    je = [
        2 * prod(0, 2) + prod(1, 1),
        6 * prod(0, 3) + 2 * prod(1, 2),
        2 * prod(2, 2),
        4 * prod(2, 3),
        3 * prod(3, 3),
        prod(2, 2) + 2 * prod(1, 3),
        2 * prod(2, 3),
        3 * prod(3, 3),
        prod(3, 3),
    ]
    jabs = np.abs(np.column_stack(jb))
    er = np.column_stack(je) + 1e-14
    low = np.maximum(jabs - er, 0)
    low[:, 2] = 2 * cl**2
    low[:, 3] = 4 * cl * dl
    low[:, 4] = 3 * dl**2
    low[:, 6] = 2 * cl * dl
    low[:, 7] = 3 * dl**2
    low[:, 8] = dl**2
    upper = abs(f) + r + 1e-14
    power = np.column_stack(
        [sum(upper[:, i] * upper[:, k - i] for i in range(4) if 0 <= k - i < 4) for k in range(7)]
    )
    kernel = np.column_stack((power, jabs + er))
    weights, norm = moment_matrix()
    fuller = (low**2 * norm / (kernel @ weights.T)).sum(1) * (0.25 - 1e-12)
    return np.maximum(simple, fuller)


def vertex_ids(box, depth):
    # Mixed-radix exact indices (or explicit sorting at exceptional depths).
    verts = box[:, None, :] + COR
    if depth >= 12:
        pts, inv = np.unique(verts.reshape(-1, 5), axis=0, return_inverse=True)
    else:
        radix = 2**depth + 1
        keys = verts @ np.array([radix**i for i in range(5)], dtype=np.int64)
        ids, inv = np.unique(keys, return_inverse=True)
        pts = np.column_stack([(ids // radix**i) % radix for i in range(5)])
    return pts, inv.reshape(-1, 32)


def check(box, depth, chart, scale, den, goal):
    offset, axis = coords(chart, scale)
    size = 2.0 ** (-depth)
    f = offset + (box + 0.5) @ (axis * size)
    rad = np.sum(abs(axis), axis=0) * size / 2
    var = np.sum(abs(axis) ** 2, axis=0) * (size / 2) ** 2
    pts, ix = vertex_ids(box, depth)
    fv = offset + pts @ (axis * size)
    num = numerators(fv, var, den, chart)[ix]
    ok = goal * midpoint(f, rad) > num.max(axis=1) + 1e-24
    if ok.all():
        return ok
    ids = np.flatnonzero(~ok)
    m = abs(fv) ** 2 @ MASS

    def test(ids, ell):
        slope = abs(ell @ axis.T) + 2e-11
        pen = np.maximum(slope**2 - (abs(axis) ** 2 @ MASS), 0).sum(1) * (size / 2) ** 2
        value = np.maximum(abs(np.einsum("nij,nj->ni", fv[ix[ids]], ell)) - 1e-10, 0.0)
        ok[ids] = np.all(
            goal * (value * value - m[ix[ids]] - pen[:, None]) > num[ids] + 1e-13, axis=1
        )

    support_den = max(den, 8) if goal < 1 else den
    test(ids, supports(f[ids], support_den, chart))
    if chart == 0 and goal < 1:
        ids = np.flatnonzero(~ok)
        if len(ids):
            test(ids, plane_support(f[ids]))
    if chart == 0 and ((goal >= 1 and den <= 4) or (goal < 1 and den == 16 and depth >= 6)):
        ids = np.flatnonzero(~ok)
        cart_den = min(den, 4)
        for at in range(0, len(ids), max(8, 128 // cart_den**2)):
            sub = ids[at : at + max(8, 128 // cart_den**2)]
            test(sub, cart_support(f[sub], cart_den))
    return ok


def run(chart, scale, goal, maxdepth, part, parts, verbose):
    start = time.monotonic()
    off, axis = coords(chart, scale)
    counter = {}
    maximum = 0
    volume = 0
    skipped = 0
    last_report = start
    # Split into disjoint independent level-one sectors if requested.
    stack = [(1, COR[part::parts])]
    while stack:
        depth, box = stack.pop()
        if not len(box):
            continue
        width = 2.0 ** (-depth)
        f = off + (box + 0.5) @ (axis * width)
        rad = np.sum(abs(axis), axis=0) * width / 2
        if goal < 1:
            # Every state is represented on a chart with a largest weighted
            # coefficient. Strictly outside that chart can be dropped; ties stay.
            re_low = np.maximum(abs(f.real) - np.sum(abs(axis.real), axis=0) * width / 2, 0)
            im_low = np.maximum(abs(f.imag) - np.sum(abs(axis.imag), axis=0) * width / 2, 0)
            outside = np.any(re_low**2 + im_low**2 > np.array([1, 1, 0.5, 0.25]) ** 2, axis=1)
            dropped = int(outside.sum())
            skipped += dropped
            volume += dropped << (5 * (maxdepth - depth))
            box = box[~outside]
            f = f[~outside]
        if chart == 0:
            # Rectangular inner shell, tested coordinate by coordinate.
            bound = np.array([1.0, scale / 2, (scale / 2) ** 2 / 2, (scale / 2) ** 3 / 4])
            re = abs(f.real) + np.sum(abs(axis.real), axis=0) * width / 2
            im = abs(f.imag) + np.sum(abs(axis.imag), axis=0) * width / 2
            inner = np.all(np.maximum(re, im)[:, 1:] <= bound[1:], axis=1)
            # These dyadic squares are exact to the depths used in the proof.
            room = (1 / 32) ** np.arange(1, 4) - rad[1:]
            vacuum = np.all(
                (room >= 0) & (f[:, 1:].real ** 2 + f[:, 1:].imag ** 2 <= room**2), axis=1
            )
            nskip = int((inner | vacuum).sum())
            skipped += nskip
            volume += nskip << (5 * (maxdepth - depth))
            box = box[~(inner | vacuum)]
        for den in (2, 4, 8, 16) if goal < 1 else (1, 2, 4, 8, 16):
            if not len(box) or den > 2 ** max(
                1 if goal < 1 else 0, depth + (0 if goal < 1 else -2)
            ):
                break
            # Skip very fine quadrature until boxes are small.
            pending = []
            for at in range(0, len(box), 512):
                batch = box[at : at + 512]
                ok = check(batch, depth, chart, scale, den, goal)
                counter[den] = counter.get(den, 0) + int(ok.sum())
                volume += int(ok.sum()) << (5 * (maxdepth - depth))
                pending.append(batch[~ok])
            box = np.vstack(pending)
        if len(box):
            if depth >= maxdepth:
                print("UNRESOLVED", chart, scale, depth, f"box={box[0].tolist()}", flush=True)
                return False
            children = (2 * box[:, None, :] + COR).reshape(-1, 5)
            for i in range(0, len(children), 512):
                stack.append((depth + 1, children[i : i + 512]))
        if depth > maximum:
            maximum = depth
            if verbose:
                print(
                    "depth",
                    depth,
                    "chart",
                    chart,
                    "scale",
                    scale,
                    "accepted",
                    sum(counter.values()),
                    flush=True,
                )
        if verbose and time.monotonic() - last_report > 60:
            last_report = time.monotonic()
            print(
                "coverage",
                round(volume / 2 ** (5 * maxdepth), 6),
                "chart",
                chart,
                "scale",
                scale,
                "accepted",
                sum(counter.values()),
                flush=True,
            )
    assert volume == len(COR[part::parts]) << (5 * (maxdepth - 1))
    print(
        "CERTIFIED",
        chart,
        scale,
        part,
        parts,
        goal,
        counter,
        maximum,
        "vacuum/inner/outside",
        skipped,
        "seconds",
        round(time.monotonic() - start, 1),
        flush=True,
    )
    return True


def odd_sector():
    # t<=1/64 is covered by the analytic estimate in the manuscript.
    counts = {}
    for chart in (1, 3):
        base = np.array([0, 1, 0, 1 / 64] if chart == 1 else [0, 0, 0, 0.25], dtype=complex)
        direction = np.array([0, 0, 0, 15 / 64] if chart == 1 else [0, 1, 0, 0], dtype=complex)
        boxes = np.array([0], dtype=np.int64)
        for depth in range(14):
            width = 2.0 ** (-depth)
            var = abs(direction) ** 2 * (width / 2) ** 2
            for den in (1, 2, 4, 8, 16):
                if not len(boxes):
                    break
                pts, inv = np.unique(np.column_stack((boxes, boxes + 1)), return_inverse=True)
                ix = inv.reshape(-1, 2)
                fv = base + pts[:, None] * width * direction
                center = base + (boxes[:, None] + 0.5) * width * direction
                ell = supports(center, den, chart)
                slope = abs(ell @ direction) + 2e-11
                pen = np.maximum(slope**2 - (abs(direction) ** 2 @ MASS), 0) * (width / 2) ** 2
                val = np.maximum(abs(np.einsum("nij,nj->ni", fv[ix], ell)) - 1e-10, 0)
                rhs = numerators(fv, var, den, chart)[ix] + 1e-13
                ok = np.all(
                    0.74654 * (val**2 - (abs(fv) ** 2 @ MASS)[ix] - pen[:, None]) > rhs, axis=1
                )
                counts[(chart, den)] = counts.get((chart, den), 0) + int(ok.sum())
                boxes = boxes[~ok]
            if not len(boxes):
                break
            boxes = np.column_stack((2 * boxes, 2 * boxes + 1)).ravel()
        if len(boxes):
            print("unresolved odd intervals", chart, boxes[:10], flush=True)
            return False
    print("CERTIFIED odd sector", counts, flush=True)
    return True


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--chart", type=int, choices=range(4))
    p.add_argument("--scale", type=float)
    p.add_argument("--goal", type=float, default=1.0)
    p.add_argument("--depth", type=int, default=11)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--parts", type=int, default=1)
    p.add_argument("--verbose", action="store_true")
    p.add_argument("--odd", action="store_true")
    a = p.parse_args()
    if a.odd:
        raise SystemExit(0 if odd_sector() else 1)
    for k in range(4) if a.chart is None else [a.chart]:
        scales = [2.0**-i for i in range(6)] if k == 0 else [1.0]
        for s in scales if a.scale is None else [a.scale]:
            if not run(k, s, a.goal, a.depth, a.part, a.parts, a.verbose):
                raise SystemExit(1)
