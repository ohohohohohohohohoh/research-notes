# When does one missing fringe frame cost two extra exposures?
### A three-template, single-pixel model for adaptive phase-shifting metrology

**Wenrui Ma | Preliminary computational working note, 23 December 2026.** Prepared with AI assistance in deriving the model results, writing the verification scripts, and drafting the note. This is a finite-model study, not a hardware demonstration or a claim of priority.

**Takeaway.** Under first-order temporal drift, three phase templates and at most one flagged lost frame, a predetermined sequence needs nine exposures to guarantee identifiability at a fixed reference time. Timely feedback reduces the minimum to seven. Merely waiting until the end to make up the lost frame can be badly conditioned; replanning the remaining patterns matters more than fine-tuning a fixed order. These conclusions do not apply to arbitrary hardware, priors, or corruption models.

## 1. Instrument model and metric

Consider one registered camera pixel viewing an industrial part. Before the burst, fix the reference time \(t=0\). At equally spaced distinct times, project one of three calibrated patterns \(\theta_k=2\pi k/3,\ k=0,1,2\). A valid reading is
\[
y_i=(a+bt_i)+(c+dt_i)\cos\theta_{k_i}+(s+et_i)\sin\theta_{k_i}+\epsilon_i .
\]
The six real coefficients are unrestricted. The target is the centre-time quadrature vector \((c,s)\), not all six coefficients. At nonzero contrast it determines a wrapped phase, with sign fixed by the fringe convention. The model is exact for per-pattern affine intensity; for physical motion it is usually only a local Taylor approximation. We assume neither a spatial prior nor depth data from neighbouring pixels.

At most one whole frame is erased; which slot was lost is observable. For the adaptive scheme the flag is available **before the next exposure is chosen**. We ignore timing overhead. The noise analysis, unlike identifiability, assumes independent additive zero-mean errors, common variance \(\sigma^2\), and an erasure independent of intensity noise. Feedback chooses templates using only erasure flags, not the observed intensities. A saturation mask or noise-dependent overexposure detector is not the same experiment.

For a given valid schedule use the minimum-variance **linear unbiased** centre-quadrature estimator. We minimize its largest covariance eigenvalue divided by \(\sigma^2\), evaluated in the worst allowed erasure, including no erasure. This quantifies the worst directional *quadrature* variance. At high signal-to-noise and contrast \(A>0\), first-order phase variance is at most this value times \(\sigma^2/A^2\). The numbers are neither exact phase MSE nor depth accuracy. Seven and nine exposures have the same per-exposure noise model, **not** the same total photons or elapsed acquisition time.

## 2. Analytic identifiability, independent of simulation

For each of the three phase classes define an intercept \(m_k=a+c\cos\theta_k+s\sin\theta_k\) and a slope \(h_k=b+d\cos\theta_k+e\sin\theta_k\). The three-by-three constant/cos/sin matrix is invertible. The experiment is therefore equivalent to three independent lines with arbitrary intercepts and slopes. Each intercept has a nonzero coefficient in the quadrature vector. If one intercept is unknown, the target vector is not identified.

A line's intercept can be recovered from two samples at different times or from one sample at exactly zero. A lone sample away from zero permits changing the intercept and compensating with the slope.

- **Without erasure:** five slots are necessary and sufficient if one slot is at zero: one class can use the centre alone, but the other two each need two observations.
- **With one erasure, fixed schedule:** fewer than nine means that some phase class occurs at most twice. If it occurs twice, erase its central shot if present, or any one otherwise; its remaining single shot is away from zero. If it occurs once, erase it. Conversely, three shots from each class guarantee at least two survivors per class. Thus nine is sharp.
- **With one erasure, immediate feedback:** six attempted shots cannot suffice. Erase the shot at zero if present; at most five off-centre samples remain, insufficient for three independent intercepts, whatever choices were made. Seven suffice: try each class twice in six slots, then replace the lost class if needed. If the only loss is the optional seventh slot, the original six are intact. This proves identifiability, not good noise performance.

These are not universal measurement lower bounds. In particular, a seven-phase fixed protocol with seven distinct angles can identify the target after a loss. Allowing additional phases changes the design problem.

## 3. Computation and numerical certificates

For times \(t_i\) in one class, ordinary line fitting yields its intercept variance divided by \(\sigma^2\):
\[
v_k=\frac{\sum_i t_i^2}{n_k\sum_i t_i^2-(\sum_i t_i)^2}.
\]
Use \(v_k=1\) for a single central observation. Because the classes are disjoint, their estimates are uncorrelated. For \(u_k=(\cos\theta_k,\sin\theta_k)^\top\), the quadrature covariance divided by \(\sigma^2\) is \((4/9)\sum_k v_k u_ku_k^\top\); explicitly the larger eigenvalue is
\[
R=\frac29\left[\sum_k v_k+
\sqrt{\big((v_0-v_1)^2+(v_1-v_2)^2+(v_2-v_0)^2\big)/2}\right].
\]
An unidentifiable case has \(R=\infty\). We use times \(-4,\ldots,4\) for nine shots and \(-3,\ldots,3\) for seven. The intercept problem is invariant under common rescaling of the time unit under this unrestricted linear model.

| Strategy | Slots | Worst normalized variance |
|---|---:|---:|
| Fixed ABCABCABC | 9 | 0.919921 |
| Best fixed three-template order (one representative: ABCACBCAB) | 9 | 0.915600 |
| Best six-shot ordering with replacement deferred to slot seven | 7 | 5.946145 |
| Causal replanning after a loss, using only A, B, C | 7 | **0.562272** |
| Separate comparison: fixed best permutation of seven evenly spaced, distinct phases | 7 | 1.674134 |

At nine slots all guaranteed fixed orders have three samples of each class, giving \(9!/(3!)^3=1680\) labelled candidates. Reordering a fixed ABC cycle reduces the worst variance by only **0.47%**. For seven adaptive slots, the dynamic program chooses the action minimizing the worst of its continuation after success and after loss (once the loss is spent, only success is possible). Leaf scores are the above eigenvalues, not a post-hoc choice using future erasures. One resulting policy is tabulated in **results.json**, by slot erased: before the indicated erase its actions match the no-loss path. The naive 'replace at the end' comparator can give extrapolations from just two poorly spaced times. The seven-distinct-angle check is an enumeration of all \(7!\) permutations of *that* angle set, not an optimization over all seven continuous phases.

**Computational certification.** The compact verifier **certify.py** uses exact rational intercept variances and integer square-root bounds; minima and maxima propagate lower and upper endpoints separately. The rigorous outward intervals are [0.915599741691, 0.915599741692] for best fixed nine, [0.919921394868, 0.919921394870] for ordinary ABC×3, and [0.562271651176, 0.562271651177] for three-template adaptive seven. The other two table values are ordinary floating-point enumerations. Separately, **study.py** verifies every displayed adaptive branch against the full six-parameter observation matrix using a pseudoinverse and an estimability test. Both scripts are deterministic; no training or data file is needed.

~~~sh
python certify.py   # standard library; emits the rigorous interval endpoints
python study.py     # requires NumPy; emits table values and the feedback policy
~~~

## 4. Why not claim an accuracy improvement for a real camera?

Missing full camera frames may be rare, while shiny parts exhibit *different invalid pixels* in a single frame. One projector cannot independently choose a repair pattern for every pixel. A controller may know it lost a frame only after the next pattern has already been latched. Drift can curve, a scene can move too far for correspondence, a pattern can have harmonics, low contrast can make phase meaningless, and shot noise can be unequal. A different design could be superior under any of these conditions.

First measure whether full-frame losses exist in a relevant instrument and when the acknowledgement arrives. If they are negligible or feedback is late, do not build hardware around this numerical gain. A next falsification test is to compare feedback delayed by 0, 1 and 2 slots with fixed schedules and a verified ordinary freely phased design. A subsequent physical test should use a matte phase/step reference, split held-out motion/lighting trajectories, and separately match total photons and total time. Report p95 reference error and failure probability, not just covariance in a fitted model.

## 5. Relevant primary work and limits of the literature check

- [Yin et al., two-step phase shifting for fringe projection profilometry (2021)](https://doi.org/10.1016/j.optlaseng.2020.106372) reduces exposures by adopting a different acquisition and estimation model. Its count does not conflict with a three-template, independent-drift lower bound.
- [Bao et al., Hilbert transform–assisted phase-shifting profilometry (2025)](https://doi.org/10.1016/j.optlaseng.2025.108936) studies motion-induced errors beyond a temporally linear and spatially uniform approximation. That problem is richer than whole-frame erasure under affine drift.
- [Saturation-induced phase error compensation using complementary phase (2023)](https://doi.org/10.3390/mi14061258) treats an intensity-dependent distortion; rejecting one whole frame is not a substitute for a saturation-specific model.
- [Accurate fringe projection profilometry using an unstable projection light source](https://www.sciencedirect.com/science/article/pii/S0030401821008804) analyzes calibration/reconstruction impacts of projector fluctuations. It supports treating illumination drift as a nuisance, not the numbers above.

No physical measurement or independent replication was performed. No known result is claimed disproved. The literature screen is not exhaustive for experimental design, adaptive phase cycling, or missing-observation theory. The frame counts are analytic consequences of stated assumptions; the variances concern a finite discrete optimization only.

## Deadline-defined erasure and hardware validation gate (23 Dec 2026)

[Source audit, exact policy witness and measurement protocol](DEADLINE_ERASURE_GATE.md). An ordinary industrial-camera driver can silently discard a frame, so detecting *physical* loss by a finite deadline does not follow from an absence in a host delivery stream. The seven-slot policy can instead use irrevocable deadline-defined logical erasure, with actual optical-phase validation and five explicit replacement deadlines. The policy is checked under the stated model; joint real loss/feedback/optical-switching logs and on-hardware performance remain unverified.
