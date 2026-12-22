# How much two-photon admixture restores Wigner positivity?
### An exact mixing threshold and a certified entropy comparison in a three-level optical state

**Wenrui Ma · AI-assisted working note · 23 December 2026**  
The derivation and computational checks were developed with AI assistance. This is a theoretical calculation, not laboratory data or a peer-reviewed result.

## What is, and is not, improved

Van Herstraeten, Cerf & Chabaud [1, Appendix C] found a physical optical state on the three lowest Fock levels whose nonnegative Wigner function has lower differential Shannon entropy than the vacuum. Their proof mixes a particular pure state with a two-photon state, using mixing weight ε⁴, for 0 < ε ≤ 0.01. We keep **both ingredients unchanged** and vary only that weight. We locate the *smallest* admissible weight, exactly in terms of a one-variable maximum. Its leading asymptote is ε⁴/4. At ε = 0.01 it is about 0.385344 ε⁴. At that parameter a rational weight just above the sharp threshold also gives a rigorously lower entropy than the original recipe, by about 2.484 × 10⁻⁸ nats. We further prove that the sharp threshold itself uniquely minimizes entropy on the full physically Wigner-positive portion of this fixed mixing line at ε=0.01, and for all sufficiently small positive ε.

This is a family-level refinement: it does not establish the minimum entropy of the full qutrit sector, a best-known universal upper bound or experimental resolvability. The initial argument established the endpoint only for individually checked cases and sufficiently small ε. The subsequent [uniform certificate](UNIFORM_CERTIFICATE.md) closes this gap for every 0 < ε ≤ 0.01. In particular, it is not the original counterexample. We did not find this threshold in Appendix C or on the F16 problem page; priority beyond the sources cited is unverified.

## 1. State, coordinates, and scope

Set R = x² + p², W₀ = exp(−R)/π, and N = 1 + 2ε + ε²/2. With the Fock number states |0⟩, |1⟩, |2⟩, let

    |φ⟩ = (|0⟩ + √(2ε)|1⟩ + ε|2⟩/√2) / √N ,
    ρ(t) = (1−t)|φ⟩⟨φ| + t |2⟩⟨2| .

Positivity and normalization of the density matrix follow from this convex decomposition. They do not imply nonnegativity of its Wigner function, which we prove separately. The Fock expressions from [1, equations (71)–(74)] give

    Wρ/W₀ = (1−t) A/N + t B ,
    A = (q−ε)² − ε²/2,   q = ε[(x+1/√ε)²+p²],
    B = 1 − 4R + 2R² .

The following threshold concerns t in [0,ε⁴], not all t up to 1. Adding too much |2⟩ can itself break Wigner positivity.

## 2. Sharp lower admissibility boundary

Let δ = √ε and I = [√(1−1/√2), √(1+1/√2)]. Define

    f(s) = 1/2 − (s²−1)² ,
    Dδ(s) = 2(1−δs)⁴ − 4δ²(1−δs)² + δ⁴ ,
    L = ε⁴ max_{s in I} f(s)/Dδ(s) .

**Proposition.** For 0 < ε ≤ 0.01 and 0 ≤ t ≤ ε⁴, Wρ is nonnegative everywhere if and only if

    t ≥ t_min = L / (N+L).

**Proof.** Multiply Wρ/W₀ by the positive number N/(1−t); the sign is that of A+λB, where λ = Nt/(1−t). The reference recipe at t=ε⁴ is strictly positive by [1, Appendix C, eq. (76)]. Wherever B is negative, decreasing t from this reference can therefore only improve A+λB. Wherever A and B are nonnegative there is nothing to check. The remaining case has A<0, a shifted annulus of radius s = √[(x+1/δ)²+p²] in the interior of I. There A = −ε² f(s). At fixed s the least R is (1/δ−s)², attained at p=0, x=−1/δ+s. On this annulus R≥(10−4/3)², and B is positive and strictly increasing in R. Thus the largest required λ at that s is ε² f(s) divided by B((1/δ−s)²), namely ε⁴ f(s)/Dδ(s). Maximizing over I gives necessity and sufficiency. The function is continuous with positive denominator there, vanishes at the endpoints and is positive at s=1. The reference weight guarantees feasibility of the interval. ∎

This explains why a finite phase-space grid is risky: the limiting zero is in an off-centred annulus, not near the central peak.

## 3. Asymptotics and a polynomial check

At δ=0 the maximand is f/2, with a unique interior maximum at s=1 and second derivative −4. Compactness separates the maximum from the complement of any neighbourhood of 1. Uniform convergence of derivatives and the implicit function theorem therefore give a unique maximizing critical point for all sufficiently small δ, with s(δ)=1+δ/4+O(δ²). Indeed, uniformly on I,

    f/Dδ = (f/2)[1+4sδ+(10s²+2)δ²]+O(δ³).

Putting s(δ) into this expansion gives L/ε⁴ = 1/4 + δ + (25/8)δ² + O(δ³). Substituting into t_min = L/(N+L) yields

    t_min/ε⁴ = 1/4 + √ε + (21/8)ε + O(ε^{3/2}).

At ε=0.01 the stationary polynomial (a nonzero constant multiple of f′D−fD′) is

    2s⁶−60s⁵+598s⁴−1960s³−399s²+1990s−99.

Exact Sturm counting gives one root in [1/2,4/3], which contains I. The root is about 1.0269465197362784. The script uses a rounded numerical estimate *only to nominate rational endpoints*, then verifies both endpoints independently. For the upper endpoint, the rational polynomial H(s)=λDδ(s)−ε⁴ f(s) has no root on [1/2,4/3] and is positive at 1. For the lower endpoint, an explicit rational s in I makes H(s)<0. The resulting certified bracket is

    385343697978674562220430 / 10³² < t_min < 385343697978674562220431 / 10³² .

## 4. Certified Shannon entropy comparison

Write h₀ = 1+ln π, and use the rational upper endpoint above as t_safe. The following bounds are deliberately rounded *outwards*. Units are nats.

| ε = 0.01 | lower bound on h(Wρ)−h₀ | upper bound |
| --- | ---: | ---: |
| t_safe just above threshold | −6.41620520 × 10⁻⁷ | −6.41620509 × 10⁻⁷ |
| reference t=ε⁴ | −6.16781682 × 10⁻⁷ | −6.16781671 × 10⁻⁷ |

The intervals are disjoint; the improved deviation from the vacuum value is about 4.03% larger **at this ε and relative to this specific recipe**. The absolute difference is small. No quadrature, photon cutoff beyond the exact support, or finite phase-space sampling enters these bounds.

**How the error bar is obtained.** Use shifted Gaussian g_a=exp(−(x−a)²−p²)/π with a=2√ε. Let P=Wρ/W₀, U=Wρ/g_a−1, and Δ=h(Wρ)−h₀. Writing the relative entropy as D_KL=E_g[(1+U)ln(1+U)−U] yields

    Δ = 2⟨n⟩ − 2a⟨x⟩ + a² − D_KL .

Here E_W[R]=2⟨n⟩+1; the two moments on the right are exactly evaluable with the physical density and its Wigner polynomial. For u≥−1 let Φ(u)=(1+u)ln(1+u)−u with its continuous endpoint. For odd K≥3,

    0 ≤ Φ(u) − Σ_{j=2}^K (−1)^j u^j/[j(j−1)] ≤ u^{K+1}/K .

This follows from Φ(u)=u² ∫₀¹(1−v)/(1+vu) dv using the finite geometric series with remainder and (1−v)/(1+vu) ≤ 1. Consequently a polynomial in the first K moments of U and the (K+1)-st even moment gives a *two-sided* bound on D_KL everywhere, including points where the density vanishes. We used K=13.

After binomial expansion, E_g[U^k] is a finite sum of terms E_g[(1+U)^j]. For j≥1 completion of the square gives the latter as

    exp[j(j−1)a²] E[P(X,Y)^j],
    X ~ N(−(j−1)a,1/2), Y ~ N(0,1/2), independent.

All polynomial moments are rational at this test point. The only transcendental factor is exp(z), z≥0; the sum through degree 150 bounds it below, and the remaining tail is at most (z¹⁵¹/151!)/(1−z/152) when z<152. The script preserves rational endpoints through all arithmetic, including signed linear combinations. Printed decimals are for convenience; it also checks the outward-rounded bounds above by exact rational inequalities. A separate, unshifted calculation at ε=10⁻⁴ is included as a second parameter check.

## 5. Why the lower boundary is also the unique entropy minimizer along this line

For each 0<ε≤0.01, the set of t in [0,1] with Wρ(t)≥0 everywhere is an intersection of closed linear inequalities, hence a closed interval [t_min,t_max]. We first show 1/4 ≤ t_max < 1/2. At t=1/4 the shifted annulus where A<0 remains positive: B>0 there, and A+λB only increases relative to the original reference t=ε⁴. Where B<0, we have R<2 and B≥−1. Then q≥(1−√(εR))²>(1−0.15)², so q−ε>0.7, A>0.48 and N<1.021. Therefore Wρ/W₀ ≥ (3/4)(0.48)/1.021 − 1/4 > 0. Where A and B are both nonnegative there is nothing to prove. Conversely at (x,p)=(−1,0) one has B=−1 and A=(1−2√ε)²−ε²/2<1<N, excluding every t≥1/2.

The overlap squared between |φ⟩ and |2⟩ is ε²/(2N). Thus at t_max,

    Tr(ρ²) = (1−t)² + t² + 2t(1−t)ε²/(2N)
            ≤ 5/8 + ε²/4 < 2/exp(1).

Using the standard normalization ∫W² = Tr(ρ²)/(2π) and Jensen's inequality under probability density W gives h(W)≥−ln∫W². It follows that the upper endpoint has entropy **strictly above** h₀. At ε=0.01 the certified rational interior weight has entropy below h₀ by §4; for all sufficiently small ε the same holds for the reference ε⁴ by [1]. In either case, concavity of Shannon entropy on the full interval forces the lower endpoint to have strictly smaller entropy than the upper endpoint. The chord joining the two endpoint entropies then lies strictly above h(t_min) at every other point. This proves uniqueness *along this line*. At ε=0.01, in particular, the optimal entropy is at most the certified safe-point upper bound; the original table certified the rational point; the [uniform certificate addendum](UNIFORM_CERTIFICATE.md) also bounds its difference from the algebraic endpoint by 4 × 10⁻³⁰ nats.

## 6. Reproduce and boundaries of interpretation

From the same directory as these files, with Python 3 and SymPy (tested on 1.14.0), run:

    python check.py
    python shifted.py

The scripts have no network, data-download or GPU requirement. check.py reproduces rational global-positivity certificates and a second entropy check. shifted.py certifies the main table with rational inequalities. certificate-output.txt captures a reference run. A useful next test is to vary the pure input coefficients or change the compensating state, and to compare against the previously reported best witnesses instead of just the fixed recipe studied here. The theorem about a single segment does not establish the full three-level optimum.

## Related sources

1. Z. Van Herstraeten, N. J. Cerf, U. Chabaud, [Wigner-positive quantum states can have lower entropy than the vacuum, Appendix C](https://arxiv.org/html/2609.24670v1#A3). Source of the optical state, Wigner polynomial, sufficient weight and original counterexample. The original family is not introduced here.
2. [Open Quantum Problems F16](https://openquantumproblems.com/p/F16). The global Shannon minimum is open. Comparisons above are within a single mixing line, not against all known witnesses.
3. Nistal, [An explicit mode-independent gap above the purity bound for Wigner entropy (unpublished manuscript)](https://github.com/n1stal/conjecture-lab/blob/952df286518bed32284afa226f1fffac3f3e5a40/papers/f16-wigner-entropy/strengthened-v2/paper.tex). This concerns a universal *lower* bound, a different direction from our comparison. We have not revalidated its proof.
4. Kim, [Beam-splitter Wigner–Rényi conjecture for orders below 1/2 (unpublished manuscript)](https://github.com/ybkim95/oqp-f16-beamsplitter-renyi/blob/6c5b2850b5da80c84f6c2d465cd2870618966c42/OQP_F16_SUBMISSION_MANUSCRIPT.md). This concerns a distinct state class and entropy orders, not the present single-mode Shannon test.


## 7. Independent literature and certificate check (23 December 2026)

A second AI-assisted review checked the state formulas against [1], the positivity argument, the global entropy remainder and endpoint purity argument, and reran both rational certificates. No flaw was identified in those scoped statements. However, the general strategy is not new: He, [Wigner entropy below vacuum: physical counterexamples and stability limits, arXiv:2609.13312v2, §3 and Appendix C.1](https://arxiv.org/html/2609.13312v2), already maximizes the negativity repair demand for another mixing family, uses exact polynomial certificates and entropy concavity to reduce the mixing weight, and reports a numerical Shannon deficit of about 1.50014 × 10⁻⁶ nats. In [1], Fig. 1 independently reports a numerical deficit of approximately 4 × 10⁻⁵ for a different state; even that is not a claim about the optimum. Our certified 6.4162 × 10⁻⁷ deficit is smaller than both. The contribution here is only the exact threshold and certified within-line refinement for the specified three-level family; we do not claim a new general repair method, improved global upper bound, or solution to F16.

The [uniform certificate and reproduction script](UNIFORM_CERTIFICATE.md) also prove the full parameter interval result, ruling out a missing finite-ε range; see the addendum for the sharper prior-art comparison.
