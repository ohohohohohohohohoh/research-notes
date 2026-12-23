# Exact support certificates at the known decay-rate boundary

**Wenrui Ma — AI-assisted working note, 23 December 2026; not peer reviewed.**

This is a restricted reset mixed-dephasing moment model, complementary to [the Radau endpoint note](RADAU_RIDGE_ESTIMATOR.md). It is an application of classical truncated moment methods, not a new general moment theorem or a solution of [O9](https://openquantumproblems.com/p/O9). In particular, [Chen–Yu](https://arxiv.org/abs/2607.28610) learn Lindbladian coefficients in different access and structural regimes, not this stationary unknown offset. The moment/localizing ingredients are classical ([Curto–Fialkow](https://arxiv.org/abs/math/0507067), [Bertsimas–Popescu](https://doi.org/10.1137/S1052623401399903)).

## Exact boundary-support certificate

Let x=exp(−λτ), a=exp(−hτ)<1, m_j=F(jτ). A physical measure has offset mass b at x=1 and positive moving support in (0,a]. No bound on the number of moving modes is required for this certificate. Define the 2×2 matrix

`C_ij = a m_(i+j) − (1+a)m_(i+j+1) + m_(i+j+2), i,j ∈ {0,1}.`

This is a Gram matrix weighted by (a−x)(1−x), nonnegative on the full allowed support. If C00>0 and det C=0, put u=C01/C00. Then

`∫(a−x)(1−x)(x−u)^2 dμ = C11−C01²/C00 = 0.`

The integrand is nonnegative, with zeros at 1,a,u, hence every representing measure is supported on {u,a,1}. With finite positive moving rates u>0; C00>0 implies a positive amount of interior weight and u<a. If C00=0, support must be {a,1}. Accordingly, under these **exact boundary conditions**, four positive equally spaced readouts (m0=1 known) rule out an additional distinct mobile decay mode for every representing measure. Positive determinant does *not* imply a third mode. In particular, this complements the earlier example showing that distinct larger support can sometimes be hidden; it does not apply to every two-mode distribution.

For noisy observations, do not test rank equality. For any chosen u define S=∫(a−x)(1−x)(x−u)^2 dμ. On the set x≤a−γ and |x−u|≥ρ, the integrand is at least γ(1−a)ρ², so the mobile mass in that set is at most S/[γ(1−a)ρ²]. For simultaneous normalized moment bands of radius ℓ (m0 exact), S≤Ŝ+ℓ times the l1 norm of the nonconstant coefficients of the displayed polynomial. This bound also holds for data-dependent u on the simultaneous event; it may be uninformative and is not exact support identification under noise.

## A cubic lower certificate

For any u∈(0,a), the polynomial

`p(x) = (x−a)(x−u)^2 / [(1−a)(1−u)^2]`

has p(1)=1 and p≤0 on the moving support. Consequently ∫p dμ≤b for *any number* of mobile modes, with equality when the moving support is contained in {u,a}. If the prior physical model additionally promises one mobile rate exactly h, plus another distinct rate and strictly positive masses, three positive fixed integer-grid times suffice in exact arithmetic. Set

`D_j = a m_j − m_(j+1),   u = (D_1−D_2)/(D_0−D_1),`

`b = [m_2−(a+u)m_1+a u]/[(1−a)(1−u)].`

The differences remove the contribution at x=1, the term at a vanishes, and the remaining terms give the ratio u; the last expression integrates (x−a)(x−u) and isolates the mass at 1. Denominators are nonzero in the stated positive, distinct subclass. There is no stability claim as these differences approach zero, and the result does not apply if all rates are merely bounded below but none is known to attain the floor.

## Two fixed reads are insufficient for this subclass

Take τ=1, a=9/10 and h=log(10/9)<1/8, with explicit finite-rate node/mass pairs:

| world | x=1 | x=a=9/10 | other moving node | m_1 | m_2 |
|---|---:|---:|---|---:|---:|
| A | 1/5 | 1/5 | x=7/10, weight 3/5 | 4/5 | 82/125 |
| B | 1/8 | 4/11 | x=17/25, weight 45/88 | 4/5 | 82/125 |

Both worlds have exactly matching m0,m1,m2 and thus indistinguishable raw observation distributions at the two fixed times, under common known visibility and independent resets. Yet T_A(1)=3/4 and T_B(1)=27/35, difference 3/140. No estimator restricted to those two waits can guarantee absolute error strictly below 3/280 with probability greater than 1/2 for both worlds. This is only a lower bound for the fixed t=1,2 menu, not arbitrary adaptive or unequal times. The third moments are 1379/2500 and 3443/6250 respectively, and four moments certify zero determinant of C for each world. In A the polynomial p=(1000x³−2300x²+1750x−441)/9 integrates to exactly 1/5, whereas each individual bound (m_j−a^j)/(1−a^j), j=1,2,3, is negative.

The companion [exact rational verifier](GAP_BOUNDARY_CHECK.js) was independently executed. It reproduces both sequences, the two fixed-read equality, the parameter-recovery formula, the cubic certificate, and the 3/140 target gap. No devices or real measurement records were used. Neither this note nor the complement [triangle interval](TRIANGLE_INTERVAL.md) asserts priority or unrestricted O9 learnability.
