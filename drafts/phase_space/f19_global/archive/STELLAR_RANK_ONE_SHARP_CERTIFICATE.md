# Sharp Wigner–Husimi inequality on the full one-mode stellar-rank-one orbit

23 December 2026. Private working theorem and computer-assisted proof. This is a sharp subfamily result, not a proof for all one-mode states. Proof below incorporates the independent two-copy argument of the coherent-state research lane and a separate integer-only compact-region certificate by the Bargmann research lane.

**Claim.** Write J=||W||₁ and T=(∫√Q)²/(8π), with W₀(x,p)=π⁻¹ exp(−x²−p²). For every single-mode Gaussian unitary U and every nonzero state a|0>+b|1>, J≤T for its normalized U-image. Finite equality is possible only for coherent states. The same conclusion holds for mixtures of these states. This is the complete pure stellar-rank-at-most-one hierarchy and its mixtures, not a Fock-level truncation. In particular squeezes with arbitrarily long Fock tails are included.

## 1. Geometry and normalization

By homogeneity, rotation, and overall phase, take the unnormalized core a|0>+|1>, a≥0. Displacements and output rotations preserve both sides. Relative orientation of the remaining squeezing and displacement of the polynomial zero must not be set to zero without proof. Let X,Y be independent standard real normals. Wigner covariance under Gaussian unitaries preserves J. The unsqueezed signed Wigner divided by vacuum Wigner is R²−1, with R²=(a+X)²+Y² under W₀. Therefore, with d(a)=E(1−R²)₊,
   J_un=a²+1+2d(a).

For squeeze magnitude s≥0, t=tanh s, the Bargmann function is, up to rotations and a constant phase, (cosh s)⁻¹/² exp(t z²/2)(a e^{iθ}+z/cosh s). With Z standard complex Gaussian, H=√T=E|F(√2 Z)| for unnormalized wavefunctions in these coordinates. Absorbing the exponential in the Gaussian measure gives
   H=√cosh s · E|a e^{iθ}+√(1+t)X+i√(1−t)Y|.
The minimal H over θ occurs when the shift is parallel to the major covariance axis (θ=0 or π). Indeed E exp(−h|m+Z_Σ|²)=det(I+2hΣ)⁻¹/² exp(−h mᵀ(I+2hΣ)⁻¹m); this is largest on the major axis. Integrating 1 minus this Laplace transform against h⁻³/²/(2√π) gives E|m+Z_Σ| and proves the ordering.

Set v=e^{s/2}≥1, k(v)=√((v²+v⁻²)/2). The least possible H is
   N(a k(v),v,1/v),     N(m,b,c)=E √((m+bX)²+(cY)²).
All arguments to N below are nonnegative.

## 2. Large squeeze and large a — uniform analytic proof

For v≥2, Minkowski applied to (|m+bX|, |cY|) and the scalar estimate E|x+X|≥√(2/π)√(1+x²) show H²≥(2/π) cosh s (a²+2)>a²+2. To verify the scalar bound, write h(x)=E|x+X|, h'=erf(x/√2); the derivative of h(x)/√(1+x²) has nonnegative numerator h'(x)−x√(2/π)e⁻ˣ²/², since the defining integral of h' exceeds x times its endpoint. For d, changing variables to the unit disc gives 2d(a)≤e^{−(a−1)₊²/2}/2, hence J≤a²+1.5.

For a≥6 there is also an all-squeeze argument, which uses the generalized Wehrl majorization of Lieb–Solovej and is independently audited here. Normalize f; u(z)=|<z|f>|², dν=d²z/π, H=(1/2)∫√u. On [0,1], the integrable convex function Φ(u)=−√u−u²/8 obeys the usual coherent majorization, ∫Φ(u)≤∫Φ(u_coh); hence
   T−1≥(1−P)/16,     P=2∫u².
Let B be the real balanced beam splitter. In B(f⊗f), P is the probability that the relative output lies in vacuum, by the coherent resolution of the center mode and z↦√2z. Any common Gaussian unitary on the input commutes through B up to separate output Gaussian unitaries (displacement affects the center only); the relative output spectrum is unchanged. In the unsqueezed core the output before normalization is
   (a²|0>+√2a|1>+|2>/√2)⊗|0>−|0>⊗|2>/√2.
Thus its normalized relative reduced state has rank two and determinant δ=(a²+1/4)/(1+a²)^4 on its support; P≤λ_max and 1−P≥λ_min≥δ. Meanwhile (J_normalized−1)≤ e^{−(a−1)²/2}/[2(1+a²)]. At a=6,
   8(1+a²)^3 e^{−(a−1)²/2}/(a²+1/4)<1.
For example e^{12.5}>2^16, using e^{.75}>2 and 12.5>16·.75. The expression strictly decreases thereafter since its log derivative is 6a/(1+a²)−(a−1)−2a/(a²+1/4)<0. This proves strict J<T for a≥6.

## 3. Compact endpoint certificate: all a∈[0,6], v∈[1,2]

The companion file stellar_one_polygon_cert.py is a standalone Python 3 verifier (stdlib only, no floating-point proof operations). The remaining compact region is not sampled. All its points are covered by finitely many certified rectangles.

For K=512, directions θ_j=πj/K, j=0,...,K−1, define N_K by substituting
   sin(π/(2K)) Σ_j |x cos θ_j + y sin θ_j|
for the Euclidean norm of (x,y) in N. This is everywhere ≤the Euclidean norm: for a unit vector the signed directions after taking absolute values are K consecutive equally spaced angles across a semicircle; their vector sum has length 1/sin(π/(2K)). Cauchy bounds its projection. Therefore N≥N_K. N_K is convex, homogeneous, differentiable at positive b,c, and its gradient components at any (m,b,c)≥0, b,c>0, are nonnegative. Using the symmetry of angles gives only K/2+1 terms. Write C=|cos θ|, S=|sin θ|, σ=√(b²C²+c²S²), z=mC/σ. The three gradient contributions, before angular weighting, are
   C erf(z/√2),     (bC²/σ)√(2/π)e^{−z²/2},     (cS²/σ)√(2/π)e^{−z²/2}.
These follow by differentiating E|N(mC,σ²)|. Take rigorous lower bounds g_u,g_v,g_w on the three nonnegative exact components at the midpoint (a₀ k(v₀),v₀,v₀⁻¹). The full orthant support bound is N(m,b,c)≥g_u m+g_v b+g_w c.

Both k(v) and v⁻¹ are convex (for k use convexity and coordinatewise increase of the positive Euclidean norm applied to v and v⁻¹). Replace them by their tangent lines k_t(v),b_t(v) at rectangle midpoint v₀, with k'(v₀)=(v₀−v₀⁻³)/(2k(v₀)); both tangent values at each tested endpoint are verified positive. For a∈[a_l,a_r], v∈[v_l,v_r], obtain the lower bound
   N(a k(v),v,1/v) ≥ g_u a k_t(v)+g_v v+g_w b_t(v)=:L(a,v).
For fixed a, the positive affine function L in v achieves its minimum at one of the two endpoints. On either v-edge, L=Aa+B with A,B≥0. Then L²−a² is either concave in a when A≤1 or increasing when A>1. Its minimum over both coordinates is therefore at a corner. Radial decreasing convolution implies d(a)≤d(a_l) on the box (layer cakes of two radial decreasing functions, or Anderson's shifted-ball inequality). More explicitly, z=a_l²/2, I₀ expansion in the polar-angle integral gives
   2d(a_l)=e⁻ᶻ ∫₀¹ (1−y)e⁻ʸ/² Σ_{j≥0}(zy/2)^j/(j!)² dy
          ≤ e⁻ᶻ Σ_{j≥0}(z/2)^j/[(j!)²(j+1)(j+2)].
The code verifies at all four corners that L²−a²−1 exceeds this upper bound. A failed box is split at its dyadic midpoint and both children are checked. The recursion covers the original box without gaps. It terminates with 218 certified leaves, depths 2 through 14, and the exact minimum outward-rounded corner slack is at least
   66505422146724047633 / 1208925819614629174706176 > 0.000055.
This conservative worst bound is for the UNnormalized inequality and not an estimate of the closest state or of a uniform normalized gap.

## 4. Integer arithmetic and audit protocol

All scalar enclosure endpoints are integers divided by 2^80, with outward rounding on products, division and square roots (integer isqrt). The 512 directions start at 0; half-angle identities determine cos(π/512), each direction follows by the angle addition formula. For nonnegative t, c₀=√(226/355)≤√(2/π); 355/113>π. Gaussian density samples at t=j/1024 use exp(−h²/2) and exp(−h²) via 16th/17th alternating Taylor endpoints on [0,1] and five interval squarings. Samples then recurse by positive products. Since |(e⁻ᵗ²/²)''|≤1, each trapezoid lower bound for the unnormalized Gaussian CDF subtracts h³/12; the remaining fractional panel uses its endpoint density. Linear interpolation of the exponential density subtracts h²/8 to lower bound it for derivative contributions. The Husimi correction uses 32 terms and positive tail ≤2 (z/2)^32/(32!)² because z/2≤9. The script's only floating conversions are printed for readability or a failed assertion; no floating result enters a successful comparison.

For rank zero, W is nonnegative and T=cosh s, so equality only if s=0, i.e. coherent including displacements. For mixtures, J is convex and T is concave (Minkowski on square-root densities). Positive mixture weight on strict states yields strictness for finite right-hand side; mixtures of coherent states have J=1 and T=1 only for a coherent state (Wehrl equality). States with infinite right-hand side are no counterexample; no claim of a finite entropy difference when both sides diverge.

## References and scope

- Original question: https://arxiv.org/abs/2611.30969 ; current catalogue https://openquantumproblems.com/p/F19 .
- Known *unsqueezed*, two-level inequality in Kim's notes: https://research.shunyaekam.com/papers/single-rail-wigner/ . Squeezing preserves J but not T, which is why the orbit theorem does not follow from the unsqueezed certificate.
- Stellar hierarchy and Gaussian orbit characterization, Chabaud, Markham and Grosshans, Theorem 4: https://arxiv.org/abs/1907.11009 , https://doi.org/10.1103/PhysRevLett.124.063605 .
- Generalized Wehrl majorization (and stronger quantitative form): https://arxiv.org/abs/2307.14089 . The mixed convex and concave transfer is standard and not a new mixed-state mechanism.

No publication or claim of priority. This does not classify stellar-rank-two or higher extremizers and does not establish the unrestricted conjecture.
