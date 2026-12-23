# Two unknown positive dephasing modes: a horizon-dependent minimax law with two accuracy regimes

**Wenrui Ma — AI-assisted working note, 23 December 2026.** Analytic result with three independent AI proof/literature audits and an arithmetic diagnostic; no experiment or external peer review. This narrows Open Quantum Problems [O9](https://openquantumproblems.com/p/O9) to an explicitly constrained physical experiment. It supersedes neither the original one-mode model nor the earlier two-mode slice: it fills the previously missing upper bounds for the broader two-mode class, including extrapolation to the target wait when not directly accessible.

## Statement

A qubit has a trusted dephasing axis Z. On every independently reset shot an unobserved classical flag selects a positive decay rate from at most two values λ_i≥h. It persists during that wait. There are no mid-wait controls, extra axes or ancillas in the experiment. Preparation and readout share an unknown fixed Bloch axis n, with b=n_z². Readout has known visibility 0<η≤1/2; its signed ±1 result has mean η F(t), where

    F(t)=b+Σ_i c_i exp(−λ_i t), c_i≥0, b+Σ c_i=1,
    A=1−b≥α,  T(t)=(F(t)−b)/A.

The c_i/A are physical flag probabilities. Each reduced channel at a fixed wait is CPTP; its unhalved diamond distance from another such channel is |T(t)−T'(t)| (identity versus Z conjugation are perfectly distinguishable on |+⟩). The target is T(1), not the raw same-axis probability F(1). The rates and weights are unknown; the positive floor h and contrast bound α are known.

For fixed 0<α≤1/2, 0<h≤1/8, 0<H≤∞, 0<ε≤1/1536, 0<δ≤1/4, permit arbitrary adaptive finite waits t∈[0,H] and stopping, and require error ≤ε with probability ≥1−δ in every allowed world. One shot costs d+v t where d,v≥0 are not both zero. Set U=min(H,1/h) and R=max(h,ε). The minimum worst-case expected *serial* resource cost is, up to constants depending on α only,

    Θ_α [ (d+vU) log(1/δ) / (η² ε² (hU)⁴) · max(1, (R² U⁴)⁻¹) ].     (1)

For a fixed positive H, the high-precision regime ε≤h scales as h⁻⁶ ε⁻²; the coarser regime ε≥h scales as h⁻⁴ ε⁻⁴, up to constants depending on H. Do not state h⁻⁶ at fixed nonzero accuracy as h→0. When ε is proportional to h and H is fixed, cost scales as h⁻⁸. The extra short-horizon term disappears at U on the order of R⁻¹/²; the remaining rate saturates in information at U=1/h, agreeing with the long-window result in [TWO_MODE_SLOW.md](TWO_MODE_SLOW.md). When H<1, the target wait is not accessible. The upper bound below is a finite experimental resource theorem, not an efficient numerical fitting algorithm.

## Upper bound: normalize only after controlling the target

Set τ=U/4, q=1−exp(−hτ). Consider two feasible curves F_A,F_B whose values at jτ (j=1,2,3,4) differ by at most L. If U≥1 also require their values at t=1 to differ by at most L, since H≥1. Their t=0 values are exactly 1. If U<1, the difference at the target time is nevertheless at most C U⁻⁴ L: the measures in the node coordinate x=exp(−λτ) have a union of at most five distinct nodes, including the known stationary node 1. Interpolate f(x)=x^(1/τ) on this union by its degree≤4 Newton polynomial. Its kth divided difference is bounded by (1/τ)^k/k! since 1/τ>4, and each kth Newton product has coefficient ℓ1 norm ≤2^k. Hence the sum of absolute monomial coefficients is at most Σ_{k=0}^4 (2/τ)^k/k!≤C U⁻⁴. The moment difference of order 0 vanishes. The argument includes repeated or arbitrarily close nodes (keep distinct nodes for interpolation); x=0 is allowed in the compactified model. Consequently,

    M := |F_A(1)−F_B(1)| ≤ C max(1,U⁻⁴) L.

Write a_i=1−F_i(1), a=min(a_A,a_B). Each a_i≥α(1−exp(−h))≥αh/2. Each world's fastest mobile rate among nonzero coefficients is at least a_i: a_i≤1−exp(−λ_max)≤λ_max. Its node has gap from 1 at least 1−exp(−τ a_i) ≥ (1−e⁻¹) min(1,τ a_i).

Let P(X)=∏(X−x) be the product of the union of the mobile nodes of both curves, padded with repeated roots to degree four. Retain one factor for each world's fastest node even if they coincide (a shared node reduces the size of the union to ≤3, so this padding is possible). All factors have gaps from 1 at least q, and two have gaps at least c min(1,U a) with an absolute c>0. The coefficient ℓ1 norm is ≤16. Applying P to the signed differences of the five moments F(jτ) kills the mobile modes, leaving (b_A−b_B)P(1). Thus

    |b_A−b_B| ≤ C L/[q² min(1,U a)²].

This is deliberately a target-dependent bound rather than a worst-case estimate of b in isolation. Use the smaller a (say a_A=a) to expand the target difference:

    |T_A(1)−T_B(1)| = |a_A/A_A−a_B/A_B|
        ≤ M/α + C L a/(α² q² min(1,U a)²).               (2)

If a<αε/4 and M≤αε/4, both a_i<αε/2, so both targets are within ε/2 of 1. Otherwise a≥α max(h/2,ε/4)≥αR/4. Since a≤1,

    a/min(1,U a)² ≤ max(1, 4/(α U² R)).

We also have q≥hU/8 (hU≤1), and q≤hU/4. When U<1, q⁻² max(1,(R U²)⁻¹)≥U⁻⁴, since h,R≤1. When U≥1, the same factor is at least one. Thus both the extrapolation bound and (2) are controlled, with constants depending only on α, if we choose

    L = c_α ε q² min(1,R U²)

for a sufficiently small positive constant c_α. This choice ensures M≤αε/4 in the trivial near-unit case and error≤ε in the other case.

Measure the four stated positive waits, plus t=1 when U≥1, independently with n≥ceil(8 log(10/δ)/(η² L²)) repetitions each. The two-sided Hoeffding bound for ±1 results and a union bound make all normalized empirical means accurate to L/2 simultaneously with probability ≥1−δ. Fit a feasible curve to these means by minimizing their maximum absolute residual. On the success event the true curve has residual ≤L/2, hence any minimizer differs from the true curve at all sampled waits by ≤L. Compactify the rate coordinate by x=exp(−λτ)∈[0,exp(−hτ)] with zero weight or repeated poles permitted. At x=0 treat positive-wait terms as zero and enforce F(0)=1 separately; the fit and T(1) are continuous on the compact set. Finite rates also suffice to arbitrary approximation with a slightly tighter measurement tolerance. All sampled waits cost at most d+vU (if t=1 is added, U≥1). Total cost ≤5n(d+vU), of the order in (1); the constants' dependence on α is not optimized.

## Lower bound: two physical positive mixtures with almost equal measured curves

A general identity used twice: for five distinct ordered nonnegative nodes λ_0=0<λ_1<...<λ_4 define weights

    w_j=1/∏_{k≠j}(λ_j−λ_k),    S=−w_1−w_3=w_0+w_2+w_4.

The signs alternate +,−,+,−,+ since there are four factors. These barycentric weights annihilate polynomials of degrees 0 through 3, and their sum against a smooth function is its fourth divided difference. World A has positive masses w_0,w_2,w_4 divided by S (one stationary mass b_A and two mobile); world B has −w_1,−w_3 divided by S (b_B=0 and two mobile). Both are valid probability measures and correspond to the matched-axis readout of the physical flag model above. By the real-variable mean-value theorem for divided differences, for any t≥0,

    0 ≤ E(t)=F_A(t)−F_B(t) ≤ t⁴/(24 S).
    T_B(1)−T_A(1)=[b_A(1−F_B(1))−E(1)]/(1−b_A).          (3)

The second identity is exact. This normalization is what makes a suppressed observed curve difference translate to a larger channel error. For the following calculations the weights can equivalently be computed on dimensionless nodes and rescaled; their probabilities are unchanged.

### Regime I: ε ≤ h/192

Use nodes h(0,1,1+ρ,3,3+ρ), ρ=48ε/h≤1/4. Compute weights on the dimensionless nodes. Then

    S=(4−ρ)/[3ρ(4−ρ²)],     w_0=1/[3(1+ρ)(3+ρ)].

Direct bounds give .30/ρ ≤ S ≤ .35/ρ, and ρ/5 ≤ b_A=w_0/S ≤ ρ/2. In particular 1−b_A≥7/8. The divided-difference estimate on the dimensionless nodes gives E(t)≤ρ(ht)⁴/6. Since every mobile B rate is at least h, 1−F_B(1)≥1−exp(−h)≥h/2. For h≤1/2,

    b_A(1−F_B(1))−E(1) ≥ ρ(h/10−h⁴/6)>ρh/16.

By (3), the channel gap exceeds 3ε, although E(t)≤8 ε h³ t⁴. This bound is nonasymptotic and applies to every allowed wait.

### Regime II: ε > h/192

Use r=768ε≤1/2, r>4h, and ζ=h²/r. The five physical nodes are (0,h,2h,r,r+ζ). Write u=h/r<1/4. Here the negative weights satisfy

    h²r²|w_1|=1/[(1−u)(1−u+u²)],
    h²r²|w_3|=1/[(1−u)(1−2u)].

Their sum obeys 2≤h²r² S≤40/9. Also 8/17≤h²r² w_0≤1/2. Thus .1<b_A≤1/4, and the B mass at r is at least 9/40. Since r≤1/2, 1−F_B(1)≥(9/40)(1−exp(−r))≥r/10, and E(t)≤h²r² t⁴/24 (a deliberately loose bound). From (3) and h≤r/4,

    b_A(1−F_B(1))−E(1) ≥ r/100−h²r²/24 > r/120 .

Therefore T_B−T_A>2ε (in fact >6ε), while E(t)≤(768²/24) h² ε² t⁴. This construction overlaps the first regime up to numerical constants. The larger r rate, together with a very closely spaced alternative r+ζ, keeps a positive fast mass after normalization; a naive choice of two far-separated fast nodes need not.

### Adaptive resource accounting and the long-horizon term

Use known η≤1/2 in both worlds. Their actual Bernoulli mean difference is η E(t), and both means are bounded in magnitude by η. The binary KL per shot is at most η² E(t)²/(1−η²) by the chi-squared divergence bound; the preparation sign may change arbitrarily without changing this inequality. For regime I the per-shot upper bound is Cη² ε² h⁶ t⁸; for regime II it is Cη² ε⁴ h⁴ t⁸. In each case t⁸/(d+vt) increases for positive t, so the supremum of the KL bound per unit cost is bounded by its value at H. Zero-wait observations have no KL, including if d=0. For adaptive randomized decisions and stops the action kernel conditioned on the same history is identical in the two worlds; the expected transcript KL is therefore bounded by worst-case expected cost times the per-cost bound. Unbounded stops can be truncated and the inequality passed to the limit, with the estimator required to actually return. A successful estimator would distinguish the worlds with both errors ≤δ because the target gap is >2ε. Binary data processing gives KL≥(1−2δ)log((1−δ)/δ), yielding a cost lower bound of order (d+vH) log(1/δ)/(η² ε² h⁴ R² H⁸) for finite H. In regime II if ε<h, the ratio h/ε≤192, so the same R=max(h,ε) expression is equivalent within universal constants. Both pairs have transverse fraction ≥3/4, so they belong to the stated class for α≤1/2.

We need a second lower bound to cover longer windows. The original [TWO_MODE_SLOPE.md](TWO_MODE_SLOPE.md) established, by a one-dimensional physical subfamily with known fast rate and amplitude and an unknown positive slow rate, a cost lower bound of order (d+vU) log(1/δ)/(η² ε² (hU)⁴). Its conditions include α≤5/8, h≤log(4/3)/2, ε≤1/80 (all satisfied here). For completeness, use fast rate log 2, amplitude 1/2, slow amplitude s∈[1/8,1/4], rate λ_s=h/(4s), and b=1/2−s. The target derivative in s is at least 2/9, so s=1/8 versus s=1/8+10ε has gap >2ε. The derivative of the observed slow deficit s(1−exp(−λ_s t)) is 1−(1+λ_s t)exp(−λ_s t)≤2 min(1,ht)². Binary KL is therefore at most C η² ε² min(1,ht)⁴. Per-cost information is maximized up to constants at U: for t≤U use monotonicity of t⁴/(d+vt), and for t>U=1/h use the saturated numerator and nondecreasing cost. The adaptive testing argument above applies, including H=∞ and d=0.

For H≤1/h the maximum of these two independent lower bounds is exactly the order in (1), since H=U. For H>1/h, R≥h and U=1/h imply R²U⁴≥1, so the extra term in (1) is absent and the second subfamily alone suffices. This completes the matched experimental-resource bound for all positive horizons.

## Validation, prior art and limits

The companion [check_two_mode_short_minimax.js](check_two_mode_short_minimax.js) uses exact integer barycentric weights on rational grids and checks polynomial annihilation before evaluating the positive weights, normalized target gap, and stable raw difference. Thirty rational-node cases (150 exact moment identity checks) passed. A coarse-regime example with h≈0.0002604167 and ε≈0.00065104 has b≈0.249675, channel gap≈0.0655248 and *normalized* raw mean gap at t=2 of only ≈3.85684×10⁻⁹ (multiply by η for the actual binary mean). These checks are arithmetic diagnostics, not substitute proofs or measurements.

- [Wu and Yang, *Optimal estimation of Gaussian mixtures via denoised method of moments*](https://arxiv.org/pdf/1807.07237#page=35), Proposition 10 and its first proof, equations (45)–(49), already provide a deterministic finite-support moment stability argument; placing the known stationary endpoint at 1 yields an endpoint weight inequality via the adjacent gap. That result applies to the normalized moment problem independently of their Gaussian sampling model. Thus moment interpolation, and the earlier long-delay endpoint bound with its concentration step, are not new general mechanisms.
- [Helsen, Battistel, Terhal (2019), spectral quantum tomography](https://doi.org/10.1038/s41534-019-0189-0) place preparation/measurement errors in spectral amplitudes. [Batenkov, Goldman, Yomdin](https://arxiv.org/abs/1904.09186) study stability for near-colliding source parameters; classical moment matching and clustered spectral ill-conditioning must be credited.
- [Chen and Yu](https://arxiv.org/abs/2607.28610) use other preparation/measurement resources and coefficient error for Lindbladian learning. Our hidden flag mixture is not generally a single qubit semigroup, and the present theorem is not directly about those generator coefficients.
- The proposed contribution is the *target-aware*, two-parameter finite-resource rate for this particular Bernoulli same-axis observation model, including two explicit classes of physical positive-mixture alternatives and adaptive cost accounting. No priority or claim of a general solution of O9 is established by this search. The independent audit also identified current-status cure-mixture statistics ([Lam and Xue, 2005](https://doi.org/10.1093/biomet/92.3.573)), a similar Bernoulli observation model with a non-decaying population under different sampling/regularity assumptions, and [Kim et al.](https://arxiv.org/abs/1811.03177) for learning mixtures from iid full survival times; those experiments and estimation targets differ.
- If a shared fast rate and its unnormalized amplitude are known, subtracting that mode from both observation curves leaves ≤2 mobile nodes in their union. A degree-two annihilator yields a short-window O(h⁻⁴ ε⁻²) upper on the broader one-unknown-slow-mode class for fixed H, α, η, using t=1 as well; if the slow rate is also known the power reduces to h⁻². The earlier slice lower bounds extend to these respective classes. These are direct consequences of established moment stability.
- Independent axis calibration, richer controls, flagged memory, time-varying nuisance, parallel wall-clock accounting and computationally efficient algorithms are outside (1). The horizon-dependent theorem cannot imply a universal metrology or quantum speed limit. A numerical fit may be poorly conditioned, so computational complexity and laboratory verification remain separate tasks.
