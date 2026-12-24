# Physical single-input splitter: curvature, local positivity and amplitude coercivity

Private mathematical research note, 2026-12-23. These identities hold for every normalized pure single-mode input of finite H. They are not the conjectured sharp Wigner inequality.

## Definitions
Use ordinary Bargmann functions F(z)=Σ c_n z^n/√(n!), phase measure dμ=d²z/π, Gaussian dγ=e^{−|z|²/2}dμ/2, p=e^{−|z|²}|F|², ∫p dμ=1. H(F)=∫|F|dγ. After a balanced beam splitter U on f⊗f, write
η_s(ξ)=e^{−|s|²/2}F((s+ξ)/√2)F((s−ξ)/√2), m_s=∥η_s∥₂, e_s=⟨η_s,2^{−N}η_s⟩; conjugation of the coherent label according to convention has no effect. Put a_n(s)=⟨n|η_s⟩. All odd relative coefficients vanish. For normalized f we have
∫m_s²dμ=1, ∫|a₀(s)|dμ=2, ∫H(η_s)dμ=2H(f)², and H(η_s)≤1 by scalar Cauchy–Schwarz on the two reflected copies of |A_f|. Also m_s²=2(p*p)(√2s) and H(η_s)=(√p*√p)(√2s), where convolution uses μ. At each center, ∫R_s/(H(η_s)+√(2m_s²−e_s)) converts an additive H² excess into an amplitude-level H excess; no normalization by integrated intensity is needed.

## A complete tower of soft two-angle coefficients
For any even relative Bargmann vector G, let m=∥G∥₂, e=⟨G,2^{-N}G⟩, P(z,w)=G((z+w)/√2)G((z−w)/√2), D={|w|≤|z|}, P_j(z)=[w^j]P(z,w). Symmetry gives H(G)²=2∫_D|P|dγ(z)dγ(w). The angular constant term alone yields 2∫_D|P_0|=2m²−e. Define B_jk=√((2j)!(2k)!)[z^{2j}w^{2k}]P and h_n=H(|n⟩)=2^{n/2}Γ(1+n/2)/√(n!). Apply the coefficient Hardy–Carleman bound avg_θ|g|≥(Σ |g_j|²/(j+1))^{1/2} first to w²; leave its zeroth component untouched. For each k≥1 apply the same bound to z². Integrate and apply vector-valued Minkowski first by angle and then by radii. Nonnegative convergence justifies truncations in the ℓ² estimate. With independent gamma variables of unit rate, this proves
H(G)^4 ≥ (2m²−e)² + Σ_{k≥1,j≥0} C_jk² |B_jk|²,
C_jk=2 h_{2j}h_{2k} Pr[Γ(j+1)≥Γ(k+1)]/√((j+1)(k+1)).
Gamma weights follow by changing |z|²/2 and |w|²/2 to independent unit exponentials before the monomial size bias. See TWO_ANGLE_PARITY_CURVATURE.md for independently derived scalar global constants. This is not an unproved conjectured operator positivity statement on arbitrary entangled vectors.

## Curvature integrated over all physical slices
Given an analytic g on the circle, H¹ factorization into equal-norm H² factors and the 2×2 contraction [[1−q²,q],[q,0]] imply avg|g|≥(1−q²)|g₀|+q|g₁| for 0≤q≤1; complex phases are absorbed in the factor rotations. Apply to w² (so symbols g₀=P₀(z), |g₁|=|w|²|P₂(z)|). Optimizing q yields an additive nonnegative excess |P₀| ψ(|w|²|P₂/P₀|), ψ(t)=t²/4 for t≤2 and t−1 otherwise. Here P₂/P₀=(log G)''(z/√2)/2. Define R(G)=2∫_D |P₀| ψ(|w|² |(log G)''(z/√2)|/2)dγ(z)dγ(w). Then H(G)²≥2m²−e+R(G). At zeros of P₀ either take the perspective limit or use the original optimizing formula; no zero singularity is asserted.

Let L(u)=(log F)''(u) off its zeros. Inserting the physical slice G=η_s, use u=(s+z/√2)/√2, v=(s−z/√2)/√2. Then z=u−v, s=(u+v)/√2, dμ(s)dγ(z)|P₀(z)|=p(u)p(v)dμ(u)dμ(v) exactly. It follows that
∫R(η_s)dμ(s)=2 E_{u,v iid p} ∫_{|w|≤|u−v|} ψ(|w|²|L(u)+L(v)|/4)dγ(w).
The square-integrated relative-two probability is P₂=∫|a₂|² dμ(s)=∫p²|L|²dμ(u), whereas its amplitude norm is ∫|a₂|dμ(s)=√2∫p|L|dμ(u). Distinguish both. A small universal P₂-only lower bound: since p≤1 and p|L|=|√2d₀d₂−d₁²|≤1 for displaced coefficients of a unit vector, E_p|L|≥P₂. For independent X=L(u),Y,Z with the same law, 2X=(X+Y)+(X+Z)−(Y+Z) implies E|X+Y|≥(2/3)E|X|. Removing |u−v|<d costs ≤2d² E|X| (the p-mass of any such ball is ≤d²). Convexity then bounds ∫R below by 2∫_{|w|≤d}ψ((|w|²/4)(2/3−2d²)P₂)dγ(w) when d²<1/3. The amplitude estimate below guarantees integrability. This small intensity-only lower bound cannot by itself control arbitrarily many weak, escaping coherent satellites.

## A local family of exact inequalities for physical relative Fock populations
For any pure input g (need not be normalized), W_rel(r) of the reduced relative output from U(g⊗g) is π⁻¹|⟨g,D(√2r)g⟩|²≥0. This follows by evaluating relative displaced parity: relative parity becomes the swap of the two identical inputs, dressed with opposite displacements. In particular the angularly averaged W_rel is positive. A Fock state's Wigner symbol is (−1)^n π⁻¹ e^{−|r|²}L_n(2|r|²); relative parity is even.

Choose 0<q<1 and any center b. Identically filter both copies by g=q^{N/2}D(−b/√2)f. U intertwines these filters with q^{(N_sum+N_rel)/2}D_sum(−b). On the sum output use the positive Gaussian representation D(b) q^N D(b)*=(1/q)∫exp[−(q^{-1}−1)|s−b|²]|s⟩⟨s|dμ(s), verified on the centered Fock diagonal; the angular Laguerre sign inequality gives
∫e^{−(q^{-1}−1)|s−b|²} Σ_{n even} q^n L_n(t)|a_n(s)|² dμ(s)≥0 for every t≥0.
The passage through the series is dominated by |L_n(t)|≤e^{t/2}, a diagonal matrix element of unitary displacement. At t=2, L₂(2)=−1. With normalized G_c(s)=c exp(−c|s|²), c=q^{-1}−1, this gives
q² G_c*|a₂|² ≤ G_c*(|a₀|²+ euler_e q⁴ ∥P_{≥4}η∥²).
Averaging over all centers gives the unweighted marginal inequality or its Gaussian-window versions; this does not assert Wigner-positive individual slices.

## Uniform amplitude-level absolute continuity: no large amount of pure-2 leakage on tiny vacuum mass
For the displaced input coefficients d_n(u)=⟨n|D(−u)f⟩, set s₁=d₁/d₀=F'/F−bar u, t₂=d₂/d₀=(F''/F−2bar u F'/F+bar u²)/√2; L=√2t₂−s₁². On the zero set use the almost-everywhere definitions. Resolution of the identity by displaced Fock windows gives E_p|s₁|²=E_p|t₂|²=1. The identity ∂_{bar u}(p s₁ |s₁|^α) followed by integration gives
(1−α/2) E_p |s₁|^{α+2} ≤ (1+α/2) E_p|s₁|^α +(α/√2) E_p[|s₁|^α |t₂|], 0<α≤1.
Indeed ∂_{bar u}p=p bar s₁, ∂_{bar u}s₁=−1 and ∂_{bar u}bar s₁=bar L. Substitute bar L=√2 bar t₂−bar s₁²; the remaining mixed term has modulus ≤(α/√2)|s₁|^α|t₂|. For polynomials, excising disks about a zero of multiplicity k incurs boundary O(r^{2k−α}), and the outer Gaussian tail vanishes. The expression is C¹ at s₁=0 for α>0. For a general normalized Bargmann vector use finite Fock truncations, compact-uniform derivative convergence off zeros, Fatou and E|d₂/d₀|²=1; the following uniform estimates pass to the limit.
Choosing α=1 gives E_p|s₁|³≤3+√2 by Cauchy–Schwarz. Minkowski yields ∥L∥_{L^{3/2}(p)}≤√2+(3+√2)^{2/3}=:D. For every measurable set E of physical centers,
∫_E |a₂(s)|dμ(s) ≤ √2 D [ (1/2)∫_E |a₀(s)|dμ(s) ]^{1/3}.
This controls amplitude carried by slices, not merely its L² intensity, uniformly over all ranks. It excludes order-one mode-2 mass supported where integrated vacuum amplitude tends to zero. The bound is not numerically sharp enough by itself for the conjecture.

## Why normalizing the slices need not preserve the Gaussian positivity test
For f=|1⟩, η_s=e^{−|s|²/2}(s²−ξ²)/2 and m_s=e^{−|s|²/2}√(|s|⁴+2)/2. The function 1/m_s on a real line has branch singularities at s⁴=−2. A positive mixture of a fixed Gaussian G_c finite on the real plane instead has an entire extension to the complexified line, bounded at x+iy by e^{cy²} times its value at x. Even a pointwise limit of such mixtures at the same c has this property: on real intervals e^{cx²}(G_c*ν)(x) is log-convex, giving local uniform bounds from endpoints; apply the complex bound and Montel. Hence 1/m_s in general is not, and cannot even be approximated pointwise everywhere by, a positive fixed-width Gaussian mixture. The physical localization inequalities above cannot simply be integrated against 1/m_s on grounds of positivity.

These structural constraints do not prove the sharp constant, nor do they supply an original F19 violating state.