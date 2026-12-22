# Does fixing a Ramsey fringe's midpoint cost predictive accuracy?
**Research note for Wenrui Ma (马文睿).** Wenrui Ma initiated the optics research project; analysis design, code, retrospective calculations, and this draft were prepared with OpenAI AI assistance. This does not imply the experimental authors participated in, endorsed, or reviewed this note.

Secondary analysis of experimental trapped-ion data. A free midpoint reduced error on held-out phases for 29 of 33 included scans. It did not always help, nor does this identify why midpoints differ.

**Sources.** Measurements: A. Kovalenko, M. T. Pham, K. Singh, O. Číp and L. Slodicka, “Experimental Data – Quantum non-Gaussian coherences of an oscillating atom,” [Zenodo v1](https://doi.org/10.5281/zenodo.15797402) (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/). Associated [peer-reviewed paper](https://doi.org/10.1103/5nxx-r97j). At each delay the authors measured excitation probability while scanning the phase of the second Ramsey pulse. Data are batch probabilities, not individual shot histories. We used the [Matrix-Free Learning from Quantum Measurements transcription](https://github.com/thmolena/Matrix-Free-Learning-from-Quantum-Measurements/tree/9895bfe2fcc7e2d140253f1f4b8526a08476e2c0/code/src/ctpcpinn/data) matching published SHA-256 197424d048c612e5ab8605129a45a46108153758af257ae5b1b63c6436291711. That project already performed phase holdouts and multiharmonic fitting. This is a targeted offset ablation, not a first demonstration. Direct original archive downloads returned 403; we did not ourselves rederive the transcription. Zenodo lists original MD5 c78b673a91a93399b1b4f13699f31ce8.

**Frozen comparison.** The input has 177 traces and 40,787 probabilities. The phase-grid/length rule (1° or 2° steps, contiguous zero-based indices, scan length within ±1 sample of 360°/step) retains 33 traces across six of eight state labels. The other 144 scans fail the length/grid filter; extra or fewer observations do not imply low-quality measurements. Fifteen included scans share one state label. For each trace, fit on indices mod 4 != 1, test on the rest. Fit sine and cosine terms by ordinary least squares with either a fixed 0.5 midpoint or a free intercept. No clipping, reweighting or parameter tuning. The primary fit uses harmonic 1. A pre-outcome sensitivity check uses harmonics 1 through 10 because the earlier fit documents higher harmonics. Equal trace weights, no independence assumption.

| Basis | Test observations | Mean test MSE fixed | Mean test MSE free | Median paired difference (fixed − free) | Lower error with free offset |
|---|---:|---:|---:|---:|---:|
| 1 | 2,115 | 0.072952 | 0.069894 | 0.000508 | 29/33 |
| 1–10 | 2,115 (same observations) | 0.011682 | 0.008627 | 0.000512 | 29/33 |

Four scans worsened under each basis; the mean improvement exceeds the paired median and should not be described as typical. Basis complexity changes absolute errors more than the offset. This tests interpolation within recognized scans, not held-out delays, states, instruments, or days. The 0.5 constraint is illustrative, not asserted by the experimental authors. Offset may reflect state preparation, measurement, physics or drift; these data do not distinguish them. No new hardware runs, sequential interventions, independent process-tensor validation, evidence of non-Markovianity or scientific novelty are claimed.

**Reproduce.** Python and NumPy only; checked twice and derived outputs were byte-identical. Fetch the pinned CSV and pass it to the script; input digest and least-squares rank are checked:
```sh
curl -fL https://raw.githubusercontent.com/thmolena/Matrix-Free-Learning-from-Quantum-Measurements/9895bfe2fcc7e2d140253f1f4b8526a08476e2c0/code/src/ctpcpinn/data/ramsey_zenodo15797402.csv -o input.csv
mkdir -p results
python offset_audit.py input.csv results
```
Only our code, this report, summary JSON and derived per-scan scores and offsets are included; third-party measured probabilities are not republished.
