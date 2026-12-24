# A global spin-two curvature budget for the F19 variational problem

**Status.** Necessary condition at an attained global one-mode maximizer. It controls the *whole* regular nodal set, not just an infinitesimal patch. The geometric lower bound is strict at any hypothetical supercritical optimizer, but there is no proof that its variational upper budget is smaller than it. Neither the equality S=1 nor a counterexample follows.

## Set-up and upper budget

Use physical quadratures r=(q,p), vacuum W=e^{-|r|²}/π, [Q,P]=i, and F the Bargmann waveform with a†=multiplication by z. Write w=W_f, σ=sign w, J=∫|w|, H=∫|F|dΓ₂, T=H² and S=J/T at an actual ambient maximum. Existing localization ensures all polynomial moments of all needed Wigner derivatives; all sign-changing zeros are regular and all other zeros are isolated definite contacts. Let Γ denote just the regular crossing set, g=|∇w| on Γ, n=∇w/g, t the quarter-turn of n, κ from ∂ₛt=κ n, and b=∂ₛ log g. A normal sign convention inconsistent with ∂ₛt=κn would change the sign of κ in these formulas. Let c be any physical center, x=r-c, x_n=x·n, x_t=x·t.

Bopp gives for h=(a†−(c_q−ic_p)/√2)² f the exact identity on Γ:
  8 W(h,f)=∂₋²w−4x₋∂₋w,     ∂₋=∂q−i∂p .
Indeed W(a†f,f)=[r₋−∂₋/2]w/√2 and ∂₋ r₋=0. If the opposite Bargmann Fourier convention is used, conjugate the displayed complex spin; all real norms are unchanged. With n=(cosθ,sinθ), differentiating w along Γ gives w_tt=−κ g and w_nt=∂ₛg. Hence
  e^{2iθ}8W(h,f)=Δw+2g(κ−2x_n)−2ig(b−2x_t).

For a direction h with Bargmann symbol Q define ℓ_h=∫Q bar(F)/|F|dΓ₂ and the trace budget
  C_h = S [|ℓ_h|²+H∫ |Q|²/|F| dΓ₂]−2∫ σ W_h .
Taking the sum of the real and imaginary two-sided Hessian tests gives
  4∫Γ |W(h,f)|²/g ds ≤ C_h .
For h above Q is a polynomial times F, so the division causes no difficulty. For m=a†a f (symbol zF′), denote by B_m the real Hessian budget in REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md:
  B_m=S[(Re ℓ_m)²+H∫(Im(Q_m bar F/|F|))²/|F|dΓ₂]−∫σW_m .
This gives ∫Γ(Δw)²/g ds ≤16 B_m by the real number-operator Bopp identity; the local fractional-score theorem at order one makes the budget finite. The triangle inequality in the complex Hilbert space L²(Γ,ds/g) now yields
  E_c := ∫Γ g [(κ−2x_n)²+(b−2x_t)²] ds ≤ 4(√C_h+√B_m)² .
These budgets involve the signed quadratic output of actual directions, not absolute envelopes.

## Exact geometric decomposition and observable moment

We have ∂ₛx_t=1+κx_n, hence
  ∫Γ (g_s x_t+κg x_n)ds=−∫Γg ds.
There are no finite endpoints: isolated definite contacts have an open punctured neighborhood without Γ, and every compact regular portion is a submanifold. To justify the formula at infinity, use expanding radial cutoffs. Twice the flux measure g ds is distributionally Δ|w|−σΔw; the regular charts give this identity, and an isolated definite contact gives zero. Polynomially weighted derivatives of w give ∫Γ(1+|r|²)g ds<∞. The upper budget then makes ∫g(b²+κ²) finite, so Cauchy and the bounded derivative times |r| on the exterior cutoff annulus justify all limits.

The divergence identity yields the two exact expressions
  E_c = ∫Γ g[κ²+b²+4|x|²+4]ds
      = 8∫Γg ds + ∫Γg[(κ+2x_n)²+(b+2x_t)²]ds .
Writing N=∫Γg ds/2, in particular E_c≥16N. Set m₂=(∫Γ|x|²g ds)/(2N) when N>0. Cauchy applied to the divergence identity implies
  E_c/(2N) ≥ 4+4m₂+1/m₂ .
The second moment is an exact volume/readout, not a sign-insensitive substitute:
  2∫Γ |x|²g ds=4J−∫ σ |x|² Δw .
The signed pair law further gives
  m₂=[J+T E{(ℓ−2) C |√2 α−c|²}]/N ,
where z,y are independent draws from ν=|F|Γ₂/H, α=(z+y)/2, ℓ=|z−y|², C=σ(√2α)cosφ, with φ the magnetic phase in NODAL_FLUX_PAIR_SEPARATION_COVARIANCE.md. For any single compact regular component of length l, the lower bound ∫g(b²+κ²)≥(2π/l)²∫g is obtained by applying the antiperiodic Poincaré inequality to √g exp(iθ/2). On a simple closed plane curve its tangent and its normal have turning number ±1.

## Strict geometric deficit at supercritical contact

If E_c=16N, every regular component solves κ=−2x_n and b=−2x_t. Differentiation gives (κe^{-|x|²})_s=0. Either κ vanishes on the component and it is a full straight line through c, or |κ|=K e^{|x|²}≤2|x| so its image is bounded. A component is closed in the plane: it is closed relative to the zero set after deleting isolated definite contacts, and none of those can be a limit point of crossings. A bounded component is therefore a compact embedded circle topologically. Its nonvanishing signed curvature makes it strictly convex; the support relation κ=−2x_n forces c strictly inside. By total turning number and ∮ x·n ds=±2 area, its area equals π/2. Two disjoint such ovals cannot occur, since both surround c, hence are nested and cannot have the same area. A line and such an oval also cannot coexist. Two different lines through c would cross and violate regularity.

A hypothetical supercritical maximizer has exterior regular crossings outside every disk (see REMOTE_REGULAR_CROSSINGS_AND_LOG_HEAT_GAIN.md). Thus one compact oval is impossible, and a single straight line as the entire sign-changing set would make w<0 almost everywhere in one open half-plane. Rotation and the positive quadrature marginal of a state exclude this. Consequently a supercritical maximizer necessarily has E_c>16N for every c. With H=1 and centering fixed, the positive deficit is uniform over any nonempty compact class of supercritical maximizers, even if c may vary: the nonnegative defect is lower semicontinuous by C² convergence on regular patches. Along any sequence with bounded defect, the exact moment expression and one persistent compact regular patch force the centers c to stay bounded. This is a non-effective separation on an already hypothetical class; it is not a global gap or a contradiction.

## Sharp physical obstruction despite infinitely many regular exterior ovals

For a number state ΔW_n=4(|r|²−2n−1)W_n, so the entire heat-motion integral ∫Γ(ΔW_n)²/g vanishes despite n regular nodal circles and Wigner negativity. For |1〉 the single circle has radius 1/√2, constant g, and exactly E_0=16N. This is not a supercritical optimizer.

The nontrivial obstruction survives requiring *infinite stellar rank, unbounded sign changes and positive negativity*. Consider the normalized odd cat with Wigner function
  w_d= e^{-|r|²}[e^{-d²}cosh(2dq)−cos(2dp)]/[π(1−e^{-d²})],   d>0 .
Its states converge to |1〉 as d→0 (Bargmann F proportional to sinh(dz/√2)). Its level numerator has no critical crossing: simultaneous vanishing of its two derivatives requires q=0, 2dp integer multiples of π, at which the numerator is not zero. All its zero components are translates in p by kπ/d of the central regular oval. For small d this central oval is confined to a common compact set: |q|≤arcosh(e^{d²})/(2d) and central |p|≤arccos(e^{-d²})/(2d). The normalized numerator P_d/(1−e^{-d²}) tends in C^j on that set to 2(q²+p²)−1 with O_j(d²) error. The central curve, its geometry and its positive g thus converge smoothly at that rate. On it Δw_d=O(d²), κ+2r_n=O(d²), b+2r_t=O(d²). On the kth translated oval the derivatives of the normalized numerator are ordinary translates of uniformly bounded derivatives on the central oval, and its first derivative has a uniform positive lower bound there. The Gaussian factor gives a local weight at most C exp[−(|k|π/d−C)²], while all terms left after cancelling that weight in the two integrands grow at most polynomially in 1+|k|/d. Indeed Δw_d on Γ equals the Gaussian times (ΔP_norm−4r·∇P_norm), and ∂s log g differs from ∂s log|∇P_norm| by −2r_t. The central length is uniformly bounded. Summing all noncentral components gives O(e^{-c/d²}). Therefore
  ∫Γ (Δw_d)²/g ds = O(d⁴),
  E_0(w_d)−16N(w_d)=O(d⁴),
even though liminf N(w_d)>0 and there are infinitely many disjoint regular exterior negative ovals for *every* d. This is an obstruction to geometry-only strengthenings, not to the F19 inequality. These states do not generally satisfy the zero-trace stationarity constraint.

**Remaining gap.** A contradiction from the zero-trace branch requires an upper budget for this spin-two defect (or a lower heat-motion budget) that quantitatively beats the exact fourth separation/phase slack K₂ after imposing optimizer conditions. The strictly positive excess proved above does not supply that comparison; the positive instantaneous-flux branch also remains.

