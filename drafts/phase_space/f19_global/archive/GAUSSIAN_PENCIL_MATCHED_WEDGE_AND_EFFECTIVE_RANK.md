# Gaussian pure-state pencils: a matched wedge and a quantitative mixed-state bound

Working derivation for one mode. No proof of the pure sharp constant and no counterexample are claimed. All phase-space measures below are fixed by $W_0(r)=e^{-|r|^2}/\pi$ in physical $r=(q,p)$, $[Q,P]=i$, and $H(f)=\frac12\int |A_f(z)|\,d\mu(z)$ with $A_f(z)$ the coherent amplitude and $d\mu=d^2z/\pi$. Write $S=\sup_{f\ne0}\|W_f\|_1/H(f)^2$. Only the separate numerical mixed-state corollary uses the project's current bound $S<1.119172014$.

## 1. The Gaussian superposition test, without nodes or inverse weights

Take a positive trace-class state $\rho=\sum_{j}|f_j\rangle\langle f_j|$, not necessarily normalized, with finite $H_\rho=\frac12\int\sqrt{Q(z)}\,d\mu$, $Q=\sum_j |A_{f_j}|^2$. Let $v(z)$ be its normalized coherent-amplitude vector $(A_{f_j}(z))_j/\sqrt{Q(z)}$, arbitrary where $Q=0$, $\nu(dz)=\sqrt Q\,d\mu/(2H_\rho)$ and $B=\int vv^*\,d\nu$. $B$ is positive trace one; changing the purification is an isometry on its effective support and does not change its nonzero spectrum.

Draw independent standard circular complex Gaussians $X_j$ (mean zero, unit variance) and form the genuine one-mode pure vector $h=\sum_j X_j f_j$ (its random norm is intentional). Pointwise the coherent amplitudes are jointly complex Gaussian. For two unit-variance standard circular Gaussians whose squared absolute correlation is $u$, put $g(u)=\mathbb E|X|\,|Y|$. Then
\[
 \frac{\mathbb E H(h)^2}{H_\rho^2}
 =\iint g(|v(z)^*v(y)|^2)\,d\nu(z)d\nu(y)
 \le \frac\pi4+(1-\frac\pi4)\operatorname{tr}B^2.                 \tag{1}
\]
For clarity, use the orthonormal Laguerre polynomials $L_k$ in the unit exponential law and $a_k=\int_0^\infty\sqrt{x}L_k(x)e^{-x}\,dx$. Their generating function and the two-variable Gaussian Laplace transform give $\mathbb E[L_n(|X|^2)L_m(|Y|^2)]=\delta_{nm}u^n$: the bivariate generating function is $1/(1-ust)$. Thus $g(u)=\sum_{k\ge0}a_k^2u^k$, $\sum a_k^2=1$ by Parseval, $a_0^2=\pi/4$. Since $u^k\le u$ for $k\ge1$, (1) follows. One can retain more positive terms without sampling Gaussians; $a_1^2=\pi/16$. Infinite-dimensional ensembles follow by convergence of the Gaussian series in mean squared Hilbert norm (and almost surely) and Gaussian Fubini; $\mathbb E H(h)^2\le H_\rho^2$ is finite. The expected Wigner function is $W_\rho$, by the displaced-parity trace representation.

Convexity of $J=\|\cdot\|_1$ and the pure-state inequality with its *actual* best constant give
\[
  J(\rho)\le\mathbb E J(h)\le S H_\rho^2\,[\pi/4+(1-\pi/4)\operatorname{tr}B^2].            \tag{2}
\]
This is tighter than the bare mixed-state convexity estimate. In particular $\operatorname{tr}B^2\le 1/2$ guarantees $J(\rho)/H_\rho^2<0.999083830$, with no assumptions on the phase, zeros or tails beyond finiteness. This is a sufficiency test on $B$, not on ordinary spectral rank or laboratory purity.

The effective rank condition is attainable on **every** $m$-dimensional subspace of finite-$H$ vectors. In an orthonormal basis with amplitude column $b(z)$, minimize $\frac12\int\sqrt{b^*Cb}\,d\mu$ over positive $m\times m$ matrices $C$ with $\det C=1$. The functional tends to infinity at the boundary since it dominates $\sqrt{\lambda_{\max}(C)}$ times the minimum $H$ of a unit combination, which is positive by compactness. At a minimum take $C_t=C^{1/2}e^{tL}C^{1/2}$ for trace-zero Hermitian $L$. The logarithmic differential is $\frac12\operatorname{tr}(LB)$, so $B=I/m$. This gives (2) with $1/m$ for that mixed state; it does not prove (2) with $1/m$ for every choice of weights.

Quantitative concentration: if $J(\rho)\ge(1-\epsilon)S H_\rho^2$, then $1-\lambda_{\max}(B)\le1-\operatorname{tr}B^2\le\epsilon/(1-\pi/4)$. Project the purification onto a leading eigenvector of $B$, yielding $\rho=|g\rangle\langle g|+R$, $R\ge0$. Jensen gives $H_R/H_\rho\le\sqrt{1-\lambda_{\max}(B)}$. In particular $\operatorname{tr}R\le H_R^2$, by $H_R\ge\sqrt{\operatorname{tr}R}$ (componentwise pure $H\ge\|\cdot\|$, followed by integral Minkowski). These are quantitative statements about mixed near-maximizers, not an exclusion of pure ones.

## 2. An exact scale-dependent comparison on an actual pure candidate

Choose just $f_1=f$, $f_2=\sqrt t\,h$ with $h=(a-c)f$, $a$ annihilation, $c\in\mathbb C$, $t>0$. Assume $h$ has finite norm and $H$ and that the derivatives below exist; an actual localized maximizer meets these hypotheses. Set $w=W_f$, $v=W_h$ and $w_\times=W(h,f)$. Write
\[
 d=w v-|w_\times|^2=\tfrac18(4w^2+w\Delta w-|\nabla w|^2).                             \tag{3}
\]
Subtracting $cf$ from $af$ leaves the Gram determinant unchanged. For $c=0$, the Bopp identities give $W(af,f)=(r_++\partial_+/2)w/\sqrt2$ and $W_{af}=\frac12[(|r|^2+1)w+r\cdot\nabla w+\Delta w/4]$, where $r_+=q+ip$ and $\partial_+=\partial_q+i\partial_p$ (conjugate both if using the opposite convention). Expanding proves (3). In particular $d=-|\nabla w|^2/8$ at every zero of $w$; no regularity of the nodal set was used. One cannot replace $d$ by $-|d|$ everywhere: at the origin of $f=|0\rangle+\eta|3\rangle$, $0<|\eta|<1$, both $w$ and $W_{af}$ are positive and the cross vanishes.

The local rank-two Hermitian Wigner matrix of $(f,\sqrt{t}\,h)$ has trace $b=w+t v$ and determinant $p=td$. By unitary invariance, the random quadratic form giving the Wigner value is the sum of its two eigenvalues times independent unit exponentials. Integration gives
\[
 \mathbb E|W_{X f+\sqrt t\,Yh}(r)|=\Psi(b,p)=
 \begin{cases}|b|,&p\ge0,\\(b^2-2p)/\sqrt{b^2-4p},&p<0.\end{cases}                    \tag{4}
\]
Indeed for eigenvalues $u,-v$ with $u,v>0$, the expected minimum of $uE_1,vE_2$ is $uv/(u+v)$, giving $\mathbb E|uE_1-vE_2|=(u^2+v^2)/(u+v)$. Formula (4) includes the strict convexity gain near actual Wigner zeros, without assuming every zero is regular or following its motion. The gap over the frozen mixed field is $(\sqrt{b^2-4p}-|b|)^2/(2\sqrt{b^2-4p})$ whenever $p<0$.

On the Husimi side let $F$ be the Bargmann symbol of $f$, $\xi=F'/F$, $l_z=1+t|\xi(z)-c|^2$, and $q_z=|A_f(z)|^2l_z$. The product defining $q_z$ is read by continuity at zeros. In the double integral (1),
\[
 1-|v(z)^*v(y)|^2
   =\frac{t|\xi(z)-\xi(y)|^2}{l_zl_y}.                                                  \tag{5}
\]
This is the two-vector determinant identity for $(1,\sqrt t(\xi-c))$. If preferred, use $A_f(z)A_{af}(y)-A_{af}(z)A_f(y)$ in the numerator before division, eliminating score singularities everywhere. Consequently a genuine pure maximizer of ratio $S$ must satisfy for all $t,c$ the completely specified inequality
\[
 \int \Psi(w+t W_h,td)\,dr
 \ \le\ \frac{S}{4}\iint\sqrt{q_zq_y}\;
       g\!\left(1-\frac{t|\xi(z)-\xi(y)|^2}{l_zl_y}\right)d\mu(z)d\mu(y).               \tag{6}
\]
For a trial input of ratio $R=J(f)/H(f)^2$, if the left side exceeds the right with $S$ replaced by $R$, some pure vector in the pencil has strictly higher ratio. This is an analytic, finite-amplitude ascent test: the integrands use no arbitrary masks or nonphysical phase-space surrogate. It also extends verbatim to any two finite-$H$ inputs, using their actual $2\times2$ Wigner matrices and coherent Gram matrix. For example a physical displaced copy is allowed without a reciprocal density condition.

What remains open: the same lowering wedge appears in (3) and (5), but the former averages the *signed* phase-space determinant and the latter uses a positive two-point determinant. Their variance weights differ. Keeping the exact gains rather than a chord or frozen mask removes a relaxation; it does not determine their ordering. No proof has been found that an $S>1$ optimizer must violate (6) for some $t,c$. At a pure input $B$ already has rank one, so (2) alone cannot improve the general pure-state upper bound.
