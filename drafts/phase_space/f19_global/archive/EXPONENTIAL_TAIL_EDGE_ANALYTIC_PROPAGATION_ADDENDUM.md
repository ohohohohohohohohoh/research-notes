# Analytic propagation removes all Fourier-edge restrictions

Local F19 proof addendum, 23 December 2026. Read with EXPONENTIAL_TAIL_EULER_HARMONIC_EDGE_NONSTATIONARITY.md (base proof, especially §§3–5). The change is substantial: the real-axis Fourier transform of the derivative of the edge profile can have arbitrary zeros, arbitrarily deep dips, or rapidly varying phase.

## Stronger theorem

The stationary exclusion holds if f is nonzero Schwartz, f and f′ have some exponential absolute upper tail as x→−∞, and, as x→+∞, for a,δ>0 and C≠0,
```
f(x)=Ce^(−a x)+O(e^(−(a+δ)x)).
```
No condition elsewhere on hat f or on the zeros, lower bound, or phase of hat k′ is needed. For a *hypothetical F19 optimizer*, the separate established exponential coherent-amplitude moment already implies Schwartz regularity and exponential left tails for f and f′ in every rotated frame. Hence the mere presence of such a gapped one-sided asymptote in any rotated frame, allowing a linear carrier by modulation, rules out ambient optimality. This does not cover arbitrary decay with a finite moment abscissa: oscillatory multi-edge, stretched-exponential correction, and non-gapped tails remain open.

## Preparations

Write k=e^(ax)f. The differentiability estimate needed at +∞ follows from Schwartz regularity and the stated pointwise remainder, without an extra differentiability assumption on the remainder term. More precisely, let v=f−Ce^(−ax). For any fixed N≥2, v^(N) is bounded on [1,∞). Taylor's formula at x using sample nodes x+j h, j=0,…,N−1, and a fixed polynomial-exact finite-difference stencil for the first derivative gives
```
|v′(x)| ≤ C_N [ h^(−1)e^(−(a+δ)x)+h^(N−1) ].
```
Take h=e^(−(a+δ)x/N), then choose N so large that the resulting exponent (a+δ)(1−1/N) exceeds a+δ/2. Thus k′=O(e^(−δ x/2)) at +∞. At −∞, the exponential bounds on f and f′ show k′=O(e^((a+δ_−)x)) for some δ_−>0. The Fourier transform χ(s)=∫k′(x)e^(−isx)dx extends bounded holomorphically to an open horizontal strip containing the closed segment of imaginary heights [−a,0], with some uniform positive margin. Normalizing by any large constant gives sup norm ≤1 on a slightly smaller such strip. Direct integration by parts gives
```
χ(s−ia)=(a+is)hat f(s)    for every real s;     χ(0)=C.
```
The Fourier transform of f is analytic near the entire real line by its two-sided exponential tails, hence nonzero to some finite order at zero.

As in the base proof, the exact integral defining the physical Wigner sign gives, uniformly for p≠0,
```
πp e^(2aq) W_f(q,p) = E_q(p)+O(e^(−η q)),
E_q(p)=Re[i e^(−2iqp) C overline{χ(2p)}],
```
for some η>0. Globally χ can vanish; since χ(0)≠0 its real zeros are discrete. At other points write E_q(p)=|Cχ(2p)| sin(2qp−θ(p)), with a measurable choice θ and the smooth branch θ(0)=0 locally. Only sin or integer multiples of θ enter.

## Quantitative sign replacement against a band-limited test

Select hat h smooth with compact support near zero and equal to 1 on a smaller neighborhood. W(f,h) is Schwartz. Restrict to |x|,|p|≤R^ν, e.g. ν=1/10, q=R/2+x; the discarded portions contribute O_N(R^(−N)) for every N. Fix r=R^(−1/3). Cover this p range by O(1+R^ν/r) cells of radius r about real p₀. Choose D>0 fixed sufficiently large that for p in the cell, 2p−supp(hat h) lies inside [2p₀−D,2p₀+D].

If sup_{|s−2p₀|≤D}|hat f(s)|≤e^(−R^(1/3)), the exact momentum representation of W(f,h) bounds its absolute value uniformly on that cell by const·||hat h||₁ exp(−R^(1/3)). This follows by Fourier-transforming the factors in its definition: only frequencies s=2p−k, k∈supp hat h, occur in the f factor. Even a totally incorrect sign in this cell costs a superpolynomially small amount after integration over the restricted x,p box.

Otherwise, choose s in this interval with |χ(s−ia)|≥a exp(−R^(1/3)). Define g(z)=overline{χ(2 bar z)}. On a fixed strip that includes the horizontal band from imaginary part 0 through a/2 with margin, g is bounded independently of p₀. At z₁=(s+ia)/2 the modulus of g is ≥a exp(−R^(1/3)). We claim
```
sup_{|z−(p₀+ir)|≤r/4}|g(z)| ≥ exp(−C R^(1/3) log R).
```
Here and below constants are independent of the cell, x and R. For details, fix a disk radius ρ>0 much smaller than the strip margin; normalize sup|g|≤1. A chain of uniformly bounded length takes centers from p₀+ir to z₁ inside the band; successive centers are at distance at most ρ/4 and their disks of radius 2ρ stay in the analytic strip. From three circles, if sup on the disk of radius ρ/2 about one center is m≤1, the supremum on the next center's disk of radius ρ/2 is at most m^θ₀ for some fixed θ₀>0 (that disk is inside radius 3ρ/4 about the old center, and outer radius is 2ρ). Therefore the initial fixed disk's log supremum is at least −C R^(1/3) by the lower bound at z₁. Apply three circles once more at its center with radii r/4, ρ/2 and 2ρ; the interpolation exponent multiplying the small disk's log supremum is log(4)/log(8ρ/r). This proves the claim after restoring normalization.

The real function E_q has the analytic extension within a narrow fixed strip around the axis
```
E_q(z)=(i/2)[e^(−2iqz) C g(z)−e^(2iqz) overline C χ(2z)].
```
The previous claim gives z* with 3r/4≤Im z*≤5r/4 and |z*−p₀|≤5r/4. Here the first summand has modulus ≥exp(cRr−C R^(1/3)log R), while the second is O(exp(−cRr)). For sufficiently large R this guarantees |E_q(z*)|≥1. On the disk |z−p₀|≤30r we also have sup |E_q(z)|≤exp(CRr). These assertions are uniform since q∈[R/3,2R/3] and the narrow disk lies in both analytic strips.

Let L be Lebesgue length of {p in this cell : |E_q(p)|≤e^(−c₁R)}, choosing c₁>0 smaller than the uniform exponent in the Wigner approximation. If L=0 there is nothing to prove. Otherwise choose N successively separated real nodes in that sublevel set at mutual distance ≥L/(4N); greedily removing intervals of radius L/(4N) leaves positive measure until all N are selected. The Lagrange interpolation formula at z*, with Cauchy integral remainder on |z−p₀|=30r, implies
```
1 ≤ N e^(−c₁R) (C r N/L)^(N−1) + C exp(CRr) (3/29)^N .
```
Indeed the node-value interpolation factors each have numerator ≤3r and denominator ≥L/(4N); every corresponding denominator inside the Cauchy remainder is ≥29r. Take N to be the ceiling of K Rr for large fixed K to make the last term ≤1/2. The first term then gives
```
L ≤ C r N exp(−c R/(Rr)) ≤ r·poly(R) exp(−c R^(1/3)).
```
Polynomially many cells and an x-interval of polynomial length do not affect the conclusion. On all other points the discrepancy between E_q and the physical signed carrier cannot reverse its sign. This proves superpolynomially small replacement cost for any bandlimited test of the prescribed kind, WITHOUT dividing by |χ| or requiring monotonicity of the real carrier phase.

## Finish and scope

The square-wave and partial Fourier identity of base §§4–5 still apply. Abel means converge off zeros of the real analytic E_q, which are isolated unless E_q vanishes identically as a function of real p. The latter can occur for at most one value of q: it would impose the reflection identity e^(−4iqp) C g(p)=overline C χ(2p) for all real p near 0 where χ≠0, determining q uniquely. Such a q imposes just one x slice of measure zero. Alternatively, for fixed p outside the discrete zeros, sine vanishes only on discrete x. Smoothness of θ is only used for |k/c|≤|k|/2 with k in supp(hat h), so choosing this fixed support sufficiently small keeps all arguments in the nonvanishing neighborhood of zero. The signed multiplier B(k), positivity of its leading Taylor coefficient after division by hat f^(l)(0), and its nonzero order R^(−l−1) follow unchanged. Meanwhile the true Husimi Euler side is constant up to every algebraic order by the same explicit vacuum test as before. The contradiction now holds under the simpler theorem above.

For pure states at a hypothetical maximizer, the known H-moment ∫|A_f(Q,P)|e^(τ sqrt(Q²+P²))dQdP<∞ gives all the asserted ambient smoothness: from the Gaussian coherent-state synthesis formula any spatial derivative multiplies the phase-space integrand by a fixed-degree polynomial in (x−Q,P) times the translated Gaussian. Absorb that polynomial into the Gaussian and a fraction of the exponential moment to bound |f^(n)(x)|≤C_n e^(−τ'|x|) for some τ'>0; apply also in a rotated frame. Therefore no supplementary regularity assumption for the left tail is needed beyond established extremality.