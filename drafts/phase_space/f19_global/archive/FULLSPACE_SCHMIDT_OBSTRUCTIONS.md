# F19: two exact obstructions for entanglement-only bounds

Private 23 December 2026. Neither construction below is a counterexample to the Wigner–Husimi conjecture. Both restrict attempts to prove it using only unweighted Schmidt spectral summaries of the balanced two-copy state. J=||W_f||₁, T=H(f)². For normalized f let L(f)=||M||_* =Tr√ρ_- where M is the Schmidt coefficient matrix of B(f⊗f) and ρ_- is its relative-mode reduced density.

## 1. Fixed finite Husimi area but coalescing purity does not control negativity

Given fixed c>0 choose f_n=(|0>+t_n|n>)/√(1+t_n²), t_n=c/H_n, H_n=2^{n/2}Γ(1+n/2)/√(n!), H_n²∼√(πn/2). Thus f_n→vacuum in trace distance, the two-copy output and its reduced state converge likewise, and 1−Trρ_-²→0, λmax→1. Yet
   T(f_n)→(1+c)²,
   J(f_n)=1+4c/π+c² J(|n>)/H_n²+o(1).
In particular J−1 is bounded below asymptotically by 4c/π, not by any function of the purity defect vanishing at zero, even along a sequence whose limiting T is finite and explicit. This illustrates why positivity of a small two-copy entanglement bound does not pay for all negativity.

Proof. The Husimi amplitude of |n> has radial L¹ law proportional to exp(−|α|²/2)|α|^n times area. Under this law |α|²/2 is Gamma(n/2+1,1), hence escapes every disk of radius n^{1/8}. Multiplying by t_n, its H norm is c. The vacuum amplitude stays in that disk with mass→1. The triangle and reverse triangle inequalities on the two regions prove H→1+c.

In physical (x,p), W₀ₙ has normalized modulus with r² Gamma(n/2+1,1) and phase nθ up to a constant. Its full complex L¹ norm is H_n by the known one-coherent-input cross identity (direct factorial/Gaussian integration). Its real part integrates to exactly (2/π)H_n. Set the vacuum disk r≤n^{1/8} and cross annulus |r−√(n/2)|≤n^{1/8}. Gamma concentration (Chebyshev for the squared radius is sufficient) leaves negligible normalized cross mass outside the annulus. The two regions are asymptotically disjoint. Meanwhile the mass of t_n² |W_n| on their union vanishes: the area is O(n^{5/8}), Moyal gives ||W_n||₂=1/√(2π), and t_n²=O(n^{-1/2}). Thus the three Wigner summands asymptotically add their individual L¹ masses, yielding the formula by direct expansion. The Gaussian-held term remains bounded after scaling, e.g. by the known diagonal Fock inequality J_n≤H_n². No n-asymptotic formula for J_n is needed for the stated lower bound.

## 2. Nuclear Schmidt norm can EXCEED T even with identical inputs

The universal intermediate inequality Tr√ρ_-≤T is false. Construct eight normalized centered pure squeezed Gaussian states g_i, i=0,...,7, with common magnitude s=atanh(99/100) and physical principal axes θ_i=πi/8. Take real displacement labels z_i=4^i on a single quadrature, and f_R proportional to Σ_i D(Rz_i)g_i/√8. As R→∞ its normalization tends to 1 by asymptotic orthogonality of translations. In H the displaced Gaussian packets separate in L¹, so T(f_R)→8 cosh s.

Write Ψ_ij=B(g_i⊗g_j). The singular trace norm of this normalized two-mode pure Gaussian is L_ij=e^{r_ij}, where
   cosh(2r_ij)=√(1+[sinh(2s)sin(θ_i−θ_j)]²).
Indeed the center-mode covariance of the two independent Gaussians is (V_i+V_j)/2; its one-mode symplectic eigenvalue is one half of the displayed square root (vacuum variance 1/2). A pure two-mode Gaussian with symplectic eigenvalue cosh(2r)/2 has geometric Schmidt amplitudes sech r·(tanh r)^k and their sum is e^r. This also follows by diagonalizing the thermal reduced Gaussian. Cauchy/ordinary covariance formulas give, already at finite s,
   L_ij/cosh s ≥ 2√(tanh s)√|sin(θ_i−θ_j)|,
because e^{2r}=√(1+B²)+B≥2B, B=sinh(2s)|sin(θ_i−θ_j)|.

In B(f_R⊗f_R), the (i,j) term is displaced in the center plane by R(z_i+z_j)/√2 and in the relative plane by R(z_i−z_j)/√2. Different unordered sums, including the double values 2z_i, are distinct by base-4 expansion; all signed nonzero differences are distinct (for a positive difference use the exact power of 4 dividing it). Swapping i,j leaves the left Schmidt vectors identical and applies relative parity to the right vectors: Ψ_ji=(I⊗Π)Ψ_ij. The two opposite displaced relative packets become orthogonal, so the singular values of the sum in each unordered off-diagonal block tend to √2 times those of Ψ_ij. Other unordered blocks are asymptotically orthogonal in both left and right packet labels, and all diagonal terms have the relative displacement label zero, so they may be omitted in a trace-norm lower bound. It follows that
   liminf_{R→∞} L(f_R)/T(f_R) ≥ (√2/64) Σ_{i<j} L_ij/cosh s
      ≥ √(2 tanh s) (1/8) Σ_{k=0}^7 √sin(πk/8) >1.
For the last inequality use √sin(π/8)>.61, √sin(π/4)>.84, √sin(3π/8)>.96, all immediate from half-angle algebra, and tanh s=.99. The average exceeds .7275, whose square times 1.98 exceeds 1. By the strict limit bound, some finite R gives a strict counterexample to the **spectral comparison**, not to F19.

Finite-block justification. For fixed s, all eight-by-eight Gaussian component states have summable singular values. Truncate each at the same finite Schmidt index K, choosing the swapped decomposition by applying parity. At any two distinct displacement labels the inner products of each of the finitely many fixed translate vectors go to zero. For each label collect its finite-dimensional span and choose an orthonormal basis; their concatenated Gram matrices tend to the identity across labels. Thus the singular norm of the finite sum converges to that of the direct label-block matrix (pre/post multiplication by Gram square roots). In this limit, discard the diagonal relative label 0 by orthogonal projection; each unordered pair then lives on a distinct block row and two distinct block columns. Because the two left singular decompositions coincide and the right vectors are orthogonal across the paired columns, the block has singular values √2 s_k. The finite truncation error in nuclear norm is bounded by the sum of the individual Gaussian Schmidt tails, uniformly in R, and tends to zero as K→∞. This proves the assertion without exchanging an infinite trace with a weak operator limit or assuming a literal spatial cut-off yields a projection in Fock space.

Further perspective: the *other* proposed bound J≤L already fails for a single photon, J=4e^{-1/2}−1>√2=L. Thus the naive two-sided chain J≤L≤T fails independently at both ends. These obstructions do not exclude a successful criterion employing the Schmidt vectors, their phase-space areas, and their relative alignment, or an integrated phase-sensitive identity.

## Inputs

- F19 statement https://arxiv.org/abs/2611.30969 and known diagonal result https://research.shunyaekam.com/papers/phase-invariant-wigner.pdf .
- Balanced beam-splitter Gaussian marginals, Moyal orthogonality and singular values of a pure two-mode squeezed Gaussian are standard; the packet construction and resulting failed comparison are derived above. No public posting or claim of priority.
