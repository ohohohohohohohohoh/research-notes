# Complete Landau matrix for square Bargmann fields, and what the global norm does not imply
*Private F19 audit, December 2026. No proof of the sharp endpoint and no strict physical counterexample.*

This combines the independent all-level constructions of two agents, with the already audited all-window identity of EXACT_ALTERNATING_LANDAU_WINDOW_SIGNED_KERNEL.md. It makes the Hilbert-Schmidt constraint an exact convergent matrix for *every square* field, including multiple or infinitely many even roots. For arbitrary physical fields the separate ordinary polynomial Gram formula in UNIT_SIGN_ADAPTIVE_ROW_AND_POLE_FREE_POLYNOMIAL_GRAM.md already gives a complete pole-free representation. Nothing here proves that all actual optimizers are squares.

## 1. Conventions and the L1 repair

Use the conjugated displacement labeling $D(u)=D_{\rm std}(\bar u)$, standard Bargmann coordinate $z$, $A_{g,k}(z)=\langle D(z)k|g\rangle$, $\mu=d^2z/\pi$,
$H=\frac12\int|A_{f,0}|d\mu$, $T=H^2$, $\nu=|A_{f,0}|d\mu/(2H)$.
Write $\gamma_2(dz)=e^{-|z|^2/2}d^2z/(2\pi)$ so $\nu=|F|\gamma_2/H$.
The actual signed phase kernel on $L^2(\nu)$ is
$$
 \mathcal K(u,v)=\sigma((u+v)/2)
    e^{i\operatorname{Im}(\bar u v)}\,\frac{F(u)\bar F(v)}{|F(u)F(v)|},
 \qquad \sigma=\operatorname{sgn}W_f .
$$
Its Hilbert-Schmidt norm is exactly one at an actual localized optimizer with a null Wigner zero set. The normalized sesquilinear pairing (linear in the first vector) uses product measure $\nu(u)\nu(v)$. For all ratios $p_{g,j}=A_{g,j}/A_{f,0}$ of finite L1 norm, not necessarily finite L2 norm,
$$
             \mathcal K[p_{g,j},p_{h,k}]
                  =(-1)^k\delta_{jk}\frac{M_\sigma(g,h)}{2T},
 \qquad M_\sigma(g,h)=\int \sigma W(g,h) .
$$
The exact identity is the fixed-midpoint reflection followed by the weak orthogonal-window resolution of identity; midpoint Jacobian 4 and the physical area factor $2\pi d\mu$ give the factor $1/(2T)$. Identical convention and factors independently checked in the two previous audits. Because the kernel has modulus at most one, its scalar pair integral is absolutely convergent on L1 pairs, even when the individual Hilbert weighted norms do not exist. Fixed photon-window amplitudes of finite-H vectors are L1 by coherent synthesis and the integrable translated photon-vacuum overlap. This distinction enables cancellation of apparent poles *before* computing Hilbert norms; treating each ratio as a Hilbert vector at multiple roots would be incorrect.

## 2. True orthogonal raising in the square case

Normalize $H=1$ and suppose $F=G^2$ with $G$ entire. Then $\|G\|_{L^2(\gamma_2)}=1$. Under actual localization, $G$ has all Gaussian Fock polynomial graph norms (including derivatives with any fixed polynomial weight). Indeed $\int|G|^2 e^{c|z|}d\gamma_2<\infty$ for some $c>0$, and angular spectral moments or the Gaussian creation/annihilation identities imply these norms.

The map $q\mapsto Gq$ is isometric from the full $L^2(\nu)$ to $L^2(\gamma_2)$. A weighted analytic test $q=h/F$ must have $h/G$ entire after removing isolated zeros (a genuine pole is not locally square integrable in the Gaussian chart). Conversely each polynomial $\psi$ gives the admissible $q=\psi/G$ with entire $h=\psi G$ and finite H; these generate the entire analytic Gaussian level under the isometry. Thus one may gauge all of $L^2(\nu)$, not merely a finite rank jet.

Let
$$
   L=2\partial_z+\xi-\bar z,\quad
   D_1=\partial_z+\xi-\bar z,\quad \xi=F'/F.
$$
The weighted operation $L$ becomes $L_0=2\partial_z-\bar z$ after multiplication by $G$. Its adjoint with Gaussian measure is $-2\partial_{\bar z}$, and $[\partial_{\bar z},L_0]=-I$. Therefore for analytic Gaussian $\psi$, the layers $L_0^k\psi/\sqrt{2^k k!}$ have identical norms and are orthogonal across distinct k. This follows by repeated integration by parts and the commutator; the resulting two-variable Hermite polynomials span all Gaussian L2 by their triangular relation to $z^m\bar z^k$ (polynomial density follows from the exponential Gaussian moment). In particular with $\psi_m(z)=z^m/\sqrt{2^m m!}$, $\phi_{m,k}=L^k(\psi_m/G)/\sqrt{2^k k!}$ is a complete ordinary orthonormal basis of $L^2(\nu)$. This assertion concerns the *sum*, not the physical high-window numerator alone.

For general $F$ this uniform all-level argument would fail even for $F=z$: $L^2 1=-1/z^2-2\bar z/z+\bar z^2$, not in weighted L2 near its odd root. The square gauge makes the local square root entire and resolves that specific singularity. The earlier first layer $Lq$ for regular holomorphic polynomial $q$ is orthogonal and has $\|Lq\|^2=2\|q\|^2$ even without a square; weighted boundary terms vanish at each root. An all-state solution must not silently extend this to unrestricted higher layers.

## 3. Exact all-level matrix and the binomial transform

Treat $\bar z$ as fixed under $\partial_z$. The local holomorphic generating identity, which is valid as an entire identity after clearing factors, is
$$
 e^{t L}(\psi_m/G)
  =e^{tD_1}\left[\frac{G(z-t)\psi_m(z+t)}{F(z)}\right],
 \qquad
 e^{tD_1}h=e^{-t\bar z}F(z+t)h(z+t)/F(z).
$$
It gives the same function $e^{-t\bar z}\psi_m(z+2t)/G(z)$ on both sides. Define the genuine entire finite-H vectors
$$
 C_{m,d}(z)=\left.\partial_t^d\{G(z-t)\psi_m(z+t)\}\right|_{t=0}.
$$
Each is a finite sum of products of Gaussian Fock derivatives; Cauchy gives the asserted H bound. Taylor coefficients give
$$
 L^k(\psi_m/G)=\sum_{j=0}^k \binom{k}{j}\sqrt{j!}\,p_{C_{m,k-j},j},
$$
up to a common sign within each j-window if using the sign-adjusted rather than physical first derivative. Such signs cancel in the common-window pairing. The displayed expansion is an L1 equality, whose left side lies in L2. Therefore
$$
\begin{aligned}
 \mathcal K[\phi_{m,k},\phi_{n,l}]
  =\frac{1}{\sqrt{2^{k+l}k!l!}}
     \sum_{j\le\min(k,l)}(-1)^j j!\binom{k}{j}\binom{l}{j}
         \frac{M_\sigma(C_{m,k-j},C_{n,l-j})}{2T} .
\end{aligned}
$$
For the normalized complete basis, the sum of the squared moduli of **all** these entries is exactly one for the actual unit sign. This agrees with the independently derived matrix (see NONANALYTIC_WINDOW_KERNEL_AUDIT_ORTHOGONAL_LEVELS_AND_SQUARE_HS_IDENTITY.md).

Physical reformulation: put $V_j|m\rangle=C_{m,j}/\sqrt{j!}$. With $G(\sqrt2\,z)$ as the normalized auxiliary physical waveform, these $V_j$ are the balanced beam-splitter conditional relative-number maps for input $|g\rangle\otimes|m\rangle$, with the relative sign convention chosen consistently. Full blocks are then the alternating binomial transform of $V_{k-j}^* M_\sigma V_{l-j}/(2T)$ with coefficients
$2^{-(k+l)/2}(-1)^j\sqrt{\binom{k}{j}\binom{l}{j}}$ (transpose if using a linear-first operator convention). The formal inverse transform has **growing** coefficients $2^{(k+l)/2-j}\sqrt{\binom{k}{j}\binom{l}{j}}$, all positive. Thus one cannot apply a bounded inverse norm estimate merely from HS compactness.

## 4. Exact limitations of the proposed HS lower bound

Write $\lambda=J/(2T)$ at an actual optimizer. The desired global lower $\|\mathcal K\|_{\rm HS}^2\ge4\lambda^2$, when combined with a unit sign, would imply the endpoint. We have no proof of that lower. In particular the following stronger *relaxed-mask* countermodel retains all levels, their exact ordinary Gram, HS norm one, and the full frozen signed maximization over actual pure competitors:

Take the physical vacuum $F=G=1$. Use the smooth real midpoint mask
$$
       \widetilde\sigma(m)=\sqrt3\,e^{-|m|^2}
$$
in coherent coordinates (physical mask $\sqrt3\,e^{-|r|^2/2}$). This is bounded but is **not** unit sign and exceeds one on a nonempty disk. Under independent $u,v\sim\gamma_2$, the midpoint is circular complex normal of variance one. Hence the actual corresponding kernel has
$$
             \|\widetilde{\mathcal K}\|_{\rm HS}^2
                =3\,{\mathbb E}\,e^{-2|m|^2}=1.
$$
The mask gives a radial signed Weyl operator diagonal in the number basis. In physical units its eigenvalue on $|n\rangle$ is
$$
 \sqrt3(-1)^n\int_0^\infty e^{-3x/2}L_n(2x)\,dx
       =\frac{2}{\sqrt3}\,3^{-n}.
$$
The equality follows from the elementary finite Laguerre generating identity. In particular it is a positive diagonal operator of norm $2/\sqrt3$. For every pure finite-H vector $h$ the full frozen signed comparison
$$
        M_{\widetilde\sigma}(h,h)\le(2/\sqrt3)\|h\|_2^2
                                        \le(2/\sqrt3)H(h)^2
$$
holds, with equality at the vacuum, and its full first Euler equation follows. All exact window pair identities, all Gram matrices in §3, and the full frozen maximizing inequality hold. Its analytic compression even has diagonal eigenvalues $(1/\sqrt3)6^{-n}$ in the normalized Gaussian analytic monomial basis, so the centered spectral cap has room to spare. Nevertheless
$$
             \lambda=M_{\widetilde\sigma}(f,f)/(2T)=1/\sqrt3,
             \qquad 4\lambda^2=4/3>1 .
$$
Thus a homogeneous HS trace lower extracted solely from the alternating binomial identities and frozen global variational comparison cannot work. Actual pointwise row-unit property and sign rectification of the true Wigner functional are essential. This strengthens the unscaled sub-unit Gaussian-mask obstruction by imposing **exact HS norm one** and full frozen variational maximality, but intentionally gives up pointwise unit modulus. Since it is not the actual sign of vacuum Wigner, it is not a physical F19 violation.

A separate true-sign example in UNIT_SIGN_ADAPTIVE_ROW_AND_POLE_FREE_POLYNOMIAL_GRAM.md shows that the one-photon stationary state already defeats an unrestricted adaptive-window lower from the rank-one f-row family. Its one-photon Gamma formula, all-window supremum below .862 and parity handling were independently audited in the current round.

**Exact remaining square-subclass obligation:** derive the missing lower $4\lambda^2$ using the actual pointwise sign and the full moving-sign Hessian/variational condition, not merely the binomial-matrix identity, analytic score rows, or HS normalization. For nonsquare $F$ one must use the complete ordinary-polynomial/L1 pair identity (no square root, no false orthodox higher-level basis), and still resolve the same signed comparison. No assertion that an optimizer need be square is made.
