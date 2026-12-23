# Two late delay measurements: an exact interval for an unmeasured coherence at any horizon

**Wenrui Ma** · Working note, 2026-12-24. Prepared with AI assistance; not peer reviewed. An elementary application of classical moment-space extremal representations. All examples are mathematical or synthetic, not hardware data.

## What is different

The earlier TWO_WAIT_EXACT_PROJECTION.md treats the on-grid first moment after reads Δ and 2Δ. SHARP_FEASIBLE_INTERVAL.md identifies the offset from four grid reads, and flags off-grid targets as a separate problem. Here only the two delays Δ and 2Δ are observed. No reading of the target is assumed. We retain the same unknown physical offset in both measurements and give the entire feasible interval for every real time sΔ, s>0. In particular an earlier target τ can be inferred from readings 2τ and 4τ, without taking a square root of an inferred mobile coherence as if the decay were single exponential. The linear matrix lift below is exact for this *incomplete* four-moment data; this is not the previously refuted arbitrary-support relaxation for simultaneously measured full fourth-order data and a free offset.

## Assumptions and statement

The stationary independent-reset matched-axis model is F(t)=1−A + A E[e^(−λt)], with known 0<A_min≤A≤A_max≤1. The distribution of mobile rates is supported on a known compact positive interval, equivalently Y=e^(−λΔ) lies in [a,b], 0<a<b<1. The target T(sΔ)=E[Y^s] omits the offset. Either at most two positive-weight rate components, or any probability distribution on the same support, is allowed. Outputs are pathwise conditional on a joint rectangle L_j≤F(jΔ)≤U_j, j=1,2; the same formulation works if A is known. No gain drift, additive nuisance or uncertain rate bounds are covertly fitted.

Write k=1/A, u=E Y, v=E Y², V=v−u². The exact feasible nuisance set is the compact convex set
    1/A_max ≤ k ≤ 1/A_min,    a ≤ u ≤ b,
    1−k(1−L1) ≤ u ≤ 1−k(1−U1),
    1−k(1−L2) ≤ v ≤ 1−k(1−U2),
    u² ≤ v ≤ (a+b)u−ab.                                            (1)
Emptiness means the rectangle is incompatible. At fixed (k,u), the feasible v interval is [max(u²,1−k(1−L2)), min((a+b)u−ab,1−k(1−U2))]. The last line is the classical bounded-support variance condition. The following construction proves sufficiency and needs no separated poles.

If V=0 set both bounds equal to f(u), where f(y)=y^s. Otherwise a<u<b, and introduce two distributions of mean u and variance V:
    left: support a, u+V/(u−a);   right: support u−V/(b−u), b.
At any two distinct points d≤u≤e the required probabilities at d,e are (e−u)/(e−d),(u−d)/(e−d). Denote the two resulting expectations of f by L_f and R_f. The exact conditional range of E f is
    [L_f,R_f] if f'''≥0;    [R_f,L_f] if f'''≤0.                     (2)
At s=1,2 there is no uncertainty for fixed u,v; the target is u,v respectively. Positive sign holds for s in (0,1) or (2,∞); negative sign for 1<s<2. Formula (2) is the same for arbitrary distributions and at most two finite positive components.

Proof: interpolate f by the quadratic matching it once at a and twice (value and derivative) at the second left node. The pointwise error has sign f''' times sign of (x−a)(x−e)². The right pair has the opposite sign. This can be obtained from the ordinary Hermite interpolation remainder (or repeated Rolle); the support is bounded away from zero, so all needed derivatives are continuous for every real s>0. Taking expectations of the quadratics gives the two bounds and the endpoint distributions attain them. For fixed u,V>0, continuously move the lower node d from a to u−V/(b−u), take the upper node e=u+V/(u−d), and use the probabilities above. The mean and variance remain fixed, and the endpoint expectations connect continuously. Thus every intermediate value, not just the extreme two, is attained with two mobile atoms. At the maximal variance the two endpoint distributions coincide. At V=0 the only distribution is a single atom.

For convex f, both L_f and R_f are increasing in V; for concave f they decrease. Indeed the left expectation is f(a)+(u−a)·slope(a,e), and e increases with V; the right is f(b)−(b−u)·slope(d,b), with d decreasing. Thus in (2) minimize the lower endpoint and maximize the upper endpoint over (1); for each feasible (k,u), only the appropriate v endpoint need be used. This is an explicit two-real-variable continuous extremum problem, not a generic nonlinear fit over unknown rates and weights or an instruction to sample a grid and call it exact. One need not prove that a generic numerical optimizer found the endpoint to use the *analytic characterization*. If an exact numerical certificate is needed, use rational/algebraic certificates for suitable s, an independently certified enclosing optimization, or the explicit dual construction below.

These extrema constitute the whole attainable interval and not just an outer hull: (1) is connected and compact, and (2)'s bounds are continuous, including on V=0 (the bounded derivative of f and Cauchy–Schwarz give |E f−f(u)|≤sup|f'|√V). The image of (1) times [0,1] by linear interpolation of the endpoint values is therefore a compact interval. For *exactly two distinct positive weights*, retain only V>0; its feasible set is convex, since v>u² is the strict epigraph of a convex function. The interval remains connected but may be open-ended; on a particular dataset test endpoint witnesses. Both endpoints are attained by positive distinct modes in the example below.

An identifiability limitation: these data, even augmented by an exact read at ONE chosen off-grid target and even with known A, cannot separate an arbitrary supported mobile distribution from the at-most-two-atom family. This is pointwise equivalence of those three scalar reads, not of all waits or all channels. Reading additional independent horizons, or adding a distinct access modality, can distinguish them.

## Special half-grid target: a lossless small convex lift

Let X=e^(−λτ) lie in [l,r]⊂(0,1); we only observe times 2τ and 4τ. Set q_j=E X^j, q0=1. Impose the affine inequalities in (1) for the observed moments q2,q4 at the same k=1/A. The following two positive-semidefinite constraints on q1,…,q4 are sufficient:
    (q_{i+j})_{i,j=0..2} ≥ 0,
    ((l+r)q_{i+j+1}−q_{i+j+2}−lr q_{i+j})_{i,j=0..1} ≥ 0.          (3)
Minimize/maximize q1 over (3) and the k-bands. By the classical degree-four interval moment criterion, (3) is equivalent to an arbitrary probability on [l,r] representing q0…q4. With Y=X² and f(Y)=√Y, the preceding argument replaces it by two X nodes preserving *exactly q1,q2,q4*. Auxiliary q3 is discarded and must not be measured or separately constrained by the protocol. Conversely any physical model produces a feasible lift. Thus the two linear objectives give sharp bounds on the early coherence, no rank constraints needed for at most two. For exactly two, add the strict q4>q2² and check attainment. This argument is more than setting the determinant in a full Hankel matrix to zero or presuming all moment relaxations are tight.

## New exact rectangle with unknown, positive offset; two witnesses and dual certificates

Time unit τ=1; l=1/4, r=7/8. The unknown mobile fraction belongs to [19/20,39/40] (offset between 1/40 and 1/20). Fresh data rectangle:
    F(2) ∈ [6139/16000, 265951/640000],
    F(4) ∈ [200577751/1024000000, 1577059/6400000].
Two strictly positive finite-rate endpoint witnesses, listing mobile probability conditional on mobility:
    A=19/20: X=1/4,4/5, respective probabilities 1/2,1/2;
    A=39/40: X=3/5,7/8, respective probabilities 9/10,1/10.
The first attains F(2)_lo and F(4)_hi, the second F(2)_hi and F(4)_lo.
The sharp result is T(1)∈[21/40,251/400]=[0.5250,0.6275], width 0.1025.

For transparent rational dual bounds, define the quadratic Q_{a,c} by
    x−Q_{a,c}(x²)=(x−a)(x−c)²(x+a+2c)/[2c(a+c)²].
At a=l,c=4/5 it is a global minorant; at a=r,c=3/5 it is a majorant. Write Q=q0'+q1'y+q2'y². Its expectation for any compatible data is q0'+q1'(1−k(1−F(2)))+q2'(1−k(1−F(4))). This expression is affine separately in k,F(2),F(4), so its extrema over the *enlarged* product box occur among just eight corners. Exact enumeration gives minimum 21/40 for the minorant and maximum 251/400 for the majorant. Each bound is reached by the corresponding real model, proving global sharpness even with the nuisance shared across both measurements.

Comparison: even passing the true sharp range of T(2)=E X² into the best possible E X bounds given ONLY E X² and [l,r] returns [38/75,√(6409/16000)]. Indeed E X² itself is smallest and largest at the two existing witnesses; use T(1)≥(E X²+lr)/(l+r), T(1)≤√(E X²). These inequalities are sharp if one discards the rest of the data (endpoint mixture and point mass, or a limit for a strict two-rate prior). The projected interval width is ≈0.1262334; retaining the joint off-grid geometry reduces width by 18.8012% on this specified rectangle. This is not 18.8% fewer shots, a uniform gain, a tighter result than the previous sharp interval for *its original target*, or a physical measurement.

## Finite-shot reading and checks

Any jointly valid box for F(2),F(4) transfers its coverage to the projected parameter set under the stated model. For independent ±1 readouts of mean ηF, known η>0, fixed N_2,N_4, using half-widths e_j on the normalized empirical means gives joint coverage ≥1−Σ_j 2 exp(−N_j η² e_j²/2). This is set identification with a chosen joint box, not an optimal confidence procedure. In the accompanying stdlib script, integer counts exist with exact empirical bin centers matching the illustrative box and N_j e_j²≥10 (η=1). A less artificial 70,000-reset **synthetic** illustration uses N2=50000,K2=34990,e2=1/64 and N4=20000,K4=12211,e4=1/40. Both standard symmetric bands are wholly contained in the stated box; hence the displayed sharp interval for the larger box is a valid **enclosure** for those particular counts, not necessarily the sharp interval for the smaller ones. Under independent sampling coverage of the nested-band procedure is ≥1−4 exp(−5)>97%; this probability pertains to the procedure, not a posterior claim about this artificial world. No resets were physically run.

[verify_two_late_waits.py](verify_two_late_waits.py) uses Python standard-library Fraction and verifies the two marginal and joint witnesses, dual endpoints by testing all product-box vertices, 202 exact polynomial evaluations, 144 additional extremal/moment tests on discrete multisupport distributions, and synthetic fixed-count coverage arithmetic. Floats are used only to display relative-width percentages. An [independent exact checker](independent_check_two_late_waits.py) reconstructs the rational interpolation certificates and checks all principal minors for the two endpoint witnesses.

## Sources, prerequisites and limitations

* [Prior two-wait on-grid note](https://github.com/ohohohohohohohohoh/research-notes/blob/888f7bb1e3ee32f7f84cd74fc140a1e9494f7f46/drafts/optics/o9_dephasing_identifiability/TWO_WAIT_EXACT_PROJECTION.md) and [sharp four-grid offset note](https://github.com/ohohohohohohohohoh/research-notes/blob/888f7bb1e3ee32f7f84cd74fc140a1e9494f7f46/drafts/optics/o9_dephasing_identifiability/SHARP_FEASIBLE_INTERVAL.md).
* Dette and Schorning, [Complete classes of designs for nonlinear regression models and principal representations of moment spaces](https://arxiv.org/abs/1306.4872), §2: the general extremality of the two principal representations of a moment vector for functions in a Chebyshev system is known. The present proof for y^s spells out the particular pair, signs, strict endpoints and role of the coupled optical offset.
* Curto and Fialkow, [An analogue of the Riesz–Haviland theorem for the truncated moment problem](https://cs.newpaltz.edu/~fialkowl/files/rhpub.pdf#page=18), 2008, Proposition 3.9 and proof, for (3).
* Bhatia and Davis, [A better bound on the variance](https://doi.org/10.1080/00029890.2000.12005203), for the familiar variance support bound. Nothing claims a new Gaussian quadrature, general moment theorem, or general O9 solution.

A known compact interval of strictly positive mobile rates, stationary matched readout and a common unknown offset are substantive assumptions. The exactly two condition, extra delays, fits of a freely varying gain, uncertainty on the rate support, or multiaxis access should not be silently substituted. This is an additional feasible-set result relative to prior local work, not a hardware test or universal minimax statement.