# A genuine remote endpoint phase forces a quadratic nodal-flux cost

F19 pure, one mode. Working proof, 23 December 2026. This is an all-rank necessary condition, not the endpoint inequality. Notation: in the lab chart z, the absolute coherent envelope of H's Bargmann function is a_H(z)=|H(z)|exp(−|z|²/2); H-norm integrates a_H. Wigner coordinates r are physical (q,p). Weyl displacements in each chart are identified by the fixed real-linear map (length factor √2); mark a physical displacement by Y. S=global sharp J/H², κ=2√2/π. Normalize the actual maximizer f by H(f)=1. Its sign-changing Wigner nodes Γ are regular curves, by FRACTIONAL_SCORE_ELIMINATES_ALL_SINGULAR_SIGN_CHANGING_NODES.md; isolated definite contacts do not belong to Γ.

### Statement

Let b be a finite boundary of the lab coherent-envelope exponential moment domain K and select y_j, its physical vector Y_j, a_j=a_F(y_j)>0 and unit-at-zero magnetic Bargmann translates h_j of f from FINITE_SLOPE_TANGENT_AND_HORMANDER_ANGLE.md. Thus y_j→∞, h_j→h locally uniformly, h(0)=1, and globally a_{h_j}(z)≤exp(−b·z+|z|/j). Assume the limiting signature ℓ_h is not identically zero. This is automatic for |b|<π/√2 by the cosine lower bound, including any possible finite boundary near the universal proven rate 0.636821. There exist fixed R,c>0 and, for all sufficiently large j after extraction,
    ∫_{Γ∩B_R(Y_j/2)} |∇W_f(r)| ds ≥ c a_j |Y_j|².                    (1)
Thus perimeter alone is not what costs: a high density of regular nodal arcs cannot spend all its length on arbitrarily shallow slopes. The result uses the actual H-Hessian budget, not an assumption that true-state phase masks have a generic simple-wave form.

### 1. Remote probes with a uniform quadratic budget despite arbitrarily many Bargmann zeros

After passing to a subsequence, |h_j(z)| has a fixed positive lower bound on |z|≤r₀. Choose smooth χ supported there, χ=1 near zero. Fix d∈(0,1/8). In one complex dimension solve d-bar s_j=d-bar χ by Hörmander with weight
    Φ_j=(1/2−2d)|z|² + log|h_j(z)| + log|z|².
Its complex curvature is ≥1/2−2d>0, even at the zeros. The RHS lies in a fixed annulus inside D(0,r₀), so its weighted norm is uniformly bounded. A solution satisfies ∫|s_j|²e^(−Φ_j)≤C independently of j. Near zero s_j is holomorphic, and the factor |z|^(−2) enforces s_j(0)=0. Singular weights follow by monotone regularization of the log terms. Then p_j=χ−s_j is entire, p_j(0)=1 and
    ∫ e^{d|z|²} a_{p_j}(z)² / a_{h_j}(z) dμ ≤ C'.                 (2)
Indeed outside the support of χ, the desired integrand divided by |s_j|²e^(−Φ_j) is |z|² exp(−d|z|²), bounded. On D(0,r₀), use the lower bound on h_j for the χ part and the same inequality for s_j. Since a_{h_j}≤exp((1+|b|)|z|), (2) implies uniformly bounded ∫a_{p_j}² exp(d|z|²/2) and hence compactness in H by Montel and Cauchy tails. Along a subsequence p_j→p in H with p(0)=1. Write g_j=D(Y_j)p_j. Translation covariance gives ∫ a_{g_j}²/a_F ≤ C'/a_j. All tests are actual Hilbert-space states.

### 2. The nodal reciprocal-gradient upper

A standard consequence of phase-averaging the second differences at an ambient maximizer, for every finite quadratic budget test g, is
    ∫_Γ |W(f,g)(r)|² ds/|∇W_f(r)|
        ≤ C_S [H(f) ∫ a_g²/a_F dμ + H(g)²] .                        (3)
Here absolute constants depend only on coordinate conventions; no sharp constant needed. To check: for f+u exp(iθ)g average θ; the H² increase is ≤C u² [H(f)∫a_g²/a_F+H(g)²], since E|a+v exp(iθ)|−a≤v²/(2a) by Cauchy/Jensen, and |H difference|≤u H(g). In J remove the u²W_g term at cost u²J(g)≤S u²H(g)². The remaining integrand Ψ=E|W_f+2u Re(exp(iθ)W(f,g))|−|W_f| is nonnegative. On a compact regular curve chart use W_f as a coordinate by the implicit function theorem. Dividing by u² and restricting to |W_f|≤O(u) yields by Fatou the positive multiple of |W(f,g)|² ds/|∇W_f| (the exact one-dimensional integral of E|x+2c cosθ|−|x| over dx is 2c²). Exhaust the regular curves by locally finite charts or use coarea on compact supports. This proves (3) with no upper bound on the total number of ovals. By (2), displacement covariance and bounded H(p_j) we infer
    ∫_{Γ−Y_j/2} a_j c_j(r)² ds/|∇W_f(r+Y_j/2)| ≤ C'',
    c_j(r)=|W(f,p_j)(r)|.                                            (4)
In fact c_j→c(r)=|W(f,p)(r)| uniformly, by the displaced-parity Hilbert bound. The Gaussian moment for p and the true maximizer's previous linear exponential moment yield an analytic real-plane cross W(f,p) by the coherent-pair gaussian integral (analytic tube of positive width). This cross is not identically zero by Moyal, so c>0 almost everywhere.

### 3. The regular arcs of genuinely positive weighted length

Choose fixed g* with ℓ_h(g*)≠0. The first Euler sign-flip theorem (REMOTE_EULER_SIGN_FLIP_PERIMETER_NECESSITY.md) gives some fixed ball, a number η>0, and shifts d_j of length π/|Y_j|, such that the phases σ_j(r)=sign W_f(Y_j/2+r) differ between r and r+d_j on a set of area ≥η in that ball for every large j. Indeed its weighted sign-flip integral has positive lower bound, its fixed tail can be discarded, and the cross-Wigner weight is bounded. On the fixed ball discard {c≤3q} of area <η/2 by choosing small q>0. Uniform continuity in the enlarged ball ensures every line segment from remaining r to r+d_j has c≥2q, hence c_j≥q for large j. Each sign-flipping segment crosses a sign-changing regular zero, except a null set; isolated one-sided point contacts are immaterial. In the fixed enlarged ball and open set U={c>q}, the perimeter translation inequality (or the directional one-dimensional slicing estimate) implies
    length((Γ−Y_j/2)∩U∩B_{R+1}) ≥ η/(2|d_j|).
For precision one can use U₂={c>3q/2} in defining the crossing region, where c_j≥q everywhere, or discard boundary points by an arbitrarily small spatial cutoff; every retained segment lies in U₂. Count each crossing with its normal projection, bounded by its arclength. Now (4) bounds the reciprocal-gradient arclength integral on precisely this region by C/(a_j q²). Cauchy on arclength gives length²≤(∫|∇W|ds)(∫1/|∇W|ds), hence (1).

### Consequence for directional tails

Along the selected y_j, u_G(y_j)=exp(b·y_j)a_j≥exp(−|y_j|/(2j)); directions y_j/|y_j|→v support K at b after extraction. Express the nodal flux measure in lab Wigner coordinates (pushforward by the same physical-to-lab map, so its ball is centered at y_j/2). For any c with (c−b)·v>0 the integral of exp(2c·z) against this flux is infinite by (1) on the translated balls. Thus the flux moment domain cannot continue in this outward direction past twice the coherent slope. Conversely for c∈K the interior absolute coherent-pair Gaussian estimates for |ΔW| and |W| give finite exp(2c·z) moments: the centered gaussian is at (z₁+z₂)/2, derivatives cost fixed polynomials in z₁−z₂, covered by an interior neighborhood of c. Integrating the distributional Kato identity Δ|W|=sign(W)ΔW+2|∇W|ds_Γ against cutoff exp(2c·z) yields the finite flux moment; isolated definite contacts add no delta. This bridges the H-amplitude abscissa to an actual nodal-gradient observable, but no contradiction follows merely from both having that same boundary.

No claim of a uniform numerical prefactor, of |b|<π/√2 at every boundary, or of positive Wigner sign outside a bounded set. Sources for d-bar and Fock conventions are given in the companion finite-slope note.