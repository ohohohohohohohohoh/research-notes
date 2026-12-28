# F19: finite-Fock four-level companion

Wenrui Ma (UCAS) · AI-assisted working proof, 23 December 2026; certificate rerun 28 December 2026.

This companion makes a previously archived restricted-family proof and its exact integer verifier directly accessible. The result is **not** a proof of F19 for arbitrary four-level or all single-mode states. The general sharp constant remains open. See the [main F19 research record](../README.md).

- [Working proof](F19_FOUR_LEVEL_PROOF.md): two Fock blocks `{1,3}` and `{2,3}` satisfy N < (9/10)D; the parity-invariant and partially dephased four-level corollaries explicitly depend on the cited prior results.
- [Integer-only verifier](certify_blocks.py): standard-library Python, using outward bounds and exact rational residuals over the continuum cells. Run with assertions enabled.

```sh
python -I -B certify_blocks.py 256 128 9/10 13
python -I -B certify_blocks.py 256 128 9/10 23
```

Local rerun completed on 28 December 2026:

| Block | Cells | Failed | Minimum cell | Minimum unnormalized certificate residual |
|---|---:|---:|---:|---:|
| 1,3 | 256 | 0 | 38 | 0.023939788682639178 |
| 2,3 | 256 | 0 | 74 | 0.029713931153654585 |

These positive certificate margins are not physical gap measurements, general four-level proofs, or sharp constants. The reproduction verifies the stated finite computation, not an independent human proof review of every derivation.

Original source SHA-256:
- `F19_FOUR_LEVEL_PROOF.md`: `cfc3d1a3daf276609aa98f123406360a50576a9fcde42c97c63e975703b1debc`
- `certify_blocks.py`: `08998efbffe2a03d4ee01fb475eea8943b76cefb959caa043b8e97be0ceae362`

No private author-verification notes, unrelated records, or third-party materials are included. No new external submission to the Open Quantum Problems catalogue is claimed.
