# Exact fourth tilt contact retains one signed second-jet diagonal after the zero-trace Ward rows

Private continuation of SIGNED_ANALYTIC_COMPRESSION_CREATION_WARD_SPECTRAL_PENALTY.md. This is an all-rank, optimizer-conditional identity, not the sharp endpoint. It works even when the second and third analytic quotients fail to be in the quadratic reciprocal-Husimi space. It identifies what is NOT determined by the first-jet spectral penalty.

## 1. Fractional extension of the two signed rows

Assume the actual ambient maximizer \(f\), centered in \(\nu=|F|\Gamma_2/H\), has \(N-SD=0\). Then the true ordinary Bargmann-translation gap \(e(a)=S H(F(\cdot+a))^2-J(F(\cdot+a))\) is real analytic near zero with \(e(a)=O(|a|^4)\), by the common-tilt covariance identity and nonnegativity. FRACTIONAL_TRANSLATION_ZERO_TRACE_NULL_ROW.md proves that for every legitimate fractional-budget test \(h\) with a reciprocal-amplitude exponent \(q>1/3\), the common-translation Euler residual is \(o(|a|)\). In particular, differentiating its exact Laplace representation gives the complex coordinate pair
\[
 \int z\,\sigma S(h,F)\,d\Gamma_2 = ST E_\nu[z h/F],\qquad
 \int \bar z\,\sigma S(h,F)\,d\Gamma_2 = ST E_\nu[\bar z h/F].
\]
These need only fractional integrability and common exponential tails; the first-order differentiation is of the Laplace integrals, not of moving singular nodal charts.

Use the two polarized normal ordering identities
\(S(zh,F)=zS(h,F)-S(h,F')\) and
\(S(h,zF)=\bar z S(h,F)-S(h',F)\). Ordinary ambient Euler on \(zh\) and \(h'\) now gives the exact signed rows **on these larger fractional test spaces**:
\[
  M_\sigma(h,F')=0,\qquad
  M_\sigma(h,zF)/(ST)=E_\nu[\bar z\, h/F-h'/F].                    \tag{1}
\]
The second equality introduces no potentially non-integrable score products. For quadratic-budget tests with legitimate IBP it is exactly \(E_\nu (h/F)'\), the creation row already proved. We shall use (1) directly for the larger fractional-domain tests. The known fractional-score theorem ensures this domain contains each polynomial multiple of \(F^{(k)}\) for \(k\le5\), using \(1/3<q<\min(1,2/k)\) (with the usual harmless k=0 convention). In particular it contains the third jet below irrespective of root multiplicities. All first derivatives and weighted exponentials of the test states exist by optimizer localization.

## 2. Exact quartic coefficient on the sign-stable quadrature curve

Fix a complex unit vector \(u\) and let \(t\) be real and sufficiently small. Consider the actual nonunitary quadrature perturbation
\[
 h(t,z)=e^{t u z}F(z+t\bar u),\quad h_n(z)=\left.\partial_t^n h(t,z)\right|_{0},\quad q_n=h_n/F.
\]
It is the sign-stable curve: \(S_{h(t)}(z)=e^{2t\operatorname{Re}(uz)-t^2}S_F(z)\) by exact normal ordering, so \(J(h(t))=M_\sigma(h(t),h(t))\) with NO missing sign-motion term. The vector Taylor expansion in \(H\) is justified on a small neighborhood by the established exponential coherent-amplitude moments and the coherent synthesis formula, or directly along the legitimate local translated/tilted analytic curves. Each jet is a finite sum of polynomial times derivatives of F. In particular \(h_1=u zF+\bar u F'\) and \(h_2=u^2 z^2F+2zF'+\bar u^2 F''\).

Let \(X=\operatorname{Re}(uz)\), \(m_j=E_\nu X^j\), \(L_\nu(s)=E_\nu e^{sX}\). The exact positive norm identity is
\[
 H(h(t))^2/T=e^{-3t^2}L_\nu(2t)^2.
\]
Indeed shift \(w=z+t\bar u\) in the Gaussian integral for \(H\). Its fourth Taylor coefficient (ordinary coefficient of \(t^4\), not derivative) is
\[
 A_4=4m_2^2+\tfrac43 m_4-12m_2+\tfrac92.
\]
The ratio gap on this curve has zero constant, linear, quadratic and cubic terms when \(N-SD=0\): this is the exact ordinary translation/tilt covariance gap, with multiplication by harmless positive factors from the changed total H. Therefore its fourth coefficient must be nonnegative.

The polarized signed kernel gives the exact fourth coefficient of \(J(h(t))/(ST)\):
\[
 \tfrac1{12}\Re E_\nu q_4+
 \tfrac13\Re \frac{M_\sigma(h_3,h_1)}{ST}+
 \tfrac14\frac{M_\sigma(h_2,h_2)}{ST}.
\]
The combinatorial denominator factors are \(2/(0!4!)\), \(2/(1!3!)\), and \(1/(2!2!)\); the first row uses Euler on the fourth actual direction. By (1),
\[
 \frac{M_\sigma(h_3,h_1)}{ST}
 =\bar u E_\nu[\bar z q_3-h'_3/F]
 = E_\nu[2X q_3-q_4-3q_2].
\]
To check the latter algebra, differentiate \(\partial_t h=(u z+\bar u\partial_z)h-t h\), so \(h_4=u z h_3+\bar u h'_3-3h_2\).

Combining the exact coefficients with nonnegativity of the actual gap yields
\[
 \boxed{
 \frac{M_\sigma(h_2,h_2)}{ST}
 \ \le\ 4A_4+\Re E_\nu q_4+4\Re E_\nu q_2-\tfrac83\Re E_\nu(X q_3).
 }                                                               \tag{2}
\]
This is a continuous family of constraints in the actual quadrature angle \(u\). Every term except the indicated second-jet signed diagonal is expressed using the original Bargmann geometry, ordinary positive \(\nu\), and the elementary amplitude moments. No regularity at high-multiplicity roots of \(F\) is imposed; \(h_n\) is a legitimate entire state and all displayed linear pairings are finite.

For comparison, in the physical \(u=1\), \(h_2=(2Q^2-1)f\). Thus with physical \(w=W_f\),
\[
 W_{h_2}=(2q^2-1)^2 w+(2q^2+1)\partial_p^2 w+\tfrac14\partial_p^4 w.
\]
Both sides follow by multiplying the left and right Bopp operators \(2(q\pm i\partial_p/2)^2-1\). The sign integral of the second term includes genuine radius-weighted nodal flux; the final term retains the signed fourth derivative. Neither can be replaced by unsigned pair moments. This explicitly connects the unknown diagonal to the earlier missing higher-order signed heat data.

## 3. What has and has not propagated

The two first-jet rows and the fractional transport thus fix every fourth-order SIGNED off-diagonal coefficient on this sign-stable tilt. They do not fix \(M_\sigma(h_2,h_2)\). A lower bound on this actual second-jet signed diagonal conflicting with (2) for even one angle would eliminate the zero-trace branch. Such a lower bound has not been shown.

It is especially important that the operator \(K\) spectral penalty for \(\xi\) concerns the quadratic test Hilbert space, not these higher signed vectors indiscriminately. If \(F\) has a double root, then \(q_2\) generally behaves as \(1/(z-b)^2\) there, so \(|q_2|^2 d\nu\) has a logarithmically divergent local integral. Even when it belongs to that Hilbert space, the basic bound \(K\ge-I\) on centered tests does not produce the required sharp lower comparison. Differentiating the zero first-jet rows along a nonunitary tilt is not legal as a new zero-row identity: the nearby tilted state has only positive deficit, and its residual is merely \(O(|a|^{4q/(1+q)})\). The missing signed second-jet comparison, not another restatement of the first-variation condition, is now the precise higher-order obstacle. The separate strict trace branch \(\Delta>0\) is also still unresolved.