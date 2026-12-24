# Physical Gaussian localization of the thermal ratio: an all-rank small-scale theorem

Private mathematical research note, 24 Dec 2026. No original F19 or global thermal endpoint is claimed. Natural Bargmann coordinates, dμ(z)=d²z/π. A(z)=exp(−|z|²/2)F(z), p=|A|², M=∫p is any finite nonzero Hilbert mass. No finite-H, finite-photon, finite-energy, bounded degree, or isolated-star separation restriction. Results below are deductions, not claims of publication priority. Units agree with PHYSICAL_CONDITIONAL_THERMAL_RATIO_AND_FRACTIONAL_ROOT_OBSTRUCTION.md.

## 1. Identical-copy identity and Hilbert bounds

Let η_s(w)=exp(−|s|²/2)F((s+w)/√2)F((s−w)/√2)=Σ_even a_n(s) w^n/√(n!). Put B_s(t)=Σ|a_n|²t^n, v=|a_0|=p(s/√2), and
    E_t(f)=∫ B_s(t/2)/√B_s(t) dμ(s),     0≤t≤1,
with the usual continuous convention at zero. E_1 is the physical thermal auxiliary; E_0=∫v=2M. For g_x=D(x)r^N D(−x)f and t=r², 0<r<1,
    (1−r²)∫E_1(g_x)dμ(x)=E_t(f),       (1−r²)∫M(g_x)dμ(x)=M(f).      (1)
Indeed its Husimi density at u is exp(−a|u′−x|²)p(u′), where u′=x+r(u−x), a=r⁻²−1. Define P(s,w)=p((s+w)/√2)p((s−w)/√2), Q_b(s)=∫exp(−b|w|²)P(s,w)dμ(w). Gaussian radial Fock integration gives Q_b=(1+b)⁻¹ B_s(1/(1+b)). Two-coordinate scaling (s′,w′)=(r s+(1−r)√2x,r w) gives E_1(g_x)=2r⁻³∫exp(−a|s′−√2x|²/2)Q_{1+2a}(s′)/√Q_a(s′) dμ(s′). The x-integral of the displayed Gaussian is 1/a; substitution of B yields (1). The mass identity follows by the same single-coordinate change or by displacement twirling. All integrands used in this step are nonnegative. In particular an actual optimizer of E_1/M globally would satisfy E_t(f)≤E_1(f) for every t; this is not an unconditional monotonicity statement.

We repeatedly use, for 0<r<1, a uniform bilinear bound
    ∫ ||r^N η_{f,g;s}||₂ dμ(s) ≤ 2||f||₂ ||g||₂/(1−r²).                 (2)
Here η_{f,g;s} has the same definition with g in the second factor; evenness not needed. For Fock vectors h the standard Fock norm inequality ||h||₂≤H(h)=½∫|A_h| follows directly by two-copy Gaussian change of variables and analytic submean in the relative circle: at radius |w| integrate the absolute product h((s+w)/√2)h((s−w)/√2) to lower-bound |h(s/√2)|², giving H(h)²≥||h||₂². Applying this to r^Nη, the integrated H is
    (2r²)⁻¹ ∫exp[−(r⁻²−1)|u−v|²/4]|A_f(u)||A_g(v)| dμ(u)dμ(v).
Cauchy for translated functions and integration of the Gaussian kernel yield (2). Also E_1≤∫||2⁻ᴺη||₂ ≤8M/3 by (2), so this auxiliary is even defined for all Hilbert f independent of finite H.

## 2. Reduce the small-scale problem to one physical logarithmic curvature

Fix r₀=1/2. On the relative Hilbert space write D=2⁻ᴺ and G(h)=〈h,Dh〉/||h||, G(0)=0. Since ||D||≤1, G is 3-Lipschitz (subtract the quadratic pair and then the norm denominator with the larger modulus first). At scale t the integrand is G(t^{N/2}η). Dropping occupations n≥4 changes the integrand by ≤3(t²/r₀⁴)||r₀^Nη|| when √t≤r₀. At each center where v>0 the change is O_s(t⁴): numerator and squared denominator are even orthogonal sums with no cross terms and the denominator stays away from zero. Such centers have full measure. By (2) and dominated convergence, the integrated change is o_f(t²). This controls all high Fock modes together, not merely finite Taylor directions.

At z=s/√2,
    a_2=e^{−|z|²}(F F″−F′²)/√2,        |a_2|/v=|(log F)″|/√2.
The second derivative is independent of holomorphic log choices off the zero set. Set ℓ=(log F)″ and y=|ℓ|/√2. The truncation now gives
    E_t−2M=2∫p(z)φ(t y(z))dμ(z)+o_f(t²),
    φ(b)=(1+b²/4)/√(1+b²)−1=−b²/4+O(b⁴) at zero.                       (3)
φ has linear growth for large b and is positive only when b>√8. Formula (3) makes the curvature created by genuine integer-multiplicity stars explicit.

## 3. Weighted weak-L² estimate and exact tail constant over the whole plane

For every nonzero F in the ordinary Fock space,
    sup_{L≥1} L²∫_{|ℓ|>L}p dμ ≤ C M,                                     (4)
    lim_{L→∞} L²∫_{|ℓ|>L}p dμ = ½ Σ_{simple ζ}e^{−|ζ|²}|F′(ζ)|².          (5)
The sum is finite. If F has no simple stars, ∫p|ℓ|²dμ ≤ C M, with a universal C. A constant is unnecessary for the limiting theorem below.

Cover by unit neighborhoods with a smooth nonnegative partition of unity ψ_j subordinate to disks of radius 1 in a fixed lattice of bounded overlap. In each disk use the magnetic translate f_j(z)=e^{−|x_j|²/2−conj(x_j)z} F(x_j+z). Then p(x_j+z)=e^{−|z|²}|f_j(z)|² and (log f_j)″=ℓ(x_j+z). Put K_j=sup_{|z|≤4}|f_j(z)|. Ordinary holomorphic submean on small disks gives Σ_j K_j²≤ C M by finite overlap of the expanded disks and bounded Gaussian factors. We give the uniform unweighted-in-the-disk bound with K=K_j.

Factor all N zero multiplicities of f_j in |z|≤2 by Blaschke factors of the disk of radius 4. Write f_j=G∏ b_i, where sup_{|z|<4}|G|≤K by the maximum principle and G is zero-free for |z|<2. In |z|≤1 all |b_i|≤q<1 uniformly since |root_i|≤2. Explicitly b_i=4(z−a_i)/(16−conj(a_i)z) up to phase, hence |b_i|≤C|z−a_i| and (log b_i)″=−1/(z−a_i)²+O(1) uniformly by the denominator bound. Positive harmonic H=log(K/|G|) on the disk of radius 2 has |(log G)″|≤C H at every point in the unit disk, by interior positive harmonic derivative estimates (zero constant case immediate; use the Poisson formula in a disk of radius 1/2 about each point). Thus |ℓ|≤C H+C N+Σ_i |z−a_i|⁻². If |ℓ|>L then at least one of these three terms exceeds L/3. On the H-event, |f_j|²≤K² exp(−cL); on the N-event, |f_j|²≤K² q^{2N}≤K² exp(−cL) after adjusting c. Otherwise at least one distance is <√(3N/L). With that particular factor retained, |f_j(z)|²≤C K² q^{2N−2}|z−a_i|². Integrating over each corresponding disk bounds the union by C K² q^{2N−2} N³/L². The exponential in N uniformly bounds its polynomial prefactor. These three estimates, including N=0 separately, prove (4) after summing over j.

For only multiple stars, duplicates in the multiset allow two factors to be retained at each pole, so |f_j|² |z−a_i|⁻⁴≤C K² q^{2N−4}. The remaining logarithmic derivatives times |f_j|² are uniformly bounded by C K² after summation (H² exp(−2H), N² q^{2N}, and the N² pole prefactor). This yields strong L² for the no-simple-star case globally; no lower bound on pair separations was used.

To identify the tail coefficient, first fix one compactly supported ψ_j. Away from its finitely many zeros ℓ is bounded. Near a zero of multiplicity m, ℓ=−m/(z−ζ)²+O(1), p(z)=c_ζ|z−ζ|^{2m}(1+O(|z−ζ|)), c_ζ=e^{−|ζ|²}|F^{(m)}(ζ)/m!|². The radius of {|ℓ|>L} is sandwiched between √(m/(L+C)) and √(m/(L−C)). Its local weighted mass times L² tends to ½ψ_j(ζ)c_ζ if m=1 and 0 if m≥2. Dominated convergence over j follows from the local bound C K_j², yielding (5) including arbitrarily many, arbitrarily clustered stars.

## 4. All-rank strict small-scale result

Let S_* = Σ_{simple ζ} exp(−|ζ|²)|F′(ζ)|². If at least one simple star exists,
    E_t(f) = 2M − (S_*/4)t² log(1/t) + o_f(t² log(1/t)).                 (6)
To see the coefficient, use the finite measure dν=2p dμ on y=|ℓ|/√2. Then lim_{L→∞}L²ν{y>L}=S_*/2 and ν{y>L}≤CM/L². Therefore ∫_{y≤1/t} y²dν = S_* log(1/t)+o_f(log(1/t)) by integration by parts. The O(t⁴ y⁴) remainder from φ for y≤1/t contributes O(Mt²) by (4); on y>1/t its O(ty) bound contributes O(Mt²) by the same estimate. Combine with (3).

If all stars are multiple, including the case of an empty zero set,
    E_t(f) = 2M − t²/4 ∫ |a₂(s)|²/v(s) dμ(s) + o_f(t²)
           = 2M − t²/4 ∫p(z)|(log F)″(z)|²dμ(z) + o_f(t²).               (7)
Strong L² from §3 and |φ(b)|≤C b² prove this by dominated convergence in (3). If ℓ is zero almost everywhere, it vanishes on the star-free open set; F F″−F′²=0 identically, which precludes any zero and gives F(z)=c exp(bz), a coherent vector. Conversely a coherent vector has E_t=2M identically. In particular a nonzero squeezed zero-free Gaussian has exact negative second-order coefficient M|ℓ|²/4.

Thus EVERY FIXED noncoherent Hilbert vector satisfies E_t(f)<2M for all sufficiently small positive t, with an explicit negative logarithmic penalty from each simple star. The allowed t can depend on f: this is not uniform in families of varying f, and neither continuity nor the local sign proves E_1≤2M. A strict thermal failure, if it exists, must cross the coherent level at a nonzero localization scale. All statements here concern the conditional thermal auxiliary, not the original F19 violation.
