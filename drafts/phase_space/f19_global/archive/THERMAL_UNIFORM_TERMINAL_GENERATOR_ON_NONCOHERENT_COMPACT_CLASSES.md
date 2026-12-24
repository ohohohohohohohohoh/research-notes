# Thermal strict terminal generator uniform on compact noncoherent Hilbert classes

Companion to THERMAL_ALL_RANK_STRICT_SMALL_SCALE_DERIVATIVE.md. Here p is squared coherent amplitude e^{-|z|²}|F|² and nu=2p dmu, y=|(log F)''|/sqrt2. All quantities concern the actual physical identical-copy thermal E_t, not the soft chi-square or original Wigner generator.

**Theorem.** Let K be a Hilbert-norm compact class of pure one-mode vectors containing no zero vector or coherent scalar exponential. Then there exists t_K>0 such that E'_t(f)<0 for every f in K and 0<t<t_K. No uniform t_K is claimed over a noncompact class or a class approaching the coherent orbit.

Suppose otherwise and extract f_j->f in Hilbert norm, t_j->0 with E'_(t_j)(f_j)>=0. Compactness gives f nonzero and noncoherent. Strong Hilbert convergence implies locally uniform Bargmann convergence of all holomorphic derivatives, and p_j->p in L1 (coherent-frame Cauchy-Schwarz), with masses uniformly bounded.

## 1. Moving high-occupation error is negligible along this sequence

Use the truncation proof in the derivative companion: for h_t=t^(N/2)eta_(f_j;s) with relative levels 0,2 retained, its derivative error divided by t_j is bounded by C G_j(s), G_j(s)=||r0^N eta_(f_j;s)|| for fixed r0=1/2. The bilinear Hilbert bound implies G_j->G in L1 by triangle and expanding f_j tensor f_j−f tensor f into two bilinear differences. For almost every fixed s, a0(f;s)≠0 and the coefficient vectors converge in Hilbert norm by bounded partial coherent evaluation. Thus the retained denominators are bounded below uniformly for that s; quadratic added tail moments are O_s(t_j⁴), so derivative error/t_j tends to zero there. The moving-majorant dominated convergence lemma gives error o(1) after integration. Consequently
    E'_(t_j)(f_j)/t_j = integral y_j² [phi'(t_j y_j)/(t_j y_j)] dnu_j + o(1),
with phi'(b)=b(b²−2)/(4(1+b²)^(3/2)). At y=0 use continuous convention -1/2 for the bracket.

The term is positive only at y_j>sqrt2/t_j. By bounded phi' and the all-rank weak L² tail nu_j{y_j>L}<=C M_j/L², its positive part is bounded by C t_j^-1 integral_(y_j>sqrt2/t_j)y_j dnu_j<=C M_j. Negative part on every fixed compact set off the limit roots converges pointwise to -(1/2)p-weighted y² in the dnu convention, and Fatou applies to its nonnegative magnitude.

## 2. Limit with a simple star

If f has a simple star then integral y² dnu=infinity. The preceding Fatou gives arbitrarily large negative lower magnitude (exhaust compact regions away from the limit roots). Since the positive part is uniformly bounded and high-mode error=o(1), E'_(t_j)(f_j)/t_j tends to minus infinity. Contradiction.

## 3. Limit with no simple stars: sequential disappearance of escaping curvature tails

We claim in this case that for EVERY sequence L_j->infinity,
    L_j² nu_j{y_j>L_j} -> 0.                                     (1)
The proof retains the actual multiplicities/clustering of physical zeros. The local weak-L² estimate from ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md uses unit tiles/partition and magnetically translated analytic maxima K_(j,x)=sup_{|v|<=4}|G_(j,x)(v)|. Its per-tile bound is C K_(j,x)²/L². By analytic submean on small disks, K_(j,x)²<=C integral_(|z-x|<=5) p_j(z)dmu(z) with numerical C (the magnetic translation inserts only bounded Gaussian factors in that fixed disk). Thus the sum of K_(j,x)² on distant tiles is uniformly small as the radius grows, since p_j->p in L1, and the expanded disks have bounded overlap. This controls tails outside any large fixed compact set, uniformly after multiplication by L_j².

Inside a fixed compact set, separate disjoint small disks around the finitely many zeros of f from the zero-free complement (choose the ambient disk boundary free of zeros). On the complement kappa_j=(log F_j)'' is uniformly bounded by local holomorphic convergence and a positive lower bound on |F|. At each limit zero z0 of multiplicity m>=2, choose a slightly larger disk without any other zeros and with boundary nonzero. By Rouche, for all sufficiently large j, F_j has exactly m roots a_(j,k) in that disk, counted with multiplicity, all tending to z0. Factor on the disk
    F_j(z)=G_j(z) product_(k=1)^m (z-a_(j,k)).
On a smaller concentric disk G_j, its first two derivatives, and 1/G_j are uniformly bounded: on the larger disk boundary the factors converge uniformly to (z-z0)^m and F_j converge to F; the quotients converge there and throughout by the maximum principle, and Cauchy controls derivatives on the smaller disk. The limiting quotient is holomorphic nonzero. Thus
    kappa_j=(log G_j)''−sum_k(z-a_(j,k))^-2,
with the first term uniformly bounded. The event y_j>L_j consequently lies inside the union of m disks with radius C/ sqrt(L_j) about the a_(j,k) (outside the smaller disk it was bounded). For z in one such disk, retain the corresponding root factor and one further factor, possible because m>=2 even when repeated. With delta_j=max pair separation in this cluster ->0,
    p_j(z) <= C |z-a_(j,k)|² (delta_j+C/sqrt(L_j))²,
all other factors bounded on the fixed disk. Integrating each of these tiny disks gives event mass <=C L_j^-2 (delta_j²+1/L_j). Thus any fixed finite collection of limit multiple roots contributes o(L_j^-2). Taking the compact radius to infinity using the far tile estimate proves (1). This works equally for no zeros, infinitely many multiple zeros of f, or simple zeros of f_j formed by splitting multiple limit zeros. No uniform root separation of f_j is imposed.

By (1), for our sequence
    epsilon_j := sup_(s>=sqrt2/t_j) s² nu_j{y_j>s} ->0,
for otherwise one could choose a contradicting sequence s_j->infinity. Now integrate the tail once:
    integral_(y_j>L)y_j dnu_j
       =L nu_j{y_j>L}+ integral_L^infinity nu_j{y_j>s}ds
       <=2 epsilon_j/L at L=sqrt2/t_j.
Therefore the positive term in §1 tends to zero. The negative magnitude by Fatou is at least (1/2) integral y² dnu=(1/2)integral p |(log F)''|², strictly positive for a noncoherent limit f (finite by the no-simple-root curvature theorem). The high-mode error=o(1), so limsup E'_(t_j)(f_j)/t_j<0, contradicting the assumed derivative sign.

The sequential argument exhausts all nonzero noncoherent compact-limit possibilities. In particular if a sequence of genuine E'_t>=0 counterexamples exists at transmissivities t decreasing to zero, the normalized physical inputs cannot have a strong Hilbert limit away from the coherent orbit. They either approach that orbit or escape Hilbert compactness. No new global endpoint claim.
