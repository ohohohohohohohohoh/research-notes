# Exact off-contact flux from ratios of legitimate dilations and coherent tilts

Use the lab conventions and tilt MGF formula in GAUSSIAN_TILT_LAPLACE_ORDER_AND_PURITY_VOLUME.md. This is an exact diagnostic, not a new upper bound on N/D.

Displace a nonzero input f so that Eν z=0; this is harmless for H, J, T, N and D. Let R=J/T. Two actual state perturbations are F(z)→F(exp(Λ)z) for Λ real and F(z)→exp(ηz)F(z) for η in the real two-dimensional tilt plane; all derivatives are evaluated at Λ=0,η=0. These preserve any finite stellar-rank bound. Then
  N(f)−R D(f) = T(f)[ ∂_Λ R − (1/2) Δ_η R ].
Here the derivatives are of the ratios of the two genuine perturbed input states, not of an abstract signed operator.

Check: write I=Mσ(af,af), A=Mσ(Nop f,f) with Nop=z∂z, and mν=Eν|z|², mω=Eω|z|². Gaussian integration by parts and the Wigner differential identities give A=J(mω/2−1)−I and N=A−I, hence N/J=2A/J−mω/2+1. In this last relation N=A−I uses Re A; A is real as the integrated angular derivative of |S| vanishes. Moreover D/T=mν−2 when centered. The dilation derivative is ∂_Λ logR=2A/J−2(mν−2). Differentiating the exact tilt identity and using Eν z=0 gives (Δ_η R)/R=2+mω−2mν, with no assumption on Eω z because ΔR includes the squared log-gradient. Substituting proves the formula. For the noncentered log formulation an additional drift involving the Husimi mean must not be dropped.

It follows for any proposed S, including the actual finite-rank supremum, that the instantaneous excess is exactly
 X=N−S D = T[ ∂_Λ R−Δ_η R/2 ]−(S−R)D.
At an optimizer the dilation derivative vanishes and the tilt Hessian is negative semidefinite. Thus enforcing the finite-loss inequality at contact requires vanishing of the entire 2x2 tilt Hess (not merely a sign on its trace). This amounts to the covariance equality Cov(ω)+I=2Cov(ν). The actual available maximum principle only gives the opposite one-sided curvature sign. Without additional physical information a strict local maximum in those two directions saves no defect.

Finally let g_(a,s)(z)=F(a+sqrt(s) z). Weyl displacement (D_ηG)(z)=exp(ηz−|η|²/2)G(z−conjη) shows e^(ηz)g_(a,s) has exactly the same J/T as g_(a+sqrt(s)conjη,s). Thus searching linear Gaussian tilts of descendants does not produce independent comparison states beyond varying the center on the same OU slice.

Actual numbers at a supercritical contact, assuming separate established flux threshold n=D/T<1050: K=sqrt(9·1051/8)=34.3856801590, J/M<K, T/M<K/S, so the weighted descendant mean ensures a sup strictly larger than S+(S−1)/(K/S−1). For S=1.01,1.05,1.10,1.119172 this threshold is respectively 1.0103026, 1.0515748, 1.1033047, 1.1231812. These are conditional thresholds for falsifying a hypothesized S, not measurements of S or universal caps on T.