# A frozen-sign lower support gives the unconditional terminal exponent two

This is an optimizer-specific improvement of the auxiliary OU gain-to-gap threshold from 3/2 to 2. It does not give the missing upper bound on the derivative gain or show S=1. Its short proof does not use nodal regularity or even sublevel estimates.

**Input.** Use the exact identities of OU_DESCENDANT_LOSS_CHANNEL_AND_FULLSPACE_TERMINAL.md for a hypothetical attained S>1 maximizer, centered if necessary. Let g_(a,s)(z)=F(a+sqrt(s)z), a distributed as the centered complex Gaussian of variance 1−s. Put E(g)=S T(g)−J(g), X(g)=N(g)−S D(g), w=W_f, and
  B(s)=E_a E(g_(a,s))=S A(s)−||exp(τ_s ∆)w||₁,
  A(s)=(T/s) E exp[−(s^−1−1)d],   d=|U−V|²/4, U,V independent ν,
  τ_s=(1−s)/[4(1+s)],   B′(s)=−E_a X(g_(a,s))/(2s).
The established rigidity gives B(s)>0 for s<1. Actual optimizer localization gives ∆^k w∈L¹ and E[d^k]<∞ for any fixed integer k. Write t=1−s. We have A(1−t)=T−tD/2+O(t²), since E[d]=1+D/(2T). At contact X(f)≥0; when X(f)>0 the previous central-descendant argument already makes the terminal normalized gain unbounded.

**The zero-trace branch.** Freeze σ=sgn w, regardless of the shapes or movements of its nodal curves. The heat semigroup is L¹ contractive, so the Taylor formula with integral remainder gives
  ||exp(τ ∆)w−w−τ ∆w||₁≤τ²||∆²w||₁/2.
Because the norm dominates the fixed support functional,
  ||exp(τ ∆)w||₁≥∫σ exp(τ ∆)w ≥ J−4τ N−τ²||∆² w||₁/2.
Since τ_s=t/8+O(t²) and J=ST, it follows that
  0<B(1−t)≤ (N−SD)t/2+O_f(t²).
At X(f)=0 the right side is O_f(t²) with no logarithmic loss. Positive contributions from crossing zeros could only increase the subtracted norm; two-sided control of N(exp(τ∆)w) is unnecessary.

It follows under either branch that
  limsup_{s→1−} esssup_a [(1−s) X(g_(a,s))]/[2s E(g_(a,s))] ≥ 2,
with the same convention at zero-deficit descendants as the predecessor; when X(f)>0 the limsup is infinite. Indeed an eventual upper coefficient β<2 would give d/dt log B(1−t)≤β/t a.e., so B(1−t)≥c t^β, contradictory. Thus to rule out a supercritical maximum it suffices to prove an upper gain coefficient strictly less than 2 on a terminal band. This estimate does not provide that upper bound.

**Second-order compatibility.** In the zero-trace branch, if more detail is wanted, the frozen upper support has a computable t² coefficient
  K₂ = S T [1−2E d+E(d²)/2]+N/4−(1/128)∫σ ∆² w.
It is nonnegative, since an upper bound on strictly positive B cannot have negative leading coefficient. If K₂=0 then the same method, using the third moments and ∆³w∈L¹, gives O_f(t³) and normalized limsup ≥3. No statement that K₂ always vanishes is proved; the criterion is deliberately conditional.

There is also an exact scalar expression for the full frozen support, from SIGNED_SEPARATION_HEAT_AND_WARD.md. Put C=σ(m) cos θ in the magnetic two-sample representation and v=s^−1−1. Then for 0<s<1
  0<B(s) ≤ (T/s) E[e^(−v d) (S−(1+s) C)].
This follows from p=2τ_s/(1−4τ_s)=v/4 in the signed heat identity and 2(1+2p)=(1+s)/s. It involves the same separation weight in the two numerator and denominator terms; the mask stays fixed at the endpoint. Estimating this scalar support from above by a signed quantity of the opposite sign somewhere would contradict optimality, but no such estimate follows just from the endpoint moments.