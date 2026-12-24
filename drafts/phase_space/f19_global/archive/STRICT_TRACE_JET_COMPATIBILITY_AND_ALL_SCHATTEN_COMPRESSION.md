# Strict trace: first-jet spectral compatibility and a compact approximation of the actual signed operator

Companion to SIGNED_ANALYTIC_COMPRESSION_CREATION_WARD_SPECTRAL_PENALTY.md and TERMINAL_STRICT_TRACE_INVERSE_CHISQUARE_LAW.md. This is a precise limitation on a proposed proof strategy plus a new approximation property of its genuine signed operator. It is not a counterexample to F19 or proof that any supercritical optimizer exists.

## 1. Why the currently derived first-jet inequalities alone cannot force zero trace

Use the normalized weighted analytic quotient space $\mathcal A\subset L^2(\nu)$ of the signed-compression note, score $\xi=F'/F$, creation quotient $z$, actual centered operator $K=M_\sigma/(ST)$, nodal Gram $P=4L/(ST)$ and $\mathcal H=I-2K-P$. An actual maximum has
\[
 P\xi=(I-K)\xi,\quad Pz=(I-K)z-d,\quad
 \mathcal H\succeq0,\quad
 \Delta=X/(ST)=-\langle \xi,K\xi\rangle\ge0.
\]
The spectral penalty $\int\lambda^2/(1-2\lambda)\,d\mu_\xi\le\Delta$ is automatically compatible with a purely negative score spectral measure: its integrand is pointwise at most $-\lambda$ for $-1\le\lambda\le0$.

A stronger exact compatibility check can retain the full real Hessian on the creation/annihilation plane, not just the phase-averaged trace. Take the **genuine radial amplitude moments** of the Fock input $F(z)\propto z^u$ for a positive integer $u$:
\[
 \|\xi\|^2=u,\quad\|z\|^2=u+2,\quad
 E z\bar\xi=E z^2=E\xi^2=0,\quad E z\xi=u,\qquad d=z/(u+2).
\]
These all follow by the radial Gamma law and angular integration; $\xi=u/z$. For $d$, the projection of $\bar\xi$ onto the weighted analytic quotient space has angular frequency $+1$, whose one-dimensional analytic direction is $z$, giving the stated formula. This amplitude has the required isotropic probability Fisher matrix, since $E\xi^2=E\bar z^2=0$.

Now make an **abstract first-jet operator assignment**; this is NOT the actual signed Weyl operator of that Fock input. In the orthonormal basis $(\xi/\sqrt u,z/\sqrt{u+2})$ put
\[
 K=\operatorname{diag}(-\Delta/u,(1-\Delta)/(u+2)),\quad
 P=\operatorname{diag}(1+\Delta/u,(u+\Delta)/(u+2)),\qquad
 0<\Delta<\min(1,u).
\]
Include the constant direction with $K1=1,P1=0$ if desired, and extend the centered assignments by zero on its orthogonal complement. Then all the displayed centered Ward rows, signed trace conditions and positivity inequalities hold:
\[
 \mathcal H=\operatorname{diag}(\Delta/u,\Delta/(u+2)),\quad
 -I\preceq K\preceq I/2,\quad
 \langle\xi,P\xi\rangle=\langle z,Pz\rangle=u+\Delta .
\]
The negative score spectral measure is concentrated at $-\Delta/u$, so its spectral penalty is satisfied. The Hilbert-Schmidt budget $1+\Delta^2/u^2+(1-\Delta)^2/(u+2)^2\le4/S^2$ is satisfied, for example at $u=2,\Delta=1/10$ throughout the currently relevant $1<S<1.119172014$.

To check the **complete phase-specific real Hessian on this physical jet plane**, represent the abstract nodal Gram by one circular complex boundary readout $U$ with squared norm $u+\Delta$ and zero self-pseudocovariance, assigning the readout of $\xi$ to $U$ and the readout of $z$ to $-\bar U$ as required by the actual Bopp relation at physical nodes. Then the real nodal cost for $q=\alpha\xi+\beta z$ is $(u+\Delta)|\alpha-\bar\beta|^2/2$. With the normalized second-variation convention of the actual maximum, its real gap lower Hessian is
\[
 \begin{aligned}
 E_\nu(\operatorname{Im}q)^2-\langle q,Kq\rangle
   -\tfrac12(u+\Delta)|\alpha-\bar\beta|^2
 &=\tfrac\Delta2|\alpha+\bar\beta|^2\ \ge0.
 \end{aligned}
\]
Here $E_\nu(\operatorname{Im}q)^2$ is
$[u|\alpha|^2+(u+2)|\beta|^2-2u\operatorname{Re}(\alpha\beta)]/2$.
The exact displacement-null directions $\alpha=-\bar\beta$ are present. This test includes arbitrary real phases of the first jets and their cross terms, not independent score components.

**Scope.** The assignment is only a finite-jet compatibility model; it is not offered as a physical $W_f$ sign kernel, and does not satisfy or test the full Euler equation on every nonlinear shape direction. It shows that combining the first-jet Ward identities, amplitude moment isotropy, compact spectral penalty, and all first-jet real Hessian conditions does not logically force $\Delta=0$. The minimal additional estimate is genuinely signed and whole-state: at the true supercritical contact one needs a reverse sign on $M_\sigma(af,af)$ (equivalently a nonnegative score correlation in the actual $K$), or an actual nonlinear perturbation violating the maximum via $\Delta>0$. No positive-kernel surrogate or reaveraging of these same first jets supplies it.

## 2. The genuine signed compression is much more compact than merely Hilbert-Schmidt

This part concerns the actual operator with its physical sign, not the preceding abstract assignment. Retain any of the closed legitimate analytic quotient spaces in the signed-compression note. Suppose $f$ has the established exponential coherent-amplitude moment: for some $c>0$, $m_c=E_\nu e^{c|z|}<\infty$ (actual localized maxima satisfy this, for example with $c=1/200$ in Bargmann coordinates). Write $A_f(z)=e^{-|z|^2/2}F(z)$, $H=H(f)>0$, $T=H^2$.

For any unit weighted quotient $q$, let $h=qF$. Then $\int |A_h|^2/|A_f|\,d\mu=2H$ and $H(h)\le H$. Using the magnetic-translated analytic submean on a unit disk gives
\[
 |A_f(z)|\le e^{1/2}\int_{B(z,1)}|A_f(u)|d\mu(u)
       \le 2H e^{1/2+c}m_c e^{-c|z|},
\]
and the corresponding squared submean gives
\[
 |A_h(z)|^2\le e\int_{B(z,1)} |A_h(u)|^2d\mu(u)
       \le 4H^2 e^{3/2+2c}m_c e^{-c|z|}=:C e^{-c|z|}.             \tag{1}
\]
For submean, magnetize $h(z+w)$ by $e^{-\bar z w-|z|^2/2}$; its squared magnitude differs from $|A_h(z+w)|^2$ by $e^{|w|^2}$, bounded by $e$ on the unit disk. The same proof works for the modulus of $F$. The estimate extends by closure in the weighted space; $H(h)\le H\|q\|_\nu$ ensures a genuine analytic Fock vector. In particular (1) is a uniform squared bound on the coherent evaluation functional of this weighted Hilbert space.

Let $h_n=\langle n|h\rangle$. Angular integration yields the exact diagonal identity
\[
 \int_{|z|\ge r}|A_h(z)|^2d\mu
   =\sum_{n\ge0}|h_n|^2\,\Pr[\Gamma(n+1,1)\ge r^2]
   \le 2C e^{-cr}(r/c+1/c^2).
\]
For $n\ge m\ge3$, choose $r=\sqrt m/2$. The displayed Gamma probability is at least $1/2$ by the mean $n+1$, variance $n+1$ and Chebyshev, since the lower threshold is at most $(n+1)/4$. Therefore
\[
 \sum_{n\ge m}|h_n|^2
     \le4C e^{-c\sqrt m/2}\big(\sqrt m/(2c)+1/c^2\big).             \tag{2}
\]
A loose elementary bound $H(|n\rangle)\le C_0(n+2)$ suffices (weighted Cauchy using $(1+|z|^2)^{-2}$, which integrates to 1 against $d\mu$, and the first two Gamma moments). Then (2) bounds the H norm of the Fock tail by summing its coefficients by triangle. Absorbing fixed polynomial factors into half the exponential gives constants $C_{c,m_c}$, uniform over unit quotients and over actual maximizers obeying the given exponential moment bound, such that
\[
  \|h-\mathsf P_m h\|_H\le H C_{c,m_c} e^{-c\sqrt m/8},
\]
where $\mathsf P_m$ projects onto the first $m$ Fock modes. We do not claim the projected vector is an admissible weighted quotient (division at zeros may be singular); it is an ordinary finite-H vector.

Define the finite-rank Hermitian operator $K_m$ on the weighted analytic space by the genuine frozen sign pairing
\[
 \langle q,K_m p\rangle=
  \frac{M_\sigma(\mathsf P_m(qF),\mathsf P_m(pF))}{ST}.
\]
Its rank is at most $m$. The universal bilinear H-to-Wigner bounds from compactness and the last tail estimate then give
\[
  \|K-K_m\|_{\mathrm{op}}\le C'_{c,m_c} e^{-c\sqrt m/8}.             \tag{3}
\]
Indeed expand the difference in its two entries and apply $\|W(h,g)\|_1\le\sqrt2 H(h)H(g)$, with $S\ge1$. Hence the actual signed compression belongs to **every Schatten class** $\mathcal S_p$, $p>0$, not just $\mathcal S_2$. The rate is effective but conservative; it is not a practical uniform optimizer search or sign certificate.

A useful trace identity now follows. For any orthonormal basis $(q_j)$ in the weighted analytic space, set $h_j=q_jF$ and $\rho_{\mathcal A}=\sum_j |h_j\rangle\langle h_j|$. The squared evaluation bound (1), by Parseval, bounds $\sum_j |A_{h_j}(z)|^2$ by the same exponential envelope, so $\rho_{\mathcal A}$ is positive trace-class with finite mixed amplitude norm. Its finite-dimensional tails tend to zero in the square-root Husimi integral by dominated convergence; the mixed-state pure-constant bound therefore gives Wigner L1 convergence too. Thus
\[
       \operatorname{tr}K=\frac1{ST}\int\sigma W_{\rho_{\mathcal A}}.
\]
Separating the positive and negative spectral basis vectors gives the stronger general bound $\|K\|_1\le H_{\rho_{\mathcal A}}^2/T$: for each part the absolute signed contribution is at most its actual mixed Wigner L1 norm, and the sum of their squared mixed amplitude norms is at most that of the full frame by vector Minkowski. This does not assert that either signed part is positive before the split.

The compact approximation (3) provides a controlled finite matrix for any *given* actual localized $f$ and its sign; it leaves open the sign of the score Rayleigh in that matrix. In particular trace-class and fast singular-value decay alone cannot turn the negative-eigenvalue spectral penalty into nonnegativity; the preceding compatibility model is finite rank already.
