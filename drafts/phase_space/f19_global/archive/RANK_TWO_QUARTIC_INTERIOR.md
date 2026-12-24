# Strict F19 certificate on an interior five-parameter rank-two box
Working proof, 2026-12-23. This is NOT a proof for the entire rank-two sector or for all states.

Take f=(|0⟩+b|1⟩+d|2⟩)/√N, with N=1+|b|²+|d|². In axes in which squeezing is real, let t=tanh r be its signed parameter, and g=√(1−t²). Throughout the box
    |Re b−1|, |Im b|, |Re d−1|, |Im d|, |t| ≤1/16
the normalized squared Husimi amplitude minus Wigner L¹ is at least 22192344367943993814086798317994899 / 2^120 > 0.01669. Arbitrary overall phase, nonzero scale, output rotations and displacements are understood. The cap is not invariant under arbitrary input rotations unless represented in the squeeze axes.

## Symbol formulas
For an unnormalized general f=(c,b,d), N=|c|²+|b|²+|d|², let real X,Y be independent standard normals. With w=X+iY and P(w)=c+bw+dw²/√2, the unsqueezed vacuum-Gaussian Wigner ratio is S_f=|P|²−|P'|²+|P''|²/2, and J(f)=E|S_f| is conserved under Gaussian unitaries. In squeezed Husimi coordinates w_t=√(1+t)X+i√(1−t)Y, write P_t=c+bw_t+d(w_t²−t)/√2; then A(S_r f)=E|P_t|/√g. This follows directly by applying the squeezed creation operator twice to the squeezed vacuum; it gives (z²/cosh² r−t)/√2 for |2⟩ before the Gaussian variance change.

## Frozen anchor and exact inequalities
Use 42 intervals on each real axis: disjoint intervals formed by −∞, −5, −4.75, …, 5, ∞; any endpoint allocation is immaterial. Include all 1764 product cells B, with normal probability p_B. At the anchor h=(1,1,1), t=0 freeze the phase η_B=E_B P_0(h)/|E_B P_0(h)| and τ_B=√(E_B S_h²)/3, strictly positive in every cell (checked). For any f put
  L=Re Σ p_B conj(η_B) E_B P_t(f) /√g,
  K_f=Σ p_B E_B S_f²/τ_B,
  T=Σ p_B τ_B.
Then A≥L from the triangle inequality, and J≤(NT+K_f/N)/2 from 2|S|≤Nτ+S²/(Nτ) pointwise. Whenever L≥0 and 2NL²−N²T−K_f>0, F19 is strict. At t=0 all terms of the last certificate are homogeneous quartics in real f. Each S_f is linear in 9 real Hermitian coefficient coordinates. Thus K_f is a single 9×9 symmetric Gram quadratic form in those coordinates. There is no grid replacement of the sign of W or of the modulus of P in this proof; the frozen inequalities control the full cells.

## Outward error and box validation
The verifier uses exact integer computations with outward dyadic interval scale 2^120. Machin's identity and adjacent alternating arctangent series enclose π. Conditional normal raw moments through degree 8 are calculated by the standard integration-by-parts recurrence. Finite endpoint CDF and Gaussian density use adjacent alternating Taylor sums of orders 100 and 101 at |x|≤5, where both omitted tails decrease; normal tail CDFs at ±∞ use total mass and infinity endpoint density zero. Reciprocals require positive intervals; square roots are outward integer square roots. Anchor phases and τ's as defined are enclosed. Thus the weighted Gram and the six real and six imaginary phase-weighted moments have rigorous bounds.

For the useful centered test the quartic Q at t=0 is first expanded about b=d=1 in x=(Re b−1, Im b, Re d−1, Im d). Bound each monomial in the real box, preserving positivity for even powers; every coefficient is interval-enclosed. To account for nonzero t, write numerator of L as L0+(√(1+t)−1)U+(√(1−t)−1)V+t M+(g−1)G; U,V,M,G are real linear functions of f and the frozen phase-weighted cell moments, given explicitly in the code. On |t|≤h their absolute perturbation is bounded by
 E=(|U|+|V|)h/(1+√(1−h)) + |M|h + |G|h²/(1+√(1−h²)).
The proof first checks L0>E and then can drop the denominator √g≤1 in the lower bound. Hence the unnormalized quartic loses at most 4N |L0|E (drop the positive square of the perturbation). Dividing resulting positive slack by 2N² gives the claimed physical normalized deficit.

The intentionally inflated target 1.15J at the anchor is not accepted. The same proof with all five radii enlarged to 1/12 returns an inconclusive lower bound; no counterexample follows. Direct uncentered interval arithmetic only certifies a radius 1/512 at this anchor, illustrating why preserving polynomial cancellations matters. A practical finite covering proof would still require many adapted anchors, local high-resolution treatment or an analytic cover of narrow nearly-Gaussian regions, and an independent covering check for the whole parameter domain. No such complete cover is claimed.

Standalone code verify_rank2_quartic_interior.js and output rank2_quartic_interior_result.json. Run with Node.js, no dependencies, no files written or network calls. No public upload.