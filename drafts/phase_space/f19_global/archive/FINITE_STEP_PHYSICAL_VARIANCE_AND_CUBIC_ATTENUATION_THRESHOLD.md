# Two consequences of finite-step localization: variance and the cubic scale

Companion note to COHERENT_CROSS_HEAT_GAP_AND_UNIFORM_FINITE_STEP_LOCALIZATION.md. The first result is an all-state moment bound. The second is a local fixed-polynomial theorem about the finite-step substitute for a disproved generator. Neither claims global monotonicity, S=1, or a counterexample to F19.

## 1. The positive physical score budget controls D

For every finite-H f with finite second coherent-amplitude moment, let U,V be independent with probability density p/(2H) relative to dmu, and Vp=E|U-EU|². Let Btot=integral |b|² p(m+b)p(m-b) dmu(b,m). Then
    Btot-T >= D,  equivalently Vp >= 4-2M/T.
Indeed A_r D <= r² D in the companion theorem, with equality at r=1. Put r²=1/(1+a); A_r D=(1+a) integral exp(-a|b|²)p_+p_- -M. The right derivative at a=0 by integrability of Btot is T-Btot <= -D. Pair coordinates give Btot=T E(|U-V|²)/4=T Vp/2. With the physical score identity in SOFT_CHISQUARE_ALL_SCALE_THERMAL_IDENTITY_AND_GENERATOR_GATE.md this also gives the exact common-denominator estimate
    integral p_+p_- |xi(m+b)-xi(m-b)|² dmu(b,m) >= 4D.
Here xi=F'/F away from the null set of zeros. This controls only the positive score-difference energy, not its signed covariance companion.

## 2. Exact coarse-step quadratic criterion, c=1/4

Let t=r² in (0,1). Write Delta_t Phi=Phi_.25 - A_r Phi_.25. On every fixed finite polynomial perturbation F=1+epsilon h(z), the leading quadratic form is nonnegative in all directions if and only if
    t <= t0=(7+sqrt(497))/32.
For t<t0 it is strictly positive on every direction with a nonzero coefficient at degree >=2. At t=t0 the cubic is an additional quadratic null direction, with no higher-order assertion there. For t>t0 the bare cubic gives actual strict violation of coarse-step monotonicity for sufficiently small nonzero epsilon. This extends the earlier infinitesimal refutation to every t in (t0,1), but neither the condition at t<=t0 nor strictness at t<t0 is asserted uniformly over arbitrary high-degree varying perturbations. The previous companion note separately establishes SOME fixed attenuation with genuine unrestricted near-coherent margin, without giving t0 as a uniform threshold.

Details: For normalized Fock monomial n the exact quadratic coefficient of Phi is
    A_n=(2^(n-1)-1)/4-(i_n-1/3) for n>=1,  A0=A1=0,
where i_n is given in the companion note. In the fixed attenuated and coherently recentered state the perturbing symbol is h(rz+sqrt(1-r²)Z) with Z complex standard Gaussian after weighting by the vacuum mass. For monomial n, orthogonality and binomial coefficients give mean quadratic coefficient sum_{k=0}^n binomial(n,k)t^k(1-t)^(n-k) A_k=E A_B. Rotation diagonalizes the Hermitian quadratic form, and holomorphic second-order cross terms vanish for n>=1 by common angle averaging (vacuum scalar perturbations vanish by homogeneity). Thus the diagonal coefficients of Delta_t Phi are A_n-E A_B. The differentiation under all Gaussian integrals at fixed n,t is exactly the core cut-off and Gaussian tail justification in SOFT_GENERATOR_CUBIC_EXACT_COUNTEREXAMPLE_AND_LOCAL_THRESHOLD.md: retain |Z| up to |epsilon|^(-1/(10d)) and similarly m,b for fixed maximal degree d, apply the second-order finite-Gaussian-polynomial estimates there (local absolute remainder bounded by epsilon³ times polynomial; vacuum denominator lower by submean), and estimated discarded polynomial Gaussian tails are o(epsilon²). Equivalently use the already audited finite-t binomial coefficient calculation in that note. No uniform Taylor estimate over d or t approaching 1 is used.

A2=23/108, A3=21/108, A4=7/4-316/243+1/3 > A2. The audited bound (i_n-i_{n-1})/2^(n-2)<=37/243<1/4 for n>=4 makes A_n increasing there; thus every n>=4 is a strict record vs all preceding coefficients. Hence A_n-E A_B>0 for n>=4 and 0<t<1, and also for n=2. For n=3 it is exactly
    (1-t)(21+21t-48t²)/108,
giving the stated threshold. In particular the half-transmissivity test t=1/2 passes every fixed second-order tangent, unlike derivative testing at t=1. An all-state finite-step sign at even a single t in (0,1) would imply Phi_.25>=0 by positivity, the semigroup, and the terminal limit, but no such global sign has been shown here.
