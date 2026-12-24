# Physical three-coherent-packet counterexample to signed annihilation-overlap positivity

24 December 2026. This is a rigorous counterexample to a tempting auxiliary positivity statement, **not** to the original endpoint F19 and **not** to the stronger direct generator N<=D. It is important not to mistake the two: only at a stationary original F19 contact does I_a have the desired bridge to the generator. In particular this note does not establish S=1 or reduce the global numerical upper bound.

## 1. The tempting implication at an actual optimizer, and the statement refuted

Use the original pure-state N,D,J,T conventions (N=-1/4 integral sign(W_f) Delta W_f, D=T Var_nu(F'/F)); H=T^1/2, nu proportional to the unsquared coherent amplitude, and lambda=E_nu(F'/F). Define the physical centered annihilation overlap
    I_a(f) = integral sign(W_f) W_g,    g=(a-lambda)f .
The exact identity in GAUSSIAN_TILT_LAPLACE_ORDER_AND_PURITY_VOLUME.md gives N-J D/T = -I_a at a stationary optimizer (the contact S=J/T). Thus a **strict** universal positivity I_a>0 for all noncoherent states would exclude a true supercritical optimizer. It is not valid. The counterexample below uses the actual sign mask of a pure vector, not an arbitrary sign, and precisely the coherent-amplitude center lambda, not a fixed displaced vacuum center.

## 2. Exact large-separation coherent packet limit

For real L>0 and real positive coefficients c_j, j=0,...,n, let
    f_L=sum_j c_j |jL>,    F_L(z)=sum_j c_j exp(-(jL)^2/2+jL z).
Here a|jL>=jL|jL>; normalizing f_L in Hilbert norm is unnecessary by homogeneity. Gaussian lobes of the amplitude p_j(z)=exp(-|z-jL|²/2) become disjoint in L1. Hence
    H(f_L) -> sum c_j,
    lambda(f_L)/L -> m := sum j c_j / sum c_j.
For the second claim note that the numerator of lambda is the integral of e^(-|z|²/2)F'_L conj(F_L)/|F_L|. On each disk |z-jL|<L/3, write F_L=F_j+tail. The phase error from replacing conj(F_L)/|F_L| by conj(F_j)/|F_j| in the F'_j term is controlled by 2 jL times the sum of the other coherent amplitudes: |u| |(u+v)/|u+v|-u/|u||<=2|v|. The derivative tails are bounded by L sum k c_k p_k. Outside these disks all the integrated Gaussian tails tend to zero. This proves both asserted limits by direct integration. Thus
    g_L=(a-lambda) f_L,     g_L/L=sum_j c_j(j-lambda/L)|jL>,
and its coefficients converge to d_j=c_j(j-m).

Write physical phase coordinates q,p and define the real trig polynomial
    P_k(theta) = sum_(i+j=k) c_i c_j exp(i(i-j)theta),
    Q_k(theta) = sum_(i+j=k) d_i d_j exp(i(i-j)theta).
The exact coherent cross-Wigner formula (real collinear displacements, no symplectic endpoint phase) is
    pi W_fL(q,p)=sum_k exp[-(q-kL/sqrt(2))²-p²] P_k(sqrt(2)L p).
For g_L/L use the same formula with d_j(L)=c_j(j-lambda/L). Thus
    lim_(L->infty) I_a(f_L)/L² = sum_k E_theta [sign(P_k(theta)) Q_k(theta)] .      (1)
Here theta is uniform on [0,2pi]. This angular averaging uses the actual Wigner sign, not a free mask assignment. Justification: partition into strips |q-kL/sqrt(2)|<=L/(4sqrt(2)); Gaussian mass outside the union is exponentially small. Within a strip the ratio of all other Wigner envelopes to that strip's envelope is O(exp(-L²/4)), with a coefficient depending only on the fixed finite c. Therefore the actual sign differs from sign P_k only where |P_k|<=eta_L with eta_L->0. Every P_k is a nonzero real trigonometric polynomial for strictly positive c_j, so its zero set has measure zero; the Gaussian-weighted measure of the moving exceptional set tends to zero. More explicitly for any fixed eta>0 choose a bounded continuous periodic majorant of 1_(|P_k|<=eta) with mean tending to zero as eta decreases to zero. Gaussian p integration of any continuous periodic a(sqrt(2)L p) converges to its circle average by uniform trigonometric approximation and exact Gaussian Fourier multipliers. The sign function times Q_k is similarly approximated outside arbitrarily small angular neighborhoods of the finite zero set. Gaussian domination and coefficient convergence give (1).

## 3. Three packets and an explicit rational strict sign

Take n=2, c=(1,epsilon,epsilon delta) with epsilon=1/10000, delta=1/100. Write
    m=epsilon(1+2delta)/(1+epsilon+epsilon delta),
    A=m/epsilon, B=1-m, C=delta(2-m).
The centered annihilator coefficients d/epsilon=(-A,B,C). Set h=epsilon/(2delta)=1/200. The five P_k are
    1,
    2epsilon cos(theta),
    epsilon²+2epsilon delta cos(2theta),
    2epsilon² delta cos(theta),
    epsilon² delta².
The small third coherent lobe changes the sign in the center occupied by the second lobe's diagonal. This is the only delicate interference, and here it is exact. Since
    E sign(h+cos theta)=(2/pi) arcsin h,
    E sign(h+cos theta) cos theta=(2/pi) sqrt(1-h²),
and E|cos theta|=2/pi, (1) becomes
    lim I_a(f_L)/(epsilon² L²)
    = A²+C²+(4/pi)[-AB+BC-AC sqrt(1-h²)]
      +(2/pi)B² arcsin h.                                  (2)
Derive these expectations by elementary circle intervals and integration of cos over the positive arc. The circle angle 2theta has the same law as theta. The last critical feature is the suppression of the B² diagonal term by the factor E sign(h+cos 2theta), rather than factor 1 as for an isolated packet. The overlap is actually negative. The following coarse rational bounds already suffice:
    1019/1000 <= A <= 102/100,
    999/1000 <= B <= 1,  0<C<=1/50,
    arcsin h <= h/(1-h),
    3<pi<22/7.
Drop the negative -AC term. Then the right side of (2) is at most
    (102/100)² + (1/50)² - (14/11)(1019/1000)(999/1000)
         + (4/3)(1/50) + (2/3)(1/199) < -1/5 .
The adjacent exact-rational verifier checks this final inequality and the coefficient bounds. Consequently, for all sufficiently large but FINITE L, I_a(f_L)<0. Each vector has finite H and all weighted phase-space moments. The counterexample therefore belongs to the genuine physically admissible domain. If desired, each fixed sufficiently large L admits finite Fock polynomial approximants preserving the negative sign: weighted Husimi polynomial approximation from SHARP_NODAL_DERIVATIVE_COHERENT_BOUNDARY.md applies, and for these exponential-polynomial states ordinary Taylor tails also converge in every polynomially weighted amplitude L1. They control W_g in L1; W_f converges uniformly by the bounded parity operator. The zero set of W_f has measure zero by real analyticity. Dominated convergence therefore gives the signed-I_a continuity. The strict counterexample is not due to infinite-energy limits alone.

## 4. Actual generator still safely below 1 in the same regime

For ANY finite real-collinear coherent constellation with nonzero positive c_j (indeed with arbitrary fixed complex coefficients and the corresponding amplitude weights), the same strip calculation gives the direct generator limit
    lim N(f_L)/L²
    = (1/2) sum_k E sign(P_k) sum_(i+j=k) (i-j)² c_i c_j exp(i(i-j)theta),
    lim D(f_L)/L²
    = (1/2) sum_(i,j) (i-j)² c_i c_j .
The first follows from differentiating the actual Gaussian carrier: -Delta/4 inserts (L²/2)(i-j)², with the remaining derivatives L1 bounded by O(L+1). The second follows from D=T Var_nu z - 2 T and the separated Gaussian amplitude limits with first/second scaled moments (Gaussian domination). Each off-diagonal pair i<j has a conjugate pair contribution, so E |cos((i-j)theta)|=2/pi and the diagonal contributes zero. Triangle inequality in the finite angular sums yields
    limsup_(L->infty) N(f_L)/D(f_L) <= 2/pi < 1.
Also, direct angular triangle gives
    limsup J(f_L) <= sum c_j²+(4/pi)sum_(i<j)c_i c_j
                   < (sum c_j)² = lim T(f_L)
for at least two packets. Complex coefficients insert a constant pair phase and do not alter cosine's circle average or the absolute amplitude weights; they obey the same two conclusions. These asymptotic statements are not finite-L uniform bounds. For the particular three-packet state in section 3 the limiting deficits are strict.

**Conclusion:** I_a universally nonnegative is untenable even arbitrarily near the coherent projective boundary (choose epsilon ever smaller at fixed delta and then L ever larger). At an actual original contact, additional optimality information must be used to exclude the genuinely physical negative-I_a mechanism; neither the sign mask's physical realizability, score centering, nor a finite regular coherent constellation suffices. We did NOT find a physical violation of N<=D.

## 5. Explicit finite witness L=40 (no limiting existence caveat)

One may take precisely L=40 in this same counterexample. Here are deliberately loose, explicit error bounds for the finite physical integral. Continue epsilon=1e-4, delta=.01. Put h0=sum c_i and tau=exp(-L²/18). The disjoint coherent-amplitude disks of radius L/3 leave each packet with integrated amplitude tail exactly tau times its mass, hence
    |H(f_L)-h0| <= 2 h0 tau,   |H lambda/L - sum_i i c_i| <= 8 h0 tau.
The first uses the reverse triangle inequality on each disk and the triangle bound outside. For the second the on-disk phase error bound in section 2 at most 2i other-amplitude masses costs <=4 times that mass, while replacing the other derivative amplitudes by their own target magnitudes costs <=4 more. On the complement of all disks, the total discrepancy costs <=4 sum c_i p_i. Summing these errors, each misplaced amplitude belongs to its own exterior tail only once. Since 0<=m<=2, it follows that |lambda/L-m|<=16 tau (for tau<1/8). At L=40, tau<2^-88 since e>2. The three scaled coefficients of g/(epsilon L) thus differ from (-A,B,C) in total absolute error by at most (16 h0/epsilon) tau < 10^-15. In particular both coefficient l1 norms are < 3. Replacing one coefficient triple by the other changes the signed Wigner integral by < 6e-15, since each ordered coherent cross symbol has integral modulus exactly 1.

For each midpoint carrier strip |q-kL/sqrt(2)|<=L/(4sqrt(2)), all other Wigner Gaussian envelopes divided by its envelope are at most exp(-L²/4)=exp(-400). The sum of absolute trigonometric coefficients from all strips is h0²<2. Therefore the actual mask can differ from sign(P_k) on this strip only if |P_k|<=2 exp(-400)<10^-20. The two constant P_k exceed this threshold, and the nonconstant P_k are offsets + cosines with amplitude at least 2epsilon² delta=2e-10. After division by that amplitude, the exceptional angle lies in
    |cos(theta')+h'| <= 1e-10,    h' = 0 or 1/200.
This implies |cos(theta')|<1/10, where the uniform cosine law has density 1/(pi sqrt(1-x²))<1. Consequently the exceptional normalized circle measure is <=2e-10 (we may bound it by 1e-8). The Gaussian p oscillator theta=sqrt(2)L p differs from uniform circular law in relative density by at most 2 sum_(n>=1) exp(-L² n²/2) <=4 exp(-800)<1e-12. This follows from absolute Fourier summability and the Gaussian characteristic function; the bound applies to arbitrary measurable masks including these exceptional angle sets and their sign products. Composing with theta'=2theta cannot enlarge the relative density bound.

The normalized q carrier has density exp(-x²)/sqrt(pi). Its exterior-strip mass is at most sqrt(2) exp(-L²/64)<2^-24, by applying Markov to exp(x²/2). Hence replacing the actual physical sign for each normalized coherent cross carrier by sign P_k costs at most twice its absolute coefficient times [2^-24+1e-8+1e-12] in integrated modulus. Summing all ordered coefficient terms (total <9), and then replacing the Gaussian angular law by uniform (cost <9e-12), gives absolute overall normalized error less than
    6e-15 + 18(2^-24+1e-8+1e-12)+9e-12 < 1/1000.
Combining with (2) and the exact rational limit bound < -1/5 gives the explicit physical result
    I_a(|0>+10^-4 |40>+10^-6 |80>) / (epsilon² L²) < -199/1000 .
The real coherent ket labels 40 and 80 here denote displacement amplitudes, **not photon numbers**. The state is unnormalized; normalizing preserves the strictly negative sign. This finite proof does not depend on sampling high-frequency Wigner fringes. All estimates use exact coherent overlaps, Gaussian tails and rational inequalities. As explained above, this is not a failure of F19 nor evidence that this vector is stationary or maximizing; the all-state direct generator question remains open.

