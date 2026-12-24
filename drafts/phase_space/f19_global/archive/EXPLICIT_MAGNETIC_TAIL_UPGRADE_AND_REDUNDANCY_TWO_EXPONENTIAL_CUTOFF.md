# Effective preliminary tail upgrade and exponential two-window Zak cutoff at a genuine F19 maximum

Private rigorous working note. This is a computable approximation modulus for the all-state supremum, NOT a proof that its value is 1 and NOT a certified finite-section optimization. Compared with the fixed critical one-window lattice it avoids the unique Gaussian Zak zero by a redundancy-two lattice.

## 1. Quantitative magnetic-dilation upgrade of the uniform exponential moment

Use the exact physical normalizations and previously proved inequalities of OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md and MAGNETIC_DILATION_EXPONENTIAL_TAIL_THRESHOLD.md. For an attained maximizer \(H(f)=1\) centered in absolute Husimi amplitude, the already established physical variance satisfies \(E_\nu |r|^2<2104\). Lab/standard Bargmann coordinate is \(z=(q+ip)/\sqrt2\), and the physical radius is \(\sqrt2|z|\). With the lab amplitude probability \(a(z)d^2z/(2\pi)\), \(a=|F|e^{-|z|^2/2}\), we claim the effective directional bound
\[
    E_\nu e^{\,0.3\operatorname{Re}(e^{-i\theta}z)}
       \le 1000e^{107}\qquad \text{for every }\theta .
\]
Rotations preserve the needed constants. It suffices to prove this on the real axis.

For \(0<\epsilon\le .001\) set \(s=(1+2\epsilon)^{-1/2}\), \(t=.3\), \(R=t/(2\epsilon)\), \(\delta=(1-s)R<t/2\). The legitimate magnetic filter
\[
 h_s(z)=e^{\delta z}F(sz+\delta),\qquad
 Z_\epsilon=E_\nu e^{t\Re z-\epsilon|z|^2},\quad g=h_s/H(h_s)
\]
has normalized output amplitude law under \(w=sz+\delta\) exactly \(d\nu_\epsilon=Z_\epsilon^{-1}e^{t\Re w-\epsilon|w|^2}d\nu(w)\), as proved in the magnetic-dilation note. Suppose \(Z_\epsilon\ge1000e^{107}\). On output physical \(|r|\le500\) one has \(|z|\le500/\sqrt2\) and \(|w|<354\), thus
\[
       \nu_g\{|r|\le500\}\le e^{107}/Z_\epsilon\le .001.                \tag{1}
\]

The previously audited magnetic angular/amplitude mismatch bound is
\[
 1-\Re\ell_f(g)\le \tfrac23(\log s)^2(2+4\epsilon)
                                    E_{\nu_\epsilon}|w-R|^2.
\]
For its last expectation, put \(Y=\epsilon(w-R)\). Completing the square gives
\(t\Re w-\epsilon|w|^2=(t^2/4-|Y|^2)/\epsilon\). For \(|Y|>.16\), the scalar function \(x\mapsto x e^{(t^2/4-x)/\epsilon}\) is decreasing on \(x\ge .0256\) because \(x>\epsilon\); its supremum there is at most \(.0256e^{-3.1}<.0012\). On the other region \(|Y|^2\le.0256\). Consequently \(E_{\nu_\epsilon}|Y|^2\le .0256+.0012/Z_\epsilon\le .0268\), and \(|\log s|\le\epsilon\) implies
\[
                   \Re\ell_f(g)> .964 .                             \tag{2}
\]
No unproved high-order moment of the tilted law is needed; all finite-\(\epsilon\) integrals converge by its Gaussian factor.

On the other hand use the previously proved Gaussian-marker bare real-cross estimate from OPTIMIZER_UNIFORM_EXPONENTIAL_MOMENT_25.md, with the same \(q=.99,\ m=2/(1+q),\ v=4q^2/(1-q^2)\) but carrier cutoff \(k_0=230\). The latter is an arbitrary positive cutoff in that estimate. The difference of marker centers has law \(K=U-U'+X\) with independent \(U,U'\) from the physical coherent-amplitude laws of \(f,g\), and \(X\sim N(0,vI_2)\). On \(|U|\le205,\ |U'|\ge500,\ |X|\le60\) its modulus is at least235. By (1), the variance bound, and the exact two-dimensional Gaussian tail,
\[
 \Pr(|K|<230)\le2104/205^2+.001+e^{-3600/(2v)}<.0513.
\]
Using \(m^2<1.011,\ 2\sqrt2/\pi\in(.900,.901)\), and the audited second-difference constant \(C<.770\), gives
\[
 \begin{split}
 \|\Re W(f,g)\|_1
 &\le (2\sqrt2/\pi)m^2+
  (\sqrt2-2\sqrt2/\pi)m^2\Pr(|K|<230)
  +\frac{4Cm^2}{230^2}\left(4+\frac8{1-q^2}\right)\\
 &< .901(1.011)+.515(1.011)(.0513)+1265/230^2
 < .962 .
 \end{split}
\]
This bound is for actual physical \(g\) and uses (1), not an assumption that the output tilt is a pure outer synthesis slice. The exact Euler equation at the actual optimizer says \(S\Re\ell_f(g)=\int \sigma\,\Re W(f,g)\); since \(S\ge1\), this contradicts (2). Hence \(Z_\epsilon<1000e^{107}\) for every sufficiently small \(\epsilon>0\) in the specified range. Monotone convergence proves the claimed directional bound.

Use 16 equally spaced directions in the lab plane. Their angle coverage is \(\pi/16\), and \(.3\cos(\pi/16)>.29\). The sum of their tilted exponentials dominates \(e^{.29|z|}\) pointwise. We have improved to the **effective** moment
\[
 E_\nu e^{\,(.29/\sqrt2)|r|}\le16000e^{107}<e^{117}.                   \tag{3}
\]
This complements, rather than replaces, the previous much smaller prefactor \(E_\nu e^{.005|r|}<25\) at a smaller rate. Interpolation between these effective bounds is particularly useful. The proof above is conditional on the established centered variance and marker inequalities, with signs and physical/lab radius factors explicitly retained.

## 2. Redundancy two removes the critical singular quotient

Fix square spacing \(L=\sqrt{2\pi}\). Zak transform as in FULL_F19_FIXED_CRITICAL_LATTICE_DISCRETE_CONVOLUTION_EQUIVALENCE.md uses \(x\in[0,L]\), \(\theta\in[0,2\pi]\), and periodic angular coordinate \(\phi=Lx\). Let \(g_0=ZG\) and \(g_1=Z(T_{L/2}G)=g_0(x-L/2,\theta)\) be the two actual coherent Gaussian windows. Their sole simple zeros are displaced by half an x-cell. In real torus coordinates define
\[
 Q=|g_0|^2+|g_1|^2,\quad
 C_j=F_Z\,\bar g_j/Q,\qquad F_Z=Zf .
\]
The quotients are periodic, since all three sections have the same transition function. The decomposition \(F_Z=C_0g_0+C_1g_1\) is exact. We need a uniform explicit analytic strip to truncate their Fourier coefficients.

**Real lower bound.** Subscripts on g denote windows, not coefficient indices. By quasiperiodicity, at any real torus point the real x distances to the two Gaussian packet centers modulo L are \(d\le L/4\) and \(L/2-d\). For a shift with centered distance at most \(bL\), \(0\le b\le3/8\), the triangle inequality gives
\[
 |g|\ge \pi^{-1/4}\left[e^{-\pi b^2}
    -\sum_{n\ge1}\big(e^{-\pi(n-b)^2}+e^{-\pi(n+b)^2}\big)\right].
\]
For clarity the pair of n-th terms is increasing in \(b\in[0,3/8]\): its derivative has sign of \(n\tanh(2\pi nb)-b\), nonnegative there by concavity of tanh for positive argument and its endpoint value. For n≥2 at worst \(b=3/8\) the sum of pairs is less than .001 by geometric decay (first exponent at least \(\pi(13/8)^2\)). If \(d\le L/8\), use \(e^{-\pi/64}>.95,\ e^{-49\pi/64}<.093,\ e^{-81\pi/64}<.02,\ \pi^{-1/4}>.75\). The first window then has magnitude \(>.75(.95-.093-.02-.001)=.627\). If \(L/8<d\le L/4\), the nearest window has magnitude \(>.75(.82-.18-.008-.001)=.473\) (using \(e^{-\pi/16}>.82,\ e^{-9\pi/16}<.18,\ e^{-25\pi/16}<.008\)); the second has magnitude \(>.75(.64-.30-.003-.001)=.252\) by the corresponding \(b=3/8\) estimates. In either case
\[
                     Q>.28                                              \tag{4}
\]
since \(.473^2+.252^2>.287\). These decimal exponential inequalities follow immediately by short Taylor bounds and \(3.14<\pi<22/7\).

**Complex strip for the fixed windows.** Extend \(Q=g_0g_0^\#+g_1g_1^\#\) holomorphically in \((\phi,\theta)\), where \(g_j^\#(\phi,\theta)=\overline{g_j(\bar\phi,\bar\theta)}\). It remains periodic, as the transition factors cancel, and is real on the real torus. For \(|\Im\phi|,|\Im\theta|\le.05\), reduce the real x of each Gaussian window to a nearest center, costing a quasi-period factor at most \(e^{.05}\), and use the defining Gaussian Zak series. Terms with centered index modulus \(n\ge1\) are bounded by
\(T_n=e^{-\pi(n-1/2)^2+.05n}\), with \(T_1<.5\) and \(T_{n+1}/T_n<.003\). The common prefactor \(\pi^{-1/4}e^{.05+.05^2/(2L^2)}<.81\). The modulus of the \(\phi\)-derivative factor is at most \(n+.509\), of the \(\theta\)-derivative at most \(n+1\); second factors are bounded respectively by \((n+.509)^2+.16\), \((n+.509)(n+1)\), and \((n+1)^2\). At \(n=0\) use these same polynomial bounds. For a polynomial envelope of degree at most two in this list, the ratio at successive positive n is less than3, so the weighted Gaussian tail for n≥1 is bounded by its first weighted term divided by \(1-.009\). These explicit series bounds give
\[
 |g_j|<2,\quad |\partial_\phi g_j|<2,\quad |\partial_\theta g_j|<3,\quad
 |\partial_{\phi\phi}g_j|<3,\quad|\partial_{\phi\theta}g_j|<4,\quad
 |\partial_{\theta\theta}g_j|<5.
\]
They hold also for \(g_j^\#\). Leibniz yields \(Q_{\phi\phi}\) sup ≤40, mixed ≤56, θθ ≤76. Along an imaginary segment from the real torus, the first derivative of Q is purely imaginary because Q is real on the real torus. Taylor's integral remainder therefore gives, for \(|\Im\phi|,|\Im\theta|\le\rho=.045\),
\[
        \Re Q\ge .28-\tfrac12(40+2\cdot56+76)\rho^2
                 >.045.                                               \tag{5}
\]
This is the desired explicit nonvanishing strip, with no complex-theta zero calculation beyond the real lower bound.

## 3. Uniform analyticity of the actual maximizing quotient and explicit tail

For complex \(x=\phi/L,\theta\) in the strip \(\rho=.045\), a unit coherent wavefunction has the exact Zak covariance
\[
 ZD(q,p)G(x,\theta)=e^{ip(x-q/2)} ZG(x-q,\theta-pL).
\]
It continues analytically. Reducing the real x of \(x-q\) to the nearest center costs at most \(e^{\rho(|q|/L+1.5)}\) on the original cell; the complex x phase costs at most \(e^{|p|\rho/L}\). The centered Gaussian series has modulus less than2 by the previous bounds. Thus
\[
 |ZD(q,p)G(x,\theta)|\le2e^{1.5\rho}e^{(\rho/L)(|q|+|p|)}
               \le2e^{1.5\rho}e^{b_\rho |r|},\quad b_\rho=\sqrt2\rho/L<.02547 .
\]
The same absolute domination on a slightly larger strip still within the uniform moment ensures that coherent synthesis gives a holomorphic \(F_Z\) there, not just a formal analytic continuation.

Interpolate (3) with the previously established smaller moment \(E e^{.005|r|}<25\). The Hölder interpolation fraction is
\(\vartheta=(b_\rho-.005)/(.29/\sqrt2-.005)<.103\), using \(L>2.5\), \(\sqrt2<1.415\). Thus
\[
       \log E e^{b_\rho |r|}<\log25+.103(117-\log25)<15 .
\]
In the coherent-synthesis formula \(f=2\int \mathrm{ph}(A_f)|q,p\rangle\,d\nu(q,p)\), H=1, giving
\[
 |F_Z|<4e^{1.5\rho} e^{15}<1.4\cdot10^7,\qquad
 |C_j|=|F_Zg_j^\#/Q|<7\cdot10^8
\]
uniformly on the angular strip by (5). Contour shifts in each variable (periodicity is exact) imply Fourier coefficient bounds
\[
          |c^{(j)}_{mn}|\le 7\cdot10^8 e^{-\rho(|m|+|n|)} .
\]
Truncate each of the two arrays at \(|m|,|n|\le N\), synthesize corresponding coherent shifts of G and \(T_{L/2}G\). The resulting actual finite vector \(f_N\) lies on the fixed *oversampled* lattice of q-spacing \(L/2\) and p-spacing L, not the original critical one. Triangle in H and two geometric tail sums give
\[
 \|f-f_N\|_H\le
  \frac{8(7\cdot10^8)(1+e^{-\rho})e^{-\rho(N+1)}}{(1-e^{-\rho})^2}
  \le6\cdot10^{12}e^{-.045N}=:\epsilon_N ,
\]
using \(1-e^{-.045}>.0439\).

Importantly the bounded canonical arrays have **well-controlled squared coefficient norm** independently of any oversampled near-null Gram direction. By Parseval on normalized torus Haar and (4),
\[
 \sum_j\|c^{(j)}\|_{\ell^2}^2
   =\int \frac{|F_Z|^2}{Q}\,dm
   \le\frac{\|f\|_2^2}{.28L}<1.43,
\]
since H(f)=1 implies \(\|f\|_2\le1\) and \(L>2.5\). The truncated array retains this bound. The total synthesized perturbation has \(H(f_N)\in[1-\epsilon_N,1+\epsilon_N]\).

Let \(S_N^{(2)}\) be the supremum of the true ratio J/H² on these two finite arrays. Vacuum included gives \(S_N^{(2)}\ge1\). For \(\epsilon_N\le .1\), the established bilinear Wigner bound gives \(S\le S_N^{(2)}(1+\epsilon_N)^2+\sqrt2\epsilon_N(2+\epsilon_N)\), hence
\[
           0\le S-S_N^{(2)}\le6\epsilon_N
              \le 3.6\cdot10^{13} e^{-.045N}.                      \tag{6}
\]
If S=1 the approximation statement is trivially true by the singleton vacuum array; otherwise the established attained maximizer supplies the input. Numerically the explicit conservative choices **N=810** and **N=860** give errors below .01 and .001, respectively (by direct comparison of exponents). These are still enormous finite sections: each has \(2(2N+1)^2\) complex coefficient variables. The stronger assertion useful to a finite-section certificate is that *one* near-maximizing vector has coefficient norm \(<1.2\) and H close to1, so one need not control a vanishing minimum oversampled Gram eigenvalue in that restricted upper search. The usual explicit polarized coherent Gaussian overlaps and cell-average matrix enclosures still evaluate these finite states; the simple critical-lattice parity-convolution kernel is not asserted unchanged at the half-flux lattice.

**Scope.** This does not verify the finite-section supremum or furnish the needed uniform PSD argument. A finite approximation with strictly positive tail δ cannot settle \(S=1\) by a bound \(S_N\le1\) alone. Local coherent equality is already present. The value of this theorem is an explicit smaller cutoff and bounded coefficients for potentially useful finite certificates, not an assertion about the global sharp endpoint.

## 4. Alternative smaller effective moment prefactor (useful for stable sample-dual frames)

The rate/prefactor tradeoff in §1 can be sharpened with another legal marker parameter, useful for truncation schemes whose coefficient decay is proportional to the radial exponent. We record this separately so the already checked estimates (3)–(6) remain unchanged.

Set \(t=.26,\ 0<\epsilon\le .001\) and use the same magnetic filter \(\delta=(1-s)t/(2\epsilon)<.13\). Suppose its tilted normalizing integral \(Z_\epsilon\ge1000e^{72}\). For output physical \(|r|\le390\), the map \(w=sz+\delta\) satisfies \(|w|<276\), hence \(t\Re w<72\), giving normalized test-state mass inside this ball at most .001.

In the angular-mismatch estimate, split at \(|Y|=|\epsilon(w-R)|=.135\). Tail square factor \(x e^{(t^2/4-x)/\epsilon}\) is decreasing at \(x\ge .018225\), and its supremum on that region is at most \(.018225e^{-1.325}<.005\). Thus
\[
 E_{\nu_\epsilon}|Y|^2\le .018225+.005/Z_\epsilon<.018235,\qquad
 \Re \ell_f(g)>1-\tfrac23(2.004)(.018235)>.9756 .
\]
Use the same general Gaussian-marker bare real-cross estimate now at marker parameter \(q=.976\), carrier cutoff157. Its \(m^2=(2/(1+q))^2<1.0245\) and \(v=4q^2/(1-q^2)<80.35\). On \(|U|\le199,\ |U'|\ge390,\ |X|\le33\), the center difference has modulus at least158. Thus the near probability is at most
\(2104/199^2+.001+e^{-33^2/(2v)}<.0554\).
The directional second-derivative coefficient \(4\cdot.770m^2(4+8/(1-q^2))<546\). It follows that
\[
 \|\Re W(f,g)\|_1<.901(1.0245)+.515(1.0245)(.0554)+546/157^2
 <.9745.
\]
This contradicts the actual Euler identity and the lower phase overlap just given, since \(S\ge1\). Monotone convergence as before proves a second effective directional estimate
\[
 E_\nu e^{.26 \Re(e^{-i\theta}z)}\le1000 e^{72}.
\]
Using 16 directions and \(.26\cos(\pi/16)>.254\) yields the alternative radial statement \(E_\nu e^{.254|z|}\le16000e^{72}\). Coordinates are standard Bargmann \(z=r/\sqrt2\); the physical rate is \(.254/\sqrt2\). This rate is weaker than .29, but its prefactor is substantially smaller. Both estimates are available and may be interpolated or selected according to a particular finite approximation algorithm. No change to the endpoint status results.
