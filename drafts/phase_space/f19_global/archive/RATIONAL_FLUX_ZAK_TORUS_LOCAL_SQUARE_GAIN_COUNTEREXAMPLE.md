# Exact rational-flux Zak fibers and the local square-gain obstruction

Private F19 result. No full one-mode proof or counterexample. This is an exact physical pure-state counterexample to a *stronger local fiber inequality*, even with all the vacuum reciprocal-lattice invariants, and a separate exact sharp-bound obstruction upon dropping purity. No random or numerical search.

## 1. Exact torus norm identity

Physical coherent states are D(q,p)G, G(t)=pi^(-1/4) exp(-t^2/2), D(q,p)f(t)=exp(ip(t-q/2)) f(t-q). Pi f(t)=f(-t). Put
 A_f(r)=<D(r)G,f>, B_f(r)=<D(r)Pi f,f>=pi W_f(r/2).
The last identity follows directly by changing the Wigner integration variable to t-q/2. For Lambda=(l Z,k Z) and a fundamental rectangle C define
 h_f(s)=sum_{lambda in Lambda}|A_f(s+lambda)|,
 b_f(s)=sum_{lambda in Lambda}|B_f(s+lambda)|.
With dmu=dq dp/(2pi), Tonelli and the Wigner Jacobian give
 int_C h_f dmu=2H(f), int_C b_f dmu=2J(f),
 so exact F19 is
 int_C b_f <= (1/2)(int_C h_f)^2.
In particular no pointwise comparison with h_f^2 follows by Jensen in the useful direction. All results below exploit the actual same-input rank one, not arbitrary cross-Wigner fields.

At critical flux lk=2pi let Z_l f(x,theta)=sum_m f(x+ml)e^{-im theta}, 0<=x<l. It is unitary onto its quasi-periodic torus convention with norm int dx dtheta/(2pi). Multiplication by exp(inkQ) and translation by jl act by the characters exp(inkx) and exp(-ij theta), up to unit gauge constants; their product gives every lattice Weyl displacement. Consequently h_f(s) is exactly the Wiener-algebra norm (absolute sum of Fourier coefficients, using torus Haar normalization) of l Z_l f conjugate(Z_l D(s)G), and b_f(s) the analogous norm with Pi f instead of G. This follows by taking the inner product with each lattice-translated D(s)G or D(s)Pi f. The global Weyl commutator phase does not affect absolute values. Thus B in every actual fiber still comes from the same vector. The critical flux axial word of arbitrary finite depth in periodic functions of kQ and lP factors into a product of two commuting unimodular phase functions in the Zak representation. In particular |Z_l f|=|Z_l G| exactly.

For flux lk=2pi/n, n a positive integer, use Zak period L=nl=2pi/k. Group x=x0+j l, 0<=x0<l, j=0,...,n-1 to obtain an n-component vector at each (x0,theta). The fundamental U=e^{ikQ} acts diagonally as exp(ikx0) exp(2pi i j/n), and V=e^{ilP} acts by cyclic shift with wrap factor e^{i theta}, using the above Zak sign. Every axial periodic plate, and every finite mixed word, is an exact unitary matrix on this vector, preserving its norm pointwise. The original real positive/negative Wigner and mandatory coupling between different Zak fibers have not been replaced by a classical probability distribution. The reciprocal translations D(nl m,nk h) commute with the word; consequently the signed Wigner periodization on (l,k) and positive Husimi periodization coincide with the vacuum at every such output. (Normalization and periodization proof in MIXED_PHASE_WORDS_DUAL_FLUX_ESCAPE_AND_LATTICE_INVARIANT.md.)

## 2. A natural local square gain fails in genuine pure states

Even on this restricted orbit one cannot assert the vacuum-relative pointwise estimate
 b_f(s)/b_G(s) <= [h_f(s)/h_G(s)]^2.                   (L)
The vacuum-relative version is stronger/more natural than an unnormalized pointwise estimate, which can fail even at vacuum on a critical lattice because its periodized norm is nonconstant. Relation (L) is only a proposed *local gain*; not by itself sufficient for the integrated F19 due to the direction of Jensen. The counterexample is genuinely on the discrete phase-space torus; it is not merely a failure of a continuous fixed-position comparison.

For ANY rational flux kl=2pi p/n with positive coprime integers p,n, fix f_t=exp(i t sin(nk Q))G, normalized pure, arbitrarily small real t. This harmonic is an allowed periodic axial gate. It preserves ALL reciprocal-lattice ambiguity values and hence both periodizations of interest. At critical commuting flux it also preserves the scalar vacuum Zak modulus; at reciprocal integer flux it preserves the full vector fiber norm. Put a_m=exp(-m^2 k^2/4), d_m(t)=sum_h J_h(t) a_{m-nh}, with J_h the ordinary Bessel coefficients, and
 F(t)=||d(t)||_l1/||a||_l1.

At s=0 the Weyl sample q=j l, p=m k has coherent amplitude
 A_{f_t}(jl,mk)=exp(-j^2 l^2/4) sum_h e^{ihnk jl/2}J_h(t)a_{m-nh}
              =exp(-j^2 l^2/4) d_m((-1)^(pj)t).
The Fourier series exp(i t sin x)=sum_h J_h(t)e^{ihx} is absolutely summable (fixed bounded t) by its factorial estimate. For the Wigner sample B_{f_t}, the integration variable y sees the exact phase
 t[sin(nk(q/2+y))-sin(nk(q/2-y))]=2t cos(nk q/2)sin(nk y).
Thus, with the same normalization,
 B_{f_t}(jl,mk)=exp(-j^2l^2/4) d_m(2(-1)^(pj)t).
Evenness a_{-m}=a_m and the identity J_{-h}(t)=J_h(-t) give d_m(-t)=d_{-m}(t). The row sums therefore do not depend on the parity factor. With C_l=sum_j exp(-j^2l^2/4), exactly
 h_t(0)=C_l ||d(t)||_1, b_t(0)=C_l ||d(2t)||_1,
 h_G(0)=b_G(0)=C_l||a||_1.
Condition (L) at s=0 is simply F(2t)<=F(t)^2.

**Strict growth for every nonzero t.** All d_m(t) are real, and their sum is ||a||_1, since the Bessel series sums to 1 at phase zero. Suppose every d_m were nonnegative. For every real s, absolute convergence of the exponentially weighted convolution (by Bessel factorial decay and Gaussian decay of a) gives
 sum_m d_m(t)e^{sm} = [sum_m a_m e^{sm}] exp(t sinh(ns)).
Completing the square gives sum_m a_m e^{sm}<=C_k exp(s^2/k^2), uniformly in s, by boundedness of all translates of the discrete Gaussian sum. Take s to minus infinity if t>0 and to plus infinity if t<0. The right side goes to zero faster than every exp(-c|s|), whereas a single strictly positive d_m contributes d_m exp(sm), which cannot decay that fast. There must be at least one strictly positive coefficient because their sum is ||a||_1>0. Contradiction. Thus at least one d_m is negative, giving F(t)>1 for each t!=0.

**No linear term at the origin.** By the analytic l1 Bessel expansion,
 d(t)=a+(t/2)(a_{m-n}-a_{m+n})_m+O_l1(t^2).
Every a_m>0. Absolute summability of the linear derivative, Lipschitz continuity in l1 of the norm, and dominated convergence of its difference quotients at strictly positive a imply derivative zero: the derivative is the sum of all linear coefficients, which telescopes. Thus F(t)=1+o(|t|). One only needs this first-order statement, not a uniform lower bound on sign-change locations at large m.

**Dyadic contradiction and open failure.** Suppose (L) held for this family for every 0<t<epsilon. Fix such t and iterate its inequality at t/2^j, obtaining
 log F(t) <= 2^j log F(t/2^j) -> 0.
This contradicts the proved strict positivity log F(t)>0. Hence at arbitrarily small positive amplitudes (L) fails strictly at s=0. The lattice sums h_f,b_f for this fixed t are continuous in the torus shift s: use the absolutely summable Bessel weights, uniform in s for the Wigner formula, and uniform tail control of the Gaussian translated lattice sums on a compact rectangle. The strictly positive vacuum denominators are continuous. Strict failure therefore holds in a nonempty OPEN torus neighborhood, not just at one conditioning point. This is an exact physical one-mode pure phenomenon. The outputs converge to vacuum in H since the Bessel l1 difference from the identity goes to zero, so the established near-coherent inequality guarantees actual F19 eventually along these counterexamples to (L).

## 3. Convexifying even the exact invariant loses the sharp bound

The earlier Bell lift J(A)<=L(A) with L(A)=(1/4)int int |<z|A|y>|dmu(z)dmu(y) is equivalent to F19 for pure A. A stronger obstruction retains the reciprocal invariants EXACTLY: for a nonzero lattice displacement r in Lambda set
 A=(1-e)|0><0|+e D(r)|0><0|D(r)^*,   0<e<1.
Both pure projector terms are on the periodic axial phase orbit of vacuum (take a monomial unimodular Fourier multiplier), and both agree with vacuum on all reciprocal Weyl coefficients. Indeed conjugation by D(r) multiplies the tested coefficient by exp(i symp(r,r_test))=1. Their mixture therefore has exactly the same signed Wigner and Husimi periodizations as vacuum, and has positive Wigner density with J(A)=1. Yet L(A)<1 strictly. Triangle gives <=1 since each coherent term has L=1; equality would require their coherent kernels to have the same complex phase almost everywhere. The Weyl/Bargmann generating function for a translated vacuum gives a nonconstant phase exp(i Im(alpha conjugate(z)+conjugate(alpha)y)) relative to the zero-displacement kernel, and their magnitudes never vanish. For nonzero displacement alpha these phases differ off a null union of real affine hyperplanes. Strict triangle on positive measure proves the claim. Thus also the convex hull of orbit constraints cannot replace the exact pure rank-one assumption. This is NOT a counterexample to mixed F19, whose denominator uses square roots of the positive diagonal Husimi values rather than L(A). Nor is it a counterexample to any bound on actual pure states.

## 4. Scope and remaining exact target

The proved failure rules out handling each relative torus cell independently by such a calibrated square gain, or simply convexifying the pure lattice orbit. A global comparison must exploit interactions among cells. At fixed rational flux the finite matrix description above is exact but its torus parameter remains continuous, so one has not reduced to an optimization over a single finite-dimensional matrix alone.

Conversely the whole set of 1/n flux groups (allow arbitrary integer harmonic axial sine/cosine generators and finite depth) has dense union in H among normalized states. To see this, use the independently proved eight bounded-gate strong-H density result: axial sine/cosine frequencies 1 and sqrt(2) approximate arbitrary states through finite words. For each such finite word choose l=k=sqrt(2pi/n); approximate each of its finitely many frequencies by an integer multiple of k (resp. l). For fixed duration the sine or cosine exponential Fourier expansion converges in absolute coefficient sum, independent of frequency. Weyl displacements are strongly continuous in H and isometric; finite truncation and uniform tails imply strong convergence as the chosen harmonic approaches the target frequency. The finite word approximation follows from the uniform product operator bounds on H. Finally choose n sufficiently large for the given target tolerance. Thus proving the *integrated* target on all these finite rational fiber groups uniformly would genuinely solve F19 by H continuity of J,T. This density statement does not apply to one fixed n, and the exact local square-gain counterexample does not refute the integrated target on any one group.
