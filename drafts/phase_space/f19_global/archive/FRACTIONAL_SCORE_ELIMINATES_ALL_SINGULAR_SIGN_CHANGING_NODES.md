# At a genuine ambient F19 maximizer, every sign-changing Wigner zero is regular

Private one-mode research note, 23 December 2026. This removes the possible isotropic double-divisor exception in the companion singular-Hessian test. It is an all-rank *necessary condition* for an extremizer, not a proof of the sharp bound. Isolated nondegenerate definite contacts are not excluded. The procedure does not assert that no pure Wigner function away from the optimizer class can have a critical crossing or a complex-fiber divisor.

## 1. A fractional score bound for every holomorphic function

Let F be bounded and holomorphic in D(0,2), not identically zero. For integer k≥1 and 0<q<2/k,
\[
 \int_{|z|<1} {|F^{(k)}(z)|^{1+q}\over |F(z)|^q}\,d²z
 \le C_{k,q}\|F\|_{L^\infty(D(0,2))}.                                \tag{1}
\]
Values at isolated zeros do not affect the integral. The quotient is homogeneous of degree one, so normalize the sup to 1. Write F=G∏_{j=1}^N B_{a_j} extracting all its zeros in |a|<3/2 with multiplicity, using disk-radius-two Blaschke factors B_a(z)=2(z−a)/(4−conj(a)z) up to immaterial phases. The number N is finite even in the open 3/2 disk because F is analytic on the larger disk. Then |G|≤1 on D(0,2), by dividing a bounded disk function by a finite inner factor; G has no zeros in D(0,3/2). On |z|≤1 these factors obey
\[
 c|z-a|\le |B_a(z)|\le \theta<1,\quad |B_a^{(j)}(z)|\le C_j\;(1\le j\le k),
\]
uniformly in |a|≤3/2 (upper bound θ=10/11 suffices). For the zero-free G, the real part of −log G is nonnegative. The disk Carathéodory derivative estimate on a fixed-radius disk about z gives |(log G)^{(j)}(z)|≤C_j(−log|G(z)|) for 1≤j≤k. Equivalently this follows by expressing the positive harmonic real part on a surrounding circle and bounding the nonconstant Fourier coefficients by its center value. Consequently for 0≤j≤k,
\[
 |G^{(j)}|^{1+q}/|G|^q
 \le C_{k,q}|G|(1+|\log|G||)^{k(1+q)}\le C'_{k,q}.
\]

Expand the kth derivative F^(k) by assigning its successive derivatives to the N Blaschke factors or G (at most (N+1)^k terms, allowing repetitions). In any one term at most k distinct Blaschke factors, indexed by I, are hit. Its absolute (1+q) power divided by |F|^q is bounded by
\[
 C_{k,q}\,\theta^{N-|I|}\prod_{j\in I}|z-a_j|^{-q}.
\]
Crucially, an unhit factor leaves a *positive* power one; a hit factor pays just the inverse power q even if differentiated many times. Repeated labels may correspond to the same point and the bound still applies. By Hölder the integral of this product on D(0,1) is bounded uniformly in the zero configuration since |I|q≤kq<2. Apply the finite-sum inequality |Σx_j|^{1+q}≤M^qΣ|x_j|^{1+q} to the M terms. A polynomial in (N+1) times θ^{N−k} is bounded, proving (1). No separation, simple-root or lower bound on F is assumed.

For γ=e^{−|z|²/2}d²z/(2π) and every nonnegative integer A one has in particular
\[
 \int (1+|z|)^A {|F^{(k)}|^{1+q}\over |F|^q}\,d\gamma
 \le C_{k,q,A}\int (1+|z|)^{A+k(1+q)}|F(z)|\,d\gamma.                  \tag{2}
\]
To see this, take r(a)=1/[8(1+|a|)]. Rescaling (1) and bounding sup_{D(a,2r)}|F| by C r^{-2}∫_{D(a,3r)}|F| using subharmonicity gives
\[
 \int_{D(a,r)} |F^{(k)}|^{1+q}/|F|^q \,d²z
 \le C_{k,q} r^{-k(1+q)}\int_{D(a,3r)} |F|\,d²z.
\]
Integrate in a against r(a)^{-2}(1+|a|)^A dγ(a) and interchange nonnegative integrals. Whenever |z−a|≤3r(a), r(a) and r(z), the two Gaussian densities and the polynomial weights at a,z are comparable, by absolute constants for radii/Gaussians. The a-disk |a−z|<r(z)/2 is contained in |a−z|<r(a), giving the lower bound in the interchange; the outer set |a−z|≤3r(a) lies in |a−z|≤C r(z) for the upper bound. This proves (2). Exponential weights at any available smaller fixed linear exponent also follow, by the same local comparability. At a true maximizer the previously proved linear exponential moment of |F|dγ supplies the finite right sides for all fixed k,A.

## 2. Variational test and the initial double divisor

Let f be any genuine local/global contact with this analytic localization and the unrestricted local F19 maximizing property, with F its Bargmann function, W its real Wigner function. The centered S-optimizer assumptions suffice. In the lab chart z=√2(x+ip), W is a nonzero Gaussian factor times the real restriction S(z,bar z) of a local holomorphic polarized kernel S(z,w) satisfying Hermitian reflection. The paired Gaussian integral and exponential coherent-amplitude estimates ensure local holomorphic extension near each real point (alternatively use the companion optimizer analytic-tube result and polarization). In this chart
\[
 S_{z^p F^{(k)},F}(z,w)=(z-\partial_w)^p \partial_z^k S(z,w).
 \tag{3}
\]
The anti-Wick Gaussian representation or the Bargmann creation/annihilation commutators prove this exact identity. It holds distributionally first and then pointwise by analyticity for these states and their fixed polynomial/derivative tests.

Write J=∫|W_f|, H=∫|F|dγ, S_*=J/H². At an unconstrained maximum,
\[
 J(f+th)+J(f-th)-2J(f)\le
 S_*[H(f+th)^2+H(f-th)^2-2H(f)^2].                                   \tag{4}
\]
For any 0<q≤1 the scalar Euclidean-norm difference satisfies
\[
 |a+b|+|a-b|-2|a|\le C_q |b|^{1+q}|a|^{-q}.
\]
This follows by taking the smaller of 2|b| and C|b|²/|a|. The sum for H² is accordingly O_h(|t|^{1+q}+t²) whenever ∫|h|^{1+q}|F|^{-q}dγ<∞. Such h has H(h)<∞ by Hölder, hence is an admissible state with J(h)<∞ by the standard bilinear modulation-space bound. When needed, its weighted moments follow identically from (2).

For W(z0)=0, ∇W(z0)=0 with Hessian **not definite**, and any h with nonzero complex W(h,f)(z0), choose its complex phase so v=2Re W(h,f) is bounded below by some b>0 on a small disk. Wigner quadraticity and the triangle inequality give
\[
 J(f+th)+J(f-th)-2J(f)
 \ge 2\int (|t v|-|W|)_+\,dr-2t²J(h).                                \tag{5}
\]
The sublevel set |W|<b t/2 on that disk has area divided by t tending to infinity: substitute z−z0=√t y, and apply Fatou to any successively larger fixed y-disks. The limiting quadratic Hessian form, being indefinite, rank-one semidefinite or zero, has {|Q(y)|<b/2} of infinite area. Coordinate dilations between z and physical r merely change constants. Thus the second difference divided by t² is unbounded. Comparing (4) with q=1 forces W(h,f)(z0)=0 for every finite quadratic-budget h. In particular every h=z^p F qualifies directly, and h=z^p F′ qualifies by (2) with k=q=1. Formula (3), evaluated for all p≥0, is triangular in ∂w and forces S(z0,w), ∂zS(z0,w) identically zero as germs. By Hermitian symmetry this gives divisibility by (z−z0)²(w−bar z0)². This is the initial rank-free Hessian alternative, independently obtained by the coherent-slice route.

## 3. Fractional bootstrap rules out the exceptional divisor at a maximum

Take s≥2 to be the *exact* vanishing order of the holomorphic germ S in its first variable at z0, meaning S=(z−z0)^s U with U(z0,w) not the zero germ. It is finite since S is not the zero germ. Hermitian symmetry forces the order in the second variable at bar z0 to be s as well. Therefore |W(z)|≤C|z−z0|^{2s} on a disk about z0. If W(h,f)(z0)≠0, shrink the disk and choose the phase as in (5). On a subdisk of radius c |t|^{1/(2s)} one has |W|≤b|t|/2, so the lower bound (5) is
\[
 \ge c_h |t|^{1+1/s}-2t² J(h).                                         \tag{6}
\]
Choose q with 1/s<q<min(1,2/s), possible for every s≥2. For all tests h=z^p F^{(s)}, p≥0, estimate (2) gives ∫|h|^{1+q}|F|^{-q}dγ<∞. Their upper bound in (4) is o(|t|^{1+1/s}), inconsistent with (6). Hence all their complex cross Wigner symbols vanish at the same z0. Applying the triangular identity (3) now gives ∂z^s S(z0,w) identically zero, in direct contradiction to the exact-order choice. Thus no nondefinite critical Wigner zero exists at an actual maximizer.

**Geometric consequence.** At each Wigner zero of an actual ambient S-maximizer, either ∇W≠0 and the real nodal set is a regular sign-changing arc locally, or the Hessian is definite, in which case the zero is an isolated, one-sided quadratic contact by Taylor's theorem. In particular there are no crossings, cusps, tangent nodal mergers or vanishing-gradient sign-changing zeros. This is local-in-space regularity; it neither bounds total nodal length or curvature away from compact sets, nor forbids many disjoint regular nodal curves at large radii. Nothing here proves that the remaining possible infinite-stellar maximizer or a strict F19 counterexample cannot exist.
