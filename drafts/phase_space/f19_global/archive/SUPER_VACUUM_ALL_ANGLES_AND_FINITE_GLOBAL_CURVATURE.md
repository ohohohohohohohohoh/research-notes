# Genuine all-angle super-vacuum growth and finite spin-two geometry can coexist in a pure state

This is an obstruction to a proposed *qualitative* proof strategy for F19, not a counterexample to J≤H² and not a stationary point. The strict signed Hessian upper bound at a genuine optimizer is not inferred for this example.

Let ψ_b(x)=sqrt(b/2) sech(bx), b>0, an even normalized Schwartz wavefunction. Take b=sqrt(π/2) for Fourier self-duality in the unitary ħ=1 convention. Its physical Wigner function and ambiguity characteristic are explicitly
  W(q,p)=sin(2qp)/[sinh(2bq)sinh(πp/b)],
  χ(u,v)=π sin(uv/2)/[sinh(bv)sinh(πu/(2b))],
with the removable values on the axes understood. For χ use ∫exp(iuq)ψ(q+v/2)ψ(q−v/2)dq; for W use the definition with y integration and exp(−ipy)/(2π). Both follow from the product-to-sum identity for cosh and ∫exp(iωs)/(cosh s+cosh a)ds=2π sin(aω)/[sinh a sinh(πω)]. For the latter, integrate over a 2πi-high rectangle; the simple poles at ±a+iπ give the formula, with limits at aω=0. In particular W(0,0)=1/π.

## Exact Laplace growth in any quadrature

Write c=cosθ,s=sinθ, and Lθ(h)=log E exp(hXθ). The characteristic function of Xθ is χ(tc,ts). Its analytic continuation to t=−ih gives
  exp Lθ(h)=π sin(h²cs/2)/[sin(bhs)sin(πhc/(2b))]  for 0<h<h*,
  h* = min{ 2b/|c|, π/(b|s|) } .
The ratio is interpreted continuously if either c or s vanishes and division by zero in h* is infinity. At the first denominator zero there is no cancellation if the other sine argument has absolute value strictly between zero and π, since the numerator then has that same argument up to sign. In case of a tie the numerator has a simple zero at ±π while the denominator has a double zero. In the axis limits the numerator derivative leaves a nonzero multiple of h. Hence h* is a genuine pole in all cases. The even distribution has finite moments (ψ Schwartz), with Taylor coefficients of χ equal to those moments after the usual powers of i. No singularity is nearer than h*. Tonelli applied to the cosh series yields the stated mgf, diverging at and above the pole. For the self-dual example h*=sqrt(2π)/max(|c|,|s|)≤2sqrt(π). Thus the directional growth is genuinely super-vacuum in all directions, and the lower bound Lθ(h)≥h²/4−C(h+1) is uniform in θ (for h≤2sqrtπ use Lθ≥0). This is stronger than growth in just one open sector.

## Exact nodal geometry and weighted budgets

All zeros are the regular hyperbolae 2qp=nπ, n in the nonzero integers: both axis extensions are strictly positive. Let Γ be their union. On Γ,
  g=|∇W|=2|r|/|sinh(2bq)sinh(πp/b)|, r=(q,p).
A rectangle |r|≤R intersects O(R²) hyperbolae; each intersects along at most a fixed number of monotone arcs of total length O(R). As |qp|≥π/2 on Γ, 1/|q|+1/|p|≤C|r| there. Consequently g≤C(1+|r|)^3 e^{−c_b|r|}. For κ the curvature of a level curve, |κ|≤C/|r| since φ=2qp has constant Hessian and |∇φ|=2|r|. The logarithmic tangential gradient ∂ₛlog g is bounded by C_b(1+|r|) using the two coth factors. Likewise |ΔW|/g≤2|∇log |1/(sinh(2bq)sinh(πp/b))||≤C_b(1+|r|), since Δφ=0 and terms proportional to sinφ vanish on Γ. Thus every polynomially weighted integral of g[(ΔW/g)²+κ²+(∂ₛlog g)²+|r|²+1] is finite. The exact integration-by-parts lower bound E_c≥16N for the global spin-two geometry holds and is strict because there are many non-straight unbounded components.

The example obeys the vacuum Laplace lower order, unbounded regular nodal crossing condition, and finite positive global spin-two excess simultaneously. Those *qualitative* properties cannot alone prove F19. It is separately excluded as an optimizer by the genuine signed Euler argument in EXPONENTIAL_TAIL_EULER_HARMONIC_EDGE_NONSTATIONARITY.md (and its analytic-propagation addendum). What remains essential is to compare the actual signed second-order costs at contact, or to exploit the precise signed tail phase of each remaining candidate; no uniform gap follows from growth and finite energy by themselves.

