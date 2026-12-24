# A sign-stable perturbation at a derivative extremum: the nodal/score tilted measures

This is a necessary condition, not a contradiction. For a finite-second-moment nonzero Bargmann state F, put ν=|F|Γ₂/H, T=H², independent U,V~ν, m=(U+V)/2, b=(U−V)/2, ξ=F′/F. Define a nonnegative midpoint budget measure

    d𝒟_f(m) = (T/2) Law(m) E[ |ξ(U)−ξ(V)|² | m].

Its mass is D=T Varνξ. More specifically, its density also equals (T/2)Law(m) E[|U−V|²−4 |m]. The last signed factor has a nonnegative *conditional* average, not merely a nonnegative unconditional average. Indeed g_m(b)=F(m+b)F(m−b) is holomorphic in b; Δ|g_m|=|g_m||ξ(m+b)−ξ(m−b)|². Moving Δ onto Γ₁ in its b integral gives the multiplier 4(|b|²−1). Finite-moment approximation or truncation/positive integration justifies the identity almost everywhere. The midpoint density can equivalently be defined by the positive Dirichlet expression.

In the physical r-plane let the positive nodal measure be (Δ|W|−sgn(W)ΔW)/4, then push it into m=(r₁+ir₂)/√2 (or its conjugate according to the Bargmann labeling convention). Its mass is N. The Kato distributional definition agrees with one-half nodal gradient arclength on regular arcs and does not demand that the zero set is a smooth manifold.

For a Bargmann translation F_a(z)=F(z+a), where the required exponential integrals are finite,

    D(F_a)=e^{−|a|²}∫exp(2Re(conjugate(a)m)) d𝒟_f(m),
    N(F_a)=e^{−|a|²/2}∫exp(2Re(conjugate(a)m)) d𝒩_f(m).

First identity: apply the analytic score-variance pair formula, change variables U=z+a on each factor; the tilt is product-exponential, and the translated scores are unchanged. Second: in Bargmann-labeled m coordinates the Wigner law is
     
    W_{F_a}(m)=exp(2Re(conjugate(a)m)+|a|²/2) W_f(m+a/2).

This can be checked on polarized coherent exponentials, or as the nonunitary exponential of one linear quadrature followed by a displacement. Multiplying a real Wigner field by a positive smooth factor multiplies Δ|W|−sgn(W)ΔW by exactly that factor, since the product-derivative terms cancel distributionally. After the shift m↦m+a/2 one gets the stated Gaussian prefactor. Test weights on bounded sets first and then take limits. 

Thus at an attained maximum C=N(f)/D(f)>1, where translation is admissible, one has the full exponential-moment necessary condition

    E_{𝒩_f/N} exp(2Re(conjugate(a)m)) · exp(|a|²/2)
        ≤ E_{𝒟_f/D} exp(2Re(conjugate(a)m)).

In particular, if both sides are finite in an open ball at zero then the mean vectors agree and Cov(𝒟_f/D)−Cov(𝒩_f/N) ≽ I/4 in the two real Bargmann coordinates. This differs from ordinary J/T tilt stationarity: the first distribution is *supported on Wigner nodes*, while the second is a positive conditional logarithmic-score measure. Exponential tails for a derivative maximizer have not been proved here: do not automatically differentiate these tilts for every finite-second-moment input. For polynomial or strictly attenuated profiles every finite tilt is legitimate; for near-extrema one must keep the multiplicative factor C D(f)/N(f) on the right. No conclusion that these moment comparisons are sufficient is implied.
## Explicit sign convention (clarification, not a change of result)
With M_nodes and M_budget evaluated at the same real tilt, the original expression exp(+|a|²/2) M_nodes ≤ M_budget is equivalently M_nodes ≤ exp(−|a|²/2) M_budget. The positive exponent belongs on the *left* only. The covariance implication is Cov_budget − Cov_nodes ≽ I/4 at a contact where the MGFs exist around zero.
