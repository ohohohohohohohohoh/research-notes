# An adaptive unit-modulus angular witness improves the uniform F19 bound to 1.117420

24 December 2026, private working proof. Conventions and earlier independently audited ingredients: THREE_HANKEL_EVEN_SLICE_GLOBAL_BOUND_1117981.md (especially §§1–4) and TOWNES_SHARP_HEAT_CERTIFIED.md. This is a new uniform estimate, not the sharp constant 1 and not a counterexample. No cutoff is imposed on the state or slice.

## 1. New radial phase witness

Let F(z)=Σ c_n z^n/√(n!) be an **even** Bargmann amplitude of finite Fock norm ||F||₂, and let H(F)=∫|F(z)|exp(−|z|²/2)d²z/(2π). On a circle of radius r, set ξ=exp(2iθ), and g(ξ)=Σ g_j ξ^j, where g_j=c_{2j}r^{2j}/√((2j)!). The mean over ξ is the ordinary normalized angular average. For 0≤q<1 the symbol
    h_q(ξ)=ξ^(−1)(1+q ξ^(−1))/(1+q ξ)
has modulus one on the unit circle. Its only coefficients of degree ≤0 are
    h_{−2}=q,  h_{−1}=1−q²,  h_0=−q(1−q²).
Indeed (1+q ξ^(−1))/(1+q ξ)=qξ^(−1)+(1−q²)/(1+qξ). Thus the circle integral against h_q contains no g_j of index j≥3, irrespective of higher Fock amplitudes. Rotate ξ (and the overall phase) to align g_1 and g_2; the g_0 contribution can then have either sign. Triangle yields
    mean |g| ≥ (1−q²)|g_1|+q|g_2|−q(1−q²)|g_0|.                         (1)
This holds at q=1 by continuity; one can directly use h_1=ξ^(−2). If a chosen coefficient vanishes no alignment is needed. Unlike a projected two-photon subspace, (1) is valid on the **whole** even Hilbert space.

Write t=r²/2, which has exponential density exp(−t). Set q(t)=min(t/3,1): inner radii resolve c₂, the outer annulus reads out c₄. The total price paid for the unwanted vacuum coefficient remains small. Since |g₁|=√2 t|c₂| and |g₂|=√(2/3)t²|c₄|, radial integration gives
    H(F) ≥ √2 a |c₂| + √(2/3)b |c₄| − (a/3)|c₀|,                       (2)
    a=(1+14 exp(−3))/3,   b=2−9 exp(−3).
Here ∫₀³(t−t³/9)e^(−t)dt=a, ∫₀³(t³/3)e^(−t)dt+∫₃∞t²e^(−t)dt=b, and ∫₀³(t/3−t³/27)e^(−t)dt=a/3. No tail is thrown away. The alternating exponential series through degrees 19 and 20 brackets exp(−3) between 0.049786 and 0.049788. Exact rational squaring hence proves the weaker convenient bound
    H(F) ≥ 0.7999 |c₂| + 1.2670 |c₄| − 0.189 |c₀|.                      (3)

## 2. Complementary certificate and full coverage

Normalize ||F||₂=1 and put x=|c₀|. At x<1 set y=|c₂|²/(1−x²), v=|c₄|²/(1−x²), w=1−y−v, a genuine continuous simplex including all remaining higher amplitudes. At x=1 the desired chord is exact. Write A=√(1923/1000). We prove
    H(F) ≥ A−(A−1)x.                                                     (4)

For clarity the prior (independently proved) complementary family is restated. Pick c,β∈[0,1], α=(1−β)√(1+β), and
    B=y/4+v/16+w/64+c² (y/4+v/6+33w/320)−cαy/2−cβ√(25yv/192),
    K²=c²(1−y)(3α²/2+125β²/64).
The two-circle even-slice estimate from THREE_HANKEL_EVEN_SLICE_GLOBAL_BOUND_1117981.md §§1–3 gives
    H(F)² ≥ 2−(1+c²l₀)x²−(1−x²)B−K x√(1−x²),    l₀=3−4log 2<1/4.       (5)
This old input alone is not the new phase witness. Its worst configurations had large simultaneous nonzero c₂,c₄; (3) controls their actual angular output.

Subdivide the simplex by lines y=i/100,v=j/100. Cells below the diagonal are ordinary squares; boundary cells satisfying i+j=99 are triangles. On every cell ONE of these alternatives has been certified:
- **Radial**: 0.7999√y+1.2670√v ≥ A. Monotonicity in each coordinate makes the lower-left vertex sufficient, including triangular cells.
- **Hardy**: c=j₁/20, β=j₂/20 for some integers in [0,20] give B≤77/1000 and K≤7/10 everywhere. For fixed c,β the first function B is linear minus a nonnegative multiple of √(yv), hence convex; test all vertices for an upper bound. K² is decreasing in y and is tested at the left edge. The special fourth triangle vertex is omitted only when it would lie outside the simplex.

The companion standalone exact verifier verify_radial_phase_shell_1117420.js certifies the entire union explicitly. It uses outward integer enclosures with scale 10¹², integer square roots, and enumerates all 5050 cells. Binary floating-point is used only to skip some candidate witnesses: every **accepted** witness must then pass exact rational/outward checks and absence of an exact witness aborts. Thus no sign decision or accepted conclusion rests on floating arithmetic. The 576 radial cells require no B/K certification. The remaining 4,474 Hardy cells pass 17,857 exact vertex tests. The largest accepted vertex upper bound is 0.076999840040; the largest K² upper is 0.232989423048. There is no sampling error; convexity or monotonicity covers the interiors at their stated fixed witnesses.

For x≤1/5 on a radial cell, (3) gives
    H≥A√(1−x²)−0.189x ≥ A−(A/9+0.189)x ≥ A−(A−1)x,
because √(1−x²)≥1−x/9 when x≤9/41, and 1.386<A<1.387 gives the last comparison. On a Hardy cell, (5) and its upper bounds imply
    H² ≥ A²−0.7x−(5/4−77/1000)x².
Subtract [A−(A−1)x]²: the difference is at least x times
    2A(A−1)−0.7−[5/4−77/1000+(A−1)²]/5 > 0.1054381.
This includes the vacuum-free endpoint x=0, not merely a limiting punctured interval.

For 1/5≤x≤1 the independent elementary even parity estimate H²≥(7−3x²)/4 applies (prior §3; keep e≤x²+(1−x²)/4). Its square root is concave. At x=1/5 the square root is √(43/25)>(4A+1)/5, while both sides of (4) equal 1 at x=1. Hence (4) holds throughout. By homogeneity, H(F) ≥ A||F||₂−(A−1)|c₀| for every even F. If H(F)=∞ the lower bounds are trivial.

## 3. Physical integration

For any nonzero single-mode pure input f, J=||W_f||₁, H(f)=(1/2)∫|〈s|f〉|d²s/π, T=H(f)², M=||f||₂². Its identical-input balanced splitter has even relative slices η_s and the full resolution identities
    ∫H(η_s)dμ=2T,   ∫|〈0|η_s〉|dμ=2M,
    U=(1/√2)∫||η_s||₂ dμ,    J²≤U²−k M²,
where dμ=d²s/π and k=0.93110941705 is the rigorous lower Townes heat coefficient. See both audited input files for derivations; this last heat step is **not** an inference about arbitrary even slices.
Integrating (4) gives U≤b₀ T + d₀ M where b₀=√2/A and d₀=√2−b₀. Completing the square in M/T, since k>d₀², yields
    (J/T)² ≤ b₀² k/(k−d₀²) ≤ 1.248625999946 < (1.117420)²,
where all last comparisons are certified with outward BigInt arithmetic. Thus the same fixed rational coefficient uniformly bounds every finite-T pure state, including infinite rank expansions. For mixed densities, convexity of J and concavity/homogeneity of T (integral over pairs of pointwise concave geometric means of Husimi densities) transfer the uniform bound by spectral decomposition and monotone convergence. Hence **1 ≤ S < 1.117420**. The previous certified number was 1.117981; the reduction is small. Neither S=1 nor a violating input is determined by this result.

## Reproduction

Windows native command in this folder: node verify_radial_phase_shell_1117420.js . Verified SHA-256 ED15A4AE2CE6B918E3D682FEF644306843C11057906C28B5F48630CEC0018172. Output: PASS: mesh=100, Hardy=4474, radial=576, rational vertices=17857; S² upper=1248625999946 / 1000000000000. Full public background on the one-mode question as used by the earlier local proofs: Nistal's note https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex and https://arxiv.org/html/2611.30969v1. No external manuscript submission.

