# Single-mode Wigner–Husimi inequality: exploiting the parity of every physical splitter slice

Wenrui Ma (UCAS), 23 December 2026. AI-assisted analytic working argument; no external review and not a proof of the sharp conjecture. All integrals are for one physical mode. The original conjectured coefficient 1 remains undecided.

## Statement
For a normalized density operator ρ, let J=∫|Wρ|dr and T=(∫√Qρ dr)²/(8π). For any finite T,

    J² ≤ min{2T², [T+2(√2−1)]²} − 27/32,
    J/T ≤ √(229/128) ≈ 1.33756.

The sharper state-dependent bound is stated here for mixed as well as for pure states; the last section checks the extension. The older uniform single-mode bilinear estimate gives only J/T≤√2 (Nistal; source below). This proof improves the constant by exploiting the structure of an equal-input balanced beam splitter and an integrated bound on a positive operator. No Fock cutoff and no optimizing sequence are needed.

## Conventions
Write dμ(r)=dr/(2π), c_r=D(r)|0>, A_f(r)=⟨c_r,f⟩, H(f)=½∫|A_f|dμ. The unnormalized quantities for a pure vector are u=||f||₂, T=H(f)² and J=||W(f,f)||₁ (area measure dr). The vacuum has u=H=J=1. The notation T for the pure vector is homogeneous of degree two. Bargmann coordinates z=(x−ip)/√2 use d²z/π=dμ, ||F||²=∫|F(z)|²e^{−|z|²}d²z/π, H(F)=∫|F(z)|dγ(z), dγ=e^{−|z|²/2}d²z/(2π).

### Lemma 1. Extra Wehrl gain for any definite-parity vector
Let F(z)=∑ c_n z^n/√(n!) have definite parity. Then

    H(F)² ≥ 2||F||² − ⟨F|K|F⟩,  K=2^{−n̂}.

Indeed H(F)²=∫∫|F((z+w)/√2)F((z−w)/√2)| dγ(z)dγ(w) by the orthogonal change of complex variables. Definite parity makes the integrand symmetric between z and w. Restrict to |w|≤|z| and double. For fixed z the product is holomorphic in w, and at w=0 equals F(z/√2)². Integrate its submean inequality on concentric circles with the Gaussian radial density: the disk integral is ≥(1−e^{−|z|²/2})|F(z/√2)|². Change z=√2 v. One obtains 2∫|F(v)|²e^{−|v|²}(1−e^{−|v|²})d²v/π. The deficit term is ∑2^{−n}|c_n|² by the radial Fock expansion; all integrands nonnegative or from orthogonality. By homogeneity, with m=||F||₂, e=⟨F|K|F⟩, the scalar chord bound for the concave function √(2−x²), 0≤x=√e/m≤1, gives

    H(F) ≥ √2 m − (√2−1)√e.

The zero-vector case is automatic. This relation does not erase the thermal correction, even on slices with zero vacuum amplitude.

### Lemma 2. Integrated square-root thermal correction
Apply the balanced splitter U to f⊗f and write Φ=U(f⊗f), σ=Tr₂|Φ⟩⟨Φ|, η_s=(⟨c_s|⊗I)Φ. The relative coordinate changes sign when inputs are exchanged. Thus each η_s is even, for arbitrary f (no input parity is assumed). Write m_s=||η_s||₂, e_s=⟨η_s|K|η_s⟩. The passive unitary U preserves total particle number, and U(D_x⊗D_x)U†=D_{√2x}⊗I. Here all x,s are two-real-dimensional phase-space labels. As Π₀=|0⟩⟨0|≤K, we have

    U†(Π₀⊗K)U ≤ U†(K⊗K)U = K⊗K.

Displace this operator by D_x⊗D_x and evaluate in f⊗f, obtaining

    e_{√2x} ≤ ⟨f|D_x K D_x†|f⟩².

The right-hand inner product is real and nonnegative, so its square root is just the inner product itself. Moyal/coherent displacement orthogonality gives ∫⟨f|D_x K D_x†|f⟩dμ(x)=(Tr K)u²=2u². For clarity this follows directly by expanding K=∑2^{−n}|n⟩⟨n| and applying the STFT Plancherel identity ∫|⟨D_x n,f⟩|²dμ(x)=||n||²||f||²=u²; positive sums allow Tonelli. Since dμ(√2x)=2dμ(x),

    ∫√e_s dμ(s) ≤ 4u².

There is neither an unverified pointwise factorization of η_s nor a Cauchy–Schwarz sign reversal.

### Lemma 3. Put the thermal and heat losses together
The absolute conditional coherent kernel is |A_{η_s}(t)|=|A_f((s+t)/√2)A_f((s−t)/√2)| by passivity. Hence the exact normalization is ∫H(η_s)dμ(s)=½(∫|A_f|dμ)²=2T. Likewise Qσ(s)=m_s²/(2π), so M_Q/(2√π)=(1/√2)∫m_s dμ where M_Q=∫√Qσ ds. Integrating standard Wehrl H(η_s)≥m_s gives M_Q/(2√π)≤√2T. Integrating the parity lemma and using Lemma 2 instead gives

    M_Q/(2√π) ≤ T + 2(√2−1)u².

Recall Nistal's nonnegative Wigner identity Wσ(s)=π|W_f(s/√2)|². It gives M_W:=∫√Wσ ds=2√π J, ∫Wσ=u⁴, and Qσ=e^{Δ/4}Wσ on the real plane. For nonnegative p with finite mass, setting M(t)=∫√(e^{tΔ}p) gives 

    M(1/4)²−M(0)² ≥ (27π/8)∫p.

Brief proof (the following truncation argument gives the endpoint details). Planar Gagliardo–Nirenberg ||g||₄⁴≤[16/(27π)]||g||₂²||∇g||₂² suffices. The unitary 2D Fourier sharp Hausdorff–Young constant for L^{4/3}→L⁴ is (2π)^{−1/2}B, B⁴=16/27. Hölder bounds ||ĝ||_{4/3}⁴≤(λ²||g||₂²+||∇g||₂²)²π/λ², using ∫(λ²+|k|²)^{-2}dk=π/λ². Optimize at λ²=||∇g||₂²/||g||₂² to get the claimed constant. For g=(e^{tΔ}p)^{1/4}, M'=4||∇g||₂² by integration by parts, and therefore (M²)'≥(27π/2)∫p for t>0. Truncate p first to bounded compact support and integrate from ε to 1/4 using M(ε)≥M(0), then remove ε and use positive monotone convergence to remove support truncation. For the smooth compact-input heat flow on any [ε,T], Gaussian derivative bounds and Gaussian tails justify differentiation and boundary terms. Consequently the two upper bounds on M_Q, less the heat increment in squared units, prove for each unnormalized vector

    J² ≤ min{2T²,(T+k u²)²} − (27/32)u⁴,   k=2(√2−1).

### Optimization and mixed states
Set u=1 by homogeneity, and T≥1 by standard Wehrl. For T≤2 the first branch controls; J²/T²≤2−c/T², increasing to 2−c/4 at T=2, where c=27/32. For T≥2 the other is smaller and J²/T²≤1+2k/T+(k²−c)/T², decreasing because kT+k²−c≥2k+k²−c>0. Thus the maximum of these two bounds as T varies is 2−c/4=229/128. The monotonicity relies on T≥2 for the second branch, not a claim that T²→(T+k)²/T² is sufficient by itself.

For ensembles of normalized pure states, let T_ρ be the original T functional evaluated on ρ. T_ρ is concave (integrate the concavity of the two-point geometric mean), J_ρ convex. Each scalar envelope g₁(t)=√(2t²−c), g₂(t)=√((t+k)²−c) is increasing and concave on t≥1, by direct second derivative; hence so is their pointwise minimum (intersect hypographs). Thus ∑p_j min(g₁(T_j),g₂(T_j))≤min(g₁(T_ρ),g₂(T_ρ)) for any countable spectral decomposition with finite T_ρ; T_j≥1 and ∑p_jT_j≤T_ρ. If T_ρ is infinite the claimed upper bound is vacuous. Note the extremal state of either scalar bound need not be physically attained. No uniqueness or sharpness of the new constant is asserted.

Primary sources: Gagatsos, https://arxiv.org/html/2611.30969v1 ; Nistal, especially the same-input outer identity, https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex ; Beckner's sharp Hausdorff–Young theorem, https://doi.org/10.2307/1970980 ; current problem statement https://openquantumproblems.com/p/F19 .