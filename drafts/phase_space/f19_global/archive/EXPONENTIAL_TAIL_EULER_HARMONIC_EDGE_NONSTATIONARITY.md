# Euler nonstationarity for a class of smooth single-exponential tails

Private F19 working proof, 23 December 2026. This excludes an infinite-stellar family from realizing the *global stationary extremum*. It does not prove J≤H² for that family, the sharp inequality for every state, or a uniform bound on arbitrary finite-boundary tail profiles.

## 1. Precise hypotheses and conventions

Let a>0, f a nonzero one-dimensional Schwartz wavefunction, k(x)=e^(a x) f(x). Assume k is continuously differentiable, k(−∞)=0, k(+∞)=C≠0, and |k′(x)|≤A e^(−η|x|) on both half-lines for some A,η>0. In particular k is bounded and k(x)−C decays exponentially at +∞. Impose in addition:
- The Fourier transform χ(s)=hat{k′}(s) has no real zero, and |χ(s)|≥a₀ exp(−A₀(1+|s|)^d), where a₀,A₀,d>0.
- The continuous real phase θ(p)=arg(C·overline{χ(2p)}), choosing θ(0)=0 (since χ(0)=C), has polynomially bounded first derivative on the real line. It is smooth near zero by analyticity of χ in a strip.
- hat f has a finite order l≥0 at zero. This holds automatically if f has two-sided exponential L¹ tails, because hat f is analytic in a strip and not identically zero. One can simply assume this finite-order condition without the strip.

Use hat f(s)=∫e^(−isx)f(x)dx, W(f,h)(q,p)=(2π)⁻¹∫f(q+y/2)overline{h(q−y/2)}e^(−ipy)dy and position vacuum π^(−1/4)e^(−x²/2). The norm H is normalized by H(vacuum)=1. A real position displacement by R corresponds to physical translation D_R h(x)=h(x−R). The actual global-max Euler identity reads
```
∫ σ(q,p) W(f,g)(q,p) dqdp = S H(f) overline{ℓ_f(g)},
σ=sgn W_f,   ℓ_f(g)=∫ A_g overline{A_f}/|A_f| dQdP/(4π).
```
Here A_f is the unit-normalized coherent-state amplitude and the complex Euler identity follows by testing both g and ig. At any actual global extremum the linear cusp contribution from a set W_f=0 vanishes in every direction (compare both signs of the variation); a priori smoothness of σ is not required.

**Theorem:** no f satisfying these hypotheses obeys this Euler identity for any scalar S H(f). Consequently it is not an attained ambient F19 maximizer. The obstruction comes from the first unresolved harmonic orders, not from charging the tail according to its magnitude alone.

## 2. Physical mask and its error

For q>0 perform the substitution u=q−y/2 in W_f, then integrate by parts in u. The differentiated product is k(2q−u)overline{k′(u)}−k′(2q−u)overline{k(u)}. The reflected second integral is the conjugate of the first after its modulation. The boundary terms vanish because k tends to zero at −∞. Thus, uniformly in all p≠0,
```
πp e^(2aq) W_f(q,p)
 = Re[i e^(−2ipq) C overline{χ(2p)}] + O(e^(−η' q))
 = |Cχ(2p)| sin(2qp−θ(p)) + O(e^(−η' q)).
```
Indeed split the first integral at u=q: on u≤q replace k(2q−u) by C with O(e^(−η q)) error times ||k′||₁, and on u>q use the exponentially small k′ tail and boundedness of k. Any smaller positive η′ suffices.

Fix an arbitrary Schwartz test h; then W(f,h) is Schwartz in both variables. For R→∞ put q=R/2+x, and let ν>0 satisfy 2ν<1, dν<1, and ν times the polynomial growth exponent of |θ′| is <1. The replacement
```
σ(R/2+x,p)  ↦  sgn(p) sgn sin((R+2x)p−θ(p))
```
costs O_N(R^(−N)) for every N in the integral against e^(iRp)W(f,h)(x,p). Outside the box |x|,|p|≤R^ν this follows from Schwartz decay. Inside, the error relative to |Cχ(2p)| is exponentially small in R, and p→(R+2x)p−θ(p) has derivative between R/2 and 2R for large R. Sign discrepancies can only occur where the absolute sine is exponentially small. For each x that subset has length O((1+R^ν)e^(−cR)); integrating the bounded test on the box gives the assertion. The single line p=0 plays no measure-theoretic role in this replacement, but is decisive to the later distributional Fourier asymptotic.

## 3. The Husimi derivative is constant to every algebraic order

The spatial functions e^(aR)f(R+y) converge to C e^(−ay) in all Gaussian-window tests. For |Q|,|P|≤R^ν, their coherent amplitudes differ in modulus as complex numbers (phases not discarded) by O(exp(−cR+O(R^ν))). To see this, on y≥−R/2 use |k(R+y)−C|≤const exp(−ηR/2) and integrate exp(−ay) against the absolute translated vacuum Gaussian; the other half-line is Gaussian-small since k is bounded and |Q|≤R^ν. The limiting amplitude magnitude is const exp(−aQ−P²/2), so the *relative* error, hence the unimodular-phase error, remains exponentially small since 2ν<1. For Schwartz h the coherent amplitude outside the box has L¹ tails faster than every power. Weyl invariance of H and the exact unit-phase covariance in ℓ give
```
ℓ_f(D_R h)=ℓ_{Ce^(−a·)}(h)+O_N(R^(−N))     for every N.
```
There is no R-dependent phase convention in a pure real position translation D_R. Gaussian integration with the vacuum chart gives
```
ℓ_{Ce^(−a·)}(h) = (overline C/|C|) e^(−a²/2)/(2π^(1/4)) ∫ h(x)dx.
```

## 4. All nonresonant harmonics recombine into one positive-weight Fourier multiplier

Exactly W(f,D_R h)(R/2+x,p)=e^(iRp)W(f,h)(x,p). For a bandlimited Schwartz h with hat h smooth and compactly supported near zero, apply the square-wave series sgn sin t=(4/π)Σ_{n≥1 odd} sin(nt)/n to the main term in §2. First multiply the nth term by r^n, 0<r<1, then let r↑1; this Poisson convolution is uniformly bounded and converges almost everywhere. The exact x-integral at the positive and negative nth harmonics is
```
∫e^(±2inpx)W(f,h)(x,p)dx
 = (2π)⁻¹ hat f((1∓n)p) overline{hat h((1±n)p)}.
```
The negative n=1 carrier is the only resonant term: it has no dependence on R and contributes
```
L₀(h)=overline{hat h(0)}(2π²)⁻¹ ∫ d(k/2)hat f(k)dk,
d(p)=i sgn(p) e^(iθ(p)).
```
Consequently a necessary scalar identity from the leading Euler order is
```
S H(f)e^(−a²/2) = π^(−7/4) |∫ d(k/2)hat f(k)dk|.
```
For m=1 in the example below the integral vanishes, since d is odd imaginary while hat f is real even. This quick even-derivative argument does not apply for m>1.

For all other signed harmonics put c=1±n, hence c runs over the nonzero even integers. Change variables k=cp (taking proper account of sign and absolute Jacobian). The entire nonresonant contribution is exactly
```
1/(iπ²) ∫ e^(iRk) sgn(k) overline{hat h(k)} B(k) dk,
B(k)= Σ_{c∈2Z, c≠0} exp(−i(c−1)θ(k/c)) hat f((2/c−1)k) / [c(c−1)].
```
Every weight 1/[c(c−1)] is positive. The weights sum to 1 by pairing c=±2j and telescoping Σ_{j≥1}2/(4j²−1)=1. The Abel limit after substitution is justified by absolute summability of these weights and compact k support of hat h; θ is real. On a compact neighborhood of zero every derivative of the summands, before its weight, is uniformly bounded across c: |c−1| times the jth derivative of θ(k/c) is O(|c|^(1−j)) for j≥1, and |2/c−1|≤2. Thus B is smooth near zero.

## 5. Nonzero algebraic edge defect

If hat f has zero of exact order l≥0 at 0, the leading Taylor coefficient of B is
```
B^(l)(0)=hat f^(l)(0) Σ_{c even, c≠0} (2/c−1)^l/[c(c−1)] ≠ 0.
```
Indeed θ(0)=0, and all terms 2/c−1 are nonpositive with, for example, c=−2 strictly negative. Thus the weighted moment has sign (−1)^l. For l=0 the sum is 1. Choose hat h equal to 1 in a neighborhood of 0 and with sufficiently small smooth compact support. Integrating by parts separately on both half-lines in k gives
```
∫e^(iRk)sgn(k) overline{hat h(k)}B(k)dk
 = 2 (−1)^(l+1) B^(l)(0)/(iR)^(l+1) + O(R^(−l−2)).
```
For l=0 the signed Euler integral thus contains the actual correction +(2/π²R)hat f(0) overline{hat h(0)}, equivalently +(4/πR)∫W(f,h)(x,0)dx. For every finite l the nonzero correction contradicts §3, whose constant term is the only term to any algebraic order. If the constants L₀ and S H(f)overline{ℓ_flat} do not match, the contradiction already holds at order R⁰. These two independent obstructions prove the theorem.

## 6. Verified applicability: every odd-power sech chain

For ψ(x)=C₀ sech(λx)^m, m≥1 odd, a=mλ, k satisfies the stated exponential bounds. Its transform hat ψ is positive on the real line, so l=0. To check χ and its phase let r=(1+e^(−2λx))⁻¹. Then k=C r^m, and for s∈R, y=s/(2λ),
```
χ(s)=m C ∫₀¹ r^(m−1−iy)(1−r)^(iy)dr
     = const · Γ(m−iy)Γ(1+iy)
     = const · |Γ(1+iy)|² ∏_{j=1}^{m−1}(j−iy).
```
It is everywhere nonzero. The positive factor satisfies |Γ(1+iy)|²=π y/sinh(πy) with the removable value at zero. Its polynomial product shows the required global exponential lower bound; its phase is a finite sum of arctangents and has bounded derivative. All hypotheses hold. In particular the same physical family that realizes arbitrarily small boundary-tangent dual norms on every side of an arbitrarily large finite rectangle is eliminated by the actual Euler equation. The proof applies more generally wherever §§1–3 hold; it does not require an even or real wavefunction. Rotations/displacements transport the ambient nonstationarity claim.