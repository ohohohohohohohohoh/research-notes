# Self-Fourier amplitudes: exact physical-window moment test and sharp-order obstruction

24 Dec 2026. F19 all-state inverse-target work. Status: a theorem about a relaxation of the exact diagonal problem, **not** a proof of S=1, a better bound on S, or a physical F19 counterexample. The all-window Moyal block diagonalization was known in the project (EXACT_ALTERNATING_LANDAU_WINDOW_SIGNED_KERNEL.md). The results here use it for a scalar physical-range test, the approximate-moment obstruction, and a quantitative comparison.

## 1. Conventions and exact test

Let dm(z)=d^2 z/pi, D(z)=exp(z a^* - conjugate(z) a), Pi=(-1)^N, and use the physicist's inner product (linear on the right). Write C_(g,f)(z)=<f|D(z)|g>, so C_(0,f), where 0 denotes the vacuum ket, is a holomorphic Bargmann amplitude times exp(-|z|^2/2). Conjugating the coefficients of f only changes the choice of holomorphic chart. Set H(h)=(1/2) int |h| dm, M(h)=int |h|^2 dm. Define
    U h(z)=(1/2) int exp(i Im(z conjugate(v))) h(v) dm(v),
    w_h(m)=int exp(2i Im(m conjugate(b))) h(m+b) conjugate(h(m-b)) dm(b),
    J(h)=2 int |w_h| dm.
These are physical F19 norms for the vacuum window. U is the unitary symplectic Fourier involution. In the Weyl (weak/distributional) sense (1/2)int D(v) dm(v)=Pi: in the position realization integrate the momentum modulation to delta at the reflected position (on smooth test functions); equivalently its Fock elements vanish off-diagonal by rotations and on the diagonal equal (1/2)int_0^infty exp(-x/2)L_n(x)dx=(-1)^n by the Laguerre generating function. Conjugate this identity by D(z/2) to get U C_(g,f)=C_(Pi g,f).

By Weyl-Plancherel/Moyal every self-Fourier h=Uh in L2(dm) has a unique orthogonal expansion h=sum_(n even) C_(|n>,f_n), with sum||f_n||^2=M. Indeed the number-state matrix coefficients are an orthonormal basis (unitary Fourier transform in the midpoint variable of a Hilbert-Schmidt position kernel; change from two position variables to midpoint/difference has unit Jacobian). In particular the unused odd windows vanish. Set rho=sum |f_n><f_n|, positive trace class of trace M.

Then w_h(m)=Tr[rho D(m) Pi D(-m)]. To see the diagonalization at fixed m write f_m=D(-m)f. D(m+b)=exp(-i Im(m conjugate(b)))D(m)D(b); both phases in the pair cancel. Polarization leaves
    <f_m| [int D(b)|j><k|D(b) dm(b)] |g_m>.
Insert Pi^2=1 and use the weak Weyl twirl int D(b) X D(-b) dm(b)=Tr(X)I on the finite-rank X=|j><k|Pi. Thus the bracket is <k|Pi|j> Pi. All j are even, so only equal reference levels survive with sign +. Extend the finite sum by Moyal/Cauchy-Schwarz (the pointwise error in the relative integral is bounded by the product of ordinary L2 norms, uniformly in m; rho converges in trace norm). In particular w_h is the parity Wigner symbol of an actual positive rho, though |h|^2 need not be its actual Husimi density Q_rho(z)=<D(z)0|rho|D(z)0>. Whenever integrable, 2 int w_h dm=M, by the normalized Wigner marginal identity. No claim that rho is pure in this enlarged space.

**Moment identity.** On finite moments, with the possibility of +infinity in the *sum* expression,
    int |z|^2 |h|^2 dm = Tr((N+1)rho) + sum_(n even) n ||f_n||^2.
Here Tr((N+1)rho)=int |z|^2 Q_rho(z) dm: integrate monomials of the vacuum coherent transform using radial orthogonality. For the first identity apply [a,D(z)]=zD(z) to get
    z C_(|n>,f) = C_(|n>,a^* f) - sqrt(n) C_(|n-1>,f).
The two right groups over all even n have disjoint reference parity and each is orthogonal in its reference index. Parseval gives the sum exactly. The maximal-domain assertion also follows coefficientwise by testing against the oscillator core (finite Fock products, Schwartz in z): each even output coefficient of z h is that of a^* f_n and each odd output coefficient is that of -sqrt(n) f_n, with negative indices omitted. If the resulting squared coefficients are summable the distribution z h is L2; conversely an L2 z h has those coefficients. No subtraction of infinite moments is required for the finite statement.

Thus Delta=int |z|^2 (|h|^2-Q_rho) dm=sum n||f_n||^2>=0. Delta=0 iff only the vacuum window survives. In particular, on the finite-moment self-Fourier class, just *one exact scalar moment equality* recovers a true vacuum-window amplitude and a rank <=1 rho. This does not provide new slack for actual physical states (all have Delta=0). For h_0=C_(|0>,f_0) and r=h-h_0, ||r||_2^2<=Delta/2, sharp with only the second reference window. This is an exact range test in the amplitude formulation, not a claim that an arbitrary function is made physical by testing one moment without the self-Fourier hypothesis.

## 2. Positive approximate theorem

If B4=int |z|^4 |r(z)|^2 dm(z)<infinity, then
    |H(h)-H(h_0)| <= H(r) <= (B4 Delta/2)^(1/4),
    |J(h)-J(h_0)| <= 2 H(r)^2 <= sqrt(2 B4 Delta).
Indeed split the radius at R. Cauchy gives 2H(r)<=R||r||_2 + sqrt(B4)/R since the dm measure of the disk is R^2 and int_outside |z|^-4 dm=R^-2. Optimize R; zero cases follow by continuity. The orthogonal reference decomposition gives w_h=w_(h0)+w_r, exactly without cross terms. Also 2 int |w_r| dm <= (1/2)(int|r| dm)^2=2H(r)^2 by absolute values and the real Jacobian 4 of (m,b) to (m+b,m-b). These estimates control deviations **from the comparison physical state**; they cannot settle its F19 ratio. B4 is the stated residual moment, not a claimed bound by Delta.

## 3. Strict approximate-moment obstruction

For a real epsilon>0 small let
    h_base=C_(0,0)-epsilon C_(2,2)
           = exp(-x/2)[1-epsilon L_2(x)],  x=|z|^2,
    k_v=C_(|4>,D(v)|1>),   h=h_base+d k_v,    d>=0.
Coefficients -epsilon,d are real, so there is no scalar conjugation ambiguity. k_v is a translate/modulate of k_0, hence L=H(k_v)=H(k_0)>0 is independent of v; |k_0|=exp(-x/2) x^(3/2)|4-x|/sqrt(24), in all weighted L1 and L2 classes. These are self-Fourier amplitudes with
    M=1+epsilon^2+d^2,    Delta=2epsilon^2+4d^2,
    rho=|0><0|+epsilon^2 |2><2| + d^2 D(v)|1><1|D(-v).
M and Delta do not depend on displacement. All moments finite for each construction.

Since h_00>0, dominated differentiation by |C_(2,2)| gives H(h_base)=1-epsilon+o(epsilon): the linear coefficient is -(1/2)int C_(2,2)dm=-1 by U/self-Fourier at zero. Fix d_-=epsilon/(2L), d_+=2epsilon/L. At d_- the triangle bound gives H(h)^2<M for small epsilon, uniformly in v. For each fixed epsilon, uniformly d in [d_-,d_+] as |v| tends to infinity,
    H(h)=H(h_base)+d L+o_v(1).
Indeed overlap error is bounded by int min(|h_base(z)|,d_+|k_0(z-v)|) dm, which tends to zero by compact truncation (magnetic modulation irrelevant). Thus for large v the sign reverses at d_+.

In this example the exact reduced parity symbol is
    w_h(m)=e^(-2|m|^2)[1+epsilon^2 L_2(4|m|^2)]
            + d^2 e^(-2|m-v|^2)[4|m-v|^2-1].
At epsilon<1 the first term is positive because L_2>=-1. Choose |v| so large that w_h(v)<-d_-^2/2 simultaneously throughout the interval; positivity of rho never prevented Wigner negativity. This is an open negative patch, and J(h)>M. Choose d in [d_-,d_+] at a zero of H(h)^2-M (continuity). Then J>H^2=M. One can even ensure M<H^2<J by moving to the positive side of a zero at the boundary of the open set H^2>M, using continuity and strict negativity throughout. These inequalities persist under normalization by sqrt(M).

The example may **additionally obey the coherent point bound** sup|h|<=sqrt(M). Here is a proof, not an assumption. Where L_2(x)>=0, boundedness by 1 of each displacement matrix coefficient and their opposite signs give |h_base|<=max(1,epsilon)=1. Where L_2(x)<0, x>=2-sqrt(2). On [2-sqrt(2),1], |L_2(x)|<=1/2, so exp(-x)(1+L_2(x)^2)<1 by exp(2-sqrt(2))>1.25. On x>=1 (restricted to L_2<0), exp(-x)(1+L_2^2)<=2/e<1. Cauchy thus gives strict sup|h_base|<sqrt(1+epsilon^2), with positive margin for fixed epsilon. Both functions vanish at infinity, so sup|h|<=max(sup|h_base|,d_+ sup|k_0|)+o_v(1) uniformly in d, by separation. Choose epsilon small and v large as above. This extra bound is not needed for the obstruction.

Quantified: choose v(epsilon) large enough that the foregoing L1 overlaps are o(epsilon^2) both for h amplitudes at all admissible d and for the two separated Wigner profiles. At the crossing d=epsilon/L+o(epsilon), by expanding H(h)=sqrt(M)=1+O(epsilon^2). Then
    J-M = d^2 [J_1-1]+o(epsilon^2),   J_1=4 exp(-1/2)-1.
To verify the last constant, integrate the single-photon symbol with density dt, t=2|m|^2, giving J_1=int_0^infty exp(-t)|2t-1|dt. Therefore the ratio (J-H^2)/Delta tends at the crossing to
    (4 exp(-1/2)-2)/(2 L^2+4) >0.
In particular an error o(Delta) in J<=H^2+error for this general relaxation fails, even restricted to H^2>=M. No numerical estimate is required. The upper bound in Section 2 is a different statement, not sharp here.

## Interpretation

Even exact self-duality, Hilbert normalization, |h|<=sqrt(M), H^2>=M, a positive reconstructed single-mode density, and an arbitrarily small *positive* moment mismatch do not imply endpoint 1. The counterexample uses nonzero even reference levels; its |h| is **not** the Husimi amplitude of its reconstructed Wigner state. This is a false shortcut, not a counterexample to F19. Exact Delta=0 restores the Wigner/Husimi pair but alone gives no estimate on its sign-changing nodal flux.