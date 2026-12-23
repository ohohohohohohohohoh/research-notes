# When a middle action chunk is unavailable, can rematching recover the path?

**Wenrui Ma · AI-assisted working note · 23 December 2026.** This note audits one graph built from recorded demonstrations in the **simulated** D3IL Avoiding task. It tests an artificial loss of complete middle chunks, not camera frame drops or execution on a physical robot.

## Comparison

A [previous audit](../README.md) divides 96 planar end-effector demonstrations into three disjoint pools of 32. There are two four-frame seam windows, [12,16) and [24,28), using zero-based frame indices. Two candidate chunks are compatible at a seam only if their maximum framewise Euclidean action distance over the entire window is at most 2 cm. Each chunk may be used in at most one complete path. The existing [certificate](../certificate.json) contains a fixed optimal packing of 11 compatible left–middle–right paths.

Keep the same split, windows, tolerance, and frozen packing. Remove either one or two middle chunks and compare (i) discarding the affected original paths with (ii) recomputing an optimal packing after seeing exactly which chunks disappeared. The perturbation and comparison are new; **the trajectories are not a new holdout set**.

| Middle chunks removed | Cases | Paths remaining: number of cases | Cases where rematching helped |
|---:|---:|---|---:|
| 1 | 32 | 10: 11; 11: 21 | 0 |
| 2 | 496 | 9: 55; 10: 231; 11: 210 | 0 |

Thus 11 single removals and 286 double removals damage the original packing. None of those losses is recoverable by rearranging the surviving chunks. The counts enumerate all sets of each size, not their probabilities in a real system.

## Why the negative result is exact

Call a middle chunk *usable* if it has at least one compatible left predecessor and at least one compatible right successor. Exactly 11 of the 32 are usable, and the frozen packing uses every one of them. Write U for this set and D for **any** set of removed middle chunks. Every surviving path consumes a distinct member of U minus D, so its cardinality bounds the optimum from above. Keeping the original paths through U minus D attains that bound. Hence the surviving optimum is exactly |U minus D|, even for larger deletion sets.

This argument relies on a packing that saturates the usable middle chunks. It does not rule out gains from rematching other graphs, endpoint losses, different tolerances or new demonstrations. We do not assess trajectory dynamics, obstacle clearance after stitching, closed-loop success, or performance on a humanoid.

## Reproduction and provenance

Run from this directory with Python, NumPy, NetworkX and SciPy:

```sh
python audit_middle.py
# Optional: also rebuild both edge relations from an independently obtained source file.
python audit_middle.py --parquet file-000.parquet
```

The first command reads the existing certificate from its parent directory and prints [aggregate.csv](aggregate.csv). It verifies the frozen assignment, checks an explicit feasible packing and a unit-capacity minimum cut for each case, and compares the optimal value from NetworkX Edmonds–Karp with SciPy Dinic. The second command also needs pandas and PyArrow; no command downloads anything. Tested with SciPy 1.13.1 and NetworkX 3.6.1. Do not use Python's `-O` flag.

Source: [D3IL benchmark, Jia et al.](https://github.com/ALRhub/d3il); [LeRobot-format Avoiding dataset, yongjincho](https://huggingface.co/datasets/yongjincho/d3il_avoiding), revision `13a63473725f14e424c964175337d03ba7ffcaa7`. The independently read Parquet file held 7,305 frame records for the 96 episodes. Its SHA-256 was `edcf6986718aef8796f4a505da012efbe1d449e700dac9a068c084db5aa8c8e1`; both reconstructed seam matrices matched the certificate entry for 2 cm. The derived CSV contains counts only. No trajectories, upstream code, data excerpts or recordings are distributed in this note. The dataset card labels the conversion MIT; see the linked sources for their terms. No repository-wide license is added here.
