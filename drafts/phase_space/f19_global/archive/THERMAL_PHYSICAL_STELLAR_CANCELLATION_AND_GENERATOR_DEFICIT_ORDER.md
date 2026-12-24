# Arbitrarily high order physical stellar cancellation in the thermal ratio and its full weighted generator

Private F19 mathematical research, 24 Dec 2026 (07:05 cycle). This is an exact asymptotic obstruction to star-by-star addition or independent positive root-budget estimates on the **actual physical pure-state** thermal auxiliary. It preserves the nonlinear splitter factor constraint and all occupations, and is valid with the spatial denominator. It does not give a state with E>2M, a positive endpoint generator, or a violation of original F19.

## 1. The exact all-finite-degree near-vacuum expansion classified by the first nonlinear logarithmic coefficient

Let P be any fixed nonconstant holomorphic polynomial, P(0)=1. Write its analytic logarithm near 0 as

    log P(u) = b_1 u + b_k u^k + O(u^(k+1)),     k>=2, b_k!=0,

where k is the first nonzero nonlinear order. Such a k is finite, since a nonconstant polynomial is not an exponential of a linear polynomial. If D=deg P, k<=D+1: when b_1=0 the first nonconstant coefficient has degree <=D; otherwise matching exp(b_1 u) through degree D+1 is impossible.

Set F_e(z)=P(e z), e>0 tending down to zero. M_e is its ordinary Bargmann Hilbert mass. For true identical-copy balanced splitter slices use

    eta_s(w)=exp(-|s|^2/2) F_e((s+w)/sqrt(2)) F_e((s-w)/sqrt(2))
            =sum_{n even<=2D} a_n(s) w^n/sqrt(n!),
    v=|a_0|, B_s(t)=sum |a_n|^2 t^n, m_t=sqrt(B_s(t)),
    E_t=integral B_s(t/2)/m_t dmu(s), dmu(s)=d^2s/pi.

A new exact classified expansion is, for any fixed t>0 (here use 0<t<=1),

    E_t(F_e)/M_e = 2 - e^(2k) |b_k|^2 k! A_k(t) + o(e^(2k)),
    A_k(t)=sum_{2<=n<=k, n even} (1/2-2^(-n)) 2^(3-n) binom(k,n)t^n.      (1)

All coefficients in A_k are strictly positive. The corresponding derivative expansion retains the full weighted generator, not a bandwise sign assertion:

    E'_t(F_e)/M_e = - e^(2k) |b_k|^2 k! A'_k(t) + o(e^(2k)).               (2)

Both expansions and remainders are uniform for t in every fixed compact subinterval of (0,1]. In particular (1) is strictly below 2 and (2) strictly negative for sufficiently small e at each fixed positive scale. There is no all-e or all-input generator theorem claimed.

### Physical occupation proof with spatial tails

For fixed s,w use ordinary analytic expansion of the genuine nonlinear holomorphic product (the two arguments are constrained, not independently chosen):

    P(e(s+w)/sqrt(2)) P(e(s-w)/sqrt(2))
      = exp(sqrt(2)b_1 e s)
        [1 + b_k e^k 2^(-k/2)((s+w)^k+(s-w)^k) + O(e^(k+1))].

For every even n>=2, the coefficient in w^n has no powers of e below k. Its e^k coefficient is zero when n>k, and otherwise

    e^-k exp(|s|^2/2) a_n(s) -> b_k 2^(1-k/2) binom(k,n) sqrt(n!) s^(k-n).
                                                                       (3)

Here e in e^-k denotes the small parameter, not the exponential function. This expansion is an exact polynomial coefficient statement: the left before division by the parameter is polynomial in e and s, hence after division by e^k it is bounded by a fixed polynomial in |s| for 0<e<=1. Also a_0=e^{-|s|^2/2}P(e s/sqrt(2))^2.

For every physical slice define x_t=v/m_t. The exact identity is

    B_s(t/2)/m_t - v
      = sum_{n even>=2} (2^(-n)-x_t/(1+x_t)) t^n |a_n|^2/m_t.            (4)

Indeed m_t^2-v^2=sum_{n>=2} t^n|a_n|^2 and m_t-v=(m_t^2-v^2)/(m_t+v). This retains all even occupations and the nonlinear spatial weight. Also integral v=2M_e by the center change s=sqrt(2)z.

Fix t in a compact positive interval [t0,1] and choose R_e=sqrt(C log(1/e)) with C>4k+8. On |s|<=R_e, P(e s/sqrt(2))^2 converges uniformly to 1; all other coefficients divided by their common Gaussian are O(e^k poly(|s|)), so m_t/exp(-|s|^2/2) and x_t converge uniformly to 1. The ratio m_t is bounded below by v, hence each summand of (4) divided by e^(2k) is dominated there by a fixed polynomial times exp(-|s|^2/2), integrable independently of e,t. On the outside disk all |a_n| (hence m_t, v, B_s(t/2)/m_t) are bounded by a fixed-degree polynomial times exp(-|s|^2/2) uniformly in e,t, and its tail is O(e^(C/2)poly(log(1/e)))=o(e^(2k)). Thus ordinary dominated convergence inside and this Gaussian tail give the exact leading coefficient of (4). Inserting (3),

    integral exp(-|s|^2/2)|s|^(2(k-n)) dmu(s)=2^(k-n+1)(k-n)!,
    2^(2-k) binom(k,n)^2 n! * 2^(k-n+1)(k-n)!
      = 2^(3-n) k! binom(k,n).

Then (4) yields (1) since M_e=1+O(e^2), with all other Fock coefficients of F_e degree at least one in e.

For (2), differentiate the finite exact sum (4). Uniformly in [t0,1], m'_t=(sum n t^(n-1)|a_n|^2)/(2m_t) and x'_t=-x_t m'_t/m_t. On the inner disk, m'_t/m_t is O(e^(2k) poly(|s|)) because m_t>=v and v/e^{-|s|^2/2}>=1/2. The same ratio tends pointwise to zero. Derivatives of the coefficient x_t/(1+x_t) and the 1/m_t factor in (4) thus disappear in the leading normalized limit; only derivatives n t^(n-1) survive. Polynomial-Gaussian majorants hold for these differentiated inner terms as before (or use m'_t/m_t<=D/t0). On the outside disk |partial_t(B_s(t/2)/m_t)|<=C_D,t0 m_t, by finite bounded occupation, so the identical Gaussian tail applies. This proves differentiation and the stated uniformity, including the left endpoint derivative at t=1. No discarded high modes, denominator clipping, root-separation hypothesis in the scaled variable, or fractional-root density relaxation.

## 2. Explicit addition of one genuine physical stellar factor INCREASES the thermal ratio

Take

    F_1=1+e z,                F_2=(1+e z)(1+i e z).

Their norms are exactly M1=1+e^2 and M2=1+2e^2+2e^4. F1 has b2=-1/2 and F2 has 2B-A^2=0 with A=(1+i)e, B=i e^2, so its first nonlinear logarithmic coefficient is b3=(1-i)/3. Applying (1)-(2),

    E_1(F_1)/M1 = 2-e^4/4+o(e^4),       E'_1(F_1)/M1 = -e^4/2+o(e^4),
    E_1(F_2)/M2 = 2-2e^6+o(e^6),        E'_1(F_2)/M2 = -4e^6+o(e^6).

Here E'_1 is the scale derivative at t=1. Thus for all sufficiently small positive e, E_1(F_2)/M2 is strictly greater than E_1(F_1)/M1, and its derivative is strictly less negative. Both ratios remain below 2, so these are not counterexamples to the thermal endpoint or to its conjectural nonpositive weighted generator.

For a direct independent check on occupation coupling, put z=s/sqrt(2). A quadratic F=1+A z+B z^2 gives exactly

    a_2 = exp(-|z|^2)(2B-A^2-2AB z-2B^2 z^2)/sqrt(2),
    a_4 = exp(-|z|^2) sqrt(24) B^2/4,

and no higher relative occupation. F1 has a2=-exp(-|z|^2)e^2/sqrt(2), a4=0. F2 has a2=-sqrt(2)exp(-|z|^2)(AB z+B^2 z^2) and a4=exp(-|z|^2)sqrt(24)B^2/4. Hence n=2 contributes at sixth order and n=4 only at eighth order in F2. Formula (4) at t=1 has limiting weights 1/4 for deficit in n=2 and 7/16 in n=4, with normalization M2 as above. The cancellation is in the *physical jet* FF''-F'^2, not merely a cancellation of nonphysical arbitrary two-copy coefficients.

## 3. Arbitrarily high-order cancellation from one added star; independent positive-star budget impossible

For each integer k>=3, put omega=exp(2 pi i/k) and define the two degree k-1, k polynomials

    P_minus(u)=product_{j=1}^{k-1}(1+omega^j u),
    P_full(u)=(1+u)P_minus(u)=1-(-u)^k.

The last equality follows by the k-root factorization of x^k-1. The logarithm of P_minus is -log(1+u)+O(u^k), so its b_2=+1/2 and first nonlinear order is two. The full product has first nonlinear order k with b_k=(-1)^(k+1). Consequently

    2 - E_1(P_minus(e z))/M_minus = e^4/4+o(e^4),
    2 - E_1(P_full(e z))/M_full = k! A_k(1)e^(2k)+o(e^(2k)).

The analogous negative derivative deficit changes from e^4/2 to k! A'_k(1)e^(2k). Thus adding a single factor can shrink the genuine deficit by **an arbitrarily high power of the small parameter**, even though the number of zeros increases. Every factor separately is affine and each has the same physical normalized deficit e^4/4+o(e^4) by phase rotation. The ratio of the combined normalized deficit to the sum of those individual normalized deficits tends to zero for any fixed k>=3. Hence no strictly positive uniform coefficient c_k can lower-bound the full deficit by c_k times the sum of individual affine-star deficits even at fixed degree k. The same statement holds replacing deficit with -E'_1/M. A monotone induction asserting adding one linear factor can only decrease E/M, or a lower bound assigning separate positive root budgets with these normalizations, is false **inside the true physical rank-one states**.

More generally log P for P(u)=product(1+lambda_j u) has b_n=(-1)^(n+1)sum lambda_j^n/n. Thus the first uncancelled nonlinear root power sum, and not the independent number or absolute magnitudes of the stars, sets the exact leading deficit order. This underlines why the global integrated generator proof must retain the actual complex relative jets and cancellations.

## 4. Limited exploratory endpoint-generator scan

A separate noncertifying check used the exact finite-Fock balanced-splitter coefficients and analytic derivative of G=2E'_1=int(2 L_D/m-e_s L/m^3), with gradient in all complex coefficients except c1=0 and regularized contrast G/(M-|c0|^2+.0001M). Across degrees 6,12,20,32 (5 initializations each), coarse 36 radial Laguerre x 60 angular nodes, 80 L-BFGS iterations max, all final 80x128 evaluations of physical G/M were negative. This is not exhaustive, was not interval-certified and is not used in any theorem. It did not identify a strict positive generator to pursue. The analytical result above, not the exploratory scan, is the contribution of this note.

No new all-state S bound, thermal endpoint proof, actual counterexample to F19, or public submission.