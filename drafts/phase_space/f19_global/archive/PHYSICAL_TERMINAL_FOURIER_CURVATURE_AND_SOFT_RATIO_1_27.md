# Exact terminal soft-chi-square ratio and forced terminal loss at true auxiliary maxima

Private F19 auxiliary theorem. It covers arbitrary finite-H one-mode states whose coherent-amplitude modulus belongs to the ordinary real Sobolev H², with no finite stellar-rank assumption. It also gives a terminal-loss necessity at actual supercritical auxiliary maxima with simple stellar roots. It does not prove the global F19 constant 1 or an all-state coarse-step generator sign.

Conventions: dmu(z)=d²z/pi, p=e^{-|z|²/2}|F(z)|, M=integral p², H=integral p/2, T=H², D=T−M, I=integral w²/K, X=I−M/3, Phi_c=cD−X, G_(r,x)=D(x)r^N D(-x), A_r=(1-r²) integral in x over outputs G_(r,x). P_t=exp(t Delta) is the ordinary two-dimensional heat semigroup with normalized kernel exp(-|z|²/(4t))/(4t) relative to dmu. The letter D(x) here means Weyl displacement only when an argument is displayed.

## 1. Exact Fourier representation and a second-order terminal spectral law

For all finite-H inputs with 0<r<1 and t=r²/(1-r²),
    A_r D = (1+t) integral p P_t p dmu − M.
Indeed the already audited formula A_rT=(1+a) integral K_a, a=r^-2−1, with K_a(m)=integral exp(-a|b|²)p(m+b)p(m−b)dmu(b), transforms by u=m+b,v=m−b, real Jacobian 4, into (1+a)/a integral p P_(1/a)p. The mass identity A_rM=M completes the formula.

The gradient norm of every physical p is exactly M:
    integral |grad p|² dmu = M.
Off the isolated zero set put xi=F'/F and eta=xi−conj z. Then |grad p|²=p²|eta|² and Delta(p²)=4p²(|eta|²−1). The latter identity is distributional across zeros, because p² is smooth and p²|eta|² is locally continuous there. Use compact radial cutoff chi_R increasing to one with |Delta chi_R|=O(R^-2) and integration in the distribution identity. Since p² integrable, the nonnegative score term converges by monotone convergence to M. The weak first derivative of p is its classical off-zero derivative (p locally Lipschitz, gradient locally integrable); thus p belongs to Sobolev H¹ for every nonzero finite-H input.

Under normalized Fourier energy probability rho(dk)=|hat p(k)|² dk/integral |hat p|², with kernel convention exp(-i k.x), Plancherel gives E_rho|k|²=1 and
    A_r D/M = (1+t) E_rho exp(-t|k|²)−1.
This holds at every t>0, not just in asymptotics. By e^-y=1-y+y² integral_0^1 (1-u)e^-uy du, the second-order remainder is nonnegative and monotone as t decreases. Consequently
    lim_(r->0) r^-4 A_r D = (1/2)||Delta p||²−M,
in the extended sense; the right side is +infinity when p is not Sobolev H². Norms here are relative to dmu. Indeed r⁴=t²/(1+t)², the finite first moment is exactly one, and the remainder/t² tends monotonically to E|k|⁴/2. This extends merely knowing A_r D=O(r²), and needs no oscillator moment assumptions.

## 2. Physical curvature identity in the finite terminal-energy sector

If p belongs to Sobolev H², none of the stellar roots is simple: at a simple root, p=|z-z0| times a smooth positive factor and Delta p has a nonzero 1/|z-z0| singularity, not square-integrable in dimension two.

In this sector,
    ||Delta p||² = 2M + integral p²|xi'|² dmu.
For proof, off the zeros,
    Delta p=p(|eta|²−2),
    4 partial_zz p=p(eta²+2xi'),
    4 partial_zbarz p=p(|eta|²−2).
These formulas for second derivatives hold a.e. for an H² input. The first implies p eta² in L², and the second then implies p xi' in L². The equality
    ||partial_zz p||₂²=||partial_zbarz p||₂²
is exact by Fourier multipliers, both having modulus |k|²/4. Expanding and using integral p²|eta|²=M yields
    Re integral p² xi' conj(eta)² = −integral p² |xi'|².
Independently integrate the holomorphic-coordinate derivative
    partial_z(p² eta conj(eta)²)
       =p²(|eta|⁴+xi' conj(eta)²−2|eta|²).
At a zero of multiplicity n≥2 the undifferentiated flux is O(|z-z0|^(2n−3)), so excising tiny circles around all finitely many roots on each compact domain produces no residue. At infinity the undifferentiated flux is L1 by Holder using p²|eta|⁴ integrable and p² integrable; compact cutoffs then remove boundary terms. All differentiated terms are integrable by the proved L² facts. Thus integral p²|eta|⁴ = 2M+integral p²|xi'|². Finally ||Delta p||²=integral p²(|eta|²−2)² = integral p²|eta|⁴, again using the fixed gradient norm. This gives the single physical curvature budget
    lim_(r->0) r^-4 A_rD = (1/2) integral p²|xi'|².
The integral is strictly positive for a genuinely noncoherent nonzero state: if zero, xi'=0 off the zeros, implying F=a exp(bz), hence coherent. This identity is asserted here only for p∈H²; simple roots certainly force divergence of both sides of the terminal budget.

## 3. Pointwise Gaussian-filter jet at almost every x, any input

Fix x outside the zero set. Let G(z)=exp(-|x|²/2-conj(x)z)F(x+z), so G is the displaced physical Bargmann symbol, G(0)≠0 and |G(0)|=p(x). The localization output is, up to a displacement, G(r z). Set b=G'(0)/G(0) and kappa=(G'/G)'(0)=xi'(x). Its maximum-amplitude coherent center y(r) satisfies
    conj(y)=r G'(r y)/G(r y), y(r)=r conj(b)+O(r³).
For fixed x, analytic implicit function at (r,y)=(0,0) gives this local unique solution; it is the global maximum for all sufficiently small r because the amplitudes e^{-|z|²/2}G(rz) converge uniformly to the vacuum Gaussian times G(0) and their log has strictly negative real Hessian on a fixed small neighborhood of 0 for r small. Uniform convergence follows from the Fock point bound |G(z)|<=||f||exp(|z|²/2) and local convergence; the same bound gives Gaussian tails. A displacement to this center and division by its nonzero constant gives a normalized Bargmann symbol
    1+h_r(z)=exp[-conj(y)z] G(r(z+y))/G(r y).
Hence h_r(0)=h_r'(0)=0, and
    r^-2 h_r -> kappa z²/2
in L²(Gamma_2), Gamma_2=e^{-|z|²/2}dmu/2, as well as locally uniformly. For detail: on |z|<=r^{-1/8}, take the holomorphic logarithm on a fixed small disk around G(0); the linear term vanishes exactly by the center equation, and log(1+h_r)=r² kappa z²/2+O_x(r³(1+|z|)^3) (the shifted curvature differs by O_x(r²)). Exponentiation has the same quadratic limit with Gaussian-weight integrable polynomial remainder. Outside this disk, the Fock point bound and |y|=O_x(r) give |1+h_r|≤C_x exp(C_x r²|z|²+C_x r|z|), whose squared Gamma_2 tail, even after multiplication by r^-4, tends to zero. This proves the strong assertion without a uniform bound in x.

For clarity incorporate the small denominator exactly. Since h0=h1=0, angular orthogonality makes E_Gamma2 Re h=0. The nonnegative Jensen correction |1+h|−1−Re h is bounded by C |h|² on the entire complex plane, and its fixed-z leading term is (Im h)²/2. Strong L²(Gamma2) convergence of h/r² therefore gives
    [H(1+h_r)²−1]/r⁴ -> |kappa|²,
    ||h_r||²/r⁴ -> |kappa|²/2.
The constants use E_Gamma2 |z|⁴=8 and E_Gamma1 |z|⁴=2; the angular mean of complex z² gives half the square modulus. The normalizing constant at y tends in modulus to p(x). Thus for D_x=D(G_(r,x)f),
    D_x/r⁴ -> d(x):=p(x)² |xi'(x)|²/2.
If kappa=0 the limit is zero.

For X_x=X(G_(r,x)f), the exact inner expansion and nonnegative outer bound of UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md (with the coefficient strengthened in COHERENT_CROSS_HEAT_GAP_AND_UNIFORM_FINITE_STEP_LOCALIZATION.md) now imply
    X_x/r⁴ -> d(x)/27.
Indeed when kappa≠0 the peak normalized perturbation h/sqrt(a), a=H(1+h)²−1, converges in L²(Gamma2) to (kappa/|kappa|) z²/2, whose E2=2 exhausts the Jensen budget. The prior escaping upper x_tail/a<=1/2−E2/4 is then zero, so outer I=o(a). The inner coefficient is i2=10/27 for unit normalized level-2 Fock; subtracting M/3 yields i2−1/3=1/27, and the sole Fock-level gap coefficient is one. This proves exactly the displayed fixed-center limit at arbitrary x with kappa≠0. At kappa=0 use |X|<=C D globally, established in UNIFORM_ALL_STATE_FINITE_STEP_QUOTIENT_AND_STRICT_EXTREMIZER_FILTER.md, and D_x/r⁴->0. No uniform Taylor bound in x or root-free global filter is presupposed.

## 4. Exact integrated terminal ratio for all H² inputs

Assume p∈Sobolev H². By §2 and pointwise convergence §3,
    lim integral (1-r²)D_x/r⁴ dmu(x) = integral d(x)dmu(x).
All integrands are nonnegative. Scheffe therefore gives L1 convergence of (1-r²)D_x/r⁴ to d. With |X_x|<=C D_x and the pointwise X_x/r⁴ limit, one now has L1 convergence of (1-r²)X_x/r⁴ to d/27: the nonnegative D density convergence gives uniform integrability and tightness; the usual dominated-by-L1-convergent sequence lemma applies. In particular for any noncoherent such input,
    lim_(r->0) (A_r I−M/3)/(A_r T−M) = 1/27.
This is for arbitrary infinite stellar rank provided its amplitude lies in H², not just finite Fock polynomial perturbations. It is exact; the actual near-coherent unrestricted bound from prior work was much weaker. No such ratio is asserted here for inputs with non-Sobolev amplitude, for which the fourth-order excess coefficient is infinite.

## 5. Strict necessary terminal loss at actual supercritical maxima, no regularity assumption

Let U=sup X/D and suppose a noncoherent actual maximizer f_* exists with U>1/4. Then Phi_U≥0 for every physical descendant and Phi_U(f_*)=0. Fatou with §3 gives the strong necessary lower bound
    liminf_(r->0) r^-4 A_r Phi_U(f_*)
          >= (U−1/27)/2 integral p_*² |xi_*'|² > 0,
where +infinity is allowed. In particular ANY simple stellar root forces right side +infinity: p²~C|z-z0|² and xi'~−1/(z-z0)², so integrand has logarithmically divergent integral. This is strictly stronger than merely A_rPhi_U>0 at small r; an actual simple-root maximizer cannot have bounded fourth-order scaled terminal defect. If p_*∈Sobolev H², §§2–4 give equality and the exact coefficient (U−1/27)/2 integral p²|xi'|². A prior attainment result ensures such maximizer under the hypothetical U>1/4, but no contradiction is claimed: positivity of the attained deficit is expected, and a global opposite finite-step bound must still use the actual signed Wigner structure. No change to proved global S<1.117420.
