# A finite three-Gaussian zero-X obstruction within both known numerical localization caps

Status: exact physical construction concerning the *frozen-sign* second-order OU coefficient. All estimates below have margins far larger than rounding. It is NOT a counterexample to F19, does not satisfy the full ambient Euler condition, and does not establish the second derivative of the true moving-mask OU gap. Its significance is narrower: the actual strict global parity-projection slope gap, the scalar zero-flux condition X=0, and both previously established numerical localization caps do not by themselves cancel the frozen quartic slack. This does not reuse a polynomially weak satellite or an unbounded sequence of displacements.

## 1. Three packets and directly specified constants

Physical [Q,P]=i, W_0=exp(-q²-p²)/pi. For a real squeeze parameter s in [0.7,0.9], define the normalized real Gaussian g_s(x)=pi^(-1/4) exp(-s/2) exp(-e^(-2s)x²/2), and g_(-s) with the opposite squeeze. Set
    A=120, (x1,x2,x3)=(-1, 1/5, 1),
    (p1,p2,p3)=(3/50,22/25,3/50)=(.06,.88,.06),
    h_s=sqrt(cosh s),
    f_s=h_s^(-1)[p1 D(A x1,0)g_s+p2 D(A x2,0)g_(-s)+p3 D(A x3,0)g_s].
The state is nonzero and may be Hilbert-normalized without changing ratios, score law or leverage. We retain this normalization H≈1 so the numerical K2 magnitude is unambiguous. Each normalized Gaussian has H=h_s, so its coherent amplitude mass in the mixture is p_i. Pure state only, no randomized density mixture.

Use coherent labels z=(q+ip)/sqrt(2), H=∫|A_f|dr/(4pi), nu its normalized positive law, T=H², J=∫|W|, R=J/T, D=T Var_nu(F'/F), N=−∫sign W Delta W/4, X=N−RD. For d=|U−V|²/4 from iid nu labels, D/T=2Ed−2.

The main diagonal ratio is j(s)=sech(s). For the same-squeeze extreme pair let k0(s)=(2/pi)j(s); for the two opposite-squeeze pairs let k1(s)=(2/pi)sqrt(cosh(2s))j(s). Introduce deterministic values
    R0=.7816 j+.0072 k0+.2112 k1,
    D0=A²[.0072*4+.1056*(1.44+.64)]/4 =894.4128,
    X0=[.0072*4*(k0−R0)+.1056*(1.44+.64)*(k1−R0)]/4,
    f4=.0072*16*(R0−k0)+.1056*(2.0736+.4096)*(R0−k1).
These decimals are terminating rational numbers. Direct exponential bounds give
    R0<.8,
    X0(.7)<−.0041, X0(.9)>.0018,
    f4(s)>=f4(.9)>.0129 for the full interval.
For the last inequality, since k0=cj, k1=cj sqrt(cosh2s), c=2/pi, expanding f4 gives j times a positive decreasing bracket a0−a1 sqrt(cosh2s) with a1>0; this bracket is positive at .9. The bound on R0 follows separately from j(.7)<.797 and k1(.9)<.784, both monotone in the indicated directions. The numerical inequalities can all be verified by Taylor series for exp at .7,.9,1.4,1.8 and 3.14159<pi<3.14160.

## 2. Absolute coherent-amplitude mixture and localization

The absolute coherent amplitude of each individual Gaussian, normalized as a probability measure in physical r, is Gaussian with mean (Ax_i,0) and diagonal covariance (sigma_i²+1,sigma_i^(-2)+1), where sigma_i=e^(s) or e^(-s). Each variance is <7.1. Let xi=|A_f|dr/(4pi) and tilde xi the probability mixture of these actual absolute envelopes with weights p_i. Then xi<=tilde xi; also
    ∫(1+|r|)^4 |xi−tilde xi| < 10^(-20).
Indeed the deficit of the absolute value of a sum is at most twice the sum of pairwise minima of the individual moduli. The packet centers are at minimum distance 96. For two Gaussian densities the minimum can be bounded by their tails at distance 48 from their own centers. For covariance <=7.1 I, the radius-tail probability beyond 48 is <=exp(-48²/14.2)<exp(-162). Cauchy–Schwarz with the fourth-power polynomial weight pays at most a fixed 10^10 (using center radius <=120 and standard 2D Gaussian eighth moments); the resulting bound is much smaller than 10^(-20). In particular 1−10^(-20)<H<=1. All the moment calculations below may replace nu by the mixture with error <10^(-8) through degree four; this follows directly by weighted total variation and H normalization.

The iid physical-label difference in d is divided by 8 rather than 4. Therefore
    |D/T−D0|<3 .
To check: the centered Gaussian fluctuation difference has trace 2(sigma_i²+sigma_i^(-2)+2) <=2(e^1.8+e^-1.8+2)<16.6, the same trace for all packets. Thus the exact centered correction to 2Ed−2 for the mixture is in [0,2.15), plus the negligible error. Also, because the fourth moment of a translated centered Gaussian has only nonnegative even correction terms,
    E d²/2 >= (A⁴/128) Σ_ordered p_i p_j |xi−xj|⁴ −10^(-8).
Here xi in the finite sum denotes the center numbers x_i, not the measure. This purely positive amplitude moment bound requires no Wigner phase estimate.

In particular D/T<898<1050. The actual physical amplitude mean differs from (21.12,0) by <10^(-18). Relative to that mean all three centers have norm <142. Since each amplitude covariance is <=7.1 I, for its centered fluctuation G,
    E exp(|G|/200) <= E exp((|G_q|+|G_p|)/200)<1.07
(use the folded normal mgf 2 exp(v c²/2) Phi(c sqrt v) twice with c=1/200 and sqrt v<3). The pointwise triangle bound xi<=tilde xi and H almost one then give actual centered E_nu exp(|r|/200)<3<25. This is the same exponent 1/200 and much smaller than the cap from OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md. There is no escaping-center limit in this construction.

## 3. Signed Wigner moments with explicit separation errors

The six real Wigner components (three diagonals and three unordered real crosses) have centers at A times -1,-.4,0,.2,.6,1 in units of q, hence minimum distance 24. The cross of two undisplaced Gaussians of widths sigma,tau has exact expression
    G(q,p)=C exp(-a q²-b p²+i c qp),
    a=2/(sigma²+tau²), b=2sigma² tau²/(sigma²+tau²),
    c=2(sigma²−tau²)/(sigma²+tau²),
    C=pi^(-1) sqrt(2sigma tau/(sigma²+tau²)).
This follows by the elementary one-dimensional Gaussian Fourier integral. Its L1 norm is sqrt((sigma²+tau²)/(2sigma tau)). Physical q translation introduces a factor exp(± iLp) and midpoint translation with L=A|xi−xj|, no shifted envelope. (Conjugation sign does not affect the following averages.) Thus each real cross is E(q,p)cos phi with phi=(L+cq)p in the midpoint-centered chart and E its positive Gaussian envelope including 2p_i p_j/h_s². The envelope probability covariance is (v_q,v_p)=(1/(2a),1/(2b)); all six covariance matrices are <=3.1 I and >=.08 I. For opposite squeezes v_q=v_p=cosh(2s)/2<1.57 and |c|<2. Same squeeze gives c=0. Envelope masses M_k obey total <=sqrt(2)<1.5; the two opposite cross masses are <.15 each, and the same-squeeze cross mass <=.0072. Label frequencies for the three cross terms are L=144,96,240.

Let sigma=sign W_f and sigma_k=sign w_k for a real component w_k=E_k cos phi_k (cos=1 for a diagonal). For each k,
    ∫ min(E_k, Σ_(j≠k) E_j) < eta=2*10^(-10).
To prove this, split the disk of radius 12 about the kth center and its outside, and use radius-tail bound exp(-144/6.2). The six envelope masses sum to less than 1.5; their summed tail bound is less than eta. It follows that |∫ sigma w_k−∫|w_k|| <=2 eta. Hence the total J differs negligibly from separate component absolute integrals.

For derivative remainders, use delta=10^(-5). On a cross, the E_k-mass of the mismatch set B_k={sigma≠sigma_k} is bounded by
    ∫_(B_k) E_k <= 2 delta M_k + eta/delta.
Indeed outside |cos phi|<=delta, mismatch requires E_others>=delta E_k; this costs at most eta/delta. For the small cosine event, condition on q: p is centered Gaussian, and unless |q|>24, |L+cq|>=48, so the wrapped p phase density differs from the uniform circular density by Fourier coefficients of size exp(-.08*48² n²/2). Their sum is negligible; the exceptional q probability is <=2 exp(-576/6.2)<2 exp(-92). Uniform circular probability of |cos|<=delta is 2 arcsin(delta)/pi<delta. Thus the entire small cosine probability is <2 delta. On diagonal components the mismatch E_k-mass is ≤eta directly.

Let R_{1,k}, R_{2,k} be the complex polynomial remainders for Delta and Delta² of the cross:
    Delta(e^{iLp}G) = e^{iLp}G(-L²+R1),
    Delta²(e^{iLp}G)=e^{iLp}G(L⁴+R2).
Under normalized envelope probability (density |G|/∫|G|), elementary Gaussian moments give
    ||R1||_2 <=8L+86,
    ||R2||_2 <=16L³+344L²+3500L+24000.
Here is a direct audit of these generous bounds. The logarithmic first derivatives L_q,L_p of G have squared means <=16 under the envelope, whether same squeeze or opposite (for opposite they equal 2cosh2s). All their constant derivatives have modulus <15. For a centered complex linear Gaussian ℓ, E|ℓ|^(2m) <= (2m−1)!! (E|ℓ|²)^m, by the real two-dimensional Gaussian quadratic-form convexity estimate. Hence each second-derivative polynomial has L2 <= sqrt(3)*16+15<43; each third derivative <=sqrt(15)*64+3*15*4<428; each fourth derivative <=sqrt(105)*256+6*15*sqrt(3)*16+3*225<5800. Mixed derivatives obey the same estimates by Holder. Expand (Delta+2iL partial_p−L²)²; the terms other than L⁴ are −4iL³ partial_p, −2L² Delta, −4L² partial_pp, +4iL partial_p Delta,+Delta². The displayed remainder bounds follow.

Thus the absolute error in replacing sigma by sigma_k when integrating a derivative remainder is at most
    2 sqrt(M_k (2 delta M_k+eta/delta)) ||R_{j,k}||_2,
by Cauchy–Schwarz. The leading -L² or L⁴ component term instead costs only 2 eta times that scalar, not the larger mismatch bound. Diagonal derivatives use L=0 and eta in the mismatch bound. With (L,M bounds)=(144,.15),(96,.15),(240,.0072) the summed cross remainder errors are respectively <9.31 for Delta and <456000 for Delta². The diagonal errors are <.02 and <2 respectively. Including the leading mismatch and dividing by 4 or 128 as appropriate gives
    absolute mask-replacement error in N <2.5,
    absolute mask-replacement error in (1/128)∫sigma Delta² W <3600.

We also need own-sign oscillation averaging for polynomials of degree at most four; it is especially simple here because phi=(L+cq)p. For any complex derivative polynomial P, the component's own-sign integral is the positive-envelope average of
    Re P |cos phi| − Im P sin phi sign(cos phi).
These two periodic functions have means 2/pi and 0, and Fourier coefficients bounded in modulus by one. On |q|<=24, condition on q and apply Gaussian polynomial characteristic functions in p: for polynomial degree m<=4 and variance in [.08,3.1], |E[p^m e^(itp)]| <= 1000(1+|t|)^4 exp(-.08 t²/2), by the derivatives of exp(-v t²/2). The derivative polynomials up to Delta² have total absolute coefficient sum <2*10^10 before fixing q: each of the at most four first-derivative steps multiplies this sum by <=261 (logarithmic derivative coefficients sum <=257, polynomial degree <=4); Delta² sums four terms. Fixing |q|<=24 costs at most 24^4. Thus summing all nonconstant Fourier errors, since 48|n|<=|t|<=288|n|, costs less than
    2*(2*10^10)*24^4*1000*289^4 Σ_(n>=1) n^4 exp(-92 n²)<10^(-9).
Use Fejer sums, dominated by one, to justify the discontinuous periodic factor and pass to its absolutely convergent tested Fourier expansion. The Gaussian q-tail |q|>24 contributes at most twice (L⁴+the L2 remainder bound) sqrt(2exp(-92))<10^(-9), normalized by M_k. Thus conservatively each averaged replacement costs <10^(-8) times its envelope mass. This also proves |J−R0|<10^(-7), since J uses degree-zero averages and the six separate component errors already estimated.

The main signed moments are exact Gaussian polynomial integrals after this averaging. Moving derivatives by integration by parts onto exp(-i phi) gives the average real multipliers:
    Delta: −[L²+c²(v_q+v_p)],
    Delta²: L⁴+L² c²(6v_q+2v_p)+c⁴(3v_q²+2v_q v_p+3v_p²)−4c² .
Indeed Delta phi=0, Delta exp(-i phi)=-|grad phi|² exp(-i phi); the real coefficient after applying Delta² is |grad phi|⁴−Delta|grad phi|². Here |grad phi|²=(L+c q)²+c²p², and Delta|grad phi|²=4c². Centered independent Gaussian moments give the displayed formulas. Diagonal own-sign Laplacian integrals vanish.

Combining these bounds yields, for all s in [.7,.9],
    |J−R0|<10^(-7),
    |N− (A²/4) Σ_ordered(i≠j) p_i p_j k_ij |xi−xj|²| <4,
    (1/128)∫sigma Delta² W
         <= (A⁴/128) Σ_ordered(i≠j) p_i p_j k_ij |xi−xj|⁴ +4800 .
For the middle estimate the chirp correction to N is <.61 and the above actual-mask error <2.5. For the last one only opposite covariances have chirp correction, with c²(6v_q+2v_p)<51 and quartic constant <350. Their weighted cross real mass <=(2/pi)*.15<.096 each, giving the summed correction/128 <1200. Add the mask error <3600. k_ij uses k0 or k1 as defined in §1.

## 4. Exact zero X and strictly positive K2, with the same localization constants

All J,H,N,D are continuous in s over the compact interval: finite Gaussian sums have common integrable envelopes for the norms and required derivatives, and nonzero real-analytic W has Lebesgue-null zero set, so sign in N causes no discontinuity. Combining §2 and §3 gives |X−A² X0|<8. At s=.7 and s=.9 the respective model X values are less than −59 and greater than +25. Thus by IVT some actual s* in [.7,.9] gives X=0 exactly. Its R<.8+10^-6<1.

For this state the frozen-sign OU coefficient evaluated at R=J/T is
    K2 = J[1−2Ed+E(d²)/2]+N/4−(1/128)∫sigma Delta² W.
We have N>=0 by Kato positivity and decay, J<.8+10^-7 and 2Ed<900. Substitute the positive Husimi fourth-moment lower and signed Wigner fourth-derivative upper to obtain
    K2 >= A⁴ f4(s*)/128 − 1000 − 4800 −1
       > 120⁴ * .0129/128 −5801
       > 14000 .
The -1 pays all mixture/J approximations; this is very conservative. Neither T nor Hilbert normalization is needed for this sign: rescaling the vector multiplies the coefficient by a positive scalar.

## 5. Actual strict slope gap (both projection and localization restrictions met)

With Hilbert normalization, covariance determinant is strictly >1/4 (the nontrivial three-packet state is not Gaussian). No nodal point can have unit projection leverage s(r)=||P_span{f,Qf,Pf} R_r f||². Such a point forces the exact quadratic annihilator ODE according to the previously audited PURE_PARITY_CCR_WEIGHTED_NODAL_QUARTIC_BUDGET.md; its states are common-covariance Gaussian coherent pairs or repeated-root degree-one states. In lab Bargmann coordinates all such solutions share one common zero-free Gaussian quadratic prefactor, times at most two ordinary exponential functions or a linear polynomial times an exponential. In contrast, f_s above has three nonzero exponent terms: two with the same positive quadratic coefficient and one with the opposite coefficient. Its order-two indicator on generic open sectors is the maximum of these two different quadratic harmonics (away from the tie axes and the finitely many linear-projection ties). No single quadratic harmonic agrees with this on both opposite-growth sectors. This is an exact asymptotic contradiction, not a claim that every representation is unique by inspection. Therefore s(r)<1 at every node. Schwartz decay makes it tend to zero at infinity, and the full closed zero set implies sup_nodes s(r)<1.

There is at least one true compact regular crossing patch: in the midpoint cell of the extreme pair (q=0) its cross envelope is nonzero, has phase frequency 240 and opposite signs on p=0 and p=pi/240. All other envelopes there are smaller by exp(-92) times bounded coefficients, derivative errors also exponentially small; near p=pi/480 the derivative of the extreme cross is nonzero and bounded away from zero. This supplies a regular crossing patch and positive gradient-weighted slope deficit. We do not need a global nodal regularity assertion for this test; Kato positivity and the exact frozen signed quantities suffice.

This proves a physical countermodel to inference of K2 cancellation from strict global nodal slope slack, both stated numerical localization caps, plus the exact scalar X=0. It does not obey R>1, deliberately and necessarily without an F19 counterexample, does not satisfy signed ambient Euler or the full Hessian, and does not prove a lower bound on K2−L_node/64. In particular an optimizer-specific upper estimate using the true moving-mask cost and these missing signed rows remains possible. No repeated weak-satellite limit is involved.

The key mechanism is scale mismatch: the rank-three leverage is dimensionless and its radius-free gradient flux weights all crossings by a second-order measure; the frozen quartic signed pair law weights independently by fourth separation. Two equal projected second-order scores need not also agree after increasing the power of separation, even when the positive amplitude second moment and uniform exponential moment are both tightly bounded.