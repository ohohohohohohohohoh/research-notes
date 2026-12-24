# Uniform terminal Wigner excess / area derivative on physical Hilbert-compact classes

24 Dec 2026. Addendum to UNIVERSAL_PHYSICAL_WIGNER_TERMINAL_SIMPLE_STAR_COEFFICIENT_AND_DERIVATIVE.md. Exact sequential enhancement, no all-state F19=1 claim. Let h be a finite-H nonzero pure state, and use the existing B_s, q_n, L(s), Y(s), D(s), M, p and C_f definitions (s is squared Gaussian-instrument attenuation). This note proves joint terminal convergence under Hilbert norm convergence of physical states, and a uniform terminal generator condition near any hypothetical maximizing family separated from coherent states.

## 1. Uniform local budgets and joint Wigner terminal limit

**Theorem.** For any sequence of actual Hilbert states f_j converging in Hilbert norm to f, and any s_j→0+, one has
    Y_(f_j)(s_j)/s_j² -> C_f,
    Y'_(f_j)(s_j)/s_j -> 2 C_f.
Here Y for any Hilbert f is defined directly by the smoothed physical Wigner symbol, and M_j and C_f scale homogeneously as before. This theorem is meaningful even if the limit has infinitely many simple stars or coalesced/split multiple stars; no H-convergence rate relative to s_j is required.

Proof. If f=0, the previous uniform bounds Y_j=O(s² M_j) and |Y_j'|=O(s M_j) already prove the conclusion with C_f=0. Otherwise, F_j converge locally uniformly with all fixed holomorphic derivatives to the nonzero Bargmann F. This follows from the Hilbert point-evaluation Gaussian bound and Cauchy on fixed larger compacts. Each q_(n,j) tends to q_n in L1(dm) for each fixed n: the displaced-window linear map is an isometry from Hilbert to L2(dm), and the difference of squared moduli is bounded in L1 by the product of the L2 difference and sum norms. In particular q_(0,j) have uniformly tight tails. The lattice budgets B_(a,j)² of the prior note satisfy
    sum_(|a|>R) B_(a,j)² <=256 e^49 int_(|z|>R-7) q_(0,j)(z) dm(z),
so their tails tend to zero uniformly over this convergent sequence. The smallball estimate (prior (1)) and complement split (prior (2)) therefore give a uniform vanishing tail for s_j^-1 int_(E_(s_j,j)) q_(1,j), up to a global O(s_j M_j). We show its compact limit equals C_f.

On a fixed disk with boundary containing no zeros of F, choose disjoint small neighborhoods of the finitely many zeros. Off these, q_(0,j) is uniformly bounded below for large j by local convergence, and |B_(s_j,j)-q_(0,j)|<=s_j M_j→0. Hence E_(s_j,j) does not appear there eventually. The portion of E_(s_j,j) failing q_(0,j)<=2s_j q_(1,j) contributes at most s_j M_j/(1-s_j²) after division by s_j, and is negligible globally.

### A. Simple limit roots (allow moving root at arbitrary relative speed)

For each simple zero ζ of F there is for all large j exactly one simple zero ζ_j→ζ of F_j within its chosen small disk, by Rouché and the zero count with multiplicity. Recenter physically at ζ_j, writing G_(ζ_j,j)(v)=exp(-|ζ_j|²/2-conj(ζ_j)v) F_j(ζ_j+v). These functions converge locally with derivatives to G_ζ of f. Their constant terms vanish, and their linear terms c_j→c, |c|²=e^(-|ζ|²)|F'(ζ)|²>0. On a sufficiently small fixed disk centered at ζ_j, for all large j the factor G_(ζ_j,j)(v)/v is bounded above and bounded away from zero, with ordinary derivatives uniformly bounded. The first-window smallball condition q0_j<=2s_j q1_j implies |v|<=C√s_j there. Setting v=√s_j y, the three uniform scaled limits on bounded y are q0_j/s_j→|c|²|y|², q1_j→|c|², and B_(s_j,j)/s_j→|c|²(|y|²-1). The tail n>=2 is bounded by s_j² M_j. Dominated convergence on bounded y, null circle boundaries, and dm(v)=s_j dm(y) give the contribution |c|² to the normalized first-window mass. A fixed annulus between the small moving disk and the original neighborhood is root-free in the limiting field, so contains no negative set eventually. No assumption ζ_j-ζ=o(√s_j) is used.

### B. Multiple limit roots (avoid any assumptions on split-root geometry)

Let ζ have multiplicity k>=2 for F. For sufficiently small fixed δ>0, use G_(ζ,j)(v) recentered at the fixed limit root ζ (not necessarily a zero of F_j). For |v|<=δ<=1, the first-window smallball condition still implies |G_(ζ,j)(v)|<=2√s_j |G_(ζ,j)'(v)|, and q1_j<=4 |G_(ζ,j)'(v)|². Apply the previous holomorphic area lemma to H_j(w)=G_(ζ,j)(δ w), on |w|<=1 with outer radius 6, and ε_j=2√s_j/δ<=1 eventually. The derivative factor δ² exactly cancels the inverse area scaling because H_j'=δ G_j'. The result is
    (1/s_j) int_(|v|<=δ, q0_j<=2s_j q1_j) q1_j dm(v)
         <=16 C_* δ^-2 sup_(|v|<=6δ)|G_(ζ,j)(v)|².
Take limsup in j at this fixed δ. Local uniform convergence and the multiplicity k of the limit bound the right side by O_ζ(δ^(2k-2)), tending to zero as δ→0. Away from this arbitrarily small disk and within its original neighborhood the limiting field is nonvanishing, so eventually no negative set appears there. The omitted smallball complement is covered by the previous global split. Thus multiple-root clusters give no coefficient contribution even if arbitrarily dispersed on the √s_j scale or smaller.

These compact results and uniformly summable tails establish
    (1/s_j) int_(E_(s_j,j)) q_(1,j) dm -> C_f.
For the derivative formula the q2 term vanishes uniformly in the joint limit: for almost every z the limiting q_0(z)>0, so the indicator E_(s_j,j) tends pointwise to zero. By L1 convergence q_(2,j)→q_2, dominated convergence against q_2 gives int_(E_(s_j,j)) q_(2,j)→0. The n>=3 differentiated remainder is O(s_j² M_j). The exact L'_j formula then gives L'_j(s_j)/s_j→C_f, and Y'_j(s_j)/s_j→2C_f (L_j(s_j)=O(s_j² M_j)). Finally this derivative convergence holds uniformly over 0<σ<=s_j along the sequence, since any failure would produce another sequence σ_j→0 to which the same argument applies. Integrate from zero to s_j, using Y_j(0)=0 and the uniform |Y'_j(σ)|<=Cσ M_j, to obtain Y_j(s_j)/s_j²→C_f. QED.

For reference, C_f is a continuous homogeneous quadratic-scale functional of the pure state in Hilbert norm (not a quadratic form). To see continuity directly, on root-free-boundary compacts simple limit stars persist and their strengths converge; finite split clusters over multiple limit roots have a fixed total zero count by Rouché and derivatives tending to zero. Their contributions vanish. The global tail of the C_(f_j) sum is controlled by the same lattice B_(a,j)² via the prior (1) and the fixed-state terminal compact root limit. More precisely choose a root-free boundary radius R; the compact root contributions of stars with |ζ|>R belong to the negative-set limit on an exterior open region, bounded by 16 C_*∑_|a|>R-1 B_(a,j)², up to an arbitrarily slight decrease in R to include root boundaries. This uniform tail tends to zero. At f=0 the universal bound C_f<=C M gives continuity. Thus the joint convergence is also uniform as Y_f/s²→C_f and Y'_f/s→2C_f on any Hilbert-compact class.

## 2. Uniform liminf of actual area denominator (extended curvature)

For finite-H states, recall t=s/(1-s),
    D_f(s)=(1+t) int p P_t p dm-M.
Plancherel with Fourier frequency k gives the derivative identity, using the original universal physical H1 identity int |∇p|² dm=M:
    (dD/dt)/t=∫ λ(1-e^(-tλ))/t dω_f
                  -∫(1-e^(-tλ))/t dω_f
                  -∫λ e^(-tλ) dω_f ,
where λ=|k|² and ω_f is the unnormalized Fourier energy measure of p. Its mass is M and first λ moment is M. Both subtracted terms are <=M by (1-e^-x)<=x and e^-x<=1. If f_j→f in Hilbert norm then p_j→p in L2(dm) (absolute value is 1-Lipschitz and the vacuum-window map is an isometry), hence ω_j→ω in total variation from the elementary L2 difference-of-squares bound and Plancherel. For t_j→0, restrict the first nonnegative term to any fixed bounded λ region and take its limit, where the multiplier tends uniformly to λ². Then exhaust all λ. Since ds/dt=(1+t)^-2 and t/s→1, this proves
    liminf_(j→∞) D'_(f_j)(s_j)/s_j >= ||Δp||² - 2M,
in the extended sense. The quantity is +infinity if p not H². If p in H² the previous audited physical curvature identity gives equality of this right-hand expression with ∫p² |(F'/F)'|² dm; it is strictly positive for a nonzero noncoherent limit.

## 3. Uniform original near-terminal derivative sign and hypothetical maximizers

Let f_j→f in Hilbert, all states and limit nonzero finite-H, and f noncoherent. For any s_j→0, if p∉H², the denominator normalized derivative has infinite liminf, while the original normalized numerator derivative remains bounded. If p∈H², no stars of f are simple (the local amplitude |z-ζ| singularity would violate H²); hence C_f=0, and the joint theorem gives Y'_j(s_j)/s_j→0 while the denominator liminf is strictly positive. In either case,
    Y'_(f_j)(s_j)/D'_(f_j)(s_j) -> 0,
and the denominator derivative is positive eventually. This establishes a uniform near-terminal derivative comparison for any Hilbert-compact class of finite-H nonzero inputs whose limit class contains no coherent states, by the compactness-sequence criterion. It applies modulo Weyl displacement because all scalar instrumental quantities are displacement invariant. For any fixed positive c, there is a uniform s_0>0 on such a class with cD'_f(s)-Y'_f(s)>0 whenever 0<s<s_0.

In particular suppose the true sharp constant S were >1. Use the previously proved precompactness modulo Weyl displacement of all maximizing sequences at normalization H=1, and continuity of J/H² in H. For every fixed c>0 there exist ε>0 and s_0>0 such that all normalized finite-H states satisfying J/H²≥S-ε have D'_f(s)>0 and Y'_f(s)/D'_f(s)<c for 0<s<s_0. Otherwise choose ε→0, s→0 with failure; after appropriate translations this is a maximizing sequence with an H-convergent subsequence and actual maximizing limit, necessarily noncoherent because S>1. Apply the sequential result above to that physical limit for a contradiction. This yields genuine uniform terminal positivity even on a superlevel neighborhood of hypothetical original maxima, not just at each individual state.

This controls the terminal band s≈0 (loss approaching one half). It does not control the intermediate range or near-contact s≈1, where a putative noncoherent supercritical optimizer is located. The existence of a positive terminal band is compatible with a later derivative sign change; it does not certify S=1. No publication or numerical global-bound claim.