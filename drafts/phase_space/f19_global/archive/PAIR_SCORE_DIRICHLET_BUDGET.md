# Pair-score budget for the exact one-mode endpoint

Let F be the Bargmann symbol of f, measured in the complex coherent amplitude z=(q+ip)/√2. Set M=∫e^(−|r|²)|F(r)|² d²r/π=||f||², H=∫e^(−|z|²/2)|F(z)|d²z/(2π), T=H², and J=∫|W_f| in physical real quadratures. Assume H finite and f nonzero. Let ν be probability measure e^(−|u|²/2)|F(u)|d²u/(2πH), and ξ(u)=F′(u)/F(u) off its zeros (define arbitrarily on the zero set). Let E₁(x)=∫_x^∞e^(−y)dy/y. Then

    (T−M)/T = (1/4) E_{U,V independent~ν} [ e^{d²}E₁(d²) |ξ(U)−ξ(V)|² ],     d=|U−V|/2.

In particular the desired sharp Wigner–Husimi inequality for all states is equivalent, for pure states, to the direct energy comparison

    2∫ (W_f)_− dr ≤ (T/4) E e^{d²}E₁(d²)|ξ(U)−ξ(V)|².

The first displayed equality is proved here; the second display is a rigorous reduction, not a proved bound for all pure inputs. The budget is invariant under adding an affine coherent phase after covariantly translating the center. All actual coherent states have zero score increment.

**Proof.** Pair r=(U+V)/2, z=(U−V)/2 with Jacobian 4. The result for T before normalization is E_{r,z~CN(0,1)}|g_r(z)| where g_r(z)=F(r+z)F(r−z), an entire even function. Subtract M=E_r|g_r(0)|. Green's radial mean identity for the planar heat semigroup gives

    E_z |g_r(z)|−|g_r(0)| = ∫ E₁(|z|²) Δ|g_r(z)|d²z/(4π).

The formula also follows by integrating the circular-mean Jensen/Riesz identity for the subharmonic function |g| against exp(−|z|²)d²z/π. It holds in the extended sense without a growth assumption on a single slice, by positive Tonelli; the unconditioned integral is finite if H is. At finite-order zeros of a nonzero holomorphic g the distributional identity Δ|g|=|g′|²/|g| has no atom: at multiplicity k the density is O(|z−a|^{k−2}), and the vanishing inner boundary flux is O(R^k). Thus Δ|g_r|=|F(r+z)F(r−z)|·|ξ(r+z)−ξ(r−z)|² almost everywhere. Divide the resulting positive integral by T and absorb the factor exp(|z|²) to recover the ν×ν formula. If the expectation vanishes, ξ is constant ν-a.e.; by the identity theorem F is proportional to an exponential affine function, hence f is coherent.

**Exact scale version for polynomials.** Let Γ_a be the complex Gaussian CN(0,a); Γ_0 is point mass. For 0≤s≤1 set
    S_s(P)(w)=∑_{k≥0}(−s)^k |P^(k)(w)|²/k!,
    A(s)=E_{r~Γ_1,z~Γ_s}|P(r+z)P(r−z)|,
    B(s)=E_{w~Γ_{1+s}}|S_s(P)(w)|.
Then A(0)=B(0)=M, A(1)=T and B(1)=J. Positive subharmonicity gives A′(s)=(1/4) E_{Γ_1×Γ_s}|P(r+z)P(r−z)|·|ξ(r+z)−ξ(r−z)|². For B, (∂_s+Δ/4)S_s=0 and Γ evolves by forward Δ/4, hence the only contribution to B′ is nodal rectification. In distributional form it is 1/4 times ∫Γ_{1+s}[Δ|S_s|−sgn(S_s)ΔS_s]; at regular zero arcs this is B′(s)=(1/2)∫_{S_s=0}Γ_{1+s}|∇S_s| dl. Smooth |·| approximations give the weak integrated version without an assumption that every zero is regular. Proving B′≤A′ for each s would suffice; only the integrated inequality is necessary. This standalone note does not assert the pointwise derivative inequality.

**Geometric interpretation.** Off the zeros, for φ(r,z)=arg F(r+z)−arg F(r−z), Cauchy–Riemann implies |∇_r φ|=|ξ(r+z)−ξ(r−z)|. Thus the budget controls how the relative phase changes across pair midpoints, not an independent artificial smoothing model. A bound on its signed interference after integration remains the missing sharp step.