# Endpoint nodal flux as a signed separation moment of two Husimi samples
Exact physical single-mode reduction, not a proof of the sign of the joint comparison.

Let γ_c be circular complex Gaussian probability of variance c, and let F be a Bargmann polynomial with mass M=∫|F|²γ_1. Put H=∫|F|γ_2, T=H², ν=|F|γ_2/H, and s(α)=sgn W_f(√2(Re α,Im α)), choosing anything at zeros. Take iid z,y~ν, α=(z+y)/2, β=(z−y)/2, ℓ=|z−y|², and
 φ=arg F(z)−arg F(y)+2 Im(α conjugate(β)).
With D=T Var_ν(F'/F) and N=−(1/4)∫sgn(W_f)∆W_f dr (half the regular nodal flux), the exact formula is
 J/T=2 E[s(α) cos φ],    N/T=E[(ℓ−2)s(α)cos φ],    D/T=Eℓ/2−2.
The sharper sufficient derivative inequality N≤D would thus control a signed coherent phase by pair separation, not by either distribution alone. In terms of R=J/T this condition is equivalently
 Cov(ℓ,s(α)cos φ) ≤ (1−R) Eℓ/2 + R−2.
For a coherent state R=1 and the covariance equals −1, giving equality. A common displacement leaves the centered measures/correlation formulas unchanged.

Proof. Set w(α)=π W_f(√2(Re α,Im α)). The displaced parity coherent resolution gives
 w(α)=∫γ_1(dβ) e^(−|α|²+αβ̄−ᾱβ) F(α+β) conjugate(F(α−β)).
This can also be verified on coherent-exponential generators F(z)=exp(a z) with independent test variables after polarization, then by differentiation. With full flat α,β Gaussian-phase factor K=exp(−|α|²−|β|²+αβ̄−ᾱβ), differentiation under the integral and integration by parts transfers ∂α on the analytic product to ∂β; ∂ᾱ to −∂β̄. Consequently derivatives of the integrated kernel are (∂α−∂β)K=2β̄ K and (∂ᾱ+∂β̄)(2β̄K)=(2−4|β|²)K. Since physical ∆_r=2∂α∂ᾱ, its multiplier for −∆_r/4 is 2|β|²−1. Change variables z=α+β,y=α−β under γ_1(da)γ_1(db) to iid γ_2. Finally dr/π=2d²α/π; insertion of s gives the first two identities with stated factors. For D, integrate by parts ∆|F|=|F'|²/|F|, ∆γ_2=(|z|²−2)γ_2, 2∂_z |F|=(F'/F)|F|. Thus Var_ν(F'/F)=Var_ν(z)−2=Eℓ/2−2.

Further exact rank-one marginal check: for every fixed β (before inserting s),
 ∫γ_1(dα) e^(αβ̄−ᾱβ) F(α+β)conjugate(F(α−β))=M e^(−|β|²).
Proof on generators exp(uz+v z̄): the α integral is exp[(u+β̄)(v−β)+uβ−vβ̄]=exp(uv−|β|²). Thus if σ=1 the separation-weighted integral vanishes after multiplication by 2|β|²−1, as preservation of total Wigner mass demands. Taking σ=sgn W breaks the exact Gaussian separation law and is precisely the obstacle. The elementary pointwise or unconditional estimates replacing σcosφ by its modulus lose the coherent value and do not prove the needed anticorrelation.