# All-tilt vacuum lower bound and directional tail dichotomy at an actual F19 optimizer

Private, December 2026. This sharpens QUADRATURE_GAUSSIAN_ABSCISSA_AT_ALL_MAXIMA.md by using a matched exponential tilt instead of Gaussian abscissae. Condition only; S=1 is NOT proved. Use physical r=(x,p), physical coherent label Y=(y,v), A_f=<r|f>, H=integral |A_f|/(4pi), J=||W_f||_1. Vacuum |psi_0|^2=pi^(-1/2)e^(-x^2), Q=r marginal N(0,1), vacuum AMPLITUDE normalized in phase space has coordinate marginal N(0,2). Normalize ||f||_2=1 by homogeneity. For a unit quadrature direction e write X_e=e.Rhat and L_e(h)=log <exp(h X_e)>_f for h>=0, infinity allowed. Actual optimizers have a finite exponential coherent-amplitude moment so all first moments are finite.

**Conclusions.**
1. Uniform in direction, for some C_f<infinity, L_e(h)>=h^2/4-C_f(1+h) for all h>=0. Existing centered optimizer compactness and uniform exponential moment also make the existence of C uniform on that normalized class (a value is not claimed). Finite Gaussian abscissa alone is weaker: the present theorem excludes arbitrary sparse moderate-deviation gaps deeper than a linear-in-tilt error.
2. For each fixed e set l=limsup_(h->infinity) [h^2/4-L_e(h)]/h. Either l=-infinity (growth faster than every line above the vacuum quadratic), or l is finite, D(h)/h actually **converges** to l, and, for every h>=0,
       L_e(h) <= h^2/4-l h + log[J(f)(pi S/2)^2].
   In this latter branch there is a simultaneous *measure* constraint, for every real v:
       (2/pi) nu_f{r.e>v-l} <= S Pr{N(0,2)>v},    nu_f= |A_f| dr/(4pi H(f)).
   These are necessary, not converse conditions. For the coherent state centered at x0 in e, l=-x0.
3. If both ± rays of each of two conjugate quadratures are in the finite branch, the Bargmann entire F is of exponential type, with bounds by the four directional slopes. If both opposite-slope sums are zero, f is coherent.

## 1. Exact tilt identities and a near-peak observation

Rotate to e=(1,0) (bounds below are uniform under such rotations). For each h with finite L(h), Cauchy-Schwarz in the wavefunction and the Gaussian coherent kernel gives
  |W_f(x,p)| <= pi^(-1) exp(L(h)-h x);
  exp(h y)|A_f(y,p)|^2 <= C exp(L(h)+h^2/4).
For the first, use e^(h(x+u)/2)psi(x+u) and e^(h(x-u)/2)psi(x-u) in the Wigner integral. The second follows by completing the square in integral exp[-(x-y)^2-hx] dx. Moreover Plancherel in p followed by Gaussian integration gives
  Z_h=integral exp(h y)|A_f(y,p)|^2 dy dp = C' exp(L(h)+h^2/4)
with C' universal, independent of tilt. Thus the peak of the tilted density never exceeds a fixed multiple of Z_h.

Take h->infinity along any sequence satisfying L(h)<=h^2/4+O(h), and put k=h-1/h (h>2). Normalize the tilted probability density exp(k y)|A|^2/Z_k. It has probability 1-o(1) in
        |y|<=C h^3,   |p|<=C h^4.
Indeed Z_h<=exp(O(h^2)), Z_k>=c exp(k^2/4-O(k)) by Jensen and the bounded first quadrature moment. Positive y tail is controlled by Z_h/Z_k times exp[-(h-k)C h^3]; negative y tail by Z_0/Z_k times exp[-k C h^3]. For p use Holder with interpolation k/h=1-1/h^2:
    integral exp(k y + kappa |p|/h^2) |A|^2
    <= Z_h^(1-1/h^2) (integral exp(kappa |p|)|A|^2)^(1/h^2);
the untilted positive exponential moment is uniform under rotation. These controls show that a fixed C suffices. Within ANY subset of this box of tilted probability at least 1/2 one can choose Y=(y,p) with e^(ky)|A(Y)|^2 >= Z_k/poly(h), since the area is polynomial. The upper counterpart is global. Write M=(L(k)+k^2/4-ky)/2. Then |A(Y)| is between e^M/poly(h) and C e^M, in particular M<=O(log h).

On every fixed disk in the offset r, the nonnegative two-sided log deficiency
    L(k)+k²/4+O(1) - k(y+r_x) - 2log|A(Y+r)|
has disk mean O_R(log h). In fact modulus |A(Y+r)| exp(k r_x/2+|r|^2/4) is the modulus of an entire analytic profile in the offset, with the physical-to-Bargmann conversion sqrt(2), times an irrelevant constant: first magnetic Weyl-recenter, then multiply by a holomorphic linear exponential. Its mean log dominates its central value. Combine this with the global bound on tilted height and choice of center. Consequently
     log |A(Y+r)|= M-k r_x/2 + o(k) locally in measure,
with a uniform O(1) bound on its positive error and O(log h) mean error on each disk. No zero avoidance or nodal simplicity is required.

## 2. All-direction vacuum lower bound

If conclusion 1 failed, choose h->infinity, optionally varying e by rotation, with D(h):=h^2/4-L(h) satisfying D(h)/h->infinity. Convexity of L, L(0)=0, gives
    D(k)/k >= D(h)/h -(h-k)/4,
so D(k)/k still diverges. Apply section 1. On fixed disks about Y/2,
   log |W_f(Y/2+r)| <= B-k r_x+O(1),    B=L(k)-ky/2=M-D(k)/2.
Choose t=exp[(B+M)/2]. Since M<=O(log h) and D(k)>>k, t->0. On every fixed disk, W_f(Y/2+r)/t->0 uniformly and |A_f(Y+r)|/t->infinity in measure. The finite-step phase-average test proved in QUADRATURE_GAUSSIAN_ABSCISSA_AT_ALL_MAXIMA.md contradicts maximality. If e varies with h, leave probes and disks in the original frame (or use compactness of rotated fixed envelopes in L1); all bounds are uniform. The same argument works over any compact centered normalized optimizer class with uniform exponential moment, using the uniform tightness of the cross-envelope (the vacuum probe is fixed). Finite h cannot make D(h) arbitrarily large by Jensen. This proves conclusion 1.

## 3. Finite-slope branch: all half-spaces, not merely exponential abscissa

Fix e and suppose l is finite. Necessarily all h moments in this direction are finite, since otherwise by convexity they remain infinite beyond the first failing one. Choose h_j->infinity realizing the limsup; section 2 and convexity give D(k)/k->l. In particular L(k)=k²/4+O(k). One may choose the tilted near-peak Y with y>0.6k. Under the joint squared-Husimi tilted density, its position marginal is the distribution of X+N(k/2,1/2), where X is independently drawn with probability proportional to e^(kx)|psi(x)|². Its mass at X<k/8 is at most exp(k²/8-L(k))=o(1). The independent Gaussian error at distance k/40 is negligible. Intersect this high-probability event with the section 1 box. Thus M<−c k² and all perturbation amplitudes below tend to zero.

Fix any real v, choose t=exp(M-kv/2), and perturb f+t e^(i theta)|Y>. Section 1 implies |A_f(Y+r)|/t tends to infinity on {r_x<v} and to zero on {r_x>v}, locally in measure. The H angular increment divided by t therefore tends to the vacuum amplitude half-tail P{N(0,2)>v}, via the K_C kernel and Gaussian domination. On the midpoint half-space r_x>(v-l)/2,
   log(|W_f(Y/2+r)|/t) <= -D(k)/2+k(v/2-r_x)+O(1) -> -infinity.
The angular J increment divided by t is bounded below by (4/pi) integral_(r_x>(v-l)/2) |W(f,0)(r)|d²r, since K_R>=0 elsewhere; the t² W_g error vanishes. Using |W(f,0)(r)|=|A_f(2r)|/pi gives the half-space inequality in conclusion 2. It simultaneously holds for *all* real v with the same l without an exchange of limits: the same sequence of test centers serves for every selected fixed v.

The same calculation works for ANY fixed g with finite H in place of vacuum, using t e^(i theta) D(Y)g. Its cross-envelope on the midpoint shift is |W(f,g)(r)|; the endpoint amplitude envelope is |A_g(r)|. Replacing the vacuum half-tail produces
   (2/pi) integral_(r_x>(v-l)/2) |W(f,g)(r)| dr
       <= S H(f) integral_(r_x>v) |A_g(r)| dr/(4pi).
In particular this statement retains the full sign-independent cross Wigner mass.

Integrating the vacuum half-tail bound against lambda exp(lambda q) dq for arbitrary lambda>0 yields
   E_nu exp(lambda r_x) <= (pi S/2) exp(-lambda l + lambda²).
The actual maximizer's universal tilt order is
   E_(|W|/J) exp(h x) <= exp(-h²/4)[E_nu exp(h r_x/2)]².
One may verify it with the exact test e^(h Xhat/2)f: its Wigner is e^(hx)W_f and its H is H(f)e^(-h²/8) E_nu exp(h r_x/2). The half-tail bound ensures this test has finite H even when large h values had not previously been justified. The signed Wigner position marginal equals |psi(x)|², so its exponential moment is at most J(f) times the left-hand expectation. Combine inequalities to obtain conclusion 2, including D(h)>=l h−O(1). Together with the definition of l as limsup this proves D(h)/h->l.

## 4. Four critical directions force exponential type; compatible shifts force coherence

Let a_e=-l_e when the directional slope is finite. The preceding bound on the amplitude Laplace transform upgrades to a pointwise physical strip bound
   |A_f(r)| <= C_f exp[-((r.e-a_e)_+)²/4]   (all physical r).
Indeed multiply the Bargmann F by exp(bz) chosen so its physical coherent amplitude acquires factor exp(t r.e). The new integrable entire profile has coherent peak no larger than a universal constant times its H (Fock submean). Optimize its upper bound C_f exp[t²+t a_e-t r.e] over t>=0. In particular along the e ray F has at most linear exponential growth.

Choose orthonormal physical x,p axes with finite critical slopes in both signs. In each fixed quadrant e.g. x,p>=0 write A=a_(+x), B=a_(+p) (real, may be negative). Use F_phys(x+ip)=F((x+ip)/sqrt(2)) up to harmless conjugation. Since |F_phys|=e^((x²+p²)/4)|A_f(x,p)|, the pointwise bounds give globally in this quadrant
  |F_phys| <= C exp[p²/4 + A x/2] and |F_phys|<=C exp[x²/4 + B p/2],
with a direction-dependent harmless constant absorbing the bounded range where x<A or p<B. Let G=F_phys exp[-(A-iB)(x+ip)/2]. It is bounded on the two boundary rays, of at most Gaussian growth in the quadrant, and
  log |G| <= C+min(p²/4-Bp/2, x²/4-Ax/2).
For epsilon>0, G_eps=G exp(i epsilon (x+ip)²) gains -2epsilon xp in its log. On wedges p<=c_epsilon x or x<=c_epsilon p it is bounded, since the negative xp dominates the smaller quadratic and its linear term outside a fixed epsilon-dependent disk. On the middle truncated wedge the opening is <pi/2, so the sector Phragmen-Lindelof principle for growth order at most 2 bounds G_eps by its finite boundary bound. Thus G_eps is bounded in the entire quadrant, although its current constant can depend on epsilon. Apply Phragmen-Lindelof *again* to the now bounded G_eps in the WHOLE quadrant: it is bounded by the original two ray bounds, independent of epsilon (the damping modulus is one on the rays). Send epsilon to zero. Reflection/rotation gives the identical result with proper sign of damping in each quadrant. Therefore F_phys is of exponential type, bounded in each quadrant by C times exp[(a_e |x| + a_d |p|)/2] for the corresponding signed coordinate directions.

If a_(+x)+a_(-x)=a_(+p)+a_(-p)=0 these four affine exponents are one globally linear harmonic function. Removing the corresponding holomorphic linear exponential leaves a bounded entire function, which is constant by Liouville. The remaining state is coherent. The case of finite critical slopes with a nondegenerate spectrum/indicator rectangle, or broad tails in one or more directions, is not excluded.

## 5. Exact directional indicator envelope and right-angle super-vacuum alternative

In the exponential-type branch even polynomial excess over the TRUE indicator is forbidden. In standard Bargmann coordinate z, let h_F(theta)=limsup_(R->infinity) R^(-1) log|F(R exp(i theta))|, using the fixed physical p-reflection if necessary. For every true finite-exponential-type optimizer,

    a_theta = sqrt(2) h_F(theta),
    |F(z)| <= C H(f) exp[|z| h_F(arg z)]  for all z,

with an absolute direction-independent prefactor up to S (one can take a universal Fock-peak constant times max(1,pi S/2)). This is stronger than the usual epsilon-thickening of an indicator diagram. The elementary proofs here do not require Borel representation by a measure on the diagram.

First, an entire exponential-type bound |F(z)|<=C exp(B|z|) gives E_nu exp(h r.e/2)<=exp(h²/4+O(h+1)) by Gaussian integration, for every e. The exact extremal tilt order then gives L_e(h)<=h²/4+O(h+1). Thus *all* such directions are in the finite-slope branch of sections 2-3. To recover their exact slopes, fix e, rotate coordinates to e, and bound on the positive real Bargmann ray by C_delta exp[(h_F(e)+delta)x]. On the two perpendicular rays use C_B exp(B|y|) for any finite B larger than the type. A quadrant-wise Phragmen-Lindelof argument on the two right quadrants (order <=1<2), subtracting the boundary linear exponent, gives on the entire right half-plane
    |F(x+iy)|<= C_delta exp[(h_F(e)+delta)x+B|y|].
If h_F(e) were minus infinity, any real replacement could be used for h_F(e)+delta in this step. In physical coordinates divide x,y in the displayed exponent by sqrt(2). Multiplying by exp[-(x²+y²)/4+h x/2], integrating, and bounding the left half-plane contribution by a constant gives
    log E_nu exp(h r.e/2) <= h²/4 + (h_F(e)+delta) h/sqrt(2) + O_delta(1)
for large h. The tilt order implies a_e=lim(L_e(h)-h²/4)/h <=sqrt(2)(h_F(e)+delta). This also forbids h_F(e)=-infinity. Conversely the exact pointwise strip bound of section 4 implies for every r>=0
    |F(r e/sqrt(2))|<= C H(f) exp(a_e r/2)
(the optimized bound even has an additional exp(-a_e²/4) when r>a_e; if 0<=r<=a_e, then exp(r²/4)<=exp(a_e r/2)). This estimate has common prefactor for all e by the peak inequality and the half-tail comparison. Taking directional limsups gives a_e >=sqrt(2)h_F(e). This proves the claim.

**Corollary.** Every nonconstant minimal-exponential-type Bargmann function is excluded as an optimizer, with no restriction on its zero arrangement or multiplicities: |F(z)|<=C_delta exp(delta|z|) for every delta>0 implies h_F<=0 in ALL rays, so the exact envelope says F is bounded entire, hence constant. In particular this eliminates the whole order-<1 infinite-stellar class and order-one zero type. The same applies after a physical displacement or multiplication by exp(bz) and translation of the minimal-type profile: Weyl displacement removes the linear exponent, and finite translation preserves zero type. This does not require the previous sparse-root or coherent-constellation results. More generally every exponent-type function with unbounded excess above its exact supporting indicator envelope is excluded. The converse is false as a stationarity criterion.

**All-rank directional dichotomy.** Either F is exponential type (hence EVERY direction is critical with the exact envelope above), or there is an OPEN ARC of quadrature angles of angular width pi/2 on which (L_e(h)-h²/4)/h tends to infinity for EVERY e. Indeed if each open width-pi/2 arc contains a finite-slope ray c, the open intervals (c-pi/2,c) cover the circle. A finite subcover gives finitely many critical rays with maximum gap <pi/2. On each resulting sector the linear growth bound on the two rays and the global order <=2 yield a linear exponential bound inside by subtracting an interpolating holomorphic linear function and using Phragmen-Lindelof. F would then be of exponential type. More generally replace pi/2 by pi/rho if F has order rho in [1,2] but is not of exponential type: the strict gap lets one choose an exponent rho+delta below the sector Phragmen-Lindelof threshold. The endpoints of the open broad-growth arc need not be included.

**Why this does not settle positive-type profiles.** For f a finite or measure-valued coherent superposition d alpha(lambda) supported in e.lambda<=a, one already has
    integral_(r.e>(v+a)/2)|W(f,g)(r)| dr
        <= ||alpha||_TV integral_(u.e>v) |A_g(u)| du/(4pi)
by coherent cross covariance and triangle inequality. Thus, if the direction's actual tail slope a_e equals the support abscissa a and ||alpha||_TV/H(f)<=pi S/2, the entire family of arbitrary-g half-plane tests automatically passes. Widely separated finite coherent constellations already show this loss. They are not counterexamples, and the signed Euler equations contain information missing from these finite-amplitude comparisons.
