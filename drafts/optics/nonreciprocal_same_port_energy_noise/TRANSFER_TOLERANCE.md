# How much calibration error removes the five-site directional advantage?

Wenrui Ma · AI-assisted working note, 23 December 2026. Model calculation, not hardware data or a priority claim.

In the [five-site reciprocal comparison](RECIPROCAL_CONTROL.md) the directional system beats the best reciprocal one by 4.3235% when the latter must match the complex center transfer **exactly**, with only the upper coupling cap imposed. This follow-up checks whether that result is robust to waveform error. It can disappear with at most **34 parts per million** of relative transfer error. This is an explicit sufficient allowance, not a necessary tolerance or a global optimum.

## Two reciprocal constructions

Use exactly the cap-only fixture: a=b=1/4, r=11/10, independent unit node-noise spectrum plus an extra 63 at the right endpoint, maximum link b r, no lower bound. The test is DC SNR per unit stored signal energy, not equal input power. For reciprocal designs, denote the four **squared** links, divided by b², left-to-right by X,Y,V,W; the physical link amplitudes are b times their square roots. Set

    Y = 121/100,   V = 79/100,   ℓ = (V/Y)d,
    X = 1+ℓ,       W = 1−d.

The case d=0 is the best exact-transfer reciprocal control. All four amplitudes are positive and under the same upper cap for d=1/10 and 1/5. The matrix is an ordinary symmetric contraction: every absolute row sum is at most a+2br=0.80. With Y+V=2 and YX+VW=2, the normalized second and fourth center impulse moments of (A−aI)/b remain *exact*, not just close.

| d | Maximum relative complex transfer error, all frequencies | DC SNR, reciprocal / directional |
|---|---|---:|
| 0, full transfer equality | 0 | 0.958557 (directional wins) |
| 1/10 | 79/2332964 = **33.862503 ppm** | **1.003916** |
| 1/5 | 79/585524 = **134.921882 ppm** | **1.050850** |

Use the reciprocal ratio in the last column: for d=1/5 the reciprocal SNR is **higher**, by 5.0850%, even though its largest relative transfer deviation is just 0.013493%. The frequency bound controls complex-field response, not only amplitude.

## Why the worst distortion occurs at DC

Let z run over the unit circle, s=(z−a)/b=4z−1, u=s²−1. Eliminating the two arms by the Schur complement gives

    H₀ = 1 / [b s (1−2/u)],
    H_d = 1 / [b s (1−2/u−T)],
    T = 2 ℓ d / [u(u−ℓ)(u+d)].

The products Yℓ=Vd cancel the terms linear in perturbation. The **transfer error is quadratic** in d, whereas the endpoint-noise coefficient changes at first order. Since |s|≥3, the three factors in |T|'s denominator are at least 8, 8−ℓ and 8+d, respectively (use |s²−(1−d)|≥9−(1−d)). Moreover |1−2/u|≥3/4. For these two small d, putting T₀=2ℓd/[8(8−ℓ)(8+d)] gives

    |H_d/H₀−1| ≤ T₀ / (3/4−T₀).

Every inequality becomes equality at z=1. Thus the displayed bound is an **exact maximum over all frequencies** of this constructed device, not the largest value on a numeric grid.

## Checking SNR without assuming identical center transfer

At DC define f=3−3Y/(9−X)−3V/(9−W); H=4/f. The squared norm of the driven column, divided by |H|², is

    D = 1 + Y(9+X)/(9−X)² + V(9+W)/(9−W)².

The endpoint squared transfer divided by |H|² is Z=VW/(9−W)². By reciprocity and independent noise, the same-energy DC SNR per unit energy of this design is 1/[|H|² D(D+63Z)]. This expression retains the changed transfer H. The directional SNR is unchanged from the exact-comparison note. Direct matrix inversion and exact rational arithmetic agree on both comparisons.

**Interpretation.** The strict five-site separation is mathematically valid and may matter for an exactly prescribed impulse response. It does **not** suffice to argue that directionality is useful for a device with ordinary transfer tolerance. One should measure the actual tolerance and component errors before interpreting any percent-level SNR advantage. The 34 ppm witness pertains only to the cap-only fixture; it does not give a universal threshold, account for uncertainty in physical couplings, or optimize approximate designs.

Run `node check_transfer_tolerance.js` (no external packages). It computes the exact rational comparisons and independently checks the transfer and SNR by direct matrix solves, including DC and 512 nonzero frequency samples. For the underlying gauge and inverse spectral references see the linked comparison note.
