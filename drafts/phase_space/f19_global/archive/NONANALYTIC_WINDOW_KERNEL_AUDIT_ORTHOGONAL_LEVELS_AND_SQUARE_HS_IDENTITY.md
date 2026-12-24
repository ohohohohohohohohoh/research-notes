# Nonanalytic displaced-window signed kernel: independent audit and the full Landau-block identity on square amplitudes

Status: all-window identity audited; exact two-level Hilbert–Schmidt budget generally on polynomial test spaces; all-level identity for square Bargmann amplitudes with all relevant moments. Neither an endpoint proof nor a strict F19 counterexample. The obstruction to naive higher-level iteration at odd stellar zeros is local and exact.

## 1. Pair kernel and independent all-window orthogonality audit

Use the natural holomorphic Bargmann chart: \(A_{g,k}(u)=\langle D(u)k|g\rangle\), \(A_{f,0}(u)=e^{-|u|^2/2}F(u)\), \(H=\int |A_{f,0}|d^2u/(2\pi)\), \(T=H^2\), probability \(\nu=|A_{f,0}|d^2u/(2\pi H)\). Here if \(D_{\rm std}(\alpha)=\exp(\alpha a^\dagger-\bar\alpha a)\), the symbol \(D(u)\) denotes \(D_{\rm std}(\bar u)\) to make \(F(u)\) holomorphic. An alternative convention conjugates the phase and all polynomial charts consistently.

With \(m=(u+v)/2,\beta=(u-v)/2\), write
\[
K(u,v)=\sigma(m)e^{i\Im(\bar u v)}\,\frac{F(u)}{|F(u)|}\frac{\bar F(v)}{|F(v)|},\qquad \sigma=\operatorname{sign}W_f.
\]
It is Hermitian and modulus one almost everywhere (nonzero analytic f has negligible stellar zero sets, and in the localized class Wigner zeros have area zero; if a general Wigner zero set were positive-area only the upper bound \(\|K\|_{\rm HS}\le1\) is automatic). Use the sesquilinear form \(\mathcal K(p,q)=E_{\nu\otimes\nu} K(U,V)p(U)\bar q(V)\). It defines the associated bounded Hilbert–Schmidt operator on \(L^2(\nu)\) with the convention linear in first slot. Define \(p_{g,k}=A_{g,k}/A_{f,0}\). Then, whenever the stated amplitude L1 integrals exist,
\[
\boxed{\mathcal K(p_{g,k},p_{h,\ell})=\frac{(-1)^\ell\delta_{k\ell}}{2T}M_\sigma(g,h).} \tag{1}
\]
Neither ratio individually needs to lie in \(L^2(\nu)\) to evaluate the absolutely convergent pair integral.

Independent sign/constant audit: reflection \(R_m=D(2m)\Pi\) sends \(D(v)|\ell\rangle\) to \((-1)^\ell e^{-i\Im(\bar u v)}D(u)|\ell\rangle\) in the stated holomorphic convention, so the carrier cancels when inserting the reflected ket in the polarized integral. Using standard \(D_{\rm std}(u)\) *without* conjugation would instead give the opposite phase and would require reversing the carrier; mixing conventions is invalid. At fixed midpoint the integral of \(D(u)|\ell\rangle\langle k|D(u)^*\) over \(d^2\beta/\pi\) is \(\delta_{k\ell}I\). The real Jacobian of \((u,v)\leftrightarrow(m,\beta)\) is four; the original pair prefactor is \(1/(4\pi^2 T)\); and physical \(r=\sqrt 2m\) gives \(M_\sigma=\int\sigma W_{g,h}dr=(2/\pi)\int\sigma\langle h|R_m|g\rangle d^2m\). These yield exactly \(1/(2T)\). For merely L1-ratio arguments, absolute convergence follows since the phase gauge has unit modulus and \(E_\nu |p_{g,k}|=H_k(g)/H\).

In particular \(p_{f,0}=1\) and \(p_{f,1}\) is (up to a harmless overall window phase) \(t=\bar z-\xi,\ \xi=F'/F\), so
\[
\mathcal K(1,1)=J/(2T),\qquad \mathcal K(t,1)=0,\qquad \mathcal K(t,t)=-J/(2T).
\]
This is an all-state signed identity, not an unconstrained moment assignment. It also follows by relative IBP: if \(P=e^{-|m|^2-|\beta|^2+m\bar\beta-\bar m\beta}F(m+\beta)\overline F(m-\beta)\) is the unnormalized analytic pair carrier, then \(-\partial_\beta P=P t(u), \partial_{\bar\beta}P=P\bar t(v)\), and \(-\partial_\beta\partial_{\bar\beta}P=P(t(u)\bar t(v)+1)\). Integrate the final expression at fixed m. The coherent probability score relation \(-2\partial_z\log\nu=t\) gives \(Et=0,\ E|t|^2=2\) in the established derivative/localization class; the local root boundary has weight \(O(r^m)\) for multiplicity \(m>0\), so no omitted delta atom.

## 2. Exact all-state orthogonal first nonanalytic block and finite-dimensional HS test

For an entire polynomial quotient p (state \(g=pF\)), put \(B p=t p-p'\) (the physical first window numerator) and \(C p=t p-2p'\) (weighted adjoint level). Thus B=C+D with \(D=\partial_z\). This notation distinguishes physical and orthogonal first windows. On any space of such analytic tests with finite polynomially weighted moments and derivatives,
\[
\langle C p,q\rangle_\nu=0,\qquad
\langle C p,Cq\rangle_\nu=2\langle p,q\rangle_\nu.
\]
Indeed \(C= (2\partial_{\bar z})^*\) in \(L^2(\nu)\). On punctured planes \(2\partial_{\bar z}Cp=2p\). Integrate first on disks away from roots: at multiplicity m, C applied to an entire p has at worst a first-order pole, and the norm-pair IBP boundary is \(O(r^m)\) after the circumference factor. The weighted local square norm is finite for every m≥1 (radial power \(m-1\)); infinity cutoffs are justified by polynomially weighted exponential moments. These statements are restricted to entire p, not arbitrary meromorphic ratios.

Thus E and \(C(E)/\sqrt 2\) are orthogonal isometric copies for polynomial subspace E. In relative-beta IBP,
\[
\mathcal K(tp,q)=\mathcal K(p',q),\quad
\mathcal K(tp,tq)=\mathcal K(p',q')-\mathcal K(p,q).
\]
Equivalently these follow from the checked all-window identity \(K(Bp,q)=0,\ K(Bp,Bq)=-K(p,q)\). Hence
\[
\mathcal K(Cp/\sqrt2,q)=-\mathcal K(p',q)/\sqrt2,\quad
\mathcal K(Cp/\sqrt2,Cq/\sqrt2)=\tfrac12[\mathcal K(p',q')-\mathcal K(p,q)].
\]
For any finite degree≤n polynomial E, invariant under D, write \(A_E\) for actual analytic compression of the unit-modulus kernel to E and \(D_E\) for its polynomial derivative operator in the same orthonormal basis. D may be unbounded as n grows; no operator-limit assertion is needed. Finite block orthogonality gives exactly
\[
\boxed{\|A_E\|_{\rm HS}^2+\|A_E D_E\|_{\rm HS}^2
+\tfrac14\|D_E^* A_E D_E-A_E\|_{\rm HS}^2\le1.} \tag{2}
\]
The off-diagonal matrices each contribute a factor 1/2; the two copies thus give the middle norm as written. This is a genuine signed spectral cost retaining creation derivatives, not independent diagonal replacement. It is valid without assuming an extremizer; at an ambient max the centered analytic constant row is \(A_E1=(S/2)1\) by Euler. The existing signed analytic Ward conditions may be imposed simultaneously on admitted jets, but unrestricted meromorphic first level requires domain attention.

The formal Gaussian iteration beyond first orthogonal level is not valid generally. At root \(\zeta\) of multiplicity \(m\), write \(w=z-\zeta\), \(t=-m/w+O(1)\). The second orthogonal level applied to the constant is
\[
C^2 1=t^2-2\partial_z t=m(m-2)/w^2+O(1/w).
\]
At every simple stellar zero the coefficient is nonzero; \(|C^2 1|^2\nu\sim r^{-3}\) as area density, whose radial integral \(r^{-2}dr\) diverges. This local obstruction survives arbitrarily good exponential tails and is not a numerical instability. In contrast the physical second window \(T_2=t^2-\partial_z t\) has leading coefficient \(m(m-1)\) and cancels this double pole at simple stars; it is not the orthogonal Gaussian level. Therefore one cannot count all Gaussian \(C^n\) levels in an all-rank HS argument without a genuinely root-adapted weighted construction.

## 3. Square amplitudes admit an exact all-level replacement (including cancellations among physical windows)

Assume \(F=A^2\) with \(A\) entire, \(\int|A|^2\gamma_2=H\), and sufficiently strong polynomially weighted amplitude moments (in particular those established for a hypothetical actual optimizer). We do not assert every nonnegative Wigner state or every physical state is a square. Multiplication \(q\mapsto A q/\sqrt H\) is a unitary from \(L^2(\nu)\) onto \(L^2(\gamma_2)\); point zeros are null. On the resulting ordinary Gaussian space, use the complete orthogonal Landau levels
\[
\Phi_{B,n}=(\bar z-2\partial_z)^n B/\sqrt{2^n n!},
\]
with B in analytic \(\gamma_2\)-Fock space. For an orthonormal polynomial basis \(B_j\) (rescaled monomials), these values for j,n≥0 form an orthonormal basis by ordinary Gaussian creation-adjoint IBP and density of complex polynomials in Gaussian L². In \(L^2(\nu)\) the corresponding orthonormal tests are \(\sqrt H\,\Phi_{B,n}/A\). Cancellations remove singularities in this *combined* weighted test, though individual physical-window summands below may fail to be in the weighted L² domain. The all-window pair identity permits their combinations by its L1 formulation.

Define the holomorphic coefficient
\[
G_j(A,B)=\left.\partial_t^j[A(z+t)B(z-t)]\right|_{t=0}.
\]
The exact generating identity
\[
A(z)e^{t(\bar z-2\partial_z)}B(z)
=e^{t(\bar z-\partial_z)}[A(z+t)B(z-t)]
\]
follows by translating z in the square bracket with \(\bar z\) held fixed. Extract coefficients:
\[
A(z)(\bar z-2\partial_z)^n B(z)
=\sum_{k=0}^n {n\choose k}(\bar z-\partial_z)^k G_{n-k}(A,B).
\]
These are finite sums of actual displaced Fock window numerators, including the requisite \(\sqrt{k!}\) factor relative to normalized windows. For polynomial B, all holomorphic \(G_j\) and window-amplitude moments are legitimate: polynomial graph norms of A in \(\gamma_2\) are controlled by the assumed weighted |F| moment, and Hilbert derivative/weighted shifts preserve each finite required graph norm. This also guarantees the finite pair L1 integrals; simple Cauchy–Schwarz against the stronger Gaussian or weighted \(\gamma_2\) moments suffices. At even roots the terms individually can have nonintegrable ratios, but the finite sum in the actual orthogonal level is in \(L^2(\nu)\). Evaluating its pair form by expansion uses only the individually absolutely integrable pair products in (1), so no false diagonal L² assertion is made.

The coefficient map \(V_j B=G_j(A,B)/(\sqrt H\sqrt{j!})\) has a direct physical interpretation: set the two standard \(\gamma_1\)-Fock inputs \(a(x)=A(\sqrt2 x)/\sqrt H,\ b(x)=B(\sqrt2 x)\). Their balanced beam-splitter two-mode output is \(A(x+y)B(x-y)/\sqrt H\); expansion in y Fock components gives \(V_jB\). Thus \(V=(V_0,V_1,\ldots)\) is an isometry into center/relative Hilbert tensor space. For all orthogonal Landau levels n,m, (1) gives their exact signed pair matrix
\[
\boxed{K_{nm}=\frac1{2}\,2^{-(n+m)/2}\sum_{k=0}^{\min(n,m)}(-1)^k
\sqrt{{n\choose k}{m\choose k}}\ V_{n-k}^*M_\sigma V_{m-k}.} \tag{3}
\]
Here operator notation means the sesquilinear signed form; \(M_\sigma\) need not be bounded globally on physical Hilbert space. On the polynomial basis each term is a genuine finite pairing. The left-hand block is bounded Hilbert–Schmidt; by finite triangular recursion in n,m one can assign every individual \(V_i^*M_\sigma V_j\) its bounded Hilbert–Schmidt extension on this analytic Fock input for this square localized state. This asserts nothing about Mσ outside those composed maps.

As these levels form the entire L² space, Parseval yields the exact all-level spectral identity, not just a partial sum:
\[
\boxed{1=\frac14\sum_{n,m\ge0}2^{-(n+m)}
\left\|\sum_{k\le\min(n,m)}(-1)^k
\sqrt{{n\choose k}{m\choose k}}\ V_{n-k}^*M_\sigma V_{m-k}\right\|_{\rm HS}^2.} \tag{4}
\]
For the actual optimizer the symbol kernel has unit modulus except null sets, justifying equality; with only \(\operatorname{sign}W=0\) on a positive-measure zero set the corresponding left side is the kernel HS norm squared, at most one. Equation (4) is a signed coherent/relative-mode spectrum constraint on the *whole* nonanalytic complement. The earlier repeated-Gaussian-level divergence at odd stellar zeros prevents applying this unitary identification with \(A=\sqrt F\) single-valued holomorphic for general \(F\), so it is expressly a square-amplitude identity.

At a normalized input \(B=A/\sqrt H\) in (3), \(V_0B=F/H\) and the first diagonal gives \(K_{00}[B,B]=S/2\). The relative odd \(V_jB\) vanish by symmetry. The even relative signed matrices are not a priori positive; their contributions across all levels can interfere. Orthogonality and Parseval alone do not lower bound the right side by \(S^2\), which would settle the conjecture. For comparison, already in vacuum the exact single input \(B=1\) has Landau diagonal magnitudes \((S/2)2^{-n}\) and their squared sum is only \(S^2/3\); using one tower alone cannot reproduce the sharp 1. The missing step must control the full analytic-input/relative-mode signed matrices together, not just the first Fisher score or a scalar sum of diagonal values.

No outside posting. Equation (2) applies globally on the indicated regular polynomial test spaces, but does not currently improve the certified all-state S bound. Equation (4) is an exact reduction for the square class, not a proof of S=1 for that class or unrestricted states.