# Soft common-mask conditional chi-square: exact local obstruction, heat bridge and Gaussian-profile control

Private F19 reduction; 24 December 2026. The proposed all-state inequality below is **not proved**. The exact physical upper bound available from the separate three-Hardy/Townes theorem is currently S<1.117981. Nothing in this note proves S=1 or exhibits a strict F19 counterexample.

## 1. Exact variational form and the sufficient global target

In the coherent chart m=(q+ip)/sqrt(2), let dμ=d²m/π, A_f(u)=e^(-|u|²/2)F(u), w(m)=π W_f(sqrt(2)m), M=||f||², H=(1/2)∫|A_f|dμ, T=H². Define
\[
 K(m)=\int |A_f(m+b)A_f(m-b)|d\mu(b),\quad
 I(f)=\int \frac{w(m)^2}{K(m)}d\mu(m).
\]
At K=0 define the ratio as zero. The polarized coherent-parity identity gives |w|≤K and ∫K=T; also ∫w=M/2 and J=2∫|w|. Hence Cauchy–Schwarz yields
\[
                  J^2\le4TI.
\]
This soft signed quantity admits the exact dual
\[
 I=\sup_{s:|s|\le1}\int(2sw-s^2K)d\mu.
\]
The pointwise maximizer is s=w/K; no sign relaxation occurs in this identity. In terms of the paired probability measure ν⊗ν, ν=|A_f|dμ/(2H), midpoint m=(U+V)/2, and magnetic phase θ=arg F(U)−arg F(V)−Im(U bar V) in the consistent holomorphic convention, I/T=sup E[2s(m)cosθ−s(m)²]. This is the quadratic version of the common-mask coherent anchor formulation. For any two pairs (w,K),(w',K') with |w|≤K and |w'|≤K', elementary differentiation or convexity along their connecting segment gives
\[
 |w^2/K-w'^2/K'|\le2|w-w'|+|K-K'|.
\]
Thus I is continuous in the established amplitude-L1 / modulation topology.

A useful candidate is the *affine chi-square estimate*
\[
             I(f)\le M/3+c(T-M).                         \tag{C}
\]
For vacuum, w=e^(-2|m|²), K=e^(-|m|²), and I=1/3=M/3; this fixes the intercept exactly. Displacement covariance preserves every quantity. A proof of (C) for all finite-H pure inputs with c=1/4 would yield a significant improvement. Indeed, with v=M/T∈(0,1],
\[
 J^2/T^2\le 4c+4(1/3-c)v .
\]
The independently audited existing theorem gives the state-dependent bound B(v)=(b+d v)²−k v², b²=2000/1919, d=sqrt(2)−b, k=93110941705/10^11. Combining the two bounds with c=1/4 gives S<1.1084, *conditional on (C)*. A complete rational check: at v₀=137/200, Q(v)=1+v/3≤737/600 for v≤v₀, whereas B is decreasing for v≥v₀ since bd=b sqrt(2)−b² and d²=2+b²−2 b sqrt(2), using 1.4437<sqrt(4000/1919)<1.4438. At v₀ bound B from above by 2v₀²+b²(1−v₀)²+(2·1.4438)v₀(1−v₀)−k v₀²<737/600; (1.1084)²>737/600. Exact quadratic intersection is approximately 1.1082212. With c=.22 it would be approximately 1.1014130; these are not proved F19 bounds.

## 2. Exact obstruction to c=1/6, and local lower requirement c≥5/27

Consider unnormalized F_ε(z)=1+ε z^n/sqrt(n!), n≥1, ε real→0. Then M=1+ε², and the Gaussian circular expansion gives T=1+2^(n−1)ε²+o(ε²). Let p=m^n/sqrt(n!). The Wigner polynomial is
\[
 w=e^{-2|m|^2}\left[1+\epsilon 2^{n+1}\operatorname{Re}p+\epsilon^2(-1)^n L_n(4|m|^2)\right].
\]
At fixed m, expand the complex analytic product 
F_ε(m+b)F_ε(m−b)=1+εA+ε²B 
against b~Γ₁. The conditional analytic averages satisfy E A=2p, E B=p², E A²=4p². Expanding its modulus (quadratic term Re B+(Im A)²/2) thus gives
\[
 K=e^{-|m|^2}\left[1+2\epsilon\operatorname{Re}p+\epsilon^2
       \sum_{k\ {m even},0\le k\le n}\binom{n}{k}^2 k!|m|^{2(n-k)}/n!+o(\epsilon^2)\right].
\]
Both expansions can be integrated termwise in w²/K: for fixed n first truncate |m| and |b| at ε^(−1/(10n)), so on this disk the two Taylor remainders are bounded by C_n ε³ times fixed polynomial weights. Outside the b truncation the Gaussian-weighted product tails are smaller than every power ε (uniformly for truncated m), and the K denominator on the retained m disk is at least the vacuum Gaussian times 1/2 by submean K≥e^(−|m|²)|F_ε(m)|². The omitted m-tail of the ratio itself is controlled by |w|, a fixed-degree polynomial Gaussian, since |w|≤K. The same fixed Gaussian bounds control all Taylor-coefficient tails. This proves o(ε²) in the integrated fixed-n expansion without dividing by K near a remote stellar zero.

The linear term integrates to zero. After angular averaging the quadratic term is
\[
 I(F_\epsilon)=\tfrac13+i_n\epsilon^2+o(\epsilon^2),\qquad
 i_n=\frac{2(2^n-1)^2+2-(4^n+(-2)^n)/2}{3^{n+1}}.
\]
Indeed ∫e^(−3|m|²)(2Re p)²=2/3^(n+1); the squared first-order difference in w²/K multiplies this by (2^n−1)². The signed Laguerre term contributes 2/3^(n+1), using ∫₀∞e^(−3r)L_n(4r)dr=(-1)^n/3^(n+1). The last K coefficient integrates to (4^n+(-2)^n)/(2·3^(n+1)) by its even binomial sum.

For n=3 one obtains i₃=8/9. Comparing with M/3+c(T−M) forces
\[
                      c\ge (8/9-1/3)/(4-1)=5/27.
\]
In particular the superficially natural value c=1/6 is strictly false for arbitrarily small nonzero ε along the cubic perturbation. This is a rigorous counterexample to a **stronger proposed auxiliary inequality**, not a counterexample to F19. I have not found a counterexample to c=1/4 or .22, but no assertion about them follows from finite scans.

## 3. Positive heat bridge, and exactly where it is too weak

Let η_s be the established equal-input balanced splitter relative-mode vector on a coherent center outcome, q(m)=|A_f(m)|², and u(m)=||η_{sqrt(2)m}|| (s here coherent, not physical). Then K(m)=H(η_{sqrt(2)m}), |⟨0|η_{sqrt(2)m}⟩|=q(m) exactly. In canonical physical center coordinate x=2m, P(x)=W_center(x)=w(m)²/π≥0 and Q_center=e^(Δ/4)P, u(m)=sqrt(2π Q_center(2m)).

The positive reciprocal Jensen estimate, valid for every nonnegative integrable p and symmetric heat semigroup P_t, is
\[
 \boxed{\quad \int \frac{p}{\sqrt{P_{2t}p}}\le\int\sqrt{P_t p}.\quad}
\]
Proof: (P_t(P_t p))^(-1/2)≤P_t[(P_t p)^(-1/2)] pointwise by convexity; integrate against p and selfadjointness/Tonelli. All are extended nonnegative integrals. Positivity of heat kernels removes finite-point zero denominators when p is not zero.

With I₁=∫w²/u and I₂=∫w²q/u², using the current even chord A₀=sqrt(1919/1000) gives
\[
 I\le I_1/A_0+(1-1/A_0)I_2,
 \qquad I_1\le \frac{1}{4\sqrt{2\pi}}\int\sqrt{e^{\Delta/8}P}.
\]
The first relation follows by K≥A₀ u−(A₀−1)q and the secant upper bound of the convex reciprocal on q/u∈[0,1]. For the second, |w|² dμ= P(x)d²x/4 and the heat reciprocal Jensen gives exactly the half-time. Applying the already proved heat gain on the second half interval yields
\[
 I_1\le\frac{1}{2\sqrt2}\sqrt{(bT+dM)^2-kM^2/2}.
\]
The remaining I₂ is a signed physical term. In the lab coordinate, with normalized Gaussian heat operators P_t there, u²=2P_{1/16}(w²) and q=2P_{1/8}w, so
\[
 I_2=\int w^2\frac{P_{1/8}w}{P_{1/16}(w^2)}d\mu .
\]
A purely positive Jensen relaxation cannot just replace w by |w| or discard the denominator: these remove the anchor/relative-mode matching. These inequalities alone do not prove (C), and the half-heat upper is not tight even at vacuum. A genuine new signed comparison is still needed for all pure states.

## 4. Exact Gaussian-pair calculation, and arbitrary finite separated Gaussian constellations

For pure normalized centered Gaussian inputs f_i, let G_i be their real positive Wigner shape matrices, det G_i=1, and P_i=G_i^(-1), t_i=tr P_i. Write P=P₁+P₂, X=det P, Y=tr P. The cross Wigner w₁₂ in lab m has modulus a Gaussian with covariance B=P/8 and total dμ-mass L= sqrt(C₀)/2, C₀=sqrt(det P)/2. The convolution K₁₂(m)=∫|A₁(m+b)A₂(m−b)|dμ(b) is a positive Gaussian with covariance D=B+I/4 and mass T₁₂=H₁H₂, where T₁₂²=sqrt[(t₁+2)(t₂+2)]/4. The corresponding physical covariance of the cross Wigner modulus is (G₁^(-1)+G₂^(-1))/4, obtained by Gaussian integration of the two coordinate wavefunctions (or common symplectic reduction to opposite widths and then reversing that symplectic congruence). The coherent modulus covariance in the lab chart is (P_i+I)/2, so the convolution midpoint covariance is indeed D. Individual displacements translate both modulus densities to the same midpoint and add only a linear carrier phase to w₁₂.

Gaussian integration, with dμ rather than ordinary Lebesgue area, gives
\[
 C_{12}:=\int |w_{12}|^2/K_{12}\,d\mu,\quad
 R_{12}:=C_{12}/T_{12}
 =\frac{X+2Y+4}{2\sqrt{(t_1+2)(t_2+2)(X+4Y+16)}}\le\tfrac12 .
\]
For the integration formula one may first write C₁₂=(L²/T₁₂) det D/sqrt(det B·det(2D−B)). Substitution yields the displayed expression. The last inequality is particularly simple: X=2+t₁t₂−tr(P₁P₂)≤t₁t₂ since det(P₁P₂)=1; hence X+2Y+4≤(t₁+2)(t₂+2), and X+2Y+4≤X+4Y+16. For identical inputs with squeeze tanh r=t, I/M=(9−t²)^(-1/2), T/M=(1−t²)^(-1/2); in particular I≤M/3+(T−M)/4, by differentiating in t².

Now take any finite collection of fixed Gaussian packets g_i (with arbitrary complex amplitudes), translated so pairwise distances→∞; the finite collection may have any prescribed covariance shapes, and pair midpoints need not be separated. Let f=Σ D(a_i)g_i, with physical norm and H modulus tending to the sums M→Σ M_i and H→Σ H_i. In L1, |A_f| differs from Σ|A_i| by o(1), because the fixed Gaussian envelopes are separating. Thus K_f differs in L1 by o(1) from K̃=Σ_{i,j}K_{ij}, and K̃≥K_f≥|w_f|. The Lipschitz bound in section 1 allows K_f to be replaced by K̃ in I with o(1) error. Group K̃ into its diagonal pieces K_ii and pair pieces 2K_ij. Weighted Cauchy at each m yields I(w_f,K̃)≤Σ_i I_i+Σ_{i<j}∫2[Re w_ij]^2/K_ij. Independent of midpoint collisions, the latter tends to C_ij by Gaussian integrability and the rapidly oscillatory linear Weyl carrier (ordinary Riemann–Lebesgue after recentering the midpoint; fixed quadratic phase is absorbed in the integrable factor). Rescaling unnormalized amplitudes multiplies C_ij by the product of their absolute scalar amplitudes, exactly as T_ij. Consequently
\[
 \limsup I(f)\le\sum_i I_i+\sum_{i<j}C_{ij}
 \le M/3+(T-M)/4.
\]
The last inequality charges the diagonal part by the verified one-Gaussian inequality and the off-diagonal terms by C_ij≤H_iH_j/2, whose coefficient relative to 2H_iH_j in T is 1/4. This result controls this entire asymptotic Gaussian-constellation mechanism, not an arbitrary state or arbitrary non-Gaussian profile.

There is a further shape-averaged pair bound. With k_i=1/(t_i+2)∈(0,1/4], weight p_i=H_i/Σ H_i and kbar=Σ p_i k_i, set b_ij=(t_i+2)(t_j+2), a_ij=(X+2Y+4)/b_ij∈[0,1], r_ij=2(k_i+k_j)+4k_i k_j. Then R_ij=a_ij/(2sqrt(a_ij+r_ij))≤sqrt(a_ij)/(2sqrt(1+r_ij)). Defining B_i=(P_i+I)/(t_i+2), trace-one real positive, a_ij=1−tr(B_i B_j)+k_i+k_j. Thus E a_ij≤1/2+2 kbar for independent packet choices (tr(E B_i)^2≥1/2). Also 1/(1+r_ij)=(1+2k_i)^(-1)(1+2k_j)^(-1); secant convexity on [0,1/4] gives E(1+2k_i)^(-1)≤1−4 kbar/3. Cauchy and one-variable maximization yield
\[
 E R_{ij}\le \tfrac12\sqrt{1/2+2\bar k}(1-4\bar k/3)
 \le \tfrac49\sqrt{2/3}<.363 ,
\]
the maximum occurring at kbar=1/12. Since C_ii=I_i and I_i≤M_i/sqrt8, it follows that the asymptotic I/T≤(2/9)sqrt(2/3)+v/(2sqrt8). In particular when v=M/T≤3/5 this is at most .22+(1/3−.22)v (compare the two affine lines at both endpoints). So in the area range around the existing global scalar maximum, arbitrary finite separated fixed Gaussian profiles satisfy even the stronger c=.22 asymptotic bound. No uniform all-state extension was obtained.

## 5. The new missing step

The exact soft-sign functional turns the original endpoint into a bounded conditional inference question rather than an unweighted triangle estimate. The candidate c=1/4 is weak enough to yield a meaningful global improvement if proved, has a sharp local obstruction below 5/27, and is consistent with the entire separated Gaussian-profile limit proven above. However, there is no proof of its control for arbitrary overlapping non-Gaussian rank-one inputs, nor a quantitative reduction of actual states to the Gaussian-packet limit. The common-mask anchoring cannot supply it without retaining the signed interference and the convolution denominator K. The conditional physical I₂ term and positive Jensen gap in section 3 make the remaining comparison precise. No external publication or numerical certification of the all-state candidate.


## 6. Smooth soft-sign Euler equation for a hypothetical auxiliary maximizer

This avoids derivatives of the Wigner sign or moving nodal sets. For a nonzero finite-H f set s=w/K, and let h be any finite-H perturbation. The coherent amplitude modulus p(u)=|A_f(u)| has real directional differential δp(u)=Re[A_h(u) overline(A_f(u))/|A_f(u)|] almost everywhere, with irrelevant values at isolated stellar zeros. Dominance by |A_h| proves the L1 derivative. The ratio differential is
\[
 \delta I=\int (2s\,\delta w-s^2\,\delta K)d\mu,\qquad
 \int s^2\,\delta K\,d\mu
   =\tfrac12\iint s((u+v)/2)^2p(v)\delta p(u)d\mu(u)d\mu(v).
\]
The first follows by the ordinary quotient rule on K>0, with dominated convergence from |s|≤1, the preceding two-variable Lipschitz estimate, and the polarized Wigner/coherent-product L1 bounds. K is strictly positive at every m for a nonzero entire F since its pair factors are nonzero almost everywhere. The second is the pair-change Jacobian 4 and the symmetry of the two differentiated endpoints. Moreover δT=H∫δp, and δM=2Re⟨f,h⟩.

Suppose the auxiliary supremum of (I−M/3)/(T−M) is attained at some state with T>M and value C. Then f maximizes I−CT+(C−1/3)M at zero. Let M_s(f,h)=∫s(r/sqrt2)W(f,h)(r)dr be the frozen soft-symbol polarized form with the linear-in-f convention. Its stationary equation, testing both h and ih, is
\[
 M_s(f,h)+(C-\tfrac13)\langle f,h\rangle
 =\int\left[
     \tfrac{CH}{2}+\tfrac14\int p(v)s((u+v)/2)^2d\mu(v)
          \right]\frac{A_f(u)}{|A_f(u)|}\overline{A_h(u)}d\mu(u).
\]
Indeed ∫2s δw dμ=2 Re M_s(f,h) under the physical chart scaling. Everything is a well-defined pairing on finite-H perturbations; no unjustified global L2 boundedness of Weyl quantization or Bochner integral of the unimodular coherent phase is asserted. This Euler equation includes a positive extra phase-amplitude weight from the convolution denominator. It is materially different from stationarity with the discontinuous true sign W/|W|. Attainment of this *auxiliary* supremum, or a sign-sensitive exclusion of its noncoherent stationary states, is not established. Neither the previous F19 optimizer compactness nor the F19 local neighborhood can simply be reused for this new quotient with the vanishing coherent denominator.
