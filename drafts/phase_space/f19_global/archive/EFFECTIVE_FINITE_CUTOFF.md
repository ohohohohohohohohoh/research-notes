# Effective coarse localization of the unrestricted one-mode F19 supremum
Working derivation, 2026-12-23, not a complete sharp proof. Conditional input: Nistal's one-mode bilinear estimate. This note supplies explicit, displacement-independent approximation despite absence of an input energy cutoff. It also quantifies the compactness of maximizers. Constants are deliberately loose and not practical at small tolerances.

## Claim and normalization
Let H(f)=1/2 integral |A_f| dmu, A_f(z)=<c_z,f>, dmu=dz/(2pi); J(f)=||W(f,f)||_1. Let S=sup J(f)/H(f)^2 over pure single-mode nonzero f of finite H, and S_d the same supremum on span(|0>,...,|d>). As usual S_d>=1 from the vacuum, S<=sqrt(2) by the bilinear theorem, and the pure and mixed global supremums coincide by convexity/concavity. Then, for integer d>=16,
\[
0\le S-S_d\le 4100/\sqrt d+ 210\,2^{-d/2}.
\]
The input is infinite-dimensional and need not have finite photon energy. This is not an assertion that all bounded-H inputs can be approximated by one small displaced subspace. Constants describe the supremum, not an input-by-input cutoff. We also exhibit a computable uniform exponential moment of maximizers below.

## Ingredients, in mass convention
Let dnu_f=|A_f(z)|dmu/2 (total mass H_f); normalize H_f=1. Let G_v denote the centered 2D Gaussian probability kernel with covariance vI in physical (x,p) units.

(a) For square grid cells P of side L with a uniform random shift, put f_P=integral_P A_f(z)c_z dmu. Exact synthesis gives f=sum f_P, H_P=H(f_P)<=2nu_f(P), sum H_P between 1 and 2. The expected discrepancy satisfies
\[
{\mathbb E}\sum_P |H_P-\nu_f(P)|\le b/L,\qquad b=16/\sqrt{\pi}.
\]
Indeed the amplitude difference to the indicator-truncated A_f has kernel |chi_P(s)-chi_P(z)|exp(-|s-z|²/4); sum over P and average over the shift, using the boundary crossing probability <= |s-z|_1/L, then integrate the Gaussian first absolute moments. Also, directly by the same overlap without subtraction,
\[
 \nu_{f_P} \le 2 (\mathbf1_P\nu_f)*G_2 .
\]
All series converge absolutely in H by total coherent synthesis mass.

(b) A near/far bilinear bound for ANY independent g,h (including constant relative phase):
\[
\|\Re W(g,h)\|_1\le \lambda H_gH_h
 +4\iint_{|z-w|<B}d(G_{1/\gamma}*\nu_g)(z)d(G_{1/\gamma}*\nu_h)(w).
\]
Here q=(1+gamma)^(-1), F=(2/(1+q))²/(pi sqrt2), K=(pi²/24)(4+4sqrt(2/gamma)+(4+pi)/gamma), lambda=4(F+K/B²). The derivation in THERMAL_LOCALIZATION uses separate Gaussian decompositions of g,h: each thermal piece has integrated N-norm 2N/(1+q), N=2H. For remote centers the modulation inequality gives (2/pi) times the bilinear norm plus a second directional derivative remainder pi²/(24 B²). Integrated products of the Gaussian coefficient zero/first/second moments yield KN_g N_h/B², since the two input measures factor; this step does not require the two states to coincide. For close centers bound by the product of coherent-synthesis masses; their center distributions are exactly 2G_{1/gamma}*nu_g and 2G_{1/gamma}*nu_h. See the appendix below for a self-contained derivation of this ingredient except for Nistal.

(c) Upon summing over ordered P!=Q, the rightmost near-pair remainders in (b) have expectation at most
\[
\frac{16\sqrt2}{L}\big(B+\sqrt{\pi(2+1/\gamma)}\big).
\]
Indeed use the Gaussian domination in (a), followed by independent shifts X,Y~N(0,(2+1/gamma)I) on source points s,t. An ordered pair of source cells differs with probability <=sqrt2 |s-t|/L. The closeness event |s+X-t-Y|<B implies |s-t|<=B+|X-Y|; the Rayleigh expectation is sqrt(pi(2+1/gamma)). The Gaussian draws are independent of the coarse random shift; do not assume independence of the two original source cell labels. The prefactor 16 is 4 times the two factors 2 from (a). This argument remains valid for arbitrarily distributed source measures.

## 1. Effective comparison to a finite Fock problem
Choose gamma=1/20, B=80; lambda<.990. Use covariance to recenter each f_P about the square midpoint a_P, then orthogonally project onto |0>,...,|d> in that frame to obtain g_P. Set L=sqrt(d)/2, and delta=6*2^(-d/2). A coherent source in a centered square has mean photon number h=|alpha|²<=L²/4. Its H projection error is <=delta: indeed H_m<=2(m+1)^{1/4} by Gamma log-convexity; for m>d, e^(-h/2)h^(m/2)/sqrt(m!) <=(e h/m)^(m/2)<=2^(-m), using d=4L² and e<4. Since (m+1)^{1/4}<=2^{m/2} for m>=1, sum the geometric series. The resulting constant is <6. The coherent-frame integral thus gives H(f_P−g_P)<=2delta nu_f(P).

By Nistal, J(f_P)<=J(g_P)+sqrt2 H(f_P−g_P)(H_P+H(g_P)). Using J(g_P)<=S_d H(g_P)^2, H_P<=2nu_f(P), S_d<=sqrt2, delta<=1 gives
\[
 J(f_P)\le S_d H_P^2+34\delta\,\nu_f(P)^2 .
\]
Now expand J(f) by same-block terms plus twice real cross terms (equivalently ordered distinct blocks). Apply (b)-(c) across the blocks and absorb lambda<1<=S_d in the product coefficient. E (sum H_P)^2<=1+3b/L from (a) and sum H_P<=2. Therefore
\[
 J(f)\le S_d+\frac{3\sqrt2 b+16\sqrt2(B+\sqrt{\pi(2+1/\gamma)})}{L}+34\delta.
\]
The numerator is less than 2038 in these parameters; 2/L coefficient after L=sqrt(d)/2 gives <4100/sqrt(d), and 34delta<210*2^(-d/2). This holds for EVERY input. Taking supremum yields the stated result.

A computational interpretation: Lipschitz bounds J and H in the finite coefficient vector follow from the bilinear inequality and H(sum c_j|j>)<=sum |c_j|H_j. On the unit sphere H>=1. Covering that sphere by a finite computable Euclidean mesh, with explicit interpolation bounds, and evaluating polynomial times Gaussian integrals by a rational compact grid + explicit Gaussian tails gives arbitrary two-sided approximations to S_d. The effective modulus above therefore makes S a computable real without knowing a maximizing vector, as distinct from semi-decidability of strict counterexamples alone. An arbitrarily accurate two-sided enclosure does not decide the equality S=1.

## 2. Explicit concentration onset and exponential tail of optimizers modulo displacement
Suppose an optimizer f has H=1 and J=S. Now choose gamma=1/40,B=160, so lambda<.944. Apply the preceding decomposition WITHOUT any Fock cutoff. Diagonal block coefficients are S, cross coefficient lambda is retained. Thus
\[
 (S-\lambda){\mathbb E}\sum_{P\ne Q}H_PH_Q
 \le (3\sqrt2 b+16\sqrt2(B+\sqrt{\pi(2+1/\gamma)}))/L <3920/L.
\]
Replacing H_P by nu(P) changes the cross sum in expectation by <=3b/L: telescope the two factors on the ordered off-diagonal sum and use the total masses <=2 and 1. Hence E [1−max_P nu(P)] <= E [1−sum nu(P)^2] <70100/L. For L=72,000,000 some translated cell has mass >=.999; after a phase-space displacement place its center at the origin. It is contained in the ball of radius R_c=51,000,000. This uniform radius is intentionally not a practical cutoff.

For R>=R_*=R_c+220, t=nu(|z|>R)<=.001; take v_R from coherent synthesis restricted outside the disk. Put e(R)=E_nu exp(−(|z|−R)^2/4). Then e(R)<=.0011; also |H(v_R)−t| and |H(f−v_R)−(1−t)| are <=2e(R) by the two crossing-frame boundary integrals. H(v_R)<=2t. If H(v_R)<t/2 then t<=4e(R). Otherwise apply (b) to f,v_R with the same gamma=1/40,B=160. The blur on the f factor has variance 40 per dimension; the v_R factor is dominated by twice the original restricted tail blurred by variance 42. For the f factor's original sources in the core and v_R sources outside R, the displacement difference is N(0,82I); the probability to move within B is <=exp(−(R−R_c−B)^2/164). Sources outside the core carry at most .001. Thus the near remainder is <=8t(.001+exp(−60²/164)). Since t<=2H(v_R), we get ||Re W(f,v_R)||1<=.961 H(v_R). Writing u=f−v_R,
\[
 S\le J(u)+2\|\Re W(f,v_R)\|_1+3J(v_R)
 \le S(1-t+2e)^2+2(.961)(t+2e)+12S t^2 .
\]
Expansion dropping the negative cross term gives
\[
 [\,2(1-.961/S)-13t\,]t \le [\,4+4(.961/S)+4e\,]e.
\]
Here S>=1, t<=.001, e<=.0011 make t<=125e valid. Therefore for every R>=0, t(R)<=1_{R<R_*}+125 e(R). Applying Tonelli on 0<=R<=M with weight exp(aR), using K(a)=integral_{R} exp(a|h|−h²/4) dh<=2 exp(a²)(sqrt(pi)+2a), gives E exp(a min(|z|,M)) <= exp(aR_*)/(1−125aK(a)). For a=.002, denominator>.10. Finally M->infty:
\[
 \int e^{.002|z|}\,d\nu_f(z)\le 10\exp(.002\cdot51{,}000{,}220).
\]
This replaces a non-effective onset and prefactor for centered extremal profiles, but not for arbitrary bounded-area inputs. The center is chosen by the coarse-cell concentration argument; it is not asserted to be the maximum-coherent-amplitude center. Ordinary displaced Hermite cutoffs then have an explicitly bounded tail, although the huge scale makes the polynomial bound in Section 1 more relevant to moderate precision.

## Appendix: real-cross inequality used in (b)
Localize any g by g_b=integral k_gamma(z−b)A_g(z)c_z dmu, with k_gamma=gamma exp(−gamma|z|²/2) and integrate in b to recover g. The operator is (1−q)D(b)q^nD(b)*, with q=(1+gamma)^(-1), as its radial Fock eigenvalue is gamma/(1+gamma)^(m+1). Taking absolute values is exact:
|A_{g_b}(w)|=(1−q)e^{−(1−q²)|w−b|²/4}|A_g(qw+(1−q)b)|.
Changing variables to (qw+(1−q)b,w−b) yields integral N(g_b)dmu(b)=2N(g)/(1+q).
For a recentered pair of pieces u=D(−b)g_b, v=D(−c)h_c, W(g_b,h_c) is a translate of W(u,v) times a constant phase and a modulation of frequency |b−c|. Average the central second differences of the envelope at offsets ±t along the modulation direction, t uniform between 0 and pi/(2|b−c|). The exact mean absolute cosine is 2/pi and the error is bounded by t²||partial²W||1/2, giving the coefficient pi²/(24|b−c|²). A pair of unit coherent sources at offsets Z,Y has second directional derivative L1 <=4+(4/sqrt(pi))|Z−Y|+|Z−Y|² by the explicit modulated Wigner Gaussian. Integrating its upper bound over b,c and independent source measures, the first two radial moments of k_gamma are sqrt(pi/(2gamma)) and 2/gamma. The resulting integrated derivative L1 is <=[4+4sqrt(2/gamma)+(4+pi)/gamma]N(g)N(h). For the far center pairs apply the bilinear bound ||W(u,v)||1<=N(u)N(v)/(2sqrt2) and replace |b−c|^{-2} by B^{-2}. For near center pairs use only the products of the absolute coherent synthesis masses. This yields (b) with all constants as stated.

## Sources and limitations
OQM statement: https://openquantumproblems.com/p/F19 . Nistal bilinear input: https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex . No claim that a finite-dimensional certificate already exists, no conclusion S=1, no equality classification. Numerical meshes with an uncontrolled tail would not prove a sharp result. This note, its arithmetic and its assumed inputs should receive independent mathematical review.
