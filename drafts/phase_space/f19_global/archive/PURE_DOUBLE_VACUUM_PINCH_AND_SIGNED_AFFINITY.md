# Equal-copy Gaussian affinity, commuting vacuum projectors, and local score coverage

Private F19 working note, 23 December 2026. No proof or counterexample for the unrestricted sharp bound is claimed.

## Centered quantities and exact target

Physical quadratures r have Lebesgue measure dr, dμ=dr/(2π). Write u_f=|⟨c_r|f⟩|² for a normalized pure input, w(s)=√π W_f(s/√2), ∫w²=1, and g_s(u)=π^(−1/2)exp(−|u−s|²/2). Define
 L_s=∫g_s(u)|w(u)|du, v_s=∫g_s(u)w(u)du=u_f(s/√2), m_s²=2∫exp(−|u−s|²)w(u)²du.
Then L_s≤1 by Cauchy. L_s is the Hellinger affinity of the probability densities w² and g_s². With η_s the even relative-mode slice of the equal-input beam splitter after coherent conditioning at s, m_s=||η_s|| and D_s=H(η_s). Upon translating f by −s/√2 set u_c(z)=|⟨c_z|D(−s/√2)f⟩|². Direct balancing of the coherent arguments gives D_s=∫sqrt(u_c(z)u_c(−z))dμ(z), another Hellinger affinity. In particular D_s≥|πW_f(s/√2)| by measurement monotonicity, and D_s≥v_s. By Fubini, ∫L_s dμ=2J, ∫D_s dμ=2T and ∫v_s dμ=2; thus the exact endpoint is precisely ∫(D_s−L_s)dμ≥0. The relative-score budget H(η_s)−v_s is the local slice cost, while L_s−v_s=2∫g_s(w)_− is a Gaussian-smoothed local Wigner negative part. The known degree-three counterexample to a pointwise inequality therefore applies; averaging is essential.

## New exact pure-state pinch

Let P be the output relative-vacuum probability, independent of a common displacement, and C the center-vacuum probability after centering the common input. Then P=2∫u_c(z)²dμ(z) and C=m_s²=2∫u_c(z)u_c(−z)dμ(z). The coordinate change has determinant two in two real dimensions. C≤P by Cauchy–Schwarz. The two vacuum projectors act on different output modes; their product is the joint-vacuum projector, whose expectation is v_s² since the splitter fixes joint vacuum. Therefore C+P≤1+v_s² and
  m_s²≤min(P, 1−P+v_s²),  v_s²≥2m_s²−1.
All are exact nonasymptotic inequalities on unrestricted pure single-mode inputs. They can be retained simultaneously, not replaced by an assumption that the center marginal is pure.

## Gaussian affinity vs central occupancy, without needing Wigner signs

Under the probability g_s² du, X=exp(−|u−s|²) is uniform on (0,1). Put h=|w|/g_s. Then E h²=1, E h=L_s and 2E[X h²]=m_s². For any λ>0, weighted Cauchy gives the computable family
  L_s² ≤ (1+λ m_s²/2) log(1+λ)/λ.
Optimizing λ≥0 gives the sharp bound in the unrestricted scalar two-moment problem, attained by h proportional to (1+λX)^(−1). In particular choose λ=4:
  L_s ≤ sqrt((1+2m_s²) log(5)/4).
Also elementary affinity/total variation gives |1−m_s²|≤2sqrt(1−L_s²), because 0≤X≤1. The commuting pinch yields 1−v_s²≤4sqrt(1−L_s²). Thus near a Gaussian RECTIFIED Wigner field the input coherent fidelity is forced close to unity, with no photon-number or tail restriction. This quantitative statement is not Hudson's theorem for arbitrary near-positive Wigner states.

For example, if m_s≥2/3 and v_s≤1/10, then D_s≥L_s and the *local* relative score completely pays for the smoothed negative mass at this center. Indeed the verified TWO_ANGLE_PARITY_CURVATURE.md chord coefficient A is >1.38 (q=3−3√3/2); hence D_s≥1.38m_s−.38v_s≥1.38m_s−.038. At m=2/3 its square is .882²>.76, while (1+2m²)log5/4<.761; more precisely .882²=.777924 and RHS<.761. The difference of squares is increasing for m≥2/3 by direct differentiation (use log5<1.61). This region example is illustrative; the actual certified domain is (A m_s−(A−1)v_s)²≥inf_{λ>0}(1+λ m_s²/2)log(1+λ)/λ. At a parity-definite input center D_s=1 identically, so D_s≥L_s without any m threshold. These facts do not imply that all other centers have enough global compensation.

## Why the simple signed heat split cannot suffice alone

For T=J=2 (the putative endpoint), even an unrealistically perfect B(1/4)=0 gives the signed mass-optimized lower bound U≥1/2+sqrt(9/4+κ_T)≈2.284. The available even-slice upper U≤bT+c≈2.437 allows this comfortably. Thus an upper bound on B alone cannot finish the proof; the actual P_−, relative slice slack, oscillator-Euler constraints or spatial correlations are indispensable. In separated equal coherent cats, the two diagonal Wigner Gaussians are positive, and their separated interference lobe is a single ground Gaussian times a rapidly oscillating real cosine. Under any fixed positive smoothing, the positive/negative squared lobes of the latter both tend locally to one fourth of the ground Gaussian square (periodic averaging plus Gaussian domination). At t=1/4 that lobe contributes 1 to U and sqrt(2) to the sum of the two component U values, hence B(1/4)→sqrt(2)−1, while J/T→(1+2/π)/2<1. This rules out treating B as universally tiny. No pure input is asserted to violate F19.

## Exact classification and a quantitative multi-center remainder

The unused commuting-projector slack e_s=1+v_s²−P−m_s² is exactly Pr[N_C>0 AND N_R>0]. Denote the centered input's Bargmann function by F_c with coherent displacement c (complex coordinates) given by the center coherent coordinate divided by √2. Its two-copy Bargmann function is Ψ(z,w)=F_c((z+w)/√2)F_c((z−w)/√2). Then e_s=0 if and only if all coefficients z^n w^k with n,k>0 vanish, equivalently ∂z∂wΨ is identically zero. This algebraic equivalence uses entire power-series coefficients and requires no photon-number-moment assumption. Writing u=(z+w)/√2, v=(z−w)/√2 gives the exact Wronskian
  ∂z∂wΨ=[F_c''(u)F_c(v)−F_c(u)F_c''(v)]/2.
Pick v at any nonzero value of F_c. The Wronskian vanishes exactly when F_c''=λ F_c for a constant λ. Therefore e_s=0 precisely for F_c=A exp(βz)+B exp(−βz), β≠0, or affine F_c=A+Bz (λ=0). This is the familiar two-photon-annihilation eigenspace; the even/odd coherent family itself is classical, e.g. Dodonov, Malkin and Man'ko, doi:10.1016/0031-8914(74)90215-8. No new family of states is claimed.

In the original coordinates, e_s=0 iff (a−c)² f is proportional to f; in particular saturation at two distinct centers subtracts to af proportional to f. Hence every noncoherent input can saturate at most at one center. An input that is not even displaced two-coherent or displaced affine can saturate nowhere.

For finite photon moments the same computation of the squared Fock norm gives
 E[N_C N_R]=||∂z∂wΨ||²=½ Var_{f_c}(a²), where Var(B)=||Bf||²−|⟨f,Bf⟩|².
Since X=N_C N_R is nonnegative and X²≤(N_C+N_R)^4/16, Cauchy–Schwarz on the event X>0 implies
 e_s ≥ 4 Var_{f_c}(a²)^2 / E[(N_1(c)+N_2(c))^4].
Here N_1,N_2 are independent photon counts in f_c before the beam splitter and total photon count is conserved. If the denominator is zero the input is the centered vacuum and e_s=0, handled separately. For a finite cutoff n in this centered frame one also has X≤n², giving e_s≥Var(a²)/(2n²) when n>0.

Let V1=Var_f(a)>0 for a noncoherent f, g1=(a−⟨a⟩)f, g2=(a²−⟨a²⟩)f. After displacing by c,
 Var_{f_c}(a²)=||g2−2c g1||²=R_f+4V1 |c−c_*|²,
where 2c_* is the projection coefficient of g2 on g1 and R_f the squared norm of its orthogonal remainder. For the normalized center heterodyne measure dP(s)=m_s²dμ(s), Var(c)=(1+V1)/2: the plus-mode annihilation operator is (a₁+a₂)/√2 on independent inputs and heterodyne adds unit variance in complex coordinates. Therefore E_P Var_{f_c}(a²)≥2V1(1+V1), and provided the following fourth number moment is integrable under P,
 E_P e_s ≥ 16 V1²(1+V1)² / E_P E[(N_1(c)+N_2(c))^4].
Moment assumptions hold in particular for finite Fock polynomials and for the independently proved exponentially localized optimizer class. The nonnegative residual R_f can be retained to strengthen this estimate. The global inequalities already known do not yet place this slack with the needed sign and weight; its strict positivity almost everywhere at a noncoherent input is not by itself a proof that J≤T.

### Conditional relative outcomes are physical center states
Write B_s²=m_s²−v_s² and P=∫v_s²dμ. Unless P=1, projection of Ψ onto the relative-nonvacuum subspace followed by the relative trace and division by 1−P gives a normalized positive center state τ. Its Husimi density is u_τ(s)=B_s²/(1−P), so e_s=(1−P)(1−u_τ(s)). In particular e_s+e_t≥(1−P)(1−exp(−|s−t|²/2)) in complex amplitude units (operator norm of the sum of two coherent projectors is one plus their overlap). Also ∫m_s²e_s dμ≥(1−P)/2: for two arbitrary states σ,τ, ∫u_σ u_τ≤1/2 by rotating two coherent projectors on the diagonal into a coherent center projector tensored with a vacuum relative projector. In the m-weighted probability dΠ=m_s dμ/(√2 U), put x_s=v_s/m_s. By the generalized Wehrl inequality, ∫√u_τ≥2 and ∫u_τ^{3/2}≤2/3. Hence E_Π√(1−x²)≥√(2(1−P))/U and E_Π e_s≥(1−P)(1−2/(3√2 U)), the latter using Hölder on ∫u_σ^{1/2}u_τ. For the endpoint-supported relaxation x∈{0,1}, the first inequality requires P≥1−(U/√2−1)² since E_Π x=√2/U; this is a necessity for that relaxation, not for an optimizer of the original inequality.

More finely let c_{2k}(s)=⟨s,2k|Ψ⟩ and p_{2k}=∫|c_{2k}|². Each nonzero component is a genuine center-state coherent amplitude so ∫|c_{2k}|≥2√p_{2k}; for k=0 the integral is exactly 2. The even sector estimate H(η_s)²≥∑(2−4^{−k})|c_{2k}(s)|² and Minkowski give T²≥1+∑_{k≥1}(2−4^{−k})p_{2k}≥1+7(1−P)/4. This is state-dependent, not the complete sharp inequality.
