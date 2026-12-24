# Exact all-scale thermal localization and necessary dissipative generator for the soft chi-square

Private F19 auxiliary analysis; not a proof of I≤M/3+(T−M)/4, and no further unconditional F19 decimal bound. This is distinct from the physical conditional thermal E_t auxiliary and its all-rank small-scale expansion. Here I means the soft common-mask conditional chi-square of the actual pure state.

Use holomorphic coherent chart z, dμ=d²z/π, p(z)=|A_f(z)|, A_f=e^{-|z|²/2}F(z), T=H², M=||f||², H=½∫p. At each midpoint m put
\[
 P_m(b)=A_f(m+b)\overline{A_f(m-b)}
            e^{2i\operatorname{Im}(m\bar b)},\quad P_m(-b)=\overline{P_m(b)},
 \quad w(m)=\int P_m,\quad K(m)=\int |P_m|,
 \quad s=w/K,\quad I=\int w^2/K .
\]
All b and m integrals without indicated measure use dμ. These definitions match the audited soft-sign notes (\(w=\pi W_f(\sqrt2m)\), a harmless conjugation of the holomorphic coherent chart changes both phase signs consistently).

## 1. All-scale Gaussian localization exact identity

For r∈(0,1), let \(g_x=D(x)r^N D(-x)f\), \(a=r^{-2}-1>0\). Define
\[
 K_a(m)=\int e^{-a|b|^2}|P_m(b)|d\mu(b),\quad
 N_a(m)=\iint e^{-a(|b|^2+|b'|^2+|b-b'|^2)}
                   P_m(b)\overline{P_m(b')}d\mu(b)d\mu(b').
\]
Then
\[
 \boxed{\begin{aligned}
 \mathcal I_a(f)&:=(1-r^2)\int I(g_x)d\mu(x)
          =(1+a)\int N_a(m)/K_a(m)d\mu(m),\\
 \mathcal T_a(f)&:=(1-r^2)\int T(g_x)d\mu(x)
          =(1+a)\int K_a(m)d\mu(m),\\
 (1-r^2)\int M(g_x)d\mu(x)&=M(f).
 \end{aligned}}                                                    \tag{1}
\]
These identities hold for every finite-H pure input, independent of finite stellar rank, moments, or extremality, with \(N_a\ge0\) and \(N_a\le K_a^2\); both terminal integrals finite. At a=0 they continuously give I and T.

Proof with normalization: in the holomorphic convention \(D(x)F(z)=e^{\bar x z-|x|^2/2}F(z-x)\). Direct composition gives \(F_{g_x}(z)=e^{(1-r)\bar x(z-x)}F(z')\), \(z'=x+r(z-x)\). Accordingly
\[
 A_{g_x}(z)=e^{-a|z'-x|^2/2} e^{i(1-r)\operatorname{Im}[\bar x(z-x)]}A_f(z').
\]
Use \(m'=x+r(m-x)\), \(b'=rb\). The transformed K is \(r^{-2}e^{-a|m'-x|^2}K_a(m')\). The extra magnetic phase for transformed w is exactly \(2a\operatorname{Im}((m'-x)\bar b')\): the displacement-carrier phase cancels the otherwise excess x-phase. Thus
\[
 w_{g_x}(m)=r^{-2}e^{-a|m'-x|^2}
       \int e^{-a|b'|^2}P_{m'}(b')\,e^{2ia\operatorname{Im}((m'-x)\bar b')}\,d\mu(b').
\]
When integrating \(w_{g_x}^2/K_{g_x}\), the m change contributes another \(r^{-2}\). Integrate over x by the ordinary Gaussian characteristic integral
\[
 \int e^{-a|m'-x|^2}
            e^{2ia\operatorname{Im}((m'-x)(\bar b-\bar b'))}d\mu(x)
     =a^{-1}e^{-a|b-b'|^2}.
\]
Multiplying by \(1-r^2=ar^2\) leaves \(r^{-2}=1+a\), proving the first formula. For absolute Fubini before the characteristic integral, discard the carrier and use \(\iint e^{-a(|b|^2+|b'|^2)}|P_bP_{b'}|=K_a^2\); after division and x integration the dominating integral is \(a^{-1}\int K_a\le a^{-1}T\). The same Gaussian x integral gives the T identity. The single-coordinate formula for \(|A_{g_x}(z)|^2\) and \(\int e^{-a|z'-x|^2}d\mu(x)=1/a\) yield the mass identity. This also proves \(N_a\ge0\), alternatively by the positive definite Gaussian kernel between b,b'. At a=0 dominated convergence uses \(0\le N_a/K_a\le K_a\le K\).

The positive area \(\mathcal T_a-M\) is a completely monotone Laplace transform in a: displaced Bargmann \(F_m(b)\overline{F_m(-b)}e^{-|b|^2}=P_m(b)\), so K_a is the radial Gaussian average of \(|F_m(b)F_m(-b)|\), with total Gaussian rate 1+a. Its circular mean \(A_m(t)\) at radius sqrt(t) is nondecreasing by analytic submean. Integration by parts of \((1+a)\int e^{-(1+a)t}A_m(t)dt\) gives \(A_m(0)+\int e^{-(1+a)t}dA_m(t)\). Integrating m and using \(A_m(0)=p(m)^2\) proves the claim by Tonelli. This statement does NOT apply automatically to the nonlinear ratio \(\mathcal I_a-M/3\).

## 2. Exact generator derivative at a=0, with physical integrability

Assume finite second p-moment and Hilbert oscillator moments as is automatic at an actual auxiliary maximizer by the proved uniform exponential amplitude localization. Define \(B=\int |b|^2|P_m(b)|d\mu(b)\), \(B_{\rm tot}=\int B\). Pair change of variables gives \(B_{\rm tot}<\infty\). For all a≥0 let B_a be the same with e^-a|b|². Then \(|N'_a|\le6K_aB_a\), \(|K'_a|=B_a\), \(|N_a|\le K_a^2\). Indeed \(|b|^2+|b'|^2+|b-b'|^2\le3(|b|^2+|b'|^2)\) and drop the extra nonnegative Gaussian factor. Thus \(|(N_a/K_a)'|\le7B_0\), legitimizing derivative under m integration at 0 with no lower bound on K.

Write \(U(m)=\int |b|^2P_m(b)d\mu\) (real) and \(\mathbf V(m)=\int b P_m(b)d\mu\) (imaginary two-vector). Expand the derivative of N at zero to get
\[
 N'_0=-4wU+2|\mathbf V|^2,\quad K'_0=-B .
\]
Two exact pure-state identities are
\[
 U=\tfrac12 w-\tfrac1{16}\Delta w,\qquad
 \nabla_m w=4iJ\mathbf V ,
\]
where J rotates a real vector by π/2. For the first, \(P_m(b)=e^{-|b|^2}F_m(b)\overline{F_m(-b)}\) for the Bargmann symbol of \(D(-m)f\). If its coefficients are c_n(m), then \(w=\sum(-1)^n|c_n|^2\), \(U=\sum(n+1)(-1)^n|c_n|^2\); the Laplacian of displaced parity at m is \(-\sum(16n+8)(-1)^n|c_n|^2\) by the radial number-state Wigner formula / Bopp oscillator identity, with all moments finite. For the second, Cauchy–Riemann in the holomorphic factors yields \(\nabla_mP_m=iJ\nabla_bP_m+4iJbP_m\); integrate b. This identity also holds at stellar zeros by smooth analytic product. The resulting \(\int|\nabla w|^2/K\le16 B_{\rm tot}\) follows by Cauchy for the conditional pair.

Fisher of K is finite independently of any node regularity: log p has distributional Laplacian −2 away from isolated roots, and \(\Delta p=p(|\nabla\log p|^2-2)\) distributionally without delta masses, because at multiplicity n, p behaves as |z−ζ|^n times a smooth nonzero factor. The small-circle flux is O(r^n). Apply radial cutoffs and monotone convergence to the nonnegative score square; \(\int p\Delta\chi_R\to0\) by integrability and uniformly O(R^-2), to get \(\int p|\nabla\log p|^2=2\int p\). In K, derivative score is the sum of endpoint amplitude scores; conditional Cauchy and pair Gaussian change give \(\int|\nabla K|^2/K<\infty\). Since |s|≤1, \(\nabla s=(\nabla w-s\nabla K)/K\) gives \(\int K|\nabla s|^2<\infty\) as well. All distributional integrations by parts below can be performed with compact radial cutoffs; the mixed terms are integrable by weighted Cauchy. At an actual aux maximizer coherent synthesis with exponential amplitude moment also gives every Schwartz graph norm, so w's derivative moments justify the unweighted cutoffs. No inverse K or Wigner node regularity is assumed.

Now differentiating (1) and using U, V,
\[
 \mathcal I'_0
 =-I+\int s^2 B+\tfrac14\int s\Delta w+
           \tfrac18\int |\nabla w|^2/K
 =\boxed{-I+\int s^2 B+\tfrac18\int K\left(s^2|\nabla\log K|^2-|\nabla s|^2\right)}.
                                                               \tag{2}
\]
The last cancellation uses \(\nabla w=K\nabla s+s\nabla K\) and \(\int s\Delta w=-\int\nabla s\cdot\nabla w\). Also
\(\mathcal T'_0=T-B_{\rm tot}\).
This is exactly the thermal counterpart of the combined Bargmann-translation/attenuation Ward, obtained here without differentiating a sign or assuming Gaussian decay of the maximizing state.

## 3. A positive physical score identity, and a concrete sufficient monotone-generator lemma

At each genuine midpoint,
\[
 B(m)-K(m)=\tfrac14\int |P_m(b)|
       |\xi(m+b)-\xi(m-b)|^2d\mu(b)\ge0,\qquad \xi=F'/F.       \tag{3}
\]
Indeed \(|P_m|=e^{-|b|^2}|F_m(b)F_m(-b)|\), and
\(\Delta_b e^{-|b|^2}=4(|b|^2-1)e^{-|b|^2}\). Integrate by parts against the subharmonic modulus of the entire product: \(\Delta|G|=|G'|^2/|G|\) distributionally with no atom at a root (same small-circle flux argument). Under the assumed moments, this is justified by cutoffs and the nonnegative integrals; alternatively monotone radial circular means give \(B\ge K\) directly. The logarithmic derivative of the product is exactly \(\xi(m+b)-\xi(m-b)\). Thus the conditional thermal budget is a genuine rank-one score-difference energy, not a freely specifiable sequence.

Let \(\Phi_c(f)=cT+(1/3-c)M-I\). At an attained auxiliary maximizer c=C_*>1/4 its value is zero, and (1) plus global definition imply
\[
 \mathcal \Phi_c(a)=c\mathcal T_a+(1/3-c)M-\mathcal I_a\ge0
       \quad\text{for every }a\ge0,\qquad \mathcal\Phi_c(0)=0.
\]
In particular (2) gives the necessary \(\mathcal\Phi_c'(0+)\ge0\). At an arbitrary localized f, a sufficient generator sign for a *monotone dissipation approach* to c=1/4 is
\[
 \boxed{\int K\big(|\nabla s|^2-s^2|\nabla\log K|^2\big)
      \le 8\int (s^2+\tfrac14)(B-K).}                       \tag{G}
\]
Indeed (2) makes this exactly \(\mathcal\Phi_{1/4}'(0+)\le0\). Establishing the appropriate all-scale differential or Markov-localization semigroup version of (G), and the coherent terminal limit, could yield the full auxiliary estimate. I do NOT assert (G) is proved, nor automatically that the origin-derivative sign propagates all a without the composition/regularity argument. The pointwise version is false at ordinary Wigner nodes of the number state; any proof must use actual integrated compensation. At the coherent vacuum it is an equality, both sides zero. A preliminary finite-direction numerical check is not a proof or part of this theorem.

A useful exact analytic expression for the difficult gradient defect: let conditional expectations be taken with weight \(|P_m|/K\) and \(\theta=\arg P_m\). The Bopp identity and holomorphic logarithmic derivatives give
\[
 \partial_m s-s\partial_m\log K
  = 2\big(E[e^{i\theta}\xi(m+b)]-s\,E[\xi(m+b)]\big).
\]
The RHS is a conditional signed covariance. It is zero for a coherent affine symbol, and squared norms admit Cauchy bounds; but naive Cauchy loses the sharp constants, because the even score-sum fluctuations as well as odd score-difference fluctuations enter its real/imaginary parts. The exact score difference in (3) supplies the intended budget. A proof of the integrated inequality (G) retaining that covariance and the common actual soft symbol, or finding a rigorous counterexample, is a distinct focused mathematical target. No unconditional all-state generator sign is currently obtained.

## 4. Exact nonunitary Bargmann-translation gate

For \(F_b(z)=F(z+b)\), whenever this tilted symbol is finite-H, direct calculation gives
\[
 M_b=e^{-|b|^2}\int e^{2\operatorname{Re}(\bar b z)}p(z)^2d\mu(z),\quad
 T_b=e^{-|b|^2}\int e^{2\operatorname{Re}(\bar b m)}K(m)d\mu(m),
\]
\[
 I_b=e^{-|b|^2}
      \int e^{2\operatorname{Re}(\bar b m)}w(m)^2/K(m+b/2)\,d\mu(m).
\]
Indeed K transforms by shift b and linear weight e^(2Re(bar b m)+|b|²), while w transforms by shift b/2 and weight e^(2Re(bar b m)+|b|²/2), from the polynomial Bargmann parity formula. To justify this in full space, restrict b to the strict interior of the directional exponential-amplitude moment domain (a neighborhood of zero at the auxiliary optimizer). First approximate F by F_r(z)=F(rz), r<1, with finite Fock polynomials: Gaussian growth type r²/2<1/2 gives convergence in every fixed linear-exponential-weighted amplitude L1, including fixed translates. Then r↑1: weighted L1 convergence follows by ordinary dilation continuity and the interior moment slack (for a fixed weight direction, the dilated weight remains in a compact segment of the moment domain). F_r(z+b)→F(z+b) in H by the same dilation+translation continuity. Polarized coherent-parity |w_fg|≤K_fg shows convergence in the matching Wigner linear-exponential-weighted L1 by the pair Jacobian, since the weight e^(2Re(bar b m)) splits over the two endpoints. Thus the shifted w identity also passes to the limit. For an actual auxiliary c-maximizer the resulting shifted-denominator Laplace inequality holds for every such interior tilt b, with equality at b=0. This gate differs from the original sign objective's ordinary Laplace transform precisely by the denominator shifted by b/2. Even in the super-Gaussian sector admitting every b, a general contradiction from it has not been established. The thermal identity above averages shifted/filtered directions while retaining the correct signed relative phase; rapid phase backgrounds must still be controlled.

No external posting; actual auxiliary maximizer alternative remains open. The user's independently verified original F19 upper is recorded separately.


## 5. Exact localization composition and terminal coherent level: (G) really is a sufficient single-origin generator

Write \(G_r(x)=D(x)r^ND(-x)\), and for a degree-two homogeneous, displacement-invariant functional E define
\[
 (\mathfrak P_r E)(f)=(1-r^2)\int E(G_r(x)f)d\mu(x).
\]
For E=I,T,M and their linear combination \(\Phi_c\), these integrals are finite. The operators satisfy the exact composition law
\[
                      \mathfrak P_r\mathfrak P_s E=\mathfrak P_{rs}E.
                                                               \tag{4}
\]
Proof without an operator-kernel normalization assumption: set α_r=1−r, α_s=1−s, λ=rs, \(A=\alpha_r x+r\alpha_s y\), \(B=s\alpha_r x+\alpha_s y\). The Bargmann affine argument of \(G_s(y)G_r(x)F\) is λz+A, with exponential linear coefficient \(\bar B z\). Hence it is exactly a scalar multiple of \(D(d)G_\lambda(z_0)F\), matching these affine and linear coefficients by
\[
 d=(B-A)/(1+\lambda)=\frac{(1-r)(1-s)}{1+rs}(y-x),\quad
 z_0=(A+\lambda B)/(1-\lambda^2).
\]
Indeed \(D(d)G_\lambda(z_0)\) has argument λz+(1−λ)z0−λd and exponential linear coefficient \(\bar d+(1-\lambda)\bar z_0\). The residual scalar depends on x,y alone and is nonzero. The real coefficients of x,y in z0 sum to one, explicitly \((1-r)(1+rs^2)/(1-r^2s^2)\) and \(r(1-s^2)/(1-r^2s^2)\). Thus the linear coordinates (z0,v=y−x) have Jacobian one. Common translation covariance \(G_r(x+k)=D(k)G_r(x)D(-k)\), and the Weyl composition phase of modulus one, imply the scalar's squared modulus \(Q(v)\) depends on v alone. No explicit scalar evaluation is needed. The mass identity in (1) applied twice and Tonelli give, for any nonzero f,
\[
 (1-r^2)(1-s^2)\int Q(v)d\mu(v)\cdot M(f)/(1-r^2s^2)=M(f).
\]
Consequently \(\int Q=(1-r^2s^2)/[(1-r^2)(1-s^2)]\). Invariance under the output displacement d and degree-two homogeneity now prove (4) with exactly the asserted prefactors. For T use nonnegative Tonelli; for I≤T/2 and linear combinations use absolute domination by T and M, whose iterated integrals are finite by this mass relation and \(\mathfrak P_r T\le T\) (radial submean as in §1).

The terminal limit is also exact for **every finite-H** f:
\[
 \lim_{r\downarrow0}\mathfrak P_r T=M,\qquad
 \lim_{r\downarrow0}\mathfrak P_r I=M/3.
\]
The first follows from the radial submean Laplace representation of T_a in §1, or an approximate identity. For the second, at a fixed m with p(m)>0 and a→∞, scale b,b′ by \(1/\sqrt a\). Then
\(a K_a(m)\to p(m)^2\) and \(a^2N_a(m)\to p(m)^4/3\), since the Gaussian in (b,b′) has precision matrix [[2,−1],[−1,2]] with determinant three. These limits use ordinary dominated convergence: \(|P_m|\le\|A_f\|_\infty^2\le M\) uniformly, and continuous at b=0. When p(m)=0 the pointwise ratio after multiplication by 1+a tends to zero because \(0\le N_a/K_a\le K_a\) and the previous K_a limit. The global integrable dominator for \((1+a) N_a/K_a\) is \(K_0\): indeed \((1+a)K_a\le K_0\) because the Gaussian radial mean of the modulus of the analytic product increases with its radial scale. Dominated convergence now proves the terminal \(M/3\).

In particular if the proposed **global** generator inequality (G) at a=0 were proved for every Gaussian-damped pure input, it would imply the full auxiliary c=1/4 via (4), not require a separate unproved all-a inequality. In additive parameter τ=−log r²≥0, the localization operators form a positive semigroup (4). For \(\Phi=\Phi_{1/4}\), (G) is equivalent to its right derivative at τ=0 being nonpositive. At positive τ apply this origin sign to each \(g_x=G_r(x)f\), which is oscillator-smooth with finite amplitude moments. The differentiation through the x integral is rigorous: the uniform derivative bounds in §2 for a in a fixed small interval give a bound C(T(g_x)+B_{\rm tot}(g_x)) on the semigroup difference quotients. Their x integrals with weight \(1-r^2\) are finite, because (1) gives the T integral, and the same Gaussian change of variables gives
\[
 (1-r^2)\int B_{\rm tot}(G_r(x)f)d\mu(x)
     =r^{-4}\int B_a(m)d\mu(m)
     \le r^{-4}(ea)^{-1} T(f) .
\]
(The extra r^-2 in this expression comes from the rescaling of |b|².) Hence dominated convergence and (4) give a nonpositive right derivative of \(\mathfrak P_{e^{-\tau/2}}\Phi(f)\) at each τ>0. This continuous function is nonincreasing by the elementary right-Dini derivative monotonicity criterion. Letting τ→∞ gives zero by the terminal limits and mass preservation; continuity at τ↓0 follows from (1). Therefore \(\Phi(f)\ge0\) for all finite-H inputs. This is a precise conditional global theorem: **(G) remains unproved**, and no assumption of its sign enters the composition or terminal calculations.

