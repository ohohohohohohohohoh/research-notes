# Exact finite-amplitude quadrature measurement with adapted metaplectic output: directional Schur condition

Working F19 theorem. This is a new physical finite-family comparison, available for all finite-H pure inputs without any assumption about remote tangents or finite polynomial cutoffs. At an actual zero-trace optimizer it gives a sharper directional quartic constraint with a two-parameter Gaussian-window Schur penalty (conditional on finite metaplectic quadratic curvature). It does NOT prove the endpoint or yield a strict violation; the signed fourth derivative and normal-motion comparison remain open.

## 1. Exact family of genuine filtered pure states and their averaged Wigner norm

Use physical [Q,P]=i, \(W_0(r)=\pi^{-1}e^{-|r|^2}\), \(r=(q,p)\), \(H(f)=\int|\langle r|f\rangle|dr/(4\pi),\ T=H^2\). Let \(U_b\) for b>0 be position stretch, \((U_b f)(x)=b^{-1/2}f(x/b)\). Let \(C_\gamma=e^{-i\gamma Q²/2}\) denote a real quadratic phase. All such Gaussian unitaries preserve J.

For measurement strength \(t>0\) and readout a∈R define
\[
g_a(x)=e^{-t(x-a)^2/2} f(x),\qquad d\mu_t(a)=\sqrt{t/\pi}\,da .
\]
This is the usual unnormalized continuous quadrature-measurement instrument; \(\int\|g_a\|²d\mu_t(a)=\|f\|²\), because the positive multiplication-square weight integrates to one at every x. In the defining Wigner integral the filter pair contributes \(e^{-t(q-a)^2}e^{-t y²}\), so exactly
\[
W_{g_a}(q,p)=e^{-t(q-a)^2}(e^{t\partial_p^2/4} W_f)(q,p).
\]
Indeed the Fourier kernel is \(e^{-2ipy}\) and \(\partial_p²\) multiplies by \(-4y²\). This is an actual positive-quadrature filter, not a sign-changing formal Wigner perturbation. The sign is independent of the outcome a. Integrating the absolute Wigner norm over readouts gives the **exact**, not Jensen-relaxed, identity
\[
\int J(g_a)d\mu_t(a)=J_p(t):=\|e^{t\partial_p²/4}W_f\|_1 .          \tag{1}
\]
The same J holds after any independently chosen Gaussian unitary on each output. Formulas first valid for Schwartz and extend to finite-H inputs by the established polarized Wigner L1 continuity, or directly through the Fourier multiplier in the genuine Wigner transform and the Gaussian envelope below.

## 2. Exact averaged H² after an arbitrary common chirped Gaussian window choice

Parametrize the analyzing squeezed/chirped window for g_a by
\[
\phi^{k,b}_{q,p}(x)=(k/\pi)^{1/4}
\exp[-(k+i b)(x-q)^2/2+i p(x-q/2)],\quad k>0,\ b\in\mathbb R.
\]
This is the Weyl-translated normalized vacuum \(C_b U_{1/\sqrt{k}}0\). Its H analysis equals \(H(U_{\sqrt{k}}C_{-b}g_a)\) by physical displacement covariance and determinant-one change of coherent labels. Thus choosing k,b is precisely a legitimate uniform Gaussian output unitary, without changing (1).

Put \(c=k+t\). Multiplying the conjugate window by the measurement filter gives real quadratic completion
\[
k(x-q)^2+t(x-a)^2=c(x-q')^2+\frac{kt}{c}(q-a)^2,\quad q'=(kq+t a)/c .
\]
The imaginary chirp expands about q' and changes the momentum label by \(p'=p+b(q-q')\) (the sign follows by expanding \(+ib(x-q)^2/2-ipx\) in the bra). Constant phases disappear in modulus. Therefore
\[
|\langle\phi^{k,b}_{q,p},g_a\rangle|
=(k/c)^{1/4}e^{-\frac{kt}{2c}(q-a)^2}
 |\langle\phi^{c,b}_{q',p'},f\rangle|.
\]
The real label Jacobian is \(dq\,dp=(c/k)dq'\,dp'\), since the added p shift is linear only in q. In the analysis at preimage window \((c,b)\) put
\[
f_{c,b}=U_{\sqrt c}C_{-b} f
\]
and let Q,P be its ordinary physical coherent labels. The position rescaling is \(Q=\sqrt c\,q'\) (the shear does not change q), and area is unchanged. Hence (no approximations)
\[
H(U_{\sqrt k}C_{-b}g_a)
=(c/k)^{3/4}\int |A_{f_{c,b}}(Q,P)|
 e^{-\frac{tc}{2k}(Q/\sqrt c-a)^2}\frac{dQ dP}{4\pi}.
\]
Squeezed analysis of finite-H f is finite: insert the coherent-state identity and use the absolute Gaussian overlap kernel between fixed squeezed and vacuum windows, of finite L1 independently of its displacement; this gives continuity in H under each fixed metaplectic analysis and under bounded parameter sets. Thus the formula proves finite H of every filtered output, not just formal state symbols.

Squaring the preceding positive integral and using the actual common a readout gives
\[
\boxed{\int H(U_{\sqrt k}C_{-b}g_a)^2\,d\mu_t(a)
=\Big(1+\frac tk\Big)T(f_{c,b})
 E_{\nu_{c,b}\otimes\nu_{c,b}}e^{-\frac tk\, (Q-Q')^2/4},}       \tag{2}
\]
where \(\nu_{c,b}=|A_{f_{c,b}}|\,dQdP/(4\pi H(f_{c,b}))\). The Gaussian integration in a contributes \(\sqrt{k/c}\) multiplying \((c/k)^{3/2}\), and its separation exponent \(tc/(4k)(Q/\sqrt c-Q'/\sqrt c)^2=t(Q-Q')^2/(4k)\) gives the displayed exact constants. Neither the measurement nor the window choice depends on Wigner signs.

Therefore for every t>0,k>0,b∈R, and after arbitrary rotation of the quadrature axes,
\[
\boxed{J_p(t)\le S(1+t/k)\,T(f_{k+t,b})\, E e^{-(t/k)d},\quad d=(Q-Q')^2/4.}      \tag{3}
\]
This is an explicit finite-amplitude test field available at every actual contact. It may be optimized over k,b rather than Taylor expanded; no note claims that its minimum is always at a particular finite parameter.

**Coherent sharp calibration.** For vacuum \(g_a\) is a scalar Gaussian with width \((1+t)^{-1/2}\) and center \(ta/(1+t)\). At \(k=1+t,b=0\) its output \(U_{\sqrt k}g_a\) is a scalar coherent vector for every a. Then every conditional \(J=T=\|g_a\|²\) and both exact averages (1),(2) equal one. Hence (3) has equality on vacuum for the sharp candidate S=1; the opposite choice \(k=1-t\) instead uses the original preimage window and is not vacuum-exact at finite t. A displaced coherent input has the same property after the corresponding covariant displacement of the readout.

## 3. Contact directional first trace condition without any second squeeze hypothesis

Assume a real actual full ambient maximizer f, use H-centering and its established exponential coherent-amplitude localization, regular changing Wigner nodes, and Fisher squeeze isotropy. Define the physical directional nodal flux
\[
N_p=-\tfrac14\int\sigma\partial_p² W_f
=\tfrac12\int_\Gamma g\,n_p² ds,\qquad g=|\nabla W_f|.
\]
By the Kato distributional sign identity and decay, this is nonnegative. At small t, \(J_p(t)=J-tN_p+o(t)\), because the heat semigroup is L1 differentiable and the Wigner zero set is null; differentiation of the absolute value is justified by the L1 first variation. Choose \(k=1-t,b=0\) for t<1 so preimage f is unchanged. In natural label z=x+iy (\(q=\sqrt2x\)), write \(m=\mathrm{Var}_\nu(x)=E d\). Expansion of (3) then gives
\[
N_p\ge J(m-1).
\]
The rotated orthogonal test gives the analogous q flux, and their sum is exactly \(N\ge J(E|z|²-2)=SD\). If X=N−SD=0, equality holds in **every** directional first-order inequality, by pairing each with its perpendicular direction. Thus the second-order analysis below genuinely applies to the remaining zero-trace contact; no unjustified assumption X=0 at all maxima.

## 4. Two-parameter second-order adaptive Schur penalty and its regularity domain

Use preimage parameters \(\theta=(\theta_1,\theta_2)=(\frac12\log c,b)\), so \(f_\theta=U_{e^{\theta_1}} C_{-\theta_2} f\). Since all such unitaries preserve J, at an actual global maximum T has a global minimum at θ=0. Its first derivative vanishes. For the second-order statement assume the finite genuine two-parameter expansion
\[
T(f_\theta)/T=1+\theta^{T}K\theta+o(|\theta|²),\qquad K\succeq0 .       \tag{4}
\]
This is a conditional regularity assumption; no assertion that every optimizer has such finite second curvature. One sufficient domain is finite reciprocal quadratic norm of both Gaussian-unitary first jets at f. The two paths are \(C²\) in H for exponentially localized f: their generators and compositions are quadratic polynomial operators in Q,P, and coherent synthesis bounds the corresponding polynomially weighted amplitude integrals, uniformly on compact Gaussian parameters. Let their first Taylor increment be \(h_1\theta_1+h_2\theta_2\), with second increment finite H. If each \(B_f(h_i)=\int |A_{h_i}|²/|A_f|\) is finite, the ordinary pointwise modulus quadratic remainder is dominated by \(C|\theta|² (|A_{h_1}|+|A_{h_2}|)^2/|A_f|\). Away from the null root set the exact second modulus derivative is the squared imaginary relative increment times |A_f|; dominated convergence plus linear first support for the second increment gives the finite expansion (4), without differentiating across a stellar zero. In particular phase zeros are not silently treated as smooth. At double or clustered roots a generator such as \(F''\) can have nonfinite reciprocal quadratic norm; the unconditional finite comparison (3) and its first derivative remain valid then.

The directional variance \(m(\theta)=\mathrm{Var}_{\nu_\theta}x\) is first differentiable under the existing established exponential weighted H continuity (no reciprocal quadratic assumption needed). At centered optimizer, write \(b_x,b_y\) for the two real score components \(\nabla\log\nu\), and \(m'_i=\partial_{\theta_i}m(0)\). Fisher isotropy gives \(E b_x²=E b_y²=1,\ E b_x b_y=0\). Explicitly
\[
m'_1=2m-\frac12-\frac14 E_\nu[x²(b_x²-b_y²)],\qquad
m'_2=-\frac14 E_\nu[x² b_x b_y].                             \tag{5}
\]
Here the phase \(C_{-\theta_2}=e^{+i\theta_2 Q²/2}\) shifts momentum by \(+\theta_2 q\), fixing the sign of the second derivative. To verify (5), in natural coordinates pull the Husimi square under the associated linear canonical map back to the fixed state; varying the Gaussian window covariance gives, for generator E and its symmetric part \(E_s\), the amplitude derivative \(-\tfrac14 E_s:(\nabla² A+A bb^T)\). This follows directly from the Gaussian covariance derivative on \(A²\), whose smoothing covariance is I/4 in natural units. The squeeze generator is E=diag(1,−1), and the chirp generator is E=[[0,0],[1,0]], \(E_s\) having off-diagonal halves. Reintroducing the coordinate x gives 2m for the first and zero for the second. Move the Hessian derivatives onto x²: contractions yield 2 for squeeze and 0 for chirp. The score mean anisotropic and shear pieces vanish by Fisher isotropy. This proves (5). Root boundary terms vanish distributionally because \(A\) has finite-order zeros, and the weighted score-square moments with x² are finite from \(\Delta A=A(|b|²-2)\) and smooth cutoff exhaustion; only previously justified first derivatives are used here.

In (3) choose \(\theta=t v\), any fixed real v∈R². Then \(c=e^{2tv_1}\), \(k=c-t>0\) for small enough t, \(b=t v_2\), and
\[
r=t/k=t+(1-2v_1)t²+O(t³).
\]
The Taylor expansion of the exact right side divided by J at contact is
\[
1+t(1-m)+t²\left[1-2m+\tfrac12 E d²-\ell\cdot v+v^T K v\right]+o(t²),
\quad \ell=2(1-m)e_1+\nabla m .
\]
This follows by \(E_{\nu_\theta} e^{-rd}=1-rm(\theta)+r² E d²/2+o(t²)\) and (4). The third-order remainder of the exponential transform is uniform on small θ by directed polynomial moments of coherent amplitudes of the nearby metaplectic states; these are supplied by the known exponential localization and Gaussian analysis continuity. In particular \(\ell_1=3/2-\frac14 E x²(b_x²-b_y²)\), \(\ell_2=-\frac14 E x² b_x b_y\).

On the left, define the actual normal heat-motion integral
\[
L_p=\int_\Gamma (\partial_p² W_f)^2/g\,ds .
\]
A compact regular nodal chart uses \(W_f\) as normal coordinate. The local comparison \(w_t=w+(t/4)\partial_p²w+O(t²)\), and the exact scalar integral
\(\int(|y+d|-\operatorname{sign}(y)(y+d))dy=d²\),
give a global lower-liminf of the sign rectification at least \(L_p/16\) in the t² coefficient, by nonnegative exhaustion. The signed frozen support Taylor gives additionally \(\int\sigma\partial_p⁴ w/32\) by the heat generator. The known spin-two and number Hess node budgets ensure this particular Hessian-direction integral finite at actual optimizers; even if not assumed, a finite right t² coefficient would force its finiteness by Fatou. Thus
\[
\liminf_{t\to0}\frac{J_p(t)-J+tN_p}{t²}
\ge \frac1{32}\int\sigma\partial_p⁴w+\frac{L_p}{16}.
\]
In the **zero-trace branch** X=0, the first-order coefficients of both sides of (3) agree for every direction. The displayed second-order comparison holds for *every v*, so \(\ell\) must lie in the range of K; otherwise components in the kernel let the right coefficient become arbitrarily negative while the left is fixed. Minimize the finite quadratic in v. The sharp two-parameter directional condition is
\[
\boxed{J\left[1-2m+\tfrac12 E d²-\tfrac14\ell^T K^+\ell\right]
-\tfrac1{32}\int\sigma\partial_p⁴ w\ \ge\ L_p/16.}                  \tag{6}
\]
This includes the case K singular with \(\ell\in\operatorname{Ran} K\), via the Moore–Penrose inverse. Restricting to v2=0 gives the previous single-squeeze improvement \(J[(1-m)+m'_1/2]^2/K_{11}\) when \(K_{11}>0\). Both Gaussian parameters are legitimate finite-amplitude choices in (3), not freely chosen signed coefficients. In the absence of finite (4), the case v=0 still gives a non-adapted directional inequality with no Schur gain.

**Exact vacuum calibration of the penalty.** In vacuum \(m=1,\ E d²=3\). The amplitude scores are \(b_x=-x,b_y=-y\) with independent standard real Gaussians, so \(\ell=(1,0)\). The linear canonical matrix of \(f_\theta\) is diag(e^\theta1,e^-\theta1) followed by shear \(\theta_2\), and squeeze magnitude \(r²=\theta_1²+\theta_2²/4+o(|\theta|²)\). Since \(T=\cosh r\) for a squeezed normalized vacuum, \(K=\mathrm{diag}(1/2,1/8)\). Thus the Schur penalty is precisely 1/2, equal to the unadapted baseline \(1-2+3/2=1/2\); signed derivative and moving-node terms vanish. This reproduces the exact finite-amplitude vacuum equality of §2 and checks every factor.

## 5. Angular relation to the existing scalar quartic budget

This comparison also retains the actual geometric directional cost. Let d_iso=|U−V|²/4 in natural labels as in the previously audited OU identity, u=E|z|², and \(K_2\) the scalar frozen OU coefficient there. For any chosen quadrature directional rotation, write \(D_\theta^{\rm fr}=J[1-2m+\tfrac12 E d²]-(1/32)\int\sigma\partial_p⁴w\) before the Schur penalty. Angular averaging over all unoriented directions gives at X=0
\[
E_\theta D_\theta^{\rm fr}=\tfrac32 K_2+J(u+2)/8 .
\]
Indeed \(E_\theta m=u/2,\ E_\theta E d²=(3/2)E d_{\rm iso}²\) by the planar fourth directional moment 3/8; \(E_\theta\partial_p⁴=(3/8)\Delta²\); subtract \(3N/8=3J(u-2)/8\) from the scalar K2 formula. Similarly, for the actual symmetric real Hessian matrix \(\mathcal W=\nabla²w\) at a node,
\(E_\theta (e_\theta^T\mathcal W e_\theta)^2=(3/8)(\Delta w)^2-(1/2)\det\mathcal W\). Hence
\[
E_\theta L_p/16 =3 L_{\rm node}/128-\tfrac1{32}\int_\Gamma\det(\nabla²w)/g\,ds .
\]
All integrals finite in the stated actual spin/number Hessian budget. Combining with (6) gives the additional exact angular necessary condition
\[
\tfrac32(K_2-L_{\rm node}/64)+J(u+2)/8+
\tfrac1{32}\int_\Gamma\det(\nabla²w)/g\,ds
\ \ge\ \tfrac J4 E_\theta[\ell_\theta^T K_\theta^+\ell_\theta].
\]
The determinant term at regular nodes is \(-\kappa\,\Delta w-(\kappa²+b_{\rm tan}²)g\) in the curvature/log-slope convention of the prior nodal note. It is not sign-definite; neither this relation nor (6) is an unconditional upper contradiction. It retains positive geometry and the actual metaplectic curvature and may be used jointly with other signed Euler restrictions.

The precise missing step remains a proof that some actual S>1 maximizer must violate the finite inequality (3) or the directional second inequality (6) (or a different legitimate directional comparison). This is a complete physical anisotropic family with exact window normalization and vacuum-sharp choice, not an assertion of such a violation.