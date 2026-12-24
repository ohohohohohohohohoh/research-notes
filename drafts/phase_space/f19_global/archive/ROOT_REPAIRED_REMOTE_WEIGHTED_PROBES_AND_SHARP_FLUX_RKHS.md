# Root-coalescence stable remote weighted probes and a sharp nodal-flux RKHS inequality

Private F19 theorem. This concerns actual full ambient optimizers in the remote critical-tangent regime. It gives a sharp matrix (rather than a single-bump Cauchy) lower bound on their limiting normalized nodal flux. It does not give the missing upper bound on that flux and does not prove S=1. It uses full moving-sign ambient second variation and the actual ±1 sign, independently of the terminal fourth-order expansion or the window-only HS strategy.

## 1. Root repair in every fixed compact set, including arbitrarily split odd roots

Use natural Bargmann coordinate z, dμ_H=d²z/(2π), a_h(z)=|h(z)|exp(−|z|²/2). Define
   B_{h,δ}(p)=∫e^{δ|z|²} a_p(z)²/a_h(z) dμ_H.
Let nonzero entire h_j→h locally uniformly. Let p be entire with locally finite B_{h,0}. At a zero b of h of multiplicity m this forces ord_b p≥floor(m/2), by integrating r^(2ord−m+1) near that zero. For a fixed compact disk with no limiting zeros on its boundary, Rouché separates the finitely many clusters of h_j roots converging to each b, with total multiplicity m. Divide p by its factors (z−b)^floor(m/2); the result is entire. We construct replacement factors for h_j of that same degree as follows.

At each distinct root inside the cluster take floor(m_jk/2) copies in the replacement product. The remaining roots have odd multiplicities; represent each by its one leftover copy. Pair these distinct positions greedily by the closest available pair, removing those two, until at most one remains. For each pair {a_i,b_i} put one additional zero at a_i. There is no additional zero for the unpaired odd point b_*. This gives exactly floor(m/2) extra-order copies and zeros are locally repaired for reciprocal integrability. The resulting entire P_j converges locally uniformly to p on the fixed disk and beyond it where the finite factors are defined.

The crucial issue is NOT just existence of enough zeros, but uniform integrability at arbitrary nested coalescence scales. In the local ratio |P_j|²/|h_j|, after smooth bounded holomorphic factors, the only residual terms are
   ∏_i |z−a_i|/|z−b_i|, possibly multiplied by |z−b_*|^(-1).
Let d_i=|a_i−b_i| and r_i=|z−b_i|. Closest-pair selection in increasing order ensures |b_i−b_ℓ|≥min(d_i,d_ℓ); the same bound holds with the unpaired point if its formal length is d_*=∞. Indeed each later position was available at every earlier selection. For any subset of k paired denominators, sort their distances r_(1)≤...≤r_(k) from z and sort their lengths d_(1)≤...≤d_(k). Among the l closest denominators at most one length exceeds 2r_(l), because their mutual distances are ≤2r_(l). Consequently d_(l−1)≤2r_(l) for l=2,...,k. This proves the product estimate for any nonempty subset
   ∏ d_i/r_i ≤2^(k−1)d_max / r_min.
Expand ∏(1+d_i/r_i), which bounds the residual even-cluster ratio above; after including the empty term this gives C_m(1+d_max/r_min). In the odd cluster include the unpaired denominator with length ∞ in the same sorted argument, cancel that formal infinite length, and obtain C_m/r_min for the ratio including |z−b_*|^(-1). Constants are finite for each fixed cluster independent of its number-theoretic separations. Every reciprocal r_min is bounded by the sum of individual inverse distances; integration on a measurable set E is bounded by C times sqrt(area(E)) by radial rearrangement around each point. This gives uniform integrability, including when the paired points approach through many different scales. Away from the limiting roots the residual ratios converge pointwise to the corresponding limiting even/odd factor.

It follows by Vitali on each compact disk, using uniform convergence of the divided nonzero holomorphic factors (from Cauchy on the surrounding cluster circles), that the integrands of B_{h_j,δ}(P_j) converge in local L1 to that of B_{h,δ}(p) for every fixed δ. The integer choice floor(m/2) cannot in general be replaced by requiring that every high photon-window numerator individually belong to the quadratic weighted space. The construction is deliberately valid whether individual h_j zeros are split, retain multiplicity, or emerge in tightly nested groups.

## 2. Global convergence of admissible, Gaussian-weighted probes

Assume in addition that the h_j have a common envelope bound a_{h_j}(z)≤C exp(M|z|) and that p is entire with B_{h,δ}(p)<∞ for one fixed 0<δ<1/2. This covers the critical tangent families of FINITE_SLOPE_TANGENT_AND_HORMANDER_ANGLE.md (with smaller δ if desired). We can then find actual entire p_j such that
   B_{h_j,δ}(p_j)→B_{h,δ}(p),
   ∫ e^{c|z|} a_{p_j-p}(z)dμ_H→0 for every fixed c≥0.             (1)
By local repair from §1 use the approximants P_j on a disk slightly larger than 2R, smooth cutoffs χ_R equal one in R, zero outside 2R, with |∂bar χ_R|≤C/R. Solve ∂bar s_j=∂bar(χ_R P_j) in the singular weight
   Φ_j=(1/2−δ)|z|²+log|h_j(z)|.
The weighted Hilbert norm here is exactly B_{h_j,δ}; curvature ∂∂bar Φ_j≥1/2−δ>0. Hörmander's one-dimensional weighted L2 inequality, with singular log factors handled by monotone smoothing, gives
   ||s_j||²_{B_{h_j,δ}} ≤Cδ/R²∫_{R≤|z|≤2R}
                                 e^{δ|z|²} a_{P_j}²/a_{h_j}.
For fixed R the right side converges to p's annulus norm by §1; making R large sends it to zero. The entire corrected test p_j=χ_R P_j−s_j is globally admissible in the same norm. A diagonal choice of R increases sufficiently slowly with j so that the compact errors vanish and the correction norm vanishes. Local Fatou and the upper triangle estimate for the cutoff then give the first assertion in (1).

Weighted H convergence follows because Cauchy bounds the H_c norm of s_j by its B_{h_j,δ} norm times
   (∫e^{2c|z|−δ|z|²} a_{h_j} dμ_H)^1/2,
uniformly finite by the assumed envelope. The compact cutoff convergence for P_j and the p tail (same Cauchy) give the rest, choosing the diagonal to cover every integer c, then any finite c. Local holomorphic regularity of the tests and polynomially weighted H convergence also ensure convergence and uniform L1 control for first physical derivatives of polarized Wigner cross envelopes with a fixed exponentially localized f. This follows directly from coherent-pair synthesis (a spatial derivative costs at most a fixed polynomial in pair centers/separations times a Gaussian). One can equivalently use local Cauchy estimates in the magnetized Bargmann frame. No uniform global lower bound on a_{h_j} has been supposed.

## 3. Sharp matrix lower bound on normalized remote nodal flux at actual contact

Normalize H(f)=1. Let physical displacements Y_j→∞ with a_j=|A_f(Y_j)|→0; scalar-normalized translates h_j converge to h as in §2, with the phase at the center chosen positive. The physical/lab coordinates differ by the fixed √2 factor and conjugated label convention. Write k_j for the physical Wigner carrier of translating just one input by Y_j, so |k_j|=|Y_j|. For any tests p as in §2 construct p_j; then the actual test g_j at f is D(Y_j)p_j with the compensating constant phase so that ℓ_f(g_j)=ℓ_{h_j}(p_j). Here ℓ_h(p)=∫a_p phase(p) conjugate(phase h) dμ_H, and this complex linear phase functional converges under (1) and local h_j convergence; zeros form null sets.

Set σ_j(x)=sgn W_f(Y_j/2+x). The cross Wigner is exactly a translated fixed-shape term times the unit linear carrier e^{i(k_j·x+θ_j)}, with recentered shape W(p_j,f)(x), up to the common harmless conjugate convention. Use a subsequence so
   τ_j(x)=σ_j(x)e^{i(k_j·x+θ_j)} weak-*→τ(x) in L∞.
This is possible on the physical plane because bounded L∞ balls are weak-star sequentially compact over separable L1. The same subsequence works for all tests (no dependence of σ_j on p), with phases aligned once. For every p and any smooth compactly supported multiplier ψ let
   α_p(ψ)=∫ τ(x) ψ(x) W(p,f)(x) dx.
Weighted H convergence permits replacing p_j by p and passing to weak-* limit, first compactly and then globally when ψ=1. Actual Euler gives the exact equation
   α_p(1)=S ℓ_h(p).                                              (2)
No claim of independent real phases or a generic sinusoidal σ is made.

Let Γ be the actual sign-changing regular Wigner set, g=|∇W_f| there, n its unit gradient normal. Define a positive locally finite measure in the recentered coordinates by
   η_j = [a_j |k_j|²]^{-1} g (n·k_j/|k_j|)^2 ds
on Γ−Y_j/2. The orientation of n is immaterial to the square. Suppose these measures are bounded on each compact set along the chosen subsequence and pass to a vague limit η. If not, the normalized local-flux blowup is itself an obstruction to any uniform bounded-flux argument. For any finite family of admitted p_i, all p_{i,j} can be chosen jointly using §2 and then linear combinations. The full ambient phase-averaged Hessian gives, in the normalization H(f)=1,
   4 L(g_j,g_j) ≤ S[B_f(g_j)+|ℓ_f(g_j)|²]−2Mσ(g_j,g_j),
   L(g_j,g_j)=∫Γ |W(g_j,f)|²/g ds .
Here B_f is the quadratic reciprocal-amplitude norm (δ=0). This uses the actual diagonal sign term; the previous regular-node argument proves the required lower local curvature by Fatou. Multiplication by a_j and (1) yield the sharp limiting bound
   limsup_j 4 a_j L(g_j,g_j)≤ S B_{h,0}(p).                     (3)
Indeed a_j B_f(g_j)=B_{h_j,0}(p_j)→B_{h,0}(p); also H(g_j) bounded and a_j→0 so both |ℓ|² and Mσ terms multiplied by a_j vanish. This also follows by compactness of signed compression on normalized escaping probes. It is important that this coefficient is S/4 in the nodal Gram, rather than an unspecified large Hessian constant.

To use the true real signs, integrate the carrier by parts on any fixed compact support ψ. The distributional gradient of σ_j is exactly 2n ds on its translated regular crossings, with no mass at the isolated one-sided contacts. Thus
   i|k_j| ∫ τ_j ψ W(p_j,f)
      = −∫ τ_j ∂_(k_j/|k_j|)(ψ W(p_j,f))
        −2∫_(Γ−Y_j/2) e^(i(k_j·x+θ_j)) ψ W(p_j,f)(n·k_j/|k_j|) ds.
The first integral is uniformly bounded for the fixed ψ and hence divided by |k_j| vanishes. On the second, Cauchy gives the upper bound in absolute value after division by |k_j|,
   2 [a_j L(g_j,g_j)]^(1/2) [∫ |ψ|² dη_j]^(1/2).
Using (3) gives the exact global sharp-constant inequality, for every admitted p and ψ,
   |α_p(ψ)|² ≤ S B_{h,0}(p) ∫ |ψ|² dη.                        (4)
For a finite family p_i let B be their actual positive weighted Hermitian Gram for B_{h,0}. Then optimizing (4) over linear combinations yields
   ∫ |ψ|² dη ≥ (1/S) α(ψ)^* B^+ α(ψ)                         (5)
with the matching convention for the complex column. Any zero Gram combination has zero α by (4). No assumption that different Wigner envelopes or phases are independent is used. Equations (4)–(5) are genuinely simultaneous nonlocal Hessian constraints, not independent estimates of one phase at a time.

If the limiting normalized flux measure has **finite total mass**, choose an increasing smooth compact exhaustion with 0≤ψ≤1. Equations (2) and (4), uniform H/L1 envelope for each fixed p, give
   η(R²) ≥ S sup_p |ℓ_h(p)|²/B_{h,0}(p),                       (6)
where the sup ranges over every p with some positive δ Gaussian reciprocal budget (finite combinations remain admissible, using the smallest δ). The first-order remote phase tangent inequality alone controls the quite different H* dual norm. The new dual norm in (6) is relative to the actual quadratic reciprocal amplitude and can be infinite.

## 4. A consequence for all nonphysical square tangents and an explicit missing upper comparison

If h=A² is an entire square and is nonphysical in the sense H(h)=∞ (its Gaussian square-root A is not in L²(γ₂)), then use p=A B with B an arbitrary polynomial. The weighted quotient cancels exactly:
   B_{h,0}(p)=∫|B|²γ₂,   ℓ_h(p)=∫ B conjugate(A) γ₂,
where γ₂=exp(−|z|²/2)dμ_H. Also every polynomial B has finite required B_{h,δ} for 0<δ<1/2, so §2 covers these tests. The displayed linear moments exist since a_h(v)≤C exp(M|v|) implies |A(v)|≤C' exp(|v|²/4+M|v|/2). Under angular integration the coefficients of A encode these moments against the orthonormal Gaussian monomials. Since H(h)=||A||²_{γ₂}=∞, their squared sum diverges by elementary angular Parseval/monotone convergence. Hence the supremum in (6) is infinite.

Accordingly **every nonphysical square critical tangent of an actual optimizer forces either local blowup of the normalized longitudinal nodal flux, or every locally finite vague limit to have infinite total mass**. This is a stronger flux consequence than a scalar positive flux in one fixed ball. It is not a theorem that such tangents exist, that actual optimizers are squares, or that all tangents have infinite reciprocal dual norm. It also does NOT assert that the normalized total flux of the optimizer before recentering is finite; mass at the translated original core can escape the vague limit.

The concrete remaining comparison is an upper bound of finite total mass for η at a critical moment boundary, ideally under the state having a finite exponential moment exactly at that boundary. Coherent-pair absolute bounds alone involve the boundary-tail convolution a_F e^(b·z) and derivative carrier weights; without additional tail regularity they do not dominate that convolution after division by the vanishing selected a_j. The actual optimizer's known exponential interior estimates do not supply such a bound. Nor is the general (nonsquare h) infinite weighted dual claim justified by merely approximating with arbitrary cutoffs: the zeros and Gaussian reciprocal weight must be handled, as in §§1–2. These are precise unresolved steps, not a solution of F19.