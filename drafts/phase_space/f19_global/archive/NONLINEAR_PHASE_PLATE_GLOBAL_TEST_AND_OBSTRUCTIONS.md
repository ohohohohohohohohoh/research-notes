# Nonlinear periodic phase plates at all-state Wigner–Husimi contact

Private research note in physical quadratures, vacuum Wigner function $\pi^{-1}e^{-q^2-p^2}$. This records a finite-amplitude test of the **original, full** optimization problem and two obstructions to simple closure. It is not a proof of the sharp endpoint.

## 1. An exact family of whole-plane nonlinear comparisons

Write $w=W_f$, $J=\|w\|_1$. Use the centered window convention $A(q,p)=\pi^{-1/4}\int f(q+x)e^{-x^2/2}e^{-ipx}dx$, $d\mu=dq\,dp/(4\pi)$, so $H=\int |A|d\mu$. For a periodic phase plate $u(x)=\sum_j c_j e^{ijx}$ with $|u|=1$ and $\|c\|_{\ell^1}<\infty$, put $f_{k,\theta}(q)=u(kq+\theta)f(q)$. Define
$$
 b_s(x)=\sum_{j+\ell=s} c_j\bar c_\ell e^{i(j-\ell)x}\in\mathbb R .
$$
Polarizing the Wigner transform of two modulations, and applying modulation covariance to the coherent amplitude, gives
$$
 W_{f_{k,\theta}}(q,p)=\sum_s b_s(kq+\theta)w(q,p-sk/2),\qquad
 A_{f_{k,\theta}}(q,p)=\sum_j c_j e^{ij(kq+\theta)}A(q,p-jk).
$$
Both series converge in $L^1$ when $H(f)<\infty$ (the standard weak Wigner bound gives $J<\infty$, or take it as an explicit hypothesis). Thus a genuine optimizer with $S=J/H^2$ must obey, averaging over uniform $\theta$,
$$
 E_\theta\int\Big|\sum_s b_s(kq+\theta)w(q,p-sk/2)\Big|dq\,dp
 \ \le\ S E_\theta\left[\int\Big|\sum_j c_j e^{ij(kq+\theta)}A(q,p-jk)\Big|d\mu\right]^2 ,
$$
where the expression on the right means the expectation of the **square**, not the square of the expectation. This holds at finite amplitude with no sign-curve regularity or divisibility conditions.

**No-go at high grating frequency.** For every fixed $u$ and every nonzero such $f$, uniformly in $\theta$,
$$
 \lim_{k\to\infty}\frac{J(f_{k,\theta})}{H(f_{k,\theta})^2}
 =\frac{J(f)}{H(f)^2}\,\frac{\sum_s\|b_s\|_{L^1(\mathbb T,dx/(2\pi))}}{\|c\|_1^2}.
$$
For finite Fourier support first approximate $w,A$ in $L^1$ by functions supported in a bounded momentum strip. Their distinct output strips are disjoint for all sufficiently large $k$. For $H$ the phases then disappear, giving $\|c\|_1 H$. For $J$, the residual integrals $\int |b_s(kq+\theta)|\, |w(q,p)|dq\,dp$ converge uniformly in $\theta$ to the mean of $|b_s|$ times $J$, by trigonometric approximation and the Riemann–Lebesgue lemma. Truncation in $\ell^1$ controls both tails uniformly. In particular, pairing $j<\ell$ and $\ell<j$ before taking the absolute value gives
$$
 \frac{\sum_s\|b_s\|_{1}}{\|c\|_1^2}
 \le \frac{2}{\pi}+\left(1-\frac{2}{\pi}\right)\frac{\sum|c_j|^2}{(\sum|c_j|)^2}<1
$$
if there are at least two nonzero coefficients. Here the average modulus of $2\mathrm{Re}(c_j\bar c_\ell e^{i(j-\ell)x})$ is $4|c_jc_\ell|/\pi$. The centered phase label may drift with $k$. Thus no contradiction at a hypothetical $S>1$ optimizer can come from sending an arbitrary fixed periodic nonlinear plate to high frequency alone. This is independent of the purity-deficit and applies even at an actual optimizer.

## 2. The finite-frequency nodal test and its cost

For $u(x)=e^{it\cos x}$ and fixed $k\ne0$ abbreviate $w_{\pm h}=w(q,p\pm h)$, $A_{\pm h}=A(q,p\pm h)$, and $\eta=A/|A|$. With $\theta$ uniform, the averaged first Wigner derivative vanishes and the signed smooth part of the second derivative is $\frac12(w_{+k}+w_{-k}-2w)$. The first derivative before averaging is $-\sin(kq+\theta)(w_{-k/2}-w_{+k/2})$. These follow from $\cos(k(q+y)+\theta)-\cos(k(q-y)+\theta)=-2\sin(kq+\theta)\sin(ky)$.

If the coherent quadratic cost below is finite, expanding the right side to second order is justified by dominated convergence on its first difference: the pointwise remainder for $|A+tA'|$ is bounded by a constant times $t^2|A'|^2/|A|$; the other derivatives exist in $L^1$. For simplicity one can first require the separate integrals $\int (|A_{+k}|^2+|A_{-k}|^2)/|A|\,d\mu<\infty$ (sufficient). For Schwartz $f$ the plate has the required second-order expansions in both $L^1$ symbols. At regular sign-changing zeros $\Gamma$, the second Wigner variation is bounded below by its signed smooth part plus $\int_\Gamma 2(w')^2/|\nabla w|\,ds$; compact regular pieces suffice by the elementary moving-boundary identity and Fatou. Anchor $\sigma=\operatorname{sgn} w$. Cancelling $-J=-SH^2$ then gives the all-curve condition
$$
\begin{aligned}
 &\int_\Gamma\frac{(w_{-k/2}-w_{+k/2})^2}{|\nabla w|}\,ds
   +\tfrac12\int \sigma(w_{-k}+w_{+k})\,dq\,dp\\
 &\quad\le \frac S4\left\{
 \left|\int e^{ikq}(\bar\eta A_{-k}-\eta\overline{A_{+k}})\,d\mu\right|^2
 + H\int\frac{|\bar\eta A_{-k}+\eta\overline{A_{+k}}|^2}{|A|}\,d\mu
 \right\}.
\end{aligned}
$$
Indeed $A'=i(e^{i(kq+\theta)} A_{-k}+e^{-i(kq+\theta)}A_{+k})/2$ and $E_\theta A''=-A/2$. The ‘plus’ coherent term is the averaged squared transverse speed; the ‘minus’ term is the square of the integrated longitudinal speed. Discarding the plus term is not valid. At critical zeros the displayed lower bound on the Wigner side remains valid on regular pieces; it is not claimed to include all extra contributions.

**A universal obstruction to integrating the quadratic tests.** For every nonzero Schwartz $f$, the nonnegative plus cost integrated against uniform $dk$ on the line is infinite, even for a zero-free coherent state. Fix $q$. The slice $a(p)=A(q,p)$ is bounded, tends to zero at infinity, is in $L^2$, and its $L^2$ norm is positive since the Gaussian window has no zeros and $f\ne0$. Its zero set in $p$ is null because the slice is entire and not identically zero. At each $p$,
$$
 \int_{\mathbb R}|\overline{\eta(p)} a(p-k)+\eta(p)\overline{a(p+k)}|^2\,dk
 =2\|a\|_2^2+2\mathrm{Re}\big(\bar\eta(p)^2(a*a)(2p)\big).
$$
The convolution tends to zero at infinity ($\hat a^2\in L^1$), so the right side stays bounded below by a positive $q$-dependent constant for large $|p|$. Its integral against $dp/|a(p)|$ diverges, and Tonelli completes the proof. A useful average would therefore require a frequency weight or a finite-amplitude cancellation before averaging.

## 3. Regular Wigner curves do not guarantee that a nonlinear test escapes a stationary state

For $f=|n\rangle$, $n\ge2$, every Wigner crossing lies on a smooth compact simple Laguerre circle; $J$ and $H$ are differentiable at $f$ in each of the directions in question. Rotation covariance implies the first linear variation of either functional in a tangent $h$ is proportional to $\mathrm{Re}\langle f,h\rangle$: the stabilizer consists of oscillator rotations followed by a scalar phase, and selects only the $n$th mode. For the unitary phase plate this is zero. For $k\ne0$ and generic $\theta$ (explicitly $\cos(\theta+n\pi/2)\ne0$), its perturbation $i\cos(kQ+\theta)|n\rangle$ has nonzero vacuum coefficient
$$
 i e^{-k^2/4}\frac{(k/\sqrt2)^n}{\sqrt{n!}}\cos(\theta+n\pi/2).
$$
Thus it lifts the $n$-fold coherent zero at the origin, rather than merely moving it.

For fixed $k,\theta$, $J_t-J_0=O(t^2)$. To see it, write $w_t=w+t w'+O_{L^1}(t^2)$ from §1; the first signed integral vanishes. Near the finitely many simple circles $w'$ is bounded and the measure of $|w|\le C|t|$ is $O(|t|)$ by the implicit function theorem. Away from their tubes the Taylor remainder is bounded by $C t^2 (w')^2/|w|$, which is integrable: $w$ is a Gaussian times a finite polynomial with no zeros there, and $w'$ consists of fixed momentum shifts with a bounded trigonometric factor.

In contrast, $H_t-H_0\gtrsim t^2\log(1/|t|)$ at $n=2$ and $\gtrsim |t|^{1+2/n}$ at $n>2$ for all sufficiently small $|t|$. In the Bargmann chart the field is $F(z)=a z^n$ at the origin, and its perturbation $G$ is analytic with $G(0)\ne0$. The second-order field remainder is $O(t^2)$ in $H$. The pointwise convexity remainder of the absolute value after subtracting its linear term is nonnegative everywhere. On fixed positive-angular-measure sectors where $|\mathrm{Im}(e^{-in\arg z}\bar a G(z)/|a|)|\ge c>0$, use the annulus $C |t|^{1/n}\le |z|\le r_0$ and $|tG/F|\le1/2$ to bound this remainder below by $c't^2/|z|^n$. Integration proves both rates. All constants may depend on $n,k,\theta$. In particular the ratio *strictly decreases* for small nonzero $t$ in these generic nonlinear directions; this is not a claim that a number state is an ambient maximum, nor is such decrease a dissipation identity for arbitrary $f$.

**Conclusion of this route.** The finite-amplitude inequality is an exact all-rank necessity. High-frequency gratings cannot distinguish a supercritical extremizer; uniform frequency averaging of the quadratic cost is infinite; and even generic finite-frequency directions can be strictly unfavorable at subcritical stationary states with perfectly regular Wigner nodes (at $n=2$, explicitly $J/H^2<1$). A completion would need an intermediate, optimizer-adapted plate whose coherent phase cost can be bounded against the signed overlap, not a nodal regularity or fixed-frequency separation argument. No endpoint or strict violation follows.