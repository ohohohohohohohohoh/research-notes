# Rank-one beam-splitter slices: an exact obstruction to pointwise sharp-gain arguments

F19 working note, 23 December 2026. This settles a proposed intermediate inequality negatively; it neither proves nor refutes F19.

## Bargmann conventions and a valid parity gain
Use complex Bargmann coordinates z=(x−ip)/√2, with H(F)=∫ |F(z)| e^{−|z|²/2}d²z/(2π) and ||F||²=∫ |F(z)|²e^{−|z|²}d²z/π. If F(z)=∑c_n z^n/√(n!), the squared norm is ∑|c_n|². Let dγ=e^{−|z|²/2}d²z/(2π). The question is about the diagonal Wigner L¹ norm, but after a balanced beam splitter on f⊗f, conditioning the sum mode at coherent label u leaves a fixed scalar times the relative-mode Bargmann function η_u(v)=f((u+v)/√2)f((u−v)/√2), an even function.

For any entire finite-norm F of definite parity, one has the exact estimate
  H(F)² ≥ 2||F||² − ∑ 2^{-n}|c_n|².
Proof. The complex orthogonal coordinate change in H(F)² gives the expectation of |F((u+v)/√2)F((u−v)/√2)| under dγ(u)dγ(v). For a definite-parity F this is symmetric in u,v. Restrict to |v|≤|u| and double. The circular submean inequality in v bounds the integral over this disk by (1−e^{−|u|²/2})|F(u/√2)|². Changing u=√2z and integrating the angular Fourier coefficients gives the claimed bound. This is stronger than H≥||F|| unless only the vacuum is occupied. It is not the target Wigner inequality.

## A tempting stronger repair is false
Even after imposing <0|F>=0, one cannot assert H(F)≥√2||F||. This also rules out the interpolation H(F)≥√2||F||−(√2−1)|F(0)|, universally or on all relative slices of pure input.

Fix t>0, b=t/2, s=2π/t, let h(z)=sinh(bz), F(z)=cosh(tz)−1=2h(z)², and G(z)=h(z) z(z²−t²)/(z²+s²). The apparent singularities at z=±is are removable. F,G are even, of exponential type with at most polynomial prefactor, vanish at 0, and lie in the finite H and Fock norm spaces. For X,Y independent N(0,1), |F(X+iY)|=cosh(tX)−cos(tY). Thus H(F)=e^{t²/2}−e^{−t²/2}. Expanding its even Taylor series or using coherent evaluation, ||F||²=cosh(t²)−1, so H(F)=√2||F|| exactly for every t. In Fock inner product ⟨F,G⟩=(G(t)+G(−t))/2−G(0)=0.

Differentiating the H norm with respect to real ε at zero is legitimate by dominance by |G| and since F has a discrete zero set. The integrand for dH(F+εG)/dε is the real part of [conjugate(h(z)) times z(z²−t²)/(z²+s²)]. The following identity evaluates it exactly:
  ∫ e^{a z̄}/(z−z₀) dγ(z) = [1−e^{−|z₀|²/2+a z̄₀}]/[2a−z₀]
for real a and the nonreal z₀ used here. Indeed differentiate e^{−|z|²/2+a z̄}/(z−z₀) in the distributional ∂_{z̄} sense, using ∂_{z̄}(1/(z−z₀))=πδ_{z₀}. Gaussian tails kill the boundary term (equivalently integrate over a punctured disk then take its inner radius to zero). ∫e^{a z̄}dγ=1. This gives (2a−z₀)I−1+e^{−|z₀|²/2+a z̄₀}=0.

Use z(z²−t²)/(z²+s²)=z−(t²+s²)z/(z²+s²), and the latter rational factor is half the sum of 1/(z−is) and 1/(z+is). For a=±t/2 and either pole, e^{a z̄₀}=−1. Hence integration of the latter rational factor against e^{a z̄}dγ equals (1+e^{−s²/2})(2a)/[(2a)²+s²]. The z term integrates to 2a. Taking half the difference of the values for a=±t/2 yields
  dH(F+εG)/dε at zero = −t e^{−s²/2}=−t exp(−2π²/t²)<0.
In contrast d||F+εG||/dε vanishes by the displayed orthogonality. Therefore H(F+εG)<√2||F+εG|| for all sufficiently small positive ε. No quadrature or high-precision numerical estimate is needed.

## Physical realization of strict failure
For a fixed such ε, the strict inequality survives even Taylor truncation to some sufficiently large degree. One justification: |F(z)+εG(z)|≤C(1+|z|)e^{C|z|} (outside a fixed disk the rational prefactor is O(1+|z|); inside use removability). The Cauchy coefficient estimate with radius n/C yields superexponential decay of Fock coefficients in n, giving convergence both in Fock norm and in H, using H(z^n/√n!)=O((n+1)^{1/4}). Denote the resulting nonzero even polynomial by P; P(0)=0. Every such polynomial is a constant times p(v/√2)p(−v/√2): write P(v)=c v^{2d}∏(v²−α_j²), take p(w)=w^d∏(w−α_j/√2), and absorb the nonzero scalar. The normalized Fock state p as input to both ports of the balanced beam splitter therefore has η_0 proportional to P. η_0 is nonzero even though its vacuum amplitude is zero. For this genuine rank-one input the putative interpolated bound fails at u=0 and on a neighborhood of u=0, because these finitely many polynomial coefficients and the three norms/evaluations vary continuously with u. A single conditioning point by itself would not have sufficed for an integrated obstruction. This result rules out a proof assigning that pointwise gain to all physical slices; it is still not an obstruction to other integrated bounds, and the strict loss near those labels may be offset by smoothing or by gains at other labels. No claim of external review or priority.

Relevant primary sources: Gagatsos, https://arxiv.org/html/2611.30969v1 ; Nistal, https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex ; question and status https://openquantumproblems.com/p/F19 .