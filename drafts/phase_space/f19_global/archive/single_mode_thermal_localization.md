# F19 — thermal localization, a quantitative global gain, and the large-area sharp inequality
AI-assisted working mathematics, 23 December 2026. No public submission, peer review, or claim to resolve the coherent-state equality classification. This addendum is standalone apart from the cited bilinear input and the heat estimate, which is separately derived in single_mode_heat_gain.md.

## Main bounds
Let T=(∫√Qρ)^2/(8π) and A=∫|Wρ| for a normalized arbitrary one-mode density operator. For γ,B>0 define
    β=1/(π√2), q=1/(1+γ),
    Fγ=β[2/(1+q)]²,
    Kγ=(π²/24)[4+4√(2/γ)+(4+π)/γ].
Then
    A ≤ 4 Fγ T + ½[B²+Kγ log(1+8T/B²)].                          (1)
In particular **A<T whenever T≥4700**, including arbitrary mixed states; and uniformly as T→∞,
    A ≤ (2√2/π)T + O(√(T log T)).
Together with the separate heat estimate A²≤2T²−27/32 one also obtains the strictly improved global weak multiplier
    **A ≤ (√2−10⁻⁵)T**.
These are partial results. For general 1<T<4700, (1) does not decide whether A≤T. A bound on T is *not* an energy cutoff. The high-area result at 4700 is sufficient, not optimal. The proofs below use no numerical optimizer or data-fitting.

## Notation and bilinear input
Use physical z=(x,p), dμ=dx dp/(2π), c_z=D(z)|0>, A_f(z)=<c_z,f>, N(f)=∫|A_f|dμ. Then T=N(f)²/4 for a normalized pure state. The diagonal Wigner density is real; W(f,g)(z)=π⁻¹<f,D(z)ΠD(z)*g>. Its L¹ norm always uses dz, not dμ. The input from Nistal, Theorem 1 of https://raw.githubusercontent.com/n1stal/conjecture-lab/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex , is ||W(f,g)||₁≤N(f)N(g)/(2√2). See original physical normalization in https://arxiv.org/abs/2611.30969 . These results are interpreted for finite N; states with T infinite give no finite upper bound. By homogeneity first take N(f)=1 (not necessarily a unit wavefunction), a=||f||₂>0, R=4||W_f||₁, m(z)=|A_f(z)|. Then ∫m dμ=1 and ||m||_{L²(dμ)}=a by the coherent resolution. If f was obtained by rescaling a normalized physical pure state with area T, then a²=1/(4T) and R=A/T.

## 1. Exact continuous coherent localization
Put kγ(z)=γ e^{−γ|z|²/2}, ∫kγdμ=1. For each physical b,
    f_b=∫ kγ(z−b) A_f(z)c_z dμ(z),       f=∫ f_b dμ(b).
The last identity follows from the coherent frame; all these integrals converge absolutely in the Feichtinger norm N since N(c_z)=2 and the absolute double synthesis mass is 1. Fubini applies. The localization equals (1−q)D(b)q^nD(b)*f. Indeed at b=0 the operator is Fock diagonal by the angular integral; its n-th eigenvalue is γ∫₀∞ tⁿ e^{−(1+γ)t}dt/n!=γ/(1+γ)^{n+1}=(1−q)qⁿ. At other b, displacement covariance gives the formula including the correct Weyl phases. Applying q^n to c_ξ in Fock coefficients yields c_{qξ} times e^{−(1−q²)|ξ|²/4}. Taking absolute values gives
    |A_{f_b}(w)|=(1−q)e^{−(1−q²)|w−b|²/4}|A_f(qw+(1−q)b)|.
The real-linear transformation (w,b)→(qw+(1−q)b,w−b) has absolute unit Jacobian (also for paired dμ). Consequently
    ∫ N(f_b)dμ(b)= [2/(1+q)] N(f).                                 (2)
This is an equality, without shift selection or edge loss.

For j=0,1,2 define m_j(b)=∫ kγ(z−b)|z−b|^j m(z)dμ(z). Their masses w_j are
    w₀=1,    w₁=√(π/(2γ)),     w₂=2/γ.
Their L²(dμ) norms are ≤w_j a by Young convolution. All subsequent estimates use integrated m_j and do not assume pointwise moment control after dividing by a very small local mass.

## 2. Real oscillations: an upper bound quadratic in inverse frequency
For any complex F with integrable directional derivatives through order two along e=k/|k|, and any constant θ,
    ||Re(e^{ik·x+iθ}F)||₁ ≤ (2/π)||F||₁ + [π²/(24|k|²)]||∂²_e F||₁.   (3)
In fact ||F−(F(·+te)+F(·−te))/2||₁≤(t²/2)||∂²_eF||₁ by integral Taylor remainders (equivalently represent the central difference by the triangular kernel). Triangle bounds the real part of the averaged envelopes by the average of the two real-part norms. In each integral shift variables so F is fixed and the two phases are ±|k|t. Average over t∈[0,π/(2|k|)]: the two signs together cover a full period of |cos|, giving exactly (2/π)||F||₁; the mean t²/2 is π²/(24|k|²). Convexity is only used for an upper bound. No phase regularity, no assumption that F is nonvanishing; one must not apply a second-order Taylor estimate directly to the absolute value.

Write u_b=D(−b)f_b, keeping its unit phases in the complex synthesis coefficients. W(f_b,f_c) is a translate of W(u_b,u_c) multiplied by a constant unit phase and e^{ik·z}, with |k|=|b−c|; this follows directly from the Weyl multiplication law and the displaced parity formula. The endpoints' midpoint translation contributes a constant in the phase and does not affect phase averaging. The normalized coherent-coherent cross W(c_v,c_w) has absolute value π⁻¹e^{−|z−(v+w)/2|²}, and linear phase gradient of norm |v−w|. Thus for all unit e,
    ||∂²_e W(c_v,c_w)||₁ ≤ 4+(4/√π)|v−w|+|v−w|².
Indeed the Gaussian first derivative norm is 2/√π and the second at most ∫(4 x_e²+2)π⁻¹e^{−|x|²}dx=4. Integrate this bound against the two recentered synthesis measures, using |v−w|≤|v|+|w| and its square. We obtain
    ||∂²_e W(u_b,u_c)||₁ ≤ E(b,c) :=
      4m₀(b)m₀(c) +(4/√π)[m₁(b)m₀(c)+m₀(b)m₁(c)]
        +m₂(b)m₀(c)+2m₁(b)m₁(c)+m₀(b)m₂(c).                         (4)
These derivatives are legitimate as Bochner integrals into directional W^{2,1}, since the derivative-moment majorants are finite a.e.; fixed Gaussian kernel moments are bounded against the L¹ input m. The first derivative has a corresponding finite bound. The cruder coherent-level triangle bound ||W(f_b,f_c)||₁≤m₀(b)m₀(c) holds everywhere. Countable/double continuum integration is legitimate via this bound, since ∫m₀=1.

## 3. Integrate close pairs and annular real-part errors
By f=∫f_b, the imaginary parts cancel and
    ||W_f||₁ ≤ ∬ ||Re W(f_b,f_c)||₁dμ(b)dμ(c).
Split |b−c|<B from the complement. On the near part use ||W||₁≤m₀(b)m₀(c). Its integral is at most a²B²/2: each autocorrelation ∫m₀(b)m₀(b+h)dμ(b)≤a², and the disk has dμ area B²/2.

On the far part, (3) applied to the centered envelope followed by the bilinear bound on ||W(u_b,u_c)||₁ gives the leading term βN(f_b)N(f_c) and error ≤(π²/24)|b−c|⁻²E(b,c). Integrate the leading term over all pairs (relaxing its domain) and use (2); this produces Fγ. For the far error, for each ordered product m_i(b)m_j(c) the h=c−b correlation has mass w_i w_j and pointwise bound ≤w_i w_j a². Therefore the h density arising from E has mass Gγ and supremum ≤Gγ a² with
    Gγ=4+(8/√π)w₁+2w₂+2w₁²=4+4√(2/γ)+(4+π)/γ.
To maximize ∫_{|h|≥B}|h|⁻²H(h)dμ subject to ∫H≤1 and 0≤H≤a², fill the annulus B≤|h|≤√(B²+2/a²) at height a². Proof: inside the annulus the unused capacity of any competing density has kernel ≥ its boundary value, whereas outside the annulus the competitor's mass has kernel ≤ the same value (inside radius B, zero); the saturated annulus has total mass one. This yields the bound (a²/2)log(1+2/(a² B²)). Thus
    R/4 ≤ Fγ +(a²/2)[B²+Kγ log(1+2/(a² B²))].                        (5)
Multiplying by a normalized pure state's T and using a²=1/(4T) gives (1).

### Mixed states, numerical checks and the asymptotic statement
For fixed γ,B the RHS of (1) is increasing and concave in T≥1. For a spectral mixture use convexity of A, Jensen, and Tρ≥Σ p_j T_j by the vector-valued integral triangle inequality. This proves (1) for arbitrary trace-one states with Tρ finite, not only pure states or bounded-rank mixtures. Taking γ=√(log T/T) and B=1 for large T gives Fγ=β+O(γ) and Kγ=O(1/γ). Inserting in (1) yields A≤4β T+O(√(T log T)), with 4β=2√2/π<1.

The function log(1+αT)/T is decreasing for T>0; this follows from log(1+x)>x/(1+x). Therefore the RHS of (1) divided by T is decreasing for fixed γ,B. At T=4700, taking γ=1/20 and B=17/2 gives 4Fγ≈.9447697690, Kγ≈70.78565581; the full ratio bound is ≈.9995701692<1. A safe check uses Fγ<.236193, Kγ<70.79, log(1+37600/72.25)<6.257, which gives a final upper bound <.9997. This proves the stated (strict) large-area regime for mixed as well as pure inputs.

For the explicit global constant use (5) on pure states with N=1. Its RHS is increasing in a (use the same elementary log inequality). With γ=1/4 and B=4, at a=.039 one has Fγ<.27788, Kγ<18.05, log(1+2/(16·.039²))<4.43, giving R<1.405. Thus R≥1.41 forces a>.039. The independent heat bound gives R²≤2−(27/2)a⁴ at this normalization, hence
    √2−R ≥ [27/(4√2)]a⁴ > 10⁻⁵.
For R<1.41 the conclusion is immediate. Transfer this multiplicative bound to general mixed states using the same convex/concave pure-to-mixed inequality. Numerical primary constants may be checked using rational brackets 3.14159<π<3.14160 and 1.41421<√2<1.41422 and the series for log or exp. The heat formula is proved in the companion local file and uses Beckner's sharp Hausdorff–Young constant; no model-selection tuning or finite Fock truncation plays a role.

Relevant methodological precedent for time-frequency dislocations and extremizers: F. Nicola, J. L. Romero, and S. I. Trapasso, https://arxiv.org/abs/2112.09675 (finite observation region and ambiguity norm, distinct from full-plane F19). The Gaussian-frame, heat-flow and interpolation techniques themselves are classical. This note claims no bibliographic priority and does not determine the optimal constant S.