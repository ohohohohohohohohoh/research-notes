# Stronger global F19 theorem from three-entry Hardy duals on the even splitter slices

Private theorem and arithmetic certificate, 24 December 2026. Current conjectured sharp constant remains 1; this is an improvement of the previous proved upper 1.119172014 to **1.117981**, not a solution or a counterexample. No photon cutoff is used.

## 1. A second angular dual in each even slice

Use the usual one-mode Wigner conventions and natural holomorphic Bargmann amplitudes from TWO_ANGLE_PARITY_CURVATURE.md. Write F(z)=Σ c_n z^n/√n!, ||F||²=∫|F|² e^(−|z|²)d²z/π, H(F)=∫|F| dγ₂ with dγ₂=e^(−|z|²/2)d²z/(2π). Let F be even, and first normalize ||F||=1. Define P(z,w)=F((z+w)/√2)F((z−w)/√2). Its integrand |P| is symmetric under z,w exchange (parity) and P is even in each variable individually. Orthogonal Gaussian change of variables implies
   H(F)²=2∫_D |P| dγ₂(z)dγ₂(w),   D={|w|≤|z|}.
Infinite Fock expansions are treated by ordinary analytic power-series convergence on the finite circles and Tonelli for positive radial integrals.

On the w-circle the previously proved Hardy dual gives mean |P| ≥(1−q²)|P₀(z)|+q|w|² |P₂(z)|, q∈[0,1]. For an analytic unit-circle function g(ζ)=Σg_j ζ^j on an analytic neighborhood, this follows from H¹ factorization g=uv and a two-by-two bilinear coefficient matrix [[1−q²,q],[q,0]] of norm one. Finite disk zeros can be allocated to a Blaschke factor, then the nonzero analytic quotient has an analytic square root; boundary zeros are handled by radii from below. This proves the exact factorization norm product ||u||₂||v||₂=mean |g| and the indicated dual even for complex coefficients: rotate the variable and common phase so the two selected coefficients align.

The NEW additional dual on an analytic circle g is
   mean |g| ≥ α |g₁|+β |g₂|,    α=(1−β)√(1+β), 0≤β≤1.       (1)
The same H¹ factorization proof uses the symmetric three-entry coefficient matrix
        [ [0,α,β], [α,β,0], [β,0,0] ].
For β<1, I minus this matrix is positive semidefinite by Schur complement since α²/(1−β)+β²=1. The matrix has nonnegative entries, so the largest positive eigenvalue dominates the absolute value of every negative eigenvalue (take the absolute values of vector entries in the Rayleigh form). Its norm is at most one. At β=1 it is a coordinate reversal and norm one. Variable rotation and common phase align g₁,g₂ without any restriction on their complex phases, including zero coefficients by continuity. Thus (1) holds absolutely, not just for real Bargmann coefficients.

Apply (1) to P₂(z) on the z-circle using the variable exp(2iθ) (even parity in z). The actual selected coefficients follow by expanding the total-four and total-six photon terms:
   [z²]P₂(z) = (√6 c₀ c₄−c₂²)/4,
   [z⁴]P₂(z) = 30 c₀ c₆/(8√720)−c₂ c₄/(4√48).
For example the c₂c₄ term in P equals c₂c₄/(4√48) times (z²−w²)²(z²+w²), hence the negative coefficient on z⁴w². The c₀c₆ term has two sixth-degree binomial expansions whose z⁴w² coefficient is twice 15. There is no hidden assumption on higher coefficients or cancellation phase.

## 2. Explicit radial integration

Call the independent radial squared variables X=|z|²/2,Y=|w|²/2, each exponential of mean one. Use q=c Y/X on D with 0≤c≤1 (null origin immaterial). The baseline zeroth term is
   2∫_D |P₀(z)| dγ₂dγ₂ = 2−Σ2^(-n)|c_n|²,
by P₀(z)=F(z/√2)², the inner disk probability 1−e^(-X), and radial Fock orthogonality. The q² loss is c²Σ l_n |c_n|² where
   l_n=2(n+1)∫_0^1 s²/(1+s)^{n+2} ds
      =2(n+1)∫_0^{1/2} u²(1−u)^{n−2} du.
Indeed set Y=sX and expand the radial circle mean of |F(z/√2)|². Direct evaluation gives
   l₀=3−4log2 <1/4,  l₂=1/4, l₄=1/6, l₆=33/320.
For n≥2 these decrease: half the difference l_(n+1)−l_n equals the integral of u²(1−u)^{n−2}[1−(n+2)u], which by differentiating u³(1−u)^{n−1} equals 2^(-n-2)−2∫_0^{1/2}u²(1−u)^{n−2}du<0. The last inequality follows from the lower integral bound 2^{-(n−2)}/24. The elementary log2 lower needed for l₀<1/4 follows already from the positive series 2(1/3+1/(3³·3))>11/16.

The two gains from the z-angle dual are
   (c α/2) |√6 c₀ c₄−c₂²|,
   10 c β |30 c₀ c₆/(8√720)−c₂ c₄/(4√48)|.
For clarity, the radial factor of the first gain is 8c E[Y²1_{Y≤X}]=2c before substituting [z²]P₂; that expectation is ∫y²e^(−2y)dy=1/4. The second factor is 16c E[XY²1_{Y≤X}]=10c, since the expectation is ∫y²(y+1)e^(−2y)dy=5/8. The z-circle and w-circle averages are taken in that order; all factor weights are purely radial. This proves
   H²≥2−Σ(2^(-n)+c² l_n)|c_n|²
       +(c α/2)(|c₂|²−√6 |c₀ c₄|)
       +cβ(C_4 |c₂c₄|−C_6 |c₀c₆|),                            (2)
where C_4=5/(8√3) (square 25/192) and C_6=75/(2√720) (square 125/64). Triangle lower bounds in (2) need not be individually positive; they remain valid lower bounds. No use is made of the coefficient of z⁴ P₂ when its cancellation is unfavorable.

## 3. Complete finite convex certificate for the even-amplitude chord

Let x=|c₀|. For x<1 set y=|c₂|²/(1−x²), v=|c₄|²/(1−x²), w=1−y−v≥0. Since n≥6 has 2^(-n)≤1/64 and l_n≤33/320, (2) is bounded below by
   H² ≥ 2−(1+c² l₀)x²−(1−x²) B_{c,β}(y,v)−K_{c,β}(y)x,
where
   B_{c,β}(y,v)= y/4+v/16+w/64
                  + c²(y/4+v/6+33w/320)
                  − c α y/2 − c β C_4 √(yv),
   K_{c,β}(y)=c√[(1−y)(3α²/2+125β²/64)].
Indeed Cauchy bounds the two vacuum-dependent losses by x c sqrt(3α²/2+125β²/64) sqrt(|c₄|²+|c₆|²)≤K x. This avoids separately overestimating the worst c₄ and c₆ amplitudes simultaneously. For x=1, vacuum equality is automatic and no simplex normalization is needed.

For each fixed c,β the residual B is convex jointly in (y,v) on the probability simplex, since it is linear minus a nonnegative multiple of the concave geometric mean √(yv). For each strip i/100≤y≤(i+1)/100, its intersection with the simplex is the convex hull of four vertices with those y endpoints and v=0 or v=1−y. Thus a SINGLE choice c,β per strip suffices to upper-bound B across the ENTIRE strip by the largest of its four vertex values. Also K² decreases with y at fixed c,β, so only the smaller y endpoint is relevant. This is a convex certificate valid for the continuous full simplex, not an unverified sampling grid.

The standalone BigInt verifier verify_even_slice_three_hankel_chord.js chooses explicit hundredth-fraction c,β for each strip; the choices themselves need not be certified optimal. It verifies in exact rational arithmetic, with square-root LOWER enclosures of quantum 2^(-44) where subtracting a gain, all 400 vertex inequalities
   B≤81/1000,    K²≤(54/100)².
The script computes α²=(1−β)²(1+β) rationally and uses an integer square-root floor on the product of the rational radicand by 2^88. It retains rational upper bounds on B, not just floating values; the largest verified vertex upper has floor display 0.080850104048, and largest K² has floor display 0.281777238295. Its subsequent bridge and final global comparisons are also exact. Windows-native execution PASS; SHA-256 43519DCC69EA6E40E3A38AF5E4E9ADE6BD830C2E5E2F828E7035F636CCB8D331.

With A²=2−81/1000=1919/1000 and c²l₀<1/4, the preceding yields
   H²≥ A²− (54/100)x−(5/4−81/1000)x².
For 0≤x≤1/5 it dominates (A−(A−1)x)². In fact the difference is at least x times
   2A(A−1)−54/100−(5/4−81/1000+(A−1)²)x;
rational 1.385<A<1.386 bounds this bracket from below on the interval by 0.2628508>0. These comparisons are in the verifier. On 1/5≤x≤1 use the elementary even parity predecessor
   H²≥(7−3x²)/4,
from 2−e and 2^(−n)≤1/4 on all positive even n. Its square root is concave, exceeds 1.3088 at x=1/5 because √(43/25)>1.3088, and equals 1 at x=1. The chord A−(A−1)x has smaller midpoint-endpoint value (4A+1)/5<1.3088 and agrees at x=1. Hence it is dominated on the entire remaining interval.

Homogeneity gives the uniform improved parity-slice theorem, valid across infinite ranks and arbitrary complex amplitudes:
   H(F) ≥ √(1919/1000) ||F|| − (√(1919/1000)−1)|c₀|.           (3)
This is a strict global improvement of the previous chord intercept √(2−(1/16+(3−3√3/2)²/6))≈1.382235946, not a local test at one parity amplitude.

## 4. Integration over actual physical slices and the new one-mode bound

Retain the established physical norms for any arbitrary unnormalized pure f, u=||f||₂, T=H(f)², J=||W_f||₁. Apply the balanced beam-splitter to f⊗f; every relative-mode slice η_s conditional on a coherent vector in the center port is EVEN because input exchange becomes relative parity. The already independently audited identities are
   ∫H(η_s)dμ(s)=2T,    ∫ |〈0|η_s〉|dμ(s)=2u²,
   M_Q/(2√π)=(1/√2)∫||η_s||dμ(s),    M_W/(2√π)=J.
Here σ_center=Tr_rel|B(f⊗f)〉〈B(f⊗f)| has nonnegative Wigner W_σ(s)=π|W_f(s/√2)|², and Gaussian heat Q_σ=e^(Δ/4)W_σ with mass ∫W_σ=u⁴. The dμ in these integrals is the ordinary coherent resolution d²z/π (not probability measure γ₂).

Integrating (3) yields M_Q/(2√π)≤ b T+d u², where b=√2/A, d=√2−b. Independently certified sharp-GN heat loss from TOWNES_SHARP_HEAT_CERTIFIED.md is
   (M_Q²−M_W²)/(4π)≥k u⁴,  k=93110941705/10^11,
a rigorous lower heat coefficient obtained from a lower bound on the Townes mass. Hence globally
   J²≤(bT+d u²)²−k u⁴.
For a nonzero vector let r=u²/T. Completing the square over this real variable (an upper bound even without restricting 0<r≤1) gives
   J²/T² ≤ b² k/(k−d²),  k−d²>0.
The final rational comparison uses b²=2000/1919 and d²=2+b²−2√(2 b²). The verifier encloses this last radical from below (thereby bounding d² above) and checks
   b² k/(k−d²) < (1117981/1000000)².
Thus for ALL single-mode pure f of finite H, we rigorously have
   J/T < 1.117981,
and the same universal strict upper follows for normalized mixed densities: T is concave by integrating the pairwise geometric mean of the Husimi densities, J is convex, and the homogeneous pure uniform coefficient applies to their normalized spectral decompositions. More precisely the calculated rational squared upper in the verifier is strictly less than the displayed square independent of the state, so the uniform supremum also is strictly less than 1.117981. Infinite T is vacuous. This does not establish extremizer equality anywhere or exclude a strict physical counterexample to 1.

Primary inputs for established heat/bilinear problem setup (no new novelty claim about these): Nistal's derivation, https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex ; Gagatsos https://arxiv.org/html/2611.30969v1 ; Weinstein sharp GN https://doi.org/10.1007/BF01208265 ; Kwong ground-state uniqueness https://doi.org/10.1007/BF00251502 ; previously audited Townes interval certificate in this folder. The new gain is the second-angle three-entry Hardy matrix and exact convex-simplex uniform bridge. No external posting.