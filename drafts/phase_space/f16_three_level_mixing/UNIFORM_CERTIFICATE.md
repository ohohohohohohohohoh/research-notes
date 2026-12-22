# Uniform entropy certificate for the three-level mixing line

**Wenrui Ma · AI-assisted working note, 23 December 2026.** Theory only. This addendum concerns the particular optical states defined in [the accompanying note](README.md), not arbitrary three-level states.

For every real (0<ε≤1/100), the original state of Van Herstraeten, Cerf and Chabaud with two-photon mixing fraction (t=ε⁴) obeys

    h(W) − h(vacuum) < −(49/100) ε³.

Their [Appendix C](https://arxiv.org/html/2609.24670v1#A3) already proves strict positivity throughout this range and the sharper **asymptotic coefficient** 2/3 as ε→0. The point here is a uniform finite-interval certificate with an explicit coefficient. Combined with the upper endpoint estimate in §5 of our [working note](README.md), it closes a quantifier gap: **for every ε in (0,0.01], the least Wigner-positive mixing weight is also the unique entropy minimizer on that entire feasible line.** This does not optimize ε or other entries of the density matrix.

### Certificate

Use R=x²+y², W₀=exp(−R)/π, N=1+2ε+ε²/2, P=W/W₀ from §1, and let g be W₀ translated by a=2√ε along x. Let v=W/g. Since W and g are normalized, E_g v=1. The global inequality

    (1+u) ln(1+u) − u ≥ u²/2 − u³/6     (u≥−1)

implies D(W||g)≥M₂−M₃/6−5/6, with Mⱼ=E_g[vʲ]. This inequality was also used by [He, Appendix B.1, Eq. (62)](https://arxiv.org/html/2609.13312v2#A2.SS1). The relative entropy identity gives

    h(W)−h(W₀) ≤ L − M₂ + M₃/6 + 5/6,
    L=4ε+4t+(1−t)(−4ε−6ε²)/N.

Indeed E_W x=(1−t)2√ε(1+ε)/N and E_W R=1+2⟨n⟩. Completing the Gaussian square gives Mⱼ=exp(4j(j−1)ε)bⱼ(ε)/Nʲ. Here bⱼ is the expectation of (NP)ʲ in independent Cartesian normal variables of variances 1/2 centered at (−(j−1)a,0). It is a polynomial with rational coefficients in ε by reflection symmetry; b₂,b₃>0 because the state is Wigner-positive.

In the upper bound for the entropy use the degree-five Taylor lower polynomial for exp(8ε), and the degree-five Taylor polynomial plus (24ε)⁶ / [6! (1−0.24/7)] for exp(24ε). The latter bounds the entire positive tail by a geometric series. Call the resulting rational upper bound U. The file [uniform_certificate.py](uniform_certificate.py) computes exactly P₂₄=−N³U/ε³; all would-be poles cancel. It verifies that P₂₄ has degree 24 and P₂₄(0)=2/3. On [0,1/100] its 25 Bernstein coefficients are bounded below by 0.52717 (displayed number rounded down); the final executable inequality uses exact fractions and compares all coefficients with (49/100)N(1/100)³. Since the Bernstein basis is a nonnegative partition of unity and N increases, the claimed uniform entropy bound follows. Run `python uniform_certificate.py` with Python 3 and SymPy; no input files, network requests or GPU are used.

### Corollary: entropy at the actual algebraic boundary

At ε=0.01 let s denote the upper rational bracket endpoint and m=t_min. Both are mixing weights; the bracket width is 10⁻³². At z=1/4 the Wigner density is also positive. Express W_s=(1−λ)W_m+λW_z, where λ=(s−m)/(z−m)<5×10⁻³². Shannon's mixture upper bound follows by adding and then discarding a binary label: h(W_s)≤(1−λ)h(W_m)+λh(W_z)+H₂(λ). Every state in the sector has mean photon number at most 2, so its positive Wigner density has E[R]≤5; the centered isotropic Gaussian maximum-entropy bound gives h(W_z)≤h₀+ln 5. The rational certificate gives h(W_s)>h₀−10⁻⁶. Using H₂(λ)≤λ ln(e/λ) and the endpoint minimization above yields

    0 ≤ h(W_s)−h(W_m) < 4 × 10⁻³⁰ nats.

Hence the outward-rounded interval [−6.41620520, −6.41620509]×10⁻⁷ relative to vacuum also encloses h(W_m) at ε=0.01 (the raw rational endpoint margins in `shifted.py` exceed 4×10⁻³⁰). An independently formulated, non-rigorous 2D Gauss–Hermite check at 20, 40 and 80 nodes per axis gives about −6.41620510×10⁻⁷ at this boundary and −6.16781673×10⁻⁷ at the reference weight. Quadrature is only a diagnostic; it does not certify positivity in the far tail.

### Prior art and why this is not a submission claiming progress on the global constant

He's [Sections 3 and Appendix C](https://arxiv.org/html/2609.13312v2#A3) already derive a sharp least repair weight as a maximization over the negative tail, use Sturm isolation, and use mixing concavity to transfer an entropy certificate, for a different pure input and a **thermal** repair state. The method of optimizing repair weights is therefore not new. His same paper's Theorem 1, evaluated at |t|=1/200, proves a deficit greater than 1.175×10⁻⁵ in a different vacuum–three-photon state. Van Herstraeten et al. [Fig. 1](https://arxiv.org/html/2609.24670v1#S0.F1) also report a roughly 4×10⁻⁵ numerical deficit for a vacuum–four-photon family. Neither of those is supported in the 0–1–2 sector, but they exclude a global record for our ε=0.01 point. [OQM F16](https://openquantumproblems.com/p/F16) asks for the unrestricted infimum and attainment, or a certified minimum over a whole truncated sector. Optimizing these fixed lines does not meet either target.
