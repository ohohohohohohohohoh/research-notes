# Signed Wigner replicas paired with coherent-vacuum replicas

**Status.** Exact reformulations, an exact nonlinear relation, and ways to separate viable/mistaken proof strategies for the one-mode F19 problem. They do **not** settle the all-state coefficient 1. The method keeps the parity sign, rather than replacing the square-state midpoint autocorrelation by an unsigned one.

## Definitions and exact replica identities

Normalize a pure state \(f\) to unit norm and suppose \(H<\infty\). Set \(w(r)=\pi W_f(r)=\langle f|\Pi_r|f\rangle\), \(u(r)=|\langle r|f\rangle|^2\), \(d\mu=dr/(2\pi)\), \(H=\tfrac12\int\sqrt u\,d\mu\), \(J=\int |w|dr/\pi\). Both \(|w|\) and \(u\) are at most 1. For \(m\) copies use a real orthogonal passive interferometer \(V_m\) collecting \(\sum_{i=1}^m a_i/\sqrt m\) in one center port. In \(\Psi_m=V_m f^{\otimes m}\) let
\[
 y_m=\Pr(N_{\rm rel}>0),\quad x_m=\Pr(N_{\rm rel}\text{ odd}),\quad
 p_m=1-y_m,\quad q_m=1-2x_m.
\]
The total photon number in the other \(m-1\) ports is \(N_{\rm rel}\). Neither probability depends on the completion of the center to an orthonormal set of relative ports. Then
\[
 m\int u(r)^m d\mu(r)=p_m,\qquad
 \frac m\pi\int w(r)^m dr=q_m .                              \tag{1}
\]
For the vacuum-projector identity, displacing all copies by \(r\) displaces the center by \(\sqrt m\,r\), and all relative ports must be vacuum. The coherent resolution of identity in the center gives the claimed factor \(1/m\). For parity, the rotated observable \(\Pi_r^{\otimes m}\) is \(\Pi_{\sqrt m\,r}^{\rm center}\otimes (-1)^{N_{\rm rel}}\). The weak parity resolution is \(I=\pi^{-1}\int\Pi_s ds\). To avoid an improper operator integral, insert \(e^{-\delta|s|^2}\). The normalized integral is diagonal by rotations and is \((1+\delta)^{-1}[(1-\delta)/(1+\delta)]^{\hat n}\) by the Laguerre transform; it tends strongly to \(I\) and has norm at most 1 for \(\delta>0\). On the scalar side use \(|w|^m\le|w|^2\) for \(m\ge2\) and Moyal; for \(m=1\), finite \(H\) implies \(J<\infty\) by the known weak inequality. Dominated convergence proves (1). For \(m=1\) the relative sector is empty; for \(m=2\) its parity is swap of identical inputs, so \(x_2=0\). In particular \(\pi^{-1}\int w^2dr=1/2\).

Let \(b_k=\binom{2k}{k}/[4^k(2k-1)]\), \(k\ge1\). The positive identity \(\sqrt t=\sum b_k[1-(1-t)^k]\) holds on \([0,1]\). If \(B_k(z)=\sum_{j=1}^k(-1)^j\binom kj z_j/j\), (1) gives
\[
 2(H-1)=\sum_{k\ge1}b_kB_k(y),\qquad
 J-1=\sum_{k\ge1}b_kB_k((x_{2j})_{j\ge1}).                 \tag{2}
\]
Indeed apply the scalar identity to \(u\) and to \(w^2\) and subtract the coherent integrals. Coherent values of each \(k\)-th click integral are the harmonic number \(H_k^{\rm harm}\) and \(H_k^{\rm harm}/2\), respectively. In each expansion both uncentered series have nonnegative terms, finite sums after integration, and hence their differences converge absolutely under the outer \(b_k\) sum. Do not interchange the infinite \(k\) sum with the alternating internal \(j\) sum or deduce comparison from \(x_m\le y_m\). The target is \(U\le D+D^2/4\), where \(U,D\) are the right sides for \(J-1\) and \(2(H-1)\).

## Pair-block purity, including a true first comparison

Let \(\tau_j=\operatorname{tr}_{\rm rel}[(I\otimes(-1)^{N_{\rm rel}})|\Psi_j\rangle\langle\Psi_j|]\). It is Hermitian though not necessarily positive. Split \(2j\) copies into two independent \(j\)-copy blocks and then split their center ports. The last relative-port parity becomes the swap of the two centers; the other two relative parities act independently inside the blocks. The SWAP trace identity yields
\[
 q_{2j}=\operatorname{tr}\tau_j^2\ge0.
\]
The zero-relative-photon contribution to \(\tau_j\) is rank one with trace \(p_j\), the higher-even contributions are positive, and the sum of odd contributions has negative sign with positive trace \(x_j\). Testing on the vacuum-projected vector (when \(p_j>0\)) proves
\[
 q_{2j}\ge(p_j-x_j)_+^2 .
\]
This also holds trivially if \(p_j=0\). Thus \(x_{2j}\le[1-(1-y_j-x_j)_+^2]/2\). At \(j=2,\ \tau_2\) is positive and \(x_4\le y_2-y_2^2/2\); this verifies the first nontrivial centered click comparison. It is not a license to substitute the bound into higher alternating sums.

## A common normalization for both complete laws

Let \(X=w(r)^2\) when \(r\) is drawn from \((2/\pi)w(r)^2 dr\); let \(U=u(s)\) when \(s\) is drawn from \(u(s)d\mu(s)\), let \(V\) be an independent copy of \(U\), and \(Z\) independent uniform on \([0,1]\). Then
\[
 \mathbb E (XZ)^h = q_{2(h+1)}/(h+1)^2,\qquad
 \mathbb E (UV)^h = p_{h+1}^2/(h+1)^2 ,\quad h\in\mathbb Z_{\ge0}.
\]
For a coherent state the two laws coincide: each is a product of two independent uniforms. More importantly \(\mathbb E (XZ)^{-1/2}=4J\), \(\mathbb E(UV)^{-1/2}=4H^2\). Zero values carry zero sampling probability and can be omitted in this notation.

Comparing all Bernstein terms \(\mathbb E(1-XZ)^k\le\mathbb E(1-UV)^k\) or all Laplace kernels \(\mathbb E e^{-tXZ}\le\mathbb E e^{-tUV}\) would suffice. Only the \(k=0,1\) Bernstein comparisons above are universal by the present argument; the following examples **disprove** both proposed entire orders, not F19.

## Exact counterexamples to separate kernel comparison

Take \(f_\epsilon=(|0\rangle+\epsilon|n\rangle)/\sqrt{1+\epsilon^2}\) with \(n\ge2\). By number conservation in the \(j\)-copy expansion, only single-excitation sectors affect \(\epsilon^2\); the relative-vacuum amplitude of the symmetric single excitation along the center is \(j^{1-n/2}\). The relative reflection in input modes is the Householder \(2\mathbf1\mathbf1^\top/m-I\); its matrix element between inputs with all \(n\) photons in one port is the \(n\)-th power of that one-particle matrix element. Hence
\[
 [\epsilon^2]p_j=-j+j^{2-n},\qquad
 [\epsilon^2]q_{2j}=2j[(1/j-1)^n+(2j-1)/j^n-1].
\]
Writing \(d_h=\mathbb E[(XZ)^h]-\mathbb E[(UV)^h]\), the coefficient is
\[
 c_h=[\epsilon^2]d_h=\frac{2[(-1)^nh^n+h]}{(h+1)^{n+1}}.
\]
For the state \(n=8\), the second Bernstein difference in the desired direction, \(\mathbb E[(1-UV)^2-(1-XZ)^2]=2d_1-d_2\), has coefficient \(1/64-172/6561<0\). Thus it is strictly negative for all sufficiently small nonzero \(\epsilon\).

For the state \(n=10\), at Laplace parameter \(t=1\), the coefficient of \(\mathbb E[e^{-UV}-e^{-XZ}]\) is \(S=\sum_{h\ge1}(-1)^{h+1}c_h/h!\). Here \(0\le c_h\le1\). The first seven terms sum to less than \(-0.0005584\), the absolute tail is at most \(9/(8\,8!)\), so \(S<-0.00053\). A rational check is provided. Differentiation at \(\epsilon=0\) may be performed termwise: the first and second derivatives of \(f_\epsilon^{\otimes m}\) have norms \(O(m)\) and \(O(m^2)\) uniformly for \(|\epsilon|\le1/4\) by the tensor product rule and bounded derivatives of \(f_\epsilon\), so the divided moments and their second derivatives admit factorially summable majorants. Therefore this Laplace difference also has the wrong sign for all sufficiently small nonzero \(\epsilon\).

## Whole-power compensation nonetheless holds to second order

For real \(a>0\), set \(p(a)=a\int u^a d\mu\) and \(q(2a)=(2a/\pi)\int |w|^{2a} dr\). In a fixed finite Fock direction \(g=\sum_{n\ge2}\gamma_n|n\rangle\), use the normalized \(f_\epsilon=(|0\rangle+\epsilon g)/\sqrt{1+\epsilon^2\|g\|^2}\). Direct Gaussian angular integration gives
\[
 [\epsilon^2]\big(q(2a)-p(a)^2\big)
  =\sum_{n\ge2}2a^{1-n}\big[(1-a)^n-(1-a)\big]|\gamma_n|^2 .             \tag{3}
\]
Indeed for a single mode the coefficient in \(p(a)\) is \(a^{2-n}-a\), and in \(q(2a)\) it is \(2a[(1/a-1)^n+(2a-1)/a^n-1]\). For the latter, write \(w=e^{-r^2}(1+2\epsilon C_n+\epsilon^2(-1)^nL_n(2r^2))/(1+\epsilon^2)\), \(C_n=(\sqrt2|r|)^n\cos(n\theta+\theta_0)/\sqrt{n!}\). The radial Gaussian expectations under density \(2a e^{-2a r^2}/\pi\) of \((-1)^nL_n(2r^2)\) and \(C_n^2\) are \((1/a-1)^n\) and \(1/(2a^n)\). Distinct modes decouple in the angular average. For fixed largest degree \(D\), on \(|r|\le|\epsilon|^{-1/(4D)}\) the polynomial perturbations in both amplitudes remain uniformly small; Taylor remainders of third order have integrable Gaussian-polynomial majorants. Outside this radius any bounded family of these finite polynomial symbols raised to a fixed positive power has superpolynomially small Gaussian tail. Thus the computation works for noninteger \(a>0\) and does not cross a Wigner node without justification.

For \(0<a<1\) each coefficient in (3) is strictly negative. At \(a=1/2\) it is \(-(2^{n-1}-1)|\gamma_n|^2\) per mode. Thus the physically desired negative-power moment has the correct strict sign in every fixed transverse finite vacuum direction even though the separate Laplace/Bernstein tests above fail. The coefficient result is local in \(\epsilon\), with a fixed finite direction: it is not a proof of a uniform neighborhood or of global F19. The \(a=1/2\) endpoint agrees with the existing directional coherent-neighborhood result; the signed-replica derivation explains where scale-by-scale comparison loses the cancellation.

## Check on separated packets

For a finite superposition of asymptotically separated coherent packets with limiting weights \(t_i\), assume pairwise distinct divergent midpoint centers apart from the unavoidable reversals, and all weights fixed. Gaussian tail separation and periodic averaging give \(p_j\to\sum t_i^j\) and \(q_{2j}\to\sum_i t_i^{2j}+\binom{2j}{j}\sum_{i<l}(t_it_l)^j\). These are moments of limiting laws on a compact interval. On each unordered mixed pair the \(UV\) conditional law is \(t_it_l L\) where \(L\) is a product of two uniforms; the \(XZ\) law is \(4t_it_l C L\), independent \(C\sim\mathrm{Beta}(3/2,1/2)\), because the observed cosine squared is size-biased. This pair has mass \(2t_it_l\) under both laws; diagonal laws agree on each component of mass \(t_i^2\). As \(\mathbb E[1/(4C)]=1/2\), for an independent uniform \(A\), \(\Pr(4CA\le z)\le z/2\) for \(0\le z\le1\); for \(z>1\) the comparison to \(A\) is automatic. Thus the aligned stochastic order does hold on these limiting separated-packet laws, though not for an arbitrary finite state. This is a consistency check and is not used for the obstructions or the exact identities above.

