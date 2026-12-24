# Degree-independent angular Ward identity for an attained nodal derivative maximum

Private mathematical addendum, no claim to settle C≤1 or F19. Extends the finite metaplectic test in NODAL_MAXIMIZER_COMPACT_CORE_AND_METAPLECTIC_TEST.md to an explicit necessary tensor equality with no fourth Husimi moment or regular Wigner nodal geometry needed.

Let X=z−E_νz in the real coordinates z=(Re α, Im α) of the standard complex coherent label α, A=|⟨α|f⟩|, ν=A d²α/(2πH), V=E|X|², Σ=E XXᵀ, b=∇log A, H=½∫ A d²α/π, D=H²(V−2). Let G be the measured physical nodal-flux tensor with trace N from the companion note; isotropic scaling between quadratures and complex labels does not change G/N. For any finite-second-absolute-Husimi-moment maximizer of C=N/D with N,D>0, the identity is
    E_ν[(|X|²+V−4) b bᵀ]
      = 8Σ+8(V−2)G/N−6(V−1) I.
If V≥4 this implies
    (3/4)(V−1) I  ≼  Σ+(V−2)G/N  ≼  (5/4)(V−1) I.
The two ellipses' anisotropies must partially cancel; these tests alone do not rule out a supercritical solution.

**Derivation.** Let K_ε=exp(εE) with E any real symmetric traceless 2×2 matrix, and use W_{U_K f}(r)=W_f(K⁻¹r). Pull the Husimi density change back by the same K. It equals convolution of the fixed Wigner function with a Gaussian of covariance (1/4)K⁻¹K⁻ᵀ in complex-label real coordinates (vacuum Wigner there has covariance I/4). The fixed normalization factor is independent of K because det K=1. If A_ε is the square-root Husimi envelope after this pullback then pointwise off its zero set at zero
    Ȧ=−(1/4) E:(∇²A+A b bᵀ).
This follows by differentiating the Gaussian covariance on A², where the general formula is one half times the variation contracted with its Hessian. It gives
    Ḣ/H=−(1/4)E:E_ν b bᵀ,
    V̇=2E:Σ−(1/4)E:Cov_ν(|X|²,b bᵀ).
For the second line, move the kernel derivative onto the test |X|²; its Hessian is 2I, whose contraction with E vanishes. Differentiation of the centered mean makes no first-order contribution. The observed squared label length acquires 2XᵀEX from reintroducing the physical coordinate KX. Consequently
    Ḋ/H²=2E:Σ−(1/4)E:E_ν[(|X|²+V−4)b bᵀ].
At a C-maximizer this equals −2 (V−2) E:G/N, because N(K)=tr(K⁻¹K⁻ᵀ G) exactly. This proves the traceless part. Distributionally ∆A=A(|b|²−2): off zeros write A=e^{−|z|²/2}|F(z)|, while at a zero of finite multiplicity k the boundary flux of |F| on a circle of radius r is O(r^k) and the point mass vanishes. Testing against 1 and |X|² gives E|b|²=2 and E|X|²|b|²=2V+4. Therefore the tensor on the left has trace 4(V−1), yielding the stated scalar correction. Under V≥4 its eigenvalues belong to [0,4(V−1)], proving the matrix sandwich.

**Finite-moment justification.** Weighted integrals involving b bᵀ are finite without assuming any fourth input moment: apply ∆A=A(|b|²−2) against smooth cutoffs of 1 and |X|² with support increasing to the full plane, with derivatives controlled on the boundary annulus, and use positivity. Integration by parts for the individual Hessian components works distributionally with the same cutoffs; the weak Hessian has locally integrable singularities at finite-order zeros. For the first derivative the pulled-back coherent amplitude is the fixed f analyzed with a Schwartz window varying smoothly under squeeze; the derivative and its local-in-ε supremum are dominated by a convolution of the ordinary |⟨·|f⟩| envelope with a Schwartz kernel, by coherent frame insertion. This dominates the integrals with (1+|z|²) weight and allows differentiation under integration, including at all but the zero-measure analytic zero set. This argument avoids differentiating potentially nonintegrable quotients F″/F twice or assuming the optimizer is a polynomial.
