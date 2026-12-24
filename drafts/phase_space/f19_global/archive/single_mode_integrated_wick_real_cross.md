# F19 — integrated Hermitian half-Wick formulation, a real cross test on the entire Gaussian orbit, and two obstructions
23 December 2026, second independent analytic pass. Private working note. The strengthened real cross statement below is a candidate sufficient condition, not an asserted theorem for arbitrary inputs. No complete proof or disproof of the single-mode conjecture results.

## 1. An exact integrated normal form using a *single* analytic polynomial
Let Z=(X+iY)/√2, X,Y independent standard real normals, with dγ(z)=e^{−|z|²}d²z/π. Given a finite Fock vector write its Bargmann function F(w)=Σ c_n wⁿ/√n!, and p(z)=F(√2 z). Direct coherent evaluation gives H(f)=E|p(Z)|, where T=H(f)². With W₀(x,y)=π⁻¹e^{−(x²+y²)}, casting z=x+iy (or its conjugate, depending on Bargmann convention) gives
   W_f/W₀ = B[p](z),     B[p](z)=Σ_{k=0}^{deg p} (−½)^k |p^{(k)}(z)|²/k!.
To fix harmless orientation signs, the generating test is p(z)=e^{a z} and q(z)=e^{b z}: with the holomorphic argument chosen consistently the normalized cross symbol is exp(a z+conj(bz)−a conjugate(b)/2). Differentiate in a,conj b at 0 to get the finite polynomial identity including the factorial. For p(z)=√2 z this is 2|z|²−1. Equivalently B[p](z)=E_U[p(z+U/√2)conj(p(z−U/√2))] for standard complex Gaussian U, using E U^k conjugate(U)^j=1_{k=j}k!. Thus the single-mode inequality is equivalent on polynomials to
   E_Z |B[p](Z)| ≤ (E|p(Z)|)² .
Known Fejér density and conjugate bilinear continuity extend a polynomial inequality to finite-H states; the displayed derivative series is not asserted to converge absolutely pointwise for unrestricted entire functions. This is a rank-one real half-contracted Wick square; unrestricted complex cross-Wigner L¹ ≤H(f)H(g) fails for oppositely squeezed Gaussians, so a generic complex bilinear Hölder inequality at this endpoint cannot prove the displayed inequality.

For Φ(z,u)=p((z+u)/√2)conj(p((z−u)/√2)), the real orthogonal mixing of independent complex Gaussians gives E|Φ|=(E|p|)² and E_U Φ(z,U)=B[p](z/√2). Consequently the *exact* target is that the nonnegative integrated conditional-phase loss
   E_Z( E_U|Φ(Z,U)|−|E_U Φ(Z,U)| )
dominates
   E_Z |B[p](Z)| − E_Z |B[p](Z/√2)|
     =∫[1−2 exp(−|z|²)] |B[p](z)| dγ(z).
The half-scale bound by itself always follows from triangle, but the scale cannot simply be omitted: for p(z)=z, E|B[p](Z)|=2e^(−1/2)−1/2 while E|B[p](Z/√2)|=1/e (variance test); these are unequal. The first follows from E|X−a|=a−1+2e^(−a) for a unit-mean exponential X. Both sides of the original conjecture for this particular p do obey it. Heterodyne phase loss has to fund the expansion; it is not a mere monotonicity of the output norm. The t-Wick literature, e.g. https://math.osu.edu/sites/math.osu.edu/files/HolderInequalities.pdf, uses Γ dilations and does not establish this unshrunk diagonal endpoint.

## 2. Exact center-by-center parity bookkeeping: why a direct stronger inequality fails
Use physical coherent complex coordinates u=(x+iy)/√2. Let F_u be the Bargmann function of D(−u)f; write F_u=e_u+o_u as the orthogonal decomposition into even and odd power series, and δ_u=||e_u||₂²−||o_u||₂². Define
    I(u)=∫ e^{−|v|²} |F_u(v)F_u(−v)| d²v/π,
    P(u)=|F_u(0)|² .
Multiplying the independent Gaussian coherent amplitudes in H² then changing a=u+v,b=u−v (Jacobian 4) gives T=∫ I(u)d²u/π. The submean property of the *holomorphic* product F_u(v)F_u(−v) gives I(u)≥P(u), and ∫P(u)d²u/π=||f||₂². Physical parity and normalization give A=2∫|δ_u|d²u/π and ∫δ_u d²u/π=||f||₂²/2. Exact reformulation:
   T−A=∫[I(u)−P(u)−4(−δ_u)_+]d²u/π.
Pointwise I≥|δ| follows from |e²−o²|≥||e|²−|o|²|. But the sought integrand is not pointwise nonnegative. At the origin of *any* normalized odd fixed-parity state, P=0, I=1, δ=−1, hence its integrand is −3. For odd Fock polynomials it is continuous and fails on a neighborhood, not only on a null set. This is not a conjecture counterexample: negative-center mass must borrow surplus from other centers. This obstruction is different from (and does not rely on) a separate counterexample to Gaussian-smoothed pointwise order.

## 3. Exact sharp real cross inequality for all pure Gaussian pairs, including arbitrary relative displacement
A sufficient stronger statement for F19 is
   sup_θ ||Re(e^{iθ} W(f,g))||₁ ≤ H(f)H(g).                           (RC)
It restricts to real signed test symbols and does not follow from the known optimal bound on complex cross moduli. Here we prove (RC) for any two pure one-mode Gaussian wavefunctions and all their displacements, widths, rotations and phase chirps; no separation limit. This result concerns a test of a candidate approach, not the non-Gaussian auto-Wigner target.

For centered normalized inputs with covariance-shape matrices G₁,G₂ real positive, det=1, W_i(r)=π⁻¹e^{−rᵀG_i r}, let eigenpairs of G_i be e^{±2s_i}, s_i≥0. Explicit Gaussian integrals (Nistal, pinned source below) give H_i²=cosh s_i and
   C:=||W(f,g)||₁²=√det(G₁+G₂)/2 ≥1.
One has C≤cosh(s₁+s₂): det(G₁+G₂)=2+tr(G₁⁻¹G₂), and aligning descending eigenvalues maximizes the latter trace at 2cosh(2s₁+2s₂). Thus
   H₁²H₂²=½[cosh(s₁+s₂)+cosh(s₁−s₂)] ≥(C+1)/2 .
The H_i and C are unchanged by the individual displacements of the original Gaussians. A common linear symplectic transformation preserves the real-cross L¹ and C, though not H_i; retain the original H lower bound just computed. Such a transformation can arrange the two shape matrices as diag(e^{−2s},e^{2s}) and diag(e^{2s},e^{−2s}), with C=cosh(2s). Indeed whiten G₁ to I by a determinant-one real congruence, rotate and diagonalize the transformed G₂, and take half the needed common squeeze to center their logarithmic eigenvalues. In two real dimensions every determinant-one transformation is symplectic.

In these balanced coordinates the *normalized modulus density* of the cross Wigner is an isotropic Gaussian with each variance C/2; shift its centroid to zero, and call its random position (X,Y). Its phase is θ₀ ±2 tanh(2s)XY + λX+μY. For zero displacement this follows by a one-dimensional Gaussian integration in the physical Wigner formula, or Nistal's equations for opposite widths. Weyl displacement covariance adds exactly an arbitrary linear phase and a translation. Thus
   |E exp(2i phase)| ≤ [1+4 sinh²(2s)]^(−1/2)
                       =(4C²−3)^(−1/2) ≤ 1/C.
The supremum over the linear terms is at zero: completing the square in the Gaussian characteristic integral multiplies the zero-linear value by exp[−vᵀ Re((Σ⁻¹−iB)⁻¹) v/2]≤1, since that real part is positive definite. Alternatively condition on X or Y, integrate a real shifted Gaussian, then complete the square; both give the same damping. With zero linear term the product-normal characteristic E exp(itXY)=(1+t²(C/2)²)⁻¹/² confirms the factor 4.

By Cauchy–Schwarz applied to the probability density |W|/||W||₁,
   ||Re(e^{iθ}W)||₁² ≤ C·E cos²(θ+phase)
                     ≤ (C/2)[1+(4C²−3)^(-1/2)]
                     ≤ (C+1)/2 ≤ H₁²H₂² .
This proves (RC) on the whole Gaussian pair orbit. The last middle bound is strict for C>1. For C=1, both shapes agree; non-identical centers give a nonconstant linear phase and strictness. If the shape agrees but is squeezed, the H product bound is strict as well. Equality for normalized pairs is possible only for the same coherent state up to constant phase (the real-part phase can then be aligned). As a complementary exact test, if one input is a coherent state and the other arbitrary, even ||W(f,c_z)||₁=H(f) by a direct rescaling of A_f; chirps and the displacement phase do not change the modulus. None of this proves (RC) for arbitrary pairs.

## References
Original F19 question: https://arxiv.org/abs/2611.30969 ; catalogue/status: https://openquantumproblems.com/p/F19 . For cross Gaussian integrals, units and the complex bilinear obstruction see Nistal (unpublished), https://raw.githubusercontent.com/n1stal/conjecture-lab/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex (Secs. 2–3). The Hermitian Gaussian calculus and Mehler/Wick formulas themselves are classical. No priority claim.