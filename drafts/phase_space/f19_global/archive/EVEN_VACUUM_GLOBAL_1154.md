# An even-slice vacuum projection improves the global F19 multiplier to 1.153589...
23 December 2026. Private mathematical working note. This is a universal upper bound, not the conjectured sharp coefficient 1, and not an external submission. No finite-dimensional cutoff or noncoherent-fidelity threshold is required.

Let a pure single-mode vector f have u=||f||₂. Use physical phase space dμ(s)=d²s/(2π), coherent transform A_f(s)=⟨c_s|f⟩, H(f)=½∫|A_f|dμ, T=H(f)², J=∫|W_f(s)|d²s, and vacuum J=H=1. All formulas below are homogeneous. For a general normalized mixed ρ, T is the conventional (∫√Q_ρ)²/(8π). Previous integrated-parity and heat proofs (including endpoints and references) are in f19-integrated-parity-global-bound-2026-12-23.md.

**Parity and the vacuum coefficient.** For a definite-parity Bargmann function F, m=||F||₂ and K=2^{-N}, one has
  H(F)² ≥ 2m²−⟨F,KF⟩.
Indeed write H(F)² using independent circular Gaussian arguments, and change to their normalized sum and difference (z,w). The integrand |F((z+w)/√2)F((z−w)/√2)| is invariant when z,w are exchanged, since F has a parity. On |w|≤|z| integrate the submean bound in w about 0 to obtain (1−e^{−|z|²/2})|F(z/√2)|², and then multiply by 2 and integrate z. Bargmann orthogonality gives the stated thermal K.

The new simple observation is that on the EVEN subspace, K≤¼I+¾Π₀, with Π₀=|0⟩⟨0|. Thus if v=|⟨0|F⟩|, a=√7/2,
  H(F)² ≥ (7m²−3v²)/4 = a²m²−(a²−1)v².
The concave function x↦√(a²−(a²−1)x²) on [0,1] lies ABOVE the chord from (0,a) to (1,1), so
  H(F) ≥ a m−(a−1)v.
The zero vector is automatic. This inequality does not assert H(F)≥√2m for a vacuum-free even state.

**Integration without any thermal trace cost.** With 50:50 splitter B, let Φ=B(f⊗f), σ=Tr_rel |Φ⟩⟨Φ|, η_s=(⟨c_s|⊗I)Φ, and m_s=||η_s||₂. Because physical inputs are identical, all η_s are even, regardless of the parity of f. Passive coherent covariance gives
  |A_{η_s}(t)|=|A_f((s+t)/√2)A_f((s−t)/√2)|,
  |⟨0|η_s⟩|=|A_f(s/√2)|².
Therefore ∫H(η_s)dμ(s)=2T, while ∫|⟨0|η_s⟩|dμ(s)=2u² exactly (change s=√2x and coherent resolution). Integrating the preceding chord proves
  (1/√2)∫m_s dμ(s) ≤ b T+c u²,
  b=√2/a=√(8/7),  c=√2−b.
No inequality or approximation is used for the vacuum correction after taking the absolute value, in contrast to an integrated thermal-square-root bound.

**Heat comparison.** Nistal's equal-input splitter identity is W_σ(s)=π|W_f(s/√2)|², hence W_σ≥0, ∫W_σ=u⁴, ∫√W_σ=2√π J. Further Q_σ=e^{Δ/4}W_σ=m_s²/(2π), so ∫√Q_σ/(2√π)=(1/√2)∫m_s dμ. On ℝ² the existing heat-GN bound
  (∫√e^{Δ/4}p)²−(∫√p)² ≥(27π/8)∫p
for p≥0 is independent of parity and remains unchanged. One proof uses ||g||₄⁴≤[16/(27π)]||g||₂²||∇g||₂² (sharp Hausdorff–Young + weighted Hölder) and M'(t)=4||∇(e^{tΔ}p)^{1/4}||₂² for M=∫√(e^{tΔ}p). Bounded-support cutoffs then monotone convergence justify endpoints. Consequently
  J² ≤ (b T+c u²)²−k u⁴,   k=27/32.
For u>0, t=u²/T lies in [0,1] by the Wehrl bound; maximizing the quadratic b²+2bc t−(k−c²)t² over all real t is an admissible upper bound even without checking the interval, since k>c². This gives
  J/T ≤ b√[k/(k−c²)] = 1.15358901537225...
The quadratic's vertex lies at T/u²=(k−c²)/(bc)=1.9637050678823... . The statement with the rounded coefficient 1.154 is conservative. This replaces 1.307849675... in the prior certified estimate. It closes about 62.9% of the original Nistal √2-to-1 gap, not the full conjecture. For mixed normalized states, apply the pure uniform constant using convexity of J and concavity of T. The state-dependent envelope √((bT+c)²−k) is increasing and concave on T≥1, so it likewise passes to arbitrary normalized trace-class mixtures (infinite T is vacuous).

Primary references/inputs: Original F19 conjecture https://openquantumproblems.com/p/F19 and https://arxiv.org/abs/2611.30969. Physical splitter and factor conventions: Nistal, https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex . Sharp Hausdorff–Young theorem: https://doi.org/10.2307/1970980 . Existing proof in this research group supplied the parity lemma and heat-GN estimate; the new ingredient is the genuine even-subspace vacuum comparison and its exact integrated correction.