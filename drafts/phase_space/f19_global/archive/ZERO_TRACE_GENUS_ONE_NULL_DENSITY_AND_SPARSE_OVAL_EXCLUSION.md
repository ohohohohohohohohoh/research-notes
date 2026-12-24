# Zero-trace null density and isolated remote oval exclusion
Private F19 note. Conditional on an actual S>1 ambient maximizing state in the zero-trace branch X=N−SD=0. No full sharp result.

## 1. Genus-one deletion and full signed null with no high-multiplicity roots

Use standard Bargmann F, dγ₂=e^{−|z|²/2}d²z/(2π), H=∫|F|dγ₂. Fractional transport (FRACTIONAL_TRANSLATION_ZERO_TRACE_NULL_ROW.md) establishes Mσ(h,F′)=0 for entire finite-H tests h with smaller exponential moments and ∫|h|^(1+q)/|F|^q dγ₂ finite with that smaller exponential budget, for some q>1/3.

Assume finite exponential type of the actual F. Its linear-count criterion gives
    F=e^{az+c} z^m0 ∏ E₁(z/ζ)^mζ,   E₁(w)=(1−w)e^w,
    n(r)=O(1+r),   sup_R|Σ_{0<|ζ|≤R}mζ/ζ|<∞.
The bounded truncated reciprocal sum is from LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md and is optimizer-specific.

Suppose only finitely many roots have multiplicity m≥6. Retain d_m=max(0,floor((m−2)/4)) at every root. For one common q>1/3 sufficiently close to 1/3, d_m(1+q)−mq>−2 for all orders: at q=1/3 this is at least −5/3, and the exceptional set of orders is finite. For R enclosing all exceptional roots delete the complementary orders inside radius R:
    h_R=e^{az+c} z^d_m0 ∏_{0<|ζ|≤R}E₁(z/ζ)^d_mζ ∏_{|ζ|>R} E₁(z/ζ)^mζ.
For every polynomial p, p h_R is admitted. The finitely deleted/partly deleted roots obey the local power condition, and all other tails are controlled by the finite rational and affine-exponential quotient h_R/F, the finite type and the Gaussian weight. Hence Mσ(p h_R,F′)=0.

Uniform limit of tail products: for b=|z| split at 2b. Near logarithms Σmζ log(1+b/|ζ|)=O(1+b) by Stieltjes integration using the linear count. The signed near linear genus-one sum costs O(b) uniformly in R by the bounded truncated reciprocal sums. Far factors have log modulus ≤Cb²/|ζ|², summing to O(1+b). Thus the tail products are uniformly bounded by e^{C(1+|z|)} and converge locally uniformly to one (square reciprocal tail summable). Dominated convergence in H, including every fixed polynomial and linear-exponential weight, gives h_R→e^{a_*z+c_*}P_E(z), where P_E has exactly the retained finite exceptional divisor and the affine exponent absorbs its finite corrections. H-continuity of the polarized Wigner form proves nullity on every polynomial multiple.

Their H-closure is exactly the finite-jet subspace J_E={h: h^(k)(ζ)=0 for mζ≥6 and 0≤k<d_mζ}. To prove inclusion in the other direction approximate by polynomials times the fixed affine exponential (Weyl displacement of dense polynomials), and correct all of the finitely many jets by fixed Hermite interpolation polynomials times that exponential. Evaluations are H-continuous by the Hilbert norm embedding and Bargmann reproduction; the correction coefficients tend to zero. Thus Aσ af, in the weak finite-H pairing, is represented by a **finite combination of coherent derivative jets at the exceptional roots**. If all multiplicities are at most five, J_E is the full space, hence Aσ af=0 on all finite-H tests.

Infinitely many exceptional roots: although full density is unproved, split multiplicities into three balanced residual factors. At each nonzero ζ allocate r_j(ζ)=floor(mζ/3) or ceil(mζ/3), j=1,2,3, summing to mζ. For the three discrepancy sums Σ(r_j−mζ/3)/ζ, averaging over permutations of the permitted next allocation gives mean-zero increments, increasing total squared magnitude by at most 3/|ζ|². Select an allocation no worse than the average. All three sums are bounded by square reciprocal summability. Thus all three residual canonical products have finite type; split origin powers and the affine prefactor to make F=G₁G₂G₃. At q=2/5, each retained exponent obeys (1+q)r_j−qmζ≥mζ/15−7/5>−2. Partial deletions with these retained orders in larger disks converge in H to G_j after an affine factor adjustment (same uniform genus-one estimate, using both original and retained bounded reciprocal sums). The signed null row annihilates all polynomial multiples of all three G_j. No density claim for their combined ideal: they generally share a divisor and Gaussian-space synthesis cannot be presumed purely from entire-function factorization.

## 2. Exact closed adaptive null subspace and a quantitative angle

Let V_m h(u)=〈D(u)m,h〉, dμ=d²u/π, dν=|A_f|dμ/(2H). Map p↦p A_f from weighted L²ν to ordinary L²μ, since ||p A_f||²≤2H||A_f||∞||p||²ν. For nonzero fixed m the range R_m=V_m L² is closed by Weyl/Moyal orthogonality. For a full annihilation null row, with window m₁=Π D(v)* af, the adaptive ratio null space is exactly
    N_v={p∈L²ν : p A_f∈R_m₁}.
Inclusion and closedness follow from the embedding; this inclusion also holds for the restricted fractional domain. Conversely p A_f=V_m₁ h with weighted p has L1 STFT by Cauchy with ∫|A_f|dμ. Since m₁ finite H by localization, STFT synthesis is a Bochner H integral for h. Thus h legitimate in full null-test domain and p admitted, proving equality.

For m₀=Π D(v)* f, proposed probe p₀=V_m₀ g/A_f when admitted, 
    dist_ν(p₀,N_v) ≥ ||g||₂ sqrt(||f||₂²−|〈f,af〉|²/||af||₂²) / sqrt(2H||A_f||∞).
Indeed map differences into unweighted space and minimize over the closed R_m₁. The Moyal tensor isometry makes the unweighted distance the displayed window-angle numerator. Common parity and displacement are unitary. At a noncoherent state af is neither zero nor proportional to f, so this bound is strictly positive. A restricted null span only increases the distance. Therefore a single null-window span cannot approximate the f-window probe to zero, EVEN with full signed null. This does not prevent a sufficiently strong nonzero upper on that distance or further independent null rows.

## 3. Strong Gaussian-small signed gate; rigorous isolated-oval exclusion

In the finite-type zero-trace branch with finitely many high-multiplicity roots, put g=af ≠0. For physical coherent label Y, Mσ is the genuine signed weak Weyl form. Its finite coherent-jet representation from §1 gives
    2 U_g(Y)=2∫_{W_f<0} W(|Y〉,g)(r)dr = 〈g,Y〉−Mσ(|Y〉,g)
with matching complex convention. Both terms on the right are Gaussian-small: finite type of F′ for the first, finite coherent derivative jets for the second. Thus
    |U_g(Y)|≤C(1+|Y|)^D exp(−|Y|²/4+C|Y|).                 (1)
This is a much stronger *unnormalized signed* requirement than the earlier annular o(1) gate.

**Conditional exclusion.** Suppose actual negative components Ω_j=r_j+D_j, |r_j|→∞, satisfy after passing to a subsequence:
- r_j/|r_j| converges. All D_j are contained in a fixed bounded disk and have regular simple closed boundaries given by C⁵ parametrizations converging in C⁵ to an embedded compact C⁵ strictly convex oval D with positive curvature everywhere. Uniform nonzero speed and curvature follow; in particular the two stationary boundary points for the projected limiting carrier are nondegenerate and isolated.
- All other negative regions are separated from r_j by ≥4 sqrt(log|r_j|) for large j.
Then (1) is impossible.

Use physical coherent probe Y_j=2r_j+b, with fixed b chosen below. Displaced parity gives on r=r_j+x a smooth cross-wave envelope of modulus π⁻¹|A_g(2x−b)| and carrier perpendicular to Y_j of frequency proportional to |r_j|. The fixed-b phase and derivatives are smooth and uniformly bounded on the common disk. Apply divergence once on D_j: (i|k_j|)⁻¹ times boundary integral with factor k̂_j·n, plus bulk amplitude derivative term. A second integration by parts makes the latter O(|k_j|⁻²) uniformly. On the boundary use ordinary nondegenerate one-dimensional stationary phase at the two actual projected extrema, and nonstationary IBP on the complement. The C⁵ convergence and curvature/speed lower bounds permit uniform chart cutoffs and uniform o(|k_j|⁻¹/²) boundary remainder. Thus the volume integral has two leading oscillatory terms of order |r_j|⁻³/². Their limiting coefficient magnitudes are proportional to
    |A_g(2x_±−b)|/sqrt(|κ_±|)
where x_± are distinct limiting projected extrema and κ_± their nonzero curvatures.

There exists fixed b with unequal magnitudes: equality for every b would make |A_g(z+d)|=c|A_g(z)| for some nonzero fixed d and c>0. Iterating in both directions contradicts the nonzero coherent amplitude's decay. Fix such b before j→∞; disparity persists by convergence, and reverse triangle gives a positive constant times |r_j|⁻³/² lower regardless of relative phases. The full other-component error is o(|r_j|⁻³/²) since finite type of g bounds the cross envelope by C exp(−|x|²+C|x|), and the integrated tail beyond the given separation radius has this bound. Contradiction to (1).

Linear count, CRG and Wigner regularity by themselves have NOT been shown to give these two oval hypotheses. They permit microscopic crowding, changing local curvature, unbounded components and different separation rates; the macroscopic area theorem is upper-only. This theorem excludes the actual zero-trace finite-type finite-exceptional-root subclass with the stated isolated-oval subsequence even if the raw o(1) annular gate tolerated it. General signed geometry, infinitely many exceptional roots and strict X>0 remain unresolved.
