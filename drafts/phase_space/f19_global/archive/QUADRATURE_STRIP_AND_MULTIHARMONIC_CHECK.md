# Strip concentration and failure of a multi-harmonic angular comparison

Two checks accompanying POISSON_WIDTH_FOCK_WINDOWS_AND_QUADRATURE_LIMIT.md, private, 2026-12-23. No conjectured all-state inequality is used.

## Upper bound on the critical quadrature-window problem
Write L for the length of a physical position interval supporting a pure state f. With unitary Fourier transform, W_f(x,p)=1/pi int fhat(p+y) conj fhat(p-y) exp(2ixy)dy (a harmless conjugation or sign in the exponent depends on convention). Since W vanishes when x is outside that interval, J<=L/(2pi) ||fhat||_1^2 by integrating the absolute value and changing variables p+y,p-y. For H-finite f, fhat is L1: this follows directly by coherent synthesis or the following sharper estimate. If the coherent label is (u,p), strip the phase depending on u,p from the amplitude and integrate its Gaussian window in u. Since the vacuum wavefunction is pi^(-1/4)exp(-x²/2), the result is 2pi^(3/4) fhat(p). Thus
    H=(4pi)^(-1) int |A_f(u,p)|du dp >= ||fhat||_1/(2pi^(1/4)).
These manipulations can first be done in distributions, or directly by Fubini since f is L2 with bounded support. Consequently R<=2L/sqrt(pi). For Q=a+a^dagger=sqrt(2)x and Q-interval length 2C,
    U(C)<=2sqrt(2/pi) C.
In particular whenever C<=1/sqrt(pi), all high Fock windows with w/sqrt(n)->C have limsup of their endpoint ratios no greater than rho=2sqrt(2)/pi, now including a fixed nonzero range of critical widths and arbitrary internal coherences. More broadly, for every C<sqrt(pi/8), their limsup is strictly below 1. This is not an equality claim for U(C).

## Exact obstruction for replacing radial integration by a universal single-circle comparison
G(z)=1−z/3−z²/3−z³/6, F(z)=G(z)^2. For normalized unit-circle average E, Parseval gives E|F|=1+1/9+1/9+1/36=5/4. Put B={|theta|<=pi/4}. Expand F and integrate each real Fourier coefficient on B:
    E 1_B(1−2Re F) = -1/4 + (2/pi)(49sqrt(2)/135+61/216) > 1/4.
The strict rational comparison follows already by sqrt(2)>1.414 and pi<22/7. Hence E|2Re F−1|−1≥2E 1_B(1−2Re F)>2(E|F|−1). This disproves even constant two for general analytic angular polynomials, while a single monomial added to the vacuum has the favorable constant 1.8. Substitution z -> z^k for any positive integer k preserves every circle integral and removes arbitrarily many initial frequencies. This obstruction applies to a specified single radius, not to Gaussian radial integration or to the full Wigner diagonal term. It disproves no F19 assertion.
