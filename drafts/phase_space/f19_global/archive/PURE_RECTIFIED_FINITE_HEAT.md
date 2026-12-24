# Finite-time heat loss of a rectified, rank-one Wigner field

Private working note. This is a rigorous structural heat estimate, not a solution or an improved global numerical constant for F19.

## Rectified translation lemma
For real g∈H²(Rᵈ), unit v, G₁=∥∂_v g∥₂ and G₂=∥∂_v²g∥₂, write τ_t g(x)=g(x+tv). For t≥0,
∥τ_t|g|−|g|∥₂² ≥ t²G₁²−(4/3)t³G₁G₂−t⁴G₂²/12.
In particular when G₂>0, t=G₁/(2G₂) gives ∥τ_t|g|−|g|∥₂²≥(5/64)G₁⁴/G₂².

Proof. Plancherel and 2−2cos z ≥ z²−z⁴/12 bound the signed shift from below by the first and last terms. Its excess over the rectified shift is exactly 4∫_{g_t g<0}|g_t g|. Slice parallel to v; for almost every slice the function and its first derivative have continuous representatives, with the function tending to zero at infinity. For an interval I of {g≠0} the maximum M_I=sup_I |g′| satisfies M_I²≤2∫_I|g′g″|; choose an interior critical point of g (each bounded sign interval has one by Rolle; unbounded sign intervals have one by decay, unless the slice vanishes). One-dimensional H¹ functions have the required continuous/decaying representatives.

If g(x+t)g(x)<0 then x and x+t lie in distinct sign intervals I,J. The distance a from x to the right boundary of I and b from x+t to the left boundary of J obey a+b≤t even when there are multiple crossings. Then |g(x+t)g(x)|≤ab M_I M_J≤ab(M_I²+M_J²)/2. For fixed I, the portion charging M_I² integrates ab≤a(t−a), giving integral ≤t³/6. Likewise every J incurs at most t³/6 from its own left-end portion. Summing gives the unsigned correction ≤4(t³/6)∑M_I²≤(4/3)t³∫|g′g″|. Tangential zeros or entire zero intervals add no positive sign-product corrections; overcounting nonnegative endpoint bounds is harmless. For infinitely many intervals Tonelli applies. Integrate the slices and use Cauchy–Schwarz. The trigonometric lower bound holds globally, for example from two integrations of 1−cos z≤z²/2. Substitution gives 5/64.

## Finite Gaussian heat, not only the initial derivative
Let K_T be the heat kernel with multiplier e^{−T|k|²}. For h=|g| and arbitrary t>0,
V_T:=∫h²−∫(K_T*h)² ≥ [1−e^{−8T/t²}]/4 ·∥τ_t h−h∥₂².
Indeed 4sin²(tv·k/2)≤min(4,t²|k|²); concavity of 1−e^{−2T s} gives the needed multiplier lower on 0≤s≤4/t², and monotonicity covers the tail. If ∥g∥₂=1 and κ=G₂²/G₁⁴, then
V_T≥5[1−e^{−8T/t²}]/(256 κ), t=G₁/(2G₂).
Additionally, for Q=K_T*h², its output mass square root obeys
∫√Q−∫h=∫(Q−(K_T*h)²)/(√Q+K_T*h) ≥ V_T/(2∥√Q∥∞).
These statements are meaningful regardless of signs, kurtosis or zeros; if the resulting bound is weaker than the Gagliardo–Nirenberg estimate take the latter. They do not say all pure states have bounded κ.

## Pure-signal uncertainty: fourth moments match exactly
For a normalized pure state with suitable fourth moments put g₀=W_f (unscaled, phase coordinates r=(x,p), ħ=1), μ₀=⟨r⟩. For real unit v, X=v·r̂ with spectral distribution in f, Jv the conjugate phase direction, for k=1,2,
∥∂_{Jv}^k g₀∥₂² = 4^k ∫[(r−μ₀)·v]^{2k}|g₀(r)|²dr.
The Weyl representation sends left and right multiplication by X to X_cl ± (i/2)∂_{Jv}. Under Hilbert–Schmidt normalization for the rank-one projector ρ=|f⟩⟨f| the commuting left/right superoperators have independent spectral variables X,Y drawn from the same pure-state law. The commutator therefore gives E(X−Y)^{2k}, and the anticommutator (centered, divided by two) gives 4^{-k}E[(X−EX)+(Y−EX)]^{2k}. These expectations agree for k=1,2 since odd cross terms contain a single centered factor. This is special to purity. It need not extend to degree six when skewness is nonzero. The identity tensorially includes any v; moment finiteness in that v suffices. It can also be checked directly from Fourier transforms in quadrature eigenfunctions. Hence κ for normalized signed g proportional to W_f or any isotropic rescaling thereof is the directional central fourth-to-second moment ratio under |W_f|²/∥W_f∥₂².

Apply to normalized g(r)=√π W_f(r/√2), h²=W_sum of the equal-input beam splitter, T=1/4. Then √Q=m_s/√(2π) so ∥√Q∥∞≤1/√(2π). This yields a generally small, but positive and finite-time, rectified-oscillation loss (M_Q−M_W)/(2√π)≥V_{1/4}/(2√2). The local supremum of m can improve this prefactor. No numerical claim for the unrestricted global extremum follows from the size of this bound.

## Rigidity observation for the positive-Fourier heat profile
For this true physical input, the characteristic function of W_sum is χ_f(k/√2)² up to the matched convention. If a centered W_sum (or a centered positive-time heat smoothing of it) has strictly positive real Fourier transform everywhere, then χ_f is real and positive everywhere by continuity from 0 and the positivity of the heat multiplier. Reality forces ρ to commute with parity (the characteristic function of ΠρΠ is χ_f(−k)=conj χ_f(k)). A pure f is then parity definite; on a parity eigenvector its Wigner function is a real rescaled ±χ_f, by displaced parity. Thus W_f has one sign and is nonnegative because it integrates to one. Hudson's theorem implies f is Gaussian. The same reasoning holds when a linear phase corresponds to a physical displacement. Consequently any non-Gaussian profile with strictly positive centered Fourier transform cannot exactly equal a pure equal-input W_sum at any smoothing time. Near-equality stability or a usable constant does not follow solely from this exact obstruction.

## Limits
The absolute characteristic |χ_f|² is self-reciprocal under symplectic Fourier transform when f is pure, and the resulting scalar Gaussian averages satisfy a modular relation. This controls |hat(h²)|, whereas the spectrum in V_T is |hat h|². Identifying them is incorrect. The phase-sensitive rigidity above applies under a strict, global positivity assumption on the actual characteristic, not just to its modulus.