# Sharp cubic finite-step tangent barrier and all-rank coherent boundary with no escaped descendant area

Private F19 soft chi-square auxiliary, 24 Dec 2026 (08:05 cycle). This is the exact Gaussian physical localization from SOFT_CHISQUARE_ALL_SCALE_THERMAL_IDENTITY_AND_GENERATOR_GATE.md, NOT a free conditional-purity relaxation and NOT the distinct E thermal ratio. It excludes the entire coherent boundary as a source of finite-step violations at c>=.26 for *any fixed nontrivial attenuation*. It does not exclude a noncoherent intermediate input, prove U<=.26, or advance global original S numerically.

Notation as in UNIFORM_ALL_STATE_FINITE_STEP_QUOTIENT_AND_STRICT_EXTREMIZER_FILTER.md: T=H^2, M=||f||^2, D=T-M, X=I-M/3, A_r=(1-r^2) integral over actual G_(r,x)=D(x)r^N D(-x). Let 0<t=r^2<1 be fixed. Write

    d_0=d_1=x_0=x_1=0,
    d_n=2^(n-1)-1, x_n=i_n-1/3, n>=2,
    i_n=[2(2^n-1)^2+2-(4^n+(-2)^n)/2]/3^(n+1),
    bard_n(t)=E[d_B], barx_n(t)=E[x_B], B~Bin(n,t).
    b=sqrt(3)/8.

**Theorem.** For every sequence of finite-H physical pure states with D>0 and D/T->0,

    limsup (X-A_rX)/(D-A_rD) <= max{b, C(t)},
    C(t)=(5+4t^2/(1+t))/27.                                  (1)

C(t) is exactly the supremum over all fixed finite polynomial tangent directions (not just a cubic lower bound). In particular the RHS is <=7/27<.26 for every fixed 0<t<1; if t<=1/2 it equals b. For each given nontrivial attenuation and each c>max{b,C(t)} there is a uniform coherent neighborhood in which the true finite-step test Phi_c-A_rPhi_c>=eta(D-A_rD) with some eta>0. Neither the neighborhood radius nor the remainder is asserted uniform as t->0 or 1. The key stronger statement below: no escaped coherent-boundary perturbation area survives in either A_rD or A_rX at order D.

## 1. Reuse the established rank-free boundary compactness

The independently checked UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md, sharpened by COHERENT_CROSS_HEAT_GAP_AND_UNIFORM_FINITE_STEP_LOCALIZATION.md, gives the following precise input. Move to the actual coherent maximum, remove the constant scalar, and write F_j=1+h_j with h_j(0)=h'_j(0)=0. This preserves all ratios by degree-two homogeneity and displacement invariance. Set

    delta_j=H(1+h_j)^2-1 ->0,
    g_j=h_j/sqrt(delta_j) -> g strongly in H and Hilbert norm after extraction,
    Q=sum_(n>=2)2^n |g_n|^2 <=2,
    l=1-Q/2>=0.

Here g_n are the normalized Fock coefficients of the fixed limit g. The h_j index j is the input sequence, not its Fock degree. Then

    D/δ -> 1-||g||^2 = l+sum d_n |g_n|^2 >=1/2,
    limsup X/δ <= b l + sum x_n |g_n|^2.                    (2)

The extraction works for every subsequence used to test a limsup. The limit has zero constant and linear coefficients. The original proof uses the Jensen correction d_h=p0(|1+h|-1-Re h), p0=exp(-|z|^2/2), with int d_h dmu=2(H(1+h)-1)=O(δ), dmu=d^2z/pi. In particular d_h/δ -> d_g=p0(Im g)^2/2 locally and the total L1 masses of d_h/δ are bounded; strong L1 convergence over the whole plane is NOT assumed. This is exactly where escaped area l can reside.

## 2. Exact total descendant D quadratic limit, despite escaping Jensen area

Use the already verified physical heat identity in PHYSICAL_TERMINAL_FOURIER_CURVATURE_AND_SOFT_RATIO_1_27.md,

    A_r D=(1+tau) int p P_tau p dmu - M,
    tau=t/(1-t)>0, P_tau=exp(tau Delta), p=p0 |1+h|.

Write p=p0+ell+d_h, ell=p0 Re h. The vacuum term is exactly 1 before subtracting M. The linear term int ell P_tau p0 is zero by angular mean of h (constant term zero). Because ell/sqrt(δ) -> ell_g=p0 Re g in L2(dmu) and L1(dmu), the ell^2 term converges after division by δ by the L2 heat contraction. The d_h term paired with P_tau p0 also converges:

    lim int (d_h/δ) P_tau p0 = int d_g P_tau p0.

Indeed the test function is bounded continuous decaying to zero (Gaussian); the d_h/δ masses are bounded and converge locally, permitting a fixed compact cutoff followed by a tail supremum bound. The remaining mixed terms are o(δ): the bounded convolution kernel yields |int ell P_tau d_h|<=C_tau ||ell||_1 ||d_h||_1=O(δ^(3/2)), and int d_h P_tau d_h=O(δ^2). Finally M=1+δ||g||^2+o(δ).

Thus the limit of A_r D/δ is exactly the classical quadratic functional

    (1+tau)[int ell_g P_tau ell_g + 2 int d_g P_tau p0] - ||g||^2.       (3)

For finite polynomial g, this is sum bard_n(t)|g_n|^2 by the exact binomial localization of fixed directional quadratic coefficients (SOFT_GENERATOR_CUBIC_EXACT_COUNTEREXAMPLE_AND_LOCAL_THRESHOLD.md). For general present g, approximate by Fock truncations in L2(Gamma2) (Gamma2=p0 dmu/2), which is possible since Q<infty. This gives L2 and L1 convergence of ell_g, L1 convergence of d_g, and Hilbert convergence, so (3) is continuous in that norm. The sums converge since 0<=bard_n(t)<=d_n and Q<infty. We conclude

    lim A_r D/δ = sum bard_n(t)|g_n|^2.                     (4)

There is no contribution from l in this limit: it was multiplied by the decaying heat test function. This is more than the earlier D contraction.

## 3. From the exact total D limit to the actual nonlinear descendant X limit

At each fixed x, recenter the exact filter by the constant displacement -(1-r)x, so its actual Bargmann symbol becomes

    exp[-(1-t)|x|^2/2] (1+h_j(r z+(1-t)x)).

Let q_x=g(r z+(1-t)x). Then h_j(rz+(1-t)x)/sqrt(δ) -> q_x strongly in H and Hilbert norm and locally uniformly. Here every fixed r<1 is allowed: the Hilbert evaluation bound for g_j-g gives the ordinary envelope C_x exp(r^2 |z|^2/2+C_x|z|), whose product with the H Gaussian exp(-|z|^2/2) is integrable; the squared version with the Hilbert Gaussian exp(-|z|^2) is also integrable. This does NOT assume strong convergence in L2(Gamma2) for r close to 1.

The extra peak displacement y_j=y_j(x) tends to zero and is O_x(sqrt(δ)). To see it is the actual peak, the coherent amplitudes above converge uniformly to the vacuum by the same point evaluation bound with the Gaussian; hence every maximum tends to zero. At any maximum in a fixed small disk the nonzero-symbol condition and the equation conj(y)=F'_window(y)/F_window(y) give |y|<=C_x sqrt(δ) by bounded local derivatives. The normalized symbol after this displacement is 1+u_j, with u_j(0)=u'_j(0)=0 and

    u_j/sqrt(δ) -> q_x^perp=q_x-q_x(0)-q'_x(0) z

strongly in H, Hilbert and locally. In detail the normalized symbol is exp(-conj(y_j)z)[1+h_j(r(z+y_j)+(1-t)x)]/[1+h_j(ry_j+(1-t)x)], and conj(y_j)/sqrt(δ)->q'_x(0). The scalar from displacement/evaluation tends to exp[-(1-t)|x|^2/2] in modulus. For strong convergence of the divided perturbation, the exponential scalar correction divided by sqrt(δ) is bounded by C_x(1+|z|)exp(C_x sqrt(δ)|z|), and the shifted h term divided by sqrt(δ) by C_x exp(r^2|z|^2/2+C_x|z|). The strict Gaussian margin in H and Hilbert norms justifies dominated convergence for both.

For a.e. x the coefficients of q_x obey sum 2^k|q_(x,k)|^2<infty. Indeed the exact holomorphic expansion under the probability weight dP_t(x)=(1-t)e^{-(1-t)|x|^2}dmu(x) gives

    q_(x,k)=sum_(n>=k) g_n sqrt(binom(n,k)/(n-k)!) r^k (1-t)^(n-k) x^(n-k),
    int |q_(x,k)|^2 dP_t(x)
        = sum_(n>=k)|g_n|^2 binom(n,k)t^k(1-t)^(n-k).             (5)

The identity follows by integrating the angular orthogonality of each Taylor series on every circle, then Tonelli of the nonnegative squared coefficients and complex Gaussian moments. Accordingly the integral of sum 2^k|q_(x,k)|^2 is sum (1+t)^n|g_n|^2<=Q.

Write d_x=e^{-(1-t)|x|^2} sum_(k>=2)d_k|q_(x,k)|^2. Local expansion of the nonnegative Jensen correction for 1+u_j and Fatou give

    liminf D(G_(r,x)f_j)/δ >= d_x                                   (6)

for a.e. x. More explicitly, after peak normalization H^2-1 has liminf divided by δ at least (1/2) sum 2^k|q_(x,k)^perp|^2 (k>=2), because the local limit of the Jensen correction divided by δ is p0(Im q_x^perp)^2/2 and angular orthogonality applies. M-1 divided by δ converges to ||q_x^perp||^2 by Hilbert convergence. Multiply by the actual peak scalar to obtain (6).

Now (5) shows (1-t) int d_x dmu=sum bard_n|g_n|^2, exactly the total found in (4). This converts liminf (6) into **L1 convergence** of the nonnegative densities (1-t)D_x/δ to (1-t)d_x. Proof: the negative part of their difference is bounded by the limiting integrable density and tends to zero pointwise by liminf; its integral tends to zero. The total signed difference integral tends to zero by (4)-(5), so the positive part also vanishes in L1. This argument is valid without pointwise convergence of T initially.

Every subsequence now has a further subsequence on which D_x/δ->d_x a.e. Fix such an x. If d_x=0, the global |X|<=K D from the previously proved all-state quotient boundedness gives X_x/δ->0. If d_x>0, the actual peak-normalized excess a_j(x)=H(1+u_j)^2-1 divided by δ converges to (1/2) Q_x, Q_x=sum_(k>=2)2^k|q_(x,k)|^2, using the D limit and Hilbert limit. Then u_j/sqrt(a_j(x))->sqrt(2/Q_x) q_x^perp strongly in H, whose weighted E2=2. In the prior exact near-coherent expansion, E2=2 exhausts the Jensen budget, so escaping outer I is o(a_j(x)); the inner quadratic gives the exact X coefficient. Restoring the scalar,

    X_x/δ -> e^{-(1-t)|x|^2} sum_(k>=2)x_k|q_(x,k)|^2.

As the absolute value of this density is bounded by K D_x/δ, whose densities converge in L1, the dominated-by-L1-convergent density argument gives integrated convergence (on the chosen subsequence, hence on every subsequence). By (5) the result is

    lim A_r X/δ = sum barx_n(t)|g_n|^2.                    (7)

In particular a high-degree/weak-null perturbation with only escaped Jensen area in (2) has A_rX,A_rD=o(δ). Neither (4) nor (7) holds uniformly for t drifting to 1; the proof fixed a strictly positive heat parameter and used strict Gaussian margin r<1.

## 4. Compute the exact fixed-direction supremum and obtain the uniform boundary

Subtract (4),(7) from (2). The limiting denominator divided by δ is

    l+sum (d_n-bard_n(t)) |g_n|^2 >= (1-t)/2>0

(the established D contraction gives the last lower bound); the limsup of the numerator is at most

    b l+sum (x_n-barx_n(t)) |g_n|^2.

For every n>=2, d_n-bard_n(t)>0. Thus the desired bound is max(b,sup directional quotient).

For n=3 one has d3=3,d2=1,x3=5/9,x2=1/27. Binomial averaging gives bard3=3 t^2, barx3=t^2/9+4t^3/9. Hence this exact directional quotient equals

    (5-t^2-4t^3)/(27(1-t^2)) = (5+4t^2/(1+t))/27 = C(t).     (8)

For any fixed t put c=C(t), and A_n=c d_n-x_n (A0=A1=0). Then A2>0 since c>=5/27. The independently checked coefficient bound in FINITE_STEP_PHYSICAL_VARIANCE_AND_CUBIC_ATTENUATION_THRESHOLD.md is (i_n-i_(n-1))/2^(n-2)<=37/243 for n>=4, so A_n increases strictly for n>=4. Also A4>A2 directly: A4-A2=6c-(316/243-10/27)>=30/27-226/243=44/243>0. Therefore each A_n for n>=4 is a strict record compared with all lower n. At n=2 likewise. Thus A_n>E[A_B] for n=2 or n>=4 (B~Bin(n,t), t<1), while equality holds for n=3 by (8). This establishes the exact supremum in (1), including attainability in the limiting cubic tangent. Since C(t) increases from 5/27 to 7/27 and b<7/27, any c>=.26 has strict finite-step margin near the actual coherent orbit at every fixed t. For t<=1/2, C(t)<=17/81<b (verify 136^2<3*81^2). The general max bound uses b only as an established upper bound for the escaped original contribution; equality b for the boundary itself is NOT asserted.

This result leaves precisely noncoherent inputs away from D/T=0 as possible violations of c=.26-.28 finite-step monotonicity. Combined with the existing D contraction it excludes the coherent boundary uniformly without any arbitrary-degree fixed Taylor-direction assumption. No claim is made about the optimal global U_r.

## 5. Exploratory generator stress, not used in proof

Separate numerical stress on true physical finite polynomials (degrees 3,4,6,8,10; 250 initial states each, then Powell refinements of top 3) used the actual origin generator with positive K and exact Laguerre Wigner, finite-grid Fourier derivatives, and B from exact convolution moment algebra. Refined values at spacings .09 and .065 all stayed below .26, the best approaching .259259 from below in cubic directions; grid divisions masked very small denominators, with no interval certificate. This supplies no proof of the generator sign, and no physical borderline failure was found. The new result is (1)-(8), not this search.

No public posting or Codex.