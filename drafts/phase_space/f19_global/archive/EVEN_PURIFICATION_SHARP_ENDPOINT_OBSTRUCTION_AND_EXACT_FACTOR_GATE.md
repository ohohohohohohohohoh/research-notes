# Exact obstruction to the even-purification F19 endpoint, including the square-vacuum gate
24 December 2026, private proof lane. These are counterexamples to *relaxations* of the physical identical-copy argument, NOT single-mode F19 counterexamples. No numerical search, finite cutoff claim, or external posting.

## 1. Exact target after balancing two identical copies

Use natural Bargmann variables z,w with dgamma(z)=exp(-|z|^2/2)d^2z/(2pi). For any normalized two-mode vector Psi define
    H_2(Psi)=integral |Psi_B(z,w)| dgamma(z) dgamma(w).
Let rho_C be its first-mode reduction, whose Wigner function p_C is in physical coordinates r=(q,p), vacuum p0=exp(-|r|^2)/pi. If p_C>=0 define
    J_eff(Psi)=(2 sqrt(pi))^-1 integral sqrt(p_C(r)) dr.
For a genuine equal-input balanced splitter Psi=B(f tensor f), normalized f, H_2(Psi)=H(f)^2=T by passive invariance of the two-mode Gaussian coherent measure and multiplicativity on products. The exact pure equal-input identity p_C(r)=pi W_f(r/sqrt(2))^2 gives J_eff(Psi)=J(f) by the two-dimensional change of variables. Thus J_eff<=H_2 for *every* such product. The relaxation J_eff<=H_2 for all normalized pure two-mode states with even relative port and nonnegative center Wigner is false, and remains false under additional strong constraints below.

## 2. Simple analytic obstruction

Take Psi_epsilon=sqrt(1-epsilon)|0,0>+sqrt(epsilon)|2,2>, 0<epsilon<1/2. It is even in both ports and swap-symmetric. The center marginal is (1-epsilon)|0><0|+epsilon|2><2| and
    p_C(r)=p0(r)[1+epsilon(2x^2-4x)], x=|r|^2.
This is strictly positive, since 2x^2-4x>=-2. The radial escort of sqrt(p0)/(2sqrt(pi)) dr is (1/2)e^(-x/2)dx, which gives expectation x=2 and x^2=8. Rationalizing the square root and dominated convergence (denominator at least 1, integrable polynomial numerator) yields
    J_eff=1+4epsilon+o(epsilon).
The normalized two-mode Bargmann polynomial is sqrt(1-epsilon)+sqrt(epsilon) z^2 w^2/2. Write P=z^2 w^2/2. Its dgamma^2 integral of |P|^2 is 16, of Im(P)^2 is 8, and its angular average is zero. The angular averaged or globally dominated expansion of |1+h| yields
    H_2=1+epsilon[(1/4)*16-1/2]+o(epsilon)
       =1+(7/2)epsilon+o(epsilon).
For rigor, for any h, 0<=|1+h|-1-Re(h)<=4|h|^2 (use rationalization when |h|<=1/2, triangle otherwise), and at fixed P the second-order residual tends (Im P)^2/2. Dominated convergence uses integrability of |P|^2. Therefore J_eff-H_2=epsilon/2+o(epsilon)>0. Center Wigner is positive AND self-Fourier; see section 4. The relaxation already fails using the exact H_2, not a lower chord or an inaccurate heat constant.

## 3. Stronger obstruction retaining exact square-vacuum normalization

Fix a>0, delta>0 small, and set
    d=a^2 sqrt(8!)/(4*4!),  d^2=(35/8)a^4,
    b^2=3a^2+(29/8)a^4 delta^2, b>0.
Form the unnormalized even, swap-symmetric vector
    P_delta=|0,0>+delta a(|4,0>+|0,4>)
             +delta b(|4,2>+|2,4>)+delta^2 d(|8,0>+|0,8>).
Its squared Hilbert norm is EXACTLY
    R=1+2delta^2(a^2+b^2)+2delta^4 d^2=(1+4a^2 delta^2)^2.
Let Psi_delta=P_delta/sqrt(R). Its relative-vacuum projection is the entire Bargmann polynomial
    A(z)=[1+delta a z^4/(2 sqrt(4!))]^2/sqrt(R).
This is not just a norm adjustment: A(z)=F_delta(z/sqrt(2))^2 for the actual normalized single-mode polynomial
    F_delta(u)=[1+2delta a u^4/sqrt(4!)]/R^(1/4),
    ||F_delta||_2^2=(1+4a^2 delta^2)/sqrt(R)=1.
In particular H(A)=integral |A|dgamma=(1+4a^2 delta^2)/sqrt(R)=1, exactly the genuine equal-input vacuum-projection identity. Symmetry gives the same property for the other vacuum projection. Both mode parities are even. No genuine product structure is asserted.

### Strictly positive center Wigner on the ENTIRE plane

Trace relative mode to obtain four unnormalized center vectors:
    v0=|0>+delta a|4>+delta^2 d|8>;
    v2=delta b|4>;
    v4=delta(a|0>+b|2>);
    v8=delta^2 d|0>.
The center density is sum |v_k><v_k|/R. Its Wigner numerator divided by p0 is a real polynomial in x=|r|^2 and angular phases, which we denote Q_delta(x,theta).

For even n,m in this finite basis, the polarized ratio W_{|n><m|}/p0 is, up to the common angular conjugation convention,
    (-1)^ell sqrt(ell!/h!) (sqrt(2x)e^{i sign(n-m) theta})^(h-ell) L_ell^(h-ell)(2x),
where h=max(n,m), ell=min(n,m). The leading power is exactly (2x)^((n+m)/2)e^{i(n-m)theta}/sqrt(n!m!), and the remaining terms drop the x-power by at least one. This follows from the standard finite polynomial Wigner formula, or by expanding the cross coherent Wigner generating function. No bound on Laguerre roots is needed.

Set t=delta (2x)^2/sqrt(4!). For v0 the sum of all leading powers is
    |1+a t e^{4i theta}+(a^2/4)t^2 e^{8i theta}|^2
      = |1+(a/2)t e^{4i theta}|^4.
For v2 its leading power is b^2 t^2. The combined leading term L_delta is bounded below by c_a(1+t^4) uniformly for theta, t>=0 and sufficiently small delta: at t=0 it equals 1; at positive finite t the second term is strictly positive since b^2>=3a^2; at infinity its first term divided by t^4 tends uniformly to a^4/16. This provides a positive uniform minimum by compactness of the intermediate bounded t interval.

Every lower-order monomial from v0 or v2 has the form O_a(delta^((n+m)/4) x^((n+m)/2-j)), j>=1, with bounded coefficient (b is bounded). Put y=sqrt(delta)x; this equals O_a(delta^(j/2) y^((n+m)/2-j)). The y-degree is at most 7; since t is a fixed positive multiple of y^2, division by 1+t^4 controls all these terms uniformly by O_a(sqrt(delta)). The whole v4 contribution is O_a(delta^2(1+x)^2), which divided by 1+t^4 is O_a(delta), and v8 is O_a(delta^4). Thus
    |Q_delta-L_delta| <= C_a sqrt(delta)(1+t^4)
on the full unbounded plane. For small delta choose C_a sqrt(delta)<c_a/2. Then Q_delta>=c_a(1+t^4)/2>0 everywhere. Normalizing by R>0 preserves strict Wigner positivity. This argument is not merely on a compact subset or a numerical sample.

### Exact second-order integrated costs

Denote b0=sqrt(3)a, so b=b0+O(delta^2). The Bargmann polynomial of P_delta is 1+delta g+delta^2 h, with g the degree 4 and 6 terms above (coefficient b may depend on delta) and h the symmetric degree 8 terms. All nonconstant holomorphic monomials have zero mean under dgamma^2; distinct monomials are orthogonal for squared modulus. As E_dgamma |z^n/sqrt(n!)|^2=2^n,
    E|g|^2=32a^2+128b^2.
Using the same global 4|h|^2 modulus-residual bound as section 2 and normalization 1/sqrt(R)=1-(a^2+b^2)delta^2+O(delta^4) yields
    H_2(Psi_delta)=1+delta^2(7a^2+31b0^2)+o(delta^2).
The moving polynomial coefficients are bounded and converge; dominating squared polynomials are integrable.

For J_eff use the radial-angular probability obtained from sqrt(p0)/(2sqrt(pi)) dr: x has density (1/2)e^(-x/2) and theta uniform. Let C_n=(2x)^(n/2)/sqrt(n!). The unnormalized ratio Q_delta is
    1+delta L+delta^2 D+O(delta^3 poly(x)),
    L=2a C_4 cos(4theta),
    D=(a^2+b^2)L_4(2x)+b^2 L_2(2x)+a^2
           +2ab C_2 cos(2theta)+2d C_8 cos(8theta).
The polynomial O term means uniformly coefficient-bounded finite-degree remainder and follows directly from the four v_k; there is no angular cross contribution missing at order two. The Gaussian generating function or finite expansion gives E L_n(2x)=(1-4)^n, hence
    E L=0, E D=82a^2+90 b^2, E L^2=2a^2*4^4=512a^2.
For any H>=-1 the exact identity
    sqrt(1+H)=1+H/2-H^2/[2(1+sqrt(1+H))^2]
gives integrated Taylor convergence without assuming H small on the entire plane: put H=Q_delta-1, divide residual by delta^2, use denominator>=1 and a fixed square polynomial majorant for H/delta, and note pointwise Q_delta->1. With global positivity already proved and the same factor 1/sqrt(R), we obtain
    J_eff(Psi_delta)
      =1+delta^2[(82a^2+90b0^2)/2-512a^2/8-(a^2+b0^2)]+o(delta^2)
      =1+delta^2(-24a^2+44b0^2)+o(delta^2).
Therefore
    J_eff(Psi_delta)-H_2(Psi_delta)
       =delta^2(-31a^2+13b0^2)+o(delta^2)
       =8a^2 delta^2+o(delta^2)>0
for sufficiently small positive delta. This is a strict endpoint obstruction even when the complete true two-mode H_2, both even port parities, swap symmetry, and vacuum projections that are exact squares of a normalized input are retained.

## 4. Self-Fourier convention

For the Wigner distribution p_C of a density whose support is in the even subspace, rho_C Pi=rho_C. In physical quadratures, pi p_C(r)=Tr[rho_C D(2r)Pi]=Tr[rho_C D(2r)]. The symplectic Fourier transform with kernel pi^-1 exp(-2i sympl(k,r)) consequently satisfies F_sym p_C=p_C (the possible sign reversal of k is immaterial for an even density). Both constructed marginals have only even occupations and so obey this exact additional constraint. This does not assert that p_C is the Wigner square of any actual pure input.

## 5. What full physical factorization must repair

For an actual identical-copy split with ordinary Bargmann amplitude Phi(z,w)=F((z+w)/sqrt(2))F((z-w)/sqrt(2)), put A(z)=Phi(z,0). The product structure is equivalent, within entire nonzero amplitudes even in w with nonzero A, to the nonlinear holomorphic wave constraint
    Phi(Phi_zz-Phi_ww)-(Phi_z^2-Phi_w^2)=0.
Necessity is immediate from the product. Sufficiency: on a zero-free local neighborhood of (z0,0) write log Phi. The wave equation log(Phi)_zz=log(Phi)_ww and evenness in w determine the local solution log Phi(z,w)=[log A(z+w)+log A(z-w)]/2 by its holomorphic Taylor coefficients. Thus everywhere by the identity theorem,
    Phi(z,w)^2=A(z+w)A(z-w).
If A(z)=F(z/sqrt(2))^2, the original unsquared product follows by comparing on the nonzero local neighborhood and the identity theorem. The global sign is fixed by the vacuum slice; no nonphysical square-root choice survives analytic continuation. Equivalently in the input coordinates the wave equation is the vanishing rank-one determinant Phi Phi_uv-Phi_u Phi_v=0 and gives separation.

In particular the actual relative two-photon coefficient is forced:
    [coefficient of normalized w^2/sqrt(2!)] Phi
       = [A''-A'^2/A]/sqrt(2)
on the nonzero set, with entire removable continuation for a physical squared A. Higher normalized even coefficients similarly follow from the exponential generating series Phi=A exp(sum_{j>=1} (log A)^(2j) w^(2j)/(2j)!) locally. These constraints tie the actual center dependence and relative photon spectrum to the SAME input; merely optimizing even slices independently violates them.

The stronger constructed Psi_delta shares exactly A(z)=F_delta(z/sqrt(2))^2, but actual splitting F_delta has at first order delta a in |4,0> and |0,4>, and **also sqrt(6) delta a in |2,2>**, each with common normalization 1/sqrt(R); this follows from the binomial expansion (z+w)^4+(z-w)^4. The relaxation witness has instead no |2,2> coefficient at all, and its first-order degree-six pair |4,2>+|2,4> is impossible for the actual polynomial F_delta (total degrees can only be 0,4,8). Thus even the exact second relative jet constraint, let alone its higher-order companions, rejects our countermodel. The simpler |00>+|22> also violates the wave constraint directly at w=0 and z!=0. These are concrete missing physical constraints, not a failed physical-state F19 inequality.

No new inequality using the full nonlinear wave constraint is proved here. The countermodels establish that even the exact unsimplified H_2 and all listed relaxed physical-looking constraints are insufficient. A valid repair must explicitly use the rank-one identical-input relation, including the coupling of the center and relative Taylor jets, or an equally strong actual pure-input property. Scope: no all-state bound update, no real F19 violation, no solution at S=1.

