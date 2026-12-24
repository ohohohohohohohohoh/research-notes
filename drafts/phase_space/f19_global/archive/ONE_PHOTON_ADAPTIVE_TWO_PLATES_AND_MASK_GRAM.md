# A finite adaptive two-plate witness and the full real mask Gram matrix

Private working note. The explicit witness below increases the **raw** quotient $J/H^2$ at a subcritical stationary state. It does not violate the inequality $J\le H^2$. Single-quadrature local non-ascent does not even imply ambient local optimality; cross-quadrature terms cannot be dropped in a global scheme.

## 1. Feasible variations at any hypothetical extremizer

Fix an $L^2$-unit full optimizer $f$ for the raw ratio, with $w=W_f$, $J=\int|w|$, $A=A_f$, $H=\int |A|\,d\mu$, $d\mu=dq\,dp/(4\pi)$, $R=J/H^2$, $\sigma=\operatorname{sgn}w$, $\eta=A/|A|$. For finitely many bounded Hermitian real quadrature masks $B_j$ with twice differentiable flows in $M^1$ (e.g. finite Fourier masks of rotated quadratures), form real combinations $B=\sum b_j B_j$. Write $U_j=A_{B_j f}$ and $Z_j=W(B_j f,f)$. First restrict the real coefficient space to those $b$ with $\int|\sum b_j U_j|^2/|A|\,d\mu<\infty$; individual $U_j$ may not satisfy this before forming combinations. Locally, at a Bargmann zero of multiplicity $m$, the Bargmann symbol of $\sum b_j B_j f$ must vanish to order at least $\lfloor m/2\rfloor$ for this integrability criterion. These are linear constraints on the complex jets; separate integrability at infinity is still needed.

Choose a real basis of this admissible coefficient space. Let $\Gamma$ be the regular sign changes, $g=|\nabla w|$ there. The matrix below is necessary positive semidefinite:
$$
\begin{aligned}
 M_{ij}&=R\left(l_i l_j+H\int r_i r_j/|A|\,d\mu\right)
      -\operatorname{Re}\int \sigma W(B_i f,B_j f)\,dq\,dp
      -4\int_\Gamma \frac{\operatorname{Im}Z_i\,\operatorname{Im}Z_j}{g}\,ds,\\
 l_i&=\int\operatorname{Im}(\bar\eta U_i)\,d\mu,\qquad
 r_i=\operatorname{Re}(\bar\eta U_i).
\end{aligned}
$$
To avoid assuming a finite global boundary integral one may first use the last term on a compact regular subset; under the maximizing hypothesis its increasing quadratic forms are bounded and converge. To derive it differentiate in the genuine unitary direction $iBf$. The smooth acceleration cancels from the comparison by full first-order stationarity. The real transverse coherent increment is $r_i$ and the longitudinal one is $-l_i$. The Wigner first derivative is $-2\operatorname{Im} Z_i$ and the moving nodal sign contributes its square divided by $g$ to the coefficient of $t^2$. Any one-sided contributions not captured by regular arcs are nonnegative. Successive separate plates with coefficients $tb_j$ have the same quadratic test, since their acceleration difference cancels by the same first-order equation. Thus the finite optimization is the smallest real eigenvalue of $M$ on the admissible kernel (or the corresponding generalized eigenvalue if a mask penalty norm is fixed). A negative eigenvalue rules out the candidate. Positive semidefiniteness alone is not a global sufficient condition. A nonperturbative equivalent statement appears in EIGHT_FIXED_QUADRATURE_PLATES_COMPLETE_F19_WITNESS.md.

## 2. Raw-ratio quadratic form at one photon

Put $\alpha=e^{-1/2}$, $v=|1\rangle$, $r=(4\alpha-1)/(\pi/2)<1$. This state is first-order stationary by oscillator rotation and scalar phase invariance: the derivative of either raw functional is proportional to $\operatorname{Re}\langle v,\cdot\rangle$. Write the coefficient of $t^2$ in $J(v+t g)-r H(v+t g)^2$ as $Q(g)$. The radial Laguerre calculation of SINGLE_PHOTON_EXCESS_HESSIAN.md, with $-rH^2$ and no mass subtraction, gives after ignoring the scalar direction
$$
 Q(g)=L_0|g_0+\overline{g_2}/\sqrt2|^2+\sum_{k\ge3}L_k|g_k|^2 ,
 \qquad L_0=\alpha-\tfrac12 > 0 .
$$
For direct verification, the independent-mode coefficients are
$$
 L_k=1-(-1)^k I_k+\alpha(k-1)^2/k!-r b_k,\quad
 I_k=\int_0^1 e^{-x/2}L_k^{\rm Lag}(x)dx,\quad
 b_k=\frac{\pi}{4}\binom{2k}{k}2^{-k}.
$$
Here $L_k^{\rm Lag}$ denotes the Laguerre polynomial. Indeed rescale $x=2(q^2+p^2)$: the base symbol is $(x-1)e^{-x/2}$, and cross symbols with mode $k$ have nodal magnitude $e^{-1/2}|k-1|/\sqrt{k!}$ at $x=1$. The angular squared cosine averages to $1/2$. This gives the signed smooth term $1-(-1)^k I_k$ and the displayed nodal term. The coherent transverse second coefficient is $b_k$. Between modes $0,2$ the mixed coefficient of $\operatorname{Re}(g_0g_2)$ is $-\sqrt2\alpha+r\pi/(2\sqrt2)=\sqrt2 L_0$, and the diagonal mode-2 coefficient is $L_0/2$. The quadratic formula is rigorous for finite Hermite sums and for the finite-shift Hermite tangents used here: on an annulus around $x=1$ the simple root argument differentiates the split integral; off it the Wigner remainder is bounded by a constant times the cross-symbol square divided by the base modulus, integrable in the Gaussian tails for finite shifts. The absolute Husimi squared-over-base cost is integrable (one simple coherent zero, Gaussian tails). The angular modal series for the resulting integrals converge absolutely for finite Weyl translates of $|1\rangle$ by their factorial coefficient decay.

We use crude bounds to avoid numerical optimization. One has $L_3=-(4\alpha-1)/4<0$ and $0.1<L_0<0.11$. For $k\ge4$, $|I_k|\le1$ by Laguerre orthogonality and Cauchy on $[0,1]$, and $(k-1)^2/k!\le3/8$. Also $r>0.9$, $b_4=35\pi/32>3.4$, and $b_{k+1}/b_k=(2k+1)/(k+1)\ge9/5$. Therefore
$$
 -L_k \ge 0.65(9/5)^{k-4},\qquad |L_k|\le2^{k+1}\quad(k\ge4).
$$
The latter follows from $r<1$, $b_k\le 2^k$, and the bounded smooth and nodal terms.

## 3. Why every single real finite Fourier mask misses the ascent

First take a real bounded finite Fourier mask $h(Q)$, including any linear combination of arbitrary frequencies. Since $h$ and the real Hermite functions are real in position, $g=ih(Q)|1\rangle$ has coefficients $g_k=i d_k$ with real $d_k$. Its position wavefunction vanishes at $q=0$. Dividing the Hermite expansion at that point by the nonzero vacuum wavefunction gives exactly
$$
 d_0-d_2/\sqrt2=-\sum_{j\ge2}v_{2j}d_{2j},\qquad
 v_{2j}=(-1)^j\sqrt{\binom{2j}{j}}/2^j,\quad |v_{2j}|\le1.
$$
Evaluation is justified by factorial decay for finite Fourier masks; the same implication holds on any stronger graph domain where this expansion and the full second variation are justified. Weighted Cauchy gives
$$
 |d_0-d_2/\sqrt2|^2\le
 \left(\sum_{j\ge2}v_{2j}^2/(-L_{2j})\right)\sum_{j\ge2}(-L_{2j})d_{2j}^2.
$$
The parenthesis is at most $[0.65(1-(5/9)^2)]^{-1}<2.3$. Multiplication by $L_0<0.11$ therefore costs less than the negative higher-mode terms. Every individual $h(Q)$ plate has $Q(ih(Q)v)\le0$; rotation invariance extends this to every *one* quadrature. This assertion concerns the raw ratio and a well-defined second variation, not merely a never-normalized test. It is not an inference for arbitrary nonsmooth masks with uncontrolled Hessian tails. Ambient ascent nevertheless exists already along $g=|0\rangle$, since $L_0>0$.

## 4. Two bounded admissible plates do detect it at a fixed frequency

Let $Q_\theta=(a e^{-i\theta}+a^\dagger e^{i\theta})/\sqrt2$, $\theta=\pi/3$, and $z=k/\sqrt2=1/8$. Take
$$
 B=\sin(kQ)+\sin(kQ_\theta),\qquad g=iBv .
$$
Using $e^{ikQ}=e^{-z^2/2}e^{iza^\dagger}e^{iza}$, only even $m$ occur. The $\sin(kQ)$ coefficient at $m=0$ is $e^{-z^2/2}z$; for even $m\ge2$ it is
$$
 e^{-z^2/2}(-1)^{(m-2)/2}z^{m-1}(m-z^2)/\sqrt{m!}.
$$
In $B$ each coefficient acquires $1+e^{i(m-1)\theta}$. Hence
$$
 |g_0+\bar g_2/\sqrt2|^2=e^{-z^2}\,3z^6/4,\qquad g_4=0 .
$$
For $m\ge6$ bound $|1+e^{i(m-1)\theta}|^2\le4$ and $(m-z^2)^2\le m^2$. After extracting $e^{-z^2}$ the total negative cost is bounded by
$$
 \sum_{m\ge6} 4\,2^{m+1} z^{2m-2}m^2/m!
 \le \frac{25.6 z^{10}}{1-14 z^2/36}<0.007 z^6
 \quad(z=1/8).
$$
The ratio between successive displayed summands is $2z^2(m+1)/m^2$, decreasing for $m\ge6$. The positive term exceeds $0.075 z^6$, so $Q(iBv)>0.068 e^{-z^2}z^6$. Composing the two actual phase plates, in either fixed order, increases the raw ratio for sufficiently small nonzero $t$ by first-order stationarity and the proven second expansion. Both *individual* plates fail the same test by §3. This is explicitly a two-plate escape from a subcritical stationary state, not a counterexample to the endpoint.

**Open issue.** The special node at the origin and the Hermite coefficients make that computation tractable at $|1\rangle$. For a hypothetical supercritical optimizer the currently verified conditions do not ensure any negative eigenvalue of $M$ on its admissible finite-mask combinations. The all-state eight-plate witness reduction is exact at finite amplitude, but does not supply a spectral sign for this local matrix.