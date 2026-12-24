# F19: exact second variation at the single-photon excess fixed point

**Scope.** For normalized or unnormalized single-mode wavefunctions set
\(M(f)=\|f\|_2^2\), \(J(f)=\int|W_f|\,dr\), and \(H(f)=(4\pi)^{-1}\int|\langle\alpha|f\rangle|\,dr\), with \(\alpha=(q+ip)/\sqrt{2}\). Consider
\[
 E(f)=\frac{J(f)-M(f)}{H(f)^2-M(f)},\qquad e=E(|1\rangle)=\frac{4e^{-1/2}-2}{\pi/2-1}=0.746540611505\ldots .
\]
\(E>1\) would be a strict counterexample. The number \(e\) is **not** the raw ratio \(J/H^2\). This note rigorously explains one local attractor of an exploratory numerical search. It does **not** settle the F19 inequality.

**Claim.** Let \(F=J-M-e(H^2-M)\). Fix a finite Fock polynomial \(g=\sum_{k\ne1}g_k|k\rangle\). Write \(F(|1\rangle+t g)=t^2Q(g)+o(t^2)\) for real \(t\). Then
\[
 Q(g)=L_0\,|g_0+\bar g_2/\sqrt2|^2 + \sum_{k\ge3} L_k |g_k|^2,\quad L_0<0,\quad L_k<0\quad(k\ge3).
\]
The omitted complex \(|1\rangle\) direction is the scale/phase symmetry and can be removed exactly in a projective chart. The only null directions in the displayed slice are infinitesimal displacements, \(-\bar\eta|0\rangle+\sqrt2\eta|2\rangle\). Thus every other fixed finite Fock perturbation strictly decreases excess at second order. In a fixed finite-dimensional linear slice transverse to all these symmetries and intersecting the kernel only at zero, \(|1\rangle\) is a strict local maximum. This is **not** a claimed uniform local stability theorem over the entire infinite-dimensional normed space.

**Radial calculation.** Write \(u=2(q^2+p^2)\), \(h=\exp(-1/2)\), and \(w_k=\pi W_{|k\rangle}=(-1)^ke^{-u/2}L_k(u)\); radial integration of an angular average of a rescaled symbol \(w\) gives \(\frac12\int w\,du\). In particular \(w_1=(u-1)e^{-u/2}\), with a single simple nodal circle at \(u=1\). All off-diagonal first variations vanish by angular integration. For \(k\ne1\), the \(t^2\) coefficient of \(J(|1\rangle+t|k\rangle)-M(|1\rangle+t|k\rangle)\) is
\[
 n_k=-(-1)^k I_k + h\frac{(k-1)^2}{k!},\qquad
 I_k=\int_0^1 e^{-u/2}L_k(u)\,du.
\]
The first term is \(\int\operatorname{sgn}(W_1)W_k-M(|k\rangle)\); the nodal term is \(\frac12\int\delta(w_1)[2\operatorname{Re}(\pi W_{1k})]^2\,du\,d\theta/(2\pi)\). For \(k\ge2\), the cross symbol has radial magnitude \(e^{-u/2}u^{(k-1)/2}|k-u|/\sqrt{k!}\); for \(k=0\) it has radial magnitude \(e^{-u/2}\sqrt{u}\). The nodal derivative is \(h\), angular mean of a squared cosine is \(1/2\).

For \(a=|\alpha|^2\), the Husimi-amplitude radial modes are \(a_k=e^{-a/2}a^{k/2}/\sqrt{k!}\), times \(e^{ik\theta}\) up to angular reflection; \(H(f)=\frac12\int\langle|\sum f_k a_k e^{ik\theta}|\rangle_\theta\,da\), \(H_1=\sqrt{\pi/2}\). At second order along \(|k\rangle\),
\[
 b_k=[t^2]H(|1\rangle+t|k\rangle)^2
 =\frac{H_1}{4}\int_0^\infty e^{-a/2}\frac{a^{k-1/2}}{k!}\,da
 =\frac{\pi}{4}\binom{2k}{k}2^{-k}.
\]
This follows from the transverse (imaginary) component of each angular variation. Hence \(L_k=n_k-e(b_k-1)\).

**The coupled block, without invoking infinite-dimensional differentiability.** Distinct perturbations decouple unless their circular harmonics relative to level 1 have equal absolute value. The one coupled pair is \(k=0,2\). In the coefficient of \(\operatorname{Re}(g_0g_2)\), the nodal Wigner term is \(-\sqrt2 h\): the nodal amplitudes of the 0,1 and 1,2 cross symbols have opposite signs and a \(1/\sqrt2\) ratio. The Husimi-square term is \(-\pi/(2\sqrt2)\), by the angular average of \(\operatorname{Im}(g_0a_0e^{-i\theta}+g_2a_2e^{i\theta})^2\), or the radial integral \(\frac{H_1}{4}\int a_0a_2/a_1\,da=\pi/(4\sqrt2)\). No mixed term survives in \(M\) or in \(\int\operatorname{sgn}(W_1)W_g\). Thus the combined mixed coefficient is \(\sqrt2(-h+e\pi/4)=\sqrt2 L_0\). Explicit integration yields \(I_0=2-2h,\ I_2=2-3h\), whence \(L_0=-2+3h-e(\pi/4-1)\) and \(L_2=-2+(7/2)h-e(3\pi/8-1)=L_0/2\); both equalities use \(e(\pi/2-1)=4h-2\). This proves the stated square and its interpretation agrees with Weyl displacement covariance independently.

**Signs for every order.** \(L_0\) lies between \(-0.021\) and \(-0.019\). For \(k=3,\ I_3=-2+(10/3)h,\ n_3=4h-2\), so \(L_3=-e\pi/8<0\). For \(k\ge4\), standard Laguerre orthogonality \(\int_0^\infty e^{-u}L_k(u)^2du=1\) and Cauchy–Schwarz give \(|I_k|\le1\). Also \((k-1)^2/k!\le3/8\) and \(b_k\ge b_4=35\pi/32\) by \(b_{k+1}/b_k=(2k+1)/(k+1)\). Therefore \(L_k\le1+3/8-e(35\pi/32-1)<0\) uniformly for \(k\ge4\). The rational-only accompanying checker certifies these strict bounds.

**Justification of second variations.** For finite Fock degree, Wigner symbols are Gaussians times polynomials in \(\sqrt u\) with smooth angular coefficients. On a fixed annulus about \(u=1\), the simple zero persists uniquely and smoothly, uniformly in angle for small \(t\); differentiating the split integral at that zero yields the displayed nodal contribution. The origin is nonzero for the base Wigner. At large radii the perturbation can create distant nodes, but for fixed maximum degree \(D\ge1\) both coefficient polynomials are bounded by \(C_D(1+u)^D\). Between \(2\) and \(|t|^{-1/(4D)}\) the baseline \(u-1\) dominates; above that cutoff the integrated Gaussian times any of these polynomials is \(o(t^2)\). For the Husimi amplitude the second increment after subtracting the linear term is bounded by \(C|t|^2 |A_g|^2/|A_1|\) wherever \(A_1\ne0\), owing to the scalar complex modulus inequality. This radial majorant times angular measure is integrable at zero (\(a^{-1/2}\)) and infinity (Gaussian). Dominated convergence gives the expansion. Both arguments are uniform for directions on each fixed finite-dimensional unit sphere, but not asserted uniform in \(D\).

