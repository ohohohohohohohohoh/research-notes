# Fractional replica profile: exact rank-one small-exponent law and universal interpolation obstruction

Dec 24, 2026. Private F19 backward-route result. No new bound on the original S, no endpoint proof, and no physical counterexample to F19. This excludes a family of proposed proofs by convex interpolation of the entire fractional-index profile, even using arbitrary state-independent changes of exponent. The failure uses actual one-mode pure states, not even-purification, nonphysical amplitude or arbitrary Fourier surrogate data.

## 1. Physical normalization

For a single-mode Fock state with Bargmann polynomial F, use z=(q+ip)/sqrt(2) up to the harmless conjugated chart. Let u(z)=exp(-|z|²)|F(z)|², dm=d²z/pi. Let w(r)=pi W_f(r), r=(q,p). Put
    p(a)=a int u(z)^a dm(z),
    q(2a)=(2a/pi) int |w(r)|^(2a) dr,
    R_F(a)=q(2a)/p(a)^2, a>0.
Do not normalize F unless needed: R is invariant under scalar multiplication. In particular R(1/2)=J(f)/H(f)^2 and R(1)=1 by pure-state Moyal. The exact Bargmann rank-one Wigner formula is
    w(r)=exp(-|r|²) S(z'),   z'=sqrt(2)(q+ip) (up to chart conjugation),
    S(z)=sum_(k=0)^N (-1)^k |F^(k)(z)|²/k!.
For coherent generating polynomials this follows by differentiating w corresponding to two Bargmann exponential sources; equivalently the normal symbol of |f><f| converted to displaced parity is the finite contraction sum displayed. Direct calibration F=z gives S=|z|²-1, w=e^(-|r|²)(2|r|²-1). This is a signed rank-one identity, and is essential for the tail calculation below.

In both moments introduce x=a|z|² (in q use z=z', so x=2a|r|²). With angular probability mean denoted by avg,
    p(a)=int_0^infty e^-x avg |F(sqrt(x/a)e^(iθ))|^(2a) dx,
    q(2a)=int_0^infty e^-x avg |S(sqrt(x/a)e^(iθ))|^(2a) dx.
The Gaussian measure yields exactly unit coefficients in these integrals.

## 2. New exact law as a tends to zero, all finite polynomial inputs

**Theorem.** If F has degree N>=1, then, for this fixed state,
    log R_F(a)=2 N² a² log(a) + O_F(a²)    as a -> 0+.
In particular R_F(a)<1 for all sufficiently small positive a (the size of that interval depends on F), and R_F(a)->1. The exponent-zero endpoint is not an ordinary finite integral at a=0.

Proof. Write F(z)=gamma z^N+lower, gamma nonzero. Choose R>1 enclosing all roots and sufficiently large that |F(z)/(gamma z^N)-1|<1/2 for |z|>=R, and S is positive there. Define L(z)=log|F(z)/(gamma z^N)| on this exterior. It is O_F(1/|z|), and its angular mean at each radius is exactly zero: the analytic logarithm in 1/z has a convergent exterior Laurent expansion with vanishing constant term. The genuine contraction formula gives
    S(z)/|F(z)|² = 1 - N²/|z|² + O_F(|z|^-3).
Indeed F'/F=N/z+O_F(|z|^-2), and each k>=2 derivative quotient is O_F(|z|^-k), so all latter squared terms sum to O_F(|z|^-4). Thus Ls(z)=log|S(z)/(|gamma|²|z|^(2N))| = 2L(z)-N²/|z|²+O_F(|z|^-3). For a in (0,1) the elementary exponential remainder bound, uniformly on the exterior, yields
    avg exp(2aL)=1+O_F(a²/|z|²),
    avg exp(2aLs)=1-2a N²/|z|²+O_F(a/|z|³+a²/|z|²).
Divide p by C(a)=|gamma|^(2a) a^(-aN), q by C(a)^2. Then their exterior integrals, x>=aR², have weights e^-x x^(aN), e^-x x^(2aN), respectively, times the last two averages.

The core x<aR² contributes only O_F(a²) to the difference between each normalized moment and its corresponding leading gamma integral. To verify this, change x=a y, with 0<=y<=R² so z=sqrt(y)e^(iθ). The two differences inside the common factor a^(aN) (respectively a^(2aN)) are
    (|F(z)|/|gamma|)^(2a) - y^(aN),
    (|S(z)|/|gamma|²)^(2a)-y^(2aN).
On the compact disk all the bases are bounded. For positive bounded b, |b^t-1|<=C t|log b| uniformly for 0<t<=2; this is the mean value theorem and b^t<=max(1,b²). Their logarithms have locally integrable absolute values, including at zeros. For F this follows by its finite factorization; for S use its leading homogeneous term |gamma|²(x_real²+y_real²)^N. At every fixed real y_real in the disk, S as polynomial of the real x_real has degree 2N and constant leading coefficient |gamma|². All its complex roots in x_real remain uniformly bounded over the compact y_real interval by the elementary coefficient root bound. The negative log integrals of |x_real-root| are uniformly bounded by those of |x_real-Re(root)|, and S itself is bounded, proving local integrability by Fubini. Null zero sets do not alter the estimates. Log(y) is integrable against dy at zero. The extra Jacobian a in dx=a dy gives the claimed O_F(a²).

In the exterior p the error term is bounded by O_F(a³ log(1/a)) after inserting |z|²=x/a. For q the two error terms give
    O_F(a^(5/2) int_(aR²)^infty e^-x x^(2aN-3/2) dx) = O_F(a²),
    O_F(a³ int_(aR²)^infty e^-x x^(2aN-1) dx) = O_F(a³ log(1/a)).
The explicitly retained q term is
    -2 N² a² int_(aR²)^infty e^-x x^(2aN-1) dx
    = -2 N² a² log(1/a) + O_F(a²).
For the last equality split at 1; the error in replacing e^-x by 1 below 1 is O(1), and |x^(2aN)-1|<=2aN |log x| there, giving O_F(a log²(1/a))=O_F(1). The tail above 1 is uniformly bounded. Therefore
    p/C(a)=Gamma(1+aN)+O_F(a²),
    q/C(a)^2=Gamma(1+2aN)+2N² a² log a+O_F(a²).
The logarithm of the gamma quotient differs from zero by O_F(a²) because its first-order Taylor terms cancel. This proves the theorem.

## 3. No common exponent change saves log-convex interpolation

For f_e=(|0>+e|n>)/sqrt(1+e²), real e and fixed integer n>=2, the exact coefficient at every fixed a>0 is
    log R_(f_e)(a)=e² c_n(a)+o_{a,n}(e²),
    c_n(a)=2 a^(1-n)[(1-a)^n-(1-a)].
This coefficient was already found in SIGNED_REPLICA_MOMENTS_AND_KERNEL_OBSTRUCTIONS.md. It can also be derived directly with the previous one-dimensional angular integrals. By homogeneity omit normalization. Write b=e (x/a)^(n/2)/sqrt(n!), so F factor squared is 1+2b cos(nθ)+b²; S=1+2b cos(nθ)+e²(-1)^n L_n(x/a). Taylor p=(1+...)^a, q=|1+...|^(2a). Angular first-order terms vanish, avg cos²=1/2; the radial integrals give E b²/e²=a^-n and E[(-1)^n L_n(x/a)]=(1/a-1)^n. Hence p=1+e² a^(2-n)+o(e²), q=1+e²[2a^(1-n)(1-a)^n+2a(2a-1)a^-n]+o, yielding the displayed coefficient. For fixed n,a the Taylor argument is rigorous on x<=e^(-1/(2n)) in absolute value of e (i.e. cutoff |e|^(-1/(2n))); all perturbative polynomials uniformly tend to zero there, and third-order remainders have integrable polynomial majorants times O(|e|³). For the complement all fixed polynomial symbols raised to fixed positive powers have a uniform Gaussian-integrable envelope, with a superpolynomially small tail. Thus sign changes of S in the tail cause no unjustified differentiation.

For n=3, c_3(a)=-4/a+6-2a. At a=1/4,1/2,3/4 the values are -21/2,-3,-5/6. Consequently the actual log profile at a=1/2 exceeds the average of those endpoints by (8/3)e²+o(e²) for sufficiently small nonzero e: an exact failure of ordinary log-convexity on three finite physical moments.

Much stronger: fix ANY state-independent continuous strictly monotone reparameterization b=b(a) of the exponent interval (0,1). Choose any three distinct a1<a2<a3 therein. In the transformed parameter there is a fixed lambda in (0,1) for which b(a2)=lambda b(a1)+(1-lambda)b(a3), irrespective of whether b increases or decreases. For large n at each fixed a in (0,1),
    c_n(a) ~ -2 (1-a) a^(1-n).
In particular |c_n(a2)|/|c_n(a1)| ->0 and |c_n(a3)|/|c_n(a1)| ->0. Thus c_n(a2) > lambda c_n(a1)+(1-lambda)c_n(a3) for all sufficiently large n. Fix one such finite n, then take e sufficiently small; the same strict inequality holds for the ACTUAL physical log profile. This disproves universal log-convexity after **any** state-independent monotone change of variable, not just smooth or affine ones. No high-degree uniform perturbation expansion is used; n is fixed before e->0.

Conversely logarithmic concavity cannot hold universally anywhere across the full transformed exponent interval with its endpoint limits included: the theorem in section 2 gives R->1 at a->0+, while Moyal gives R(1)=1, and R<1 for small a. Concavity forces the values between equal finite endpoint limits to be at least the chord, even if one transformed endpoint is infinite (take a finite interior endpoint tending to that end; concavity of a function with finite limit there forces the corresponding monotonic slope sign). More explicitly, if both transformed endpoints are finite, take ordinary chord limits; if just one is infinite, concavity and finite limit at that end imply monotonicity toward the opposite finite endpoint, incompatible with equal limits and a strictly lower interior value; if both are infinite, a concave real function on the whole line with finite limits at both ends is constant. One can also use the negative interior value bracketed by nearby endpoint samples to get a chord with both endpoint values strictly higher for every monotone parameterization. This last argument alone suffices, requiring no endpoint at finite b.

## 4. Limits and relevance

These are exact statements about the actual diagonal Wigner and Husimi profiles. They do not show R(a)<=1 in the intermediate region for arbitrary F, including the original a=.5. Nor do they disprove the conjectured all-fractional inequality; only the proposed convex-interpolation mechanism is refuted. A very small direct numerical double-Fock stress scan on this machine (n in {1,2,3,4,5,6,8,10,12,16,20,24,32,40,64,80,100,128}; exponents 0.002 to .99; coefficient magnitude 1e-7 to 1e3) gave no reliable ratio >1; highest display was roundoff at unity, with some extreme parameters overflowing, so it is neither exhaustive nor used in the proof. The rigorous result is independent of that scan. The missing all-state bridge must exploit more than the endpoints or a common convexity of the exponent profile, for example a nonlocal physical factor identity or an actual optimizer condition.