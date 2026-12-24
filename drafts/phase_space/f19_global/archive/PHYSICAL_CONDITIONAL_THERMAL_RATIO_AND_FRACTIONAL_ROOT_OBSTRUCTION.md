# A coupled conditional thermal ratio and the fractional-zero obstruction

Private F19 research, Dec. 24, 2026. The proposed inequality (B) below is **not proved**. Nothing here changes the independently audited all-state bound S<1.117981.

## 1. Physical target, exact normalization, and potential global consequence

Use ordinary holomorphic Bargmann F(z)=sum c_n z^n/sqrt(n!), measure dμ(z)=d²z/π. Normalize ||f||₂²=1, p(z)=exp(-|z|²)|F(z)|², ∫p dμ=1, H=(1/2)∫sqrt(p)dμ, T=H². For two identical copies at a balanced beam splitter, condition the sum mode on coherent label s:
η_s(w)=exp(-|s|²/2)F((s+w)/sqrt(2))F((s-w)/sqrt(2)).
Write a_k(s) for its normalized Bargmann coefficient, m_s=||η_s||₂, v_s=|a_0(s)|, e_s=〈η_s,2^{-N}η_s〉. All odd a_k vanish. Then

    m_s² = ∫p((s+w)/sqrt(2))p((s-w)/sqrt(2))dμ(w)
          = 2(p*p)(sqrt(2)s),
    e_s = 2∫exp(-|w|²)p((s+w)/sqrt(2))p((s-w)/sqrt(2)) dμ(w),
    v_s = p(s/sqrt(2)),       ∫v_s dμ(s)=2,
    ∫H(η_s)dμ(s)=2T.

The two-dimensional Jacobian from (s,w) to (u,v)=((s+w)/sqrt(2),(s-w)/sqrt(2)) is 1. This yields the exact positive-density functional

    E_f := ∫ e_s/m_s dμ(s)
    E_f/2 = ∫∫ p(u)p(v) exp(-|u-v|²/2)/sqrt(2(p*p)(u+v)) dμ(u)dμ(v).       (A)

For a general Hilbert mass, E_f is homogeneous of degree 2 in f. The new physically coupled conjectural target is

    E_f ≤ 2 ||f||₂².                                                        (B)

An arbitrary even slice is not expected to obey e_s/m_s≤v_s, so (B) is an integrated actual two-copy claim. Coherent inputs attain equality. A proof would give a meaningful global improvement without adding more Hankel bands: the established even-slice inequality H(η_s)²≥2m_s²−e_s and the concave chord sqrt(2−t)≥sqrt(2)−(sqrt(2)−1)t (0≤t≤1) give

    2T ≥ sqrt(2)∫m_s−(sqrt(2)−1) E_f.
    M_Q/(2sqrt(π)) = (1/sqrt(2))∫m_s.

Consequently (B), if valid, implies M_Q/(2sqrt(π))≤T+(√2−1)||f||₂²; applying the previously certified Townes heat coefficient k=0.93110941705 yields

    J² ≤ [T+(√2−1)||f||₂²]²−k||f||₂⁴,
    S ≤ sqrt(k/(k−(√2−1)²)) < 1.108.

The last comparison is conditional only. See TOWNES_SHARP_HEAT_CERTIFIED.md and THREE_HANKEL_EVEN_SLICE_GLOBAL_BOUND_1117981.md for heat and normalization proofs. The target is not itself the full sharp F19 statement.

## 2. Exact occupation-weighted excess and coherent Hessian

At m_s>0 let x_s=v_s/m_s and y_k(s)=|a_k(s)|²/m_s. The exact compensation identity is

    E_f−2||f||₂²
      = ∫ sum_{k≥2, even} [2^{-k}−x_s/(1+x_s)] y_k(s) dμ(s).             (C)

Indeed m_s−v_s=(m_s²−v_s²)/(m_s+v_s), and
e_s/m_s−v_s=Σ_{k≥2}2^{-k}y_k−v_s(m_s−v_s)/m_s. Here x/(1+x) is the exact second term coefficient. At x_s≥1/3 all integrands in the sum are nonpositive; high excitation k can make a positive contribution only at exponentially small x_s < 1/(2^k−1). Thus the concentration of low photon numbers on small-vacuum slices, rather than an arbitrary even endpoint, is the issue.

There is a simple all-direction coherent Hessian check. Fix a finite polynomial h(z)=Σ_{n≥1} h_n z^n/sqrt(n!) and take F_ε=(1+εh)/sqrt(1+ε²||h||₂²), real ε→0. For even k≥2,
    a_k(s)= ε exp(-|s|²/2) Σ_{n≥k} 2^{1−n/2} sqrt(binomial(n,k))
                      h_n s^{n-k}/sqrt((n-k)!) + O_s(ε²).
At ε=0, m_s=v_s=exp(-|s|²/2), so 2^{-k}−x_s/(1+x_s)→2^{-k}−1/2. The integrated leading coefficient of y_k is Σ_{n≥k}2^{3-k}binomial(n,k)|h_n|², by angular orthogonality and ∫exp(-|s|²/2)|s|^{2j}/j! dμ=2^{j+1}. Therefore

    E_{f_ε} = 2 + ε² Σ_{n≥2} |h_n|²
       Σ_{2≤k≤n, k even} (2^{-k}−1/2) 2^{3-k}binomial(n,k) + o(ε²)
    = 2 − 2ε² Σ_{n≥2} |h_n|² [(3/2)^n+(1/2)^n+2−2(5/4)^n−2(3/4)^n]
        + o(ε²).                                                        (D)

The coefficient is strictly negative for n≥2 and zero for infinitesimal displacement n=1. For finite directions the asymptotic integration is rigorous: use the disk |s|≤sqrt(C log(1/|ε|)) on which the polynomial perturbation is uniformly o(1), hence m_s≥m_0(s)/2 and the normalized expansions are bounded by a fixed polynomial times exp(-|s|²/2). Outside this disk both m_s and v_s are bounded by a fixed polynomial times exp(-|s|²/2); choose C sufficiently large (e.g. C=20), so the omitted excess is o(ε²) since e_s/m_s≤m_s. This establishes the fixed-direction Hessian, not a rank-free neighborhood theorem.

## 3. Density relaxation: fractional root gives positive first derivative with exact Fisher equality

Define E(p) by the same functional (A) for an ordinary nonnegative probability density p relative to μ. Let p_0(z)=exp(-|z|²). Then q_0(s):=2(p_0*p_0)(sqrt(2)s)=exp(-|s|²), e_0(s)=q_0(s), and E(p_0)=2. For a mass-zero variation δp about p_0, the first variation of I=E/2 is

    I'(δp) = 2∫δp(u)[(4/5)exp(|u|²/5)−(1/3)exp(|u|²/3)]dμ(u).          (E)

Proof: let P(s,w)=p(u)p(v), q(s)=∫P(s,w)dμ(w), K(w)=exp(-|w|²). Then I=∫KP/√q. The product variation and q^{-1/2} variation combine to 2∫δp(u)p_0(v)[K(w)−1/4]/√q_0(s) dμ(u)dμ(v), because E(K|s)=1/2 at p_0. Completing the ordinary complex Gaussian square in v gives the first (4/5)exp(|u|²/5) integral and the subtraction (1/4)*(4/3)exp(|u|²/3).

In particular take the radial noninteger-vortex density

    p_ε(z)=|z|^{2ε}exp(-|z|²)/Γ(1+ε),       ε>0.

At ε=0 its right derivative is p_0(z)[log(|z|²)+γ] where γ is Euler's constant. Formula (E) applies by dominated differentiation: for ε∈[0,ε_0], the products, their ε derivatives, and their Gaussian integrals have polynomial/logarithmic large-radius bounds. The logarithms at u=0 or v=0 are locally integrable uniformly in this interval. The conditional q_ε(s) is ≥c exp(-|s|²): for |s|≥4 integrate |w|≤1, where |u|,|v|≥1, and for |s|≤4 integrate 6≤|w|≤7. The Γ prefactors are uniformly bounded. For the denominator derivative involving q_ε'(s), first integrate w to obtain q_ε'(s) bounded by exp(-|s|²) times a fixed polynomial in |s|; this follows by translating each local logarithmic singularity to the origin on its unit disk and using the Gaussian times polynomial upper bounds. Thus numerator/denominator differentiation remains dominated by integrable Gaussians after the (s,w) transform. Explicit integration ∫_0∞ exp(-a t)(log t+γ)dt=−log(a)/a now gives

    (d/dε)_{0+} E(p_ε)/2 = 2log(5/4)−log(3/2) = log(25/24)>0.

Hence (B) fails on this fractional-root relaxation for all sufficiently small positive ε, even though it retains the exact Fisher identity. In detail, with t=|z|² distributed Gamma(ε+1,1),

    ∫p_ε |∇log p_ε|² dμ = 4E[ε²/t−2ε+t] = 4,
    Δlog p_ε = −4 + 4πε δ_0

as distributions on physical complex z coordinates with Lebesgue delta. The δ_0 curvature term has zero p_ε-weight for ε>0. Thus the Gaussian-plus-positive-log-curvature condition and the pure Husimi Fisher equality alone cannot prove (B). At a genuine Bargmann zero, the corresponding charge is an integer multiplicity, whereas fractional ε is not a physical Fock state. This is neither a physical failure of (B) nor a counterexample to F19.

## 4. Another genuine physical warning: no separate occupation compensation

The aggregate in (C) cannot be controlled by proving every k term nonpositive individually after integration. To verify, use normalized even cat f_α proportional to |α〉+|−α〉 with α>0 natural Bargmann label, β=sqrt(2)α, c²=(2+2exp(-2α²))^{-1}. Its conditional relative state is exactly

    η_s=c² exp(-|s|²/2) [ D_s |0〉 + |β〉+|−β〉 ],
    D_s=2 exp(-β²/2) cosh(βs).

For each fixed even k≥2,
    a_k(s)=K_α exp(-|s|²/2),
    K_α=2 c² exp(-β²/2) β^k/sqrt(k!),
    m_s=c² exp(-|s|²/2) M_s,
where M_s=||D_s|0〉+|β〉+|−β〉||≥sqrt(2+2exp(-2β²)−4exp(-β²)), by projection off vacuum. For every fixed s, M_s→sqrt(2), and x_s=(|D_s+2exp(-β²/2)|/M_s)→0. The normalized y_k probability has density proportional to exp(-|s|²/2)/M_s, bounded uniformly for large β by a fixed integrable Gaussian. By dominated convergence,

    [∫ (x_s/(1+x_s)) y_k(s) dμ]/[∫ y_k(s)dμ] → 0.

Thus for every fixed even k≥2 the k-th integrated summand of (C) is strictly positive for sufficiently separated physical cats. Any proof of (B) must balance all relative excitations, not bound each k by its own vacuum fraction. In these cats the changing dominant photon numbers are large, which is fully compatible with the aggregate conjecture.

## 5. Remaining gap and scope

To establish (B), the exact signed occupation sum (C) must be nonpositive for the actual holomorphic product η_s, using its rank-one or integer-zero structure across all centers. (D) supplies the correct strictly negative quadratic geometry around coherent states for fixed finite directions. Equations (E) and the separated-cat argument identify why two simple extensions (density/Fisher relaxation and coefficientwise compensation) fail. Neither supplies an original F19 counterexample. No globally sharper numerical multiplier is claimed.

Primary background for the certified heat constant: M. Weinstein (1983), https://doi.org/10.1007/BF01208265, M. K. Kwong (1989), https://doi.org/10.1007/BF00251502. Existing splitter context, exact units and even-slice estimates in the local audit notes cited in §1.

