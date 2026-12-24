# Infinitesimal physical rank-two translation pencils give exactly the known nodal constraint

Private F19 obstruction, 2026-12-24. This concerns the original J/T ratio and the exact physical Gaussian matrix gate. It is not a claim about auxiliary soft-mask maxima. The finite nodal-reflection selection theorem from TWO_PLANE_UNAVOIDABLE_PHYSICAL_RECTIFICATION_AND_CONTACT_CONTRAST.md remains open: this note shows why replacing its order-one test by locally infinitesimal translation pairs, even with exact rather than bounded Gaussian expectation, does not close the sharp problem.

Use the project's norms J=int |W_f| dr, H=int |F| dGamma_2, T=H², M=||f||², D=T Var_nu(F'/F), N=-(1/4)int sign(W_f) Delta W_f dr. Here Gamma_2=exp(-|z|²/2)d²z/(2pi), nu=|F| Gamma_2/H, z is the Bargmann variable, and physical r=(q,p), [Q,P]=i.

Suppose f is an actual hypothetical localized maximizer of the original ratio S>1, Hilbert normalized. Write B(f)=J(f)-S H(f)², so B(g)<=0 for every finite-H g and B(f)=0. Use the established exponential coherent localization (all polynomially weighted H graph norms needed below), null Wigner zero set, and first-variation Euler equation. Displace f to the amplitude centroid E_nu z=0, where E_nu xi=0 for xi=F'/F; this does not change any original ratio or D,N. The known Euler and Bopp identities (NUMBER_STATE_NODAL_FISHER.md) state
    R=int |r|² |W_f| dr,    N=J-R+2 S D.                      (1)
Also E_nu |xi-conjugate(z)|²=2, by the amplitude Fisher integration by parts. In this note none of the argument assumes all Wigner zeros regular or an integrable inverse normal derivative near critical zeros.

## 1. Two displacement generators and their imaginary tangent directions

Let D(t) and D(it) be Weyl translations in the project's conjugate-labeled holomorphic convention D(x)F(z)=exp(conjugate(x) z-|x|²/2)F(z-x), with t real. Put
    K1=a†-a,    K2=-i(a†+a),   u_j=K_j f,    v_j=K_j² f,
so the first derivative of D(tv)f in these axes is u_j. The imaginary tangent i u_j is a selfadjoint linear quadrature times f. Its real classical symbol l_j(r) is respectively a sign times sqrt(2)p and a sign times sqrt(2)q. Since first-order Moyal anticommutators with linear polynomials are ordinary multiplication, the original Wigner function of a pure perturbation is exactly
    W_(f+i b u_j)=(1+2b l_j) W_f+b² W_(u_j).                  (2)
The rectification beyond the frozen sign at second order vanishes. In fact
    int [|(1+2b l_j) W_f|-sigma (1+2b l_j) W_f]
       <=8 b² int_{|l_j|>1/(2|b|)} l_j² |W_f| = o(b²),
where sigma=sgn W_f; the weighted Wigner moment is finite by localization. Subtract the frozen signed b² W_(u_j) in (2), divide the additional absolute-value remainder by b², and apply dominated convergence with 2|W_(u_j)|: at each point with W_f nonzero the sign is unchanged for all sufficiently small b. Thus
    J(f+i b u_j)
       =J(f)+2b int l_j |W_f|+b² int sigma W_(u_j)+o(b²).       (3)
This argument deliberately avoids any regular-nodal-set coarea limit.

For q_j=A_(u_j)/A_f, the two coherent ratios in the holomorphic convention are q_1=z-xi and q_2=-i(z+xi). Both have zero nu mean in the centered frame. Their weighted L² norms are finite by the known score and moment identity. Pointwise
    |1+b i q|-1-b Re(i q) = (b²/2)(Re q)²+o(b²),
and the left hand side is globally bounded by C b² |q|² for small real b or indeed for ANY complex b i q. This follows by rationalizing near 1; away from 1 the linear bound is dominated by the square. Integrating and squaring gives
    T(f+i b u_j)=T + b² T E_nu (Re q_j)² + o(b²),
with no linear term because E_nu q_j=0. In particular
    B(f+i b u_j)=b² d_j+o(b²),
    d_j=int sigma W_(u_j)-S T E_nu(Re q_j)².                   (4)
The linear term in (3) also vanishes by stationarity of B.

By the Bopp formulas
    W_(Qf)=q² W_f+(1/4) partial_pp W_f,
    W_(Pf)=p² W_f+(1/4) partial_qq W_f.
Since u_1,u_2 are the corresponding imaginary-linear quadrature multiples, sum both terms of (4):
    sum_j int sigma W_(u_j)=2 R-2N.
    sum_j E_nu(Re q_j)²=E_nu|xi-conjugate(z)|²=2.
With J=ST and (1) this gives the exact coefficient
    d_1+d_2=2R-2N-2ST=4(SD-N).                               (5)
At an actual max d_j<=0 separately. Equation (5) is the familiar N>=S D constraint, not a new opposite inequality.

## 2. Arbitrary small complex combinations along translation direction

For t=a+i b, remove the real translation by exact invariance:
    D(-a)(f+t u_j)=f+i b u_j-(a²/2+iab)v_j+O_H(|t|³)
(and use D(-ia) instead for j=2). The last vector corrections are order |t|² in the finite-H norm. For B their first derivative at f is zero by stationarity, so they contribute o(|t|²), including with perturbed base f+i b u_j.

Justification of the last differentiability assertion (needed to avoid assuming Frechet differentiability of L1): H is the L1 norm of A, J the L1 norm of W. At f the two relevant base fields are nonzero almost everywhere. For any base state sequence converging to f in H and any test directions converging in H, coherent amplitude differences divided by the step converge in L1 to their linear fields; polarized Wigner differences do likewise by the bilinear finite-H estimate. Along subsequences the base fields converge almost everywhere. The elementary scalar absolute-value quotient then tends to their usual frozen-sign derivative pointwise, and is bounded in absolute value by the convergent-L1 difference quotient fields. This gives convergence of the integrated derivative by uniform integrability/tightness (all subsequences obey the same limit). Squaring H does not change this property. The finitely many possible second-order directions here are in a bounded finite-dimensional span of v_j plus norm-small remainders, so pass to a convergent subsequence of directions if needed. This proves the o bound uniformly in arg t.

Consequently
    B(f+t u_j)=d_j (Im t)²+o(|t|²)                              (6)
and |B(f+t u_j)|<=C |t|² for *all complex t*: near zero by (6), and away from zero from the unconditional finite-H quadratic bound on both J and H². No regularity of Wigner nodal lines is needed.

## 3. Exact centered Gaussian two-column average

For j=1,2 let L_(j,epsilon) have the genuine unit columns D(+epsilon/2)f and D(-epsilon/2)f (respectively D(+i epsilon/2)f, D(-i epsilon/2)f). Z has independent standard proper complex normal coefficients. This tests the EXACT Gaussian matrix numerator E J(LZ) and the EXACT coherent-pair denominator E T(LZ), not a bound on either. Its independent coefficient sum and difference variables alpha,beta are standard proper complex normals. Hence
    LZ = sqrt(2) [alpha c_epsilon + beta s_epsilon],
    c_epsilon=f+(epsilon²/8)v_j+O_H(epsilon^4),
    s_epsilon=(epsilon/2)u_j+O_H(epsilon³).
By stationarity and the L1 directional-continuity assertion above, for every fixed alpha nonzero and fixed beta,
    B(alpha c_epsilon+beta s_epsilon)
      -B(alpha f+(epsilon/2)beta u_j)=o(epsilon²).
The unconditional finite-H bilinear bounds give a difference divided by epsilon² bounded by C(|alpha|+|beta|)^2 for 0<epsilon<1, so dominated convergence passes this error through the coefficient expectation. The null event alpha=0 is immaterial. Now homogeneity and (6) yield
    lim_(epsilon->0) epsilon^-2 E B(L_(j,epsilon) Z)
       =(d_j/2) E[ |alpha|² (Im(beta/alpha))² ]
       =d_j/4.                                                (7)
To justify this second use of dominated convergence, the all-t bound following (6) gives the integrable majorant C |beta|² for the normalized expression despite the near-zero-alpha exceptional random amplitudes. Conditional on alpha, beta multiplied by its inverse phase is still CN(0,1); its imaginary part has variance 1/2, proving the factor in (7).

Summing (7) over the two physical axes and using (5) gives the rigorous original-ratio obstruction
    lim_(epsilon->0) epsilon^-2
      sum_(j=1,2) E [J(L_(j,epsilon) Z)-S H(L_(j,epsilon)Z)²]
       = SD-N.                                               (8)
Thus at a hypothetical original maximizing f the infinitesimal translation pencil condition gives precisely the known scalar nodal lower requirement N>=SD (and each imaginary quadrature tangent Hessian must be nonpositive). In particular a proof relying only on shrinking physical displacement, even with the full exact Gaussian quadratic form and correlated coherent denominator, cannot reverse that sign at this order. If N>SD the sum in (8) is already strictly negative. If N=SD then d_1=d_2=0 and the entire exact average has zero second-order coefficient; genuinely finite-amplitude or higher-order information remains necessary.

This does not exclude a contradiction from a particular *finite* displacement, nor from a true nodal parity-reflection pair. The nodal contrast theorem is a genuinely new finite-amplitude constraint; the present calculation delineates an obstacle to obtaining its needed reflection selection by arbitrarily local translations. No new counterexample and no global change of S.

