# High relative-vacuum probability forces strong coherent proximity at a true optimizer

Private mathematical note, 23 December 2026. This establishes a local implication, not F19 in full. We normalize ordinary Fock mass to one. Complex amplitude coordinate z uses dμ=d²z/π, u(z)=|⟨z|f⟩|² and H(f)=(1/2)∫√u dμ. Let λ=max u, p=1−λ, P=2∫u² (two-copy relative vacuum probability), δ=1−P.

**Universal bound in trace norm.** In the coarea lemma (OCCUPANCY_COAREA_FLUX_AND_MELLIN.md), the distribution of U=u(Z) under u dμ has density ρ(t)≥1 for a.e. 0<t<λ. Its total mass is one. Consequently
   P/2 = ∫ tρ(t)dt ≤ λ²/2 + λ(1−λ);
in particular δ≥p². The underlying coarea result initially for Gaussian-polynomial states passes in this inequality to all normalized Fock states by ordinary Hilbert approximation: coherent amplitudes converge uniformly, Husimi probabilities converge in L¹ by Cauchy, hence λ and ∫u² converge.

Displace and change global phase so the normalized peak is at zero: f=√λ|0⟩+h. A peak exists by decay of coherent amplitudes (polynomial approximation). The analytic first-derivative condition at the positive peak gives h₀=h₁=0. Let B(h,h) be the relative vacuum projection of the 50:50 two-copy state h⊗h (center Bargmann h(z/√2)²), ||B(h,h)||≤p, supported in N≥4. The retained center state for f⊗f is λ|0⟩+L+B(h,h) with L=2√λ 2^{-N/2}h. For q=||1_{N≥4}h||², ||L||²≤λ(p−3q/4), ||1_{N≥4}L||≤√(λq)/2. Hence
   P ≤ λ²+λp−3λq/4+√λ p√q+p² ≤ λ+4p²/3.
The last inequality is completion of the square in √q. Therefore δ≥max(p²,p−4p²/3). If δ<9/64 then p<3/8 and p≤2δ. For δ→0 this actually gives p≤δ+O(δ²). This order is optimal: an infinitesimal squeezed vacuum has P=λ=sech(s). No assumption on rank or H is needed here.

**Upgrade at an attained global optimizer.** The following estimate needs only the stated tails and moments and is conditional on them; they hold uniformly on F19 optimizers by NODAL_HEAT_AND_VARIANCE_AUDIT.md (convert its real-quadrature integrability bound into complex units, for which the same conservative constants are still valid). Normalize ν=√u dμ/(2H), displace its mean to zero, and write V=∫|z|²dν. For z* a peak, the normalized coherent modulus is 1-Lipschitz: choose relative phase of two coherent vectors so that their Hilbert distance is √(2−2exp(−|z−w|²/2))≤|z−w|. The disk of radius √λ/2 around z* has ν mass at least λ^(3/2)/(16H). Thus
   |z*|≤√λ/2+4√(HV)/λ^(3/4).
Rotate the phase of |z*⟩ to align its overlap and put h=f−√λ|z*⟩. Hilbert norm of h is √p. Applying Schwarz in the disk of radius R about z* and triangle in its complement gives
   H(h) ≤ R√p/2 + Hν{|z−z*|>R} + √λ exp(−R²/2).
In particular the tail term is at most H(V+|z*|²)/R² by centered Chebyshev. If Eν exp(a|z|)≤6 exp(aR0), take
   R=max(R0+|z*|+a^{-1}log(6H/p), √(2log(1/p))).
Then H(h)≤R√p/2+2p. Adding 1−√λ≤p gives an explicit estimate in H distance to the *normalized* coherent state. Under uniform bounded H,V,a^{-1},R0 this is O(√δ[1+log(1/δ)]), and in particular incompatible with a strong-norm-separated putative optimizer as P→1. This does not exclude P≈.53. Without the uniform localization assumption, trace/relative-vacuum convergence does not force strong H-distance convergence, as in the trace-boundary note.

**Scope.** This improved trace stability and physical upgrade do not bound the endpoint nodal flux N by the Husimi score D. In particular an actual strict counterexample or all-state proof is still absent.