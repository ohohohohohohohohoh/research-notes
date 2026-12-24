# Independent transported Euler audit and full moving-Hessian quartic tensor

Scope: actual centered ambient \(S>1\) maximizer, and specifically the zero-trace branch \(X=N-SD=0\). These are necessary conditions, not an F19 endpoint proof. We retain both the signed phase and actual moving-node correction; no assumption of a universal positive phase-kernel comparison is made.

## 1. Independent audit of the latest transported-Euler formulas

Use natural coherent Bargmann \(z\), \(\gamma_2=e^{-|z|^2/2}d^2z/(2\pi)\), \(H=\int |F|\gamma_2\), \(J=SH^2\), centered \(\nu=|F|\gamma_2/H\), \(u=E_\nu|z|^2,\ h_4=E_\nu|z|^4,\ c=E_\nu z^2,\ \xi=F'/F\). Define \(L_r=\Re z\xi,\ L_i=\Im z\xi\), number operation \(n=z\partial_z\), complex first support \(\ell(G)=\int G\bar F/|F|\gamma_2\), common transported signed form \(M=M_\sigma\) (linear in first state).

For ordinary translation \(F_a(z)=F(z+a), G_a(z)=G(z+a)\), the residual \(r_a(G)=SH_a\ell_a(G_a)-M_a(G_a,F_a)\) has the exact Gaussian factor representation in FRACTIONAL_TRANSLATION_ZERO_TRACE_NULL_ROW.md. Centering means the first derivatives of \(H_a\) vanish at zero. Gaussian factors contribute \(-2\) for the real Laplacian in \(a\). Therefore
\[
\Delta_a r_0(G)=SH[(u-2)\ell(G)+\ell(|z|^2G)]-M_\sigma(|z|^2 S_{G,F}).
\]
Here the nonholomorphic notation \(\ell(|z|^2G)\) means only the scalar phase-weighted integral; it is not an independent state direction. Integration by parts gives
\[
\ell(|z|^2G)=2\ell(G)+2\ell(nG)-\ell(z\xi G),
\]
because the holomorphic logarithmic derivative of \(\bar F/|F|\) equals \(-\xi/2\), in the punctured plane; local circle boundary terms vanish by the earlier score integrability. The polarized Bopp rule gives
\[
|z|^2 S_{G,F}=S_{zG,zF}+S_{G,F}+S_{nG,F}+S_{G,nF}+S_{G',F'}.
\]
Full Euler plus the already established first signed-null row \(M(G',F')=0\) now yields
\[
\boxed{\Delta_a r_0(G)=SH[(u-1)\ell(G)+\ell(nG)-\ell(z\xi G)]-M(zG,zF)-M(G,nF).}
\]
In particular for \(G=nF\), the first-jet and required Euler derivatives \(nG,G',zG\) are admissible by previously verified exponential and fractional-score budgets. We have \(\ell(nF)=H(u-2)\), \(A_2=\Re M(n^2F,F)=J E L_r^2\) by the rotation Ward identity. Thus
\[
\Re\Delta r_0(nF)=J[(u-1)(u-2)+E L_i^2]-\Re M(znF,zF)-B,\quad B=M(nF,nF).
\]

For Wigner physical \(r\), lab-symbol coordinate \(z=\sqrt2r\) in the signed moment integrals, let \(R_j=\int|\sqrt2r|^j |W_f|\), \(\Lambda_2=\int_\Gamma |r|^2 g\,ds\), \(\Lambda_t=\int_\Gamma(r\cdot t)^2g\,ds\), as in SIGNED_TERMINAL_QUARTIC_RADIUS_SCORE_AND_CREATION_WARD.md. Real number Bopp gives \(2\Re W(nf,f)=(|r|^2-1-\Delta/4)W_f\). Using \(\int\sigma |r|^2\Delta W=4J-2\Lambda_2\),
\[
\Re M(znF,zF)+B=R_4/4-R_2/2-J-A-A_2+\Lambda_2/2,\quad A=J(u-2).
\]
The elementary probability identity \(E|z\xi|^2=h_4-6u+4\) follows by integrating \(\Delta|F|=|F'|^2/|F|\) against \(|z|^2\gamma_2\). At \(X=0\), \(R_2/J=2(u-1)\), and the exact nonnegative quartic tilt slack is
\[
Q_4=2h_4+4u^2+2|c|^2-R_4/J-8R_2/J-8.
\]
Substitution gives the precisely checked radius identity
\[
\boxed{\Re\Delta_a r_0(nF)=J[h_4/2-3u+2-|c|^2/2+Q_4/4]-\Lambda_2/2.}
\]
Thus the correct center for the radius bound below is \(J(h_4-6u+4-|c|^2+Q_4/2)\), **not** \(J(h_4-8u+8-|c|^2+Q_4/2)\).

Similarly, the pure Wirtinger derivative \(\partial_{\bar a}^2\) differentiates the linear exponential twice, each factor \(z/2\), and the Gaussian prefactors make no contribution. The identity \(z^2 S_{G,F}=S_{z^2 G,F}+2 S_{zG,F'}+S_{G,F''}\), Euler and the first null row give exactly
\[
\boxed{\partial_{\bar a}^2 r_0(G)=[SH c\ell(G)-M(G,F'')]/4.}
\]
Conjugate convention would conjugate \(c\) and reverse the corresponding derivative. No \(F''\)-Hessian assumption is needed to state this row.

## 2. Audit of the frozen and moving quadratic costs and K2

For a legitimate real correction \(G\), define the frozen quadratic coefficient
\[
C(G)=S[(\Re\ell(G))^2 +H^2 E_\nu(\Im(G/F))^2]-M(G,G).
\]
The true moving zero-set lower correction is \(\int_\Gamma [2\Re W(G,f)]^2/g\). Thus the real quadratic form
\[
C_m(G)=C(G)-\int_\Gamma [2\Re W(G,f)]^2/g
\]
is nonnegative at an actual maximizer, by compact regular-chart coarea liminf and global \(ST-J\ge0\). It is bilinear after real polarization. We work only with linear spaces of finite weighted Hessian and finite-H directions, where all integrals above are finite by the prior tested domain bounds. No assertion of full Hilbert-space Weyl boundedness or unrestricted density.

At \(G=nF\), \(2\Re W(nf,f)=-\Delta W_f/4\) on the nodes and therefore
\[
C_m(nF)=C-L_{\rm node}/16,\quad C=C(nF)=J[2u-(h_4-u^2)+2E L_i^2]+\Lambda_t.
\]
This agrees with sharp agent's \(C\) after writing \(M(nF,nF)=A_2-\Lambda_t\).

At \(a=\epsilon y\), the exact ordinary translation gap \(e(a)=ST(F_a)-J(F_a)\) is nonnegative, analytic, and \(e(a)=\epsilon^4 e_4(y)+o(\epsilon^4)\). The quartic coefficient is nonnegative. The tilt identity gives
\[
e_4(y)=(J/24)[E(y\cdot(U+V))^4-E(y\cdot(\Omega+G_{\rm Gauss}))^4],
\]
with \(U,V\sim\nu\) iid, \(\Omega\) the centered absolute Wigner lab law and \(G_{\rm Gauss}\) standard planar normal. For unit directions \(\theta\), the angular mean is \(E_\theta e_4(\theta)=JQ_4/64\), due to \(E_\theta(\theta\cdot x)^4=3|x|^4/8\). This uses the full second covariance equality at \(X=0\), so all cubic directional differences also vanish by nonnegative gap for both signs.

Test real correction \(F_a+\epsilon^2 v G_a\). Its signed frozen gap quadratic in \(v\) has leading coefficient \(e_4(y)+v\Re r''_0(G)[y,y]+v^2 C(G)\). Subtract the exact local coarea liminf at all compact regular charts to replace \(C(G)\) by \(C_m(G)\). This is legitimate for the moving base \(F_a\): ordinary translation transports its sign by a spatial shift and positive smooth exponential weight; the compact normal chart and cross derivative integrand vary continuously as \(a\to0\). Exhaustion keeps the lower correction without an unjustified uniform global moving-node limit. Therefore
\[
e_4(y)+v\Re r''_0(G)[y,y]+v^2 C_m(G)\ge0 \quad(\text{all real }v).
\]
In particular \( |\Re r''[y,y]|^2\le4 C_m(G)e_4(y)\). Averaging and Cauchy gives \( |\Re\Delta r_0(G)|\le\sqrt{C_m(G)JQ_4}/2\). With \(G=nF\), the correct radius upper and lower bound is
\[
|\Lambda_2-J(h_4-6u+4-|c|^2+Q_4/2)|\le\sqrt{C_m(nF)JQ_4}.
\]
Using the exact radius formula in SIGNED_TERMINAL_QUARTIC_RADIUS_SCORE_AND_CREATION_WARD.md, substitution and the above identity for \(E|z\xi|^2\) yield
\[
K_2=C/4+JQ_4/32-\Re\Delta r_0(nF)/4,
\]
and hence
\[
K_2-L_{\rm node}/64
\ge [4C_m(nF)+(2\sqrt{C_m(nF)}-\sqrt{JQ_4})^2]/32 .
\]
This is a LOWER bound, not the desired upper contradiction. All factors and signs checked independently. The true full-space moving-mask correction may exceed the local \(L_{\rm node}/64\) lower bound; no equality with the actual \(t^2\) terminal coefficient is assumed.

## 3. All-direction tensor result (strictly stronger than scalar Cauchy)

Form the real Hilbert completion \(\mathscr H\) of any linear admissible correction space in the seminorm \(\|G\|_{\mathscr H}^2=C_m(G)\), quotienting its null space. This may contain \(nF,F',zF\), rotation and other polynomial/first-jet directions insofar as admitted; it is not the physical Hilbert space or the signed analytic compression.

For each real \(y\), the preceding discriminant bounds the real-linear functional \(\Re r''_0(\,\cdot\,)[y,y]\) in the Hilbert norm, so there are Riesz vectors \(b_{ij}=b_{ji}\in\mathscr H\), \(i,j=1,2\), representing its Hessian tensor. The representation for individual entries follows by polarization in \(y\). Thus
\[
b(y,y)=\sum_{i,j}y_i y_j b_{ij},\qquad
\Re r''_0(G)[y,y]=\langle G,b(y,y)\rangle_{\mathscr H},\qquad
\|b(y,y)\|^2\le4e_4(y)
\]
for every \(y\). All norm-null directions satisfy all second residual rows; the tensor is not merely a bound on \(G=nF\).

Let \(d=b_{11}+b_{22}\), \(h=b_{11}-b_{22}\), \(k=b_{12}\). For a circular unit direction,
\[
b(\theta,\theta)=d/2+(h/2)\cos2\theta+k\sin2\theta.
\]
Angular orthogonality and the exact \(E_\theta e_4\) give the sharpened full tensor constraint
\[
\boxed{4\|d\|^2+2\|h\|^2+8\|k\|^2\le JQ_4.}
\]
In particular the scalar radius bound may be sharpened by subtracting both anisotropic penalties inside the \(JQ_4\) square root. Each of these norms is a supremum over all admitted correction directions, not a substitute estimate using optical moments.

There is also an exact nonnegative decomposition of the local-corrected frozen coefficient. Put \(g=nF\) as an element of \(\mathscr H\), and \(Y\) standard complex Gaussian whose two real variances each equal \(1/2\) (the ordinary OU spatial scaling law), independent polar radius and angle. Its squared radius satisfies \(E|Y|^2=1,\ E|Y|^4=2\). Define the pointwise nonnegative quartic \(q(y)=e_4(y)-\|b(y,y)\|^2/4\). Then
\[
\begin{split}
K_2-L_{\rm node}/64
&=E[e_4(Y)-\langle g,b(Y,Y)\rangle/2+\|g\|^2/4]\\
&=E q(Y)+\tfrac14 E\|g-b(Y,Y)\|^2\\
&=\boxed{E q(Y)+\tfrac14\left[
\|g-d/2\|^2+\|d/2\|^2+\|h\|^2/4+\|k\|^2\right].}
\end{split}
\]
The first equality follows from \(Ee_4(Y)=JQ_4/32,\ E b(Y,Y)=d/2,\ \Re\Delta r_0(nF)=\langle g,d\rangle\). The final equality is the Hilbert variance decomposition using the exact radial moments and the two orthogonal angular harmonics. All coefficients are therefore exact. In particular the factor-of-two obstruction in the scalar Schur comparison is structural: it is the variance \(E|Y|^4-(E|Y|^2)^2=1\) of the radial scaling, and remains even if the angular residual has no anisotropy and the quartic discriminant is everywhere tight. Merely allowing additional correction directions cannot remove this nonnegative term or turn it into a negative coefficient.

If this local-corrected coefficient were zero (not established), this identity would force \(g=0\) in the moving Hessian, all \(b_{ij}=0\), and \(e_4\equiv0\). Conversely, all these vanishing conditions indeed set the coefficient to zero. This strengthens the equality characterization without assuming equality of the local coarea and actual full-space rectification coefficient.

## 4. Conditional higher signed derivative rows

If \(Q_4=0\), then the nonnegative homogeneous quartic \(e_4\) vanishes identically. Analytic nonnegative ordinary-translation gap has no odd first nonzero Taylor polynomial, so \(e(a)=O(|a|^6)\). In particular this applies if a separately proved terminal upper gain no larger than 2 forces \(Q_4=0\) via TERMINAL_ZERO_TRACE_QUARTIC_PROFILE_AND_TENSOR_NECESSITY.md. It is not asserted unconditionally.

Use the verified fractional transported-residual upper law \(|r_a(G)|\le C e(a)^{q/(1+q)}\) for tests with fractional integrability exponent \(q>1/2\). Since \(6q/(1+q)>2\), all its second derivatives vanish, even though such a test need not be in the moving-Hessian domain. The holomorphic row in §1 therefore gives
\[
M_\sigma(G,F'')=SH c\ell(G)
\]
for all these tests. The earlier fractional-score theorem admits every polynomial multiple of \(F^{(j)}\) for \(j\le3\) with a suitable \(1/2<q<\min(1,2/j)\). Taking \(G=F\), conjugating and using ambient Euler gives \(\ell(F'')=H\bar c\). Hence \(F''-\bar c F\) is a second weak signed-null jet, alongside \(F'\), and \(M(F'',F'')=J|c|^2\). No \(F''\) reciprocal-quadratic integrability assumption is needed.

More generally, if \(e(a)=O(|a|^{2m})\), the same residual estimate makes all derivatives of orders \(k<2m q/(1+q)\) vanish for a class of tests stable under multiplication by polynomials. Repeated holomorphic Bopp expansion \(z^k S_{G,F}=\sum_j {k\choose j} S_{z^{k-j}G,F^{(j)}}\) then recursively cancels previously established derivative rows against the product of the two Laplace integrals. It gives
\[
M_\sigma(G,F^{(k)})=SH(E_\nu z^k)\ell(G)
\]
for every such \(k\) on the corresponding admitted common domain. This is a conditional signed jet hierarchy, not ambient density of the entire vectors or automatic flatness of the orbit.

## 5. Ancillary independent audits

SIGNED_TERMINAL_QUARTIC_RADIUS_SCORE_AND_CREATION_WARD.md §§2–4: PASS, including u≥32 statement for \(P\le0\), the exact fourth tilt comparison with the 2D normal moments, and the creation-square Hessian sign. Specifically \(L_+=(r^2-1-r\cdot\nabla+\Delta/4)/2\) twice expanded gives
\[
4K_c=M_4+4M_2+2J-2\Lambda_n-\Lambda_2+C_{\rm rad}+\int\sigma\Delta^2W/16.
\]
Here integration of \((r\cdot\nabla)^2W\) gives \(4J-2\Lambda_n\), while \(r\cdot\nabla\Delta W\) gives \(8N-2C_{\rm rad}\). Combining the checked Bopp and spin identities yields exactly the negative \(\Lambda_2\) on the right of Eq. (8), hence a lower bound on radial flux, not the desired upper. The scalar high-u audit: \(P>0\) forces \(2u<v<(8/3)u\), \(ab/u<1.036-1/u\), \(c/u>.935\), \(\delta<6.811u\), \(|p|<.248u\), \(k/v>.687\), \(C_{xy}<1.389u\). The trace lower bound \(1.5u-3.108+.719(u-2.072)>2u+2\) holds for u≥32 with margin >0.4 at 32. We verified all numerical constants in weakening directions.

SIGNED_ANALYTIC_COMPRESSION_CREATION_WARD_SPECTRAL_PENALTY.md: PASS. The bounded pair compression has centered spectral interval [-1,1/2] via \(\pm J(g)\) and the large-\(cF+qF\) normalized modulus expansion. Gaussian creation IBP sign is exact: the nodal derivative \(\partial_z\sigma=2\delta(S)S(F',F)\), and \(S(zF,F)=-\overline{S(F',F)}\) on zeros, so the signed boundary pairing is precisely \(-4L(h,zF)\). The derivative functional \(E q'\) remains bounded: \(q|F|=h\bar F/|F|\) has root-boundary error \(O(r^{\mathrm{ord}(h)+1})\), while \(q\xi\in L^1\) by the weighted L2 norms and \(h'\) has finite H. Its representing vector \(d=(z-\mathrm{Proj}_{\mathcal A}\bar\xi)/2\) is correct. The Schur resolvent test subtracts \(\int(1-\lambda)\) from \(\int(1-\lambda)^2/(1-2\lambda)\); their difference is \(\lambda+\lambda^2/(1-2\lambda)\), yielding exactly the spectral penalty and the two-jet bound claimed. No extension to arbitrary Weyl symbols is asserted.

## Remaining precise gap

These deductions do not force \(Q_4=0\) or the moving Hessian norm \(C_m(nF)=0\). They show exactly why a scalar or full-tensor Schur lower bound cannot by itself produce the opposite sign needed in the terminal argument. The actual signed Euler rows impose more than these positivity conditions; a new comparison from those rows, from the actual full-space moving-mask excess beyond the compact coarea lower bound, or from another legitimate operator identity is still necessary. No new global F19 sharp constant or strict physical counterexample follows.