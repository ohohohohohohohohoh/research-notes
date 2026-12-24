# Moving two-coherent edges: continuous spectra, removable rational denominators, polygonal area measures

Private F19 mathematical working note, 23 December 2026. This is an ambient-nonstationarity theorem, not a proof of J≤H² or a counterexample. The antecedents HUSIMI_VORTEX_VERSUS_WIGNER_EDGE_NONSTATIONARITY.md and NONZERO_HUSIMI_VORTEX_REMOVES_EDGE_NONCANCELLATION.md supplied the coherent Euler kernel and the fixed periodic-edge stationary-phase/vortex calculation. The new inputs are a logarithmically drifting balance point, an order-1/K fit by *honest* coherent states, a physical Dirac-comb noncancellation test, and convex-polygon area spectra.

## 1. Two types of inputs

Rotate/translate active labels so an exposed pair is λ₋=−a, λ₊=a, a>0, other discrete labels strictly in Im λ>0. The following states cannot be ambient stationary points of J/H²:

(A) F(z)=∫₋ₐᵃ v(λ)e^(λz)dλ, optionally plus ∫e^(λz)dµ(λ) for a finite complex measure with compact support in Im λ≥δ>0. Suppose v is complex C^(M+3), its endpoint orders of vanishing mⱼ are finite, and M=max(m₊,m₋). No endpoint atoms, no fixed signs, and no unique projected maximum elsewhere in the support are needed. Finite extra interior derivative-atoms or polynomial-exponential terms also give exponentially small local errors.

(B) F is an entire function of the form Σ e^(λⱼ z)Pⱼ(z)/Q(z), finitely many labels, where Pⱼ, Q are polynomials and all singularities are removable in the SUM. Discard inactive labels. Assume one exposed edge has exactly two active labels (in particular two distinct active sites suffice in the segment case). No restriction on relative degrees, location of the removable poles, or other extremal projections is needed. The function is of exponential type and defines an honest finite-H quantum state. This includes entire amplitudes obtained from compact planar polygonal area distributions as described in §7.

Bulk/edge formulas in the following use the lab coordinate with Gaussian factor e^(−|z|²/2) in the integrals. We may freely multiply translated local profiles by nonzero complex scalars since only sign(W) or a unit phase (at most one common scalar) is used.

## 2. Balanced center and the second-order actual coherent surrogate

In (A) put nⱼ=mⱼ+1 and write j for endpoint sign ±. Along large Im Z, endpoint integration by parts through M+3 yields
```
F(Z)= Σ_{j=±} Dⱼ e^(λⱼZ) Z^(−nⱼ)[1+Eⱼ/Z+O(|Z|⁻²)]
       + O( exp(a|Re Z|)/|Z|^(M+3))   + gapped terms,
Dⱼ= j (−1)^mⱼ v^(mⱼ)(λⱼ) ≠0,
Eⱼ=−v^(mⱼ+1)(λⱼ)/v^(mⱼ)(λⱼ).
```
The O terms may be taken with uniform bounded coefficients; the last remainder follows from the L¹ norm of the (M+3)rd derivative. In (B), expand the two endpoint rational functions at infinity; the same display holds without the last remainder, now nⱼ=deg Q−deg Pⱼ may be zero or negative. Nonedge terms have polynomial growth times exp(−δ Im Z+O(|Re Z|)). The exact denominators are used only near distant centers, not near their removable poles.

Let K=2πj/a, j→∞, and
```
X=(n₊−n₋)log(K)/(2a),   A_K=X+iK,    ρ_K=K^((n₊+n₋)/2).
```
This makes ρ_K exp(λⱼX) K^(−nⱼ)=1 at both endpoints. Uniformly on |w|≤D sqrt(log K), for each fixed D, the normalized translated F_K(w)=ρ_K F(A_K+w) equals
```
E_K(w):=Σ_{j=±} cⱼ,K exp(Λⱼ,K w)   plus O_D(K^(−2+o(1))),
Λⱼ,K=λⱼ−nⱼ/(iK),  cⱼ,K=Dⱼ i^(−nⱼ)[1+(Eⱼ−nⱼX)/(iK)].
```
Indeed expand the rational powers of iK+X+w, absorb the linear w correction into the shifted exponent and its constant into cⱼ,K. For (A) the normalized IBP remainder is O(K^(max nⱼ−(M+3))+o(1))=O(K^(−2+o(1))). For both types |exp(O(|w|))|=K^o(1). The same estimates for any fixed number of derivatives in w follow by using a slightly larger disk and Cauchy bounds.

The lab Wigner sign equals that of
```
S_F(s)=∫exp(−|u|²) F(s+u)overline{F(s−u)}d²u/π.
```
Consequently the normalized true S profile and the signed field of E_K also differ by O_D(K^(−2+o(1))) in any fixed C^m norm on these disks. In (A) without interior components, the full bound needed outside the Gaussian cutoff is K^C exp(C|u|+C|w|) for the normalized translated F. With gapped compact interior components the same bound holds since exp(−K Im λ)≤1 for all labels. In (B), outside fixed neighborhoods of Q's finitely many roots the same bound with a polynomial factor follows directly from its representation; inside those neighborhoods use the genuine entire F, locally bounded, and |u|≈K if they are visited. Choose the u cutoff D' sqrt(log K) independent of K and sufficiently large to absorb all K powers. Derivatives follow either by using translates or Cauchy on the independently complexified variables. Thus the comparison is to a *genuine* two-coherent Wigner field through first order, not an arbitrary perturbed jump mask.

## 3. Euler probes in the rotated moving frame

Use the coherent probe β=A_K+b, b any fixed complex number, and z=A_K+w. In the Bargmann convention of the preceding edge notes its cross Wigner integrand becomes
```
e^{i(K Re w−X Im w)} G_b(w),     G_b(w)=(2π)⁻¹ exp(−|w−b|²/2)exp(i Im(b bar w)) F(w−b).
```
Global scalar phases do not affect the Euler magnitude equality. The corresponding Husimi integrand is the opposite high-frequency phase against the conjugate local F phase and a smooth displaced vacuum Gaussian g_b. Write Λ midpoint subtraction and real-axis rotation in the exact E_K pair: `S_{exp(cu)E}(w)=exp(2Re(cw)−|c|²) S_E(w−bar c)`. Rotate by angle α_K=arg(Λ₊,K−Λ₋,K)=O(1/K) so the residual labels are ±a_K, with a_K=a+O(K⁻²), and absorb the transverse translation O(1/K). In the rotated variables x,y the carrier has components
```
L_K=K cos α_K+X sin α_K=K+O(log K/K),
τ_K=K sin α_K−X cos α_K= (n₊−n₋)/(2a)−X+o(1).
```
The fixed Gaussian test envelope, including F(w−b) on the Wigner side, converges in every Gaussian-weighted smooth seminorm locally needed for periodization to the corresponding G_b. The factor exp(iτ_K y) can be retained separately; its derivatives incur at most powers of log K. The magnitude of τ_K mod 2a_K will matter.

The exact E_K signed field, after dropping a positive factor, has form
```
cosh(2a_K(x−x₀,K)) + exp(2a_K²) cos(2a_K y+φ_K).
```
Its separated smooth negative ovals have vertical period T_K=π/a_K. The x-extremal points of each oval are (x₊,K,pⱼ,K),(x₋,K,pⱼ,K), with x₊,K−x₋,K>0, pⱼ,K=p₀,K+jT_K; on a consistent period branch all converge to limits x₊,x₋ and p₀+jπ/a. Both extremities have equal nonzero absolute curvature. The simple zeros of E_K itself form one vertical progression with common x-coordinate, spacing T_K. The underlying limiting trigonometric fields are nondegenerate, so all curvature/transversality and fixed-derivative bounds are uniform on each translated period.

## 4. Unequal endpoint orders: actual differing edge magnitudes

A replacement of both masks by the E_K masks costs O(K^(−2+o(1))) in the two tested integrals on a Gaussian window: for the sign this follows from uniformly transverse ovals inside the bounded x strip; for the phase use the local integrability of the reciprocal distance to each simple zero. Each large window contains at most O(sqrt(log K)) periods. Outside a sufficiently large D sqrt(log K) disk the Gaussian weights give O(K^(−N)) for any prescribed N at fixed b, regardless of the original unknown sign and phase.

As in the fixed-edge proof, removing disks of radius K⁻¹ at the phase vortices and integrating twice in x bounds the true Husimi side by O(K^(−2+o(1)))=o(K^(−3/2)). For the signed ovals, one divergence integration and ordinary nondegenerate stationary phase on each curve give
```
I_W = K^(−3/2) Σ_± d_±,K exp(i L_K x_±,K) A_±,K(b)
       +o(K^(−3/2)),       |d₊,K|=|d₋,K|→d>0.
```
Background smooth transforms decay rapidly, and all stationary expansions have Gaussian summability over the periods. We use x as the high-frequency phase and absorb the exp(i τ_K y) into the smooth boundary test. Fixed-derivative errors grow at most polylogarithmically, giving the stated little-o. Up to common unit phases, for any subsequence τ_K mod 2a_K→τ the coefficient limits are
```
A_x(b)=Σ_{j∈Z} exp(iτ p_j) G_b(x+i p_j),  x=x₊ or x₋,   p_j=p₀+jπ/a.
```
Indeed adding 2a_K times an integer to the transverse frequency multiplies all its stationary point weights by the SAME phase. When n₊≠n₋, τ_K is a constant plus a nonzero multiple of log j plus o(1), unbounded with step tending to zero, so ANY residue τ mod 2a is attainable. Replacing a by a_K in that modular statement costs o(1), since |τ_K|=O(log K) and |a_K−a|=O(K⁻²).

Here is a noncancellation principle requiring no other supporting atom and no phase sign of the interior. Set t_j=x+i p_j. As an entire function of z=−b, the coefficient after removing a common Gaussian is
```
e^{|b|²/2} (2π) A_x(b) = Σ_j e^{iτ p_j} e^(−|t_j|²/2−bar t_j z) F(z+t_j).
```
This is the distributional Bargmann transform of Σ_j e^{iτp_j}D(−t_j)f. The series converges normally in z; the distributional identity follows by Gaussian pairing or Fourier series on Schwartz tests. In the convention Bf(z) contains exp(sqrt(2)qz), a spatial displacement q₀ with phase exp(ip₀(q−q₀/2)) has label (q₀−ip₀)/sqrt(2). Thus the above sum is, up to fixed nonzero factors, a spatial Dirac comb in q:
```
Σ_j exp[i p_j(τ+x+sqrt(2)q)] f(q+sqrt(2)x).
```
Poisson summation puts its support on q=(−τ−x+2a k)/sqrt(2), k∈Z, and the magnitudes of the delta coefficients are a common positive constant times |f((x−τ+2a k)/sqrt(2))|. The f arising from any exponential-type F here is Schwartz (Gaussian-weighted amplitude synthesis and derivatives). By choosing the attainable τ one may ensure the comb at x=x₊ is not zero: otherwise f would vanish on all real positions.

If for all complex b the two magnitudes |A_x₊(b)| and |A_x₋(b)| were equal, the entire functions after removal of the common Gaussian would be proportional by a unit scalar, by the open mapping theorem. The underlying combs would be proportional by injectivity of the distributional Bargmann transform (already follows by testing all displaced Gaussian windows). If (x₊−x₋)/(2a) is not an integer, their lattice supports are disjoint. If it is a nonzero integer, comparing delta coefficients of equal magnitude on the common lattice forces the magnitude samples of f to be periodic with a nonzero integer step: indeed at fixed q the arguments differ by sqrt(2)(x₊−x₋), which is a nonzero integer multiple of the physical lattice spacing sqrt(2)a. Since f tends to zero at ±∞, both combs would be zero. Both alternatives contradict the nonzero sample. Therefore for at least one fixed complex b the limiting magnitudes differ, and the Wigner side has a positive multiple of K⁻³ᐟ² on this subsequence, contradicting the Husimi bound.

## 5. Equal endpoint orders: the vortex removes even an exactly blind sample lattice

When n₊=n₋=n, choose X=0. Both labels shift by the same purely imaginary amount i n/K. After the harmless common shift the pair has fixed real spacing and no transverse carrier growth. All its extremal coordinates and its vortex coordinates have expansions (constant)+(constant)/K+O(K⁻²) modulo their EXACT period π/a. These coefficients are independent of period number because both coefficients cⱼ,K have fixed first-order expansions and the label difference is constant. This permits an expansion accurate to o(K⁻²), rather than the coarse sign L¹ replacement bound alone.

Here are details to avoid using O(K⁻²) mask errors at a K⁻² comparison. For |w|≤D sqrt(log K) the TRUE normalized signed field is C^m-close to that of the exact pair by O(K^(−2+o(1))) for fixed m as large as needed. Near each uniformly regular pair oval the true boundary is therefore a unique smooth normal graph with that same C^m error, by the implicit function theorem on finitely many uniform chart templates. No new ovals or pieces arise off the tubular neighborhoods since the pair is uniformly separated from zero there (discard a harmless positive common exponential factor with derivatives 1+o(1) on the window). Actual extremal points are nondegenerate and differ from the pair positions by O(K^(−2+o(1))); an analogous argument/Rouché gives one simple true vortex near each E_K zero with this location accuracy. All estimates are uniform across the O(sqrt(log K)) relevant periods. Choose the window of entire ovals/vortices with a Gaussian tail of arbitrarily high polynomial order; omitting the boundary periods instead is harmless by choosing a larger cutoff before applying the local estimates.

For the Wigner integral, apply stationary phase on the TRUE curves with the same two stationary points per period. The term from a smooth bulk remainder after one divergence can be taken to O(K^(−5/2+o(1))) by repeating divergence twice, since all true boundaries have uniform nondegenerate projected extrema. The order-1/K shifts of their x positions alter exp(iKx) by a constant unit phase independent of period; the residual position errors O(K^(−2+o(1))) alter it by O(K^(−1+o(1))). Boundaries, weights and curvatures differ from their limiting values by O(K^(−1+o(1))). Thus for each fixed b
```
I_W = K^(−3/2)[ C₊(b) exp(iKx₊) + C₋(b) exp(iKx₋) ] + o(K⁻²).
```
The coefficient C± may be zero; no assumption about other exposed labels is needed.

On the Husimi side each TRUE vortex contributes the usual K⁻² Fourier coefficient of a unit-charge phase, multiplied by its local Gaussian weight and the phase of its first derivative. This follows directly by writing the phase as exp(−i arg(w−v)) times a smooth unit factor. For precise uniformity: partition the simple-vortex cells using common fixed-radius cutoffs. Subtract the constant-amplitude homogeneous vortex contribution. The resulting functions have L¹ second x derivative (near the zero the residual is O(r) with second derivative O(1/r)); after centering at their true roots, for fixed cells these second derivatives converge in L¹ to their limiting ones by dominated convergence. For all cells the derivative bounds have an absolutely summable Gaussian weight, after ignoring cells beyond the large window by smooth cutoff. Riemann–Lebesgue for the limiting derivatives plus this L¹ convergence gives o(K⁻²) in the aggregate. Off the vortex disks use the same integrable-second-derivative argument (or a third integration by parts away from the roots). The Fourier coefficient of a simple homogeneous vortex with smooth radial cutoff equal to one near 0 is nonzero at K⁻²; e.g. compare exp(−r)exp(−iθ) using the usual Laplace–Bessel integral. This is the calculation in NONZERO_HUSIMI_VORTEX_REMOVES_EDGE_NONCANCELLATION.md. The order-1/K root shift is uniform in the period coordinate and contributes only a common limiting phase; later errors are o(1) in the oscillatory factor. Limiting derivative phase alternates sign on successive periods (the two real exponents ±a acquire the same minus sign at displacement iπ/a). Hence the true Husimi coefficient is, up to fixed nonzero factors and a unit oscillatory phase,
```
K⁻² Σ_j (−1)^j exp(−p'_j²/2) exp(i b p'_j) + o(K⁻²)
```
for real b, p'_j=p'_0+jπ/a the vortex progression. Select b=a (or −a if the conjugate coordinate is used). Then all summands have the same complex phase and the coefficient is nonzero.

At this fixed probe the bracket on the Wigner side is a finite trigonometric sequence in the integer j of K=2πj/a. If it is not identically zero, compact recurrence supplies a subsequence bounded away from zero; then K⁻³ᐟ² contradicts K⁻². If it vanishes identically (including exact aliasing), the true Wigner side is o(K⁻²), again contradicting the nonzero true Husimi vortex coefficient. This proves the equal-order case.

## 6. Easier check for a measure supported ONLY on the real segment

One can skip §5 and the comb in this case, at both equal and unequal orders, using a single unequal-magnitude test. The coefficient A_x(b) for real b is proportional to
```
exp(−(x−b)²/2) ∫₋ₐᵃ v(λ) exp(λ(x−b)) Θ(λ−b+τ)dλ,
Θ(u)=Σ_j exp(−p_j²/2)exp(i u p_j).
```
Select b_m=−a+τ+2am. Then Θ(−a−b_m+τ) is the positive sum Θ(0) times a unit common phase. The endpoint Laplace asymptotic as m→∞ uses the FIRST NONZERO endpoint Taylor coefficient of v at −a, so even with m₋>0 it is a nonzero constant times exp(−a(x−b_m)) b_m^(−m₋−1). Thus |A_x₊(b_m)/A_x₋(b_m)| grows like const·exp(b_m(x₊−x₋)), and one sufficiently large b_m, fixed before K→∞, suffices.

## 7. Consequence for two-dimensional continuous carrier measures

Let D be a bounded nondegenerate convex polygon with consecutive collinear edges merged. Cauchy–Green gives
```
∫_D exp(λz)dArea(λ)=(2i)⁻¹ ∮_{∂D} bar λ exp(λz)dλ.
```
On each oriented side bar λ is affine in λ, of local derivative s_j=overline{v_{j+1}−v_j}/(v_{j+1}−v_j). Integration by parts around all sides cancels the first endpoint terms by continuity of bar λ. The remaining second endpoint terms give z⁻² times a sum of exp(v_j z) with coefficient proportional to the difference of the two adjacent slopes. This difference is nonzero at every true corner. Thus every side supplies two active labels and the theorem excludes the resulting pure state as an ambient maximizer, irrespective of a second projection tie.

For polynomial density p(λ,bar λ), take a polynomial antiderivative in bar λ, then apply the same Cauchy–Green formula. Its restriction to each side is a polynomial in λ. Finite integrations by parts express F as z^(−D₀) Σ e^(v_j z)P_j(z), with all apparent poles removable since the original integral is entire. Remove identically canceled vertices. The active sites are in strictly convex position as a subset of the original true vertices: with ≥2 active sites, an exposed edge has exactly two, so (B) applies. A sole active site instead reduces by removability to an exponential times a polynomial, which is OUTSIDE the moving-pair theorem. After a displacement, nonmonomial polynomials are separately covered by ALL_NONMONOMIAL_POLYNOMIALS_AMBIENT_NONSTATIONARITY.md and ARBITRARY_ROOT_PHASE_CAUCHY_HOLONOMIC_EQUATION.md. Nonvacuum number states lie strictly below 1; this excludes them as global maximizers, not as stationary points. Zero total transform is not a state. No density/approximation argument is asserted for arbitrary complex measures, smooth strictly curved domains or fractal indicator supports. A dense class of nonstationary states alone does not exclude a limiting optimizer.