# A uniform coherent-boundary gap and compact superlevels at bounded stellar rank
Private F19 auxiliary proof, 2026-12-24. **Not** an unrestricted upper bound on the original S, nor an exclusion of interior soft stationary states. No numerical evidence is used below.

Use dμ=d²z/π, A=e^{-|z|²/2}F, p=|A|, M=∫p², H=∫p/2, T=H². In the natural midpoint chart, K(m)=∫p(m+b)p(m-b)dμ(b), w(m)=πW(√2 m), I=∫w²/K, D=T−M. The real auxiliary quotient is C=(I−M/3)/D, D>0. Standard prior identities in these project notes: |w|≤K, ∫K=T, and D≥0 with equality exactly at coherent states. All M,T,I are quadratic under common scalar and invariant under physical Weyl displacements, photon rotations and global phase. Ordinary function translation F(z+a) is NOT Weyl displacement.

**Theorem A.** Consider all pure states F(z)=exp(αz²+βz+γ)P(z) with |α|<1/2 and 0≤deg P≤N fixed. For EVERY sequence of noncoherent such states with D/M→0:
* limsup C≤5/27 if N≥1; this is sharp even at exact degree N;
* C→1/27 for N=0.
No separation, conditioning, or multiplicity lower bounds on the roots are assumed.

**Theorem B.** On the same bounded-degree class, normalize to M=1. As the squeezing r of its Gaussian factor tends to +∞, C→0 in absolute value, uniformly over the finite core and over all displacements. For any fixed η>5/27, the entire C≥η superlevel set modulo Weyl displacements is compact and stays uniformly away from D=0. This is not just a compactness statement about maximizing sequences.

**Corollary C (ordinary tilt test).** For any fixed unsqueezed nonconstant polynomial P, a↦C(P(z+a)) is real analytic everywhere on R², and tends to 1/27 as |a|→∞, uniformly in arg a at this fixed P. For any η>1/27, the set of ordinary translations which are genuine soft stationary points with C≥η is bounded. Each straight line meets this set in finitely many points (uniform finite bound over lines for the fixed P). No exclusion of isolated interior stationary points, curved stationary sets, or unbounded stellar rank follows from this.

## A1. Canonical near-coherent coordinates; uniform finite tangent order

Use the coherent boundary compactness lemma from UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md, §1: if H is normalized to one and M→1, strong H convergence to vacuum holds after displacement and phase. Alternatively, in fixed degree only, Theorem B's high-squeeze estimate below needs just T and M, not C. It bounds r for any sequence with D/M→0. Thus compactness of the unit sphere of cores, bounded squeeze and rotations, continuity in H and its equality characterization give a convergent coherent state modulo displacement. These arguments establish convergence, not just closeness of unnormalized masses.

Center each state at its maximum of p, normalize the value to F(0)=1, choose phase accordingly; then F'(0)=0. More explicitly, after the first displacement p converges uniformly to the vacuum amplitude because point evaluations satisfy sup|A_h|≤||h||_Hilbert≤H(h). All its maximum points tend to 0 (strict gap outside every vacuum ball). Unit displacement to the new peak and division by F(0) preserve convergence by strong continuity. Maxima exist as continuous coherent amplitudes vanish at infinity. Now F_n→1 locally uniformly including derivatives (Hilbert reproduction/Cauchy). By Hurwitz, every root escapes each fixed disk. Passing to a subsequence of fixed degree k≤N, write exactly
  F(z)=exp(αz²−p₁z)∏_{j=1}^k(1+u_j z),   p_ℓ=∑_j u_j^ℓ.
Indeed F(0)=1, F'(0)=0; u_j are minus inverse zeros, so q=max|u_j|→0. The z² Taylor coefficient v=α−p₂/2 tends to zero, hence α→0. This step does not fix the individual root ratios as the limit runs.

For k≥1 there is c_k>0 with
  max_{3≤ℓ≤k+2}|p_ℓ|/q^ℓ≥c_k.
Proof: rescale all u_j/q to the closed unit disk, max modulus one. Simultaneous vanishing is impossible: if distinct NONzero values are b_1,…,b_s with multiplicities n_i, the equations ℓ=3,…,s+2 are the invertible Vandermonde matrix in b_i on the vector n_i b_i³, which cannot be zero. Compactness gives the stated strict minimum. This proof includes vanishing rescaled values and collisions. Define
  t=max(|v|,|p₃|,…,|p_{k+2}|),   ρ=max(q,√|v|).
For small ρ, c'_k ρ^{k+2}≤t≤C_kρ². Also |α|≤C_kρ² and |p₁|≤kρ. For k=0 use t=|α|, ρ=√t and all sums empty.

The finite tangent polynomial
  g(z)=t^{-1}[v z² + ∑_{ℓ=3}^{k+2} (−1)^{ℓ−1}p_ℓ z^ℓ/ℓ]
has uniformly bounded coefficients and at least one coefficient of modulus ≥1/(k+2), independently of root configuration. For all |z|≤3R, with R=L sqrt(log(1/ρ)) and L a sufficiently large k-dependent constant,
  F(z)−1=t g(z)+O_k(q^{k+3}(1+R)^{k+3}+t²(1+R)^{2(k+2)}).
This follows by the absolutely convergent log(1+u_j z) Taylor series and then exponentiation (for k=0 just expand exp(αz²)). In particular (F−1)/t−g=o(1) uniformly there, even after multiplication by any fixed power of (1+R). Off this disk the GLOBAL majorant
  |F(z)|≤(1+ρ|z|)^k exp(C_kρ²|z|²+kρ|z|)
holds. These estimates exclude hidden tails at orders comparable to t², which cannot be inferred from local uniform convergence alone.

## A2. Integrated quadratic expansion and the sharp coefficient

Write g=∑ g_j z^j/√(j!), j=2,…,k+2, g_j depending on sequence index. Then, with remainders uniform along the above sequences,
  M=1+t²∑ |g_j|² +o(t²),
  T=1+t²∑ 2^{j-1}|g_j|² +o(t²),
  I=1/3+t²∑ i_j|g_j|² +o(t²),
  i_j=[2(2^j−1)²+2−(4^j+(−2)^j)/2]/3^{j+1}.
For clarity on the approximation when t is anomalously small: the ordinary holomorphic first variation at vacuum integrates to zero for every h=F−1 here, as h(0)=0. This follows by rotational averaging, or from radial first-order weights. **Keep the whole exact h in the linear terms**, not just tg (a small linear remainder need not be o(t²) pointwise).

Here are explicit estimates ensuring the second expansion can be used under the integrals. In cylindrical coordinates (m,b) the absolute pair amplitude after factoring out e^{-|m|²} is bounded by e^{-|b|²} times a polynomial in (1+ρ|m|+ρ|b|) times exp(C_kρ²(|m|²+|b|²)+C_kρ(|m|+|b|)). Thus discarded |m|>R contributions to M,T and I are O_k(e^{-R²/4}) using |w|≤K; the same holds for full quadratic/linear coefficient tails with the Gaussian fixed vacuum weights and the factors |h| etc. For |m|≤R, discarding |b|>R costs O_k(e^{-R²/4}) in the relative K/K₀,w/K₀ with K₀=e^{-|m|²}, uniformly. Take e.g. L²>40(k+3), so these errors are o(t²). On the remaining disk |h|=O_k(t(1+R)^{k+2}) and K/K₀≥1/2 by the analytic product submean K≥K₀|F(m)|². The normalized w/K₀ is the same Gaussian b-average multiplied by a unit fixed vacuum phase, with the holomorphic factors F(m+b)conj F(m−b) instead of absolute products. Hence Taylor of |1+h| and Taylor of (w/K₀)²/(K/K₀) through order two have integrated errors O_k(t³(1+R)^{B_k}+e^{-R²/4})=o(t²). Expanding on the truncated domain or expanding full linear forms and restoring their tails therefore agrees. Quadratic terms can uniformly replace h/t by g using A1 and polynomial-log bounds. These arguments apply also to the one-body M and H expansions, with T=H².

The fixed finite polynomial direction coefficient i_j is obtained by ordinary Gaussian moments in SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md §2 (also UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md (4)). Radial averaging diagonalizes all the quadratic forms, killing both unequal monomial pairs and unbalanced holomorphic products. As an independent normalization check, for F=1+εz², real ε, x=|m|²:
 w/w₀=1+8ε Re(m²)+ε²(16x²−16x+2),  K₀=e^{-x}, w₀=e^{-2x};
 K/K₀=1+2ε Re(m²)+ε² k₂+o(ε²), with angular mean k₂=x²+2.
Indeed the last mean equals 1/2(x²+4x+2)+1/2(x²−4x+2) by taking the circular b-Gaussian moments of the endpoint modulus expansion. The w²/K angular coefficient is e^{-3x}(49x²−32x+2); its integral is 20/27. Thus M=1+2ε², T=1+4ε²+o(ε²), giving C→1/27 independently of any polynomial-mode table.

As D/t²≥const_k>0 in the limit, C equals a convex combination of
  R_j=(i_j−1/3)/(2^{j-1}−1),   j=2,…,k+2,
plus o(1); its weights are proportional to (2^{j-1}−1)|g_j|². R₂=1/27, R₃=5/27, R₄=235/1701 <5/27. For j≥5, i_j≤(4/3)^j/2 directly from the explicit numerator, so R_j≤(2/3)^j/(1−2^{1−j})≤(2/3)^5/(1−1/16)<5/27. For any N≥1, F_u(z)=exp(Nu²z²/2−Nu z)(1+u z)^N, real nonzero u→0, has exact degree N, |α|<1/2, and leading tangent N u³ z³/3 (v=0). It tends to the vacuum strongly by the Gaussian bound, and the same Taylor proof without recentering already applies since F(0)=1 and F'(0)=0. Therefore C→5/27. At rank zero the only centered nontrivial tangent is z². This proves A and its sharpness.

## B. High squeeze and compact superlevels, uniformly in the core

Every such unit state is D S(r) U ψ for a unit ψ in V_N=span of number states 0,…,N and rotations U before/after S. In fact the Gaussian unitary carrying the vacuum to the Gaussian prefactor maps z^j to that same prefactor times a polynomial of exact degree j (conjugating the creation operator gives linear creation/annihilation plus a constant, with nonzero leading multiplier). These triangular polynomials span all degrees ≤N. Rotation preserves V_N. This representation needs no uniform bounds on the root locations of P.

On the compact unit sphere of V_N, let B_N=sup ∫|w_ψ| dμ<∞ (finite Hermite/Wigner basis of polynomials times a Gaussian). This L¹ integral is invariant under symplectic squeezing, translation and rotation by Wigner covariance, so I≤∫|w|≤B_N. Conversely let L_N=sup_{ψ∈V_N,||ψ||=1}||ψ||_∞<∞ in the physical position coordinate, and let L₀' be the common position L¹ norm of coherent packets. Take the orientation in which squeezing stretches position: the physical wave amplitude is e^{-r/2}ψ(e^{-r}x). Since the peak of the coherent transform is invariant under outer Weyl displacement and rotations, Cauchy in the L∞/L¹ pairing gives sup_z p(z)≤L_N L₀' e^{-r/2}. From 1=∫p²≤2H sup p we get T≥e^r/[4(L_NL₀')²]. Hence |C|≤(B_N+1/3)/(e^r/[4(L_NL₀')²]−1) when the denominator is positive.

At bounded r, modulo the outer D, the parameters (ψ,r,angles) range over a compact set. Along convergent parameters the Bargmann functions are Gaussians times bounded-degree polynomials with uniformly bounded coefficients and uniformly subcritical quadratic exponential coefficient. Fields M,T,I are therefore continuous by dominated convergence (K>0, |w|≤K and the uniform Gaussian pair majorant). Any boundary of the C≥η level set at D=0 is impossible by A and η>5/27. Compactness and the uniform gap in D follow. This proves B.

## C. Ordinary polynomial translations, all multiplicities

For fixed monic P of degree d≥1 and |a| large choose x solving bar(x)=−P'(a−x)/P(a−x). The conjugate RHS maps a disk of radius O_d(1/|a|) to itself and is a contraction there, since the derivative of the log derivative is −∑(a−x−r_i)^{-2}=O_d(|a|^{-2}). Thus after a physical Weyl displacement and constant normalization the translated polynomial is represented by exp(−p₁z)∏(1+u_i z), u_i=(a−x−r_i)^{-1}. Uniformly in arg a, v=−p₂/2=−d/(2a²)+O_P(|a|^{-3}); all higher p_j=O_d(|a|^{-j}). Thus the A2 calculation gives 1/27; the leading tangent after coherent recentering is always quadratic in this regime.

For analyticity, the exact ordinary tilt identities (see AUXILIARY_SHIFTED_PARITY_GRAM_AND_ANALYTIC_TILT_MOMENTS.md after (1)) imply
  I(P(·+a))=e^{-2|a|²}∫ e^{2a·n} w_P(n−a/2)²/K_P(n)dμ(n);
  M(P(·+a))=e^{−|a|²}∫e^{2a·n}p_P(n)²dμ(n), and the analogous T with K_P.
No reciprocal modulus is differentiated. Since P is monic, the b^{2d} coefficient of P(n+b)P(n−b) is (−1)^d: its circular mean absolute value at |b|=r is at least r^{2d} by the Fourier coefficient inequality. Thus K_P(n)≥d!e^{−|n|²}, uniformly in n. Also w_P(n) is e^{-2|n|²} times a finite polynomial in Re n,Im n. The numerator integrands admit entire complexifications in the two components a_x,a_y, dominated on compact complex parameter sets by polynomial-Gaussian bounds; M and T admit the same continuation. There is never a real zero of D (nonconstant polynomial cannot be coherent), so C is real analytic on the plane.

If a line contains a point with C≥η>1/27, its analytic restriction is nonconstant, by the common radial limit. The derivative restricted to this line has finitely many zeros in the compact superlevel set, and full stationary points are among these. For a uniform finite bound over lines of one fixed shape, argue by contradiction. Infinitely increasing counts on a bounded disk give, after subsequences, a limiting line and a point at which arbitrarily many such points on a line collapse (successive interval subdivisions). Iterated Rolle then shows every positive-order derivative of C along the limiting direction is zero at that point, where C≥η. Analyticity would force that line restriction constant, contrary to its far limit. This does not rule out isolated interior points or closed curves of stationary points. By ordinary Fubini over relative root positions, the set of supercritical stationary candidates has Lebesgue measure zero on each finite root-multiplicity stratum: for each fixed shape every line in its translation plane meets the candidates only finitely, and the translation and shape parameterization is smooth away from collisions (or use ordinary ordered root coordinates). Genericity is NOT a proof of exclusion for an actual optimizer.

**Remaining issue:** even at fixed nonzero stellar rank a physical noncoherent interior stationary point may survive; the results do not supply an all-rank uniform gap, classify such points, or prove the original bound S=1. No public submission.
