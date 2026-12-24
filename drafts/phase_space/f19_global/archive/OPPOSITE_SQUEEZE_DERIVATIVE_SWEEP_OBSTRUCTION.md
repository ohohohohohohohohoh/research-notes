# Failure of an energy-weighted comparison using physical relative-derivative states

The exact global bootstrap sup(N/D)<=sup(J/T) would suffice for the sharp F19 inequality but is not settled here. This note disproves a specific proposed way of establishing it. Set R(g)=J(g)/H(g)^2. For F a one-mode Bargmann input, let
    K_s(z)=F((s+z)/sqrt(2)) F((s-z)/sqrt(2)),
    dE(s)=dGamma_2(s) integral dGamma_2(z) |K_s'(z)|^2/|K_s(z)|.
Then integral dE(s)=D(F), by the pair variance formula and the balanced change of variables. Every K_s' is itself a legitimate odd one-mode Bargmann symbol where finite. The test N(F)<=integral R(K_s') dE(s) FAILS even though every R(K_s')<=S. This does not disprove N<=S D, or the version with a vacuum fallback max(1,R).

## Explicit physical inputs
Fix tau=9/10, r=atanh(tau), k=(1-tau^2)^(1/4). Take a sum of two squeezed-vacuum wave packets with opposite squeezing and real coherent centers -L,+L:
    A_L(z)=k exp(tau z^2/2-(1-tau)Lz-(1-tau)L^2/2),
    B_L(z)=k exp(-tau z^2/2+(1+tau)Lz-(1+tau)L^2/2),
    F_L=A_L+B_L.
Each component is trace-normalized. The ratios are homogeneous in F so common renormalization is unneeded. These finite-energy pure states have all required Gaussian moments at each L.

## Left side
For nu_L=|F_L|dGamma_2/H(F_L), H(F_L)->2h, h=sqrt(cosh r), and the two translated absolute coherent amplitudes converge in their moving packets to their individual centered Gaussians, with equal limiting mass. Indeed ||A+B|-|A|-|B||<=2min(|A|,|B|); after multiplying by the Gaussian measure these two densities have fixed widths and centers separated by 2L. The same convergence holds with any fixed polynomial in (z/L) multiplying the densities. Thus each packet has mass 1/2, E(z/L)->0 and E|z/L|^2->1. If xi=F'/F then E_nu xi=E_nu conjugate(z) and E_nu |xi|^2=E_nu |z|^2-2, by Gaussian integration by parts and Delta|F|=|F'|^2/|F|. Consequently D(F_L)/L^2->4h^2.

In physical phase space the cross Wigner is e^(i2sqrt(2)Lp)G(q,p) up to conjugation, with a fixed chirped Gaussian G=W(g_r,g_-r); ||G||_1=sqrt(cosh(2r)). To verify, the two normalized position Gaussians have widths exp(r),exp(-r). Their cross-Wigner modulus is exp(-(q^2+p^2)/cosh(2r))/(pi sqrt(cosh(2r))). The two auto-Wigners U,V are fixed-shape positive Gaussian ellipses moving to q=+/-sqrt(2)L. Write C_L=2 Re[e^(i2sqrt(2)Lp)G], W=U+V+C_L. The Laplacians of U,V have bounded L1 and Delta C_L=-8L^2 C_L+O_{L1}(L). Also
    |sgn(W) C_L-|C_L|| <= 2min(|C_L|,U+V).
Its integral tends to zero by separated centers and fixed integrable envelopes. Finally integral |C_L| -> (4/pi)||G||_1 by high-frequency absolute-cosine averaging (the Fourier series of |cos| and Riemann--Lebesgue suffice for a complex L1 envelope). Thus
    N(F_L)/D(F_L) -> (2/pi) sqrt(cosh(2r))/cosh(r) = (2/pi)sqrt(1+tau^2).

## The conditional derivative sweep
Under dE/D, s is the center (U+V)/sqrt(2) of two samples from nu_L, with joint reweighting T|xi(U)-xi(V)|^2/(2D). On bounded offsets from either packet, xi/L converges uniformly to -1 or +1, respectively; this follows directly from the two explicit Gaussians and exponentially small opposite term, including its derivative. These moving neighborhoods exhaust the weighted |xi/L|^2 mass: their lower limit as the offset radius grows is one, and the exact total E_nu |xi/L|^2 tends to one. Thus same-packet pairs carry vanishing relative weight, the opposite-packet pairs carry all of it, and their center s is tight in a fixed moving-center-independent coordinate system. This argument includes control of the zeros of F_L by the exact total square moment; no pointwise bound near zeros is asserted.

For bounded s put C=k^2 exp(sqrt(2)tau Ls-L^2), eta=sqrt(2)L-tau s. Then
    K_s = k^2 exp(tau s^2/2-sqrt(2)(1-tau)Ls-(1-tau)L^2) exp(tau z^2/2)
          + k^2 exp(-tau s^2/2+sqrt(2)(1+tau)Ls-(1+tau)L^2) exp(-tau z^2/2)
          + 2 C cosh(eta z).
After z differentiation the first two terms have H=O(exp(-(1-tau)L^2+O(L))) uniformly for bounded s, since their z parts have fixed finite H. The cross derivative 2 C eta sinh(eta z) has H asymptotic to 2 |eta| |C| exp(|eta|^2/2), and |C|exp(|eta|^2/2)=k^2 exp(tau^2|s|^2/2), bounded away from zero. This is an odd superposition of two ordinary coherent states separated by 2|eta|. As this separation diverges, its R tends to (1+2/pi)/2: for the sum of unit wave packets J -> 2+4/pi by the same oscillatory averaging, H -> 2. The convergence is uniform for s in compact sets, since rotation removes the direction of eta, and perturbations negligible in H are negligible in J relatively by the bilinear bound. Since R<=sqrt(2) everywhere and the energy centers are tight,
    [integral R(K_s')dE(s)]/D(F_L) -> (1+2/pi)/2.
At tau=9/10, the first limit is strictly larger: sqrt(181)/5 > (pi+2)/2 (use pi<22/7). Therefore all sufficiently large finite L strictly violate the proposed comparison. Both limiting ratios are below one. No counterexample to the original quantum inequality, to N<=D, or to N<=S D is obtained.
