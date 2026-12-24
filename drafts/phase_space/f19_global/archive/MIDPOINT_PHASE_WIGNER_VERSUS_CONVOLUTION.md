# Exact midpoint phase formulation: the normalization loss and the Wigner sign use different phases

This is a two-variable reformulation, not a proof of the sharp inequality. Let Γ_a denote the circular complex Gaussian with density exp(−|z|²/a)/(πa). For a Bargmann input F with H=∫|F| dΓ₂<∞, write T=H², M=∫|F|² dΓ₁ and J=∫|W_f| in physical coordinates (vacuum W₀=π⁻¹exp(−|r|²)). Set ν=|F|Γ₂/H and let U,V be independent with distribution ν. Put
     
    m=(U+V)/2,   b=(U−V)/2,   φ(z)=arg F(z),
    κ=φ(U)+φ(V)−2φ(m),      θ=φ(U)−φ(V)+2 Im(m conjugate(b)).

Phases at zeros can be chosen arbitrarily, since the zeros form a planar null set for a nonzero F. Then

    M/T = E cos κ,         M/T = 2 E cos θ,
    J/T = 2 E_m | E[cos θ | m] |.

Consequently J≤T is exactly the following *integrated* comparison of two phase distributions:

    4 E_m (−E[cos θ | m])₊  ≤  E (1−cos κ)
                              = ½ E |e^{iφ(U)}−e^{2iφ(m)−iφ(V)}|².

Proof of the first identity. On removing the tilt |F(U)F(V)| from ν⊗ν, the Gaussian change (U,V)=(m+b,m−b) has law Γ₁(dm)Γ₁(db). At fixed m, F(m+b)F(m−b) is holomorphic in b; its angular mean on every circle equals F(m)². Rotate by exp(−2iφ(m)), then integrate its real part in b,m. Fubini holds by H²<∞. Equivalently if G=e^{−|z|²/2}F(z), its unnormalized ordinary convolution satisfies (G*G)(2m)=πe^{−|m|²}F(m)². Thus T−M is the deficit of the ordinary complex-valued L¹ convolution triangle inequality in exactly these units.

For the magnetic phase, the displaced-parity coherent-state representation reads
     
    π W_f(√2 Re m,√2 Im m) = e^{−|m|²} ∫ F(m+b) conjugate(F(m−b))
                                  × exp(m conjugate(b)−conjugate(m)b) dΓ₁(b).
     
It suffices to check polarized coherent-state generating functions and pass to the integral. The imaginary part integrates to zero by b↦−b. Dividing by the same positive conditional weight gives E[cos θ|m] with precisely the sign of the Wigner function; physical area dr=2d²m yields the two magnetic identities. The last formula follows from |x|−x=2(−x)₊. 

The pair-score formula in PAIR_SCORE_DIRICHLET_BUDGET.md computes the right side of this comparison by a positive Dirichlet kernel. The scale identity in NODAL_SCORE_OU_DEFECT_IDENTITY.md approaches the left side by its nodal heat production. These formulas alone do not justify centerwise comparison. The terms involve the sum and difference of different phases, and the conditional tilt depends on both endpoints; taking a modulus before the conditional average would already lose equality at the vacuum.