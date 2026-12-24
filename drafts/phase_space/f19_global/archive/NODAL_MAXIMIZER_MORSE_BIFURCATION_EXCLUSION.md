# An intermediate nodal-maximizer cannot sit at a Morse Wigner bifurcation (finite Fock rank)

This concerns C = sup N(f)/D(f), not the sharp Wigner--Husimi ratio S. It does not rule out regular nodal loops, degenerate critical zeros, or all infinite-rank extremizers.

**Theorem.** Let F be a finite nonconstant Bargmann polynomial. Suppose every stationary zero of its Wigner function W is nondegenerate (or there are none). If F is a local maximum of N/D against arbitrary two-parameter finite-polynomial perturbations, with D>0, then every Wigner zero is regular. No assumption that the Bargmann zeros themselves be simple is needed. The same conclusion holds at any finite *positive* local maximum (or true global maximum) of the quotient; in fact the following proof does not depend on the size of C.

Use physical coordinates x=(q,p), W_vac=exp(-|x|^2)/pi; write z=sqrt(2)(q+ip) in the Bargmann polynomial formula. N=-(1/4) int sgn(W) Delta W dx; h=int |F| gamma, u=int |z|^2 |F| gamma, m=int z |F| gamma, D=hu-|m|^2-2h^2, gamma=exp(-|z|^2/2)/(2pi). Translating or rotating coordinates in an individual Morse calculation does not change the Euclidean trace of its Hessian. Write C=N(F)/D(F); a local maximizer would have N-CD<=0 nearby and equality at zero.

## Jet freedom and a smooth denominator along the chosen family

For any complex polynomials p,q take F_(t,s)=F(1+t p+s q), t,s real. Since ||1+d|-1-Re d|<=2|d|^2, all three absolute integrals defining D have their linear Taylor polynomials with O(t^2+s^2) remainder, by Gaussian integrability, even when F has repeated roots.

The lab signed symbol of the cross Wigner is P(F,H)=sum_(k=0)^n a_k conjugate(H^(k)), a_k=(-1)^k F^(k)/k!. The first variation of W is 2 Re P times the positive vacuum Gaussian. At a stationary zero z*, sum a_k conjugate(F^(k))=0 implies that at least two a_k of different parity are nonzero. If F has a root of order m there (else m=0), these k are >=m. The value of Re P and its complex Laplacian can be independently specified with those two jets of H:
 
    Re P = Re sum a_k conjugate(H^(k));
    Re [partial_z partial_bar P] = -Re sum k a_k conjugate(H^(k)).

The next jet H^(n+1) enters the two-dimensional gradient of Re P surjectively through the nonzero constant a_n (and does not enter this Laplacian). In particular one may prescribe independently the real value, the real gradient and the real Laplacian of the first physical W variation after accounting for the Gaussian factor and coordinate scale. H=F p realizes any prescribed finite jets beginning at order m: multiplication by the locally nonzero factor F/(z-z*)^m is triangular and invertible. At a finite collection of nodes these choices can be made simultaneously by polynomial Hermite interpolation for p. A nondegenerate stationary zero is isolated; there are finitely many under the theorem hypothesis, since the base signed polynomial has a strictly positive radial leading term, hence compact zero set.

## Local signed-integral asymptotics

Near a base hyperbolic saddle, the parameter-dependent Morse lemma gives W=uv+tau with tau its critical value in a smoothly drifting chart. For any smooth compactly cutoff weight b, the local integral of sgn(uv+tau)b has smooth regular terms plus

    4 b(0,0) tau log(1/|tau|) + O(tau^2 log(1/|tau|)).

Here b includes the chart Jacobian at the critical point; the first-order nonsingular coefficient is the same from either sign. To verify, integrate over a small centered chart square on which the cutoff is one, separating a smooth annulus. Differentiate in tau with the weight held fixed; the result is twice the delta-level integral. Decompose b=b(u,0)+b(0,v)-b(0,0)+uv k. The first three terms give 2b(0,0)log(1/|tau|) in the *delta* integral plus a finite two-sided constant with O(|tau|) remainder. The last term gives O(|tau| log(1/|tau|)). All such estimates are uniform for smooth small parameter variations of b and the chart; regular terms depend smoothly on those parameters. Because det Hess(uv)=-1, the absolute physical area Jacobian is 1/sqrt(|det Hess_x W|). Applied to N this yields, for each nearby saddle,

   - [Delta_x W_crit / sqrt(|det Hess_x W_crit|)] tau log(1/|tau|)

plus a smooth function of the parameters and O(tau^2 log(1/|tau|)). Products x log(1/|x|) and remainders are interpreted continuously at zero.

At a definite stationary zero use the Morse chart instead. Writing H=Hess_x W at the base node, the creation of a sign-reversed tiny ellipse adds the one-sided kink

    pi |tr H| / sqrt(det H) times (-sign(H) tau)_+,

up to smooth terms and O(tau^2) for fixed smooth weight (the harmless variation of the slope coefficient is smooth along the node). This is from its area asymptotic 2pi|tau|/sqrt(det H); both maxima and minima give an upward kink for N.

Away from these critical zeros the cutoff signed integrals are smooth by the regular-level implicit-function theorem. No spurious tails affect these expansions: for base F of degree n the signed Wigner polynomial is >=c|z|^(2n) sufficiently far out. On R<|z|<rho^(-a), with rho=|s|+|t| and a>0 small relative to fixed perturbation degrees, the sign remains positive by polynomial domination. Beyond this growing disk the W, Laplacian, and all required polynomial coefficients have Gaussian tails o(rho^k) for every fixed k. Equivalently replace sign by +1 in that tail, since its resulting integral is smooth up to this superpolynomial error.

## Exclusions

1. At any chosen nontraceless saddle, choose H=Fp to lift its critical value at first order by t and leave first order critical values unchanged at every other node. Then N-CD has a nonzero t log(1/|t|) term; all other nodes have tau=O(t^2), while D is differentiable. One sign of t increases the quotient.

2. At a chosen definite node take the same isolated lift. The upward one-sided kink cannot be compensated by a differentiable function at a local maximum. Again the other Morse contributions are o(|t|).

3. Suppose only trace-free hyperbolic saddles remain. At a chosen node take H as above and K=Fq whose first W variation has zero value and gradient, but nonzero Laplacian. At other nodes set both first-order critical values to zero. Write rho=|t|+|s|. At the chosen saddle the critical height is t+O(rho^2) (scaling H to unit lift); since the K-gradient vanishes, the critical point has no first-order drift in s and its Laplacian there is k s+O(t+rho^2) with k nonzero. The remaining saddles have heights O(rho^2) and Laplacian O(rho), hence singular contributions O(rho^3 log(1/rho)). Along the two coordinate axes the first variation of N-CD exists and is zero at a local maximum. On s of size eps t log(1/|t|), choosing its sign, the isolated mixed singular term is positive with leading coefficient eps |k|/sqrt(|det H|) times t^2 log(1/|t|)^2. The smooth remainders and the denominator cost O(eps^2 t^2 log(1/|t|)^2)+o(t^2 log(1/|t|)^2) for fixed eps. First take eps small and then t small. This contradicts a maximum. This argument does not require a squeeze or any spectral cutoff for the order of the polynomial perturbations.

Thus C-contact is impossible at any such critical node. A finite polynomial whose nodal set consists solely of smooth closed curves is not excluded. The global physical derivative inequality N<=D, and F19 itself, remain open.

## Distinct Gaussian tilt order at a derivative maximizer (conditional integrability)

Let kappa=(Delta|W|-sgn(W)Delta W)/4 (nonnegative Kato measure in physical coordinates; int kappa=N). In the regular case it equals delta(W)|grad W|^2/2. Transport kappa/N to the same lab chart z as gamma, defining pi_N. For nu=|F|gamma/H and xi=F'/F put the probability dPi=|xi(U)-xi(V)|^2 dnu(U)dnu(V)/(2 Var_nu xi). If F_eta=exp(eta z)F, the exact diagram of W for the tilt is a translation followed by multiplication by exp(Re(eta z)+|eta|^2/2). The Kato defect is multiplied by the same smooth positive factor because all product-rule terms cancel in Delta|W|-sgn(W)Delta W; coordinates translate together. Thus

   N(F_eta)/N(F)=exp(|eta|^2/2) E_piN exp(Re(eta z));
   D(F_eta)/D(F)=E_Pi exp(Re(eta(U+V))).

The added constant eta in the score cancels from the score difference. At a C-max the first expression cannot exceed the second wherever the perturbation and its moments exist. In particular E_piN z=E_Pi(U+V) and Cov_piN(z)+I<=Cov_Pi(U+V) in real-vector coordinates if there is an integrable tilting neighborhood. This is an actual positive nodal-vs-score covariance test, not the J-vs-T contact inequality; finite second coherent moment alone does not establish an exponential tilting neighborhood at unrestricted C-contact.
