# Remote phase tangents of actual F19 maxima cannot be tempered

This is a necessary condition on a true ambient maximizer of S=sup J/H², not a proof of S=1. It imposes no stellar-rank, finite expansion, or negative-domain shape hypothesis. It excludes nonzero *rescaled local profiles* at arbitrarily remote sites, even when the remote lobes carry vanishing mass. It does not exclude a lone shallow negative Wigner value.

Use the complex coherent chart z, A_f(z)=F(z)exp(−|z|²/2), dµ=d²z/π, H(f)=½∫|A_f|dµ. Translation by D(a) shifts |A| by a, with the usual magnetic phase. For any nonzero entire G, whether or not it is in Hilbert space, define the bounded complex functional ell_G(h)=½∫overline{A_G}/|A_G| A_h dµ on finite-H test states. Values at zeros are immaterial. Put ρ=2√2/π<1.

**Remote profile theorem.** Let f be an attained F19 maximizer, and suppose for |a_j|→∞ that some arbitrary nonzero complex scalar multiples of the Bargmann functions of D(−a_j)f converge locally uniformly to a nonzero entire G. Then

    S |ell_G(h)| ≤ (2/π) ||W(f,h)||₁ / H(f) ≤ ρ H(h)     for every h.

In particular ∫ exp(−|z|/50)|A_G(z)|dµ(z)=∞. No nonzero finite-H, tempered (polynomial coherent-envelope growth), or subexponentially mass-growing remote pattern can occur this way.

**Proof.** The previously proved optimizer exponential localization supplies the (real) Euler identity for J/H²; equivalently complexify by testing h and ih:
    |∫sgn(W_f) W(f,g)| = S H(f) |ell_f(g)|.
The phase of a nonzero complex scalar only rotates ell and does not affect magnitudes. With g=D(a_j)h, displacement covariance changes the right functional to ell_{D(−a_j)f}(h). Local convergence gives convergence of phases off G's isolated zeros; boundedness and H(h)<∞ give the asserted limit by dominated convergence. On the left, polarization of Weyl covariance expresses W(f,D(a_j)h) as W(f,h) translated by a_j/2, times a linear phase of frequency proportional to a_j and a unit scalar. Rotate by whichever global phase makes the signed integral real. Its magnitude does not exceed the integral of |Re[e^{i phase}W(f,h)]|. For a fixed L¹ complex W(f,h), the average absolute cosine converges to 2/π, uniformly over the global phase, by its absolutely convergent Fourier series and the Riemann–Lebesgue lemma (each coefficient is the L¹ function |W| times a fixed unit phase). Apply the known bilinear bound ||W(f,h)||₁≤√2 H(f)H(h). Only the necessary first Euler identity and standard cross bound are used; there is no assumption about the sign pattern of the translated Wigner function.

**Quantitative dual-norm lemma.** Suppose for some c>0 that w(z)=exp(−c|z|) satisfies ∫w|A_G|dµ<∞. The coherent reproducing projection has kernel K(z,u)=exp(z bar u−|z|²/2−|u|²/2); its absolute value is exp(−|z−u|²/2), with µ-integral 2. It reproduces A_G absolutely under the weighted assumption: complete the square at z and integrate the entire function v↦G(z+v)exp(−bar z v) against the centered radial density exp(−|v|²)/π, whose circle averages equal its value at 0. Define an honest finite-H state h by coherent synthesis h=∫w(u)A_G(u)|u> dµ(u). Then A_h=P(wA_G), and subtracting wP(A_G) gives
    ||A_h−wA_G||₁ ≤ m(c) ||wA_G||₁,
    m(c)=∫exp(−|v|²/2)[exp(c|v|)−1]dµ(v)
        =2c sqrt(π/2) exp(c²/2)[1+erf(c/√2)].
This uses only |w(z)/w(u)−1|≤exp(c|z−u|)−1. Both real part of the phase pairing and H(h) now differ from ½||wA_G||₁ by at most m times that number. Thus ||ell_G||_{H*}≥(1−m)/(1+m). For c=1/50 the elementary erf(x)≤2x/√π gives m<.0511, hence the dual norm exceeds .9027, larger than ρ<.901 as well as ρ/S. This contradicts the remote profile theorem. For subexponential radial mass growth, every c>0 is admissible, so simply letting c decrease to 0 proves dual norm exactly 1. This smooth-weight argument removes any boundary-leakage or disk-selection assumption.

**Local consequence stronger than a tail integral.** Fix c<1/50 with c≥0 and K>1. For each actual maximizer there are finite R,R₀ such that for every |a|>R₀ with |A_f(a)|>0,
    sup_{|v|≤R} exp(−c|v|)|A_f(a+v)| > K |A_f(a)|.
Otherwise take R_j,R₀,j→∞ at points violating the condition. Displace to each point and normalize its Bargmann value at 0 to one. The normalized envelopes on the growing disks are bounded by K exp(c|v|); hence the entire functions have compact-uniform bounds. Montel selection gives a nonzero entire limit (G(0)=1) with the same envelope bound on all of ℂ. Its exponential weighted mass at 1/50 is finite, contradiction. The radii here need not be uniform over all states. In particular distant maxima that dominate ever-larger neighborhoods even by a fixed multiplicative factor are impossible.

**A barrier to proving every infinite-stellar state has such a profile.** The physical unsqueezed even cat F(z)=cosh z has infinitely many Bargmann zeros and Gaussian decay of |A| up to exp(|z|), hence all linear exponential moments. Its negative Wigner set is unbounded by the independent bounded-negativity equivalence (also directly from the two-coherent relative fringes). Yet for any a_j→∞ and any nonzero scalar multiples of its displaced symbols
    G_j(z)=d_j exp(−bar a_j z) cosh(z+a_j),
one has G_j''+2bar a_j G_j'+[(bar a_j)²−1]G_j=0. If a subsequence converges locally, all derivatives converge locally. Divide by (bar a_j)² to get G=0. Thus stronger absolute integrability alone, or a clever choice of radial peaks, cannot force the nonzero local pattern needed above. This counterexample concerns a proposed intermediate compactness implication; it is not an F19 violation and is not asserted to be an actual maximizer. What is missing is an extremality-specific argument for rapidly changing remote phases or another way to control their integrated signs.

Sources for shared inputs: EXTREMIZER_TAILS_INDEPENDENT_AUDIT.md; OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md; BOUNDED_NEGATIVITY_FINITE_STELLAR_AND_COMPLEX_NODAL_CARRIERS.md.