# Pure-state exponential tilt: exact Laplace comparison and optimizer purity-volume constraint

2026-12-23. An exact pure-state test and a quantitative constraint at F19 contact; not the endpoint theorem. Lab Bargmann coordinate z=√2 (x+ip) when representing the Wigner distribution in the same numerical chart as the coherent amplitude. Let γ(z)=exp(−|z|²/2)/(2π), F the Bargmann function, and S_f its lab Wigner signed symbol, so W has density γS_f against Lebesgue z. Write h=Eγ|F|, T=h², J=Eγ|S_f|, M=||f||². The two probabilities in this chart are ν=|F|γ/h and ω=|S_f|γ/J. This Gaussian-tilt normalization is the same as in the polynomial heat notes. The MGF L_p(η) means E_p exp(Re(ηz)).

**Exact legitimate state perturbation.** For Fη(z)=exp(ηz)F(z), creation-operator covariance gives
 S_(fη)(z)=exp(2Re(ηz)−|η|²) S_f(z−conj η).
Indeed S_f=exp(−∂z∂bar)|F|² in the polynomial chart; pull the linear exponential through the differential operator. This identity extends by the usual Gaussian cross-Wigner transform, or by polynomial approximation with Gaussian domination, to finitely squeezed polynomial states. Exponential tilting keeps stellar rank. Translating the Gaussian integration variable gives exactly
 [J(fη)/T(fη)]/[J(f)/T(f)] = exp(|η|²/2) L_ω(η) / L_ν(η)².
For fixed finite stellar rank this holds for every complex η. For unrestricted maximizers it is needed only in a small ball on which the tilted state has the required integrability.

**Actual constrained or full maximizer.** The left side cannot exceed one. Thus in real-vector Laplace-transform order, ω convolved with a standard planar Gaussian is dominated by ν convolved with itself. Differentiate its logarithm at η=0 to obtain
 Eω z = 2 Eν z,       Cov(ω)+I ⪯ 2 Cov(ν).
This also exposes why stationarity and the observed Hessian do NOT give the reverse finite-loss inequality. After displacing so the means vanish, for I_a=∫sgn W_f W_(af) one has at the stationary optimizer
 I_a/J = tr Cov(ω)/2 − tr Cov(ν) + 1 ≤ 0.
Proof: Mσ(Nf,f)=Eγ σ[z∂zS_f−S_(af)]=J(Eω|z|²/2−1)−I_a by Gaussian integration by parts. Since Nf=zF' belongs to the n+2 Gaussian-optimized tangent (or is an allowed full direction), first variation also gives Mσ(Nf,f)/J=Eν[zF'/F]=Eν|z|²−2. The trace difference is the desired identity. In particular forcing I_a=0 would force equality in the entire second-moment matrix order, since the gap is positive semidefinite. The local gain at contact N−S_nD=−I_a therefore has precisely the sign opposite to the desired upper bound; Hessian semidefiniteness is not enough.

**Purity-volume consequence.** In lab coordinates the exact one-mode Moyal identity says ∫ω²=M²/(4π J²). For every planar probability density p in L² with finite second moment, tr Cov(p) ∫p²≥4/(9π). For verification, center p and compare with the normalized truncated paraboloid c(1−|z|²/R²)_+, R²=3 tr Cov(p), c=2/(πR²). It has the same second moment, L² norm squared 4/(3πR²), and ∫p q≥∫q² because truncating the affine function of |z|² only increases it and p has the same mass and second moment as q. Expanding ∫(p−q)² proves the claim. Whiten p to also obtain sqrt(det Cov(p)) ∫p² ≥2/(9π). Apply this to ω and use the Laplace order:
 (J/M)² ≤ (9/8)(tr Cov(ν)−1),
 (J/M)^4 ≤ (81/64) det(2Cov(ν)−I).
These hold at a true maximizer, not for arbitrary displaced or rescaled inputs. If the separate marker-flux bound V_phys=2 tr Cov(ν)<2104 is used, every hypothetical supercritical optimizer obeys T/M≤J/M<sqrt((9/8)·1051)<34.39. The exact OU identity then gives sup of descendant N/D at least S_n+(S_n−1)/(T/M−1), greater than S_n+(S_n−1)/33.39. This is an improved quantitative bridge, not a proof that the off-contact gain can be converted into a competing state's actual J/T.