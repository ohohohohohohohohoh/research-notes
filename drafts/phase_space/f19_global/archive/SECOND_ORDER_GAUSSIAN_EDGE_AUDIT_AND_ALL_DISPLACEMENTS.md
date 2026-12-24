# Second-order chirp edge: removal of the quadrature-zero exception

Independent derivation and audit of UNEQUAL_GAUSSIAN_COVARIANCE_SIGNED_EDGE_NONSTATIONARITY.md. This removes the exceptional independently displaced/tuned case there. Coordinate and Fourier transforms are those of the companion. Result is *ambient nonstationarity* for EVERY two-pure-Gaussian superposition of distinct covariances; it is NOT a proof of the pointwise F19 sharp bound on that family or for arbitrary states.

In a simultaneous diagonal frame write 0<a<b, relative displacement (X,P), δ=(b−a)/(a+b). In the chart of one Wigner asymptote, let u be the tangent offset, v the normal offset, c the intercept, k=2R. The Euler test is I=∫exp(−ikv)b(u,v)σ(R+u,c+v)du dv, where b(u,v)=exp(2icu)W(g,f)(u,v), taking g a fixed pure Gaussian. It and all derivatives are Gaussian-decaying. The exact diagonal/cross log ratio on this chart is log C−dζ with C>0, |d|=δ, and
  ζ=(k+2u+a₀)v+β v² ,
for fixed reals a₀,β. This is exact since the quadratic ratio is constant along its affine asymptote. The subordinate diagonal is exponentially small relative to cross on |u|+|v|=O(sqrt(log k)). The cross cosine phase Φ has ∂u Φ comparable in absolute value to k on this box, with bounded second derivative.

## Averaging to arbitrary fixed order

Make the change v→ζ first, BEFORE averaging in u. On the box it is a one-to-one change with derivative k+O(sqrt(log k)). At fixed ζ the resulting v has ∂u v=−2v/(k+2u+a₀+2βv)=O(|v|/k), and higher u derivatives gain more factors of 1/k. Thus the original chirp still has tangential frequency comparable with k, since Φ_v=O(k), while exp(−ikv) and all other amplitude factors have any fixed number of u derivatives bounded by powers of log k times their original scales. Use a smooth Gaussian-tail cutoff in u,v with radius K sqrt(log k), with K as large as needed for a chosen order. For each ζ the sign threshold y=C exp(−dζ) is now independent of u. Dropping the exponentially small subordinate term costs superpolynomially little: on a u slice the angular measure of |y+cosΦ|≤ε is O(sqrt ε) uniformly in y, including the hinge; monotone phase speed comparable to k gives the same estimate for complete periods and O(sqrt ε/k) per incomplete endpoint. Outside the box W(g,f) controls every fixed algebraic order.

In the remaining sign(y+cosΦ), the mean is m(ζ)=1 for y≥1 and 2 arcsin(y)/π otherwise. All nonzero angular Fourier coefficients are bounded by C/|j| uniformly in ζ (the sign has bounded total variation). Use Abel regularization first; integrate each nonzero harmonic repeatedly by parts in u at fixed ζ. Each IBP gains C poly(log k)/(|j| k); the smooth spatial cutoff vanishes at endpoints and inverse-map derivatives cost no positive power of k. The transformed Jacobian is O(1/k), with ζ range O(k sqrt(log k)). This makes the total nonconstant contribution O(k^{-N}) for every fixed desired N, with logarithms absorbed by extra integrations. This is the reason a second-order coefficient is accessible without a false smoothness assumption on the arcsine hinge.

## Second coefficient and no hidden step term

Write K(ω)=Fourier[m](ω) at ω>0 (the constant/distribution at ω=0 is immaterial). The increasing d<0 case uses the reflected profile and satisfies the same formulas below. Put
  A=∫b(u,0)du, B=∫∂v b(u,0)du, A₁=∫(2u+a₀)b(u,0)du .
Then the averaged integral has expansion
  I = K(1)A/k + [iK′(1)B−(K(1)+K′(1)) A₁]/k² + o(k^{-2}).
For a direct proof split m into the half-line step and q=m−step. All moments of q are integrable; q vanishes at one end and is exponentially small at the other. Integrate the step directly twice by parts in v, giving +iA/k+B/k² for d>0 (reverse for d<0). It is neither omitted nor counted twice. In the q part use the exact inverse above:
  v=ζ/k−(2u+a₀)ζ/k² + O((1+u²)(|ζ|+ζ²)/k³),
  ∂ζv=1/k−(2u+a₀)/k²+O((1+u²+|ζ|)/k³).
Taylor expand the smooth test and exp(−ikv) under the exponentially localized q integral. Large |u|,|ζ| are negligible at this order (or truncate both at growing multiples of sqrt(log k) and log k). The resulting q contribution has coefficients qhat A, then i qhat′ B−(qhat+qhat′)A₁. Together with the step transform this proves the claim.

The exact partial Fourier identity is ∫b(u,v)du=(2π)^{-1} ghat(v−c) conjugate(fhat(v+c)). If fhat(c)=0, then A=0 and ∂c A=B when differentiating only the modulation exp(2icu) at fixed f,g, thus A₁=B/i. For a simple fhat zero choose ghat(−c)≠0, which yields B≠0. The second coefficient then equals i[K(1)+2K′(1)]B. It cannot vanish: for d>0, K(ω)=i D(ω)/ω and
  D(ω)=C^{−iω/d} Beta((1+iω/d)/2,1/2)/π ,
  |D(ω)|²=tanh(πω/(2d))/(πω/(2d)).
The second identity follows from |Γ(1/2+ix)|²=π/cosh(πx) and |Γ(1+ix)|²=πx/sinh(πx). Thus the real part of 1+2K′(1)/K(1) is −2+π/[d sinh(π/d)]<−1. Reversing d conjugates the real mean's transform and leaves the real-part bound unchanged. There are no other terms at this order: the actual discarded oscillatory contribution is superpolynomially small and the variance window only enters the exponentially small Husimi support functional on a strict-dominance edge.

## Edge availability, including the former exception

The companion already proves that centered wavepackets always have a strict-dominance edge with fhat(c)≠0. For independent displacements no difficulty arises unless one of the original components is lab-coherent. In that case BOTH edges of the other group have strict quadratic Husimi dominance (because the zero lines of the Husimi difference in the simultaneous frame are exactly the two edge lines of the lab-coherent group).

For group j in {a,b} with edge sign τ, use unnormalized normal (−τ j,1). Individual Gaussian quadrature variances in these units are proportional to v_{ij}=j²/i+i. Let r_j(y) be the modulus ratio |ψ̂_a(y)|/|ψ̂_b(y)| in this unnormalized coordinate. It obeys
  ∂y log r_j(y)=−y/v_{aj}+(y−P+τjX)/v_{bj}.
The a-edge intercept in these units is y_a=−(aP+τ ab X)/(b−a), the b-edge intercept is y_b=−(aP+τ b² X)/(b−a). Substitution gives respectively:
  ∂y log r_a(y_a)=(a+b)(−P+τ b X)/[2(a²+b²)],
  ∂y log r_b(y_b)=(a+b)(−P+τ a X)/[2(a²+b²)] .
In either group these cannot BOTH vanish at τ=+1 and τ=−1 unless X=P=0. At a zero of the summed Gaussian quadrature wavefunction with a nonzero derivative of the single-amplitude modulus ratio, the zero is simple: logarithmic derivatives of the two nonvanishing complex packets have different real parts. Normal-coordinate rescaling preserves zero multiplicity. Consequently at least one of the two eligible edges has fhat(c) nonzero or has a simple fhat zero. The former gives the 1/k obstruction; the latter the 1/k² obstruction above. In either case the actual Husimi Euler right side decays exponentially on that strict-dominance edge, a contradiction.

This completes the stated all-coefficient and all-displacement exclusion, without any numerical test. No extension to an arbitrary analytic waveform or to a continuum of Gaussian packets has been established.

