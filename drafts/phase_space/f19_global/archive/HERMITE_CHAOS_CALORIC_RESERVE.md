# Exact Hermite-chaos decomposition of the caloric crossing reserve

Private F19 proof note. This is an identity and a symmetry-sensitive lower bound, not a resolution of the sharp inequality. It supplements SECOND_CONTACT_DUHAMEL_CROSSING_TIME_AND_SADDLE_OBSTRUCTION.md.

## 1. Heat/Fock normalization and martingale representation

Let P be a nonzero holomorphic polynomial on the complex plane with two real coordinates and let T_t=exp(t Delta/2). Thus T_t g(u)=E g(u+sqrt(t) Z), where Z is a standard two-dimensional real Gaussian. Put h_s=T_s|P|. At a fixed t>0 and u, expand the real random variable

$$ X(Z)=|P(u+\sqrt t Z)|=\sum_{k\ge0}X_k(Z) $$

into mutually orthogonal Gaussian Hermite chaoses of total degree k. Write v_k=E|X_k|^2. Here v_0=h_t(u)^2. The magnitude is locally Lipschitz and has polynomial growth, so X is in the first Gaussian Sobolev space and the expansion has finite sum of k v_k.

For 0<s<t set q=(t-s)/t and take independent standard Gaussians Z,Y. Then h_s(u+sqrt(t-s) Z)=E_Y X(sqrt(q)Z+sqrt(1-q)Y); this is the Ornstein--Uhlenbeck semigroup with chaos multiplier q^(k/2). In particular

$$
T_{t-s}\|D^2 h_s\|_F^2(u)
= \frac1{t^2}\sum_{k\ge2}k(k-1)q^{k-2}v_k. \tag{1}
$$

Proof: the derivatives in the Z-variable introduce a scale factor sqrt(t-s) for each derivative. The standard real probabilists' Hermite derivative identity, squared and summed over both coordinate indices, is k(k-1) for chaos k. Derivatives of distinct total chaos degrees remain orthogonal. Applying it to the OU-smoothed X gives (1). Termwise differentiation is justified for q<1 by exponential decay of the multiplier and square integrability; the formula then has the stated finite positive values.

Integrating (1) by Tonelli gives the exact, finite identity

$$
\boxed{\quad I(t,u):=\int_0^t(t-s)T_{t-s}\|D^2h_s\|_F^2(u)\,ds
=\sum_{k\ge2}(k-1)v_k. \quad} \tag{2}
$$

Indeed (t-s)=tq and ds=-t dq, so each nonnegative term integrates to k(k-1) v_k / k.

Equivalently, Gaussian Dirichlet energy gives sum k v_k=t T_t|P'|^2(u) (since |grad |P||^2=|P'|^2 away from the finite zero set), and Parseval gives sum v_k=T_t|P|^2(u). Hence

$$
I(t,u)=t T_t|P'|^2-T_t|P|^2+h_t^2. \tag{3}
$$

This can also be obtained by twice integrating the caloric carre-du-champ identity, but (2) identifies all positive weights. No regularity of Wigner spatial nodes is needed. The initial Hessian of |P| need not be square integrable at a simple zero; the positive-time integral in (2) is still finite.

## 2. Exact relation to the Wigner crossing history

Let S_s=e^(-s Delta/4)|P|^2 and S_{22,s}=e^(-s Delta/4)|P''|^2. Let s_i(z) be its simple real time crossing roots in (0,t), holding the spatial argument z fixed. Define

$$
C(t,u)=T_t\left[\int_0^t(t-s)\operatorname{sgn}(S_s)S_{22,s}\,ds
+2\sum_i(t-s_i)|\partial_sS_{s_i}|\right](u).
$$

The previous exact second Duhamel calculation gives V=h_t^2-T_t|S_t|=I-C. Consequently the full conjecture is equivalent (on the polynomial family) to

$$
C(t,u)\le\sum_{k\ge2}(k-1)v_k.
$$

This form exposes the exact reserve and its spectral weights. The quantity C is not assumed nonnegative; its signed S22 term must be retained. In fact scalar Taylor expansion in the time variable identifies C=T_t[|S_t|-|P|^2+t|P'|^2], which verifies (3) directly and shows that evaluating the identity alone cannot prove the desired comparison.

## 3. Improved reserve under genuine symmetry

If X is even, all odd chaoses vanish. Therefore

$$
I(t,u)\ge \operatorname{Var} X,\qquad
h_t^2\ge T_t|P|^2-\frac t2 T_t|P'|^2. \tag{4}
$$

More precisely, any angular m-fold symmetry of X excludes all angular Hermite modes other than multiples of m; the total chaos degree is at least the absolute angular order. Let X_rad be the angular average of X on each circle. The difference X-X_rad has no chaoses of degree below m (for m>=2), so its own reserve is at least (m-1) E|X-X_rad|^2, in addition to the exact radial reserve sum. To justify this, on the k-th chaos rotations act as on homogeneous degree-k polynomials in the two real coordinates, with angular weights -k,-k+2,...,k. The projections to rotation characters commute with the Gaussian chaos projection. Removing the invariant radial part removes character zero. This is a scalable, mode-resolved refinement for m-fold inputs, though no all-degree signed crossing comparison follows from it yet.

Example, in the centered even family P=z^2+a with a>=0 and t=1,u=0: writing x=|Z|^2, x has density (1/2)e^(-x/2), and

$$
T_1|P|^2=8+a^2,\quad T_1|P'|^2=8,\quad
S_1=x^2-4x+2+a^2+2ax\cos(2\theta).
$$

If N=E(-S_1)_+, then J=E|S_1|=a^2+2+2N, whereas (4) proves H^2>=a^2+4. Thus it is enough to bound N<1, a substantially simpler scalar test for this already studied centered rank-two subclass. This does not establish the inequality for arbitrary rank-two states, arbitrary translations of the polynomial in a fixed Bargmann frame, or higher-degree states.

## 4. Precise barrier

The reserve decomposition provides all Hermite weights, not merely the total variance and gradient scale. In degree >=4 the simple parity estimate (4) can become vacuous: for P=z^n, T_1|P'|^2=(n/2)T_1|P|^2, so its right side is (1-n/4)T_1|P|^2. Thus a proof that uses only the lowest allowed chaos degree cannot generalize the quadratic shortcut. One would need a direct inequality coupling either the actual signed temporal crossing history or the first-contact signed 2-by-2 Gram to the full Hermite distribution. This note establishes that reserve exactly; it proves neither such inequality nor the all-state endpoint.
