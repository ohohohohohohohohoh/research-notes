# Does nonreciprocity improve optical memory, or just change where signal and noise accumulate?

Wenrui Ma · Working note, 23 December 2026. AI-assisted derivation, literature review and numerical checks. Not peer-reviewed. Classical linear model; no hardware or quantum-performance claims.

**Takeaway.** In an open chain whose directional couplings are related to reciprocal ones by a diagonal similarity transformation, a signal injected and measured at the same site has exactly the same noiseless waveform. What changes is where optical energy and disturbances accumulate. With equal independent node noise, one cannot improve the single-frequency, same-port signal-to-noise ratio at fixed internal signal energy. The equal-noise assumption matters: moving one noisy site from left to right can flip which direction wins, even at matched internal energy.

## Assumptions and proof

Take stable discrete envelope dynamics `x[t+1] = A x[t] + e_p u[t] + ξ[t]`, with zero initial state and one fixed field readout `y[t]=e_pᵀx[t]`. The reciprocal reference satisfies `A₀ᵀ=A₀` (complex symmetric, not necessarily Hermitian). Its comparator is `A_g=D A₀ D⁻¹` for a positive diagonal matrix D. State units are fixed: `Σ|x_j|²` means the same modeled stored optical signal energy in both systems. We consider classical additive disturbances after each update, independent across sites and of the input; initially each has the same power spectrum. No detector noise or gain-dependent/thermal quantum bath is assumed.

At angular frequency ω, define `R₀=(exp(iω)I−A₀)⁻¹`. The directional transfer matrix is `R_g=D R₀ D⁻¹`, so `(R_g)pp=(R₀)pp`. This is exact for every frequency and, equivalently, for every input sample in the noiseless system. Comparing delayed-input recall at this port without noise cannot distinguish the networks.

At one frequency, let `w_j=|(R₀)jp|²=|(R₀)pj|²` (reciprocity) and `r_j=D_j/D_p`. Relative to the reciprocal reference:

- At fixed incident drive, the ratio of **internal signal energy** is `e = Σ w_j r_j² / Σ w_j` (propagation from the driven port).
- The ratio of **output noise power spectral densities** is `n = Σ w_j/r_j² / Σ w_j` (propagation back to the readout).
- By Cauchy–Schwarz, `(Σ w_j r_j²)(Σ w_j/r_j²) ≥ (Σ w_j)²`, so `e n ≥ 1`. When the reference signal is nonzero, rescale the incident drive to match stored signal energy. The resulting same-port SNR ratio is `1/(e n) ≤ 1`. Equality requires r_j constant wherever w_j is nonzero.

This last comparison matches stored optical energy by changing the drive: it does **not** assert equal incident power simultaneously, nor equal pump or wall-plug power. It concerns a monochromatic signal, not a general broadband task score.

A stronger statement holds at the center p of a mirror-symmetric open chain with `r_j=exp[g(j−p)]`. At a mirror pair `p±m`, the reciprocal impulses agree. In the directional chain their noiseless energies add with a factor `cosh(2gm) ≥ 1` relative to that pair before the transformation; the same factor applies to its summed contribution to output noise. Thus the center yields the *same* signal and uses no less stored signal energy at each time for any fixed drive. For equal independent Gaussian node disturbances, the finite-trace noise covariance difference is positive semidefinite: each mirrored pair contributes `2(cosh(2gm)−1) H_m C H_m*`, where H_m is its common reference transfer to the center and C the disturbance covariance over time. For real Gaussian disturbances (or proper complex Gaussian disturbances), the directional center readout consequently has the same statistical law as the reciprocal readout plus independent noise. The optimal decoder cannot gain from that degradation. This is an ideal-model statement, not a prediction about each finite-sample trained readout.

## Numerical checks and a positive control

Nine sites, open boundaries, diagonal coefficient 0.30, reference hopping 0.27, directional hoppings `0.27 exp(±g)`, g=0.55 unless noted. Both matrices have the same eigenvalues and satisfy the common contraction bound `||A||₂ ≤ 0.30 + 0.54 cosh(0.55) = 0.923755 < 1`; the actual norms differ (0.813571 reciprocal; 0.897873 directional). All tests run in NumPy on CPU, with no fitting or hyperparameter search.

| Test | Directional / reciprocal, unless specified |
| --- | ---: |
| Same center drive/readout, 4,096 deterministic-seed Gaussian samples | max absolute signal difference 4.44×10⁻¹⁶ |
| Center drive, time-integrated internal signal energy, same input | 1.310861 |
| Center noise power on 513 frequencies including DC and Nyquist | 1.074815 to 1.645433 |
| Left-end drive/readout at DC: noise power, fixed input | 0.839892 |
| Same left end: internal signal energy, fixed input | 2.259955 |
| Same left end: SNR after matching internal signal energy | 0.526837 |
| All nine ports × 257 frequencies with equal node noise, fixed internal signal energy | SNR ratio 0.369351 to 0.930299 |

**Break the assumption.** Repeat the center/DC comparison with variance 16 at the site immediately to the right of center and variance 1 at all other sites, identically in both networks. At g=+0.20, the equal-energy SNR ratio is **1.191223**; at g=−0.20 it is **0.699255**. Moving the hotspot one site to the *left* swaps the numbers. With `q_j` the node-noise spectra, the directional output noise is proportional to `Σ q_j w_j exp[−2g(j−p)]`: the hotspot reverses its slope at g=0, while the symmetric signal-energy cost has zero slope there. Here nonreciprocity routes technical noise away from the readout. That is not an increase in noiseless processing capacity and it is **not** a 19% advantage over the best possible reciprocal architecture.

## What is established, and what would be worth testing

The imaginary-gauge map and its propagator scaling are prior art, e.g. [McDonald & Clerk (2020)](https://www.nature.com/articles/s41467-020-19090-4) and [Qi et al. (2024)](https://doi.org/10.1103/PhysRevB.110.075411). [Ganguli, Huh & Sompolinsky (2008)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2596211/) studied nonnormal dynamics and Fisher memory under injected noise. The elementary energy/noise product above is presented as a reproducible **benchmark control, not a priority claim**.

Do not conflate this model with [Ivaki et al. (2025)](https://arxiv.org/abs/2506.07676), which relates an exceptional point to a learning transition on interacting spin graphs; [Zhang et al. (2026)](https://doi.org/10.1088/2058-9565/ae9abe), which studies an imaginary interaction term in a quantum XY chain; or [Sannia et al. (2026)](https://doi.org/10.1038/s41534-026-01257-4), which studies non-Markovian memory revivals. None is refuted by a linear gauge-equivalent chain. A physical network can also have correlated reservoirs, nonuniform losses, multiple readouts, or nonlinear dynamics that invalidate these assumptions.

The next experiment is to inject equal-energy probe sequences into both configurations, independently measure each node’s disturbance spectrum and calibrated stored energy, move a controlled noise source to the mirror site, and test the predicted reversal. Freeze the positions, signs and decision metric first. Test a held-out disturbance spectrum and compare against a reciprocal design allowed to redistribute coupling/loss at the same resource budget, not just the fixed reference. A 19% SNR change in this simple simulation is motivation for that control, not a hardware result.

Run `python reproduce.py` with Python 3 and NumPy. It prints the values above and checks the matrix identities, energy inequality and sign reversal.
## Follow-up: optimize the reciprocal comparator

[Exact reciprocal-control comparison](RECIPROCAL_CONTROL.md): the apparent adjacent-site heterogeneous-noise advantage over the uniform baseline reverses under a reciprocal two-link redesign preserving the complete center transfer. A separate five-site fixed-transfer outer-hotspot example, with capped scalar nearest-neighbor links, retains a rigorously certified advantage over every reciprocal competitor in that restricted class. These are equal modeled internal signal energy comparisons, not equal wall-plug energy or general memory benchmarks.
