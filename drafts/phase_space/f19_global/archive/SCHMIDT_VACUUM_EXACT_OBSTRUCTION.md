# F19: exact failure of any bridge using only two-copy Schmidt coefficients and vacuum weight
Date: 2026-12-23. Working proof; not a counterexample to F19.

Conventions: coherent alpha plane, normalized pure state f, J(f)=integral of |W_f| with Lebesgue area, H(f)=integral |<z|f>| d²z/(2π). For vacuum, W_0(z)=(2/π)e^{-2|z|²} and H=J=1. Let B be the passive balanced splitter sending |α>|β> to |(α+β)/√2>|(α−β)/√2>. For each f let ρ_− be the reduced second-mode state of B(f⊗f).

**Claim.** No state-independent function of the whole Schmidt coefficient sequence of B(f⊗f) and the relative vacuum weight <0|ρ_−|0> can intermediate J(f)≤Φ≤H(f)² for every pure input. This remains true if the vacuum weight is replaced by all vacuum spectral moments <0|ρ_−^k|0>, or equivalently the complete spectral measure of ρ_− at vacuum. No assumptions of continuity or differentiability of Φ are needed.

For the one-photon input, B(|1>|1>)=(|2>|0>−|0>|2>)/√2 up to phases. Thus ρ_− is half the projector onto span{|0>,|2>}, with the two Schmidt coefficients 1/√2. The vacuum belongs to this span: its weight is 1/2 and its kth spectral moment is 2^{-k} for k≥1. The radial coherent wavefunction has modulus r e^{-r²/2}; hence H(|1>)=∫₀∞ r²e^{-r²/2}dr=√(π/2). For reference, the one-photon Wigner integrates in absolute value to 4e^{-1/2}−1>√2: even the proposed direct bound by the sum of Schmidt coefficients is false here.

For t>0 real let f_t=(|t>−|−t>)/√[2(1−e^{-2t²})]. The splitter output equals (|c_t>|0>−|0>|c_t>)/[2(1−e^{-2t²})], with c_t=|√2t>+|−√2t>. Subtracting its vacuum component from c_t does not change this antisymmetric tensor. The resulting nonzero vector is orthogonal to vacuum; normalizing shows the two Schmidt coefficients are exactly 1/√2 and ρ_−=1/2 times the projector onto span{|0>,c_t}. Consequently all Schmidt and vacuum data just specified coincide exactly with the one-photon data at every finite t.

To exhibit strict separation take t=3. Write G_a(x+iy)=(2/π)e^{-2[(x−a)²+y²]}. The cat Wigner is (D−C)/(1−e^{-2t²}), where D=(G_t+G_{−t})/2, C=G_0 cos(4ty). This follows by direct coherent cross Wigner, or represents a normalized Wigner since ∫D=1 and ∫C=e^{-2t²}. For S={|x|<t/2}, ∫_S D≤Φ_N(−t) while ∫_{S^c}|C|≤2Φ_N(−t), because the marginal x of G_a is N(a,1/4). Hence ∫ min(D,|C|)≤3Φ_N(−t). The absolutely convergent Fourier series
|cos u|=2/π + (4/π)Σ_{k≥1}(-1)^{k−1}cos(2ku)/(4k²−1)
with centered Gaussian y of variance 1/4 yields ∫|C|≥2/π: after averaging the correction is an alternating decreasing sum, its kth term weighted by e^{-8k²t²}. Since |D−C|≥D+|C|−2 min(D,|C|), one obtains
J(f_t)≥[1+2/π−6Φ_N(−t)]/[1−e^{-2t²}].
At 3, the Gaussian Mills bound Φ_N(−3)≤e^{-9/2}/(3√(2π))<0.00148 gives J(f_3)>1.627>π/2=H(|1>)². The simple reverse triangle upper bound is (1+∫|C|)/(1−e^{-2t²}); the two combine to give the exact separated limit J(f_t)→1+2/π. A common bridge Φ from the identical data would have to be simultaneously at least 1.627 and at most 1.571, a contradiction.

This counterexample concerns a proposed proof mechanism, not J(f)≤H(f)² for either state. The eigenfunctions of the cat and Fock marginals are not the same; phase-space-resolved data can distinguish them. No claim of priority or universality beyond the specific information loss stated above.