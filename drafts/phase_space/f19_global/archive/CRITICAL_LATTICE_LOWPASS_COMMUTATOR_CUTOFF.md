# Sharp-order critical-lattice approximation rate by a Fourier commutator

Private addendum to FIXED_CRITICAL_LATTICE_CONDITIONED_SPECTRAL_CERTIFICATES.md. This retains the single critical lattice and its exact signed convolution formulation. The quantitative approximation rate here is \(O(N^{-1})\) (as an upper rate; no matching lower optimality asserted), without the previous choice of an excised disk and derivative order. The separate redundancy-two construction gives an exponential modulus if changing to the half-flux lattice is acceptable. No full F19 conclusion is drawn.

Suppose \(S>1\) and choose an actual attained H=1 maximizer, centered as usual. Its established uniform positive exponential coherent-amplitude moment implies uniform bounds on all fixed derivatives of its Zak section. A displacement within one cell aligns some Zak zero with the Gaussian's sole simple zero as in the earlier density and cutoff theorems. Put \(F_Z=Zf,\ G_Z=ZG\) and let \(a=F_Z/G_Z\) off this zero. This is periodic and bounded, and in a small fixed disk centered at the common zero it satisfies
\[
                  |D^j a|\le C_j r^{-j}\qquad(j\ge0)
\]
with uniform constants over the aligned maximizer class. The reason is simply \(|F_Z|\le C r,\ |G_Z|\ge c r\), uniform smooth derivatives, and reciprocal differentiation. Its torus Fourier coefficients obey
\[
             |\widehat a(n)|\le C(1+|n|)^{-2},\qquad n\in\mathbb Z^2.      \tag{1}
\]
For a direct proof, use fixed smooth dyadic annuli of radii \(r=2^{-j}r_0\) to partition a neighborhood of the zero. Each piece, upon scaling to a common annulus, has uniformly bounded smooth derivatives of every fixed order. Its nth Fourier coefficient is bounded by \(C_M r^2(1+r |n|)^{-M}\) via integration by parts. Sum over radii smaller than \((1+|n|)^{-1}\) geometrically and over larger radii with \(M>2\). The smooth part away from the zero costs \(O((1+|n|)^{-M})\). Thus (1) holds even when the bounded quotient does not have a continuous extension to the zero. Its \(\ell^2\) Fourier norm is uniformly bounded simply by its L2 norm.

Fix a smooth compactly supported low-pass multiplier \(\chi\) on the two-dimensional frequency plane, \(0\le\chi\le1\), equal to one on \(\{|v|_\infty\le1/2\}\) and zero outside \(\{|v|_\infty\le1\}\). Let \(\chi_N(n)=\chi(n/N)\), \(a_N=\sum_{n}\chi_N(n)\widehat a(n)e^{in\cdot\theta}\). Then \(G_Z a_N\) is the Zak section of an actual finite Gaussian array on the SAME critical lattice, with support \([-N,N]^2\) and bounded coefficient \(\ell^2\) norm.

**Commutator estimate.** Choose a finite smooth trivializing partition of unity on the Zak torus, whose cutoffs are fixed independently of f and N. In each chart, denote the periodic representatives with the cutoff by \(g=G_Z\psi,\ b=F_Z\psi=ga\). These are smooth global torus functions, with fixed-chart \(g\) and uniform smooth bounds on \(b\) from the optimizer localization; gauge transitions are smooth. The error \(b-ga_N\) has Fourier coefficients
\[
 (1-\chi_N(n))\widehat b(n)
       +\sum_j\widehat g(j)[\chi_N(n)-\chi_N(n-j)]\widehat a(n-j).
\]
The first term has Wiener norm \(O(N^{-M})\) for any fixed M by uniform derivatives. To bound the second, sum first over \(m=n-j\). If \(|j|_\infty\le N/4\), the difference is supported where \(N/4\le|m|_\infty\le 5N/4\) and at most \(C |j|/N\) by the smooth cutoff gradient. By (1) the relevant annular absolute coefficient sum is uniformly bounded, so this inner sum is at most \(C|j|/N\). If \(|j|_\infty>N/4\), both cutoffs have bounded magnitude and are supported on the union of two translated boxes of side \(O(N)\). The sum of \((1+|m|)^{-2}\) over either such box is at most \(C\log(2+N)\), uniformly in its location (centered disk comparison for a radial decreasing sequence suffices). Rapid Fourier decay of the fixed \(g\) therefore costs \(O(N^{-M}\log(2+N))\) in the large-\(j\) sector. Together
\[
             \|b-ga_N\|_A\le C/N,
\]
uniformly. No estimate of the divergent absolute Fourier norm of the uncut quotient itself was used.

Each compactly supported chart section of this error has inverse Zak H norm bounded by a fixed multiple of its Wiener norm. One may select a fixed smooth reference function compact in the lifted x-cell equal to 1 on the chart's x projection, as in the earlier H-density proof; its character modulations are lattice Weyl shifts. If a chart crosses a seam, lift to a neighboring cell and use the fixed smooth gauge transition. Summing the finite partition yields the exact array approximation
\[
                     H(f-f_N)\le C/N,\qquad
                                 \|e^{(N)}\|_{\ell^2}\le C .
\]
The constants are uniform over actual optimizers and can be obtained from the fixed Gaussian cell and finitely many explicitly bounded derivatives supplied by the uniform exponential moment. H-continuity of the actual polarized Wigner norm gives
\[
                      0\le S-S_N\le C'/N.
\]
The coherent endpoint \(S=1\) would of course make each \(S_N=1\) already; it is not thereby established. The rate improves the previous \(N^{-1+1/(2k)}\) for any fixed derivative order k but is not a small numerical cutoff until constants are evaluated. No denominator lower bound for arbitrary critical arrays is presumed; the constructed optimizer approximants have H close to one and bounded coefficient norm.