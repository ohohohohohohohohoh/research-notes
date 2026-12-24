# A real-axis contour proof and an infinite-stellar exclusion for J/H²

Private single-mode F19 research. This proves nonstationarity in the ambient state space, not J≤H². No new value of the universal constant is claimed.

## Explicit squeezed test

Write κ=√(1−t²), 0<t<1. Under a squeezing rotation and a displacement the state is F=U_t P=κ^(1/2) exp(t z²/2)G(κz), G=exp(−t∂²/2)P, with the last identity interpreted by the exponential generating formula. For h_k=e^{kκz}F, U_t^{-1}h_k=e^{tk²/2} e^{kz}P(z+tk). These identities hold for arbitrary polynomial-exponential finite sums by linearity and differentiation of U_t e^{b z}=κ^(1/2)exp(tz²/2+bκz−tb²/2).

For the finite-stellar case P polynomial with leading coefficient g_d, the transform I_k=∫|F(z)|e^{kκz} Γ₂(dz) obeys

 I_k ~ κ^(−1/2)|g_d|(2√t k)^d e^{tk²}.

Here is an independent direct proof. Write z=x+iy, A=1−t, B=1+t, λ=A/B, x₀=kκ/A. For x>X greater than all real parts of roots after scaling by κ(1−λ), the real-y factor |G(κz)| extends analytically into y+iv, 0≤v≤λx, as the product of conjugate-consistent holomorphic square roots of G(κ(x−v+iy)) and G*(κ(x+v−iy)), where G*(w)=overline{G(overline w)}. Both arguments lie in right zero-free half-planes; choose conjugate branches so the original product is exactly |G|. Vertical lines at y=±Y contribute zero as Y→∞ for fixed x since the Gaussian is e^{−BY²/2} times a polynomial. The x≤X part is O(exp(kκX)) by absolute integrability of |F|. On the new line the exponent is exactly

 tk²−tλ(x−x₀)²−By²/2−i A(x−x₀)y.

With u=x−x₀ fixed, the analytic product divided by k^d tends to |g_d|(2√t)^d. A Gaussian times a fixed polynomial in |u|+|y| dominates after normalization; the Gaussian double integral including the oscillatory phase is 2π/κ, by first doing the y integral. This gives the stated limit. With an insertion |z|²+lower linear terms the leading integral gets the additional factor (4t/κ²)k². Holomorphic square roots are used only away from the roots; no assertion of an entire square root.

The original finite-stellar numerator derivative estimate is valid: J'=M'−4 Re∫_{W<0}W(P,U_t^{-1}h_k), and the negative set of an unsqueezed polynomial is compact. The generating formula gives bound poly(k)exp(tk²/2+O(k)) for both terms. Zero-set regularity is not needed for J' because the zero set has planar measure zero and the variation is in L¹. T'=2H Re I_k>0 has a larger exponent; −h_k increases J/T. The ambient perturbation need not stay within a fixed-rank constrained manifold.

## Beyond all finite-stellar polynomials: co-squeezed constellations

Let P(z)=Σ_j p_j(z)e^{b_j z}, with distinct b_j∈ℂ and nonzero finite polynomials p_j. Choose the stretching principal axis as the real axis. Suppose one site, b₀, has strictly largest real part. Using a displacement in the unsqueezed frame, set b₀=0. The resulting unitary on the output is still a displacement and leaves the objective invariant. Let β=min_{j≠0, Im b_j≠0} (−Re b_j)/|Im b_j|, treating the minimum over the empty set as infinity. If

 β>max{√((1−t)/t), (1−t)√(1+t)/(2t√(2t))},

then the state U_tP is not a local maximizer of J/H² in the ambient space. This applies for ALL t>0 to any number of broad-axis collinear co-squeezed displaced finite-polynomial packets, at arbitrary distinct sites with arbitrary coefficients. For every fixed constellation with a unique rightmost site, it applies for all sufficiently large t<1. A finite sum with multiple distinct exponents generally has infinitely many Bargmann zeros: the theorem does not assume finite stellar rank. We make no claim about every fixed superposition family having no constrained maximum; the physical perturbation changes the constellation.

**Numerator.** In laboratory polynomial coordinates z=x+iy for unsqueezed P, cross-Wigner for exponentials a,b equals a fixed positive Gaussian e^{−|z|²/2} times exp(a z+bar b bar z−a bar b), up to normalization. Parameter derivatives give every polynomial-exponential cross, with only polynomial factors in parameters,z,bar z. For any c<β, in x>X, |y|≤cx all non-leading sites are exponentially suppressed relative to p₀. The leading polynomial's auto symbol has strictly positive dominant radial term |lead|²|z|^(2deg p₀), hence W_P>0 in that cone for X large. All remaining terms of W(P,U_t^{-1}h_k) are bounded by a fixed polynomial in k,|z| times exp(tk²/2+O(k)−|z|²/2+kx+C|z|). For x≤X the residual exponent has no k² growth. For x>X, |y|>cx its Gaussian integral costs at most exp(k²/[2(1+c²)]+O(k+log k)); use polar x/r≤1/√(1+c²). M' uses overlaps and derivatives of exponential packets and is exp(tk²/2+O(k+log k)). Taking √((1−t)/t)<c<β makes J' exponentially smaller than e^{tk²}.

**Denominator.** In G the extremal exponent is still 0 and coefficient polynomial is g(z)=exp(−t∂²/2)p₀(z) with leading coefficient g_d. Choose
 (1−t)/√(2t(1+t))<θ<(1−λ)β.
In x>X deform y∈[−θx,θx] to y+ iλx, leaving the vertical sides. For 0≤v≤λx, |y|≤θx the arguments of G and G* are strictly within their respective extremal wedges |Im w|<β Re w. Thus the polynomial times each other exponential is exponentially small relative to g, uniformly for x large, also along the contour, and the analytic branches exist by taking the square root of g_d w^d(1+o(1)) in a wedge. On the shifted horizontal edge the previous dominated convergence applies after setting u=x−x₀: the product divided by k^d still tends to |g_d|(2√t)^d. Terms outside the open wedge are not discarded on intuition: on original x>X, |y|≥θx the Gaussian maximum exponent is κ² k²/[2(A+Bθ²)] <tk² by the displayed θ condition (an additional exp(O(|x|+|y|)) causes O(k+1) in the log bound). On vertical sides y=±θx+iv, the real quadratic exponent is convex in v, so its maximum is at v=0 or λx. At 0 use the previous strict exponent gap; at λx the matching expression is tk²−tλ(x−x₀)²−Bθ²x²/2, whose maximum also has a strict k² loss. Polynomials and contour lengths do not affect either comparison. Thus the same I_k asymptotic holds, finishing strict ascent.

## Limits

Dominance at a single exposed site is a genuine hypothesis. General infinite-stellar Bargmann states need not have a dominant polynomial or be zero-free in either wedge. An attained global optimizer's verified exponential Husimi tails are weaker than this directional Bargmann dominance. The argument does not bound the sign-set contribution for a general direction without such geometry. For the original Bernstein proof and the independent treatment of N/D and singular nodes see SQUEEZED_FINITE_STELLAR_NONSTATIONARITY.md and its separate nodal addendum.