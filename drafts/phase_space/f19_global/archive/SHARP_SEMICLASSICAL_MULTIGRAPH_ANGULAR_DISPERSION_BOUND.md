# A sharp universal semiclassical constant for finite superpositions of one-mode Lagrangian graphs

Private F19 working result, 24 December 2026. This is an asymptotic theorem for fixed input envelopes and phases; it does **not** give the all-single-mode bound at finite oscillation or a physical counterexample. The result treats even lambda-dependent Gaussian optimization, arbitrary fixed complex Schwartz envelopes, and interference between different graphs in the same spatial region.

## Statement

Use physical quadratures [Q,P]=i, $W_f(q,p)=\pi^{-1}\int f(q+y)\overline{f(q-y)}e^{-2ipy}\,dy$, $J(f)=\|W_f\|_1$. For a unit centered pure Gaussian $g_{a,c}(x)=(a/\pi)^{1/4}\exp[-(a-ic)x^2/2]$, $a>0,c\in\mathbb R$, define $H_{a,c}(f)=(4\pi)^{-1}\int|\langle D(q,p)g_{a,c},f\rangle|\,dq\,dp$. Weyl translations of the window do not change this norm. The family is all pure Gaussian windows up to phase and translation, hence $H_*(f)=\inf_{a,c}H_{a,c}(f)$ equals the infimum of the ordinary coherent-amplitude norm over metaplectic coordinate choices.

Consider $f_\lambda(x)=\sum_{j=1}^m A_j(x)e^{i\lambda\phi_j(x)}$, $\lambda\to+\infty$, with fixed nonzero $A_j\in\mathcal S(\mathbb R)$, real polynomials $\phi_j$, and all differences $\phi_j-\phi_k$ nonconstant for $j\ne k$. Assume there is no single $b\in\mathbb R$ with $\phi_j''=b$ throughout the nonzero amplitudes of all branches. For one branch it suffices that its phase has degree at least three. Arbitrary $\lambda$-dependent normalization cancels from the following ratio. Then
\[
 \limsup_{\lambda\to\infty}\frac{J(f_\lambda)}{H_*(f_\lambda)^2}
 \le C_{\mathrm{graph}}=
 \frac{2\sqrt2}{\pi}\frac{\Gamma(3/4)}{\sqrt\pi\,\Gamma(5/4)}
 =0.686725060388818\ldots .
\]
This constant is optimal across this class of families even if only single monotone-curvature cubic phases with smooth compactly supported real amplitudes are allowed. In particular, for each fixed such family, F19 at constant 1 holds strictly at all sufficiently large $\lambda$, after arbitrary (even $\lambda$-dependent) metaplectic maps. The threshold is not uniform in the envelopes and no finite threshold is certified here.

## 1. Absolute Wigner mass: real paired stationary-phase gain

Write $\widehat v(\omega)=\int v(y)e^{-i\omega y}dy$, $\|v\|_{\mathcal A}=(2\pi)^{-1}\int|\widehat v|$. Slicing by $q$ expresses $J=\int dq\,\|\sum_{jk} b_{jk,q}e^{i\lambda d_{jk,q}}\|_{\mathcal A}$, where
\[
 b_{jk,q}(y)=A_j(q+y)\overline{A_k(q-y)},\qquad
 d_{jk,q}(y)=\phi_j(q+y)-\phi_k(q-y).
\]
The $(-y,k,j)$ term is the complex conjugate of $(y,j,k)$. We claim
\[
 \limsup_{\lambda\to\infty}J/\sqrt\lambda
 \le \frac1{\pi\sqrt{2\pi}}\sum_{j,k}\int dx\,dx'\,
 |A_j(x)A_k(x')|\sqrt{|\phi_j''(x)-\phi_k''(x')|}. \tag{1}
\]
To see the constant, use a smooth compactly supported cutoff on one interval of **positive** $y$ on which $d''$ is bounded away from zero, and its mirror on the conjugate term. For that pair, at $\omega=\lambda s$ the Fourier transform is twice the real part of the integral over positive $y$. On the interval $d'$ is strictly monotone; where $y_s=(d')^{-1}(s)$ exists, ordinary one-dimensional stationary phase gives
\[
 (2\pi/\lambda)^{1/2}\frac{b(y_s)}{\sqrt{|d''(y_s)|}}\,
 e^{i\lambda(d(y_s)-s y_s)+i\pi\operatorname{sgn}(d'')/4}
\]
for the positive half, with $b$ here including its cutoff. Pointwise small remainders on a bounded frequency interval also vanish in the rescaled $L^1(ds)$ norm: the second-derivative estimate bounds $\sqrt\lambda|\widehat v(\lambda s)|$ uniformly there and beyond a fixed larger interval two integrations by parts give $O(\lambda^{-2}(1+|s|)^{-2})$. Vanishing at or beyond cutoff endpoints causes no extra terms. Because the derivative of $d(y_s)-s y_s$ is $-y_s\ne0$, the oscillatory absolute real part averages to $2/\pi$ of the modulus. This follows from the absolutely convergent Fourier series of $|\cos|$ and Riemann-Lebesgue after a change of frequency variable; the additional measurable phase of $b$ is harmless and zero-amplitude sets may be ignored. Changing back from $s$ to $y$ gives paired mass divided by $\sqrt\lambda$ tending to $(2/\pi)(2/\sqrt{2\pi})\int_{y>0}|b|\sqrt{|d''|}\,dy$.

Here is a precise treatment of possible caustics. For fixed $q,j,k$ and a compact truncation in $y$, a nonzero polynomial $d''$ has finitely many zeros, so remove smooth $\epsilon$ neighborhoods of them and of $y=0$. If $d''$ is identically zero the phase is affine and the smooth full pair or smooth cutoffs have bounded $\mathcal A$ norm independent of $\lambda$. (Terms with $j\ne k$ can first be grouped with their conjugates.) For a smooth bump of width $O(\epsilon)$ centered at $y_0$, dilate to width one and demodulate by the affine tangent to $d$ at $y_0$. The Fourier inequality $\|v\|_{\mathcal A}\le C(\|v\|_2\|v'\|_2)^{1/2}$ follows from Cauchy-Schwarz with weight $1+(\omega/R)^2$ and optimizing $R$. It bounds each removed term by $C_b(1+\sqrt\lambda\,\epsilon\sqrt{\sup|d''|})$, locally uniformly as $\epsilon\downarrow0$. Thus after division by $\sqrt\lambda$ no mass is lost when the finitely many removed widths go to zero. With a smooth even partition near zero the remainder is paired before applying that bound; no discontinuous half-line cutoff is used. On the retained positive intervals take nonnegative cutoffs adding to one, mirror at negative $y$; use the triangle inequality across independent branch pairs. At fixed $q$ the tails removed at $|y|\ge R$ have limsup rescaled norm at most $C(\|b_{\rm tail}\|_2\|d' b_{\rm tail}\|_2)^{1/2}\to0$, by the same Fourier inequality. Uniform domination in $q$ for the original whole expression divided by $\sqrt\lambda$ follows from Schwartz decay of $b_{jk,q}$ jointly in $(q,y)$ and polynomial growth of $d'$. We may integrate the limsup. Replacing the sum over positive $y,j,k$ by half the full integral via exchange of endpoints, and using $dq\,dy=dx\,dx'/2$, proves (1).

For one branch with strictly monotone $\phi''$, there is just one positive saddle for each regular $s$ at each $q$. On a connected trimmed positive interval one cutoff suffices; smooth truncations and the above small-error bound prove **equality in (1)** in the limit. In particular this applies to $\phi=x^3/6$, for which $d''(y)=2y$. Degenerate saddles have not been evaluated by a nondegenerate formula.

## 2. Gaussian-window cost on the relevant scales

Suppose $a/\lambda\to t\in(0,\infty)$ and $c/\lambda\to\beta\in\mathbb R$. Then
\[
 \frac{H_{a,c}(f_\lambda)}{\lambda^{1/4}}
 \longrightarrow
 \frac{(t/\pi)^{1/4}}{2}
 \sum_j\int |A_j(q)|[1+((\phi_j''(q)-\beta)/t)^2]^{1/4}\,dq.       \tag{2}
\]
Indeed the window-overlap at fixed $q$ is a Fourier transform of $f_\lambda(x)\overline{g_{a,c}(x-q)}$; its integrated modulus contributes $1/2$ times the $\mathcal A$ norm. Set $y=\sqrt a(x-q)$ and remove the constant and linear phase for each branch. Apart from $(a/\pi)^{1/4}$ its profile converges in $H^1(dy)$, hence in $\mathcal A$, to
$A_j(q)\exp[-(1-i(\phi_j''(q)-\beta)/t)y^2/2]$. Taylor's theorem and dominated convergence apply to the Gaussian-weighted function and first derivative since $\lambda/a$ and $|c|/a$ stay bounded, and polynomial phases have polynomial derivative bounds. On every such sequence the $H^1$ norms admit an integrable bound in $q$ because $\langle q\rangle\lesssim\langle q+y/\sqrt a\rangle\langle y\rangle$ ($a\ge1$), each Schwartz amplitude can absorb arbitrary powers of $\langle q\rangle$, and the centered derivative of the phase after rescaling is polynomially bounded in $(q,y)$. For a.e. $q$ the slopes $\phi_j'(q)$ are distinct, so the demodulated packets in the scaled Fourier coordinate have centers $\lambda\phi'_j(q)/\sqrt a$ separated by distances tending to infinity. Their Fourier $L^1$ norms therefore add up to $o(1)$ error, regardless of the different constant phases (approximate the finitely many fixed limiting packets in $L^1$ by compactly supported functions). Finally the Fourier algebra norm of $\exp[-(1-iu)y^2/2]$ is $(1+u^2)^{1/4}$. Integration gives (2).

## 3. No cheaper singular Gaussian window escapes

We show that on any sequence for which $H_{a,c}(f_\lambda)/\lambda^{1/4}$ is bounded, $a/\lambda$ stays bounded above and away from zero and $|c|/\lambda$ stays bounded. First $\|v\|_{\mathcal A}\ge\|v\|_\infty$ implies $H_{a,c}\ge(a/\pi)^{1/4}\int |f_\lambda(q)|dq/2$. The latter $L^1$ integral is bounded below: $\|f_\lambda\|_\infty$ is uniformly bounded and $\|f_\lambda\|_2^2\to\sum_j\|A_j\|_2^2>0$ by oscillatory cancellation for each nonconstant polynomial phase difference. Thus $a=O(\lambda)$ on such a sequence.

Select two small fixed spatial intervals, possibly from different branch indices, where the associated $|A_j|$ is bounded below and the two ranges of $\phi_j''$ are separated by a positive gap. This is possible by hypothesis. Avoid the finitely many roots of any $\phi_k'-\phi_j'$ for $k\ne j$, shrinking the intervals so all these slope differences stay bounded away from zero there. For each $c,\lambda$ at least one of the two intervals and its branch $j$ has
$|\lambda\phi_j''-c|\ge\delta(\lambda+|c|)$ throughout; for bounded $|c|/\lambda$ use the curvature gap, and for large $|c|/\lambda$ this follows directly. All interval and derivative constants below are fixed.

For $a\ge1$ take $q$ throughout a fixed central subinterval thereof and a smooth nonnegative bump $\chi$ of width $\rho=d/\sqrt a$ around $x=q$, with $d>0$ fixed and sufficiently small. Use as Fourier-dual test $h(x)=\chi(x)A_j(x)e^{i\lambda\phi_j(x)}\overline{g_{a,c}(x-q)}$, with $v(x)=f_\lambda(x)\overline{g_{a,c}(x-q)}$. In $\langle v,h\rangle$ the self term is at least $k a^{1/2}\rho$; every cross term is $O(a^{1/2}/\lambda)$, by integration by parts against $\lambda(\phi_k-\phi_j)$ and bounds on the total variation of the bump envelope. These constants are uniform in $q,a$. Since $a=O(\lambda)$, $\lambda\rho\to\infty$. On the other hand the second-derivative van der Corput estimate (applied also with the arbitrary Fourier linear term) gives $\|\widehat h\|_\infty\le C a^{1/4}(\lambda+|c|)^{-1/2}$, because the window-bump amplitude has bounded-variation norm $O(a^{1/4})$. Plancherel duality $|\langle v,h\rangle|\le\|v\|_{\mathcal A}\|\widehat h\|_\infty$ now gives after integrating $q$ the lower bound $H_{a,c}\ge k a^{-1/4}\sqrt{\lambda+|c|}$.

If $a\le1$, put the bump in a fixed interior portion of the selected interval, and integrate over $|q|\le1/\sqrt a$. The shifted Gaussian modulus is bounded above and below by constant multiples of $a^{1/4}$ throughout the bump, with same order of total variation. The same dual probe gives $\|v\|_{\mathcal A}\ge k a^{1/4}\sqrt{\lambda+|c|}$ before integrating over $q$; thus the same lower bound for $H_{a,c}$ follows. This proves the claimed compactness of scaled window parameters. No inverse Fourier norm of the full multi-branch wavefunction is being bounded by a single branch pointwise without controlling the cross terms.

An $O(\lambda^{1/4})$ trial cost exists by (2) with $a=\lambda,c=0$. Hence approximate minimizers of $H_*$ have convergent parameter subsequences on the above scales (choose additive $o(\lambda^{1/4})$ errors), and (2) applies to them.

## 4. Angular dispersion gain and sharpness

For fixed $t,\beta$, put $u=(\phi_j''(x)-\beta)/t$, $\theta=\arctan u$ modulo $\pi$, and let $\mu$ be the probability measure on $\mathbb R/\pi\mathbb Z$ obtained by pushing forward the combined positive measure $\sum_j |A_j(x)|(1+u^2)^{1/4}dx$ and dividing by its total mass. Then
\[
 \frac{\sqrt{|u-v|}}{(1+u^2)^{1/4}(1+v^2)^{1/4}}
 =|\sin(\theta-\vartheta)|^{1/2}.
\]
Divide (1) by the square of (2), giving $(2\sqrt2/\pi)\iint |\sin(\theta-\vartheta)|^{1/2}d\mu d\mu$ as an upper bound on each subsequential ratio.

The double integral is maximized by normalized Haar measure. For completeness write $|\sin(\theta-\vartheta)|^{1/2}=2^{-1/2}(2-2\cos(2\theta-2\vartheta))^{1/4}$. For $x\ge0$, $x^{1/4}=c\int_0^\infty(1-e^{-vx})v^{-5/4}dv$ with $c>0$. The kernel $e^{-v(2-2\cos(2\theta))}$ has nonnegative Fourier coefficients (expand $e^{v e^{2i\theta}}e^{v e^{-2i\theta}}e^{-2v}$, absolutely convergent). Consequently its $\mu\otimes\mu$ average is at least its Haar average because each nonconstant term is a nonnegative coefficient times $|\widehat\mu(k)|^2$. Integrating the reversed inequality for $1-e^{-vx}$ proves the claim; its Haar value is $\pi^{-1}\int_0^\pi\sqrt{\sin t}\,dt=\Gamma(3/4)/(\sqrt\pi\Gamma(5/4))$. Combining with the compactness in section 3 proves the theorem.

For sharpness take $\phi(x)=x^3/6$, $t=1,\beta=0$ so that $u=x$. Choose smooth nonnegative compact cutoffs $A_R(x)=\chi(x/R)(1+x^2)^{-5/4}$, $0\le\chi\le1$, $\chi=1$ near zero. For each fixed $R$, (1) is an equality in the large-$\lambda$ limit and (2) is exact; for the chosen windows, their ratio tends to exactly the above angular double integral times $2\sqrt2/\pi$. As $R\to\infty$ the curvature weight before normalization tends in $L^1$ to $(1+x^2)^{-1}\,dx$ and the angle distribution tends to Haar, so this approaches $C_{\rm graph}$. Using $H_*\le H_{\lambda,0}$ only improves these lower witnesses, while the universal bound already applies to each fixed $R$. The construction takes first $\lambda\to\infty$ and then $R\to\infty$; it is not a claim of uniform convergence in arbitrary varying envelopes.

## Independent normalization check / scope

For $A(x)=\pi^{-1/4}e^{-x^2/2}$ and $\phi=x^3/3$, (1) exactly yields $J/\sqrt\lambda\to2\sqrt2\,\Gamma(3/4)/\pi^{3/2}=0.622449295792497\ldots$. Independently, here each physical $q$ slice reduces to the same absolute Fourier norm of $e^{-y^2+2i\lambda y^3/3}$, with Gaussian density in $q$ after its linear carrier is removed. The Airy transform gives $J=e^{-\tau^3/3}\int e^{\tau z}|\operatorname{Ai}(z)|\,dz$ for $\tau=(2\lambda)^{-2/3}$. The standard real negative-tail Airy asymptotic and $|\sin|$ mean $2/\pi$ give the same constant. The proof above does not use this check.

This does not treat arbitrary evolving envelopes/branch counts, all semiclassical states or the remaining F19 intermediate compact optimizers. All numerical decimals shown are evaluations of proved exact constants, not evidence for their signs or for the all-state conjecture.