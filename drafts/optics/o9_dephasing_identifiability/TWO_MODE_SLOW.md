# A slow dephasing population can hide a finite one-wait channel error

**Wenrui Ma · AI-assisted working note, 23 December 2026.** This is an analytic result and a reproducible arithmetic check, not a hardware result. It concerns single-axis qubit noise metrology. The target wait is the unit of time. All diamond norms below are unhalved.

## Summary

A long-lived subpopulation can look like a stationary state-preparation/readout contribution. The example below has two known positive and well-separated decay rates, positive mixture weights, nonvanishing contrast, and only one unknown scalar. As the slower rate tends to zero, the same-axis observations converge on every bounded interval. Nevertheless, the one-wait physical channels in two admissible worlds stay separated by nearly 1/15 in diamond norm. This is not about recovering the names or rates of hidden modes: the rates can be supplied to the experimenter in advance. For the explicit subfamily the sampling and wall-time price can be bounded above and below, including for adaptive waits.

## Physical model and target

There is a fixed, trusted laboratory dephasing axis Z. On each independently reset shot a hidden classical flag chooses a fast or a slow Z-dephasing semigroup, independently of the chosen duration or preparation sign. The flag persists throughout that shot. The experimenter cannot query the flag. At time t the resulting phase-damping channel preserves Z and multiplies transverse Bloch components by

    T_s(t) = [c exp(-κt) + s exp(-ht)]/(c+s).

Use κ=log 2, 0<h≤log(4/3), c=1/2, and s∈[1/8,1/4]. Both rates and c are known. The physical populations are c/(c+s) and s/(c+s), so the slow population ranges from 1/5 to 1/3. Distinct rates stay separated by at least log(3/2). Each shot is CPTP: the dephasing map is a mixture of the identity map and conjugation by Z, with respective probabilities (1+T)/2 and (1−T)/2. The mixture is generally not a semigroup on the qubit; it is a classical mixture held fixed during each shot. This is not a protocol for arbitrary control sequences, flagged readout, entanglement-assisted probing, or a trusted second axis.

Prepare a pure Bloch vector ±n and measure the binary observable η n·σ (two outcomes ±1), with known 0<η≤1/2, no additive readout bias, and matched but not independently calibrated n. Choose n_z²=b=1−c−s, and the transverse component along X. Thus b∈[1/4,3/8]. Alternative worlds differ in the true subpopulation weights and the unknown fixed tilt; there is no shot-to-shot fluctuation of the tilt in either world. These allowed worlds form a one-dimensional slice of a broader nuisance-parameter family; no law relating tilt to sample populations is assumed for a general device. The signed measurement mean (multiply outcome by the known preparation sign) is

    μ_s(t) = η [b+(1−b)T_s(t)]
           = η [1−c(1−exp(−κt))−s(1−exp(−ht))].

Both worlds give exactly η at t=0. Signed preparation does not create a transverse reference. Nonvanishing measured mode amplitudes are ηc and ηs; at η=1/2 they are ≥1/16. The normalized observed fast amplitude c is known in the lower bound, an extra advantage for the experimenter. A trusted angle b is a different assumption.

The target is the actual channel at **one** unit of wait, not the same-axis raw mean at one unit. Two phase-damping channels have diamond distance |T−T′|: their difference is (T−T′)(Id−Ad_Z)/2; Id and Ad_Z are perfectly distinguished by the X-positive input and the triangle inequality gives the matching upper bound.

## Explicit example: even known rates do not suffice uniformly

At s=1/8 and 1/4 the signed means differ in magnitude by (η/8)(1−exp(−ht)). Their physical one-wait channel difference is

    (2/15)[exp(−h)−1/2] → 1/15.

For example with η=1/2 and h=0.001 the raw mean gap at t=1 is 0.00006247, while the physical diamond gap is 0.06653. Detecting raw changes and certifying underlying transverse transfer are different tasks. The two exponentials do **not** collide with each other. It is the slow exponential that approaches the nuisance stationary mode, and it does so only in the limit: all finite examples have h>0. At each fixed h the scalar s is identifiable even from the noiseless mean at any one strictly positive wait; uniform finite-cost identifiability over h is what fails. Nonvanishing SPAM contrast and a minimum separation between mobile rates alone do not repair that failure.

## Matching resource law in this favorable subfamily

Let ε be the required unhalved diamond accuracy and δ the maximum failure probability. A shot of wait t∈[0,H] costs d+v t where d≥0 is overhead and v≥0 is a waiting price, not both zero. H may be infinite. Define U=min(H,1/h), with H>0. For 0<ε≤1/80, 0<δ≤1/4, the minimum worst-case expected total cost for the above subfamily is, up to universal constants,

    [log(1/δ)/(η² ε²)] · (d+v U)/(1−exp(−hU))².                  (1)

Known quantities in (1) include c, η, κ and h. The lower bound carries over to any larger family allowing those worlds. The matching upper bound is for this subfamily, not a claim of full minimax optimality for arbitrary unknown mixtures.

**Lower bound.** The derivative of T_s(1) in s is c(exp(−h)−1/2)/(c+s)² and lies between 2/9 and 16/25. Take s_0=1/8 and s_1=1/8+10ε. Both are allowed and their target separation exceeds 2ε. Given the past and the chosen wait, the binary KL is no more than the chi-squared divergence, (μ_1−μ_0)²/(1−μ_1²) in the direction 0→1. Whichever preparation sign is chosen, this is at most

    η²(10ε)²(1−exp(−ht))²/(1−η²).

The conditional action kernel, including randomization and any stopping rule, is identical in the two worlds when conditioned on the same history. By the chain rule the transcript KL is bounded by expected total cost under world 0 times η²(10ε)²/(1−η²) times the largest information proxy per unit cost,

    M = sup_{0<t≤H} (1−exp(−ht))²/(d+vt).

Zero-duration shots contribute zero KL, including when d=0. For unbounded stopping times apply the bound to truncated experiments, absorbing stopped paths, and pass to the limit by monotonicity of relative entropy of increasing observations; in particular arbitrary numbers of short shots do not escape the per-cost bound. Output must actually be returned. The estimator would give a binary test correct with probability ≥1−δ in both worlds. Data processing forces KL≥kl(1−δ,δ)=(1−2δ)log((1−δ)/δ), a constant fraction of log(1/δ) in this range. Nothing in this reasoning assumes a predetermined sequence of waits.

For t≤U use 1−exp(−ht)≤ht, t²/(d+vt) increasing, and 1−exp(−hU)≥(1−1/e)hU. For t>U we must have U=1/h, giving proxy ≤1/(d+vU). Hence M lies between the proxy at U and that value divided by (1−1/e)². This proves the lower bound even for H=∞ with no dead time, provided v>0.

**Upper bound.** Repeat independent shots at U; from their signed sample mean m estimate s as [1−c(1−exp(−κU))−m/η]/(1−exp(−hU)). Project to [1/8,1/4] and substitute into T_s(1). Hoeffding's inequality and the derivative upper bound give (1), rounding up to a whole shot. This argument is a constructive confidence guarantee, not a Cramér–Rao bound for unbiased estimators. At fixed H=O(1), the singular cost grows as h⁻². With unbounded waits and v>0 it grows as h⁻¹ even for d=0. In contrast, if v=0 and arbitrary long waits are free, the number of shots need not grow with 1/h. For each h the time U used by the upper bound is known to the experimenter.

**One target, three resource notions.** Uniformly over all h>0 even an experimenter told h cannot certify ε≤1/80 with any finite uniformly bounded time cost v>0 (or any finite number of shots at bounded H). This does not prohibit a finite wait schedule for each fixed h or many parallel independent copies if the accounting is *elapsed parallel* time rather than summed interrogation time. With an unknown number of physical modes, (1) should not be read as a per-mode sample law.

## Control that actually changes the answer

Suppose b is supplied independently and a transverse fraction 1−b≥α>0 is guaranteed. Measure signed means at t=0 (visibility η) and t=1. For any mixture, not just the slice above,

    1−T(1) = [1−μ(1)/μ(0)]/(1−b).

If η is known, only t=1 is needed; otherwise take both samples, with η≥η0>0. Concentration and clipping bound the shot count by O(log(1/δ)/(η0² α² ε²)), independent of the slowest decay rate. For example, if both raw means are within r≤η0/2, the normalized mean error is at most 4r/η0 since |μ(1)|≤η. If b is known only to additive error τ, impose 1−b_hat≥α; the additional absolute error is at most τ/α since 0≤1−T≤1. An ordinary matched zero-wait visibility measurement by itself was already available and does **not** reveal b. A suitably trusted independent Z-state preparation, measured with the same calibrated readout, gives η n_z and hence b by squaring after normalization; a calibrated transverse setting would alternatively access T directly. These additions change the available physical controls. If a positive lower bound on all decay rates is available, a sufficiently long in-axis observation can estimate b instead, at a waiting cost: at t≥log(1/τ)/h_min the residual normalized signal above b is ≤τ.

## Relation to previous work and scope

[Helsen, Battistel & Terhal, *Spectral quantum tomography* (2019)](https://www.nature.com/articles/s41534-019-0189-0) extract spectral information from repeated noisy gates with robustness to SPAM. Mode detection is not the present target: here even the full unordered pair of rates is given, and an underlying transverse channel still remains hard to certify. Our reset-with-static-hidden-flag model is not in general repeated application of the same reduced qubit channel. [Batenkov & Yomdin, *On the accuracy of solving confluent Prony systems* (2013)](https://epubs.siam.org/doi/10.1137/110836584) analyze local stability/accuracy for Prony-type inverse problems. Near-coalescing basis functions are a classical conditioning issue. Here the approaching nodes are exp(−h) and the nuisance node 1, not the pair of mobile poles; the operational target and resource ledger are explicit. The contribution claimed is the physical embedding and elementary finite-confidence bounds for this precise limited-control problem, not a new general theory of exponential fitting. No exhaustive priority search, official assignment, hardware experiment, or peer review is asserted.

The companion TWO_MODE_SLOW.js reconstructs means using a separate Bloch-vector calculation, checks Pauli-channel coefficients and the endpoint diamond gap, verifies the inverse, and independently scans Bernoulli KL and the cost proxy for multiple rates and budgets. Illustrative tabulated costs exclude common precision, confidence and readout factors; they are not laboratory measurements.

## Full unknown two-mode class: the inverse-slow-rate time price is achievable

There is also a uniform upper bound when a **lower bound h on every mobile rate is known** and waits of length 4/h are affordable. No fast amplitude, mobile rates, or separation of the two mobile rates need be supplied. This turns the preceding subfamily lower bound into a matching slow-rate and precision law on the full, at-most-two-mobile-mode ensemble at long accessible horizons (for fixed transverse contrast α>0 and comparable visibility). Naively waiting until the slow tail is below ε incurs time h⁻¹ log(1/ε) per late shot. Multiple carefully spaced waits avoid that extra logarithm with potentially large constants.

**Offset stability lemma.** Write the normalized signed mean as m(t)=b+Σ a_i exp(−λ_i t), where a_i≥0, Σa_i=1−b, there are at most two mobile components, and λ_i≥h. At t=j/h, j=0,1,2,3,4, the five means are moments of bδ₁+Σ a_iδ_{x_i} with x_i=exp(−λ_i/h)∈[0,q], q=exp(−1). Include x=0 by closure; the zeroth moment is 1 by definition. For any two models let x_1,…,x_D be the union of their distinct mobile nodes (D≤4). Set

    P(z) = ∏ (z−x_i)/(1−x_i),       K = [(1+q)/(1−q)]⁴ < 22.

P(1)=1 and P vanishes at every mobile node. Integrating it against the difference of the two measures gives b−b′ exactly. The coefficient 1-norm of P is at most ∏(1+x_i)/(1−x_i)≤K. Thus |b−b′|≤K max_{0≤j≤4}|m(j/h)−m′(j/h)|. This statement does not recover the individual nodes: near-coincident mobile decays may be unstable while their stationary offset remains stable.

**Finite-sample construction.** At the five waits and one additional wait t=1 estimate normalized signed means to uniform error r. If η is unknown but ≥η0, the t=0 measurement calibrates it; the same bounded-mean ratio argument above gives per-setting shot count O(log(1/δ)/(η0²r²)). Fit the closest bounded two-mobile-mode moment vector in maximum norm to the five values, allowing b∈[0,1−α]. A minimizer exists in the compact closure; an arbitrarily fine deterministic grid also suffices and does not require fitting unique pole locations. Since the true model was feasible, the fitted moment vector is at most 2r from the true one. Hence |b_hat−b|≤2Kr. Use [m_hat(1)−b_hat]/(1−b_hat), clipped to [0,1], as the channel estimate. Its error is at most (1+2K)r/α. Take r=α ε/(1+2K). For 0<h≤log(4/3) and H≥4/h its guaranteed serial cost is therefore

    O((d+v/h) log(1/δ)/(η0² α² ε²)).

For fixed 0<α≤5/8 and 0<η0≤1/2 this matches the subfamily lower bound in h, ε, δ, d and v (indeed with the same η0⁻² for the indicated contrast when choosing η=η0). The claim is an information/sample-cost result, not an efficient optimal numerical estimator or uniformly small practical constants. It applies even to equal or non-identifiable mobile rates. For at most m mobile modes, 2m+1 moments analogously suffice with constant [(1+q)/(1−q)]^(2m); no comparable guarantee is asserted if the order is unbounded or the axis varies between waits. The companion code verifies polynomial annihilation on distinct, duplicate, and nearly colliding mobile poles and checks the offset error bound on deterministic random model pairs.
