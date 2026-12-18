"""Recompute all mixed-parameter contact roots using both full and adjacent faces."""

import argparse
import csv
import json
import sys
from pathlib import Path


EXPECTED = {"U1": 510, "U2": 2889, "U3": 1517}
HERE = Path(__file__).resolve().parent


def full_row(vector, facet):
    # Constant, the nine column-stacked entries, then the free parameter r.
    normal = facet[:3]
    axial_cap = normal[1:] == (0, 0)
    coefficients = [-normal[k] * vector[j] for j in range(3) for k in range(3)]
    return tuple([0 if axial_cap else 2] + coefficients + [int(axial_cap)])


def read_inputs(kind):
    with (HERE / f"mix_orbits_{kind}.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    records = list(map(json.loads, (HERE / f"mix_cells_{kind}.jsonl").read_text().splitlines()))
    expected_width = 7 if kind == "U3" else 6
    assert rows[0] == [f"f{i}" for i in range(1, expected_width + 1)]
    assert len(records) == len(rows) - 1 == EXPECTED[kind]
    labels = [list(map(int, row)) for row in rows[1:]]
    assert all(len(row) == expected_width and all(1 <= facet <= 14 for facet in row) for row in labels)
    assert all(rec["id"] == i and rec["labels"] == row for i, (rec, row) in enumerate(zip(records, labels)))
    return records


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--cdd-path", type=Path, help="Optional directory containing the cdd package")
    args = cli.parse_args()
    if args.cdd_path:
        sys.path.insert(0, str(args.cdd_path.resolve()))
    import mix_cells as mixed
    from round2_cells import enumerate_vertices

    print("Using exact cdd.gmp and independent full-halfspace coefficient construction.", flush=True)
    for kind in EXPECTED:
        records = read_inputs(kind)
        inside = 0
        closed_nonempty = 0
        at_zero = 0
        binary_endpoint = 0
        for record in records:
            labels = [label - 1 for label in record["labels"]]
            tests = mixed.VECTORS[kind]
            selected = [full_row(v, mixed.FACETS[f]) for v, f in zip(tests, labels)]
            halfspaces = [full_row(v, f) for v in tests for f in mixed.FACETS]
            complete = enumerate_vertices(selected, list(mixed.DOMAIN) + halfspaces)

            eq = [mixed.row(v, f) for v, f in zip(tests, labels)]
            adjacent = [
                mixed.row(v, j)
                for v, f in zip(tests, labels)
                for j in mixed.ADJ[f]
            ]
            compact = enumerate_vertices(eq, list(mixed.DOMAIN) + list(dict.fromkeys(adjacent)))
            assert complete == compact, (kind, record["id"], complete, compact)
            active = any(v[-1] > 0 for v in complete) and any(v[-1] < v[0] for v in complete)
            assert active == record["joint"], (kind, record["id"])
            inside += active
            closed_nonempty += bool(complete)
            at_zero += any(v[-1] == 0 for v in complete)
            binary_endpoint += active and all(v[-1] in (0, v[0]) for v in complete)

            for v in complete:
                assert v[0] > 0 and 0 <= v[-1] <= v[0]
                if v[-1] == 0:
                    assert v[1] == v[4] == v[7] == 0
        print(
            f"{kind}: records={len(records)}, closed_nonempty={closed_nonempty}, "
            f"open_parameter={inside}, roots_reaching_r0={at_zero}, "
            f"open_roots_with_only_endpoint_vertices={binary_endpoint}",
            flush=True,
        )
    print("All closed-root vertex lists coincide exactly.", flush=True)


if __name__ == "__main__":
    main()
