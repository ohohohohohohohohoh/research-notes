# Direct sharp F19 for arbitrary dense positive coherent arrays: a covariance-sensitive moment certificate

Private analytic partial theorem. No projective/trace-radius cap, sparse-center estimate, Gaussian-quadratic coefficient hypothesis or numerical search is used. This proves the original sharp single-mode inequality for arbitrarily many positive-weight coherent packets in an explicit dense 1D cluster, and for a 2D anisotropic positive class. It gives a positive-measure covariance obstruction to extending this particular proof to every 2D cluster. It is not an all-state proof or an actual F19 counterexample.

## 1. Normalized conventions and exact real Wigner polynomial identity

Coherent variable z=x+iy=(q+ip)/sqrt(2). Ordinary coherent |A> has Bargmann symbol exp(-|A|²/2+A z), with Wigner vacuum density w0(z)=(2/pi)exp(-2|z|²) in d²z. (If using anti-holomorphic coherent labels instead, conjugate z in the Wigner expressions; the absolute integrals and estimates below are unchanged.) Define H(F)=int |F(z)|gamma(z)d²z, gamma(z)=exp(-|z|²/2)/(2pi); M=sum squared Fock coefficients; J=||W||_1 and N=J-M=2 int(-W)_+ d²z. In particular vacuum H=M=J=1.

Let mu be a nonnegative probability measure on coherent centers A in C, and form the (unnormalized) PURE VECTOR f=int |A> dmu(A), not the density operator mixture. The common ordinary coherent gauge is fixed relative to the chosen origin. This covers any finite or countably infinite coherent sum with common coefficient phase and nonnegative magnitudes by homogeneity after dividing by their l1 sum. We assume bounded support for the uniform results below, so the integrals converge in H and ordinary Hilbert norm; the more general moment inequalities need the stated integrability only. The constant Bargmann coefficient c=E exp(-|A|²/2)>0 ensures f is nonzero. Assume mean E A=0 and set epsilon=E|A|². For collinear coherent centers, one can translate along their line to the mean and rotate to the real axis preserving common coherent phase (up to a global scalar after choosing the line gauge); alternatively state the class as all common Weyl images of the centered positive arrays. For noncollinear centers arbitrary translation can induce individual Weyl phases, so the common-phase condition is imposed in this chosen centered gauge. It is not claimed to persist under arbitrary relabeling.

Using independent A,B with law mu, the exact polarized coherent symbol is
 W(A,B)(z)=w0(z) exp[2 conjugate(z) A+2 z conjugate(B)-A conjugate(B)-(|A|²+|B|²)/2].
In particular its real exponential is exp L_z(A,B), where
 L_z=2 Re(conjugate(z)(A+B)) - |A+B|²/2,
and its phase is phi_z=2 Im(conjugate(z)(A-B)) - Im(A conjugate(B)).
Interchanging A and B conjugates the symbol. Thus EXACTLY
  W_f(z)/w0(z) = P(z)-D(z),
  P=E exp L_z >0,
  D=E[exp L_z (1-cos phi_z)] >=0.
This is the physical real-pure interference identity, not a sum of separate cross absolute values or a classical mixture. Since E(A+B)=0 and E|A+B|²=2epsilon, Jensen gives P>=exp(-epsilon) globally. If support |A|<=R then exp L_z<=exp(4R |z|). For real centers the formula specializes to real L=2x(A+B)-(A+B)²/2 and phi= +/-2y(A-B), with no area phase. The sign does not matter after cosine.

We use the exact cubic hinge inequality for t>=0,
 (t-1)_+ <= (4/27)t³.
Indeed the maximum of (t-1)/t³ for t>=1 occurs at t=3/2 and equals 4/27. Therefore
  N <= (8/27) int w0(z) D(z)^3/P(z)^2 d²z.                         (1)
This uses actual sign-domain suppression via the positive envelope P. It is why tiny satellites cost cubically rather than linearly in the center variance, without any coherent trace-cap fallback.

## 2. Direct lower bound on the true Husimi excess

Write F(z)=c+h(z), c=E exp(-|A|²/2)>0, h(0)=0, and h=sum_{n>=1} a_n z^n/sqrt(n!), so a_n=E[A^n exp(-|A|²/2)]/sqrt(n!). For any complex h, the exact modulus residual satisfies
 |c+h|-c-Re h >= (Im h)^2/[2(c+|h|)]
                >= (Im h)^2/(2c)-|h|³/(2c²).
If the usual rationalized denominator is zero then Im h=0 and the inequality holds trivially; otherwise multiply by the actual denominator. Angular analyticity implies E_gamma h=E_gamma h²=0; all needed integrals converge by the bounded support Gaussian-exponential envelope. Thus H>=c, and squaring H=c+(H-c) gives
 H²-M >= E_gamma (Im h)^2 - ||h||² - E_gamma |h|³/c
        = sum_{n>=1} (2^(n-1)-1)|a_n|² - E_gamma |h|³/c
        >= |a_2|² - E_gamma |h|³/c.                             (2)
The second equality uses E_gamma|h|²=sum 2^n |a_n|², ordinary Fock norm sum |a_n|², and harmonic cancellation of the first-order coefficient. Formula (2) is a rigorous lower bound, not a truncation of the true H norm.

For support |A|<=R with E A=0, c>=exp(-R²/2) and
 |h(z)| <= epsilon/2 (|z|² exp(R|z|)+R|z|).
To see this subtract Az inside exp(Az)-1, apply |exp w-1-w|<=|w|² exp(|w|)/2 by Taylor integral remainder, and use E[A exp(-|A|²/2)]=E[A(exp(-|A|²/2)-1)], whose absolute value is <=R epsilon/2 since 1-exp(-s)<=s. This gives a uniform bound independent of the number and spacing of the coherent centers.

For all R<=.1, Minkowski in L³(gamma) gives the conservative explicit estimate
 E_gamma|h|³/c <18 epsilon³ for epsilon>0.
Indeed with r=|z| under gamma, E r^6=48 and
 E r^6 exp(.3 r) <= exp(.45) E r^6 exp(.05 r²)
                  =48 exp(.45)/(.9)^4 <125
using .3r<=.05r²+.45. Thus ||r² exp(Rr)||_{L³}<5, and ||Rr||_{L³}<=.1(48)^(1/6)<.2. So ||h||_3 <(5+.2)epsilon/2=2.6epsilon. Also c>=exp(-.005)>.99, whence 2.6³/.99<18. These elementary strict constants require no stability theorem.

## 3. Direct dense collinear theorem, arbitrary positive weights

For real A with mean zero and |A|<=.1, epsilon<=.01 and
 a_2>=exp(-R²/2)epsilon/sqrt(2).
So (2) gives
 H²-M >= .5 exp(-R²)epsilon² -18epsilon³
        >=(.495-.18)epsilon²=.315epsilon².
Here exp(-.01)>=.99.

In the exact real Wigner representation, define T(x)=E[e^{2x(A+B)-(A+B)²/2}(A-B)²]. Since 1-cos(2y(A-B))<=2y²(A-B)², D<=2y²T(x), and P depends only on x. Consequently the cubic hinge bound (1) gives the general explicit positive-moment certificate
 N <= (5/9) E_{X~N(0,1/4)} T(X)^3/P(X)^2,                        (3)
since under w0 the two independent coordinates have variance 1/4 and E Y^6=15/64. In particular T(x)<=2epsilon exp(4R|x|), P(x)>=exp(-epsilon), and E exp(12R|X|)<=2exp((12R)^2/8) by adding the two normal moment generating functions. Thus
 N <= (40/9)epsilon³ exp(2epsilon) E exp(12R|X|)
    <= (80/9)exp(.2) epsilon³ <12 epsilon³ <=.12 epsilon².
Combine with the actual H deficit lower to prove
       J < H² for epsilon>0, with strict gap at least .195 epsilon².
For epsilon=0 the measure is the centered vacuum only, and equality holds. By homogeneity this also proves the same sharp ratio for original coefficients with arbitrary total sum/phase. This theorem covers ANY nonnegative weights and ANY number of coherent centers within radius .1 of their mean on a single coherent-coordinate line, including arbitrarily closely spaced lattice arrays and arbitrarily tiny satellite coefficients. For an arbitrary bounded interval of diameter<=.1, centering at the weighted mean meets the condition automatically. No rank, cancellation-free coefficient normalization beyond positivity, trace cap, energy cutoff or separated-disk hypothesis is used. The modulus argument is intrinsically global in the Gaussian plane.

More broadly (2) and (3) together give a sharp sufficient numerical/algebraic MOMENT certificate for any centered positive collinear measure with finite required integrals, without a support bound: if the RHS of (3) is <= the RHS of (2), then J<=H². These are nonnegative Gaussian-weighted moment integrals plus one Bargmann absolute third-moment bound, not integrals over unknown Wigner sign contours. No claim that this sufficient comparison is always valid is made.

## 4. Direct anisotropic 2D dense extension

Let mu be a positive probability measure in the centered coherent gauge, E A=0, |A|<=R=.04, and assume
  |E A²| >= epsilon/2, epsilon=E|A|².
In real covariance terms this means the larger eigenvalue of the 2-by-2 covariance is at least three times the smaller; it includes genuine noncollinear arrays. The second holomorphic moment obeys
 |E A² exp(-|A|²/2)| >= (1/2-R²/2)epsilon
by the triangle and 1-exp(-s)<=s, so (2) and the same uniform third-moment bound give, with epsilon<=.0016,
 H²-M >= [(1/2-R²/2)^2/2 - 18epsilon]epsilon² > .095 epsilon²
for epsilon>0.

For N retain the actual area phase in Section 1. Under the probability law of independent A,B,
 |phi_z| <= 2|z||A-B| + |A||B|,
 ||phi_z||_{L²(mu x mu)} <=2|z|sqrt(2epsilon)+epsilon
by Minkowski, zero mean and independence. Thus
 D(z) <= .5 exp(4R|z|) E phi_z²
      <= (epsilon/2) exp(4R|z|)(2sqrt(2)|z|+sqrt(epsilon))².
Together with P>=exp(-epsilon) and cubic hinge (1),
 N <= epsilon³ exp(2epsilon)/27 *
       E_{w0}[(2sqrt(2)r+sqrt(epsilon))^6 exp(12Rr)].
Here radial r=|z| under w0 has E r^6=3/4 (each real component variance1/4). The inequality .48r<=.2r²+.288 and exact Gaussian rescaling give
 E_{w0} r^6 exp(.48r) <= (.75/.9^4)exp(.288)<2,
 E_{w0} exp(.48r) <= exp(.288)/.9<2.
Minkowski in L6 of the finite positive measure exp(.48r)w0 d²z yields sixth norm of (2sqrt(2)r+sqrt(epsilon)) <(2sqrt(2)+.04)*2^(1/6)<13/4. Therefore N<[(13/4)^6/27]exp(.0032)epsilon³<45epsilon³<=.072epsilon². Comparison gives strict F19 for every epsilon>0 and coherent equality at epsilon=0. This is an independent dense two-dimensional positive array region not restricted to Gaussian weights; no assumption that its internal sites or phases of W crosses separate.

## 5. Why arbitrary 2D covariance cannot replace the holomorphic anisotropy

There is a real obstruction to a uniform positive lower bound on H²-M in terms of only epsilon, even for positive coefficients on an arbitrarily tiny disk. Fix a>0 and let mu_n be equally weighted coherent centers A=a exp(2pi i j/n), j=0,...,n-1. For n>=3 mean and second holomorphic moment vanish, while epsilon=a² is fixed. The Bargmann symbol is
 F_n(z)=exp(-a²/2) sum_{m>=0} (az)^(mn)/(mn)!.
It converges pointwise to the scaled vacuum exp(-a²/2) as n->infinity, and dominated convergence in H using exp(a|z|) gives H convergence. Hilbert convergence follows as H>=||.||. Thus H²-M->0 despite the same strictly positive center variance. Every finite n gives a noncoherent pure state (first nonzero higher Fock coefficient at degree n). This is an exact counterexample to a covariance-only H-deficit lower bound, NOT a counterexample to F19. Indeed its limit is coherent. The positive coefficients and full covariance do not detect cancellations among the holomorphic moments. In the 2D isotropic case any continuation of this direct comparison would have to couple Wigner negativity to the higher analytic moments rather than center variance alone.

## Status

Sections 3 and 4 are positive sharp theorems for arbitrarily dense nonnegative-weight coherent arrays with explicit support/covariance conditions; they do not use the previous sparse-array, compact-cluster or tiny coherent trace bounds. The arbitrary complex coefficient dense-lattice problem, and the arbitrary-size/isotropic positive-measure problem, remain open. No external priority claim, publication, or numerical optimization.
