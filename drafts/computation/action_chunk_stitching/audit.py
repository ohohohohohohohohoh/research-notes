"""Audit overlapping action chunks in D3IL Avoiding (numpy, pandas, pyarrow, networkx).

Run: python audit.py --certificate certificate.json
The certificate contains complete pairings and minimum vertex cuts for the fixed split.
"""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import gettempdir
from urllib.request import urlopen

import networkx as nx
import numpy as np
import pandas as pd


REVISION = "13a63473725f14e424c964175337d03ba7ffcaa7"
URL = (f"https://huggingface.co/datasets/yongjincho/d3il_avoiding/resolve/{REVISION}"
       "/data/chunk-000/file-000.parquet")
SHA256 = "edcf6986718aef8796f4a505da012efbe1d449e700dac9a068c084db5aa8c8e1"
WINDOWS = ((12, 16), (24, 28))  # zero-based, stop excluded
N = 32


def load_actions(path):
    if path is None:
        path = Path(gettempdir()) / "d3il_avoiding_13a63473.parquet"
        if not path.exists():
            with urlopen(URL, timeout=45) as response:
                payload = response.read()
            if hashlib.sha256(payload).hexdigest() != SHA256:
                raise ValueError("Downloaded parquet checksum mismatch")
            path.write_bytes(payload)
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Parquet checksum mismatch")
    frame = pd.read_parquet(path)
    traces = []
    for episode, rows in frame.groupby("episode_index", sort=True):
        rows = rows.sort_values("frame_index")
        assert episode == len(traces)
        assert np.array_equal(rows.frame_index, np.arange(len(rows)))
        action = np.stack(rows.action.to_list())
        desired = np.stack(rows["observation.state"].to_list())[:, :2]
        assert np.array_equal(action[:-1], desired[1:])
        assert len(action) >= 40
        traces.append(action[:40].astype(np.float64))
    assert len(traces) == 3 * N
    return np.stack(traces)


def distances(traces):
    matrices = []
    for start, stop in WINDOWS:
        window = traces[:, start:stop]
        offsets = window[:, None] - window[None, :]
        matrices.append(np.linalg.norm(offsets, axis=-1).max(axis=-1))
    return matrices


def seam_graphs(matrices, pools, tol_cm):
    return [matrix[np.ix_(left, right)] <= tol_cm / 100
            for matrix, left, right in zip(matrices, pools, pools[1:])]


def network(relations):
    graph = nx.DiGraph()
    for layer in range(1 + len(relations)):
        for i in range(N):
            entry, leave = (layer, i, 0), (layer, i, 1)
            graph.add_edge(entry, leave, capacity=1)
            if layer == 0:
                graph.add_edge("source", entry, capacity=N + 1)
            if layer == len(relations):
                graph.add_edge(leave, "sink", capacity=N + 1)
    for layer, compatible in enumerate(relations):
        for i, j in np.argwhere(compatible):
            graph.add_edge((layer, int(i), 1), (layer + 1, int(j), 0), capacity=N + 1)
    return graph


def adjacent_optima(relations):
    return [nx.maximum_flow_value(network([edge]), "source", "sink") for edge in relations]


def cheapest_full_stitch(graph, pools, relations):
    # One free use per candidate. Each further use costs one unit of shifted mass.
    if not nx.has_path(graph, "source", "sink"):
        return None
    priced = nx.MultiDiGraph(graph)
    for t in range(3):
        for i in range(N):
            priced.add_edge((t, i, 0), (t, i, 1), capacity=N, weight=1)
    priced.nodes["source"]["demand"] = -N
    priced.nodes["sink"]["demand"] = N
    cost, flow = nx.network_simplex(priced)
    schedule = []
    for entry, arc in flow["source"].items():
        for _ in range(arc[0]):
            path = [entry[1]]
            for layer in (0, 1):
                outgoing = flow[layer, path[-1], 1]
                target = next(node for node, arcs in outgoing.items() if arcs[0] > 0)
                outgoing[target][0] -= 1
                path.append(target[1])
            schedule.append(tuple(path))
    assert len(schedule) == N
    assert all(relations[0][i, j] and relations[1][j, k] for i, j, k in schedule)
    changed = [N - len({path[t] for path in schedule}) for t in range(3)]
    assert sum(changed) == cost
    return {"total_shift_units": cost, "layer_shift_units": changed,
            "all_good_episode_triples": [
                [int(pools[t][i]) for t, i in enumerate(path)] for path in schedule]}


def certify(pools, relations):
    graph = network(relations)
    value, flow = nx.maximum_flow(graph, "source", "sink")
    cut_value, (before, after) = nx.minimum_cut(graph, "source", "sink")
    assert cut_value == value
    cut = {(t, i) for t in range(3) for i in range(N)
           if (t, i, 0) in before and (t, i, 1) in after}
    assert len(cut) == value
    good = []
    for entry, units in flow["source"].items():
        if units:
            path = [entry[1]]
            for layer in (0, 1):
                outgoing = flow[layer, path[-1], 1]
                target, = [node for node, amount in outgoing.items() if amount]
                path.append(target[1])
            good.append(tuple(path))

    # Independently check the upper bound by enumerating all accepted triples.
    compatible = relations[0][:, :, None] & relations[1][None, :, :]
    for triple in np.argwhere(compatible):
        assert any((t, i) in cut for t, i in enumerate(triple))
    # Complete the distribution by pairing unused candidates in episode order.
    unused = [sorted(set(range(N)) - {path[t] for path in good}) for t in range(3)]
    complete = good + list(zip(*unused))
    assert all(sorted(path[t] for path in complete) == list(range(N)) for t in range(3))
    assert len(good) == value == sum(int(compatible[path]) for path in complete)
    return {
        "successors_by_pool_index_0based": [
            [np.flatnonzero(row).tolist() for row in edges] for edges in relations
        ],
        "adjacent_best_counts": adjacent_optima(relations),
        "whole_best_count": value,
        "independent_good_triples": int(compatible.sum()),
        "independent_total_triples": int(compatible.size),
        "complete_pairing_episode_ids": [
            [int(pools[t][i]) for t, i in enumerate(path)] for path in complete
        ],
        "cut_layer_0based_and_episode_id": [[t, int(pools[t][i])] for t, i in sorted(cut)],
        "minimum_reweighting": cheapest_full_stitch(graph, pools, relations),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="Use a local copy of the pinned parquet")
    parser.add_argument("--certificate", type=Path, help="Write exact witnesses as JSON")
    args = parser.parse_args()
    matrices = distances(load_actions(args.data))
    pools = np.arange(3 * N).reshape(N, 3).T
    report = {"parquet_url": URL, "sha256": SHA256, "pools": pools.tolist(),
              "overlap_windows_start_stop": WINDOWS, "results_by_tolerance_cm": {}}
    for tol_cm in (1, 2, 4):
        result = certify(pools, seam_graphs(matrices, pools, tol_cm))
        report["results_by_tolerance_cm"][tol_cm] = result
        print(tol_cm, "cm | adjacent, whole, independent numerator over 32^3:",
              result["adjacent_best_counts"], result["whole_best_count"],
              result["independent_good_triples"])
        fix = result["minimum_reweighting"]
        print("  all-compatible schedule, frequency shift units by layer:",
              None if fix is None else fix["layer_shift_units"])

    gaps = []
    for seed in range(100):
        split = np.random.default_rng(seed).permutation(3 * N).reshape(3, N)
        relations = seam_graphs(matrices, split, 2)
        optimal = nx.maximum_flow_value(network(relations), "source", "sink")
        gaps.append(min(adjacent_optima(relations)) - optimal)
    report["random_splits_2cm_gap_counts_seeds_0_to_99"] = gaps
    print("2 cm random splits | positive gaps, median gap in slots:",
          np.count_nonzero(gaps), np.median(gaps))
    if args.certificate:
        args.certificate.write_text(json.dumps(report, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
