# Universal cross chi-square and auxiliary compactness modulo coherent boundary

Private one-mode F19 structural theorem. The global auxiliary bound I≤M/3+(T−M)/4 remains unproved. This note establishes the missing universal cross mechanism, no-splitting and no-vanishing at auxiliary constant >1/4, conditional on excluding the small coherent denominator boundary. It does not change the current proved F19 bound.

## 1. Universal polarized cross chi-square

In lab coherent chart m=(q+ip)/sqrt2, dμ=d²m/π, use A_f=e^(-|m|²/2)F(m) and H(f)=½∫|A_f|dμ. Define K_fg(m)=∫|A_f(m+b)A_g(m-b)|dμ(b), w_fg(m)=πW(f,g)(sqrt2 m), and
\[
 C(f,g)=\int |w_{fg}|^2/K_{fg}\,d\mu,\quad
 L(f,g)=2\int(\operatorname{Re}w_{fg})^2/K_{fg}\,d\mu .
\]
Both define zero at trivial zero denominator. The coherent-parity Moyal identity gives |w_fg|≤K_fg; pairing a,b=(m±relative) has real Jacobian four, hence ∫K_fg=H(f)H(g). Nonzero finite-H Bargmann symbols are entire with isolated zeros, so K_fg>0 everywhere for nonzero f,g.

**Theorem.** For every finite-H pair of one-mode pure vectors (not necessarily normalized),
\[
                   C(f,g)\le \tfrac12 H(f)H(g).
\]
Feed f⊗g through the balanced splitter with coordinates center=(q₁+q₂,p₁+p₂)/sqrt2. Its reduced center state σ has physical Wigner function
\[
 P(x)=2\int W_f(r)W_g(\sqrt2\,x-r)\,dr
     =\frac{|\langle g|\Pi_{x/\sqrt2}|f\rangle|^2}{\pi}
     =\frac{|w_{fg}(x/2)|^2}{\pi}\ge0 .
\]
The first equality is the ordinary orthogonal Wigner covariance and change of relative variable; the second uses \(\operatorname{tr}(\rho_f\Pi_r\rho_g\Pi_r)=2\pi\int W_f(y)W_g(2r-y)dy\) in the vacuum convention \(W_0=e^{-|r|^2}/\pi\). These are the same pure-output identities used in the equal-input F19 bound, without assuming f=g: exchange symmetry (even relative parity) is not needed for this *cross* statement.

The relative vector on a coherent-center result \(\sqrt2 m\) (coherent chart) is \(\eta_{\sqrt2 m}(z)=e^{-|m|^2}F(m+z/\sqrt2)G(m-z/\sqrt2)\), up to conjugating the chart consistently. Thus by ordinary Gaussian change of variable \(K_{fg}(m)=H(\eta_{\sqrt2m})\). Write \(u(m)=\|\eta_{\sqrt2m}\|\). Coherent reduction gives \(u(m)^2=2\pi Q_\sigma(2m)\) where the physical Husimi density \(Q_\sigma=P_{1/4}P\), \(P_t=e^{t\Delta}\), and \(K_{fg}\ge u\) by the homogeneous Wehrl root-area inequality. Consequently
\[
 C(f,g)\le \frac1{4\sqrt{2\pi}}\int \frac{P(x)}{\sqrt{P_{1/4}P(x)}}\,dx
 \le \frac1{4\sqrt{2\pi}}\int\sqrt{P_{1/8}P(x)}\,dx
 \le \frac1{4\sqrt{2\pi}}\int\sqrt{Q_\sigma(x)}\,dx
 =\tfrac12\int u\,d\mu \le \tfrac12 H(f)H(g).
\]
The middle reciprocal inequality is just convex Jensen twice-half-time: \((P_t(P_t P))^{-1/2}\le P_t[(P_tP)^{-1/2}]\), then multiply by P and integrate using symmetric-kernel Tonelli (all terms nonnegative). Ordinary concave square-root Jensen gives the next inequality. Positivity of the heat kernel ensures positive pointwise denominators for P≠0, and finite terminal bound ∫u≤∫K handles every infinity/limit. Moyal guarantees P nonzero if f,g nonzero. No quotient at a stellar zero of f or g is used. At the physical center x=2m, dμ(m)=d²x/(4π), fixing the factor exactly.

For fixed nonzero finite-H pair the bound is in fact strict: the reciprocal Jensen inequality is strict, since the strictly positive Gaussian averages a nonconstant positive P_t P (nonconstant by its finite nonzero mass). Strictness need not be uniform. The bound 1/2 is asymptotically sharp for opposite strongly squeezed Gaussian inputs, as independently computed in SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md. Primary setup: Nistal conjecture-lab paper linked in GLOBAL_GAP_AND_COMPACTNESS.md and its equal-input splitter/phase-space formula, now applied to arbitrary unequal pure inputs; the new reciprocal Jensen bridge is supplied above.

## 2. Uniform real-cross locality with arbitrary cells and shapes

Here all estimates are in the lab chart, and C denotes finite absolute constants allowed to change line to line. Let p=|A_f|, q=|A_g|. For cell width D>0 and far-center threshold R>0, we show
\[
 \begin{split}
 L(f,g)\le&\left[\tfrac12(1+O(D^{-1}))^2
          + O(D^{-1})+O((1+D)/R)\right]H(f)H(g)\\
 &+\iint_{|u-v|\le R+\sqrt2D}p(u)q(v)d\mu(u)d\mu(v).
 \end{split}                                                     \tag{L}
\]
All O constants are absolute, uniform over states, and overall cross phase is harmless.

Use coherent synthesis \(f=\int A_f(a)|a\rangle d\mu(a)\) with absolute Hilbert-space convergence. Partition lab plane into side-D squares with common uniformly random offset and synthesize \(f_j\) from the anchors in cell j, coefficient mass \(m_j=\int_{C_j}p\). Then \(\sum m_j=2H(f)\), \(H(f_j)\le m_j\), and a good offset has \(\sum H(f_j)\le(1+O(D^{-1}))H(f)\). For completeness distinguished-cell triangle gives
\[
 \sum_j H(f_j)-H(f)\le\sum_j\int_{C_j^c}|A_{f_j}|d\mu.
\]
The coherent overlap envelope is e^(-|u-a|²/2), and the probability distinct offset cells is ≤(|u_x−a_x|+|u_y−a_y|)/D. Its Gaussian integral is a finite constant times 1/D, proving a good offset; near minimizers suffice if necessary. Do the same separately for g, with masses n_k and centers allowed different offsets. This uses exactly the old compactness patching method, now applied to this nonlinear quantity.

Write K̃=\(\sum_{j,k}K_{f_jg_k}\). Triangle of coherent amplitudes gives K̃≥K_fg. Since ∫K_fg=H(f)H(g), the L1 difference is ≤O(1/D)H(f)H(g). For any w with |w|≤K≤K̃,
\[
 0\le |w|^2/K-|w|^2/\widetilde K\le \widetilde K-K .
\]
The same applies to squared real part. Thus K_fg can be replaced in L by K̃ at the stated small error, then weighted Cauchy gives
\[
 2\int (\operatorname{Re}\sum_{j,k}w_{f_jg_k})^2/\widetilde K
       \le\sum_{j,k} L(f_j,g_k) .
\]
This requires no distinct pair midpoints, no cancellation assumption, and remains valid for countable synthesis: sums converge absolutely in L1 (coherent patch coefficient masses, finite complex cross-L1 bound). Pointwise a.e. absolute sums follow by Tonelli. The finite weighted Cauchy bounds extend to the infinite sum, or follow from pointwise square-integrable weights and absolute convergence.

Recenter the two patch vectors at their respective cell centers, so all anchors lie in a square of radius D/sqrt2. Their coherent amplitudes have \(\|A_{f_j}\|_1\le2m_j\), \(\|\nabla |A_{f_j}|\|_1\le C(1+D)m_j\), and likewise for g, by integrating the coherent overlap and its derivatives (Gaussian translation derivative plus linear phase derivative bounded by anchor radius). The cross Wigner envelope is Gaussian e^(-2|m−(a+b)/2|²), with carrier gradient length O(|a−b|), hence recentered w_jk satisfies \(\|\nabla w_{jk}\|_1\le C(1+D)m_jn_k\). Differentiating the ordinary convolution K_jk and changing variables (Jacobian four) gives \(\|\nabla K_{jk}\|_1\le C(1+D)m_jn_k\). All norms here use dμ. The complex ratio \(B=w_{jk}^2/K_{jk}\) then has
\[
 \|B\|_1\le C(f_j,g_k),\quad
 \|\nabla B\|_1\le 2\|\nabla w_{jk}\|_1+\|\nabla K_{jk}\|_1
 \le C(1+D)m_jn_k .
\]
Justify weak derivative by K+ε>0 and |w|≤K, using the uniform integrable derivative bound and dominated limits on compact sets where K>0, then remove cutoffs. No control of 1/K itself is assumed.

Reinstate actual centers. The modulus K and w translate to the pair midpoint, and w acquires a linear phase of frequency length comparable to center separation (in lab units exactly two times that separation under the usual Weyl convention), plus a constant phase. The exact squared-real averaging identity
\[
 L(f_j,g_k)= C(f_j,g_k)+\operatorname{Re}\int e^{i\kappa\cdot m+i\theta} B(m)d\mu(m)
\]
uses twice this carrier, since 2(Re z)^2=|z|²+Re z². For centers further than R, integration by parts bounds the last term by C(1+D)m_jn_k/R. The universal cross theorem bounds C(f_j,g_k) by H(f_j)H(g_k)/2. For nearby centers use the always valid L≤2C≤H(f_j)H(g_k)≤m_j n_k. Every contributing anchor pair of near-center cells lies within R+sqrt2D. Summing these estimates proves (L), with harmless absolute factors from Σ m=2H(f), Σ n=2H(g).

## 3. Exclusion of vanishing and exact separated residual splitting

(i) Normalize H(f_n)=1. If sup |A_{f_n}|→0, the close integral in (L) for f=g=f_n tends to zero at fixed D,R. First n→∞, then R→∞, then D→∞ yields \(\limsup L(f_n,f_n)\le1/2\). Since L(f,f)=2I(f),
\[
                        \limsup I(f_n)\le1/4.
\]
Also M(f_n)=∫|A|²≤2 sup|A|→0, so the auxiliary quotient (I−M/3)/(1−M) has limsup≤1/4.

(ii) If f is fixed finite-H, g_n⇀0 weakly in the physical Hilbert space and H(g_n) bounded, its coherent amplitude tends uniformly to zero on each compact set by norm-continuity of the coherent family and uniform L2 bounds. The near integral in (L) tends to zero: split the fixed p at large radius, use bounded ∫q_n on the tail, and uniform q_n→0 on the associated compact enlarged ball. Let R→∞ then D→∞ as before:
\[
                 \limsup L(f,g_n)\le\tfrac12 H(f)\limsup H(g_n).
\]

(iii) Set f_n=f+g_n. Exact amplitude norm splitting follows from dominated convergence of p_{f_n}−p_{g_n} with bound p_f, so H(f_n)=H(f)+H(g_n)+o(1). Also M(f_n)=M(f)+M(g_n)+o(1) by weak convergence. Let
\[
 \widetilde K_n=K_{ff}+K_{g_ng_n}+2K_{fg_n}.
\]
Since K_{f_n f_n}≤K̃_n and integrals differ by \([H(f)+H(g_n)]^2−H(f_n)^2=o(1)\), replace the denominator using the same Lipschitz/monotone bound. Exact Wigner expansion introduces w_f+w_{g_n}+2 Re w_{fg_n}. Weighted Cauchy with the three positive denominator terms, including 2K_{fg_n} for the last real term, gives
\[
 I(f_n)\le I(f)+I(g_n)+L(f,g_n)+o(1).
\]
Consequently the cross deficit coefficient is exactly 1/4 relative to the additional area \(2H(f)H(g_n)\). This is not a heuristic profile decomposition, and all statements survive colliding midpoint distributions.

## 4. Compactness dichotomy for the auxiliary quotient

Let \(D(f)=T(f)-M(f)\), and
\[
 C_*=\sup_{f:D(f)>0} (I(f)-M(f)/3)/D(f).
\]
Sharp Wehrl gives D≥0 with equality for coherent states, where the exact I=M/3 holds. If H=1 and D→0, this sequence is strongly H-compact modulo displacement to a coherent state: M→1 ensures a coherent peak bounded below, displace and extract a nonzero weak limit f, and use the exact H/M norm splitting above. For t=H(f)>0,
\[
 1=\lim M(f_n)\le t^2+(1-t)^2
\]
by H≥||·|| on the two terms, forcing t=1. Strong H convergence then follows and M(f)=1=T(f); sharp Wehrl equality identifies the limit as coherent. Thus all small-denominator loss is a genuine coherent-neighborhood problem, not a diffuse sequence of unrelated states.

The proved cross-locality bridge implies the following precise conditional theorem. Suppose the auxiliary supremum C_*>1/4 is finite and a maximizing sequence H=1 stays away from D=0. Then it has a nonzero strong-H limit modulo displacement attaining C_*. Vanishing is prohibited by (i), because then M→0 and I≤1/4 asymptotically. Displace a nonvanishing coherent peak to zero; compactness of the bounded Hilbert sequence gives weak nonzero f, and set g_n=f_n−f. Pass to a subsequence with H(g_n)→1−t where t=H(f)>0. If D_i>0 apply the auxiliary definition to both pieces; if D_i=0 use exact coherent I=M/3. The exact splitting bounds above imply
\[
 C_*D(f_n)-o(1)
 \le C_*[D(f_n)-2t(1-t)]+\tfrac12t(1-t)+o(1).
\]
Because C_*>1/4, t=1. Strong H convergence and continuity of I, M, T, with D bounded below, yield attainment. In fact every such maximizing sequence is relatively compact modulo displacement/phase in the same manner.

The same result holds for any C_*>max(1/4,L₀) where L₀ is an established upper bound on the coherent-boundary limsup of the quotient. Since I≤T/2 universally, divergence of the auxiliary supremum could occur only as D→0. To convert this to unconditional compactness above 1/4 it therefore suffices to prove
\[
 \limsup_{H(f_n)=1,\,M(f_n)\to1}
       \frac{I(f_n)-M(f_n)/3}{1-M(f_n)}\le1/4 .
\]
We have the fixed Fock-direction local necessary lower coefficient 5/27 and the exact smooth auxiliary Euler equation from the companion note; neither supplies this uniform upper in escaping high-Fock directions. Even if attained, exclusion of a noncoherent auxiliary stationary state with quotient >1/4 is still needed. This theorem proves universal complex-cross control, no vanishing, and no splitting, but **not** the all-state auxiliary c=1/4 inequality or the final F19 sharp constant. No external posting.
