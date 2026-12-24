# Exact common-sign coherent anchoring: a linearized global decomposition

Private F19 structural reduction, not a resolution of the all-state endpoint. This follows the successful local Green/Jensen comparison without assuming that a general state is close to a coherent peak.

Let \(d\mu(a)=d^2a/\pi\), \(A(a)=\langle a|f\rangle=e^{-|a|^2/2}F(a)\), \(M=\|f\|_2^2\), \(H=\tfrac12\int|A(a)|d\mu(a)\), \(T=H^2\), and \(N=J-M=2\int(W_f)_-\). We use canonical one-mode physical coordinates with vacuum Wigner \(W_0(r)=\pi^{-1}e^{-|r|^2}\). All statements are initially for a Schwartz input, then for finite H by the coherent-frame synthesis in the modulation norm and the established polarized Wigner L1 continuity.

## 1. Global, exact elimination of the quadratic residual

Set \(g_a=A(a)|a\rangle\) and
\[
 w_a=2\operatorname{Re}W(g_a,f)-W_{g_a},
 \qquad P=\int W_{g_a}\,d\mu(a)\ge0 .
\]
Coherent resolution of identity gives \(f=\int g_a d\mu(a)\). The integral of the polarized Wigner function in L1 exists: \(H(g_a)=|A(a)|\), the polarized global bound is finite, and \(\int |A|d\mu=2H\); the quadratic coherent integral has mass M. Therefore
\[
 \int w_a\,d\mu(a)=2W_f-P .
\]
No sign or pointwise assumption enters this identity. At every anchor with \(c_a=A(a)\ne0\), let
\[
 F_a(z)=e^{-|a|^2/2-\bar a z}F(z+a),\qquad
 h_a(z)=F_a(z)/c_a-1 .
\]
The field \(w_a\), displaced to anchor coordinates, is exactly \(|c_a|^2\) times the vacuum-linearized field \(W_0+2\operatorname{Re}W(0,h_a)\); it omits the quadratic \(W_{h_a}\) term. (Conjugating the coherent-coordinate convention changes only the irrelevant common magnetic phase.) At zeros of \(c_a\), use the unnormalized field \(w_a=0\). The full-state negative mass hence obeys the exact nonquadratic bound
\[
 N\le\tfrac12\int |c_a|^2 N_{\rm lin}(h_a)d\mu(a),\qquad
 N_{\rm lin}(h)=2\int[-(W_0+2\operatorname{Re}W(0,h))]_+ .
\]
Indeed, \(2W_f=P+\int w_a d\mu\), and negative-part convexity gives the bound. Unlike a one-peak estimate, this average has no unbounded cross remainder from the discarded quadratic state.

Keep instead the actual common mask \(\Omega=\{r:W_f(r)<0\}\). Define \(L_\Omega(a)=-2|c_a|^{-2}\int_\Omega w_a\) for the nonzero anchors, with the anchor displacement included in the integration domain. Then the stronger identity is
\[
 \boxed{N=\tfrac12\int |c_a|^2 L_\Omega(a)d\mu(a)-\int_\Omega P.}
\]
Thus the genuinely global needed linearized estimate is
\[
 \int |c_a|^2 L_\Omega(a)d\mu(a)
 \le 2\big(T-M+\int_\Omega P\big).
\]
The positive subtraction and common mask cannot be removed without losing information. The local coherent bound was proved only near a maximum anchor with small residual, not for each arbitrary \(h_a\) in this exact decomposition.

## 2. Exact averaged amplitude and Jensen ledgers

For each fixed z, coherent-window Moyal orthogonality yields
\[
 \int F_a(z)\overline{c_a}\,d\mu(a)=M,\qquad
 \int |F_a(z)|^2d\mu(a)=e^{|z|^2}M .
\]
To see the factors, \(e^{-|z|^2/2}F_a(z)\) is the overlap of f with the Weyl-displaced vacuum-coherent window of amplitude z; the Moyal cross correlation with the displaced vacuum window introduces exactly its vacuum overlap \(e^{-|z|^2/2}\). In particular the centered amplitude difference has a completely state-independent squared ledger,
\[
 \int |F_a(z)-c_a|^2d\mu(a)=M(e^{|z|^2}-1).
\]
A less wasteful L1 ledger is the ordinary autocorrelation \(C_A(z)=\int|A(a)||A(a+z)|d\mu(a)\). Directly from the magnetic chart,
\[
 \int |c_a|\,|F_a(z)|d\mu(a)=e^{|z|^2/2}C_A(z).
\]
Consequently \(\int C_A(z)d\mu(z)=4T\). Since H is displacement invariant, the local Jensen/area gap \(x_a=H(F_a/c_a)-1\) satisfies
\[
 \boxed{\int |c_a|^2 x_a d\mu(a)=2T-M.}
\]
Equivalently, with \(\gamma(z)=\Gamma_2\),
\[
 T-M=\tfrac12\int\gamma(z)
      [e^{|z|^2/2}C_A(z)-M] - \tfrac12 M .
\]
Here the last M/2 is a real coherent baseline, not a sign convention or arithmetic error: for the vacuum H=M=1, \(F_a(z)/c_a=e^{-\bar a z}\) and the average local x is exactly one. Averaging independent anchor-level absolute values therefore does not directly compare to \(T-M\), which vanishes at vacuum.

There is a related exact local first-jet obstruction. Unlike a coherent peak normalization, in general \(h_a'(0)=F'(a)/F(a)-\bar a\ne0\). Replacing each anchor's comparison coherent by the affine Bargmann exponential of that derivative is not an innocuous baseline fix: its H factor is \(e^{|F'(a)/F(a)-\bar a|^2/2}\). For any stellar zero of multiplicity m>0, sampling this with the weight \(|A(a)|^2\) produces a divergent local integral, because the score has pole m/(a-b) and the Gaussian-polynomial amplitude suppression cannot cancel the exponential. Thus a globally averaged affine matching must regularize the root poles or retain a signed cancellation.

## 3. Precise remaining gap

The earlier local one-peak Green bound exploits a uniform sign-safe inner disk and \(h'(0)=0\), together with the Jensen-energy subtraction for the quadratic remainder. This decomposition removes the entire quadratic residual before estimating the common mask, but replaces that favorable single-peak geometry by a nonzero baseline M and random first jets. Neither the positive squared Moyal ledger nor the anchorwise Jensen gap is by itself enough: these ledgers discard the phase relative to the very same Wigner negative mask.

A possible genuine use of the decomposition would be a **signed common-mask** Green comparison with the exact \(\int_\Omega P\) subtraction; it would need to charge the coherent baseline only on the actual sign domain, not the independent negative sets of the individual linearized anchor fields. The identity in section 1 specifies that needed inequality with no lost factor. I do not have this missing estimate, and do not infer a global theorem or strict F19 counterexample from the reduction.
