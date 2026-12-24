# Terminal descendant law: the strict contact branch is not a rare-event obstruction

This is a rank-free necessary implication at an actual ambient F19 maximum with $S>1$, not a proof that such a maximum exists or cannot exist. Coordinates are Bargmann $a=x+iy$, physical vacuum $W_0=e^{-|r|^2}/\pi$. Write $g_{a,s}(z)=F(a+\sqrt{s}z)$, $E(a,s)=SH(g_{a,s})^2-J(g_{a,s})\ge0$, $X(a,s)=N(g_{a,s})-SD(g_{a,s})$, with $N=-\frac14\int\sigma\Delta W$ and $D=H^2\operatorname{Var}_\nu(F'/F)$. Let $t=1-s$, and $a\sim{\rm CN}(0,t)$ as in the exact OU descendant formula.

Assume the true endpoint has $X_*=X(0,1)>0$ (the *strict trace branch*). No assertion about the occurrence of this branch is made.

## 1. Translation curvature and exact small-time profile

Let $L$ be the real $2\times2$ Hessian of the ordinary Bargmann translation gap $a\mapsto E(a,1)$ at 0. By nonnegativity and $E(0,1)=0$, $L\succeq0$; the established tilt trace Ward identity (OU_FLUX_TILT_TRACE_EXACT_IDENTITY.md), using displacement invariance and stationarity along ordinary scaling, gives
\[
 \operatorname{tr}L=2X_* .
\]
The sign and factor use $\Delta_a=\partial_x^2+\partial_y^2$; the ordinary complex translation $a$ is conjugate to the physical linear tilt parameter at $s=1$, without any change in its two real singular values.

Central attenuation gap satisfies $e_0(s)=E(0,s)=o(t)$, by differentiability in the actual finite-H direction of the number operator and stationarity, even if noiseless amplification to $s>1$ is unavailable. Moreover the first two real translation derivatives of $E(a,s)$ converge to those of $E(a,1)$ on a sufficiently small fixed disk as $s\uparrow1$. To justify this last point independently of nodal regularity in a family: translation is exactly a positive linear-exponential tilt of $|A|$ and of the absolute Wigner field after moving the coordinates. The actual optimizer's exponential amplitude moment gives a common strictly smaller exponential moment of the central attenuated Husimi amplitudes and absolute Wigner fields, with convergence in the correspondingly smaller exponentially weighted L1 norms. For Husimi this follows by changing $z$ to $\sqrt{s}z$ and using the extra Gaussian envelope; for Wigner it follows from the positive envelope times the dilated heat representation of the central attenuated field in OU_DESCENDANT_LOSS_CHANNEL_AND_FULLSPACE_TERMINAL.md. Derivatives in $a$ merely insert fixed degree polynomial factors in these Laplace integrals. The argument also works for the zero-free phase chart and does not require differentiating the translating Wigner sign.

A useful nonnegative-function estimate eliminates any need for mixed differentiability with respect to scale. Let $b_s=\nabla_a E(0,s)$. One has $b_s\to0$. On the fixed disk the Hessian in $a$ is bounded by a common constant $K>0$. Testing at $a=-b_s/K$ (inside the disk for large $s$) gives $|b_s|^2\le2K e_0(s)=o(t)$. Therefore uniformly for bounded real $Y$,
\[
 \frac{E(\sqrt t\,Y,1-t)}{t}\longrightarrow
                  \tfrac12 Y^T L Y .                              \tag{1}
\]
On the same compact $Y$ range $X(\sqrt t\,Y,1-t)\to X_*$. This uses continuity of the weighted score/variance expression for $D$ and the signed-Laplacian expression for $N$; the central smooth weighted Wigner derivatives converge, signs converge at all nonzero endpoint values, and analyticity makes that exceptional zero set negligible. Ordinary translations admit the same positive Laplace factors in the Kato flux measure or, equivalently, the signed-Laplacian volume formula. No convergence rate of the zeros is invoked.

## 2. Entire limiting distribution of the normalized gain

Couple all the OU shifts to the same standard Gaussian pair $Z=(Z_1,Z_2)$ with independent variance-one coordinates, by putting $a=\sqrt{t/2}\,Z$. Diagonalize $L$ by a real orthogonal matrix. Its trace is positive, so for Gaussian-almost every $Z$ the quadratic form in (1) is positive. Let $\lambda,1-\lambda$ be the two eigenvalues of $L/(2X_*)$, with $\lambda\in[0,1]$. Then the normalized gain in the desired upper estimate has almost-sure limit in this coupling
\[
       \frac{tX(a,1-t)}{2(1-t)E(a,1-t)}
    \ \longrightarrow\ \frac1{\lambda Z_1^2+(1-\lambda) Z_2^2}.     \tag{2}
\]
It follows, in particular, that the strict branch cannot be disposed of by ignoring a small or vanishing probability set of descendants. For every fixed $C\ge1$,
\[
 \lim_{t\downarrow0}\Pr\!\left[\frac{tX}{2(1-t)E}>C\right]
   =\Pr[\lambda Z_1^2+(1-\lambda)Z_2^2<1/C]\ \ge\ 1-e^{-1/C}.      \tag{3}
\]
To prove the uniform lower bound, set $x=1/C\le1$ and write the quadratic form in polar coordinates as $R^2 m(\theta)$, $R^2$ exponentially distributed with mean 2, independent uniform angle, and
$m(\theta)=\lambda\cos^2\theta+(1-\lambda)\sin^2\theta$ of mean $1/2$. Then the conditional CDF is $\phi(m)=1-e^{-x/(2m)}$, extended by $\phi(0)=1$. Its tangent at $m=1/2$ globally supports it from below on $[0,1]$: $\phi''(m)$ is nonnegative for $m\ge x/4$, nonpositive below, and the tangent's value at 0 is $1+(x-1)e^{-x}\le1$. Convex support on the first interval and concavity of the difference from the tangent on the remaining interval prove the assertion. Average the tangent to get $\phi(1/2)=1-e^{-x}$. At $\lambda=1/2$ equality holds. The continuity of the limiting weighted chi-square CDF justifies the probability limit even if $\lambda=0$ or 1.

In particular at least **39.3469%** of terminal descendants asymptotically exceed coefficient 2, with no lower bound on $X_*$ beyond strict positivity. Also the unweighted mean of the positive part of the normalized gain tends to infinity by Fatou applied to (2): its limiting expectation diverges already for the inverse of $Z_1^2+Z_2^2$, which is smaller. Nevertheless the gap-weighted arithmetic mean tends to 1 by the exact mean descendant derivative: $B(1-t)=tX_*/2+o(t)$ and $\mathbb E_a X\to X_*$. Since the translation gap is analytic and not identically zero for every $s<1$ at a putative supercritical maximum, zero-gap parameter sets have measure zero; thus weighting by $E$ in this assertion is legitimate. In the strict branch an averaged bound that is not gap-weighted is harder, not easier, than the original criterion.

## 3. Exact local PDE and the terminal rescaling

This additional pointwise formula explains the structure without selecting any Gaussian coefficients in a pure-state pencil. For $0<s<1$ let
\[
 h(a,s)=H(g_{a,s})=P_{s/2}|F|(a),\quad
 J(a,s)=P_{s/2}|S_s(F)|(a),\quad
 S_s(F)=\sum_{k\ge0}(-s)^k |F^{(k)}|^2/k!,
\]
where $P_v=e^{v\Delta_a}$, and the identities hold on the Bargmann coordinate. Attenuation with $s<1$ gives a strict Gaussian margin, justifying locally the convergent series, differentiation, convolution and moments; equivalently obtain the Wigner generating identity from coherent dyads. Since $F$ is holomorphic, $\Delta|F|=|F'|^2/|F|$ distributionally and $D=s(h\Delta h-|\nabla h|^2)$. Thus
\[
  (\partial_s-\tfrac14\Delta_a)h^2=D/(2s).
\]
Also $\partial_s S_s=-\Delta_a S_s/4$ and the positive Kato measure for $S_s$ gives
\[
 N(g_{a,s})=\frac s2 P_{s/2}\big(\Delta|S_s|-\sigma_s\Delta S_s\big)(a).
\]
The factor $s/2$ is from the physical scaling $z=\sqrt 2\,r$ and the factor $1/4$ in $N$. Distributional product rules for the positive Gaussian envelope cancel in the nodal correction, without a genericity assumption. Hence $(\partial_s-\Delta_a/4)J=N/(2s)$ and
\[
       (\partial_s-\tfrac14\Delta_a)E=-X/(2s).                       \tag{4}
\]
Integrating (4) across the Gaussian of variance $1-s$ recovers the exact average derivative, but (4) holds throughout the descendant plane.

Where $E>0$ it gives the equivalent potential formula
\[
 \frac{tX}{2sE}
     =t\big[(\partial_t+\tfrac14\Delta_a)\log E
                        +\tfrac14|\nabla_a\log E|^2\big].
\]
Under $a=\sqrt{t}\,y$ set $P(t,y)=t^{-k}E(\sqrt t\,y,1-t)$ for any real scale exponent $k$. Then the exact ratio is
\[
 \frac{tX}{2sE}=k+
 \frac{t\,\partial_t P+(\tfrac14\Delta_y-\tfrac12 y\cdot\nabla_y)P}{P}.
\]
This shows why a mere heat equation or Grönwall estimate in the expectation does not supply the required strict bound: the scale-normalized source contains the full Ornstein–Uhlenbeck spatial generator plus the scale derivative, divided by the genuine positive gap. In the strict branch (1) implies a quadratic spatial profile and the inverse chi-square obstruction (2).

**Remaining necessity.** To implement a terminal upper coefficient less than 2, one must genuinely eliminate the strict trace branch first (or use a different comparison that does not bound the off-contact ratio), since even a typical positive fraction of shifts violate 2 in that branch. No sign inequality establishing $\operatorname{tr} L=0$ has been proved here. The $X_*=0$ branch needs higher-order information; formula (4) does not establish it or the pure F19 endpoint.
