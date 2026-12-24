# Exact original terminal logarithmic ratio for arbitrary simple-star states

Private corollary, 24 Dec 2026. Combines the independently audited UNIVERSAL_PHYSICAL_TERMINAL_ALL_SIMPLE_STARS.md and UNIVERSAL_PHYSICAL_WIGNER_TERMINAL_SIMPLE_STAR_COEFFICIENT_AND_DERIVATIVE.md. Retain their physical coordinate conventions, s=r² and t=s/(1-s). Let C_f=sum_simple exp(-|ζ|²)|F'(ζ)|². For every nonzero finite-H pure state with any simple star, C_f is strictly positive and finite, and the earlier notes now imply the sharper exact rates

    Y(s)=A_(sqrt(s))(J-M) ~ C_f s²,
    D(s)=A_(sqrt(s))(T-M) ~ (C_f/2) s² log(1/s),
    Y'(s) ~ 2 C_f s,
    D'(s) ~ C_f s log(1/s).

In particular both original excess ratio and slope ratio satisfy

    Y(s)/D(s) ~ Y'(s)/D'(s) ~ 2/log(1/s).

The rate means the original physical Gaussian-localization Wigner excess is asymptotically smaller by the universal diverging logarithm, exactly independent of the number, location or separation of simple stars. The auxiliary ratio X/D tends to 1/27, not this logarithmic law.

Only the D' statement requires one additional argument. The exact derivative of D with respect to t, divided by t, from the previous Fourier proof is
   dD/dt /t=∫ λ(1-exp(-tλ))/t dω -∫(1-exp(-tλ))/t dω -∫λ exp(-tλ)dω,
where λ=|k|², dω is the unnormalized Fourier energy of p, and both subtracted terms are bounded by M as ∫λ dω=M. By the integral identity for the first nonnegative multiplier and Plancherel/Tonelli,
   ∫ λ(1-exp(-tλ))/t dω=∫_0^1 ||Δ P_(u t/2)p||² du.
The universal simple-star heat result gives ||ΔP_τ p||²/log(1/τ)→C_f, with uniform in τ bound by C(f)(1+log(1/τ)). Divide by log(1/t); the integrable majorant is constant times 1+log(2/u). Dominated convergence proves the first term/log(1/t)→C_f. The other terms/log(1/t) vanish. Since dt/ds=(1-s)^-2 and t/s→1, D'(s)/(s log(1/s))→C_f. The other three limits are in the two cited notes. No new global S bound, nor generator sign at intermediate s, follows. For states with no simple star, the previously proved finite curvature coefficient for D is positive unless coherent, while Y(s)=o(s²) and Y'(s)=o(s).
