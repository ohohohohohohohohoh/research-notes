# Fourfold physical ghost constellation: exact centering, squeeze stationarity and covariance do not force the signed annihilation overlap

Private F19 obstruction, 24 December 2026. An actual global supercritical original optimizer remains unexcluded. This is a strictly physical enhancement of THREE_COHERENT_GHOST_PACKET_SIGNED_ANNIHILATION_OVERLAP_COUNTEREXAMPLE.md, retaining exact symmetry-related first variations and the second-moment Laplace order, not a synthetic first-jet matrix. It is **not** an actual full Euler stationary state, a direct generator violation, or a counterexample to F19. In particular the decisive ambient dilation Euler identity is not imposed by its symmetry.

## Claim and conventions

Set delta=1/1000 and epsilon=1/10^8. For the positive real indexed amplitudes a_j (j=1,...,6), set
    a_2=1/2, a_3=1/3, and a_j=delta/j for j=1,4,5,6.
Take the physical coherent vector
    f_L = |0> + epsilon sum_(j=1)^6 a_j sum_(k=0)^3 |L j i^k>,
where labels denote complex coherent displacements, not Fock numbers. Normalize in Hilbert norm if desired. For all sufficiently large finite L the following hold simultaneously.

* Husimi score centroid E_nu(F'/F) and normalized Husimi and absolute Wigner means vanish exactly.
* Both real covariance matrices are scalar. With the lab convention of GAUSSIAN_TILT_LAPLACE_ORDER_AND_PURITY_VOLUME.md (Wigner lab z= sqrt(2)(q+ip)), the true optimizer's necessary second-order tilt comparison Cov(omega)+I <= 2 Cov(nu) holds strictly.
* J/H² is exactly first stationary along Weyl displacements (as for every physical state), and along every real traceless metaplectic squeeze generator (nontrivial here). Both real first derivatives of the nonunitary ordinary Bargmann translation quotient also vanish. These are honest physical directions of f.
* Nevertheless I_a(f_L)=int sign(W_fL) W_(a fL) < 0. More explicitly,
      limsup_(L->infty) I_a(f_L)/(epsilon² L²) < -2/5.
  This sign is for its own true parity sign mask, not an optimized unrelated sign.
* At the same time limsup N/D <= 2/pi < 1, and limsup J/T < 1. Thus it does not violate either the direct generator or the original F19.

Here nu=|F| Gamma_2/H and omega=|S_f| Gamma_2/J are as in the cited tilt note. At a true F19 maximizer only, the full Euler stationarity implies N−S D=−I_a. The latter equality must not be inferred from this list of partial tests.

## 1. Exact first-order symmetry constraints

The Bargmann field is a finite sum of entire coherent exponentials, invariant under F(iz)=F(z), because the packet weights on each of the four axes are rotated copies. The coherent-amplitude measure and the absolute Wigner density are invariant under a quarter rotation, so both mean vectors vanish and both real covariance matrices are multiples of I. The first-score mean is zero by the same phase rotation of F'/F, absolutely integrable by the exponentially localized finite exponential polynomial. This makes the annihilation operator already centered.

The quarter rotation U conjugates each real traceless quadratic generator to its negative (the quadratic form in q,p is spin two). Since U f_L=f_L and H and J are rotation invariant, the squeeze curve H(e^(itG)f_L) is an even function of t for any such G. It is differentiable at zero: each coherent-squeezed Gaussian field and its parameter derivatives have a polynomial times strictly subcritical Gaussian envelope on a small t interval, and a nonzero entire Bargmann field has a null zero set. Hence the first derivative is zero; J is metaplectically invariant exactly. The same conclusion holds in every linear combination of squeeze axes. For the ordinary Bargmann translation quotient its first derivative is determined by the two means in GAUSSIAN_TILT_LAPLACE_ORDER_AND_PURITY_VOLUME.md; both are zero. No assertion about second squeeze derivatives or the full Euler direction n_hat f_L is made.

## 2. Exact real-coherent scaling with arbitrary plane collisions

Write coherent labels as L z_i, z_i in {0} union {j i^k}, coefficients c_i>0. Disjoint Gaussian amplitude disks give
    H(f_L) -> C=sum c_i,
    E_nu |z|²/L² -> (sum c_i |z_i|²)/C.
Indeed the Gaussian tail integrals tend to zero even with the squared scaled radius factor, and the reverse triangle error on each disjoint disk is bounded by the other packets' Gaussian tails. Quarter rotation makes centering exact. The centered annihilated vector has coefficients L z_i c_i with vanishing vacuum coefficient. Divide by epsilon L; the nonzero coefficients have magnitude j a_j, namely one at each of the eight main packets j=2,3, and delta at each of the sixteen ghost packets. Their phases are exactly the corresponding axis unit phases.

In the physical Wigner chart the coherent cross carrier for (i,j) has absolute envelope pi^-1 exp(-|r-r_ij|²), r_ij=(L/sqrt(2))(z_i+z_j) in real-vector coordinates, and phase k_ij·r + phi_ij(L), where |k_ij|=sqrt(2)L|z_i-z_j|. For collinear real or purely imaginary labels the same-axis carrier phase relative to the midpoint is (i-j) times a common oscillatory angle perpendicular to that axis, with no extra pair phase (their symplectic area is zero). For perpendicular axes a fixed pair phase is allowed. Diagonal carriers have constant positive amplitude.

Different midpoint vectors form finitely many separated centers distance of order L. On disks about each of radius e.g. L/(10 sqrt2), other midpoint envelopes relative to the local envelope tend uniformly exponentially to zero; mass of every Gaussian outside its local disk tends to zero. Any nonconstant collinear trigonometric polynomial's zeros on a circle have zero measure; Gaussian integration of any periodic mask times a bounded continuous carrier converges to its uniform-circle mean, by the wrapped Gaussian Fourier density bound from the three-packet note. The approximation is uniform in phase offsets. Thus on each same-axis nonzero midpoint the actual sign asymptotically reduces to the local trig polynomial; at an off-axis midpoint there is a unique ordered pair up to interchange, and the sign reduces to its cosine. At origin the positive vacuum diagonal dominates the absolute sum of all other ordered coefficients, so the limiting sign is constant +1 even though different axes' phases may coexist. These assertions involving actual sign follow by first restricting away from any fixed small sublevel of a trigonometric polynomial, and next shrinking the sublevel using circle averages. The positive origin dominance needs no two-angle averaging. This controls all actual midpoint collisions for this configuration.

## 3. Negative signed annihilation overlap with rational slack

Let q denote the coefficient list of g_L/(epsilon L)=(a f_L)/(epsilon L). Its eight main coefficients have modulus one, and its sixteen ghost coefficients have modulus delta. Deleting ghosts from the *signed test vector only* (not from f_L or its Wigner sign) changes its Wigner L1, uniformly in L, by at most
    (8+16delta)^2 - 8² = 256delta+256delta² .
This is simply triangle over ordered coherent cross terms of L1 modulus exactly one. We now keep the true f_L mask and calculate the main test vector's limit.

On each of the two coordinate axes, put signed integers i,j in {−3,−2,2,3}. Main annihilation coefficients are sign(i) times the axis phase; their within-axis pair product is sign(i) sign(j). The nonzero midpoint index k=i+j satisfies |k|<=6. Its actual f_L carrier trig polynomial differs from
    2 epsilon a_|k| cos(k theta)
by a tail-tail term of sup norm <=16epsilon², because the total non-vacuum amplitude mass is <4epsilon. Since a_|k|>=delta/6, disagreement of its sign with sign cos(k theta) is possible only for
    |cos(k theta)| <= 48epsilon/delta < 1/1000.
The uniform cosine law on |x|<=1/1000 has density 1/(pi sqrt(1-x²))<1, so this exceptional angular probability is <=2/1000. It follows that replacing the actual signed overlap of each ordered collinear main pair by the simple cosine-mask mean costs at most 4/1000 times its absolute coefficient (one). This uses the Gaussian-periodic convergence from section 2, not a point-grid sign assumption. Even bounding by all 64 ordered main pairs gives a total error <=256/1000.

Calculate the simple cosine-mask mean explicitly. At k=0 the origin sign is +1 and the distinct antipodal main cross terms integrate to zero. At nonzero k, sign cos(k theta) has Fourier support the odd multiples of k and mean zero. Every ordered diagonal term vanishes on averaging. Same-side pairs 2,3 or −2,−3 give frequency magnitude 1 but midpoint magnitude 5, hence vanish. The opposite-side, distinct-magnitude pairs 3,−2 and 2,−3 have midpoint magnitude 1 and frequency magnitude 5. The fifth cosine coefficient is positive:
    E_theta sign cos(theta) cos(5 theta)=2/(5pi).
With sign(i)sign(j)=−1, each of these two unordered pairs contributes −4/(5pi). The sum for one axis is −8/(5pi), for both axes −16/(5pi).

For any cross-axis main pair with both coordinates nonzero, its midpoint is off-axis and has unique pair up to interchange: the actual local sign mask is exactly the phase of the f_L cross cosine asymptotically. The annihilation cross coefficient differs in phase by a quarter turn, so its contribution is proportional to E sign(cos theta) sin(theta)=0. This remains zero with any common pair phase offset. There are no other main midpoint cases.

Combining all error bounds,
    limsup I_a/(epsilon² L²)
      <= -16/(5pi) + 256/1000 + 256delta + 256delta²
      < -2/5 .
The last follows even from pi<22/7 and the exact rational delta. Hence strict negative sign holds for every sufficiently large finite L, with all moments finite, not merely for a relaxed finite Gram or unphysical phase assignment.

## 4. Genuine second-moment Laplace covariance constraint passes too

Let B=sum_(z_i !=0) c_i |z_i|²/epsilon =4 sum_j a_j j². Then 20<=B<=21, C<=1+4epsilon. Thus
    lim 2 E_nu |z|²/L² = 2epsilon B/C > (199/100)epsilon B.
For absolute Wigner lab density omega, at each midpoint its Gaussian carrier centered on the lab coordinate L(z_i+z_j) has scaled second radial moment converging to |z_i+z_j|². The vacuum diagonal costs o(L²). Vacuum/main-or-ghost unordered cross term has L1 limit (4/pi)c_i, and squared radius |z_i|², regardless of other collisions (triangle is enough for an upper bound). All ordered nonvacuum tail-tail terms have |z_i+z_j|²<=144 and total coefficient <=16epsilon². Since J>=M=||f_L||² and M>=1 for these positive-coefficient axis sets in the L->infty limit, the normalized bound is
    limsup E_omega |z|²/L² <= (4/pi)epsilon B + 2304epsilon²
                              < (199/100)epsilon B.
The first inequality remains valid if some finite-L cross Gaussian terms interfere destructively; triangle discards that, and the denominator has liminf>=1 by disjoint coherent packets in Hilbert norm. For the strict second use pi>3, epsilon=1e-8, B>=20.
Since both covariances are scalar in the exact physical distributions, each eigenvalue of 2 Cov(nu)−Cov(omega) grows with a strictly positive multiple of L². Therefore the necessary full Hessian of the scalar Laplace tilt order is PSD, indeed strictly, for large finite L (including the constant I). This does not prove the all-tilt exponential order, only its second-moment consequence.

## 5. Generator and original ratio remain subcritical

For completeness in any such fixed finite plane constellation,
    lim D/L² = sum_(i<j) c_i c_j |z_i-z_j|² >0.
Differentiate the physical cross Wigner carrier. The leading term in -Delta/4 is L²|z_i-z_j|²/2 times that ordered carrier; remaining derivative terms have L1 O(L+1). Group conjugate pairs first. Its mean absolute cosine magnitude tends to 2/pi under the carrier Gaussian, uniformly in phase. Since the true sign is bounded by one and any midpoint collision is harmless for this upper triangle bound,
    limsup N/D <= 2/pi.
Likewise limsup J<=sum c_i²+(4/pi)sum_(i<j)c_i c_j < C²=lim T. These direct physical checks ensure no spurious S>1 conclusion. The crucial full-contact relation N−S D=−I_a therefore does not hold at such vectors with their actual R=J/T; negative overlap by itself and symmetry/covariance constraints are insufficient for the missing proof.

No external posting; save as a new restricted obstruction for future actual stationary search. An all-state solution must exploit the full nonlinear Euler constraints instead of merely imposing the score center, full linear canonical symmetry stationarity, and second-moment Laplace order.

## 6. Arbitrarily high finite-degree Hamiltonian stationarity (cyclotomic extension)

The fourfold obstruction extends to exact first stationarity against EVERY self-adjoint quadrature polynomial Hamiltonian of any prescribed finite degree d, while retaining strict negative I_a and the covariance constraint. This is still not full Euler stationarity, because the actual nonunitary variations are missing. In this statement "Hamiltonian first stationarity" means the first derivative along the honest ambient direction iG f; no self-adjoint extension theorem or global propagator regularity for an arbitrary unbounded formal polynomial G is required.

Choose an odd prime p>=5 with 2p>d, put zeta=exp(2pi i/p), and use the labels L j zeta^k with signed j in {±1,...,±6}, k=0,...,p-1, plus vacuum label zero. Give all labels the same radius weights epsilon a_|j| as above but now take
    delta=1/(1000p), epsilon=delta/(12000p²).
The 2p rays form a regular 2p-fold rotation orbit, and the vector's Fock coefficients are real by complex conjugation symmetry. At sufficiently large L the same physically signed limit argument works with NO new multi-line midpoint ambiguity. Indeed any collision of two midpoint sums is an integer relation sum_(k=0)^(p-1) m_k zeta^k=0 with at most four lines represented. The minimal polynomial 1+X+...+X^(p-1) shows all m_k are equal, hence all zero since at least one line is absent (p>=5). Thus all nonzero one-line midpoints involve only that line's pairs (or vacuum/same-line cross), and any two-line midpoint has just its unique unordered pair. At origin only same-line opposite indices and the vacuum can occur.

The true f_L mask at nonzero one-line midpoint |j|<=6 differs from its simple ghost cosine mask only when the normalized cosine has modulus <=12p² epsilon/delta<=1/1000 (nonvacuum amplitude total <2p epsilon, and minimum dominant carrier coefficient 2epsilon delta/6). At origin vacuum dominance gives positive sign. Every axis has four main test coefficients of unit modulus with its own axis phase. Their within-line simple-mask sum is -8/(5pi) as computed in section 3. The per-line main mask error is at most 16*(4/1000). Between two distinct lines the main test coefficient shifts by the relative axis phase and the signed indices; the true unique-pair cosine mask gives sign(i)sign(j) times (4/pi) cos of the angle difference for each unordered main pair. Sum over the two opposite signs on each line, independently of the radii, and this is zero. This cancellation is exact in the separated limit, including nonzero Weyl phase offset, and does not assume perpendicular lines.

There are 4p main and 8p ghost test coefficients. Thus the total ghost deletion cost is <=64p²delta(1+delta), and
    limsup I_a/(epsilon² L²)
      <= -8p/(5pi)+(64/1000)p+64p²delta(1+delta)
      < -p/3 .
The rational inequalities use pi<22/7. The same proof as section 4 gives B=2p sum_j a_j j²>=10p, C<=1+2p epsilon and absolute Wigner squared-radius limsup <= (4/pi)epsilon B +576p²epsilon², versus 2epsilon B/C > (199/100)epsilon B. Therefore the physical tilt covariance constraint is strict for sufficiently large L. The general separated coherent bounds in section 5 still hold, unchanged.

Finally fix any Hermitian noncommutative polynomial Hamiltonian G in Q,P of total degree <=d, with symmetric formal operator on this exponentially localized coherent vector. Normal order in a,a†, obtaining terms (a†)^m a^n of m+n<=d. The actual first directional derivatives of H² and J at f_L exist and are real-linear in the finite-H tangent iGf_L: absolute Gaussian analytic zeros have null sets, and Wigner is a real analytic finite Gaussian exponential sum, not identically zero; ordinary L1 directional differentiation of the absolute value and the H/J bilinear continuity apply. Both functionals are invariant under the physical 2p-fold rotation U, with U f_L=f_L. Their derivatives in this direction therefore equal those in i G_bar f_L, where G_bar is the average of U^k G U^(-k) over the rotation group. Because |m-n|<2p, this averaging deletes all m≠n terms. The remaining Hermitian operator is a real polynomial in N_hat. Complex conjugation in the Fock basis (physical momentum reflection) leaves f_L fixed, preserves H and J individually, and sends i G_bar f_L to its negative. Hence each real first derivative is zero. This proves the claimed Hamiltonian stationarity uniformly over the whole finite polynomial family, not merely ordinary squeezes. In contrast the nonunitary dilation direction N_hat f_L itself is not controlled by this argument, exactly where the required full original-contact equation still lies. No F19 or N/D violation is obtained in this construction.

