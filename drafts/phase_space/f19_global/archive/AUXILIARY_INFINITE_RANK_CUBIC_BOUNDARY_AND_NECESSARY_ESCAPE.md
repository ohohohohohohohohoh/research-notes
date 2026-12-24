# Conditional sharp coherent boundary at infinite stellar rank; necessary escape if the cubic boundary is exceeded
Private addendum to AUXILIARY_FIXED_STELLAR_RANK_SHARP_COHERENT_BOUNDARY_AND_COMPACT_SUPERLEVELS.md, 24 Dec 2026. No finite-rank, polynomial or root-count hypothesis. This is a boundary statement about the actual auxiliary C, not a proof about any noncoherent global maximizer. All quantities are in the physically displaced coherent-peak chart, not arbitrary lab coordinates.

Use exactly the conventions of UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md, §§1–2. Along a noncoherent sequence with D/M→0, center at its maximum coherent amplitude and set F=1+h, h(0)=h'(0)=0. Write a=H(F)²−1→0, y=||h||²≤a, M=1+y, D=a−y. Expanding h=∑ h_j z^j/√(j!), put E_b(h)=∑ b^j|h_j|², so E₂=∫|h|² e^{-|z|²/2}dμ/2, allowed to be infinite.

**Result 1.** If E₂(h)=O(a^δ) for some fixed δ>0, then limsup C≤5/27. In particular the result holds if E_b(h) is uniformly bounded for any fixed b>2, without a rank bound: by Hölder E₂(h)≤y^{1−θ}E_b(h)^θ with θ=log(2)/log(b)<1. The bound 5/27 is sharp in this class, e.g. the small third-Fock perturbation F=1+εz³. For this example the coherent maximum is at zero for small |ε| (bound p by e^{-r²/2}(1+|ε|r³); inf_{r>0}(e^{r²/2}−1)/r³>0).

**Result 2.** Without any E₂ assumption, if liminf C≥5/27+Δ for Δ>0 on a particular sequence, then for every fixed 2<s<4, writing R=√(s log(1/a)), the same sequence satisfies
   liminf  a^{-1} ∫_{|z|>R} e^{-|z|²/2}|h(z)| dμ ≥ Δ,
   liminf E₂(h)/a^{2−s/2} ≥ Δ²/4.
Thus any near-coherent excess above the cubic threshold must put order a of coherent amplitude outside *every* such growing disk. In particular its E₂ cannot decay at any fixed positive algebraic rate in a. These are necessary conditions; the tail need not have any specified shape.

**Proof.** The previously established compactness gives, after extraction, h/√a→g strongly in H and Hilbert norm, g_0=g_1=0, E₂(g)≤2, and y/a→||g||²≤1/2. In particular w_h/a→w_g strongly in L¹ by the polarized Wigner H-continuity. The prior inner expansion with z=2m gives
   I_inner = 1/3+a ∑_{j≥2}i_j|g_j|²+o(a).
For completeness the choice s=7/2 there can be replaced by every 2<s<4. In precisely the estimates of §§1–2, K_f/K₀≥1−o(1) for |m|≤R/2 follows from the submean Orlicz bound O(a exp((R/2+1/8)²/2))=o(1). The quadratic error ∫|δ₂|²/K_f is O(a² exp(R²/4))=o(a), and the non-small-|h| contribution in the δ₁ tail is o(1) since a exp(R²/4+O(R))=o(1). The discarded outer frozen terms are o(a) since exp(−R²/2)=o(a), exp(−R²/4)=o(√a), and the same Orlicz tail controls the cross term. All local limits and harmonic diagonalization are unchanged.

Now w_f=w₀+2 Re w_{0,h}+w_h and |w_f|≤K_f. Outside the disk |2m|≤R the vacuum mass is O(exp(−R²/2))=o(a), and the w_h mass absolute is o(a) by the L¹ tightness just noted. Since |w_{0,h}(m)|=p_h(2m), the positive remainder satisfies
   0≤ I_outer ≤ ∫_outer |w_f| dμ ≤ (1/2)∫_{|z|>R}p_h(z)dμ + o(a).
If E₂ is finite, Cauchy gives ∫_{|z|>R}p_h dμ≤2√(E₂(h))exp(−R²/4).
Given δ, choose max(2,4−2δ)<s<4. The last bound is O(a^{δ/2+s/4})=o(a). Then I_outer=o(a). From i_j−1/3≤(5/27)(2^{j−1}−1) and E₂(g)≤2:
   ∑(i_j−1/3)|g_j|² ≤ (5/27)(E₂(g)/2−||g||²) ≤ (5/27)(1−||g||²).
The denominator D/a→1−||g||²≥1/2 proves Result 1, along any subsequence. If equality in the form C→5/27 occurs under this no-escape hypothesis, every such subsequential g has only its cubic mode, with |g_3|=1/2: equality is required in E₂(g)≤2 and in every modal estimate, with strict estimates except at j=3. In particular y/a→1/4 and D/a→3/4. This concerns the strong H/Hilbert tangent, not convergence in E₂.

For Result 2, the same inner estimate gives liminf I_outer/a≥Δ(1−||g||²)≥Δ/2 along any convergent subsequence. The upper estimate I_outer≤(1/2)∫ p_h+o(a) gives the first necessary inequality. Cauchy gives the second, trivial if E₂=∞. Extraction from arbitrary subsequences proves the liminf claims. This is compatible with the independent unconditional all-rank bound √3/8; no claim that 5/27 is the unrestricted boundary is made.
