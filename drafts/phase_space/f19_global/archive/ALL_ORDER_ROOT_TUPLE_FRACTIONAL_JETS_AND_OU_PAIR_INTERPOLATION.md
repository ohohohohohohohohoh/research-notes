# All-order root-tuple fractional regularity and exact OU pair interpolation

Private F19 working note. Part I extends the independently audited degree-two result in PAIR_RESOLVED_FRACTIONAL_SQUEEZE_AND_TILT_SCORE_MOMENT_HIERARCHY.md to every fixed differential order, with sharp local exponent. Part II identifies the two-copy Gaussian interpretation of the exact Hermite reserve. Neither is a proof of the all-state sharp constant 1.

## I. All fixed orders of Bargmann jets, without a root-separation hypothesis

Use natural complex Bargmann coordinates. Suppose F is nonzero physical entire with exponentially localized absolute coherent amplitude

$$ A(z)=e^{-|z|^2/2}|F(z)|\le C e^{-\kappa |z|}. $$

This pointwise bound follows for actual centered extremizers from the previously established exponential H moment and the coherent reproducing kernel. Hilbert Bargmann growth gives order <=2 and the zero multiset satisfies N(R)=O(1+R^2). Count each zero with multiplicity, including any at the origin. Fix any integer k>=1, any finite j>=0, any 0<=kappa'<kappa, and any p with

$$ 1<p<1+2/k. $$

Then
$$
\boxed{\int_{\mathbb C}(1+|z|)^j e^{\kappa'|z|} A(z)
 \left(1+\sum_{\ell=1}^k|F^{(\ell)}(z)/F(z)|\right)^p\,d^2z<\infty.}\tag{I.1}
$$

Ratios are evaluated off the discrete zero set. No separation, simplicity or limitation on actual multiplicities is assumed.

### I.1 Uniform root-tuple factor bound

For any center z, magnetically recenter F_z(w)=exp(-bar(z)w-|z|^2/2) F(z+w). On |w|<=2,

$$ |F_z(w)|=e^{|w|^2/2}A(z+w)\le C_1e^{-\kappa|z|}. $$

Choose q<=k members r_1,...,r_q of the stellar multiset with |r_i-z|<=1; a repeated location is allowed only up to its multiplicity. Divide F_z by the q disk-radius-two Blaschke factors

$$ B_i(w)=\frac{2(w-r_i+z)}{4-\overline{(r_i-z)}w}. $$

Each has modulus one on |w|=2 and value of modulus |r_i-z|/2 at zero. The quotient is analytic after removing zeros, with denominator poles outside the disk (equivalently one multiplies by the linear numerator of the reciprocal). By maximum modulus,

$$ A(z)\le C_1 2^{-q}e^{-\kappa|z|}\prod_{i=1}^q |z-r_i|. \tag{I.2} $$

All constants are independent of separations or coincidences among the chosen roots. q=0 is the original envelope, up to a constant.

### I.2 Exact cancellation of repeated-index poles at arbitrary order

On an annulus R<=|z|<=2R (R>=1), take all roots in I_R={r_i:|r_i|<=4R} and put D_R(z)=prod_{i in I_R}(z-r_i), G_R=F/D_R with removable divisions. G_R is nonvanishing on |z|<4R. Hadamard genus-two splitting gives

$$
\frac{G_R'}{G_R}=P_R(z)
=b+2cz+\sum_{0<|r_i|\le4R}(1/r_i+z/r_i^2)
 +\sum_{|r_i|>4R}\frac{z^2}{r_i^2(z-r_i)}.
$$

The roots at zero have been completely accounted for in D_R. For each fixed derivative order l<=k-1, the finite part of P_R and its derivatives are bounded by a polynomial in R, using N(4R)=O(R^2) and the positive minimal nonzero root modulus of the fixed F. On the stated annulus the exterior sum, differentiated l times, is bounded using |z-r|>=|r|/2. The undifferentiated estimate is O(R^2 sum_{|r|>4R}|r|^-3)=O(R); its first derivative is O(R sum |r|^-3)=O(1). For higher fixed l, differentiating z^2/(r^2(z-r)) by Leibniz gives only terms bounded by constants times R^(2-a)|r|^(-(l-a+3)), a<=min(2,l); the dyadic zero count makes all these polynomially bounded. Uniform convergence of these exterior derivatives follows from that same count on the annulus. Thus every fixed relative jet G_R^(v)/G_R, v<=k, is polynomially bounded, by differentiating the logarithmic derivative or using the elementary recursion.

Now Leibniz gives the exact formula
$$
\frac{F^{(\ell)}}{F}
=\sum_{q=0}^{\ell}\binom{\ell}{q}\frac{G_R^{(\ell-q)}}{G_R}\,
 q!\sum_{\substack{I\subset I_R\\ |I|=q}}\prod_{i\in I}(z-r_i)^{-1}.
\tag{I.3}
$$

The subsets are of indices of the multiset, not distinct geometric locations. This is the key cancellation: every term has only distinct-index reciprocal factors. It remains correct at arbitrary multiplicity, where different indices can yield a genuine higher-order pole. For order two it is the familiar cancellation between (F'/F)' and (F'/F)^2, but (I.3) is valid for arbitrary fixed order without having to manage Bell-polynomial cancellations individually.

### I.3 Integrability

Write delta=p-1. The number of tuple terms in (I.3) is polynomial in R (O((1+R)^2k)), and the finite power inequality bounds the p-th power of their sum by the sum of individual p-th powers times another polynomial. Fix one tuple and let q_0<=q<=k be the number of its factors with distance to z at most one. The other reciprocal factors have modulus <=1. By (I.2),

$$
 A(z)\prod_{i\in I}|z-r_i|^{-p}
 \le C_1e^{-\kappa|z|}
       \prod_{i:\,|z-r_i|\le1}|z-r_i|^{-\delta}
 \le \frac{C_1e^{-\kappa|z|}}{q_0}
       \sum_{i:\,|z-r_i|\le1}|z-r_i|^{-q_0\delta}
$$
when q_0>=1, using AM--GM; for q_0=0 retain the envelope. The disk integral of each singular factor is finite, uniformly independently of all separations, since q_0 delta<=k delta<2. This bound can be integrated by splitting the tuple into the finitely many possible near subsets, or by overcounting the fixed tuple's disks. Adding polynomial weights and e^(kappa' |z|) on the annulus gives a per-tuple bound polynomial in R times exp[-(kappa-kappa')R], including q_0=0 where the area is O(R^2). Summing polynomially many tuples, all q,ell and dyadic annuli proves (I.1). The bounded central disk is handled with a fixed larger disk, the same factor argument and the finite near-root set there.

Uniformity under bounded sufficiently small ordinary Bargmann shifts F_a(z)=F(z+a) follows directly. In u=z+a coordinates the amplitude is A_F(u)exp(a dot u-|a|^2/2), and all derivative ratios are translated old ratios; slightly reduce the allowed exponential weight. No independent choice of root separation is necessary.

### I.4 Sharp exponent and consequence for actual high-order variations

The upper endpoint is sharp as an unconditional local integrability statement: take F(z)=z^k, a physical polynomial Bargmann state. Near zero, A~|z|^k and |F^(k)/F|=k!|z|^-k. Its local p-power weighted integral diverges for p>=1+2/k, including logarithmically at equality. Thus an arbitrary-order estimate with a larger exponent requires extra structural input, not merely a better nearest-root bound.

For a real differentiable state path with first Bargmann jet G=sum_{ell=0}^k a_ell(z)F^(ell)(z), polynomial coefficients a_ell, and an O(theta^2) state remainder in (possibly weighted) coherent H norm, the elementary complex modulus estimate for 1<p<2,
$$
 \big||u+v|-|u|-\Re(v\overline u/|u|)\big|
 \le C_p|v|^p/|u|^{p-1},
$$
together with (I.1), gives the fractional Taylor remainder O(|theta|^p) in that H norm's scalar integral and its T=H^2, for all 1<p<min(2,1+2/k). For k=1 the endpoint p=2 is also admissible by the quadratic modulus bound since it remains strictly inside the integrability range. The result is uniform on the small ordinary-shift family. Linear differential-jet perturbations are indeed physical Bargmann inputs: Cauchy estimates on recentered disks and polynomial growth in z bound the jets' absolute coherent amplitudes by polynomial times the original exponential envelope. For nonlinear paths one must separately establish the asserted state Taylor remainder; in particular an arbitrary higher-order Hamiltonian is NOT claimed to act differentiably in exponential coherent H. The proven applications here are regularity tools, not an all-degree sharp inequality.

## II. Exact Gaussian pair interpretation of the heat reserve

For a polynomial P, standard two-dimensional real Gaussian Z, fixed t>0,u, use X(Z)=|P(u+sqrt(t) Z)| and its real orthogonal Hermite chaoses X_k with v_k=E X_k^2, as in HERMITE_CHAOS_CALORIC_RESERVE.md. For q in [-1,1] define
$$
 A(q)=E[X(Z_1)X(Z_2)]=\sum_{k\ge0}q^k v_k,
$$
where the coordinate cross-covariance of the standard Gaussian vectors is qI. This is Mehler's identity, including q=-1 (Z_2=-Z_1) and q=1 by L2 convergence.

Let S_s=exp(-s Delta/4)|P|^2, B(s)=T_t|S_s|(u). For 0<=s<=t put q=1-s/t. Using a shared Gaussian displacement of covariance (t-s)I and independent Gaussian noises of covariance sI in each factor gives
$$
 A(1-s/t)=T_{t-s}\big[(T_s|P|)^2\big](u),\qquad
 A(1-s/t)-B(s)=T_{t-s}V(s,\cdot)(u). \tag{II.1}
$$
The analogous S-weighted margin uses S A(1-s/t)-B(s). In particular this is an exact Gaussian correlation reformulation of the full forward comparison, not a new inequality.

For q<0 the Mehler series still exists, but (II.1) has no positive-time smoothing interpretation. The endpoint q=-1,t=1,u=0 would give a particularly strong *extra* claim B(2)<=A(-1) if one tried to extend the unit-constant comparison over the whole covariance interval. In physical coordinates with coherent overlaps A_f(r)=exp(-|r|^2/4)F(r/sqrt(2)) and F(z)=P(sqrt(2)z), direct substitution yields
$$
 B(2)=2\int e^{-|r|^2}|W_f(r)|\,d^2r,\qquad
 A(-1)=\int|A_f(r)A_f(-r)|\,\frac{d^2r}{2\pi}.
$$
Indeed the Wigner polynomial is S^P_2(2r), and Z=2r converts the normalized Gaussian density to (2/pi)exp(-2|r|^2). This proposed negative-correlation unit bound is exactly the earlier Gaussian-weighted, antipodal-Husimi pointwise dominance, already independently refuted for a vacuum-plus-three-photon polynomial in this project. We do not duplicate that certificate here. Therefore the Hermite reserve cannot simply be extended to signed covariance q and used as a two-sided unit comparison to force a zero endpoint slope. This observation does not rule out a special endpoint comparison on actual optimizers.

No publication, no new all-state endpoint, and no claim of priority. Part I contains the scalable new estimate; Part II records an exact interpretation and its already-known limitation.
