# A maximizing state's quadrature cannot have a Gaussian tail sharper than vacuum

Private F19 research, 23 December 2026. All-rank necessary condition from finite-amplitude phase-averaged variations, not a solution of F19. Physical convention W_vac(x,p)=exp(-x^2-p^2)/pi, vacuum wavefunction pi^(-1/4)exp(-x^2/2). Translations / rotations do not change its rate threshold.

**Theorem.** For every attained pure optimizer of J/H^2, every quadrature wavefunction psi_theta, every sign, and every a>1,
    
    integral exp(a (±x)_+^2) |psi_theta(x)|^2 dx = infinity.

Here J=||W_f||_1, H=(1/2) integral |A_f(r)| d^2r/(2pi), A_f(r)=<r|f> in physical Weyl coordinates. The proof only uses finite H, stationarity in the strong sense of local maximality for the H topology (not just Euler stationarity), and some finite two-dimensional exponential Husimi amplitude moment. The last holds at every actual maximizer by the previous localization theorem. The conclusion imposes no condition at the critical coefficient a=1. It is a shape restriction, not a lower bound on the absolute tail probability for every large radius. Its contrapositive excludes all-rank squeezed-direction candidates, without any information on stellar zeros, smooth Wigner level sets, or inverse Husimi moments.

## 1. A finite-step, mask-free escape test

Let Y_j be any physical phase-space centers and t_j decrease to zero. Define g_j=|Y_j> and perturb f+t_j exp(i theta)g_j with uniform theta. Suppose on every fixed disk (centered coordinates) that

    |W_f(Y_j/2+r)|/t_j -> 0 locally in measure,
    |A_f(Y_j+r)|/t_j -> +infinity locally in measure.                   (1)

Then f cannot be a local H-topology maximizer. More generally the first condition can be replaced by averages of the positive hinge below; the rates in (1) suffice.

Indeed, by bilinearity and the reverse triangle inequality the contribution of t_j^2 W_g to the change in J is at most t_j^2 J(g_j)=t_j^2. At each r angular averaging over theta gives a nonnegative contribution

    E_theta [|w+2t Re(e^(i theta)b)|-|w|]/t
       = K_R(|w|/t,2|b|),   K_R(a,c)=E_theta |a+c cos(theta)|-a.

The cross-envelope on shifted coordinates r is |b|=|W(f,c_0)(r)|, independent of Y_j, because moving the ket by a Weyl displacement moves the cross-function by half as much and multiplies by a unit-modulus character. The kernel is bounded by c and tends to 2c/pi as a tends to zero. The fixed cross envelope is integrable and has L1 norm H(f); for c_0 vacuum the exact identity is |W(f,c_0)(r)|=|A_f(2r)|/pi, and the coordinate change gives equality with H. Truncate to disks and use convergence in measure and uniform integrability. The angular-averaged J-increment divided by t_j converges to 4 H(f)/pi.

On the H side define K_C(a,c)=E_theta|a+c exp(i theta)|-a, between 0 and c, tending to 0 as a tends to infinity for fixed c by Taylor expansion (indeed <=sqrt(a^2+c^2)-a). The normalized averaged H increment is the integral of K_C(|A_f(Y_j+r)|/t_j,exp(-|r|^2/4)) times d^2r/(4pi), hence tends to zero. The unaveraged change in H is bounded by t_j, so the extra term in the squared H increment divided by t_j is at most t_j. If J(f)=R(f) H(f)^2 is a local maximum of the ratio, the averaged change in J cannot exceed R(f) times that in H^2. Both limits contradict one another. No assumption of regularity/measure estimates across Wigner zeros is hidden here.

## 2. One-sided quadrature and Husimi tail rates

Rotate to the position quadrature; reflection gives the other half-line. Put
    a_* = sup{a>=0: integral exp(a x_+^2)|psi(x)|^2 dx < infinity}.
For a<a_* positive, the exact pure Wigner integral and Cauchy-Schwarz give
    |W_f(x,p)| <= C_a exp(-a x_+^2)    (all p),
since [ (x+u)_+^2 + (x-u)_+^2 ]/2 >= x_+^2. The Gaussian-window integral defining A_f likewise gives for all y>=0,
    |A_f(y,p)| <= C'_a exp[-a y^2/(2(1+a))].
In fact the squared bound follows from weighted Cauchy-Schwarz and splitting the integral of exp[-(t-y)^2-a t_+^2] at t=0; the t<0 Gaussian tail decays at least as exp(-y^2).

By Plancherel the Husimi momentum marginal is
    m(y) := integral |A_f(y,p)|^2 dp = c integral exp[-(y-x)^2] |psi(x)|^2 dx.
Its positive-half-line Gaussian abscissa is b_*=a_*/(1+a_*) (interpreted as 1 if a_*=infinity). For 0<b<1, the weight kernel after integrating over y>=0 is, for x>=0, bounded above and below by positive constants times exp[b x^2/(1-b)]: complete the Gaussian square centered at x/(1-b). For x<0 the same y>=0 integral is uniformly bounded, by (y-x)^2>=y^2. This shows equivalence of convergence. For b>1 the y integration diverges for every x, which also proves the endpoint-abscissa claim when a_*=infinity.

The known finite exponential Husimi moment gives a uniform estimate |A(y,p)|<=C exp(-c|p|) for some c>0. For completeness: translate the underlying Bargmann function to the Weyl center; submean |F| on the unit disk bounds the centered amplitude by a constant times its local coherent-amplitude integral. Exponential integrability bounds that local integral exponentially. Thus the p mass beyond |p|>M y^2 is <=C' exp(-2 c M y^2). From the exact abscissa just proved one can choose y_j->infinity with m(y_j)>=exp[-(b_*+o(1))y_j^2]: otherwise integration against a slightly *larger* exponential less than the failing upper one would converge. Fix M with 2cM>b_*+1. There consequently exist p_j in [-M y_j^2,M y_j^2] and Y_j=(y_j,p_j) satisfying
    log|A_f(Y_j)|/y_j^2 -> -b_*/2.                                       (2)
The upper bound follows from the uniform Gaussian-window estimate letting a approach a_*.

The same quotient at Y_j+r tends to -b_*/2 in measure on every fixed r-disk. Indeed the Weyl-recentered Bargmann function is holomorphic with modulus |A_f(Y_j+r)| times exp(|r|^2/4) in physical coordinates. The subharmonic mean inequality for its logarithm bounds the disk average from below by its central value. The previously obtained p-uniform upper bound gives, uniformly on each disk,
    limsup [log|A_f(Y_j+r)|+O_R(1)]/y_j^2 <= -b_*/2.
The disk-mean and pointwise upper bound together force L1 convergence of the scaled log to the common constant. Holomorphic zeros do not invalidate log integrability or submean. This step is the reason a large point value suffices without any control on the number or positions of zeros.

## 3. Application and limitation

If a_*>1, choose b_*/2<d<a_*/4 and some a<a_* with d<a/4. Set t_j=exp(-d y_j^2). At the midpoint Y_j/2+r the Wigner bound is <=C_a exp[-a(y_j/2+O_R(1))^2], hence o(t_j) uniformly. At the full endpoint the local log limit (2) gives |A_f(Y_j+r)|/t_j -> infinity in measure. This is precisely (1), a contradiction. The perturbations are actual small coherent additions, not a purely formal Hessian test where inverse root-Husimi amplitudes could diverge.

The vacuum saturates the threshold a_*=1. This does not alone force vacuum: for example a superposition of two genuinely squeezed Gaussian pure states with squeezing axes rotated by pi/2 has a broad component in every quadrature. The maximum of their quadrature Gaussian variances is at least vacuum variance times cosh(2s)>1. At equal-variance directions the two complex chirps differ; one can simply choose unequal magnitudes of the two input coefficients, for which the reverse triangle inequality prevents cancellation there. This superposition has exponential moments and infinitely many stellar zeros (a sum of two nonproportional quadratic exponentials). It passes the new abscissa restriction but is not thereby a candidate solution. The theorem excludes sharply localized infinite-stellar classes, not the entire infinite-stellar alternative.


## 4. Stronger scale-free midpoint order and finite-thickness nodal test

In fact at any H-local maximizer, for arbitrary centers and t_j decreasing to zero, the SECOND limit in (1) forces |W_f(Y_j/2+r)|/t_j to tend to INFINITY locally in measure; it cannot stay bounded on even a positive fraction of one disk along a subsequence. To see this quantitatively put b(r)=|W(f,c_0)(r)|=|A_f(2r)|/pi, u(r)=exp(-|r|^2/4), k0=2sqrt(3)/pi-2/3>0, and R=J(f)/H(f)^2. For all sufficiently small t, uniformly in Y, the phase-averaged inequality proved above implies

    k0 integral_{|W_f(Y/2+r)|<=t b(r)} b(r) d^2r
    <= 2R H(f) integral [t u(r)^2/(|A_f(Y+r)|+t u(r))] d^2r/(4pi) + t(1+R).

Indeed K_R(a,2b) decreases in a from 4b/pi until it reaches 0 at a=2b, and K_R(b,2b)=k0 b. Also K_C(a,c)<=sqrt(a^2+c^2)-a<=c^2/(a+c). This finite-thickness inequality requires no second derivatives or freedom from multiple roots; the denominator is regularized at precisely the test amplitude.

If a positive-area subset in a fixed compact set persisted with |W_f(Y_j/2+r)|<=M t_j, then a positive fraction would lie in {b>=c} for some c>0: b is positive almost everywhere since the zero set of a nonzero entire Bargmann function is discrete. Use a fixed K>M/c and replace t_j by Kt_j above. The weighted RHS goes to zero under the endpoint-in-measure assumption by the integrable envelope u, a contradiction. This proves the asserted local-in-measure order. In particular, every occupied remote sequence with logarithmic amplitude -alpha times a diverging scale L_j locally in measure forces the midpoint Wigner not to fall below exp[-(alpha+epsilon)L_j] on any asymptotically positive fraction of a disk, for every epsilon>0. This does not control the measure of a zero curve itself or imply absence of unbounded sign changes. It is a finite-amplitude replacement for differentiating the absolute value across small tail nodes.
