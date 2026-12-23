# A finite two-sided confidence interval for the offset and target, without pole fitting

**Wenrui Ma — AI-assisted working note, December 23, 2026; not peer reviewed.** This is a deterministic consequence of the restricted two-moving-mode moment model; sampling coverage is explicit. It does not test the order, solve unrestricted O9, improve the minimax order, or prove literary priority. This construction is an alternative to the ridge optimization, not the assertion that the ridge point itself is a centered or unbiased estimate. The ridge upper certificate can be intersected with the new upper bound when their hypotheses and simultaneous event agree.

## 1. Setup

Use the setup, visibility normalization and closed node compactification of the public notes RADAU_RIDGE_ESTIMATOR.md (file blob 48e488d8b9c27383b0526314be89f7cdeb71b319) and TWO_MODE_SHORT_MINIMAX.md (dbca27037d679fd62c5736dc35af54cfb37e014d) at https://github.com/ohohohohohohohohoh/research-notes/tree/main/drafts/optics/o9_dephasing_identifiability . In particular, independent resets, physical matched fixed axes, positive mobile masses on at most two nodes, known visibility η, known A=1−b lower bound α>0, known rate floor h>0 and H≥1. For the prior-rate comparison take its full parameter regime, U=min(H,1/h), τ=U/4, r=exp(−hτ)<1, q=1−r, U≥1. Measure the four positive grid times jτ and the target time 1 (reuse any duplicate). Let m_j=F(jτ) and m_0=1 exactly. For moments j≥1 use simultaneous bands |m_j−hat m_j|≤e_j and |F(1)−hat F_1|≤e_*. These can use fixed-sample two-sided Hoeffding ±1 as in the two public notes, with n_j≥ceil[2 log(2J/δ)/(η² e_j²)] independent shots, J≤5 distinct positive settings. Assignment of e at a duplicate must honor the simultaneous guarantee or use the same band. The interval is frequentist, not a Bayesian credible interval. No independence between interval endpoints or data-dependent constructions below is required.

Let y=1−F(1). On the simultaneous event set

    D=max{0, α(1−exp(−h)), 1−hat F_1−e_*},    Y=min{1,1−hat F_1+e_*},
    f=min{r, 1/(1+τD)}.

Then D≤y≤Y. Indeed, y=A Σ w_i(1−exp(−λ_i)) ≥ α(1−exp(−h)), and y≤λ_fast using 1−exp(−λ)≤λ and A≤1. Hence the smaller node x_fast=exp(−τ λ_fast) obeys x_fast≤exp(−τD)≤1/(1+τD), and both nodes obey x≤r. For one mode both roots may be the same actual node. If there is no reliable target band one can use f=r and keep the endpoint certificate without this sharpening. If a band or final interval is inconsistent (possible off the event), return full physical ranges [0,1−α] and [0,1], flagged as inconsistent; never silently invert endpoints. In a certified floating implementation round rate-node bounds upwards, D downwards, upper band endpoints upwards, etc.; exact statements below are real arithmetic.

## 2. Three vertices suffice

Let L_z(x)=(x−z)/(1−z), P_ab=L_a L_b. Consider the compact triangle of polynomials

    K=conv{P_00, P_0r, P_fr}.

Order the two true mobile nodes as a≤b' (a=faster; b' is a node, not the offset). Thus a∈[0,f], b'∈[0,r]. For 0≤z≤s<1, L_z is a convex mixture of L_0 and L_s: in the parameter t_z=z/(1−z), L_z=x+t_z(x−1) is affine and t_z∈[0,t_s]. Consequently P_ab' belongs to the hull of P_00, P_0r, P_f0 and P_fr by multiplying the two mixtures. P_f0 lies between P_00 and P_0r since f≤r. Thus P_ab'∈K, with no division by |a−b'|; degeneracy and one mode are allowed.

Every p∈K obeys p(1)=1, with monomial coefficients (c0,c1,c2) of signs (+,−,+), allowing zeros. Its square has coefficients d_j of signs (+,−,+,−,+), again non-strict. Let J_m(p)=Σ_{j=0}^4 d_j m_j, the true integral of p². Every p normalized this way has J_m≥b; P_ab' annihilates all mobile atoms, so

    b = min_{p∈K} J_m(p).

The equality uses the finite-mode assumption. Under an arbitrary mobile distribution the upper inequality b≤min J_m is still true; the lower equality cannot be presumed. K depends on the observed D but contains the needed polynomial pathwise on the simultaneous event.

## 3. The interval and its computation

Take e_0=0. Define corner moment sequences m_j^±=hat m_j ± (−1)^j e_j. Compute

    l_raw=min_K J_{m^-},      u_raw=min_K J_{m^+}.
    b_lo=max(0,l_raw),        b_hi=min(1−α,u_raw).

Since the coefficients of p² alternate, J_{m^-}(p)≤J_m(p)≤J_{m^+}(p) simultaneously for **every** p in K. Minimization preserves these inequalities. Therefore b_lo≤b≤b_hi. There is no need to reconstruct nonnegative atom weights, to assume the lower corner is a physical Hankel matrix, or to invert it. We are NOT claiming a sharp confidence set over feasible distributions. On the good event, further intersect with the prior ridge upper if computed from the same band.

After physical clipping, report

    T_lo=max(0, 1−Y/(1−b_hi)),
    T_hi=min(1, 1−D/(1−b_lo)).

This follows from T(1)=1−y/(1−b), decreasing in y and b. The joint box can overcover, especially when F(1) is also a grid moment or at low shot budgets. Reuse does not invalidate monotone endpoint propagation.

For either sign, J is a quadratic on a triangle: for coefficient vectors a,b use ⟨a,b⟩_m=Σ a_i b_j m_{i+j}. Evaluate each vertex, each interior stationary point of the three edge-restricted univariate quadratics and, when nonsingular and feasible, the stationary point of the full two-dimensional quadratic. There are at most seven candidates. An affine or constant edge takes its minimum at an endpoint. If the tangent Hessian is singular, any stationary interior minimum has a null direction along which the quadratic is constant, so continuing along this line hits a boundary point with the same value. If the Hessian is indefinite there is no isolated interior minimum, but evaluating a feasible stationary saddle does no harm. This is finite exact enumeration, not an iterative global search and not dependent on positive definiteness. Both e_j and quadratic coefficients can be intervals or exact rationals; naïve tolerances are not a certified implementation near singular boundaries. Rational outer bounds on r/f and moment bands permit exact-arithmetic evaluation on the enlarged family. Degenerate parameter triangles can directly be handled as segments/points.

## 4. Honest observable width and the earlier rate

With common band radius e (or e=max e_j including target), since u_raw−l_raw≤max_K (J_+−J_−), and Σ|d_j|=||p||_1², the untruncated raw width is ≤2e max ||p||_1². Coefficient norm is convex; at a product vertex it is the product (1+z)/(1−z) for its two roots (no cancellation). Thus

    b_hi−b_lo ≤ min(1−α, 2e[(1+r)(1+f)/((1−r)(1−f))]^2)
               ≤ min(1, 32e/[q²(1−f)²]).
    T_hi−T_lo ≤ 2e/α + D(b_hi−b_lo)/α².

For the second estimate, expand Y/(1−b_hi)−D/(1−b_lo) using Y−D≤2e and the smaller numerator D in the denominator difference. In particular the new lower endpoint is NOT merely the ridge upper minus a fixed priori width: the two extrema are computed from data at different alternating corners. It is possible for the certified width or lower endpoint to be uninformative at practical budgets.

For rate comparison let R=max(h,ε), c=1/5. We have 1−f ≥ τD/(1+τD) = UD/(4+UD) ≥ c min(1,UD), as well as q. Choose e=k_α ε q² min(1,U²R), k_α=c² α⁴/512. The first target-width term is at most ε/4 in the stated parameter regime. If D≤α² ε/4, use the trivial b width ≤1 so the second term is ≤ε/4. Otherwise D≥α²ε/4 and D≥α(1−exp(−h))≥αh/2, so D≥α²R/4. For D≤1,

    D/min(1,UD)² ≤ (4/α²) max(1,(U²R)^−1).

The second term is thus ≤128 k_α ε/(c² α⁴)=ε/4. In particular the interval width is ≤ε in the same experimental resource order as the published H≥1 theorem. This does not change its lower bound and does not evade the hard two-mode pairs; it turns the guarantee into a computable two-sided output without pole separation. This calculation does not apply to H<1 or correlated readout.

## 5. Fresh exact arithmetic fixture and countercheck

Set H=4, h=log(10/9), τ=1, r=9/10, α=1/4. The physical measure has b=1/4 and mobile masses 1/4 at 1/5 and 1/2 at 1/2. Then m₀…m₄=(1,11/20,77/200,629/2000,5633/20000), T=2/5. Around these exact centers, a four-moment box with each halfwidth 1/10000 (target duplicates m₁) gives

* b in [792259087/3198130000, 1007689087/4001710000] = approximately [0.24772573, 0.25181462].
* T in [1192851242/2994020913, 967032226/2405870913] = approximately [0.39841113, 0.40194685].

At halfwidth 1/1000 the raw lower mass estimate goes negative and the honest interval clips to b∈[0,216413/833000], T∈[240904/616587,551/1000]. This is direct counterevidence against promising narrow intervals at modest data volume. Halfwidth is a normalized mean tolerance, not a sample size; for η=.5, J=4, δ=.05, ordinary two-sided Hoeffding needs approximately 4.06 billion shots per setting to guarantee 1e−4 uniformly. The narrow fixture tests exact algebraic feasibility, not practical shot efficiency. No sampler, physical device, local CPU experiment, fitted data, or performance claims.

Alongside the interior fixture, checked (i) single mobile at r=9/10 plus b=1/4, (ii) single mobile at 2/5 with no endpoint. Zero radius reproduced exact b and T for all three, and all 16 corner perturbations per fixture at e=1e−4 contained both correct parameters (48/48). These are new exact-rational BigInt self-tests in hosted JS only; they do not replace the proof or general order check. Companion exact-rational JavaScript: [`TRIANGLE_INTERVAL_CHECK.js`](TRIANGLE_INTERVAL_CHECK.js). Run `node TRIANGLE_INTERVAL_CHECK.js` (no dependencies).

## 6. Prior art and limits

The underlying endpoint variational principle and extremal moment context are classical: Barry Simon, The Christoffel–Darboux Kernel, Theorem 9.2 (https://arxiv.org/abs/0806.1528); Bertsimas & Popescu (https://doi.org/10.1137/S1052623401399903) handle sharp extremal probabilities for prescribed moments via convex optimization. The previous public Radau note already gave a computable upper and absolute bound; the previous minimax note's feasible-fit proof already implies a nonconstructive/numerically searching interval and rate. What is new relative to those local notes is the root-rectangle-to-triangle reduction, sign-uniform moment-box corner objectives, target sharpening through observable D, and seven finite candidates per endpoint, not moment inequalities or variance optimization per se. This is not a systematic novelty search. Future work: compare real shot intervals to feasible moment-fit and sharpen without loss of coverage. No hardware validation, general novelty or solution to unrestricted O9 is claimed.