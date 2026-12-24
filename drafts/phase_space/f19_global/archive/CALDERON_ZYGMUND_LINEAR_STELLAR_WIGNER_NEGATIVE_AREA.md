# Linear stellar count controls the area of Wigner negativity

Private F19 research, December 2026. This is a geometric phase-space theorem, NOT the mass inequality J<=H^2. It strengthens the O(R log R) lens argument of CRITICAL_INDICATOR_ZERO_DENSITY_AND_WIGNER_LENS_EXTERIOR.md using a maximal singular integral and is independent of CRG or extremality. Numerical constants here are for the standard Bargmann Wick-symbol coordinate z, not the physical density chart; it is a fixed linear dilation, irrelevant for order and universality.

**Theorems.** (i) Every pure finite-stellar-rank n state satisfies |{W_f<0}|<=C n for a numerical universal C, for *ordinary phase-space Lebesgue area*, independently of squeezing, displacement, positions/multiplicities of the stars, or other coefficients. The order n is optimal. (ii) For any pure state whose unsqueezed Bargmann entire function is of finite exponential type, |{W_f<=0} intersect D_R|=O_f(R) as R->infinity. The latter is a zero area *fraction*, not finite total area. The results include n=0, when W is strictly positive. No priority claim.

### 1. Good set and its size

Let F be nonzero of finite exponential type (first allow ordinary polynomials times linear exponentials), mu the positive measure counting all its zeros, with multiplicity. Jensen gives n(R)=mu(D_R)=O_F(1+R) (remove any finite zero at the origin or choose a nonzero center). Hence sum over nonzero stars of |zeta|^{-2} converges. Put for s not a star
    U(s)=sup_(r>0) mu(B(s,r))/r²,
    V(s)=sup_(r>0) |sum_(|s-zeta|>r) (s-zeta)^(-2)|.
These maximal quantities are defined with fixed truncation (whether boundary stars are included at a given radius makes no difference to the supremum). The tail in V is absolutely convergent for any given r. Choose epsilon=10^(-5) and G={U<=epsilon, V<=epsilon}. At a star set U=+infinity.

For n finite, plane measure |C\G|<=C_0 n/epsilon. This is the planar Hardy–Littlewood maximal measure weak-(1,1) theorem and the standard weak-(1,1) theorem from finite measures to Lebesgue measure for the maximal *truncated* Beurling singular integral. The complex kernel 1/z² is, up to the conventional pi factor, a smooth homogeneous mean-zero, L²-bounded Calderon–Zygmund kernel; this is NOT a weak-(1,1) estimate for the positive kernel 1/|z|². For a direct measure extension from the classical L¹-input theorem, mollify a finite atomic measure with a smooth radial compact approximate identity of the same L¹ mass. For each fixed rational cutoff, pointwise convergence holds off finitely many cutoff circles and atoms; take the countable cutoff supremum followed by Fatou's lemma for strict level sets. Rational cutoffs give the same sup for a finite atomic measure. The centered maximal counting density has the identical extension or follows directly from the disk covering theorem.

For infinite mu and |s|<R split mu inside/outside D_(4R). The outside atoms contribute O_F(1/R) to U uniformly in D_R, since a reaching disk has radius >3R and n(r+R)=O_F(r). Their absolute contribution to V is at most sum_(|zeta|>4R) C/|zeta|²=O_F(1/R). For R sufficiently large both <epsilon/2. Applying the finite-atomic conclusion with epsilon/2 to mu restricted to D_(4R) gives |D_R\G|<=C n(4R)/epsilon=O_F(R). The good set is nonempty.

References for the maximal-operator step: F. Nazarov, S. Treil, A. Volberg, *Weak type estimates and Cotlar inequalities for Calderón–Zygmund operators on nonhomogeneous spaces*, https://www.math.brown.edu/~streil/papers/l1/l1-5.pdf (the maximal theorem there applies to measures, including Lebesgue as underlying space); or the standard Euclidean maximal-truncation theorem plus the elementary atomic approximation above. The ancient indicator counting conclusion itself is the classical Riesz/Jensen consequence, not a new standalone zero-counting theorem.

### 2. A Lipschitz magnetic lens with no unsigned logarithmic loss

Write m=F'/F and s,t in G, d=|s-t|>0. Genus-one factorization gives the absolutely convergent difference
    m(s)-m(t)=sum [1/(s-zeta)-1/(t-zeta)].
No sloped polynomial term is present beyond the logarithmic derivative constant of a zero-free linear exponential, which cancels. For any good center s, writing N_s(r)=mu(B(s,r))<=epsilon r² and integrating by parts gives
    sum_(|s-zeta|<=L) 1/|s-zeta| <=2 epsilon L,
    sum_(|s-zeta|>L) 1/|s-zeta|³ <=3 epsilon/L.
For |s-zeta|<=2d both simple kernels summed in the difference contribute <=4epsilon d+6epsilon d, using the same bound around t since |t-zeta|<=3d. For the rest expand the exact difference to first order about s: the leading term is plus/minus (s-t) times the truncated Beurling sum at cutoff 2d, bounded by epsilon d; the remainder is <=2d² sum_(|s-zeta|>2d) |s-zeta|^(-3) <=3epsilon d. Thus m restricted to G has globally Euclidean Lipschitz constant <=14epsilon, despite the possible divergence of its unsigned square-potential on much larger sets.

Kirszbraun's Euclidean extension theorem extends m|G to M:C->C of the same Lipschitz constant c=14epsilon<1. L(s)=s+conjugate M(s) is onto by the contraction mapping theorem applied to s=z-conjugate M(s); it and its inverse are Lipschitz with constants <=1+c and <=1/(1-c). In particular |L(E)|<=(1+c)²|E| (outer measure suffices) and |L^{-1}z|<=(|z|+|M(0)|)/(1-c).

### 3. Positivity on the shifted good set

Let s in G and
    P_s(w)=F(s+w)/[F(s) exp(m(s) w)] = product E1(w/(zeta-s)),
    E1(u)=(1-u)exp(u).
The centered canonical product identity holds because both sides have the same divisor and value at zero, and the residual exponential linear term is fixed by the zero derivative there. We claim
    |P_s(w)|<=exp(10epsilon|w|²),
    |P_s(w)-1|<=18epsilon|w|² exp(10epsilon|w|²).
For b=|w|, split roots at |zeta-s|=2b. The near factors have upper log modulus <=log(1+b/d)+b/d<=2b/d, summing to <=8epsilon b². In the far factors log E1(w/(zeta-s)) = -w²/[2(zeta-s)²]+remainder, |remainder|<=(2/3)b³/|zeta-s|³ since b/d<1/2. The COMPLEX signed sum of the quadratic terms has magnitude <=epsilon b²/2 by V, and the absolute cubic remainders sum to <=epsilon b². This proves the first bound, including root positions by continuity. If b<=1/(3sqrt(epsilon)), all factors are far because a positive atom forces |zeta-s|>=1/sqrt(epsilon). The full complex log is bounded by (3/2)epsilon b² and yields the second inequality. If b is larger use |P-1|<=1+|P|<=2exp(10epsilon b²) and epsilon b²>=1/9.

For the standard symbol S_F(z)=E[F(z+w) conjugate F(z-w)] with complex Gaussian density exp(-|w|²)/pi, Weyl displacement fixes the sign-preserving relation to physical W. At z=L(s)=s+conjugate m(s), the exact complex Gaussian shift gives
    S_F(L(s))=|F(s)|² exp(|m(s)|²) E[P_s(w) conjugate P_s(-w)].
The sign in the lens is PLUS: the coherent linear terms yield exp(2|m|²) and their Gaussian tilt exp(mw−conj(mw)) shifts holomorphic w by -conjugate m and antiholomorphic w by +conjugate m, with normalization exp(-|m|²). Finite exponential type ensures this contour translation or termwise Bargmann calculation is absolutely valid. Since the expectation equals its own conjugate by w→-w, and
    |E[P_s(w)conjugate P_s(-w)]-1|
       <=36epsilon E[|w|² exp(20epsilon|w|²)]
       =36epsilon/(1-20epsilon)² <1,
the sign is strictly positive. We obtain {S_F<=0} subset L(C\G).

### 4. Counting, sharp order, and limitations

For n finite, combine the global bad set estimate and Lipschitz distortion to obtain |{S_F<=0}|<=C n. A pure finite-stellar-rank n state is a Gaussian unitary image of an ordinary degree n Bargmann polynomial (triangular metaplectic map on the finite polynomial core); the affine symplectic action on the physical Wigner plane preserves area. This extends the bound to all finite rank even where the lab Bargmann function has a quadratic exponential. For infinite finite type, apply section 1 on the enlarged disk containing L^{-1}(D_R), giving |{S_F<=0} intersect D_R|=O_F(R), or the more precise O(n(CR+C_F)) once R is large. Stellar count and W sign coordinates must be converted consistently.

This universal order cannot be improved to o(n). For each n use P_L(z)=product_(j=1)^n(z-jL). For large L the translated polynomial P_L(jL+w)/P_L'(jL) tends coefficientwise (degree n fixed) to w at each j. The sign polynomial at jL+w, divided by |P_L'(jL)|², therefore tends uniformly on each compact disk to |w|²-1 by its finite anti-Wick derivative formula. For L=L(n) sufficiently large all n separated disks of radius 1/2 are negative. Physical coordinates rescale area by a fixed factor. These remote negative islands can have exceedingly small Wigner *mass*; no bound on the signed Euler norm or F19 follows merely from an optimal area count. For actual exponential-type optimizers with nondegenerate indicator K, the count n(R) itself is asymptotic to Per(K) R/(2pi) in matching coordinates by the independent CRG/Jensen argument.
