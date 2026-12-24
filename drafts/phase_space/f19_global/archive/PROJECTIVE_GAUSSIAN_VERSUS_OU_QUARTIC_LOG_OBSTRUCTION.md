# Exact projective-vs-OU terminal loss discrepancy

Private F19 proof note. This does not prove \(S=1\). It audits a concrete proposed coupling between the projective Gaussian lower bound and the ordinary OU descendant upper bound. The discrepancy already occurs for a genuine pure physical state with only two Kraus legs.

## 1. The coefficient distributions differ in a singular way at quartic order

Put \(E(g)=SH(g)^2-J(g)\) for the unknown true global \(S\), so \(E\) is nonnegative, two-homogeneous, and continuous in the finite-H norm. For finite-H vectors \(f,h\), define the radial average
\[
 c(x)=\frac1{2\pi}\int_0^{2\pi} E(f+\sqrt{x}\,e^{i\theta}h)\,d\theta,\qquad x\ge0.
\]
It obeys \(0\le c(x)\le S(H(f)+\sqrt{x}H(h))^2=O(1+x)\).

Compare an ordinary fixed-scalar Gaussian perturbation with a projected two-coefficient Gaussian pencil:
\[
 A(t)=\mathbb E E(f+\sqrt t\,Yh)=\int_0^\infty c(x)\frac{e^{-x/t}}t\,dx,\qquad
 G(t)=\mathbb E E(Xf+\sqrt t\,Yh)=2t^2\int_0^\infty\frac{c(x)}{(t+x)^3}\,dx ,
\]
where \(X,Y\) are independent standard circular complex Gaussians. The first follows from the unit exponential law of \(|Y|^2\); the second uses the exact projective Jacobian in GAUSSIAN_PROJECTIVE_CONTACT_NONLOCAL_LOSS.md. In particular both distributions give precisely the same first moment of the coefficient ratio squared, \(t\). But their second moments are fundamentally different: the projected law has infinite second moment; its tails are exactly the needed source of the nonlocal \(t^2\) cost.

If locally
\[
 c(x)=e_0+e_1x+e_2x^2+O(x^{2+\delta}),\qquad\delta>0,
\]
then, by splitting both expectations at a fixed small \(x_0>0\),
\[
 \begin{split}
 A(t)&=e_0+e_1t+2e_2t^2+O(t^{2+\delta}),\\
 G(t)&=e_0+e_1t+2e_2t^2\log(1/t)+O(t^2).
 \end{split}                                                    \tag{1}
\]
To check the second line subtract the constant and linear terms globally (their projective integrals are exactly \(1,t\)). After division by \(2t^2\), the residual \(O(x^{2+\delta})\) costs a bounded integral since \(x^{2+\delta}/x^3\) is integrable at 0, and the part \(x>x_0\) is bounded independently of \(t\) by \(O(1+x)/x^3\). The quadratic term on \([0,x_0]\) has \(\int x^2/(t+x)^3dx=\log(1/t)+O(1)\). The first line is elementary exponential-tail domination.

At a true contact with vanishing trace Hessian *along this pencil*, one has \(e_0=e_1=0\) if these derivatives exist. Positivity then imposes \(e_2\ge0\), not \(e_2=0\). If \(e_2>0\), the nonlocal Gaussian cost exceeds the local fourth-order cost by a logarithmic factor. If \(e_2=0\), then \(A(t)=o(t^2)\), but
\[
  \lim_{t\downarrow0}G(t)/t^2=2\int_0^\infty c(x)x^{-3}\,dx,
\]
which by positive monotone convergence is strictly positive whenever this pencil contains even one state of positive deficit. This is precisely the nonlocal lower bound, consistent with a zero fourth-order local Taylor coefficient; it cannot by itself imply a contradiction. If \(h\) is a normalized coherent state and \(S>1\), the integral is nonzero by the large-\(x\) bound in the projective contact note.

For general \(f\), the OU descendants \(F(a+\sqrt s z)\) are not even a fixed two-direction pencil. However their exact loss channel density has the same Kraus covariance as a Gaussian ensemble:
\[
 g_{\mathrm{OU}}(z)=\sum_{k\ge0}\frac{(\sqrt t\,Y)^k}{k!}\,F^{(k)}(\sqrt{1-t}\,z),
 \quad
 g_{\mathrm{G}}(z)=\sum_{k\ge0}X_k\sqrt{\frac{t^k}{k!}}\,F^{(k)}(\sqrt{1-t}\,z),\qquad t=1-s .
\]
Here \(\mathbb E\,Y^k\bar Y^\ell=k!\delta_{k\ell}\). They have the same positive second moment density, the pure-loss \(s\) output. But the mean of the OU absolute Wigner norm is exactly the absolute norm at loss efficiency \((1+s)/2\) by OU_DESCENDANT_LOSS_CHANNEL_AND_FULLSPACE_TERMINAL.md; one may not equate it to the absolute norm of their common density. Gaussian quadratics depend on the local Wigner compression spectrum, whereas the OU signed losses depend on the coherent Kraus polynomial in \(Y\). Their numerator and denominator losses are not determined just by common covariance.

## 2. This is a physical discrepancy, not just a toy nonnegative radial function

Take \(f=|1\rangle\), \(h=|0\rangle\), so \(F(z)=z\), \(H(z)=\sqrt{\pi/2}\) and \(H(1)=1\). The exact OU descendant for \(s=1-t\) is \(\sqrt s z+\sqrt t\,Y\); its canonical pure-loss Kraus ensemble has only two terms. The Gaussian-coefficient ensemble is \(\sqrt s\,Xz+\sqrt t\,Y\). These are actual finite-H pure states and have precisely identical second-moment operators.

For the pencil \(z+u\), put \(x=|u|^2\). The root-Husimi norm is the Rician mean for \(Z\sim\Gamma_2\):
\[
 H(z+u)=\sqrt{\pi/2}\,[1+x/4-x^2/64+O(x^3)],\qquad
 H(z+u)^2=\frac\pi2[1+x/2+x^2/32+O(x^3)].
\]
Indeed the density of \(R=|Z+u|^2\) is \((1/2)e^{-(r+x)/2}I_0(\sqrt{rx})\) for \(r\ge0\). Multiply its termwise expansion by \(\sqrt r\) and integrate (Gaussian domination for a compact \(u\) neighborhood), yielding the coefficients. The Gaussian-divided Wigner polynomial is exactly \(|z+u|^2-1\). Thus, with the same measure,
\[
 J(z+u)=1+x+\int_0^1 (1-r)e^{-(r+x)/2}I_0(\sqrt{rx})\,dr .
\]
Its constant is \(4e^{-1/2}-1\), and its quartic coefficient in \(u\), that is the coefficient of \(x^2\), is
\[
 \int_0^1 (1-r)e^{-r/2}\bigl(1/8-r/8+r^2/64\bigr)dr = e^{-1/2}/16.
\]
Integration by parts, or the moments \(M_n=\int_0^1 r^n e^{-r/2}dr,\ M_n=2n M_{n-1}-2e^{-1/2}\), verifies the last integral exactly. Hence the radial gap in this genuine pencil has \(e_2=\pi S/64-e^{-1/2}/16>0\) for every \(S\ge1\).

Apply (1) with variance \(t/s\), then multiply by \(s\) for homogeneity. The expected Gaussian-projective loss minus the **actual OU mean deficit for this input** is
\[
 \bigl[\mathbb E E(\sqrt{s}X f+\sqrt t\,Y h)
        -\mathbb E E(\sqrt{s}f+\sqrt t\,Y h)\bigr]
 =2\bigl(\pi S/64-e^{-1/2}/16\bigr)t^2\log(1/t)+O(t^2)>0 .
\]
Even a universal transfer with an additive \(O_f(t^2)\) error in that direction fails. The input \(|1\rangle\) is not an actual global maximizer; this computation does not disprove a new inequality genuinely exploiting all contact equations.

**Precise remaining gap.** The projective lower bound (including its rare \(|X|\sim\sqrt t\) region) cannot be read as a lower bound for the OU deficit merely by a common rank-one holomorphic Taylor expansion, matched covariance, or vanishing first variation. A new pure-state *signed* inequality would need to estimate the ensemble difference, cancel the quartic logarithm if present, and address the global projective tail even when the local Taylor jet is zero. The existing OU bound \(B(1-t)=O_f(t^2)\) is only in the zero-trace branch, and refers to a genuinely different distribution. In the strict trace branch even that local rate is only first order. No all-state sharp result follows from the formulation.