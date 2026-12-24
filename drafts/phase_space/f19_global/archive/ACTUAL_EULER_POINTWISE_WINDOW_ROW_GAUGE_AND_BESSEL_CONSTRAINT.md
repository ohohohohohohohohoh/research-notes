# Pointwise signed window-row gauge and actual Euler Bessel budget

This is a global all-rank necessary condition with the actual maximizing Euler row. Unlike a finite HS Gram inequality, it gives a pointwise norm restriction for every finite family of admissible photon-window test ratios, and a countable Parseval law on a complete polynomial test basis. There is no claim of S=1 or a new sharp constant. All formulas use the holomorphic conjugated coherent-label convention audited in EXACT_ALTERNATING_LANDAU_WINDOW_SIGNED_KERNEL.md.

## 1. Exact identification of the output of a general window ratio

Let \(\mu=d^2z/\pi,\ H=\frac12\int |A_f|\mu,\ \nu=|A_f|\mu/(2H)\), \(K(u,v)\) the actual unit-modulus magnetic sign kernel, \(p_{g,k}=A_{g,k}/A_f\). Suppose \(p_{g,k}\in L^2(\nu)\); its individual \(L^1(\nu)\) and physical window L1 properties follow (and we can assume g in the corresponding finite-H class). Do not assume any other window index of g is admissible.

Define the output row and its coherent gauge as
\[
\psi_{g,k}(v)=\int K(u,v)\,p_{g,k}(u)\nu(du),\qquad
\Psi_{g,k}(v)=\operatorname{ph}(A_f(v))\,\psi_{g,k}(v).
\]
The gauge is bounded by \(\|p_{g,k}\|_{L^2\nu}\) pointwise almost everywhere, hence is a tempered distribution in phase space. All-window identity (1) gives, against every displaced-Fock matrix coefficient of a Fock test vector h,
\[
\int\Psi_{g,k}(v)\overline{A_{h,\ell}(v)}\,d\mu(v)
=\frac{(-1)^k\delta_{k\ell}}{H}\, M_\sigma(g,h).
\]
The scale factor is exact: the ratio-based inner product is \(1/(2H)\) times the displayed physical gauge integral; the bilinear form is \(M_\sigma/(2T)\).

In particular choose h to be the number basis. The displaced-window coefficients \(A_{|n\rangle,\ell}(v)\), for all n,ℓ, are the complete orthonormal complex Hermite basis of \(L^2(\mu)\). They are a Gaussian times polynomials, with leading \(v^n\bar v^\ell\) (up to fixed normalizing signs), and triangular in total degree. Their span is the ordinary planar Hermite-Schwartz test span, dense in Schwartz: the real harmonic-oscillator Hermite expansion of a Schwartz function has rapidly decreasing coefficients and converges in Schwartz norms, and the complex Hermites give an orthogonal change in each finite energy sector. Consequently their coefficients determine any tempered distribution. This also proves the needed uniqueness without a density assertion about meromorphic weighted analytic quotients.

Define the physical coherent **distribution** \(\chi_g\) by its Hermite coefficients
\[
(\chi_g)_n=M_\sigma(g,|n\rangle)/H.
\]
These have at most polynomial growth in n: by the preceding coefficient identity they are bounded by \(\|\Psi_{g,k}\|_\infty\int|A_{|n\rangle,k}|\mu\) for the given fixed k. The last integral is \(O_k(n+1)\) by Cauchy–Schwarz with weights \((1+|v|^2)^2,(1+|v|^2)^{-2}\), and the second radial moment of the fixed-window Hermite matrix coefficient is polynomial in n (equivalently its Gaussian oscillator energy). Thus the displaced amplitude of \(\chi_g\) for any fixed window has a smooth pointwise representative from its Hermite series: each coefficient basis function is a normalized Gaussian times a degree-k covariant derivative of \(z^n/\sqrt{n!}\); polynomial coefficient growth is dominated by factorial convergence on every compact set, also after any fixed smooth derivative.

Comparing all Hermite coefficients gives the strong exact row formula
\[
\boxed{\Psi_{g,k}(v)=(-1)^k A_{\chi_g,k}(v)\quad\text{a.e., and by the smooth representative everywhere as a norm identity}.} \tag{1}
\]
This does not claim that \(\chi_g\) is a Hilbert vector or that the Weyl quantization of sign W is globally bounded. It identifies each admitted ratio's actual nonanalytic pair-kernel output, even though individual test ratios with multiple roots may fail the weight.

## 2. Pointwise Bessel inequality, not just integrated HS

For any finite family of admissible ratios \(p_j=p_{g_j,k_j}\), the kernel row \(u\mapsto K(u,v)\) has L2(ν) norm ≤1 at almost every v, so for every complex coefficient vector c,
\[
\boxed{\left|\sum_j c_j(-1)^{k_j} A_{\chi_{g_j},k_j}(v)\right|^2
\le\left\|\sum_j c_j p_j\right\|_{L^2(\nu)}^2.} \tag{2}
\]
The gauge in (1) has unit modulus, so it drops out. Smooth representatives extend the inequality to all v by continuity (even at original stellar zeros). Equivalently the output column evaluated at v is bounded in the inverse ordinary positive Gram norm of the input ratios, with zero-Gram directions handled by the usual null-space quotient; using the coefficient form (2) avoids conjugate-transpose convention ambiguity. For orthonormal ratios this says the sum of squared output amplitudes is ≤1 **at every phase-space point**. It is strictly more information than the integrated Frobenius inequality.

The same reasoning applies when polynomial tests are represented by finite cancelling combinations of window ratios whose summands are individually only L1(ν): the whole test is L²(ν), and the individually absolutely integrable all-window pair identities determine each smooth output if their physical signed coefficients are tempered. Even without that extra representation hypothesis, the polynomial kernel row is bounded. At an actual exponentially localized optimizer ordinary real polynomials are dense in \(L^2(\nu)\). Indeed if h is orthogonal to all polynomials, Cauchy–Schwarz against the positive exponential \(\nu\)-moment yields an exponentially integrable signed complex measure \(h\,d\nu\); its analytic Fourier/Laplace transform has every derivative at zero zero and therefore vanishes, giving h=0. Let \(\{e_j\}\) be its ordinary orthonormal polynomial basis; then Parseval gives the exact row identity
\[
\sum_j\left|\int K(u,v)e_j(u)\nu(du)\right|^2=1
\]
for almost every v where the actual sign kernel has unit row norm. No assumption of ordinary Hilbert orthogonality of the unmodified window indices is made.

## 3. Actual Euler gives a pointwise coherent-jet bound

At a true ambient maximum, \(M_\sigma(f,h)=SH\overline{\ell_f(h)}\) with \(\ell_f(h)=\frac12\int A_h\overline{\operatorname{ph}A_f}\mu\). Let g be the coherent-phase-synthesis distribution defined by \(\langle h,g\rangle\) in the corresponding conjugate-linear convention, equivalently number coefficients \(g_n=\overline{\ell_f(|n\rangle)}\). Then \(\chi_f=Sg\) and
\[
A_{g,0}=\tfrac12 P_{\rm LLL}(\operatorname{ph} A_f),
\]
where \(P_{\rm LLL}\) is the ordinary displaced vacuum (lowest-Landau-level) Gaussian projection acting on the bounded phase in tempered distributions. Its Gaussian kernel makes the resulting smooth amplitude well-defined; no L2 hypothesis for g is made.

The two actual inputs \(1\) and \(t/\sqrt2\), \(t=\bar z-\xi\), are orthonormal under \(\nu\) from the independent Fisher/first-window identity. Taking these two in (2), including the physical sign of the first excited window (irrelevant after absolute square), yields the exact pointwise necessary condition
\[
\boxed{S^2\left(|A_{g,0}(v)|^2+\frac12|A_{g,1}(v)|^2\right)\le1\quad \text{for every }v.} \tag{3}
\]
In particular the scalar coherent amplitude bound \(\sup|A_{g,0}|\le1/S\) at maximum now includes a simultaneous covariant first-jet penalty. For the vacuum check g=f, \(S=1\), and \((|A_{g,0}|^2+\frac12|A_{g,1}|^2)=e^{-|v|^2}(1+|v|^2/2)\le1\), attaining equality at v=0.

More generally (2) includes analytic polynomial multiples pF, their orthogonal first complements, and the actual fully valued signed physical-window images. Their Gram includes the genuine Husimi measure, not a fixed Gaussian. Hence a violation at even one v would contradict maximality, before taking any global HS integrals.

This is a stronger local spectral condition than finite integrated HS tests. However it does not on its own give the necessary lower bound of one for the bracket in (3) at some point. Indeed \(\ell_f(f)=H\) only gives the weighted pairing \(E_\nu[\overline{\operatorname{ph}A_f}\,A_{g,0}]=1/2\) (up to overall conjugation); pointwise Bessel bounds and this average are not enough to reach 1. One must further control coherent phase synthesis at actual maximizers.

## 4. Null row and remaining domain obstacle at zero trace

At X=0 we have \(p_{F',0}=\xi\in L^2(\nu)\). Its exact output distribution \(\chi_{F'}\) from (1) has bounded coherent amplitude \(\le\|\xi\|_{L^2(\nu)}\) and the previously proved fractional null rows
\[
M_\sigma(G,F')=0,\qquad G=pF^{(j)},\quad j\le5,
\]
for all polynomial p with the admitted weights. This is genuine orthogonality of its signed coherent distribution to a substantial analytic jet space, and the new local Bessel condition may be imposed simultaneously on it and the f-window outputs. But it does not automatically give zero of the whole \(\chi_{F'}\): those analytic families have not been shown dense in the appropriate M1 or weighted Hessian duality, especially at large or highly clustered stellar multiplicities. Injectivity of the Weyl operator of the actual sign has also not been proved. We do not assume either.

With additional full rank-one sign-row coercivity/density, (2)–(3) might transform the exact trace-null condition into a contradiction. At present they are necessary positive/local constraints on an actual maximizer, not an endpoint proof. No new subcritical countermodel is claimed in this note.