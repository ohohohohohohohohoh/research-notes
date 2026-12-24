# A genuine infinite-stellar exclusion by mismatched Fourier decay of Wigner edges and Husimi phase vortices

**Scope.** S is the supremum of J/H², J=int |W_f|. This necessary-condition argument does NOT prove S=1 or the derivative inequality. It proves that no ambient stationary state of J/H² can be an unsqueezed finite superposition of distinct coherent states with the generic exposed-edge condition below. In particular ALL nontrivial two-coherent-state superpositions are excluded as ambient maximizers, even with complex weights. They have unbounded Wigner negativity rather than finite stellar rank.

Write the standard Bargmann symbol F(z)=sum c_l exp(l z), a finite set of complex labels, c_l nonzero. A physical displacement and rotation preserve the ratio and permit translating and rotating the exponent labels (and adjusting coefficients). Hypothesis: there is a supporting line of their convex hull occupied by exactly two labels and, along its tangent direction or its inverse, the minimum real projection of all labels is achieved at a single label. In the line-segment two-label case both hypotheses hold. These conditions are generic for finite constellations of distinct planar labels. Normalize the exposed pair to l=+a,-a with a>0 real, all other labels Im(l)>0. Reversing the real axis, if required, can instead be handled by b tending to negative infinity throughout. No constraint on the positive relative magnitudes or phases of the two edge coefficients is imposed.

## Differing measurements in the same moving strip

For analytic occupied states, the Wigner zero set has zero area, so ordinary ambient stationarity for J/H² forces, for every coherent probe c_beta(z)=exp(conjugate(beta) z-|beta|²/2), the magnitude identity
    | int sign(W_f) W(f,c_beta) dr | = (J/H) |ell_f(c_beta)|,
where ell_f(g)=int conjugate(F)/|F| G gamma, gamma=e^{-|z|²/2} d²z/(2pi). This follows by differentiating J and H along h and i h; possible conjugation of a whole cross pairing is immaterial. For these finite exponential sums all integrals exist and W has positive trace. Define the signed lab symbol S(z)=sum_{l,m} c_l conjugate(c_m) exp(l z+conjugate(m z)-l conjugate(m)). Then sign W is sign S in z=sqrt(2)(q+/-ip), using a consistent conjugation. In this chart W(f,c_beta) dr is exactly gamma(dz) F(z-beta) exp(beta conjugate(z)-|beta|²/2).

Fix real b, K_j=2pi j/a, beta=b+i K_j. Shift z=w+iK_j, w=x+iy. Up to unit phases and harmless fixed normalizations, the magnitudes in the two sides are those of
  left:  int sign S(w+iK_j) exp(iK_j x) G_b(w) d²w,
         G_b=(2pi)^(-1) exp(-((x-b)²+y²)/2) exp(-i b y) F(w-b);
  right: int conjugate(ph F(w+iK_j)) exp(-iK_j x) g_b(w) d²w,
         g_b=(2pi)^(-1) exp(-((x-b)²+y²)/2) exp(i b y).
In particular both phase/sign masks move by the same lab shift; their regularity, not an artificial difference of probe locations, distinguishes them.

Let F_e=c_+ exp(aw)+c_- exp(-aw). At K_j the two edge terms have the same phases as at 0. In |w|<=eta K_j for sufficiently small fixed eta>0, F(w+iK_j)-F_e(w) and S(w+iK_j)-S_e(w) are exponentially small uniformly: every nonedge term bears an exp(-K_j Im l) or exp(-K_j(Im l+Im m)) factor; finite-label growth in w is only exp(O(eta K_j)). For two labels only the replacement is exact. The edge phase zeros are a periodic lattice of simple roots in a fixed vertical strip. The edge sign zeros are regular periodic ovals in a fixed vertical strip, as explicitly below. Consequently the errors in replacing either original mask by its edge mask in the two integrals are exponentially small: the phase difference is exponentially small off exponentially narrow disks around the vortices, and the sign differs only in exponentially narrow tubular neighborhoods of the regular ovals. There are only O(K_j) roots/ovals in the disk; the inverse slope bounds are uniform by periodicity and the absolute values grow outside the strip. The integrals outside |w|<=eta K_j are smaller than every power, since G_b,g_b are Gaussian times finite exponential sums at fixed b.

## Right side: point vortices

Off each simple zero of F_e, its phase has first and second spatial derivatives bounded by C/r and C/r² near that zero; bounded elsewhere globally by the two-term formula. Cut off smoothly on disks of radius 1/K and restore the discarded part at cost O(K^-2) against the Gaussian g_b, summing the rapidly decreasing weights over the vertical lattice. Two integrations by parts in x on the remaining integral give O((1+log K)/K²): each second derivative has integral O(log K) near a puncture, and the annular cutoff derivatives contribute only O(1) per weighted puncture. Thus the right side is o(K^-3/2), for every fixed b.

## Left side: jump curve with two extreme projections

Up to a positive factor S_e equals
    cosh(2a(x-x0))+exp(2a²) cos(2a y+phi)
for real x0,phi determined by c_+,c_-. The negative region is a union of smoothly bounded closed ovals of vertical period pi/a. In a given period its boundary has precisely two stationary points for the phase x, both nondegenerate and at opposite extremities x_+,x_- where x_+>x_-. Their y coordinates coincide at p_j=p0+j pi/a where the cosine is -1. Their curvatures have the same nonzero absolute value, by reflection about x=x0.

Periodize G_b in y by summing over vertical translates. It and all needed derivatives converge absolutely against smooth period data. Write sign=1-2 1_(negative); the full G_b has rapid Fourier decay. On the remaining bounded representative oval, integrate exp(iKx) by parts once in x to give a boundary integral with amplitude n_x G_b/(iK), n_x the outward normal x component. The interior G_b' remainder is O(K^-2) after one further divergence integration. One-dimensional ordinary nondegenerate stationary phase on the boundary thus gives
    K^-3/2 [d_+ A_+(b) exp(iK x_+)+d_- A_-(b) exp(iK x_-)] +O_b(K^-2),
with |d_+|=|d_-|>0 and A_pm(b)=sum_j G_b(x_pm+i p_j). A different normalization changes both d by the same magnitude. Nonstationary smooth arcs are lower order by integration by parts. This needs no numerical stationary-phase assumption.

## Noncancellation, including coincident Fourier lattice phases

The two sums have explicit expressions
    A_pm(b)=(2pi)^(-1) exp(-(x_pm-b)²/2)
             sum_l c_l exp(l(x_pm-b)) Theta(l-b),
    Theta(v)=sum_j exp(-p_j²/2) exp(i v p_j).
If b_m=b0+2am, then Theta(l-b_m)=exp(-i 2am p0) Theta(l-b0), a common phase. Let l0 be the unique label minimizing Re(l). Choose b0=Re(l0); then Theta(l0-b0)>0 since its summands are positive reals. As m tends to infinity the l0 term dominates each finite sum exponentially, regardless of the imaginary part of l0. The magnitude |A_+(b_m)/A_-(b_m)| grows like a nonzero factor times exp[b_m(x_+-x_-)]. Choose ONE sufficiently large but FIXED b=b_m so the two magnitudes are unequal, before taking K_j to infinity. Thus the lower-order oscillatory phases can never cancel both leading edge contributions: the left magnitude is at least c_b K_j^-3/2 for large j. This contradicts the right-hand o(K_j^-3/2) at stationary contact, irrespective of the positive scalar J/H. Changing the test phase gives an actual direction of ratio increase (ordinary linear derivative with nonzero residual).

**Boundaries of result.** Generic finite superpositions are only one infinite-stellar mechanism, NOT all possible optimizers. If several labels lie on each exposed edge, or if all projected extreme labels tie, cancellations in the limiting masks or periodized amplitudes need a separate argument. The proof does not assume that a hypothetical optimizer must have a regular periodic tail. This contrasts with the valid conditional tail-phase result: for any true S-optimizer with a nonzero local Husimi-phase signal under remote probes, its Wigner sign must exhibit corresponding oscillatory mass. No published priority claimed.