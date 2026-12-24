# F19: quantitative addendum, one-mode heat flow and explicit single-mode bounds
Internal working proof, 23 Dec 2026. This note complements the compactness argument and does not establish the conjectured sharp constant 1.

For every unit-trace state ρ with finite T=(∫√Qρ)^2/(8π), both of the following upper bounds hold in the physical one-mode convention:
    ||W_ρ||₁² ≤ 2T²−27/32 ,
    ||W_ρ||₁ ≤ (√2−8×10⁻¹⁶) T .
For coherent states T=||W||₁=1; neither upper estimate yields sharp equality. The first estimate is substantially more informative than the numerical size of the second near T=1. In particular T=1.2 gives ||W||₁≤1.427 (versus 1.6971 from √2T). No priority or external review claimed.

### 1. Explicit two-dimensional interpolation bound
Set ĝ(ξ)=(2π)⁻¹∫e^{-iξ·x}g(x)dx, the L²-unitary Fourier transform on R². The Babenko–Beckner sharp Hausdorff–Young inequality gives
    ||g||₄ ≤ (2π)⁻¹/² b ||ĝ||₄/₃ ,    b=(4/3)^{3/4}/4^{1/4}.
This factor follows by converting the 2π-in-the-exponential Fourier convention; the L¹→L∞ unitary bound is (2π)⁻¹. Hölder (exponents 2 and 4) gives
    ||ĝ||₄/₃ ≤ (λ²||g||₂²+||∇g||₂²)^{1/2}(π/λ²)^{1/4},
since ∫(λ²+|ξ|²)⁻²dξ=π/λ². Taking fourth powers and λ=||∇g||₂/||g||₂ yields
    ||g||₄⁴ ≤ C||g||₂² ||∇g||₂²,    C=b⁴/π=16/(27π).
The identical proof using only ordinary interpolated Hausdorff–Young (b=1) gives C=1/π, a weaker elementary fallback. No numerical sharp Gagliardo–Nirenberg optimizer is needed. Source of sharp Hausdorff–Young: W. Beckner, Inequalities in Fourier Analysis, Ann. of Math. 102 (1975) 159–182, https://doi.org/10.2307/1970980 .

### 2. A linear heat-flow Jensen gain
Write K(z)=π⁻¹exp(−|z|²), the planar heat kernel at time 1/4. For any nonnegative h with h∈L¹∩L² and ∫√(K*h²)<∞, set p_t=e^{tΔ}h² and M(t)=∫√p_t. Then
    M(1/4)²−M(0)² ≥ (2/C)∫h².
First work with nonzero bounded compactly supported initial h². At each t>0 heat smoothing is strictly positive. With w=p_t^{1/4}, differentiation and integration by parts give M′(t)=4∥∇w∥₂². Boundary terms vanish and differentiation is justified on compact positive time intervals: for bounded support lying in a ball of radius R, |∇p_t|/p_t≤(|x|+R)/(2t) and |Δp_t|/p_t is at most quadratic in |x|, while p_t^{1/2} has uniform Gaussian tails there. Since ||w||₄⁴=∫p_t=∫h² and ||w||₂²=M(t), the preceding GN inequality implies (M²)'≥(8/C)∫h². Integrate from ε>0 to 1/4, use the Gaussian semigroup and pointwise concavity to get M(ε)≥M(0), then ε↓0. For general data truncate by h_j²=1_{|x|≤j} min(h²,j) increasing to h². Monotone convergence of masses and both endpoint integrals completes the proof (finite endpoints). Neither smoothness nor compact support of the quantum wavefunction is assumed.

### 3. Translation to the one-mode optical statement
Let N(f)=∫|A_f|dμ, dμ=dr/(2π), H=N/2, a=||f||₂. For f∈M¹ use h(s)=√π |W_f(s/√2)|. Nistal's outer interference and conditional Wehrl estimates give
    M(1/4)=∫√(K*h²) ≤ √(π/2) N(f)² .
Furthermore M(0)=2√π||W_f||₁ and ∫h²=||f||₂⁴ via Moyal, or by tracing the reduced beam-splitter output. Insert in Sect. 2:
    ||W_f||₁² ≤ [ (π/2)N(f)⁴ −(2/C)a⁴ ]/(4π)
               = 2H(f)⁴ −(27/32)a⁴ .
For normalized f, T=H(f)². For a density operator use its spectral mixture, trace-norm approximations/Tonelli as in Gagatsos and Nistal. To see sufficiency for infinite mixtures directly, ∥Wρ∥₁≤Σp_j∥W_{f_j}∥₁ (bilinear series absolutely in L¹ when Tρ finite); Tρ≥Σp_j T_j via the integral triangle inequality applied to (√p_j √Q_j)_j. The function x↦√(2x²−27/32) is concave and increasing for x≥1, and all normalized pure inputs have T_j≥1. Therefore Jensen's inequality gives the same displayed bound for all density operators. For non-finite T the upper-bound statement is vacuous.

### 4. Fully effective gap below √2 (complement to the compactness proof)
In this paragraph N(f)=1, so R=4||W_f||₁ is the physical conjecture ratio. For grid side L and distance cutoff B use Sect. 1 of single_mode_compactness_bargmann.md. Finite complex coherent synthesis measures of total variation m_i generate f_i; after recentering their support is contained in the respective standard cube. For normalized coherent pairs at offsets v,w in that cube the cross Wigner function is a Gaussian π⁻¹ exp(−|r−(v+w)/2|²) times a unit-modulus phase with gradient a 90° rotation of v−w. Its directional derivative norm is at most d_L=2/√π+√2 L, since ∫π⁻¹ 2|x₁|e^{-|x|²}dx=2/√π. This bound integrates over the two finite synthesis measures and multiplies by m_i m_j. For k≠0 and e=k/|k|, average over t∈[−π/(2|k|),π/(2|k|)]: shifting the real oscillatory integrand by te changes its envelope by at most |t| ∥∂_e F∥₁. The phase covers one period of |cos|. Thus
    ||Re(e^{ik·r+iθ}F)||₁ ≤ (2/π)||F||₁ + (π/(4|k|))||∂_e F||₁ .
Summing far pairs, where the frequency is the distance of the two cell centers, and taking the raw coherent-pair norm ≤m_i m_j on near pairs irrespective of angle yields, with β=1/(π√2),
    R/4 ≤ β(1+16/(√π L))² + (π/(4B))(2/√π+√2 L)
           + ∬_{|r−s|≤B+√2L}|A_f(r)||A_f(s)|dμ(r)dμ(s).
The last term is at most ½(B+√2 L)² a². For each displacement h, Cauchy–Schwarz bounds the autocorrelation of |A_f| by ∫|A_f|²dμ=a²; the dμ area of the integration disk is ½(B+√2 L)². The good-grid tile shift may depend on f; none of these errors depends on the shift.

Assume R≥1.414. With L=84, B=1864, the first term is <.27606, the second <.05054, and the ball area <1,966,000 (use 3.14159<π<3.14160, 1.41421<√2<1.41422). Therefore 1,966,000 a² > .3535−.27606−.05054=.02690, hence a>1.16×10⁻⁴. By Sect. 3 at N=1,
    R² ≤ 2−(27/2)a⁴ ;
    √2−R ≥ (27/(4√2))a⁴ > 8×10⁻¹⁶ .
If R<1.414 the same strict estimate is immediate. Gagatsos's usual pure-to-mixed argument transfers the effective improvement. Values are conservative; optimizing decimals is not the primary significance.

### Literature
Original question: https://arxiv.org/abs/2611.30969 . Sharp cross bound and input for conditional Wehrl: https://raw.githubusercontent.com/n1stal/conjecture-lab/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex (unpublished). Current status https://openquantumproblems.com/p/F19 . Sharp-interpolation context (not used numerically): Weinstein, https://doi.org/10.1007/BF01208265 . The heat lemma is a direct interpolation corollary; no priority claim about it or the resulting quantum application.