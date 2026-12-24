# F19: sharp Wigner–Husimi inequality for the Gaussian orbit of stellar rank one
Independent Poisson / Beta integer certificate, 2026-12-23. Private working proof; not the all-states problem, not submitted.

## Claim and units
For a pure one-mode state in the Gaussian-unitary orbit of span{|0>,|1>}, the sharp inequality J(f)≤A(f)^2 holds, strictly unless f is coherent. This includes arbitrary one-mode displacements, rotations, squeezes and squeeze phases, not just the bare two-level state. It extends to convex mixtures of this class (pure-state ensembles with the relevant integrals finite; an infinite RHS is trivial) by convexity of J and concavity of the squared root-Husimi integral. This is a restricted theorem, not a statement about arbitrary one-mode states. Pure nonzero Gaussian times a linear Bargmann polynomial is the same class, usually called stellar rank zero or one. No independent priority claim. For strictness of a mixture: positive weight on noncoherent components gives strictness by integration of strictly positive deficits; a mixture of only coherent states has J=1, A²≥1, equality only if their Husimi densities agree almost everywhere (strict Cauchy–Schwarz in the concavity proof), hence all are the same coherent state.

In coherent coordinates z=(x+ip)/sqrt(2), J is the integral of the absolute Wigner function with vacuum W0(z)=2 exp(−2|z|²)/pi. Let A(f)=∫|<z|f>|d²z/(2pi), so coherent states have A=1. Both sides scale equally in |f|². The paper's RHS equals A(f)^2.

## Exact reduction
Displacements and rotations preserve J and A. Every non-Gaussian member can be written, up to irrelevant outer displacement and rotation and common scale, as a squeeze acting on a|0>+exp(iφ)|1>, a≥0. Set t=tanh(squeeze magnitude), 0≤t<1. Physical Gaussian changes preserve J. For the unsqueezed input W=W0(|2z+a|²−1), after a rotation. Thus J=1+a²+V(a), where
  V(a)=(1/pi)∫_{|v|<1}(1−|v|²) exp(−|v−a|²/2) d²v.
This is twice the negative mass; the factor is fixed by z→v=2z+a. In particular V(0)=4 exp(−1/2)−2.

The squeezed Bargmann amplitude, after rotation conventions, is (cosh s)^−1/2 exp(t z²/2) times (a+exp(iφ) z/cosh s). Integration against exp(−|z|²/2)d²z/(2pi) yields
  A²= (1−t²)^−1/2 [ E |a_vector + (√(1+t) X, √(1−t) Y)| ]²
with independent real standard Gaussians. At fixed a=|a_vector| and t, the expectation is smallest when a lies along the first (largest variance) axis. In the subordination formula sqrt(x)=(2√pi)^−1 ∫₀^∞(1−exp(−v x))v^−3/2 dv, the Gaussian Laplace factor has a fixed determinant prefactor and exponent −v[a_x²/(1+2v(1+t))+a_y²/(1+2v(1−t))]. Aligning a with the major axis maximizes this factor at every v, as required.

## Rigorous Wigner upper function
In polar form, V(a)=2 exp(−a²/2)∫₀¹ r(1−r²)exp(−r²/2)I₀(ar)dr. Delete exp(−r²/2), insert the positive series of I₀, integrate each power:
  V(a)≤U(a)=exp(−a²/2) Σ_{k≥0}(a²/4)^k/[(k!)²(k+1)(k+2)].
The majorant itself is nonincreasing: it is the convolution of the Gaussian with the radially nonincreasing, nonnegative compact density proportional to exp(r²/2)(1−r²)_+. The radial convolution monotonicity follows by writing both functions as positive mixtures of indicators of concentric disks; intersection area decreases when center distance increases. For a>0, (log U)'≤1−a, since I₀'(ar)≤I₀(ar) by its positive integral over the angle and r≤1.

## Rectangle lower bound, with no special-function evaluation
Take a box a∈[l,u], t∈[s,t1]. Let X0=1+s, Y0=1−t1. Gaussian convolution and convexity of the Euclidean norm imply that reducing either variance reduces its expected norm, so the corner covariance diag(X0,Y0) is a valid lower bound throughout. The expectation is convex and even in a, hence nondecreasing for a≥0; put a=l. Keep the outside multiplier at its minimum (1−s²)^−1/2.

Expand the noncentral chi-squared variable (l/√X0+Z)² as the standard mixture χ²_(2K+1), K~Poisson(μ), μ=l²/(2X0). This follows directly by expanding the Laplace transform exp(−l²v/[X0(1+2v)])/(1+2v)^{1/2} in Poisson powers. An independent χ²_1 accounts for the other coordinate. Given K=k, the sum has χ²_(2k+2) law; the proportion from the second variable is an independent Beta(1/2,k+1/2) variable B, by the product Gamma change of variables. Thus the conditional mean norm is
  √(pi X0/2) (3/2)_k/k! · E sqrt(1−(1−Y0/X0) B).
The identity sqrt(1−x)=1−x/2−x²/[2(1+sqrt(1−x))²] for 0≤x≤1, and sqrt(v)≥2v/(1+v), give the conditional multiplier lower bound
  1−Z/(k+1)−q/[(k+1)(k+2)],
  Z=(1−Y0/X0)/4,   q=(3/8)[(X0−Y0)/(X0+Y0)]².
Indeed E B=1/(2(k+1)), E B²=3/(4(k+1)(k+2)). This bound remains positive even if Y0=0 (upper endpoint t1=1 is safe). Keeping nonnegative k=0,...,44 yields a single explicit lower bound Mlo on the mean; compare Mlo²/√(1−s²) against 1+u²+U(l).

## Cover for 0≤a≤9/2 and arbitrary finite squeezing
The companion JS verifier uses outward integer intervals with scale S=2^96. It includes a rational lower bound for pi confirmed by two alternating arctangent sums (Machin), directed exponential enclosures via 80 positive Taylor terms for exp(x) and inversion, exact integer square-root enclosure, a geometric tail on U after k=35, and a positive lower Poisson sum with no unaccounted negative tail. Decisions use only integers; a remaining Math.ceil/Math.max computes bit lengths or counts (integers smaller than 300), never a noninteger estimate for a mathematical bound. Interval subdivisions bisect on the common dyadic lattice; maximum depth 23, far below the 96-bit grid. Both dimensions cover endpoints. All t<1 are covered; t1=1 only enters the covariance lower bound, not the divergent factor at s=1.
Result: 119133 nodes, 59567 positive leaves, maximum depth 23. Smallest proved box margin 4497925157237779848792/2^96 > 5.6771e−8 in unnormalized units. Deliberately multiplying the target by at least 1.001 at a=4.5,t=.045 fails the local lower-bound check. This negative control concerns the test, not the original inequality.

## Uniform analytic tail for a≥9/2
Here normalize f. Let u(z)=|<z|f>|² and dν=d²z/pi. Then ∫u dν=1 and A=∫√u dν/2. On [0,1] the function −√u−u²/8 is convex, since its second derivative is (u^−3/2−1)/4 on (0,1]. Comparing to the coherent state via the generalized Wehrl / Husimi majorization gives
  A²−1≥∫√u dν−2≥(1/2−∫u²dν)/8=(1−P_rel,0)/16.
The first step uses A≥1. The second uses the coherent moments 2 and 1/2. P_rel,0=2∫u²dν is exactly the probability of vacuum at the difference output of the balanced beam splitter applied to f⊗f, since the product coherent vector |z,z> becomes |√2z,0>. This step is valid for any pure state with finite A.

Common single-mode homogeneous Gaussian transforms on the two inputs commute with a real balanced beam splitter (up to irrelevant phase), and identical displacements affect only the sum output; relative-state largest eigenvalue is unchanged. For the unsqueezed normalized state the beam-splitter output is
  [(a²|0>+√2 a|1>+|2>/√2)⊗|0>−|0>⊗|2>/√2]/(1+a²),
up to conventional relative phases. The reduced relative state has determinant d=(a²+1/4)/(1+a²)^4 on its 2D support. Since 1−P≥1−λmax≥d, multiplication back to unnormalized units gives
  A(f_unnorm)²−(1+a²) ≥ L(a)=(a²+1/4)/(16(1+a²)^3).
Since (log L)'=2a/(a²+1/4)−6a/(1+a²)≥−6/a and (log U)'≤1−a, the quotient U/L is nonincreasing for a≥3. The exact verifier proves L(9/2)−U(9/2)≥3906338549458604251405199/2^96>4.930e−5. Thus strictness on this whole tail, without an upper cutoff on a or squeezing.
For rank zero (no photon term), J=1 and the pure Gaussian has A²=cosh(s) at unit norm, with equality precisely without squeezing.

Sources: https://openquantumproblems.com/p/F19, original https://arxiv.org/abs/2611.30969, generalized Wehrl inequality sources and comparison background https://arxiv.org/abs/2307.14089 . Reproduction: node verify_rank1_poisson_beta.js; the JSON output is the integer certificate result. Empirical scans are not inputs.