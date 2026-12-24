# Nonzero-squeeze polynomial squares are never positive-c soft auxiliary Euler stationary

24 December 2026. Private F19 research. This addresses the **actual soft auxiliary** functional, not the signed J/H² functional. Combined with SOFT_AUXILIARY_ALL_DEGREE_EVEN_ROOTS_RAMIFIED_EXPONENTIAL_EULER_EXCLUSION.md, it excludes every finite-stellar Bargmann state whose roots all have even multiplicities except physically displaced unsqueezed number states. It does not prove the all-state F19 constant 1.

**Theorem.** Let F(z)=exp(az²+bz+c0)P(z)² with P an arbitrary complex polynomial (possibly a nonzero constant), and 0<|a|<1/2. Then for every c>0, F cannot be stationary for Phi_c=cT+(1/3−c)M−I. No degree limit, no restrictions on P's roots, and no bound on the magnitude of positive c are used. In particular it cannot attain C_*>1/4.

## 1. Coordinates and exact rational Gaussian structure

Use dμ=d²z/π, p=e^{−|z|²/2}|F|, H=∫p/2, T=H², M=||f||², w physical Wigner in midpoint coordinates, K(m)=∫p(m+b)p(m−b)dμ(b), s=w/K, I=∫w²/K. These are the actual same quantities as in the audited soft-Euler notes. Stationarity requires, in every finite-H whole physical complex-linear test direction h,
 M_s(h,f)+(c−1/3)<h,f> = (cH/2)∫ (bar F/|F|)A_h dμ
       +(1/4)∬p(v)s((u+v)/2)²(bar F/|F|)(u)A_h(u)dμ(u)dμ(v),
where M_s(h,f)=2∫s w_hf dμ.

Rotate and physically displace so that a=t/2 with 0<t<1 real, b=0: the real-linear map removing the linear exponent has absolute determinant 1−t²>0. This preserves the polynomial-square condition and all quotients. Remove common nonzero scalars. Write F(z)=e^{t z²/2}P(z)² and put kappa=√(1−t²), gamma=(1−t)/(1+t). The ordinary squeeze representation in SQUEEZED_FINITE_STELLAR_NONSTATIONARITY.md (same real t convention) is F(z)=kappa^(1/2)e^{t z²/2}G(kappa z), G=e^{−t ∂²/2}V for a finite core polynomial V (not necessarily a square). We use its identity for h_l(z)=e^{l kappa z} F(z), l>0:
 U_t^{-1}h_l(z)=exp(t l²/2) exp(l z) V(z+t l).
This follows from the Gaussian generating function for the squeeze, or conjugation by the polynomial heat transform as in that audited proof. Each h_l is a legitimate finite-H state since its quadratic exponential coefficient has modulus t/2<1/2.

Let the physical midpoint be m in the laboratory complex plane. In the unsqueezed core coordinates n=u+iv, the symplectic map is
 m=u/√gamma + i√gamma v.
For arbitrary lab complexified coordinates m,w (w=bar m only on the real physical plane), define
 P(m+b)P(m−b)=sum_{j=0}^d c_{2j}(m)b^{2j},  c_0(m)=P(m)²,
 R_t(m,w)=sum_{j,k=0}^d D_{jk}(t)c_{2j}(m)c_{2k}#(w),
 D_{jk}(t)=∫ exp[−(1−t)b_R²−(1+t)b_I²] b^{2j} bar b^{2k}dμ(b).
This is an exact polynomial of its two independent variables. Expanding the pair amplitudes gives
 K(m)=exp[−(1−t)m_R²−(1+t)m_I²] R_t(m,bar m)
     =exp[−(1+t)u²−(1−t)v²] R_t(m,bar m).
Every D_{jk} is a finite Gaussian moment, and D_{00}>0. Crucially R_t(m,bar m)>0 for every physical m because it integrates the squared modulus of a nonzero polynomial in b against a positive Gaussian. For independently complex m,w of sufficiently large moduli it has the robust factorization
 R_t(m,w) = D_{00} c_0(m)c_0#(w)[1+O(1/|m|²+1/|w|²)].          (1)
Indeed deg c_{2j}≤2d−2j, and finite polynomial leading coefficients give the ratio estimate uniformly outside sufficiently large circles (where c_0 has no zeros). Thus on {|m|,|w|≥R0}, R_t has no poles of its reciprocal, and 1/|R_t| is bounded by a fixed constant; polynomial powers of P are not required to be bounded. On the physical slice, 1/|R_t| is also globally bounded by continuity/positivity and (1) at infinity. These facts are enough to avoid every unphysical pole in the complex shifts below.

Wigner covariance gives w_f(m)=exp(−2|n|²) times a finite polynomial in n,bar n. The polarized w_{h_l,f}(m), using the inverse squeeze and the finite jet formula with second factor of finite degree, equals
 exp(t l²/2) exp(−|z|²/2) exp(l z) B_l(z,bar z),
 where z=2n and B_l is polynomial of fixed degree in l,z,bar z. This uses the actual covariance of polarization, not a separate soft symbol. Hence all numerators below, apart from specified exponentials, are polynomials of fixed degree.

## 2. A uniform-in-l contour bound that does not cross the kernel poles

We give one general estimate used twice. Suppose A,B,a,b are positive constants, with
 B/gamma²−A≥0.
Consider the Gaussian rational integral with physical core coordinates x,y real and m=s_0(x/√gamma+i√gamma y), w=s_0(x/√gamma−i√gamma y), s_0>0 fixed:
 J_l=∫∫ exp(−Ax²−By²+l(a x+i b y)) P_l(x,y) R_t(m,w)^{-q} dxdy,
where q is a fixed positive integer, and P_l is any fixed polynomial in l,x,y. We claim
 |J_l| ≤ C(1+l)^D exp[ l²(a²/(4A)−b²/(4B)) + C'l ]              (2)
provided also a²/(4A)−b²/(4B)≥0. The constants depend on t,P,q,polynomial and fixed coefficients, not l≥1. No claim of equality is made.

Proof: For fixed x choose the upward contour shift
 y→ y+i h(x),  h(x)=min{ l b/(2B), max(0,(|x|−C0)/gamma) },
with C0 so large that s_0 C0/√gamma >R0. For |x|≤C0, h=0 and the physical reciprocal bound applies. Otherwise at every intermediate height 0≤h'≤h(x),
 |m|,|w| ≥ s_0(|x|−gamma h')/√gamma ≥ s_0 C0/√gamma.
Thus the entire vertical strip has no denominator zero, with uniform reciprocal bound from (1). The rational numerator is polynomially bounded there. For each x the usual rectangle contour limit is valid by Gaussian decay in Re y on its vertical sides, for fixed finite l,x,h. The shift can be chosen separately for each x since the absolutely convergent one-dimensional integral identity holds pointwise; no derivative of h(x) is used.

Taking absolute values after shifting yields e^{−B y²} times a polynomial in l,|x|,|y| plus the real exponential
 E(x)=−Ax²+l a x+B h(x)²−l b h(x).
For x≤0 the last two terms are nonpositive, so that entire half-line is integrable with Gaussian tail and at most polynomial growth in l. For 0≤x≤C0 its exponent is ≤a l C0. For C0≤x≤C0+gamma l b/(2B), h=(x−C0)/gamma, the quadratic in x is convex by B/gamma²≥A; its maximum on this finite interval is at an endpoint. At the left endpoint E≤a l C0, and at the right it agrees with the full-shift expression −Ax²+l a x−l² b²/(4B), whose global maximum is the stated nonnegative l²(a²/(4A)−b²/(4B)). On the remaining positive half-line h=l b/(2B); complete the Gaussian square in x to obtain the same bound with a polynomial factor. The middle interval has length O(l), and integration in y costs only the Gaussian polynomial moments. The constants absorb fixed normalization factors, proving (2). This proof allows arbitrary nonradial R_t; no global extension of its reciprocal across the other unphysical poles is assumed.

## 3. The L and M terms have strictly smaller quadratic type than the H term

For h_l as in §1 put z=2n=x+iy, so s=w_f/K is exp[−(1−t)u²−(1+t)v²] times a polynomial divided by R_t. Combine s with the polarized cross Wigner formula there:
 L_l=2∫s w_{h_l,f}dμ
     =exp(t l²/2) times a Gaussian rational integral of type (2) with
 A=(3−t)/4, B=(3+t)/4, a=b=1, s_0=1/2, q=1.
All extra normalization factors are fixed. B/gamma²≥A and the required nonnegative difference is 2t/(9−t²). Thus
 |L_l|≤poly(l) exp{ [t/2+2t/(9−t²)]l²+O(l)}.                    (3)
This exponent is strictly below t since 0<t<1. Also the Fock inner product <h_l,f> is exp(t l²/2) times a polynomial in l, because in the core coordinates the mass term against the fixed polynomial V involves only its finitely many Bargmann jets at zero.

## 4. The soft E term is smaller too despite its different Gaussian scale

For this test the coherent phase product is exactly (bar F/|F|) A_{h_l}=p(z)exp(l kappa z) almost everywhere, with root values irrelevant. In the double term E_l of Euler use endpoint coordinates (u',v')=(m+b,m−b) with Jacobian 4 (which cancels the factor 1/4). The pair amplitude factors as the product of lab Gaussian weights
 exp(−(1−t)m_R²−(1+t)m_I²) exp(−(1−t)b_R²−(1+t)b_I²)
 multiplied by |P(m+b)P(m−b)|². The test exponential is exp(l kappa m+l kappa b). Integrate b against this anisotropic Gaussian and its finite polynomial numerator. The exact complex Gaussian moment generating identity yields factor
 exp{ l² kappa²/4 [1/(1−t)−1/(1+t)] } = exp(t l²/2)
 times a polynomial in l,m,bar m. All such integrals are absolutely convergent before this calculation.

Now combine K's midpoint Gaussian (above) with s², and switch to n=x+iy core coordinates. The midpoint Gaussian becomes exp[−(3−t)x²−(3+t)y²], while exp(l kappa m)=exp[l((1+t)x+i(1−t)y)], because kappa/√gamma=1+t and kappa√gamma=1−t. Hence
 E_l = exp(t l²/2) times an integral of type (2), with
 A=3−t, B=3+t, a=1+t, b=1−t, s_0=1, q=2.
Again the assumptions of (2) hold. Its nonnegative quadratic type is
 (1+t)²/[4(3−t)] − (1−t)²/[4(3+t)]
 = t(7+t²)/[2(9−t²)].
After adding the b factor, this yields
 |E_l|≤poly(l) exp{ [8t/(9−t²)] l²+O(l)}.                     (4)
For every fixed 0<t<1 this is strictly below t. This uses phase cancellation and the actual denominator K²; a mere inequality |s|≤1 would not give the required strict exponent gap.

## 5. The H term cannot cancel

The first right-hand integral is
 H_l=∫p(z) exp(l kappa z)dμ(z)
    =∫exp[−((1−t)x²+(1+t)y²)/2 + l kappa(x+iy)] |P(x+iy)|² dxdy/π.
Since the polynomial amplitude is |P|² (all stellar multiplicities even), this is exactly a Gaussian moment, not an asymptotic contour deformation. Its Gaussian exponential factor is exp(t l²); the formal Gaussian means of z=x+iy and bar z are respectively 2t l/kappa and 2l/kappa. Thus the leading polynomial coefficient from P's degree d and leading coefficient p_d≠0 is
 H_l = C_t |p_d|² (4t/kappa²)^d l^{2d} exp(t l²) (1+O(1/l)),
where C_t>0 is the zero-tilt Gaussian normalizing integral. All Gaussian covariance insertions lower the degree in l, so this leading coefficient is nonzero positive also for P constant. The exact leading exponential type is therefore t.

In the stationary Euler identity for h_l, the first RHS coefficient cH/2 is strictly positive. Equations (3),(4), and the mass type t/2 imply all other terms are o(H_l) as l→+infinity, for each fixed t∈(0,1) and fixed c. This contradicts stationarity. No limiting process t→0 or t→1 is taken. The possible degeneration of the gap near these endpoints is harmless for each actual squeezed noncoherent candidate.

This proves the claimed all-degree nonzero-squeeze exclusion for every polynomial square in the actual soft auxiliary problem. It relies on the polynomial denominator after phase cancellation and does not exclude finite-stellar inputs with odd root multiplicities; their denominator need not be rational and may have branch singularities in the contour strips.

**Remaining:** the centered unsqueezed number-state case, odd stellar roots (including mixed multiplicities), and infinite rank. No new numerical bound for S, and no external publication.
