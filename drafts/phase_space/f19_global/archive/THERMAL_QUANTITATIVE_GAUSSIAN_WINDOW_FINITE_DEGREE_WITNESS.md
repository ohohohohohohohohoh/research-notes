# Quantitative Gaussian-window finite-degree reduction for the coupled thermal inequality
Private F19 mathematical note, 24 December 2026. Uses only independently audited ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md and THERMAL_LOCALIZATION_GENERATOR_AND_AFFINE_ONE_STAR_MONOTONICITY.md. This is an effective uniform all-Hilbert approximation of the thermal supremum, and a quantitative reduction of a strict thermal violation to a fixed polynomial generator witness. Neither the sign nor the F19 endpoint is proved.

Use dmu(z)=d2z/pi, M=||f||^2, H(f)=1/2 int exp(-|z|^2/2)|F(z)|dmu(z), eta_{f,g;s}(w)=exp(-|s|^2/2) F((s+w)/sqrt(2)) G((s-w)/sqrt(2)). Write eta_s=eta_{f,f;s}, B_s(t)=<eta_s,t^N eta_s>, m_s=sqrt(B_s(1)), D=2^(-N). The even slice occupation holds for identical inputs. Define E_t=int B_s(t/2)/sqrt(B_s(t))dmu(s), E_0=2M, and C*=sup E_1/M over all nonzero Hilbert states. Recall the established identities
    (1-t) int E_1(D(x)t^(N/2)D(-x) f)dmu(x)=E_t(f),
    int ||r^N eta_{f,g;s}||dmu(s)<=2||f||||g||/(1-r^2).
They give 2<=C*<=8/3. All formulae are homogeneous for arbitrary Hilbert mass.

## 1. Uniform one-sided scale continuity, without energy or H assumptions
For any 0<t<1, B_s(t)<=B_s(1), and text below is interpreted zero for zero slices. Hence
    E_t >= E_1 - int [B_s(1/2)-B_s(t/2)]/m_s.
Because 1-t^n<=n(1-t) and Cauchy in the conditional Hilbert space,
    [B_s(1/2)-B_s(t/2)]/m_s
    <= (1-t) <eta_s,N D eta_s>/m_s
    <= (1-t) ||N D eta_s||
    <= (1-t) ||2^(-N/2) eta_s||.
The last step is exact: n 2^(-n/2)<=1 for every even integer n>=0. Equality at n=2,4, and subsequent sequence decreases by consecutive-even ratio (n+2)/(2n)<=1. The bilinear bound with r=1/sqrt(2) yields
    E_t >= E_1 - 4(1-t)M.                                   (1)
This controls loss from Gaussian localization even for states with arbitrarily high photon occupation. It is a lower modulus only, not monotonicity. Another universal bound is
    E_t <= int sqrt(B_s(t/4)) <= 2M/(1-t/4),                   (2)
by coefficient Cauchy B_s(t/2)^2<=B_s(t)B_s(t/4) and the same bilinear bound. In particular E_1<=8M/3.

## 2. Exact exponential-moment budget of sampled Gaussian windows
For 0<t<1 set unshifted h_x=t^(N/2)D(-x)f (the window outcome before final displacement), M_x=||h_x||^2. Sample x by the probability dP_t(x)=(1-t) M_x dmu(x)/M. Indeed displaced number-state resolution gives int |<n,D(-x)f>|^2 dmu(x)=M for every n, hence total mass int M_x=M/(1-t). This resolution is the standard unit-normalized Weyl Moyal identity, or follows by the operator twirl int D(x)|n><n|D(-x)dmu=1 with trace-one seed; finite sums and Tonelli handle the infinite occupation series. For any gamma>0 with te^gamma<1, directly summing positive terms gives the exact normalized exponential energy budget
    E_{P_t}[ ||e^(gamma N/2)h_x||^2 / M_x ]
          =(1-t)/(1-te^gamma).                               (3)
We choose e^gamma=(1+t)/(2t), making this mean exactly 2 independent of t and f. This budget is for the displaced-back window, which preserves E_1/M. No tail estimate in the physical unwindowed state is required.

## 3. Effective finite-degree approximation of the full supremum
For any tolerance 0<epsilon<=1, choose a normalized f with E_1(f)>=C*-epsilon/8, allowed by supremum definition, and t=1-epsilon/32. Equations (1), exact Gaussian localization, and displacement invariance show
    E_{P_t}[ E_1(h_x)/M_x ]=E_t(f)>=C*-epsilon/4.
Since every outcome's ratio is at most C*, the set of outcomes with ratio at least C*-epsilon/2 has probability >=1/2. Equation (3) and Markov show that exponential moment >8 has probability <=1/4. Their intersection is therefore nonempty. For some normalized g=h_x/||h_x|| we simultaneously have
    E_1(g)>=C*-epsilon/2,  ||e^(gamma N/2)g||^2<=8.             (4)
In fact the intersection has probability >=1/4. This is an existence proof of a genuinely localized near-extremizer, not an assumption of moment control for f.

Let g_D=P_{<=D}g, with finite ordinary Bargmann polynomial degree at most D. For any vector u with ||e^(lambda N/2)u||<=Z, coefficient Cauchy gives
    |F_u(z)|<= Z exp(e^(-lambda)|z|^2/2),
    H(u)<= Z/(1-e^(-lambda)).
Apply lambda=gamma/2. To the tail use ||e^(gamma N/4)(g-g_D)||^2 <=8 exp[-gamma (D+1)/2]. Then
    H(g),H(g_D)<=sqrt(8)/(1-exp(-gamma/2)),
    H(g-g_D)<=sqrt(8) exp[-gamma(D+1)/4]/(1-exp(-gamma/2)).    (5)
Here H of the filtered state is now guaranteed finite.

The functional L(v)=<v,Dv>/||v|| with L(0)=0 is 3-Lipschitz in Hilbert norm: subtract quadratic-form numerators with denominator the larger norm, then the difference in reciprocals; the two bounds are 2||v-w|| and ||v-w||. Also the two-copy coordinate Jacobian gives exactly
    int H(eta_{u,v;s}) dmu(s)=2 H(u) H(v),
so int ||eta_{u,v;s}|| is at most this number by the Fock L1 inequality H>=norm. Bilinear difference eta_{g,g}-eta_{g_D,g_D}=eta_{g-g_D,g}+eta_{g_D,g-g_D} gives
    |E_1(g)-E_1(g_D)|
      <=6 H(g-g_D)(H(g)+H(g_D))
      <=96 exp[-gamma(D+1)/4]/(1-exp(-gamma/2))^2.             (6)
No derivative or denominator lower bound is needed in this approximation.

Define C_D as the maximum E_1/M over the normalized polynomial sphere of degree <=D, which is compact and continuous (same H-Lipschitz bound). It is <=C*. Choose the explicit integer D with
    D+1 >= (4/gamma) log[192/(epsilon(1-exp(-gamma/2))^2)] .  (7)
Equations (4)-(6) imply E_1(g_D)>=C*-epsilon>0, so g_D nonzero. M(g_D)<=1 means normalizing only improves this lower bound. Thus the uniform certified global approximation is
    C_D <= C* <= C_D+epsilon.                                (8)
D=O(epsilon^-1 log(1/epsilon)); to remove evaluation of gamma by a simpler conservative formula, gamma=log(1+(1-t)/(2t))>= (1-t)/(1+t)>=epsilon/64, while 1-exp(-gamma/2)>=gamma/4>=epsilon/256. It suffices that D+1>= (256/epsilon) log(192*256^2/epsilon^3). The constants are deliberately loose. This result is stronger than unspecified finite-polynomial density: a state with arbitrarily distributed Hilbert mass is first localized to a uniformly controlled exponential moment, giving an explicit truncation rate independent of state.

In principle C_D admits full finite-dimensional numerical certification to any precision, without numerical approximation to the infinite-dimensional supremum: coefficient sphere has uniform finite-dimensional H-continuity, polynomial Gaussian tails are bounded uniformly by a fixed degree-D polynomial times exp(-|s|^2/2), and on each compact center disk the continuous conditional norm has a positive minimum over the compact normalized polynomial sphere. It cannot vanish: eta_s(w) is a nonzero polynomial in w for every nonzero F, being a product of two nonzero substituted polynomials. A finite interval cover with sufficiently small cells thus certifies denominator bounds, and interval polynomial/Gaussian integration on compact domains plus explicit tails is possible. The enormous conservative dimension in (7) is not proposed as a practical search or proof of exact C*=2.

## 4. A quantitative generator witness for strict violations
For finite degree D define K_D=max_{deg F<=D,M=1} E'_1(F), where the generator is the established integral
    2 E'_1 = int [2 sum n 2^-n |a_n|^2/m - B_s(1/2) sum n|a_n|^2/m^3].
It is finite and continuous on this finite-dimensional sphere by bounded degree and compact-domain denominator plus Gaussian tails, and K_D>=0 by the vacuum. The Gaussian-localization identity for E_t and displaced-back degree<=D yields t E'_t(f) <= K_D M for every such polynomial, and (2) gives
    C_D <= 2/(1-a/4) + K_D log(1/a),       every 0<a<1.         (9)
This uses actual finite polynomial generators after filtering, not arbitrary independent slices.

If C*>=2+delta for 0<delta<=2/3, choose epsilon=delta/4 and the explicit D of (7); then C_D>=2+3delta/4. Taking a=delta/2, 2/(1-a/4)-2=delta/[4(1-delta/8)]<=3delta/11<delta/3. Thus (9) forces
    K_D >= 5delta/[12 log(2/delta)] >0.                       (10)
A genuinely all-Hilbert thermal violation of size delta therefore entails a strictly positive polynomial generator at a known degree bound and quantified positive margin. This does not assert the converse: positive generator may occur without E exceeding 2.

## 5. Extended endpoint necessary gate without Hilbert oscillator moments
Even if a putative actual E_1/M maximizer is not energy-bounded, it must obey a finite weighted energy condition. Let e_s=B_s(1/2), L_s=sum n|a_n|^2 (allowed +infinity), L_D=sum n2^-n|a_n|^2. For t<1, write the exact finite-difference decomposition
    (E_1-E_t)/(1-t)
    = int (e_s-B_s(t/2))/[(1-t)m_s]
      - int B_s(t/2)[m_s-sqrt(B_s(t))]/[(1-t)sqrt(B_s(t))m_s].
The first nonnegative term converges under domination by ||2^(-N/2)eta_s||, integrable by Section 1, to int L_D/m_s. The second is nonnegative and converges pointwise to e_s L_s/(2m_s^3), in the extended sense by monotone convergence of (1-t^n)/(1-t) at t tending to 1. Here any nonzero physical slice has e_s,m_s positive. All integrals at t<1 finite; near t=1, no uniform negative-part domination is assumed. Fatou yields the rigorous upper one-sided derivative
    limsup_{t upward 1}(E_1-E_t)/(1-t)
       <= int L_D/m_s - (1/2) int e_s L_s/m_s^3.              (11)
In particular at any true global maximizer of E_1/M the LHS is nonnegative, since E_t averages E_1 of actual Gaussian-windowed states. Therefore its weighted integral int e_s L_s/m_s^3 is finite and <=2 int L_D/m_s<=8M. If the weighted integral is infinite, the endpoint is approached with derivative upper limit minus infinity, ruling out such a maximizer. This is an extended necessary weighted spectral gate, not a proof that all inputs have a nonpositive generator or that a maximizer exists. When the finite-degree derivative hypotheses hold, (11) becomes equality by dominated differentiation.

## Status
Equations (8) and (10) provide a quantitative all-state-to-finite-degree route toward testing the correct nonlinear weighted generator, avoiding the known false unweighted or independent-occupation comparisons. They do not establish its nonpositivity. Equation (11) is an all-rank necessary maximizer gate. No exact thermal or original F19 endpoint and no additional unconditional F19 decimal upper are claimed here. No numerical scans or external posting.

## 6. Concrete degree requirements (conservative integer certificates)
For global supremum error epsilon=.01, the exact formula (7) gives D approximately 736510 (floating log calculation only); D=800000 is a rigorously safe rounded choice using the simpler conservative formula. For epsilon=.05, formula (7) gives D approximately 122463; D=135000 is rigorously safe. Thus an independently certified finite-degree upper C_D<=2 (currently unavailable) would imply C*<=2.01 or C*<=2.05, respectively. Alternatively one could choose smaller epsilon and certify C_D<=2+delta-epsilon. These are not remotely practical generic exhaustive coefficient searches.

For a violation of gap delta=.01 or .05 in (10), use epsilon=delta/4, giving approximate D limits 3372433 or 575465 by (7), respectively. Safe integer choices 3600000 and 640000 suffice. For the four safe choices in order, write epsilon=1/n with n=100,20,400,80. Let k=floor((D+1)/(256n)), giving k=31,26,35,31. The exact integer comparisons
      27^k > 10^k * 192 * 256^2 * n^3
hold in every case (verified with integer exponentiation); since e>27/10 by its elementary series, these imply the conservative sufficient exponent D+1>=256n log(192*256^2*n^3). No relying on floating logarithms for the safe listed degree bounds.

Equation (3) can alternatively be derived directly without invoking number-state twirl separately: e^(gamma N/2)h_x=(te^gamma)^(N/2)D(-x)f, and the already proved mass localization formula at the valid parameter te^gamma<1 gives its integrated norm square M/(1-te^gamma). This provides an exact independent normalization check.
