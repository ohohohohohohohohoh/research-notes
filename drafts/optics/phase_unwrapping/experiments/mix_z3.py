"""Exact independent NLSat audit of the 96 mixed-noise closed cells."""

import argparse
import csv
import itertools
import json
import time
from collections import Counter
from fractions import Fraction

import sympy as sp
import z3

from mix_final_cells import HERE, chart, r, winner

RESCALINGS = {
    "U1.209.0": ("u2", 0, 1),
    "U1.231.0": ("u6", 2, -1),
    "U1.231.1": ("u6", 2, -1),
}


def polys(expression, variables):
    return sp.Poly(expression, *variables, domain=sp.QQ)


def positive_primitive(expression, variables):
    poly = polys(expression, variables)
    if poly.is_zero:
        return poly
    # Both divisors are strictly positive on the common domain 0 < r < 1.
    for factor in (polys(r, variables), polys(1 - r, variables)):
        while True:
            quotient, remainder = poly.div(factor)
            if not remainder.is_zero:
                break
            poly = quotient
    _, integral = poly.clear_denoms(convert=True)
    content, primitive = integral.primitive()
    assert content > 0
    return primitive


def term_list(poly):
    return [(powers, Fraction(coefficient)) for powers, coefficient in poly.terms() if coefficient]


def relabel(terms, order):
    return tuple(sorted((tuple(powers[i] for i in order), coefficient) for powers, coefficient in terms))


def canonical(variables, constraints, determinant):
    assert variables[0] == r
    count = len(variables)
    inequality_polys = [positive_primitive(expr, variables) for expr in constraints]
    inequalities = [term_list(poly) for poly in inequality_polys
                    if not (poly.total_degree() <= 0 and poly.TC() >= 0)]
    objective = term_list(polys(determinant, variables))
    return min(
        (count, tuple(sorted({relabel(terms, (0,) + other) for terms in inequalities})),
         relabel(objective, (0,) + other))
        for other in itertools.permutations(range(1, count))
    )


def generate():
    grouped = {}
    bernstein = {}
    for kind in ("U1", "U2", "U3"):
        with (HERE / f"mix_orbits_{kind}.csv").open(encoding="utf-8-sig") as stream:
            labels = list(csv.reader(stream))[1:]
        records = [json.loads(line) for line in (HERE / f"mix_cells_{kind}.jsonl").read_text().splitlines()]
        assert len(records) == len(labels)
        for index, (record, original) in enumerate(zip(records, labels)):
            assert record["id"] == index and record["labels"] == list(map(int, original))
            assert not record["singular"]
            if kind == "U1" and record["labels"] == winner:
                continue
            for piece, vertices in enumerate(record["pending"]):
                variables, time_coordinate, conditions, objective = chart(vertices)
                assert time_coordinate == r
                divided, remainder = polys(objective, variables).div(polys(r, variables))
                assert remainder.is_zero
                scaled_det = divided.as_expr()
                key = canonical(variables, conditions, scaled_det)
                name = f"{kind}.{index}.{piece}"
                grouped.setdefault(key, []).append(name)
                if name in RESCALINGS:
                    certificate = bernstein_problem(name, variables, conditions, scaled_det)
                    certificate_group = bernstein.setdefault(certificate, [])
                    if key not in certificate_group:
                        certificate_group.append(key)
    assert sum(map(len, grouped.values())) == 96
    assert len(bernstein) == 2 and sum(map(len, bernstein.values())) == 3
    return grouped, bernstein


def make_z3(terms, variables):
    result = []
    for exponents, coefficient in terms:
        factors = [z3.Q(coefficient.numerator, coefficient.denominator)]
        for variable, power in zip(variables, exponents):
            factors.extend([variable] * power)
        term = factors[0]
        for factor in factors[1:]:
            term *= factor
        result.append(term)
    return z3.Sum(result)


def objective_bound(rr, dd):
    return (6 - 2 * rr + rr * dd) * (2 - rr * dd + 2 * rr * dd * dd) / 4


def check_nlsat(conditions, seconds, reorder):
    solver = z3.With(z3.Tactic("qfnra-nlsat"), reorder=reorder).solver()
    solver.set(timeout=max(1, int(1000 * seconds)))
    solver.add(*conditions)
    start = time.monotonic()
    status = solver.check()
    detail = solver.reason_unknown() if status == z3.unknown else ""
    if status == z3.sat:
        detail = str(solver.model()).replace("\n", " ")
    return str(status), round(time.monotonic() - start, 3), detail


def decide(problem, seconds, reorder=True):
    count, forms, det_terms = problem
    variables = z3.Reals(" ".join(["r"] + [f"x{i}" for i in range(1, count)]))
    rr = variables[0]
    conditions = [rr > 0, rr < 1]
    conditions.extend(make_z3(terms, variables) >= 0 for terms in forms)
    conditions.append(make_z3(det_terms, variables) < objective_bound(rr, z3.Q(1, 6)))
    return check_nlsat(conditions, seconds, reorder)


def bernstein_problem(name, variables, conditions, scaled_det):
    old, offset, sign = RESCALINGS[name]
    old, w = sp.Symbol(old), sp.Symbol("w")
    assert old in variables
    change = {old: offset + sign * r * w}
    coordinates = [w if v == old else v for v in variables]

    # Drop all residual r-dependent inequalities, giving a superset of the cell.
    relaxed = [positive_primitive(g.subs(change), coordinates).as_expr() for g in conditions]
    relaxed = [g for g in relaxed if r not in g.free_symbols and g != 1]
    variables = coordinates[1:]
    gap = sp.Poly(scaled_det.subs(change) - objective_bound(r, sp.Rational(1, 6)), r)
    assert gap.degree() == 2
    p0, p1, p2 = (gap.nth(i) for i in range(3))
    coeffs = (p0, p0 + p1 / 2, p0 + p1 + p2)
    assert sp.expand(sum(b * c for b, c in zip(((1 - r)**2, 2*r*(1 - r), r**2), coeffs))
                     - gap.as_expr()) == 0
    forms = tuple(sorted({tuple(term_list(polys(g, variables))) for g in relaxed}))
    coefficients = tuple(tuple(term_list(polys(g, variables))) for g in coeffs)
    return len(variables), forms, coefficients


def check_bernstein(problem, seconds):
    count, forms, coefficients = problem
    variables = z3.Reals(" ".join(f"w{i}" for i in range(count)))
    domain = [make_z3(g, variables) >= 0 for g in forms]
    results = []
    for coeff in coefficients:
        if len(coeff) == 1 and not any(coeff[0][0]) and coeff[0][1] >= 0:
            results.append(("constant nonnegative", 0, str(coeff[0][1])))
        else:
            results.append(check_nlsat(domain + [make_z3(coeff, variables) < 0], seconds, reorder=False))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=210)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.seconds
    problems, bernstein = generate()
    print(f"Z3 {z3.get_version_string()}; 96 cells, {len(problems)} normalized decisions; "
          f"charts and deduplication took {time.monotonic() - start:.2f} s", flush=True)
    print(f"Normalized dimension counts: {sorted(Counter(k[0] for k in problems).items())}", flush=True)
    results = {}

    def run(key, maximum, reorder=True):
        seconds = min(maximum, deadline - time.monotonic())
        if seconds <= 0:
            return "unknown"
        status, elapsed, detail = decide(key, seconds, reorder)
        print(problems[key], "direct", status, elapsed, detail, flush=True)
        if status == "unsat":
            results[key] = "direct"
        return status

    transformed = {key for group in bernstein.values() for key in group}
    for key in problems:
        if key not in transformed and run(key, 1.5) == "unknown":
            run(key, 5, reorder=False)
    for certificate, keys in bernstein.items():
        seconds = min(5, (deadline - time.monotonic()) / 3)
        if seconds <= 0:
            break
        decisions = check_bernstein(certificate, seconds)
        print([item for key in keys for item in problems[key]], "Bernstein", decisions, flush=True)
        if all(decision[0] in {"unsat", "constant nonnegative"} for decision in decisions):
            results.update({key: "Bernstein" for key in keys})

    outstanding = [ids for key, ids in problems.items() if key not in results]
    outcomes = Counter(results.values())
    certified = sum(len(problems[key]) for key in results)
    print(f"Outcome by normalized decision: {dict(outcomes)}", flush=True)
    print(f"Certified original cells: {certified}/96; exceptions or unresolved: {outstanding}", flush=True)
    print(f"Total elapsed time {time.monotonic() - start:.2f} s", flush=True)
    if certified != 96:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
