# Exact simple-star logarithmic terminal law for the physical soft chi-square

Companion to PHYSICAL_TERMINAL_FOURIER_CURVATURE_AND_SOFT_RATIO_1_27.md. Keep the same dmu, Sobolev, Wigner, attenuation and (D,X,Phi_c) conventions. This result concerns the actual Gaussian-localized physical functional, not the distinct conditional thermal E functional.

Suppose the only simple zeros of the Bargmann F are finitely many distinct z_i, i=1,...,m with m>=1, and its coherent modulus admits
    p = sum_i c_i chi_i(z)|z-z_i| + h,  h in real Sobolev H²,
where c_i=e^{-|z_i|²/2}|F'(z_i)|>0, and the chi_i are smooth compact cutoffs supported in disjoint disks around z_i, equal one near z_i. For example this hypothesis holds for every finite Bargmann polynomial times an admissible squeezed coherent Gaussian (after Weyl displacement or rotation): at multiple roots the second derivatives of p are bounded by C|z-zi|^(n-2), n>=2, while subtracting c_i |z-zi| at each simple root leaves second derivatives bounded locally (error of order |z-zi|² with bounded angular derivative jets), and elsewhere all second derivatives have Gaussian tails. More generally arbitrary infinite stellar-rank inputs satisfying the displayed remainder assumption are allowed.

**Theorem.**
    A_r D ~ [sum_i c_i²] r⁴ log(1/r),    r->0,
    (A_r I−M/3)/(A_r T−M) -> 1/27.
In particular at an actual auxiliary maximizer U>1/4 in this sector,
    A_r Phi_U ~ (U−1/27)[sum_i c_i²] r⁴ log(1/r).
This is not an assertion that maximizers have finite simple-root set, or the prescribed Sobolev remainder, or that the global endpoint is solved.

## 1. Exact spectral remainder and local heat singularity coefficient

Write t=r²/(1-r²). By the Fourier formula and fixed kinetic integral in the companion note,
    A_rD / t² = (1+t) integral_0^1 (1-v)||Delta P_(vt/2)p||₂² dv − M.    (1)
Indeed the nonnegative spectral Taylor remainder of exp(-t|k|²) is t²|k|⁴ integral_0^1(1-v)exp(-vt|k|²)dv, so Tonelli gives the formula even for non-H² input at positive t. The actual mass term is precisely -M, not a Gaussian convention adjustment.

For every smooth cutoff chi equal one near zero,
    ||P_tau(chi/|z|)||₂² = log(1/tau)+O(1),       tau->0.               (2)
Here norm and heat kernel use dmu=d²z/pi. To prove it, select delta>0 where chi=1 on |z|<=delta. For sqrt(tau)<=rho=|z|<=delta/2, split the heat increment u at |u|=rho/2. Inside, chi/|z+u|=1/|z+u|; first-order Taylor cancels by radial Gaussian symmetry and second derivative is bounded by C/rho³, giving error C tau/rho³. Outside, factor the Gaussian tail to dominate convolution by
    C tau^(-1/2) exp(-c rho²/tau).
For the bound on the remaining convolution of a wider Gaussian with 1/|z|, split the singular integration variable at radius sqrt(tau); Gaussian supremum O(1/tau) times the integral of 1/|z| on that disk is O(tau^-1/2), and outside 1/|z|<=tau^-1/2. The same argument bounds the discarded constant contribution. Thus on the annulus the difference from 1/rho is bounded by C(tau/rho³ + tau^-1/2 exp(-c rho²/tau)). Its squared weighted integral and its product with 1/rho integrated against rho d rho are both O(1). The main annulus integral of rho^-2 is 2 log(delta/(2 sqrt(tau)))=log(1/tau)+O(1). The inner disk rho<sqrt(tau) contributes O(1) by the convolution supremum just established. Outside rho>delta/2 split the input into its part on a smaller disk where the singular support has strictly positive distance from the outside, and the rest which is L². The former heat tail costs O(1) (exponentially small from L¹ input by truncated heat L² norm), the latter O(1) by heat contractivity. This proves (2).

Distributionally Delta(chi|z|)=chi/|z|+bounded compactly supported function, with zero atom at the root because the small-circle flux is O(radius). Hence
    Delta p = sum_i c_i chi_i(z)/|z-z_i| + h1,
where h1∈L². Distinct disjoint root neighborhoods contribute only O(sqrt(log(1/tau)+1)) in each cross term of the smoothed squared norm: split into a neighborhood of either singularity and their complement, using the O(1) exterior L² bound in (2) for one or both members. Cross with h1 has the same bound by Cauchy and heat contraction. Therefore
    ||Delta P_tau p||₂² = [sum_i c_i²] log(1/tau)+O(sqrt(log(1/tau)+1))
as tau->0, with constants depending only on the fixed input. Substitute tau=vt/2 in (1). Integrability of log(1/v) on [0,1] and Cauchy for its square root give an error O(sqrt(log(1/t)+1)); the leading term is
    (sum_i c_i²)/2 * log(1/t)
since integral(1-v)=1/2. As t²/r⁴->1 and log(1/t)/log(1/r)->2, this proves
    A_r D / [r⁴ log(1/r)] -> sum_i c_i².

## 2. Uniform physical local jets in shrinking simple-root annuli

Fix alpha∈(0,1). For each i choose a sufficiently small fixed delta such that zi is only root on that disk, writing F(z)=(z-zi)Q_i(z) with Q_i holomorphic nonzero there. For x in annulus
    r^alpha <= b=|x-zi| <= delta,
put lambda=r/b. Uniformly lambda->0. The companion pointwise peak-centered jet now has a *uniform* version:
    D(G_(r,x)f) = (1+o(1)) r⁴ p(x)²|xi'(x)|²/2,
    X(G_(r,x)f) / D(G_(r,x)f) = 1/27 + o(1).             (3)
Both errors uniform over this annulus, for the fixed input and alpha. Here is justification to rule out nonuniform Taylor breakdown near the root.

In displaced symbol notation G_x(v)=exp(-|x|²/2-conj(x)v)F(x+v), write G_x(v)=(x-zi+v)Q_x(v). On the fixed root disk, |Q_x(0)| bounded below and above and logarithmic derivatives of Q_x bounded uniformly (reduce delta once). Globally Q_i=F/(z-zi) entire and satisfies |Q_i(w)|<=C_i exp(|w|²/2) by the Fock evaluation bound off the unit root disk and continuity on that disk. Hence |Q_x(v)|<=C_i exp(|v|²/2). On |v|<=b/4 logarithmic derivatives of G_x of order j>=1 are bounded by C_j b^-j; the second logarithmic derivative at 0 is xi'(x)=-(x-zi)^-2+(Q_i'/Q_i)'(x), so its modulus is between constants times b^-2. The peak equation conj(y)=r G_x'(r y)/G_x(r y) has a unique small solution |y|<=C lambda by contraction: for y on that disk the derivative bound for its real Lipschitz norm is O(lambda²), and r|G_x'/G_x|<=C lambda. The normalized filtered amplitudes converge uniformly to the vacuum Gaussian over the full x annulus; indeed on fixed z disks their relative perturbations are O(lambda(1+|z|)), while globally G_x(rz)/G_x(0)≤C(1+lambda |z|) exp(r²|z|²/2). Thus the peak lies in a fixed small neighborhood of zero, where strict negative real log-amplitude Hessian follows from the O(lambda²) bound on second holomorphic derivative. This verifies that y is the actual maximizing coherent center, not merely a formal stationary point.

Define beta=r² xi'(x), so |beta| comparable to lambda², and peak normalized symbol
    1+g(z)=exp(-conj(y)z) G_x(r(z+y))/G_x(r y).
Its value and derivative at 0 are one and zero respectively. Uniformly for |z|<=lambda^-1/8, Taylor of the analytic log in the b/4 disk with the linear term canceled exactly gives
    log(1+g)=beta z²/2 + O(lambda³(1+|z|)^3+lambda⁴(1+|z|)^2).
Indeed the shift ry=O(b lambda²) changes the quadratic coefficient by O(lambda⁴) using the third-derivative bound. Exponentiating gives weighted L²(Gamma2) convergence g/beta->z²/2 uniformly; all polynomial remainders have Gaussian integrable envelopes. For the outside tail the Q_x bound and the shifted root factor yield
    |1+g(z)| <= C(1+lambda |z|) exp(C r²|z|²+C lambda |z|+C),
since |x-zi+ry|>=b/2 and Q_x(ry) bounded below. After dividing by |beta| and integrating the squared Gamma2 tail beyond lambda^-1/8 the result tends uniformly to zero. Also the actual scalar at the recentered origin is a factor (1+O(lambda²)) times p(x) in modulus, by the same logarithmic estimate at ry and the Weyl normalization.

As in the companion jet proof, these uniform weighted limits imply H(1+g)²−1sim |beta|², ||g||²sim |beta|²/2, and the exact adaptive inner chi-square expansion with E2=2 and no escaped Jensen area proves X/D->1/27. To see the latter uniform assertion without a uniform remainder claim in that earlier general theorem, if it failed select a violating sequence x_r in the annuli; pass to a convergent phase of beta. The just proved uniform L² convergence g/beta and scalar expansion exactly give the hypotheses of the unrestricted coherent-boundary expansion along that sequence, and E2=2 makes its outer error o(a). Its fixed quadratic level is n=2, yielding the contradiction. This proves (3).

## 3. Capture an arbitrary fraction of the true excess, then close the ratio

Near zi,
    p(x)² |xi'(x)|² = c_i² b^-2 + O(b^-1),
uniformly in angle, since F has a simple factor and Q_i nonzero. In dmu the annulus integral of the main singularity is 2c_i² log(delta/r^alpha), and the error is O(1). Hence (3) implies
    [ (1-r²) integral_(union annuli) D(G_(r,x)f)dmu(x) ] /
      [r⁴ log(1/r)] -> alpha sum_i c_i².
The corresponding X integral limit is exactly 1/27 times this by the uniform ratio in (3). All other localization excess is nonnegative and by §1 its normalized mass tends to (1-alpha) sum_i c_i². The globally established |X|<=C D bounds the residual X integral by C times that mass regardless of what happens at the tiny root cores or distant tails. It follows that the upper and lower limits of (A_r X)/(A_r D) differ from 1/27 by at most (C+1/27)(1-alpha). Finally let alpha increase to one. This proves the full exact simple-star terminal ratio, including genuinely singular amplitudes outside Sobolev H². No unwarranted exchange between all-scale asymptotics and extremization is used.

No external posting. The global generator and original sharp endpoint remain unresolved.
