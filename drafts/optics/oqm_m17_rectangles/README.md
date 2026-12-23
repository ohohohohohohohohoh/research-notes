# A common-radius criterion for the amoeba formula on clean rectangles

**AI-assisted, unreviewed working note.** Addresses the polygon variant, not the disk question, of [OQM M17](https://openquantumproblems.com/p/M17). Main result: within the positive mirror-symmetric affine-hopping family below, the clean rectangular log determinant obeys the globally minimized Ronkin formula at almost every energy **if and only if** \(ad=bc\). The overall observation that polygon boundaries matter, the standing-wave method and the general min/order obstruction are already in the literature. The contribution here is a self-contained checkable criterion and witness, not a priority claim.

## 1. Finite matrix and limit

Set \(A(s)=a+bs,\ B(s)=c+ds\), with real \(a>2|b|,\ c>2|d|\). The Laurent symbol is
\[
f(z,w)= A(w+w^{-1})z + B(w+w^{-1})z^{-1}.
\]
On an open \(M\times N\) axis-aligned rectangle, write \(S\) for the open forward shift, \(P=S_y+S_y^T\). The matrix, or its transpose depending on convention, is \(H=S_x\otimes A(P)+S_x^T\otimes B(P)\). The path \(P\) diagonalizes in the discrete sine basis with eigenvalues \(s_j=2\cos(\pi j/(N+1))\). In each sector the two off-diagonal entries \(A(s_j),B(s_j)>0\) are conjugate by a diagonal geometric progression to identical entries \(\sqrt{A(s_j)B(s_j)}\). Thus *every* eigenvalue, with multiplicity, is
\[
\lambda_{kj}=2\sqrt{A(s_j)B(s_j)}\cos(\pi k/(M+1)),\quad 1\le j\le N,\quad 1\le k\le M.
\]
As \(M,N\to\infty\), with neither a fixed aspect ratio nor a convergence rate assumption needed, the empirical spectral measure converges weakly to the law of
\[
X=2\sqrt{A(2\cos\psi)B(2\cos\psi)}\cos\theta,\qquad\psi,\theta\ \mathrm{independent},\ \mathrm{uniform\ on}\ [0,\pi].
\]
Indeed these are ordinary double Riemann sums for continuous tests. Every eigenvalue is real and uniformly bounded. For each compact \(K\subset\mathbb C\setminus\mathbb R\), continuity, uniform separation from the real axis, and uniform continuity on the product with \(K\) give uniform convergence of the per-site finite log determinant to \(\Phi_{\rm rect}(E)=\mathbb E\log|X-E|\). One must not infer pointwise finite-determinant convergence on the real line: at \(E=0\), for instance, every odd \(M\) has exact zero eigenvalues.

## 2. Quantitative discrepancy

Let \(R_E(u,v)\) be the torus average of \(\log|f(e^{u+i\theta},e^{v+i\psi})-E|\). Its convexity as a Ronkin function, plus the symmetry \(w\leftrightarrow w^{-1}\), gives \(\min_v R_E(u,v)=R_E(u,0)\). Write \(\varphi(E)=\min_{u,v}R_E(u,v)\). For fixed \(s=2\cos\psi\), let \(l,h\) be the smaller and larger logarithms of root moduli of
\[
A(s)z^2-Ez+B(s)=0,
\]
and \(I_\psi(E)=[l,h]\). The roots never vanish. Angular Jensen integration in \(z\) gives the slice average
\[
r_\psi(u,E)=\log A-u+\max(u,l)+\max(u,h)
             =\log A+h+\operatorname{dist}(u,I_\psi(E)).
\]
The midpoint \((l+h)/2=\tfrac12\log(B/A)\) lies in \(I_\psi\) and at that radius the slice symbol is \(2\sqrt{AB}\cos\theta\). Thus \(\mathbb E_\psi(\log A+h)=\Phi_{\rm rect}(E)\), with the finite continuous log potential meant when \(E\) is on the real line. Integrable angular zeros do not change Jensen's formula. This yields the exact gap identity
\[
\boxed{\ \varphi(E)-\Phi_{\rm rect}(E)=
\min_u\int_0^\pi\operatorname{dist}(u,I_\psi(E))\,\frac{d\psi}{\pi}\ }.
\]
For fixed \(E\) all root moduli lie between positive finite bounds by compactness. Thus minimizers in \(u\) exist. The ordered root log-moduli are continuous in \(s,E\), including a repeated root, because roots as an unordered multiset are continuous, positive in modulus here, and sorting two real moduli is continuous. Consequently the discrepancy is zero exactly when all \(I_\psi(E)\) share a point: a nonnegative continuous integrand of mean zero vanishes for all \(\psi\).

**Sufficiency.** For \(ad=bc\), \(B/A\) is constant, so the common midpoint is in every interval at every \(E\). Hence the limiting potentials agree everywhere and the actual normalized finite determinants converge to the Ronkin prediction for every nonreal \(E\), thus Lebesgue-a.e. This is a globally balanced (diagonally selfadjoint) class, not a nontrivial disk result.

**Necessity in this family.** At \(E=0\), both roots have modulus \(\sqrt{B/A}\); each interval degenerates to its midpoint. When \(ad\ne bc\), the derivative \((B/A)'=(ad-bc)/A^2\) has constant nonzero sign. The singleton varies with \(\psi\); there is no common point, so the minimum mean distance is positive. On a compact energy neighborhood of zero, the ordered endpoints are jointly uniformly continuous in energy uniformly over \(\psi\). For intervals \(I,J\), \(|\mathrm{dist}(u,I)-\mathrm{dist}(u,J)|\le d_H(I,J)\) for every \(u\); integrating and minimizing preserves this bound. Therefore the discrepancy is strictly positive in an open neighborhood of zero, and in particular on a positive-area nonreal set where finite convergence is uniform on compact subsets. No differentiation or determinant convergence at \(E=0\) is used.

## 3. An explicit false prediction with a rigorous nonreal witness

Take \(a=c=3,\ b=1,\ d=-1\). The symbol is \(3(z+z^{-1})+(w+w^{-1})(z-z^{-1})\). In addition to the \(w\)-inversion symmetry, \((z,w)\mapsto(1/z,-w)\) fixes \(f\), and preserves angular integration. Thus \(R_E\) is even in each radius and attains its minimum at \(u=v=0\) for every \(E\). The predicted probability measure \((2\pi)^{-1}\Delta\varphi\) is the pushforward of uniform angles by \(6\cos\theta+4i\sin\theta\cos\psi\) (log-potential identity in distributions). Its support is the closed *filled* ellipse with semiaxes 6 and 4: at a given horizontal coordinate the phase \(\psi\) fills the full corresponding vertical segment. Its \(\mathbb E(\Im E)^2=16\cdot\tfrac12\cdot\tfrac12=4\); every finite rectangular measure has this moment exactly zero. Their actual limiting support is \([-6,6]\).

For the nonreal witness \(E=i\), put \(t=|2\cos\psi|\). Let \(C=(1+\sqrt{1+4(9-t^2)})/2\). The ordered root moduli, or the preceding distance formula, give the slice gap at \(u=0\) as \(\max\{0,\log[(3+t)/C]\}\). On \(t\ge1\), of angular probability \(2/3\), \(3+t\ge4\) and \(C\le(1+\sqrt{33})/2\). This proves the rigorous bound
\[
\varphi(i)-\Phi_{\rm rect}(i)\ge\tfrac23\log[8/(1+\sqrt{33})]=0.1138032635\ldots>0.
\]
Uniform midpoint quadrature (10,000 angular samples) instead estimates the actual gap \(0.3012939785\); this decimal is illustrative, not the certified lower bound. At \(E=0\), 200,000 midpoints in an independent check give limiting-potential gap \(0.4788360632\) (actual OBC bulk potential \(0.9624236501\), global Ronkin \(1.4412597134\)); no claim about finite determinants at this real point. As a zero-gap control, \((a,b,c,d)=(3,1,6,2)\) gives \(B/A=2\); \(u=(\log2)/2\) lies in every minimizing interval and the gap vanishes identically.

### Exact failure region for the ellipse example

For $s\ne0$, the unit-circle slice is a simple ellipse with horizontal semiaxis 6 and vertical semiaxis $2|s|$. The argument principle gives a nonzero winding around $E$ exactly inside this ellipse; by Jensen's formula this is precisely when the interval of root log-moduli does not contain zero. A positive angular measure of slices has strictly positive gap precisely when $(\Re E/6)^2+(\Im E/4)^2<1$. On the boundary and outside the filled ellipse the average gap is zero. The $s=0$ slice has angular measure zero. This describes limiting potentials only, not pointwise convergence of finite determinants on the real axis. A second Astra independently audited the proof; root reran all 648 exact comparisons on Windows.

## 4. Reproduction and scope

Run `python -I -B audit.py` (plain Python 3; no dependencies). A literal 6-hop open matrix is evaluated via pivoted exact Bareiss elimination. Independent transfer calculation evaluates the determinant of matrix polynomials \(F_0=I,F_1=tI,F_m=tF_{m-1}-A(P)B(P)F_{m-2}\) for real energy \(t\). For \(E=it\), rotating site \(x\) by \(i^x\) and dividing by \(i\) gives a real matrix and a plus sign for the \(A(P)B(P)\) term (the normalized determinant is \(\det(itI-H)/i^{MN}\)). 648 exact comparisons cover all \(M,N=1,\ldots,6\), three parameter quadruples (including the zero-gap control), and six sample energies. A single-coefficient perturbation at \(M=2,N=1,E=7\) changes determinant \(40\to37\), as expected. The \(M=5,N=4\) normalized determinant at \(i\) is exactly 1475404921 for the ellipse witness.

**Limits.** This is a special scalar Laurent class and a clean axis-aligned rectangle. The complete disk problem of M17 and generic polygons, mixed or complex hoppings, arbitrary orientation, disorder, and other finite-boundary perturbations are not covered. A numerical finite disk alone cannot settle the pointwise log-potential problem for this highly nonnormal non-rectangular truncation.

## 5. Prior art and positioning

- [OQM M17, problem statement and curator's status](https://openquantumproblems.com/p/M17) treats the disk as the main question, polygons as a variant. [Public catalog issue #104](https://github.com/jpbruneton/open_quantum_problems/issues/104) reports square/diamond distinction for \(z+w+t/(zw)\); not the present family. Do not reframe polygon counterexamples as new in general.
- [Wang, Song & Wang, *Amoeba formulation of the non-Hermitian skin effect in higher dimensions*](https://arxiv.org/html/2212.11743v3) gives the Ronkin approach and a proposed higher-dimensional generalized Szegő identity, Sec. IV.
- [Yokomizo & Murakami, PRB **107**, 195112 (2023)](https://doi.org/10.1103/PhysRevB.107.195112) give 2D-to-1D reduction for two classes including spatial symmetries. Using transverse reflection and terminal 1D non-Bloch modes is not a new method. Our clean scalar path polynomial has exact finite sine modes, not a proposed numerical transverse quantization.
- [Xiong, Xing & Hu, especially III.2 and V.2](https://arxiv.org/html/2407.01296v1) describe geometry-adapted nested optimization and how it differs from a global amoeba potential; [Wang, Pi, Liu, Li & Liu, notably Secs. S4-S5](https://arxiv.org/html/2506.22743v3) analyze incompatible strip generalized Brillouin zones and geometry dependence. A common global radius versus transverse-sector-dependent radii is consistent with these papers, not a discovery of the underlying principle.
- The narrow claim is the elementary distance-to-root-interval formula, explicit \(ad=bc\) characterization in the stated family, and the exact real-line vs ellipse benchmark with an off-real numerical and analytic check. Full literature priority for this narrow result has not been established.
