# Dense all-direction super-vacuum states of order exactly one and arbitrarily slow infinite type

Private F19 note. An obstruction to deriving finite exponential type from oscillator regularity, absence of tempered remote tangents, or even almost-linear negative-area control. Not an extremum, not a numerical result, and not a counterexample to F19. Companion to LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md.

## Theorem

For ANY prescribed nondecreasing \(\omega:[1,\infty)\to[1,\infty)\) tending to infinity, there exists one fixed explicit-series Bargmann tail \(E\) such that the affine family of all states \(F=E+P\), \(P\) an arbitrary polynomial, is dense in the coherent-amplitude \(H\) norm. Each member has all the following properties simultaneously:

- Entire oscillator vector: \(e^{t\widehat N}f\) exists in \(H\) for all real \(t\), and its analytic-vector radius is infinite. The Bargmann entire function has order exactly one but **infinite exponential type**. Its \(\log M(CR)=O_C(R\omega(R))\) for every fixed \(C\).
- All directional quadrature exponential moments are finite; \((L_e(h)-h^2/4)/h\to+\infty\) uniformly in direction. Yet \(L_e(h)-h^2/4=O(h\omega(h))\) uniformly. Thus there is no positive uniform lower rate of excess growth beyond linear coming from all-angle super-vacuum alone.
- No scalar-normalized magnetic recenterings at infinity have a nonzero locally uniform Bargmann limit. Consequently the necessary conditional tests restricting nonzero remote tangents do not exclude these states.
- Their stellar count and their *unweighted negative Wigner area* in the disk of radius \(R\) are \(O_F(R\omega(R))\). For instance the factor \(\omega\) can be \(\log\log\log(e^{e^e}+R)\) or still slower. This is not an \(O(R)\) estimate; the distinction matters.
- Normalized ratios on this family approximate the actual ratio of **every** finite-\(H\) state, regardless of the latter's stellar properties. In particular arbitrary strict violations, if any exist, could be approximated by members of this super-vacuum family. This does not produce a violation. It does not show that the unknown actual maximizer has this analytic type.

## Construction and uniform absolute-type upper bounds

Let \(t_n\ge e^{n^2}\) increase so that \(\omega(r)\ge n\) whenever \(r\ge t_n\). Take \(b_0=0\) and inductively choose \(b_n\) with \(b_n\ge n^2(1+t_n)\) and \(b_n-2b_{n-1}+b_{n-2}\ge2\) for \(n\ge2\). Define, using standard Bargmann coordinate \(z\),
\[
 B(w)=\sum_{n\ge0}e^{-b_n}e^{nw},\quad
 E(z)=B(z)+B(-z)+B(iz)+B(-iz),\quad K(t)=\log B(t),\ t\in\mathbb R .
\]
These positive-coefficient sums converge normally everywhere. For any fixed \(C>0\), sufficiently large \(R\), if \(n>\omega(R)\), then \(R<t_n\) and \(n>C\), so \(n C R-b_n\le-n^2\). For the remaining terms use \(n\le\omega(R)\). The same argument with \(t_n\ge e^{n^2}\) gives
\[
 K(CR)=O_C\big(R\min\{\omega(R),\,\sqrt{\log(e+R)}\}\big).
\]
Also \(K(t)/t\to\infty\) because every fixed line \(nt-b_n\) is a lower bound. Convexity gives \(K'(t)\le [K(2t)-K(t)]/t=O(\sqrt{\log(e+t)})\) for large \(t\). The index \(m(t)\) maximizing \(nt-b_n\) tends to infinity. Strong discrete concavity yields \(B(t)\le C_0 e^{m(t)t-b_{m(t)}}\) with absolute \(C_0\): after either nearest neighbor from the maximizing index, coefficients at distance \(j\) are at most the maximum times \(e^{-j(j-1)}\).

Put \(M(z)=\max\{|\mathrm{Re}\,z|,|\mathrm{Im}\,z|\}\). Then \(|F(z)|\le4 e^{K(M(z))}+|P(z)|\). In particular \(|F(z)|\le C_\epsilon e^{\epsilon|z|^2}\) for all \(\epsilon>0\); the same holds for every \(F(e^t z)\), proving the infinite oscillator regularity. If one uses the vector-valued power series in \(t\), local uniform \(H\) domination for complex \(t\) follows from the same growth bound on each compact set of \(t\)'s. Fock polynomials are dense in \(H\): coherent vectors span densely by integrable coherent synthesis, and their Taylor polynomials converge in \(H\) by Gaussian domination. Translating this dense linear space by the fixed \(E\in H\) proves the density claim. The \(H\to H\) norms of \(e^{-t\widehat N}\) are locally uniformly bounded for \(t\ge0\) by the Gaussian dilation formula (\(\le e^{2t}\)); hence density also gives joint approximation along each positive compact heat-time interval. For a target with \(e^{T\widehat N}f\in H\), approximating that heated target by \(e^{T\widehat N}E\) plus polynomials gives the analogous joint approximation for \(-T\le t\le T\).

## A fixed-disk lower envelope without interference assumptions

There is an absolute \(D\) such that, for large \(|z|\),
\[
 \sup_{|u|\le D}|F(z+u)|\ge e^{K(M(z))}.
\]
To see this choose the quarter rotation for which \(\mathrm{Re}(\eta z)=M(z)\). In this coordinate shift by \(d=2\pi+2\) along the positive real axis then traverse a full imaginary period \(-\pi\le v\le\pi\), all within \(D=\sqrt{d^2+\pi^2}+1\). Extract the single Fourier coefficient with index \(m=m(M+\pi)\) of the selected \(B\) component. Its sup on this interval is at least \(e^{m(M+d)-b_m}\ge C_0^{-1}e^{m(d-\pi)} B(M+\pi)\). The other three components each have magnitude bounded by \(B(M+\pi)\). The polynomial is \(o(B(M+\pi))\) uniformly here because \(M\ge |z|/\sqrt2\). As \(m\to\infty\), subtracting all competitors still leaves at least \(B(M)\), irrespective of their phases. This lower bound and the preceding upper give order exactly one and infinite exponential type, including on every fixed-radius disk in the sense of these local suprema.

## Quadrature growth and remote recenterings

Use the exact smoothed-Bargmann formula from ALL_TILT_QUADRATURE_DIRECTIONAL_DICHOTOMY.md (valid for any state for which the integrals converge, independent of extremality). It evaluates \(e^{L_e(h)-h^2/4}\), up to a normalization scalar, by the local integral of \(|F|^2\) against a Gaussian of fixed variance centered at \(z=he/\sqrt2\) in standard Bargmann coordinates. Submean on a radius-one disk about the fixed-window maximum and a constant lower bound on that Gaussian give a lower logarithm \(2K(M(z))-O(1)\), which divided by \(h\) diverges uniformly. For the upper bound split the Gaussian integral at displacement \(|u|=|z|\): inside, \(K(2|z|)=O(|z|\omega(|z|))\); outside, the globally subquadratic \(\log^+|F|\) is absorbed by a fraction of the Gaussian, since \(|z+u|\le2|u|\). For arbitrary fixed chart-conversion constants use the bound for \(K(CR)\). This proves the upper limit and finiteness at all tilts. It also shows the example differs from quadrature distributions whose moment generating function has a finite singular abscissa.

Suppose instead scalar recenterings \(c_j e^{-\bar a_j w}F(a_j+w)\) converge locally uniformly to a nonzero entire \(G\), with \(r_j=|a_j|\to\infty\), and fix \(w_0\) with \(G(w_0)\ne0\). Write \(u_j=a_j/r_j\). On \(B(a_j+w_0-2D u_j,D)\) local boundedness of the recentered functions and the nonvanishing value at \(w_0\) imply the supremum of \(|F|\) is at most \(C e^{-D r_j}|F(a_j+w_0)|\). But the fixed-disk lower and single-point upper above imply the opposite ratio is bounded below by \(\exp[-o(r_j)]\): the two \(M\) values differ by a constant and the convex bound on \(K'\) costs \(O_D(\sqrt{\log r_j})\). Contradiction. The magnetic scalar \(e^{-|a_j|^2/2}\) may be incorporated into \(c_j\).

## Almost linear stellar count and negative area

Jensen gives \(n_F(R)\le C[1+\log M_F(2R)]=O(R\omega(R))\) and independently \(n_F(R)=O(R\sqrt{\log(e+R)})\), after dividing by a possible fixed zero at 0. The negative-area proof CALDERON_ZYGMUND_LINEAR_STELLAR_WIGNER_NEGATIVE_AREA.md extends verbatim with the following checked changes: \(\sum_{|\zeta|>4R}|\zeta|^{-2}=O(\sqrt{\log(e+R)}/R)=o(1)\) by dyadic summation, and disks centered in \(D_R\) reaching a root outside \(D_{4R}\) must have radius at least \(3R\), which makes the far centered maximal-density contribution \(o(1)\) by the same count. The local weak maximal inequalities then give \(O(n_F(4R))\) exceptional area; the unchanged good-set Lipschitz extension enlarges this to \(O(n_F(CR+C_F))\) for actual Wigner non-positive area. Genus one applies since \(F\) has order one. The Gaussian contour shift in the sign identity is justified also for this infinite-type example by subquadratic \(\log M_F=o(R^2)\), ensuring absolute Gaussian domination along each fixed moved contour. The local genus-one product estimates and positivity on shifted good points are unchanged. The deliberately slowed \(K(CR)\) estimate yields \(n_F(CR+C_F)=O_F(R\omega(R))\) for each fixed \(C,C_F\).

This no-go result does not rule out a signed Euler or a sharper necessary coefficient inequality. The marked distinction with an actual stationary maximizer is essential.