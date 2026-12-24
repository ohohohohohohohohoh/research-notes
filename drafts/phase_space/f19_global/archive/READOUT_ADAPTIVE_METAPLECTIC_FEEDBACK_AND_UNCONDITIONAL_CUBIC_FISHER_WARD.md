# Readout-adaptive physical metaplectic measurement feedback: unconditional cubic Fisher Ward and sharp spin Schur tests

Working F19 mathematical note. This extends FINITE_ANISOTROPIC_QUADRATURE_MEASUREMENT_AND_ADAPTED_METAPLECTIC_SCHUR.md from a common analyzing window to a genuine outcome-dependent Gaussian unitary. The main new **unconditional** implication for a zero-trace actual global contact is all centered third Fisher moments vanish. The additional sharp quadratic-feedback inequality requires finite metaplectic quadratic curvature. Neither result is claimed to settle S=1.

## 1. Conventions and exact conditional feedback

Physical [Q,P]=i, W_vac(r)=π⁻¹exp(-|r|²), H(f)=∫|A_f(r)| dr/(4π), T=H², J=||W_f||₁. S is the actual all-pure supremum J/T. Let f be an actual maximizer, H-centered, satisfying the already established exponential coherent-amplitude moment and regular-Wigner assumptions. In natural coherent coordinates z=x+iy=r/√2, write ν=A dz/(2πH), where A=exp(-|z|²/2)|F(z)|, F is its entire Bargmann function. For clarity the scalar measurement readout below is called Y, distinct from Im z.

Fix one measuring direction, here physical Q. Let t>0, g_a=exp[-t(Q-a)²/2] f, dμ_t(a)=√(t/π)da. The sign-independent Wigner identity is ∫J(g_a)dμ_t=J_p(t)=||exp(t∂p²/4)W_f||₁. For EACH readout choose any parameter θ=(θ1,θ2), c=exp(2θ1), k=c-t>0, b=θ2, and apply physical Gaussian output unitary U_{√k}C_{-b}. Here U_r f(x)=r^{-1/2} f(x/r), C_b=exp(-ibQ²/2). The corresponding preimage state is f_θ=U_{√c}C_{-b}f. Denote its coherent measure ν_θ.

Set ε=√t and a=Y/ε. The exact conditional formula from the previous completion-of-squares lemma, squared, is
\[
\frac{T(U_{\sqrt k}C_{-b}g_{Y/\sqrt t})}{T(f)}
= e^{-(c/k)Y²}(c/k)^{3/2}\frac{T(f_\theta)}{T(f)}
\left(E_{\nu_\theta}\exp[\sqrt{2ct}\,Yx/k-tx²/k]\right)^2
=:C_t(Y,\theta).
\]
This identity uses physical label Q=√2x in the preimage. For example, the exponent before squaring is -tc/(2k)(Q/√c-a)², giving the displayed exp[-(c/k)Y²]. Hence for ANY measurable bounded feedback θ(Y), k(Y)>0, with finite integral,
\[
J_p(t)/J\le\int_{\mathbb R} C_t(Y,\theta(Y))\,dY/\sqrt\pi,\qquad J=ST.
\tag{1}
\]
The readout measure itself remains unchanged and all output Gaussian operations preserve J outcome by outcome. We use only compactly supported bounded feedback θ(Y)=0 outside |Y|≤R; thus finiteness and measurability follow from the original Gaussian integrals and continuity. Write γ(dY)=π^{-1/2}exp(-Y²)dY.

The baseline θ=0 is exactly
\[
\int C_t(Y,0)dY/\sqrt\pi=(1-t)^{-1}E_{\nu\otimes\nu}e^{-t d/(1-t)},\quad d=(x-x')²/2,\quad E d=m=E_\nu x².
\tag{2}
\]
Its expansion is 1+t(1-m)+t²[1-2m+E d²/2]+O(t³). The frozen sign support of J_p(t) satisfies J_p(t)≥J-tN_p+(t²/32)∫σ∂p⁴ W+o(t²), with N_p=-∫σ∂p²W/4. In particular the baseline gap in (1) is nonnegative. In the zero-trace branch X=N-SD=0, all-direction first-order equality N_p=J(m-1) holds from the previous note; then the nonnegative baseline gap is O(t²), without needing an upper second derivative of the moving Wigner sign.

## 2. A fractional squeeze regularity result with no separated-star or simple-star assumptions

This section supplies the regularity needed even if the metaplectic quadratic curvature is infinite. For every 0<δ<1/2,
\[
T(f_\theta)/T(f)=1+O(|\theta|^{1+\delta})
\tag{3}
\]
near an actual max. Also all polynomially weighted coherent moments, including each first and second moment of ν_θ, are differentiable at zero, with local Lipschitz variation in exponentially weighted coherent total variation.

Here are detailed global estimates. Exponential H integrability implies pointwise A(z)≤C exp(-κ|z|) for some κ>0 by the vacuum reproducing identity, whose modulus kernel is exp(-|z-w|²/2). The Hilbert Bargmann bound |F(z)|≤||f||exp(|z|²/2) gives an entire function of order at most two and finite type. For its zero multiset the count n(R)=O(1+R²) follows from Jensen's formula on centered 2R circles, factoring out a possible zero of finite multiplicity at zero first. Hadamard factorization of genus at most two gives
\[
F(z)=z^m e^{a+bz+c_0z²}\prod_{r\ne0} E_2(z/r),\qquad
E_2(w)=(1-w)e^{w+w²/2}.
\]
It permits using genus two also if the minimal genus is lower, as ∑|r|^{-3}<∞. On the complement of roots, ξ=F'/F=m/z+b+2c_0z+\sum z²/[r²(z-r)]. Let R=max(1,|z|) and d(z)=min(1,dist(z,Z_F)), with d=1 if no roots. For roots |r|≤2R the smallest nonzero modulus is positive, and each summand and its derivative are bounded by C R²(d^{-1}+d^{-2}); there are at most C R² such roots, including multiplicities. For |r|>2R, |z-r|≥|r|/2 and summands bounded by 2R²/|r|³, derivative by C R/|r|³. The dyadic count makes their sum and derivative O(R) and O(1) respectively. Thus, using ξ′+ξ²=F″/F,
\[
|F'/F|+|F''/F|\le C (1+|z|)^8(1+d^{-2}).
\tag{4}
\]
Constants depend on the fixed entire F, not on distances between arbitrarily clustered zeros. This estimate does not assert continuity across zeros.

A simultaneous local bound compensates its reciprocal singularity. For d<1 let r be a nearest zero (any one at a tie), and magnetically recenter F_r(v)=exp(-\bar r v-|r|²/2)F(r+v). This analytic function vanishes at 0 and |F_r(v)|≤C e^{-κ|r|} on |v|≤2, by the pointwise coherent envelope. Cauchy/Schwarz gives |F_r(v)|≤C′e^{-κ|r|}|v| for |v|≤1. Consequently
\[
A(z)\le C′′ e^{-κ|z|}d(z).
\]
For p=1+δ<3/2, the integrand A(z)(1+d^{-2})^p is dominated by C e^{-κ|z|}(1+d^{-(2p-1)}). On d<1, d^{-(2p-1)}≤∑_{|z-r|<1}|z-r|^{-(2p-1)}, as the closest root supplies equality to one summand. Each root disk has finite radial integral uniformly because 2p-1<2, and any polynomial weight times e^{-κ|r|} is summable using n(R)=O(R²). Thus
\[
\int (1+|z|)^j e^{κ'|z|} A(z)
\big(1+|F'/F|+|F''/F|\big)^p\, dz <\infty
\tag{5}
\]
for every fixed j and 0<κ′<κ. Nearby nearly multiple roots require no separation constant: the disk overcount and global polynomial bound already handle them.

For completeness the differentiable Gaussian path is in the weighted H norm. Insert the coherent resolution of f in H_{κ}. For M in a compact neighborhood of identity, a metaplectically transformed coherent atom has Gaussian coherent envelope centered at Mz, with uniformly nondegenerate covariance. Its first and second parameter derivatives are quadratic and quartic polynomial operators on that Gaussian; their H_{κ′} norms are bounded by C(1+|z|)^k exp(κ′|Mz|). For κ′ smaller than κ and parameter neighborhoods sufficiently small these are dominated by C exp(κ|z|). Dominated coherent synthesis gives θ↦f_θ twice differentiable in the weighted H_{κ′} norm. Each first analytic jet consists of polynomial multiples of F,F′,F″ of degree bounded by two. Consequently (5) applies to each jet h_i.

Use the elementary modulus remainder, valid for p∈(1,2) and u≠0,
\[
\big||u+v|-|u|-\Re(v\bar u/|u|)\big|\le C_p |v|^p/|u|^{p-1}.
\]
For |v|≤|u|/2 use the quadratic Taylor bound and p<2, otherwise use ≤2|v|. The actual H-norm path remainder beyond the first jet is O(|θ|²); apply the displayed inequality to the first jet and integrate using (5). The first derivative of T vanishes at a genuine max because J is unchanged by the Gaussian unitary, so T has a minimum. This proves (3). The same estimates with polynomial weights or just the Lipschitz modulus plus dominated first differentiation establish the claimed moment differentiability. No reciprocal quadratic integrability is asserted.

## 3. Exact readout-linear feedback inequality and unconditional zero-trace Ward identity

Let μ'_x∈R² be the gradient at zero of E_{ν_θ} x; H-centering means μ_x(0)=0. All moments below finite by §2. For bounded Y and θ small, the exact conditional cost comparison gives
\[
e^{Y²}\left(C_t(Y,\theta)-C_t(Y,0)\right)
=\left[T(f_\theta)/T(f)-1\right](1+O(t)+O(\sqrt t\,|\theta|))
+2\sqrt{2t}\,Y\,\mu'_x\!\cdot\theta
+o(\sqrt t\,|\theta|)+O(t|\theta|).
\tag{6}
\]
The little-o is uniform when θ→0 and Y remains bounded. To verify the difference estimate carefully, each normalized ν_θ changes by O(|θ|) in exponentially weighted total variation (the H paths and the denominator are locally Lipschitz). Put α_θ=t/k and β_θ=√(2ct)/k. On compact Y, α derivatives O(t), β derivatives O(√t). Expand exp(βYx−αx²)=1+βYx+R_θ; |R_θ|≤Ct(1+|x|⁴)e^{C√t|x|}, and |R_θ−R_0|≤Ct|θ|(1+|x|⁴)e^{C√t|x|} by differentiation and the same elementary exponential remainder. Thus the difference of expectations after its linear moment term is O(t|θ|), not merely an undifferentiated O(t^{3/2}). The mean is zero at θ=0; its new linear term is √(2t)Y μ'_x·θ + o(√t|θ|). Squaring supplies factor 2. The outside label prefactor (c/k)^{3/2} exp[-((c/k)-1)Y²] varies by O(t|θ|), since c/k=1+O(t). This proves (6).

If finite metaplectic curvature is available, T(f_θ)/T=1+θᵀKθ+o(|θ|²), K PSD, choose θ(Y)=√t v(Y) with arbitrary bounded compactly supported real-vector v. By (6) and compact-support dominated expansion, the order-t added coefficient in the integrated right side of (1) is
\[
E_\gamma[v^\mathsf TKv+2\sqrt2 Y\,\mu'_x\cdot v].
\]
For every such v we must have N_p/J-(m-1) at least the negative of this coefficient. Let v(Y) along any null vector of K and multiply by arbitrary fixed constants to show μ'_x∈Ran K. For nonzero finite curvature directions, minimize the quadratic using v=-√2Y K^+μ'_x and truncate |Y|≤R. For each fixed R this is bounded and admissible (take t sufficiently small first). Let R→∞ and EγY²=1/2. This proves the sharper first-order condition
\[
N_p/J-(m-1)\ge(\mu'_x)^\mathsf T K^+\mu'_x .
\tag{7}
\]

More importantly the zero-trace consequence μ'_x=0 is **unconditional** even when K is infinite or nonexistent. Choose δ∈(1/3,1/2) and a number a_*∈(1/(2δ),3/2); e.g. δ=2/5, a_*=7/5. Set θ(Y)=t^{a_*}v(Y), bounded compactly supported. From (3), Gaussian feedback cost T(f_θ)/T−1=O(t^{a_*(1+δ)})=o(t^{a_*+1/2}), and the other O(t|θ|) error in (6) is also smaller. Thus the integrated leading change of right side from baseline is
\[
2\sqrt2\,t^{a_*+1/2} E_\gamma[Y\,\mu'_x\cdot v(Y)]
+o(t^{a_*+1/2}).
\]
If μ'_x≠0, choose v(Y)=-Y μ'_x on |Y|≤1 and zero otherwise. The coefficient is strictly negative. In the zero-trace branch the baseline gap is O(t²), whereas a_*+1/2<2, so (1) is violated for small t. This proves μ'_x=0 in every quadrature direction at every actual zero-trace maximizer. Only exponential coherent localization, the centered first moment, and the actual physical measurement inequality were used.

## 4. Identification of the cubic mixed-score moments

In natural coordinates let b=∇log A=(b_x,b_y), and use its pointwise value off roots. A pullback by a linear canonical path with infinitesimal matrix E changes the Husimi square by -¼ E_s:(∇² A²), where E_s=(E+Eᵀ)/2. This follows from the covariance I/4 of the smoothing Gaussian in natural coordinates and its pullback variation -(E+Eᵀ)/4. Taking the modulus sqrt, the variation of A in the fixed-state coordinates is -¼ E_s:(∇² A+A b bᵀ). These first derivatives and integrations are justified by the weighted H differentiability above. The Hessian of A is locally integrable at every stellar zero (order m_0, derivative scales O(r^{m_0-2})); no distribution delta occurs, as boundary first derivative flux vanishes. Outside roots ∆ A=A(|b|²-2). Weighted polynomial score² integrals are absolutely finite: the same distributional identity, with nonnegative cutoff exhaustion and exponential A, bounds ∫ polynomial |b|² A via moving ∆ onto the cutoff. Therefore the integration-by-parts for first moments is legitimate globally. Coordinate variation of the mean vanishes at centered ν, the Hessian term integrates to zero against a linear label, and the normalization derivative vanishes at the actual metaplectic minimum. For the local θ=(log stretch,b chirp) convention the exact derivative is
\[
\mu'_x=-\tfrac14 E_\nu[x(b_x²-b_y²,\ b_x b_y)] .
\tag{8}
\]
The factor in the shear component comes from the half-off-diagonal entries of E_s.

Switch to spin-normalized coordinates (θ1,θ2/2), so the shear has symmetric off-diagonal ±1 and (8) becomes -¼ E[x(b_x²-b_y²,2b_xb_y)]. For any measured unit vector n (rotating quadrature), define \(\mathcal W(v)=(v_1²-v_2²,2v_1v_2)\) in real Cartesian coordinates. Under rotation, these vectors rotate twice the angle. In fixed spin coordinates put
\[
B=-\tfrac14 E_\nu[\mathcal W(b) z^\mathsf T]
\]
where now z means the real vector (x,y). The measured centroid derivative is Bn, once the spin frame has been rotated back. By §3, X=0 implies B=0. Additionally from the distribution identity moving ∆ onto the centered linear labels, E[z |b|²]=2E z=0. Together these give the genuinely full cubic Fisher Ward
\[
\boxed{E_\nu[z_i b_j b_k]=0\quad\text{for all }i,j,k\in\{1,2\}\quad(X=0).}
\tag{9}
\]
This does NOT imply parity or evenness of ν or f; it enforces six low-order mixed constraints exactly. An equivalent integration-by-parts form is E[z_i ∂_j b_k]=0 because E b_k=0. No symmetry is deduced merely from vanishing moments.

If the finite curvature exists, denote its spin-normalized fixed-frame matrix by L. It is the same spin tensor at every angle: using the polar decomposition of the linear canonical group, the output rotation is an exact symmetry of H; the infinitesimal symmetric traceless strain determined by the two spin coordinates transforms orthogonally under rotations. Higher-order changes of Gaussian coordinates contribute nothing to the quadratic at a stationary minimum. Thus (7) can be averaged over angle. Since E_angle nnᵀ=I/2 and E_angle(N_p/J-(m-1))=X/(2J), it gives
\[
\boxed{ X\ge J\,\operatorname{tr}(L^+ B B^\mathsf T),\qquad
\mathrm{Ran}\,B\subseteq\mathrm{Ran}\,L.}\tag{10}
\]

## 5. Readout-quadratic optimal feedback at zero trace (finite curvature only)

Now assume finite K in the local nonnormalized θ coordinates as above, and X=0. Let v(Y) be even, bounded and compactly supported, and set θ(Y)=t v(Y). Write m'=∇_θ Var_{ν_θ}(x)|₀ from the common-window note. Since μ=0 at origin, the derivative of E x² equals m′. Symmetrize the conditional expression at ±Y (exact, since feedback is even). The squared exponential expectation is the expectation over two iid x,x′ of \(\cosh(\beta_\theta Y (x+x′))\exp[-\alpha_\theta(x²+x′²)]\). Its linear-in-t coefficient is \(-2t m_\theta/c+ 2tY²(m_\theta+\mu_\theta²)/c\) up to O(t²), where α=t/k, β²/2=ct/k². Its difference from θ=0, through order t|θ|, is exactly \(2t(Y²-1)(m'-2m e_1)\cdot\theta\). For the difference of the t² remainder, use a weighted fourth-order cosh Taylor remainder and parameter derivative: all are O(t²|θ|) on bounded Y because ν_θ is Lipschitz in exponentially weighted total variation. In particular no uncontrolled odd t^{3/2} centroid term survives this exact readout symmetrization. The label factor (c/k)^{3/2} e^{-((c/k)-1)Y²} has difference \(-2t(3/2-Y²)e_1\cdot\theta+O(t²|\theta|+t|\theta|²)\). Combined with T(f_θ)/T=1+θᵀKθ+o(|θ|²), the additional order-t² coefficient after integration is
\[
 E_\gamma[v^\mathsf TKv-g(Y)\cdot v],\quad
g(Y)=2(3/2-Y²)e_1-2(Y²-1)(m'-2m e_1).
\]
Let ℓ=2(1-m)e₁+m′ as in the prior note. Then
\[
g(Y)=\ell-2(Y²-1/2)(\ell-e_1),\qquad
E_\gamma g=\ell,\qquad E_\gamma (Y²-1/2)^2=1/2 .
\]
The same compact-support minimization and truncation as §3 prove ℓ and ℓ-e₁ both lie in Ran K: otherwise one can choose an even bounded feedback testing the corresponding nonzero null component and arbitrarily scale it to contradict the fixed finite second-order left bound. In particular e₁∈Ran K. Optimize \(v=\tfrac12 K^+ g\) with bounded-support cutoff, and use the exact compact regular nodal chart lower L_p/16 from the prior note for the moving heat term. The strengthened directional inequality is
\[
\boxed{
J[1-2m+\tfrac12 E d²
-\tfrac14\ell^\mathsf TK^+\ell
-\tfrac12(\ell-e_1)^\mathsf TK^+(\ell-e_1)]
-\tfrac1{32}\int \sigma\partial_p⁴ W
\ \ge\ L_p/16 .
}\tag{11}
\]
Here \(L_p=\int_\Gamma(\partial_p² W)^2/|\nabla W|\,ds\). All comparisons use lower liminf on the left, sufficient by Fatou. The constant common-window feedback misses the second, always nonnegative, Schur penalty.

## 6. Exact spin-average and full positive metaplectic Hessian

Use the fixed spin coordinates and L from §4. In a rotated local spin frame the common ℓ vector is
\[
(3/2-\tfrac14 E x_n²(b_n²-b_{n^\perp}²),
 -\tfrac12 E x_n² b_n b_{n^\perp})
\]
from the score formula in the previous note. Here the shearing derivative accounts for coordinate changes exactly (the shear leaves x_n unchanged). Rotate back to the fixed spin frame, put v_n=\mathcal W(n), and note \(x_n²=(|z|²+v_n\cdot\mathcal W(z))/2\). The resulting ℓ and e₁ become
\[
\ell(n)=A_0 v_n+d_0,\quad
A_0=\tfrac32 I-\tfrac18 E[\mathcal W(b)\mathcal W(z)^\mathsf T],\quad
d_0=-\tfrac18 E[|z|²\mathcal W(b)],\qquad e_1\mapsto v_n.
\]
As (11) forces every v_n∈Ran L, L must be **positive definite**, if finite. (This excludes a flat or rank-one finite squeeze Hessian at a zero-trace contact.) Since E_angle v_n=0 and E_angle v_n v_nᵀ=I/2, exact angular average of improved penalties is
\[
\frac{J}{4}\left\{
3d_0^\mathsf T L^{-1}d_0+
\frac12\operatorname{tr}[
 L^{-1}(A_0 A_0^\mathsf T+2(A_0-I)(A_0-I)^\mathsf T)]
\right\}.
\]
Reusing the prior all-angle identity, with u=E|z|², frozen radial quartic K₂ and \(L_{\rm node}=\int_\Gamma(\Delta W)^2/g\), \(g=|\nabla W|\), yields the exact strengthened necessary inequality
\[
\frac32(K_2-L_{\rm node}/64)+J(u+2)/8+
\frac1{32}\int_\Gamma \det(\nabla²W)/g\,ds
\ge \frac J4\left\{3d_0^\mathsf TL^{-1}d_0+
\frac12\operatorname{tr}\left[L^{-1}
\big(A_0 A_0^\mathsf T+2(A_0-I)(A_0-I)^\mathsf T\big)\right]\right\}.
\tag{12}
\]
The matrix in parentheses equals \(3(A_0-\frac23 I)(A_0-\frac23 I)^T+\frac23I\); thus the right side is in particular at least \(J\,\operatorname{tr}(L^{-1})/12>0\), independently of angular anisotropy. Also \(\operatorname{tr}(L^{-1})\ge4/\operatorname{tr}(L)\). The determinant term is not sign-definite and no bound on the actual L adequate for contradiction has been established.

Vacuum check: in spin-normalized coords L=I/2, m=1, m′=(1,0) in the local convention, ℓ=e₁, A_0=I, d_0=0, u=2. Indeed m′₁=2−1/2−(3−1)/4=1. The directional penalty 1/2 equals the unadapted baseline 1−2+3/2, and readout-quadratic extra penalty vanishes. In (12), the right side is J/2 and the left J(u+2)/8=J/2, since K₂ and nodal terms vanish. This checks the normalization of every feedback gain at coherent equality.

Conclusion: the new true-state feedback family gives unconditional all-direction cubic mixed-Fisher Ward at zero trace, and (10)–(12) under finite metaplectic curvature. The first may restrict future actual maximizer analysis; the second is an enhanced global second-order budget. Neither the six cubic equalities nor the positive spin Hessian implies that f is coherent. A proof excluding all remaining actual S>1 extrema still requires an additional signed geometric or nonlinear comparison.