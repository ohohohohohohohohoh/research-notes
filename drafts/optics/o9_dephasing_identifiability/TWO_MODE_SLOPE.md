# Short horizons: an unknown slow rate hides an extra order of signal

**Wenrui Ma · AI-assisted working note, 23 December 2026.** Companion to [TWO_MODE_SLOW.md](TWO_MODE_SLOW.md). Use the same matched but independently uncalibrated preparation/measurement axis, independently reset hidden dephasing populations, and unhalved diamond distance at one unit of wait. Now the slow rate is only bounded below, rather than supplied in advance.

## A pair that agrees in both value and slope

Let κ=log 2, c=1/2, s∈[1/8,1/4], b=1−c−s and 0<h≤log(4/3)/2. Take the mobile rates to be κ and λ_s=h/(4s)∈[h,2h]. The experimenter knows h. Both rates are positive; their separation remains ≥log(3/2). The true populations are c/(c+s) and s/(c+s). In each world the physical preparation and readout tilt obeys n_z²=b and is fixed across shots. In this subfamily the unnormalized slow amplitude s and the slow rate obey sλ_s=h/4. A general device is not required to obey this relation.

    μ_s(t)=η[1−c(1−exp(−κt))−s(1−exp(−λ_s t))],
    T_s(1)=[c/2+s exp(−λ_s)]/(c+s).

At s=1/8 versus 1/4, the exact magnitude of the signed-mean gap is (η/8)(1−exp(−ht))². The worlds agree in value and slope at zero. The physical one-wait channel gap is exp(−h)/3−exp(−2h)/5−1/15, tending to 1/15. This discrepancy concerns the predicted transverse channel, not identification of hidden labels.

## Matching cost on the indicated subfamily

As in the parent note, an individual shot of duration t∈[0,H] costs d+vt; d,v≥0 are not both zero, H>0 may be infinite. Put U=min(H,1/h), 0<η≤1/2, 0<ε≤1/80, and 0<δ≤1/4. Minimum worst-case expected cost to estimate the one-wait channel within ε with probability at least 1−δ is, up to universal constants,

    [log(1/δ)/(η²ε²)] · (d+vU)/min(1,hU)⁴.

At fixed positive H this is Θ(h⁻⁴) here versus Θ(h⁻²) in the known-slow-rate subfamily. For unknown general two-mode mixtures this gives a lower bound at short horizons, **not** a claim of a matching upper bound there. At H≥4/h the parent note's matching inverse-slow-rate time law for the wider class still applies. Assume independent binary outcomes and serial summed cost, not elapsed parallel time.

**Proof.** The derivative in s of s(1−exp(−ht/(4s))) is g(ht/(4s)), where g(x)=1−(1+x)exp(−x)=∫₀ˣ y exp(−y)dy. Since ht≤ht/(4s)≤2ht, this derivative lies between min(1,ht)²/(2e) and 2min(1,ht)². This includes zero information at zero wait. The derivative of the channel's transverse transfer is

    ∂_s T_s(1) = c[exp(−λ_s)−1/2]/(c+s)² + λ_s exp(−λ_s)/(c+s),

which lies between 2/9 and 6/5 throughout the specified range. For s=1/8 and 1/8+10ε the target separation is >2ε. Conditional Bernoulli KL per shot is at most a universal constant times η²ε²min(1,ht)⁴ by the chi-squared bound for nonsaturated readout. For t≤U, t⁴/(d+vt) increases; for t>U the proxy numerator is 1. Hence maximum proxy per unit cost is attained at U. The adaptive chain rule and binary testing inequality in the parent note give the lower bound for random stopped experiments, including d=0.

For the upper bound, repeat independent shots at U. The signed-mean map of s is strictly monotone, with derivative magnitude at least ηmin(1,hU)²/(2e). Project the mean estimate to its feasible interval and invert by bisection. Hoeffding concentration, this inverse slope, and the upper 6/5 derivative bound for T give the stated cost. The estimator does not require s or its slow rate as input; it does use the known relation defining this slice. Hardware and computational cost to perform the inversion are not being measured.

**Interpretation.** Allowing the slow rate to move as well as its amplitude allows cancellation of the initial slope. The raw distinction starts in curvature. This is classical moment matching in a physical positive-mixture family, not a new general principle of exponential fitting. See the parent note for prior literature, calibration controls, and limits of the observation model. Companion TWO_MODE_SLOPE.js checks the algebra and inversion.
