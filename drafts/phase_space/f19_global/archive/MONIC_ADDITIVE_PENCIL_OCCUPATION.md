# Full complex additive-pencil test for a minimal monic F19 violation

Working reduction, not an endpoint solution. This starts from an exact, attained nonpositive monic minimum as described in MINIMAL_DEGREE_MONIC_JET.md. Let h=Eγ|P|, e=J(P)−h²≥0, ε=e/h², dν=|P|dγ/h, σ=sgn S(P,P), and M(Q,R)=Eγ σ S(Q,R). On all degree≤n, J(F)≤h(F)²+e|[zⁿ]F|² and, for every Q of degree<n, M(Q,P)=hℓ(Q)=h² Eν(Q/P). At the minimizing P one has M(P′,P′)−|ℓ(P′)|²≤−ne. Zeros of P are null; all first moments used below exist.

**Two-sided test.** Fix arbitrary lower Q, X=Q/P, μ=Eν X, and m=M(Q,Q)/h². Since |M(F,F)|≤J(F), plug F=Q−λP into both signs of the monic estimate. For *every* complex λ this gives the exact necessary bounds
−[(Eν|X−λ|)²+|μ−λ|²+2ε|λ|²] ≤ m−|μ|² ≤ (Eν|X−λ|)²−|μ−λ|².
The right side is independent of the putative excess. Both sides optimize globally over λ, not just infinitesimal Hessian directions. This is equally a Schur-complement test on the two-dimensional pencil span{P,Q}. Higher-moment assertions about individual Q/P are not necessary.

**Consequence for photon removal.** Set Q=P′, ξ=P′/P, μ=Eνξ. The parabolic extremality condition now requires
n ε ≤ inf_λ [(Eν|ξ−λ|)²+|μ−λ|²+2ε|λ|²].
In particular, at λ=μ and by Jensen,
n ε ≤ Eν|ξ|²−(1−2ε)|μ|².
Integration against the two-real-dimensional unit Gaussian gives Eν|ξ|²=Eν|Z|²−2 and μ=Eν Z̄. Use Δ|P|=|P′|²/|P| away from the zeros; a zero of multiplicity d has local density O(r^{d−2}) and vanishing small-circle flux of order O(r^d), so the integrated identity has no atomic term. Likewise ∂z|P|=|P|ξ/2 gives the mean by integration by parts.

The effective radial occupation m_eff=Eν|Z|²−2 satisfies 0≤m_eff≤n. To see the upper bound define A(r)=average|P(r e^{iθ})|. Then r^{−n}A(r) is the radial mean at 1/r of the reciprocal polynomial zⁿP(1/z); it is nonincreasing by subharmonicity. Thus r A′(r)≤n A(r). Radial integration by parts against r e^{−r²/2} yields the assertion. Equality m_eff=n requires the reciprocal polynomial to be constant, hence P=zⁿ for monic P. At a fixed positive violation ε<1/2 (as ensured by any verified global bound <1.5), a necessary condition is therefore m_eff≥nε, strictly excluding symmetry/shape candidates with a tiny very-high-degree term compared with their root-Husimi spatial spread.

**Scope.** This excludes no unbounded degrees at ε↓0 and does not prove M(P′,P′)−|ℓ(P′)|²>−ne for every monic minimizer. The inequality is one-sided: upper bounds on M from the same test cannot on their own rule out a sufficiently negative signed photon-removal term.