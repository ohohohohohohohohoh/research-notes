# Gaussian dual: high-purity reduction for all sign masks (not the full F19 inequality)

Private mathematical note, 2026-12-23. For the fixed dual Gaussian p₀, the proposed majorant is ⟨f,2ᴺf⟩: see WEIGHTED_SPECTRAL_BACKWARD.md. The following test is independent of the Wigner sign mask. It is not established for all f and does not extend automatically to arbitrary p.

Normalize d=2^{N/2} f to have unit Hilbert norm. In particular d need not be the normalized physical f. Write Ψ=U(d⊗d), a balanced splitter, with sum/relative number operators N₊,N₋. The actual splitter for f⊗f has vector 2^{−(N₊+N₋)/2} Ψ. Its reduced sum output σ obeys Wσ(z)=π|W_f(z/√2)|² in physical coordinates. By Cauchy–Schwarz against the Gaussian e^{−s|r|²}, for 0<s≤2/3,
J(f)²≤(π/s)∫e^{s|r|²}|W_f(r)|²dr=(1/2s)∫e^{s|z|²/2}Wσ(z)dz.
The Weyl operator for the radial symbol e^{s|z|²/2} has Fock diagonal (1−s/2)⁻¹ ((1+s/2)/(1−s/2))ⁿ; this follows from integrating e^{−(1−s/2)|z|²}(−1)^n L_n(2|z|²)/π or its generating function. Thus
J(f)² ≤ [s(2−s)]⁻¹ ⟨Ψ|[(2+s)/(2(2−s))]^{N₊} 2^{-N₋}|Ψ⟩.
At s=2/3 this reads J(f)²≤(9/8)⟨2^{-N₋}⟩. For unbounded Fock support, first truncate d; f_N→f in H since H(g)²≤⟨2ᴺg⟩ for this Gaussian weight by Cauchy–Schwarz, and J converges by the known finite universal Wigner bound or pointwise Fatou. The right-hand operator is bounded throughout the displayed parameter range. As a check, a vacuum input at general s gives the familiar 1/[s(2−s)]≥1.

Relative parity is even, so 2^{-N₋}≤¼I+(¾)|0₋⟩⟨0₋|. In particular J(f)≤⟨f,2ᴺf⟩ whenever P₀:=Pr_Ψ[N₋=0]≤23/27. This is nontrivial for every sign mask. The relative vacuum projection norm is P₀=2∫|⟨z|d⟩|⁴dμ(z). Let τ=max_z |⟨z|d⟩|², attained since coherent amplitudes are continuous and vanish at spatial infinity. P₀≤2τ. Simultaneously displacing both d copies does not change the relative state. Choose the maximum at z=0 and the phase so that d₀=√τ; stationarity forces d₁=0.

The n-photon sum output, relative vacuum, has amplitude Σ_j 2^{−n/2}√(n choose j)d_j d_{n-j}. For n≥2, combine the two endpoint terms into coefficient 2^{1−n/2} times d₀d_n, and discard j=1,n−1 since d₁=0. The squared-row sum on d₀d_n and the remaining d_j d_{n-j} is at most 1: for n=2 it is 1, for n=3 it is 1/2, and for n≥4 it is 1−(2n−2)/2^n. Cauchy on each total number followed by summation gives P₀≤τ²+τ(1−τ)+(1−τ)²=1−τ(1−τ). Thus after the cutoff P₀>23/27 we have τ>23/54 from P₀≤2τ, and τ(1−τ)<4/27 from the other bound. The low root is already excluded, so
τ>(1+√(11/27))/2≈0.819.
Consequently any fixed-Gaussian dual violator would have to have its *weighted vector d* close to the coherent manifold in this fidelity sense. It is not valid to replace d by f or infer a universal F19 result.