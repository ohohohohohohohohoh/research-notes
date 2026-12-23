# What can two-rail population counts tell us about coherence?

**Wenrui Ma · AI-assisted working note · 24 December 2026**  
Secondary analysis of public data from Chou et al.; no new hardware measurements.

At an idle time of 1,000.024 μs, the published counts give an empirical upper bound of **0.10090949** on one specified logical coherence-transfer coefficient. Dropping final erasures would give **0.97938588** instead. Neither number is a measurement of coherence: a completely dephasing channel reproduces exactly the same population table.

## Which trials count?

Kevin Chou's [public dataset](https://doi.org/10.5281/zenodo.11099521) contains decoded outcome counts for a superconducting dual-rail cavity qubit. We use the four computational-basis preparation files behind Fig. 3 of [Chou et al., *Nature Physics* 20, 1454–1460 (2024)](https://doi.org/10.1038/s41567-024-02539-4). The authors separately report phase-sensitive Ramsey and echo experiments in Fig. 4. Here the question is deliberately narrower: what can Fig. 3 alone establish?

For each attempted preparation, distinguish an initial failed preparation (FSP) from a final erasure. Among trials passing the preparation check, 01 denotes logical 0; 10 denotes logical 1; 00, 11 and the ambiguous label A count as final erasures. These definitions reproduce the authors' published columns to their displayed precision. The authors' 0L and 1L columns use only 01+10 as their denominator. The readout-erasure fraction uses all accepted preparations.

| Sweep/input | Delay settings | Attempts | FSP | Accepted | Correct rail | Flipped rail | Final erasure |
|---|---:|---:|---:|---:|---:|---:|---:|
| Short / 0 | 11 | 1,100,000 | 301,059 | 798,941 | 719,164 | 273 | 79,504 |
| Short / 1 | 11 | 1,100,000 | 280,759 | 819,241 | 735,752 | 79 | 83,410 |
| Long / 0 | 21 | 2,100,000 | 564,541 | 1,535,459 | 694,458 | 3,989 | 837,012 |
| Long / 1 | 21 | 2,100,000 | 505,318 | 1,594,682 | 513,006 | 1,276 | 1,080,400 |
| **Total** | **64 prep × delay cells** | **6,400,000** | **1,651,677** | **4,748,323** | **2,662,380** | **5,617** | **2,080,326** |

[All 64 rows with exact integer counts](basis_counts_64.csv) include the three distinct flag counts. The short and long sweeps are kept separate, even when the nominal delay is identical. The **1,000.024 μs** endpoint illustrates exactly what postselection removes:

| Input | Attempts | FSP | Accepted | 00 | 01 | 10 | 11 | A |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 100,000 | 26,810 | 73,190 | 58,860 | 12,471 | 314 | 49 | 1,496 |
| 1 | 100,000 | 23,913 | 76,087 | 69,989 | 77 | 4,547 | 4 | 1,470 |

## The exact population-only constraint

Fix one delay. Assume trusted logical input states conditional on accepted preparation and a calibrated final logical measurement. All inputs at this delay must probe the same effective process. Let $\mathcal E$ be its trace-nonincreasing logical output map *before* the final measurement, not the channel that outputs only classical labels. Write $p_{ij}=\langle i|\mathcal E(|j\rangle\langle j|)|i\rangle$ and $s_j=p_{0j}+p_{1j}$. Our target is the single complex matrix element

$$K=\langle 0|\mathcal E(|0\rangle\langle1|)|1\rangle.$$

**Claim.** Given the two exact basis-population columns and all final flag probabilities, the feasible values of $K$ form the closed disk $|K|\le U$, with $U=\sqrt{p_{00}p_{11}}$.

**Proof.** In input-first order, the Choi matrix restricted to $|0,0\rangle, |1,1\rangle$ has diagonal $p_{00},p_{11}$ and upper-right entry $K$. Its positivity gives the bound. To attain phase $\phi$ on the boundary, use one Kraus operator $\operatorname{diag}(\sqrt{p_{00}},e^{-i\phi}\sqrt{p_{11}})$. For each other outcome $o$ (a flip or an individual flag) on input $j$, add $\sqrt{p_{o|j}}|o\rangle\langle j|$, using distinct orthogonal output labels for distinct flags. The squared Kraus operators sum to the identity on the input, so the extended channel preserves trace and reproduces every observed population. Restrict its output to the logical subspace to recover $\mathcal E$. Mixtures of boundary channels fill the disk, including its center. If either diagonal is zero, positivity forces $K=0$. ∎

At the long endpoint the plug-in radius is $\sqrt{(12471/73190)(4547/76087)}=0.10090949\ldots$. The survivor-only counterpart uses 12,785 and 4,624 as denominators instead: $U_{\rm post}=U/\sqrt{s_0s_1}\approx0.97938588$. The reduction factor is $\sqrt{s_0s_1}\approx0.10303$. When $s_0\ne s_1$, normalizing each input column after postselection does not in general define a linear, trace-preserving channel. The following estimates refer to the first and last matched delay in each sweep, selected before inspecting numerical rows.

| Sweep | Delay (μs) | Empirical $U$ | Simultaneous 95% interval for $U$, rounded outward | Survivor-only comparison |
|---|---:|---:|---:|---:|
| Short | 0.024 | 0.91877541 | [0.91214, 0.92541] | 0.99984348 |
| Short | 20.024 | 0.87906772 | [0.87243, 0.88570] | 0.99964290 |
| Long | 0.024 | 0.92180179 | [0.91521, 0.92839] | 0.99983842 |
| Long | 1000.024 | 0.10090949 | [0.09337, 0.10833] | 0.97938588 |

The confidence calculation allows 16 marginal probabilities: correct and surviving on each input at four endpoints. Conditional on $n$ accepted trials per input and setting, assume independent, stationary trials. Clip each marginal's empirical fraction plus or minus $\sqrt{\log(640)/(2n)}$ to $[0,1]$. Two-sided Hoeffding bounds and a union bound give at least 95% joint coverage. Apply the geometric mean to the endpoints for the two correct probabilities. At the long endpoint the unrounded upper limit is 0.10832070302046; **the conservative confidence region for $|K|$ is [0, 0.10833]**. The positive lower bound for $U$ is **not** a lower bound for $|K|$.

This is a per-delay partial-identification result. It does not infer the memory's intrinsic dephasing time, separate preparation/readout errors, impose common dynamics across delays, or establish phase calibration or stationarity from an aggregate file. No shot chronology is available in the four CSVs.

## A prospective measurement of $K$, not another bound on it

Prepare $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt{2}$ at the four phases $0,\pi/2,\pi,3\pi/2$ and measure calibrated logical $X$ or $Y$. Interleave the eight settings. Score each accepted preparation as $+1$, $-1$, or **zero for a final erasure**. Provided each setting samples the same logical process and the readout rotations implement the stated logical observables on surviving outputs, the identity $X-iY=2|1\rangle\langle0|$ gives

$$ K=\tfrac14\sum_\phi e^{i\phi}\big(\langle X\rangle_\phi-i\langle Y\rangle_\phi\big). $$

The four phases cancel both population terms and the reverse-coherence component. With $n$ independently sampled accepted trials per setting, either coordinate of the estimator is an average of $4n$ signed scores in $[-1,1]$. Applying Hoeffding separately at coordinate tolerance $\epsilon/\sqrt2$ gives $\Pr(|\widehat K-K|>\epsilon)\le4e^{-n\epsilon^2}$. At 95% confidence and complex absolute error 0.05, **1,753 accepted trials per setting, 14,024 accepted trials total**, suffice. This is a prospective sufficient budget, not a shot count already acquired for these settings or a guarantee against drift or calibration error.

## Reproduction, credits and limits of review

- [Frozen local protocol](PROTOCOL_FROZEN_BEFORE_COUNTS.md); [Python checker](check_dualrail_counts.py); [aggregate result, endpoints and source digests](aggregate_result.json); [exact-count table exporter](export_basis_counts.py). Run the two Python files normally (not with optimization); they require Python 3 and curl and fetch only the four public CSVs.
- [Independent PowerShell arithmetic and source audit](independent_audit_counts.ps1): run with the switch **-CheckRaw** to re-read all four original CSVs independently of the Python implementation. The two checks agree on all row conservation tests, totals and endpoints. The Choi construction and prospective bound also received a separate AI-assisted algebra check; this is not journal peer review or a new experimental replication.
- **Data credit:** Kevin Chou, *Datasets for “A superconducting dual-rail cavity qubit with erasure-detected logical measurements”* (2024), [Zenodo DOI](https://doi.org/10.5281/zenodo.11099521), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The supplied table relabels and aggregates the public integer counts; the channel-completion analysis is ours, and no endorsement by the experimental authors is implied. The [experimental paper](https://doi.org/10.1038/s41567-024-02539-4) has separate publication rights. No article figures, article text, raw waveforms or private shot logs are reproduced here.
- **Note credit:** Wenrui Ma; AI assistants helped develop the analysis, write the code and check the calculations. Working note, not a claim of priority or a solution of a general dephasing-identification problem.
