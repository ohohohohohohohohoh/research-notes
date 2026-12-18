"""Build exact open-interval face-sieve orbit representatives from parameter intervals."""

import csv
from fractions import Fraction
from pathlib import Path

from round2_orbits_build import (
    FACETS,
    OPPOSITE,
    TEST_SETS,
    body_prefix_table,
    body_representatives,
    load_targets,
    preserves_marked_planes,
    reduce_orbits,
    signed_group,
)


HERE = Path(__file__).resolve().parent
ALLOWED_INTERVALS = {None, (0, 0), (0, 1), (1, 1)}


def load_intervals():
    intervals = {}
    with (HERE / "mix_orbits_face_intervals.csv").open(newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            triple = tuple(int(row[name]) for name in ("i", "j", "k"))
            bounds = []
            for operation in ("plus", "minus"):
                low = row[f"{operation}_lo"]
                high = row[f"{operation}_hi"]
                assert bool(low) == bool(high)
                bound = (Fraction(low), Fraction(high)) if low else None
                assert bound in ALLOWED_INTERVALS
                bounds.append(bound)
            intervals[triple] = tuple(bounds)
    assert len(intervals) == 14**3
    for (i, j, k), (plus, minus) in intervals.items():
        assert minus == intervals[i, OPPOSITE[j], k][0]
    return intervals


def targets_at(intervals, filters):
    return tuple({
        (i, j): tuple(k for k in FACETS if intervals[i, j, k][operation] in filters)
        for i in FACETS for j in FACETS
    } for operation in (0, 1))


def read_representatives(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        rows = csv.reader(stream)
        next(rows)
        return [tuple(map(int, row)) for row in rows]


def save_representatives(kind, reps):
    file = HERE / f"mix_orbits_{kind}.csv"
    with file.open("w", newline="", encoding="utf-8") as stream:
        width = 7 if kind.startswith("U3") else 6
        writer = csv.writer(stream)
        writer.writerow([f"f{i}" for i in range(1, width + 1)])
        writer.writerows(reps)
    assert read_representatives(file) == reps


def main():
    intervals = load_intervals()
    endpoint = targets_at(intervals, {(0, 1), (1, 1)})
    interior = targets_at(intervals, {(0, 1)})
    assert endpoint == load_targets()
    assert tuple(sum(map(len, table.values())) for table in interior) == (1068, 1068)
    print("The r=1 slice exactly reproduces the previous plus and minus tables.", flush=True)

    prefixes = body_prefix_table()
    for kind in TEST_SETS:
        group = signed_group(kind)
        old_reps = read_representatives(HERE / f"round2_orbits_{kind}.csv")
        old_faces = set(body_representatives(kind, prefixes, *endpoint))
        new_faces = set(body_representatives(kind, prefixes, *interior))
        assert new_faces <= old_faces
        old_replay, old_kept, _ = reduce_orbits(old_faces, group, prefixes)
        reps, kept, dropped = reduce_orbits(new_faces, group, prefixes)
        assert old_reps == old_replay and kept <= old_kept and set(reps) <= set(old_reps)
        save_representatives(kind, reps)
        print(f"{kind}: body={len(new_faces)}, retained={len(kept)}, "
              f"discarded_orbits={dropped}, representatives={len(reps)} vs r=1: {len(old_reps)}", flush=True)
        if kind == "U3":
            marked = tuple(action for action in group if preserves_marked_planes(action))
            reps, marked_kept, dropped = reduce_orbits(kept, marked, prefixes)
            assert marked_kept == kept and dropped == 0
            old_marked = read_representatives(HERE / "round2_orbits_U3_IV.csv")
            assert set(reps) <= set(old_marked)
            save_representatives("U3_IV", reps)
            print(f"U3_IV: representatives={len(reps)} vs r=1: {len(old_marked)}", flush=True)


if __name__ == "__main__":
    main()
