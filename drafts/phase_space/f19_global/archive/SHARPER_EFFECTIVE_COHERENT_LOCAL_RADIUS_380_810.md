# Much sharper effective coherent neighborhood from the one-mode Green potential

Private F19 partial theorem. This improves the previously certified near-coherent radius, not the unknown global sharp constant. All constants below refer to the single-mode case, and prior polarized continuity and high-Husimi-area results are used where explicitly stated.

For a finite-H nonzero pure state let \(H=\int |F|\Gamma_2\), \(M=\|f\|_2^2\), \(J=\|W_f\|_1\), \(t=\sup|\langle z|f\rangle|\). Then
\[
 \boxed{\quad a=(H/t)^2-1\le 2^{-380}\quad\Longrightarrow\quad
 J-M\le .987(H^2-M).\quad}                                         \tag{1}
\]
In particular sharp F19 holds in this open/closed (by continuity at the threshold) projective neighborhood, strictly for noncoherent inputs. The old sufficient threshold was \(2^{-655360}\). Although still extremely small, the new exponent is smaller by more than three orders of magnitude. A corresponding explicit trace-fidelity cap is given in §5.

## 1. Centering and tighter elementary envelopes

Displace to a point of maximal coherent modulus, divide by its nonzero amplitude, and adjust phase. Then \(F=1+h,\ h(0)=h'(0)=0\), the coherent peak is one. Use \(\gamma(z)=\Gamma_2(dz)=e^{-|z|^2/2}d^2z/(2\pi)\) and put
\[
 x=H(F)-1,\quad y=\|h\|_2^2,\quad a=2x+x^2,\quad d=H(F)^2-M(F)=a-y .
\]
The coherent/Wehrl inequality \(H\ge\sqrt M\) gives \(0\le y\le a,\ 0\le x\le a/2\). This normalization avoids any unspecified generalized Wehrl stability constant. Set \(\psi(s)=\sqrt{1+s^2}-1\). We improve the source's Orlicz factor:
\[
        |1+w|-\tfrac25\psi(|w|)\ \text{is subharmonic}.
\]
Indeed \(\Delta|1+w|=1/|1+w|\) distributionally, and \(\Delta\psi(|w|)=(2+r^2)/(1+r^2)^{3/2}\). The ratio \((1+r)(2+r^2)/(1+r^2)^{3/2}\le5/2\) for \(r\ge0\) follows after squaring from
\[
25(1+r^2)^3-4(1+r)^2(2+r^2)^2
=(9-32r+30r^2)+r^2(13-32r+20r^2)+r^4(35-8r+21r^2)\ge0 .
\]
The three quadratics are positive by their negative discriminants. Submean averaging yields \(O:=\int\psi(|h|)\gamma\le(5/2)x\le1.25a\). The standard Orlicz inequalities from the source follow directly from \(|h|^2=\psi(\psi+2)\):
\[
 \int\min(|h|^2,|h|)\gamma\le(1+\sqrt2)O<3.02a,\qquad
 A_L(h):=\int_{|z|>L}|h|\gamma
 \le1.25a+\sqrt{2.5a}\,e^{-L^2/4}.                               \tag{2}
\]
In particular \(A(h)<1.6\sqrt a\) throughout the claimed tiny neighborhood.

## 2. Exact one-dimensional Jensen curvature and optimized collar

The original value-plane comparison from the user's coherent supplement (coherent.tex, Lemma Value-plane comparison, and its normalizations) uses
\[
              G(r)=\frac1{4\pi}E_1(r^2/2),\quad
 E_1(u)=\int_u^\infty e^{-s}\frac{ds}{s}.
\]
Here \(\Delta G=\gamma-\delta_0\) and \(G'(r)=-\gamma(r)/r\), where writing \(\gamma(r)\) in products means the density. There are sharper identities special to one mode:
\[
 G\le\frac{\gamma(r)}{r^2},\qquad
 -G\Delta\ln G=\gamma(r)\left[\frac{e^{-u}}{u E_1(u)}-1\right]
                    \le \frac{2\gamma(r)}{r^2},\quad u=r^2/2>0.    \tag{3}
\]
For the second, \(e^uE_1(u)=\mathbb E[(u+T)^{-1}]\ge(u+1)^{-1}\) for \(T\) unit exponential, by Jensen. The first follows from the opposite simple bound \(E[(u+T)^{-1}]\le u^{-1}\). The exact identity uses \(\Delta G=\gamma\) off zero and \(|\nabla G|^2/G-\Delta G=-G\Delta\ln G\).

Set \(R=13,\ w=3\) and use the increasing collar
\[
 \sigma(r)=0\ (r\le R),\quad
 \sigma(r)=\sin\big(\pi(r-R)/(2w)\big)\ (R<r<R+w),\quad
 \sigma(r)=1\ (r\ge R+w),\qquad k=G\sigma^2.
\]
The cutoff squared is globally C1 with locally bounded weak second derivatives. There is no boundary delta at the two collar endpoints; the values and first derivatives agree. The area-formula and test-function integrations in the source value-plane proof apply to this regularity distributionally, or by smoothing the weight before taking limits. No smoothness of \(\log k\) at \(k=0\) is claimed. For \(k>0\), (3) and the collar identity
\[
 2|\sigma'|^2-2\sigma(\sigma''+\sigma'/r)\le\pi^2/(2w^2)
\]
give the exact curvature bound
\[
           -k\Delta\ln k\le \frac{2+\pi^2/(2w^2)}{R^2}\,
                       \gamma(r)\mathbf 1_{r>R}=:Q(r).            \tag{4}
\]

## 3. Sharper universal scalar value-plane Green kernel

For \(w_0\in\mathbb C\), \(r=|w_0|\), the scalar kernel in that same circle-comparison proof is
\[
 I(w_0)=r\int_{\mathbb R}\frac{1}{\sqrt{1+t^2}}\,
       \log^+\frac{|1+it|}{|1+it+2w_0|}\,dt .
\]
The source uses constant 45; we prove
\[
                         I(w_0)\le12\min(r^2,r).                  \tag{5}
\]
For \(0<r\le1\), integrate the absolute logarithmic derivative along the segment from \(1+it\) to \(1+it+2w_0\). Apart from a null set of t crossing an exact zero,
\[
 I(w_0)\le2r^2\int_0^1 ds\int_{\mathbb R}
       \frac{dt}{\sqrt{1+t^2}\,|1+it+2s w_0|}.
\]
By rearrangement of the two even decreasing functions of their real integration argument, the inner integral is at most \(J_0(|1+2s\Re w_0|)\), where
\(J_0(b)=\int dt/[\sqrt{1+t^2}\sqrt{b^2+t^2}]\).
Elementary substitutions establish \(\int_0^1J_0(b)db=\pi^2/2\): first integrate b to get \(\operatorname{asinh}(1/|t|)\), then \(t=\sinh u\), where the positive-half integrand is \(\log\coth(u/2)\). Its integral follows by expanding \(\log\coth v=2\sum_{n\text{ odd}}e^{-2nv}/n\) with positive terms. The case \(b=0\) is understood by a limiting improper integral, harmless at isolated s.

If \(c=-2\Re w_0\le0\), \(J_0(|1-cs|)\le J_0(1)=\pi\); if \(0<c\le1\) its average is bounded by \(\int_0^1J_0\), using monotonic decrease in b. Otherwise \(1<c\le2\), set \(u=c-1\in[0,1]\). Splitting t at \(|t|=1\) shows
\(J_0(b)\le 2\ln((1+\sqrt2)/b)+2\) for \(0<b\le1\), hence
\[
 \int_0^1 J_0(|1-cs|)\,ds
 \le \frac{\pi^2/2+2u[\ln((1+\sqrt2)/u)+2]}{1+u}<6.
\]
For the last step the maximum of \(u(\ln(B/u)-1)\) over positive u is \(B/e^2\), where \(B=1+\sqrt2\); use \(\pi^2/2+2B/e^2<6\). This proves (5) when \(r\le1\).

For \(r\ge1\), the log vanishes on \(a_t=|1+it|\le r\). On \(r<a_t\le4r\) the integral is at most \(\int\ln^+(4r/|t+2\Im w_0|)dt=8r\), since \(r/a_t\le1\). On \(a_t>4r\), \(-\ln(1-v)\le2v\) for \(v\le1/2\) gives an integrand at most \(4r^2/(1+t^2)\), and \(|t|>3r\) on this region, hence the contribution is at most \(8r/3\). The sum \(<12r\) establishes all of (5). At \(r=0\) both sides vanish.

This proof changes only the scalar error in the source circle comparison, whose area formula, line measure with \(\ell_b\), boundary mean and Gaussian normalization remain the same. In particular \(N_{\rm lin}=4J_{G}(b_0)\) and \(\int_0^\pi J_G(b_\theta)d\theta=x\) in the notation there. Formula (4) and the exact disk Green error \((2\pi)^{-1}\int Q I(h)\) therefore give the improved contribution for \(N\) of at most
\[
    \frac{4}{2\pi}\,\frac{2+\pi^2/(2w^2)}{R^2}\,12\int\min(|h|^2,|h|)\gamma
    <.349 a.                                                        \tag{6}
\]

## 4. Local radius, exact sign domain and final constants

Assume \(a\le2^{-380}\). The Fock reproducing bound yields \(|h(z)|\le\sqrt a\,e^{16^2/2}<.05\) for \(|z|\le16\) (actual upper .0248). Thus the linearized sign polynomial \(1+2\Re h\) is positive until the end of the collar, making \(J_k(b_0)=J_G(b_0)\). On \(|z|\le R=13\) the actual Wigner is also strictly positive: in the source Wigner chart it is \(\gamma(r)(1+2\Re h)+W_h\), with \(|W_h|\le y/(2\pi)\); here \(2|h|+y e^{R^2/2}<1\).

Use the previous exact coherent-pair bound on the quadratic remainder outside this sign-safe disk, and the source inner-energy identity:
\[
 |N-N_{\rm lin}|\le 8A(h)A_{R/2}(h)<.001a,\qquad
 E_R(h)\ge y-2\sqrt y A_{R/\sqrt2}(h)>y-10^{-7}a .
\]
Both numerical bounds follow from (2), since \(e^{-R^2/16}=e^{-10.5625}<3\cdot10^{-5}\), \(e^{-R^2/8}<7\cdot10^{-10}\). The interior contribution to the angular mean is at least \(E_R(h)/(1+.05)\). Combining with (6) and \(2x\le a\) gives
\[
 \begin{split}
 N=J-M
 &\le \frac4\pi\left[x-\frac{E_R(h)}{1.05}\right]+.001a+.349a\\
 &< .987a-\frac4{1.05\pi}y
 \le .987(a-y)=.987d .
 \end{split}
\]
For the claimed strict coefficient just use \(2/\pi+.350+4\cdot10^{-7}/(1.05\pi)<.987\) and \(4/(1.05\pi)>1\). This proves (1) initially for the centered polynomials. The source's common-phase Fejér approximation preserves the constant, vanishing linear term, and peak normalization. The strict margins above also cover a small enlargement beyond \(2^{-380}\); or obtain the closed threshold by approximating the scaled perturbation \((1-\eta)h\) and continuity. Thus the bound extends to all finite-H pure states. At \(d=0\) the same theorem's coherent equality classification applies.

## 5. Explicit trace conversion substantially sharper than the old fourth-power radius

For normalized M=1 set \(\eta=1-t^2\), \(c=\sqrt{1-\eta}\) in the centered decomposition \(f=c|0\rangle+h_\perp\), \(L=H(h_\perp)\), \(\|h_\perp\|_2=\sqrt\eta\). The direct parameter in (1) is \(a=(H/c)^2-1\), NOT the trace infidelity. Put \(a_0=2^{-380}\). We claim a separate effective neighborhood including states of unbounded energy:
\[
                     \eta\le 2^{-50}a_0^2=2^{-810}.
\]
If \(a\le a_0\), already use (1). If \(H^2\ge4700\), the previously established large-area theorem gives the sharp inequality. In the remaining case \(a>a_0,\ H^2<4700\); triangle then gives \(L\ge c(\sqrt{1+a_0}-1)\ge a_0/4\), and \(L<70,\ c\ge .9\).

Apply the audited real-cross equidistribution and additive amplitude inequalities (3),(4) of TRACE_BOUNDARY_OPTIMAL_ESCAPE.md, with radius \(R'=64\) in their standard Bargmann chart. The restricted H mass satisfies \(I_{R'}\le32\sqrt\eta\le 2^{-20}a_0<4\cdot10^{-6}L\); the vacuum tail \(e^{-2048}\) is \(<10^{-5}L\). The real-cross estimate yields
\[
 H(f)\ge c+.999L,\qquad \|\Re W(0,h_\perp)\|_1<.66 L,
\]
since \(2/\pi+3\sqrt2/(64\pi)+4\cdot10^{-6}<.66\). The residual \(L^2/\eta\ge2^{46}>4700\) lies in the established high-area safe region, so \(J(h_\perp)\le L^2\) (if \(h_\perp=0\) the state is coherent separately). Finally
\[
 H(f)^2-J(f)\ge2c(.999-.66)L-(1-.999^2)L^2>0
\]
using \(c\ge .9,\ L<70\). This is the same exact trace-boundary decomposition mechanism as before, but with the optimized new projective threshold and a fixed moderate radius. No upper bound on energy or Pearson divergence is needed.

**Scope.** This remains a small-radius theorem, not a practical macroscopic neighborhood or a proof of the full single-mode inequality. The new effective trace cap \(2^{-810}\) is substantially larger than the earlier \(2^{-2621440}\), but still too tiny for an ordinary finite mesh. The proof relies on the original coherent value-plane circle formula with its independently audited scalar constants replaced above, and on the previously established large-area safe threshold for trace conversion only.

## 6. Audited submean improvement; one final shorter-collar variant

The original §§1–5 and the following first submean refinement have received an independent algebra/normalization audit, including the non-C2 sine cutoff in the source area-formula argument.

### A. Direct radius \(2^{-200}\), trace radius \(2^{-450}\), all earlier scalar constants retained

The nonnegative function \(\psi(|h|)\) is subharmonic. Its disk submean on a radius-1/8 disk about any \(z\) gives, for \(|z|\le R'\),
\[
 \psi(|h(z)|)\le\frac{2}{(1/8)^2}\, e^{(R'+1/8)^2/2}\,O
 \le160a\,e^{(R'+1/8)^2/2}.
\]
For \(a\le2^{-200}\) this is less than .029 at \(R'=16\) and far below .001 at \(R'=13\). Thus \(|h|<.25\) on the whole collar and \(|h|<.05\) on the inner disk. These are precisely the two separate requirements: the hinge cutoff is unaffected because \(1+2\Re h>0\) on \(|z|\le16\); the inner denominator \(|1+h|\le1.05\) holds on \(|z|\le13\). The actual Wigner is positive there since the same pointwise parity bound gives \(y e^{13^2/2}\ll1\). All remaining tail constants of §§1–4 hold unchanged at this larger a; in particular the terms proportional to \(\sqrt a\) are still negligible. Hence the proof of (1) in fact applies with \(a\le2^{-200}\). Section 5 gives \(\eta\le 2^{-50}(2^{-200})^2=2^{-450}\) by the same normalization and margins.

### B. Another scalar kernel refinement \(I\le8.5\min(|w_0|^2,|w_0|)\)

For completeness, a direct directional split improves (5) without relying on numerical optimization. Write \(w_0=x+iy\), \(r=|w_0|\), \(y\ge0\) by reflection. For \(r\le1\), in the same segment integral as §3 retain the positive part of the negative logarithmic derivative. Along the segment put \(a_s=1+2sx,\ v=t+2sy\). The numerator obeys
\[
 [-2x a_s-2y v]_+\le 2(-x a_s)_++2y\,(-v)_+.
\]
The real-part term occurs only for \(x<0,a_s>0\); its t integral after the original weight is at most \(2|x|\pi\), since the unweighted Lorentzian \(\int a_s/(a_s^2+v^2)dv=\pi\). For the imaginary term only \(v<0\) occurs, and \(t=v-2sy\le v<0\), so \((1+t^2)^{-1/2}\le(1+v^2)^{-1/2}\). The relevant integral is bounded by
\[
 L(b)=\int_0^\infty\frac{v}{(b^2+v^2)\sqrt{1+v^2}}\,dv,\qquad b=|1+2sx|.
\]
As before possible \(b=0\) occurs for at most one s, and all estimates use the nonnegative integrals. The function decreases in b and \(L(1)=1\). Moreover
\[
 \int_0^1 L(b)db=\int_0^\infty\frac{\arctan(1/v)}{\sqrt{1+v^2}}dv
 =2\int_0^\infty \arctan(e^{-u})du=2\mathrm{Catalan}<1.832
\]
by \(v=\sinh u\), and integrating the alternating arctan series. For \(0<b\le1\), split the v integral at 1 to obtain \(L(b)\le \ln(\sqrt2/b)+1\). Thus for \(c=-2x\in[-2,2]\) its average \(\int_0^1L(|1-cs|)ds\) is at most \(2.3\): trivial for \(c\le0\) and monotone for \(0<c\le1\); for \(c=1+u,\ 0\le u\le1\), the average is at most
\[
 \frac{1.832+u[\ln(\sqrt2/u)+2]}{1+u}<2.3,
\]
since the maximum of \(u(\ln(\sqrt2/u)-.3)\) is \(\sqrt2e^{-1.3}\). Integrating the segment therefore gives
\[
 I(w_0)\le2r\big(\pi|x_-|+2.3|y|\big)
          \le2r^2\sqrt{\pi^2+2.3^2}<8r^2.
\]
For \(r\ge1\), split the original integral at \(a_t=|1+it|=3r\). The part \(a_t\le r\) vanishes and the intervening region costs at most \(6r\) as in §3. On \(a_t>3r\), use \(-\ln(1-v)\le(3/2)\ln(3)v\) for \(v\le2/3\), and \(|t|\ge\sqrt8r\). The far contribution is at most \(6\ln(3)r/\sqrt8\), so \(I(w_0)<8.34r\). This proves the stated uniform constant 8.5.

### C. Final variant \(a\le2^{-157}\), trace infidelity \(\eta\le2^{-364}\)

Use the identical audited curvature formula and sine collar, now \(R=11.5\), collar width \(w=2.5\), outer radius 14, and scalar bound 8.5 from §6B. The submean estimate at \(a=2^{-157}\) gives \(\psi<.019\) on radius 14 (hence \(|h|<.2\)), and \(\psi<3\cdot10^{-16}\) on radius 11.5 (hence \(|h|<.05\) with huge margin). The actual Wigner is strictly positive on the latter disk by the same uniform parity bound \(y e^{R^2/2}\ll1\). The Orlicz tails and curvature estimates apply unchanged, yielding the conservative bounds
\[
 \begin{split}
 \text{circle error coefficient relative to }a
 &\le \frac{4}{2\pi}\,8.5\,(3.02)\frac{2+\pi^2/12.5}{(11.5)^2}<.345,\\
 |N-N_{\rm lin}|/a
 &\le8(1.6)\,[1.25\sqrt a+\sqrt{2.5}\,e^{-(11.5)^2/16}]<.006,\\
 (y-E_R)_+/a
 &\le 2.5\sqrt a+2\sqrt{2.5}\,e^{-(11.5)^2/8}<10^{-6}.
 \end{split}
\]
The integrated master bound from §4 therefore gives \(N\le .989a-(4/(1.05\pi))y\le .989d\). All positivity and approximation margins remain strict. In §5 set \(a_0=2^{-157}\), \(\eta\le 2^{-50}a_0^2=2^{-364}\); the same \(R'=64\), residual ratio bound \(2^{46}\), and tail comparisons establish trace safety. The conclusion is still a small-radius theorem, not a practical macroscopic cap or a solution of the middle-regime global problem.