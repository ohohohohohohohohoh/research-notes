# O9 working note: an exact two-delay projection and a finite-shot obstruction
Wenrui Ma — AI-assisted working note, restricted O9 model, 2026-12-23. Not peer reviewed. The numbers below are model algebra, not experimental observations. New relative to our earlier four-delay minimax/ridge/triangle analyses; no priority or general O9 claim.

## Acquisition model
Independent reset each shot, no drift, stationary matched axis b, transverse fraction A=1-b∈[α,1], 0<α≤1. Each moving mode has finite rate λ≥h>0, X=exp(-λ)∈(0,r] with r=exp(-h)<1. T(j)=E X^j, F(j)=b+A T(j), Y_j∈{-1,1}, E Y_j=η F(j) with known 0<η≤1. Target u=T(1), not F(1). The time unit is chosen so the two waits are 1 and 2. Results cover at most two mobile modes, and distinguish exactly two distinct positive-weight mobile modes when requested. No assumption that b is known. This does not establish what three/four or arbitrary waits can do.

## Formula
Set x=1−F(1), y=1−F(2). Suppose x∈[xL,xU], y∈[yL,yU]. First intersect these bands with [α(1−r),1], [α(1−r²),1], respectively. Empty intersections imply no model compatible with the rectangle. Also if yU<xL return empty. Now xL>0, yU−r xL>0. For the compact relaxation allowing X=0,
    
    L=max(0, 1−xU/α, (1−yU/α)/r, yL/xU−1)
    U=min(r, 1−xL, sqrt(1−yL), (yU−xL)/(yU−r xL)).
    
If L>U return empty. This closed interval is the exact projection of the given rectangle in the compact model, not the minimum-length frequentist confidence procedure. With actual finite rates use the following exact filter, **especially for singleton/tangent rectangles**: do not automatically call the compact projection the closure of the fixed-rectangle finite-rate projection.

For a candidate u∈(0,r), set l=max(xL,α(1−u)), k=min(xU,1−u), cL=(1−r u)/(1−u), cU=1+u. For at most two finite rates, keep iff l≤k, yU>l cL, yL≤k cU. For exactly two distinct positive-weight finite rates replace the last ≤ by < as well. Reject u=0 under finite rates. At u=r all moving mass must be exactly at r, so allow in the at-most-two case iff l≤k, yU≥l(1+r), yL≤k(1+r); reject in the strict two-mode case. Equivalently intersect with these inequalities directly; an empty set is an incompatibility flag for the model and simultaneous bands, not a zero-width confident estimate. This rule covers L=U and avoids hidden infinite-rate modes.

## Proof
Let v=E X². On [0,r], Jensen gives u²≤v, and X²≤r X gives v≤r u. These bounds are sufficient: at u∈(0,r), u²<v≤ru is achieved on {0,v/u} with P(X=v/u)=u²/v; v=u² by the single node u. For finite positive nodes, v=ru is impossible at 0<u<r since E[X(r−X)]=0 then forces X=r. If u²<v<ru, choose any 0<a<min(u,(ru−v)/(r−u)), set z=u+(v−u²)/(u−a), then u<z<r; weights (u−a)/(z−a) at z and the rest at a produce (u,v). v=u² requires one node, so cannot have two distinct positive-weight modes. Endpoints u=0,r follow by nonnegativity.

Eliminate A: x=A(1−u), y=x(1−v)/(1−u). Thus for each x∈[l,k], admissible y in compact case is [x cL,x cU]. The union is the full interval [l cL,k cU]: continuous image of a connected set, or observe these are affine in x and every intermediate point is reached along a segment of the feasible (x,y) wedge. At 0<u<r we have cU−cL=u(r−u)/(1−u)>0 and l>0; the same argument gives (l cL,k cU] with positive finite rates, or (l cL,k cU) with exactly two distinct modes. Intersect with the given y band. For compact relaxation expand l≤k, l cL≤yU, k cU≥yL. l≤k yields u≤1−xL and u≥1−xU/α. From l cL≤yU get α(1−r u)≤yU and xL(1−r u)≤yU(1−u); from k cU≥yL get 1−u²≥yL and xU(1+u)≥yL. These are exactly L,U above. No SDP, iterative fit or root finder.

## A physical, finite-rate test pair
r=9/10 (h=log(10/9)), α=1/2, η=1/2. Node table (small node a; larger z; w is mobile weight on z):
    
    model       b       a         z            w           u
    A           19/52   1/4       193/440      44/83       7/20
    B           0       1/8       1201/1480    1369/2032   47/80

Both are strictly two-mode with finite positive rates and high node <0.9. Direct rational substitution gives F_A(1)=F_B(1)=47/80, F_A(2)=F_B(2)=359/800. Difference in u is 19/80=.2375. Under adaptive choices only within {1,2}, every transcript law, including stopping choices, is identical: induction on history because two Bernoulli laws agree at either wait. Achieving |estimate−truth|≤.1 with probability >1/2 in both worlds would give two disjoint events each >1/2 under one distribution; impossible. This is not a lower bound for arbitrary waits.

For these exact moments x=33/80,y=441/800. Formula gives [37/110,47/80]. Lower endpoint is attained by one finite moving rate at X=37/110 and A=363/584; upper by model B. Exactly two distinct modes: (37/110,47/80]; all interior points are achievable. That interval describes all models, not merely the two displayed. By contrast, the older GAP_BOUNDARY_CERTIFICATE note produced an illustrative two-way gap of 3/140 in a class where a rate was pinned at the threshold and specifically studied a third measurement and a boundary determinant. Our construction allows both rates to vary strictly above the threshold, gives the full data-dependent identified set, includes noisy rectangles and finite-vs-infinite endpoint conditions, and quantifies one concrete schedule repair.

## Shot-level consequences (no collected data)
For fixed counts at each setting, either use two simultaneous exact binomial intervals (Clopper–Pearson at each level 1−δ/2, Bonferroni, reverse endpoints through x=1−(2p−1)/η) or Hoeffding. These bands guarantee at least the claimed joint coverage at a prespecified sample size with independent reset; no optional-stopping assertion. Empty result means incompatible data/model/bands, not a reason to silently replace with a point. Other simultaneous, valid joint rectangles also work; with a correlated nonrectangular likelihood region our closed formula need not be sharp for that smaller region.
    
Example invented sufficient statistics (not hardware): N1=N2=25,600, counts K1=16,560, K2=15,672. They equal the rational means of the pair. Using symmetric normalized error radius e=1/25 about each measured F (or deficit) gives simultaneous coverage ≥1−4 exp(−N η² e²/2)=1−4e^(−5.12)≈0.9761 by Hoeffding. Formula returns [47/362,251/400], lower endpoint excluded for exactly two modes. Even with 51,200 notional shots the issue is not solved by repeating the same waits.

If b is known, u=(F(1)−b)/(1−b), so N≥ceil(2 log(2/δ)/(η² A² ε²)) at time 1 suffices by Hoeffding; worst case α=η=.5, ε=.1, δ=.05 gives 11,805. This is sufficient, not a necessary bound or matched time budget.

For exactly the displayed pair, the difference F_A(16)−F_B(16)=.341563126750...>1/3, strict inequality verified using integers. A midpoint test with 863 independent resets at t=16 has per-hypothesis error at most exp(−863 (η/3)^2/8)<.05. This assumes both simple models known to the decision maker, a feasible t=16, stationary visibility and independent resets, and costs 863(d+16v) if each shot costs d+vt. It does not estimate an unknown mixture and does not prove t=16 or its sample count optimal.

## Sources and scope
Classical support/moment envelope is a direct endpoint-variance bound, not a new probability inequality: Bhatia & Davis, A Better Bound on the Variance (2000), https://doi.org/10.1080/00029890.2000.12005203 ; exact binomial limits, Clopper & Pearson (1934), https://doi.org/10.1093/biomet/26.4.404 . The new deliverable here is the elementary matched-axis nuisance elimination, exact handling of finite-mode endpoints, working box formula and actionable fixed-design certificate relative to prior O9 notes. The result does not model readout drift, uncertainty in h/η, control-axis flips, or variable shot correlations and is not an experimental validation or a general O9 solution.
