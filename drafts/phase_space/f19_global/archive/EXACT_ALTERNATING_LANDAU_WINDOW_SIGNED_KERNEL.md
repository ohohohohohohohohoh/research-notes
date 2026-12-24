# Exact all-window alternating signed kernel for pure Wigner–Husimi F19

Private research note. This is a global, nonlocal signed-operator formulation, independent of any terminal Taylor expansion. The signed alternation is exact for all windows and arbitrary bounded real masks. We give finite weighted Gram consequences at an ambient maximizer and an exact obstruction to using the Hilbert–Schmidt norm alone. F19 coefficient 1 remains unresolved.

## 1. Conventions and exact window orthogonality

Use the conjugated coherent-label convention required by a holomorphic Bargmann function G(z)=Σg_n z^n/√(n!). Explicitly D(u)=D_std(conjugate(u)), D_std(α)=exp(αa†−conjugate(α)a), and A_(g,k)(u)=〈D(u)k|g〉. Then A_(g,0)(u)=exp(−|u|²/2)G(u). The associated physical phase-space chart includes the corresponding reversal of the imaginary coordinate; this reverses the magnetic sign relative to the unconjugated convention and leaves all scalar norms unchanged. Write dμ=d²u/π and H=(1/2)∫|A_(f,0)|dμ, T=H², ν=|A_(f,0)|dμ/(2H).

Let σ be any bounded real midpoint mask. On L²(ν) define the Hermitian pair kernel
    K(U,V)=σ((U+V)/2) exp(i Im(conjugate(U)V))
                       [F(U)/|F(U)|][conjugate(F(V))/|F(V)|].
Values on the isolated zero set do not matter. Write K[p,q]=E_{ν⊗ν} K(U,V)p(U)conjugate(q(V)), linear in the first entry. Its selfadjoint operator orientation may be transposed by adopting the usual conjugate-first inner product; this does not change spectra or Gram estimates. Define p_(g,k)=A_(g,k)/A_(f,0) when this ratio has finite weighted norm. Then for ALL photon indices k,ℓ and admissible test states g,h,
    K[p_(g,k),p_(h,ℓ)] = (-1)^ℓ δ_(kℓ) Mσ(g,h)/(2T),             (1)
where Mσ(g,h)=∫σ W(g,h) in physical measure. In particular the analytic window p_(g,0)=G/F recovers the actual signed Wigner bilinear.

Proof: the two coherent phase factors cancel precisely against the denominators, leaving
    (1/(4T))∫dμ(U)dμ(V) σ(m)e^(i Im(conj(U)V))
                                 A_(g,k)(U)conj(A_(h,ℓ)(V)).
Set m=(U+V)/2, β=(U−V)/2 (Jacobian 4). Let R_m=D(2m)Π, Π=(-1)^n, the displaced parity in this coherent label. The displacement composition rule in this conjugated convention gives
    R_m D(V)|ℓ〉=(-1)^ℓ exp(−i Im(conj(U)V)) D(U)|ℓ〉.
Equivalently the magnetic carrier multiplying D(V)|ℓ〉 is (-1)^ℓ times R_m D(U)|ℓ〉. Now the relative β integral at fixed m reduces to the identity
    ∫D(U)|ℓ〉〈k|D(U)^* dμ(U)=δ_(kℓ) I.
This standard weak Weyl resolution follows by polarization and Moyal orthogonality; its matrix elements against two fixed Hilbert vectors are absolutely integrable by Cauchy. The inner integral is therefore (-1)^ℓ δ_(kℓ)〈h|R_m|g〉. Physical W(g,h)=〈h|R_m|g〉/π and physical Lebesgue measure is 2π dμ(m), so its midpoint average costs the factor 1/2 in (1). Absolute integrability of the combined integral follows directly from the weighted L² tests and the probability ν. The formula extends to orthogonal general windows by replacing (-1)^ℓδ_(kℓ) with 〈k|Π|ℓ〉; fixed finite combinations suffice for all claims below.

The identity is sensitive to coherent labeling: if D_std(u) is used without conjugation while keeping the displayed magnetic phase, the phases do NOT cancel. The independent compactness audit verified this precise convention, normalization and domain.

## 2. The first nonanalytic level is an exact canonical complement

For a regular entire polynomial p set G=pF. Denote ξ=F′/F and t(z)=conjugate(z)−ξ(z). Define the sign-adjusted first photon window
    Bp = (conjugate(z) G−G′)/F = t p−p′ .
(The actual k=1 window has the opposite overall sign, immaterial to its own form or its zero pairing with level 0.) More generally sign-adjusted k-th photon ratios are (conjugate(z)−∂_z)^k G /(√k!F), from differentiating D(−conjugate(z))G at zero. For first windows on polynomial multiples of f they are in L²(ν): near a Bargmann zero of multiplicity m the apparent singularity in t p is at most r^(-1), squared times ν gives locally integrable r^(m−2), and all polynomial weights and first-score derivatives are paid by the known linear exponential localization at contact. We do not assume higher windows at multiple roots meet the same domain.

Let Dp=p′ and define the true first orthogonal derivative
    Cp=t p−2p′, so B=C+D.
Since ∂_z ν=−t ν/2, C is the weighted adjoint of 2∂_{conj(z)}. For regular holomorphic p,q, ∫Cp conjugate(q)ν=0 by one integration by parts. Further
    ∫Cp conjugate(Cq)ν=2∫p conjugate(q)ν .
Indeed ∂_{conj(z)} Cq=q off the isolated zeros (t has ∂_{conj(z)} derivative 1 there); the integration by parts boundary around a zero of order m goes to zero as O(r^m), since ν~r^m, Cq=O(1/r), and planar boundary length is O(r). At infinity use weighted cutoffs and first-score integrability as above. In particular the normalized C/√2 map is isometric into the orthogonal complement of the regular holomorphic space. This exact first-level canonical bracket does not automatically iterate because Cq has poles at Bargmann zeros; arbitrary second adjoint powers need not be in L²(ν).

Let A be the compression of K to any finite derivative-invariant polynomial subspace V (ordinary weighted polynomial orthonormalization in L²(ν) is understood). By (1),
    K[Bp,q]=0, K[Bp,Bq]=−K[p,q].
Therefore in the two ordinary orthogonal spaces V and C V/√2, the selfadjoint K matrix is, up to the harmless transpose of linear-first convention,
     [ A,               −A D/√2           ]
     [ −D† A/√2,         (D† A D−A)/2      ].                    (2)
Here D is ordinary differentiation restricted to V, with D† its weighted finite-dimensional adjoint. Every matrix entry is a genuine integral of the full physical sign kernel. Notably for p=1 we recover K[t,t]=−K[1,1] for ALL bounded real masks, and ||t||²=2. This is the nonlocal signed score identity, with no use of Euler or a local nodal derivative.

## 3. What maximizing Euler and Hess add to this global operator

Now use σ=sign W_f and assume attained S=J/T, H finite and earlier exponential and regularity properties. The full first variation implies A1=(S/2)1 on every analytic finite subspace containing 1; write λ=S/2. The phase-averaged genuine moving-sign Hessian implies for regular p, orthogonal to 1 in ordinary L²(ν), the quadratic form of A is at most S/4=λ/2 (discarding its nonnegative nodal Gram). Thus the constant is an exact eigenrow and the analytic orthogonal subspace obeys a spectral upper bound. The full kernel has pointwise modulus 1 almost everywhere, so ||K||_HS²=1. Combining with (2) yields for EVERY such finite V the numerical necessary trace inequality
    ||A||_HS² + ||A D||_HS² + (1/4)||D† A D−A||_HS² ≤1.           (3)
All three terms are nonnegative, including the two negative-window blocks via squaring; this is exact Frobenius counting, not an alternating signed sum estimate.

On the zero-trace optimizer branch X=0, center Eν z=0, u=E|z|². Take V=span{1,z/√u}. Euler gives the off-diagonal entry zero, and Mσ(zF,zF)=J by the second covariance equality and oscillator Ward identity (the norm row af has zero signed expectation). Thus A=diag(λ,λ/u), differentiation sends the second basis vector to 1/√u times the first. The first-level 4×4 compression has exact squared HS mass
    λ² [1+1/4+1/u+1/u²] .
This explicit global check does not give S≤1 (u≥2). Taking more weighted polynomial directions or photon windows requires their ACTUAL ordinary Gram matrices, not assuming window-index orthogonality in L²(ν). The signed orthogonality in (1) is not ordinary Hilbert orthogonality and may coexist with strongly overlapping windows.

For any finite list of admissible p_(g,k), their positive ordinary Gram G and the exactly prescribed signed form matrix M from (1) give the general necessary comparison tr[(G^(−1/2) M G^(−1/2))²]≤1 on their actual span (use the pseudoinverse on the nonzero Gram subspace). This retains all cross-window correlations and gives a concrete computable finite witness should it ever exceed one under a hypothesized S>1 extremizer. Multiple roots can make individual higher-window norms infinite, so no unconditional countably infinite trace comparison is inferred here.

## 4. Exact obstruction to purely Hilbert–Schmidt lower bound from window orthogonality

A tempting target would be ||K||_HS²≥4 K[1,1]² based solely on (1)–(3) and the Euler eigenrow, then using the unit pointwise mask norm. But the homogeneous HS bound without retaining the unit-mask/signed contact restriction is false. Take the actual pure vacuum f, and the **different** bounded radial mask σ(m)=exp(−|m|²). This is NOT the actual vacuum sign and NOT an F19 counterexample. Its midpoint m=(U+V)/2 under ν⊗ν has standard circular complex variance one. At vacuum the conditional magnetic-phase average given m is exp(−|m|²), and hence
    K[1,1]= E exp(−2|m|²)=1/3,
    ||K||_HS²=E exp(−2|m|²)=1/3 <4/9.
It satisfies every displaced-window identity and the constant analytic Euler eigenrow (radial mask, rotational covariance), and is an admissible bounded mask. This excludes the homogeneous HS lower bound as a consequence of window algebra alone, or window algebra plus existence of an Euler eigenrow. No claim is made that it obeys the entire maximizing Hessian for the actual sign or that it realizes a supercritical λ; it has λ=1/3. A decisive estimate must use the actual sign (or additional true maximizing constraints), not factors inferred from a Hilbert–Schmidt trace with a freely variable mask.

The remaining global objective is to prove an HS mass strictly >1 when λ>1/2 via the actual sign and ambient constraints, perhaps by using admissible families with richer window Gram, or to obtain a different pointwise spectral obstruction. There is no such proof in this note. This global approach avoids the already identified fourth-order terminal Schur positivity barrier, at the cost of a nontrivial signed spectral inequality.