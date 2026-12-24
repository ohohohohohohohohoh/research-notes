# Monic F19: optimized nodal witness and the unaveraged rotation null

Private extension of MONIC_NODAL_REGULARITY_AND_GRAM.md, same conventions. Let P be monic, degree n, an actual interior monic deficit minimizer with e=J−h²>0 and simple Bargmann zeros (or otherwise finite forms with justified derivatives). All arguments below are necessary tests, not a proof of e≤0. Hermitian forms are linear in their first argument. Write v=P′, k(Q)=[z^{n−1}]Q, A(Q,R)=h E[Q conj(R)/|P|], ℓ(Q)=E[Q conj P/|P|], M(Q,R)=E[σ S(Q,R)], G=A−ℓℓ*, D=A−M, B=M−ℓℓ*=G−D, C=2D−G=D−B. In ℓℓ* the conjugation is on the second slot. Regular nodal integrals below use dℓ₀=γ_density ds/|∇S|.

## 1. Schur complement and an exact obstruction
From 4L(Q,v)=D(Q,v)+e k(Q) and 0≤4L≤C one gets |D(Q,v)+e k(Q)|²≤C(Q,Q)[D(v,v)+ne]. Hence the column (B(·,v)+e k) belongs to ran C and
    B(v,v)+ne + ||C^{†/2}(B(·,v)+e k)||² ≤ 0.
Indeed D(·,v)+e k=C(·,v)+B(·,v)+e k; optimize the quadratic test over Q with C pseudoinverse and use k(v)=n. This isolates the signed residual in experimentally implementable lower-degree jets.

The abstract matrix conditions alone do not force e=0: choose any PSD G and define B(Q,R)=−(e/n)k(Q)conj k(R), D=G−B, 4L=C=G−2B. Then B(·,v)=−e k, D(·,v)+e k=C(·,v) and all the stated inequalities hold with equality at v even for e>0. This is a synthetic obstruction to that proof technique, **not** a physical counterexample and not a polynomial satisfying the nodal identities by construction.

## 2. Unaveraged Hessian gives one more exact kernel vector
Put b_Q(z)=S(Q,P)(z) and define the complex symmetric bilinear form
    K(Q,R)=ℓ(Q)ℓ(R)−h E[QR conj(P)²/|P|³]−4∫ b_Q b_R dℓ₀ .
Let H₀=C−4L. Then H₀(Q,Q)≥|K(Q,Q)|. The pointwise coefficient of t² in h(P+tQ)² is (Re ℓQ)²+h E[(Im(Q conj(P)/|P|))²/|P|]. The coefficient for J is M(Q,Q)+4∫(Re b_Q)²dℓ₀ when only regular boundaries contribute; dropping isolated-extremum contributions is a lower bound for J (or use the symmetric second difference and then local regular patches). Thus nonnegativity of the real form Re[H₀(Q,Q)+K(Q,Q)] for every complex phase yields the claim.

U=zP′−nP is lower degree. P_θ(z)=e^{-inθ}P(e^{iθ}z) stays monic, preserves both integrals and has velocity iU; the expectation of the second-order affine correction vanishes by the monic first variation. At critical Morse zeros the rotational derivative of S vanishes, so they make no contribution in this direction: in a Morse neighborhood the sign crossing under this first-order perturbation has area O(t²) and height O(t²), hence o(t²). Thus the above real form is null at iU. Polarizing its PSD quadratic form, first on Q then iQ, gives
    H₀(Q,U)=K(Q,U)   for every lower jet Q.
On the nodes Im b_U=Im(z b_v), since b_U=z b_v−S(v,v)−n S(P,P) and both last quantities are real. More generally 4∫b_Q b_v dℓ₀=M(Q,zP)−M(Q′,P), by Gaussian integration by parts in ∂_z (distributionally isolated zeros do not contribute). Note zP has degree n+1; monic first-order stationarity cannot simply be applied to it.

Neither the optimized Schur complement nor the real-null identity has been shown inconsistent for physical P. They must not be described as the sharp all-state result.