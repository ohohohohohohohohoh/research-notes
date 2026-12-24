# Remote soft-sign Euler rigidity at an auxiliary maximizer

Private F19 auxiliary result. Suppose the conditional attained auxiliary maximum c=C_*>1/4 exists (now proved attained whenever the supremum exceeds 1/4). Normalize H(f)=1. Write s(m)=w_f(m)/K_f(m), |s|≤1, and \(\ell_f(g)=\frac12\int (A_f/|A_f|)\overline{A_g}\,d\mu\) (conjugate if using the opposite inner product convention). The exact weak auxiliary Euler from SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md is
\[
 M_s(f,g)+(c-1/3)\langle f,g\rangle
 =cH(f)\ell_f(g)+\frac14\iint |A_f(v)|s((u+v)/2)^2
                     \frac{A_f(u)}{|A_f(u)|}\overline{A_g(u)}d\mu(u)d\mu(v).
\]
Here \(M_s(f,g)=\int s(r/\sqrt2)W(f,g)(r)dr\) is only a polarized finite-H pairing.

## 1. Exact soft quadratic cost in remote directions

For any test vector g let \(e_f(g)=H(g)-\operatorname{Re}\ell_f(g)\ge0\). The positive-weight double integral on the right of Euler differs in its real part from \(\int s^2 K_{fg}\,d\mu\) by a nonnegative amount at most \(H(f)e_f(g)=e_f(g)\): its integrand difference is the phase alignment defect \(|A_g(u)|-\operatorname{Re}[(A_f/|A_f|)\overline{A_g(u)}]\ge0\); bound s² by one and use ∫|A_f|=2H(f). The factor 1/4 is exactly the pair Jacobian. Consequently
\[
 c[H(g)-e_f(g)]\le
 2\int s\,\operatorname{Re}w_{fg}\,d\mu-\int s^2K_{fg}\,d\mu
 +e_f(g)+(c-1/3)\operatorname{Re}\langle f,g\rangle.
\]
Completing the pointwise square, the first two terms jointly are at most
\(\int(\operatorname{Re}w_{fg})^2/K_{fg}=L(f,g)/2\). In particular for any bounded-H sequence \(g_j\rightharpoonup0\), the now independently audited real-cross locality gives
\[
 \limsup_j\big[(c-\tfrac14)H(g_j)-(c+1)e_f(g_j)\big]\le0.       \tag{1}
\]
This is a genuinely stronger remote test than an unweighted signed triangle bound: the exact s² penalty and real-cross conditional averaging produce the sharp coefficient 1/4. The limit statement follows along each subsequence making the bounded norms converge; no fixed sign profile, fixed stellar rank or remote phase-frequency regularity is assumed.

## 2. Remote phase tangents must have nontrivial exponential growth

Suppose |a_j|→∞ and complex scalar multiples of the magnetic-recentered Bargmann symbols of D(−a_j)f converge locally uniformly to a nonzero entire G. For any finite-H h choose \(g_j=D(a_j)h\) with constant unit phase compensating the selected scalar. Such translations are weak-null in Hilbert space (coherent overlaps tend to zero on a dense coherent span), H(g_j)=H(h), and \(e_f(g_j)\to H(h)-\operatorname{Re}\ell_G(h)\) by pointwise phase convergence off isolated zeros and dominated convergence against \(|A_h|\). Optimize its constant phase and apply (1):
\[
 \boxed{\quad |\ell_G(h)|\le \frac{5}{4(c+1)} H(h)
                    \quad\text{for all finite-H }h.\quad}     \tag{2}
\]
The ratio is strictly less than 1 precisely when c>1/4. No growth assumption on G was used in (2); it is an entire remote tangent, not assumed physical.

The independently established coherent reproducing projection approximation in REMOTE_BARGMANN_PHASE_TANGENTS_AT_GLOBAL_MAXIMA.md gives the following quantitative elementary dual norm fact. If \(G\ne0\) has \(\int e^{-t|z|}|A_G(z)|d\mu<\infty\), define h by coherent synthesis of \(e^{-t|u|}A_G(u)\). Reproduction of A_G holds absolutely under this weighted assumption by completing the Gaussian square and taking the circular analytic mean. Compare \(A_h\) with \(e^{-t|z|}A_G(z)\) using the kernel envelope e^(-|z−u|²/2) and
\[
 m(t)=\int e^{-|v|^2/2}(e^{t|v|}-1)d\mu(v)
     =2t\sqrt{\pi/2}\,e^{t^2/2}(1+\operatorname{erf}(t/\sqrt2)).
\]
Their L1 distance is at most \(m(t)\int e^{-t|u|}|A_G(u)|\). Consequently \(\|\ell_G\|_{H^*}\ge (1-m(t))/(1+m(t))\). Choose any t>0 small enough that
\[
 m(t)<\frac{c-1/4}{c+9/4}.
\]
This is exactly the condition that the last lower bound exceed \(5/[4(c+1)]\), contrasting with (2). For example t=min(1/10,(c−1/4)/(10(c+9/4))) suffices via m(t)<3t on [0,.1]. Thus all such remote tangents satisfy \(\int e^{-t|z|}|A_G|=\infty\). In particular tempered envelopes and envelopes with subexponentially growing mass cannot occur. This is an effective coherence-tail necessary condition for the auxiliary, not the original sign extremizer.

The same Montel argument as the previous remote phase theorem: for any \(0\le t'<t\) and K>1, at all sufficiently remote nonzero-amplitude anchors a one has
\(\sup_{|v|\le R}e^{-t'|v|}|A_f(a+v)|>K|A_f(a)|\)
for some fixed R,R0 (per extremizer and t',K). Otherwise take radii and anchor norms tending to infinity along failures and normalize the displaced Bargmann function at the origin; Montel would produce G(0)=1 with envelope ≤K e^{t'|v|}, contradicting (2). This still does not prove that every auxiliary extremizer has a nonzero remote tangent in the required growth class. Entire super-Gaussian decays with rapidly moving phases remain a distinct sector, as for the original F19 problem.

## 3. Interior derivative gate (exact phase-averaged Hessian on admitted tests)

The uniform exponential moment in AUXILIARY_MAXIMIZER_RADIAL_RECURRENCE_EXPONENTIAL_MOMENT.md legitimizes polynomial weighted jets of f. The following formula also works for any test h with quotient q=h/F in \(L^2(\nu)\), \(\nu=|A_f|d\mu/(2H)\), provided the right weighted integrals are finite. Conditional expectations below refer to the genuine pair measure given m. For real perturbation radius ε averaged over a uniform scalar phase multiplying h, the coefficient of ε² in I is
\[
 M_s(h,h)
 -\frac14\int K_f s^2 E[\,|q(U)+q(V)|^2\mid m\,]d\mu(m)
 +2\int K_f\left|
      E[e^{i\theta}q(U)\mid m]-sE[q(U)\mid m]
                  \right|^2 d\mu(m).
\]
Here |w|≤K, and the first coherent-pair term is \(w_{hf}/K\). This follows from the exact adaptive completion of the square at the actual s: the quadratic phase-average of \(|1+\epsilon e^{i\phi}q(U)||1+\epsilon e^{i\phi}q(V)|\) is \(|q(U)+q(V)|^2/4\); the linear phase-average adaptive remainder is twice the indicated squared conditional difference. The first two terms use the frozen symbol, the last is a positive response of the optimal soft mask. At nonsimple stellar roots or globally nonuniform inverse K tails, interpret this as a *lower bound on the liminf of the centered quadratic variation* rather than asserting dominated convergence of the positive last term: the frozen variation is dominated by Cauchy–Schwarz of the weighted L2 quotient, and the positive response term follows from Fatou on every compact where K>0. At the auxiliary maximizer this liminf is at most
\[
 \frac c2\big(E_\nu|q|^2+|E_\nu q|^2\big)+(1/3-c)\|qF\|^2.
\]
This necessary inequality retains the exact soft-phase response, rather than the discontinuous Wigner nodal Gram. It does not by itself establish that some admitted h violates it. In particular simply comparing creation and annihilation Ward traces recovers the homogeneous stationary identity, not the desired contradiction.

All these constraints address the auxiliary interior stationary alternative; no new unconditional decimal F19 bound, endpoint or strict counterexample claimed.
