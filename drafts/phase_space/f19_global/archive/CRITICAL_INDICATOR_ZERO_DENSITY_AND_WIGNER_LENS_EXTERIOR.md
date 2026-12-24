# Complete regular growth of an exp-type extremizer; stellar lens confinement of Wigner negativity

F19 independent research note, 23 December 2026. The first section is conditional on a global J/H² maximum. The geometric sections apply to every pure state whose Bargmann entire function has finite exponential type, regardless of F19. They do not by themselves disqualify a nondegenerate indicator or prove S=1.

## A. Exact, not just limsup, macroscopic stellar distribution

Use F_phys(x+ip)=F((x+ip)/√2), fixing orientations so |A_f|=exp(−|r|²/4)|F_phys|. Assume finite exponential type at an actual ambient maximizer f. By ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md and EXACT_INDICATOR_SUPPORT_AND_CRITICAL_TRANSFER_AUDIT.md the indicator is the support h_K of a compact convex set; |F_phys(z)|≤C exp(h_K(z)); and for each fixed z≠0,
    (2R)^{-1} log ∫ exp(−|w|²/2) |F_phys(Rz+w)|² d²w → h_K(z).
This uses the actual limit of the critical quadrature slope, not merely its limsup; apply the direction e=z/|z| at parameter R|z|.

Then u_R(z)=R^{-1}log|F_phys(Rz)| converges to h_K in L¹_loc on C as R→∞ (the subharmonic form of completely regular growth). Indeed u_R are subharmonic, locally uniformly bounded above. Fix any sequence R_j→∞. In the Gaussian integral at any fixed z≠0, the contribution from |w|>R_j^{3/4} is bounded by C exp[2R_j h_K(z)−c R_j^{3/2}] using the globally Lipschitz support h_K. There exist w_j of size o(R_j) with u_Rj(z+w_j/R_j)≥h_K(z)−o(1), by comparing a supremum against the remaining finite Gaussian mass. This prevents convergence to −∞ uniformly on compact sets. Subharmonic compactness gives a subsequential L¹_loc limit u with its upper-semicontinuous representative; the local Hartogs upper lemma gives u(z)≥limsup u_Rj(z+w_j/R_j)≥h_K(z). This holds on the very same L¹-convergent subsequence for every fixed z≠0 (the sample point w_j may depend on z); no diagonal selection over uncountably many directions is needed. The upper envelope gives u≤h_K everywhere, and equality at 0 follows by subharmonicity/upper semicontinuity. Since every subsequence has this same limit, the claim follows.

Applying the distributional Laplacian and counting multiplicity gives vague convergence of stellar zero measures:
    R^{-1} Σ_{F_phys(ζ)=0} δ_{ζ/R} → (2π)^{-1} Δ h_K.
Writing h(θ)=h_K(cosθ,sinθ), the limiting measure off the origin in polar coordinates is (2π)^{-1} dr [h+h''](dθ). There is no delta at the origin by homogeneity and local Lipschitz continuity. Continuity radii of disks include every positive radius; hence n(R)/R→(2π)^{-1}∫h(θ)dθ=Per(K)/(2π), where the standard convex perimeter assigns twice its length to a segment. In angular sectors having no atom at the bounding angles one also gets their exact limiting proportion. If K is a polygon, its face outward normals carry atoms of weights equal to the corresponding side lengths in h+h''; elsewhere sector densities vanish. This excludes maximality for exp-type states with a nontrivial indicator whose actual zeros have different angular or radial asymptotics. Use the indicated chart for the numerical perimeter formula.

## B. A signed geometric statement requiring NO optimality or regular growth

Now use the lab chart of the anti-Wick formula. Let F be ANY nonzero entire function of finite exponential type. It automatically defines a finite-H Bargmann state. In the lab argument evaluating W at a physical center r uses z=√2(x+ip) (orientation may be conjugated). The sign of W is the sign of the real function
    S_F(z)=∫ exp(−|w|²) F(z+w) conjugate(F(z−w)) d²w/π.
This is the coherent-pair anti-Wick/Wigner kernel; substituting coherent exponentials gives exp(−λ conjugate(μ)), fixing the minus sign. It equals the absolutely convergent expansion ∑(-1)^k |F^{(k)}(z)|²/k!, from holomorphic Taylor, exponential type and circular integration. Exponential type also implies n_F(t)=O_F(1+t) by Jensen, after removing the finite zero at zero or first translating the center.

For s not a root define η(s)=Σ_ζ |s−ζ|^{-2}, m(s)=F′(s)/F(s), and set η=∞ at roots. For finitely or infinitely many roots, the sum converges since n_F(t)=O(t). Hadamard's genus-at-most-one product for the *translated* function gives
    P_s(w):=F(s+w)/[F(s)exp(m(s)w)] = Π_ζ E₁(w/(ζ−s)),  E₁(v)=(1−v)e^v.
The exponential factor in the product is exactly determined by the value and logarithmic derivative at 0. From log(1−2Re v+|v|²)≤−2Re v+|v|² one gets |E₁(v)|≤exp(|v|²/2). Its derivative −v e^v gives |E₁(v)−1|≤|v|² exp(|v|)/2. Telescoping finite products and passing to the locally uniform limit prove
    |P_s(w)|≤exp(η|w|²/2),
    |P_s(w)−1|≤(sqrt(e)/2)η|w|² exp(η|w|²).
For the second inequality first use |w|√η≥max|w/(ζ−s)|, then √η|w|≤1/2+η|w|²/2. If η≤0.1,
    |E[P_s(w)conjugate(P_s(−w))]−1|
       ≤ sqrt(e)η/(1−2η)² < 0.26,           w of law exp(−|w|²)d²w/π.
The expectation is real by w↔−w. This is a strict positive margin for every constellation satisfying the local inverse-square budget.

For a complex b, the exact shift identity is
    S_{exp(bu)P(u)}(s') = exp(2Re(bs')−|b|²) S_P(s'−conjugate(b)).
One justification is to apply exp(−∂_u∂_v) to exp(bu+conjugate(b)v)P(u)P#(v) and note that all constant-coefficient derivatives commute; Taylor translation is valid for exponential type. Equivalently shift the two real contours in the Gaussian integral for exp((bw−conjugate(bw)))P(s'+w)P#(bar s'−bar w); exponential-type integrability justifies the fixed shifts and yields the same factor. Therefore at s with η(s)≤0.1 the ACTUAL Wigner field at z=s+conjugate(m(s)) is strictly positive:
    S_F(s+conjugate(m(s)))=|F(s)|² exp(|m(s)|²) S_{P_s}(0)>0.        (*)
The potentially large logarithmic slope is shifted exactly, not discarded or paid for by a loose modulation estimate.

## C. The good images cover almost the whole plane quantitatively

Let G={s:η(s)≤c}, c=1/10. For s,t∈G the GENUS-ONE DIFFERENCE IDENTITY (the constant logarithmic derivative of the prefactor cancels)
    m(s)−m(t)=(t−s) Σ_ζ [(s−ζ)(t−ζ)]^{-1}
gives |m(s)−m(t)|≤c|s−t| by Cauchy-Schwarz. This is global Lipschitz continuity ON G, even if the line segment from s to t crosses roots. By Kirszbraun's Hilbert-space extension theorem there is a c-Lipschitz map M:C→C equal to m on G. Alternatively the elementary coordinatewise real McShane extensions with Lipschitz constant √2 c<1 suffice and only change the immaterial distortion. The map L(s)=s+conjugate(M(s)) is globally bi-Lipschitz with constants 1±c and is onto: solve s=z−conjugate(M(s)) by the contraction principle. Equation (*) yields
    {z : S_F(z)≤0} ⊂ L(C\G).
Although the extension away from G is not canonical, its choice has no effect on the certified positivity of the good images.

Finally |D_R\G|=O_F(R log(2+R)), R≥2. To see this, remove the union of unit disks around roots of modulus ≤2R+2, of area O_F(R). Each such root contributes at most O(log(2+R)) to the integral of its inverse square over D_R minus those disks. Roots with |ζ|>2R+2 contribute pointwise O_F(1/R) there by dyadic summation of n_F(t)≤C(1+t). Markov at c gives the stated bad-area estimate. In particular G is nonempty. The bi-Lipschitz preimage of a radius-R disk about 0 lies in a fixed radius-O_F(R+1) disk and the map increases area at most (1+c)². Consequently
    Area{z∈D_R : W_f(physical(z))≤0} = O_F(R log(2+R)).
The same order holds on growing annuli and in the physical chart by scaling. Thus a nonzero positive areal density of remote negative signs is impossible for any exp-type pure state. Thin infinite negative strips and repeated local ovals are consistent; neither this unconditional geometric theorem nor the limiting stellar density proves the all-mode constant 1 or exterior positivity.

Tools used in the argument are classical: Hadamard factorization, Jensen, compactness/Hartogs lemma for subharmonic functions, and Kirszbraun (optional). The primary F19 setup and anti-Wick normalization are documented in the adjacent archived derivations.