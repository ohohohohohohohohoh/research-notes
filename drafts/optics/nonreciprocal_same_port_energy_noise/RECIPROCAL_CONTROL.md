# A reciprocal control reverses an apparent advantage; a five-site example shows its limit

Wenrui Ma · Research working note, 23 December 2026. AI-assisted derivation and numerical checks. Not peer-reviewed. No optical device was tested.

**Two results.** In the [original note](README.md), a known noisy site one step from the center made a directional chain look 19.12% better than a *uniform* reciprocal chain. Changing only the two center links of the reciprocal chain reverses that comparison without changing its noiseless input–output behavior, network layout or allowed coupling range. This is not a universal no-go: with a noisy site **two** steps away, a five-site chain can beat **every** reciprocal chain in a precisely defined comparison class. We also give an example with an upper coupling cap only, allowing the reciprocal comparator more freedom.

## What is held fixed?

Real, scalar, positive nearest-neighbor links; the same diagonal coefficient at each site; an odd, finite open path; one fixed center input and center readout. Compare the exact same complex-valued center transfer function **at all frequencies**, not merely the DC gain. The input and readout couplings are unchanged. All results concern the stable discrete-time classical envelope model of the original note. Each site has independent additive technical noise with unit spectrum, plus excess spectrum Δ ≥ 0 at one known physical site. The noise distribution is the same across devices; we change actual couplings, not coordinates of the noise sources.

At a selected frequency, normalize the incident amplitude to the same internal **signal** energy. With center transfer H, driven-column norm squared E and center noise spectrum N, SNR per unit stored signal energy is |H|²/(E N). This can require **different input powers**. No equality of wall-plug energy or pump/noise overhead is implied. For an arbitrary fixed input the all-frequency adjacent-site comparison below also uses no more noiseless stored energy pointwise in time.

## 1. An all-frequency adjacent-hotspot control

Start with a uniform reciprocal line of hopping b. Multiply right-going links by r ≥ 1 and left-going links by 1/r to form the directional chain. On the reciprocal comparator, replace just the center-to-left link by b c and the center-to-right link by b h, with

    h = 1/r,    c = sqrt(2 − h²).

The two half-chains are identical. Rotating their two-dimensional arm label at every depth by the *same* orthogonal matrix sends the vector (1,1) to (c,h). Because their internal dynamics are identical, this changes exactly those two center links, preserves the full spectrum and center transfer, and preserves the total signal energy for every input. In the actual site basis the center-to-arm amplitudes and their reciprocal return paths are multiplied by c on the left and h on the right. Both new links lie in [b/r, b r], since 2−r⁻² ≤ r². Frobenius norm of the reciprocal matrix is unchanged; its operator norm is unchanged as well.

At any frequency write wₖ for the squared center-to-one-site response at depth k of either baseline arm and w₀ for the center's squared response. Then E₀=w₀+2Σwₖ. The directional column norm squared and homogeneous output noise spectrum both equal

    B = w₀ + Σ(r²ᵏ + r⁻²ᵏ) wₖ ≥ E₀.

For a right-hand hotspot at depth k, directional output noise is B+Δ wₖ r⁻²ᵏ. The redistributed reciprocal output noise is E₀+Δ wₖ h². **At k=1 the hotspot terms are identical**, irrespective of its strength or spectral color. The reciprocal design thus has no more output noise or internal signal energy, and no lower same-energy SNR at any frequency. In the time domain the mirrored noiseless pair amplitudes have the same waveform, so the same energy inequality holds pointwise for a common arbitrary input. The noise statement here is spectral; no assumption about optimal nonlinear decoding is needed.

For nine sites, diagonal 0.30, b=0.27, r=exp(0.20), hotspot variance 16, DC:

| Design | Same-energy SNR, relative to uniform | Hot/cold center links (amplitude) |
|---|---:|---|
| Uniform reciprocal | 1.000000 | 0.27 / 0.27 |
| Directional | 1.191223 | directional links 0.221057 / 0.329779 |
| Redistributed reciprocal | **1.289003** | 0.221057 / 0.311342 |

The directional design uses 1.057163 times the stored signal energy for the same DC drive as the redistributed reciprocal chain. At equal stored energy its SNR is 0.924143 times that of this comparator. No optimization over a bank of candidate filters was needed. The nine-site comparison does not prove optimality over all reciprocal chains.

## 2. A five-site positive result with a complete reciprocal comparator class

Five sites, all with fixed real diagonal a. Allow each of the four reciprocal links to vary independently while preserving the full center transfer. Write the links in physical order as x, y, v, w. Set s=z−a, where z is the spectral variable. Schur complementation gives the inverse center transfer:

    1/H = s − y² s/(s²−x²) − v² s/(s²−w²).

The target uniform transfer has x=y=v=w=b. Each arm term splits as a positive weight times [1/(s−x)+1/(s+x)] or its analogue at w. **Positive residues cannot cancel**, so matching the target's rational function forces x=w=b and y²+v²=2b². Equality on the unit circle implies identity of these rational functions. This argument obtains the entire admissible class, rather than merely a convenient two-link ansatz. For the cap-only example below, even allowing zero links adds no competitor: the high-frequency coefficient requires y²+v²=2b², yet the cap is strictly below √2 b and therefore both are positive. A zero outer link would add an inadmissible pole at s=0.

Let v=b h be the hot-side center coupling. The limits L ≤ each link ≤ U then require h² ≥ max{(L/b)², 2−(U/b)², 0}, with equality feasible for the limits used below. All feasible designs have the same center transfer and driven energy E₀. As their only noise excess is on the hot side, the smallest feasible h² gives the **best** reciprocal SNR for all Δ>0 and wₖ>0. Set e=B/E₀. The directional-to-best-reciprocal SNR ratio is exactly

    (E₀ + Δ wₖ h²) / [e (B + Δ wₖ r⁻²ᵏ)].

It exceeds 1 iff Δ wₖ (h² − e r⁻²ᵏ) > (e²−1) E₀. This exposes both the residual advantage and the condition that can destroy it. **If the link upper cap is relaxed to √2 b and the lower bound to zero**, a reciprocal comparator can isolate the known noisy arm (or approach isolation for strictly positive links). No corresponding general directional advantage survives in this model.

**Exact DC certificates.** Set a=b=1/4, put the hotspot at the right endpoint (k=2), and set its total variance to 64, i.e. Δ=63. Normalize by the uniform center-entry magnitude squared; the uniform arm weights are w₀=1, w₁=9/64, w₂=1/64 (solve the two outer equations at z=1). Therefore E₀=21/16 and all performance ratios below are rational even when one reciprocal link involves a square root.

| Direction factor r | Admissible reciprocal link range | Directional / **best** reciprocal | Site variance at crossover |
|---|---|---:|---:|
| 5/4 | [b/r, b r] | 29704192000000 / 27730173666841 = **1.071187** | 25.990875 |
| 11/10 | **[0, b r]** | 11146661812000000 / 10684711987927729 = **1.043235** | 10.240863 |

Both positive separations are exact in this five-site model. Every reciprocal competitor is isospectral by the arm rotation and is a contraction; the directional norm is bounded by a+b(r+r⁻¹) ≤ 0.7625 < 1 in these two fixtures. The second line needs **no positive lower coupling bound**. These are distinct fixtures, not confidence intervals. More favorable ratios can be obtained by raising noise unrealistically; that is not evidence about a physical device.

## Interpretation and checks

The fixed-transfer condition represents preserving a calibrated filter or an existing center impulse response. If an application does not require the same transfer, a redesigned reciprocal device could trade waveform distortion for less noise. We fixed on-site dynamics, scalar positive links, path topology, noise locations and budgets, and did not include coherent multiport readout, added links, correlated disturbances, frequency-dependent couplers, adaptive electronics or nonlinear tasks. We have not shown improved memory, a quantum limit, or hardware feasibility. A more useful laboratory question than “does directionality help?” is which couplings really are capped, where independent noise enters, and how much distortion of the desired transfer is acceptable.

Run `node check_reciprocal.js` (no packages). Independent real-block matrix solves check the complex resolvent row/column over 195 cases, plus the nine-site DC fixtures; exact integer fraction arithmetic checks both five-site comparisons against the direct DC solves. The proof establishes the all-frequency comparison; the grid is a diagnostic, not its proof.

**Prior work.** Directional susceptibility via an imaginary-gauge transformation appears in [McDonald & Clerk (2020)](https://arxiv.org/abs/2004.00585); it is not a discovery here. Finite-chain inverse spectral and center Green-function methods are classical; see [Teschl, *Jacobi Operators*](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/preface.html) and [his inverse-spectral paper](https://www.mat.univie.ac.at/~gerald/ftp/articles/TraceJac.html). The comparator and exact toy witnesses above are working benchmarks, not an assertion of literature priority.

**Robustness follow-up.** In the cap-only fixture, a [reciprocal construction with relaxed transfer equality](TRANSFER_TOLERANCE.md) reverses the 4.32% directional advantage with at most 33.863 ppm complex transfer error across all frequencies. This makes the strict equality condition indispensable to interpreting the positive example.
