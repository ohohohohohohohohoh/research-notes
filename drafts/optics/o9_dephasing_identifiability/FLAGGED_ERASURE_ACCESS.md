# Two waits and a branch-dependent erasure: a weak-identification benchmark
Wenrui Ma · AI-assisted working note · restricted mathematical model, not experimental data. No priority claim.

**Question.** Does counting every no-click suffice to reconstruct intrinsic phase noise when the click probability depends on the physical phase-error branch? At one uncalibrated wait, no. Two waits identifying different error mixtures suffice if the error-conditioned efficiencies are stable. Nearly equal mixtures are statistically expensive, and small efficiency changes can make them uninformative even with unlimited shots.

## Experiment and target

There are exactly two classically selectable wait settings j=1,2 and fresh independent preparations. At wait j a physical, inaccessible classical label implements I with probability 1−p_j and Z with probability p_j, before branch-dependent erasure. A branch-I photon survives with probability e_0 and a branch-Z photon survives with probability e_1. On erasure the experimenter receives orthogonal vacuum, not the internal label or environment. No coherent control of wait choice, additional zero-noise reference wait, access to loss ports, interventions inside the device, calibration of either efficiency, or assumption of a common constant decay rate is available. Input and surviving signal readout are ideal. This is branch-dependent device loss, *not* an unequal-efficiency detector on two freely swappable output ports. A physical realization as a model would be a hidden incoherent I/Z path mixture with path-dependent attenuators; no such hardware was tested here. Identifying a specified pre-loss physical mixture is a different target from reconstructing the channel with a vacuum output.

At fixed j, any accessible query amounts to the mixture of identity, Z conjugation, and replacement by vacuum, with probabilities

    a_j=e_0(1−p_j),  b_j=e_1 p_j,  c_j=1−a_j−b_j.

This expression holds on entangled inputs via identity on the reference; the replacement traces out the input only. Conversely, input |+> and measurement in the ±/vacuum basis reveal exactly the three-valued mixture draw. Thus arbitrary signal/ancilla measurements cannot distinguish models sharing the three cells. A classical oracle revealing the drawn category can simulate any adaptive quantum protocol here. Inputs, stored reference systems, and measurements add no information beyond those labels (queries may choose the wait classically based on previous data).

We target q_1=1−2p_1, the intrinsic coherence multiplier. The unhalved diamond norm between two such pre-loss channels equals |q_1−q'_1|: upper bound by the triangle inequality and equality on |+>. An increasing pair of error probabilities below 1/2 is consistent with monotone time-dependent dephasing between the two sample times, e.g. piecewise positive log-coherence decay rates. We do not estimate that entire time law.

## Identification

With one wait and unknown efficiencies in (0,1], admissible p lies in [b,1−a] for positive cells a,b: choose e_0=a/(1−p), e_1=b/p. Recording every failure still does not separate its hidden branches. With imposed efficiency or probability boxes this interval must be additionally constrained. Nor should a missing count simply be discarded: normalized survivor frequencies lose information needed by the next construction.

With common e_0,e_1>0 and p_2>p_1,

    D=a_1 b_2−a_2 b_1=e_0 e_1(p_2−p_1)>0,
    p_1=b_1(a_1−a_2)/D,    p_2=b_2(a_1−a_2)/D.

This follows also by solving a_j/e_0+b_j/e_1=1 at the two waits. The point-identification argument is classical binary nonignorable missingness with a shadow variable (observed wait predicts the error but not erasure conditional on error). Not a new statistical identification principle.

## Matched shot scaling

Uniform class: 1/8 ≤ p_1 < p_2 ≤ 3/8, p_2−p_1 ≥ Δ, 1/2 ≤ e_0,e_1 ≤ 3/4; two-menu-only, finite maximum count N of independent attempts. For 0<Δ≤1/32, 0<ε≤1/32, 0<δ≤1/4, minimax shots for |qhat_1−q_1|≤ε with probability ≥1−δ are Θ(Δ⁻² ε⁻² log(1/δ)), with absolute constants. Δ is a *lower bound*, not a given exact separation; the two alternatives below have different true separations. Counts are attempts, not only successful detections and not laboratory runtime.

Upper proof: n independent queries per wait. Use sample cell frequencies for a,b in D and N_1=b_1(a_1−a_2); estimate p by the ratio clipped to [0,1], with arbitrary clipped fallback when Dhat≤0. All four coordinates have simultaneous error ≤z=sqrt(log(8/δ)/(2n)) except on an event of probability δ. Since the cells lie in [0,1], |Dhat−D|≤4z and |Nhat_1−N_1|≤3z. If z≤D/8 then |qhat−q|≤28z/D≤112z/Δ. Taking z≤εΔ/112 suffices.

Lower proof: let x=1/4, e=5/8, s=2ε. World A uses (p_1,p_2)=(x,x+Δ), (e_0,e_1)=(e,e). In world B put
     
    u=x+s,  v=(x+Δ)u/x,
    E=e(1−x)/(1−u),  F=ex/u,
    (p'_1,p'_2)=(u,v),  (e'_0,e'_1)=(E,F).

Both are in the class: u≤5/16, v≤45/128<3/8, v−u≥Δ; E≤15/22<3/4, F≥1/2. The two first-wait rows are identical. The b_2 cells are identical; the A a_2 cell exceeds B's by h=e sΔ/[x(1−u)]≤(40/11)sΔ, with opposite change for vacuum. World B has a'_2≥5/16 and c'_2≥1/4. Thus KL(P_A||P_B) per queried categorical label is ≤χ²(P_A||P_B)=h²(1/a'_2+1/c'_2)≤100 s²Δ²=400 ε²Δ² (at wait 1 it is zero). The adaptive chain rule gives at most 400 N ε²Δ² even with a maximally informative category recorder, so the bound also holds on observable transcripts from adaptive, ancilla-aided strategies. Distinct target q values differ by 2s=4ε. Any estimator attaining the confidence guarantee yields a binary test with both errors ≤δ by thresholding at their midpoint. Data processing therefore gives N ≥ kl(1−δ,δ)/(400 ε²Δ²), with kl(1−δ,δ)=(1−2δ)log((1−δ)/δ) comparable to log(1/δ) on the given range.

## Stability is substantive, not bookkeeping

Allow efficiencies to vary with wait, with |e_{k,2}−e_{k,1}|≤γ for k=0,1 (and retain the efficiency boxes). Take the same two worlds with any 0<s≤1/16, but in B only change the I efficiency at wait 2 from E to E2=e(1−p_2)/(1−v). Now both observable rows agree exactly. E2≤3/4 since 1−p_2≤3/4 and 1−v≥5/8; E2≥E≥1/2. Its departure E2−E=h/(1−v) ≤6sΔ. Thus for γ>0, s=min(1/16, γ/(6Δ)) is allowed and any guarantee with radius strictly below s fails at confidence >1/2 on some world. The midpoint is not ruled out at exactly s. Conversely, treating first-wait efficiencies as the common values perturbs the second row by at most γ in each displayed a,b cell; the same ratio proof gives |qhat−q|≤112(z+γ)/Δ when z+γ≤Δ/32. The determinant denominator here is that of the hypothetical *stable* rows, e_{0,1}e_{1,1}(p_2−p_1). This is a conditional stability/sensitivity bound, not a claim that counts enforce stable efficiencies.

Fixture: Δ=1/32, s=1/16. A probabilities (1/4,9/32), B probabilities (5/16,45/128). Both wait-1 rows (15/32,5/32,3/8). A wait 2=(115/256,45/256,3/8); B stable wait 2=(1245/2816,45/256,269/704). E=15/22, F=1/2; replacing E at wait 2 by E2=115/166 changes that efficiency by 10/913 (about 1.095 percentage points) and hides every observable difference, despite coherence multipliers 1/2 vs 3/8. All numbers exact. A strictly interior example takes Δ=1/64, s=1/32, (p_1,p_2)=(1/4,17/64), (u,v)=(9/32,153/512), E=15/23, F=5/9 and E2=235/359, so a drift of 20/8257 hides a coherence gap of 1/16. The companion JS checks 250 two-row inversions (both directions) and 256 two-point/robustness examples using exact reduced rational arithmetic; it is a check on algebra, not a simulation or experimental dataset.

**Scope.** This finite two-menu comparison is a restricted statistical benchmark relevant to [O9](https://openquantumproblems.com/p/O9), not a general O9 result. A known error-free reference of the same instrument measures e_0 directly and can remove this weak-separation barrier. For example, a common time-homogeneous Z-dephasing semigroup with t_2=2t_1 gives p_2=2p_1(1−p_1) and p_1=1−b_2/(2b_1); even if p_1 approaches 1/2 from below (outside our rate-theorem box), the separation vanishes but b_1 stays bounded below if e_1 does, so additive estimation there is O(ε⁻² log(1/δ)) and no Δ⁻² lower bound survives. Known fair sampling, an independently calibrated loss port, or coherent access to error labels also change the problem. Stability is an externally imposed model assumption. In particular, conditioning on detections is appropriate if the target really is the conditional channel; it does not identify the pre-loss channel by itself. There are no hardware or novelty claims.

**Prior work.** [Bongioanni et al., PRA 82, 042307 (2010), Sec. II, Eqs. (9)–(10)](https://doi.org/10.1103/PhysRevA.82.042307) characterize success of trace-decreasing optical processes via P, including the possibility that P is scalar. Our survival is input-state-independent at each wait but can be unequal across latent physical errors; the paper's partial-polarizer measurements are *not* validation of that model. [Miao, Liu, Tchetgen Tchetgen & Geng, binary Example 1](https://arxiv.org/pdf/1509.02556#page=9) explicitly identify a binary outcome missing not at random using a binary shadow variable; they cite the earlier [Ma, Geng & Hu (2003)](https://doi.org/10.1016/S0047-259X(03)00043-5). Their point identification is the direct classical precedent. Our elementary finite-sample and perturbation calculations above are restricted benchmarks, not a claim to have discovered an unknown identifiability principle.


**Simple hardware falsification criterion.** If a third legal wait becomes available, all stable-efficiency points (a_j,b_j) must lie on the line a/e_0+b/e_1=1. Fit using two distinct waits and compare a third with a separately estimated counting uncertainty. Departure from that line can reject the joint common-efficiency and latent-branch model; agreement cannot prove there is no drift. This diagnostic is a proposed test, not data from an instrument.
