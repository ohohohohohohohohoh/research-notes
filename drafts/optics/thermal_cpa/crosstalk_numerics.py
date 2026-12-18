"""Exact finite-sample bounds for Petersen photon-number-resolving detection.

Examples (Python 3.10+, standard library only):
  python crosstalk_numerics.py --threshold
  python crosstalk_numerics.py --half-tangent 1/3 2/5 1/2 --photons 6
  python crosstalk_numerics.py --half-tangent 1/2 --wolfram
  python crosstalk_numerics.py --cover 23/50 49/100 --photons 5 --grid 64

At t = tan(theta/2), the rotation and all retained probabilities are rational.
The integer convolution groups five likelihood factors by logarithmic bins.
Individual bin boundaries, the convolution, and the error bounds are exact.
"""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import floor, lcm, log, log1p
from pathlib import Path
import shutil
import subprocess
import tempfile


N = 10
MU = Fraction(1, 10)
PROBES = ((), (0,), (1,), (0, 0), (0, 1), (1, 3, 3), (0, 1, 2, 3))
COVER_CENTERS = list(map(Fraction, (
    "0.464", "0.469", "0.474", "0.478", "0.481", "0.4835", "0.4855",
    "0.487", "0.4882", "0.4892", "0.49",
)))
THRESHOLD_COVER = (
    (0, "0.46", 4, ("0", ".14", ".23", ".30", ".35", ".39", ".405", ".42", ".44", ".45", ".46")),
    ("0.46", "0.49", 5, COVER_CENTERS),
    ("0.49", "0.4925", 5, (".49", ".4908", ".4914", ".4919", ".49225", ".4925")),
)
THRESHOLD_RIGHT = Fraction(2471, 5000)


def identity(size):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def matmul(left, right):
    columns = transpose(right)
    return [[sum(a * b for a, b in zip(row, column)) for column in columns] for row in left]


def inverse(matrix):
    """Gauss-Jordan inverse for the positive definite covariance factor."""
    size = len(matrix)
    rows = [[Fraction(x) for x in row] + ident for row, ident in zip(matrix, identity(size))]
    for pivot in range(size):
        divisor = rows[pivot][pivot]
        rows[pivot] = [value / divisor for value in rows[pivot]]
        for index, row in enumerate(rows):
            if index != pivot:
                factor = row[pivot]
                rows[index] = [a - factor * b for a, b in zip(row, rows[pivot])]
    return [row[size:] for row in rows]


def determinant_integer(matrix):
    """Exact fraction-free determinant with row pivoting."""
    rows = [row.copy() for row in matrix]
    size = len(rows)
    previous = sign = 1
    for pivot in range(size - 1):
        if not rows[pivot][pivot]:
            match = next((i for i in range(pivot + 1, size) if rows[i][pivot]), None)
            if match is None:
                return 0
            rows[pivot], rows[match] = rows[match], rows[pivot]
            sign = -sign
        diagonal = rows[pivot][pivot]
        for row in range(pivot + 1, size):
            for column in range(pivot + 1, size):
                rows[row][column] = (
                    diagonal * rows[row][column] - rows[row][pivot] * rows[pivot][column]
                ) // previous
            rows[row][pivot] = 0
        previous = diagonal
    return sign * rows[-1][-1]


def petersen_adjacency():
    vertices = [set(edge) for edge in combinations(range(5), 2)]
    return [[int(not left & right) for right in vertices] for left in vertices]


@lru_cache(maxsize=2)
def base_kernel(sign):
    ident = identity(N)
    adjacency = petersen_adjacency()
    covariance_factor = [
        [ident[i][j] + MU * (ident[i][j] + Fraction(sign * adjacency[i][j], 3)) / 2
         for j in range(N)]
        for i in range(N)
    ]
    denominator = lcm(*(value.denominator for row in covariance_factor for value in row))
    scaled = [[int(value * denominator) for value in row] for row in covariance_factor]
    normalization = Fraction(denominator**N, determinant_integer(scaled))
    inverse_factor = inverse(covariance_factor)
    kernel = [[ident[i][j] - inverse_factor[i][j] for j in range(N)] for i in range(N)]
    return kernel, normalization


def rotation(half_tangent):
    t = half_tangent
    cosine = (1 - t*t) / (1 + t*t)
    sine = 2*t / (1 + t*t)
    if not 0 <= sine <= 3*cosine or t < 0:
        raise ValueError("half-tangent lies outside [0, tan(arctan(3)/2)]")
    first = [1] + [0] * (N - 1)
    other = [0] + [Fraction(1, 3)] * (N - 1)
    transform = [
        [int(i == j) + (cosine - 1) * (first[i]*first[j] + other[i]*other[j])
         + sine * (first[i]*other[j] - other[i]*first[j]) for j in range(N)]
        for i in range(N)
    ]
    return transform, sine*sine


def principal_weights(matrix, cutoff):
    weights = [0] * (1 << N)
    for size in range(1, min(N, cutoff) + 1):
        sign = (-1)**(size + 1)
        for indices in combinations(range(N), size):
            submatrix = [[matrix[i][j] for j in indices] for i in indices]
            weights[sum(1 << index for index in indices)] = sign * determinant_integer(submatrix)
    return weights


@dataclass
class PhotonMass:
    counts: list[int]
    denominator: int
    total_by_degree: list[Fraction]
    probe_probabilities: dict[tuple[int, ...], Fraction]


def photon_mass(kernel, normalization, cutoff):
    """Coefficients of det(I-kernel.diag(z))^-1 via principal minors."""
    scale = lcm(*(value.denominator for row in kernel for value in row))
    matrix = [[int(value * scale) for value in row] for row in kernel]
    weights = principal_weights(matrix, cutoff)
    # Each mode uses a digit in a packed integer; subtracting one photon
    # from each member of a subset then takes one integer subtraction.
    digit_bits = cutoff.bit_length()
    digits = [1 << (digit_bits * index) for index in range(N)]
    delta = [sum(digit for i, digit in enumerate(digits) if mask & (1 << i))
             for mask in range(1 << N)]
    coefficients = {0: 1}
    denominator = normalization.denominator * scale**cutoff
    counts = []
    total_by_degree = []
    for degree in range(cutoff + 1):
        multiplier = normalization.numerator * scale**(cutoff - degree)
        total = 0
        for pattern in combinations_with_replacement(range(N), degree):
            key = sum(digits[i] for i in pattern)
            if degree:
                subset = support = sum(1 << i for i in set(pattern))
                coefficient = 0
                while subset:
                    coefficient += weights[subset] * coefficients[key - delta[subset]]
                    subset = (subset - 1) & support
                if coefficient < 0:
                    raise ArithmeticError("negative PNR probability")
                coefficients[key] = coefficient
            count = coefficients[key] * multiplier
            counts.append(count)
            total += count
        total_by_degree.append(Fraction(total, denominator))
    if sum(total_by_degree) > 1:
        raise ArithmeticError("retained PNR probability exceeds one")
    probe_probabilities = {
        pattern: normalization * coefficients[sum(digits[i] for i in pattern)] / scale**len(pattern)
        for pattern in PROBES if len(pattern) <= cutoff
    }
    return PhotonMass(counts, denominator, total_by_degree, probe_probabilities)


def rotated_mass(transform, sign, cutoff):
    kernel, normalization = base_kernel(sign)
    rotated_kernel = matmul(matmul(transform, kernel), transpose(transform))
    return photon_mass(rotated_kernel, normalization, cutoff)


def likelihood_histograms(plus, minus, grid):
    """For each positive mass pair, bracket its ratio by b^k and b^(k+1)."""
    step = log1p(1 / grid)

    @lru_cache(maxsize=4096)
    def boundary(exponent):
        if exponent < 0:
            return grid**(-exponent), (grid + 1)**(-exponent)
        return (grid + 1)**exponent, grid**exponent

    p_histogram = defaultdict(int)
    q_histogram = defaultdict(int)
    for p, q in zip(plus.counts, minus.counts):
        if not p or not q:
            continue
        p_scaled = p * minus.denominator
        q_scaled = q * plus.denominator
        # Floating point is only a candidate bin. The exact inequalities
        # below correct it in either direction.
        exponent = floor((log(p_scaled) - log(q_scaled)) / step)
        numerator, denominator = boundary(exponent)
        while p_scaled * denominator < q_scaled * numerator:
            exponent -= 1
            numerator, denominator = boundary(exponent)
        numerator, denominator = boundary(exponent + 1)
        while p_scaled * denominator >= q_scaled * numerator:
            exponent += 1
            numerator, denominator = boundary(exponent + 1)
        p_histogram[exponent] += p
        q_histogram[exponent] += q
    return p_histogram, q_histogram


def convolution_power(histogram, shots):
    """Exact dense convolution by packing coefficients into wide integer digits."""
    first, last = min(histogram), max(histogram)
    block = ((sum(histogram.values())**shots).bit_length() + 7) // 8
    packed = bytearray((last - first + 1) * block)
    for index, count in histogram.items():
        offset = (index - first) * block
        packed[offset:offset + block] = count.to_bytes(block, "little")
    powered = int.from_bytes(packed, "little")**shots
    size = ((last - first) * shots + 1) * block
    output = memoryview(powered.to_bytes(size, "little"))
    coefficients = [
        int.from_bytes(output[offset:offset + block], "little") for offset in range(0, size, block)
    ]
    return first * shots, coefficients


def error_bounds(plus, minus, shots, grid):
    p_histogram, q_histogram = likelihood_histograms(plus, minus, grid)
    first_bin, p_power = convolution_power(p_histogram, shots)
    q_first_bin, q_power = convolution_power(q_histogram, shots)
    if first_bin != q_first_bin or len(p_power) != len(q_power):
        raise ArithmeticError("likelihood supports differ")
    p_denominator = plus.denominator**shots
    q_denominator = minus.denominator**shots
    base = Fraction(grid + 1, grid)
    upper_overlap = lower_overlap = Fraction(0)
    plus_certain = minus_certain = 0
    for summed_bin, (p, q) in enumerate(zip(p_power, q_power), first_bin):
        if summed_bin >= 0:
            minus_certain += q
        elif summed_bin + shots <= 0:
            plus_certain += p
        elif p and q:
            p_mass = Fraction(p, p_denominator)
            q_mass = Fraction(q, q_denominator)
            upper_overlap += min(p_mass, q_mass)
            lower_overlap += max(base**summed_bin * q_mass, base**(-summed_bin - shots) * p_mass)
    shared_part = Fraction(plus_certain, p_denominator) + Fraction(minus_certain, q_denominator)
    omitted_overlap = min(
        1 - sum(plus.total_by_degree)**shots,
        1 - sum(minus.total_by_degree)**shots,
    )
    lower = (lower_overlap + shared_part) / 2
    upper = (upper_overlap + shared_part + omitted_overlap) / 2
    if not 0 <= lower <= upper <= Fraction(1, 2):
        raise ArithmeticError("invalid error interval")
    return lower, upper, omitted_overlap / 2


def wolfram_input(value):
    if isinstance(value, (list, tuple)):
        return "{" + ",".join(map(wolfram_input, value)) + "}"
    return str(value)


def verify_with_wolfram(transform, pair, cutoff, executable):
    spectra = [[(Fraction(1, 6), 4), (Fraction(2, 3), 5), (1, 1)],
               [(0, 1), (Fraction(1, 3), 5), (Fraction(5, 6), 4)]]
    probes = []
    coarse = []
    coarse_masses = []
    for mass in pair:
        probes.append([([index + 1 for index in pattern], probability)
                       for pattern, probability in mass.probe_probabilities.items()])
        probabilities = [mass.probe_probabilities[pattern] for pattern in PROBES[:3]]
        probabilities.append(1 - sum(probabilities))
        denominator = lcm(*(probability.denominator for probability in probabilities))
        counts = [int(probability * denominator) for probability in probabilities]
        coarse.append(probabilities)
        coarse_masses.append(PhotonMass(counts, denominator, [Fraction(1)], {}))
    coarse_bounds = error_bounds(*coarse_masses, 5, 64)[:2]
    script = f"""
u = {wolfram_input(transform)};
spectra = {wolfram_input(spectra)};
probes = {wolfram_input(probes)};
totals = {wolfram_input([mass.total_by_degree for mass in pair])};
coarse = {wolfram_input(coarse)};
coarseBounds = {wolfram_input(coarse_bounds)};
cutoff = {cutoff};
n = 10; mu = 1/10;
check[x_] := If[!TrueQ[x], Print["Wolfram check failed: ", x]; Exit[1]];
vertices = Subsets[Range[5], {{2}}];
a = Table[Boole[Intersection[vertices[[i]], vertices[[j]]] == {{}}], {{i, n}}, {{j, n}}];
ident = IdentityMatrix[n];
check[u.Transpose[u] === ident && Det[u] === 1];
first = UnitVector[n, 1]; other = Join[{{0}}, ConstantArray[1/3, n-1]];
generator = I (Outer[Times, first, other] - Outer[Times, other, first]);
check[ConjugateTranspose[generator] === generator];
secondMoments = Table[
  cov = mu (ident + sign a/3)/2;
  check[Tr[generator.cov] === 0];
  Tr[generator.generator.cov] + Tr[generator.cov.generator.cov]
  , {{sign, {{1, -1}}}}
];
check[Total[secondMoments] <= 11/50 && Sqrt[5 Total[secondMoments]/2] < 3/4];
permanent[m_] := Total[(Times @@ #) & /@ Table[
  Table[m[[r, perm[[r]]]], {{r, Length[m]}}], {{perm, Permutations[Range[Length[m]]]}}
]];
Do[
  e = u.((ident + {{1, -1}}[[s]] a/3)/2).Transpose[u];
  v = ident + mu e; kernel = ident - Inverse[v];
  check[And @@ Map[Function[probe,
    With[{{rows = probe[[1]]}},
      If[rows == {{}}, 1, permanent[kernel[[rows, rows]]]/(Times @@ (Last /@ Tally[rows])!)] /
        Det[v] === probe[[2]]
    ]
  ], probes[[s]]]];
  pgf = Times @@ ((1 + mu #[[1]] (1-z))^(-#[[2]]) & /@ spectra[[s]]);
  check[CoefficientList[Normal[Series[pgf, {{z, 0, cutoff}}]], z] === totals[[s]]];
  check[FullSimplify[1/Det[ident + mu (1-z) e] == pgf]];
  , {{s, 2}}
];
coarseError = Total[Map[Function[outcomes,
  Min[Times @@ coarse[[1, outcomes]], Times @@ coarse[[2, outcomes]]]
], Tuples[Range[4], 5]]] / 2;
check[coarseBounds[[1]] <= coarseError <= coarseBounds[[2]]];
Print["Wolfram exact checks passed: proper rotation, permanent spot checks, all retained degree totals, and total-count PGF."];
Print["Direct enumeration of all 4^5 outcomes also satisfied the exact convolution bounds."];
Print["Exact one-shot generator second moments: ", secondMoments,
  "; five-shot Bayes error has angle Lipschitz constant < 3/4."];
Exit[0];
"""
    with tempfile.TemporaryDirectory(prefix="thermal-cpa-") as temporary:
        path = Path(temporary, "cross_check.wl")
        path.write_text(script, encoding="utf-8")
        subprocess.run([executable, "-file", str(path)], check=True)


def outward_decimal(value, places, upper):
    scale = 10**places
    numerator = value.numerator * scale
    quotient, remainder = divmod(numerator, value.denominator)
    quotient += bool(upper and remainder)
    return f"{quotient // scale}.{quotient % scale:0{places}d}"


def certified_coverage(centers, desired):
    """Certify P_error > 1/3 throughout an interval of half-tangents.

    For H = dGamma(K), where K generates the switched two-dimensional
    subspace, a thermal state's variance is
      tr(K^2 C) + tr(K C K C) <= (1+mu) tr(K^2 C).
    K is imaginary and C real, so the mean of H vanishes. The two
    hypotheses' variances sum to at most (1+mu)*2*mu. For five shots,
    purification and Cauchy-Schwarz bound the angle Lipschitz constant
    for Bayes error by sqrt(5*(1+mu)*mu) < 3/4. Since theta = 2 atan(t),
    3/2 is a Lipschitz constant in t.
    """
    first, last = desired
    if first > last:
        raise ValueError("coverage interval endpoints are reversed")
    intervals = []
    for center, bound in centers:
        if bound > Fraction(1, 3):
            # Keep the endpoints strictly above target as well.
            radius = (bound - Fraction(1, 3)) * Fraction(333, 500)
            intervals.append((center - radius, center + radius))
    reached = first
    for left, right in sorted(intervals):
        if left > reached:
            break
        reached = max(reached, right)
    if reached < last:
        raise SystemExit(f"coverage gap after t={outward_decimal(reached, 12, False)}")
    print(f"Certified P_error > 1/3 throughout t in [{first}, {last}].")


def evaluate_point(half_tangent, cutoff, grid, shots, wolfram=None):
    transform, crosstalk = rotation(half_tangent)
    pair = tuple(rotated_mass(transform, sign, cutoff) for sign in (1, -1))
    low, high, tail = error_bounds(*pair, shots, grid)
    decision = "above 1/3" if low > Fraction(1, 3) else (
        "at most 1/3" if high <= Fraction(1, 3) else "straddles 1/3"
    )
    print(f"t={half_tangent} eta={crosstalk} ({float(crosstalk):.10f}) "
          f"error=[{outward_decimal(low, 12, False)}, {outward_decimal(high, 12, True)}] "
          f"tail error width <= {outward_decimal(tail, 12, True)}; {decision}", flush=True)
    if wolfram:
        verify_with_wolfram(transform, pair, cutoff, wolfram)
    return crosstalk, low, high


def threshold_certificate(wolfram):
    for first, last, cutoff, centers in THRESHOLD_COVER:
        evaluated = []
        for center in map(Fraction, centers):
            _, low, _ = evaluate_point(center, cutoff, 64, 5)
            evaluated.append((center, low))
        certified_coverage(evaluated, (Fraction(first), Fraction(last)))
    left_eta, _, _ = evaluate_point(Fraction(THRESHOLD_COVER[-1][1]), 6, 64, 5)
    right_eta, _, high = evaluate_point(THRESHOLD_RIGHT, 7, 128, 5, wolfram)
    if high > Fraction(1, 3):
        raise SystemExit("right bracket endpoint was not certified")
    print(f"First five-shot crossing certified in eta in ({left_eta}, {right_eta}].")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--half-tangent", nargs="+", type=Fraction)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--cover", nargs=2, type=Fraction, metavar=("FIRST", "LAST"))
    mode.add_argument("--threshold", action="store_true", help="reproduce the full five-shot certificate")
    parser.add_argument("--photons", type=int, default=6, help="maximum retained photons in one shot")
    parser.add_argument("--grid", type=int, default=128, help="base of likelihood intervals is 1+1/grid")
    parser.add_argument("--shots", type=int, default=5)
    parser.add_argument("--wolfram", action="store_true", help="independently cross-check PNR masses")
    parser.add_argument("--wolframscript", default=shutil.which("wolframscript") or
                        r"C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe")
    args = parser.parse_args()
    if min(args.photons, args.grid, args.shots) < 1:
        parser.error("photons, grid, and shots must be positive")
    wolfram = args.wolframscript if args.wolfram else None
    if args.threshold:
        if args.half_tangent or args.shots != 5:
            parser.error("the threshold certificate has fixed evaluation points and uses five shots")
        threshold_certificate(wolfram)
        return
    if args.cover and args.shots != 5:
        parser.error("coverage certificates use five shots")
    points = args.half_tangent or (COVER_CENTERS if args.cover else [Fraction(1, 2)])
    centers = []
    for half_tangent in points:
        _, low, _ = evaluate_point(half_tangent, args.photons, args.grid, args.shots, wolfram)
        centers.append((half_tangent, low))
    if args.cover:
        certified_coverage(centers, args.cover)


if __name__ == "__main__":
    main()
