# Gaussian amplification: an exact two-sample mixed budget and its contact limitation

Companion to GAUSSIAN_PENCIL_MATCHED_WEDGE_AND_EFFECTIVE_RANK.md. This is a physical Gaussian-channel calculation, not a solution of the pure F19 endpoint. Here $W_0=e^{-|r|^2}/\pi$ in real physical quadratures, $H=\frac12\int|A_f|d\mu$, $T=H^2$, $S=\sup J/T$, $\nu=|A_f|d\mu/(2H)$, $D=T\,\mathrm{Var}_\nu(F'/F)$, and $N=-\int\operatorname{sign}w\,\Delta w/4$.

## 1. Exact amplifier Gaussian ensemble, with no approximation

For $0<s<1$, the quantum-limited amplifier of gain $1/s$ has Kraus symbols
\[
 K_nF(z)=\sqrt{s}\frac{(1-s)^{n/2}}{\sqrt{n!}}z^n F(\sqrt{s}z),\qquad n=0,1,\dots .
\]
This is trace-preserving: summing $\sum_n e^{-|z|^2}|K_nF(z)|^2$ gives $s e^{-s|z|^2}|F(\sqrt{s}z)|^2$, whose integral after $u=\sqrt{s}z$ is the input mass. Denote its output $\rho_s$. Its Husimi amplitude integral is $H_{\rho_s}=H/\sqrt{s}$.

Take independent standard circular Gaussians $X_n$ and the physical pure random vector $g_s=\sum_n X_n K_n f$ (convergence and finite mean norm follow as in the companion). On a coherent point $z$, the normalized purification vector across the index $n$, up to a scalar phase, is the ordinary coherent state of amplitude $\sqrt{1-s}\,z$ in the abstract Kraus Hilbert space. Thus
\[
 \operatorname{tr}B_s^2
   ={\mathbb E}_{U,V\sim\nu\ {\rm iid}}
       \exp[-(1-s)|U-V|^2/s],
\]
and the **exact** pure-randomization cost is
\[
 {\mathbb E}H(g_s)^2=\frac{T}{s}{\mathbb E}\,g\!\left(
                      e^{-(1-s)|U-V|^2/s}\right),                  \tag{1}
\]
where $g(u)=\frac\pi4\,{}_2F_1(-1/2,-1/2;1;u)$ is the correlated circular-Rayleigh product from the companion. The normalized purification directions are physical coherent vectors, so the B spectrum in this expression is not a freely chosen surrogate.

The amplifier Wigner map is dilation by $1/\sqrt{s}$ of $\exp[(1-s)\Delta/4]w$; for example its real symplectic characteristic function is $\chi_f(k/\sqrt{s})\exp[-(1-s)|k|^2/(4s)]$ in the physical Fourier conventions. Therefore
\[
 \|\exp[(1-s)\Delta/4]w\|_1
   \le {\mathbb E} J(g_s)
   \le \frac{ST}{s}{\mathbb E}g(e^{-(1-s)|U-V|^2/s}).              \tag{2}
\]
The first inequality is convexity, not an equality of the random absolute Wigner norm with the heat norm. It can be refined pointwise via the eigenvalues of $A_r=(W(K_i f,K_j f)(r))_{ij}$. Its diagonal trace is $W_{\rho_s}(r)$, and its Hilbert-Schmidt norm satisfies
\[
 \operatorname{tr}A_r^2
    =\frac1{\pi^2}\operatorname{tr}(\rho_s\Pi_r\rho_s\Pi_r)
    =\frac2\pi (W_{\rho_s}*W_{\rho_s})(2r)
\]
for displaced parity $\Pi_r$, by the trace identity $2\pi\int W_aW_b=\operatorname{tr}(ab)$. This quantity is always nonnegative in spite of the signed convolution. Gaussian Wigner second moment is exactly $(\operatorname{tr}A_r)^2+\operatorname{tr}A_r^2$. These identities alone do not determine its absolute first moment from the trace and variance.

## 2. The first-order test at a hypothetical maximizer reproduces the old barrier

Center the input so that $\mathbb E_\nu z=0$, as is legitimate by a physical displacement. At an actual localized ambient optimizer (existing results guarantee the needed moments), $\mathbb E_\nu|U-V|^2=4+2D/T$ by the score integration-by-parts identity. The correlated-Rayleigh function has $g'(1^-)=1/4$: with its Laguerre coefficients, Parseval for the exponential-weight Laguerre Dirichlet form gives $\sum k a_k^2=\int x|(\sqrt{x})'|^2e^{-x}dx=1/4$. Equivalently evaluate the hypergeometric derivative at one. With $t=1-s$, (1) yields
\[
 {\mathbb E}H(g_{1-t})^2=T-t D/2+o(t).
\]
The heat norm on the left of (2) is $J-tN+o(t)$. Hence at contact $J=ST$, comparison of the **mean mixed Wigner** alone yields only $N\ge SD/2$, weaker than the genuine OU bound.

If instead one keeps the nonlinear Gaussian sign-rectification gain, the near-node contribution is at least $tN/2+o(t)$ in the lower-liminf sense over the whole space. Here is a controlled local proof. On any compact regular zero chart write $w=\sqrt t\,y$ and use coarea. The first two amplifier Kraus components are $f+O(t)$ and $\sqrt{t}\,a^\dagger f+O(t^{3/2})$ locally in polarized Wigner. Conditional Jensen over all higher random components lets us keep just these two Gaussian legs and the deterministic mean of the rest. The rest is $O(t^2)$ in uniform Wigner norm, because its total Hilbert mass is $O(t^2)$ by the photon-number second moment and parity's bounded norm. At the crossing, $u=W(a^\dagger f,f)$ satisfies $|u|^2=|\nabla w|^2/8$. For fixed nonzero $X_0$ and arbitrary $X_1$, the leading random value in the rescaled chart is
\[
 |X_0|^2y+2\operatorname{Re}(X_1\overline{X_0}u).
\]
Subtract its frozen signed value. The integrand is nonnegative, and the identity $\int_\mathbb{R}(|Ay+b|-\operatorname{sgn}(y)(Ay+b))dy=b^2/A$ for $A>0$ gives, after expectation in the standard complex Gaussians, $2|u|^2$. The frozen sign of the exact mean Wigner field tends to $\operatorname{sgn}(y)$ off zero in this rescaled chart, and the mean subtraction has the same local limit. Fatou on each chart and exhaustion therefore give
\[
 \liminf_{t\downarrow0}
 \frac{{\mathbb E}J(g_{1-t})-\|\exp(t\Delta/4)w\|_1}{t}
       \ge 2\int_{\Gamma}\frac{|u|^2}{|\nabla w|}\,d\ell=\frac N2.
\]
The existing regularity theorem excludes all singular sign-changing zeros at an actual maximizer; isolated contacts do not contribute to $N$. This is a one-sided lower bound, not an exchange of asymptotic order with unbounded zero curves. Keeping this gain restores $N\ge SD$ in (2), still the opposite direction from the needed universal $N\le SD$.

## 3. Why the second-order step is not automatic

The Gaussian correlation function has a logarithmic curvature at its pure endpoint. Indeed $a_k=\Gamma(3/2)(-1/2)_k/k!$, so by the ordinary Gamma-ratio asymptotic $a_k^2=(1/16)k^{-3}+O(k^{-4})$. Summing derivatives and integrating twice gives
\[
 g(1-x)=1-x/4+(x^2/32)\log(1/x)+O(x^2),\qquad x\downarrow0 .
\]
At an exponentially localized centered optimizer, inserting this in (1) yields an exact positive $t^2\log(1/t)$ term with coefficient $T\,{\mathbb E}|U-V|^4/32$ (unless $T=0$). The substitution is justified by splitting $|U-V|^2$ at a fixed small multiple of $1/t$; the exterior is exponentially small by the input's exponential radius moment, and the inner logarithmic remainder is controlled by integrability of $|U-V|^4(1+|\log |U-V||)$. All further Taylor errors are $O(t^2)$ by the fixed higher moments. This is the same type of nonlocal projective tail as in PROJECTIVE_GAUSSIAN_VERSUS_OU_QUARTIC_LOG_OBSTRUCTION.md, not an ordinary OU fourth-order coefficient.

Consequently there is no justified $o(t^2)$ upper on the expected pure Gaussian gap at an actual contact merely by attenuation/amplification covariance matching or the leading nodal gain. The missing sign comparison is the fourth-order/moving-node randomization contribution against the positive same-pair separation term. No new pure global constant, no proof of exact 1, and no strict F19 counterexample result from (1)–(2).
