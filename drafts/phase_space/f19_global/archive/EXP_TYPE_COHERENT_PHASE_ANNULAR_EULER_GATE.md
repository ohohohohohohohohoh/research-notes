# Coherent-probe phase on growing annuli: an unnormalized signed Euler test

**Status.** Analytic necessity, not an F19 proof. The localized phase estimate is unconditional for finite-exponential-type Bargmann functions; the equality with the negative-mask transform uses actual optimizer stationarity. It is a genuine signed-cancellation constraint on the microscopically rare negative region, stronger than its area being O(R).

Use the standard Bargmann chart with coherent label alpha, F analytic of finite exponential type and not zero, dgamma=exp(-|z|^2/2)dA(z)/(2pi). Let phi=bar F/|F| away from its isolated zeros. Evaluating the linear Husimi-norm derivative on a coherent probe gives, up to an immaterial constant unimodular phase,
    L(alpha)=int exp(-|z-alpha|^2/2) exp(i Im(bar alpha z)) phi(z) dA(z)/(2pi).
For A_R={R<|alpha|<2R} and R→infinity we have:
1. int_{A_R} |L(alpha)| dA(alpha)=O_F(1) for every finite-exponential-type F.
2. It is o_F(1) if the rescaled stellar measures R^{-1}sum delta_(zeta/R) converge locally to a nonatomic measure (more generally if their uniform concentration on small scaled balls tends to zero). In particular this holds for any finite-type F19 maximizer by the previously established CRG condition in CRITICAL_INDICATOR_ZERO_DENSITY_AND_WIGNER_LENS_EXTERIOR.md.
3. If n(B(z,s))<=C(1+s) uniformly in location and s>=1, it is O_F(R^{-1}). This extra microscopic assumption is stronger than CRG.

**Proof.** Jensen yields n_F(t)<=C_F(1+t), zeros counted with multiplicity. Choose big R and |z|<=3R. The harmonic carrier at alpha changes sign under translation by h=pi i alpha/|alpha|^2 (in R^2). Hence its integral is bounded by 2^{-k} times the L1 norm of the order-k finite difference, step h, of the windowed phase; choose k>=3 fixed. This argument needs no distributional derivatives at vortices. Define
    P_R(z)=C_F(1+log(2+R))+sum_{|zeta|<8R} 1/|z-zeta|.
At a zero set P_R=infinity. If P_R(z)< c_k R, the disk |u-z|<=k pi/R contains no zeros and all individual near-root denominators there stay >= half their values at z. The genus-one formula
    F'/F(u)=a + m0/u + sum_{zeta neq 0} [(u-zeta)^(-1)+zeta^(-1)]
gives |F'/F(u)|<=C_F P_R(z). The near constants sum absolutely to O_F(log R) by Jensen away from a fixed neighborhood of zero; the far paired summands cost O(R sum_{|zeta|>8R}|zeta|^-2)=O_F(1). Its jth derivative for 1<=j<k is bounded by C_{F,k} P_R(z)^(j+1) by summing reciprocal powers locally and the corresponding far tail. Thus every real order-j derivative of phi, which is a unit exponential of the imaginary logarithm there, is bounded by C P_R(z)^j through order k. Gaussian derivatives of order <=k are bounded by a slightly enlarged Gaussian window. The integral form of the kth finite difference, or the trivial bound by the sum of absolute values when P_R>=c_kR, consequently gives
    |Delta_h^k [window_alpha phi](z)| <= C_k exp(-|z-alpha|^2/8)
                                        min(1,(P_R(z)/R)^k).
Changing constants covers the threshold region. For |z|>3R discard the minimum and use the trivial Gaussian bound. Integrate in alpha over A_R and then in z:
    int_{A_R}|L| <= C_k int_{|z|<3R} min(1,(P_R/R)^k) dA + O(e^{-cR^2}).

For a positive finite measure of mass n, its planar Cauchy-potential majorant p(z)=int |z-y|^-1 dmu(y) satisfies |{p>t}|<=C n^2/t^2: integration on any finite-area set E gives int_E p<=2sqrt(pi)|E|^(1/2)n by the radial rearrangement bound on the elementary decreasing kernel. Approximate finite subsets of a superlevel if needed. Therefore int min(1,(p/R)^k)<=C_k n^2/R^2 when k>2, by layer cake. A spatially uniform additive O(log R) costs only O(R^2 (log R/R)^k). With n=O(R), this proves 1.

Partition D_(3R) by squares of side delta R, 0<delta<1/10 fixed, and include for each cell the zeros in a fixed neighboring enlargement, with count n_j. All others contribute O_F(1/delta) to P_R on that cell. The enlarged squares have uniformly bounded overlap, so sum n_j=O_F(R). Applying the preceding weak bound on each cell gives
    limsup int_A |L| <= C_F limsup max_j n_j/R
for each delta, with the negligible uniform additive error O(R^2[(log R+delta^-1)/R]^k). Local weak convergence to a nonatomic measure gives lim_{delta→0}limsup max n_j/R=0 by compactness of scaled cell centers and the closed-ball upper bound for vague convergence. Under CRG the angular distribution may have atoms, but radial dr times the angular curvature measure has no *point* atoms. This proves 2.

Under the stronger uniform local count, instead use squares of unit side. The potential of all roots between distances 1 and O(R) is O_F(log R) by dyadic summation using the local count; each enlarged cell has O_F(1) near roots. Thus sum n_j^2<=C sum n_j=O(R). Take k=4: the two costs are O(R^-1)+O(log^4(R)/R^2). This proves 3.

**Signed necessary consequence.** Let E={r: W_f(r)<0} in physical phase space and U_f(alpha)=int_E W(|alpha>,f)(r) dr, choosing the conjugate Euler convention if required. At an actual ambient maximizer,
    2 U_f(alpha)=<f,alpha> - S H(f) L(alpha)
(up to matching conjugations). The coherent overlap is Gaussian-small on A_R because |F(alpha)|<=C exp(C|alpha|). Thus 2 and 3 above hold verbatim for int_{A_R}|U_f| at such a maximizer. The absolute-value-before-integration geometric bound alone is O_F(R): |W(|alpha>,f)(r)|=|A_f(2r-k)|/pi for physical k associated to alpha, and |A_f| is Gaussian up to a linear exponential; the O(R) lens area theorem bounds the integral by convolution. This cannot account for unnormalized o(1) or O(R^-1); actual magnetic-phase cancellation matters.

A sufficient route to excluding a finite-type candidate is now to prove quantitatively excessive integrated coherent response from its actual negative domains. Under just CRG, positive limsup of int_A|U_f| would suffice; with the microscopic linear-count hypothesis a growth beyond all multiples of R^-1 would suffice. These lower bounds do not follow from the zero count or area estimate and are not claimed. In particular isolated smooth ovals of bounded size and bounded concentration can be compatible with the weaker o(1) condition even if their R^(-3/2) per-probe stationary-phase response violates the stronger R^-1 annular condition when linearly many are seen. No bound here extends to the all-broad order-two regime.