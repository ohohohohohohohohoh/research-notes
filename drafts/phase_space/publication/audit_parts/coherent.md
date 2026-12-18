# Independent audit of the unrestricted coherent boundary

I checked the single-mode proof in [coherent_uniform.tex](../frozen_sources/coherent_uniform.tex) through its Section 8 and the full [coherent_multimode.tex](../frozen_sources/coherent_multimode.tex). The sharp uniform limit \(2/\pi\), logarithmic upper remainder, quantitative tangential obstruction, and genuinely multimode sharp family all survive the analytic audit. The theorem holds at each **fixed** mode number, throughout the unrestricted pure-state Bargmann \(\mathcal F^1_M\) space, with \(A=1\) and positive defect tending to zero. The audit verifies no optimality of the remainder order or uniformity of the neighborhood in \(M\). Photon-number truncation is separately audited.

The convention is \(\hbar=1\), \(z\in\mathbb C^M\) dimensionless,
\[
 d\mu=\pi^{-M}dV,\qquad d\gamma_M=\rho_MdV,\quad
 \rho_M=(2\pi)^{-M}e^{-|z|^2/2},\qquad
 A=\int|f|d\gamma_M,\qquad m=\int|f|^2 e^{-|z|^2}d\mu .
\]
For physical coherent amplitude \(\alpha_j=(x_j+ip_j)/\sqrt2\), the Bargmann kernel label is \(a=\bar\alpha\) and the Wigner coordinate is \(z=2\bar\alpha\), with \(\int W_f dV=m\). The homogeneous functionals are \(D=A^2-m\), \(N=\|W_f\|_1-m\), \(R=N/D\) for \(D>0\), and \(\widehat D=D/A^2\). Physical normalization sets \(m=1\) and \(D_{\mathrm{phys}}=A^2-1\). The convention \(A=1\) uses the same \(R\) and sets \(D=\widehat D=D_{\mathrm{phys}}/(1+D_{\mathrm{phys}})\), so a physical defect threshold \(\delta\) maps to \(\delta/(1+\delta)\). For a normalized pure state the Rényi-\(1/2\) entropy excess above the \(M\)-mode vacuum is \(2\log A\), because \(\int\sqrt{Q_f}\) equals its vacuum value times \(A\). All examples and estimates concern pure states. The full-space paper proof is [coherent.tex](../supplement_parts/coherent.tex).

## Verification

From the workspace root, the exact symbolic run is
```powershell
& 'C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe' -file 'publication/verification_logs/coherent_audit/audit.wl'
```

Wolfram 15.0.1 on Windows returned **41/41 True**. The [script](../verification_logs/coherent_audit/audit.wl) and [log](../verification_logs/coherent_audit/audit.log) record per-test assumptions and exact results. The variables are dimensionless, \(M\) is a positive integer where the survival probability is used, radii are positive and the moving-radius defect satisfies \(0<d<1\). General Gamma integrals are checked on their broader convergent real domains. The analytic work below separately checks the area formula, absence of atoms at critical points, distributional Green bounds, compactness, order of limits, and sharpness. The original one-off SciPy diagnostic was rerun and logged [here](../verification_logs/coherent_audit/source_python_rerun.log).

## Result ledger

In the source column, “single” and “multi” refer to the two LaTeX sources linked above. The [machine-readable registry](registry_coherent.json) supplies statement, scope, verification and priority for every record.

| ID | Result | Status | Source lines |
| --- | --- | --- | --- |
| [T101](#t101) | Quantitative Wehrl stability and centering | `CHECKED` | single 21–28, 48–57; multi 24–36, 63–84 |
| [T102](#t102) | Centered amplitude control and compact directions | `CHECKED` | single 59–72, 199–205; multi 86–103, 338–344 |
| [T103](#t103) | Parity, Wigner tails and linearization | `CHECKED` | single 72, 75–79, 205–209; multi 105–119, 256–266 |
| [T104](#t104) | Single-mode Jensen kernel and fast radial comparison | `CHECKED` | single 81–85, 112–134 |
| [T105](#t105) | Value plane coarea and circle identity | `CHECKED` | single 87–109, 136–148; multi 177–212 |
| [T106](#t106) | Uniform value-plane Green estimate | `CHECKED` | single 112–171; multi 195–230 |
| [T107](#t107) | Finite-radius energy absorbs the Fock diagonal | `CHECKED` | single 188–193, 211–216; multi 234–254, 358 |
| [T108](#t108) | Uniform single-mode coherent boundary | `CHECKED` | single 30–39, 43–45, 176–194, 199–223 |
| [T109](#t109) | Gamma-weighted complex slicing and exterior Jensen potential | `CHECKED` | multi 122–174 |
| [T110](#t110) | Uniform multimode circle lemma | `CHECKED` | multi 195–230 |
| [T111](#t111) | Quantitative upper bound at fixed M | `CHECKED` | multi 256–288 |
| [T112](#t112) | Sharp displaced coherent-beam families | `CHECKED` | single 43; multi 291–323 |
| [T113](#t113) | Entanglement and passive mode-support of sharp examples | `CHECKED` | multi 325–330 |
| [T114](#t114) | All pure states: fixed-M sharp boundary theorem | `CHECKED` | multi 23–55, 284–288, 291–335 |
| [T115](#t115) | Tangential obstruction and vanishing extremizing direction | `CHECKED` | single 176–194; multi 338–361 |
| [T116](#t116) | Single-photon gap and exclusion of coherent escape in maximization | `CHECKED` | single 35–37, 194–196; multi 57–60 |
| [T117](#t117) | Exact scalar numerical enclosures and a Green singular value | `CHECKED` | single 230–235; multi 226–230 |
| [T118](#t118) | Floating critical-value diagnostic | `NUMERIC_ONLY` | single 237; coherent_uniform_check.py 34–69 |

<a id="t101"></a>

### T101 Quantitative Wehrl stability and centering

Theorem 3 of Frank, Nicola and Tilli allows any continuous nonlinear convex \(\Phi\) with \(\Phi(0)=0\), including \(-\sqrt{s}\). Remark 12 gives the fixed-\(M\) transfer. For \(m=1\) the Husimi functional is \(-2^MA\); its coherent value is \(-2^M\). For rank-one projectors with squared overlap \(T\), their difference has eigenvalues \(\pm\sqrt{1-T}\), so squared trace distance is \(4(1-T)\). Multiply the resulting stability inequality for \(A-1\) by \(A+1\ge2\) to obtain the homogeneous estimate. For \(\mathcal F_M^1\) one may first use finite polynomials, whose continuity in \(A\) via Fejér means embeds the entire space in the Hilbert Fock space. Hilbert approximation by polynomials gives vanishing of \(c_f\) at infinity, uniformly across the approximation. Thus \(T\) is attained and equality \(T=m\) forces a coherent vector by Hilbert Cauchy–Schwarz. After centering we divide by a number of modulus \(\sqrt T\). This gives \(d=D_0/T\); the stationarity of the \(2M\) real overlap derivatives eliminates every degree-one coefficient. [Frank–Nicola–Tilli, Theorem 3 and Remark 12](https://arxiv.org/pdf/2307.14089)

<a id="t102"></a>

### T102 Centered amplitude control and compact directions

Away from \(w=-1\), \(\Delta|1+w|=1/|1+w|\), with the same locally integrable density and no mass at \(-1\). For \(\Psi(w)=\sqrt{1+|w|^2}-1\), the analytic inequality \((2+|w|^2)/(1+|w|^2)^{3/2}\le 2/\sqrt{1+|w|^2}\) gives subharmonicity of \(|1+w|-\Psi(w)/(2\sqrt2)\). Circle-then-radial averaging is valid on each complex line, including every direction at fixed \(M\). The set bound follows by Cauchy–Schwarz applied to \(\sqrt{\Psi(h)}\sqrt{\Psi(h)+2}\), even when \(|h|^2\) is absent from \(L^1(\gamma_M)\). In a centered sequence the reproducing-kernel bound and Montel give a locally uniform subsequence. Positive tail control for \(h/\sqrt d\) and its limit follows from the set inequality and Fatou; combining it with uniform convergence on compact balls gives \(A\)-convergence. The embedding gives Hilbert convergence. Since \(\Psi(h_j)/d_j\to |g|^2/2\) pointwise, Fatou gives \(g\in L^2(\gamma_M)\).

<a id="t103"></a>

### T103 Parity, Wigner tails and linearization

Coherent resolution gives a polarized endpoint integral at \(u,v=z-u\) with coefficient \(2^{-M}\) times \(d\mu(u)d\mu(v)\). On \(|u+v|>L\), one endpoint has modulus \(>L/2\). This gives the two-sided tail estimate with coefficient \(2^{M+1}\), and integration over every pair gives the full polarized bound with coefficient \(2^M\). The identity \(N=2\int(-W)_+\) localizes the effect of \(W_h\) to \(|z|>S\) once \(2\eta+e^{S^2/2}m(h)<1\). Outside the ball the error is at most twice the Wigner tail. The fixed-\(S\) error is \(O_M(d(\sqrt d+e^{-S^2/32}))\) once \(d\) is sufficiently small depending on \(S\); \(S\) is sent to infinity after the sequence limit. The single-mode sharper power follows from the exact planar Gaussian tail. Gagatsos already has the unrestricted single-mode absolute-integral bound by the same coherent resolution. [Gagatsos, Proposition 2](https://arxiv.org/html/2611.30969v1#S5)

<a id="t104"></a>

### T104 Single-mode Jensen kernel and fast radial comparison

The flux test is \(2\pi rK'(r)=-e^{-r^2/2}\to-1\); for \(r>0\) the density is \(\rho_1\). Jensen averaging establishes the stated sign without assuming behavior at infinity beyond the growth conditions. In the representation \(K=e^{-u}L(u)/(4\pi u)\), \(u=r^2/2\), Jensen gives \(L\ge u/(u+1)\), while differentiating under the integral yields \(|L'|\le u^{-2}\) and \(|L''|\le2u^{-3}\). The bounds on \((\log L)'\) and \((\log L)''\), and the cancellation of \(\Delta\log u\), give \(2+12u^{-2}+8u^{-3}\le22\) for \(u\ge1\). The transition cutoff contributes at most \(42/S^2\); \(\sigma\) and its first two derivatives match both endpoints. Finally \(K\le\rho_1/r^2\) and \(22+42/S^2\le33\) for \(S\ge2\).

<a id="t105"></a>

### T105 Value plane coarea and circle identity

The normal projection is a real affine coordinate with unit coefficient, so \(\Delta\ell_b\) is exactly arclength on \(w=b(1+it)\). The Jacobian is \(|b|\). For the composed measure, coarea away from critical points gives \(|\nabla \operatorname{Re}(\bar b p/|b|)|\) times level-set arclength; a holomorphic branch converts this to arclength in the value plane. At a critical point of order \(n-1\), the positive part of the affine projection changes by at most \(O(r^n)\) from its value there. Testing its Laplacian against a compact bump of scale \(r\) shows that the mass near the point tends to zero, excluding atoms. The angular identity follows from splitting a projected real part into absolute and signed pieces and applying the absolute cosine mean. At a zero of \(1+p\) of order \(n\), the density \(|p'|^2/|1+p|\) is \(O(r^{n-2})\), integrable locally, with flux of the modulus \(O(r^n)\). This justifies distributional differentiation and angular interchange. The exact relation at \(b_0\) is \(4J_G(b_0)=2\mathbb E_q(-1-2\operatorname{Re}p)_+\).

<a id="t106"></a>

### T106 Uniform value-plane Green estimate

For compactly supported smooth tests \(\varphi\ge0\) on the punctured value plane, the area formula preserves every preimage and \(|B_t'|^2\Delta\varphi(B_t)=\Delta(\varphi\circ B_t)\). A nonconstant polynomial makes the pullback compact. On \(k>0\), the identity
\[
 \Delta(|B_t|k)=|B_t|k\big(\Delta\log k+|\nabla\log(|B_t|k)|^2\big)
\]
holds where \(B_t\ne0\). At a cutoff zero the \(C^2\) nonnegative product has nonnegative Laplacian. The resulting pushforward error is finite on compact sets away from zero, using \(|B_t|\ge c\Rightarrow |t|\le|p|/c\) and Gaussian decay. Thus the distributional lower bound is valid, including at critical values. Regularizing the truncated positive logarithm and mollifying its circular measures proves comparison with the sign “center \(\le\) circle mean plus error.” Send the inner radius to zero before enlarging the outer radius to \(1/2\). The circle tangency at \(b=0\) is a measure-zero angular exception, and \(0\le J_k\le\int|p|q\) takes care of domination. The source's scalar split at \(a_t=|1+it|=|w|\) and \(a_t=4|w|\) gives zero, a logarithmic integral bounded by \(8|w|\), and a far contribution bounded by \(4\pi |w|^2\) or \(8|w|/3\) as appropriate. The isolated zero of the log denominator is locally integrable. Hence the remainder is independent of degree and coefficients, keeping the essential \(S^{-2}\).

<a id="t107"></a>

### T107 Finite-radius energy absorbs the Fock diagonal

The one-mode monomial calculation can be read directly from \((n/2)\int_0^\infty e^{-t^2/2}\min(t,S)^{2n}dt/t\). Keeping \(t\le S\) and rescaling gives \(n2^{n-1}\int_0^{S/\sqrt2}r^{2n-1}e^{-r^2}dr\). The competing truncated Fock moment is at most \(2n\) times the same integral by integration by parts with a nonnegative endpoint correction on the opposing side. In all dimensions the Jensen energy equals the full averaged \(\gamma_M\) moment divided by four for \(S=\infty\). Keeping random radii \(s\le S\) gives the truncated inequality. The dilation \(z=\sqrt2w\) and common phase orthogonality multiply degree \(n\) by \(2^{n-2}\); \(n\ge2\) is indispensable. Cross terms between equal-degree mixed monomials remain within \(H_n\) and are treated exactly by homogeneous scaling. For every finite \(S\) the quantities are finite by continuity and the locally integrable logarithmic singularity.

<a id="t108"></a>

### T108 Uniform single-mode coherent boundary

Starting from any sequence in the boundary neighborhoods, the centered compactness argument yields the sharp limsup bound in T115 independently of the moving-radius argument. For the quantitative rate \(S^2=\log(1/d)/8\), reproducing kernels give \(\sup_{|z|\le2S}|h|\le\kappa_1^{-1/2}d^{1/4}\), so the central level set for \(b_0\) is disjoint from the truncated inner ball. The circle integral retains the inner Fock energy loss. Combining it with \(2x\le d+m(h)\) and the tail bound gives the negative correction \(-2m(h)/(\pi d)\). The planar Gaussian tail at \(S/2\) has exponent \(e^{-S^2/16}=d^{1/128}\). All constants are independent of the polynomial degree. For the entire-function passage, fix the function (and its small positive \(d\)) and let the center-preserving Fejér degree grow; continuity gives the claim at its \(d\). Then pass to the uniform small-defect supremum. The separated two-coherent example T112 gives the lower bound.

<a id="t109"></a>

### T109 Gamma-weighted complex slicing and exterior Jensen potential

The probability law is \(u=|z|^2/2\sim\Gamma(M,1)\). Averaging \(\omega\) on the unit sphere and the independent uniform phase on the slice gives the correct radial-shell law, with \(\Gamma(M)\) and \(2\pi\) both required. Jensen's averaged logarithm has derivative flux \(-T_M(u)\) and a mass \(-1\) at zero. If \(y\ge u\ge2(M-1)\), terms below the leading term have adjacent ratios at most \(1/2\). Therefore \(T_M(y)\le2e^{-u}u^{M-1}e^{-(y-u)/2}/(M-1)!\), giving \(G_M\le4q_M/r^2\). The logarithm-of-integral curvature identity follows by differentiating \(\nabla\log G_M\) and yields the mean component curvature plus nonnegative variance. For \(j=0\) the curvature loss uses \(v/(u+v)^2\le1/(4u)\); for \(j\ge1\) it is at most \(2\). Combining \(-\Delta\log G_M\le5/2\) with the cutoff contribution gives \(4(5/2+42/S^2)\le52\). No substitution of a planar Gaussian law at \(M>1\) is admissible.

<a id="t110"></a>

### T110 Uniform multimode circle lemma

Apply T106 with the \(Q\) constructed in T109. Since \(52\cdot45/(2\pi)<373\) the bound is uniform over polynomial slices, for every direction. Constant slices equal zero by \(p(0)=0\) and contribute zero. For the angular average there is no dimension-dependent integration constant beyond the radial law: the circle is in the one complex value of \(p\) and has parameter probability measure \(d\theta/\pi\).

<a id="t111"></a>

### T111 Quantitative upper bound at fixed M

The positive-density check in T103 and cutoff equality in T108 hold uniformly in every slice. Averaging the full \(J_{G_M}\) around the circle yields \(x\). The truncated circle integral loses at least \(E_S(h)/(1+\eta)\), with \(\eta\) from the moving-radius pointwise estimate. Hence
\[
 N\le\frac4\pi\left(x-\frac{E_S(h)}{1+\eta}\right)
     +C_M d\big(S^{-2}+\sqrt d+e^{-S^2/32}\big).
\]
Use \(E_S(h)\ge m(h)-m(h;|z|>S/\sqrt2)\) from T107 and control the tail with T102. Choosing \(S^2=\log(1/d)/8\) gives the stated bound with \(e^{-S^2/32}=d^{1/256}\). Since \(\sqrt m\le A\) and \(\|W(f,g)\|_1\le2^M A(f)A(g)\), Fejér passage works at any fixed small positive \(d\); varying the cutoff radius with each approximant causes no issue because the final right hand side depends continuously on positive \(d\). The Fejér means preserve common-rotation centering and \(T=1\). Translate \(d=D_0/T\) with \(T\to1\) uniformly. Constants and thresholds depend on \(M\) through at least Wehrl stability and tail estimates.

<a id="t112"></a>

### T112 Sharp displaced coherent-beam families

The exact matrix element for coherent \(K_a,K_b\) is
\[
 W(a,b;z)=\rho_M(z-a-b)
 e^{i\operatorname{Im}[(\bar b-\bar a)\cdot z-\bar b\cdot a]} .
\]
For the orthogonal displacements, all unordered midpoint labels \(a_i+a_j\) (including diagonal \(i=j\)) are distinct; their distances are at least \(L\). Balls of radius \(L/3\) separate the Gaussian envelopes. The inequality \(|\,|F|-|G|\,|\le|F-G|\) bounds the total error when restricting each term to its ball. The real cosine frequency of a cross pair is \(|a_i-a_j|\). The Fourier series of \(|\cos|\) has absolutely summable coefficients with mean \(2/\pi\); each nonconstant harmonic vanishes in the large-frequency Gaussian integral. Thus no assumption about relative interference signs is needed. For each \(\delta>0\), choose \(t\) so that the limiting normalized defect lies **strictly** between \(0\) and \(\delta\), then let \(L\to\infty\). Taking \(t\to0\) first provides no such argument. The two-beam state and its leading interference mechanism are prior art; the published preprint uses them to refute the analogous claims above Rényi-\(1/2\). [Gagatsos, Section VI](https://arxiv.org/html/2611.30969v1#S6)

<a id="t113"></a>

### T113 Entanglement and passive mode-support of sharp examples

For each bipartition of the original modes, the sum can be written \(u_A\otimes 1_B+1_A\otimes v_B\), with both local excitations nonconstant when \(L,t>0\). The two terms are linearly independent on each side, giving Schmidt rank exactly two by the rank of the induced Hilbert–Schmidt operator. Passive rotations preserve the dimension of the space of constant directional derivatives that vanish identically. For this family, a vanishing derivative implies \(\sum_j v_j e^{Lz_j}=0\), so varying one \(z_j\) at a time forces \(v_j=0\). This proves active dimension \(M\) even after passive mixing. Entanglement across each original split and passive mode-support are distinct properties.

<a id="t114"></a>

### T114 All pure states: fixed-M sharp boundary theorem

The lower and upper estimates apply to the very same \(A=1\), positive-defect supremum. In particular \(B_M(\delta)\) is finite for every fixed \(M\): near zero use T111, while away from zero use the polarized Wigner estimate. The uniform sharp boundary is a local theorem about pure states, whereas the global inequality \(\|W_f\|_1\le A(f)^2\) is the \(R\le1\) conjecture in this convention. The original conjecture is posed for single-mode states (and its pure-state reduction is proved there). [Gagatsos, Eq. (7), Proposition 1](https://arxiv.org/html/2611.30969v1)

<a id="t115"></a>

### T115 Tangential obstruction and vanishing extremizing direction

For any strong cluster direction use fixed \(S\) and \(\eta_j=\kappa_M^{-1/2}\sqrt{d_j}e^{2S^2}\). Local uniform holomorphic convergence controls derivatives uniformly on every ball and every unit direction. Thus \(E_S(h_j)/d_j\to E_S(g)\) by dominated convergence with the integrable Jensen kernel. Both the Wigner and curvature remainders divided by \(d_j\) tend, in limsup, to quantities vanishing as \(S\to\infty\). Since \(2x_j/d_j\to1+m(g)\), the estimate follows by monotone convergence to the exact full energy \(\frac14\int|g|^2d\gamma_M\). Homogeneous mass gives \(\int|g|^2d\gamma_M\ge4m(g)\). Every cluster direction has zero Hilbert norm if \(R_j\to2/\pi\), hence is identically zero. Relative compactness then gives convergence of the whole normalized perturbation. This is stronger than small-defect Hilbert closeness alone.

<a id="t116"></a>

### T116 Single-photon gap and exclusion of coherent escape in maximization

For the one-photon Bargmann monomial \(f(z)=z\), \(W_f=(|z|^2-1)\rho_1\) and \(m=1\). The weighted amplitude norm is \(\sqrt{\pi/2}\). The negative region \(r<1\) gives \(N=4e^{-1/2}-2\) by radial integration. Appending vacuum to the tensor product preserves all three integrals. The low-defect gap from T108/T114 therefore excludes every subsequence approaching zero defect within a global maximizing sequence. Other modes of escape and global attainment still require separate analysis.

<a id="t117"></a>

### T117 Exact scalar numerical enclosures and a Green singular value

The independent Wolfram script checks the outward intervals by exact rational arithmetic based on Machin's identity and alternating exponential truncation. Sign-dependent interval denominators are positive. For \(I(-1/2)\), \(t=\sinh v\) and the evenness of the integral give \(\int_0^\infty\log\coth v\,dv\). The geometric logarithm series has positive coefficients here and Tonelli gives the sum of reciprocals of odd squares, \((1-2^{-2})\zeta(2)=\pi^2/8\). This single path's divergence is logarithmic and integrable. The uniform Green bound follows separately from the scalar estimate in T106.

<a id="t118"></a>

### T118 Floating critical-value diagnostic

Both quadratures from the shipped source diagnostic were rerun successfully. CAS verifies the critical value and the vanishing first derivative exactly, with nonzero second derivative. The quadratures use floating root finding and integration and should be cited as a diagnostic only. The unrestricted critical-value proof uses coarea and the distributional argument in T105/T106.

## Scope and priority

The Gaussian moments, coherent-state identities, and published Wehrl stability are ingredients. The local uniform upper bound, the quantitative remainder, the fixed-\(M\) extension including arbitrary pure entanglement, and the tangential obstruction are candidates for original results. The source preprint establishes the prior two-coherent construction and the global problem framing. A priority claim needs the separate literature review. For a paper version, use the word “fixed” for the mode number, give the \(\gamma_M\) radial law explicitly, preserve the order of limits in T106/T112/T115, and distinguish the no-photon-cutoff function space from the proof's spatial cutoff.
