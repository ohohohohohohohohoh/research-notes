# Explicit infinite-dimensional Fock subspaces satisfying one-mode F19
Working research note, 2026-12-23. No priority claim. This is not the unrestricted conjecture and supplies no counterexample. The proof uses elementary Laguerre moments, angular harmonics and Gamma concentration; no unreviewed inequality is assumed.

## Theorem
Take any subset Lambda of the integers at least 100 such that, for consecutive m<n in Lambda,
\[
n-m\ \geq\ 4\big(\sqrt{2m+4}+\sqrt{2n+4}\big).
\]
Every density operator supported on the closed linear span of these number states satisfies
\[
\|W_\rho\|_1 \ \leq\ 0.962\,(\int\sqrt{Q_\rho})^2/(8\pi).
\]
In particular the sharp conjectured coefficient holds strictly whenever the right-hand side is finite. All off-diagonal coherences, all coefficient phases and infinitely many occupied levels are allowed; this is not a restriction to diagonal mixtures. An example is Lambda={(10+6j)^2 : j>=0}. Indeed sqrt(2m+4)<=sqrt(2.04)*sqrt(m) for m>=100, while consecutive square roots differ by 6>4 sqrt(2.04). All indices in this particular example are even, but parity is not required: Lambda={(10+7j)^2:j>=0} spans both parities. The numerically rounded 0.962 is deliberately conservative; the explicit expression below is <0.961626. For infinite RHS the assertion is only in the extended sense.

Convention: alpha=(x+ip)/sqrt(2); W_vac=exp(-|r|^2)/pi, Q_pure=|<alpha|psi>|^2/(2pi). Write H(psi)=(4pi)^(-1) integral |<alpha|psi>| dr so B=H^2. For a single number state, H_m=2^(m/2)Gamma(m/2+1)/sqrt(m!). All integrals over the plane are in dx dp.

## Lemma 1: disjoint radial mass for H, without assuming constructive interference
Use a=|alpha|^2=|r|^2/2. Then
\[
H(\psi)=\tfrac12\int_0^\infty
\left\langle\left|\sum_{m\in\Lambda}c_m e^{im\theta}e^{-a/2}
a^{m/2}/\sqrt{m!}\right|\right\rangle_\theta\, da .
\]
At each a, the angular average is at least the absolute value of any individual Fourier coefficient. For any square-summable c the angular series is absolutely convergent for each a, by Cauchy-Schwarz and the exponential series. Hence for each m we have the lower integrand |c_m| e^(-a/2)a^(m/2)/sqrt(m!). This is only used on I_m=[m+2−4 sqrt(2m+4),m+2+4 sqrt(2m+4)]. All I_m are nonnegative for m>=100 and disjoint up to endpoints. The normalized radial measure (2H_m)^(-1) e^(-a/2) a^(m/2)/sqrt(m!) da is Gamma(k=m/2+1, scale 2), whose mean is m+2 and variance 2m+4.

For k>=51 and s=4, the usual Gamma mgf (1−t)^(-k) at unit scale gives two-sided tail outside ±s standard deviations at most
\[
p_*=\exp\{-8/(1+4/\sqrt{51})\}+\exp(-8)<0.006265.
\]
Indeed for d=s/sqrt(k) the upper tail is exp[-k(d−log(1+d))] and the lower tail is exp[-k(−d−log(1−d))]; the first exponent is at least k d^2/(2(1+d)) and the second at least k d^2/2, by integrating t/(1±t). Therefore, by summing integrals on I_m and Tonelli,
\[
 H(\psi)\ \ge (1-p_*)\sum_{m\in\Lambda}|c_m|H_m .
\tag{1}
\]
This argument does not presuppose finiteness of the sum.

## Lemma 2: elementary diagonal and angular cross-Wigner bounds
For m<=n and l=n−m, put u=2|r|^2, phi=e^(-u/2)u^(l/2)sqrt(m!/n!) L_m^l(u). The cross-Wigner kernel is (-1)^m e^(il theta) phi/pi (or reflected theta, which does not affect the estimates). Its L1 norm is (1/2) integral |phi| du; phi^2 du is a probability measure by Laguerre orthogonality. Multiplication by u in the normalized fixed-l Laguerre basis has diagonal 2m+l+1 and off-diagonals −sqrt(m(m+l)), −sqrt((m+1)(m+l+1)).

For m<n, the mean of phi^2 du is s=m+n+1 and the variance is V=mn+(m+1)(n+1). Cauchy-Schwarz with weight (1+(u−s)^2/V) gives
\[
\|W_{mn}\|_1\le \tfrac12(2\pi\sqrt V)^{1/2}
=\sqrt{\pi/2}\,V^{1/4}.
\]
Here the integral of the inverse weight over the half-line is at most pi sqrt(V). Log-convexity of Gamma and its duplication formula give
\[
 H_m^2=\sqrt\pi\,\Gamma(m/2+1)/\Gamma((m+1)/2)\ge\sqrt{\pi m/2}.
\]
For nonzero m−n, the angular average of |Re(z e^{i(m−n)theta})| is (2/pi)|z| exactly for every complex z. Reducing the pair of conjugate matrix entries to twice their real part therefore gives
\[
\frac{\|\operatorname{Re}(e^{it}W_{mn})\|_1}{H_mH_n}
=\frac{2}{\pi}\frac{\|W_{mn}\|_1}{H_mH_n}
\le\frac2\pi(2.0201)^{1/4}<0.760,
\tag{2}
\]
uniformly for m,n>=100 and t real.

For m=n, use the fourth moment estimate from Wang's Fock-state argument (rederived here). With l=0 the five coefficients of u^2 phi_m^0 along m−2 to m+2 are
m(m−1), −4m^2, 6m^2+6m+2, −4(m+1)^2, (m+1)(m+2). The sum of their squares is
\[
P(m)=70m^4+140m^3+170m^2+100m+24.
\]
With weight 1+(u/t)^4, Cauchy-Schwarz gives
\[
\|W_m\|_1^2\le\tfrac14\,t\frac{\pi}{2\sqrt2}(1+P(m)/t^4).
\]
Set t=(3P(m))^(1/4): ||W_m||_1^8<=pi^4 P(m)/1728. Therefore
\[
\|W_m\|_1/H_m^2\le [P(m)/(108 m^4)]^{1/8}\le
 A=[71.41710024/108]^{1/8}=0.9496144338\ldots.
\tag{3}
\]
The max bound follows term-by-term monotonicity of P(m)/m^4 for m>=100. For related prior work see [F19 and Wang's contribution](https://openquantumproblems.com/p/F19). The moment polynomial, unlike the sparsity deduction, is already known.

## Conclusion, including infinite coherences
Write x_m=|c_m| H_m. By the triangle inequality, (2), and (3), for each finitely supported vector (normalized or not),
\[
\|W_\psi\|_1\le A\sum_m x_m^2+2(0.760)\sum_{m<n}x_mx_n\le A(\sum_m x_m)^2 .
\]
Combining (1) gives the constant A/(1−p_*)² <0.961626<0.962. There are no neglected cross terms.

If H(psi)<infinity, (1) gives sum x_m<infinity. Truncate the vector without renormalizing. Its density operators converge in trace norm, so W converges pointwise by bounded displaced parity. Fatou and the finite-coefficient estimate in terms of partial sums x_m (not H of the truncations) now establish the same inequality for the infinite state. For a density matrix, take its spectral decomposition. Pointwise convergence of W of positive spectral partial sums follows likewise. Its Wigner L1 norm is convex and B(rho) is concave and homogeneous: sqrt(Qrho(r)Qrho(s)) dominates the sum of the analogous terms for weighted spectral components by Cauchy-Schwarz. Double integration and Fatou give the same constant, including countably infinite rank. Displacements of these subspaces obey the same bound by covariance.

This excludes one amplitude-independent, infinite-support family with shot-noise-scale gaps. It does not exclude sparsity with smaller or varying gaps outside the above criterion, growing densely occupied windows, or a counterexample on the full one-mode space.