# Two waits can hide a different dephasing channel: a tilted-axis counterexample and bounded-time remedy

**Wenrui Ma, research notes · December 2026 · AI-assisted mathematical working note.** This is a restricted single-qubit measurement model, not a solution of the [general open dynamics-learning problem O9](https://openquantumproblems.com/p/O9). No experimental data, peer review or priority claim. Analytical results and a deterministic numerical identity check are distinguished below.

## Question and resource

A pure dephasing channel at a known target time t>0 multiplies the transverse Bloch vector by q=exp(−γt), γ≥0, leaving its longitudinal component unchanged. At duration ut it multiplies the transverse vector by q^u. We also allow the fully dephased limiting case q=0 (q^0=1). All measurements below have outcomes Y∈{−1,+1}. A shot prepares a fresh qubit, waits, and reads it out. We count shots, with a maximum allowed waiting duration, not total laboratory wall time. The error criterion is unhalved diamond norm at t: it equals |q−q′| because Φ_q=(1+q)Id/2+(1−q)Ad_Z/2 and Id, Ad_Z can be distinguished perfectly on |+⟩. This does not give a uniform estimate of γ when q is near zero.

## Benchmark: three settings at two waits are necessary and sufficient under equatorial affine readout

At shot i let the history-conditional mean at setting (s,u)∈{−1,+1}×{0,1} be bᵢ+s aᵢ q^u. Assume the same predictable bᵢ,aᵢ for all current settings, 0<α≤aᵢ and |bᵢ|+aᵢ≤1. The nuisance parameters may depend arbitrarily on past assignments and outcomes. A weaker pathwise positive lower bound on mean aᵢ suffices for the upper bound. Crucially, the part that flips with s must decay to zero, not to an unknown constant.

For a predetermined menu of settings, choose A=(+,0), B=(−,0), C=(+,1) independently and uniformly at each shot. For j=A,B,C, estimate the average of the counterfactual means along the realized histories by M_j=3Σ 1{kᵢ=j}Yᵢ/N. The three targets are μ_A=mean(b+a), μ_B=mean(b−a), μ_C=mean(b+aq). Then

    q = (2 μ_C − μ_A − μ_B)/(μ_A − μ_B),     μ_A − μ_B ≥ 2α.

The differences between each weighted summand and its conditional target are martingale differences with conditional range width at most 6. Conditional Hoeffding and a union bound give simultaneous errors at most h=√[18 log(6/δ)/N] with probability 1−δ. Substitution into the ratio, clipped to [0,1] and with an arbitrary fallback if the denominator is nonpositive, gives error ≤6h/(2α−2h) when 0≤h<α. Taking h≤αε/6 gives the stated accuracy for 0<ε≤1. No assertion of exact unbiasedness of the ratio is needed.

For 0<α<1, two *fixed distinct* settings from this menu universe do not identify q even with a stationary instrument. If both waits are zero they reveal nothing about q; if both are one they reveal only b and aq. In the mixed-wait case the means are b+s₀a and b+s₁aq. Pick interior values and a nearby q′≠q. The choice a′=a(s₀−s₁q)/(s₀−s₁q′), b′=b+s₀(a−a′) matches both means, hence both binary distributions, and preserves the strict physical bounds by continuity. This presumes an unknown offset and contrast and only the specified menu; it is not a lower bound on arbitrary lab controls. For a lower bound on the shot count, take a=α,b=0,q₀=1/2,q₁=1/2+3ε, ε≤1/12. For binary means m,m′, KL ≤ (m−m′)²/(1−m′²), by KL ≤ chi-square divergence. The divergence per observation is O(α²ε²), even for adaptive settings from the four. Separation by >2ε turns estimation into a binary test. For error ≤δ in either world its transcript KL must be at least (1−2δ)log((1−δ)/δ). Thus the minimax count is Θ(log(1/δ)/(α²ε²)) for δ≤1/4 and the indicated ε.

## Physical counterexample when the axes tilt

Prepare the ±n eigenstates and measure the two-outcome POVM with effects (I±v n·σ)/2, 0<v≤1, whose output means are ±h(u), where

    h(u) = v[z² + (1−z²)q^u],     z = n_z.

Consider apparatus A, v=1, z²=0, q=.6, and apparatus B, v=1, z²=.5, q=.2. The following are positive-preparation means; signs reverse for negative preparations.

| Wait | A | B |
|---|---:|---:|
| 0 | 1 | 1 |
| t | .6 | .6 |
| 2t | .36 | .52 |

Hence at waits 0 and t the entire observed distribution is identical under every sign assignment and every adaptive ordering. Both instruments are stationary and unaware of the assigned wait. Their channels differ by .4 in the target norm. The surviving Z component flips with the preparation, so sign reversal cannot cancel it. Random interleaving handles temporal confounding, not this identifiability failure.

## Three durations recover q, but the worst-case cost changes

**Experiment.** A fixed preparation/readout, or a sign-randomized preparation with the signed result, gives bounded binary data with conditional mean bᵢ+aᵢq^u for u∈[0,2]. All current durations share the same predictable bᵢ,aᵢ. The per-history average of aᵢ is at least α>0. Deliberately changing only the sign is also allowed in the symmetric physical lower-bound example and gains no advantage there. Extra known axes, coherent controls, ancillas, or longer interrogations are not in the experiment.

**Upper bound.** Choose u=0,1,2 uniformly and freshly; form M₀,M₁,M₂ as above. The corresponding μₖ are mean(b)+mean(a)q^k. Put D=μ₀−μ₁=mean(a)(1−q), so μ₁−μ₂=qD. When D̂=M₀−M₁<αε/2 return 1; otherwise return (M₁−M₂)/D̂, clipped to [0,1]. On the simultaneous error event with h≤αε²/8, the first case implies 1−q≤(αε/2+2h)/α≤ε. In the second case the error is at most 4h/D̂≤ε. It suffices that N≥1152 log(6/δ)/(α² ε⁴). Away from the degeneracy, 1−q≥κ>0, thresholding is unnecessary on the concentration event and O(log(1/δ)/(α²κ²ε²)) shots suffice. Weak dephasing is the difficult case here, in contrast to estimating log q near q=0.

**Lower bound for every waiting policy in [0,2t].** Set 0<α≤1/4, 0<ε<1/8, x=4ε. The two stationary choices of (b,a,q) are (0,2α,1−x) and (α,α,(1−x)²). They are physical instruments of the form above, both with v=2α and with z²=0 or 1/2, respectively. The target separation is x(1−x)>2ε. At every real u∈[0,2] their absolute mean difference is *exactly*

    α [1−(1−x)^u]² ≤ 4αx².

Both absolute means are ≤1/2. The binary divergence bound above yields one-shot KL≤(64/3)α²x⁴, uniformly over the wait and sign. By the conditional KL chain rule even adaptive waits cannot make the N-shot divergence exceed N times this bound. Testing as above shows that N=Ω(log(1/δ)/(α² ε⁴)) for 0<δ≤1/4. The upper and lower match in order for 0<α≤1/4, 0<ε<1/8. Intuitively a larger longitudinal offset and a faster decay can adjust to match both the initial level and the initial slope; only curvature, of second order in the small decay, distinguishes them. This is a worst-case statement, not the cost of every instrument.

## A separate failure: readout changes with the waiting condition

Even in the equatorial model, suppose the zero-wait contrast is a and long-wait contrast g satisfies |log(g/a)|≤η. For any γ₀≥η/t choose γ±=γ₀±η/t and g±=a exp(±η). The long-wait product is always a exp(−γ₀t). With a common offset (e.g. zero) all observations at 0,t have identical distributions; the worst expected absolute rate error is at least η/t by the triangle inequality. If all gains at both waits must lie in [α,1], these choices require α≤exp(−2η) and a∈[α exp(η),exp(−η)]. Do not apply this floor when the instrument is known to have unit contrast. Prediction in diamond norm and absolute rate estimation are distinct objectives.

## Prior work, limitations and next empirical check

[Chen and Yu](https://arxiv.org/abs/2607.28610) learn coefficients of general Lindbladians with product Pauli screening and stabilizer/Clifford estimation; [Sinha](https://arxiv.org/abs/2606.20706) studies gauge-independent SPAM-robust components with Bell sampling. Their experimental access and estimands differ from the fixed-axis setting here. [Harper et al.](https://arxiv.org/abs/1901.00535) already eliminate a nuisance parameter in exponential fits for randomized benchmarking; [Proctor et al.](https://doi.org/10.1038/s41467-020-19074-4) study time-resolved drift in processors; [Kimmel, Low and Yoder](https://doi.org/10.1103/PhysRevA.92.062315) establish robust phase estimation for gate calibration. [MR acquisition-design work](https://onlinelibrary.wiley.com/doi/10.1002/mrc.70140) treats relaxation signals with nuisance baselines. [Helsen, Battistel and Terhal, Spectral quantum tomography](https://doi.org/10.1038/s41534-019-0189-0) extract channel eigenvalues from exponential signals with SPAM-dependent amplitudes. Here b+a q^k is the two-mode special case, with one stationary eigenvalue and one decaying eigenvalue. Three-point exponential fitting is classical; the comparison here is limited to the fixed-horizon minimax drift model. No claim is made that this minimax exponent or the underlying mathematical singularity is new.

The calculation excludes coherent precession, multiple decays, drifting q, and arbitrarily long observation times. Three fitted measurements do not test the model. A useful next step is to hold out an additional duration such as 1.5t, interleave it with the others, and test its prediction on a real platform with independent axis calibration. A successful holdout is evidence of fit, not proof of the underlying mechanism.

**Verification and disclosure.** Formulas were derived and independently challenged with AI assistance. An elementary standard-library check reproduces the example above and checks the lower-bound identity on 1,809 grid points. This is a diagnostic, not a substitute for proof or real-device validation.

### Reproduction of the algebraic check (Python 3, standard library)

This checks the mean-difference identity over 1,809 points; it is not a proof of the uniform inequality.

```python
max_error = 0.0
n = 0
alpha = 0.2
for ix in range(1, 10):
    x = ix / 20
    for j in range(201):
        u = j / 100
        p = (1 - x) ** u
        lhs = alpha + alpha * p * p - 2 * alpha * p
        rhs = alpha * (1 - p) ** 2
        max_error = max(max_error, abs(lhs - rhs))
        n += 1
assert n == 1809 and max_error < 1e-14
print(n, max_error)
```

### Second independent literature audit (23 December 2026)

- [Dette et al., Maximin efficient design of experiment for exponential regression models (2006)](https://doi.org/10.1016/j.jspi.2005.06.006), Eq. (1.1) and Sections 3–4, treat the same offset-amplitude-exponential curve on bounded design intervals under independent constant-variance noise, using local and maximin information-efficiency criteria. This is a direct antecedent of the design problem.
- [Harper et al.](https://arxiv.org/abs/1901.00535), introduction and Section V, discuss three ordinary fitting lengths versus two after nuisance-offset removal; their estimator can use lengths of order inverse error rate. Offset cancellation and the count of required lengths are not new.
- [Gadat, Kahn, Marteau and Maugis-Rabusseau, Parameter recovery in two-component contamination mixtures](https://arxiv.org/abs/1604.00306), version 3, Theorems 3.1 and 4.2, Section 5.1 and Appendix C.3, give a fourth-root rate in a weakly identified contamination model and construct alternatives with matching first-order signal by changing both mixture weight and displacement. This is a mathematical antecedent of the near-degeneracy mechanism, not the same controlled binary observation experiment.
- [Batenkov, Goldman and Yomdin, Super-resolution of near-colliding point sources](https://arxiv.org/abs/1904.09186), Theorem 2.10, concerns clustered unknown nodes in noisy Fourier data; its experiment and its free pole locations differ from this known-unit-pole example.
- [Ham et al., Design-based confidence sequences](https://arxiv.org/abs/2210.08639), Sections 2–3, develop sequential randomized inference with nonstationarity and carryover. The randomization argument here is an elementary application of established techniques.

The literature screen did not identify a theorem with this exact bounded-wait binary qubit access model, pathwise visibility bound, predictable drift and adaptive waiting lower bound. A negative search result does not establish priority. In particular, neither nuisance-offset cancellation, three-length fitting, the fourth-root exponent by itself, nor first-order cancellation is claimed as a new discovery. Treat this as a scoped calibration benchmark and physical counterexample, not as a claimed resolution of O9 or a stand-alone publication novelty claim.

## Follow-up working notes (23 December 2026)

- [Horizon–cost tradeoff](HORIZON_COST.md): matched sequential-time upper and lower bounds when longer waits are permitted, with explicit reset/readout costs and predictable drift. The fixed-horizon quartic term is not an unconditional lower bound on elapsed time.
- [Aligned phase cycle and tilted-pulse obstruction](PHASE_CYCLE.md): one switchable operation that fixes the dephasing eigenstates cancels the longitudinal offset, with a physical counterexample to imperfect-axis robustness and [reproducible checks](check_phase_cycle.js).

These are extensions of the same restricted access model, not general Lindbladian-learning claims. Both include prior art and limitations.


## Third-round extensions (23 December 2026)

- [Double-switch calibration](SANDWICH_CALIBRATION.md): two independently toggled pulses suppress unwanted longitudinal leakage quadratically; a stationary crossed-reference calibration removes it with extra trusted ports. Exact eight-arm obstruction and confidence bounds.
- [Two slow dephasing populations](TWO_MODE_SLOW.md): a physically realizable hidden positive-mixture obstruction for the actual one-wait channel despite known separated rates; matching bounded-wait cost for the specified subfamily, and matching long-horizon cost even for unknown at-most-two-mobile-mode mixtures at fixed contrast. [Unknown slow rate](TWO_MODE_SLOPE.md) yields an additional short-window cancellation, a lower bound (not a matching theorem) for the wider two-mode class.
- [Memory and echo](MEMORY_ECHO.md): an explicit finite static-ensemble benchmark with identical one- and two-slot passive maps, optimal two-slot discrimination, and exact independent-shot errors. Classical moment and echo precedents are credited.
- [Ramsey offset sensitivity audit](ramsey_offset_audit/README.md): measured-data transcription, within-scan phase holdouts only; not a validation of the above dynamic-identification bounds.

All are AI-assisted working notes, with separately executed numerical checks, no independent human peer review, and no general solution of O9 or established literature priority.

### Fourth-round independent proof and literature audit

- [Horizon-dependent two-mode minimax theorem](TWO_MODE_SHORT_MINIMAX.md): matching cost bounds for at most two unknown positive mobile modes and an unknown fixed longitudinal contribution, for every positive wait horizon (including shorter than the target wait). Two accuracy regimes, with explicit physical moment-matching alternatives and target-dependent upper bound. [Arithmetic diagnostic](check_two_mode_short_minimax.js). This extends the earlier SLOPE subfamily and long-window bounds, under the stated fixed-axis stationary access model, not arbitrary time-varying SPAM.
- Wu and Yang's [Proposition 10, first proof](https://arxiv.org/pdf/1807.07237#page=35), equations (45)–(49), directly precedes the deterministic endpoint moment stability mechanism. Conventional phase cycling also predates these pulse-calibration constructions; the audit does not establish publication priority. No independent hardware validation or external review.
