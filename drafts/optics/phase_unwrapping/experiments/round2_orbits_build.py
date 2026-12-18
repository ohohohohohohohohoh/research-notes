"""Generate body- and integral-basis-orbit representatives for the 14-facet body."""

import csv
import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
FACETS = tuple(range(1, 15))
BASE = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
DIFFERENCE = ((0, 1, -1), (-1, 0, 1), (1, -1, 0))
SUM = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
TOTAL = (1, 1, 1)
TEST_SETS = {"U1": BASE + DIFFERENCE, "U2": BASE + SUM, "U3": BASE + SUM + (TOTAL,)}
EXPECTED_BODY_COUNTS = {"U1": 34960, "U2": 30723, "U3": 85432}


def body_action(reflect_time, shift, orientation):
    return (0, 2 if reflect_time else 1, 1 if reflect_time else 2) + tuple(
        3 + 6 * (side ^ reflect_time) + (shift + orientation * index) % 6
        for side in range(2)
        for index in range(6)
    )


BODY = tuple(body_action(*parameters) for parameters in itertools.product((0, 1), range(6), (1, -1)))
OPPOSITE = body_action(1, 3, 1)


def load_targets():
    with (HERE / "packing_global_faces.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = csv.DictReader(stream)
        plus, minus = {}, {}
        for row in rows:
            pair = int(row["i"]), int(row["j"])
            plus[pair] = tuple(map(int, row["sum targets k (space separated)"].split()))
            minus[pair] = tuple(map(int, row["difference targets k (space separated)"].split()))
    assert len(plus) == 196 and len(minus) == 196
    assert sum(map(len, plus.values())) == sum(map(len, minus.values())) == 1284
    for (i, j), targets in plus.items():
        assert targets == minus[i, OPPOSITE[j]]
        for permutation in BODY:
            assert tuple(sorted(permutation[k] for k in targets)) == plus[permutation[i], permutation[j]]
    return plus, minus


def body_prefix_table():
    table = {}
    for prefix in itertools.product(FACETS, repeat=3):
        i, j, k = prefix
        images = [(p[i], p[j], p[k]) for p in BODY]
        canonical = min(images)
        table[prefix] = canonical, tuple(p for p, image in zip(BODY, images) if image == canonical)
    return table


def body_canonical(faces, prefixes):
    prefix, permutations = prefixes[faces[:3]]
    suffix = faces[3:]
    return prefix + min(tuple(p[f] for f in suffix) for p in permutations)


def determinant(columns):
    (a, b, c), (d, e, f), (g, h, i) = columns
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def transform_vector(columns, vector):
    return tuple(sum(coefficient * entry for coefficient, entry in zip(vector, row)) for row in zip(*columns))


def signed_group(kind):
    vectors = TEST_SETS[kind]
    index = {tuple(sign * x for x in v): (i, sign) for i, v in enumerate(vectors) for sign in (-1, 1)}
    actions = set()
    for columns in itertools.product(index, repeat=3):
        if abs(determinant(columns)) != 1:
            continue
        images = tuple(transform_vector(columns, v) for v in vectors)
        if len(set(images)) != len(vectors) or not all(image in index for image in images):
            continue
        if kind == "U2" and transform_vector(columns, TOTAL) not in (TOTAL, (-1, -1, -1)):
            continue
        actions.add(tuple(index[image] for image in images))
    return tuple(sorted(actions))


def preserves_marked_planes(action):
    first, second, third, sixth = (action[index] for index in (0, 1, 2, 5))
    return (
        {first[0], second[0]} == {0, 1}
        and third[0] == 2
        and sixth[0] == 5
        and first[1] == second[1] == third[1] == sixth[1]
    )


def body_representatives(kind, prefixes, plus, minus):
    for prefix, (canonical, stabilizer) in prefixes.items():
        if prefix != canonical:
            continue
        i, j, k = prefix
        if kind == "U1":
            targets = (minus[j, k], minus[k, i], minus[i, j])
        else:
            targets = (plus[j, k], plus[i, k], plus[i, j])
        for fourth, fifth, sixth in itertools.product(*targets):
            suffix = (fourth, fifth, sixth)
            if kind == "U3":
                possible_seventh = set(plus[i, fourth]) & set(plus[j, fifth]) & set(plus[k, sixth])
                suffixes = (suffix + (seventh,) for seventh in possible_seventh)
            else:
                suffixes = (suffix,)
            for tail in suffixes:
                if all(tail <= tuple(p[facet] for facet in tail) for p in stabilizer):
                    yield prefix + tail


def reduce_orbits(candidates, actions, prefixes):
    # The overall negative lattice basis has exactly the effect of a body symmetry.
    effective = tuple(action for action in actions if action[0][1] == 1)
    processed = set()
    kept = set()
    representatives = []
    discarded = 0
    for faces in sorted(candidates):
        if faces in processed:
            continue
        orbit = {
            body_canonical(tuple(faces[i] if sign == 1 else OPPOSITE[faces[i]] for i, sign in action), prefixes)
            for action in effective
        }
        assert faces in orbit
        processed.update(orbit)
        if not orbit <= candidates:
            discarded += 1
            continue
        representatives.append(faces)
        kept.update(orbit)
    return representatives, kept, discarded


def write_representatives(kind, representatives):
    count = 7 if kind.startswith("U3") else 6
    with (HERE / f"round2_orbits_{kind}.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow([f"f{i}" for i in range(1, count + 1)])
        writer.writerows(representatives)


def main():
    plus, minus = load_targets()
    prefixes = body_prefix_table()
    assert len(BODY) == 24 and sum(prefix == image[0] for prefix, image in prefixes.items()) == 144
    groups = {kind: signed_group(kind) for kind in TEST_SETS}
    groups["U3_IV"] = tuple(action for action in groups["U3"] if preserves_marked_planes(action))
    with (HERE / "round2_orbits_actions.json").open("w", encoding="utf-8") as stream:
        json.dump(groups, stream, separators=(",", ":"))
    for kind in TEST_SETS:
        candidates = set(body_representatives(kind, prefixes, plus, minus))
        assert len(candidates) == EXPECTED_BODY_COUNTS[kind]
        reps, kept, discarded = reduce_orbits(candidates, groups[kind], prefixes)
        write_representatives(kind, reps)
        print(f"{kind}: group={len(groups[kind])}, body={len(candidates)}, retained={len(kept)}, "
              f"discarded={discarded}, representatives={len(reps)}", flush=True)
        if kind == "U3":
            reps, marked_kept, discarded = reduce_orbits(kept, groups["U3_IV"], prefixes)
            assert marked_kept == kept and discarded == 0
            write_representatives("U3_IV", reps)
            print(f"U3_IV: group={len(groups['U3_IV'])}, retained={len(kept)}, "
                  f"representatives={len(reps)}", flush=True)


if __name__ == "__main__":
    main()
