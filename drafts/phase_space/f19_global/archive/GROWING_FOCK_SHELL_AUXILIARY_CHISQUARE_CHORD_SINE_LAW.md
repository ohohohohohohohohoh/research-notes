# Physical conditional chi-square on growing high photon shells: the chord-sine law

Private F19 working theorem, 2026-12-24. Uses only the exact coherent parity/Fourier identity in the companion AUXILIARY_SHIFTED_PARITY_GRAM_AND_ANALYTIC_TILT_MOMENTS.md, elementary Gaussian-Gamma integrals and probability estimates. New result concerns the soft auxiliary I, not just the original Wigner L1 ratio. A separate older fixed-band direct calculation gives a sharper estimate for the latter at *fixed* bandwidth. No general physical counterexample or global endpoint is proved.

**Theorem.** Let f_n=sum_{k=0}^L c_k |n+k>, sum |c_k|^2=1, d=L+1, L <= n^(1/64). The coefficients can be complex and change arbitrarily with n. Set B(theta)=sum c_k e^(ik theta), h=|B|, zeta=mean h, and dnu(theta)=h(theta)dtheta/(2pi zeta). In the notation of the companion proof,
    I(f_n)/T(f_n) = (1/4) int int |sin(theta-phi)| dnu(theta)dnu(phi) + o(1),     (1)
uniformly over the indicated states. Accordingly the sharp limiting supremum in these shells is 1/(2pi); the single number state achieves that limit. The same statement for (I-M/3)/(T-M) follows because T -> infinity uniformly here. No sufficiently high such shell can have value c>1/4, for arbitrary coherent superpositions in it. By J^2<=4TI, limsup J/T<=sqrt(2/pi) in this growing-band regime. This last bound is not asserted optimal. The state may also be displaced arbitrarily without changing either quotient. There is NO statement for unrestricted high energy, wider growing bands, or finite low n.

**1. Scales and the two circle laws.** dmu(z)=d^2z/pi; p=exp(-|z|^2/2)|F(z)|, q=p^2 is normalized in dmu. Write T0 for T(|n>)=2^n Gamma(1+n/2)^2/n! ~ sqrt(pi n/2), H0=sqrt(T0). Delta-scale variable for phase space v=m/sqrt(n); x=|v|^2. For endpoint z, base number-state amplitude p0=exp(-|z|^2/2)|z|^n/sqrt(n!). Then p=p0 h_n(z) with
    h_n(z)= |sum c_k exp(ik arg z) (|z|/sqrt(n))^k sqrt(n^k n!/(n+k)!)|.
The endpoint law proportional to p0 has |z|^2/2 distributed as Gamma(n/2+1,1); that proportional to p0^2 has |z|^2 distributed as Gamma(n+1,1); angle is uniform. On ||z|^2/n-1|<=C n^(-1/4), h_n(z)=h(arg z)+O(d^(3/2)n^(-1/4)), uniformly in c. This follows by expanding the log of the radial multiplier, bounded by C(k n^(-1/4)+k^2/n), and sum |c_k|<=sqrt(d). Both Gamma tails outside the band (for any fixed positive strip constant) are O(exp(-c sqrt(n))), by exponential Markov using their moment generating function. Multiplication by the displayed positive radial polynomials of degree O(d) preserves negligibility, using Cauchy and Gamma recurrence E[(|z|^2/n)^(O(d))]=O(1) under either law. Since d^(-1/2)<=zeta<=1 by ||B||_2=1 and ||B||_infty<=sqrt(d),
    T/T0=zeta^2[1+O(d^2 n^(-1/4))],   T0/T<=C d.                         (2)
For q endpoints scaled by sqrt(n), the integral of a bounded Lipschitz test differs from the circle law h(theta)^2 dtheta/(2pi) by at most
    C n^(-1/4) [Lip(test)+ d^2 ||test||_infty].
The radial replacement changes location by O(n^(-1/4)); after dropping the negligible tail its q-mass is at most 1. Replacing h_n^2 by h^2 costs O(d^2 n^(-1/4)) in L1. The same test estimate holds for two independent endpoints followed by taking their midpoint.

**2. The Wigner-square law without Laguerre asymptotics.** Formula (1) of the companion note and Plancherel for the symplectic Fourier kernel exp(4i a.Jb), measure dmu, give for every m
    int e^(-4|a|^2) w(m+a)^2 dmu(a) = (1/4) int q(m+b)q(m-b)dmu(b).       (3)
Indeed the Fourier kernel with coefficient 2 is unitary in two real dimensions with measure dmu, and doubling its frequency divides the squared integral by 4. Thus rho=4w^2 dmu is a PROBABILITY, and its convolution with probability density 4exp(-4|a|^2) in dmu equals the midpoint law of two iid q endpoints (Jacobian 4). At scale sqrt(n) removing that added independent Gaussian costs O(n^(-1/2)) times the Lipschitz norm. Write rho_n for this scaled rho and Lambda for the midpoint law of two iid circle samples with angular weight h^2. In particular
    |rho_n(test)-Lambda(test)| <= C n^(-1/4)(Lip(test)+d^2 ||test||_infty). (4)
For every integer j>=1, radial moment monotonicity under addition of a centered circular Gaussian, midpoint convexity, angular Fock orthogonality and Gamma recurrence give
    int |v|^(4j) d rho_n <= max_{0<=k<=L} (n+k+2j)!/[(n+k)! n^(2j)]
                         <= (1+(L+2j)/n)^(2j).                             (5)
No sign condition on w and no deconvolution with an unstable inverse are needed.

**3. Uniform conditional K on the bulk annulus.** Put delta=tau=n^(-1/24), and work for delta/2 <= x <= 1-delta/2. Let gamma=arg v, cos(alpha)=sqrt(x), and g(v)=h(gamma+alpha)h(gamma-alpha), D(x)=2sqrt[x(1-x)]. We claim
    |T0 K(sqrt(n)v)-g(v)/D(x)| <= C d^2 n^(-1/4) delta^(-3/2) =: E_n.       (6)
For m=sqrt(t) exp(i gamma), t=nx, express b=sqrt(s-t) exp(i(gamma+phi)). In the definition of K the change to s is exact, with angular mean and s distributed as Gamma(n+1,1), restricted s>=t. The residual factor is
    (1-kappa cos(phi)^2)^(n/2) h_n(m+b)h_n(m-b),   kappa=4t(s-t)/s^2.
Indeed the Gaussian is exp(-s), and |(m+b)(m-b)|^n=s^n(1-kappa cos(phi)^2)^(n/2). The integral over |s/n-1|>n^(-1/4) is negligible even after multiplication by T0: product <=d max(1,(2s/n)^L), and Gamma Cauchy/tail bound as in 1 (2^L is harmless). For retained s, kappa>=c delta; outside |cos(phi)|<=n^(-1/4) the integrand is exponentially suppressed by exp(-c delta sqrt(n)), uniformly dominating d times exp(O(L)). In the remaining saddle neighborhoods, |m+-b|^2/n=1+O(n^(-1/4)); their angular pair differs, up to interchange, from gamma+-alpha by O(n^(-1/4)delta^(-1/2)). This follows by comparing the complex vectors m/sqrt(n) +- b/sqrt(n) to e^(i gamma)(sqrt(x) +- i sqrt(1-x)); the latter have unit length. Hence the product of h_n factors differs from g by O(d^2 n^(-1/4)delta^(-1/2)), using Lip(h)<=d^(3/2).
The angle average A_n(kappa) of the remaining power satisfies T0 A_n(1)=1 EXACTLY by Gamma duplication. Also
    A_n(kappa)/A_n(1)=kappa^(-1/2)[1+O(1/(n kappa))]
uniformly for c delta<=kappa<=1. To see this, use the arcsine density of |cos(phi)|. Substitute y=sqrt(kappa)|cos(phi)|; the remaining integral is proportional to int_0^sqrt(kappa) (1-y^2)^(n/2) (1-y^2/kappa)^(-1/2)dy. Above sqrt(kappa)/2 the tail relative to A_n(1) is O(sqrt(n) exp(-c n kappa)); below it the factor is 1+O(y^2/kappa), with relative y^2 mean O(1/n) by the beta integral. The same expansion applies at kappa=1. Finally |kappa-4x(1-x)|<=C n^(-1/4) and g<=d, so replacing kappa^(-1/2) by 1/D costs O(d n^(-1/4)delta^(-3/2)). These estimates give (6), including near angular zeros, as an ADDITIVE estimate.

**4. Tails and small denominators.** On any subset of scaled area a (measure dmu(v)), |w|<=K and ordinary Cauchy give
    int_set (w^2/K)dmu(m) /T <= sqrt(n)/(2T) sqrt[a rho_n(set)] <= C d sqrt[a rho_n(set)].   (7)
Thus the central disk and outer turning annulus, x<=2delta or |x-1|<=2delta, contribute O(d sqrt(delta)). Beyond x>=1+delta, apply Cauchy to |w| with weight |v|^(4j) and (5). Relative to T the result is at most
    C d (1+(L+2j)/n)^j (1+delta)^((1-2j)/2)/sqrt(2j-1);
j=floor(n^(1/8)) makes this negligible.

On the bulk use a cutoff chi(x) in [0,1] supported on delta<=x<=1-delta and equal to 1 from 2delta to 1-2delta, with Lipschitz O(1/delta) in v. Enlarge its support slightly inside the bulk of (6) for majorizing tests below. There g is Lipschitz <=C d^2 delta^(-1/2) (angle gradients of gamma and alpha bounded by C delta^(-1/2)); D has Lipschitz O(delta^(-1/2)). For rho_n-mass on supp chi where g<=tau, apply (4) to a Lipschitz majorant equal to 1 there, supported where g<=2tau, with the enlarged spatial cutoff. Its Lipschitz norm is <=C(delta^(-1)+d^2 delta^(-1/2)/tau). For the circle endpoint midpoint, the two endpoint angles are *uniquely* gamma+-alpha up to interchange off the center and boundary, and its probability is g^2 times the uniform-circle-pair midpoint law. Therefore
    rho_bad <= 4tau^2 + C n^(-1/4)d^2 delta^(-1)tau^(-1).                (8)
The contribution to the actual ratio from this bad set is O(d sqrt(rho_bad)) by (7); the bad contribution to the clipped test d chi D/max(g,tau) against rho_n is O(d rho_bad/tau).

On the remaining good set, T0 K >= tau/2 for large n. Taking reciprocals of (6) changes the integral in the normalized ratio by O(d E_n/tau^2), since
    I/T=(T0/(4T)) int [1/(T0 K(sqrt(n)v))] d rho_n(v).
Now apply (4) to chi D/max(g,tau), supported in the bulk, sup norm <=1/tau and Lipschitz <=C d^2 delta^(-1)tau^(-2). The resulting normalized error is O(d^3 n^(-1/4)delta^(-1)tau^(-2)). Replace max(g,tau) by g on the limiting law, interpreting zero contribution at g=0: after multiplying by g^2 its low-g loss is O(d tau). Removing chi on this law costs O(sqrt(delta)), since D<=C sqrt(delta) on the removed edges and the unweighted-pair integral of g equals zeta^2. All stated errors tend to zero uniformly for d<=1+n^(1/64): e.g. d sqrt(delta)=O(n^(-1/192)), and d E_n/tau^2=O(d^3 n^(-1/4)delta^(-7/2)). Finally T0/T=(1+o(1))/zeta^2 from (2), and the normalized limiting expression is bounded, so the relative replacement is permitted.

**5. Constant and self-check.** For an unordered unit-circle pair at angles theta,phi, x=cos^2[(theta-phi)/2], D=|sin(theta-phi)|; g=h(theta)h(phi). Sections 2-4 give (1). Using the absolutely summable cosine series
    |sin t|=2/pi - (4/pi) sum_{k>=1} cos(2kt)/(4k^2-1),
each cosine has pair integral |int exp(2ik theta) dnu|^2>=0. The claimed limsup 1/(2pi) follows, with equality in the limit for any number state (uniform nu). The bound is strictly below 1/4, whereas earlier concentration/vanishing arguments alone only give 1/4. A squeezed/translated very-high occupation state with no narrow support does not qualify unless a single displacement puts it in the stated shell. No numerical simulations, uncited finite validations, or all-state conclusion enter this proof.
