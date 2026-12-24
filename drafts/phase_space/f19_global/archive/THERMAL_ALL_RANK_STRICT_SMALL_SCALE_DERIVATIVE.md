# All-rank strict small-scale derivative for the actual thermal localization

Private F19 research, 24 Dec 2026 (08:05 cycle). Companion to ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md and THERMAL_LOCALIZATION_GENERATOR_AND_AFFINE_ONE_STAR_MONOTONICITY.md. This proves actual thermal generator negativity near the terminal coherent scale for **each fixed noncoherent Hilbert vector**, not only negativity of the value relative to 2M. It is not a global uniform-scale or endpoint monotonicity proof.

Conventions: p(z)=exp(-|z|²)|F(z)|² is the squared coherent amplitude (Husimi density relative to dmu(z)=d²z/pi), M=integral p, eta_s(w)=exp(-|s|²/2)F((s+w)/sqrt2)F((s-w)/sqrt2), even relative normalized Fock coefficients a_n(s). Let B_s(t)=sum t^n |a_n|², m_t=sqrt(B_s(t)), e_t=B_s(t/2). E_t=integral e_t/m_t dmu(s) is the exact physical thermal ratio for 0<t<=1, E_0=2M. Here t is relative number transmissivity, not the earlier soft chi-square heat time.

**Theorem.** For every fixed nonzero Hilbert f, E_t is differentiable for 0<t<1. Write kappa=(log F)'' off its zeros and
    S_* = sum_(simple stars z_i) exp(-|z_i|²)|F'(z_i)|².
If S_*>0 then
    E'_t = -(S_*/2)t log(1/t) + o_f(t log(1/t)).
If no simple stars exist, then
    E'_t = -(t/2) integral p|kappa|² dmu + o_f(t).
The source all-rank curvature theorem proves S_* finite and the latter integral finite in the no-simple-star case. Thus every fixed genuinely noncoherent input has E'_t<0 throughout some interval 0<t<t_f. Coherent states give E_t=2M and derivative zero at every t. There is no claim of a common positive t_f over all Hilbert inputs, or of a uniform all-scale generator sign.

## 1. Retain all high relative occupations while differentiating

Fix t in any compact subinterval of (0,1); let h=eta_s and h_t=t^(N/2)h. Write
    m=||h_t||,
    e=<h_t,D h_t>,        D=2^(-N),
    L=<h_t,N h_t>,        L_D=<h_t,N D h_t>.
All N-expectations are finite at interior t. The exact pointwise formula for the derivative is
    2t partial_t(e/m) = 2 L_D/m - e L/m³.               (1)
For every s the relative vector is nonzero, since the product of two nonzero analytic translates is not identically zero. To justify differentiation under the s integral, choose fixed r0<1 with t_max<r0². The norm m and ||N h_t|| are bounded by C ||r0^N eta_s|| since sup_n n(t_max/r0²)^(n/2)<infinity. The RHS of (1) divided by 2t is bounded by C ||N h_t|| since e<=m², |L|,|L_D|<=m||N h_t||. The integral of ||r0^N eta_s|| is finite, by the established bilinear Hilbert estimate
    integral ||r0^N eta_(f,g;s)|| dmu(s) <= 2||f||||g||/(1-r0²).
Thus (1) integrates to the actual E'_t for all interior t, not just finite polynomials.

For small t truncate to u=h_t projected onto levels 0,2 and let v=h_t-u, supported on even n>=4. We show that the RHS of (1) changes by at most
    C (||v|| + ||N v||)                                               (2)
with an absolute constant independent of all coefficients and t. All four quadratic quantities m²,e,L,L_D are sums of their u/v contributions because their relevant operators are diagonal. Put m_u=||u||. First compare 2L_D/m: its added numerator divided by m has absolute value <=2||Nv|| since |L_D(v)|<=||v||||Nv||, while the change of denominator in the old term is <=4(m-m_u)<=4||v|| using L_D(u)<=2m_u². For the term eL/m³, the added numerator e_v L_u+e L_v divided by m³ is at most 2||v||+||Nv||, using L_u<=2m_u², e_v<=||v||², e<=m². The old numerator's denominator difference costs
    e_u L_u (m_u^(-3)-m^(-3))
      <= 2m_u[1-(m_u/m)^3]
      <= 6(m-m_u) <= 6||v||.
If m_u=0 interpret the old truncated term as zero; (2) follows directly in that case. This bound uses no pointwise vacuum lower bound, no per-occupation sign assumption, and no discarded mode sign.

Fix r0=1/2 for the small-scale limit, sqrt(t)/r0<=1/2. Since the first allowed tail index is n=4, the diagonal operator bound sup_(n>=4)(1+n)(sqrt(t)/r0)^n <= C t² gives
    ||v||+||N v|| <= C t² ||r0^N eta_s||.
Consequently the derivative difference divided by t is dominated by an integrable constant multiple of ||r0^N eta_s||. For almost every fixed s, a0(s) is nonzero, so as t->0 both m,m_u stay bounded below. At such a center the added quadratic tail pieces m_v²,e_v,L_v,L_D,v are all O_s(t⁴), using the same norm estimate, and the denominator differences are O_s(t⁴). Thus the derivative difference itself is O_s(t³) after the division by 2t in (1), hence its ratio to t tends to zero. Dominated convergence proves the integrated error is o_f(t). This is why differentiating the previous value asymptotic is legitimate HERE; differentiating a bare o(t²) remainder would not suffice.

## 2. Exact two-level physical logarithmic-curvature derivative and tail compensation

The actual product wave gives, at z=s/sqrt2,
    |a0(s)|=p(z),   a2(s)=exp(-|z|²)(F F''-F'^2)/sqrt2.
Thus with y(z)=|kappa(z)|/sqrt2, the retained exact integrand equals
    p(z)[1+phi(t y(z))],    phi(b)=(1+b²/4)/sqrt(1+b²)−1.
After the real area multiplier 2 from s=sqrt2 z and §1,
    E'_t = integral y phi'(t y) dnu + o_f(t),      dnu=2p dmu,
    phi'(b)=b(b²−2)/(4(1+b²)^(3/2)).                         (3)
This derivative of the two-level ratio under the integral is legitimate by the same bounded operator argument as above, or by |phi'| bounded together with the weak-L² tail of y established below. No residues from physical stellar zeros are included or discarded in (3).

Invoke precisely the independently audited all-rank curvature estimate of ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md §3:
    sup_(L>=1) L² nu{y>L} <= C M,
    lim_(L->infty) L² nu{y>L}=S_*/2,
and if there are no simple stars integral y²dnu=integral p|kappa|²<=C M. The measure nu has mass 2M. These identities arise from actual integer-multiplicity zeros with local magnetically translated analytic products, not a curvature/Fisher relaxation. In particular the sum over arbitrarily many simple stars S_* need not be truncated.

For S_*>0, integrate by parts the distribution tail to get
    integral_(y<=1/t) y² dnu = S_* log(1/t)+o_f(log(1/t)).
On b<=1, phi'(b)=-b/2+O(b³). The resulting remainder O(t³ integral_(y<=1/t)y⁴ dnu)=O(Mt) by the uniform weak-L² tail (truncated fourth moment O(M/t²)). On b>1 the derivative is uniformly bounded, so the tail integral is bounded by C integral_(y>1/t)y dnu=O(Mt), by integrating the weak-L² bound once. Consequently (3) is exactly the claimed negative simple-star logarithmic derivative. If no simple stars, |phi'(b)|<=C b globally, and pointwise phi'(t y)/t->-y/2; the strong finite curvature integral gives dominated convergence to -(1/2)integral y²dnu. The o_f(t) high-mode error is harmless in both cases.

In the no-simple-star sector the curvature integral can vanish only when F F''−F'^2 is identically zero, since its vanishing almost everywhere on the open nonzero set forces analytic continuation. A nontrivial polynomial factor containing ANY zero is incompatible with this ODE, and the solutions are exactly coherent exponentials F(z)=c exp(bz). This agrees with relative vacuum-only spectra, E_t=2M.

## 3. Consequence and actual open issue

This strengthens the all-Hilbert value startup theorem to a derivative startup theorem. If a particular physical input has positive generator at some scale, its sign necessarily switches from negative at a nonzero interior scale. If an all-Hilbert endpoint E_1>2M exists, its E trajectory must leave a strict decreasing interval before it can return to the coherent level, making the unresolved regime genuinely finite scale for each fixed input. But neither scale can be bounded uniformly by these estimates because they use state-dependent dominated remainders / possible arbitrarily small physical curvature. The exact weighted nonlinear all-scale generator sign still remains open; all-state S=1 is not proved. No Codex or publication.
