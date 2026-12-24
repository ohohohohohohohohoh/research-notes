# Exact Poisson duality and a sharp dense Gaussian coherent-array family

Private positive F19 theorem. This addresses dense arrays via joint coherent cancellation, not separated disks. It proves the original pure one-mode sharp inequality for an explicit correlated Gaussian coefficient family, including arbitrarily many overlapping/incommensurate modes and arbitrary chirped/squeezed Gaussian limit shapes. It is NOT a proof for arbitrary coefficient arrays or all states, and gives no physical counterexample.

## 1. General ordered Weyl lattice with complex Gaussian coefficients

Use physical Q,P, vacuum wavefunction G(q)=pi^(-1/4)exp(-q²/2), and ordered modulation/translation M_p T_x G(q)=exp(ipq)G(q-x). Coherent coordinate alpha=(x+ip)/sqrt(2). Fix any integer d>=1, real column vectors a,b in R^d, and complex symmetric d-by-d matrix B with Re B positive definite. The dense array is
 f = sum_{j in Z^d} exp(-j^T B j) M_{sqrt(2)b^T j} T_{sqrt(2)a^T j} G.
Equivalently the ordinary coherent coefficient at alpha_j=(a+i b)^T j includes the known ordered gauge factor exp(i (a^Tj)(b^Tj)). This permits arbitrary correlated quadratic amplitudes/phases and redundant or irrational generators. The coefficients are absolutely summable even when distinct j map to the same or arbitrarily close physical centers; no spacing hypothesis. The wavefunction is
 f(q)=pi^(-1/4)e^(-q²/2) sum_j exp(-j^T A j+sqrt(2)q u^T j),
 A=B+a a^T, u=a+i b.
Transpose here is bilinear, NOT Hermitian.

Since Re A>0, the complex Gaussian Poisson formula gives exactly
 f(q)=pi^(-1/4)g0 exp(-Cq²/2) sum_{k in Z^d}
           exp(-pi² k^T A^-1 k + beta_k q),
  C=1-u^T A^-1 u,
  beta_k=i sqrt(2) pi u^T A^-1 k,
  g0=pi^(d/2)/sqrt(det A),
with a consistent nonzero determinant square root. To justify the complex Gaussian integral without any positivity assumption on Im B, whiten Re A and orthogonally diagonalize its real symmetric imaginary part; each resulting scalar Gaussian integral has coefficient with positive real part, and extends analytically from positive real Gaussians, including the complex linear term. The Poisson summands are Schwartz in j for each fixed q, with their ordinary Fourier transforms exponentially decaying in k, by Re A^-1>0 on real vectors. The choice of sign of k in the Fourier integral is immaterial because both signs are summed.

### Normalizable base Gaussian and positive reciprocal weight matrix

Let g_C be the normalized Gaussian proportional to exp(-Cq²/2) and write C_R=Re C, C_I=Im C. We show C_R>0 automatically: the *continuum* coefficient integral of exp(-j^T B j) M_{sqrt(2)b^Tj}T_{sqrt(2)a^Tj}G over real j exists as a Bochner L² integral, since its integrand's norm is exp(-j^T Re B j). Ordinary pointwise Gaussian integration gives the nonzero constant pi^(-1/4)g0 exp(-Cq²/2). As this must belong to L², C_R>0. This argument works even for complex correlated B.

For each real vector k define
 x_k=Re beta_k/C_R,  p_k=Im beta_k-C_I x_k.
Both are real, and e^(beta_k q)g_C(q)=exp(C x_k²/2) M_{p_k}T_{x_k}g_C(q), by completing the shifted quadratic. Thus, after dividing the original f by a common nonzero scalar (the normalization of the base Gaussian times pi^(-1/4)g0), it equals exactly
  g_C + sum_{k!=0} v_k M_{p_k}T_{x_k} g_C,
  v_k=exp(-pi² k^T A^-1 k + C x_k²/2).
Let r=Re(i A^-1 u), a real column. Then Re beta_k=sqrt(2)pi k^T r, so the coefficient magnitudes are exactly
 |v_k|=exp(-pi² k^T D k),  D=Re(A^-1)-r r^T/C_R.                    (1)

D is real symmetric positive definite. One analytic proof, valid also for redundant/incommensurate generators: take the Fourier transform in the *continuum real j* of the L²-valued coefficient integrand just considered. It is L²-valued integrable as above. Its Fourier transform at every real k is given by the same Gaussian integral, hence its ordinary Hilbert norm is a fixed positive constant times exp(-pi² k^T D k), since M and T are unitary. Boundedness of that Fourier transform gives D>=0; the Riemann-Lebesgue lemma for Banach-valued L1 functions (prove by approximation by finite sums of scalar L1 functions times fixed vectors) gives decay as |k|->infinity, excluding any nonzero real null direction. Therefore D>0. In particular the dual sum in (1) is absolutely convergent; the Poisson identity is also an H-convergent coherent-profile sum, not just a formal pointwise transformation.

## 2. Sharp F19 whenever the reciprocal Gaussian sideband budget is small

Use the independently checked current rank-free trace theorem (SHARPER_EFFECTIVE_COHERENT_LOCAL_RADIUS_380_810.md, final Appendix 6B–C SHA-256 4713313C9907C21E9C1C61AB869A1B940303F3BCDEC90C1DDDAEAB5C82A9C32A): pure normalized infidelity from some coherent state <=eta0=2^(-364) implies J<=H² strictly unless coherent. Also use the established polarized bound ||W(g,h)||_1<=sqrt(2) H(g)H(h), and displacement invariance. These are the only F19 ingredients; no conjectural global sharp bound is used.

**Theorem.** For any parameters of Section 1 such that
    tau = sum_{k in Z^d, k!=0} exp(-pi² k^T D k) <= eta0/128,          (2)
the genuine pure state f satisfies J(f)<=H(f)^2, strictly unless coherent. This condition is explicit in the original array parameters (A,C,D), not a numerical test of F19 itself.

Proof. Work after dividing out the common scalar, write f=g+h with g=g_C normalized, H(h)<=tau H(g) by the exact dual expansion and displacement invariance; ||h||_2<=tau as the same sum of ordinary unit vectors. In particular f!=0. A centered normalized pure Gaussian g has J(g)=1. Its coherent Q is a positive centered 2D Gaussian, maximal at the vacuum label with height t²=|<0|g>|². The coherent resolution int Q d²z/pi=1 and elementary Gaussian scaling yield int sqrt(Q)d²z/pi=2/t, so H(g)^2=1/t². Equivalently t²=2 sqrt(C_R)/|1+C|. Thus the base relative F19 gap is Delta=1-t², exactly its coherent infidelity (also for arbitrary chirp).

If Delta>=eta0/16, then
 H(f)^2-J(f) >= H(g)^2 [ Delta-2(1+sqrt(2))tau+(1-sqrt(2))tau²] >0.
Use H triangle in reverse and expand J via the polarized bound for two cross terms and one h term. The bracket is positive since Delta>=8tau by (2), tau<1/128, and the negative error coefficients total <5tau. No maximum allowed squeezing or H(g) is imposed.

If Delta<eta0/16, the Hilbert distance of g to the suitably phased vacuum is <=sqrt(2Delta)<sqrt(eta0/8). Spherical normalization gives ||f/||f||-g||<=2||h||<=2tau. So the normalized f has distance from that phased coherent state < sqrt(eta0/8)+eta0/64<sqrt(eta0), and infidelity less than eta0. The rank-free local theorem then proves the remainder, including the strictness classification. No position/momentum packet separation or bound on d is used.

For an elementary certificate of (2) from the smallest eigenvalue lambda of D, use the exact finite bound
 tau <= [1 + 2 exp(-pi² lambda)/(1-exp(-pi² lambda))]^d - 1.
This uses m²>=|m| for every nonzero integer. In dimension d<=2 the simple lambda>=27 suffices. Indeed pi²>9.8 and ln2<.7 imply exp(-27pi²)<2^(-377); the one-axis nonzero sum is then <2^(-375), two-axis sum minus one <2^(-373), smaller than eta0/128=2^(-371). For larger d use the displayed actual bound; no fixed dimension cutoff is essential.

## 3. Explicit dense families in both spatial and phase-space directions

### A. Arbitrarily long one-dimensional dense Gaussian theta comb

Take d=1, a=a0>0, b=0, B=b0>0 real. Original coefficients are exp(-b0 j²) on |a0 j>, i.e. physically overlapping packets on the real axis. The exact wavefunction Poisson formula is
 f(q) proportional to exp[-(b0/(b0+a0²))q²/2]
    sum_{m in Z} exp[-pi² m²/(b0+a0²)] exp[i sqrt(2) pi a0 m q/(b0+a0²)].
Here D=1/(b0+a0²). Therefore ALL a0,b0>0 with b0+a0²<=1/27 obey sharp F19, with no cutoff or normalized-coefficient lower bound. Neighbor spacing a0<=1/sqrt(27)<.193 in coherent coordinates, so this is genuinely dense, not within the sparse theorem. Letting b0 approach zero can put arbitrarily many nearby packets in the profile, and C_R=b0/(b0+a0²) ranges down to zero. The result is based on exact interference, not simply bounding individual coefficients. It also handles arbitrary global Weyl displacements/phase rotations of the state.

### B. Full two-dimensional correlated Gaussian lattice

Take a=(a_q,0), b=(0,a_p), a_q,a_p>0, B any symmetric positive definite real 2-by-2 matrix. Coherent weights are exp(-j^T B j+i a_q a_p mn) on all sites a_q m+i a_p n. A and C as above. Here C_R=1-a_q² (A^-1)_11+a_p²(A^-1)_22 and
 D=A^-1-(a_p²/C_R) A^-1 e2 e2^T A^-1
 is manifestly positive also by 1-a_q²(A^-1)_11>0. For example by Sherman-Morrison,
 D^-1=A+[a_p²/(1-a_q²(A^-1)_11)]e2e2^T.
Consequently lambda_min(D)>=27 is a transparent matrix bound on BOTH axes, even with correlated B. It applies to full two-dimensional infinite Gaussian arrays; the ordered gauge is important because arbitrary independently varied phases do not preserve this Poisson factorization. Complex symmetric B is already covered by Sections 1–2 and allows genuine quadratic lattice phase correlations.

For diagonal B=diag(b_q,b_p) the criterion simplifies to
 b_q+a_q²<=1/27,
 b_p+a_p²(1+a_q²/b_q)<=1/27,
 all positive parameters. In the original wavefunction this means Gaussian-weighted position sum times Gaussian-weighted momentum modulation. Poisson turns it into one chirped/squeezed base and a product of tiny translation/modulation sidebands. All nearest physical lattice sites can be extremely close; the proof couples the entire coefficient lattice instead of treating each site or each real pair separately.

### C. Generality and limitation

The higher-label-dimension form permits redundant generators and rational/incommensurate projections to the physical plane; the label lattice D and Gaussian covariance, not physical center separation or cardinality, control the theorem. Linear phase/center shifts achievable by common Weyl displacement are harmless. The original arbitrary finite-array formulation remains substantially broader, since arbitrary coefficient patterns need not have one Gaussian Poisson dual base with tiny sideband weight. A superposition of multiple such safe dense arrays is not automatically safe (their coherent-H overlaps and cross phases require a separate global comparison). This is a genuinely new positive dense-array subset, not a solver of the original all-state conjecture. No random parameter search or numerical counterexample claim is used.

## 4. Stronger state-dependent reciprocal budget (not restricted to tiny local cap)

All dual Gaussian profiles in (1) are displacements of the SAME normalized pure Gaussian g_C. Metaplectic covariance of the polarized Wigner symbol (apply the chirp and dilation undoing g_C) implies that any pair of them has cross Wigner L1 norm exactly 1, as for two ordinary coherent states. Thus the direct pure-state bound is J(f)<=(1+tau)^2, substantially better than generic polarized H for strongly squeezed g_C. In contrast the amplitude triangle still gives H(f)>=(1-tau)/t for tau<1, t=|<0|g_C>|. It follows that the entire original state has strict sharp F19 whenever

    tau < (1-t)/(1+t).

This is an alternative certificate to (2), allowing MACROSCOPIC sideband weight for a sufficiently noncoherent Gaussian base. For example in d<=2, lambda_min(D)>=1 implies tau<.001 by the same elementary Gaussian series (e^(-pi²)< e^-9 <1/8000), so t<=.98 suffices (then (1-t)/(1+t)>=1/99). In particular ALL one-dimensional real-axis theta combs with 0<b0<=a0² and b0+a0²<=1 satisfy sharp F19 by this direct criterion: C_R=b0/(b0+a0²)<=1/2, hence t<.98, and reciprocal lambda=1/(b0+a0²)>=1. Neighbor spacing up to 1 in coherent coordinates is allowed. This substantially enlarges the earlier conservative explicit dense family.

The exact stronger real-cross variant uses a further analytic expression, with no generic complex cross loss. Applying the inverse Gaussian chirp/squeeze to a relative dual translation (x_k-x_l,p_k-p_l) sends its physical coordinates to (sqrt(C_R)*(x_k-x_l),(p_k-p_l+C_I*(x_k-x_l))/sqrt(C_R)). Hence its coherent distance in the Gaussian frame is
    d_C(k-l)=|beta_k-beta_l|/sqrt(2 C_R).
Set v_0=1, beta_0=0. The previously proved beta(d) = min(1,(2/pi)(1+exp(-2d²))) real-coherent upper then gives
    J(f) <= sum_k |v_k|² + 2 sum_{k<l} |v_k v_l| beta(d_C(k-l)).
Compare this exact Gaussian-series upper to (1-tau)^2/t² whenever tau<1; any strict margin gives a rigorous physical sharp certificate (indeed any nonnegative margin gives the inequality). This does not require separation in the *original* dense coherent array nor even distinct dual physical translations. A still more general H lower can use weighted Gaussian overlaps in the translated amplitude metric: for physical Gaussian covariance V_C=(1/(2C_R))*[[1,-C_I],[-C_I,|C|²]], normalized coherent amplitude density is a Gaussian with covariance 2(V_C+I/2). Its pairwise overlap integrals are exactly the I_ij of UNIFORM_SPARSE_ARRAY_AND_COMPACT_CLUSTER_SHARP_CLOSURE.md with center distances sqrt(delta_r^T [2(V_C+I/2)]^-1 delta_r) and normalized weights |v_k|/(1+tau), multiplied by H(g_C). This supplies optional state-dependent certificates even with larger dual weights if actual overlaps admit a positive lower bound. It does not assert all such comparisons hold unconditionally.

### Independently verified direct reciprocal covariance identity

The independent proof audit passed Sections 1--3 and supplied an equivalent fully algebraic version of D>0 for complex B. Write A=R+i S with R=Re B+a a^T, and A^-1=P+i Q. Whitening R gives P^-1=R+S R^-1 S, P^-1 Q=-S R^-1, P+Q P^-1 Q=R^-1. Then r=-(P b+Q a), C_R=1-a^T P a+b^T P b+2a^T Q b. Consequently
 C_R-r^T P^-1 r=1-a^T R^-1 a=1/(1+a^T (Re B)^-1 a)>0.
Schur/Sherman-Morrison gives the exact directly checkable covariance
 D^-1=R+S R^-1 S+(1+a^T (Re B)^-1 a)(b-S R^-1 a)(b-S R^-1 a)^T.
This independently confirms Sections 1--3 without any positivity issue for correlated imaginary coefficient phases. It also makes the sufficient eigenvalue condition directly computable from the original coefficient matrices. The new stronger state-dependent criteria retain the original F19 scope (all states remains unresolved).
