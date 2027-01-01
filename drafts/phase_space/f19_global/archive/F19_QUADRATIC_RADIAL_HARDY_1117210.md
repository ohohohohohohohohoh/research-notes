# Quadratic radial Hardy witness: F19 upper 1.117210

Private continuation, 2026-12-24. This new uniform bound improves 1.117420, not the conjectured endpoint 1. No physical counterexample is known.

## 1. New family and loss moments

Use the proven angular estimates, conventions, and physical integration of `THREE_HANKEL_EVEN_SLICE_GLOBAL_BOUND_1117981.md` and `ADAPTIVE_RADIAL_PHASE_SYMBOL_GLOBAL_BOUND_1117420.md`. For even F with Fock norm one, P(z,w)=F((z+w)/sqrt(2)) F((z-w)/sqrt(2)), X=|z|²/2, Y=|w|²/2, s=Y/X on Y≤X. H(F)²=2 integral_{Y≤X}|P|. The first angular dual is mean|P|≥(1−q²)|P₀|+q|w|²|P₂|; the second is mean|P₂|≥α|[z²]P₂||z|²+β|[z⁴]P₂||z|⁴, α=(1−β)sqrt(1+β), β∈[0,1]. Replace q=cs by q(s)=c s+d s², with c,d≥0 and c+d≤1.

For p=2,3,4 define l_(n,p)=2(n+1) integral_0^1 s^p/(1+s)^(n+2) ds =2(n+1) integral_0^(1/2) u^p(1−u)^(n−p) du. The q² loss is sum_n |c_n|² [c² l_(n,2)+2cd l_(n,3)+d² l_(n,4)], by the Y=sX substitution and orthogonality in P₀. For n≥p,

    l_(n+1,p)−l_(n,p)=2[2^(−n−2)−p integral_0^(1/2) u^p(1−u)^(n−p) du].

Differentiate u^(p+1)(1−u)^(n−p+1) and subtract p times the integrand to obtain this formula. The integral is at least 2^(−n−1)/(p+1), so the difference is strictly negative for p>1. Hence all n≥6 are bounded by the n=6 coefficients. Exact rows (n=2,4,6):

    l_(n,2): (1/4, 1/6, 33/320)
    l_(n,3): (6 log2−4, 3/32, 1/20)
    l_(n,4): (67/4−24 log2, 1/16, 29/960).

Direct rational integration proves these. Since q(s)≤s, vacuum loss remains bounded by l_(0,2)=3−4log2<1/4.

## 2. Gain moments and vacuum penalty

The z²P₂ gain has factor 48 integral q(s)s/(1+s)^4 ds before multiplying [z²]P₂=(sqrt6 c₀c₄−c₂²)/4. The z⁴P₂ gain has factor 384 integral q(s)s/(1+s)^5 ds before multiplying [z⁴]P₂=30 c₀c₆/(8sqrt720)−c₂c₄/(4sqrt48). These factors result from 2|z|²|w|²=8XY (respectively 2|z|⁴|w|²=16X²Y), the Jacobian X, and integrals of X³ or X⁴ against exp(−(1+s)X). Define

    G₁=12 integral_0^1 q(s)s/(1+s)^4 ds=c/2+d(12log2−8),
    G₂=(96/sqrt48) integral_0^1 q(s)s/(1+s)^5 ds=5c/(8sqrt3)+sqrt3 d/8.

The two gains are at least αG₁(|c₂|²−sqrt6|c₀c₄|)+βG₂(|c₂c₄|−sqrt15|c₀c₆|); the second ratio is [30/(8sqrt720)]/[1/(4sqrt48)]=sqrt15. Put x=|c₀|, y=|c₂|²/(1−x²), v=|c₄|²/(1−x²), w=1−y−v, and L_p=l_(2,p)y+l_(4,p)v+l_(6,p)w. Cauchy yields

    H²≥2−1.25x²−(1−x²)B−K x sqrt(1−x²),
    B=y/4+v/16+w/64+c²L₂+2cdL₃+d²L₄−αG₁y−βG₂sqrt(yv),
    K²=(1−y)[6(αG₁)²+15(βG₂)²].

B is convex on the probability simplex (negative geometric mean plus linear terms), and K² decreases in y; fixed witnesses therefore certify entire rectangle/triangle cells by vertices for B and left edge for K².

## 3. Exact certificate and original physical bound

Run `node verify_f19_radial_quadratic_1117210.js`. BigInt outward intervals at scale 10^12 decide acceptance; floating arithmetic only proposes witnesses. Starting mesh denominator 100 recursively splits an uncertified cell into its four squares or three in-simplex children at twice the denominator. The children exactly partition the parent; final max denominator 400. Each leaf satisfies either the previous radius witness 0.7999sqrt(y)+1.2670sqrt(v)≥A or new Hardy B≤0.0755, K²≤0.49, with A²=1.9245. The increasing old radius witness is checked at lower left. The checker independently rechecks its radial coefficients using exponential-series bounds and uses the positive atanh(1/3) series for log2.

    PASS cells=5090; leaves radial=597, Hardy=4483; subdivided=10, max denominator=400; exact vertices=17893
    Max B upper=75481350261/1000000000000; max K^2 upper=392845069878/1000000000000; bridge=108529200000/1000000000000; S squared upper=1248157659594/1000000000000; universal S < 1.117210

For x≤1/5 use the prior small-vacuum bridge: radial H≥A sqrt(1−x²)−0.189x≥A−(A−1)x; Hardy H²≥A²−0.7x−(1.25−0.0755)x²≥[A−(A−1)x]². Both inequalities follow from the certified 1.387<A<1.388 and the checker's positive bracket. For x≥1/5 the previous elementary parity H²≥(7−3x²)/4 gives the same chord by concavity and endpoint checks. Thus for all even F, including infinite rank, H(F)≥A||F||₂−(A−1)|c₀|.

Applying exactly the previously audited physical splitter identities and Townes heat lower coefficient k=0.93110941705, with b=sqrt2/A, d₀=sqrt2−b, gives S²≤b²k/(k−d₀²)≤1.248157659594<(1.117210)². The same pure-to-mixed extension applies. Hence **1≤S<1.117210** for all single-mode states. This is still a tiny global improvement; mesh refinement cannot bypass the structural gap in the heat and physical identical-copy comparison steps.

The original research directory was not modified. Verifier SHA-256: DD38578F07F18BD1496BB332126C832DCF9D9C07936852A15C989EC3F914D884.
