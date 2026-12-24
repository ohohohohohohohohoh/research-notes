# Pair-resolved fractional Gaussian regularity and unconditional Fisher tilt-moment hierarchy

This strengthens the previous readout-feedback fractional estimate from every exponent p<3/2 to every p<2 for quadratic Gaussian jets, including arbitrary clustered and repeated stellar roots. It then removes the finite metaplectic quadratic-curvature assumption from the mixed fourth-score consequence of a vanishing ordinary-tilt quartic. That quartic is NOT known to vanish. No global endpoint follows.

## 1. Uniform two-root factor estimate

Let F be a nonzero physical Bargmann entire function with exponentially localized coherent amplitude A(z)=e^{-|z|²/2}|F(z)|≤C e^{-κ|z|}. (The latter bound follows from the established exponential H integral and reproducing kernel.) Its zeros, counted with multiplicities, have n(R)=O(R²) by the Hilbert Bargmann growth and Jensen. For any center z, magnetically recenter
\[
F_z(w)=e^{-\bar z w-|z|²/2}F(z+w).
\]
For |w|≤2 its modulus ≤C′e^{-κ|z|}. If r_i,r_j are two members of the zero multiset with |r_i-z|,|r_j-z|≤1, including equal locations if multiplicity is at least two, the rescaled disk of radius two permits division by their two Blaschke factors. Explicitly, for w_i=r_i-z use \(B_i(w)=2(w-w_i)/(4-\bar w_i w)\); its modulus equals one on |w|=2 and |B_i(0)|=|w_i|/2. The analytic quotient \(F_z/(B_i B_j)\) has removable zeros also for coincident roots of multiplicity≥2; the denominator has no poles in the disk. The maximum modulus bound on its boundary is C′e^{-κ|z|}. Thus
\[
 A(z)=|F_z(0)|\le(C′/4)e^{-κ|z|}|z-r_i||z-r_j|.
\tag{1}
\]
The corresponding one-root estimate holds with one factor. These are UNIFORM as root distances shrink or merge and require no root isolation beyond individual finite multiplicities. They are used only off roots in ratios.

## 2. Pair-resolved log derivative and all p<2

On the annulus R≤|z|≤2R with R≥1 choose the finite near-root multiset \(I_R=\{r_i:|r_i|\le4R\}\), including zeros at zero. In the genus-two factorization, split
\[
 \xi=F'/F=P_R(z)+\sum_{i\in I_R}(z-r_i)^{-1}.
\]
The polynomial/exterior analytic term is \(P_R=b+2cz+\sum_{0<|r_i|\le4R}(1/r_i+z/r_i²)+\sum_{|r_i|>4R}z²/[r_i²(z-r_i)]\). A possible finite multiplicity at zero is entirely in the near-root sum. The finite terms and derivatives have at most polynomial size in R using n(4R)=O(R²) and the positive minimum modulus of nonzero roots. For the exterior sum and its derivative use |z-r|≥|r|/2 and the dyadic estimate ∑_{|r|>4R}|r|^{-3}=O(1/R), giving bounds O(R) and O(1). Thus \(|P_R|+|P'_R|\le C(1+R)^C\) uniformly in the annulus, independent of pairwise root separations.

Crucially \(F''/F=\xi'+\xi²\) cancels every *same-index* reciprocal double-pole term. The exact remainder is
\[
F''/F=P_R'+P_R²+2P_R\sum_i\frac1{z-r_i}
+\sum_{i\ne j}\frac{1}{(z-r_i)(z-r_j)}.
\tag{2}
\]
Indices are counted with multiplicity: at a multiple root the surviving different-index terms correctly produce its genuine repeated-root pole. This is why one-nearest-star estimates waste half an exponent and why (1) is needed.

Fix p=1+δ with any \(0<δ<1\). By the finite power inequality \(|\sum_{l=1}^M a_l|^p\le M^{p-1}\sum |a_l|^p\), all term-count and coefficient effects in (2) are bounded by a polynomial in R (there are O(R⁴) terms). For a specific pair, if both distances ≤1, (1) gives
\[
 A(z)|z-r_i|^{-p}|z-r_j|^{-p}
 \le C e^{-κ|z|}|z-r_i|^{-\delta}|z-r_j|^{-\delta}
 \le \tfrac C2 e^{-κ|z|}
 (|z-r_i|^{-2\delta}+|z-r_j|^{-2\delta}).
\]
The unit disk integral of either singular factor is finite uniformly since \(2δ<2\). This includes coincident roots. If exactly one distance is ≤1, use the one-root estimate and bound the other reciprocal by 1; the remaining singularity is distance^{-δ}, integrable. If neither is ≤1, bound by A. The first-order terms are handled by the same one-root estimate. Each per-term annular integral with any polynomial weight and e^{κ'|z|}, κ'<κ, is bounded by a polynomial in R times e^{-(κ-κ')R}, independent of pair separation. Summing polynomially many terms and dyadic annuli (and the bounded central disk with the same argument) gives
\[
\boxed{\int (1+|z|)^j e^{κ'|z|} A(z)
\left(1+|F'/F|+|F''/F|\right)^{1+\delta} dz<\infty
\quad (0<δ<1,\ κ'<κ,\ j<\infty).}
\tag{3}
\]
The use of an annulus-specific split poses no differentiability problem: (2) is a local exact analytic identity on a region with fixed chosen finite multiset. It is applied just to integrals on that annulus. In particular no passage to an infinite pair sum without convergence is involved. Every constant here can depend on F, j, δ, κ′ but not on any pair separation in its zero multiset.

## 3. Uniform fractional modulus regularity on the ordinary-shift family

The actual physical Gaussian path \(U_{e^{\theta_1}}C_{-\theta_2}\) is twice differentiable in a slightly reduced exponential H norm by coherent synthesis (Gaussian atom covariance uniformly nondegenerate and each derivative a bounded degree polynomial times a Gaussian). Its first jets are polynomial multiples of F,F′,F″. Apply the elementary scalar modulus bound
\[
\big||u+v|-|u|-\Re(v\bar u/|u|)\big|\le C_p|v|^p/|u|^{p-1}
\]
for p between 1 and 2, and use (3), together with the actual weighted H Taylor remainder of the state, to prove the H and T Taylor remainders are O(|θ|^{1+δ}) for **all** δ<1. This includes weighted H first-moment remainders with the same power.

These bounds are uniform on \(F_a(z)=F(z+a)\) for |a| sufficiently small: its coherent amplitude, on writing u=z+a, is exactly \(A_{F_a}(z)=A_F(u)e^{a\cdot u-|a|²/2}\). Derivative ratios \(F_a^{(j)}/F_a\) equal the original translated ratios, polynomial weights bounded by a common enlarged polynomial in u. Thus (3) with a slightly smaller κ′ supplies a common constant for all shifted first jets without any Jensen normalization for the shifted entire functions. Their exponentially weighted H norms also uniformly bounded, so the physical metaplectic state second Taylor derivative control is uniform in a. Squaring H to get T does not alter the fractional remainder (linear terms and H itself are locally bounded). This proves
\[
 T(U_\theta F_a)=T(F_a)+D_\theta T(F_a)|_0\cdot\theta
+O(|\theta|^{1+\delta})
\tag{4}
\]
uniformly on a small ball in a, for each δ<1. No existence of finite quadratic K is assumed; indeed repeated-root families can have logarithmically divergent second curvature.

## 4. Actual-contact tilt-score hierarchy without a Gaussian Hessian hypothesis

Center the ν law of an actual global maximizer, let b=∇log A as a real vector, \(W_2(v)=(v_1²-v_2²,2v_1v_2)\) the spin-two map. In spin-normalized strain coordinates (stretch, chirp/2), the exact Gaussian covariance pullback formula gives the derivative
\[
 D_\theta T(F_a)|_0/T(F_a)=-\tfrac12 E_{\nu_a} W_2(b_a).
\]
This holds also for the noncentered tilted state: the determinant-one coordinate change contributes nothing to H itself, and the Hessian term -¼ E_s:D²A integrates to zero. First differentiation and boundary arguments are precisely those of the prior feedback audit; weighted score² moments finite also after tilt by distribution ∆A=A(|b|²−2). In particular exponential tilt in a smaller ball is permitted in all such expectations.

Using u=z+a in \(\nu_a\), it is the law of \(u-a\), where u has density proportional to e^{a·u}ν(u). Its score is \(b_a(z)=b(u)+a\). Weighted integration by parts yields \(E_{\nu,e^{a\cdot u}} b(u)=-a\), because the original density derivative is A b. Expanding the quadratic W_2 at b+a gives
\[
 E_{\nu_a}W_2(b_a)
=\frac{E_\nu[e^{a\cdot z}W_2(b)]}{M_\nu(a)}-W_2(a),
\quad M_\nu(a)=E_\nu e^{a\cdot z}.
\tag{5}
\]
These are real analytic functions of a near zero by exponential moments; in particular all their derivatives exist despite stellar phase zeros. The value at a=0 vanishes by actual squeeze stationarity (also known Fisher isotropy).

Let \(e(a)=ST(F_a)-J(F_a)\ge0\) be the ordinary-shift deficit. Suppose
\[
e(a)=O(|a|^{2m}),\qquad m\ge2\text{ integer}.
\tag{6}
\]
For example m=2 is the actual zero-trace X=0 branch; m=3 follows CONDITIONALLY from Q_4=0 by the previously proved analytic ordinary-tilt gap expansion and nonnegative even-leading-order property. We do not establish either condition at every optimizer.

A real metaplectic feedback θ applied to F_a preserves J exactly. By (4), (5) and global extremality, we must have for every small (a,θ)
\[
0\le e(a)-\frac{S T(F_a)}2
\left[\frac{E[e^{a\cdot z}W_2(b)]}{M_\nu(a)}-W_2(a)\right]\cdot\theta
+O(|\theta|^{1+\delta}).
\tag{7}
\]
Suppose the bracket has a first nonzero homogeneous Taylor term of degree k<m. Some real ray a=s n then has bracket \(s^k b_k+O(s^{k+1})\), \(b_k\ne0\). Choose δ<1 sufficiently close to 1 that \(k/\delta<2m-k\), possible since k<m. Choose \(k/\delta<\alpha<2m-k\), and \(\theta=s^\alpha b_k\), with any fixed positive coefficient if desired. The negative term in (7) is a strictly negative constant times \(s^{\alpha+k}\), while e(a)=O(s^{2m}) and the curvature error O(s^{\alpha(1+\delta)}) are both smaller. This is impossible. We conclude the **unconditional fractional hierarchy at each specified tilt order**
\[
\boxed{
 E_\nu[e^{a\cdot z}W_2(b)]-W_2(a)M_\nu(a)=O(|a|^m)
\quad\text{whenever }e(a)=O(|a|^{2m}).
}
\tag{8}
\]
No finite metaplectic Hessian, root simplicity, zero separation or covariance symmetry is required.

For m=2, (8) gives E W_2(b)=0 and E[z_i W_2(b)]=0, recovering the unconditional centered cubic mixed-Fisher Ward (including trace via ∆ A) already obtained by readout-linear Gaussian feedback. For m=3, expand to second order using centering and E W_2(b)=0:
\[
E_\nu[(a\cdot z)^2 W_2(b)]=2W_2(a)\quad\text{all real }a.
\]
Equivalently \(E|z|²W_2(b)=0,\ E[W_2(b)W_2(z)^T]=4I\), the previous matrices \(d_0=0,A_0=I\). Using the trace-score identity exactly as in the previous addendum gives \(E(z\cdot b)^2=u+6,\ E(z_1 b_2-z_2 b_1)^2=u-2\). These precise fourth mixed-score equalities at hypothetical Q_4=0 now hold **without** any finite K assumption. Higher m yields higher exact spin-tilt moment equalities, with right side generated by the known quadratic W_2(a) and ordinary moment-generating function M.

This finite-order hierarchy does not imply flat tilt orbit or reflection symmetry, does not prove Q_4=0 and does not exclude the actual positive-trace branch. Its value is the rigorous removal of a curvature-integrability gap in conditional higher-order moment arguments.