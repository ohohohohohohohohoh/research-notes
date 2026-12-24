# Unit-sign row budgets, adaptive-window limitation, and pole-free polynomial Gram for F19

Continuation of EXACT_ALTERNATING_LANDAU_WINDOW_SIGNED_KERNEL.md. Here the pointwise row norm of the actual sign kernel is used explicitly, rather than replacing it by a total HS norm or by an arbitrary sub-unit mask. We derive an exact adaptive-window spectral constraint and a real pure stationary example showing its unrestricted lower-bound converse fails. A separate complete polynomial representation bypasses the apparent higher-window pole-domain obstruction. No F19 solution is claimed.

## 1. Exact row identity and the full positive operator test

Use D(u)=D_std(conj(u)), natural coherent label u, A_(g,k)=〈D(u)k|g〉, A_f=A_(f,0), dμ=d²u/π, ν=|A_f|dμ/(2H), T=H². Keep precisely the magnetic sign and phase gauge of the audited all-window note. Put φ_f=arg A_f and σ=sign W_f. The actual optimizer's real analytic Wigner symbol has a null zero set, so |K(U,V)|=1 for ν²-almost every pair, and for almost every fixed V,
   ∫|K(U,V)|² dν(U)=1.
In particular, defining the row-action orientation (Kp)(V)=∫ K(U,V)p(U)dν(U),
   |(Kp)(V)|²≤||p||²_{L²ν}
and for ANY finite ordinary-orthonormal test family, the sum of their squared row coefficients is ≤1 pointwise almost everywhere.

Write Aσ for the weak signed Weyl form operator, so Mσ(g,h)=〈h,Aσg〉; do not assert that bounded masks are bounded Weyl operators on Hilbert L². For a finite photon window k and an admissible g, the exact identity on each row is
   (K p_(g,k))(v)=(-1)^k e^{-iφ_f(v)} A_(Aσg,k)(v)/H,           (1)
with generalized coherent amplitudes read as weak Mσ pairings if needed. To verify: phase cancellation of the coherent denominators gives (1/(2H)) e^{-iφ_f(v)}∫σ((u+v)/2)e^(iIm(conj u v)) A_(g,k)(u) dμ(u). Since Aσ is the weak integral 2∫σ(m) R_m dμ(m), reflection sends D(v)|k〉 to (-1)^k e^(-iIm(conj u v))D(u)|k〉. Change integration m to u=2m−v (Jacobian factor 1/4 in dμ(m)); the displayed (1) follows. This verifies the factors for actual sign or arbitrary bounded mask, but row norm one specifically uses the true unit-modulus sign.

For a true ambient maximizer the Euler row reads weakly
   Aσ f = S H Φ,     Φ=(1/2)∫ e^{iφ_f(u)} D(u)|0〉 dμ(u),
the integral understood against finite-H states; Φ need not be a Hilbert vector a priori. Thus (1) for g=f gives (K p_(f,k))(v)=(-1)^k S e^-iφ_f(v) A_(Φ,k)(v). By linearity this works for any admissible finite superposition of orthonormal photon windows m after conjugating by parity; the exact sign-adjusted window has no effect on the set of all tested windows if the denominator is adjusted consistently.

**Parity in the adaptive denominator.** For an arbitrary window m, the row produces A_(Φ,Πm)(v), not generally A_(Φ,m)(v). Consequently the exact adaptive row restriction is
   S² |〈D(v)Π m, Φ〉|² ≤ B_f[m],
   B_f[m]=(1/(2H))∫ |〈D(u)m|f〉|²/|A_f(u)| dμ(u).               (2)
For number or other parity eigenstate f, rotational/parity covariance gives B_f[Πm]=B_f[m], and parity can be dropped from the denominator. In general retain it. Equivalently, define the inverse quadratic form by the supremum over the actual admitted windows, not by assuming that every photon window has finite B_f. Then
   S² sup_v sup_{m : 0<B_f[m]<∞}
                |〈ΠD(v)^*Φ,m〉|²/B_f[m] ≤1.                  (3)
The formula is first proved on admitted finite windows. If a closure is taken, both the positive form and weak pairing have to be extended on that closure. This is an actual optimizer-wide, nonlocal constraint using the true sign row norm. A theorem making the sup in (3) at least one at supercritical contact would solve the problem; it is not supplied by the window twirl alone.

## 2. A true-sign stationary physical example where the unrestricted adaptive lower bound fails

Take f=|1〉, F(z)=z, H=√(π/2), σ=sign W_1 (negative exactly on the physical disk |r|²<1/2). The ratio R=(4e^(-1/2)−1)/(π/2)<1. Nevertheless it obeys the *full* Euler equation at its own ratio: σ is radial, so Aσ is diagonal in the number basis as a weak form, and the phase projection is Φ=H |1〉 by rotational angular integration. Thus Aσ f=J f=R H Φ. This is an ambient stationary state, not a claimed ambient maximizer. Its real Hessian and zero-trace optimizer conditions are not assumed.

The denominator B_f is diagonal in photon windows because the amplitude weight and state ray are rotationally invariant. The form has B_0=1, and exact entries for k≥1
   B_k= [2^(k−1) Γ(k−1/2)/(√π k!)] (k²+2k−1).
Here t=|u|², and the Fock-window squared amplitude is e^(-t) t^(k−1)(t−k)²/k!. Divide it by |A_f|=√t e^(-t/2), integrate against dt/(2H) and use the gamma moments of shape k−1/2 and scale 2. These are finite for every k≥1. In particular B_1=2, B_2=7/2, B_k increasing for k≥1 since
   B_(k+1)/B_k=((2k−1)/(k+1))((k²+4k+2)/(k²+2k−1))>1.
Monotonicity is immediate for k≥2 and explicitly 7/4 for k=1. The diagonal form extends to its natural Hilbert form domain; inverse-form sup is exactly the weighted sum of reciprocal entries. Parity leaves this denominator invariant, so (3)'s inner supremum for t=|v|² becomes
   H² Σ_k B_k^(-1)|〈k|D(v)^*|1〉|².
The first two probabilities are t e^(-t), (1−t)² e^(-t), the remainder of the probability is nonnegative and has total mass one minus these terms. Since B_k≥7/2 for k≥2,
   sup_m |〈ΠD(v)^*Φ,m〉|²/B_f[m]
    ≤ (π/2)[2/7 + e^(-t)(3t²+4t+3)/14]
    ≤ (π/2)[2/7+5/(7e)] < .862 <1.
The second inequality follows by differentiating the polynomial times exponential: derivative sign is positive up to t=1 and negative after it (the numerator is -(3t+1)(t−1)). The bound includes every window in the full diagonal form domain, not just Gaussian or finite-degree probes. No numerical quadrature is used.

This exhibits an actual unit sign, regular physical state and valid full Euler row for which the proposed universal adaptive-window lower bound of one fails even when all windows of g=f are admitted. It does not refute a new inequality restricted to an actual supercritical ambient optimizer or using joint additional g directions with their maximizing Hessian constraints. It precisely rules out discarding those constraints and treating the rank-one row family alone as sufficient.

## 3. Root-pole-free all-level polynomial pair matrix

The individual high-photon ratios p_(g,k) need not lie in L²(ν) at multiple Bargmann zeros. Crucially the signed-window identity (1) of the preceding all-window note requires only L¹(ν) for evaluation of any pair, since |K|≤1. At a true exponentially localized optimizer, polynomial Bargmann derivatives of f are finite-H, and their fixed photon-window STFT amplitudes are L¹: use coherent synthesis and convolution with the polynomial Gaussian overlap of a fixed photon window and vacuum to obtain the L¹ bound. Thus individual signed window pair integrals exist even in cases where their individual weighted diagonal L² norms diverge.

Take genuine real-planar monomials p=z^m conjugate(z)^n and q=z^a conjugate(z)^b (nonnegative integer exponents). These are in L²(ν). Let C0=conjugate(z)−∂z, the sign-adjusted physical window derivative, distinct from the *orthogonal* first level C of the previous note. Since ∂z C0=C0∂z, the exact finite binomial expansion is
   conjugate(z)^n z^m F = (∂z+C0)^n(z^m F)
     = Σ_(j=0)^n binom(n,j) C0^j (z^m F)^(n−j).
The sign-adjusted normalized j-window has numerator C0^j/(√j!), and dividing this equality by F gives a finite sum of L¹ ratios in which all apparent root singularities cancel. Apply the alternating all-window orthogonality to the two expanded sums. The result is the exact polynomial pair matrix
   K[p,q] = (1/(2T)) Σ_(j=0)^min(n,b)
        (-1)^j binom(n,j)binom(b,j) j!
        Mσ( (z^m F)^(n−j), (z^a F)^(b−j) ).                   (4)
Complex conjugation of the second factor is inherited from the linear-first pairing. One must not assert that each individual high-window ratio is in the weighted Hilbert space; absolute convergence of all expanded pair terms is enough, and the total polynomial tests are in the actual L² space.

Real planar polynomials are dense in L²(ν) because the optimizer's probability has a nonzero two-sided linear exponential moment. For example if a weighted square-integrable test is orthogonal to every polynomial, its finite signed measure multiplied by ν has a smaller exponential moment by Cauchy. The analytic Fourier–Laplace transform vanishes to every order at zero, hence vanishes on the connected real Fourier plane by analytic continuation, forcing the test to vanish. The actual ordinary polynomial Gram can therefore be used in expanding the FULL kernel HS norm and genuine pointwise row constraints. In particular Euler yields an explicit complete row moment formula with q=1:
   K[z^m conjugate(z)^n,1] = (S/2) Eν[(z^mF)^(n)/F].
These expectations are integrable in the weighted L¹ sense indicated above. The all-window signed operator is thus determined on a complete ordinary Gram domain by physical signed derivative forms; no false all-Gaussian level orthogonality or pole regularization is needed.

A remaining missing estimate is to use the full ambient constraints (for example signed annihilation rows at X=0, positive moving-sign Hessian on regular tests, and pointwise unit-sign row cap) on those exact polynomial matrices to force S≤1. The rank-one f-window family, its source norm and the complete matrix identities alone do not yet give that estimate. The independent square-amplitude all-level construction of the compactness agent provides a complementary orthogonal basis when F=A², but is not required for the all-state polynomial cancellation (4).

All formulas concern pure actual input wavefunctions or their admissible physical directions. Neither the one-photon limitation nor the algebraic Gram representation provides a strict F19 counterexample.