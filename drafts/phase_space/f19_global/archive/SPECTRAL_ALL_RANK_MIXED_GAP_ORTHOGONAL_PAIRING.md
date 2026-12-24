# Spectral mixed-state gap from orthogonal pure-plane rectification
Private root working derivation, 2026-12-24 09:15 Beijing. Original F19 is unchanged: 1 <= S < 1.117420. This result quantifies loss for mixed candidates, not a sharp proof on pure states. It is a root self-check only, pending independent review (agents presently unavailable).

Let rho be any density operator of trace 1, finite T(rho), lambda = ||rho||op, and M=sqrt(T(rho)). Let S be the verified sharp pure-state supremum, T=(integral sqrt Q)^2/(8 pi), J=integral |W|, and F_S=S T-J. Homogeneity and superadditivity of F_S on positive operators follow from pointwise vector Minkowski in the coherent amplitude integral and the triangle inequality for Wigner. F_S >= 0 on positive operators follows from the pure definition and the same inequalities (countable decomposition: the sum of pure T is <= T(rho), Wigner L1 convergence since each J<=S T).

## 1. All-rank spectral pairing gap
For any Hilbert-orthonormal pair e_i,e_j, let eta_ij=(|e_i><e_i|+|e_j><e_j|)/2. The established TWO_PLANE_UNAVOIDABLE_PHYSICAL_RECTIFICATION_AND_CONTACT_CONTRAST.md equations (3),(6) imply
F_S(eta_ij) >= (3-sqrt(3))/12 + S kappa (sqrt(2)-1/2)/4 = c_S,
where kappa=2-pi/2. Indeed the parity compression norm <=1, coherent peak s<=1, and coherent T(eta)>=1 by T superadditivity and T(e)>=1. Then the Haar average F_S is nonnegative. The second term uses M_plane=sqrt(2 T(eta))>=sqrt(2); (M_plane-1/(2s))/s >= sqrt(2)-1/2 follows alternatively from x=1/s>=1 and M_plane>=x from the Rcal>=I/(2s) theorem: f(x)=M_plane x-x^2/2 increases for x<=M_plane, so >=M_plane-1/2.

Every trace-one density admits an explicit positive decomposition into equal orthogonal pairs of total mass p=min(1,2(1-lambda)) and a nonnegative residual.
If lambda>1/2, pair the largest eigenstate with each other eigenstate of weight lambda_j, use pair mass 2 lambda_j. Residual is (2lambda-1)|e_1><e_1|.
If lambda<=1/2, partition the unit circle into disjoint half-open arcs I_i of lengths lambda_i, using a countable partition for infinite rank. Choose x uniformly and let i(x) be its arc index. Then i(x+1/2) differs except null boundary points. The random pair eta_{i(x),i(x+1/2)} has mean rho because each marginal equals lambda_i. This is a countable nonnegative mixture (group identical unordered pairs). Degenerate zero eigenvalues are omitted.
Pairs have finite T since each positive spectral term is dominated by rho. Countable superadditivity gives
 F_S(rho) >= c_S min(1,2(1-lambda)).
Since S>=1, c_S>0.2037, using explicit elementary estimates sqrt(3)<1.732051, sqrt(2)>1.414213, pi<3.141593, the lower rational value exceeds .2037 (exact c_1 approximately 0.2037583875). This forbids an actually mixed optimizer, and gives a scale-linear deficit near a pure state independent of dimension. It does not bound F_S at the pure boundary.

## 2. Separate genuine mixed coherent Gaussian penalty (not added to section 1)
For spectral columns L=sqrt(rho) in the eigenbasis, m(z)=sqrt(<z|rho|z>), s=sup_z m<=sqrt(lambda), R=int m(z)c_z c_z* dmu_H, where c_z is the normalized coherent column, and tr R=M. The resolution of identity yields R>=rho^T/(2s) in the column space. All are positive trace class because M<infinity. For finite rank, the Gaussian chord inequality of MULTIDIRECTION_NONCENTRAL_GAUSSIAN_WIGNER_MATRIX_GATE.md (9) gives E T(LZ)<=T(rho)-(1-pi/4)[M²-tr(R²)]. Since E J(LZ)>=J(rho), obtain
 F_S(rho) >= S(1-pi/4) [ (1-tr rho²)/(4s²) + (M-1/(2s))(1-lambda)/s ].
Indeed write R=A+B with A=rho^T/(2s), B>=0; expand trace-square difference and use tr(AB)<=||A||op tr B, tr(B²)<=(tr B)². The bound extends to infinite rank by spectral truncation (m_N up to m, M_N up to M, s_N up to s, Wigner L1 convergence as above; mass and trace-square factors converge). For the truncated nonunit mass use tr rho_N rather than 1 in the formula until the limit. This bound is separate; one cannot simply sum with section 1 as the chord penalty can overlap.

## 3. Consequence for candidate channels, and limitation
If any physical process produces an actual mixed state with small F_S, then lambda>1/2 whenever F_S<c_S, and 1-lambda<=F_S/(2c_S). This controls proximity in trace norm to the leading pure eigenstate (distance full norm 2(1-lambda)); no claim that F_S must be small along any process. To turn into the F19 theorem would require a genuine connection between such a spectral deficit and the original signed Wigner/Husimi gap of an actual pure maximizer. The currently missing middle-scale comparison is unchanged.


