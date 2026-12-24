# Independent pure-parity CCR audit and near-saturation rigidity

Status: independently checked necessary conditions. This does NOT prove the endpoint F19 inequality. It uses pure states, the normalization w=pi W, physical [Q,P]=i, and the standing established regularity/localization results for a hypothetical attained supercritical global S maximizer.

## 1. Audit of PURE_PARITY_CCR_WEIGHTED_NODAL_QUARTIC_BUDGET.md

Source SHA-256 53F02E73908C92EE49BFC79CA797375A3411E70D29DE4F6E55D69045CF59B17A. PASS for the projection, both signed matrix determinant inequalities, curvature identity, CCR trace, harmonic angular lower bound and genuine slope-weighted arc estimate. Detailed checks:

In the centered Williamson frame V=nu I and d=nu^2-1/4. At a crossing with gradient g n, put coordinates along n and its positive quarter-turn t. The Gram block of Qf,Pf is G=[[nu,i/2],[-i/2,nu]], and their inner products with R_r f are (0,ig/2). The real parts vanish by {Q,R}=2qR, {P,R}=2pR; displacement gives w_q=2 Im<Pf,Rf>, w_p=-2 Im<Qf,Rf>. This sign also checks directly on vacuum. Therefore s=||P_K Rf||^2=nu g^2/(4d), where K=span{f,Qf,Pf}. The invariant formula s=(grad w)^T V grad w/(4 det V-1) follows by the contragredient transformation of gradients, and properly includes pi in w.

For the entries of B, W(Pf,Qf) is p star w star q; W(Qf,Pf) is q star w star p. At the zero, q star w star p = [-w_nt+2i x_n g]/4: this belongs to the **lower** matrix entry <Pf,R Qf> with the stated conjugate-linear first-variable convention. Direct Schur complement in the Gram matrices of I±R gives

    (nu ± w_tt/4)(nu-g^2/4 ± w_nn/4)
       >= w_nt^2/16 + (1 ∓ x_n g)^2/4.

Both diagonal factors are nonnegative. Adding the inequalities, multiplying by two and rearranging yields exactly

    nu g^2 + x_n^2 g^2 - det(Hess w)/4 <=4d.

No determinant sign inversion. Under an area-preserving linear canonical transformation the scalar contraction, radial derivative and Hess determinant transform invariantly. Since w_tt=-kappa g and w_nt=g_s=b g, the determinant is -kappa g Delta w -(kappa^2+b^2)g^2.

Distributional integration of div(cof(Hess w) grad w)=2 det(Hess w) against sign w gives

    int sign(w) det(Hess w) = -int_Gamma g w_tt ds = int_Gamma kappa g^2 ds.

The sign derivative is 2 delta(w) grad w; isolated definite contacts give no boundary measure. At an actual optimizer the flux and curvature integrability from GLOBAL_NODAL_SPIN_TWO_CURVATURE_BUDGET.md imply this passage by exhaustion: int_Gamma g kappa^2<infty, g bounded, int g<infty, hence int |kappa|g^2<infty. The volume determinant is integrable for Schwartz; cutoff error vanishes. Do not assert absolute convergence of the geometric integral for arbitrary smooth w with neither these hypotheses nor another justification.

With m=nu-1/2>0 the vectors e=(f,af/sqrt(m),a* f/sqrt(m+1)) are orthonormal. For P_perp the complement of K and U,V2,Z the squared exterior a^2,(a*)^2,N moments, replacing all terms of the finite-dimensional commutator trace by exterior terms changes it by a commutator matrix trace of zero. Summing the three exact CCR expectation identities gives V2/(m+1)+ Z/[m(m+1)] - U/m=3. The projection A f has A=sqrt(s/d) b_theta with b_theta=((m+1)e^-iθ a -m e^iθ a*)/sqrt(2m+1); [b,b*]=1, ||bf||^2=d. In theta=0 A=g(Q+i2nu P)/(4d), exactly the coefficient from G^{-1}.

Let uθ=P_perp bθ²f, Qθ=||uθ||². Expanding powers leaves three frequencies -2,0,2. Orthogonality yields Qbar=[(m+1)^4 U+ m^4 V2 +4d² Z]/(2m+1)^2. Substitute the trace identity: constant =3m⁴(m+1)/(2m+1)^2, U coefficient positive and Z coefficient (before dividing) =4d²-m³>0. This establishes the strict positive average for all m>0.

With e=R_r f-Af, A^r=R_r A R_r=2A(x)-A, the twice-reflection identity is exact:
    f−A^r A f=R_re + A^r e.
Its projection onto K-perp is (s/d)uθ. Testing against uθ gives
    (1-s)(||uθ||+||(A^r)*uθ||)^2 >= (s/d)^2 Qθ².
This step uses a test with finite moments, not an unbounded operator norm. On a compact arc of regular crossings, the positive lower slope s0 and positive denominator can be chosen continuously. The oscillatory coefficient Gram matrix over any angular interval I of positive length is strictly definite; its least eigenvalue λ gives int_I Qθ>=λ Qbar. Angular change of variables with multiplicity says int_arc |κ| Qθ >= int_I Qθ. Cauchy with weights g and 1/g gives exactly the stated integral deficit lower bound. No identification of angular and geometric measures is required. Each changing regular component is closed in the whole plane unless other changing singularities permit endings; isolated definite contacts permit no such endings. If all components had constant normals they would be disjoint parallel full lines, making sign depend on a single quadrature. A positive quadrature marginal would then give J<=1. Thus the arc hypothesis applies to a hypothetical supercritical optimizer.

This is an independent algebra/geometric PASS with proper optimizer-specific finiteness assumptions.

## 2. Strengthening: global strict slope defect at an S-optimizer

Define s by the invariant projection formula at the nodes. If s=1 at any node then e=0, so
    [A²−2 A(x) A+1] f=0.
Since A is a nonzero scalar times a Gaussian transform of a canonical annihilator, in its annihilation Bargmann chart this is a constant-coefficient ODE. Its nonzero solutions are at most two coherent exponentials (if distinct characteristic roots) or a degree-at-most-one polynomial times a coherent exponential (double characteristic root). Physical Gaussian transformation back gives their common-covariance Gaussian superpositions; their stellar count is O(1+R) (the two-exponential sum has explicit arithmetic-progressions of roots). Thus the previously established all-max theorem LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md forces the physical laboratory quadratic prefactor to vanish, since this theorem states finite exponential type for every actual S-max with linear root count. A sum of at most two exponentials remains of finite exponential type after zero-free linear multiplication; a nonzero common quadratic would instead have order-two growth on some open sector.

After removing the laboratory displacement/rotation, the remaining nonsqueezed two-coherent sum is excluded by HUSIMI_VORTEX_VERSUS_WIGNER_EDGE_NONSTATIONARITY.md (the two-label case satisfies both exposed-edge conditions). The degree-at-most-one family is excluded by the earlier exact rank-one inequality, including the vacuum. Therefore for an actual S>1 max, no nodal point can attain s=1.

Furthermore s tends to zero at spatial infinity by Schwartz decay of grad w. At isolated definite contacts its continuous extension is zero. The entire zero set is closed, so s_max over it is attained inside a compact disk and s_max<1. Hence strictly positive total slope defect is bounded by
    int_Gamma g (1−s) ds >= (1−s_max) int_Gamma g ds >0.
This is stronger than strictly positive only on a turning arc at an actual maximizer, but uses established ambient exclusions and localization.

The gap is uniform over a normalized, centered, H=1 compact class of actual S>1 maxima with the established uniform exponential coherent-amplitude moment. Coherent-state synthesis controls every Hilbert number-operator moment by a weighted amplitude L1: ||(1+N)^k g|| <= C_k int (1+|z|)^(2k) |A_g(z)| dz. Thus convergence in H with a uniform exponential tail yields convergence in each Hilbert polynomial graph norm by splitting core and tail. Nonzero Hilbert mass follows by H normalization and compactness, and can be set equal to one. Covariance matrices and their generalized slopes then converge, d has positive lower bound because determinant saturation is a pure Gaussian (incompatible with S>1), derivatives converge uniformly and decay uniformly at infinity (coherent synthesis or Schwartz estimates). Any sequence with s→1 would then converge at bounded nodal centers to a hypothetical S-max saturating s=1. This yields a non-effective class gap, not a universal computed constant.

## 3. Quantitative near-saturation distance to the Gaussian/two-packet class

The twice-reflection identity also supplies a norm estimate, not just the exterior scalar inequality. At any regular node s>0, write δ=1−s and c=sqrt(s/d), so A=c b. The exact factorization is
    [(b−λ1)(b−λ2)]f = c^(-2)(R_r e+A^r e)
where λ1,λ2 solve λ²−2 b(x) λ+c^(-2)=0. For any finite M2=||(A^r)* A^r e||, Cauchy gives ||A^r e||² <= sqrt(δ) M2. Thus
    ||(b−λ1)(b−λ2) f|| <= (d/s)[sqrt(δ)+sqrt(M2) δ^(1/4)].

Every shifted canonical annihilator b−λ has a Hilbert right inverse of norm at most one. In the chart b=a this is the displaced operator Bλ=D(λ) a* (N+1)^(-1) D(λ)*, since D(λ)aD(λ)*=a−λ. Conjugation by the fixed Gaussian that defines b gives the general case. Hence Bλ2 Bλ1 is a right inverse of (b−λ1)(b−λ2), again of norm ≤1; its domain property follows from (b−λ2) Bλ2 Bλ1=Bλ1, with range in Dom(b−λ1). Define
    f0=f−Bλ2 Bλ1 (b−λ1)(b−λ2) f.
Then f0 lies in the exact ODE kernel, so
    dist_Hilbert(f, ker[(b−λ1)(b−λ2)])
       <= (d/s)[sqrt(δ)+sqrt(M2) δ^(1/4)].
This is valid also at a repeated root. f0 is nonzero if the bound is smaller than one. It gives a quantitative near-cat rigidity statement valid for every normalized state in the stated moment class. M2 can be bounded by third quadrature moments of f and the coefficients of A^r on the node, because e is R_rf minus one first-order annihilation jet. At centered maxima with s close to 1, established moment bounds keep d,m,r and these coefficients bounded. Thus near-unit leverage is uniformly close in Hilbert norm to a Gaussian-transformed coherent pair or stellar-rank-one state, including limiting collisions. No identification with a fixed lab squeezed class is made in this quantitative statement.

## 4. Scope and exact remaining obstacle

Geometry alone cannot force s<1: ordinary two-coherent states actually attain s=1 at a regular crossing with arbitrarily many other regular exterior negative islands. For |α> and |−α>, α≠0, take equal-magnitude complex coefficients and relative phase φ satisfying cosφ=−exp(−2|α|²) so the parity at origin is exactly zero. Reflection at origin permutes the two coherent labels, and the first annihilation jet spans their two-dimensional subspace. Thus R_0f lies in K and s=1, with nonzero gradient (sinφ≠0). The Wigner sign is that of positive cosh in one direction plus a larger cosine in the other; simultaneous derivative vanishing has q=0 and cosine ±1, neither of which gives a zero there. All crossings therefore are regular, and exterior negative islands recur periodically. These states are Schwartz and have exponential localization and all-direction quadratic vacuum-order Laplace lower bounds, yet are not ambient global optimizers. This counterexample concerns the broad necessary geometry/sign/uncertainty constraints, not the claimed F19 inequality.

The signed OU fourth-separation and coherent-amplitude pair moments in F19 still involve coherent-amplitude-weighted samples, not the Hilbert Gram moments or the g ds leverage deficit. No argument shows those signed terms are bounded by either the strict global slope deficit or the near-saturation inverse estimate. In particular the new result does not infer that actual supercritical maxima must have s near 1 anywhere. A proof that they approach unit slope, or a sufficiently sharp comparison with the positive weighted slope deficit, would finish a distinct contradiction route. Neither is established here.