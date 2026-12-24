# Exact optimizer-exclusion certificates after the redundant lattice cutoff, and a sparse Euler constraint

Private working note. This does not perform the enormous finite search and does not prove F19. It describes an exact proof certificate that, if completed, excludes the actual maximizing state rather than adding a positive truncation error to a global numerical upper bound. The final section gives a proved extra necessary restriction on any actual supercritical maximum admitting a sparse coherent representation.

## 1. Finite net of actual-optimizer approximants

Use the established attained maximum theorem, uniform exponential coherent-amplitude localization, and the explicit two-coset synthesis/cutoff in REDUNDANCY_TWO_EXPLICIT_WEIGHTED_CUTOFF_AND_PHYSICAL_GRAM.md and EXPLICIT_MAGNETIC_PREFRACTOR_WEIGHTED_DUAL_CUTOFF_205.md. If $S>1$, some actual centered $f$ has $H(f)=1$, $J(f)=S\in[1,1.119172014]$. It admits, to any prescribed positive error, an actual finite two-coset coherent synthesis $f_N$ whose coefficient l2 norm is at most one. Optionally use the certified retained physical spectral subspace with its separate discard error. Its coefficients still have l2 norm at most one.

Cover that bounded finite coefficient ball by a finite rational complex net. A coefficient Euclidean error $\rho$ costs at most $\sqrt d\,\rho$ in H for $d$ coherent atoms by triangle. Thus there is a net center $g$ which is a known explicit finite coherent sum and
\[
       H(f-g)\le\epsilon
\]
where $\epsilon$ includes the known synthesis, optional discard and net errors. It is harmless to cover the larger ambient finite coefficient ball rather than only the retained space, since any surviving genuine optimizer must lie in that cover. We do not use a lower coefficient Gram bound for this step.

For every net center, at least one of the exclusion tests below, with all certified margins including $\epsilon$, is SUFFICIENT to exclude a true supercritical $f$ in its H-ball. If every center is excluded, contradiction proves exact $S=1$ (not $S\le1+\epsilon$). This requires no prior positive lower bound on the size of a possible strict violation.

Easy tests first:
- The actual optimizer must have $\|f\|_2\le1$ and $J(f)=S$. The bilinear H bound gives $|J(g)-S|\le\sqrt2(2+\epsilon)\epsilon$. Thus infeasibility of the resulting S interval, including $[1,1.119172014]$, excludes the ball. Likewise $|H(g)-1|\le\epsilon$ is necessary.
- If $\|g\|_2>\epsilon$, its normalized vector differs in Hilbert norm from $f/\|f\|_2$ by at most $2\epsilon/\|g\|_2$. A certified coherent overlap/distance at $g$, plus this radius, puts the entire ball in the independently proven normalized trace-cap neighborhood if the resulting distance is at most the square root of that cap. Then a supercritical $f$ is impossible. Any specific coherent test suffices: a global best-overlap computation is not required.
- A fixed pure finite-H perturbation $v$ is an exact ascent witness on the ball if
\[
 J(g+v)-\sqrt2(2H(g+v)+\epsilon)\epsilon
       > S_{\rm hi}\,[H(g+v)+\epsilon]^2,
\]
where $S_{\rm hi}$ is the valid upper endpoint of S for this ball. This is simply the strict upper-norm violation of the required global maximality of the unknown $f$ by the actual state $f+v$. For a bounded H-linear transformation of $f$ one can substitute its operator error bound in the same test. All quantities at $g,g+v$ may use the earlier certified cell averages. This test uses no sign differentiation.

## 2. An exact finite Euler feasibility test with common unknown sign and phase

Use physical $r=(q,p)$ and $d\mu=dr/(2\pi)$. For a finite family of known pure coherent-synthesis test functions $h$ the actual ambient Euler equation at $H(f)=1$ is
\[
  \int \sigma_f(r)\widetilde W(h,f)(r)\,d\mu(r)
      =\frac12\int \beta_f(r) A_h(r)\,d\mu(r),\qquad
  \widetilde W=2\pi W,\quad
  \sigma_f=\operatorname{sign}W_f,\quad
  \beta_f=S\,\overline{A_f}/|A_f|.
\]
The unknown sign and phase field in this equation are *the same* for every h. Because both sides are complex-linear in h in a consistent convention, each h yields two real tests. The phase at a zero of $A_f$ is immaterial. Polarized norm continuity bounds the error from replacing $f$ by $g$ on the left by $\sqrt2 H(h)\epsilon$. Also, pointwise and uniformly in r,
\[
  |A_f-A_g|\le \epsilon,\qquad
  |W_f-W_g|\le\pi^{-1}(2+\epsilon)\epsilon ,
\]
by coherent evaluations and the displaced-parity operator bound.

Partition a large square in the physical phase plane into small cells $Q_i$ of side $h_{\rm grid}$, with representative $r_i$. At each cell use certified analytic Gaussian derivative bounds for the known $g$ to bound
\[
  u_i\ge\sup_{Q_i}|A_g(r)-A_g(r_i)|,\quad
  v_i\ge\sup_{Q_i}|W_g(r)-W_g(r_i)|.
\]
Set $\eta_i=u_i+\epsilon$. Let the variables $\sigma_i,\beta_i$ denote possible cell averages of the actual fields above; also retain a common real variable S in its certified interval.
- Always $-1\le\sigma_i\le1$, and if $|W_g(r_i)|>v_i+(2+\epsilon)\epsilon/\pi$, its value is fixed to the corresponding real sign.
- Always $|\beta_i|\le S$. If $|A_g(r_i)|>\eta_i$, additionally impose
\[
 |\beta_i-S\overline{A_g(r_i)}/|A_g(r_i)||\le
       2S_{\rm hi}\eta_i/|A_g(r_i)|.
\]
This follows from the elementary normalization estimate $|a/|a|-b/|b||\le2|a-b|/|b|$, and convexity of the disk under averaging. On unresolved cells no favorable phase is assumed.

Use exact or interval-enclosed cell integrals $w_{hi}=\int_{Q_i}\widetilde W(h,g)d\mu$ and $a_{hi}=\frac12\int_{Q_i}A_h d\mu$. Necessarily
\[
        \left|\sum_i\sigma_i w_{hi}-\sum_i\beta_i a_{hi}\right|
            \le D_h
             \qquad \text{for every tested }h.                   \tag{1}
\]
Here $D_h$ is the sum of rigorously controlled terms:
1. $\sqrt2 H(h)\epsilon$ from changing f to g in the Wigner test.
2. $2h_{\rm grid}\int_{\rm box}|\nabla\widetilde W(h,g)|_1 d\mu$, where subscript 1 is sum of the two directional derivative magnitudes, from replacing the sign by its average in each cell.
3. $S_{\rm hi} h_{\rm grid}\int_{\rm box}|\nabla A_h|_1 d\mu$, from replacing the phase by its average, including the factor 1/2.
4. $\int_{\rm outside}|\widetilde W(h,g)|d\mu + \frac12 S_{\rm hi}\int_{\rm outside}|A_h|d\mu$.
5. outward-enclosed matrix-integral arithmetic errors.

The cell averaging estimates are the square Poincare L1 bound used in the conditioned spectral certificate; the signed field minus its cell mean annihilates the constant term, and has modulus at most two. Every kernel involving the known coherent sums is an explicit Gaussian times a linear phase, so all derivatives, tails and arithmetic uncertainties have effective bounds. None of these estimates differentiates the unknown sign or unknown unit phase.

For an all-linear feasibility check relax disks to their enclosing real-coordinate rectangles, and each complex residual magnitude in (1) to separate real/imaginary bounds. The resulting finite linear inequalities in $\sigma_i,\Re\beta_i,\Im\beta_i,S$ are necessary for a true optimizer in the ball. An exactly certified infeasibility of this *relaxation* is therefore a valid exclusion, even if it leaves many false feasible points. One can keep the original convex disks as second-order cone constraints to tighten it. Unresolved zeros have not been assigned a favorable sign or an artificial independent phase per test direction.

A fixed finite perturbation witness from §1 may exclude centers passing these first-order tests; neither filter alone is claimed sufficient.

## 3. What a finite exact endpoint proof would need

The uniform explicit exponential tail and H normalization give compactness of the relevant centered optimizer envelope by coherent amplitude tightness and Hilbert weak subsequences, then local uniform coherent convergence. Existing variance and moment bounds are closed under that convergence; one may work with their slightly enlarged fixed sublevel sets. Nonzero f in this envelope has real analytic Wigner in a small tube (from the localized coherent synthesis) and nonzero entire Bargmann symbol. Their zero sets have zero planar measure.

Consequently, if a candidate in that compact envelope actually violates the Euler equation at $S=J(f)$, the finite test just described can detect it in principle with a strict margin. Choose a witnessing h from coherent finite sums, which are H-dense by synthesis and the bounded Euler functionals. As the H-error, grid and integral errors tend to zero, sign/phase constraints converge to those of the true state at every nonzero sample location (or in measure on compact boxes). Unresolved sets shrink in measure; the integrable Gaussian test envelopes and tails give convergence of the linear residual bounds. A strict violation therefore persists on a small neighborhood. Strict finite ascent tests and the safe coherent cap likewise give open exclusions; $J(f)<1$ gives an open ratio exclusion.

Thus a *sufficient* exact proof route would be to establish that every candidate in the compact envelope is either in the safe coherent neighborhood, has strict ratio <1, fails the true Euler equation, or admits an actual strict ascent perturbation. With that statement, compactness gives a finite subcover and the explicit approximation plus feasibility margins above can implement it without a positive final truncation error. Equivalently one can try to establish all the finite exclusions directly; success is independently sufficient even without such a qualitative coverage theorem.

We do NOT assert that this covering condition is known: in particular a noncoherent actual equality state at S=1 would not be rejected merely by these first-order and ascent tests. Also finite-stellar or finite-array ambient nonstationarity at each fixed point gives no rate uniform against the cutoff error for unbounded ranks; approximate arrays may approach an infinite-rank stationary state arbitrarily well. The finite net and feasibility system are far too large at the current explicit constants, and have not been executed. The result is an exact certificate formulation that exploits actual maximum/Euler structure, not a proved all-state bound by finite-section enumeration.

## 4. A moderate-spacing necessary coefficient restriction at any sparse supercritical optimizer

This independently uses the same general real-cross marker estimate and explicit variance localization, not the foregoing enormous grid. It does NOT certify every sparse array at this spacing.

Suppose a hypothetical normalized centered maximum has the absolutely convergent coherent decomposition $f=\sum_j c_j|\alpha_j\rangle$, nonzero coefficients and distinct centers in coherent coordinates $\alpha=(q+ip)/\sqrt2$. Test Euler against the normalized coherent at a site $\alpha_j$ (with its phase aligned to $c_j$). If the physical center modulus is at least 600, the test's own absolute Husimi law is a standard coherent Gaussian around that center. Its mass inside physical radius500 is at most $\exp(-100^2/4)$, by the radial tail of the variance-two Gaussian. The already proved bare cross marker bound with $q=.99$, central f core205, noise cutoff60 and carrier cutoff230 therefore gives $\|\Re W(f,e^{i\vartheta}|\alpha_j\rangle)\|_1<.962$ for every phase: the same probability estimate as the audited strong magnetic-tail bound applies with an even smaller core error. Euler and $S\ge1$ give the upper bound $.962$ on real aligned $\ell_f$ for this test.

On the other hand, in the coherent-coordinate disk $|z-\alpha_j|\le3$, the relative modulus of the sum of the other amplitudes against $c_j\langle z|\alpha_j\rangle$ is at most
\[
 U_j=\sum_{i\ne j}|c_i/c_j|
                  \exp[-d_{ij}^2/2+3d_{ij}],\qquad
 d_{ij}=|\alpha_i-\alpha_j|.
\]
If $U_j\le.1$, the cosine of the phase mismatch is at least $\sqrt{.99}$ on that disk (the relative complex amplitude belongs to the radius-.1 disk about one). The outside mass of the coherent-amplitude unit probability is $e^{-9/2}$. Consequently the real aligned Euler phase functional would be at least
\[
      (1-e^{-9/2})\sqrt{.99}-e^{-9/2}>.972,
\]
contradiction. Thus every site with $|\alpha_j|\ge600/\sqrt2$ at such an optimizer must obey
\[
    |c_j|<10\sum_{i\ne j}|c_i|e^{-d_{ij}^2/2+3d_{ij}}.           \tag{2}
\]
This excludes a remote reasonably isolated dominant coefficient directly at a moderate separation, without converting the profile to a trace-near-coherent state.

For a D-separated coherent constellation with $D\ge10$, set $b=D/2-4\ge1$. Packing in annuli by disjoint radius-$D/2$ disks shows that around any center at most $16k+8$ sites can lie in shell $kD\le d<(k+1)D$ ($k\ge1$): compare the enlarged annulus radii $(k-.5)D,(k+1.5)D$. Since
\[
  e^{-d^2/2+(3+b)d}\le e^{-kD}\quad (d\ge kD),
\]
the uniform row sum of this weighted kernel is at most
$\eta_D=\sum_{k\ge1}(16k+8)e^{-kD}<.002$.
Multiply (2) by the capped weights $w_j(T)=e^{b\min(|\alpha_j|,T)}$, noting $w_j/w_i\le e^{b d_{ij}}$, and sum over the remote j. Absolute summability makes this legitimate for every finite T. The inner sites have total weighted coefficient mass at most $e^{b\,600/\sqrt2}\sum_{\rm inner}|c_i|$. Absorb the remote right side (bounded by $10\eta_D$ times the full weighted sum) and let T increase:
\[
 \sum_j |c_j|e^{b|\alpha_j|}
 \le \frac{e^{b\,600/\sqrt2}}{1-10\eta_D}
             \sum_{|\alpha_i|<600/\sqrt2}|c_i|.                  \tag{3}
\]
In particular there must be some inner coefficient at an actual optimizer under these hypotheses. This is an exact additional localization and local-neighbor balance condition specific to a physical coherent sparse decomposition; it leaves open coefficients with a sufficiently steep neighbor gradient. It does not contradict the general optimizer bounds or prove sharp F19 at D=10. The separate sparse all-cardinality theorem remains valid at its certified larger separation, and any separately audited improvement of its near-coherent cap can be directly substituted in that theorem.
