# A rate-free exposed edge with continuous spectrum: arbitrary unknown stationary phases as distributions

Private F19 proof. This is a new obstruction for actual ambient extremizers, not the arbitrary-state sharp inequality. Two nonzero endpoint atoms can coexist with ANY finite, arbitrarily large Rajchman spectral remainder on the entire exposed segment, including arbitrary integrable complex densities all the way up to the endpoints. There is no decay-rate or smoothness requirement on that remainder. This differs from the finite-order continuum endpoints of CONTINUOUS_MOVING_SPECTRAL_EDGES_AND_POLYGON_AREA.md, which require no atoms but impose endpoint regularity.

## Theorem

Let a>0 and let µ=c₋δ_{−a}+c₊δ_a+ν on the real segment [−a,a], c₋c₊≠0, where ν is a finite complex Rajchman measure (its Fourier transform tends to zero at both infinities). Then the genuine pure state with Bargmann transform F(z)=∫exp(λz)dµ(λ) cannot be stationary for J/H² in the full single-mode state space. This applies in particular to arbitrary ν=v(λ)dλ with v∈L¹, without a phase, smoothness, endpoint, smallness or strip-mass assumption. Rajchman measures have no atoms, but one may explicitly assume ν({±a})=0 as is done below.

Optional extension: add any compact finite complex measure with Im λ≥δ>0 and −a≤Re λ≤a, of total variation zero on the two vertical lines Re λ=±a. The corresponding remote profiles are still dominated by the edge. More generally the final physical fiber argument works under the exact everywhere-alias independence condition in §4.

## 1. Uniform shape at infinity, without a rate

Write E(z)=c₋ exp(−az)+c₊ exp(az), and S_F(z)=∫∫ exp(λz+bar m bar z−λ bar m)dµ(λ)d bar µ(m) for its Gaussian-divided Wigner field in the lab chart. The signs agree with the physical Wigner signs. On each fixed strip |Re z|≤X, as Im z→+∞,
```
F(z)−E(z)→0,    S_F(z)−S_E(z)→0,
```
uniformly with any fixed number of spatial derivatives. Uniformity uses compact families of continuous spectral weights: a continuous weight times a Rajchman measure is still Rajchman, by approximating the weight uniformly by finite linear combinations of real Fourier characters on the compact segment. Derivatives multiply by bounded spectral polynomials; the parameters x in [−X,X] and any other label in a compact set preserve compactness of the weight family. For S_F expand every term with at least one ν factor, integrate first in that variable, and bound the remaining integral by total variation. The optional interior contribution has the extra exp(−δ Im z) factor if tested on a fixed real strip; the same reasoning covers its mixed terms.

Uniform control farther in Re z is essential. For real labels, as x→+∞ the total TV-integral of the remainder weighted by exp((λ−a)x) tends to zero because it has no atom at a. This holds uniformly in y after ignoring unit complex phases. The same applies at −∞ and in the Wigner double integral, where the diagonal endpoint pair gives a strictly positive leading constant and all other terms are uniformly relatively small (the finite label kernel exp(−λ bar m) is bounded). Therefore all relevant Husimi zeros and Wigner negative ovals lie in a FIXED strip |x|≤X. For the optional interior terms it suffices here to take y≥0, since their imaginary parts only damp the physical amplitudes at positive y, and their restricted TV at either extremal vertical line is zero. Their values at negative y are irrelevant for large positive remote translations on the Gaussian test window. In the exterior strip logarithmic phase derivatives up to fixed order remain bounded: the dominant endpoint term is bounded below relative to exp(a|x|), and all derivatives have the matching absolute bound.

## 2. Recover true oscillatory pieces even when K times the boundary error diverges

Choose K=2πn/a, so E(w+iK)=E(w) exactly. The matched coherent Euler probes β=b+iK (b any fixed complex number) give Wigner integral
```
I_W(K,b)=∫sign S_F(w+iK) e^(iKx) G_b(w)d²w,
G_b(w)=(2π)⁻¹exp(−|w−b|²/2)exp(i Im(b bar w)) F(w−b),
```
and the opposite phase Fourier integral of conjugate(ph F(w+iK)) against a displaced vacuum on the Husimi side. Normalizations or common unit factors do not affect the required equality of their magnitudes.

Choose a window |w|≤D sqrt(log K) with D large to make both test tails o(K⁻²). No relative Fourier convergence rate is needed: on the entire window intersected with |x|≤X, the translated true profiles are C^m-o(1) close to E and S_E, since the minimum physical imaginary coordinate K−D sqrt(log K) tends to +∞. The exact two-atom signed field is, up to a positive factor,
```
cosh(2a(x−x₀))+exp(2a²)cos(2ay+φ).
```
Its negative ovals have period T=π/a, uniform regularity, and exactly two nondegenerate horizontal extrema (x₊,p_j),(x₋,p_j), p_j=p₀+jT, x₊>x₋. On all the relevant periods the true boundary is a uniformly C^m-o(1) normal graph with exactly two nondegenerate extrema (x_{σ,j,K},p_{σ,j,K}), σ=±. The genuine simple Husimi vortices likewise persist with uniform local derivative bounds. Away from the fixed strip, §1 guarantees the signed field is positive and the Husimi phase is regular. Cover complete ovals/vortex cells and enlarge the cutoff constant slightly at its edges, so any incomplete far cells contribute negligibly by the Gaussian weight.

The Husimi integral is O((1+log K)/K²) at each fixed b: excise disks of radius K⁻¹ around the true simple vortices, integrate twice in x on the complement, and use derivative bounds O(1/r), O(1/r²) plus rapid Gaussian summability in the period index. For the true signed ovals, divergence once followed by ordinary nondegenerate boundary stationary phase gives
```
I_W(K,b)=K^(−3/2) Σ_{σ=±,j} d_{σ,j,K} exp(iK x_{σ,j,K}) G_b(x_{σ,j,K}+i p_{σ,j,K})
           +o_b(K^(−3/2)).
```
The coefficients d_{σ,j,K} tend, for each j, to nonzero d_σ as the normal and curvature converge; their moduli are uniformly bounded above and below. The fixed-cell stationary remainders have summable Gaussian-weighted constants because each cell has uniform finite-derivative geometry and G_b and its derivatives decay as a Gaussian times an exponential of |w|. The bulk derivative remainder after the first divergence is O_b(K⁻²) by another divergence. Take as many smooth derivatives as needed in §1; no O(K⁻¹) positional accuracy is being assumed.

Along a single diagonal subsequence, all exp(iK x_{σ,j,K}) converge to some u_{σ,j} of modulus 1. These phases need not be periodic and are not approximated by the fixed-edge phases. Dominated convergence across the Gaussian sample weights gives the limiting scaled Wigner integral. If Euler held, since the Husimi side is o(K⁻³ᐟ²), the following would be required, simultaneously for every complex b on this same subsequence:
```
Σ_{σ=±,j∈Z} d_σ u_{σ,j} G_b(x_σ+i p_j)=0.               (*)
```

## 3. Interpret the forced cancellation as a periodic distribution identity

For t=x+i p_j and z=−b, after removing a common positive scalar depending on b,
```
(2π)e^(|b|²/2)G_b(t)=e^(−|t|²/2−bar t z)F(z+t).
```
This is the magnetic translate D(−t)F(z). The series in (*) thus means the Bargmann transform of the tempered distribution Σ d_σ u_{σ,j} D(−(x_σ+i p_j))f vanishes identically. This transform is injective (one may pair with every spatially/frequency-shifted vacuum, or invert the Schwartz coherent transform). Normal convergence on each compact b follows from Gaussian damping versus finite exponential type; in the physical representation Fourier series with bounded coefficients are understood in distribution sense.

The Bargmann kernel contains exp(sqrt(2)qz), and the position form of the above displacement is
```
D(−(x+i p_j))f(q)=exp(i p_j(sqrt(2)q+x)) f(q+sqrt(2)x).
```
Removing the common factor exp(i p₀ sqrt(2)q) gives
```
f(q+c₊)V₊(q)+f(q+c₋)V₋(q)=0                     (**)
```
as distributions, where c₊=sqrt(2)x₊>c₋=sqrt(2)x₋ (not the earlier endpoint amplitude notation). V₊,V₋ are L-periodic distributions with L=sqrt(2)a. All Fourier coefficients of V_σ have the SAME nonzero modulus |d_σ|: the other factors are the u_{σ,j} and the fixed phases exp(i p_j x_σ). In particular neither distribution can be zero.

## 4. No alias fiber can permit the cancellation

The inverse Bargmann transform of the actual F has spatial wavefunction
```
f(q)=π^(−1/4)e^(−q²/2)∫ exp(sqrt(2)λ q−λ²/2)dµ(λ).
```
Both endpoint atoms give genuine one-sided real-axis leading terms, uniformly irrespective of the complex interior signs: divide the integral by exp(sqrt(2)a|q|) and apply bounded convergence to total variation. At +∞ the limit is c₊ exp(−a²/2)≠0; at −∞ it is c₋ exp(−a²/2)≠0, in the original endpoint-amplitude notation. The optional interior measure vanishes at extremal real projections by its stated hypothesis. Thus f is eventually nonzero at both ends, and for any fixed c₊>c₋ the modulus ratio |f(t+c₊)/f(t+c₋)| tends to 0 as t→+∞ and to infinity as t→−∞. The Gaussian envelopes enforce these opposite limits, not any lower estimate on the Fourier transform of ν.

At each q₀, use (**) also at q+mL and q+nL by periodicity, with m very positive and n very negative. The 2×2 matrix formed by the two smooth coefficient rows (f(q+mL+c₊), f(q+mL+c₋)) and (f(q+nL+c₊), f(q+nL+c₋)) has nonzero determinant at q₀ by the unequal ratios. It is invertible throughout a neighborhood of q₀. Multiplying equations by the inverse smooth matrix is legitimate for distributions, hence V₊=V₋=0 locally. Cover the real line, reaching a contradiction.

This last step in fact needs only that for each q₀ such two alias rows are linearly independent, regardless of the far tail of the interior state. It is distinct from assuming the perturbation did not move the boundary phases: every u_{σ,j} was arbitrary.

## Limitation

The argument does not apply to all nonatomic measures: a singular non-Rajchman remainder can have persistent remote spectral peaks, even though its mean squared transform tends to zero. Nor does it require/establish that every exp-type saturated indicator possesses two endpoint atoms. Without a recurring regular two-oval geometry or corresponding nonzero limiting profiles, (*) is not available. This is another actual-Euler exclusion, not a universal F19 inequality.