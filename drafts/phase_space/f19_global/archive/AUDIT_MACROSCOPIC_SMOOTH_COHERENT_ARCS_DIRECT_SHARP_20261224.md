# Independent audit: macroscopic smooth coherent arcs, physical chi-square chord formula

Audited exactly MACROSCOPIC_SMOOTH_COHERENT_ARCS_CONDITIONAL_CHISQUARE_CHORD_FORMULA.md, SHA256 275C46BB4238F180EC95D06C356143FB583B1452CF21B175FA6D8330414D9D25, on 2026-12-24. Independent original-Wigner lane review; no external publication, no change to audited manuscript.

**Verdict:** the asymptotic theorem is valid as stated for fixed smooth embedded compact arcs, with fixed smooth complex compactly supported envelopes. No substantive mathematical flaw found. All-dimensional or finite-state endpoint claims would be unsupported.

## Normalization

With $z=R\gamma(s)+vn(s)$ and $s'=s+\ell/R$, removing the phase at $\ell=0$ leaves $R\ell(S'+\operatorname{Im}\overline\gamma\gamma')+(\ell^2/2)(S''+\operatorname{Im}\overline\gamma\gamma'')+v\ell\operatorname{Im}\overline n t=-v\ell$ to leading order. Unit-speed gives $\operatorname{Im}\overline t t=0$, and $n=it$. The overlap modulus tends (after multiplying by $\sqrt R$) to $|A_0(s)|\int e^{-(\ell^2+v^2)/2-i v\ell}\,d\ell=\sqrt{2\pi}|A_0(s)|e^{-v^2}$. Scalar phase removal is essential; this is additive uniformly even at amplitude zeros. Since the arc is compact, injective and regular it has a global chord-arc lower constant, and its interior has a sufficiently thin injective normal tube, with compact amplitude support away from both ends. The distance bound in the manuscript extracts an integrable Gaussian in $\ell$ plus a harmless $1+d_z$ factor, giving $CR^{-1/2}e^{-k d_z^2}$. With support margins one can take a slightly longer interior subarc around the support, still within the original arc; points lying outside its thin tube, including end caps, are exponentially distant from the support or have lower-order tube-cap contributions. This suffices for norm, L1 cost and all fixed polynomial radial moments by integration.

The coherent resolution of identity gives $\|g_R\|^2\to(2\pi/\pi)\int e^{-2v^2}dv\,\|A_0\|_2^2=\sqrt{2\pi}\|A_0\|_2^2$. For $d\mu=d^2z/\pi$, $p_R\sqrt R\to(2\pi)^{1/4}A(s)e^{-v^2}$ and
\[
 \frac{T}{R}\to \frac{Z_0^2}{\sqrt{8\pi}},\qquad
 \frac{p_Rd\mu}{2H}\rightharpoonup\frac{A(s)ds}{Z_0},\qquad
 p_R^2d\mu\rightharpoonup A(s)^2ds
\]
with the last two understood at scale $R$. Correct.

## Midpoint identities and regular values

The exact parity/Fourier identity in the named companion gives
$\rho_R=4w_R^2d\mu$ a probability, with $\rho_R*(4e^{-4|z|^2}d\mu)$ the midpoint law of $p_R^2$ endpoints. Scaling removes this centered fixed Gaussian: for bounded Lipschitz tests the change is at most the Gaussian first moment times $\mathrm{Lip}/R$. Thus weak convergence to $\Lambda$ does not require deconvolution or pointwise Wigner asymptotics. Similarly $K d\mu/T$ is the midpoint of normalized $p_R$ endpoints: the ordinary pair-coordinate change has Jacobian 4 and $\int p_R=2H$.

For a regular-value compact set separated from boundary and critical images, preimages lie in a compact interior set with $j>0$ bounded below. Finite inverse charts follow by compactness; choose sufficiently small partition-of-unity charts on which inverse maps have uniformly positive lower Jacobian and remain injective under small C1 perturbations (local derivative closeness to one invertible matrix suffices). Charts and Jacobians are valid for all transverse offsets $\max(|v|,|v'|)\le\epsilon R$ with sufficiently small fixed $\epsilon$; inverse images outside these charts cannot appear by compactness. First take bounded transverse offsets, under which local asymptotics and inverse chart deformations are uniform, then let this bound grow using the Gaussian majorant and uniform inverse-chart multiplicity. For offsets beyond $\epsilon R$ or tube endpoints with a positive support margin, one factor of the direct convolution is exponentially small in R in supremum norm, while the other has L1 norm O($\sqrt R$). Hence the local density convergence, not merely weak convergence, is justified.

Ordered midpoint Jacobian is $j/4$, hence normalized $p_R$ endpoint density at scale R converges to $4\sum_{\rm ord}b/(Z_0^2 j)$. Together with $T/R$ this yields $TK_R(Ry)\to Z_0^2\sum_{\rm unord}b/j$. The exact weak Wigner-square limit has ordinary density $8\sum_{\rm unord}b^2/j$ on these same charts. Both factors of 2 from ordering, and the factors of $\pi$, agree. No unique-chord assumption has been slipped into the denominator. The integrand's multiple-chord dependence is a ratio of sums, not a sum of ratios.

## Singular, zero-denominator and exterior control

The inequality $|w|\le K$ plus Cauchy yields measure domination $I_R(E)/T\le R\sqrt{|E|\rho_R(E)}/(2\sqrt\pi T)$ (ordinary scaled area). The coefficient remains bounded. The compact critical image is null by Sard; the compact boundary image is null as a smooth one-dimensional image. Their neighborhoods can be discarded at arbitrarily small area cost, even when $\Lambda$ has positive singular mass. For formal cutoffs one may take smooth continuous functions equal to zero near the compact null set and equal to one outside its small-area open neighborhood; no regularity of arbitrary neighborhood boundaries is needed.

On compact regular support, $L=Z_0^2\sum b/j$ continuous, nonnegative, and zero only where all chord products vanish; $\Lambda$ puts no mass there. Cut off continuously below L=eta; on the complement uniform reciprocal convergence follows. Bound the discarded contribution by the square-root area/mass estimate with a continuous majorant supported where L<=3 eta. The limiting majorant mass tends to zero as eta->0. This proves the ratio formula even at vanishing amplitudes. The regular limiting integrand is bounded by the sum of chord products, finite by the area formula.

For each fixed integer j>=1, Jensen under centered independent Gaussian convolution (no assumption of finite $\rho_R$ moments needed in advance, by positivity) and midpoint convexity bound $\int |m/R|^{4j}d\rho_R$ by the $p_R^2$ endpoint radial moment. The latter converges and has limsup <=$(\sup|\gamma|)^{4j}$. Weighted exterior Cauchy is exactly
\[
 \frac{I_R(|m|/R>D)}{T}
 \le\frac{R}{2T}
 \left(\int |m/R|^{4j}d\rho_R\right)^{1/2}
 \frac{D^{1-2j}}{\sqrt{2j-1}}.
\]
Take R->infinity at fixed j, then j->infinity for D>$\sup|\gamma|$. Correct order of limits, no unproved uniform large-j estimate.

## Constant and comparison to the direct multigraph theorem

Substituting the ordinary regular density and denominator into $I/T=(1/4)\int (TK)^{-1}d\rho_R$ yields $(2/Z_0^2)\int(\sum b_i^2/j_i)/(\sum b_i/j_i)\,dy$. The numerator/denominator ratio is a weighted average of the $b_i$, at most their sum. The area formula on unordered pairs gives integral of that sum at most $(1/8)\int A(s)A(t)j(s,t)\,ds\,dt$. Consequently $I/T\le 1/(2\pi)+o(1)$ by the standard absolutely summable negative even-cosine Fourier series for $|\sin|$. If the arc is straight all midpoint values comprise an area-null set, correctly giving limiting ratio zero; this is not in conflict with its Wigner-square weak mass. The affine auxiliary quotient has the same limit because $M=1$ and $T\to\infty$.

In physical quadratures $J=2\int|w|d\mu$, so the Cauchy implication for these states in the presented **fixed** coherent coordinates is $\limsup J/T\le \sqrt{2/\pi}\approx0.7978845608$. This is complementary to SHARP_SEMICLASSICAL_MULTIGRAPH_ANGULAR_DISPERSION_BOUND.md: that independent direct calculation obtains a $2/\pi$ real-pair stationary-phase gain and Haar mean of $|\sin|^{1/2}$, hence the sharper 0.6867250604 within its own fixed polynomial-phase, fixed Schwartz-envelope families, even after optimizing arbitrary lambda-dependent pure Gaussian windows. The two constructions have distinct hypotheses and neither asserts reduction of all high-scale states, much less all intermediate stationary states, to its family. Do not apply the graph bound to the coherent-arc theorem by an unjustified identification or claim that the latter is uniform over varying arcs or metaplectic transforms.

Audit identifies no necessary mathematical correction; the explicit continuous cutoffs and the finite chart injectivity explanation above make two standard compactness steps more transparent. Neither this audit nor the two asymptotic theorems improves the previously certified global finite upper bound to 1.
