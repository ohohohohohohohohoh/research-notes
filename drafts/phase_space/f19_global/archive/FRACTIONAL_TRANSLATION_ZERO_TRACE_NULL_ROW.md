# Fractional transportation of the zero-trace signed null row

This concerns only the X=N−S D=0 branch of a centered actual ambient F19 maximizer. The strict X>0 alternative is not excluded. Extends the weighted-Hessian-domain result ZERO_TRACE_CONTACT_SIGNED_OPERATOR_NULL_ROW.md.

Use γ=e^{−|z|²/2}d²z/(2π), H=∫|F|γ, T=H², J=∫|W|, σ=sign W. Center using a physical displacement so that ∫ z |F|γ=0. For a small complex number a write F_a(z)=F(z+a), G_a(z)=G(z+a). For any test g with sufficiently small linear exponential moments of |G|, |S_{G,F}|γ and |G|^{1+q}/|F|^q γ for a fixed 0<q≤1, use the real-analytic Laplace transforms
\[
 h_a=e^{-|a|²/2}\int e^{\mathrm{Re}(\bar az)} |F|d\gamma,\quad
 l_a=e^{-|a|²/2}\int e^{\mathrm{Re}(\bar az)}G\,\bar F/|F|\,d\gamma,
\quad m_a=e^{-|a|²/2}\int e^{\mathrm{Re}(\bar az)}\sigma S_{G,F}d\gamma .
\]
These are exactly the common-translation H, phase functional and signed cross-Wigner samples. Coherent exponential-moment estimates and the paired Gaussian representation imply the requisite cross moments whenever both states have (smaller) exponential H moment, by weighted coherent-synthesis or Gaussian kernel. Set r_a(g)=S h_a l_a−m_a. In particular r_0(g)=0 by Euler.

The pure translation gap e(a)=S T(F_a)−J(F_a) is real analytic near zero: h_a is as above and J(F_a)=exp(−|a|²/2)∫exp(Re(bar a z)) |S_{F,F}|dγ. It is nonnegative and e(0)=0. The covariance/translation contact identity in the zero-trace note gives trace Hess e(0)=0 when X=0, so its positive-semidefinite real Hessian vanishes. The cubic Taylor polynomial is odd and must vanish too, hence e(a)=O(|a|⁴). This can also be verified by differentiation of these two scalar Laplace transforms, with the zero-trace equality in the same laboratory units.

For u complex, |u|≤1, Taylor upper support for the H norm and frozen lower support for J give uniformly for small a
\[
 0\le S T(F_a+uG_a)-J(F_a+uG_a)
 \le e(a)+2\mathrm{Re}(u r_a(g))+C_g |u|^{1+q}.
\]
For H, the pointwise one-sided remainder is bounded by C|uG|^{1+q}/|F|^q (and squaring adds O(|u|²)); for J bound below by its frozen-sign pairing minus |u|²J(G_a). All constants are uniform by the exponential budget assumptions and covariance under ordinary translations. Choose u with phase opposing r_a and size comparable to e(a)^{1/(1+q)} (if e(a)=0 use |u|→0). Then |r_a(g)|≤C'_g e(a)^{q/(1+q)}. Consequently q>1/3 implies r_a(g)=o(|a|), so both first derivatives vanish. This argument uses no quadratic integrability of G²/|F| nor any derivative of the sign mask.

Derivatives of the displayed Laplace expressions, with centering of h, show that for both real coordinates x,y one has ∫x σ S_{G,F}dγ=SH∫xG bar F/|F| dγ and its y analogue. Their complex linear combination gives the same with z. The ambient Euler identity applied to zG, together with S_{zG,F}=zS_{G,F}−S_{G,F′}, now gives
\[
                      \int \sigma S_{G,F'}d\gamma=0 .
\]
For the derivative tests G=pF^{(k)} with p any polynomial, the fractional score theorem in FRACTIONAL_SCORE_ELIMINATES_ALL_SINGULAR_SIGN_CHANGING_NODES.md gives q<2/k with exponential budget. A q>1/3 is therefore available for k=0,1,...,5. Likewise G=pF/∏(z-b_i)^{a_i}, a finite root selection with a_i≤m_i and q<(m_i+2)/a_i−1 for each factor, has this budget by the local power |z-b_i|^{m_i−a_i(1+q)} and ordinary tails. In particular simultaneous complete deletion a_i=m_i is allowed for any finite selection of roots each with multiplicity at most five; choose 1/3<q<min_i(2/m_i,1). These restrictions concern the selected factors; other zeros of F create no singularity in that test.

For an absolute genus-zero canonical product with every star multiplicity ≤5, including a possible linear exponential factor, delete all roots in successively larger finite disks, normalizing each factor as in the canonical product. The normalized remainders converge in exponential H with all fixed polynomial weights to the zero-free exponential factor: each tail product is bounded by exp(|z|Σ_tail m_i/|b_i|), and converges to one locally uniformly. Thus the signed null row holds on all polynomial multiples of that zero-free exponential, and then on every finite-H test by H-density. The latter follows from Gaussian displacement of polynomial density and the bilinear Wigner bound for a finite-H F′. In particular the weak operator-null condition can be read without any assumption that Weyl quantization of an arbitrary L∞ symbol is a bounded Hilbert-space operator.

This is a necessary signed-cancellation condition, not a proof that a zero-trace optimizer with unbounded negative support cannot exist or that S=1.
