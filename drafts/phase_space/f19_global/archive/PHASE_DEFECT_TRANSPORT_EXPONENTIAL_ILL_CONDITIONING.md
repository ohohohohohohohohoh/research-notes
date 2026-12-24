# Exact phase-defect transport needs exponentially ill-conditioned phase information

Private F19 note. This is an analytic limitation on a family of proof strategies, not a counterexample to \(J\le H^2\). It differs from the earlier positive Markov obstruction for the full absolute Wigner field in DIRECT_EXCESS_AND_MARKOV_OBSTRUCTION.md: the input considered here is already the genuine **positive holomorphic phase-defect measure**, not merely \(H\)-amplitude mass, and the output is only the true Wigner negative part. No assumptions about arbitrary unphysical phase functions are made.

## 1. Exact objects and the new class of proposed closure

Use the notation from MIDPOINT_PHASE_WIGNER_VERSUS_CONVOLUTION.md: \(\Gamma_c(dz)=\exp(-|z|^2/c)d^2z/(\pi c)\). For each true one-mode Bargmann function \(F\) define the positive finite measures
\[
 \begin{split}
 A_F(dz)&=|F(z)|\Gamma_2(dz),\\
 D_F(dm)&=\left[\int|F(m+b)F(m-b)|\,\Gamma_1(db)-|F(m)|^2\right]\Gamma_1(dm).
 \end{split}
\]
The bracket is nonnegative by the submean identity for the actual entire product. By the independent-pair change of variables, \(D_F(\mathbb C)=T-M\), with \(T=H^2\), \(M=\|f\|_2^2\). It is exactly the marginal over the pair midpoint of the holomorphic phase defect \(1-\cos\kappa\) from that note, with total unnormalized mass retained. Let \(N_f(dr)=2(W_f(r))_-\,dr\) in physical coordinates, so its total mass is \(J-M\). The conjecture says \(N_f(\mathbb R^2)\le D_F(\mathbb C)\).

An apparently natural sharper route would be to produce \(N_f\le K D_F\) as positive measures using one **fixed** Markov/sub-Markov kernel \(K\) on midpoints. Since \(D_F\) includes actual complex phase-decoherence cost through its holomorphic origin, this proposal does not suffer from the earlier loss of ignoring phase in the whole \(|W|\) transport. Nevertheless it fails. Even replacing \(K D_F\) by a nonlinear algorithm using both positive measures \(A_F,D_F\) fails if this algorithm is uniformly continuous in total variation and outputs a positive majorant of mass at most \(D_F(\mathbb C)\).

## 2. Exact harmonic phase and positive measures for separated cats

Take standard real coherent labels \(+a,-a\), \(a>0\), with normalized physical vectors
\[
 f_a^{\pm} = c_a^\pm (|a\rangle\pm|-a\rangle),\qquad
 c_a^\pm=[2(1\pm e^{-2a^2})]^{-1/2}.
\]
Their Bargmann functions are \(F_a^\pm(z)=c_a^\pm e^{-a^2/2}(e^{az}\pm e^{-az})\). Denote the coherent-amplitude measures of the individual normalized packets by \(V_{\pm a}=\Gamma_2(dz\mp a)\). Then
\[
 \|A_{F_a^\pm}-c_a^\pm(V_a+V_{-a})\|_{\rm TV}
 \le 2c_a^\pm\int\min(dV_a,dV_{-a})=O(e^{-a^2/2}).
\]
This follows pointwise from \(\big||u\pm v|-|u|-|v|\big|\le2\min(|u|,|v|)\). The overlap integral is \(2\Pr\{N(0,1)>a\}\le 2e^{-a^2/2}\). Also \(c_a^+-c_a^-=O(e^{-2a^2})\), hence the absolute amplitude measures of the two cats differ by \(O(e^{-a^2/2})\) in TV.

The positive product-pair midpoint pushforward of \(A_F\otimes A_F\) has density \(\Gamma_1(dm)\int |F(m+b)F(m-b)|\Gamma_1(db)\). Product measures and pushforwards are TV-Lipschitz for these uniformly bounded-mass inputs. Its approximation here is
\[
 (c_a^\pm)^2(\Gamma_1(dm-a)+\Gamma_1(dm+a)+2\Gamma_1(dm)).
\]
The ordinary Husimi measure \(|F_a^\pm|^2\Gamma_1\) equals the same two self terms \((c_a^\pm)^2[\Gamma_1(dm-a)+\Gamma_1(dm+a)]\) plus a signed cross density \(\pm2(c_a^\pm)^2e^{-a^2}\cos(2a\operatorname{Im}m)\Gamma_1(dm)\). The latter has TV at most \(2(c_a^\pm)^2 e^{-a^2}\). Subtraction proves
\[
 \|D_{F_a^\pm}-\Gamma_1\|_{\rm TV}=O(e^{-a^2/2}),\qquad D_{F_a^\pm}(\mathbb C)\longrightarrow1.       \tag{1}
\]
All these estimates concern real physical states, including both relative signs; the defect remains nonnegative.

In physical quadratures \(r=(q,p)\), \(\varphi(r)=\pi^{-1}e^{-|r|^2}\), the exact auto-Wigner formula is
\[
 W_{f_a^\pm}(r)=(c_a^\pm)^2\big[
 \varphi(r-(\sqrt2a,0))+\varphi(r+(\sqrt2a,0))
 \ \pm 2\varphi(r)\cos(2\sqrt2a p)\big].
\]
Let \(w_a^\pm(r)=2\varphi(r)(\mp\cos(2\sqrt2a p))_+\). Then
\[
 \|N_{f_a^\pm}-w_a^\pm dr\|_{\rm TV}=o(1).                         \tag{2}
\]
Indeed the scalar positive-part map is 1-Lipschitz, \(2(c_a^\pm)^2\to1\), and on each fixed disk the two nonnegative displaced self fields tend uniformly to zero. Outside that disk both the negative part and its interference approximation are bounded by a multiple of the integrable central Gaussian; dominated convergence controls the full error. Sign of the carrier convention is immaterial. For the two interference approximations, the negative pieces are disjoint and
\[
 \int w_a^\pm dr\to 2/\pi,\qquad
 \|(w_a^+-w_a^-)dr\|_{\rm TV}\to4/\pi,
\]
by ordinary periodic averaging against a fixed Gaussian. This is consistent with F19 on these cats: the negative mass \(2/\pi\) is smaller than the phase budget 1. Their phase-locked *local* demands, however, cannot be processed by a stable positive transport.

## 3. Impossibility of nonlinear uniformly TV-continuous majorants

Assume a map assigns each input pair \((A_F,D_F)\) a positive output measure \(\Lambda_F\) satisfying \(N_f\le \Lambda_F\), \(\Lambda_F(\mathbb R^2)\le D_F(\mathbb C)\). No linearity or covariance is assumed. Since the total variation here is the total mass of the absolute signed measure, triangle and domination imply
\[
\begin{split}
 \|\Lambda_{F_a^+}-\Lambda_{F_a^-}\|_{\rm TV}
 &\ge \|N_{f_a^+}-N_{f_a^-}\|_{\rm TV}\\
 &\quad -[D_{F_a^+}(\mathbb C)-N_{f_a^+}(\mathbb R^2)]
         -[D_{F_a^-}(\mathbb C)-N_{f_a^-}(\mathbb R^2)]\\
 &\ge 8/\pi-2-o(1)>0 .
\end{split}
\]
Yet by (1) and the amplitude estimate the sum of the two input TV distances tends exponentially to zero. Thus no such map can be uniformly TV-continuous, even on normalized true pure state inputs with \(H\) bounded. Any local Lipschitz constants that hold across these two inputs must exceed \(c e^{a^2/2}\) for large \(a\). In particular no fixed mass-nonincreasing positive Markov kernel \(K\) on \(D_F\) can work: it is a linear TV contraction. The same argument permits a stable state-dependent rule for choosing a kernel, provided the combined map is uniformly TV-continuous in the specified positive input data.

One may instead see the fixed-kernel failure from the even family alone. The measures \(K D_{F_a^+}\) would converge in TV to \(\mu=K\Gamma_1\). If \(b(r)\) denotes its absolutely continuous density, (2) would force
\[
 \int [\,2\varphi(r)(-\cos(2\sqrt2a p))_+- b(r)\,]_+\,dr\to0.
\]
The singular part of \(\mu\) cannot dominate an absolutely continuous discrepancy on its complement. Approximation of \(b,\varphi\) in \(L^1\) by compact step functions and uniform Lipschitz continuity of the positive-part integrand justify periodic averaging of this expression. The limit is \(\int (2\pi)^{-1}\int_0^{2\pi}[2\varphi(r)(-\cos\theta)_+-b(r)]_+d\theta\,dr\), which vanishes only if \(b\ge2\varphi\) a.e. This would give \(\mu(\mathbb R^2)\ge2\), whereas \(\mu\)'s mass is at most 1.

**Limit of the obstruction.** The modulus of an entire function determines its phase up to a constant, so an exact non-continuous phase inversion from \(A_F\) is not ruled out. Nor is a map having access to the full *unsmoothed pair phase* \(\kappa(U,V)\) and both endpoints (before marginalization); the pair measures could distinguish the rapidly changing relative phases. A signed estimate exploiting cancellation before the positive majorization, or transport adaptive to the actual phase and not uniformly stable with respect to these positive measures, remains available. The scalar integrated comparison is unaffected.

## 4. The obstruction persists for the entire ordinary positive heat trajectory

Even allowing the additional input family
\[
 D_{F,s}(dm)=\left[\int |F(m+b)F(m-b)|\,\Gamma_s(db)-|F(m)|^2\right]\Gamma_1(dm),\quad 0\le s\le1,
\]
does not repair it under uniform TV-continuity, with the path given the supremum TV distance. Each measure is nonnegative because the holomorphic product obeys the submean property. Indeed for the two unnormalized cat symbols \(G_\pm=e^{-a^2/2}(e^{az}\pm e^{-az})\) one has the pointwise bound
\[
 \big||G_+(z)|-|G_-(z)|\big|\le2 e^{-a^2/2-a|\Re z|}\le2 e^{-a^2/2}.
\]
For \(Z=m+b\) or \(m-b\) under independent \(\Gamma_1(m),\Gamma_s(b)\), the marginal is \(\Gamma_{1+s}\), so
\[
 \mathbb E |G_\pm(Z)|\le2\exp[-a^2/2+a^2(1+s)/4]\le2
\]
uniformly. Use \(|ab-cd|\le |a-c||b|+|c||b-d|\) for the nonnegative pair moduli. This gives an \(O(e^{-a^2/2})\) bound on the TV difference of their pair-midpoint integrals, uniformly in \(s\), before subtracting the ordinary Husimi squares. The normalized coefficients have difference \(O(e^{-2a^2})\); unnormalized pair-integral masses are uniformly bounded since \(\int |G_\pm(m+b)G_\pm(m-b)|\) is increasing in \(s\) by the holomorphic submean property, and at \(s=1\) is at most 4. The ordinary Husimi difference was already bounded in §2. Therefore
\[
 \sup_{0\le s\le1}\|D_{F_a^+,s}-D_{F_a^-,s}\|_{\rm TV}=O(e^{-a^2/2}).
\]
Giving a map this entire positive measure trajectory as well as both positive final inputs leaves the strictly positive required separation in §3. These assertions do not concern the derivatives of the trajectory with arbitrary singular weights, nor the full unsmoothed two-endpoint signed phase information. In particular the actually signed heat channel is not being identified with this positive trajectory.
