# F19 addendum: exact two-curvature limit for superposed quadratic waves

Private working note, 24 December 2026. Companion to SHARP_SEMICLASSICAL_MULTIGRAPH_ANGULAR_DISPERSION_BOUND.md (SHA256 180F8E3249020493A0861A016EBF3769AABE0863B557627DF725645D4BDD00A4). This result is about a fixed family as its chirp parameter tends to infinity, not the finite all-state endpoint.

## Proposition

Let $f_\lambda(x)=A_1(x)e^{i\lambda\phi_1(x)}+A_2(x)e^{i\lambda\phi_2(x)}$, with arbitrary nonzero, possibly complex and overlapping fixed Schwartz amplitudes. The real quadratic phases may include arbitrary linear and constant terms; assume $k_1=\phi_1''<k_2=\phi_2''$. Put $L=k_2-k_1$, $M_j=\int |A_j|$. For the original Wigner norm $J$ and the amplitude norm $H_*=\inf_{a>0,c\in\mathbf R}H_{a,c}$ over all normalized pure Gaussian windows in the companion's convention, we have the exact limits
\[
 \frac{J(f_\lambda)}{\sqrt\lambda}\longrightarrow
 \frac{2M_1M_2\sqrt L}{\pi\sqrt{2\pi}},\qquad
 \frac{H_*(f_\lambda)^2}{\sqrt\lambda}\longrightarrow
 \frac{M_1M_2\sqrt L}{\sqrt\pi},\qquad
 \frac{J(f_\lambda)}{H_*(f_\lambda)^2}\longrightarrow\frac{\sqrt2}{\pi}.
\]
No assumptions of equal amplitudes, disjoint supports, evenness, or common spatial centers.

## Numerator

Each diagonal self-Wigner term contributes a bounded L1 norm independent of $\lambda$: a quadratic phase translates/shears the $(q,p)$ coordinates and preserves Lebesgue measure. For the off-diagonal terms there is a *single* cross term plus its exact complex conjugate at each $(q,p)$. Let $b_q(y)=A_1(q+y)\overline{A_2(q-y)}$, $d_q(y)=\phi_1(q+y)-\phi_2(q-y)$ and use frequency $\omega=2p=\lambda s$. Then $d_q''=-L$ is nonzero and constant on the entire real line. There is one stationary point $y_s$ with $d_q'(y_s)=s$. The Fourier integral of $b_qe^{i\lambda d_q}$ has leading coefficient $(2\pi/\lambda L)^{1/2}b_q(y_s)$ with oscillatory phase $\lambda(d_q(y_s)-sy_s)-\pi/4$. Combining with the conjugate gives twice its real part. At fixed $q$, the derivative of the reduced phase with respect to $s$ vanishes only at $y_s=0$. Split the real line there; the usual absolute-cosine average $2/\pi$ then applies (truncate first, delete an arbitrarily small neighborhood of $y_s=0$, then use nonstationarity on each remaining interval). The deleted neighborhood has arbitrarily small limiting mass by the uniform second-derivative estimate; the Schwartz tails and the $q$ integral are controlled as in Section 1 of the companion. Equivalently the $q$-slice norm, after dividing by $\sqrt\lambda$, tends to $(4/\pi)\sqrt{L/(2\pi)}\int_{\mathbf R}|b_q(y)|\,dy$. Finally $(x,x')=(q+y,q-y)$ has absolute Jacobian 2, giving the claimed first limit. The diagonal terms cannot affect it by the reverse triangle inequality.

## Denominator and explicit optimizer

For any sequence with $a/\lambda\to t>0,\ c/\lambda\to\beta$, Sections 2-3 of the companion imply
\[
 \frac{H_{a,c}(f_\lambda)^2}{\sqrt\lambda}
 \longrightarrow D(t,\beta)=
 \frac{\sqrt t}{4\sqrt\pi}\,(M_1r_1+M_2r_2)^2,\qquad
 r_j=(1+(k_j-\beta)^2/t^2)^{1/4}.
\]
Distinct slopes almost everywhere guarantee the leading $L^1$ additivity; distinct curvatures and nonzero amplitudes guarantee the compactness of near-minimizing $(a/\lambda,c/\lambda)$. Thus it is enough to minimize this explicit expression. AM-GM and the identity
\[
 (1+u^2)(1+v^2)=(u-v)^2+(1+uv)^2,\qquad
 (u,v)=((k_1-\beta)/t,(k_2-\beta)/t)
\]
give $D\ge M_1M_2\sqrt t\,r_1r_2/\sqrt\pi\ge M_1M_2\sqrt{L/\pi}$.

Both equality conditions can be imposed simultaneously. Write $B=M_1^4+M_2^4$, and take
\[
 \beta=k_1+L M_2^4/B,\qquad
 t=L M_1^2M_2^2/B.
\]
Then $u=-M_2^2/M_1^2,\ v=M_1^2/M_2^2$, so $uv=-1$. Moreover $M_1r_1=M_2r_2=B^{1/4}$. This furnishes an attaining limiting window by $a=\lambda t,\ c=\lambda\beta$ and proves the second and third limits. As a sanity check, equal $M_j$ gives midpoint $\beta$ and $t=L/2$. These parameters are not claimed to minimize the exact finite-$\lambda$ norm.

The asymptotic ratio is $0.450158158078553\ldots$; the general sharp graph-class ceiling is instead about $0.6867250604$ and neither is the unknown all-state sharp upper bound.
