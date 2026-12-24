# Pointwise window quotient at phase-synthesis peaks

This is a calibration and a precise missing optimizer condition following ACTUAL_EULER_POINTWISE_WINDOW_ROW_GAUGE_AND_BESSEL_CONSTRAINT.md. No unrestricted lower bound for the window quotient, nor an F19 solution, is asserted. In particular the pure-state sign and full maximizing Euler/Hessian constraints must be retained; a window-only universal lower bound is not established.

Use the holomorphic coherent convention \(D(v)=D_{\rm std}(\bar v)\), \(A_{f,0}(u)=\langle D(u)0|f\rangle\), \(H=\frac12\int|A_f|d\mu\), \(d\mu=d^2u/\pi\). Define the coherent-phase synthesis distribution \(g\) by \(A_{g,0}=\frac12 P_{\rm LLL}(\operatorname{ph}A_f)\). At actual global contact Euler is \(M_\sigma(f,h)=SH\overline{\ell_f(h)}\), so the full pointwise window row of input \(p_{f,\eta}(u)=\langle D(u)\eta|f\rangle/A_f(u)\) equals
\[
S A_{g,\Pi\eta}(v)
\]
after multiplying by the gauge \(\operatorname{ph}A_f(v)\). Here \(\Pi\) is window parity, REQUIRED in the general window formula (only even photon indices ignore it). Finite linear combinations of admissible windows are sufficient, and the following Gram is only evaluated when finite:
\[
\mathcal G_f(\eta)=\|p_{f,\eta}\|^2_{L^2(\nu)}
=\frac1{2H}\int \frac{|\langle D(u)\eta|f\rangle|^2}{|A_f(u)|}\,d\mu(u).
\]
The exact local row inequality at actual maximum is
\[
S^2\,|A_{g,\Pi\eta}(v)|^2\le\mathcal G_f(\eta)\quad\text{for every admitted }\eta,\ \text{every }v .
\]
Consequently a sufficient additional, optimizer-specific statement is
\[
\sup_{v,\eta:\ 0<\mathcal G_f(\eta)<\infty}
\frac{|A_{g,\Pi\eta}(v)|^2}{\mathcal G_f(\eta)}\ge1.             \tag{*}
\]
This is the dual weighted window norm of the phase synthesis at v (not a physical Hilbert norm of g). I do not claim (*) for arbitrary states, and it is not derived from first-window algebra alone. This is exactly the remaining comparison on actual maximizing states.

## Why the first score row cannot improve the scalar bound at a peak

Write \(A_{g,0}(v)=e^{-|v|^2/2}G(v)\) with G entire (coherent distribution smoothing). At any nonzero local maximum of \(|A_{g,0}|\), differentiation gives \(G'(v)/G(v)=\bar v\). The first excited amplitude is \(e^{-|v|^2/2}(G'(v)-\bar vG(v))\) up to a harmless sign. It vanishes exactly at such a peak. Thus the earlier two-row bound
\[
S^2(|A_{g,0}(v)|^2+\tfrac12|A_{g,1}(v)|^2)\le1
\]
does not sharpen its scalar bound at the peak itself. The useful additional windows must include curvature or simultaneously different analytic states, with genuine ordinary Gram orthogonalization. In particular at such a peak \(A_{g,2}/A_{g,0}=(G'/G)'/\sqrt2\); this direction can be nonzero even when the first row vanishes.

## Exact Gaussian calibration of the all-window peak comparison

For \(F(z)\propto \exp(\tau z^2/2)\) with \(0\le\tau<1\) (rotate, displace and choose phase), direct projection of the coherent phase gives
\[
G(z)=\frac{1}{\sqrt{1+\tau^2}}\exp\left(\frac{\tau}{1+\tau^2}z^2\right)
=\frac1{\sqrt{1+\tau^2}}e^{\gamma z^2/2},\quad
\gamma=\frac{2\tau}{1+\tau^2}.
\]
For example integrate the planar Gaussian \(\exp[-(x^2+y^2)/2+i\tau xy+z(x-iy)]\) with prefactor \(1/(2\pi)\); its determinant factor and quadratic complete-square equal the displayed expression. The phase-synthesis amplitude has peak at 0.

The normalized positive amplitude probability \(\nu\) has independent x,y variances \((1-\tau)^{-1},(1+\tau)^{-1}\). Set \(t_f=\bar z-\tau z\); then \(E t_f^2=-2\tau,\ E|t_f|^2=2\). The sign-adjusted physical photon window ratios \(p_k=(\bar z-\partial_z)^kF/(\sqrt{k!}F)\) generate
\[
\sum_{k\ge0}\frac{s^k}{\sqrt{k!}}p_k
=e^{s t_f+\tau s^2/2}.
\]
Their genuine ordinary weighted orthogonalization is explicit: coefficients \(Q_n=[s^n]e^{s t_f+\tau s^2}\) have \(E Q_n\bar Q_m=\delta_{nm}2^n/n!\), because the mixed generating mean is \(e^{2s\bar r}\). Therefore \(\tilde p_n=\sqrt{n!/2^n}\,Q_n\) are orthonormal, each a finite window combination. All these inputs are admissible for this Gaussian (no stellar poles, Gaussian weighted norms).

At the peak v=0, the signed output for \(p_k\) is \(S G^{(k)}(0)/\sqrt{k!}\) by the parity row (combining the sign adjustment with the physical window derivative). Consequently the orthogonalized output-generating function is \(S e^{\tau s^2/2}G(s)\); the even coefficient sum of squares is
\[
S^2\frac{1}{1+\tau^2}
 \left[1-\frac{(\gamma+\tau)^2}{4}\right]^{-1/2}
=S^2\left[1-\frac{\tau^2(1+\tau^2)^2}{4}\right]^{-1/2}.
\]
Indeed this follows from \(\sum_{m\ge0}{2m\choose m}x^m/4^m=(1-x)^{-1/2}\). The full pointwise Bessel bound would require the sum ≤1. Thus **if this state were an actual ambient maximizer**, it gives
\[
S\le [1-\tau^2(1+\tau^2)^2/4]^{1/4}\le1,
\]
strict when \(\tau\ne0\). This is only a calibration of the local method, not a new Gaussian classification; the Gaussian class was already explicitly resolved.

## Exact missing sufficient condition with an actual optimizer

One concrete way to satisfy (*) would be the existence of v with window \(\eta=\Pi D(v)^* f\) (or an admissible approximate sequence towards its output and cost) such that \(\mathcal G_f(\eta)\le H^2\). Its output at v is the full dual pairing \(|\langle f,g\rangle|=H\) by the very definition of phase synthesis, so the ratio is at least one. This is a specific weighted overlap condition, not a universal physical claim. Its denominator is an inverse-amplitude-weighted squared displaced parity overlap of f (equivalently shifted physical \(|W_f|^2\)); multiple stellar roots can make it infinite. A regularized actual-optimizer comparison with the full signed Hessian/Euler row, or another admitted window attaining the required dual norm, is needed. Neither the finite HS budget nor the pointwise inequality itself supplies this missing lower comparison. The bounded root-free Gaussian calculation works because its entire orthogonalized physical window tower is admissible. Odd-root higher ladder divergence and multiple-root ratio domain failures prevent simply reusing it for general actual optimizer.

Thus the local row method has an exact optimizer-specific sufficient target and a sharp calibration, but no proof that the relevant actual maximizer must satisfy that target.