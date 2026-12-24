# Nodal derivative near coherent states: nonvanishing residual variance

Independent working proof, 2026-12-23. This is NOT the all-state F19 inequality.

Use z=√2(r_x+i r_y), dλ=d²z/(2π), A_F=e^{−|z|²/2}|F|, H=∫A_F dλ, T=H², M=||f||². Set ν=A_F dλ/H. The nodal flux is N=−(1/4)∫sgn(W_f) ∆_r W_f d²r, NOT ordinary negative mass. The denominator is D=T(Var_ν z−2)=T Var_ν(F'/F). The latter follows from Gaussian integration by parts and ∆log A_F=−2 away zeros. State the results for regular states with finite U below (in particular all polynomials); extension follows wherever the flux identity is justified. Gaussian/vacuum F=1, W=e^{−|r|²}/π.

**Proposition.** If ||f_j||=1, f_j tends strongly to vacuum after displacement and phase, H(f_j)→1 and liminf D(f_j)>0, then limsup N(f_j)/D(f_j)≤2/π. The same includes D_j→∞. No Fock cutoff, no Pearson assumption; the hypothesis liminf D>0 is essential to this proof, not an assertion that the complementary regime violates the result.

Write f=c|0>+h, c nonnegative→1. Put L=∫A_h, U=∫|z|²A_h. Local uniform convergence of h to zero follows from Hilbert convergence, weighted by the reproducing kernel on compact sets. The absolute defect |A_f−c A_0−A_h|≤2min(c A_0,A_h) has integral o(1) even after weighting by (1+|z|²), by dominated convergence. Thus H→1 gives L→0, ∫|z|²A_f=2c+U+o(1), and |∫z A_f|≤√(LU)+o(1). Consequently D=H∫|z|²A_f−|∫z A_f|²−2H²=U+o(1+U).

Write σ=sgn(W_f) and decompose the signed linear functional −∫σ∆/4 on W_f=c²W_0+2c Re W_{h,0}+W_h. σ→1 pointwise because W_f→W_0 locally uniformly (indeed globally absolutely uniformly, Wigner is an expectation of displaced parity). The vacuum contribution tends to zero by dominated convergence. The |W_h| term here means its signed Laplacian integral, not derivative of |W_h|: its absolute value is at most 2LU+2L². Indeed the paired coherent insertion formula (SIGNED_SEPARATION_HEAT_AND_WARD.md) has multiplier 2H(h)²(|z−y|²/2−1) and phase bounded by 1. Two iid samples from A_h/L satisfy E|z−y|²≤2U/L.

For the mixed term W_{h,0}=e^{−|z|²/2}h(z)/π, exact differentiation gives c∫σ e^{−|z|²/2}Re[(2−|z|²)h+2zh']dλ. Write θ=arg h and R=|z|. Replacing this integrand by cσ R² A_h cosθ costs ≤2cL+2c√(2LU), since the holomorphic Cauchy-Riemann equations give |zh'/h−R²|=R|∇log A_h| and ∫ A_h |∇log A_h|² dλ=2L. The latter follows by integrating ∆A_h=A_h(|∇log A_h|²−2) off the zeros; near a zero of order k, A_h=O(ρ^k) and the boundary flux O(ρ^k) vanishes. At infinity integrate with increasing smooth cutoffs; ∫ A_h|∆cutoff|→0. h identically zero needs no estimate.

The high-radius modulus/phase equidistribution used here is weighted, not a random-phase assumption. For each nonzero integer k, ∂_arg(z) θ=R²+R∂_R log A_h. Integrating ∂_arg(z)[A_h e^{ikθ}] around each circle yields
|∫R² A_h e^{ikθ} dλ| ≤(1+1/|k|)√(2LU).
Circles containing zeros can be omitted as a set of radial measure zero; terms integrable by Fisher and U. The absolutely convergent Fourier series of |cosθ| therefore yields ∫R²A_h |cosθ|dλ≤(2/π)U+C√(LU). Combining gives
N ≤ c(2/π)U+O(L+√(LU)+LU+L²)+o(1)=(2/π)U+o(1+U).
The lower bound on D and D=U+o(1+U) now give the asserted ratio. Computational cost: no simulation or numerical optimization.