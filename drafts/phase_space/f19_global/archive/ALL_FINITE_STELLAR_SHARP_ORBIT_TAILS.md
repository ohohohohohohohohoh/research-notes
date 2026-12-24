# Sharp endpoint near the Gaussian orbit at every fixed finite stellar rank

Private mathematical addendum, 23 December 2026. This is an exact-constant-one exclusion principle, not an all-state proof. The rank-one theorem has a separately verified complete proof.

Let V_n=span{|0>,...,|n>}, and f in V_n normalized. Write r=(1−|<0|f>|²)^{1/2}. In F19's normalization J=||W||₁, T=(∫√Q)²/(8π), H=√T. For each fixed n≥1 there exist ε_n>0, s_n<∞ such that:

1. If 0<r<ε_n, then J(Uf)<T(Uf) for every one-mode Gaussian unitary U, simultaneously, including arbitrary squeezes, displacements and relative rotations.
2. For every normalized f∈V_n, the same strict inequality holds if the magnitude of the squeezing in U exceeds s_n, without any smallness assumption on r.

Consequently for each fixed n, the still-unknown part of the sharp-conjecture verification on Gaussian images of V_n lies in a compact set of nonvacuum core states and bounded squeezing, modulo irrelevant displacements and output rotation. The constants are not uniform in n. The argument alone does not certify the interior or the full problem.

## Two-copy spectrum and semialgebraic distance

Put ρ_-(f)=Tr_+ B|f,f><f,f|B*, with B the balanced real beam splitter. The balanced two-copy/Husimi argument from the stellar-one paper gives, for any normalized pure state,
   T(Uf)−1 ≥ (1−λ_max(ρ_-(f)))/16 ≥ [1−Tr(ρ_-(f)²)]/32,
uniformly in U. The last comparison follows from Trρ²≥λmax²; the first uses convex generalized Wehrl for −√u−u²/8 and the vacuum overlap bound on ρ_-. Identical symplectic transformations commute through B, and input identical displacement affects only the center output, so its spectrum is unchanged.

Since B(f⊗f) lies in finite total Fock number ≤2n, E(f)=1−Trρ_-(f)² is a real polynomial on the compact coefficient unit sphere (of degree at most eight). E=0 means B(f⊗f) is a product. For Bargmann polynomial P of f this means P((z+w)/√2)P((z−w)/√2)=h(z)k(w). If nonconstant P has root α, the left side vanishes on the entire diagonal z+w=√2α. Two nonzero entire functions h,k cannot cover this line by the union of their discrete zero sets. Thus E is zero precisely on the coherent phase circle of the vacuum within V_n. The compact semialgebraic Łojasiewicz inequality for continuous semialgebraic functions now gives c_n>0 and finite integer k_n with E(f)≥ c_n r^{k_n} everywhere on that sphere. For example, equivalently minimize E under the polynomial constraints ||f||=1, |c₀|²=1−r², and use semialgebraicity of the resulting positive univariate function together with its one-sided Puiseux expansion at zero. This is sufficient without evaluating any exponent.

## Why Wigner negativity is smaller than every fixed power

After an irrelevant common phase write f=√(1−r²)|0>+r g, ||g||₂=1, g⊥vacuum, g∈V_n. W_{vac,g}/W₀ is a polynomial in the real phase-space coordinates of degree ≤n and W_g/W₀ has degree ≤2n, with all coefficients uniformly bounded over unit g∈V_n by finite-dimensionality. Therefore in a phase-space ball of radius proportional to r^{−1/n}, the positive vacuum term dominates the two errors O_n(r(1+|z|)^n+r²(1+|z|)^{2n}), provided the proportionality constant is small and r≤r₀(n). Outside the ball, the Gaussian W₀ times the uniformly bounded-degree polynomial envelope has integrated mass ≤C_n exp(−b_n r^{−2/n}), after reducing b_n to absorb any fixed polynomial factor. In particular J(f)−1=2∫(−W_f)₊ is bounded by this quantity. As Wigner L¹ is symplectically and displacement invariant, the same J appears for all Uf. Exponential versus algebraic smallness proves assertion 1. The conclusion does not assert global closeness to coherent states after an unbounded squeeze; such a claim would be false.

## Why arbitrarily large squeezing is harmless at fixed rank

With normalized Gaussian ground wavefunction φ and coherent amplitudes A_f, the continuous resolution f=∫A_f(z)D(z)φ dμ implies ||f||_{L¹(dx)}≤ ||φ||₁∫|A_f|dμ=2||φ||₁ H(f). Single-mode Gaussian unitaries can be decomposed into displacements, input and output rotations, and a single positive squeeze. Ignore displacement and output rotation in H,J; by a π/2 output rotation if necessary arrange that the spatial wavefunction expands by e^s. Input rotations preserve V_n. Then ||S_s f_θ||₁=e^{s/2}||f_θ||₁. Since ||f_θ||₂=1 and ||f_θ||∞≤M_n=(Σ_{j≤n}||φ_j||∞²)^{1/2}<∞, necessarily ||f_θ||₁≥1/M_n. Thus T(Uf)≥e^s/[4||φ||₁² M_n²]. On the other hand J(f)≤L_n=Σ_{j,k≤n}||W(φ_j,φ_k)||₁<∞ by finite Hermite–Gaussian cross envelopes. Any s>log(4||φ||₁² M_n² L_n) suffices, proving assertion 2. Together with compactness of the finite-dimensional coefficient sphere, this gives the advertised compact reduction. Equality for the omitted vacuum inputs is classical: T=cosh(s), J=1.

## Prior results and boundary

Uniformity in all Gaussian orientations, arbitrary squeezing, and all directions in a fixed cutoff is the point: this is not inferred by applying the unsqueezed Fock result since H is not squeeze invariant. Standard optical/Fock formulas and hierarchy definitions can be found in https://arxiv.org/abs/1907.11009 ; the generalized Wehrl input in https://arxiv.org/abs/2307.14089 ; the target is https://arxiv.org/abs/2611.30969 . Sharpness for each finite Gaussian orbit globally except n=0,1 remains open here; no claim of external peer review or publication.
