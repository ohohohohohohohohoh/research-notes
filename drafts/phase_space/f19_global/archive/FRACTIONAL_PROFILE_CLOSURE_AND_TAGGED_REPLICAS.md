# Fractional polarized moments, coherent-profile limits and annihilation-tagged replicas

**Working notes.** Two forward identities for the outstanding one-mode sharp problem. The first is a composition law at infinite profile separation. The second connects signed replicas to the backward infinitesimal annihilation test. Neither proves global sharpness, which still hinges on interactions at bounded separation or on a sign constraint at an actual optimizer.

## Whole fractional range and a profile composition law

Define \(p_a(f)=a\int|\langle r|f\rangle|^{2a} d\mu(r)\), \(q_a(f,g)=(2a/\pi)\int|\pi W(f,g)(r)|^{2a}dr\), \(0<a<1\), \(d\mu=dr/(2\pi)\). The sharp diagonal target at \(a=1/2\) is exactly \(q_a(f,f)\le p_a(f)^2\). The following polarized estimate holds for that **entire interval**:
\[
 q_a(f,g)\le 2^{1-a}p_a(f)p_a(g).                         \tag{1}
\]
This is the direct extension of the beam-splitter proof in Nistal's F19 note using the generalized Wehrl inequality at exponent \(a\), not a novelty claim. Let \(\sigma\) be the sum-port reduction of the balanced splitter on \(f,g\) in the convention giving \(W_\sigma(\sqrt2r)=|\pi W(f,g)(r)|^2/\pi\) (an input parity/reversal, if used in an alternative convention, has no effect on \(p_a\)). It is positive. Heat smoothing to \(Q_\sigma\) plus Jensen gives \(\int W_\sigma^a\le\int Q_\sigma^a\), with mass factors unchanged for unnormalized vectors. For coherent sum-port slices \(\psi_s\), \(u_\sigma(s)=\|\psi_s\|^2\). The one-mode generalized Wehrl inequality gives \(a\int|\langle t|\psi_s\rangle|^{2a}d\mu(t)\ge\|\psi_s\|^{2a}\). Integration in \(s\), passive invariance of two-copy coherent-amplitude product norm, and the Jacobian in the Wigner identity give precisely (1). At \(a=1/2\) the constant is \(\sqrt2\), while at \(a=1\) one retrieves Moyal.

Let \(f_N=\sum_{i=1}^m c_i D(r_{i,N})g_i\), with fixed profiles of finite \(p_a(g_i)\), fixed complex weights, and pairwise distances tending to infinity. Suppose each profile satisfies the sharp diagonal comparison at this same \(a\). Then
\[
 \limsup_N q_a(f_N,f_N)\le\Big(\sum_i |c_i|^{2a}p_a(g_i)\Big)^2
  =\lim_N p_a(f_N)^2 .
\]
No separated-midpoints (Sidon) assumption is required for this non-strict assertion. To see this, work along subsequences realizing the limsup, and then extract for every pair of midpoints so their difference either diverges or tends to a finite limit. Each Wigner cross term is a fixed translated profile centered at its midpoint times a linear-frequency phase. Absorb bounded midpoint shifts into the profile by translation continuity in \(L^{2a}\). Different midpoint clusters decouple asymptotically in the \(2a\)-power of the integral. The coherent-amplitude profiles similarly decouple by pairwise diverging centers. These decouplings also hold for \(2a<1\) by \(|u+v|^{2a}\le|u|^{2a}+|v|^{2a}\), density and disjoint supports; for \(2a\ge1\), use the norm triangle inequality and approximation.

Within a common midpoint cluster there is at most one diagonal (zero-frequency) profile \(D\), and all cross frequencies \(k_{\ell,N}\) diverge, with \(k_{\ell,N}\pm k_{h,N}\) diverging for different unordered pairs, since otherwise the two original pairs would have bounded separations endpoint by endpoint. The cluster has the form \(D+2\sum_\ell\operatorname{Re}(e^{ik_{\ell,N}\cdot r+i\theta_{\ell,N}}G_\ell)\). Approximate all fixed envelopes by constants on a common finite partition of bounded rectangles. On each such rectangle the average of the square tends to \(|D|^2+2\sum_\ell|G_\ell|^2\), by orthogonality of the fast distinct linear phases (integrals vanish even with arbitrary constant phase). Jensen for \(t^a\) and subadditivity of \(t^a\) bound the average \(2a\)-moment by \(|D|^{2a}+2^a\sum_\ell|G_\ell|^{2a}\). Remove the step-function approximation using the same \(L^{2a}\) bounds. Multiplying (1) by this \(2^a\) factor costs exactly 2, matching the cross terms in the square of the mass sum. This proves the estimate. If every midpoint separates, a lone off-diagonal fringe costs only \(2^{2a}\mathbb E|\cos\theta|^{2a}\); relative to the desired coefficient 2, its efficiency is \(\eta_a=\mathbb E(2\cos^2\theta)^a<1\) by strict Jensen for uniform \(\theta\). This mechanism works even for non-Gaussian profiles insofar as their individual sharp bound is established. It does not split an arbitrary localized counterexample into mutually distant profiles.

## One annihilation-tagged replica: exact bridge to local generators

Assume \(f\) has Hilbert norm 1, \(af\) exists, and \(W_{af}\) is integrable when passing to exponent 1. Write \(w=\pi W_f,\ d=\pi W_{af}\), and use \(V_m,\Psi_m,N_{\rm rel}\) as in SIGNED_REPLICA_MOMENTS_AND_KERNEL_OBSTRUCTIONS.md, also \(N_c\) the center photon number and \(R=(-1)^{N_{\rm rel}}\). For \(m\ge2\),
\[
 \frac1\pi\int w^{m-1}d\,dr=\frac1{m^2}\langle\Psi_m|R(N_c-N_{\rm rel})|\Psi_m\rangle .      \tag{2}
\]
Proof: one copy has the input \(af\) on both bra and ket. Twirling common displaced parity yields \(m^{-1}R\). Average the tagged copy uniformly by permutation symmetry of \(f^{\otimes m}\). In the center/relative basis \(\sum_i a_i^\dag R a_i=R(N_c-N_{\rm rel})\) since \(R\) fixes center and flips relative annihilation operators. The Gaussian parity regularization from the companion note applies. Tagging only one bra or ket instead gives \(\pi^{-1}\int w^{m-1}\pi W(f,af)=m^{-3/2}\langle R a_c\rangle\) or its complex conjugate, according to the cross convention. Tagging the number operator on one side gives \(\pi^{-1}\int w^{m-1}\operatorname{Re}[\pi W(f,\hat n f)]=m^{-2}\langle R(N_c+N_{\rm rel})\rangle\), when the number domain permits this expression.

In particular \(I=\int\operatorname{sgn}(W_f)W_{af}\) is recovered using the bounded pointwise approximants \(w\sum_{k=0}^{K}\binom{2k}{k}4^{-k}(1-w^2)^k\to\operatorname{sgn}(w)\), taking sign zero at a zero, then using (2) on the finite binomial sums. Dominated convergence against \(|W_{af}|\) justifies the limit whenever \(|w|\le1\); rescale \(f\) first if needed. These are signed relative-energy observables, not positive vacancy moments; there is no general inference that each term is nonnegative. For instance the one-photon state's most extreme Wigner value is negative at the origin, whereas its annihilation is vacuum; high signed moments do not have the sign of the final integral.

For completeness the real-replica generating version follows by Bopp shifts and integration by parts. In canonical \((q,p)\) coordinates,
\[
 d=\tfrac12(r^2+1)w+\tfrac12r\cdot\nabla w+\tfrac18\Delta w,\qquad
 \operatorname{Re}[\pi W(f,\hat n f)]=\tfrac12(r^2-1)w-\tfrac18\Delta w.
\]
For a smooth rapidly decaying symbol and any \(p>1\) with the stated integrals finite, multiply their difference by \(|w|^{p-2}w\) and integrate:
\[
 \int |w|^{p-2}w\{\operatorname{Re}[\pi W(f,\hat n f)]-d\}\,dr
 =(p-1)\left[\tfrac14\int |w|^{p-2}|\nabla w|^2\,dr-\tfrac1p\int |w|^p\,dr\right].
\]
Integrability at simple nodes holds for \(p>1\); use a smooth regularization or split at nodes to justify the chain rule. At even \(p=m\), this gives an exactly signed energy/Fisher identity for \(\langle RN_{\rm rel}\rangle\) via (2). At \(p\downarrow1\) one cannot delete the first term using the factor \(p-1\): the integral can diverge at zeros, leaving the nodal flux central to the backward variational test.

## Local maximum-principle target

For a polynomial \(P\), a backward route sets \(B_\sigma(P,Q)=T_t[\sigma S(P,Q)]\), \(\sigma=\operatorname{sgn}S(P,P)\), \(h=T_t|P|\), \(V=h^2-B_\sigma(P,P)\). At a spatial minimum \(\partial_zV=0\) relates \(B_\sigma(P,P')\) to \(h\nabla h\), up to the chosen real/complex gradient convention. A polynomial-plane positive-semidefinite bound for \(B_\sigma\) restricted to \(\operatorname{span}\{P,P'\}\) at a *negative minimum* would imply via Cauchy–Schwarz \(B_\sigma(P',P')\ge h^2|\nabla h|^2/(h^2-V)\); this suffices for a relaxed maximum principle when the proportionality constant is controlled. Indefiniteness is known away from the hypothetical extremal regime; (2) isolates the precise energy-parity data but does not give the missing positivity. No global all-state sign or parabolic comparison is claimed.


## Independent startup without a singular Grönwall constant

For the **unnormalized** heat deficit one can start at strictly positive time, without first treating polynomial multiple-root profiles. It suffices to work with squarefree polynomials, which are dense in each fixed finite Fock degree; all final \(H,J\) inequalities at a fixed scale pass to coefficient limits (equivalent norms in this finite-dimensional space and Wigner bilinear continuity). For a fixed squarefree \(P\) of degree \(D\), we now prove that \(V(t,u)\ge0\) for all \(u\) and all sufficiently small positive \(t\), using two independently verified ingredients: the uniform near-vacuum F19 cap in each fixed Fock degree and the full strict stellar-rank-one inequality. Use the local phase-space representation identifying the sign of \(V(t,u)\) with that of \(H(F)^2-J(F)\) for \(F(z)=P(u+\sqrt t z)\), in the selected heat convention.

If \(u\) is at least \(R\sqrt t\) from each root \(r_j\), then
\[
 F(z)/P(u)=\prod_{j=1}^D(1+\sqrt t\,z/(u-r_j)).
\]
Each positive-degree coefficient is bounded by \(\binom DkR^{-k}\), hence the relative excited Fock norm by \([\sum_{k=1}^D k!\binom Dk^2 R^{-2k}]^{1/2}\). A fixed sufficiently large \(R=R_D\) places every such state inside the known uniform finite-degree cap. Otherwise \(u=r_j+\sqrt t\,\xi,\ |\xi|\le R\). Distinct roots have strictly positive minimum spacing for this fixed polynomial. Uniformly in this compact disk and across finitely many \(j\), the coefficients of \(F(z)/[\sqrt t\,P'(r_j)]\) converge to those of \(z+\xi\). The unnormalized gap for all \(z+\xi\) is positive by the already proved stellar-rank-one case, and continuous with a positive minimum on \(|\xi|\le R\). Hence these layers too have positive deficit for small enough \(t\). No high-multiplicity edge theorem is needed for initiating a future all-time propagation proof. This startup is complementary to the normalized \(V/h\) parabolic quotient developed independently by the compactness agent.

## Why tagged moment signs cannot simply be imposed

At the square-root exponent the required restricted Gram would be
\[
 \det M=\tfrac12\iint\sigma(z)\sigma(z')S_t^{(2)}[D_P](z,z')\,d\gamma(z)d\gamma(z'),
 \quad D_P(z,z')=P(z)P'(z')-P'(z)P(z')
\]
with the translated heat Gaussian in each variable, \(\sigma=\operatorname{sgn}S_t[P]\), and \(S_t^{(2)}\) the product of the two inverse-heat transforms on \(|D_P|^2\). This identity follows by expanding the antisymmetric square; positivity of the holomorphic norm *before* inverse heat is not positivity after it. For the direct tagged power approximants in (2), the first weight \(w\) rather than \(\operatorname{sgn}w\) gives a positive rank-one Gram by Moyal, but higher tagged weights can have opposite signs even very near the vacuum. Indeed writing \(f_\epsilon=(|0\rangle+\epsilon |n\rangle)/\sqrt{1+\epsilon^2}\), \(n\ge2\), makes \(af_\epsilon=\epsilon\sqrt n |n-1\rangle/\sqrt{1+\epsilon^2}\) exactly orthogonal to the centered mean. For any fixed integer \(m\ge2\),
\[
 \frac1\pi\int (\pi W_{f_\epsilon})^{m-1}\pi W_{af_\epsilon}\,dr
 =\frac{n\epsilon^2}{m}\,(-1)^{n-1}(1-2/m)^{n-1}+o(\epsilon^2)
\]
by the Gaussian Laguerre integral about the coherent base, while \(I/\epsilon^2\to n>0\) by dominated convergence on the fixed number state. Thus for even \(n\) and \(m>2\) the tagged replica is negative to leading order despite positive integrated sign. This does not rule out conditional positivity at a negative parabolic minimum or optimizing state, but explains why the known sign-free individual replica bounds cannot furnish it without inter-order cancellations.

