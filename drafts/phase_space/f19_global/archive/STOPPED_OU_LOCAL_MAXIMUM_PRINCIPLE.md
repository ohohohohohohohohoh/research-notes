# Localized OU maximum principle in the strong H path topology

This is a sufficient test for S=1, not a verification of its middle-regime hypothesis. It complements TERMINAL_OU_GAIN_TO_GAP_BOOTSTRAP.md. The key point is that one needs no inequality on deeply subcritical states, and no exponential moment at the terminal putative maximizing state.

Use the probability measure Γ_t on the complex plane with density exp(−|a|²/t)/(πt), and its Markov heat kernel P_t (generator Δ_a/4). Define q(a,s;z)=F(a+√s z) and U(a,s)=J(q)−S H(q)². For any polynomial and 0<s<t≤1, the scale identities, applied from shifted center a and rescaled terminal scale t, give the exact mild equation
     
    U(a,t)=P_{t−s} U(·,s)(a)
           + ∫_s^t P_{t−u}[(N(q(·,u))−S D(q(·,u)))/(2u)](a)du.

For t<1, an F of finite H has pointwise bound |F(z)|≤||f||₂ exp(|z|²/2). The dilates q(a,t) therefore have strict Gaussian margin uniformly on compact subsets of (a,t), as do their derivatives with polynomial weights. Approximate by angular Fejér polynomials, using this margin and the bilinear Wigner/differentiated coherent-pair bounds to pass to the local parabolic distributional equation (∂s−Δ_a/4)U=(N−SD)/(2s). Weighted second-moment convergence ensures N is continuous: the signed-Laplacian insertions converge in L¹, W uniformly, and ΔW=0 a.e. on W=0 by the W^{2,1} zero-level property.

Let B_t, 0≤t≤1, be planar Brownian motion from zero with marginal Γ_t. Along q_t=q(B_t,1−t), T(q_t)=H(q_t)² is a nonnegative supermartingale. Indeed, the forward conditional average of T at a smaller scale equals the increasing A(·) in the scale identity at the current state; equivalently it follows directly from subharmonicity of b↦|F(m+b)F(m−b)| integrated at growing Gaussian scale. Thus also for polynomial approximations F_k,
     
    P{sup_{t rational} H(q_t^F−q_t^{F_k})>δ} ≤ H(F−F_k)²/δ².

The finite-dimensional paths are continuous and H-polynomials are dense. Choose a subsequence with summable RHS for δ_k↓0, yielding a continuous H-valued path on the closed unit interval. Its t=0 endpoint is F; t=1 is the constant F(B_1), nonzero almost surely since an entire nonzero F has only discrete zeros. The actual intermediate q_t's are identified by locally uniform holomorphic convergence. J is H-continuous by the bilinear bound, so the ratios have continuous paths as well. This removes the need for holomorphic translations F(a+z) to belong to H for a nonzero deterministic a at the terminal unsmoothed scale.

Suppose S>1 is attained, and there exist 0<ε<S−1 and finite K≥0 such that
     
    N(q)−S D(q) ≤ K [S T(q)−J(q)]    whenever J(q)/T(q)>S−ε.

It is sufficient that the inequality hold on the descendants before their first exit from this band, with bounded K on stopping cylinders. Along the reversed heat path u=1−t, e^{-A(t)} or its equivalent inverse weighting is chosen as follows: set G_t=J(q_t)−S T(q_t)≤0. Its drift is −(N−SD)/(2u), hence at least K G_t/(2u). Therefore exp(−∫₀ᵗ K/[2(1−v)]dv) G_t is locally submartingale up to exit. On every compact stopping cylinder this follows also by the positive heat-kernel comparison principle for continuous distributional solutions with continuous source; no Itô formula for a singular nodal set is required. To start at t=0, apply from t=δ>0 and let δ↓0: continuity provides G_δ→0 a.s.; expectations are uniformly integrable near 0, since T(q_δ) is uniformly L¹-approximable by T of polynomial paths by the L² contraction on H norms, and J≤S T. One may additionally stop before H is large or s near zero, then exhaust the domain.

A nonpositive local submartingale started at its maximum zero remains zero until stopping: after bounded localization, initial and final expectation bound it on both sides by zero. But a.s. that path must exit before t=1, because it ends at a nonzero coherent constant of ratio 1. At the first exit G=−ε T<0, a contradiction. Thus the displayed near-max condition suffices. Neither this argument nor a mere compactness theorem establishes that local finite-loss inequality at hypothetical intermediate maxima.