# No nontrivially squeezed finite-stellar pure state is an ambient local maximizer of J/H²

Private F19 result. This is an exclusion theorem for candidates, **not** a proof of the all-state bound J<=H². It applies to global maximizers, and to local maxima in the strong finite-H state topology; it need not exclude constrained maxima within a fixed finite stellar-rank stratum. In particular, proving this for all finite stellar ranks does not establish the same for arbitrary infinite-stellar states.

## Statement and setup

Let U_t be single-mode squeezing with real Bargmann coefficient t in (0,1), kappa=sqrt(1-t²), and let P be any nonzero complex polynomial of degree n. Every pure finite-stellar state with nonzero squeezing has this form up to a scalar, a rotation and a physical displacement: a linear term in the Bargmann exponential can be removed by displacement because the relevant real-linear map has determinant 1-t². These operations preserve J and H² up to their common homogeneity. Put

 F(z)=B(U_t P)(z)=kappa^(1/2) exp(t z²/2) G(kappa z),
 G=exp(-t partial²/2)P,     x=kappa z.

The formula follows by conjugating a†; after removal of the Gaussian its action on polynomials in x is x-t partial_x. The Hermite heat operator therefore intertwines P and G. All Gaussian exponentials and derivatives below are integrable because t<1. H=int |F|gamma, gamma=exp(-|z|²/2)d²z/(2pi), T=H², M=||f||², J=int |W| in physical coordinates. All Fock polynomials use the usual coefficient convention z^j/sqrt(j!).

For k>0 real, choose the honest state direction h_k=e^(k x) F. Undo the squeeze:

 U_t^(-1) h_k(z) = exp(t k²/2) exp(k z) P(z+t k).                       (1)

Indeed conjugating exp(t partial²/2) by exp(kz) replaces partial by partial+k. The relation follows first by the Gaussian generating-function identity U_t exp(l z)=kappa^(1/2)exp(t z²/2+l kappa z-t l²/2), and differentiation in l handles any polynomial. No use of a backwards heat equation outside its domain is necessary.

## J cannot vary at the exponent seen by T

In the unsqueezed frame, W_P is a Gaussian times a polynomial with strictly positive leading radial term; its negative set is bounded, and its zero set has planar measure zero. Metaplectic change of variables preserves J exactly. Against any direction h its first variation is

 J'[h] = M'[h] - 2 int_{W<0} 2 Re W(f,h).

Here all quantities including M' are in the same state chart; dominated differentiation follows from the L1 cross Wigner bounds. M' against (1) depends only on the first n jets at zero because P is a degree-n polynomial. On the compact negative set, the lab cross symbol of P,H is a fixed positive Gaussian times sum_{j=0}^n (-1)^j P^(j)(z) conjugate(H^(j)(z))/j!. Substitution into both terms gives constants depending on P,t such that

 |J'[h_k]| <= C(1+k)^L exp(t k²/2+Ck).                                 (2)

This holds even at singular Wigner zeros (no shape differentiation of a zero set occurs for J).

## A high-frequency analytic Gaussian moment with nonpolynomial modulus

With X=X_R+i X_I, independent centered real Gaussians of variances v_+=1+t and v_-=1-t, change variables x=kappa z to get H=kappa^(-1/2) E|G(X)|. If g_n is the leading coefficient of G, we claim

 E[ |G(X)| exp(kX)] / [ k^n exp(t k²)] --> |g_n| (4t)^(n/2).           (3)

The leading constant is real and strictly positive for arbitrary complex roots. Inserting an extra real-valued fixed polynomial Q(X,bar X) with leading term |X|²/kappa² (all other terms of total degree <=1) multiplies the leading asymptotic by (4t/kappa²) k². For G constant (3) is the elementary moment-generating formula. The modulus, rather than just a polynomial, is essential.

Proof without a complex contour deformation. Write G=g_n product_j(X-b_j)^m_j; ell=sum floor(m_j/2), m=number of odd multiplicities, n=2ell+m. Use polynomial factors for the even powers and represent each remaining |X-b_j| by

  (1/(2 sqrt(pi))) int_0^infty (1-exp(-s |X-b_j|²)) s^(-3/2) ds.

Absolute Fubini for each fixed k follows from the original positive factors and exp(k Re X) times a polynomial. In every odd-root integral set s=u/k² so the measure picks up one factor k. For 0<u<=1 replace its difference by
 (u/k²)|X-b|² int_0^1 exp(-v u|X-b|²/k²) dv.
For u>1 expand into the two terms 1 and -exp(-u|X-b|²/k²). We now have finitely many ordinary Gaussian polynomial integrals.

If L=sum s_j of the effective nonnegative exponents multiplying |X-b_j|² inside one Gaussian term (these s_j may include v or zero), the new real variances and means are
 V_i=v_i/(1+2v_i L),    c_i=2 V_i sum s_j (b_j)_i,     c=c_R+i c_I.
The completion-of-squares mass is <=1 and tends to 1 as L->0. Thus |c|<=C min(L,1). The exact exponential factor from exp(kX) is exp[k c+B(L)k²], where
 B(L)=(V_+-V_-)/2=t/[(1+2v_+L)(1+2v_-L)].
In particular B(0)=t, B'(0)=-4t, and t-B(L)>=c_t min(L,1) for a fixed c_t>0. For k large the normalized exponential's absolute value is therefore <=1 uniformly in all u,v. No positivity of an oscillatory integral is assumed.

Gaussian polynomial moments in each term are obtained by source differentiation with complex means x_*=c+k(V_+-V_-) and bar x_*=bar c+k(V_++V_-), and covariance contractions uniformly bounded in L. This is a finite polynomial identity, not a shift of a nonsmooth integrand. For fixed scaled u,v, L=O(k^-2), giving x_*/k -> 2t and bar x_*/k -> 2; the normalized exponential tends to exp(-4t sum k² s_j). The even factors have leading (4t)^ell k^(2ell); each extra small-u polynomial similarly contributes (4t)k² and cancels its explicit k^-2. The optional Q contributes (4t/kappa²)k². Normalized polynomial factors are uniformly bounded, since the shifted means are O(1+k). After the large-u expansion the remaining scalar integral is dominated by a constant times product min(u_j,1)u_j^(-3/2), which is integrable. Dominated convergence applies termwise. For large u recombine the limiting factors into 1-e^(-4t u); for small u integrate 4t u exp(-4tvu) over v to get the same expression. Each odd root gives an additional limiting factor
  (1/(2 sqrt(pi))) int_0^infty (1-e^(-4t u))u^(-3/2)du = 2 sqrt(t).
This proves (3), including the optional insertion and the complex-root case.

## Strict ascent

Consequently along h_k the derivative of T is

 T'[h_k] ~ 2 H kappa^(-1/2) |g_n| (4t)^(n/2) k^n exp(t k²) > 0.        (4)

For every nonzero f, J/T>0. Equations (2)--(4) imply J'[h_k]-(J/T)T'[h_k]<0 for all sufficiently large k. The direction -h_k is strict ratio ascent. Taking k fixed and then a sufficiently small real step proves ambient nonstationarity. If polynomial perturbations after a common squeeze are desired, truncate exp(k x) at large degree: the F times truncations converge to h_k both in H and with all fixed Gaussian polynomial weights, and the first variations of J,T are continuous in that direction. This permits arbitrarily high finite rank; it does not imply ascent without increasing the fixed rank.

If the separately proved bounded-negative-set/finite-stellar classification is assumed, any S-maximizer with bounded Wigner negativity is therefore a displaced **unsqueezed** finite Bargmann polynomial. This statement says nothing about the existence of an optimizer with unbounded negativity.

The same exponential mismatch for D' (with Q insertion) yields a derivative-quotient exclusion when N>0. Its singular-zero domain is handled in the separate NODAL_SQUEEZED_FINITE_STELLAR_ADDENDUM.md; the main J/T theorem above does not depend on that extension.
