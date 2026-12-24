# Signed phase Laplace transform and stationary creation-direction Ward identity
Continuation of NODAL_FLUX_PAIR_SEPARATION_COVARIANCE.md. These exact identities do not settle the remaining sign.

Keep z,y~ν independent, α=(z+y)/2, β=(z−y)/2, ℓ=|z−y|², ω=Im(conj(z)y), φ=arg F(z)−arg F(y)+ω. For any real bounded midpoint mask b and any 0≤t<1/4, p=2t/(1−4t), exactly
  ∫ b(r/√2) (e^{t∆_r}W_f)(r) dr = 2T(1+2p) E[ b(α) e^(−pℓ) cosφ ].
One proof uses coherent exponential generators. In the flat Gaussian-phase integral for w=πW of the companion note, the transformed Laplacian on scalar extra weight g(β) is
  2[(2−4|β|²)g+2β g_β+2β̄ g_β̄−g_{ββ̄}].
For g(t)=A(t)exp(−B(t)|β|²), Laplacian evolution gives A'/A=4+2B, B'=2(B+2)², hence A=(1−4t)^−1, B=8t/(1−4t). For polynomials the formula alternatively follows termwise from the heat kernel on coherent exponential generators without using backward heat uniqueness. Thus physical ordinary heat blur is genuine exponential damping of pair separation even though the endpoint law is signed. At b=sgn W, monotone L¹ contraction yields E[b cosφ·e^(−pℓ)]≤E[b cosφ]/(1+2p), whose first derivative only recovers N≥0, not the required upper bound.

At a genuine global pure maximizer of R=J/T about the score center (Eν z=0) at which the two-sided dilation below is allowed, transport the maximizing sign b along the dilation F(z)↦F(sz). Taking v=(s^−2−1)/2, the fixed transported-sign quotient becomes
 2 E[b e^(−v(|z|²+|y|²)) cos(φ+2vω)]/(E e^(−v|z|²))².
Whenever negative v is not admissible, the same first variation follows from Euler stationarity in the direction zF' if that direction and the differentiated integrals are admissible; no Gaussian moment of a general maximizer is inferred from exponential spatial tails. Differentiating at 0 gives, with C=b cosφ,
 E[(|z|²+|y|²)C+2ω b sinφ] =2 E C · E|z|².
Since ℓ=|z|²+|y|²−2Re(conj(z)y), this says
 Cov(ℓ,C)=−2 Re E[b e^{iφ} z conj(y)].
The integral 2T Re E[b e^{iφ} z conj(y)] is exactly ∫ b W_{a†f}. Combining with D/T=Eℓ/2−2 gives the equivalent Ward form
 N−R D = J−∫ b W_{a†f}.
Hence N< R D at such a maximizer would demand that its raised state carry more signed mass against the original sign than f itself. Nothing here proves that inequality (or N≤SD globally). The stationary identity is a consistency relation with variational oscillator/Bopp identities, not an extra independent inequality.