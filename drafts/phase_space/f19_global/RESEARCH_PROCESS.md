# F19 research process and annotated evidence manifest

Wenrui Ma · UCAS · 23–24 December 2026. AI-assisted working research. This is a chronological methodological record, not a solution of the sharp conjecture. We separate internally reviewed results, restricted-family results, failed sufficient conditions, and pending work.

## A. Initial global reduction (23 December, evening)

- Began with the published conjecture and the pre-existing bilinear √2 estimate. Used Gaussian coherent-state resolution to express Wigner interference terms exactly, rather than treating the Husimi envelope alone as sufficient.
- Truncated Bargmann/Fock expansions by Fejér means to preserve the relevant weighted L1 topology. A genuine strict violation, if it exists, has finite-polynomial approximants. Finite truncation searches alone cannot establish equality or rule out all violations.
- Proved a quantitative separation/non-escape estimate using randomly shifted coherent-synthesis cells and a real oscillatory averaging loss. A fixed background and a remote packet have a strict real cross-Wigner loss (2√2/π<1). This yields attainment of the pure-state supremum, compactness modulo Weyl shifts, and strict improvement over √2.
- Combined the balanced-splitter nonnegative Wigner identity with Gaussian heat smoothing. A Gagliardo–Nirenberg inequality derived from sharp Hausdorff–Young gives J²≤2T²−27/32, for normalized states; the estimate was checked for all finite-T mixtures by convexity and concavity.
- Derived a true large-area result: T≥4700 implies J≤T. This threshold is in Husimi area units, not photon number. Exploratory optimization over coherent superpositions and Fock chirps found no violation. This negative experimental evidence is not proof.
- First integrated parity bound: S≤√(229/128)≈1.33755841. [Full analytic working derivation](INTEGRATED_PARITY_BOUND.md). Improved the integrated thermal correction to obtain approximately 1.30784968. This route exploits even parity of every relative-mode conditional slice of an equal-input balanced beam splitter, not a claim that every even two-mode state is physically admissible.

## B. Iterative global refinements and extremizers

- Replaced scalar, pointwise estimates with actual integrated parity/thermal constraints and sharper Gaussian heat inequalities. Iterative certified upper envelopes descended through 1.119172014, 1.117981, and finally below 1.117420 at 04:12 on 24 December. The latest bound was independently proof-reviewed and its exact rational verifier rerun.
- For a hypothetical supercritical optimizer, retained the full complex signed Euler equation. With H=(∫√Q/√(8π)), σ=sign(W_f), and polarized Wigner distribution W(g,f), the actual maximum obeys ∫σ W(g,f)=S H(f) ℓ_f(g), where ℓ_f is the derivative functional of H. A stationary number state need not be a maximum; first-order stationarity alone is inadequate.
- Derived exponential localization and moment constraints for hypothetical maximizers, effective finite-dimensional approximation, exclusion of large variance and finite stellar rank as global maximizing configurations. In particular the centered amplitude variance is <2104 and the exponential first moment bound is Eν exp(|r|/200)<25 for the normalization used in the proof. These bounds do not exclude infinite-stellar candidates.
- A pointwise Gaussian-smoothed envelope dominance that seemed stronger than the conjecture failed already on a small Fock family. Its failure does not refute the global integral inequality.

## C. Intermediate-scale structural work (24 December, early morning)

- The stronger all-scale thermal auxiliary and the soft chi-square auxiliary were developed separately. Exact Gaussian localization composition and endpoint formulas were derived. They create sufficient generator criteria, but do not themselves establish a sign at every scale.
- The proposed soft-generator criterion with coefficient 1/4 fails for the actual perturbation F(z)=1+ε z³/√6: its leading discrepancy is +ε²/18. The local generator threshold is at least 7/27, not a counterexample to the underlying auxiliary inequality and not a counterexample to F19.
- Even, positive, and squared-vacuum-slice constraints on relaxed two-mode purifications were shown insufficient. The full physical identical-copy splitter condition is stronger: in a consistent holomorphic chart it entails Ψ(Ψzz−Ψww)−(Ψz²−Ψw²)=0. Relaxed examples without this factorization are not physical one-mode violations.
- Proved restricted asymptotic estimates for growing Fock shells (width ≤n^(1/64)), finite polynomial semiclassical graph waves, and macroscopic smooth coherent arcs. Their applicable asymptotic bounds are below 1, but they do not cover arbitrary high-energy states or all finite scales.
- For the true signed original Wigner integral, a finite-amplitude rank-two Gaussian trial-space test was derived using exact parity-compression matrices. For two orthogonal physical columns, mandatory rectification and a simultaneous Husimi-amplitude penalty constrain any hypothetical optimizer and its displaced parity-reflection partner. A selection theorem forcing a contradiction remains absent.

## D. Universal strong-localization endpoint (08:05–08:18, 24 December)

Let F be the normalized-convention Bargmann entire function with amplitude p(z)=exp(-|z|²/2)|F(z)| and dμ=d²z/π. Define the simple-star coefficient

```
C_f = ∑ over simple zeros ζ of exp(-|ζ|²)|F'(ζ)|².
```

Local holomorphic factorization, magnetic Gaussian localization and summable local bounds allow infinitely many roots and arbitrarily clustered roots (locally finite, since nonzero entire). For finite integrated Husimi amplitude the heat-smoothed Laplacian-square divergence has coefficient C_f. When C_f>0 the original strong-localization Wigner-excess/area-excess ratio and derivative ratio are asymptotic to 2/log(1/s), as s→0 in the localization instrument's parameter. Both tend to zero. When all roots have multiplicity at least two or there are no simple roots, the Wigner excess is o(s²) and its derivative o(s); the noncoherent Husimi excess has positive curvature. Joint moving-root estimates imply uniform control on compact noncoherent classes. This is a theorem about the true localized physical ensemble, not a proof of the missing intermediate-scale inequality.

A related independent diagnostic shows why finitely many unitary stationarity conditions cannot finish the proof: for every prescribed finite polynomial degree, cyclically symmetric coherent-packet constructions satisfy all those first-variation stationarity tests and the relevant covariance conditions, yet violate a proposed signed-overlap inequality. Their original ratio remains below 1. Full nonunitary Euler information is needed.

## E. Most recent candidate, not yet independently reviewed (09:05 round)

A root-only working derivation proposed an all-rank mixed-state spectral gap by pairing orthogonal eigenvectors and applying the earlier two-plane rectification theorem. For F_S(ρ)=S T(ρ)−J(ρ), the proposed inequality is

```
F_S(ρ) ≥ c_S min(1, 2(1−λ_max(ρ))),
c_S = (3−√3)/12 + S(2−π/2)(√2−1/2)/4.
```

This derives from an equal-weight pair decomposition and established two-plane inequalities; independent proof review was not completed. It is a candidate, not counted in the certified global upper bound or a pure-state result. No claim that it proves or refutes F19.

## Evidence manifest for later artifact transfer

The following checksums identify specific working documents and scripts. Their full contents are now in the [research archive](archive/); the [scientific-file manifest](archive/PUBLIC_SCIENTIFIC_SHA256.csv) records all 401 published artifacts. The older intermediate analytic proof is separately reproduced for reading convenience. The archive includes exploratory and superseded notes, so read the cited review status and scope before claiming any result.

| Artifact name | SHA-256 | Review status at close |
|---|---|---|
| ADAPTIVE_RADIAL_PHASE_SYMBOL_GLOBAL_BOUND_1117420.md | 28CB8F7FDF5DA585974C6E2602DF625BD6EC91866745116256B5D2B0BAAA5204 | Internally cross-checked |
| verify_radial_phase_shell_1117420.js | ED15A4AE2CE6B918E3D682FEF644306843C11057906C28B5F48630CEC0018172 | Exact verifier rerun |
| INDEPENDENT_RADIAL_PHASE_1117420_AND_THERMAL_LOCALIZATION_AUDIT.md | 97DF8E9044E8328BE259E996A0E5ACA74B8CF49228955ED28FA9856A6A7F7248 | Independent review |
| UNIVERSAL_PHYSICAL_TERMINAL_ALL_SIMPLE_STARS.md | DC60F76D4064E30AC98D839F60F52DB07BDA8442D0401CD7BA8B879390415138 | Internally cross-checked |
| UNIVERSAL_PHYSICAL_WIGNER_TERMINAL_SIMPLE_STAR_COEFFICIENT_AND_DERIVATIVE.md | 1F26B374A79821603D465A5D901EC9411A2C749853DE47696961DAFDE3F704F4 | Internally cross-checked |
| UNIFORM_PHYSICAL_WIGNER_TERMINAL_DERIVATIVE_AND_NEAR_MAXIMIZER_BAND.md | EB334891E14BBD269EAA65961C599DAE4966CE9EAF2B0566AFA093C52DA3C30A | Internally cross-checked |
| EXACT_ORIGINAL_TERMINAL_LOGARITHMIC_RATIO_ALL_SIMPLE_STARS.md | 74172D97CD223860EF7BE4429A8A046928759154D3196C5E969A309A28416F0A | Internally cross-checked |
| FOURFOLD_PHYSICAL_EUCLIDEAN_SQUEEZE_STATIONARY_NEGATIVE_ANNIHILATION_OVERLAP.md | B24AA36B746FEAD296210B7EE13CDFEA331C89585D28404485BA575020BF38C3 | Physical obstruction, review passed |
| SPECTRAL_ALL_RANK_MIXED_GAP_ORTHOGONAL_PAIRING.md | 3B420CFFC22AD50A25F8A6DB8A3C697342B33014A4A8286767BEB77AA3E2CFFE | Pending independent review |

### Final status
The full physical intermediate-scale inequality is still open. We paused the research cycle rather than present partial results as a complete solution. No claim of external peer review, new world record, or priority is made prior to public proof and literature review.
