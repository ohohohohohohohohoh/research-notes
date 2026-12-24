# Coherent cross heat estimate and uniform finite-step localization near coherent states

Private one-mode F19 auxiliary result. Not the full-state F19 inequality. Natural coordinate dmu(z)=d²z/pi, p_f(z)=e^{-|z|²/2}|F(z)|, H(f)=integral p_f/2, T=H², M=||f||², D=T-M. The auxiliary functional is I=integral w²/K, Phi_c=cD+M/3-I. In this note 0 in C(0,g) means the normalized vacuum vector. Integral ratios are zero only for the zero vector. The semigroup A_r, 0<r<1, and Wigner/Husimi normalizations are as in SOFT_CHISQUARE_GAUSSIAN_LOCALIZATION_SEMIGROUP_AND_TERMINAL_LIMIT.md.

## 1. A uniform coherent-versus-arbitrary complex cross gap

For every finite-H pure g,
    C(0,g) <= (sqrt(3)/4) H(g).
This improves the arbitrary-pair coefficient 1/2 when one argument is coherent, uniformly over the other argument including displacement, phase, and arbitrarily high energy. No sharpness is claimed.

Write p=p_g, p0(u)=exp(-|u|²/2), q=p0*p (ordinary convolution in dmu). The coherent displaced-parity formulas give |w_0g(m)|=p(2m), K_0g(m)=q(2m); hence C(0,g)=1/4 integral p²/q dmu. At any center z form the translated holomorphic G_z(u)=exp(-|z|²/2-conj(z)u)F(z+u). It satisfies |G_z(0)|=p(z) and |G_z(u)|exp(-|u|²/2)=p(z+u). Consequently
    q(z)=integral exp(-|u|²)|G_z(u)| dmu(u)=H(G_z(·/sqrt(2))).
Here H on the right is the Bargmann-vector functional, not an unweighted L1 norm. The homogeneous coherent root-area inequality H>=||·|| gives
    q(z)^2 >= integral exp(-|v|²)|G_z(v/sqrt(2))|² dmu(v)
            = 2 integral exp(-|u|²)p(z+u)^2 dmu(u) = 2 P_(1/4)(p²)(z),
where P_t=exp(t Delta), two real coordinates and kernel exp(-|u|²/(4t))/(4t) relative to dmu. Every norm above is finite (p bounded and integrable).

Set f=p² and s=1/8; P_(1/4)=P_s P_s. Convexity of x^(-1/2) gives (P_sP_sf)^(-1/2)<=P_s((P_sf)^(-1/2)). Multiplying by f, symmetry/Tonelli yields integral f/(P_(1/4)f)^(1/2)<=integral (P_sf)^(1/2).

**Root-area growth under heat.** For every finite-H Bargmann symbol and t>=0,
    integral (P_t p²)^(1/2) <= sqrt(1+4t) integral p.
For a nonzero polynomial F, first take t>0, rho=(P_tp²)^(1/2). Gaussian completion of the square gives
    rho(z) = exp[-|z|²/(2(1+4t))]/sqrt(1+4t)
           * (integral exp(-|u|²)
                 |F(z/(1+4t)+sqrt(4t/(1+4t))u)|² dmu(u))^(1/2).
The integral factor is the norm of a holomorphic Hilbert-valued map. Its log is subharmonic (equivalently, for polynomials it is the log of a Euclidean norm of holomorphic Taylor coefficients; Cauchy-Schwarz). Thus Delta log rho>=-2/(1+4t) distributionally, pointwise here since F is nonzero and t>0. From partial_t rho=Delta rho+rho|grad log rho|² and integration by parts,
    d/dt integral rho = integral rho |grad log rho|²
                      = -integral rho Delta log rho <= (2/(1+4t)) integral rho.
These integrations for polynomials need no boundary assumption: the completed-square polynomial norm factor is bounded below by a positive constant from its highest nonzero Taylor coefficient, and the Gaussian dominates all derivatives uniformly on compact positive-time intervals. Dominated convergence at t down to zero for polynomials gives the claimed growth. For arbitrary finite-H vectors, take polynomial approximants in H (e.g. Fejer rotations, whose finite-mode sums converge in amplitude L1 by strong continuity of rotations); then convergence also holds in Hilbert norm, hence p_n->p uniformly and in L2. For fixed t>0 the heat averages of p_n² converge pointwise by convolution and uniform boundedness, so Fatou transfers the bound without requiring any moment or Fisher regularity. The identically zero case is immediate.

Putting the two steps together at t=s gives integral p²/q <= sqrt(3)/2 integral p. The Jacobian 1/4, and H(g)=integral p/2, give the announced sqrt(3)/4. Check: for coherent g, C/H=1/3, compatible.

## 2. Real-cross locality with one fixed coherent input

Let kappa=sqrt(3)/4. If g_j is Hilbert weak-null with bounded H, then
    limsup ( L(0,g_j)-kappa H(g_j) ) <= 0,
where L(f,g)=2 integral (Re w_fg)^2/K_fg. Weak-null is essential: we do NOT simply discard the real-square interference for a fixed pair.

Here are details adapting the localized proof of UNIVERSAL_CROSS_CHISQUARE_AND_AUXILIARY_COMPACTNESS.md. Partition only the g_j coherent-synthesis anchors, keeping the fixed normalized vacuum intact. For a good square-grid offset of side length D0, write g_j=sum h_k, cell centers c_k, and anchor masses m_k=integral_cell p_g. The Gaussian leakage argument in that proof gives sum H(h_k)<=H(g_j)+O(H(g_j)/D0); sum m_k=2H(g_j). The majorant Q=sum K_0,hk dominates K_0,g; its L1 difference is precisely sum H(h_k)-H(g_j) since H(0)=1. Replacing K by Q in the real-square costs at most twice this nonnegative difference because |w|<=K, then weighted Cauchy gives L(0,g_j)<=sum L(0,h_k)+O(H(g_j)/D0).

Recenter each h_k to its cell center. Its coherent amplitude has L1 norm <=2m_k and derivative L1 <=C(1+D0)m_k after recentering, directly by differentiating the coherent overlap kernel with all anchors at distance <=D0 from zero (the analogous bound for the complex amplitude includes its phase derivative). The recentered w_0,h is its coherent amplitude evaluated at 2m up to complex conjugation; the convolution K_0,h and the ratio B=w_0,h²/K_0,h have W^{1,1} seminorm <=C(1+D0)m_k (for B use |w|<=K and regularize K+epsilon). Undoing the displacement translates the envelope and inserts in w a linear phase of frequency proportional to |c_k|. In consequence for |c_k|>R, L(0,h_k)=C(0,h_k)+O((1+D0)m_k/R) by one integration by parts in the carrier direction in the oscillatory contribution Re integral w²/K. This is insensitive to the patch global phase. Section 1 bounds the complex term by kappa H(h_k). On |c_k|<=R, crude L<=2C<=2kappa H(h_k)<=2kappa m_k suffices: sum of nearby m_k tends to zero at fixed R,D0 by local uniform coherent amplitude convergence on the bounded enlarged disk, including offsets depending on j. Thus sequentially let j->infinity, R->infinity, D0->infinity. This proves the claimed real locality with the improved coefficient, without any arbitrary-pair uniform gap assumption.

## 3. Actual unrestricted coherent boundary is below 1/4

For H(f_j)=1,D(f_j)>0,M(f_j)->1,
    0 <= liminf (I-M/3)/D <= limsup (I-M/3)/D <= sqrt(3)/8 .
The lower estimate means the first displayed lower bound for every such sequence, not global nonnegativity of I-M/3. We invoke the independently checked estimates in UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md, specifying precisely which coefficient changes.

In its peak normalization F=1+h, let x=H(1+h)-1, a=2x+x², y=||h||², D=a-y, M=1+y. After extraction g=h/sqrt(a) converges in H, and y/a->||g||²; its low two coefficients vanish and E2=sum_(j>=2) 2^j |g_j|²<=2, so 1-||g||²>=1/2. Its inner expansion remains exactly I_inner=1/3+a sum i_j|g_j|²+o(a) with
    i_j=[2(2^j-1)^2+2-(4^j+(-2)^j)/2]/3^(j+1).
Its outer split used I_outer <= L(0,r)+o(a), where r/a is H-bounded and Hilbert weak-null, H(r)=x_tail+o(a), limsup x_tail/a<=1/2-E2/4. Section 2 now gives I_outer<=kappa x_tail+o(a) rather than .5 x_tail+o(a). Put b=kappa/2=sqrt(3)/8. Therefore
    limsup (I-M/3)/a <= sum (i_j-1/3)|g_j|² + b - b E2/2.
For every j>=2, i_j-1/3 <= b(2^(j-1)-1). At j=2,3 the normalized ratios are 1/27 and 5/27. For j>=4 the explicit expression bounds i_j <= (4/3)^j/2 <= (16/81) 2^(j-1), with 16/81<b<1/3. This gives <=b(1-||g||²); dividing by D/a proves the upper bound. The nonnegative I_outer and inner expansion show liminf (I-M/3)/a>=sum(i_j-1/3)|g_j|²>=0: i2=10/27, i3=8/9 and for j>=4 the explicit numerator >=4^j (since 4.5*2^j<=.5*4^j for 2^j>=9); then 4^j/3^(j+1)>1/3. Subsequence extraction does not restrict the boundary claim. This advances the unrestricted boundary, not merely finite-dimensional tangents. The independent general-pair compactness/splitting threshold remains 1/4. The global auxiliary c=.25 remains unproved.

## 4. Exact all-input contraction of the excess under attenuation

For every finite-H pure input and 0<r<1,
    0 <= A_r D <= r² D.
This only bounds the localization of D, not that of I. It is nonasymptotic, with no state-dependent constant.

Disk lemma. For analytic h near the closed unit disk write M1(h;s) for its circular L1 mean at radius s. Then
    M1(h;s) <= s M1(h;1)+(1-s)|h(0)|,   0<=s<=1.
To prove it, factor h=uv, where both factors have boundary modulus |h|^(1/2). Explicitly take B the finite Blaschke product of zeros in the open disk and O=h/B; set u=B sqrt(O), v=sqrt(O) with analytic square root on the disk. Boundary zeros cause no problem for the radial H² norms, by continuity of |O| and boundedness (alternatively choose input radius away from zeros and pass by a limit). Zero functions are trivial. Parseval gives ||u(s·)||₂/||u||₂ <= sqrt(s²+(1-s²)alpha²) <= s+(1-s)alpha for alpha=|u(0)|/||u||₂; the latter follows by squaring, difference 2s(1-s)alpha(1-alpha). Likewise beta for v. As [s+(1-s)alpha][s+(1-s)beta]<=s+(1-s)alpha beta, Cauchy-Schwarz and ||u||₂||v||₂=M1(h;1) give the lemma.

For each fixed m put h_m(v)=F(m+v)F(m-v), entire and even. Thus h_m(v)=j_m(v²) for an entire j_m; shrinking v by r is shrinking the radial parameter of j_m by r². Apply the disk lemma on every circle of relative radius R to obtain
    circular_mean_R |h_m(r v)|-|h_m(0)| <= r²(circular_mean_R |h_m(v)|-|h_m(0)|),
and both differences are nonnegative by the holomorphic submean. Integrate in R with exp(-R²)2R dR, and in m with exp(-|m|²)dmu(m). Indeed (1+a)K_a(m)=exp(-|m|²) integral exp(-|u|²)|h_m(ru)| dmu(u) where a=r^-2-1, while the r->0 term integrates to M, and r=1 integrates to T. The established instrument formulas A_rT=(1+a) integral K_a, A_rM=M complete the proof. Positivity/Tonelli before subtraction and T finite suffice; no finite polynomial or moment assumption is needed.

## 5. The falsified infinitesimal route DOES have a uniform finite-step local substitute

There are fixed r in (0,1), eta>0, d0>0 so that every finite-H state satisfying 0<D/T<d0 obeys
    A_r Phi_(1/4) <= Phi_(1/4)-eta D.
This is local in the input but genuinely uniform in every one-mode state approaching the coherent orbit, including escaping Fock perturbations. No global finite-step sign is claimed.

Indeed let gamma=(1/4-sqrt(3)/8)/2>0. Section 3 gives Phi_.25>=gamma D throughout a sufficiently small D/T neighborhood. Also there is a finite global K>=1 with Phi_.25<=K D whenever D>0. To see it, normalize H=1; the Section 3 liminf implies a finite such bound uniformly on D sufficiently small. Else D bounded below and Phi_.25/D=.25+(M/3-I)/D<=.25+1/(3D) as I>=0,M<=1. At D=0 the state is coherent and Phi=0. Choose any fixed r with K r² <= gamma/2; positivity of A_r and Section 4 give A_r Phi_.25<=K A_r D <= (gamma/2)D. The assertion follows with eta=gamma/2. K and the local radius here are existence constants, not explicit engineering thresholds.

This does not rehabilitate the false infinitesimal inequality G(.25), or prove S=1, or improve the currently verified global S<1.117420. It proves both a quantitative all-input T excess decay and a strictly sub-quarter coherent boundary; an actual counterexample to finite-step monotonicity at the chosen attenuation would have to sit away from the coherent boundary. No external submission.
