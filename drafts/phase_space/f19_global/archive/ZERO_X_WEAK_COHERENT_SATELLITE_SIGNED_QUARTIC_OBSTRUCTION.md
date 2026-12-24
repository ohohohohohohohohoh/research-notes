# A true zero-flux-excess family separates the signed fourth moment from the rank-one slope budget

**What this rules out.** Pure-state optical moments through order six, the actual nodal-gradient-weighted slope deficit from PURE_PARITY_CCR_WEIGHTED_NODAL_QUARTIC_BUDGET.md, and even the exact scalar constraint X=N−(J/T)D=0 do not bound the frozen signed fourth-order OU coefficient from above. The construction uses ordinary pure Gaussian superpositions at finite separations, not finite Fock cutoffs and not unphysical independent moment tables. It does not give an F19 counterexample: the constructed ratios stay strictly below one and these states are not ambient maximizers. A positively weighted *second spatial moment* of the nodal gradient does detect the missing quartic.

## 1. Singular perturbation that is small in the full third optical jet

Use physical [Q,P]=i, W_0=e^{−|r|²}/π, r=(q,p). Write D(L,0) for a physical translation by L and z=(q+ip)/√2 for a coherent label. For a normalized, fixed Gaussian superposition h (allow different positive widths) take
   f_L=(h+ε_L D(L,0)h)/||h+ε_L D(L,0)h||,   ε_L=L^(-7/2).
All estimates hold uniformly on a compact continuous family of such h with Gaussian parameters in a compact nondegenerate set; a real relative phase can be fixed and the normalizing factor tends to one. Every Gaussian-polynomial derivative estimate used below has a common integrable Gaussian envelope, with constants allowed to depend on the fixed core family, not on L.

Each monomial of physical Q,P of degree k≤3 on the weak satellite has norm O(ε_L(1+L)^k)=o(1). Consequently all Gram products up to total degree six converge to their core values. The fourth optical Gram residuals U,V2,Z in a centered Williamson frame converge on any chosen subsequence of cores with ν>1/2, and remain bounded on a compact such family; choose the continuous positive Williamson normalization rather than an unconstrained auxiliary rotation. Corresponding Hilbert normalizations tend to one, indeed their squared norms are 1+ε²+O(ε exp(−cL²)). Centering by the amplitude mean if desired is a bounded common shift; its value relative to the core center is O(ε L).

The coherent envelope of the sum differs in L¹, with any fixed polynomial weights, from the sum of its two individual absolute envelopes by O((1+L)^C exp(−cL²)). This follows from ||a+b|−|a|−|b||≤2 min(|a|,|b|), dividing space at a distance proportional to L from the original center. Thus the normalized ν_L of absolute coherent amplitude has mixture weights 1/(1+ε), ε/(1+ε) up to this negligible error, with the second component translated in z by L/√2. For d=|U−V|²/4 under two independent ν_L draws, we have Ed=O(1+εL²)=O(1) and
   Ed²/(ε L⁴) → 1/32.                                              (1)
The probability of one draw from each component is asymptotic to 2ε, and there d²=L⁴/64+O(L³(1+|fluctuations|)^4); same-component fourth moments are O(1). Since εL⁴=L^(1/2) diverges, the core fourth moment is negligible in (1).

## 2. Signed fourth derivative and the positive radius-squared flux

Write b_L=sign W_{f_L}. The unnormalized Wigner density decomposes *exactly* into the original core, ε² times its translate, and
   2ε cos(Lp+φ_L) W_h(r−(L/2,0)).
No chirp-envelope approximation is needed here; the two core states in this last overlap are actual identical translations. A constant phase is harmless. On the midpoint tube, e.g. |r−(L/2,0)|≤L/8, both nonoscillatory diagonal terms are exponentially negligible. In using b_L times the oscillatory factor, the inequality |sign(u+e)u−|u||≤2|e| avoids any assumption on the Gaussian core's Wigner zero set. Outside that tube Gaussian tails of the cross and all needed derivatives decay exponentially. ∫ |cos(Lp+φ_L)W_h|→(2/π)J(h) by Riemann–Lebesgue, uniformly for the compact core family by L¹ approximation.

The leading term in Δ² of the displayed cross is L⁴ times itself; the derivatives landing on its envelope have L¹ size O(ε(L³+1)). Diagonal Δ² terms have bounded L¹. Consequently
   ∫ b_L Δ²W_{f_L} /(ε L⁴) → (4/π) J(h).                           (2)
Limits with varying cores mean the difference between the two sides tends to zero. Likewise J(f_L)→J(h), T(f_L)→T(h), N(f_L)→N(h) using the same decomposition and εL²=o(1); for the diagonal-core sign convergence use dominated convergence away from the null zero set of the analytic nonzero W_h, or use only a fixed-endpoint core in the sign test below. D(f_L)→D(h) by the centered coherent-amplitude variance formula and εL²=o(1).

For the Kato measure λ_L=(Δ|W_{f_L}|−b_LΔW_{f_L})/2 (physical W units), positivity and the total integral imply λ_L(R²)=2N(f_L)=O(1). On regular curves dλ_L=|∇W|ds, and unneeded possible singular measure could only increase the bound. Therefore the ACTUAL integrated slope deficit in the CCR note is bounded by a fixed multiple of this quantity, also after a uniformly bounded Williamson change of coordinates (use the transformed Δ and the analogous O(1+εL²) bound). No positive lower bound on the sign variation of the weak tail was assumed.

By contrast, Gaussian tails permit distributional integration by parts against |r|²:
   ∫ |r|² dλ_L = (4J(f_L)−∫ |r|² b_L ΔW_{f_L})/2.
The cross term of Δ is −L² times the original fringe; all remaining envelope terms are o(εL⁴) after multiplication by |r|². At the midpoint |r|²=L²/4+O(L|r−mid|+|r−mid|²). The distant diagonal's weighted Laplacian is O(ε² L²), the origin diagonal O(1). Thus
   ∫ |r|² dλ_L/(εL⁴) → J(h)/(2π).                                   (3)
Both (2) and (3) are exact leading limits of physical quantities and do not use an assumed absence of near-critical crossings.

## 3. The zero-excess condition can be exact

For any state use R=J/T, and define its frozen signed second-order diagnostic
   K₂=RT[1−2Ed+Ed²/2]+N/4−(1/128)∫ sign W Δ²W .
This definition is the t² coefficient of the frozen support in FROZEN_SIGN_UNCONDITIONAL_OU_TERMINAL_EXPONENT_TWO.md even when the state is not an optimizer. Equations (1) and (2) yield
   K₂/(ε L⁴) → (1−2/π)J(h)/64 >0.                                  (4)
Dividing by (3) gives the universal limiting ratio (π−2)/32 in this example, using *physical* W. In particular an inequality upper bounding K₂ by a constant times the radius-weighted flux plus bounded core-jet data would require a coefficient at least (π−2)/32 here. This is a necessary coefficient, not a proposed sufficient one.

To impose X=N−RD=0, choose the h from a compact family depending on s∈[0,2]:
   h_(A,s) ∝ D(A,0)U_s|0〉+D(−A,0)U_(−s)|0〉,
with large but then FIXED A. Here U_s is a real-axis squeeze, rotated quadratures unnecessary. As A→∞, the coherent-amplitude masses of the two main packets are equal. Their normalized individual H² is cosh s, individual J=1, joint cross ∫|W(U_s vac,U_(−s)vac)|=√cosh(2s), and the separated oscillatory real cross pays the factor 2/π. Hence
   R(h_(A,s)) → (j_s+ρ_s)/2,
   N(h_(A,s))/D(h_(A,s)) → ρ_s,
   j_s=1/cosh s,   ρ_s=2√cosh(2s)/(π cosh s).
Proof of the second limit: the unnormalized cross is modulated with physical frequency 2A and the only O(A²) contribution to N=−∫ b ΔW/4 is (4/π)A²√cosh(2s); D∼2A²cosh s by H² and centered physical amplitude variance. Normalization of h cancels. The envelope may now be complex/chirped since these two main packets differ, but uniform oscillatory absolute-value averaging follows from approximating the smooth cross on compact rectangles and integrates to (2/π) of its L¹ norm. All estimates are uniform on the compact s range by gaussian bounds and uniform approximation. These facts are also derived in NODAL_TRANSFER_FIXED_JET_FACTOR_TWO_OBSTRUCTION.md.

At s=0, ρ<j; at s=2, ρ>j. Choose once and for all A large enough that the signs of X at these endpoints are strictly opposite and R<.96 on the whole compact interval (the limit obeys R≤(1+2√2/π)/2<.951). Every h has positive D. With f_(L,s) generated by adding the weak satellite to h_(A,s), for large L the signs at the endpoints persist and R<.97 everywhere. At fixed L the functions J,T,N,D are continuous in s. For N this follows because zeros of a nonzero real-analytic W_h have zero plane area and all Wigner Laplacians have locally uniform integrable bounds (likewise for f_(L,s)). The intermediate value theorem gives some s_L with X(f_(L,s_L))=0 **exactly**, without requiring uniqueness. The family of cores is compact; (1)–(4) still hold with core h_(A,s_L) and the uniform positive lower bound J(h)≥1. Thus (4) diverges although third optical jets are bounded and the radius-free gradient-weighted deficit is bounded.

The example was not optimized in the full set of wavefunctions, nor is the tilt Hessian claimed to vanish or a replica sign inequality claimed to be sharp. It rules out only an a priori upper control on K₂ from bounded jets, the scalar equality X=0, and the radius-free slope budget. The natural next target retains the |r|²-weighted flux, or the full signed Euler rows, rather than dropping the separation scale.