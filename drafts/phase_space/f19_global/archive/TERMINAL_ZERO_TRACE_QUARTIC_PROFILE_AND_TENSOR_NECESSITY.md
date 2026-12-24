# Zero-trace terminal contact: exact quartic spatial test and a stronger necessary gain threshold

Companion to TERMINAL_STRICT_TRACE_INVERSE_CHISQUARE_LAW.md, FROZEN_SIGN_UNCONDITIONAL_OU_TERMINAL_EXPONENT_TWO.md and REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md. All coordinates, $E,X,N,D$ are as in those files; let $t=1-s$. This is a necessary condition on a hypothetical actual $S>1$ optimizer, specifically the remaining $X(0,1)=0$ branch, not an endpoint proof.

## 1. A frozen sign that also tracks all ordinary translations

Let $w=W_f$, $\sigma=\operatorname{sign}w$, $w_\tau=e^{\tau(s)\Delta_r}w$, $\tau(s)=(1-s)/(4(1+s))$. The established physical attenuation identity and the exact Bargmann translation tilt give
\[
 J(a,s)=\int \ell(a,s;r)|w_\tau(r)|\,dr,\quad
 \ell(a,s;r)=\frac{1+s}{2s}
 \exp\left[-\frac{|a|^2}{2s}
  +\frac{1+s}{\sqrt2 s}(a_x,-a_y)\cdot r
  -\frac{1-s^2}{4s}|r|^2\right].                              \tag{1}
\]
The alternate complex-conjugate Bargmann convention simply reflects the indicated linear term. To check the prefactors, the central attenuated pure Wigner is $\eta^{-1}e^{-\beta|r'|^2} w_\tau(k_s r')$ with $\eta=(1+s)/2$, $\beta=(1-s)/(1+s)$, $k_s=2\sqrt s/(1+s)$. The ordinary translation by $c=a/\sqrt{s}$ multiplies the centered integration variable $r'$ by $\exp[-|c|^2/2+\sqrt2(c_x,-c_y)\cdot r']$. Changing $r=k_s r'$ gives exactly (1).

Define instead the **frozen upper gap**
\[
 F_{\rm fr}(a,t)= S H(g_{a,1-t})^2-\int\ell(a,1-t;r)\sigma(r)w_\tau(r)dr.
\]
The actual gap satisfies
\[
 E(a,1-t)=F_{\rm fr}(a,t)-\delta(a,t)\ge0,\qquad
 \delta(a,t)=\int\ell(a,1-t;r)(|w_\tau|-\sigma w_\tau)dr\ge0.       \tag{2}
\]
In particular $F_{\rm fr}$ is nonnegative on its whole local one-sided domain. At $t=0$ it is exactly the *actual* gap of the ordinary translations, since positive Laplace weights do not change $\sigma$.

The existing exponential localization of an actual optimizer gives smooth one-sided Taylor expansions of $F_{\rm fr}$ to every fixed finite order at $a=t=0$. For the H term differentiate its Gaussian convolution $P_{s/2}|F|$; each derivative inserts polynomial weights with a sufficiently small linear exponential factor. For the frozen Wigner term, use the polynomial derivatives of the positive smooth weight (1) and the heat semigroup Taylor formula in slightly exponentially weighted L1. This is justified by the already established exponential weighted bounds on all fixed real Wigner derivatives. No smooth dependence of the moving zero curves is assumed.

At a true maximum $F_{\rm fr}(0,0)=0$, $\partial_t F_{\rm fr}(0,0)=0$ by ordinary first stationarity along central attenuation (the moving-sign norm and its frozen support have the same first derivative), and all spatial first derivatives vanish. Since the tilt trace equals $2X(0,1)=0$, the spatial Hessian is zero by its positive semidefiniteness. The cubic spatial term at $t=0$ vanishes too because the gap is nonnegative for both signs of real $a$. Let
\[
 C_{\rm fr}=\tfrac12\partial_t^2F_{\rm fr}(0,0),\quad
 Q_2(y)=\tfrac12 y^T(\partial_t\nabla_a^2 F_{\rm fr})(0,0)y,\quad
 Q_4(y)=\tfrac1{24}\nabla_a^4 F_{\rm fr}(0,0)[y,y,y,y].
\]
Here $Q_4\ge0$ everywhere. The possible coefficient of $t a$ must vanish: substituting $a=\sqrt{t}y$ in the nonnegative $F_{\rm fr}$, a nonzero such coefficient would produce the strictly dominating odd term of order $t^{3/2}$, while all lower-weight terms above vanish. Weighted Taylor expansion now yields
\[
 F_{\rm fr}(\sqrt t\,y,t)=t^2[C_{\rm fr}+Q_2(y)+Q_4(y)]+o(t^2),     \tag{3}
\]
uniformly on compact $y$ sets.

From (2)–(3), $0\le\delta(0,t)\le F_{\rm fr}(0,t)=O(t^2)$. The positive density defining $\delta(0,t)$ has a uniform exponential radius tail bound, since $|w_\tau|-\sigma w_\tau\le2|w_\tau|$ and $\ell(0,1-t;r)$ is bounded above uniformly. Relative to this density the translated weight is $\ell(\sqrt t\,y,1-t;r)/\ell(0,1-t;r)=\exp[O(\sqrt t\,|r|+t)]$, uniformly on any fixed compact set of $y$. Split at $R=K\log(1/t)$ with a large fixed $K$; the outside contribution even after multiplying by this relative weight is $O(t^3)$ by the uniform smaller exponential moment, and inside the ratio differs from 1 by $O(\sqrt t\log(1/t))$. Thus
\[
  \delta(\sqrt t\,y,t)=\delta(0,t)+o(t^2)
\]
locally uniformly in $y$, regardless of zero curves at infinity.

Consequently the exact **actual** normalized gap has the spatial profile
\[
   P_t(y):=\frac{E(\sqrt t\,y,1-t)}{t^2}
    = c_t+p(y)+o_{\rm loc}(1),\qquad
   c_t=E(0,1-t)/t^2,\qquad p=Q_2+Q_4.                          \tag{4}
\]
Here $c_t\ge0$ is bounded, but we do not assume its limit exists. The compact regular-node lower limit of the heat sign rectification and $\tau(1-t)=t/8+O(t^2)$ give $\liminf\delta(0,t)/t^2\ge L_{\rm node}/64$, where $L_{\rm node}=\int_\Gamma(\Delta w)^2/|\nabla w|\,d\ell$ (the proof in REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md with a positive weight tending to 1 on compact charts). Thus
\[
  \limsup c_t\le C_*:=C_{\rm fr}-L_{\rm node}/64,\qquad
  C_*\ge0,\qquad C_*+p(y)\ge0\quad(\text{all real }y).             \tag{5}
\]
The final inequality also holds with every subsequential limit of $c_t$ in place of $C_*$. This is a tensor-valued contact restriction, stronger than the sign of the single averaged quadratic coefficient.

## 2. A stronger conditional lower bound on terminal normalized gain

Write $\mathcal L=\Delta_y/4-y\cdot\nabla_y/2$. The exact local PDE from the companion gives
\[
 \frac{t X(\sqrt t\,y,1-t)}{2(1-t) E(\sqrt t\,y,1-t)}
   =2+\frac{t\partial_t P_t+\mathcal L P_t}{P_t}.                  \tag{6}
\]
Let $A$ be the terminal limsup of its essential supremum in translation (equivalently Lebesgue since the Gaussian has full support). If $A$ is infinite nothing is needed. For finite $A$ we already know $A\ge2$; put $d=A-2\ge0$. For each $\epsilon>0$ and sufficiently small $t$, (6) implies
\[
  t\partial_t P_t+\mathcal L P_t\le(d+\epsilon)P_t
\]
almost everywhere. Zero-gap parameter sets are negligible by analytic translation and the earlier flat-orbit theorem; or the numerator comparison can be extended by distribution limits. Integrate this inequality against any compactly supported smooth nonnegative function of $y$ and over an expanding interval of log time $u=-\log t$. The time derivative is $-\partial_u P_{e^{-u}}$; after division by the interval length the endpoint contribution tends to zero by local boundedness from (4). In the spatial term, integration by parts against the fixed test handles the $o_{\rm loc}(1)$ even if its derivatives do not converge. The constant $c_t$ disappears because $\mathcal L$ annihilates constants. Bound the right side using $\limsup c_t\le C_*$ and then let $\epsilon\downarrow0$. This gives the pointwise polynomial constraint
\[
                   \mathcal L p(y)\le (A-2)(C_*+p(y)).           \tag{7}
\]
In particular
\[
 A\ge 2+\sup_{C_*+p(y)>0}
            \frac{(\mathcal L p(y))_+}{C_*+p(y)},                 \tag{8}
\]
and a positive numerator at a zero denominator forces the absence of any finite $A$. This argument does not differentiate $c_t$ or any moving nodal mass in the terminal limit.

If either $Q_2$ or $Q_4$ is nonzero, $p$ is nonconstant. The invariant complex Gaussian with independent real variances $1/2$ has $\int\mathcal L p=0$. Since $\mathcal L p$ is a polynomial, if it were identically zero its highest positive-degree term would be multiplied by $-k/2$ for degree $k$, a contradiction. Hence $\mathcal L p>0$ somewhere and (7) forces **strictly $A>2$**. Equivalently, a relaxed terminal upper coefficient even equal to 2 would require the exact simultaneous conditions $Q_2=Q_4=0$. The previous strict trace result says that any finite upper coefficient would first require $X(0,1)=0$.

No claim is made that $Q_4$ or $Q_2$ must be nonzero at every actual maximizer. Proving a sharp endpoint by this route still needs an independent signed comparison that rules out these necessities; (5)–(8) identify concrete stronger target tensors and explicitly include the moving-sign term.
