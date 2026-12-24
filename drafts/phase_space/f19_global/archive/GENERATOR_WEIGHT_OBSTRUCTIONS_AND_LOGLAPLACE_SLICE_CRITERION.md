# Generator weight obstructions and log-Laplace slice criterion
24 December 2026, private F19 proof lane. These are exact structural results about the auxiliary thermal generator, not a solution of E_t monotonicity, E_1 <= 2M, or F19=S=1.

Companion to THERMAL_LOCALIZATION_GENERATOR_AND_AFFINE_ONE_STAR_MONOTONICITY.md and PHYSICAL_CONDITIONAL_THERMAL_RATIO_AND_FRACTIONAL_ROOT_OBSTRUCTION.md. Use the same ordinary Bargmann notation and dmu(s)=d^2s/pi. Let a_n(s) be the relative coefficients of an actual identical-copy input, m^2=sum|a_n|^2, e=sum 2^-n |a_n|^2, L=sum n|a_n|^2 and L_D=sum n2^-n|a_n|^2. All relative occupations are even. The generator at t=1 is twice E'_1 = integral G(s), G=2 L_D/m-e L/m^3. Write A=2 L_D m^2-eL. Then G=A/m^3.

## 1. Exact global obstruction to clearing the weight
One possible route was to establish integral A<=0 as an integrated four-copy operator inequality, then try to recover the sign with the positive weight m^-3. In fact even the unweighted integral has the OPPOSITE sign for the exact finite polynomial input F(z)=z.

Put u=|s|^2/2. Its physical conditional slice is eta_s(w)=e^-u (s^2-w^2)/2. Hence
    m^2=e^-2u(u^2+1/2), e=e^-2u(u^2+1/8),
    L=e^-2u, L_D=e^-2u/4.
Direct substitution gives A=e^-4u(1/8-u^2/2), and dmu(s) gives the radial measure 2du. Therefore
    integral A = 2[(1/8)/4-(1/2)(2/4^3)] = +1/32.
This really includes the full plane and all center photon sectors; no localization or truncation. Yet weighted integral G is strictly NEGATIVE by the independently verified complete affine one-star theorem in the companion. Thus the physical weight m^-3 changes the integrated sign, not merely a small error term. No unweighted quartic positivity/negative-generator theorem of this form can be correct.

## 2. Every fixed finite collection of occupations can have individually positive integrated signed generator contributions, for finite physical polynomials
Write r_s=e/m^2 and y_k=|a_k|^2/m. Then G=sum_{k>=2 even} k(2^{1-k}-r_s)y_k. One might hope to establish integral (2^{1-k}-r_s)y_k<=0 separately. Even fixing a finite initial band of occupations does not work.

Use the normalized even cat f_alpha=c(|alpha>+|-alpha>) with real alpha>0, c=(2+2e^{-2alpha^2})^-1/2. Put beta=sqrt(2)alpha. Its conditional vector is exactly
    eta_s=c^2 e^{-|s|^2/2}[D_s|0>+|beta>+|-beta>],
    D_s=2e^{-beta^2/2}cosh(beta s).
Let M_s be the bracket's norm. Projection off vacuum gives
    M_s^2 >= 2+2e^{-2beta^2}-4e^{-beta^2},
so M_s is uniformly bounded away from zero for beta large. At every fixed complex s, D_s->0, M_s->sqrt(2); the thermal quadratic form of the bracket tends to zero (the cat contribution is bounded by 2e^{-beta^2/2}+2e^{-3beta^2/2}, the vacuum term and cross terms vanish). Consequently r_s->0 pointwise and 0<=r_s<=1. For each fixed even k>=2,
    |a_k| = K_beta e^{-|s|^2/2}, K_beta=2c^2 e^{-beta^2/2} beta^k/sqrt(k!),
    y_k=(K_beta^2/c^2)e^{-|s|^2/2}/M_s.
The normalized y_k integration density therefore converges in L1 to normalized e^{-|s|^2/2}; dominated convergence uses the uniform lower bound on M_s. It follows that
    [integral (2^{1-k}-r_s)y_k]/[integral y_k] -> 2^{1-k}>0.
For any fixed finite set of even k, all these integrals are simultaneously positive for sufficiently large beta.

This obstruction also holds inside the domain of finite physical polynomial inputs. Fix beta large enough for the finite set, then approximate this cat by its finite normalized Fock truncations f_d. Their conditional slices converge pointwise in Hilbert norm by bounded coherent partial evaluation on the two-copy beam-splitter state. For a fixed k, |(2^{1-k}-r_s)y_k| <= |a_k| <= q^{-k}||q^N eta_s|| for any fixed 0<q<1. The majorants on the right converge in L1 because the bilinear integrated estimate (2) of ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md controls the tensor difference by C_q ||f_d-f|| (||f_d||+||f||). The signed k integral then converges by moving-majorant dominated convergence (the term is continuously zero when the whole slice vanishes). Thus strict positivity persists for sufficiently large finite d. This is a generator-specific strengthening of the earlier fixed-occupation excess obstruction. It does not refute the full aggregate generator.

## 3. Exact sufficient condition via log-convexity in the thermal scale
For any slice eta with convergent B(t)=<eta,t^N eta> and B(t)>0, define R(t)=B(t/2)/sqrt(B(t)). Then
    d/dt log R(t) = (1/2)[(log B)'(t/2)-(log B)'(t)].
Thus log-convexity of B on [t/2,t] suffices for a nonpositive slice generator. Equivalently, in the occupation law tilted by t, d² log B/dt²=(Var_t(N)-E_t N)/t²; a sufficient criterion is the super-Poisson variance inequality throughout that interval.

This gives an exact stronger pointwise theorem for the earlier coherent-superposition sufficient class. If eta=sum b_i|lambda_i> with real collinear coherent labels (a common phase-space rotation may make them real) and common-phase coefficients, take b_i>=0. Then
    B(t)=sum_{i,j} b_i b_j exp[-(lambda_i^2+lambda_j^2)/2] exp(t lambda_i lambda_j).
It is a positive Laplace transform of a finite measure of real frequencies. Differentiating its logarithm twice gives the variance of lambda_i lambda_j under nonnegative weights, so log-convexity holds for every real t. Hence R(t) is nonincreasing for all t>=0 (indeed, strictly decreasing on positive t when the Laplace frequencies are nonconstant). This includes any finite positive even collinear cat in the slice, and the zero-temperature value R(0)=|a_0| if a_0 is nonzero. It is not a global theorem for collinear coherent input superpositions: at complex center s, the physical conditional coherent coefficients gain different complex phases from the pair sums. Nor can arbitrary polynomial slices be log-convex on all positive t: a pure excited monomial at a vacuum-zero center has B(t) proportional to t^n.

## Conclusion
The sign cannot come from independently bounding fixed occupation bands or an unweighted four-copy inequality. Both obstructions are within actual physical states; the first is already degree one, the second admits finite polynomial witnesses simultaneously for any prescribed finite band. At least one genuinely coupled estimate controlling the m^-3 spatial weight and the remaining excitation spectrum is necessary. No valid bridge from these results to the all-state auxiliary sign or S=1 is identified.

