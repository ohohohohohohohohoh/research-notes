# Exact Cauchy-transform ODE for every finite Bargmann polynomial, including odd or multiple roots

This is an auxiliary theorem about the Husimi side of F19 stationarity. It establishes the required analytic-continuation and pole-order statements; by itself it is not an unconditional proof that all finite-polynomial states are nonstationary or that S=1.

Let F(z)=sum_{j=0}^n c_j z^j be a nonzero complex polynomial, n>=1, F#(w)=conj(F(conj w)), and gamma(dz)=e^(-|z|²/2)d²z/(2pi). We analyze both linear functionals on holomorphic polynomials:
 L_H(p)=int |F| p gamma,       L_phi(p)=int (conj(F)/|F|) p gamma.
They give the complexified first variation of H for perturbations h=Fp and h=p respectively. Define their Cauchy germs at infinity by C_L(zeta)=sum_{k>=0} L(z^k)/zeta^(k+1), not the unrelated real-area singular Cauchy transform inside the Gaussian support. The series converge for |zeta| large: for H this follows from the compact Bernstein carrier in REGULAR_NODAL_QUADRATURE_CARRIER.md, or elementary root integrations; for phi use L_phi(Fp)=L_H(p) and Euclidean division at the roots. Explicitly F(zeta) C_phi(zeta)-C_H(zeta) is the polynomial L_phi((F(zeta)-F(z))/(zeta-z)).

## 1. A test-function annihilator

Take alpha=+1/2 for H or -1/2 for phi and beta=+1/2 for both; locally the density away from roots is a choice of F^alpha F#^beta. The globally single-valued densities are the original |F| and conj(F)/|F|; no global branch is assumed. Let Q(z) be the nth power of the product of the *distinct* linear root factors of F. Define
    A=2 partial_z+2 alpha F'/F .
Repeated Gaussian integration by parts replaces a factor bar z by A on a holomorphic test. With a test divisible by Q, every intermediate derivative needed through order n is holomorphic: each application can lower the order at a root by at most one. There are no boundary atoms; the modulus is locally Lipschitz, and the bounded phase density has locally integrable derivative O(1/r) near a root (integrate by parts off small circles). Gaussian tails justify all polynomial tests.

Integration by parts in bar z with the test F#(bar z) Qp also gives
  L_alpha[z Qp F#(bar z)] = 2(1+beta)L_alpha[Qp F#'(bar z)].
Use A on the right and left to replace the antiholomorphic polynomials, leaving F#(A)(z Qp) on the left. The commutator [A,z]=2 then gives
  L_alpha[B(p)]=0,    B(p)=[z F#(A)-2beta F#'(A)] Q p.                  (1)
This is a differential operator with polynomial coefficients. Its leading coefficient is a_n(z)=2^n conj(c_n) z Q(z).

## 2. Adjoint on the Cauchy germ; every finite singularity is regular/moderate

Write B=sum a_j(z) partial_z^j. Apply (1) coefficientwise to the convergent exterior Cauchy series; equivalently use the geometric expansion of 1/(zeta-z) as an analytic test near the compact carrier of the functional. Polynomial division in z gives
  sum_j (-1)^j (a_j(zeta) C_L(zeta))^(j) = a polynomial in zeta.           (2)
For example, expand each polynomial factor a_j(z) about zeta until the denominator disappears; the remaining moments are polynomial functions of zeta. The signs use d_z^j(zeta-z)^(-1)=j!/(zeta-z)^(j+1).

There is a crucial gauge simplification. Locally let A=F^(-alpha)(2 partial) F^alpha and take the ordinary *formal transpose* (not complex adjoint):
  Q F^alpha [ zeta F#(-2 partial)- (2+2beta) F#'(-2 partial)]
               (C_L/F^alpha) = polynomial(zeta).                         (3)
The coefficient of the derivative polynomial in the core is minus THREE, since beta=1/2 and [F#(-2partial),zeta]=-2 F#'(-2partial). Here all functions and derivatives in (3) refer to zeta. The core differential operator has no finite singular point except zero. On any path away from zero and the roots of F, (2) continues the exterior Cauchy germ as a (generally multivalued) holomorphic function.

Near a nonzero root b of multiplicity m, the inhomogeneity in the equation for Y=C_L/F^alpha is an algebraic power times a holomorphic function, with exponent >=-n-alpha m. The core homogeneous equation is ordinary there. Variation of constants, or power series substitution for the nth derivative with a nonzero analytic leading coefficient, gives locally convergent power/log expansions. In particular every branch of either Cauchy germ has at most moderate power/log growth at every nonzero finite point. There are no exponential essential finite singularities. This is a local assertion per branch, not a claim of uniform boundedness over arbitrary monodromy paths. Away from roots and zero the continuation is ordinary and holomorphic.

## 3. Precise origin order against an ambient perturbation

Normalize the core equation in (3) by (-2)^n conj(c_n). Its indicial terms at the origin are
    zeta Y^(n) + (3n/2) Y^(n-1)
up to terms of lower indicial order. This is regular singular. For n>=2 the homogeneous indicial roots are 0,1,...,n-2 and -n/2-1. For n=1 the sole root is -3/2. Integer gaps, including n even, may introduce logarithms; these do not change the lowest power. As a check, n=2 gives 0,-2.

Let m=ord_0 F (zero if F(0) is nonzero). If m=0, the forcing is analytic near zero; its lowest possible particular exponent is >=n-1. If m>0, Q has order n at zero and the forcing in the Y equation has exponent >=-n-alpha m, so its lowest possible particular exponent is >=-1-alpha m. These assertions follow also by the regular-singular Frobenius method with power/Puiseux forcing, allowing finite logarithmic powers at resonances: equivalently multiply the differential equation by zeta^(n-1) to write it in Euler operator zeta*partial with analytic coefficients. Its right-hand side then starts respectively in powers >=n-1 or >=-1-alpha m. Multiply Y by F^alpha to recover C_L.

In particular for the ambient phase alpha=-1/2, if m<n, every local branch of C_phi satisfies in any fixed sector at zero
    C_phi(zeta)=O( |zeta|^(-(n+m)/2-1) (1+|log zeta|)^K )
                =o( |zeta|^(-n-1) ),                                     (4)
for some finite K. The particular part from the forcing contributes exponent >=-1 when m>0 and cannot worsen this bound. No half-plane assumption on the positions of any roots is needed, even when their convex hull surrounds zero. For m=n the strict inequality of exponents is lost, as it must be: the phase of F=c z^n gives an exact nonzero n-jet at 0. For the |F| functional, alpha=+1/2, its worst homogeneous exponent is (m-n)/2-1 (and the possible particular exponent for C_H is >=-1 when m>0). The identity C_phi=(C_H+polynomial)/F gives an independent consistency check.

At an S stationary state, complex testing of h and ih equates the holomorphic first variation of J with a nonzero multiple of L_phi. The Hilbert mass M variation in ambient direction p contains its nonzero nth derivative evaluated at 0 and has a pole of order n+1 as a Cauchy germ. Thus for every nonmonomial finite F a necessary condition is that the negative Wigner area cross functional (appearing in J=M-2 int_(W<0)(-W) with the sign convention J=M-2 int_(W<0) W) cancel that leading pole. Formula (4) supplies the unconditional target for discriminant/complex-period tests. Whether that cancellation is possible requires a separate argument; (4) alone is not a proof of noncancellation.

Adjacent prior results on positive localization operators, not proofs of this Weyl-sign F19 statement: L. D. Abreu and M. Dörfler, arXiv:1202.5841, and arXiv:2607.21590 on eigenfunctions, free boundaries, and time-frequency localization.
