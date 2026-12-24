# Exact F19 bound for infinite lacunary square-root Bargmann states

**Theorem (working proof).** Let \(n_j=256\cdot4^j\), \(j=0,1,\ldots\), and let
\[
 B(z)=a+\sum_{j\ge0} b_j z^{n_j},\qquad
 s=\sum_{j\ge0}2^{n_j}n_j! |b_j|^2<\infty,\qquad A=|a|.
\]
For the one-mode state with Bargmann wavefunction \(P(z)=B(z)^2\),
\[
 H(P)=A^2+s,\qquad J(P)\le A^4+1.71A^2s+0.97s^2.
\]
Consequently the sharp F19 inequality holds, strictly for \(s>0\). By covariance all displacements are also covered. No upper bound on rank, energy, number of roots, or sizes and phases of coefficients is assumed. This is a nonlinear class with constrained coefficients, not all states; the conclusion does not cover arbitrary square roots. The output spectrum includes \(n_i+n_j\), and, near a large \(n_j\), its first few sidebands can sit a fixed frequency distance apart despite arbitrarily large \(n_j\). The argument does not rely on treating *all output* modes as separated.

More generally the proof directly gives a testable sufficient criterion for other frequency sets; see the three parameters below. Ingredients: exact high-Fock/vacuum interference estimate from SQUARED_BINOMIAL_GLOBAL_BOUND.md; the Fock diagonal estimate of Wang and the single-mode Nistal inequality, as documented in [OQM F19](https://openquantumproblems.com/p/F19). Working note: no priority or peer-review claim.

**Normalizations.** \(H(f)=\mathbb E|F(Z)|\), \(Z=X+iY\) with \(X,Y\) independent standard normal, \(W_{0n}=W(|0\rangle,|n\rangle)\), \(J=\|W_{ff}\|_1\), \(h_n=H(|n\rangle)=\|W_{0n}\|_1=2^{n/2}\Gamma(n/2+1)/\sqrt{n!}\). In particular \(\|W_{0v}\|_1=H(v)\) for any polynomial \(v\): \(W_{0v}\) is proportional to \(e^{-u/2}F_v(\sqrt u e^{\pm i\theta})\), and the proportionality and angular measure agree with the \(H\) integral. We also use \(\|W_{fg}\|_1\le\sqrt2 H(f)H(g)\).

**Decomposition.** Initially assume a finite sum and set \(x_j=|b_j|\sqrt{2^{n_j}n_j!}\), so \(s=\sum x_j^2\). Rotation of individual coefficients is not needed: use their moduli whenever taking absolute norms. Because \(P=B^2\), Gaussian orthogonality gives \(H(P)=A^2+s\) exactly. The output state is the sum \(f=f_0+U+V+T\) of four pieces:
- \(f_0=a^2|0\rangle\).
- \(U\): vacuum/nonvacuum products, with Fock amplitudes of magnitude \(A \alpha_j x_j\) at \(n_j\), \(\alpha_j=2^{1-n_j/2}\).
- \(V\): nonvacuum self-products, with magnitudes \(x_j^2/h_{2n_j}\) at \(2n_j\). In particular \(H(V)\le s\).
- \(T\): nonvacuum mixed products, from \(2b_i b_j z^{n_i+n_j}\), \(i<j\). Each contributes precisely \(2 K_{ij}x_i x_j\) to the triangle bound on \(H(T)\), with \(K_{ij}=\Gamma((n_i+n_j)/2+1)/\sqrt{n_i!n_j!}\).

**Three collective smallness parameters.** Define
\[
 K=\sum_j 8G_{n_j}/n_j,\quad
 d_0=\left(\sum_j\alpha_j^2 h_{n_j}^2\right)^{1/2},\quad
 d_1=\sup_i\sum_{j\ne i}K_{ij},\quad
 G_n=(n+1)^{n+1}e^{-(n+1)}/n!.
\]
These are quantities on the *input* frequencies, not on the actual state. Cauchy–Schwarz gives \(H(U)\le d_0 A\sqrt s\), and \(2x_i x_j\le x_i^2+x_j^2\) gives \(H(T)\le d_1s\).

For the displayed frequency set \(K<.41,\ d_0<.001,\ d_1<.001\). In detail:
1. \(G_n\le\sqrt{(n+1)/(2\pi)}\), and \(\sum 1/\sqrt{n_j}=1/8\), \((n+1)/n\le257/256\), giving \(K\le\sqrt{257/(512\pi)}<.41\).
2. \(h_n^2\le\sqrt{\pi(n+1)/2}\le n\) for \(n\ge256\), and \(\sum_{n\ge256}2^{2-n}n=4(257)2^{-255}<10^{-6}\) (sum over all integer \(n\) is an upper bound).
3. If \(m=n_j>n=n_i\), then \(m\ge4n\) and both are even. With \(d=(m-n)/2\),
\[
 K_{ij}^2=\prod_{\ell=1}^d\frac{n+\ell}{n+d+\ell}
 \le\left(\frac{m+n}{2m}\right)^d\le(5/8)^d .
\]
Since all spacings are integer multiples of 256, the row sum, accounting for both directions, is \(\le 2(5/8)^{64}/(1-(5/8)^{64})<.001\).

**Collective vacuum/sideband bound.** For \(A>0\) divide \(W_{f_0}\) into fractions \(\lambda_j W_{f_0}\) with \(\sum\lambda_j=1\), \(\lambda_j>0\) on nonzero modes. Apply the vacuum/cross inequality (1) of the companion note to each fraction and its corresponding \(2\operatorname{Re}W(f_0,U_j)\). The bound becomes
\[
 \|W_{f_0}+2\operatorname{Re}W(f_0,U)\|_1
 \le A^4+A^2\sum_j\frac{8 G_{n_j}x_j^2}{n_j\lambda_j}.
\]
The infimum over \(\lambda_j\) is \(A^4+A^2(\sum_j x_j\sqrt{8G_{n_j}/n_j})^2\le A^4+K A^2s\). Zero terms can be omitted; the assertion at \(A=0\) or \(s=0\) is immediate.

**Main self-products and remainder.** For \(2\operatorname{Re}W(f_0,V)\), the exact angular factor \(2/\pi\) applied to each distinct positive harmonic gives an upper bound \((4/\pi)A^2s\). For \(2\operatorname{Re}W(f_0,T)\), the vacuum cross norm gives \(2d_1 A^2s\). For \(J(V)\), the diagonal term at \(2n_j\) contributes at most \(.96x_j^4\) by Wang and Wallis as derived for all \(n_j\ge25\) in the companion note. Each \(i<j\) cross term is at most \((4\sqrt2/\pi)x_i^2 x_j^2\): nonzero difference harmonic gives \(2/\pi\) again, and Nistal bounds the cross norm. Because \(4\sqrt2/\pi<2(.96)\), \(J(V)\le.96s^2\).

What remains of the full Wigner expansion is \(W_{U+T}\) and \(2\operatorname{Re}W(V,U+T)\). Together their absolute norms are bounded by
\[
 \sqrt2(d_0A\sqrt s+d_1s)^2+2\sqrt2 s(d_0 A\sqrt s+d_1s).
\]
Use \(A s^{3/2}\le(A^2s+s^2)/2\). Thus the coefficient on \(A^2s\) in the complete upper bound is at most
\[
 K+4/\pi+2d_1+\sqrt2 d_0^2+\sqrt2 d_0d_1+\sqrt2 d_0<1.71,
\]
and the coefficient on \(s^2\) is at most
\[
 .96+\sqrt2 d_1^2+2\sqrt2 d_1+\sqrt2 d_0 d_1+\sqrt2 d_0<.97.
\]
These two expressions also give the promised general sufficient test on other frequency sets with the same .96 diagonal bound: require the former \(\le2\), the latter \(\le1\), one strict as appropriate.

**Infinite expansions.** The input sequence defines an entire \(B\) with \(B\in L^2(\mathbb C,d\mu)\), \(d\mu=e^{-|z|^2/2}\,d^2z/(2\pi)\). Cauchy–Schwarz implies \(|B(z)|\le\|B\|_{L^2(\mu)}e^{|z|^2/4}\). In particular \(B^2\) has finite standard Bargmann state norm: \(\int |B|^4 e^{-|z|^2}\,d^2z/\pi\le2\|B\|_{L^2(\mu)}^4\). For truncations, \(H(B_N^2-B^2)\le\|B_N-B\|_{L^2(\mu)}(\|B_N\|_{L^2(\mu)}+\|B\|_{L^2(\mu)})\to0\). The Nistal cross bound applied to the difference of Wigner quadratic forms gives convergence in \(L^1\); taking the limit proves the same strict-gap inequality. Alternatively all steps can be interpreted via density from finite sums.

**Boundary.** The proof exploits the decay of the Gaussian-product overlaps \(K_{ij}\) and vacuum cross variance at high orders. For dense adjacent Fock support one has \(K_{n,n+1}\to1\); the present estimates do not settle the global sharp constant.

