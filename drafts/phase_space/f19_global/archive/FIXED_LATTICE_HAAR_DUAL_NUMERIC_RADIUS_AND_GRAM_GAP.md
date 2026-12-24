# Integrated fixed-lattice dual norm and a uniform Gram-relaxation gap

Private F19 analytic note. This is a precise equivalent all-support operator norm and a sharp-constant obstruction to a specific integrated convexification. It is NOT an F19 counterexample or an improved bound on S.

## 1. Exact Haar/Fourier-coupled operator formulation

Use the fixed critical lattice lk=2pi with arbitrary positive l,k. All notation and full-state density are established in FULL_F19_FIXED_CRITICAL_LATTICE_DISCRETE_CONVOLUTION_EQUIVALENCE.md. On a finite index box E let e be its complex coefficient vector, s=(q0,p0) in a critical cell C with probability Haar dmu=dq0dp0/(2pi). Put
 C_s(lambda)=e_lambda exp(i chi_s(lambda)), chi_s(m,n)=(mkq0 - nl p0)/2,
 K_s(r,u)=(-1)^(ru) exp(-[(p0+r k)^2+(q0+u l)^2]/4).
Let L:E->L1(C x Z^2) be the linear map (Le)(s,nu)=(K_s*C_s)(nu), define X(e)=||Le||_1=2H(f), and Y(e)=int_C ||K_s*C_s*conjugate(C_s)||_1=2J(f). This last convolution is real coefficientwise, no reflected indices. In theta-Fourier variables it is exactly the product
 hat K_s(theta) hat e(theta+chi_s) conjugate(hat e(-theta+chi_s)),
where chi_s denotes its two coordinate frequency shifts; for example choose the Fourier convention hat e(theta)=sum e_lambda exp(i lambda dot theta). Reflection is in the second theta factor and the phases in the two factors shift by the SAME chi_s. It is this coupled reflection product, not |hat e|^2, which carries the purity restriction. Replacing its Fourier phases by separate independently varying multipliers reintroduces the wrong independent-window constant.

For each real sign multiplier sigma(s,nu) of absolute value <=1 define the finite Hermitian matrix Q_sigma by
 (Q_sigma)_{mu,lambda}=int_C sum_nu sigma(s,nu) K_s(nu-lambda-mu)
                                  exp(i[chi_s(lambda)-chi_s(mu)]) dmu(s).
The Gaussian lattice sum absolute convergence is uniform on the cell for fixed indices. Because convolution coefficients are real, exactly
 Y(e)=sup_{sigma real, ||sigma||_infty<=1} e*Q_sigma e.
Consequently the original sharp statement, across ALL finite support boxes, is the precise operator-numeric-radius condition
     r_X(Q_sigma):=sup_{X(e)=1} e*Q_sigma e <= 1/2 for every sigma.       (1)
This uses supremum of the signed quadratic form (largest upper ratio), not its absolute value for an arbitrary fixed sigma; the set contains both signs so the global statement is equivalent either way. There is no infimum over choice of lattice or independent relative phase in (1). Shape of X contains its exact integrated Gaussian kernel, since throwing it away via coefficient Young is invalid by the fixed Zak zero obstruction.

At sigma identically 1, Haar unfolding back to the whole physical plane gives Q_1=2 Gram of the coherent vectors: e*Q_1e=2||f||_2². Then (1) is true and equality attained by every single nonzero lattice coefficient, by the original coherent Wehrl minimum. Hence even this subcase is a relevant necessary calibration of any integrated operator proof.

## 2. Exact characterization of a natural integrated dual certificate

The polar B_X^*={u: |u*e|<=X(e) for all e} is the compact convex absolutely balanced set
 B_X^* = {L* v : v in L-infinity(C x Z²), |v|<=1}.
This follows by the complex Hahn–Banach extension from L(E) in L1 (L injective by finite coherent independence). Thus X(e)^2=max_{u in B_X^*}|u*e|²; no extra phase-space norm constant is implicit.

A plausible state-independent Haar-averaged certificate for (1) would be
 Q_sigma <= gamma G,   G in conv{u u* : u in B_X*},
where the inequality is positive semidefinite order and gamma=1/2 is the proposed sharp cost. Equivalent to averaging bounded sign/phase norming linear functionals before squaring the diagonal. This is stronger than (1). Its optimal necessary and sufficient cost is exactly
 gamma_sigma = sup_{M positive semidefinite, M!=0}
                  Tr(Q_sigma M) / max_{u in B_X*} u* M u.                (2)
Proof: write Gset for the displayed compact convex hull. Membership Q in gamma Gset minus the closed positive semidefinite cone holds iff all its finite-dimensional separating real linear functionals agree with the support inequalities. This difference set is closed and convex (compact set minus closed cone). Its support is infinite in any direction M which is not positive semidefinite, and is gamma max_{u in B_X*}u*Mu in PSD directions. Thus the membership condition is exactly (2). The denominator is strictly positive on all nonzero PSD M because B_X^* contains a neighborhood of zero in E. Rank-one M reduces (2) to (1); the obstacle is precisely extending to arbitrary PSD M.

In another useful exact expression, if columns of R give M=RR*, then
 max_{u in B_X*}u*Mu = max_{||c||_2=1} X(Rc)^2.
Indeed dualize ||R*u||_2, interchange the two suprema, and use the definition of the polar. Thus (2) is an actual Hilbert-to-H norm factorization relaxation, not merely a heuristic trace bound.

## 3. Strict gap for mass itself, uniformly for every critical rectangle

Already Q_1 (unit signed integral, whose true rank-one norm cost is exactly 1/2) fails this certificate at cost 1/2, for any support containing two distinct lattice coherent vectors. This does NOT rely on a negative-Wigner mixed state. A short qualitative argument: both unit coordinate vectors saturate X=2 and Q_1=2, so if Q_1<=G/2 with G an average of u u*, almost every u in the representing probability measure must simultaneously norm the two coordinate vectors. The corresponding v of unit bounded modulus would have to align with both coherent overlap phases almost everywhere; Gaussian overlap magnitude is strictly positive everywhere and the relative Weyl phase of two distinct coherent states is nonconstant. Impossible. Thus gamma_1>1/2 despite the exact pure Wehrl equality. Any analogous state-independent Gram certificate for general signs already fails on mass.

A quantitative gap valid uniformly over *all* choices of fixed critical rectangle follows with a concrete PSD matrix. Take the half-half mixture rho of vacuum and a nonzero lattice-displaced normalized coherent state. Let M encode their two basis arrays (weight 1/2 each), so Tr(Q_1 M)=2 exactly. Set
 ell(rho)=(1/4) int int |<z|rho|y>| d^2z/pi d^2y/pi.
The sample phases in L are removable unit phases independent of e; integrating its cell-lattice domain unfolds exactly to the full coherent analysis coordinates. Hence
 max_{u in B_X*}u* M u
 =sup_{|v|<=1} <v,L M L* v>
 <= int int |<z|rho|y>| d^2z/pi d^2y/pi=4 ell(rho).
This uses only Fubini, triangle and |v|<=1; no rank-one inequality is assumed. Thus (2) gives gamma_1>=1/(2 ell(rho)).

For an explicit gap rotate its nonzero coherent displacement alpha to be real a>0. With dmu_z=d^2z/pi put
 A=exp(-(|z|²+|y|²)/2), B=exp(-(|z-a|²+|y-a|²)/2), phi=a(Im y-Im z).
Then ell(rho)=(1/4)int int |A/2+(B/2)e^(i phi)| dmu_z dmu_y. The square-root tangent inequality for x,y>=0 is
 |x+y e^(i phi)| <=x+y-xy(1-cos phi)/(x+y).
For x=A/2,y=B/2, xy/(x+y)>=min(A,B)/4. Each A,B integrates to four. Under the normalized A/4 Gaussian, the sum S of real parts has law N(0,2); under B/4 it has law N(2a,2). Since B/A=exp(aS-a²), the exact minimum overlap integral is 8Phi(-a/sqrt(2)), with Phi the standard normal distribution function. Its density depends on imaginary parts through the same independent standard normal pair under A and B, so the phase average cos phi equals exp(-a²). Hence
  ell(rho) <= 1 - (1/2) Phi(-a/sqrt(2))(1-exp(-a²)).                    (3)
Every critical rectangle admits a nonzero lattice vector with coherent length a in [sqrt(pi)/2,sqrt(pi)]: the shorter physical lattice spacing divided by sqrt(2) is <=sqrt(pi), and take its first multiple reaching sqrt(pi)/2. Thus gamma_1 uniformly satisfies
  gamma_1 >= [2(1-delta)]^(-1) > 1/2,
  delta = (1/2) Phi(-sqrt(pi/2))(1-exp(-pi/4)) > 0.
The true target coefficient here is 1/2 (equivalently physical F19 constant 1), so this relaxation cannot give that value regardless of how each lattice is chosen. Both mixture components are actual unitary axial monomial phase outputs (up to Weyl gauge), and their reciprocal-lattice ambiguity coefficients, hence both periodizations, are exactly vacuum. The positive-cone obstruction is retained even with those invariant constraints.

## 4. What this establishes and what remains

The finite support Haar/Fourier formulation (1) is genuinely equivalent to full F19 by the independently checked fixed-lattice density theorem. The operator factorization relaxation (2) is exact for the proposed class of integrated Gram certificates. Its uniform strict gap (3) shows why combining phase sign duals through a state-independent positive Gram average cannot prove the exact endpoint: doing so loses rank even before attacking negativity. In the real proof, the dual variables may depend nonlinearly on the *same* pure e; condition (1) does not impose a state-independent G. A maximization over dual normers performed separately for each e is therefore not ruled out. Nor does this gap upper bound or disprove F19 itself; it concerns the stronger matrix relaxation. I did not find a valid rank-sensitive Haar cancellation which proves (1). No extra random scans or finite unrelated subfamily calculations were performed.
