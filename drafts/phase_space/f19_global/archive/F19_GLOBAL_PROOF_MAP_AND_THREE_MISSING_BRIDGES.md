# F19: proof map and the three exact missing bridges
*Internal mathematical working manuscript — 23 December 2026. For the next proof cycle, not for publication.*

## 0. Problem, scope, and current certified result

For a one-mode pure state, use physical quadratures with $[Q,P]=i$, $W_0(q,p)=e^{-q^2-p^2}/\pi$, coherent state $|r\rangle$, and
$$
 J(f)=\int |W_f(r)|\,dr,\qquad H(f)=\frac1{4\pi}\int|\langle r|f\rangle|\,dr,\qquad
 T=H^2,\quad M=\|f\|_2^2,\quad S=\sup_{f\ne0,\,H<\infty}J/T .
$$
The vacuum and all its displacements give $J=T=M$; the requested statement is $S=1$ or a rigorous physical witness $J>T$. The verified interval is
$$
                    1\le S<1.119172014.
$$
It holds without a Fock cutoff. Mixed states inherit the pure constant: Wigner $L^1$ is convex, whereas the square of the integrated square root of the Husimi density is superadditive under positive mixing by vector-valued Minkowski. Thus pure-state resolution suffices. **No strict physical counterexample or full sharp proof is known in this working record.** The area theorem in the separate manuscript is not this norm theorem.

Audit notation in this map: **A** means an explicit independent proof review or independently reproduced derivation is already recorded in the local research files/team reviews; **W** means a working mathematical deduction is recorded but this map is not claiming a separate end-to-end audit of all its details; **OPEN** means a missing, *not established*, implication. All filenames below are in this directory. Numerical exploration, where cited, is not used as a proof of the missing inequality.

Main reference: [F19 problem record](https://openquantumproblems.com/p/F19). The local quantitative certificate is [F19_GLOBAL_1119172014.md](F19_GLOBAL_1119172014.md), [TOWNES_SHARP_HEAT_CERTIFIED.md](TOWNES_SHARP_HEAT_CERTIFIED.md), and the independent [TOWNES_AND_PARITY_INDEPENDENT_AUDIT.md](TOWNES_AND_PARITY_INDEPENDENT_AUDIT.md), **A**.

## 1. Reduce to an actual all-rank optimizer, not a near-maximal trial

1. **Attainment and compactness (A).** The sharp bilinear Gaussian coherent bound $\|W(f,g)\|_1\le\sqrt2 H(f)H(g)$ makes $J$ continuous in $H=M^1$. For fixed background $f$, a weakly escaping sequence $g_j$ with $H(g_j)=1$ costs at most $\kappa H(f)$ in $\limsup\|\mathrm{Re}\,W(f,g_j)\|_1$, where $\kappa=2\sqrt2/\pi<1$. Gaussian localization and this strict real-cross loss exclude splitting/vanishing of maximizing sequences for $S\ge1$. The supremum is attained; maximizers normalized by $H=1$ are compact modulo Weyl displacement. [single_mode_compactness_bargmann.md](single_mode_compactness_bargmann.md); [EXTREMIZER_TAILS_INDEPENDENT_AUDIT.md](EXTREMIZER_TAILS_INDEPENDENT_AUDIT.md).
2. **Uniform localization (A).** Let $\nu=|\langle r|f\rangle|dr/(4\pi H)$ and center its first moment. Define, in standard coherent Bargmann coordinates $z=(q+ip)/\sqrt2$ up to orientation,
   $$
     D=T\,\mathrm{Var}_{|F|d\gamma_2/H}(F'/F),\qquad N=-\tfrac14\int\operatorname{sgn}(W_f)\Delta W_f\,dr,\qquad d\gamma_2=e^{-|z|^2/2}d^2z/(2\pi).
   $$
   The Gaussian marker estimate excludes $D/T\ge1050$ from a noncoherent optimizer with $J/T\ge1$; its centered physical amplitude variance is $2D/T+4<2104$. At an actual optimizer $\mathbb E_\nu e^{|r|/200}<25$. These bounds give all polynomial Hilbert moments and smooth decaying Wigner derivatives; they do not assert a Gaussian envelope with a uniform strict quadratic margin. [EXACT_GAUSSIAN_MARKER_NODAL_THRESHOLD.md](EXACT_GAUSSIAN_MARKER_NODAL_THRESHOLD.md), [OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md](OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md), [AUDIT_MAGNETIC_FILTER_AND_TAIL_RATE.md](AUDIT_MAGNETIC_FILTER_AND_TAIL_RATE.md).
3. **Actual Euler equation (A).** In a consistently complex-linear convention let $\ell_f(g)=\int (\overline A_f/|A_f|) A_g\,dr/(4\pi)$ with $A_f=\langle r|f\rangle$. For all $g$ of finite $H$,
   $$
            \int \sigma\,W(g,f)=S H(f)\ell_f(g),\qquad \sigma=\operatorname{sgn}W_f .
   $$
   Here $W(g,f)$ is polarized linearly in $g$. This is equality with the **actual** sign mask, not a bound on $\int|W(g,f)|$. Both absolute real and imaginary variations are tested. All quadratic Hessian inequalities further require the specified reciprocal-Husimi integrability; fractional-score versions cover singular Bargmann zeros. In particular $N(f)\ge S D(f)$ at a maximizing state. From now on suppose $S>1$ and choose one such $f$. The auxiliary maximum of $C=\sup N/D$ (which also admits a compactness theorem when $C>1$) is a *different* variational problem. Do not use the Euler equation of one at the other without a new argument.

## 2. What the remaining state must look like

**Finite rank excluded (A).** For a finite stellar-rank pure state remove displacement/rotation and use its squeezed polynomial core. Nontrivially squeezed cores cannot be ambient maxima (honest exponential tilt in the unsqueezed chart gives incompatible Euler rates). The unsqueezed nonmonomial polynomial case uses the independent top-pole obstruction: the signed Euler Cauchy germ has an odd integer plus a finite algebraic-exponential top residue; its nonvanishing follows from Lindemann–Weierstrass, while the Husimi phase germ has lower pole order. The residual number-state case has $N<D$ for all nonvacuum number states (explicit Laguerre estimate and outward-rational low-$n$ checks), contradicting $N\ge SD$. Vacuum is subcritical if $S>1$. Therefore every actual supercritical maximum has infinitely many Bargmann zeros. The stronger *pointwise* claim on all finite-rank states is NOT established by this exclusion, since a nonstationary trial could still exceed 1. See [INDEPENDENT_AUDIT_ALL_FINITE_STELLAR_EXCLUSION.md](INDEPENDENT_AUDIT_ALL_FINITE_STELLAR_EXCLUSION.md), [SQUEEZED_FINITE_STELLAR_NONSTATIONARITY.md](SQUEEZED_FINITE_STELLAR_NONSTATIONARITY.md), [NUMBER_STATE_NODAL_FISHER.md](NUMBER_STATE_NODAL_FISHER.md).

**Sign and nodal regularity (A).** With the actual exponential localization, bounded Wigner negative set forces finite stellar rank, by positivity of the Husimi convolution outside a sufficiently large disk; the converse follows from the polynomial-Gaussian sign symbol. Thus negativity is unbounded. Every sign-changing zero is regular; other zeros of an actual maximum are isolated definite contacts. The fractional coherent-score bound and polarized Bopp identity rule out even high-order singular crossings: complex-divisor vanishing plus another higher derivative test contradicts its exact multiplicity. In particular
$$
                       N=\tfrac12\int_\Gamma |\nabla W_f|\,ds
$$
on the regular crossing set $\Gamma$, with no contribution from definite contacts. Regularity does not mean uniform size, bounded curvature, or a quantitative density of crossings. [BOUNDED_NEGATIVITY_FINITE_STELLAR_AND_COMPLEX_NODAL_CARRIERS.md](BOUNDED_NEGATIVITY_FINITE_STELLAR_AND_COMPLEX_NODAL_CARRIERS.md), [FRACTIONAL_SCORE_ELIMINATES_ALL_SINGULAR_SIGN_CHANGING_NODES.md](FRACTIONAL_SCORE_ELIMINATES_ALL_SINGULAR_SIGN_CHANGING_NODES.md).

**Exact tail alternative (A).** In the remainder of this subsection use the *physical* Bargmann chart $F_{\rm phys}(q+ip)=F((q+ip)/\sqrt2)$ up to reflection, $|A_f|=e^{-|r|^2/4}|F_{\rm phys}|$. Normalize $M=1$; let $L_e(h)=\log\langle e^{h e\cdot(Q,P)}\rangle$ for a unit vector $e$ and $h\ge0$. The all-tilt lower bound is $L_e(h)\ge h^2/4-C_f(1+h)$ uniformly in direction. Each ray has a finite limiting slope $a_e=\lim_{h\to\infty}(L_e(h)-h^2/4)/h$ or this limit is $+\infty$. In a finite-slope ray, the sharp comparison is
$$
 \frac2\pi\int_{2r\cdot e>v+a_e}|W(f,g)(r)|\,dr
 \ \le\ S H(f)\int_{x\cdot e>v}|A_g(x)|\,dx/(4\pi)
$$
for every fixed finite-$H$ test $g$ and every real $v$. Four conjugate finite-slope rays suffice for finite exponential type (other sufficiently dense arrangements also suffice by sector Phragmén–Lindelöf). If not finite type, some open arc has super-vacuum slope. See [ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md](ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md), [EXACT_INDICATOR_SUPPORT_AND_CRITICAL_TRANSFER_AUDIT.md](EXACT_INDICATOR_SUPPORT_AND_CRITICAL_TRANSFER_AUDIT.md).

The two branches now admit the sharp count distinction (**A**):
$$
 \begin{array}{ll}
 \textbf{L:}& F_{\rm phys}\text{ of finite exponential type}
                    \ \Longleftrightarrow\ n_f(R)=O(1+R),\\
 \textbf{H:}& \text{otherwise }\limsup_{R\to\infty}n_f(R)/R=\infty .
 \end{array}
$$
The reverse implication in L is optimizer-specific: a genus-one product with linear count can have a quadratic prefactor or uncontrolled truncated first reciprocal-root sum. The pointwise exponential amplitude and uniform lower tilt exclude all nonzero quadratic prefactors. The symmetrized product $P(z)P(-z)$ handles the critical flat quadratic; in the remaining genus-one case a direction opposite to the truncated reciprocal sum bounds that sum uniformly. This matters: count alone would not exclude squeezed vacuum. [LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md](LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md).

*Specific barrier in H (A).* If $n(R)=O(R^{3/2})$ and the canonical zero-free quadratic is critical, rotate to $F_{\rm phys}=e^{z^2/4}P$ with genus-one remainder and $|P(x)|\le C e^{-c|x|}$. Then, writing $d_*=\limsup n(R)/R^{3/2}$, both transverse indicators satisfy $\limsup_{y\to\infty}\log|P(\pm i y)|/y^{3/2}\ge\sqrt{2c}/3$, giving $d_*\ge\sqrt{2c}/18$. This rules out that critical prefactor if $n=o(R^{3/2})$, but not superlinear genus-one growth or higher counts. [CRITICAL_SQUEEZE_THREE_HALVES_INDEPENDENT_AUDIT.md](CRITICAL_SQUEEZE_THREE_HALVES_INDEPENDENT_AUDIT.md).

**H countermodels (not maximizers; not F19 violations).**
- $e^{-(d+1/2)p^2}\cos(k p^3)$ in a Fourier integral produces a genuine critical-quadratic remainder of order $3/2$ in the Bargmann chart; the underlying normalized momentum wavefunction is proportional to $e^{-d p^2}\cos(kp^3)$ for $0<d<1/2$. It has exponential coherent localization and uniform super-vacuum tilt. The critical threshold is sharp in order for those weaker hypotheses.
- Dense polynomial-plus-tail families of order exactly one and arbitrarily slowly infinite type satisfy all oscillator analytic-vector times and uniform super-vacuum excess, yet $n(R)/R$ is unbounded above; other explicit radial-shell products have $\liminf n(R)/R=0$ with $\limsup=\infty$ while maintaining the same uniform excess. Thus neither Schwartz/analytic vectors, arbitrarily strong finite moment tests, nor open-arc or all-angle super-vacuum growth implies L or positive lower linear density. [DENSE_ALL_ANGLE_SUPER_VACUUM_WITH_ARBITRARILY_SLOW_INFINITE_TYPE.md](DENSE_ALL_ANGLE_SUPER_VACUUM_WITH_ARBITRARILY_SLOW_INFINITE_TYPE.md), [OSCILLATING_STELLAR_DENSITY_ALL_DIRECTION_SUPER_VACUUM.md](OSCILLATING_STELLAR_DENSITY_ALL_DIRECTION_SUPER_VACUUM.md).
- Real self-dual $\operatorname{sech}$ wavefunctions have regular hyperbolic Wigner sign curves, finite global weighted curvature and genuine all-direction super-vacuum growth. Broad regularity and even boundary-tangent constraints are not enough to derive a contradiction by themselves. [SUPER_VACUUM_ALL_ANGLES_AND_FINITE_GLOBAL_CURVATURE.md](SUPER_VACUUM_ALL_ANGLES_AND_FINITE_GLOBAL_CURVATURE.md).

## 3. The much sharper restrictions in branch L

The indicator of an actual finite-type optimizer is $h_K$, the support function of a compact convex body $K$ (possibly a segment). In physical chart $a_e=2h_K(e)$ and $|F_{\rm phys}(z)|\le C e^{h_K(z)}$ with no positive type slack. A point $K$ gives a coherent field by Liouville, impossible at $S>1$. Complete regular growth means $R^{-1}\log|F_{\rm phys}(R\cdot)|\to h_K$ in $L^1_{\rm loc}$; therefore
$$
 R^{-1}\sum_\zeta\delta_{\zeta/R}\ \rightharpoonup\ (2\pi)^{-1}\Delta h_K,\qquad n(R)/R\to\mathrm{Per}(K)/(2\pi).
$$
Here perimeter of a segment is twice its length. The limiting root measure has no point atoms, though it may live on rays. The **independently audited** negative-area theorem gives $|\Omega\cap D_R|=O_F(R)$ and domination of all macroscopic weak limits of the negative-area measure by the corresponding root measure. It has no lower bound on individual island area, depth, or interference. [CRITICAL_INDICATOR_ZERO_DENSITY_AND_WIGNER_LENS_EXTERIOR.md](CRITICAL_INDICATOR_ZERO_DENSITY_AND_WIGNER_LENS_EXTERIOR.md), [INDEPENDENT_LINEAR_AREA_AUDIT_AND_LIMIT_MEASURE_DOMINATION.md](INDEPENDENT_LINEAR_AREA_AUDIT_AND_LIMIT_MEASURE_DOMINATION.md), [MANUSCRIPT_STELLAR_RANK_WIGNER_NEGATIVE_AREA_EN.pdf](MANUSCRIPT_STELLAR_RANK_WIGNER_NEGATIVE_AREA_EN.pdf), **A**.

**Signed annular gate (A).** In standard coherent coordinates $\alpha$, let $U_f(\alpha)=\int_{\{W_f<0\}}W(|\alpha\rangle,f)(r)\,dr$ (conjugate if using the opposite complex variation), $A_R=\{R<|\alpha|<2R\}$. The Euler identity equates this to half the difference of the coherent overlap and $S H$ times the oscillatory unit-phase probe. The former is Gaussian-small in L. The latter is $L(\alpha)=\int e^{-|z-\alpha|^2/2}e^{i\operatorname{Im}(\bar\alpha z)}(\bar F/|F|)(z)d^2z/(2\pi)$ up to global phase. High finite differences show $\int_{A_R}|L|=O(1)$ generally in finite type, **$o(1)$** with the nonatomic scaled root measures above. The same $o(1)$ necessarily holds for $\int_{A_R}|U_f|$ at a genuine maximum. Additional microscopic bounded-unit-disk multiplicity yields the finer budget $\int_{A_R}|U_f|\lesssim n(A_R^{+C\sqrt{\log R}})/R^2+O(R^{-m})$ for arbitrary fixed $m$; absent such uniformity the corresponding square-cell bound is $R^{-2}\sum_i m_i^2+O(R^{-m})$ with local root counts on mesoscopic cells (this refinement **W**; see recorded proof for scale constants). [EXP_TYPE_COHERENT_PHASE_ANNULAR_EULER_GATE.md](EXP_TYPE_COHERENT_PHASE_ANNULAR_EULER_GATE.md), [LOCAL_STELLAR_COLLISION_BUDGET_AND_SPARSE_MASK_OBSTRUCTION.md](LOCAL_STELLAR_COLLISION_BUDGET_AND_SPARSE_MASK_OBSTRUCTION.md).

This gate is **unnormalized** and includes signed interference cross-cancellation. Distinct two-coherent peaks, appropriate Gaussian pairs and particular exposed spectral edges have been excluded by comparing fold contributions of order $R^{-3/2}$ with Husimi vortices of order $R^{-2}$, including some continuous finite-order edges and finite polynomial-exponential spectra. These are explicit-family results, not an exhaustive representation theorem for all $K$. Macroscopic CRG, all-ray critical transfers and linear area all coexist in physical noncoherent examples with polygon or disk indicators. Smooth widely sparse negative islands can have $\int_{A_R}|U_f|=o(1)$, even $O(R^{-1})$, and still violate the finer local one-star budget. Neither the old raw lower nor the new star-referenced lower is established for arbitrary actual L maxima. [DISK_INDICATOR_DENSE_COHERENT_COMPARISON_COUNTERMODEL.md](DISK_INDICATOR_DENSE_COHERENT_COMPARISON_COUNTERMODEL.md), [CONTINUOUS_MOVING_SPECTRAL_EDGES_AND_POLYGON_AREA.md](CONTINUOUS_MOVING_SPECTRAL_EDGES_AND_POLYGON_AREA.md).

## 4. Geometry and OU identities common to L and H

### 4.1 Exact OU bootstrap (A)

For the standard chart $F$, $g_{a,s}(z)=F(a+\sqrt{s}z)$ with $a\sim{\cal CN}(0,1-s)$, $0<s<1$, set $E(g)=S T(g)-J(g)$ and $X(g)=N(g)-S D(g)$. For polynomial $F$ the identities
$$
 T-M=\tfrac12\int_0^1\mathbb E_a D(g_{a,s})\,ds/s,\qquad
 J-M=\tfrac12\int_0^1\mathbb E_a N(g_{a,s})\,ds/s
$$
show that even $N\le S D$ on all polynomials would suffice: $J\le ST-(S-1)M$, extend by $H$-density, apply to the genuine optimizer, obtain $S=1$. Replacing the exact unknown $S$ with 1 is *stronger than needed*. The statement $N\le D$ only on a special family does not close it.

For the actual all-space optimizer, the same averaged identity at $s<1$ uses the exact pure-loss representation $\mathbb E J(g_{a,s})=\|e^{\tau_s\Delta}W_f\|_1$, $\tau_s=(1-s)/(4(1+s))$. Define $B(s)=\mathbb E E(g_{a,s})$. Then $B'(s)=-\mathbb E X(g_{a,s})/(2s)$, $B(1)=0$, and $B(s)>0$ for $s<1$ if $S>1$ (otherwise a flat Bargmann-translation orbit, which via holomorphic square-root/characteristic-function rigidity forces a Gaussian). At a genuine maximum $X(f)\ge0$. For $X(f)=0$, frozen-sign Taylor expansion and the exact pair-amplitude expression give $B(1-t)=O_f(t^2)$, allowing the whole-space terminal bound
$$
    \limsup_{s\uparrow1}\operatorname{esssup}_a
       \frac{(1-s)\,X(g_{a,s})}{2s\,E(g_{a,s})}\ \ge2 .
$$
The ratio is taken on positive-gap descendants; a positive numerator at zero gap has the usual infinite interpretation (equivalently use the inequality form below). When $X(f)>0$, the central descendant and continuity give an infinite limsup rather than the quadratic argument. **Do not replace the essential supremum by its mean in this positive-flux branch:** its mean normalized ratio may only approach 1. [OU_SHARP_CONSTANT_BOOTSTRAP.md](OU_SHARP_CONSTANT_BOOTSTRAP.md), [OU_DESCENDANT_LOSS_CHANNEL_AND_FULLSPACE_TERMINAL.md](OU_DESCENDANT_LOSS_CHANNEL_AND_FULLSPACE_TERMINAL.md), [FLAT_BARGMANN_TRANSLATIONS_FORCE_GAUSSIAN.md](FLAT_BARGMANN_TRANSLATIONS_FORCE_GAUSSIAN.md), [FROZEN_SIGN_UNCONDITIONAL_OU_TERMINAL_EXPONENT_TWO.md](FROZEN_SIGN_UNCONDITIONAL_OU_TERMINAL_EXPONENT_TWO.md).

The moving-crossing correction $L_{\rm node}=\int_\Gamma(\Delta W)^2/|\nabla W|\,ds$ is finite and bounded by the actual number-operator Hessian budget, and by the frozen-sign fourth-order slack in the $X=0$ branch. The strict positive spin-two defect and exact weighted curvature budget are known. The same signed fourth-separation observable still contains a cosine/magnetic relative phase under the *absolute Husimi amplitude* pair law. It is not an ordinary oscillator fourth moment. [REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md](REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md), [GLOBAL_NODAL_SPIN_TWO_CURVATURE_BUDGET.md](GLOBAL_NODAL_SPIN_TWO_CURVATURE_BUDGET.md), [PAIR_SCORE_DIRICHLET_BUDGET.md](PAIR_SCORE_DIRICHLET_BUDGET.md).

### 4.2 Pure rank-one CCR rigidity (A)

Return to unit $M=1$ and write $w=\pi W$. If $V$ is the symmetrized quadrature covariance, $K_1=\operatorname{span}\{f,Qf,Pf\}$, at each regular zero let
$$
 \mathfrak s(r)=\|\operatorname{Proj}_{K_1}R_r f\|_2^2
       = \frac{(\nabla w)^T V\nabla w}{4\det V-1}\ \le1 .
$$
Here $R_r$ is physical displaced parity and the denominator is strictly positive for a non-Gaussian. Gram positivity of both $I+R_r$ and $I-R_r$ gives the signed Hessian determinant inequality; twice-reflection and the rank-three CCR trace yield a positive quartic exterior-jet angular average. In the actual supercritical optimizing class, $\sup_{\{w=0\}}\mathfrak s<1$: a unit leverage point forces an exact constant-coefficient quadratic annihilator equation, hence a Gaussian image of a coherent pair or repeated-root degree-one state. Linear stellar count plus the finite-type criterion removes the squeeze; then explicit ambient two-coherent or rank-one exclusion applies. Schwartz decay and closedness of the zero set make the supremum attained. The same argument with errors gives a near-saturation distance to this simple class, but **does not show that maximizing requires near saturation**. [INDEPENDENT_PURE_PARITY_CCR_AUDIT_AND_NEAR_SATURATION_RIGIDITY.md](INDEPENDENT_PURE_PARITY_CCR_AUDIT_AND_NEAR_SATURATION_RIGIDITY.md).

### 4.3 Finite-amplitude projective test (W, exact positive-integral formula)

If $h$ is coherent, $H(f)=1$, $X,Y$ independent unit circular Gaussians, then the true pencil mean $G(t)=\mathbb E E(X f+\sqrt t\,Yh)$ obeys
$$
 \frac{G(t)}{t^2}=\frac2\pi\int_{\mathbb C}\frac{E(f+uh)}{(t+|u|^2)^3}\,d^2u,\qquad
 G(t)\ge (S-1)t^2\frac{\Lambda^2+t/2}{(\Lambda^2+t)^2},\quad
 \Lambda=4(S+1)/(S-1)
$$
for $S>1$. Positivity, not nodal differentiability, proves this. Thus an actual maximum must pay a positive nonlocal gap on every coherent contamination pencil. If stationarity forced $G(t)=o(t^2)$ this would be a contradiction; no such upper estimate is proved. The OU $O(t^2)$ law refers to a *different ensemble* and cannot be substituted for an upper on this pencil. [GAUSSIAN_PROJECTIVE_CONTACT_NONLOCAL_LOSS.md](GAUSSIAN_PROJECTIVE_CONTACT_NONLOCAL_LOSS.md).


**Latest bridge obstructions (W; the exact formulas and constructions have their own notes).** In the projective pencil the squared coefficient ratio has density $2t^2/(t+x)^3$, unlike the ordinary Gaussian perturbation's exponential density $e^{-x/t}/t$. For a radial averaged gap $c(x)=e_0+e_1x+e_2x^2+O(x^{2+\delta})$, the former has term $2e_2t^2\log(1/t)$, the latter $2e_2t^2$. Even $e_2=0$ does not erase the nonlocal projective integral $2\int c(x)x^{-3}dx$. Consequently do not equate these losses through quartic order.

For the pure Gaussian randomization of the exact quantum-limited amplifier, its correlated-Rayleigh factor has expansion $g(1-x)=1-x/4+(x^2/32)\log(1/x)+O(x^2)$. The amplifier pure ensemble therefore incurs a genuine same-pair separation cost $T\mathbb E|U-V|^4\,t^2\log(1/t)/32$ in standard coherent coordinates. Mean-Wigner convexity gives only $N\ge SD/2$ at the true contact; keeping the local Gaussian nodal rectification restores $N\ge SD$, not its reverse. The sign of the corresponding logarithmic Wigner correction is unresolved. See [PROJECTIVE_GAUSSIAN_VERSUS_OU_QUARTIC_LOG_OBSTRUCTION.md](PROJECTIVE_GAUSSIAN_VERSUS_OU_QUARTIC_LOG_OBSTRUCTION.md), [GAUSSIAN_AMPLIFIER_PAIR_SEPARATION_AND_CONTACT_BARRIER.md](GAUSSIAN_AMPLIFIER_PAIR_SEPARATION_AND_CONTACT_BARRIER.md).

A further obstruction specifically between A and C uses arbitrarily weak remote coherent satellites. Even on a physical subcritical family satisfying the exact scalar zero-excess condition $N-(J/T)D=0$, optical moments through order six and actual unweighted slope deficit remain bounded while the signed fourth-order OU coefficient diverges. Under uniform exponential localization a smaller satellite no longer causes divergence, but the coefficient is still not Lipschitz (nor Hölder with exponent $>1/2$) in any fixed finite collection of polynomial Weyl *expectations*. The missing spatially weighted nodal flux can detect the satellite. These do not test the **full** signed Euler equation and do not defeat the actual-max-only lemmas. [ZERO_X_WEAK_COHERENT_SATELLITE_SIGNED_QUARTIC_OBSTRUCTION.md](ZERO_X_WEAK_COHERENT_SATELLITE_SIGNED_QUARTIC_OBSTRUCTION.md), [EXPONENTIALLY_LOCALIZED_QUARTIC_FINITE_MOMENT_INSTABILITY.md](EXPONENTIALLY_LOCALIZED_QUARTIC_FINITE_MOMENT_INSTABILITY.md).

## 5. Three sufficient missing lemmas — proof obligations, not asserted facts

| Route | Precise remaining sufficient statement (OPEN) | Why it finishes; test required |
|---|---|---|
| **A. Terminal conditional estimate (highest priority)** | Assume $S>1$ and let $f$ be an actual maximizer as above. Prove that for some $\lambda<2$ and $s_0<1$, for $s_0<s<1$ and a.e. $a\sim{\cal CN}(0,1-s)$, $(1-s) X(g_{a,s})\le 2s\lambda E(g_{a,s})$. A finite proportional loss $X\le C E$ (on the entire terminal family, or the separately justified stopped near-max path) is stronger than needed. | Contradicts the audited terminal essential-supremum theorem directly, in both $X>0$ and $X=0$ branches. Equivalent sharp proof via global $N\le S D$ on polynomial descendants needs no terminal asymptotic. Work on the **full** phase-sensitive pair/nodal budget, not scalar Hilbert moments. |
| **B. Tail classification, two necessary sub-obligations** | B-H: at every actual maximum, prove $n(R)=O(R)$, or directly contradict maximality in H. B-L: assuming actual L maximum with nonpoint $K$, show $\limsup_R \int_{A_R}|U_f|>0$, *or* violate the sharper valid local root-collision budget on some growing annuli. | B-H transfers to L; B-L contradicts exact signed Euler. Then only point $K$ remains, which is coherent. Since H contains slow and oscillatory densities, a uniform lower growth exponent or macroscopic sign-area argument is not enough. In L the new targets must retain the microlocal signed amplitudes of the **actual** negative mask and count clusters, not assume one star produces exactly one fixed island. |
| **C. Rank-one paired-cost bridge** | For every actual $S>1$ maximum prove $\sup_{\{w=0\}}\mathfrak s=1$. One stronger sufficient formulation is $\int_\Gamma|\nabla w|(1-\mathfrak s)\,ds=0$; another route is to force arbitrarily close unit leverage via the full stationarity comparison and the positive quartic CCR exterior cost. | This contradicts the already strict global $\sup\mathfrak s<1$. The exact invariant, finite-jet kernel, and spectral stability are available. Missing is the estimate from optimizer-specific **signed** Husimi/Wigner costs to parity leverage, not an additional projection inequality which is valid on every pure state. |

The positive-projective-gap route above is a useful alternative to A: proving $G(t)=o(t^2)$ for any coherent test at a supercritical maximizing $f$ would suffice, but substantial new control is needed. No current derivation provides that upper estimate.

## 6. Guardrails for the next cycle: already disproved shortcuts

- **Geometry alone.** Near-odd cats have regular infinitely many crossing ovals and nonzero flux while their heat-motion and spin-two excess can become arbitrarily small. Actual two-coherent superpositions can attain $\mathfrak s=1$ at a regular node. Both are physical, but not supercritical maxima. Geometry alone cannot supply the pair-phase estimate from A or force C.
- **Positive/delta transfers.** Fixed finite-jet or single centered wedge transfers for $N/D$ fail on separated highly squeezed packets, and even fixed heterodyne conditional descent fails for appropriate close-axis squeezed pairs. The derivative budget must retain genuine cross-packet phase overlap; good one-mode ratios of the selected descendants are not enough. [WEDGE_CONDITIONAL_SCORE_BUDGET_AND_GAUSSIAN_STEERING.md](WEDGE_CONDITIONAL_SCORE_BUDGET_AND_GAUSSIAN_STEERING.md), [NODAL_TRANSFER_FIXED_JET_FACTOR_TWO_OBSTRUCTION.md](NODAL_TRANSFER_FIXED_JET_FACTOR_TWO_OBSTRUCTION.md), [SQUEEZED_PAIR_SCORE_TRANSFER_OBSTRUCTION.md](SQUEEZED_PAIR_SCORE_TRANSFER_OBSTRUCTION.md).
- **Midpoint pointwise closure fails on an honest finite plate.** For $u(x)=e^{it\sin(8x)}$, $t=e^{-16}$, multiplying vacuum, write $h(q)=\|\widehat{e^{-y^2}u(q+y)}\|_1$, $j(q)=\|\widehat{e^{-y^2}u(q+y)\bar u(q-y)}\|_1$ with Fourier normalization $1/(2\pi)$. Then $H=\mathbb E h$, $J=\mathbb E j$, but $j(0)>h(0)^2$. Global averaging compensates in the corresponding overlapping-sideband asymptotic. This invalidates an appealing positive midpoint comparison, not F19. [FINITE_GRATING_POINTWISE_MIDPOINT_COUNTEREXAMPLE.md](FINITE_GRATING_POINTWISE_MIDPOINT_COUNTEREXAMPLE.md), **W, local working proof with the explicit error bounds**.
- **Finite gates and finite cutoffs.** Eight fixed sine/cosine generators in $Q,\sqrt2Q,P,\sqrt2P$ with rational pulse times have a vacuum orbit dense in the full finite-$H$ unit sphere. Every strict F19 violation has a finite word witness (**A**). This provides a concrete search space, not finite-depth certification. Nontrivial fixed phase gratings at large carrier frequency contract $J/T$, and uniform integration of their quadratic coherent cost diverges even at vacuum. A one-quadrature Hessian test misses an explicit raw ascent at the one-photon stationary state that two mixed-quadrature plates detect. [EIGHT_FIXED_QUADRATURE_PLATES_COMPLETE_F19_WITNESS.md](EIGHT_FIXED_QUADRATURE_PLATES_COMPLETE_F19_WITNESS.md), [ONE_PHOTON_ADAPTIVE_TWO_PLATES_AND_MASK_GRAM.md](ONE_PHOTON_ADAPTIVE_TWO_PLATES_AND_MASK_GRAM.md).
- **Do not mistake effective occupancy for asymptotic rate.** Uniform compact optimization gives finite (in principle computable) radii containing arbitrarily many stars and nonzero exterior W-negative mass above any stipulated supercritical gap. It gives no density or lower mass rate beating the exponential upper tail. No finite-rank exclusion, no bounded-radius search, and no dense class of nonstationary spectra alone discharges B-H or B-L.

**Decision for the next mathematical round:** invest in A or C, which cover both branches simultaneously, and use B only when a genuinely new signed localization or indicator theorem applies to all actual maxima of the relevant branch. Before recording any new “proof”, identify the exact established implication from a hypothetical $S>1$ to one of the three missing statements. Otherwise record the theorem at its correct strength. All work remains private/local; there is no priority or publication claim.
