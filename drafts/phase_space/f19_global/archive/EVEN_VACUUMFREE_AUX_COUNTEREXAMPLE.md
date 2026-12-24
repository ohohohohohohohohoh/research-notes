# Strict even, vacuum-free counterexample to H² ≥ 2M (NOT to F19)

Private research note, 23 December 2026. H(F)=∫_C |F| dγ, dγ=e^{−|z|²/2}d²z/(2π), M(F)=∫_C |F|² e^{−|z|²}d²z/π. The proposed auxiliary inequality H(F)²≥2 M(F) on even entire F with F(0)=0 is FALSE. The counterexample is even realizable as a finite-degree conditional relative-mode slice of an identical-input splitter. This removes a proposed pointwise shortcut. It does not refute F19 (which concerns J≤H²), any integrated slice inequality, or the lower Carleman envelope.

## The equality family is not stationary in the full subspace

For b>0, y=π/b, set S(z)=sinh(bz), F(z)=cosh(2bz)−1=2 S(z)², h(z)=z S(z)/(z²+y²), u(z)=z/(z²+y²). Remove the apparent singularities of h at z=±iy by continuation. Then F and h are even entire functions both vanishing at zero, square-integrable in the Fock Gaussian and in H. H(F)=2sinh(2b²), M(F)=cosh(4b²)−1, so H(F)²=2M(F). Gaussian Bargmann reproduction gives ⟨F,h⟩=h(2b) (since h is even, and h(0)=0). The real directional derivative of H(F+εh) at ε=0 is
  H'_0=Re∫ h bar(F)/|F| dγ=Re∫ u(z) overline{S(z)} dγ.
This differentiation uses domination by |h| and the discrete zero set. It cannot be computed by blindly treating u as entire: u has poles at the nonzero roots of S.

The exact complex Gaussian Cauchy transform for a≠2c is
  ∫ [e^{c bar(z)}/(z−a)] dγ(z)=[1−e^{−|a|²/2+c bar(a)}]/(2c−a).
One direct proof: Q=(1−e^{−|z|²/2+c bar(z)})/(z−2c) is smooth at 2c (use the exponential Taylor expansion), decays like 1/z, and ∂bar Q=(1/2)e^{−|z|²/2+c bar(z)}. Integrate by parts against 1/(z−a), whose distributional ∂bar is πδ_a; the boundary at infinity is zero. The integrals are absolutely convergent, including at each simple pole.

Now u=½[(z−iy)^{-1}+(z+iy)^{-1}]. For c=±b and a=±iy the special phase e^{c bar(a)}=−1 is essential. The Cauchy transform yields
  H'_0=(1+e^{−y²/2}) u(2b).
Therefore
  d/dε [H(F+εh)²−2M(F+εh)] at ε=0
   =4 sinh(2b²)e^{−y²/2} u(2b)>0.
All sufficiently small negative ε violate the proposed lower bound. The existence result uses no numerical calculation and works for ANY b>0.

## Single explicit finite parameter with rigorous slack

Choose b=√(π/2), y=2b, t=10^{−6}, and G=F−t h. We show H(G)²−2M(G)<−1.5×10^{-7} in these unnormalized units. Let H0=2sinh π and u0=1/(4b). Outside the two radius-r=1/100 disks about ±iy use the elementary concavity of sqrt,
  0≤ |F−th|−|F|+t Re(h bar F/|F|) ≤ t² |h|²/(2|F|)=t² |u|²/4 ≤ t²/(4r²).
This holds a.e.; the isolated zeros do not affect integration. Inside either disk |h|≤b e^{br}, by writing S(z)=−sinh(b(z−a)), |sinh v|≤|v|e^{|v|}, then multiplying by u's partial fractions. The contribution of both disks to the error is at most 2t b e^{br}r² by the trivial 2t|h| pointwise error and γ-measure ≤r². Thus
 H(G)≤H0−t(1+e^{-π})u0 +t[.0025+2b e^{br} r²]
     ≤H0−t(1+e^{−π}/2)u0.
Indeed b<1.3, e^{.013}<1.02, the bracket is below .003, while e^{−π}u0/2>.0038. M(G)≥M(F)−2t sinh(π)u0 by positivity of t²M(h). Expanding the squared bound for H(G) and using H0²=2M(F) gives
  H(G)²−2M(G)≤−H0 t e^{−π}u0+t²(1+e^{−π}/2)²u0²<−1.5×10^{-7}.
For the last step it suffices that H0>20, e^-π>.04, .19<u0<.25 and t=10^-6. The companion checker verifies the conservative constants with rational arithmetic; the derivative argument alone is already an analytical strict certificate.

## Finite degree, actual splitter slice

The cancelled quotient also admits the elementary representation
   h(z)=−∫₀ᵇ cos(yv) cosh(vz) dv ,
because by=π and the general integral of cos(yv)cosh(vz) is elementary. Hence H(h)≤b exp(b²/2)<3; H0<24, and more precisely H(G)<24. For k≥1 the coefficient of z^(2k) in G is bounded in modulus by 2(2b)^{2k}/(2k)!. In H the absolute monomial integral is 2^k k!, so the Taylor truncation P_48 at degree 48 has H(G−P_48) bounded by
   Σ_{k≥25} 2 (4π)^k k!/(2k)! <4×10^{−12}.
The consecutive term ratio is 2π/(2k+1); use π<22/7 for a rational proof. Since ||g||₂≤H(g), the functional H²−2M differs between G and P_48 by at most 3[H(G)+H(P_48)]H(G−P_48)<10^{-9}. P_48 is therefore a strictly violating finite polynomial, even and without vacuum. Its coefficients are explicit from the preceding formula (not rounded numerical estimates). Normalizing preserves the strict sign.

Any nonzero even complex polynomial P with P(0)=0 can be written P(z)=C q(z/√2)q(−z/√2) with a polynomial q: split its nonzero roots into ± pairs with multiplicities and divide its even-order zero at the origin equally between the two factors. Absorb the scaling/constant and normalize the finite Fock vector q. Thus P_48 (up to scalar) is exactly the conditional relative-mode pure state at central coherent outcome s=0 in a balanced splitter of two identical degree-at-most-24 inputs. The conditional state itself is nonzero, so local continuity also gives a neighborhood of central outcomes with H²−2M<0 (their vacuum amplitude need not remain zero). No unsupported inference from a single exceptional outcome to an integrated counterexample is made.