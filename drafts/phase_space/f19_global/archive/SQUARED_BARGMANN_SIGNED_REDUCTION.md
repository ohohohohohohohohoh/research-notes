# Signed midpoint autocorrelation for arbitrary perfect squares and a cancellation obstruction

The lacunary-square theorem uses spectral separation. For a general square a useful exact reduction is available, but a tempting implementation fails already at rank two. We give a proof and an exact lower bound on the lost cancellation.

Let \(g\) be any normalized pure single-mode state with Bargmann function \(G\). Feed \(|g,g\rangle\) through a balanced beam splitter and project the difference port on vacuum, **without renormalizing**. The retained wavefunction is \(P(z)=G(z/\sqrt2)^2\) since the two-input symbol after the beam splitter is \(G((z+w)/\sqrt2)G((z-w)/\sqrt2)\). Its amplitude norm is \(H(P)=1\) (Gaussian change of variable). Every square with finite \(H\) is obtained up to scaling in this way. In the canonical real \(r=(q,p)\) measure, overlap of two operators on one mode is \(2\pi\int W_A W_B\), and \(W_0(s)=\pi^{-1}e^{-|s|^2}\). Hence
\[
 W_P(r)=2\int_{\mathbb R^2}e^{-|s|^2}
   W_g((r+s)/\sqrt2)W_g((r-s)/\sqrt2)\,ds.                  \tag{1}
\]
Thus the open demand on this square subclass is precisely an \(L^1\) bound of one for the signed midpoint autocorrelation (1) on pure-state Wigner functions. It is not the unsigned autocorrelation estimate.

**An exact obstruction.** Moving the absolute value inside (1) and integrating all \(r\) gives the candidate upper bound
\[
 U(g)=2\iint e^{-|x-y|^2/2}|W_g(x)W_g(y)|\,dx\,dy
\tag{2}
\]
by the orthogonal change \(x=(r+s)/\sqrt2,\ y=(r-s)/\sqrt2\). For \(g=|1\rangle\) one has \(W_g(x)=\pi^{-1}(2|x|^2-1)e^{-|x|^2}\). Polar integration of (2) gives
\[
 U(|1\rangle)
 =2\int_0^\infty\!\!\int_0^\infty e^{-3(t+v)/2}|2t-1||2v-1| I_0(\sqrt{tv})\,dt\,dv,
\]
where \(I_0\) here is the modified Bessel function. Since \(I_0(z)\ge1+z^2/4\) for \(z\ge0\), it is enough to evaluate
\[
 U(|1\rangle)\ge2(A_0^2+A_1^2/4),\quad
 A_j=\int_0^\infty t^j e^{-3t/2}|2t-1|\,dt.
\]
Direct integration on either side of \(t=1/2\) gives \(A_0=(16e^{-3/4}-2)/9\) and \(A_1=(88e^{-3/4}-20)/27\), so the displayed lower bound exceeds \(1.08\) (using \(e^{-3/4}>4723/10000\) already suffices). By contrast (1) gives the output \(|2\rangle/\sqrt2\); \(J(P)<1\) follows e.g. from the strict Fock case. This disproves (2) as a possible uniform proof even for one auxiliary number state. It does **not** disprove F19.

**Even-mode residual.** With \(C_r(s)=W_g((r+s)/\sqrt2)W_g((r-s)/\sqrt2)\), one also has \(\int C_r(s)\,ds=\pi W_g(r/\sqrt2)^2\): the difference-mode support of the balanced product of identical pure inputs has even parity, so the trace on this mode equals its parity trace. Equivalently the normalized reduced center-mode Wigner distribution is nonnegative. But that marginal does **not** pointwise dominate \(|W_P|\). For \(g=|1\rangle\) the beam-splitter output is a two-photon NOON state: \(W_{\rm red}=(W_0+W_2)/2\), \(W_P=W_2/2\). At \(2|r|^2=2\), \(W_2=-W_0\ne0\), so \(W_{\rm red}=0<|W_P|\). Any successful comparison via the Gaussian-weighted autocorrelation must exploit cancellation without assuming this pointwise domination.

Neither the unsigned bound nor the unconditioned reduced Wigner majorant resolves the general square class. No claim of novelty for the beam-splitter trace identity.



## Why replacing the Gaussian by an input-independent signed kernel cannot fix the sharp Schur/triangle estimate

Suppose a fixed finite complex Borel measure \(\mu\) preserves (1) as \(W_P(r)=\int C_r(s)\,d\mu(s)\) for all auxiliary \(g\) under consideration; the actual kernel is \(2e^{-|s|^2}ds\). For every normalized pure state and fixed \(s\), \(\int|C_r(s)|\,dr\le2\|W_g\|_2^2=1/\pi\) by Cauchy–Schwarz and Moyal. A proof using this inequality and the total variation of the fixed kernel costs \(\|\mu\|_{\rm TV}/\pi\).

At \(r=0\), the coherent vacuum test requires \(\int e^{-x}d\mu/\pi=1\), \(x=|s|^2\). The single-photon test requires \(\int e^{-x}(1-x)^2d\mu/\pi=1/2\), since the output is \(|2\rangle/\sqrt2\). The real function \(h(x)=e^{-x}[1+(2x-x^2)/2]\) has absolute value at most 1 on \(x\ge0\): the polynomial is at most \(1+x\le e^x\) and at least \(-x^2/2\ge-e^x\). Consequently
\[
 \|\mu\|_{\rm TV}/\pi\ge |\textstyle\int h\,d\mu/\pi|=1+\tfrac12(1-\tfrac12)=\tfrac54 .
\]
This applies to measures of any phase or direction-dependence, not just positive radial kernels. Even restricting to even-parity auxiliary states does not repair the argument. The vacuum and \(|2\rangle\) tests yield \(\int e^{-x}L_2(x)^2d\mu/\pi=3/8\), since the latter retained state is \((\sqrt6/4)|4\rangle\). Use \(h_2(x)=e^{-x}[1+(1-L_2(x)^2)/4]\): the inequality \(1-L_2^2\le2(1-L_2)\le4x\) proves the upper bound 1, and \(|e^{-x/2}L_2(x)|=|\langle2|D(\sqrt{x})|2\rangle|\le1\) proves the lower bound \(-1/4\). It follows that \(\|\mu\|_{\rm TV}/\pi\ge 1+(1-3/8)/4=37/32\). These are obstructions to this proof method, not lower bounds on \(J\) or on the F19 constant.

For normalized odd-parity \(g\), there is an additional exact constraint: its balanced output obeys \(\Psi(w,z)=-\Psi(z,w)\), since \(G\) is odd. It is therefore antisymmetric between output modes, even in the difference port, and \(f=P\perp|0\rangle\). The probabilities of the two disjoint projections \(|0\rangle\langle0|\otimes I\) and \(I\otimes|0\rangle\langle0|\) on this vector coincide: their joint event has zero probability. Thus the vacuum-port success probability \(M(P)\le1/2\), sharp for \(g=|1\rangle\). This limits trace, not normalized Wigner negativity, and still does not give \(J(P)\le1\). For purely radial auxiliary states that are also pure, rotation invariance forces a single Fock state, so a radial-state restriction alone is already the known Fock case.

**Prior art on the physical construction.** Zapletal and Filip, [Multi-copy quantifiers for single-photon states](https://www.nature.com/articles/s41598-017-01333-y), explicitly use multiphoton interference and projection of the other modes on vacuum. The vacuum-projection preparation itself is not a new physical procedure.


