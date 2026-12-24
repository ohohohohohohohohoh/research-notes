# Uniform exponential coherent-amplitude localization of an auxiliary chi-square maximizer

Private F19 auxiliary theorem. The uniformly audited boundary and profile theorem implies that, if \(c=C_*=\sup_{D>0}(I-M/3)/D>1/4\), a noncoherent finite-H maximizer exists. This note proves effective exponential localization of every such maximizer after centering at a coherent-amplitude maximum. It does not assume regular Wigner nodes or global boundedness of Weyl quantization. It does not yet rule the maximizer out or prove the endpoint.

Use lab chart m, \(d\mu=d^2m/\pi\), \(p=|A_f|\), \(H=\frac12\int p\), \(M=\|f\|^2\), \(T=H^2\). Normalize H=1. Let \(\delta=c-1/4>0\) and \(\beta=\min(c,1/3)-1/4>0\). The universal cross chi-square locality theorem proved in UNIVERSAL_CROSS_CHISQUARE_AND_AUXILIARY_COMPACTNESS.md gives, upon choosing cell width and far separation sufficiently large (depending only on β and its absolute Gaussian moment constants), a fixed finite \(D_0\) such that for all finite-H vectors g,h,
\[
 L(g,h):=2\int(\operatorname{Re} w_{gh})^2/K_{gh}\,d\mu
 \le (\tfrac12+\beta)H(g)H(h)
       +\iint_{|u-v|\le D_0}|A_g(u)|\,|A_h(v)|d\mu(u)d\mu(v).
                                                               \tag{1}
\]
The choice of \(D_0\) is effective (take the side length so the O(side^-1) term in the proved locality bound is ≤β/2 and then the far-center separation so its O((1+side)/far) term is ≤β/2; take D₀=far+sqrt2·side). No state-dependent constant is hidden here.

## 1. Uniform nonvanishing peak

At the attained auxiliary maximum
\(I=c(1-M)+M/3\ge1/4+\beta\), since \(0<M\le1\). Apply (1) to g=h=f; then L(f,f)=2I≥1/2+2β, so its close double integral is at least β. Bounding the latter by \(\int p\) times \(\mu(B_{D_0})\sup p=2 D_0^2\sup p\) proves
\[
 \sup p\ge\eta:=\frac{\beta}{2D_0^2}>0.                     \tag{2}
\]
The coherent-amplitude envelope is continuous and vanishes at infinity (finite-H coherent synthesis and Gaussian overlap, or ordinary L2 approximation by finite Fock states); take a maximum and displace it to zero. This fixes p(0)≥η. The size D₀ may always be increased to ensure η<1.

## 2. Radial coherent synthesis and exact error accounting

For any R≥0 split the same coherent synthesis into inner and outer labels:
\[
 f=f_i+f_o,\qquad
 f_i=\int_{|u|\le R} A_f(u)|u\rangle d\mu(u),\quad
 f_o=\int_{|u|>R} A_f(u)|u\rangle d\mu(u).
\]
Let \(p_i=|A_{f_i}|,p_o=|A_{f_o}|\), \(h_i=H(f_i),h_o=H(f_o)\), \(M_i,M_o\) their Hilbert masses. Put
\[
 E(R)=\int_{|z|>R}p_i(z)d\mu(z)+\int_{|z|\le R}p_o(z)d\mu(z),
 \quad F(R)=\int_{|u|>R}p(u)d\mu(u).
\]
Coherent envelopes \(|\langle z|u\rangle|=e^{-|z-u|^2/2}\) show
\[
 E(R)\le 2\int p(u)e^{-(\,|u|-R\,)^2/2}d\mu(u) .             \tag{3}
\]
Indeed the opposite-side output z is at distance at least \(\big||u|-R\big|\), and the two-dimensional lab Gaussian dμ tail beyond distance d is \(2e^{-d^2/2}\). Tonelli permits summing the two anchor domains. Distinguished-side triangle gives
\(1\le h_i+h_o\le1+E(R)\), and always \(h_i+h_o\le\int p=2\). Thus
\(0\le (h_i+h_o)^2-1\le 3E(R)\).

Hilbert trace error also costs leakage only:
\[
 |M-M_i-M_o|=2|\operatorname{Re}\langle f_i,f_o\rangle|
 \le 2\|p\|_\infty\int_{|u|\le R}p_o(u)d\mu(u)\le2E(R),
\]
using the inner anchor synthesis and \(\|p\|_\infty\le\|f\|\le H=1\).

The common positive denominator \(\widetilde K=K_{ii}+K_{oo}+2K_{io}\) dominates actual K_f; their L1 difference is exactly \((h_i+h_o)^2-1\le3E\). Since \(|w_f|\le K_f\), increasing the denominator costs at most this L1 difference. Weighted Cauchy of \(w_i+w_o+2\operatorname{Re}w_{io}\) with the three denominator terms then yields
\[
 I(f)\le I(f_i)+I(f_o)+L(f_i,f_o)+3E(R).                     \tag{4}
\]
This is an exact inequality at every R, not an asymptotic splitting ansatz.

For the close integral in (1) between the two synthesized states, split the output z,y into nominal and leaking sides. Those with |z|>R for the inner state or |y|≤R for the outer state cost at most 4E, since \(\int p_i,\int p_o\le4\). In the remaining domain \(|z|\le R<|y|\) and \(|z-y|\le D_0\), y belongs to \(R<|y|\le R+D_0\). Use \(p_o(y)\le p(y)+p_i(y)\) and \(\int p_i\le4\) to bound this contribution by \(4[F(R)-F(R+D_0)]+4E\). Therefore
\[
 L(f_i,f_o)\le(\tfrac12+\beta)h_i h_o
               +8E(R)+4[F(R)-F(R+D_0)].                    \tag{5}
\]

## 3. Strict auxiliary gap forces a radial tail recurrence

The auxiliary definition gives
\(I(f_i)\le c h_i^2+(1/3-c)M_i\), and likewise for f_o, including zero/coherent vectors by exact I=M/3. At the maximizer \(I(f)=c+(1/3-c)M\). Substitute (4),(5), the Hilbert trace and H leakage identities. Since \(2c-(1/2+\beta)=2\delta-\beta\ge\delta>0\),
\[
 \delta h_i h_o\le A_c E(R)+4[F(R)-F(R+D_0)],
 \qquad A_c=3c+2|1/3-c|+11 .
\]
For \(R\ge R_0=\sqrt{2\log(4/\eta)}\), the outer coherent synthesis gives
\(|A_{f_o}(0)|\le2 e^{-R^2/2}\le\eta/2\), so \(h_i\ge||f_i||\ge |A_{f_i}(0)|\ge\eta/2\).
Outside R, triangle gives \(F(R)\le2h_o+E(R)\). Whether or not F(R)−E(R) is positive, the preceding inequality therefore implies
\[
 \boxed{\quad F(R)\le A E(R)+B[F(R)-F(R+D_0)]\quad(R\ge R_0),\quad}
 \qquad A=1+\frac{4A_c}{\delta\eta},\quad B=\frac{16}{\delta\eta}.
                                                               \tag{6}
\]
This is the promised uniform tail recurrence with explicit dependence on the strict auxiliary margin and the absolute locality radii. It uses the exact .5 real-cross locality coefficient; a weaker complex triangle would fail to absorb the area splitting penalty at c just above 1/4.

## 4. Effective exponential moment by truncated weighted integration

For \(t>0\) and L≥R0 put \(X_t(L)=\int p(u)e^{t\min(|u|,L)}d\mu\). Tonelli gives
\[
 \int_{R_0}^L e^{tR}F(R)dR \ge\frac{X_t(L)-2e^{tR_0}}t.
\]
For every r≥0,
\(\int_0^L e^{tR}e^{-(r-R)^2/2}dR\le\sqrt{2\pi}e^{t^2/2}e^{t\min(r,L)}\):
if r≤L complete the square extending the Gaussian integral to all real R−r; if r>L simply replace e^{tR} by e^{tL}. By (3),
\(\int_{R_0}^L e^{tR}E(R)dR\le2\sqrt{2\pi}e^{t^2/2}X_t(L)\).
The weighted annulus integral is bounded by \(D_0 X_t(L)\), since each anchor of radius r lies in the annulus only for R∈[r−D₀,r] and its weight is ≤e^{t min(r,L)}. Integrating (6) now gives
\[
 X_t(L)-2e^{tR_0}
   \le t[2A\sqrt{2\pi}e^{t^2/2}+BD_0]X_t(L).
\]
Choose
\[
 t=\min\left(1,\frac1{2(2A\sqrt{2\pi}e^{1/2}+BD_0)}\right)>0.
\]
Then \(X_t(L)\le4e^{tR_0}\) uniformly in L. Monotone convergence proves the explicit uniform centered exponential localization
\[
              \boxed{\int |A_f(z)|e^{t|z|}d\mu(z)\le4e^{tR_0}.}
\]
Every constant here depends only on c and the absolute earlier locality constants, not on an assumed local profile or stellar rank. In particular every polynomially weighted coherent amplitude moment is finite. Holomorphic oscillator-domain derivatives inherit weighted moments via coherent reproducing kernel estimates; the weak soft-sign Euler equation already needed only finite H and is valid independently of these derivative upgrades.

The recurrence/exponential moment is a necessary property of any interior auxiliary maximizer, not a contradiction to its existence. The strict c>1/4 gap was essential to derive it.
