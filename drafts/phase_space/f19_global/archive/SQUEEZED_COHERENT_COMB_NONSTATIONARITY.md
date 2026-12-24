# Strict F19 ascent for axis-aligned squeezed coherent superpositions even with unbounded negative support

This extends the main finite-stellar nonstationarity theorem in one genuine infinite-rank direction. It is independent of compactness of the Wigner negative set. It does not assert anything about arbitrary orientations or prove S=1.

Let t in (0,1), kappa=sqrt(1-t²), and parametrize a coherent sum or integral **on the expanding squeeze axis** in the unsqueezed frame by
   P(z)=int_[a,b] exp(l z) dmu(l),
where a<=b are real, mu is a finite complex measure, and its outer endpoints are nonzero atoms. Coherent normalization exp(-l²/2) can be absorbed in mu. Arbitrary interior signed/complex weights and continuous parts are allowed. Set
   F(z)=kappa^(1/2) exp(t z²/2) G(kappa z),
   G(x)=int exp(-t l²/2) exp(l x) dmu(l).
This is the Bargmann function of U_t P up to overall normalization. Two distinct atoms are already normally an infinite-stellar, sign-changing example. More explicitly for P=c_1 exp(a z)+c_2 exp(b z), a<b, both coefficients nonzero, P and G have infinitely many Bargmann zeros. The unsqueezed Wigner signed symbol has negative points on infinitely many horizontal translates: on the vertical line where the two diagonal terms are equal the interference coefficient is larger than their sum by exp((b-a)^2/2), and its phase is periodic in the imaginary direction. The negative set is therefore unbounded.

**Result:** every such f is not an ambient local maximum of J/H². In particular, if S>1, a true extremizer cannot be any of these squeezed states.

1. In lab variable z=x+iy, the Wigner symbol in the unsqueezed frame (before multiplying by its real positive Gaussian) is the double integral of
   exp(-lm) exp((l+m)x+i(l-m)y) dmu(l) dconj(mu)(m).
As x->+infinity its ratio to exp(2b x) tends **uniformly in y** to exp(-b²)|mu{b}|²: the absolute contribution of all nonendpoint pairs is at most a fixed constant times the total-variation integral of exp(-(2b-l-m)x) away from (b,b), which vanishes by dominated convergence. Similarly on the far left with a. The Wigner negative set is contained in some strip |Re z|<=R, not necessarily in a compact set. Analyticity and positive trace make its zero set Lebesgue-null. The same estimate shows G(z)/(d_b exp(bz))->1 uniformly for Re z->+infinity with d_b=exp(-t b²/2)mu{b}. The squeeze transform preserves J.

2. Perturb by the actual direction h_k=F exp(k kappa z), fixed k real positive. Unsqueezing gives H_k(z)=exp(t k²/2) exp(k z) P(z+t k), by the coherent generating identity. The M derivative of P against H_k is a double finite measure integral of exp(l k) and bounded l,m exponents; its magnitude is at most C exp(tk²/2+O(k)). The Wigner cross is likewise a finite integral of coherent-pair symbols with real labels l and k+m. On |x|<=R their absolute polynomial-free factors are bounded by exp(tk²/2+O(k)); the original lab Gaussian still supplies integrability in y. Using
    J'[h_k]=M'[h_k]-2 int_{W_P<0} 2 Re W(P,H_k)
therefore yields |J'[h_k]|<=C exp(tk²/2+O(k)).

3. Let X=X_R+i X_I, independent real Gaussian coordinates with variances v=1+t, w=1-t. Then H=kappa^(-1/2)E|G(X)|. The needed oscillatory expectation has the following exact high-k asymptotic:
 E[|G(X)| exp(kX)]
    ~ |d_b| exp(t k²+v b k+v b²/2).                                      (*)

Proof: choose B so on Re z>B the above uniform endpoint domination holds and a holomorphic square root G(z)^{1/2} exists, asymptotic to sqrt(d_b) exp(bz/2) uniformly there. Use its conjugate-reflected branch for G*(z)=conj(G(conj z)); on real x,y,
 |G(x+iy)| = sqrt(G(x+iy)) sqrt(G*(x-iy)).
Put lambda=w/v<1. Choose B0 so (1-lambda)B0>B. On x<=B0 the unshifted integral is at most exp(O(k)) times a fixed absolutely Gaussian-integrable bound using exponential type of G (for negative x, exp(kx)<=exp(kB0)). On x>B0 shift the y contour to y+i lambda x. For fixed x this is licensed for the square-root product because both arguments stay in the right half-plane; the Gaussian and right-half-plane bounds make the vertical sides vanish. The two arguments after this step are (1-lambda)x+i y and (1+lambda)x-i y. Their product of square roots is
    |d_b| exp(b x) (1+o(1)), x->infinity, uniformly in all real y.
It is also bounded by a fixed multiple of exp(bx) on x>B0.

The shifted Gaussian exponential has real part
  -[t/v²] x² + [(2t/v) k+b] x - y²/(2w)
after factoring exp(bx); the imaginary part is [k-x/v]y. Its real-part saddle is x=v k+b v²/(2t). The double integral of this absolute Gaussian scales by a constant depending only on b,t times exp(tk²+v b k); the part on bounded x is negligible. Consequently the o(1) multiplicative error, uniform in y near the moving saddle, is also o(exp(tk²+v b k)) after integration. With the endpoint term alone the full unshifted integral is computed exactly from independence:
  E exp(b X_R+kX)=exp(t k²+v b k+v b²/2).
Replacing the restricted shifted Gaussian by this full Gaussian changes the answer only by exp(O(k)); either undo the shift for the endpoint alone, or estimate the half-plane remainder. This proves (*). This contour argument uses an honest holomorphic square root *only* in a uniformly root-free half-plane. It does not shift a modulus across unknown zeros.

4. Thus T'[h_k]~2H kappa^(-1/2) times the positive RHS of (*). Its quadratic rate t, versus at most t/2 for J', gives strict ratio ascent in the negative h_k direction at large fixed k and sufficiently small real step. No external publication or numerical assumption is required. Not covered: a squeezed comb oriented transverse to the expanding axis, coherent measures without endpoint atoms, generic complex two-dimensional displacement sets, or general finite-H states.
