# A physical integrable critical boundary with infinitely many odd stellar roots in its tangent

Status: rigorous obstruction to classifying critical tangents as finite-odd-divisor using only the previously derived tangent envelope and remote phase-dual necessary condition. This is a genuine pure Hilbert-space state realizing the tangent at a finite integrable boundary. It is NOT an actual ambient F19 optimizer and its full Euler/Hessian is not asserted. There is no F19 counterexample or endpoint proof. It does not refute an optimizer-specific classification that uses further signed rows.

Use natural holomorphic Bargmann \(z=x+iy\), \(d\mu_H=d²z/(2\pi)\), \(a_F=|F|\exp(-|z|²/2)\), \(H=\int a_F d\mu_H\). Fix \(0<a<1/2\) and a positive \(\beta\) to be chosen sufficiently large. The candidate tangent is
\[
h(z)=e^{z²/2-\beta z}\cos(a z),\qquad G_0(z)= e^{\beta z}h(z)=e^{z²/2}\cos(a z).
\]
It has infinitely many simple stars \(z=(\pi/2+k\pi)/a\) for integers k. It is normalized by h(0)=1, G0'(0)=0, and
\[
a_{G_0}(x+iy)=e^{-y²}|\cos(a(x+iy))|
\le e^{-y²}\cosh(a y)\le e^{-(1-a²/2)y²}\le1.
\]
Thus precisely the one-sided normalized global envelope of ordinary critical boundary tangent selection is obeyed, \(a_h(z)e^{\beta x}\le1\). The tangent is nonphysical in H: along all real intervals with \(|\cos(a x)|\ge1/2\), and in a fixed narrow imaginary strip, \(a_h\) grows exponentially as x→−∞, so \(\int a_h=\infty\).

## 1. Its coherent phase dual norm can be arbitrarily small despite its infinite odd divisor

Define the phase support functional \(\ell_h(g)=\int e^{-|z|²/2}\overline{\operatorname{ph}h(z)}\,g(z)d\mu_H\). We prove
\[
\|\ell_h\|_{H^*}\le 2 C_a/\beta                                       \tag{1}
\]
with finite C_a independent of \(\beta\). Consequently for any prescribed positive threshold, in particular \((2\sqrt2/\pi)/S\) in the whole previously verified interval of possible S, sufficiently large \(\beta\) obeys the known necessary remote tangent dual bound.

For a normalized coherent generator \(c_\alpha(z)=\exp(\bar\alpha z-|\alpha|²/2)\), recenter \(z=\alpha+w\), \(\alpha=A+iB\), \(w=x+iy\). The Gaussian amplitude weight is exactly \(e^{-(x²+y²)/2}\). A direct phase computation gives the integrand in \(\ell_h(c_\alpha)\), up to a constant unit factor, as
\[
e^{-(x²+y²)/2}e^{i\beta y-i x y-2iB x}\,
      \overline{\operatorname{ph}\cos(a(\alpha+w))}.
\]
In particular all \(\alpha\)-dependent rapid phase \(e^{-2i Bx}\) is independent of y, so integration by parts in y retains a uniform β denominator.

The phase of \(\cos(a z)\) has \(|\partial_y\operatorname{ph}\cos(a z)|\le a|\tan(a z)|\) off its simple stars. Outside fixed-radius disjoint disks about those real lattice stars, \(|\tan(a z)|\) is uniformly bounded: for large imaginary part this follows from its elementary sine/cosine formula, and in the remaining horizontal strip reduce by periodicity to a compact cell away from the pole. In each disk the singularity is bounded by \(C/|z-z_k|\), since each root is simple. Hence its phase derivative has a Gaussian-weighted L1 bound uniform over the Gaussian center \(\alpha\): for the singular sum, each disk contributes its finite inverse-radius integral times a Gaussian factor depending on distance to \(\alpha\); the sum of those Gaussian factors over the fixed-separated lattice is uniformly bounded. Boundary terms on excluded disks of radius \(\varepsilon\) tend to zero as \(\varepsilon\sum_k\sup_{\mathrm{disk}}e^{-|z-\alpha|²/2}\) for each \(\alpha\); the same lattice bound is uniform. At infinity the Gaussian removes the boundary. Derivatives of the other two y-dependent factors cost only |y|+|x|, integrable against the standard Gaussian. Therefore ordinary punctured-plane integration by parts yields
\[
|\ell_h(c_\alpha)|\le C_a/\beta \quad(\text{all }\alpha).
\]
The coherent synthesis \(g=\int A_g(\alpha)c_\alpha\,d²\alpha/\pi\) is absolutely convergent in the finite-H class and has coefficient L1 mass \(2H(g)\). The bounded phase support functional thus gives (1). No assertion is made that this is an exact norm or a lower bound.

This shows failure of a finite odd-divisor conclusion even after requiring the known tangent envelope and pure Euler phase-functional inequality, considered as necessary conditions alone.

## 2. A genuine physical vector producing this exact nonphysical tangent at an integrable finite boundary

The previous h alone is a legitimate *profile*, not a Hilbert-space state. We now realize it as a genuine remote local tangent of a single physical state with finite H and integrable critical tilt.

Choose \(p>1\) (e.g. p=2) and \(\lambda=\beta/\sqrt2\). In physical position coordinate let
\[
\psi(s)=e^{-\lambda\sqrt{1+s²}}(1+s²)^{-p/2},\qquad
F_\psi(z)=\mathcal B\psi(z)=e^{z²/2}P(z),
\]
where the holomorphic branches on the real axis are positive, and
\[
P(z)=\pi^{-1/4}\int_{\mathbb R} e^{-(s-\sqrt2 z)^2/2}\psi(s)\,ds.
\]
The integral is entire by dominated convergence on complex compact sets; ψ is nonzero and belongs to L². Define the final physical vector by its Bargmann function
\[
F(z)=F_\psi(z)\cos(a z).
\]
Although multiplying by an entire exponential-type factor need not always preserve finite H, it DOES here, as the following bound proves.

For any fixed \(0<\sigma<1\), ψ extends holomorphically to the strip \(|\Im s|<1\), with
\[
|\psi(t+i\sigma')|\le C_{\sigma,\lambda,p}e^{-\lambda|t|}(1+|t|)^{-p}
\quad(|\sigma'|\le\sigma).
\]
Indeed \(1+s²\) has no zero in the strip and the indicated sqrt/log branch is analytic; as real t→±∞, its sqrt is \(|t|+i\sigma'\operatorname{sign}t+O(1/|t|)\) uniformly on the closed substrip. Compactness pays the bounded remainder and the inverse polynomial. The coherent amplitude \(e^{-|z|²/2}F_\psi(z)\) for \(z=X+iY\), up to an irrelevant phase, is the Gaussian short-time Fourier integral
\[
\pi^{-1/4}\int e^{-(s-\sqrt2 X)^2/2}e^{i\sqrt2 Y s}\psi(s)\,ds .
\]
Shift the real contour by \(i\sigma\operatorname{sign}Y\). Vertical boundary integrals vanish by the Gaussian and the above strip bound; this gives \(e^{-\sqrt2\sigma|Y|}\). Complete the remaining absolute Gaussian convolution with \(\psi\): use
\(e^{-\lambda |t|}\le e^{-\lambda\sqrt2|X|}e^{\lambda|t-\sqrt2 X|}\) and
\((1+|t|)^{-p}\le (1+\sqrt2|X|)^{-p}(1+|t-\sqrt2 X|)^p\).
The translated Gaussian integrates the polynomial-exponential factor to a fixed constant. Hence
\[
|A_{F_\psi}(X+iY)|\le C (1+|X|)^{-p} e^{-\beta|X|-\sqrt2\sigma |Y|}.
\]
Multiplying by cos(a z), whose modulus is \(\le e^{a|Y|}\), gives
\[
\boxed{a_F(X+iY)\le C(1+|X|)^{-p}e^{-\beta |X|-c|Y|},\quad c=\sqrt2\sigma-a>0.} \tag{2}
\]
Choose e.g. \(a=1/4,\sigma=3/4\), so c>0.81. In particular F has finite positive H and bounded amplitude. As the coherent amplitude is both L1 and bounded, its L2 integral is finite, so F represents a nonzero physical pure Hilbert state. Both coordinates have an open rectangle of exponential moments around zero. The boundary value \(b=(\beta,0)\) is integrable because p>1 and c>0.

To verify that it really is a boundary and to identify the tangent, compute the exact exterior Gaussian convolution asymptotics. Let real \(X\to+\infty\) and w vary over a fixed complex compact set. Substitute \(s=\sqrt2 X+t\) in P. Then
\[
e^{\beta X}(\sqrt2X)^p\psi(\sqrt2X+t)\to e^{-\lambda t}
\]
uniformly for t in real compact sets. For large X the normalized function is bounded by \(C e^{\lambda|t|}(1+|t|)^p\) for all real t, by the same triangle inequalities used above (and \(\sqrt{1+s²}\ge|s|\)). The translated complex Gaussian \(e^{-(t-\sqrt2 w)^2/2}\) has an integrable uniform Gaussian envelope on w compact. Hence dominated convergence, locally uniformly in complex w, gives
\[
e^{\beta X}(\sqrt2 X)^p P(X+w)
\longrightarrow
\pi^{-1/4}\sqrt{2\pi}\,e^{\lambda²/2}e^{-\beta w}.
\]
The complex Gaussian integral has the displayed value by completion of the square, initially for w real and then by analyticity. In particular \(P(X)>0\) and
\[
P(X+w)/P(X)\longrightarrow e^{-\beta w}                            \tag{3}
\]
locally uniformly in complex w.

On any fixed bounded imaginary strip, (3) with w=iY gives a uniform asymptotic lower bound for |P(X+iY)| proportional to \(e^{-\beta X}X^{-p}\), for X sufficiently large. Since \(|\cos(a(X+iY))|\ge|\cos(aX)|\), its modulus is bounded below on a fixed positive fraction of real periods. Also \(|e^{z²/2}|e^{-|z|²/2}=e^{-Y²}\). Thus for any \(t>0\), the integral of \(a_F e^{(\beta+t)X}\) diverges on that strip, proving b is exactly a finite boundary (not an interior point). Bound (2) verifies convergence precisely at b.

Finally choose \(X_j=2\pi j/a\), so cos(aX_j)=1. The positive-center-normalized magnetic translate is
\[
h_j(w)=\frac{e^{-X_j w-X_j²/2}F(X_j+w)}{a_F(X_j)}
=e^{w²/2}\frac{P(X_j+w)}{P(X_j)}\cos(a w).
\]
Equation (3) gives \(h_j\to h\) locally uniformly. There is also a common finite-slope envelope: by (2), its denominator asymptotic, and \((1+X_j)/(1+|X_j+\Re w|)\le1+|\Re w|\),
\[
a_{h_j}(w)e^{\beta\Re w}\le C(1+|\Re w|)^p e^{-c|\Im w|}.
\]
For \(X_j+\Re w<0\) an additional factor \(e^{\beta(X_j+\Re w)-\beta|X_j+\Re w|}\le1\) only helps. In particular the hypotheses of root-repaired local weighted test convergence are met, and the limiting tangent has the stronger normalized pointwise envelope \(a_{G_0}\le1\) checked in §0.

This is an actual physical finite-integrable-boundary tangent with infinitely many simple odd stars and arbitrarily small coherent phase dual norm. It does not meet or disprove the full Euler/Hessian conditions of an actual global maximizer. Therefore no finite odd-divisor classification follows from boundary integrability, the common holomorphic envelope, or the first remote Euler dual-norm upper bound alone. The signed optimizer constraint or a new weighted-flux comparison is still indispensable.

All estimates are explicit in fixed \((a,p,\sigma,\beta)\) with β chosen sufficiently large for (1). No external posting, experiment or numerical assumption is used.