# Exact multi-anchor spectral decomposition, shared Wigner sign, and positive-correlation reconstruction obstruction

Private analytic F19 working result. This uses the directly proved peak-centered S_8,S_32 criterion to construct many genuinely safe local profiles for arbitrary original f. It also identifies a precise obstruction to one natural positive translation-invariant cross-anchor coupling. It does NOT establish the remaining integrated cross cancellation or full sharp F19. No search or coherent-cap tuning.

## 1. A constructive one-photon-corrected Gaussian anchor resolution

Use coherent coordinates alpha and dmu(alpha)=d²alpha/pi, with dmu_H=dmu/2. H(f)=(1/2)int |A_f|dmu, A_f(alpha)=<alpha|f>, J=||W_f||_1. For any nonzero pure finite-H f and integer n>=0 let
 c_n(alpha)=<D(alpha)n|f>,  H_n=H(|n>)=2^(n/2)Gamma(n/2+1)/sqrt(n!).
These window overlaps are absolutely integrable. Indeed coherent resolution and covariance give
 int |c_n(alpha)|dmu(alpha) <= int |A_f(z)|dmu(z) int |<D(alpha)n|z>|dmu(alpha)
                          = 4 H(f) H_n.                              (1)
For n=0 the sharper exact equality int|c0|=2H holds. The formula for H_n follows from its one radial Gaussian integral; H_n grows at most polynomially (Stirling, or Gamma ratio). Thus all following convergent weighted Fock sums are independent of the cardinality or energy of the input.

Choose 0<r<1/sqrt(32); here r is the filter amplitude, not a phase-space radius. Define the positive trace-class operator
 K_r = |0><0| + sum_{n>=2} r^n |n><n| = r^N-r |1><1|,
and translate-filter profiles
 g_alpha = D(alpha) K_r D(-alpha) f
         = D(alpha)[c0(alpha)|0> + sum_{n>=2} r^n c_n(alpha)|n>].
This explicitly drops the FIRST photon coefficient, not all excited components. Coherent amplitude at its anchor is c0, and its first Bargmann derivative in the displaced chart vanishes exactly. For c0!=0, divide by c0 and undo the displacement. The direct spectral criterion of DIRECT_PEAK_CENTERED_SPECTRAL_BUDGET_AND_ISOTROPIC_DENSE_DISKS.md applies even if this stationary coherent label is not a global maximum. Its exact weighted sums are
 S_T(alpha)=sum_{n>=2}(T r²)^n |c_n(alpha)/c0(alpha)|².
For T=8,32 finite by r choice. A profile is certified safe if
 c0!=0, sqrt(S_8)<=.013, sqrt(S_32)<=sqrt(.003).
For such alpha we know actual J(g_alpha)<=H(g_alpha)^2 strictly except coherent, WITHOUT the unknown sharp inequality or a trace cap.

The essential improvement over filtering at an arbitrary coherent anchor is exact removal of the linear term. It does not require solving an approximate coherent peak for each component. It keeps a positive trace-class filter and hence exact twirling:
  int g_alpha dmu(alpha) = k_r f,   k_r=Tr K_r=1+r²/(1-r).           (2)
For proof use the resolution int |D(alpha)n><D(alpha)n| dmu=I for each normalized Fock n (Moyal orthogonality), then sum the absolutely convergent H integrals; bound (1) and H(D(alpha)n)=H_n suffice. Thus (2) holds as a Bochner H integral, not just as a formal weak resolution. n=0 gives the standard coherent resolution.

### Bad anchors have a uniform small share of actual amplitude budget

Let Bad={alpha: c0=0 or any of the two stated inequalities fails}. Write, for T=8,32 and its threshold epsilon_T=.013,sqrt(.003) respectively,
 U_T(alpha)=[sum_{n>=2}(T r²)^n |c_n(alpha)|²]^(1/2).
On the failure region with c0!=0, |c0| <= U_T/epsilon_T. The c0-zero region contributes no c0 mass, and (1), triangle in l2, and Tonelli give
  int_Bad |c0|dmu <= H(f) p(r),
  p(r)=4 sum_{T in {8,32}} epsilon_T^-1
                         sum_{n>=2}(sqrt(T)r)^n H_n = O(r²).
All constants universal for the chosen r range away from its endpoint. In particular this is an H (L1 amplitude) estimate, not only a photon-number-weighted L2 probability. No assumption about the zeros' multiplicity or distribution is needed.

Likewise
 int H(g_alpha-D(alpha)c0|0>)dmu <= H(f) q(r),
 q(r)=4 sum_{n>=2} r^n H_n² = O(r²).
For its total amplitude budget J_filt=(1/k_r) int H(g_alpha) dmu, triangle and reverse triangle against the vacuum component give
  (2-q(r))H(f)/k_r <= J_filt <= (2+q(r))H(f)/k_r.
The total is near 2H(f), not H(f) (the notation J_filt here denotes the decomposition amplitude budget only, not a Wigner norm). Thus the modified resolution genuinely supplies *almost all of the coherent amplitude mass through certified safe pure profiles*:
 int_Bad H(g_alpha)dmu <= [p(r)+q(r)] H(f) = O(r²)H(f).

### Exact original shared sign, not local sign guesses

Let sigma(r_phys)=sgn W_f(r_phys), B_sigma(g,f)=int sigma W(g,f) in a consistently linear-first Wigner convention. The established polarized estimate ||W(g,f)||_1<=sqrt(2)H(g)H(f) makes B_sigma a continuous linear functional in g. Equation (2) therefore implies
 int B_sigma(g_alpha,f)dmu = k_r J(f),
 and
 |int_Good B_sigma(g_alpha,f)dmu - k_r J(f)|
     <= sqrt(2) [p(r)+q(r)] H(f)^2.
This is an exact multi-anchor decomposition for the ACTUAL global Wigner sign; no assumption that the local safe profile signs agree with it. The bad-anchor correction goes to zero uniformly in relative H². At a hypothetical true S>1 maximizer the good profiles therefore capture all but this small signed-pair budget.

What is NOT shown: local J(g_alpha)<=H(g_alpha)^2 does not imply B_sigma(g_alpha,f) <= H(g_alpha) H(f), because g_alpha and f differ. Nor does it bound all between-profile cross terms by a sharp joint amplitude budget. The total H resolution cost tends to 2H, so replacing the exact sum by triangle still loses a factor. The decomposition is constructive and spectral-safe on almost all anchors, but this particular bridge is incomplete.

## 2. Exact ordinary uncorrected filter cost and local-pair Gaussian smoothing

For comparison use the unmodified L_alpha=D(alpha) r^N D(-alpha), 0<r<1, with f finite H. Its coherent amplitude modulus satisfies exactly
 |A_{L_alpha f}(z)| = exp[-(1-r²)|z-alpha|²/2]
                       |A_f(alpha+r(z-alpha))|.
This follows from Bargmann dilation and Weyl amplitude covariance (unit gauge factors disappear). Consequently
  int H(L_alpha f)dmu(alpha) = 2H(f)/(1-r²),
  int L_alpha f dmu(alpha) = f/(1-r).
The all-anchor linear resolution cost normalized to reconstruct f is exactly 2H(f)/(1+r), approaching H(f) only in the weak-filter limit r->1. Its weighted diagonal quadratic budget is likewise exact:
 (1-r²) int H(L_alpha f)^2 dmu(alpha)
 = r^(-2) H(f)^2 E_{z,w~nu independent}
       exp[-(1-r²)|z-w|²/(4r²)],
 where dnu=|A_f|dmu_H/H(f).
Integrate the square of the displayed Gaussian amplitude convolution and complete the square in alpha. This is the filter version of the two-copy Gaussian heat budget. The regularized channel below fixes all constants in coherent coordinates; do not silently identify parameters with other OU normalizations.

## 3. Exact state-independent relative positive correlation cannot locally reconstruct the pure sign without loss

This addresses one natural, but stronger-than-needed, local anchor construction. It is not a claim that state-dependent general signed couplings are impossible.

Let w be a continuous positive-definite function of the relative coherent anchor alpha-beta. By Bochner use a finite positive measure lambda such that
 w(t)=int exp[-i omega(t,xi)] dlambda(xi),  omega(t,xi)=2 Im(t conjugate(xi)).
Define for finite-H pure rho_f=|f><f| the relative-weight cross channel
 Phi_w(rho_f)=int int w(alpha-beta) |L_alpha f><L_beta f| dmu(alpha)dmu(beta).
This trace-class integral is well defined: int ||L_alpha f||_2 dmu <= int H(L_alpha f)dmu<infinity. Use the thermal Weyl characteristic
 ell_r(xi)=Tr(r^N D(-xi))=(1-r)^(-1)exp[-(1+r)|xi|²/(2(1-r))].
It follows directly by expressing the normalized thermal state (1-r)r^N as the ordinary coherent-state Gaussian mixture of mean photon number r/(1-r), or by geometric Laguerre generating sum. With dmu=d²xi/pi and symplectic phase omega, Weyl inversion and the first displayed amplitude integrability show
  int exp[-i omega(alpha,xi)] L_alpha f dmu(alpha)=ell_r(xi)D(xi)f.
For a rigorous version, test against any h in L². The scalar Weyl representation is the Fourier transform of the continuous integrable ell_r(eta)<h,D(eta)f>, while its transform is itself integrable by the preceding Bochner bound. Fourier inversion with the symplectic normalization then gives this identity. Insert the Bochner representation of w and use Fubini:
 Phi_w(rho_f)=int |ell_r(xi)|² D(xi)rho_f D(-xi) dlambda(xi).         (3)
For nonzero w, normalize by Tr factor int|ell_r|² dlambda to get an ordinary random-displacement channel with probability m proportional to |ell_r|² lambda. The Gaussian ell_r is nowhere zero. The ordinary filter diagonal average corresponds via vector-valued Plancherel to lambda=dmu (not finite w, use the vector identity), yielding
 (1-r²) int |L_alpha f><L_alpha f|dmu(alpha)
 = int D(xi)rho_f D(-xi) [(1+r)/(1-r)] exp[-(1+r)|xi|²/(1-r)]dmu(xi).
This is additive Gaussian coherent-coordinate noise, with real-component variance (1-r)/(2(1+r)) and coherent-coordinate heat time (1-r)/(4(1+r)); physical q,p units multiply the heat time by 2.

Equation (3) has two exact consequences.

* **Pure reconstruction:** if its normalized output equals rho_f for even ONE nonzero pure state f, then D(xi)f must be collinear with f m-almost surely (take all vectors orthogonal to f and integrate their squared overlap). No nonzero Weyl displacement has an L² eigenfunction: if its translation component is nonzero, absolute value of such an eigenfunction would be periodic and not L²; if pure modulation, it would be supported on a measure-zero union of phase level lines/points. Thus m is concentrated at xi=0, so lambda also concentrated there and w is constant. In particular no decaying translation-invariant positive-definite local pair weighting reproduces the original pure state. This remains true if that relative function w is chosen based on f, so long as it stays relative-only and positive-definite.

* **Actual shared-Wigner-sign loss:** for real W_f (with a null zero set, as holds for the analytic actual potentially maximizing states in the prior F19 proof map) and sigma=sgn W_f, the normalized channel's exact signed loss is
 J(f)-int sigma(z) W_output(z)d²z
  =2 int m(dxi) int_{sigma(z)!=sigma(z-xi)} |W_f(z-xi)| d²z >=0.
The null zero-set assumption removes the separate mass on W_f(z)=0; without it a further nonnegative term appears. If the loss is zero, sign must be invariant a.e. under m-almost every displacement. Whenever the closed group generated by the support of m is dense in the plane, standard continuity of translations on locally integrable sign functions implies sign is translation-invariant a.e. and hence constant. For a nonzero compactly supported continuous positive-definite w, lambda has continuous nonnegative Fourier density (w is L1; its Bochner polynomial inversion is ordinary Fourier inversion), positive on some nonempty open set; multiplying by |ell_r|² leaves this open support. The a.e. permitted shifts have dense-generated differences in the plane. Thus for this genuine local relative weight and a sign-changing analytic Wigner the signed loss is STRICT. This does not amount to a lower constant on the loss or rule out compensating it with an appropriate Husimi budget.

The identities in Section 2 express one exact positive candidate compensation, but comparison required for the complete inequality is still unresolved (closely related to the existing nodal-versus-Dirichlet/OU gate). Sections 1–3 together show a constructive all-anchor supply of almost entirely spectrally certified safe local profiles and the limitation of recovering the original pure sign by positive translation-invariant correlation alone. State-dependent non-relative coupling, signed compensation, or direct nonlinear cancellation among good profiles remain possible. No general F19 proof or violation, and no numerical claim.
