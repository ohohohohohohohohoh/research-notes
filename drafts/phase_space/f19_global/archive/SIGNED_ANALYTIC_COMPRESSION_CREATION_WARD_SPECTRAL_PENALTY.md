# Signed analytic compression: the complementary creation Ward row and a spectral penalty for zero-trace contact

Private F19 working theorem. It concerns a hypothetical actual attained supercritical one-mode optimizer, not a derivative-quotient maximizer and not arbitrary states. This adds a signed spectral reduction to the existing first- and second-variation identities. It does not show that the trace excess is nonpositive, nor prove \(S=1\).

## 1. Operator with genuine sign and pair phase

Use \(\nu=|F|\Gamma_2/H,\ T=H^2,\ J=ST\), and assume the actual optimizer is centered so \(\mathbb E_\nu z=\mathbb E_\nu \xi=0\), \(\xi=F'/F\). Its established exponential localization justifies the first jet, polynomially weighted variations and the usual Wigner IBP. All sign-changing nodes are regular; isolated definite contacts carry no sign derivative. Let \(\sigma=\operatorname{sgn}(W_f)\) and
\[
 \theta(z,y)=\arg F(z)-\arg F(y)+\operatorname{Im}(\bar z y),\quad
 k(z,y)=\frac{2}{S}\sigma((z+y)/2)e^{i\theta(z,y)}
\]
with the standard chart conjugation if required. Here \(\sigma\) is evaluated in the Wigner chart associated with pair midpoints, not in an independent phase distribution.

Let \(\mathcal A\) be the closure in \(L^2(\nu)\) of the legitimate weighted analytic tests \(q=h/F\): \(h\) entire, \(q\in L^2(\nu)\), \(h,zh,h'\) finite-\(H\) states with the smaller exponential moments allowing the paired IBP. It is sufficient to use any such linear test space containing \(1,z,\xi\), then close it. The first jet is admissible by the established weighted fractional-score estimates, including the order-one quadratic moment. We do NOT assert density in the unconstrained \(L^2(\nu)\) space, or that all entire tests belong to this weighted domain.

The sign-frozen Hermitian matrix is a bounded self-adjoint Hilbert–Schmidt compression \(K\) to \(\mathcal A\):
\[
 \langle q,Kp\rangle=\iint k(z,y)q(z)\overline{p(y)}\,d\nu(z)d\nu(y)
                  =\frac{M_\sigma(qF,pF)}{ST},
\]
using the convention linear in the first slot, with the second-slot operator determined by that pairing. This is the actual coherent-pair integral. In particular \(\|K\|_{\rm HS}^2\le4/S^2\) by compression of the modulus-\(2/S\) kernel on a probability space. At the optimizer, first variation in every legitimate direction gives \(K1=1\).

Thus \(K\) leaves the centered subspace \(\mathcal A_0=1^\perp\) invariant. For each \(q\in\mathcal A_0\), the full physical inequality \(J(g)\le S H(g)^2\), applied first to \(g=qF\) and then to \(g=(c+q)F\), gives
\[
 -\|q\|_2^2\le \langle q,Kq\rangle\le
     \inf_{c\in\mathbb C}\big[(\mathbb E_\nu|c+q|)^2-|c|^2\big]
 \le \tfrac12(\|q\|_2^2-|\mathbb E_\nu q^2|).
\]
The cross linear term cancels by Euler. For the upper bound let \(c=R e^{i\phi}\), \(R\to\infty\); dominated convergence in the quadratic modulus remainder, bounded by \(C|q|^2\), gives \(E(\operatorname{Im}(q e^{-i\phi}))^2\), then minimize over \(\phi\). The lower bound uses \(|M_\sigma|\le J\) and Cauchy–Schwarz. All extend to the closure. Hence \(-I\preceq K\preceq I/2\) on \(\mathcal A_0\); the eigenvalue 1 is simple.

## 2. Two exact polarized rows, including the complementary creation row

Use \(L(qF,pF)\) for the positive Wigner nodal Gram in the lab convention of ZERO_TRACE_CONTACT_SIGNED_OPERATOR_NULL_ROW.md, so \(4L(a f,a f)=N\). Write \(P=4L/(ST)\). The phase-averaged second variation gives the bounded positive forms, restricted to \(\mathcal A_0\),
\[
 0\preceq P\preceq I-2K,\qquad \mathcal H=I-2K-P\succeq0 .
\]
The forms extend continuously by their upper bounds. The previous boundary row is
\[
 P\xi=(I-K)\xi.                                                       \tag{1}
\]
It is useful to retain the **creation row as well**. For a legitimate \(h=qF\), polarized Wigner normal ordering in the lab chart gives
\[
 S(h,zF)=\bar z\,S(h,F)-S(h',F),\qquad \partial_z S(h,F)=S(h',F).
\]
Gaussian integration by parts in \(\gamma=\Gamma_2\) therefore yields
\[
 M_\sigma(h,zF)= 2\int(\partial_z\sigma) S(h,F)\,d\gamma+M_\sigma(h',F).
\]
On the regular nodal set, \(\partial_z S(F,F)=S(F',F)\) and \(S(zF,F)=z S(F,F)-S(F,F')=-\overline{S(F',F)}\). Thus \(2\int(\partial_z\sigma) S(h,F)d\gamma=-4L(h,zF)\). Euler applied to the actual direction \(h'\) gives
\[
 \frac{M_\sigma(h,zF)+4L(h,zF)}{ST}
     = E_\nu(q'+q\xi) = E_\nu(q\bar z-q').                            \tag{2}
\]
For the last equality, use \(2\partial_z|F|=\xi|F|\) away from zeros. At a root of multiplicity \(m\), \(q|F|=h\bar F/|F|\) has size \(O(r^n)\) where \(n\ge0\) is the vanishing order of \(h\); small-circle boundary terms are \(O(r^{n+1})\) and disappear. Both \(q\xi\) and \(q\bar z\) are integrable by \(L^2(\nu)\); \(q'\) is integrable also by \(h'\) finite H and \(q'=h'/F-q\xi\). The at-infinity IBP follows using standard radial cutoffs and the same integrable moments; nodal IBP follows from regular boundary charts, the bounded nodal Gram and exponential derivative tails.

Let \(d\in\mathcal A_0\) represent \(q\mapsto E_\nu q'\) by the Hermitian pairing. It is bounded since
\[
 E_\nu q'=\tfrac12 E_\nu(q\bar z-q\xi),\qquad
 d=\tfrac12(z-\operatorname{Proj}_{\mathcal A}\bar \xi).
\]
Centering gives \(d\perp1\). Equation (2) now extends by continuity and says
\[
 Pz=(I-K)z-d.
\]
Together with (1),
\[
 \mathcal H\xi=-K\xi,\qquad
 \mathcal H z=d-Kz.                                                  \tag{3}
\]
As a direct sign check, for coherent vacuum \(Kz=z/2,\ \xi=0,\ d=z/2\), and the nodal Gram vanishes.

At nodes \(S(zF,F)=-\overline{S(F',F)}\), hence \(\langle z,Pz\rangle=\langle \xi,P\xi\rangle\). Also \(E|z|^2-E|\xi|^2=2\), and the exact stationary signed Ward identity is \(M_\sigma(a^\dagger f,a^\dagger f)-M_\sigma(af,af)=J\). Consequently
\[
 \langle z,\mathcal H z\rangle=\langle \xi,\mathcal H\xi\rangle
  =\Delta,\qquad \Delta=\frac{N-SD}{ST}=-\langle \xi,K\xi\rangle\ge0.    \tag{4}
\]
Since \(0\le\mathcal H\le3I\), this implies both norm constraints
\[
 \|K\xi\|^2\le3\Delta,\qquad \|Kz-d\|^2\le3\Delta.                    \tag{5}
\]
At zero trace, the complementary creation row \(Kz=d\) is exact alongside \(K\xi=0\). Neither row is a statement about a bounded Weyl operator on arbitrary Hilbert-space vectors; it refers to the specified paired weighted compression. In particular no density at multiple Husimi zeros has been assumed.

## 3. The spectral penalty beyond the trace

Let \(\mu_\xi\) be the finite positive spectral measure of \(\xi\) for the compact self-adjoint \(K|_{\mathcal A_0}\), supported in \([-1,1/2]\). Denote \(B=I-2K\), \(v=(I-K)\xi=P\xi\). From \(0\le P\le B\), for all \(q\in\mathcal A_0\),
\[
 |\langle v,q\rangle|^2\le\langle\xi,P\xi\rangle\langle q,Bq\rangle
                  =(\|\xi\|^2-\langle\xi,K\xi\rangle)\langle q,Bq\rangle.
\]
Take \(q=(B+\epsilon I)^{-1}v\) and divide by \(\langle v,(B+\epsilon I)^{-1}v\rangle\) when it is nonzero. Let \(\epsilon\downarrow0\). The nonnegative monotone spectral integral gives
\[
 \int\frac{(1-\lambda)^2}{1-2\lambda}\,d\mu_\xi(\lambda)
             \le \|\xi\|^2-\langle\xi,K\xi\rangle.
\]
In particular \(\mu_\xi(\{1/2\})=0\) because the numerator there is nonzero. Subtracting \(\int(1-\lambda)d\mu_\xi\) yields the precise signed anticorrelation requirement
\[
 \boxed{\quad \Delta\ \ge\ \int_{[-1,\,1/2)}\frac{\lambda^2}{1-2\lambda}\,d\mu_\xi(\lambda).\quad}
\]
This improves the mere inequality \(\Delta\ge0\): it charges magnitude of the actual signed-kernel projection and strongly penalizes score components near the maximal centered positive eigenvalue. The first estimate of (5) also follows immediately as \(1-2\lambda\le3\).

The same Schur argument is simultaneous on the two actual jets. With \(u=\alpha\xi+\beta z\) and \(v_u=\alpha(I-K)\xi+\beta((I-K)z-d)\), it gives
\[
 \lim_{\epsilon\downarrow0}\langle v_u,(I-2K+\epsilon I)^{-1}v_u\rangle
 \le \langle u,Pu\rangle
\]
for all complex \(\alpha,\beta\). This is a full two-jet positive matrix condition, not an independence assumption about the two phase samples.

## 4. Precise remaining gap

At an actual global maximum the sign-projected score pairing must thus be nonpositive, with the stated nontrivial spectral penalty and matched creation row. These are still compatible with negative eigenvalues of \(K\). A sharp contradiction would require a reverse comparison on the same actual score direction (for instance \(\langle \xi,K\xi\rangle\ge0\), or a terminal upper bound using the spectral penalty and retaining signed fourth-separation information). The conditional phase kernel is Hermitian but not positive, and the prior sign-negative annihilation example cautions against assuming positivity at arbitrary states. At zero trace both rows become exact but they do not by themselves prohibit the actual signed compression. No further claim about terminal exponent 2, all-state inequality, or saturation of the parity projection follows.