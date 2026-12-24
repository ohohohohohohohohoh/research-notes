# A nonperturbative F19 bound for squares of high-order binomials

**Working theorem.** In one mode, consider all Bargmann wavefunctions \(P(z)=(a+bz^n)^2\), arbitrary complex \(a,b\), integer \(n\ge25\). Then \(J(P)\le H(P)^2\), strictly unless the state is the vacuum (or zero). By covariance this includes all their displacements, equality precisely in the coherent cases. The result covers arbitrary coefficients and radii of these regular sets of double roots; it makes no assertion about arbitrary root configurations. Number states alone and states on the first three Fock levels have separate known proofs. Ingredients: Wang's independently documented phase-invariant Laguerre estimate and Nistal's one-mode cross bound, as collected on [OQM F19](https://openquantumproblems.com/p/F19). This note is not a priority claim or a solution for every state.

## Auxiliary lemma: the interference with a distant Fock order costs quadratically

Let \(u=2(q^2+p^2)\). Write \(W_{0k}=W(|0\rangle,|k\rangle)\), \(W_{00}=\pi^{-1}e^{-u/2}\). For every \(k\ge1\) and complex \(c\),
\[
 \int |W_{00}+2\operatorname{Re}(cW_{0k})|\,dq\,dp -1
 \le \frac{2^{k+1}}{k} G_k |c|^2,\quad
 G_k=\frac{(k+1)^{k+1}e^{-(k+1)}}{k!}\le \sqrt{(k+1)/(2\pi)}.
\tag{1}
\]
The signed integral of the symbol on the left before subtracting 1 is 1; it need not be a full state. The quadratic bound can be combined with the usual linear triangle inequality, but only the quadratic one is needed below.

Indeed, the ratio \(W_{0k}/W_{00}\) has modulus \(u^{k/2}/\sqrt{k!}\) and phase \(e^{\pm ik\theta}\), up to a harmless constant phase. Set \(v=2|c|u^{k/2}/\sqrt{k!}\) and \(m(v)=\langle|1+v\cos\theta|\rangle_\theta\). For \(v\ge0,\ m(v)-1=2\langle(-1-v\cos\theta)_+\rangle\ge0\). Tonelli and direct integration give an exact angular identity,
\[
 \int_0^\infty\frac{m(v)-1}{v^3}\,dv
 = \left\langle 1_{\cos\theta<0}\cos^2\theta\right\rangle =\tfrac14,
\]
since \(2\int_{1/d}^\infty(vd-1)v^{-3}dv=d^2\). With \(h(v)=(m(v)-1)/v^2\), the left side of (1) becomes
\[
 4|c|^2\,2^k\int_0^\infty h(v(u))p_k(u)\,du,\qquad
 p_k(u)=u^k e^{-u/2}/(2^{k+1}k!).
\]
The density in \(\log u\) has supremum \(\sup_u u p_k(u)=G_k\), attained at \(u=2(k+1)\). Changing variables \(d\log u=(2/k)d\log v\) proves (1); the displayed bound for \(G_k\) follows from the standard lower Stirling bound for \((k+1)!\). \(c=0\) is immediate. The \(\sqrt{k}\) gain relative to a constant pointwise quadratic majorant is essential.

## Proof of the binomial family

Use \(H(f)=\mathbb E|F(Z)|\) with \(Z\) circular complex Gaussian whose real and imaginary parts are independent \(N(0,1)\). Because \(P\) is a square, \(H(P)=|a|^2+2^n n!|b|^2\) exactly. When \(a\ne0\), remove its overall scale and rotate the mode so that \(x=|b/a|\sqrt{2^n n!}\ge0\). The Fock amplitudes become
\[
 f=|0\rangle+\alpha x|n\rangle+\beta x^2|2n\rangle,\quad
 \alpha=2^{1-n/2},\quad \beta=\sqrt{\binom{2n}{n}/4^n}.
\]
Thus \(H(f)^2=(1+x^2)^2\). Write \(A_m=H(|m\rangle)=2^{m/2}\Gamma(m/2+1)/\sqrt{m!}\). This is also exactly \(\int|W_{0m}|\), and \(\beta A_{2n}=1\).

Group the Wigner polynomial into the vacuum plus the \(0,n\) cross term, the \(0,2n\) cross term, the \(n\) diagonal, the \(n,2n\) cross term, and the \(2n\) diagonal. The triangle inequality and (1) give
\[
 J(f) \le 1+\left(\frac{8G_n}{n}+\frac4\pi+\alpha^2 A_n^2\right)x^2
    +2\sqrt2\,\alpha A_n x^3+\beta^2J(|2n\rangle)x^4. \tag{2}
\]
The constant \(4/\pi\) in the second cross term follows because angular averaging its absolute real part multiplies the full absolute norm by \(2/\pi\); then \(2\beta A_{2n}=2\). On the \(n\) diagonal use the known Fock inequality \(J(|n\rangle)\le A_n^2\); on the \(n,2n\) cross term use the global bilinear estimate \(\|W(g,h)\|_1\le\sqrt2 H(g)H(h)\).

For transparency uniform constants suffice. By the gamma duplication formula and Cauchy–Schwarz (log-convexity of \(\Gamma\)),
\(A_n^2=\sqrt\pi\,\Gamma(n/2+1)/\Gamma((n+1)/2)\le\sqrt{\pi(n+1)/2}\), so \(\alpha A_n<1/1000\) for \(n\ge25\). Both the bound for \(8G_n/n\) and this bound for \(\alpha A_n\) decrease with \(n\); \(8G_n/n<0.66\). Wallis gives \(\beta^2\le1/\sqrt{\pi n}\). Wang's estimate \(J(|m\rangle)^8\le\pi^4(70m^4+140m^3+170m^2+100m+24)/1728\) consequently implies
\[
 (\beta^2J(|2n\rangle))^8
 \le (1120+1120/n+680/n^2+200/n^3+24/n^4)/1728 < 0.96^8
\]
for all \(n\ge25\). As \(x^3\le(x^2+x^4)/2\), (2) gives
\[
 J(f)\le 1+1.94 x^2+0.962 x^4<(1+x^2)^2\quad(x>0).
\]
The endpoint \(b=0\) is vacuum; \(a=0,b\ne0\) is \(|2n\rangle\), with the same strict upper bound on its ratio. This proves the claim. The companion script checks every rounded constant by rational inequalities.

**What this establishes.** In this infinite, non-phase-invariant, genuine three-level class, full-scale Wigner negativity is paid for by the *exact* square-root Husimi variance: \(H^2-M=(2-\alpha^2)x^2+(1-\beta^2)x^4\). The proof does not add up the Fock amplitudes to estimate \(H\); there is no small-amplitude hypothesis. It also does not show the same for all squares or for arbitrary states on \(|0\rangle,|n\rangle,|2n\rangle\), where the amplitude relation can be absent.

