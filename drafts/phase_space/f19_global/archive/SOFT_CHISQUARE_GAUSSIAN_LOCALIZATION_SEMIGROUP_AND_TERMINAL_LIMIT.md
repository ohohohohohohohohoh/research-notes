# Exact Gaussian localization semigroup for soft chi-square: single polynomial generator criterion

24 December 2026. Companion to SOFT_CHISQUARE_ALL_SCALE_THERMAL_IDENTITY_AND_GENERATOR_GATE.md (SHA F97C98FBD9ECEC6F20FF19A5F5C9F9B8CFEB80375CC34B257F78C57C30119195; independently checked sections 1–2). This adds the missing propagation and terminal-limit steps of a sufficient auxiliary strategy. The generator sign itself is not proved; no new unconditional original F19 bound follows.

## 1. Composition for any displacement-invariant quadratic-homogeneous functional

Use ordinary holomorphic Bargmann coordinates with D(x)F(z)=exp(conj(x)z-|x|^2/2)F(z-x). For attenuation parameter 0<r<1 set L_{r,x}=D(x) r^N D(-x), so
 L_{r,x}F(z)=exp[(1-r)conj(x)(z-x)] F(rz+(1-r)x).

For a real functional X invariant under displacement and phase and homogeneous X(c f)=|c|^2 X(f), such as I,T,M or their linear combination, write A_r X(f)=(1-r^2) integral X(L_{r,x} f)dmu(x). For I,T,M this is well-defined absolutely by the earlier localization estimates.

Compose L_{s,y} L_{r,x}. Set t=rs,
 b=(1-r)x+r(1-s)y, l=s(1-r)x+(1-s)y,
 v=(l-b)/(1+t), u=(b+t l)/(1-t^2).
The composed Bargmann symbol is scalar times exp(conj(l) z)F(tz+b). The same is true for D(v)L_{t,u}, because v+(1-t)u=l and (1-t)u-tv=b. Thus the operators differ only by a nonzero scalar c(x,y). This is an equality of operators on all entire physical f, not an equality of states with an unspecified adjustment. Translating x,y jointly by h gives the translated operator D(h) L_{s,y}L_{r,x} D(-h); simultaneously u translates by h and v is unchanged. Weyl commutation introduces only phases, so |c(x,y)| depends only on d=y-x. The linear coefficients of u in x,y sum to 1, thus the real four-dimensional change (x,y)->(u,d) has absolute Jacobian one.

By homogeneity and displacement invariance, Tonelli first for nonnegative X,
 A_r(A_s X)(f)=(1-r^2)(1-s^2) integral |c(d)|^2 dmu(d) integral X(L_{t,u}f)dmu(u).
Taking X=M and using the exact separate mass twirls, both sides yield M. For a nonzero f the mass u integral is M/(1-t^2). Hence
 (1-r^2)(1-s^2) integral |c(d)|^2 dmu(d)=1-t^2.
The semigroup follows: A_r A_s X=A_{rs} X (and by linearity for any finite linear combination above). In time τ=-log(r^2) this is an additive positive semigroup for these observables. It is not an assertion that individual normalized filter outcomes commute or that their physical instruments coincide without a displacement.

## 2. A finite-polynomial generator sign suffices

Let C=1/4, Φ=C T+(1/3-C)M-I. The earlier exact right generator in parameter a=r^-2-1 at 0 gives
 Φ_a'(0+)= - integral (C+s^2)(B-K)dmu + (1/8) integral K(|grad s|^2-s^2|grad log K|^2)dmu.
The time τ generator agrees since a=e^τ-1. Thus the proposed inequality (G) is exactly the statement that the generator of Φ is nonpositive.

Suppose (G) holds for every nonzero finite Bargmann polynomial F. The hypothesis also covers every displacement of such a polynomial: each of A_r I,A_r T,A_r M is displacement invariant by the exact filter covariance and shift of integral x; hence their generators share that invariance. The filtered polynomial becomes such a displaced polynomial exactly:
 D(-(1-r)x)L_{r,x}F(z)=exp[-(1-r^2)|x|^2/2] F(rz+(1-r^2)x).
Its degree is no larger than the initial degree. For fixed r in (0,1) all polynomial coefficients of this expression are bounded by a polynomial in |x| times exp[-(1-r^2)|x|^2/2]. Thus the needed derivative under average x is legitimate: the bounds on N_a/K_a derivative <=7B_0, uniform near a=0, imply |(A_s I)'|<=T+7B_tot times a bounded numerical factor in a compact small parameter interval; likewise A_s T and M. Both T and B_tot are bounded by quadratic combinations of the absolute degree-limited coefficients (weighted Gaussian integrals; displacement invariant B_tot because it is a half-difference moment of endpoints). These bounds are integrable in x. The prefactors from τ and a are uniformly bounded near 0.

Apply the semigroup at each τ>0, differentiating with respect to the subsequent positive time. The derivative of (A_{e^{-τ/2}}Φ)(f) is the positive average of the origin generators for the displaced finite polynomials L_{e^{-τ/2},x} f; it is nonpositive under (G). The direct all-a expression is continuous in τ≥0 and differentiable for τ>0 for these polynomial states (derivative dominated by B_tot). Therefore A_{e^{-τ/2}}Φ(f) is nonincreasing from Φ(f). This reduces global propagation to the one fixed-scale generator sign on finite polynomials, rather than requiring an independent inequality for every attenuated scale.

## 3. Exact coherent terminal limit

Let a→∞ in the all-scale formula, with P_m(b), K_a, N_a as in the source. Rescale b=B/sqrt(a), b'=B'/sqrt(a). At any fixed midpoint with p(m)>0, continuity gives a K_a→p(m)^2 and
 a^2 N_a→p(m)^4 integral integral exp(-|B|^2-|B'|^2-|B-B'|^2)dmu(B)dmu(B')=p(m)^4/3,
since the complex two-coordinate precision matrix [[2,-1],[-1,2]] has determinant 3. The pointwise domination for this scaling uses p≤||f||, and the Gaussian integrable majorant. Also (1+a)K_a≤K by the subharmonic nondecreasing circular means of the displaced holomorphic paired product, or stochastic monotonicity of the exponential radius squared under increasing rate. At zeros p(m)=0 it follows by the same scaling that (1+a)K_a→0 and 0≤(1+a)N_a/K_a≤(1+a)K_a. Thus dominated convergence over m for finite H gives A_r T→M, A_r I→M/3, A_r M=M as r→0. In particular A_r Φ→0.

Under (G) on finite polynomials, §§1–3 then give Φ(f)≥0 for every finite polynomial. Extend to all finite-H f by coherent-amplitude L1 density: F_ρ(z)=F(ρz) with ρ↑1 converges in H by strong L1 dilation continuity and the bounded changing Gaussian factor exp[-(1-ρ^2)|z|^2/2]; for fixed ρ<1 power-series truncations converge in H by strict Gaussian growth and the Hilbert Fock coefficient Cauchy bound. Hilbert norm also converges. The pair bilinear L1 estimate and cone Lipschitz inequality for w²/K imply I is H-continuous, while T is H-continuous and M Hilbert-continuous. Thus the proposed inequality I≤M/3+(T−M)/4 would follow all physical states of finite H. In turn the already independent heat-bridge note would reduce the unconditional F19 upper to <1.1084, CONDITIONAL on proving (G). This is not a proof of (G), and that proposed decimal is not the current proved bound.

Current independently verified original all-state bound remains 1≤S<1.117420; no strict physical counterexample and no S=1 proof. Private working mathematics.
