# Exact stellar-count characterization of finite indicator type at a global F19 maximum

Private research note. This is a necessary condition at a genuine ambient maximizer of the one-mode Wigner–Husimi quotient; it is not a proof of the conjectured constant 1 and is not asserted to hold for arbitrary physical states.

## Statement

Use the physical phase-space chart \(z=x+ip\), with the orientation chosen so the coherent amplitude satisfies \(|A_f(z)|=e^{-|z|^2/4}|F(z)|\). Count all Bargmann zeros with multiplicity: \(n_f(R)=\#\{\zeta:F(\zeta)=0,\ |\zeta|\le R\}\). If a nonzero pure state attains the global F19 supremum, then
\[
 F\text{ has finite exponential type}\quad\Longleftrightarrow\quad n_f(R)=O(1+R).
\]
This includes all possible quadratic zero-free prefactors, even the critical Gaussian one. Thus in the other branch, where an open arc of quadratures has super-vacuum tilted growth, the upper linear stellar density must be infinite. The assertion is NOT that the lower linear density is infinite or that high root density is impossible. The reverse implication is false without maximality (e.g. squeezed vacuum, with no zeros).

Inputs already established for such maximizers:
1. Uniform quadrature lower bound \(\log \langle e^{hX_e}\rangle\ge h^2/4-C(1+h)\), every direction \(e\) and \(h\ge0\), for \(\|f\|_2=1\).
2. \(\int e^{c|z|}|A_f(z)|\,d^2z<\infty\) for some \(c>0\). This gives a pointwise exponentially decreasing amplitude envelope: Gaussian coherent reproduction and \(|A(z)|\le C\int e^{-|z-w|^2/4}|A(w)|d^2w\) prove \(|A(z)|\le C_c e^{-c|z|}\).
3. Exact Gaussian-smoothed holomorphic expression in any quadrature direction:
\[
 e^{L_e(R)-R^2/4}=\mathrm{const}_f\int_{\mathbb C} e^{-|u|^2/2}|F(Re+u)|^2\,d^2u.
\]
Only a fixed harmless positive normalization constant is involved. These are the uniform estimates from ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md and EXACT_INDICATOR_SUPPORT_AND_CRITICAL_TRANSFER_AUDIT.md. They are needed on the actual state, not on a hypothetical state obtained after arbitrary squeezing.

## 1. Canonical product and a symmetrization that does not require a limiting reciprocal-root sum

The physical Fock pointwise bound implies entire order at most two. With \(n(R)=O(1+R)\) the nonzero roots obey \(\sum |\zeta|^{-2}<\infty\). Hadamard factorization, absorbing the convergent genus-two quadratic corrections into the zero-free factor if needed, gives
\[
 F(z)=e^{b z^2}P(z),\qquad P(z)=z^{m_0}e^{az+c_0}\prod_{\zeta\ne0}(1-z/\zeta)e^{z/\zeta}.
\]
The canonical product obeys \(\log^+ M_P(R)=O(R\log(2+R))\); a direct estimate is given below. In particular it has minimal quadratic type. Its symmetrization \(Q(z)=P(z)P(-z)\) is genuinely of **finite exponential type**, even if \(P\) itself is not:
\[
 Q(z)=(-1)^{m_0}z^{2m_0}e^{2c_0}\prod_{\zeta\ne0}(1-z^2/\zeta^2).
\]
Indeed \(\sum\log(1+R^2/|\zeta|^2)=O(1+R)\) by Stieltjes integration by parts using \(n_*(t)\le C t\) (for all \(t>0\) after changing \(C\), since the nonzero roots have a positive minimum modulus), and \(2R^2\int_0^\infty dt/(t^2+R^2)=\pi R\).

## 2. Exclusion of every nonzero quadratic prefactor

If \(|b|\ge 1/4\), rotate the complex line so that \(b z^2=|b| t^2\) along \(z=t e^{i\theta}\), \(t\) real. The physical exponential envelope gives
\[
 |P(t e^{i\theta})|\le C\exp\{-(|b|-1/4)t^2-c|t|\}.
\]
Consequently the nonzero finite-exponential-type function \(q(v)=Q(e^{i\theta}v)\) would decay exponentially on the entire real line. This is impossible: its Fourier transform is analytic in a strip by exponential decay and supported in a compact interval by the elementary \(L^2\) Paley–Wiener theorem. Alternatively, given a type upper bound \(T\) and any \(0<c'<c\), quadrant Phragmén–Lindelöf gives \(|q(x+iy)|\le C\exp(-c'|x|+(T+1)|y|)\), since the bound holds on the two boundary axes in each quadrant and the order is less than two. Shifting the Fourier integral vertically then proves it vanishes for \(|s|>T+1\), and strip analyticity finishes. This also treats \(|b|>1/4\) directly without assuming it impossible by Fock growth.

If \(0<|b|<1/4\), rotate instead to the decaying axis: \(b(Re+u)^2\) has real part \(-|b|[(R+u_x)^2-u_y^2]\). Choose \(\delta>0\) with \(\delta<2|b|\) and \(2|b|+\delta<1/2\). The bound \(|P(v)|^2\le C_\delta e^{\delta|v|^2}\) gives
\[
 \int e^{-|u|^2/2}|F(Re+u)|^2d^2u
 \ \le C_\delta \int e^{-u_x^2/2-(2|b|-\delta)(R+u_x)^2}
                      e^{-(1/2-2|b|-\delta)u_y^2}d^2u
 \ \le C'_\delta e^{-c'R^2}.
\]
This contradicts the uniform vacuum lower estimate, which permits at most a linear negative log cost. This part alone works under the weaker assumption \(\log^+ M_P(R)=o(R^2)\), without a linear stellar count. No conclusion is made at critical \(|b|=1/4\) under that weaker growth assumption alone.

## 3. The uniform all-angle lower bound controls the missing first reciprocal moment

It remains to rule out \(b=0\) with a genus-one product of infinite type. Fix \(R\) large and define
\[
 B_R=a+\sum_{0<|\zeta|\le4R}\zeta^{-1}.
\]
Then \(|B_R|\le C\log(2+R)\), while uniformly for \(|z|\le2R\),
\[
 \log |P(z)|\le C R+\mathrm{Re}(zB_R).
\]
In fact near-root non-exponential factors contribute at most \(\sum_{|\zeta|\le4R}\log(1+2R/|\zeta|)=O(R)\), by the same counting bound and integration by parts on \([0,4R]\). The far logarithms satisfy \(\log|E_1(z/\zeta)|\le C R^2/|\zeta|^2\), hence contribute \(O(R)\) by dyadic summation. The finite polynomial and scalar cost \(O(\log R)\). This also proves the global \(O(R\log R)\) bound used above.

Take a unit complex direction \(e_R\) with \(\mathrm{Re}(e_R B_R)=-|B_R|\). On \(|u|\le R\) the Gaussian-smoothed log integral is bounded above by
\[
 2CR-2R|B_R|+\log\int e^{-|u|^2/2+2\mathrm{Re}(uB_R)}d^2u
 =2CR-2R|B_R|+2|B_R|^2+O(1).
\]
The rest \(|u|>R\) costs \(O(e^{-cR^2})\), since \(|Re_R+u|\le2|u|\) and \(\log^+ M_P(t)=O(t\log(2+t))\). The preceding log bound is never smaller than \(-O(R\log R)\), so the remainder can be absorbed with an additive constant in its log upper bound. By inputs 1 and 3 the total log smoothing is at least \(-C'(R+1)\) uniformly at this moving direction. Thus \(2R|B_R|\le C''R+2|B_R|^2\), forcing \(|B_R|=O(1)\), as the a priori bound is logarithmic. Returning to the global canonical-product inequality yields \(\log M_F(R)\le C(1+R)\), as claimed. Conversely finite exponential type implies \(n(R)=O(1+R)\) by Jensen, after dividing by the finite zero at the origin.

## Scope

For a qualifying actual maximizer the now-established finite-type branch also has the existing exact no-slack support-function envelope and complete regular growth, so \(n(R)/R\) actually converges to the indicator perimeter divided by \(2\pi\) in the indicated physical chart. Thus the exact remaining zero-count alternatives are a finite nonnegative *limit*, versus an infinite *limsup*. No claim of endpoint constant 1, uniform sharpness, or priority.