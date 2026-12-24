# Soft auxiliary Euler nonstationarity of even translated powers

24 December 2026. Private analytical working result. This is a necessary-stationarity exclusion for the ACTUAL auxiliary quotient C=(I-M/3)/(T-M), not for the original sign quotient, not a direct value bound on every polynomial, and not an unrestricted extremizer exclusion. It treats every unsqueezed finite Bargmann polynomial of the form P(z)=(z-a)^N with N positive even and a nonzero (after an arbitrary nonzero scalar and rotation). The notation "translated power" here means polynomial translation, NOT a physical Weyl displacement of a number state. The centered number state a=0 is NOT treated. Multiple distinct roots or a Gaussian exponential factor are NOT covered. If c=C*>1/4 is attained noncoherently, that actual maximizing state cannot belong to this family or its unitary displacement orbit.

## 1. Exact stationary equation and reduction to two different exponential scales

Use dmu(z)=d^2z/pi, A=e^{-|z|^2/2}F(z), p=|A|, H=int p/2, T=H^2, M=||f||^2. Define w as in the physical midpoint chart, K(m)=int p(m+b)p(m-b)dmu(b), s=w/K, I=int w^2/K. For a stationary point of Phi_c=cT+(1/3-c)M-I, its complex Euler identity (linear in h) is
\[
 M_s(h,f)+(c-1/3)\langle h,f\rangle
 =\frac{cH}{2}\int \frac{\bar F}{|F|}A_h\,d\mu
   +\frac14\iint p(v)s((u+v)/2)^2
                        \frac{\overline{F(u)}}{|F(u)|}A_h(u)\,d\mu(u)d\mu(v).
 \tag{1}
\]
Here M_s(h,f)=2 int s w_{h,f} dmu; all pairings are finite-H, not a presumed global bounded Weyl operator. The identity follows by ordinary variation of |A_f| and of w^2/K, as independently audited in the soft Euler source. K>0 for nonzero entire F. If f attains the quotient then the identity applies with c=C(f) by the differentiability and homogeneity established there. We prove (1) cannot hold for any finite c at the stated polynomial f.

Rotate to a>0 real, put N=2d with d a positive integer. Scalar factors can be removed by homogeneity. Write P=(z-a)^N and choose the entire physical perturbation
\[
 h_\sigma(z)=(z-a)^d e^{\sigma z},\qquad \sigma>0 .
\]
Each such h has finite H and Hilbert norm. Importantly, its coherent phase product removes the apparent pole exactly:
\[
 \frac{\bar P(u)}{|P(u)|}A_{h_\sigma}(u)
 =e^{-|u|^2/2}(\bar u-a)^d e^{\sigma u}.
 \tag{2}
\]
This equality holds off the root, whose measure is zero.

The amplitude is p(z)=e^{-|z|^2/2}|z-a|^{2d}. Absolute value of the paired coherent product at midpoint m is exactly
\[
 e^{-|m|^2-|b|^2}|(m-a)^2-b^2|^{2d}.
\]
Angular Gaussian orthogonality therefore gives
\[
 K(m)=e^{-|m|^2}R(|m-a|^2),\qquad
 R(x)=\sum_{j=0}^{d}{d\choose j}^{2}(2j)!\,x^{2(d-j)} .
 \tag{3}
\]
R has degree N, a positive constant term, and no real root in [0,infinity).

The exact polarized Wigner series with the second factor polynomial is
\[
 w_{h,f}(m)=e^{-2|m|^2}\sum_{k=0}^{N}
                \frac{(-1)^k}{k!}h^{(k)}(2m)
                         \overline{P^{(k)}(2m)} .
 \tag{4}
\]
For finite polynomials this is the usual displacement parity formula, and (4) for exponential times polynomial h follows directly by inserting the generating probe e^{sigma z} into the Gaussian coherent-pair formula (differentiate in sigma for the polynomial multiplier). In particular no infinite derivative series is needed. Define the real polynomial
\[
 S(z,\bar z)=\sum_{l=0}^{N}\frac{(-1)^l}{l!}(N)_l^2
                            (z-a)^{N-l}(\bar z-a)^{N-l},
\]
where (N)_l is the falling factorial. Then w=e^{-2|m|^2}S(2m,2\bar m), and s=e^{-|m|^2}S(2m,2\bar m)/R(|m-a|^2).

Using (4), write the first term of (1) as the following explicit scalar L(sigma):
\[
 L(\sigma)=2\int e^{-3|m|^2}
 \frac{S(2m,2\bar m)}{R(|m-a|^2)}
 \sum_{k=0}^{N}\frac{(-1)^k}{k!}
           h_\sigma^{(k)}(2m)(N)_k(2\bar m-a)^{N-k}\,d\mu(m).
 \tag{5}
\]
We will prove
\[
          \limsup_{\sigma\to+\infty}\frac{\log|L(\sigma)|}{\sigma}=2a.
 \tag{6}
\]
On the other hand all other terms in (1) have an upper exponential type at most a along positive real sigma. Since a>0, equality (1) is impossible.

For the mass term, ordinary coherent Hilbert coefficient orthogonality gives a polynomial in sigma, because P has finite degree. Likewise (2) makes the first RHS term a polynomial Gaussian moment in sigma: integrating e^{sigma u} against the radial Gaussian and polynomial in bar u gives a polynomial in sigma. For the second RHS term, use coordinates u=m+b,v=m-b and Jacobian 4. The product of the two endpoint Gaussians is e^{-|m|^2-|b|^2}; the remaining numerator before its b integral is
\[
 (m-b-a)^d(\bar m-\bar b-a)^d(\bar m+\bar b-a)^d
          e^{\sigma m+\sigma b}.
\]
The b Gaussian moments are finite polynomials in sigma,m,bar m times e^{sigma m}. After multiplication by s(m)^2 the m integral takes the form
\[
 E(\sigma)=\int e^{-3|m|^2}
 \frac{Q_0(\sigma,m,\bar m)}{R(|m-a|^2)^2} e^{\sigma m}d\mu(m)
 \tag{7}
\]
for a fixed finite polynomial Q_0. Its precise coefficients are irrelevant for the upper type, but the coefficients do not depend on sigma except polynomially.

## 2. A convergent complex Laplace representation

For each root lambda of R, lambda is nonzero and not in [0,infinity). Write -lambda=|lambda|exp(i delta) with -pi<delta<pi, and theta=-delta/2. On the ray Gamma_lambda={u=e^{i theta}r:r>=0} both Re u>=0 and Re(lambda u)=-|lambda| r cos(delta/2)<0 for r>0. For every integer j>=1 and x>=0 the absolutely convergent identity
\[
 (x-\lambda)^{-j}=\frac{1}{(j-1)!}
     \int_{\Gamma_\lambda}u^{j-1}\exp(\lambda u-xu)\,du
 \tag{8}
\]
follows from the ordinary gamma integral on that ray (or integration by parts, including the case j=1). Thus each reciprocal R(x) and R(x)^2 can be decomposed into finitely many partial fractions, followed by (8). The coefficients A_{\lambda,j} in 1/R are fixed complex numbers; for each root with multiplicity m_lambda its coefficient A_{\lambda,m_lambda} is nonzero. No positivity is required of those coefficients. The same representation works for R^-2 with possibly higher orders. Absolute Fubini for each term before Gaussian m integration follows from exp[-k_lambda r] with k_lambda=|lambda|cos(delta/2)>0, |exp(-x u)|<=1 for x>=0, and a polynomial times e^{-3|m|^2+2 sigma Re m}. For every fixed sigma these dominate all finite numerator factors.

For a complex Laplace parameter u on this ray, set
\[
 t=3+u,\qquad \mu=a u/(3+u)=a(1-3/t),\qquad
 \Re t>0,\quad |\mu|\le a,\quad \Re\mu\le a.
\]
The latter bounds follow because |u/(3+u)|<=1 and Re[1/(3+u)]>0 when Re u>=0. The exact Gaussian generating integral, for arbitrary complex X,Y, is
\[
 \int \exp[-3|m|^2-u|m-a|^2+Xm+Y\bar m]\,d\mu(m)
   =\frac{1}{t}\exp[-3a^2+9a^2/t+\mu(X+Y)+XY/t].
 \tag{9}
\]
The integration measure on the left is d^2m/pi; the italic mu on the right is the scalar defined above. This follows by the complex Gaussian identity with Re t>0; no moving a real integration contour to a complex center is assumed. Differentiating (9) in X,Y gives every polynomial moment exactly, because Gaussian integrability permits differentiation. In particular for (7) use X=sigma,Y=0. Its integrand after m integration is a polynomial in sigma,mu,1/t times t^-1 exp[-3a^2+9a^2/t+sigma mu]. Since |1/t|<=1/3, |mu|<=a, and exp(Re sigma mu)<=e^{a sigma}, (8) implies
\[
                    |E(\sigma)|\le C(1+\sigma)^B e^{a\sigma}
 \tag{10}
\]
with constants C,B independent of sigma>=1. This rigorously establishes the claimed RHS upper type.

## 3. Exact Laurent representation for the left side

In (5), expand
\[
 h_\sigma^{(k)}(z)=e^{\sigma z}\sum_{j=0}^{\min(k,d)}
 {k\choose j}(d)_j(z-a)^{d-j}\sigma^{k-j}.
\]
Every summand of (5)'s numerator has, apart from a fixed coefficient, the form
\[
 e^{2\sigma m}\sigma^{k-j}(2m-a)^{N-l+d-j}
                         (2\bar m-a)^{2N-l-k},
\quad 0\le k,l\le N,\quad 0\le j\le\min(k,d).
 \tag{11}
\]
Applying (9) with X=2sigma,Y=0, the tilted complex Gaussian has formal means for the two factors 2m-a and 2bar m-a of
\[
 A(t)=2\mu-a=a(1-6/t),\quad
 B(t,\sigma)=2\mu-a+4\sigma/t.
\]
Its covariance pairs the two factors and is 4/t. More explicitly, the moment of powers p,q is the scalar factor from (9) times
\[
 \sum_{r=0}^{\min(p,q)} {p\choose r}{q\choose r}r!
       (4/t)^r A(t)^{p-r}B(t,\sigma)^{q-r}.
 \tag{12}
\]
This can be verified by adding test exponents to X,Y in (9). Hence after dividing out the common scalar t^-1 e^{2a\sigma-3a^2-D/t}, where D=6a sigma-9a^2, the full polynomial numerator in (5) becomes a finite Laurent polynomial P(t,sigma) obtained from (11)-(12). The overall factor 2 in (5) is not included in P.

For clarity as to its leading term, evaluate these finite Laurent monomials formally with t of size sqrt(sigma) and sigma large, uniformly on compact nonzero ranges of t/sqrt(sigma). A(t)=a+O(sigma^-1/2), B(t,sigma)=4sigma/t+O(1). For l,k,j,r in (11)-(12), the dominant sigma power is at most
\[
     k-j+\tfrac12(2N-l-k-r)-\tfrac12 r
        =N+k/2-j-l/2-r .
\]
The unique maximal choice is k=N, j=l=r=0. In that case the stationary numerator coefficients are all one: (-1)^N(N)_N/N!=1, and the leading S coefficient is one. Since a>0, this term is nonzero and is exactly, to leading order,
\[
          P(t,\sigma)=4^N a^{N+d}\sigma^{2N}t^{-N}
               +\text{terms whose scaled powers decrease by at least 1/2}.
 \tag{13}
\]
This means a finite Laurent expansion, not an estimated integrand on the whole unbounded contour; each lower monomial separately has that smaller power on the saddle scale. The leading monomial comes from the constant term in A(t) and the 4sigma/t term in each B; any other choice in these finite expansions reduces the power by >=1/2. Therefore no unaccounted cancellation of that monomial is possible.

For each partial fraction (lambda,h) of 1/R, (5),(8),(9) yield exactly
\[
 \frac{2A_{\lambda,h}}{(h-1)!}
 e^{2a\sigma-3a^2-3\lambda}
 \int_{3+\Gamma_\lambda}
      e^{\lambda t-D/t}\,(t-3)^{h-1}t^{-1}P(t,\sigma)\,dt .
 \tag{14}
\]
The numerator after the exponential is a finite Laurent polynomial. For sufficiently large sigma, D>0.

## 4. Contour deformation and explicit asymptotic (no Abel inversion needed)

For every integer j (positive or negative), define the elementary ray integral
\[
 \mathcal B_j(\lambda,D)=
       \int_{0}^{\infty e^{i\theta}} t^j e^{\lambda t-D/t}dt,
 \qquad \theta=-\arg(-\lambda)/2 .
\]
The integrand is analytic away from zero. The ray with this theta has Re(lambda t)<0 at infinity and Re(D/t)>0 near zero. Contour deformation gives the integral on 3+Gamma_lambda as the ray integral minus the finite positive-real segment integral from 0 to 3. To justify it, connect the parallel rays at finite radius and use exp(-k_lambda r) decay to dismiss the outer connector; shrink the small circular arc between angles 0 and theta and use exp[-D cos(theta')/|t|] there, with cos(theta') uniformly positive. All finite Laurent monomials satisfy both bounds. For the 0..3 integral and D large, any fixed power t^j has an integral bounded by a polynomial in D times e^{-D/3}: substitute y=D/t, so the tail gamma integral starts at D/3 and is bounded by C(1+D)^B e^{-D/3}. The bounded factor e^{lambda t} does not change this. After multiplication by e^{2a sigma-3a^2-3lambda} in (14), these segment terms are only polynomial in sigma because D/3=2a sigma-3a^2. The deformation identity is also valid for a real negative lambda (theta=0), where it is just splitting the positive-real integral.

Put T_0=e^{i\theta}\sqrt{D/|\lambda|} and L_0=\sqrt{D}\sqrt{-\lambda}; the principal square root has positive real part. Direct substitution t=T_0 y gives
\[
 \mathcal B_j=T_0^{j+1}\int_0^\infty y^j e^{-L_0(y+1/y)}dy
       =T_0^{j+1}e^{-2L_0}\sqrt{\pi/L_0}\,(1+o(1)).
 \tag{15}
\]
Here lambda,j are fixed and D->infinity. The last estimate follows by a single standard Gaussian saddle on the positive y axis; an elementary justification is as follows. Write x=|L_0|, alpha=arg L_0 fixed in (-pi/2,pi/2). The identity y+1/y-2=(y-1)^2/y shows Gaussian decay on y in [1/2,2]. Set v=sqrt(x)(y-1). The rescaled integrand after e^-2L_0 tends to exp(-e^{i alpha}v^2), uniformly on every fixed bounded interval. It is dominated by C exp[-cos(alpha)v^2/2] on that y interval. Its limit integral is sqrt(pi) exp(-i alpha/2) by the ordinary complex Gaussian integral. For y>=2, (y-1)^2/y>=y/4; for y<=1/2 the same expression is >=1/(4y). Multiplying a fixed y^j by either exponential yields a tail exponentially small in x, as follows by integration over y>=2 or substitution 1/y>=2. This proves (15), including complex phase and the nonzero leading coefficient, by elementary dominated convergence. No numerical interval verification or external saddle table is needed.

Apply (15) term by term to the finite Laurent polynomial in (14). The unique largest scaled power from (13) and (t-3)^{h-1} is
\[
       4^N a^{N+d}\sigma^{2N}t^{\,h-2-N}.
\]
All other monomials have a smaller sigma power after the substitution t=T_0 y, at least by sigma^-1/2. The relative error after integration remains o(1) since there are finitely many terms, each with its own fixed j asymptotic (15) and the same exponential factor. The nonzero leading coefficient of (15) therefore does not cancel. Because \(T_0=O(\sqrt{\sigma})\), \(L_0=O(\sqrt{\sigma})\) with exact nonzero constants and D~6a sigma, the contribution of this pole in L(sigma) is
\[
  e^{2a\sigma-2\sqrt D\sqrt{-\lambda}}\,
       \sigma^{3N/2+h/2-3/4}\,\big(C_{\lambda,h}+o(1)\big)
       + O((1+\sigma)^B),
 \tag{16}
\]
where \(C_{\lambda,h}\ne0\) whenever \(A_{\lambda,h}\ne0\). The final polynomial term is the finite-segment contribution, and constants may vary between finitely many poles; it is negligible compared with any of the displayed exponentials. For repeated roots, the largest h has a nonzero coefficient and dominates the smaller h terms for the same lambda.

## 5. Cancellation cannot lower the positive-real exponential type

Since R has no root on [0,infinity), all \(\rho_\lambda=\sqrt{-\lambda}\) have strictly positive real part (including negative-real roots if any). Let r_* be the minimum of Re rho_lambda over roots, and h_* the largest multiplicity among the roots with Re rho_lambda=r_*. Among those roots with that multiplicity, the real numbers Im rho_lambda are distinct. The leading coefficients associated with them in (16) are nonzero because the highest partial-fraction coefficient at each root is nonzero. All remaining terms have either faster exp(-const sqrt(sigma)) decay or smaller polynomial power. Thus (16) gives
\[
 \begin{split}
 L(\sigma)= e^{2a\sigma-2r_*\sqrt D}
  \sigma^{3N/2+h_*/2-3/4}
   \left[
     \sum_{\substack{\Re\rho_\lambda=r_*\\ m_\lambda=h_*}}
       C_\lambda e^{-2i\sqrt D\,\Im\rho_\lambda}+o(1)
   \right].
 \end{split} \tag{17}
\]
The bracket's leading finite trigonometric polynomial is not identically zero. Indeed its average squared modulus on any intervals of length tending to infinity tends to the sum of squared coefficient magnitudes: each cross mean tends to zero since its frequency difference is nonzero. Hence the leading polynomial has a positive limsup absolute value as its real argument sqrt D goes to infinity. The continuous map sigma↦sqrt D takes all sufficiently large positive values. Along a subsequence the bracket is therefore bounded away from zero. The upper bound for all sigma in (17) and the subsequence lower bound prove (6). In particular it is impossible that |L(sigma)| is bounded by polynomial(sigma)e^{a sigma} when a>0.

Combining (6) with (10) and the polynomial growth of the other Euler terms contradicts (1) for any finite c. Thus no unsqueezed polynomial with one nonzero root of even multiplicity, including the literal quadratic double-root case, is an actual stationary state of the soft auxiliary quotient. A physical displacement orbit is excluded by the invariance of that quotient. This does not imply the inequality C<=1/4 across the whole family pointwise, because an ambient variation need not stay in the family. Centered powers (number states), odd powers, multiple distinct roots, and genuinely infinite-stellar states remain untreated by this argument. No new unconditional F19 upper constant is claimed.

Self-checks: N=2 gives R(x)=x^2+2 and S(z)=|z-a|^4-4|z-a|^2+2, root lambda=±i sqrt2, both rays absolutely convergent (theta=∓pi/4). Leading numerator (13) is 16a^3 sigma^4 t^-2, times overall factor 2 explicitly retained in (14), and exponent polynomial power (16) is 3+1/2-3/4=11/4. The two leading conjugate poles have distinct frequency and cannot cancel identically by (17). At a=0 the leading holomorphic factor vanishes, the two exponential types coincide, and the proof correctly makes no nonstationarity claim. All Gaussian denominators use dmu=d^2m/pi and t=3+u; the physical Wigner cross contributes q(2m) whereas the coherent Hessian/Euler denominator response contributes q(m) after the pair integration. Those different evaluation scales, not a numerical smallness of the soft symbol, produce the contradiction.
