# F19: compactness at the single-mode optimal Wigner/Husimi ratio
Working mathematical note, 23 December 2026. Independent analytic route; not a proof of the proposed sharp constant. No computational arithmetic input.

## Result
With coherent amplitude A_f(z)=<D(z)g0,f>, dμ(z)=dz/(2π) on the physical two-dimensional phase plane, put H(f)=(1/2)∫|A_f|dμ, W_f=W(f,f) in Gagatsos's physical convention, and M¹={f∈L²:H(f)<∞}. Let S=sup_{H(f)=1} ||W_f||₁. Then
**1 ≤ S < √2; the supremum is attained, and every maximizing sequence is strongly precompact in H after passing to a subsequence and applying Weyl displacements.**
For mass vanishing locally uniformly under phase-space translations the bound is instead 2√2/π<1, as specified below (not asserted optimal). Mixed states inherit the improvement. Neither S=1 nor the classification of equality follows. The strict improvement is not an explicit numeric gap. All norms of W or W(f,g) below are with respect to dz, not dμ.

## Inputs and elementary consequences
Nistal's one-mode bilinear bound is ||W(f,g)||₁ ≤ √2 H(f)H(g). Coherent states g0 have H(g0)=||W_g0||₁=1. Consequently 1≤S≤√2. On M¹ the Gaussian synthesis f=∫A_f(z)c_z dμ(z), c_z=D(z)g0, holds first weakly in L² by the coherent frame identity. It is also an absolutely convergent M¹ integral: H(c_z)=1, the map z↦c_z is continuous in M¹, and M¹ is Banach with norm H. These facts can alternatively be obtained by the isometric analysis embedding N(f)=2H(f) into L¹ and the bounded projection kernel K(y,z)=<c_y,c_z>, |K|=G(y−z)=exp(−|y−z|²/4), ∫G dμ=2. For completeness: ||f||₂≤∫|A_f|dμ by L² synthesis; hence H-Cauchy implies an L² limit and the L¹ amplitude limit agrees with its coherent amplitude a.e. by pointwise L² convergence and subsequence selection. M¹-continuity of z↦c_z follows by dominated convergence in its Gaussian coherent amplitude on any compact neighborhood of z. Therefore H convergence implies L² convergence, and bilinear bounds give continuity of W(f,g) in L¹. All steps permit complex f,g; all partitions and sums below are absolutely convergent. Ignore zero summands whenever a normalization occurs.

## 1. A nearly norm-additive Gaussian-frame localization
Take a partition of the plane into squares C_j of side L (a translate of L Z²) with centers b_j. Set f_j=∫_{C_j} A_f(z)c_z dμ(z), m_j=∫_{C_j}|A_f|dμ. Then f=Σ f_j in M¹, H(f_j)≤m_j, Σm_j=2H(f). After recentering, D(−b_j) f_j /m_j belongs to a single compact subset K_L of M¹ for fixed L: use the closed absolutely convex hull of the compact set {c_u:u∈[−L/2,L/2]²}. This hull is compact in a Banach space: approximate the generating compact set by a finite ε-net; the hull of that net is bounded and totally bounded in its finite-dimensional span; then take the closure. Weyl phase factors are included in the absolutely convex hull.

There is a shift of the grid (allowed to depend on f) such that
    Σ H(f_j) ≤ (1+2κ/L) H(f),    κ=∫ G(v)(|v₁|+|v₂|)dμ(v)=8/√π.
Indeed, for each y let j_y be its unique cell (ignoring boundaries). For j≠j_y one uses A_{f_j}(y)=∫_{C_j}K(y,z)A_f(z)dμ(z). For j_y use A_{f_{j_y}}(y)−A_f(y)=−Σ_{j≠j_y}A_{f_j}(y). Hence
    Σ_j ∫|A_{f_j}(y)−1_{C_j}(y)A_f(y)|dμ(y)
       ≤2∬ |A_f(z)| G(y−z)1_{j_y≠j_z} dμ(y)dμ(z).
Under uniform translation of the grid in [0,L)² the probability of different cells is ≤min(1,(|y₁−z₁|+|y₂−z₂|)/L). Taking the expectation, then dividing by two to turn N into H, gives the displayed bound for some shift. The rough bounds ΣH_j≤Σm_j and H_j≤m_j always hold.

## 2. Uniform real-part averaging
For compact K⊂L¹(R²;C), uniformly in B∈K and θ∈R,
    ||Re(e^{i(k·r+θ)} B(r))||₁ − (2/π)||B||₁ → 0   as |k|→∞.
For fixed B write B=|B|e^{iφ}, with arbitrary phase on its zero set. The absolutely summable Fourier series of |cos| has constant 2/π. For each nonconstant harmonic apply Riemann–Lebesgue to |B|e^{2iℓφ}∈L¹; the unit factor e^{2iℓθ} does not affect convergence. Extend from a finite ε-net to K by the L¹-Lipschitz bound on both norms. This does not require phase smoothness or a fixed direction of k.

Weyl covariance says W(D(b_i)u,D(b_j)v)(r) is W(u,v)(r−(b_i+b_j)/2) times a phase e^{i(k·r+θ)} with k a signed 90° rotation of b_i−b_j, so |k|=|b_i−b_j|. By bilinear continuity W(K_L,K_L) is compact in L¹. For fixed L and ε>0 there is T<∞ such that whenever |b_i−b_j|>T,
    ||Re W(f_i,f_j)||₁ ≤ c H(f_i)H(f_j)+ε m_i m_j,    c=2√2/π.
Here recenter and divide both inputs by their m_i,m_j before averaging, then use the sharp bilinear bound. For all i,j the cruder bound √2 m_i m_j holds without separation. Overlapping midpoints cause no issue: we only need an upper bound via triangle inequality. The same argument holds with one fixed nonzero f in place of f_i and its center 0, giving c H(f)H(g_j)+ε m_j for pieces g_j of any g. The cutoff can then depend on the fixed f. There is no assumption the pieces themselves have compact support.

## 3. Vanishing bound
Suppose H(f_n)=1 and sup_a ∫_{B(a,R)}|A_{f_n}|dμ→0 for each fixed R. For each n use a good shift for the fixed L. Expand W_{f_n}=Σ_{ij} W(f_{n,i},f_{n,j}); absolute convergence in L¹ follows because Σ H(f_{n,i})≤2. By reality of the diagonal and conjugate symmetry, the triangle bound can use Σ_{ij}||Re W(f_{n,i},f_{n,j})||₁. The near pairs obey
    Σ_{i,j: |b_i−b_j|≤T} m_i m_j
      ≤ (Σ_i m_i) sup_a ∫_{B(a,T+L)}|A_{f_n}|dμ →0.
Indeed each nearby tile lies in that ball centered at b_i and the tiles form a partition. For far pairs apply Sect. 2 and sum. This yields
    limsup_n ||W_{f_n}||₁ ≤ c(1+2κ/L)²+4ε.
Parameters are ordered: fix L, ε, then T, then n→∞, then ε↓0, L↑∞. Therefore limsup≤c<1. No bound on how T grows is needed. The argument treats arbitrarily many varying profiles and diffuse residuals.

## 4. One-profile mixed estimate
Let g_n be bounded in M¹ with g_n⇀0 weakly in L². For every fixed compact ball ∫|A_{g_n}|dμ→0, by pointwise coherent-amplitude convergence and dominated convergence, since ||g_n||₂ is bounded. If f∈M¹ is fixed, localize g_n alone on a good grid as in Sect. 1. For cells centered in B(0,T), their summed masses tend to zero by local convergence. On all remaining cells use the fixed-factor far estimate of Sect. 2. Summing then taking the same successive limits gives
    limsup_n ||Re W(f,g_n)||₁ ≤ c H(f) limsup_n H(g_n).
This bound applies even when the residual has widely separated internal profiles, or is spread out over more and more cells.

## 5. Attainment, strict gain, and the remaining endpoint
Let H(f_n)=1 and ||W_{f_n}||₁→S≥1. Section 3 rules out vanishing. Passing to a subsequence choose R,η>0 and centers a_n with ∫_{B(a_n,R)}|A_{f_n}|dμ≥η. Displace each f_n by D(−a_n), which preserves both norms and recenters the local mass. Since ||f_n||₂≤2, take an L²-weak subsequence f_n⇀f. On each fixed compact ball the amplitudes converge pointwise, hence in local L¹ by domination; therefore f≠0. Fatou gives h=H(f)≤1. For g_n=f_n−f,
    H(g_n)→1−h,
because ||A_{f_n}|−|A_{g_n}||≤|A_f|∈L¹ and the difference of the two absolute values tends pointwise to |A_f|. With g_n weakly null, expansion of the quadratic Wigner form, definitions of S, and Sect. 4 yield
    S ≤ S[h²+(1−h)²]+2c h(1−h).
Since S>c and h>0, h=1. Thus H(f_n−f)→0 and ||W_f||₁=S. This applies to every maximizing sequence and proves the claimed subsequential compactness modulo displacements.

Nistal's bilinear proof (pinned source below, eqs. outer, jacs, smoothing) yields the pointwise strict bound ||W_f||₁<√2 H(f)² for each nonzero f∈M¹. Specifically W_σ(s)=π|W_f(s/√2)|² is nonnegative, nonzero, integrable (Moyal); Q_σ=G₀*W_σ with normalized vacuum Gaussian G₀>0 everywhere. For every s the variable W_σ(s−v) under density G₀(v) is not constant a.e., since a global a.e. constant cannot be nonzero and integrable on the plane. Strict concavity gives ∫√W_σ<∫√Q_σ; both are finite by the remaining bilinear estimates. Strict inequality at the attained maximum gives S<√2. Strict pointwise inequality alone, without compactness, would not suffice. For finite Husimi RHS spectral mixtures inherit the upper bound S/(8π) by convexity of ||W||₁ and concavity of the squared integrated square root. States with infinite RHS give no improved finite comparison.

The compactness result rules out escape to infinity as a way of disproving the endpoint only by unattained global optimal ratio. A violation at some state remains possible and would force a maximizing counterexample. No effective rate, gap, or equality classification at the coherent level is asserted. We do not exclude all near-optimal families in L² normalization without rescaling their H norms.

## 6. Additional stationarity and nodal obstruction
At an H-normalized optimizer f choose any real measurable σ with |σ|≤1 and σ=sgn(W_f) outside Z={W_f=0}. Then ∫σW_u≤S H(u)², with equality at f. Differentiate the signed quadratic (not ||W_u||₁) at f in real direction g∈M¹. Since A_f is, up to phase, the Bargmann entire function times a nonzero Gaussian, its zero set has area zero for f≠0, and |A_g| gives L¹ domination of difference quotients. Thus
    2 Re∫σ W(f,g) dz = S Re∫ (overline{A_f}/|A_f|) A_g dμ.
The signed quadratic is differentiable by the bilinear bound. Vary σ freely on Z and subtract: Re W(f,g)=0 a.e. on Z, and replacing g by ig implies W(f,g)=0 there. A countable complete Hermite family is dense in L² and every member lies in M¹, so outside one null set on Z, <f,V_r g>=0 for that whole family, where V_r=D(r)ΠD(r)* is unitary. This is impossible unless f=0, hence Z is null. In particular no optimizer can be compactly supported in position, or band-limited, since its Wigner function then vanishes on a positive-measure strip complement. This stationarity identity is not a classification theorem.

## Sources and comparison
- C. N. Gagatsos, arXiv:2611.30969, https://arxiv.org/abs/2611.30969 (problem and pure-to-mixed argument).
- J. Nistal, 4 Dec. 2026, unrefereed working note (pinned source): https://raw.githubusercontent.com/n1stal/conjecture-lab/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex ; sharp cross bound, Gaussian smoothing chain; nonsharp self-bound, separated-Gaussian constructions.
- OQM problem and bibliography https://openquantumproblems.com/p/F19 . The catalogue describes the previous companion note's exclusion of fixed far-separated *Gaussian* profiles; Secs. 3 and 4 above address varying profiles and vanishing in the one-mode case. We did not locate the above full compactness claim in this bounded search; not a priority assertion.
- Cordero and Nicola, Wigner distribution on modulation spaces, https://arxiv.org/abs/1605.00481 (ambient bilinear continuity, not the sharp F19 ratio); Lieb & Solovej, https://arxiv.org/abs/1208.3632 (Wehrl comparison).
