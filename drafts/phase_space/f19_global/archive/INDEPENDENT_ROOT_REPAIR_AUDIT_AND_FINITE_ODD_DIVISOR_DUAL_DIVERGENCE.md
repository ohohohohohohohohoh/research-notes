# Independent root-repair/remote-flux audit and extension to all finite odd-divisor tangents

Status: PASS of ROOT_REPAIRED_REMOTE_WEIGHTED_PROBES_AND_SHARP_FLUX_RKHS.md; a new precise extension of its infinite weighted reciprocal-dual consequence from square tangents to tangents with finitely many odd-multiplicity stars. This is necessary at actual optimizer remote limits. It establishes no general existence of such a tangent, no finite upper flux bound, and no F19 endpoint.

## 1. Independent root-repair and sharp normalization audit

At a zero of multiplicity m, local quadratic reciprocal integrability requires ord p>=floor(m/2) by testing the radial power r^(2ord−m+1). The greedy odd-root pairing construction uses exactly that degree. Its crucial uniform integrability estimate is valid even with nested coalescence scales: for denominators b_i whose matching lengths are d_i, their mutual distances are >=min(d_i,d_j). If l denominators lie among the l closest to z, at most one of their lengths exceeds 2r_(l); otherwise their mutual distance would be simultaneously >2r_(l) and <=2r_(l). Thus d_(l−1)<=2r_(l) after sorting lengths; multiplying gives product d_i/r_i <=2^(k−1)d_max/r_min for any subset of k pairs. An unpaired odd leftover behaves as formal d_*=infinity, deleting that factor after the same argument. Expansion of the residual product gives the stated bounded multiple of 1+sum inverse distances (or just inverse distances in the odd case). The radial rearrangement bound \(\int_E|z-b|^{-1}d²z\le 2\sqrt{\pi|E|}\) is uniform in b; Vitali therefore applies through arbitrary tight splitting. Divided holomorphic factors converge uniformly on compact cluster disks by Rouché and Cauchy. This confirms §1 without a uniform root separation hypothesis.

In §2 the weighted \(\bar\partial\) norm with \(\Phi=(1/2-\delta)|z|²+\log|h_j|\) is exactly \(B_{h_j,\delta}\) and its curvature lower bound is \(1/2-\delta\) (complex derivative normalization). The logarithms can be decreased from the subharmonic smooth approximants \(\frac12\log(|h_j|²+\epsilon)\), applying uniform weighted estimates and weak local compactness then monotone convergence. A cutoff at radius R with derivative O(1/R) has source norm controlled by local repaired annulus mass; diagonal R→∞ gives small correction. Cauchy with the original positive δ pays every fixed amplitude linear exponential weight from the common subexponential/finite-slope envelope. In addition \(B_{\delta}\) convergence, the local L1 convergence, and the \(e^{-\delta R²}\) tail bound imply the asserted \(B_0\) convergence; its proof is not an unallowed passage between inequivalent weighted norms. Weighted H convergence of genuine tests pays first physical cross derivatives via coherent-pair synthesis. No nonholomorphic state direction is used.

In §3 scalar and phase-normalized displaced actual tests obey exactly \(a_j B_f(D(Y_j)p_j)=B_{h_j,0}(p_j)\) by canonical coherent covariance. Euler transported phase support is exact. Recenter the physical Wigner carrier at Y_j/2, frequency length |Y_j|. The actual full ambient phase-averaged quadratic Hessian gives \(4L(g_j,g_j)\le S(B_f(g_j)+|\ell_f(g_j)|²)-2M_\sigma(g_j,g_j)\) in H(f)=1. Multiplying by a_j, bounded H and a_j→0 remove both diagonal signed term and phase-square term, giving \(4\limsup a_j L\le S B_{h,0}\). Regular sign-changing nodes give \(D\sigma=2 n\,ds\), while one-sided definite contacts contribute zero. Distributional integration of the carrier derivative against fixed compact ψ, and Cauchy on nodes with weights a_j/g and g/(a_j|Y_j|²), therefore give exactly
\[
|\alpha_p(\psi)|^2\le S B_{h,0}(p)\int|\psi|²\,d\eta.
\]
All coordinates here are physical Wigner for η, carrier and normals, with natural coherent chart for B; the Weyl transformation includes fixed factors √2 consistently. Polarization and optimization over any finite actual weighted Gram immediately give the matrix inequality. Exhaustion and actual Euler \(\alpha_p(1)=S\ell_h(p)\) yield
\[
\eta(\mathbb R²)\ge S\sup_p |\ell_h(p)|²/B_{h,0}(p)
\]
if a locally finite vague limit has finite total mass. No implication of finite total mass is hidden in local vague compactness. The square infinite-H proof of §4, using polynomial tests p=A B and radial Gaussian coefficient Parseval, also passes.

## 2. Extension: every nonphysical tangent with finite odd divisor has infinite reciprocal dual norm

Assume an entire nonzero tangent \(h\) with \(a_h(z)=|h(z)|e^{-|z|²/2}\le Ce^{M|z|}\), \(H(h)=∞\), and only finitely many odd-multiplicity roots. Remove their finite polynomial odd divisor P (one factor at each odd root). The residual entire function has an even zero divisor and hence an entire square root; write \(h=A²P\) with A entire. This includes all square tangents (\(P=1\)). We prove
\[
\sup_{\delta>0,\ p\text{ entire},\ B_{h,\delta}(p)<∞}
\frac{|\ell_h(p)|²}{B_{h,0}(p)}=∞.                              \tag{1}
\]
Use test \(p=A P B\) for polynomial B. These have exact scalar forms
\[
B_{h,0}(p)=\int |P|\,|B|²\,\gamma_2,\qquad
\ell_h(p)=\int |P|\,B\bar A\,\gamma_2,\qquad
\gamma_2=e^{-|z|²/2}d²z/(2\pi).
\]
(The notation \(\gamma_2\) here is the natural coherent chart Gaussian.) Every such test has positive δ Gaussian reciprocal budget for any δ<1/2, since its reciprocal integrand is just a polynomially bounded factor times the Gaussian. All phase pairing integrals are finite: outside a fixed circle, a_h bound and polynomial leading term imply \(|A|\le C' r^{-m/2}\exp(r²/4+Mr/2)\), m=degree P.

The \(|P|\gamma_2\) weight is nonradial, so direct use of unweighted Taylor coefficient Parseval for A would be unjustified. We repair this at infinity exactly. Let \(p_m\ne0\) be P's leading coefficient. On \(|z|>R_0\) sufficiently large, the analytic zero-free square root
\[
L(z)=\sqrt{P(z)/(p_m z^m)}=1+O(1/z)
\]
exists by the convergent binomial expansion at infinity. Then
\[
|P(z)|=|p_m|\,r^m|L(z)|².
\]
Fix \(R_1>R_0\) where L and 1/L are uniformly bounded on the exterior. Define the radial norm \( \|Q\|_r²=\int r^m |Q|²\gamma_2\) over the whole plane. The exterior analytic function C=A L has a Laurent split \(C=C_++C_-\), where \(C_+\) is entire (nonnegative powers), \(C_-\) is analytic outside \(R_0\) and decays O(1/z). The latter has finite exterior radial norm. Since \(H(h)=∞\) and the core A is entire, the exact exterior weight identity shows \(C_+\) is NOT in the radial Fock space. It still has absolutely integrable radial pairing with every polynomial Q by its Gaussian growth bound \(O(e^{r²/4+Mr/2})\).

For a polynomial Q, form the polynomial \(B_Q=(Q/L)_+\), the nonnegative part of the exterior Laurent expansion. Then
\[
 B_Q L=Q+R_Q^-, \qquad R_Q^-=-L(Q/L)_-
\]
has a purely negative Laurent remainder. There are uniform in Q bounds at the fixed radius:
\[
 \|B_Q\|_{|P|\gamma_2,\ |z|\le R_1}+\|R_Q^-\|_{r,\ |z|>R_1}
 \le C_{R_1}\|Q\|_r .                                           \tag{2}
\]
Indeed the radial norm bounds evaluation of Q uniformly on the fixed circle \(|z|=R_1\) by elementary submean on a fixed annulus (where the radial weight has positive lower bound). Division by L on the circle thus gives uniform circle L² bound for Q/L, and orthogonality of positive/negative Fourier Laurent parts gives the same bound for both B_Q and (Q/L)_-. For B_Q its interior angular L² norms are bounded by the circle norm (analytic nonnegative powers); \(|P|\gamma_2\) is bounded on the core. For negative Laurent powers its circle L² norm is nonincreasing with radius beyond R1; multiplying by bounded L and integrating radial Gaussian yields the exterior remainder bound. This proves (2) without any uncontrolled large-degree constants.

The square of the full weighted norm of B_Q equals the sum of its core cost and exterior \(|p_m|\|Q+R_Q^-\|_r²\), hence
\[
 B_{h,0}(APB_Q)\le C\|Q\|_r² .                                  \tag{3}
\]
On every exterior circle, analytic nonnegative and strictly negative Laurent powers are orthogonal. Consequently the exterior pairing of B_Q with A in \(|P|\gamma_2\) is exactly the pairing of Q with C_+ plus that of R_Q^- with C_- in \(|p_m|r^m\gamma_2\). The latter is bounded by (2) times the fixed finite C_- norm. All fixed-core differences in passing to the full radial pairing with C_+ are similarly bounded by O(||Q||_r), since the core A,C_+ are fixed entire and (2) controls B_Q. Therefore
\[
 \ell_h(APB_Q)=|p_m|\langle Q,C_+\rangle_r+O(\|Q\|_r).           \tag{4}
\]
Here the inner product linear in Q is an actual absolutely convergent polynomial pairing, even though C_+ itself is not in radial L².

Write \(C_+(z)=\sum_{n\ge0}c_n z^n\). Take Q_N its Taylor partial sums, orthogonal radial projections in the sense of individual coefficient moments. Then
\[
 \langle Q_N,C_+\rangle_r=\|Q_N\|_r²,\qquad \|Q_N\|_r\to∞
\]
by exact angular Parseval and monotone convergence of the radial moment sums. Combining (3),(4),
\[
 \frac{|\ell_h(APB_{Q_N})|²}{B_{h,0}(APB_{Q_N})}
 \ge\frac{(|p_m|\|Q_N\|_r²-C\|Q_N\|_r)^2}{C'\|Q_N\|_r²}\to∞ .
\]
This proves (1) and the desired extension with no approximation of A by uncontrolled reciprocal-norm cutoffs at its stars.

Consequently any remote nonphysical finite-odd-divisor tangent at an actual supercritical optimizer forces either local normalized longitudinal flux blowup or every locally finite vague limit to have infinite total mass, by the audited sharp RKHS theorem. This strictly includes all square tangents and all finitely starred nonphysical tangents.

## 3. What is still missing at a finite integrable critical boundary

Let \(u=a_F e^{b\cdot z}\) be integrable at a finite boundary b. Normalized midpoint derivative estimates are naturally controlled by the convolution of u, not the original amplitude. For center y and recentered physical midpoint x (lab coordinates with the fixed Weyl scaling), the absolute cross envelope divided by \(a_F(y)\) has the factor
\[
 e^{-2b\cdot x}\ \frac{(u*u)(y+2x)}{u(y)}
\]
up to the Gaussian smoothing and polynomial derivative-separation factors already recorded in the critical-flux notes. This is an exact directional exponential factor, not an artefact of scalar Cauchy. Selection using slowly weighted measures can bound compensated local flux profiles and yield vague compactness (as in the independent BOUNDARY_INTEGRABLE_TILT_SELECTION_AND_COMPENSATED_FLUX.md), but an unweighted total mass upper bound for their limits is a different demand: inward x multiplies the envelope by \(e^{-2b\cdot x}\), which grows exponentially. Integrability of u, or uniform interior compactness of normalized f, does not give a uniform unweighted bound after the factor \(1/a_F(y_j)\to∞\). The latter rescaled translates have themselves left the compact normalized class. In fact a proof of strong H compactness of those very translates would already contradict the earlier remote tangent Euler condition and would be a substantially stronger result, not an immediate consequence of actual compactness.

Thus the remaining required implication for combining the finite-odd-divisor divergence with a contradiction is either an actual-optimizer finite UNWEIGHTED total bound for η (not just every local ball and not compensated mass), or a weighted version of the dual lower that matches exactly the available compensated flux upper. Neither follows from the audited local RKHS inequality alone. No finite total bound or endpoint claim in this note.