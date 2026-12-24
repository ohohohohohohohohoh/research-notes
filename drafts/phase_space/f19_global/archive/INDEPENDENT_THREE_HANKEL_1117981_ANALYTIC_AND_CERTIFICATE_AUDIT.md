# Independent analytic and exact arithmetic audit of the 1.117981 F19 global bound

PASS for THREE_HANKEL_EVEN_SLICE_GLOBAL_BOUND_1117981.md. This is the uniform upper bound \(S<1.117981\), not the conjectured endpoint 1. Native Windows rerun of verify_even_slice_three_hankel_chord.js gave:
    PASS 400 vertices (all rational outward bounds).
    max vertex upper floor display 0.080850104048
    max K² floor display 0.281777238295
    small-x positive bracket floor display 0.262850800000
    uniform squared upper floor display 1.249880090214
    S < 1.117981 (exact rational comparison).

## Hardy dual and angular factors

H¹ analytic circle factorization into two H² functions with exact product of L² norms equal to the mean absolute g is valid for any analytic-neighborhood circle function: remove finite disk zeros by a finite Blaschke factor, take the analytic square root of the remaining zero-free quotient, and allocate the Blaschke factor to one factor. Boundary zeros are handled by radii from below. Thus coefficient-functionals are bounded by the operator norms of the corresponding finite Hankel coefficient matrices. The first matrix [[1−q²,q],[q,0]] has eigenvalues 1 and −q². For the second with entries [[0,α,β],[α,β,0],[β,0,0]], the PSD test of I minus it reduces to α²/(1−β)+β²=1, since the remaining Schur block is diag(1−β,1). Its nonnegative real entries ensure its top eigenvalue dominates each absolute negative eigenvalue by taking absolute vector entries in the Rayleigh form. β=1 is coordinate reversal. Thus both matrices have norm≤1. In each case common phase and rotation align the two chosen complex coefficients (two real phase freedoms), including zero coefficients by continuity. No real coefficient restriction.

If F is even, P(z,w)=F((z+w)/√2)F((z−w)/√2) is even in each variable and symmetric under exchange. In the even circle variable the first dual extracts P0,P2 (actual degrees w^0,w²). For the second dual on P₂(z), working in the even circle variable extracts actual z²,z⁴. Direct expansion gives:
  [z²w²]P = 12 c0 c4/(4√24) −2 c2²/8 = (√6 c0 c4−c2²)/4.
  [z⁴w²]P = 30 c0 c6/(8√720)−c2 c4/(4√48).
The latter negative term comes from (z²−w²)²(z²+w²), not a sign typo. Higher photon coefficients do not appear in either fixed low-order coefficient even for infinite Fock expansions.

## Radial integrations and continuous simplex

Let X=|z|²/2,Y=|w|²/2, independent Exp(1), integrate Y≤X and multiply by two by symmetry. Then the baseline from P0 is exactly \(2-\sum 2^{-n}|c_n|²\) by integrating X^n/n! times \(2e^{-X}(1-e^{-X})\). For q=cY/X, the q² cost gives \(l_n=2(n+1)\int_0^1 s²(1+s)^{-n-2}ds=2(n+1)\int_0^{1/2}u²(1-u)^{n-2}du\). Verified l0=3−4log2<1/4, l2=1/4, l4=1/6, l6=33/320. For n≥2 the successive difference divided by 2 is the integral of \(u²(1-u)^{n-2}[1-(n+2)u]\), i.e. boundary \(2^{-n-2}\) minus twice the positive integral; even the coarse lower bound \(2^{-(n-2)}/24\) makes this negative.

The radial gains are \(8c E[Y²1_{Y≤X}]=2c\) then \(16c E[XY²1_{Y≤X}]=10c\). First coefficient has /4, second retains its binomial factors. Thus \(C_4^2=25/192,\ C_6^2=125/64\), with signs of unfavorable phases handled by elementary reverse triangle lower bounds.

With x=|c0| and simplex y,v,w for remaining total mass, the two vacuum losses combine by a single Cauchy inequality \(x c\sqrt{3α²/2+125β²/64}\sqrt{|c4|²+|c6|²}\), bounded by xK since \(|c4|²+|c6|²\le(1-x²)(1-y)\le1-y\). The residual B is convex on each strip because -√(yv) is convex and its multiplier is nonnegative. The strip-simplex intersection is exactly the convex hull of its four tested vertices (degenerate coincident vertices harmless at y=1). K² is monotone decreasing in y, so the low endpoint test suffices. No hidden grid interpolation error.

Exact BigInt certificate audited line by line: rational denominators kept positive, square-root floor of floor(2^88 radicand) is a valid lower enclosure, every use subtracts positive gains or subtracts the exact cross radical in d² to get an upper bound, all parameter ranges tested. Rerun result above. Small-x bridge and x∈[.2,1] concavity bridge check exactly: for A²=1.919, 1.385<A<1.386, the bracket subtracting .54x and 1.169x² is >.2628508 at worst; on remaining interval sqrt((7−3x²)/4) is concave, lies above the candidate line at .2 and agrees at 1. Vacuum x=1 is handled separately; quotient normalization excludes division by zero. This proves the asserted global even chord.

## Arbitrary complex infinite-rank pure states and mixed extension

No finite photon cutoff enters the circle tests. Infinite entire expansions converge normally on finite circles; positive radial squared terms and Gaussian change of variables use Tonelli. For an arbitrary finite-H pure f, coherent projection of the two-mode unitary balanced beam-splitter output gives a physical finite-H even relative slice η_s for almost every center coherent label s, since coherent synthesis and Tonelli give \(\int H(\eta_s)d\mu(s)=2T<∞\). Exchange symmetry forces even relative parity for the entire state (not only finite-rank approximants). Vacuum-slice amplitude absolute value is \(|A_f(s/\sqrt2)|²\), hence \(\int |\langle0|\eta_s\rangle|d\mu(s)=2u²\).

Physical center marginal is \(W_\sigma(s)=2\int W_f(y)W_f(\sqrt2s-y)dy\). For pure f the second factor is reflection about \(s/\sqrt2\), and the polarized Moyal identity gives exactly \(\pi|W_f(s/\sqrt2)|²\); this is why the actual center marginal is nonnegative, not an assumption on W_f. Its mass is u⁴. Thus \(M_W=\int\sqrt{W_\sigma}=2\sqrt\pi J\). Husimi heat smoothing \(Q_\sigma=e^{\Delta/4}W_\sigma\) equals \(\|\eta_s\|²/(2\pi)\) in physical s with \(ds=2\pi d\mu(s)\), so \(M_Q/(2\sqrt\pi)=(1/\sqrt2)\int\|\eta_s\|d\mu(s)\). Integrate the new chord; this gives \(M_Q/(2\sqrt\pi)\le bT+d u²\), \(b=\sqrt2/A,d=\sqrt2-b\).

The previously independently audited Townes/GN lower heat increment is \((M_Q²-M_W²)/(4\pi)\ge k u⁴,\ k=.93110941705\). Its use is valid for this nonnegative L1 Wσ with finite M_W and finite M_Q (even if initial Wσ not Schwartz) by heat regularization and positive monotonicity/approximation; finiteness of M_Q follows now from the chord. This is the already audited sharp heat input, not a new numerical inference. Therefore \(J²/T²\le b²+2bd r-(k-d²)r²\), r=u²/T. Completing square over all real r gives \(b² k/(k-d²)\); positivity of k−d² and strict rational upper comparison to 1.117981² were rerun in the certificate. Hence uniform strict bound on the pure-state supremum.

For normalized mixed states, Wigner J is convex and T is concave because its double integral of the geometric mean of Husimi values is concave (equivalently vector-valued Minkowski); countable spectral decomposition is handled by positivity/Tonelli and trace-continuous Wigner parity values. If mixed T is finite, all positively weighted pure terms have finite T and weighted sum ≤T; their uniform J bound makes the Wigner series absolutely L1. Thus the same strict uniform coefficient applies. Infinite T is vacuous.

PASS: no new assumptions on real coefficients, finite photon cutoff, finite stellar rank, phases, or a physical state attaining the scalar envelope. The original all-state sharp value remains between 1 and the certified 1.117981.