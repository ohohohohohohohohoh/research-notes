# Actual-Husimi Pearson transfer of the rare-sign estimate

Private working note, 23 December 2026. This is an all-Fock-rank local result and a necessary shape condition for nonvanishing near-coherent excess. It is NOT the global F19 sharp inequality. It uses the quantitative Gaussian projection lemma in the companion Gaussian-weight rare-sign note, independently checked by a separate proof.

## 1. Actual variational weight and exact identity

Write H=(1/2)∫|Φ_f|dμ, M=||f||², J=∫|W_f|, Δ=H²−M≥0 and N=J−M≥0. Here μ(dx)=dx/(2π) on the quadrature plane (equivalently d²z/π on the coherent-label plane). Displace an arbitrary coherent comparison center to vacuum. Let f=c|0>+h with h perpendicular to vacuum, E=Σ_{n≥1} 2^n|h_n|². The ACTUAL minimizing Husimi density is p_f=|Φ_f|/(2H) with respect to μ, and the vacuum one p_0=|Φ_0|/2. Then, with Pearson divergence χ²(p_f||p_0)=∫p_f²/p_0 dμ−1,
  H²χ²=¼∫|Φ_f|²/p_0 dμ−H²=|c|²+E−H²,
  E−||h||²=Δ+H²χ².                                         (1)
The first comparison form is exactly 2^Nhat by the monomial Gaussian integral. Thus E≤2(Δ+H²χ²), improved to E≤(4/3)(Δ+H²χ²) if h also has no one-photon component, as at a nonzero max of |Φ_f| after displacement. This is a statement about the true p_f; no Gaussian trial bound is being substituted for H².

## 2. Rank-free inequality with the real negative domain

Normalize M=1 and let η=1−|c|². D={W_f<0}; p=∫_D W_0 dr is its vacuum Wigner probability, distinct from p_f. Since πW_f(r)=Tr[Π_r |f><f|] with ||Π_r||=1 and the trace distance in trace-norm convention is 2√η, p≤min(1,2√η): the vacuum symbol w_0(r)=e^{−|r|²} must satisfy w_0(r)≤2√η throughout D, and under W_0(r)dr=π⁻¹e^{−|r|²}dr the value w_0 is uniform on [0,1].

In the physical vacuum Gaussian measure, the cross-vacuum symbol divided by W_0 is an analytic function F_h with squared L² norm E (a conjugate is harmless). The quadratic one is S_h=W_h/W_0. Let β(p)=sup_{μ₀(B)=p}||P_hol 1_B||²/p in standard complex Bargmann Gaussian units. The previously proven Gaussian projection and thermal envelopes give, for every D,
   |∫_D F_h dμ₀|≤√(p β(p)E),     |∫_D S_h dμ₀|≤3p^(1/3) E.
For the latter, 2^{-Nhat/2}Π_α2^{-Nhat/2} is unitarily conjugate to e^{-2|α|²/3}(-1/2)^Nhat; integrate its Gaussian-relative envelope in the outer radial tail of the specified probability. For the former, after the change z=√2 α (with α the displaced-parity label), W_0dr=dμ₀ and F_h(z)=Σ h_n(√2 z)^n/√(n!).

Because we take the ACTUAL sign set,
  N=−2p|c|²−4Re[bar(c)∫_D F_h]+(−2∫_D S_h).
Maximizing the first two terms over |c|≥0, equivalently completing the square, gives
  N ≤ (2β(p)+6p^(1/3)) E.                                     (2)
At p=0 use N=0. For arbitrary D instead the left would be the signed lower witness −2∫_D W_f, not N. The bounds and identity hold by form-density for E finite; the useful conclusions below require finiteness, not any exponential moment strictly above 2^Nhat.

Combining (1) and (2), for Δ>0,
  N/Δ ≤ c_* (2β(p)+6p^(1/3))(1+H²χ²/Δ),                     (3)
c_*=2 in general or 4/3 with zero linear coefficient. For L=log(1/p)≥64, the earlier bound β(p)≤(31/π) max{πp exp((R+1)²),5/R}, R=√L/2, gives β(p)≤100/√L and 6p^(1/3)≤1/√L. Hence (2β+6p^(1/3))≤201/√L. One may replace L by log(1/(2√η)) if that lower bound is ≥64, without assuming monotonicity of β.

**Uniform consequence:** For any sequence tending to a coherent state in fidelity (after possible displacements), if H²χ²/Δ=o(√log(1/(2√η))), then N/Δ→0. In particular this holds for a uniformly bounded ratio. Conversely, on any sequence with N/Δ≥b>0, finite E, and η→0, the true-Husimi normalized Pearson mismatch must obey
  H²χ²/Δ ≥ [b/(201c_*)]√log(1/(2√η))−1.
If χ² is infinite the scaled mismatch constraint is automatic. This identifies where the nonzero 2/π local excess from the original working manuscript could reside; it does not bound the singular cone producing it.

## 3. Checkable sufficient condition independent of Δ or N

At the zero-linear center, by homogeneity set c=1 and write Bargmann polynomial/entire f=1+g, dγ=e^{−|z|²/2}d²z/(2π). Then E=∫|g|²dγ, ||h||²≤E/4, ∫g dγ=∫g² dγ=0 by holomorphic circular means. In particular ∫(Im g)² dγ=E/2 even for complex coefficients. For any b>0, pointwise on |g|≤b use
  |1+g|−1−Re g ≥ (Im g)²/[2(1+b)]
by the difference-of-squares identity, with a zero numerator handled by continuity at negative real values. Outside this set the left side is nonnegative. Thus
  Δ/E ≥ [1/2−∫_{|g|>b}|g|²dγ/E]/(1+b)−1/4.
Taking b=1/3 and requiring the integral over |g|>1/3 to be at most E/12 yields Δ≥E/16. By (2), N/Δ≤16(2β(p)+6p^(1/3))→0 as η→0. This is an explicit condition on one excitation-amplitude integral, with no assumption on rank or moment >2^Nhat. It does not assert arbitrary trace-close states satisfy this tail condition.

Examples: (i) fixed entire g with Fock coefficients h_n=2^(−n/2)/n, n≥2, has finite E but no stronger Σ(2+δ)^n|h_n|² for any δ>0. Along f=1+εg the above visible-tail condition eventually holds by dominated convergence, and Δ/ε²→E/2−||h||²>0 by the standard bounded second-difference expansion. (Pointwise |1+x|−1−Re x≤C|x|², so dominated convergence is valid even where x is large.) (ii) The check does not require compactness of normalized E-tangents: take degree-n f_n=1+4^(−n)z^n/√(n!), n≥7. Its g satisfies ∫|g|⁴dγ/E=16^(−n)2^n binom(2n,n)≤2^(−n), hence ∫_{|g|>1/3}|g|²dγ/E≤9·2^(−n)<1/12. The normalized E-tangent directions are orthonormal. These examples illustrate the analytic scope, not new witnesses against F19.

Independent normalization check: coherent-kernel teammate confirmed (1), (2), c_*=2 in the uncentered case, and the physical p≤2√η. Remaining signed-jet determinant at negative heat minima is not determined by (3); this proof resolves only the regular near-coherent actual-weight sector.
