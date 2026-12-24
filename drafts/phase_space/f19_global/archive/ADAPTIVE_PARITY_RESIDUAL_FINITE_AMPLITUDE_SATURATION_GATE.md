# Adaptive parity-residual pencils: a whole-space finite-amplitude saturation test
*Private F19 proof work, not a proof of the sharp ratio.*

## 1. Adaptive test stays in the original one-mode variational problem

Use physical $[Q,P]=i$, $W_0=e^{-|r|^2}/\pi$, $A_f(r)=\langle r|f\rangle$, and $d\mu_H=dr/(4\pi)$. Write $J=\int |W_f|$, $H=\int|A_f|d\mu_H$, and $T=H^2$. Suppose $S>1$ is attained; choose an optimizing $f$ with $\|f\|_2=1$ and $\sigma=\operatorname{sgn}W_f$. Its localization ensures that $Qf,Pf$ are finite-H states. Use the Hilbert subspace $K=\operatorname{span}\{f,Qf,Pf\}$. For every regular crossing $r_0\in\Gamma=\{W_f=0,\ \nabla W_f\ne0\}$ define
$$
 \mathfrak s(r_0)=\|P_K R_{r_0} f\|_2^2,\qquad
 g_{r_0}=(I-P_K)R_{r_0}f .
$$
Here $R_{r_0}$ is displaced parity. All these $g$ are genuine finite-H vectors, independently of inverse coherent-amplitude integrability. The polarized physical Wigner convention gives the exact addressed-node residual:
$$
        W(g_{r_0},f)(r_0)=\pi^{-1}\langle R_{r_0}f,g_{r_0}\rangle
                          =(1-\mathfrak s(r_0))/\pi .
$$
The earlier audited CCR theorem says $\sup_\Gamma\mathfrak s<1$ at a hypothetical actual supercritical optimizer. Therefore every such addressed probe is nonzero on its addressed node. It is important that the projection removes the actual Hilbert linear jets, not a phenomenological tangent mask.

## 2. Exact phase-circle average with a global correlation charge

For any finite-H test $g$ write $w=W_f$, $d=W_g$, $Z=W(g,f)$. Consider the finite perturbation $f+t e^{i\theta}g$, with $t>0$ and $\theta$ uniform on the circle. Define
$$
 m(a,b)=\frac1{2\pi}\int_0^{2\pi}|a+b\cos\theta|d\theta
       =\begin{cases}
            |a|,&|a|\ge b,\\
            \frac{2}{\pi}[\sqrt{b^2-a^2}+|a|\arcsin(|a|/b)],&|a|<b,
         \end{cases}
$$
for $a$ real and $b\ge0$. In particular $m(a,b)\ge 2b/\pi$ and $m(a,b)\ge|a|$. The Wigner expectation is exactly $\int m(w+t^2d,2t|Z|)dr$.

For the coherent side, let
$$
 b_t(z)=\sqrt{|A_f(z)|^2+t^2|A_g(z)|^2},\quad
 M_t=\int b_t\,d\mu_H,\quad d\rho_t=b_t\,d\mu_H/M_t,\qquad
 \gamma_t(z)=\frac{2t A_g(z)\overline{A_f(z)}}{b_t(z)^2}.
$$
Values on the common zero set are irrelevant; $|\gamma_t|\le1$. Put $k_\theta(z)=\sqrt{1+\operatorname{Re}(\gamma_t(z)e^{i\theta})}$. There is an exact nonnegative correlation deficit
$$
 {\mathbb E}_\theta H(f+t e^{i\theta}g)^2
 =M_t^2\left[1-\frac12{\mathbb E}_{z,y\sim\rho_t}{\mathbb E}_\theta
                          (k_\theta(z)-k_\theta(y))^2\right].
$$
Indeed each $\mathbb E_\theta k_\theta^2=1$, and simply expand the square under the double integral. The identity holds at finite amplitude including multiple Bargmann zeros. Since $k_\theta(z)+k_\theta(y)\le2\sqrt2$,
$$
 \mathbb E_\theta (k_\theta(z)-k_\theta(y))^2
 \ge\frac1{16}|\gamma_t(z)-\gamma_t(y)|^2.
$$
Thus a computable positive correction is
$$
          {\mathbb E}_\theta H(f+t e^{i\theta}g)^2
          \le M_t^2[1-\operatorname{Var}_{\rho_t}(\gamma_t)/16].
$$
Here $\operatorname{Var}(\gamma)=\mathbb E|\gamma-\mathbb E\gamma|^2$. The precise complex correlation matters; simply bounding the coherent sum by its pointwise RMS discards this term.

At the actual maximizing state, with the full signed mask retained, define
$$
 \mathcal C_t(f,g)=\frac{S[M_t^2-T-M_t^2\operatorname{Var}_{\rho_t}(\gamma_t)/16]
                       -t^2\int \sigma W_g\,dr}{t^2}.
$$
The exact finite-amplitude comparison using $J=ST$ gives, for **every** $g$,
$$
 \mathcal C_t(f,g)\ \ge\
 \frac1{t^2}\int[m(w+t^2W_g,2t|W(g,f)|)-\sigma(w+t^2W_g)]\,dr\ \ge0.       \tag{1}
$$
No expansion of $H$ or small-t sign regularity at infinity has been used. One can replace the variance lower bound by the exact correlation charge above, yielding a stronger $\mathcal C_t$.

## 3. A precise sufficient missing inequality for Route C

On a compact regular crossing chart use $w$ as the normal coordinate; write $w=t y$. The local scalar identity
$$
  \int_{\mathbb R}\big[|y+v|-\operatorname{sgn}(y)(y+v)\big]\,dy=v^2
$$
and boundedness on the fixed chart imply that the limit of the local right side of (1) is $\int_\Gamma 2|W(g,f)|^2/|\nabla w|\,ds$ restricted to that chart. The $t^2W_g$ term after the rescaling tends to zero; the phase average of $(2\operatorname{Re}(e^{i\theta}Z))^2$ is $2|Z|^2$. Nonnegativity elsewhere permits compact exhaustion without assuming global dominated convergence. For the addressed residual probe,
$$
 \liminf_{t\downarrow0}\mathcal C_t(f,g_{r_0})
   \ge2\int_\Gamma \frac{|W(g_{r_0},f)(r)|^2}{|\nabla w(r)|}\,ds(r)>0
 \qquad\hbox{if }\mathfrak s(r_0)<1 .
$$
The strict inequality already follows on a small compact arc about $r_0$, since the cross symbol there is continuous and its value at the node is $(1-\mathfrak s)/\pi>0$. Quantitatively on an arc $I$ where its magnitude remains at least $(1-\mathfrak s)/(2\pi)$, the lower bound is $(1-\mathfrak s)^2\int_I ds/|\nabla w|/(2\pi^2)$. This is the true leverage residual, with the true sign mask and coherent phase penalty.

Consequently the following **not yet proved** optimizer-only statement would finish Route C: at some regular crossing of every actual $S>1$ optimizer, $\liminf_{t\downarrow0}\mathcal C_t(f,g_{r_0})\le0$, or more generally it is strictly smaller than the addressed-arc lower bound above. It would force saturation (or contradiction directly), and the existing strict-global-leverage theorem rules saturation out. This condition covers both $N-SD=0$ and $N-SD>0$ branches, does not need a finite inverse weighted score, and tests the full phase-space integral rather than a single plate direction. Neither the sign of this budget nor an appropriate universal bound on the repaired residual direction is currently known.

## 4. A stationary physical countermodel: why first-order Euler cannot close the budget

The normalized number state $f=|2\rangle$ is a full ambient **first-order stationary** point of its own quotient $R=J/T$. Both absolute-norm derivatives on the finite-H topology exist in every fixed direction (the two zero sets are planar null sets); oscillator rotation followed by the compensating scalar phase leaves $f$ fixed and selects only the second number-state coefficient. Homogeneity implies the derivative of $J-R T$ is zero. Thus the complete complex Euler identity holds with $R$ as its coefficient. It is not a global optimizer.

Every nodal circle is regular. In $x=2|r|^2$,
$$
 w_{\rm dimless}=\pi W_f=e^{-x/2}(1-2x+x^2/2),\qquad
 x_\pm=2\pm\sqrt2,\qquad V=(5/2)I .
$$
The exact parity projection formula gives
$$
       \mathfrak s(r)=\frac53 x e^{-x}\le\frac5{3e}<0.614
       \qquad (x=x_\pm).
$$
This is a uniform strict gap from unit leverage, despite full Euler symmetry and regular Wigner nodes. Explicit integrals give
$$
 T=2,\quad D=4,\quad J=1+(x_+^2+2)e^{-x_+/2}-(x_-^2+2)e^{-x_-/2},\quad
 N=2\sqrt2[x_+e^{-x_+/2}+x_-e^{-x_-/2}].
$$
Using $1.41<\sqrt2<1.42$ and exponential bounds $0.18<e^{-x_+/2}<0.183$, $0.70<e^{-x_-/2}<0.75$ (e.g. alternating exponential series with remainder or reciprocal positive Taylor bounds) gives $1.69<J<1.88<2$ and $N<3.04<2J$. Hence $R<1$ and $X=N-RD<0$. It fails the genuine maximum's additional flux condition.

In fact the adaptive reflection budget itself can become infinite. At either crossing, $K=\operatorname{span}\{|1\rangle,|2\rangle,|3\rangle\}$. The residual $g_{r_0}$ has nonzero vacuum coefficient, since $r_0\ne0$ and
$\langle0|R_{r_0}|2\rangle=\langle0|D(2r_0)|2\rangle\ne0$.
Near the double coherent zero at the origin, $|A_f(z)|\asymp |z|^2$ and $|A_g(z)|\asymp1$. On a sufficiently small annulus $C\sqrt t\le|z|\le r_1$,
$$
          M_t-H\ \gtrsim\ t^2\int_{C\sqrt t}^{r_1}\frac{dr}{r}
                         \ \gtrsim\ t^2\log(1/t).
$$
The coherent variance charge cannot remove this divergence. Pointwise with $a=|A_f|$, $b=|A_g|$, $s_b=\sqrt{a^2+t^2 b^2}$,
$$
 s_b|\gamma_t|^2
   =4(s_b-a)(1+a/s_b)(a/s_b)^2\le8(s_b-a).
$$
Hence $M_t^2\operatorname{Var}_{\rho_t}(\gamma_t)/16
       \le M_t(M_t-H)/2$, and the resulting upper-support budget $\mathcal C_t$ evaluated with $R$ diverges to $+\infty$. Even the exact phase-circle coherent cost has a positive $t^2\log(1/t)$ lower elsewhere: phase average of the scalar modulus remainder on $t |A_g|\le|A_f|/2$ is bounded below by $c t^2|A_g|^2/|A_f|$, and then apply Jensen to the square. This is a physical obstruction to interpreting the Cauchy variance penalty as a cure for reciprocal-zero costs.

No contradiction is claimed at the actual hypothesized $S>1$ optimizer. The countermodel shows why mere Euler stationarity, nodal regularity and rank-one uncertainty cannot force saturation. A genuine closing estimate must use the nonnegative full defect at supercritical contact, possibly combined with adaptive coherent-jet repair of the residual probe; simple covariance subsitution or use of a formal Hessian would overlook this cost.

## 5. A reciprocal symmetry for reflection pencils (optional nonlocal target)

For the unrepaired probe $h=R_{r_0}f$ both $f,h$ have the same $J,T$ by symmetry and both are actual maximizers if $f$ is. At a Wigner zero they are Hilbert orthogonal. Define $e(u)=S H(f+uh)^2-J(f+uh)$. Exact reflection implies
$$
 e(u)=|u|^2 e(1/u)\quad (u\ne0),\qquad
 c(x)=\mathbb E_\theta e(\sqrt x e^{i\theta})=x c(1/x).
$$
The projective Gaussian pencil gap $G(t)=2t^2\int_0^\infty c(x)(t+x)^{-3}dx$ therefore obeys $G(t)=tG(1/t)$. An entire pencil of maximizers is *not* proved. At distant reflection centers the prior real-cross separation loss forces intermediate pencil gaps, so equality at its two endpoints does not imply a flat nonlocal gain. This distinguishes the signed adaptive finite-amplitude test from a false inference that symmetries make the full linear pencil extremal.
