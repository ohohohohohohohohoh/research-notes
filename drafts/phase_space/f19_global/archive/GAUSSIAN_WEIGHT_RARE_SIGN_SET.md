# Rare sign sets obey the coherent Gaussian dual inequality, with no energy or Fock-rank cutoff
Private joint research note, 23 December 2026. The Gaussian weight here is fixed: this is NOT proof of F19 for general variational weights or for all sign sets.

Let μ(dz)=exp(−|z|²)d²z/π, let P be the orthogonal projection of L²(μ) onto the standard entire Bargmann Fock space, and let p=μ(E). For the physical Wigner density W₀ of vacuum, use x+iy=2α and z=(x+iy)/√2, where α is coherent amplitude; hence dμ=W₀dr. Write f=c|0⟩+h, h orthogonal to vacuum. Set F_h(z)=Σ_{n≥1} c_n (√2 z)^n/√(n!), E₂(h)=∥F_h∥²_L²(μ)=Σ2^n|c_n|². Define S_h=W_h/W₀. Assume E₂(f)<∞ (otherwise the claimed weighted inequality is vacuous), initially work on finite Fock support and then extend by density. For the real sign σ=1−2·1_E,
   ∫ σ W_f ≤ ⟨f|2^N|f⟩
holds for every f whenever p≤exp(−320000). The threshold is a very conservative sufficient bound, not an estimate of true onset. Translation gives the identical result for weights/symbols referenced to any coherent center.

## Analytic rare-set nonconcentration, quantitative and shape independent
Define β(p)=sup_{μ(E)=p}∥P 1_E∥²/p. Then β(p)=O(1/√log(1/p)) as p↓0, for arbitrary measurable E independent of component count or geometry. Indeed P has kernel exp(z bar w), so, with g(z)=1_E(z)exp(−|z|²/2),
  ∥P1_E∥² ≤ π^{−2}∫g(z)g(w)exp(−|z−w|²/2) d²z d²w.
Partition by half-open unit squares centered on Z², q_i=∫_{Q_i} g. The heat kernel is bounded on Q_i×Q_j by k(i−j)=exp(−[(|i₁−j₁|−1)_+²+(|i₂−j₂|−1)_+²]/2). The elementary 2ab≤a²+b² inequality and the Gaussian sum bound ∑_{n≥1}exp(−n²/2)≤∫₀∞exp(−u²/2)du give energy ≤π^{−2} C Σ q_i², C≤(3+√(2π))²<31.

For square center radius ρ≥R, choose coordinates x along its radius, y perpendicular, relative to the center. Then g equals 1_E e^{−ρ²/2−ρx}e^{−(x²+y²)/2}, with x²+y²≤1/2, and its transverse cross-section a(x)=∫1_{E∩Q}dy is bounded by √2. From sorting twice over x≤x', (∫ e^{−ρx}a(x)dx)²≤(2√2/ρ)∫e^{−2ρx}a(x)dx. Comparing the bounded last Gaussian factor gives q_i²≤(2√2 e^{1/2}/R)∫_{Q_i}g²<5/R·∫g². For center radius ρ<R, Cauchy gives q_i²≤|E∩Q_i|∫_{Q_i}g²≤πp exp((R+1)²)∫_{Q_i}g². Finally Σ∫g²=πp. Thus
  β(p) ≤ (C/π) max{πp exp((R+1)²), 5/R}.
Taking R=(1/2)√log(1/p) proves the rate. Taking R=400 and p≤e^{−320000} gives β(p)<(31/π)(5/400)<1/8. Sharp-proof reviewer independently obtained β(p)=o(1) using angular wedges and radial tail rearrangement, so no phase-cancellation conjecture is being assumed.

## Gaussian sign test
The quadratic inequality for f=c|0⟩+h, for arbitrary complex c, is exactly equivalent by minimizing the vacuum scalar to
  2|∫_E F_h dμ|²/p ≤ E₂(h)−∥h∥² + 2∫_E S_h dμ.
Use |∫_E F_h|²≤∥F_h∥² ∥P1_E∥²=E₂(h)∥P1_E∥². Also |S_h(z)|≤E₂(h)exp((2/3)|z|²). For clarity, if T=2^{−N/2}, Π_α=D(2α)(−1)^N, then TΠ_αT=e^{−(2/3)|α|²}D(2√2 α/3)(−1/2)^N D(2√2 α/3)†; the displaced scalar thermal operator has norm one. Since |z|²=2|α|², W_h/W₀ obeys the stated envelope. (Both sides verified on vacuum normalization.) The Gaussian rearrangement extremizer for an increasing radial exponential at fixed Gaussian mass is the outer tail, so |∫_E S_h|≤3 p^{1/3} E₂(h). Finally ∥h∥²≤E₂(h)/2 because h is vacuum orthogonal. Whenever 2β(p)+6p^{1/3}≤1/2 the displayed Schur inequality is proved. For example the above p≤e^{-320000} works with wide slack. At p=0 the claim is trivial. Weighted convergence follows from the displayed envelopes and Cauchy.

The fixed Gaussian bound is weaker than F19, which requires all variational p, and this lemma does not exclude a general maximizer. The concrete research use is that a violating sign for the particular operator Gaussian weight must assign a positive minimum vacuum probability to its negative set, uniformly in Fock dimension.