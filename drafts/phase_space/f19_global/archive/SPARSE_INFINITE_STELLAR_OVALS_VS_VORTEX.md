# An isolated stellar shell cannot occur infinitely often at an ambient F19 maximizer
Private independent research note. This is an infinite-stellar stationary-point exclusion, not J<=H².

## The class and result

After a possible physical displacement/rotation, suppose the Bargmann function can be written
\[
 F(z)=C z^{m_0}\prod_{l\ge1}(1-z/b_l)^{m_l},\qquad
 \sum_{l\ge1}m_l/|b_l|<\infty ,
\]
with distinct nonzero b_l and nonnegative integer multiplicities (positive at the listed stars). A linear exponential factor in a canonical-product representation can be removed by physical displacement, shifting all roots and changing the harmless scalar and possibly the finite factor at zero. Finite sums of shifted reciprocal zeros remain summable. For a nonzero star define the reciprocal separation sum, including a possible zero at the origin,
\[
 E_j=m_0/|b_j|+\sum_{l\ne j}m_l/|b_l-b_j|.
\]
**Theorem.** If a subsequence has |b_j|→∞, bounded m_j and E_j sqrt(log |b_j|)→0, the pure state with Bargmann function F is not stationary for the ambient J/H². The conclusion holds without artificially cutting off Fock number. The zero-sum condition makes F of exponential type zero: log sup_{|z|<=r}|F|=o(r) by bounding each log(1+r/|b_l|)/r by 1/|b_l| and applying dominated convergence. In particular these are ordinary finite-H pure states of Gaussian-weighted spatial decay.

**Example.** F(z)=sin(π√z)/(π√z), with its removable value at zero, is an entire amplitude of order 1/2. Euler's sine product gives the simple stars b_j=j². For k≤2j, 1/|j²−k²|≤1/(j|j−k|); for k>2j it is ≤2/k². Thus E_j=O((1+log j)/j) and the theorem applies. This nonperiodic, genuinely infinite constellation does not reduce to a finite linear combination of coherent states.

## Matched-frequency Euler identity

Use dγ(z)=exp(−|z|²/2)d²z/(2π), H=∫|F|dγ, σ(z)=sign W_f(z) in the lab Wigner chart. For subexponential F, the cross symbol with h=e^{kz} is exactly e^{kz} F#(bar z−k), F#(w)=conj(F(conj w)); this follows by the Gaussian anti-Wick integral or the Fock series (absolute convergence here). The actual Wigner function is real analytic and has area-null zeros. Stationarity would imply equality of the complex derivatives of J and S H², S=J/H². At a coherent test with k=conj(a+b), complete the square, set z=a+u, and cancel the common nonzero exponential and scalar phase. With R=|a| and e a real unit vector satisfying R e·u=Im(conj(a)u), we obtain
\[
 \int \sigma(a+u)e^{iR e\cdot u} A_b(u)\,d²u
 = SH \int {\overline{F(a+u)}\over |F(a+u)|} e^{iR e\cdot u} B_b(u)\,d²u . \tag{1}
\]
Here B_b(u)=exp(i Im(conj(b)u))exp(−|u−b|²/2), A_b(u)=B_b(u) conjugate(F(u−b)). A common area normalization is suppressed. The integral of the left with σ identically one is O(e^{-cR²}) for bounded b: it is, up to a unit phase and constant, exp(−|a+b|²/2) conjugate(F(a+b)), by the Hilbert coherent identity. This exact identity and bounds need no curvature assumption on a maximizer.

## True nodal ovals near a remote star

Take a=b_j, pass to a subsequence with fixed m_j=m≥1 and e=e_j converging to e_∞; write L=5 sqrt(log R). Factoring the product about a gives
\[
 F(a+u)=c_j u^m G_j(u),\qquad
 G_j(u)=\prod_{b_l\ne a}(1+u/(a-b_l))^{m_l}
\]
with the obvious origin factor. For all u, |G_j(u)−1|≤exp(E_j|u|)−1, e.g. by expansion of the absolute product. On |u|≤2L, G_j stays nonzero and uniformly close to 1; its logarithmic derivatives satisfy |(log G_j)'|≤2E_j, |(log G_j)''|≤4E_j² there for large j by summing the explicit fractions. On fixed complex disks G_j→1 with every finite derivative.

For the lab Wigner sign it is not enough to infer the sign of W merely from a small holomorphic error. Use the absolutely convergent two-variable Gaussian identity
\[
 {\cal S}_F(z,\bar z)=\int F(z+v)\overline{F(z-v)} e^{-|v|²}d²v/\pi,
 \qquad W_f(z)\propto e^{-|z|²/2}{\cal S}_F(z,\bar z).
\]
The integral is obtained first on coherent dyads or monomials, then by the subexponential bounds on F. For complex polarization one may move the two center variables independently on fixed bounded complex disks. Removing |c_j|², the error relative to replacing u^mG_j(u) by u^m is bounded for |u|=r≤L by
\[
 C_m E_j (1+r)^{2m+1}\exp(2 E_j r).
\]
Indeed |G_j(u+v)conj(G_j(u−v))−1|≤exp(2E_j(r+|v|))−1 in the integral, bounded by 2E_j(r+|v|)exp(2E_j(r+|v|)); all remaining Gaussian polynomial moments are uniform for E_j≤1. The model self-symbol is K_m(r)=(-1)^m m! L_m(r²), strictly positive beyond its largest simple root and asymptotic to r^{2m}. On a fixed disk the convergence holds in C^k for each k, by the polarized integral and Cauchy derivative estimates. The implicit function theorem (or its elementary radial version) now yields precisely m disjoint smooth nodal ovals near the concentric circles at positive zeros of L_m(r²), C^5 converging to these circles. They have uniform strictly positive curvature when oriented as convex ovals. Elsewhere in each fixed disk the sign is that of K_m. Beyond a sufficiently large fixed radius r0 through r≤L, the error divided by the positive leading model is O_m(E_j(1+L)exp(2E_j L))=o(1). Thus there are no additional negative islands in this entire growing window.

Because F is zero exponential type, the absolute A_b and B_b tails at |u|≥L−1 are O(R^{-5}) for any fixed b, for all sufficiently large R. Enlarging the threshold to allow a fixed finite collection of b is harmless.

## Point vortex versus oval endpoints

The right integral in (1) is O_b(R^{-2}log R). On |u|≤L it has phase a constant times (bar u/|u|)^m · bar G_j/|G_j|. Cut out |u|≤2/R with a smooth radial cutoff; its integral is O(R^{-2}). Also use a smooth cutoff equal to 1 below L−1 and 0 above L, with uniformly bounded first two derivatives; the removed tail is negligible. Two integrations by parts in the unit direction e_j bound the remaining integral by R^{-2} times a second-derivative L1 norm. Near 0 the first two derivatives of the angular factor are O_m(|u|^{-1}) and O_m(|u|^{-2}), respectively; the latter integrates from 1/R to 1 with cost O(log R). Derivatives of the inner cutoff contribute only O(1) to the L1 bound, by annular area. Derivatives of the nonzero G_j phase have the uniform log-derivative bounds above. The fixed B_b and its derivatives have ordinary Gaussian tails; these facts prove the estimate.

For the left integral use σ=1−2 times the indicator of the set where W is negative. Its constant-1 part is exponentially small by (1)'s Hilbert companion. The remaining part is, up to negligible tails, a signed sum of integrals over the interiors of the m strictly convex ovals. Each integral has a standard endpoint stationary-phase expansion with two terms of order R^{-3/2}: integrate e^{iR e·u} by parts once using the divergence theorem to place e·n times A_b on the boundary; repeating for the interior derivative gives an O(R^{-2}) remainder. The boundary stationary points are the two points whose normals are ±e_j, nondegenerate because of the uniform curvature. The one-dimensional stationary phase coefficients there are fixed nonzero universal factors times inverse square root of curvature and e·n; the phase includes exp(iR e·p_j). Remainders are O_b(R^{-2}) or better, uniformly in j by the C^5 convergence to a fixed circle, uniform curvature, compact radius and the fixed smooth amplitudes A_b. All 2m points p_{j,h} converge to DISTINCT collinear points p_h=±r_l e_∞ (different Laguerre radii). The aggregate leading term therefore is
\[
 R^{-3/2} \sum_{h=1}^{2m} c_{j,h} A_b(p_{j,h}),
 \qquad 0<c\le |c_{j,h}|\le C .
\]
The annular orientations merely change coefficient signs. Looking at a single b could miss the term by cancellation.

No such cancellation can occur for every b. The functions b↦A_b(p_h) are linearly independent: after y=−b and conjugation they are the coherent amplitudes of the Weyl translates D(−p_h)f. The p_h are collinear; a metaplectic rotation makes the translates ordinary real translations. The Fourier transform of a linear dependence would be a nonzero trigonometric exponential polynomial times the L² Fourier transform of f. An exponential polynomial cannot vanish on the positive-measure support of that nonzero transform unless all coefficients vanish. Thus we can fix 2m finite offsets b_1,...,b_{2m} for which the limiting evaluation matrix [A_{b_i}(p_h)] is nonsingular. Local continuity implies the matrices evaluated at p_{j,h} remain uniformly invertible. Consequently for at least one fixed-list offset per j the left integral has modulus ≥ c'R^{-3/2}, while for every offset the right one is O(R^{-2}log R). This contradicts (1).

## Scope

The geometric part only needs these estimates locally: a point-vortex phase with two controlled derivatives outside a 1/R hole, a fixed group of smoothly converging strictly convex sign interfaces with distinct collinear limiting normal points, and negligible contributions outside the chosen window. The product and reciprocal-separation hypotheses above are explicit sufficient conditions establishing them for actual states, rather than assumed visual features of a numerical plot. Arbitrarily many nearby zeros, multiplicities tending to infinity, higher-genus configurations, and genuine order-two growth are not covered. No evidence implies that an arbitrary optimizer must have this separated subsequence. The result excludes attainment within this explicit infinite family, not values >1 of individual family members.
