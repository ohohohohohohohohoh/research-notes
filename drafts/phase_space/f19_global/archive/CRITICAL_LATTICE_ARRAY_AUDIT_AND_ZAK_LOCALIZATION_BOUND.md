# Critical Gaussian lattice reduction: independent audit and a genuine Zak-localization bound

Private one-mode F19 note. Exact reduction and a structural exclusion of strongly localized Zak configurations, not a proof of the global integrated finite-array inequality. No finite-degree numerical result is used.

## 1. Normalization audit of the full fixed-lattice array reduction

Take \(\ell,k>0,\ \ell k=2\pi\), normalized physical vacuum \(G(x)=\pi^{-1/4}e^{-x^2/2}\). For finite complex coefficients \(e_{mn}\), set \(f=\sum_{m,n}e_{mn}e^{imkQ}G(\cdot-n\ell)\). This nonsymmetric atom equals \((-1)^{mn}D(n\ell,mk)G\) in the symmetric Weyl convention. Let \(s=(q_0,p_0)\) lie in the fundamental physical rectangle and define
\[
 C_s(m,n)=e_{mn}e^{i(mkq_0-n\ell p_0)/2},\quad
 K_s(r,u)=(-1)^{ru}e^{-[(p_0+rk)^2+(q_0+u\ell)^2]/4}.
\]
The author's formulas have been independently derived:
\[
 \begin{split}
 A_f(q_0+j\ell,p_0+hk)&=(-1)^{jh}(K_s*C_s)_{h,j},\\
 \pi W_f((q_0+j\ell,p_0+hk)/2)&=(-1)^{jh}(K_s*C_s*\bar C_s)_{h,j}.
 \end{split}
\]
There is no index reversal in \(\bar C_s\), which denotes entrywise conjugation. For verification on one coherent atom, the overlap exponent is the ordinary Gaussian in differences times the phase \(m k q/2+m k n\ell/2-p n\ell/2\); modulo \(2\pi\) the lattice sign is \(mn+mj-hn\), exactly the global \(jh\) sign times the kernel sign at \((h-m,j-n)\). For one cross pair of atoms indexed by \((m,n),(m',n')\), the Wigner carrier is \((m-m')kq/2+[(m+m')k-p](n-n')\ell/2\). Its integer sign exponent modulo 2 is \((m+m')j+(m+m')(n+n')-h(n+n')\), which gives the kernel evaluated at \((h-m-m',j-n-n')\), with the same global factor. Both Gaussian integrals have vacuum peak one in the displayed normalized fields.

Let \(d\mu=dq_0dp_0/(2\pi)\), so the cell is probability. Tonelli and the Wigner half-coordinate Jacobian give
\[
 H(f)=\tfrac12\int_{\rm cell}\|K_s*C_s\|_{\ell^1}d\mu,\quad
 J(f)=\tfrac12\int_{\rm cell}\|K_s*C_s*\bar C_s\|_{\ell^1}d\mu.
\]
Thus the exact proposed global array inequality is
\[
 2\int_{\rm cell}\|K_s*C_s*\bar C_s\|_{\ell^1}d\mu
 \ \le \left(\int_{\rm cell}\|K_s*C_s\|_{\ell^1}d\mu\right)^2.
\]
Vacuum has both integral norms equal to 2, so the equality and constants check. All coefficients remain arbitrary complex finite arrays, not artificially normalized or made real.

### H-density, up to physically harmless displacements

The Zak transform \(Z_\ell f(x,\theta)=\sum_{j\in\mathbb Z}f(x+j\ell)e^{-ij\theta}\) is quasi-periodic with \(Zf(x+\ell,\theta)=e^{i\theta}Zf(x,\theta)\). A smooth Schwartz section has a zero: if not, its \(\theta\)-winding would be locally constant in x, but must increase by one across the period. The Gaussian has a single simple zero at \(x=\ell/2,\theta=\pi\). Indeed
\[
 Z_\ell G=\pi^{-1/4}e^{-x^2/2}\sum_m Q^{m^2}w^m,\qquad Q=e^{-\ell^2/2},\quad w=e^{-\ell x-i\theta}.
\]
The classical Jacobi triple product \(\sum_m Q^{m^2}w^m=\prod_{j\ge1}(1-Q^{2j})(1+Q^{2j-1}w)(1+Q^{2j-1}/w)\) gives exactly that single simple zero in the rectangle. Furthermore
\[
 Z_\ell D(q,p)f(x,\theta)=e^{ip(x-q/2)}Z_\ell f(x-q,\theta-p\ell),
\]
so a physical Weyl displacement aligns the Schwartz zero with the Gaussian zero and preserves H,J.

In a small chart of radius \(\epsilon\) around that common zero, cut out the Schwartz section smoothly. The removed local section is \(\epsilon\) times a uniformly smooth rescaled compactly supported profile because it vanishes at the center. Its periodic Fourier coefficients are \(O_N(\epsilon^3(1+\epsilon |j|)^{-N})\) in dimension 2; its Wiener norm is \(O(\epsilon)\). Choose a fixed smooth b(x) supported inside the physical Zak x-cell, equal to one on the chart's x projection. \(Z b=b(x)\) on the cell, and multiplying b by each periodic torus character corresponds under inverse Zak to a lattice time-frequency shift, with harmless gauge. This bounds the removed state's H norm by \(H(b)\) times the local Fourier Wiener norm, hence \(O(\epsilon)\). The quotient of the cutout section by \(ZG\) is globally smooth periodic: away from the zero, the identical section transition functions cancel; the quotient is zero in a neighborhood of the only Gaussian zero. Approximate it by trigonometric polynomials in the absolute Fourier coefficient norm and synthesize the Gaussian lattice vectors. The tail costs at most its \(\ell^1\) norm in H because each individual atom is coherent of H=1. Schwartz states are H-dense by coherent synthesis, e.g. finite coherent combinations and controlled H tails. Bilinear Wigner continuity then proves the precise density required for equality of suprema. No frame-inverse assumption at critical density is used.

## 2. Uniform integrated localization on a small Zak disk, without derivative restrictions on the state

Let \(F=Z_\ell f\) be supported in one disk \(U_\epsilon\) of radius \(\epsilon\) in a fixed metric on the 2D Zak torus (conveniently use unit-period coordinates \(x/\ell,\theta/(2\pi)\)). Assume its local trivialization has finite Fourier Wiener norm \(L=\|F_{\rm local}\|_A\), and \(f\ne0\). This is a mild sufficient regularity for the following estimate, with no derivative bound on F itself. There are constants \(c,C,\epsilon_0>0\), depending only on the fixed lattice, not the torus center, such that for \(0<\epsilon<\epsilon_0\)
\[
             H(f)\ge c L,\qquad J(f)\le C\epsilon^2 L^2,\qquad
             J(f)/H(f)^2\le C' \epsilon^2.                         \tag{*}
\]
Local norm means extend the section's chart representative by zero as a periodic function on the torus. Finite overlapping charts suffice, with all gauge transitions smooth uniformly bounded multipliers after fixed cutoffs. For a disk crossing a fundamental-domain seam simply use the neighboring lifted chart. This avoids applying a discontinuous “periodic extension” to a quasi-periodic section.

**Lower bound.** The exact critical Zak fiber h_f(s) is the Fourier Wiener norm of \(\ell F\,\overline{Z D(s)G}\) on the torus (normalized Haar), by lattice character expansion of coherent overlaps. Because the Gaussian Zak window has only one isolated zero, uniformly for every chosen disk center there is a subset of shifts of cell measure bounded below on which \(Z D(s)G\) is bounded away from zero on a FIXED surrounding chart of that disk. Indeed choose a compact region away from the Gaussian zero, then translate it to the disk center; the shifts cover the torus. All reference-window derivatives and smooth transitions are uniformly bounded on the finite charts and compact shift cell. A reciprocal window multiplied by a fixed smooth cutoff equal to one on \(U_\epsilon\) has uniformly bounded Wiener multiplier norm (by a fixed number of derivative bounds). Multiplication by this reciprocal cutoff recovers \(F_{\rm local}\) from the fiber. Therefore \(h_f(s)\ge c_0 L\) on that shift subset; integration proves the first bound. The size of the derivative constants concerns only the fixed reference window and chart cutoffs.

**Upper bound.** The exact B-fiber is the Wiener norm of \(\ell F\,\overline{Z D(s)\Pi f}\). Here \(Z\Pi f(x,\theta)=F(-x,-\theta)\). The reflected and shifted support is \(s_{\rm Zak}-U_\epsilon\) with \(s_{\rm Zak}=(q_0,p_0\ell)\) modulo periods. For a nonempty support intersection one must have \(s_{\rm Zak}\in U_\epsilon+U_\epsilon\), a radius-\(2\epsilon\) disk of Haar measure \(O(\epsilon^2)\). On these shifts the product norm is at most \(C_0 L^2\): torus translations and reflection preserve absolute Fourier coefficient norm, product has its algebra bound, and smooth gauge factors from Weyl phases and quasi-periodic chart transitions have uniformly bounded Wiener multiplier norms on the finitely many charts after the fixed cutoffs. On all other shifts B is identically zero. Integrate this actual B norm, retaining the exact support constraint, to prove the second bound and (*).

Thus near-complete concentration of the Zak section in a small torus disk forces a genuinely small Wigner/Husimi ratio; it cannot hide a counterexample. This does not cover broadly distributed or highly oscillatory sections, multiple interfering patches of appreciable total support, or even near-concentration in a chosen weak Hilbert norm without Wiener-norm control on the residual. No such extension is presumed.

## 3. Why direct coefficient Young cannot prove the sharp integrated inequality

The elementary array estimate is \(B\le\|e\|_{\ell^1} A\) for the two integrated norms \(A,B\) in §1, because multiplying coefficients by the shift phases does not change their \(\ell^1\) norm. There can be no positive uniform inequality \(A\ge c\|e\|_{\ell^1}\), even up to a different numerical constant. This is not just a failure at one conditioned shift.

Choose a smooth torus bump \(b_\epsilon\) of height one and support radius \(\epsilon\) around the Gaussian Zak zero, given by scaling one fixed smooth compactly supported bump positive near its center. Let \(Zf_\epsilon=b_\epsilon ZG\). In that chart, since the zero is simple, this is \(\epsilon\) times a uniformly smooth rescaled profile, not vanishing identically in its leading linear jet. Thus \(L_\epsilon=\|Zf_\epsilon\|_{A,\rm local}=O(\epsilon)\) by scaling, and \(L_\epsilon\ge\sup|Zf_\epsilon|\ge c\epsilon\). For every Gaussian fiber the same localized product/Fourier estimate gives \(h_{f_\epsilon}(s)=O(\epsilon)\) uniformly. By (*) this gives \(H(f_\epsilon)\asymp\epsilon\) and \(J(f_\epsilon)=O(\epsilon^4)\).

Approximate the smooth multiplier \(b_\epsilon\) by finite Fourier polynomials with coefficient \(\ell^1\) error \(O(\epsilon^3)\), so \(\|e_\epsilon\|_{\ell^1}\ge1-O(\epsilon^3)\) by the supremum value of the target. Its Gaussian synthesis \(\widetilde f_\epsilon\) has H error \(O(\epsilon^3)\), again by coherent normalization. The bilinear Wigner bound gives \(J(\widetilde f_\epsilon)=O(\epsilon^4)\) since the error term is \(O(\epsilon^3 H(f_\epsilon)+\epsilon^6)\). These are actual finite arrays on the SAME fixed critical lattice, with divergent \(\ell^1\)-to-H ratio and actual \(J/H^2=O(\epsilon^2)\to0\).

Consequently coefficient-inverse or fixed-frame-lower-bound reasoning cannot close the integrated inequality. However the singular arrays causing this difficulty are not violations; their *joint* support structure suppresses the Wigner fibers much more strongly. What remains is a genuinely integrated comparison for general extended sections with phases and interactions across many Zak cells. The earlier pointwise torus square-gain failure does not preclude that comparison, and the localization result (*) alone does not establish it.