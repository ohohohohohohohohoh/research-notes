# Multi-direction finite-amplitude Gaussian matrix gate for original F19

Private F19 note, 2026-12-24. Exact actual changing-sign finite-amplitude test for an attained maximum, plus a deterministic sufficient test for a physical strict counterexample in a specified finite trial space. No endpoint proof, violation, or improvement of the verified global bound is claimed. Distinct from the one-direction phase-circle pencil; no division by stellar zeros.

## 1. Noncentral Gaussian matrix integral

Use physical r=(q,p), [Q,P]=i, R_r=D(r) Pi D(r)* displaced parity, w_f=<f,R_r f>=pi W_f, J=integral |w_f| dr/pi, H=integral |A_f| dmu_H, dmu_H=dr/(4pi)=d²z/(2pi). Coherent amplitudes linear in the state. Take arbitrary finite-H vectors h_1,...,h_d as columns of L, and standard proper complex Gaussian Z~CN(0,I_d) with density pi^-d exp(-||Z||²), complex variance ONE. Set psi=f+sqrt(t)LZ, t>0. A general PSD covariance is incorporated in L via a matrix square root. Homogeneity obviates random state normalization.

At each r, set u=w_f, B=L*R_r L Hermitian, b=L*R_r f. The exact random Wigner value is
    Y=u+2 sqrt(t) Re(Z*b)+t Z* B Z.
Its characteristic function on real s is
    phi(s)=exp[isu-s²t b*(I-istB)^(-1)b]/det(I-istB).                 (1)
Diagonalize B and complete the independent proper complex Gaussian integrations: each quadratic coefficient has real part one. This gives exactly (1), not a determinant square root. The ordinary scalar |y|=(2/pi) int_0^inf (1-cos(sy)) ds/s² gives
    E J(psi)=(2/pi²) int dr int_0^inf [1-Re phi_r(s)] ds/s².           (2)
Tonelli applies (nonnegative); all expressions are finite from finite-H polarized Wigner bounds and the finite Gaussian coefficient moments. This evaluates actual interference and every sign crossing, not a local Hessian surrogate.

Take sigma=sign(w_f), arbitrary in [-1,1] at zero, and define
    G_t=int [E|Y|-sigma(u+t tr B)] dr/pi >=0.
This is exactly E J(psi)-J(f)-t int sigma tr B dr/pi, the whole finite moving-sign gain.

## 2. Coherent correlation and a sharp-leading-order finite penalty

Put p=|A_f|, Q=sum_j |A_{h_j}|², m=sqrt(p²+tQ), M_t=int m dmu_H. At points m>0 define d_z=A_f(z)/m_z, c_z=sqrt(t) conj((A_{h_j}(z))_j)/m_z as a column, X_z=|d_z+c_z* Z|². Then E X_z=1. Set C_z=c_z c_z*, b_z=d_z c_z (not the Wigner b). Exact identity:
    E H(psi)²=M_t²-(1/2) int int m_z m_y E(sqrt(X_z)-sqrt(X_y))² dmu_H(z)dmu_H(y).     (3)
This is simply expansion using E X_z=E X_y=1. Terms where m=0 have weight zero.

For a fully exact integral use the joint Laplace transform at s,v>=0. Write D=s C_z+v C_y, e=s b_z+v b_y. Completing the Gaussian square gives
    L_zy(s,v)=exp[-s|d_z|²-v|d_y|²+e*(I+D)^(-1)e]/det(I+D).
Then E sqrt(X_z X_y) equals
    (1/(4pi)) int_0^inf int_0^inf [1-L_zy(s,0)-L_zy(0,v)+L_zy(s,v)] ds dv/(sv)^(3/2).   (4)
The bracket is the expectation of (1-exp(-sX_z))(1-exp(-vX_y)), nonnegative. This is the elementary square-root Laplace representation; Tonelli and triangle on H suffice for integrability.

A simpler explicit lower bound on the penalty needs no Gaussian integral. At each pair z,y set
    A=C_z-C_y, beta=b_z-b_y,
    V=2||beta||²+tr(A²),
    U=2V+4Re[(b_z+b_y)*A beta]+2 beta*(C_z+C_y)beta+2 tr[(C_z+C_y)A²].
Let D0=X_z-X_y. Then V=E D0² and U=E[(X_z+X_y)D0²]. Verification: write D0=ell_beta+Q_A with ell_beta=2Re Z*beta, Q_A=Z*A Z-tr A, orthogonal with variances 2||beta||² and tr A². Multiplication by X_z=1+ell_bz+Q_Cz adds exactly the nonzero proper Gaussian Wick terms 2 E ell_bz ell_beta Q_A=4Re b_z*A beta, E Q_Cz ell_beta²=2 beta*C_z beta, E Q_Cz Q_A²=2tr C_z A². Odd-degree terms vanish. These formulas follow directly by pairing each complex Gaussian Z with its conjugate (or the second and third determinant moments); add the y expression.

Cauchy applied to the expectation of (sqrt X_z-sqrt X_y)(sqrt X_z+sqrt X_y)D0=D0², with (sqrt X_z+sqrt X_y)²<=2(X_z+X_y), yields
    E(sqrt X_z-sqrt X_y)² >= V²/(2U).
Use zero quotient if V=0 (then also U=0), while U>0 if V>0. Consequently
    E H(psi)² <= M_t²-P_t,
    P_t=(1/4) int int m_z m_y V²/U dmu_H(z)dmu_H(y).                  (5)
No inverse original stellar amplitude occurs at finite amplitude. For a universal dimensional check, ||b_z||<=1/2, 0<=C_z<=I; bound E[X_z D0²] <= (5+sqrt3)V/2 by the maximal eigenvalue (3+sqrt3)/2 of [[1,1/sqrt2],[1/sqrt2,2]] in variables sqrt2||beta||, sqrt(tr A²) for the extra terms. Thus U<=(5+sqrt3)V, but the actual ratio (5) can be appreciably tighter.

## 3. Finite contact gate and explicit joint Q/P directions

At any actual maximum f with J(f)=S T and T=H², the all-state bound at its sharp S applied to each random pure state gives
    G_t <= S(M_t²-T-P_t) - t int sigma tr B dr/pi.                  (6)
The exact (3) or (4) can instead strengthen (6). Every finite column list, covariance and nonzero t must pass. This retains the joint covariance BEFORE rectifying Wigner or taking coherent correlation; unlike a separate one-direction Hessian it includes all finite-t interactions.

In particular choose h_1=Qf,h_2=Pf, or the centered quadratures. All Wigner matrix rows need only w and its first two real derivatives:
    b=(q w-i w_p/2, p w+i w_q/2)^T,
    B_11=q² w+w_pp/4, B_22=p² w+w_qq/4,
    B_12=q p w-w_qp/4-i(w+q w_q+p w_p)/2,
    B_21=conj B_12.                                                (7)
For W(g,h) linear in g, the Bopp operators on the first input are q+i d_p/2, p-i d_q/2; on the second they are the conjugate differential operators. Apply the latter i and former j to w to get B_ij=<h_i,R_r h_j>. The derivative of p or q gives the extra w in B_12. Coherent columns in the holomorphic chart are the Bargmann symbols (zF+F')/sqrt2 and (F'-zF)/(i sqrt2), times the usual Gaussian. The same construction for higher polynomial quadrature directions uses repeated Bopp operations; at actual hypothetical supercritical optimizers the known exponential localization makes these finite-H.

Check small amplitude: suppose Q/p integrable and put q_j=A_{h_j}/A_f off zeros, nu=p dmu_H/H. M_t² has derivative H int Q/p by dominated convergence using (m-p)/t <= Q/(2p). At fixed pairs off zeros, V/t -> 2 sum_j|q_j(z)-q_j(y)|², U/V -> 2 when that leading coefficient is nonzero (otherwise retain only nonnegative liminf). Fatou gives liminf P_t/t >= H²/2 sum_j Var_nu(q_j). Therefore (5) reproduces the SHARP leading coherent Hessian cost (H/2) int Q/p +(1/2)sum_j |ell_f(h_j)|², ell_f=H E_nu q_j, while remaining finite and meaningful even if the reciprocal integral is infinite. For vacuum directions |1>,|2> this coefficient is 1+2=3, and frozen signed Wigner trace cost is 2: angular orthogonality gives ell=0 and E_Gamma2 |z^n/sqrt(n!)|²=2^n. This fixes normalization.

## 4. Compact centered Gaussian ensemble: a sufficient strict-counterexample gate

Take f=0, t=1 (no extremizer assumption). Now m=sqrt Q, c_z is a unit vector where m>0. Define
    Rcal=int m_z c_z c_z* dmu_H(z), tr Rcal=M.
For gamma=|c_z*c_y|², the centered proper correlated Gaussian gives
    E |c_z*Z| |c_y*Z| = (pi/4) sum_{k>=0} [(-1/2)_k]^2 gamma^k/(k!)²
                     <= pi/4+(1-pi/4)gamma.                        (8)
Proof: for gamma<1 the joint density of the squared moduli x,y is (1-gamma)^(-1) exp[-(x+y)/(1-gamma)] I0(2sqrt(gamma xy)/(1-gamma)), from angular integration of the complex Gaussian. Integrating sqrt(xy) termwise in the positive I0 series gives (pi/4)(1-gamma)^2 2F1(3/2,3/2;1;gamma), equal to the series in (8) by the Euler hypergeometric transformation (alternatively verify the power-series differential equation). The coefficients are nonnegative; value at zero is pi/4 and the limit at one is one by coupling the two Gaussian coordinates as Z1 and sqrt(gamma) Z1+sqrt(1-gamma) Z2, with L2 continuity. The linear chord then follows by gamma^k<=gamma for every k>=1. Consequently
    E H(LZ)² <= (pi/4) M²+(1-pi/4) tr Rcal².                        (9)
This retains a strict penalty relative to M² whenever the columns are not all proportional: if Rcal had rank one, the analytic coherent amplitude column functions would all be proportional.

For d=2 the Wigner numerator is ALSO elementary without Fourier inversion. Given the 2x2 Hermitian B, a=tr B,e=det B, define
    F(B)=|a|                                     if e>=0,
         (a²-2e)/sqrt(a²-4e)                      if e<0.
Diagonalization yields Z* B Z equal in law to two eigenvalues times independent unit exponentials. For opposite signs, subtract twice the expectation of their minimum from the sum of absolute means, giving the displayed ratio. Same-sign and zero-eigenvalue cases give |a|. Thus necessary at ANY sharp global S:
    int F(B(r)) dr/pi <= S[(pi/4)M²+(1-pi/4)tr Rcal²].              (10)
This is a direct, computable physical trial-space test with elementary finite matrices, actual Wigner numerator and explicit coherent cost. If a specified two-column pure-state ensemble certifies the strict REVERSE of (10) at S=1, some vector in that two-dimensional span must violate original F19 (by its positive average excess). This is a sufficient physical strict-counterexample certificate, NOT an auxiliary surrogate violation, though a particular combination must then be recovered by sampling/optimization. Exact coherent two-point series or Laplace (4) can further tighten (10).

At a regular Wigner zero r0 of a hypothetical normalized optimizer f, taking the two columns f and R_r0 f gives symmetry-related actual optimizers, Hilbert orthogonal at the addressed zero. Their parity compression at r0 has exactly eigenvalues +1,-1. The formula correctly includes nonzero rectified Wigner mass there despite both original diagonal Wigner values vanishing; it retains actual cross terms throughout the plane.

## Remaining comparison

No proof yet forces (6) to fail at every hypothetical S>1 optimizer, and no physical certified reverse of (10) at S=1 has been found. The positive-semidefinite local Hessian compatibility barriers remain, so a successful use of this new gate must exploit nonzero finite t, coupled covariance, or particular trial spans. This is a finite analytical matrix/integral criterion with no root division and exact actual-sign numerator, not a new upper bound or complete endpoint proof.
