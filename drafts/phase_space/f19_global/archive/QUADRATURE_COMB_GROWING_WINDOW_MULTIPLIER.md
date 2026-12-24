# All-probe half-space comparison forces a growing-window Fourier multiplier bound

**Scope.** Necessary condition at an actual one-mode F19 maximizing state, in a quadrature direction with finite critical slope. Not a proof of the conjecture. The input is the all-test-function inequality in ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md, sections 1–3. A consequence applies to genuine infinite-stellar states, even when every remote local profile in the tested direction is constant. No priority claim.

## 1. Resolve a half-space probe into a spatial comb

Let psi(x) be the position wavefunction, psi0(x)=pi^(-1/4) exp(-x^2/2), H=H(f), and A_g(q,p)=<q,p|g>. Use W(f,g)(q,p)=pi^(-1) int psi_f(q+y) conj(psi_g(q-y)) exp(-2ipy)dy. Rotations of phase space allow one to fix the chosen direction to positive q. In the finite-slope case ell=lim_{h→∞} (h^2/4-log int e^(hx)|psi(x)|^2 dx)/h, the input inequality for every good g and real v reads

    (2/pi) int_{q>(v-ell)/2} |W(f,g)| dq dp
         <= S H int_{q>v} |A_g(q,p)| dq dp /(4pi).                   (1)

For any a>0 and finite array of complex coefficients c_j (indices are arbitrary integers) put Phi(d)=int_T |sum_j d_j e^(ij theta)| dtheta/(2pi). Then

    (2/pi) int_{x>v-ell} Phi( c_j psi(x-ja) ) dx
         <= S H int_{x>v} Phi( c_j psi0(x-ja) ) dx.                   (2)

Proof: take the wavefunction of g_epsilon to be eps^(-1/2) sum_j bar c_j G((u-ja)/eps), where G is a real even Gaussian. No unit normalization is needed, by homogeneity. After multiplying the W integral by sqrt(eps), change variables xi=2 eps p. Its integrand in (q,xi), including the Jacobian, is 1/(2pi) times the modulus of sum_j c_j exp(i j a xi/eps) times int G(t) psi(2q-ja-eps t) exp(i xi t)dt. The irrelevant common phase disappears. On compact (q,xi) rectangles the inner integral converges uniformly to psi(2q-ja) Ghat(xi), for bounded continuous psi. A finite-H state has a bounded continuous position representative, for example by coherent synthesis. Fast periodic averaging gives the Haar norm Phi: first approximate the continuous slowly varying factors uniformly by piecewise constants, then use ordinary periodic averaging on each xi interval. Exhaust the half-plane using nonnegativity. On the Husimi side xi=eps p gives the same sum with conjugation and psi0(q-ja+eps t), no 1/(2pi) prefactor, up to harmless phases. Here the Gaussian product integral has absolute value bounded by C exp(-c xi^2-c(q-ja)^2), uniformly for 0<eps<1; hence the exact full integral converges. Both sides contain int |Ghat(xi)| dxi. Finally x=2q on the W side supplies the extra factor 1/2 giving (2). In particular the singleton probe controls the *actual* wavefunction L1 tail by (pi/2)SH times the vacuum tail; (2) retains all joint phases among translates.

## 2. A uniform restriction on frequency windows growing linearly with distance

Define B(x)=psi(x-ell)/psi0(x). Assume it and its first derivative are bounded on some half-line; no frequency support restriction is required for this section. This assumption holds for four-direction critical states with exact exponential-type enclosure from ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md (details below). For any fixed a>0 and 0<eta<1, there exists a constant C(f,a,eta) such that, for all sufficiently large real v, every integer N with Na<=eta v and every Laurent polynomial P=sum_{|j|<=N}d_j e^(ij theta),

    || sum_{|j|<=N} B(v-ja) d_j e^(ij theta) ||_(L1(T))
            <= C(f,a,eta) ||P||_(L1(T)).                              (3)

This is a uniform bound on the *actual samples* in windows of order v in length, not just a statement about limits on fixed windows.

Proof: set c_j=d_j exp(-vja+(ja)^2/2) in (2). Write x=v+u on the right and x=v-ell+u on the left. Divide by int_v^infty psi0. Under the resulting probability density p_v(u)= exp(-vu-u^2/2)/int_0^infty exp(-vs-s^2/2)ds, u>=0, we have exactly

    E ||sum d_j exp(ja u) B(v+u-ja)e^(ij theta)||_1
           <= D E ||sum d_j exp(ja u)e^(ij theta)||_1, D=pi S H/2.   (4)

Laurent dilation R_w:P(z)→P(e^w z) satisfies ||R_w||(degree [-N,N],L1) <= exp(N|w|). For w<=0 use the contraction of radial Poisson extension for the analytic polynomial z^N P, and for w>=0 reverse z. Since Na<=eta v, E exp(Na u) <= C_eta uniformly (denominator >=c/v and upper integral <=1/((1-eta)v)). Thus RHS <= C_eta D||P||_1. The event 0<=u<=1/v has probability >=c>0; choose u in that event with the integrand on the left <=c^-1 C_eta D||P||_1. Undo its dilation at cost <=exp(eta). Replacing B(v+u-ja) by B(v-ja) then costs <= sup|B'|(2N+1)/v times ||P||_1, using |d_j|<=||P||_1 and v-ja>=(1-eta)v. This proves (3), with constants independent of degree and location.

## 3. Exact endpoint constant and a true spectral measure in every limiting face profile

If B(v_k+.) converges locally uniformly to b (v_k→infty) and B,B' are bounded on a half-line then, for every fixed finite Laurent P and every a>0,
    || sum d_j b(-ja)e^(ij theta)||_1 <= D ||P||_1.                  (5)
Indeed pass to the limit directly in (4); p_v concentrates at u=0 and E[e^(A u)1_{u>delta}]→0 for every fixed A,delta>0. No constants from (3) are lost.

When the four orthogonal signed coordinate directions are finite critical, the exact directional envelope in the cited variational note gives an entire extension satisfying |B(x+iy)|<=C exp(K|y|) for x large positive. Explicitly in the conventional Bargmann chart the inverse is psi(x)/psi0(x)=E F(sqrt(2)x+iZ), Z a standard real Gaussian. This agrees first on coherent exponential kernels, or equivalently on Taylor monomials by the heat action exp(-partial_z^2/2); the same formula follows on the exponential-type class by termwise Gaussian integration/absolute coefficient bounds and Fock density. The chart in the directional note is F((q+ip)/sqrt(2)), so evaluate q=2x, p=2y+sqrt(2)Z: its large-q exponent is a q/2 where a=-ell. Multiplication by exp(ell z-ell^2/2) in B exactly cancels this unidirectional growth, leaving the stated bound. Cauchy's estimate bounds B' on the real half-line. Consequently translates have locally uniformly convergent subsequences and every limit b satisfies |b(x+iy)|<=C exp(K|y|) globally.

Each such b is the Fourier transform of a finite complex measure of total variation <=D, **not merely a compactly bandlimited bounded function**. To see this choose spacing a with K<pi/a. Applied to Fejer kernels, (5) bounds the total variation of their images; weak-star compactness gives a measure on the circle with Fourier coefficients b(-ja), all integers j. Unwrap and choose orientation to obtain a measure on (-pi/a,pi/a] whose transform btilde(z)=int exp(i omega z)dmu interpolates b(ja) for every j. The difference divided by sin(pi z/a) is entire and bounded (for |Im z|>=1 use exponential bounds and for the remaining strip use separation from simple zeros plus the maximum principle in disks). It is a constant by Liouville. Along z=iy with y→+infty, e^(-pi y/a)btilde(iy)→0 because the measure has no lower-endpoint atom, and e^(-pi y/a)b(iy)→0 by its smaller type. The constant vanishes. No statement is made that the global B is a measure transform just because its limiting profiles are.

## 4. Explicit violation invisible to every fixed-window translation limit

Set L_m=4^m, m=1,2,... . On the disjoint integer blocks 4L_m<=n<5L_m let c_n=L_m^(-1/4) r_(n-4L_m) where r_j=+/-1 are Rudin–Shapiro coefficients of length L_m, and c_n=0 otherwise. One explicit recursion is P_0=Q_0=1, P_{k+1}=P_k+z^(2^k)Q_k, Q_{k+1}=P_k-z^(2^k)Q_k; use P_k for length 2^k. The boundary identity |P_k|^2+|Q_k|^2=2^(k+1) proves sup_T |P_k|<=sqrt(2L_m).

For 0<epsilon<1 define the position wavefunction proportional to psi0(x) B_0(x), where
    B_0(z)=1+epsilon sum_n c_n [sin(pi(z-n))/(pi(z-n))]^2.
The sum is locally normally convergent, with |B_0(x+iy)|<=C exp(2pi|y|) uniformly (sum the inverse-squared tails away from the nearest lattice points). On the real axis sum_n sinc^2(pi(x-n))=1, so |B_0| is bounded above and bounded away from zero. Its derivative is bounded there; also B_0(x)→1 at both ends since c_n→0, by splitting off finitely many sinc terms. B_0(n)=1+epsilon c_n. The finite-H hypothesis is automatic: shifting the contour in the coherent overlap (a Gaussian times B_0) yields |A_f(q,p)|<=C exp(-q^2/4-(|p|-2pi)_+^2/4). Explicitly move the position integration down/up by sign(p)(|p|-2pi)_+/2. The position exponential moment consequently has log=k^2/4+O(1) directly from the upper/lower bounds on B_0; ell=0. Thus B is B_0 times the fixed normalization. This is genuinely infinite stellar rank: no nonconstant polynomial times a Gaussian can have a nonconstant ratio to the vacuum tending to the same positive finite limit in both real tails.

Nonetheless (3) fails with a=1. Choose v=9L_m/2, N=L_m/2 so [v-N,v+N]=[4L_m,5L_m]. Use the Fejer triangle of degree N-1 in coefficients d_j=(1-|j|/N)_+. Its L1 norm is one. The polynomial with the signs r_(v-j-4L_m) on its support and these coefficients has Linfty norm <=sqrt(2L_m), since it is a Fejer convolution of a reflected/shifted full Rudin–Shapiro block. Its squared L2 norm is >=cL_m. Therefore its L1 norm is >=c' sqrt(L_m). Adding the constant 1 part of B_0, the tested left side is >=epsilon c' L_m^(1/4)-1 while the right side stays bounded. So this state is not an ambient maximizing state. Along this direction every individual translation limit is constant, and a test confined to any fixed set of samples would miss the accumulating high-frequency multiplier obstruction. Finite core sinc terms may be added (maintaining positivity) without affecting the divergent tail construction. This result excludes a family of candidates; it does not prove its pointwise J/T result or rule out all supercritical maximizers.