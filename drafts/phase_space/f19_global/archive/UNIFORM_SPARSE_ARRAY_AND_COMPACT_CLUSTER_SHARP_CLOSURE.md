# Uniform sparse coherent arrays and separated compact profile closure of the sharp F19 class

Private positive partial theorem. No general one-mode F19 proof or counterexample. This uses genuine real pure-state cross interference and extends the earlier fixed-finite-profile asymptotic results to arbitrary support cardinality, including arbitrary-depth lattice combs and clustered arrays.

## 1. Conventions and two explicit input theorems

Coherent coordinate z=(q+ip)/sqrt(2); use Wigner density in d²z, vacuum w0(z)=(2/pi)exp(-2|z|²). Put H(g)=int |<z|g>|d²z/(2pi), J(g)=int |W(g,g)|d²z, M(g)=||g||². These are the same H,J,M as the earlier physical notes. H>=||g||, and we use the already established generic polarized estimate ||W(g,h)||_1<=sqrt(2)H(g)H(h). Also use the independently checked rank-free *trace* boundary theorem from TRACE_BOUNDARY_OPTIMAL_ESCAPE.md: for normalized f with infidelity 1-max_z|<z|f>|² <= eta0=2^(-2621440), sharp J(f)<=H(f)^2 holds, strictly unless coherent. This conservative cap applies to all ranks and does not impose an H or energy cutoff. Both assertions are homogeneous; Weyl displacement preserves J,H,M. No use of the unknown global inequality is made.

## 2. Exact overlap/real-interference certificates for any coherent constellation

Let f=sum_j c_j |alpha_j>, distinct centers, finite or absolutely summable coefficients. Put L=sum|c_j|>0, p_j=|c_j|/L, rho=sum p_j², d_ij=|alpha_i-alpha_j| in the above coherent coordinate. Omit zero coefficients. Then
  J/L² <= rho + 2 sum_{i<j} p_i p_j beta(d_ij),
  beta(d) = min(1, (2/pi)(1+exp(-2d²))).                         (2)
Indeed the diagonal Wigner of a normalized ordinary coherent has mass one. Its coherent cross with another has Gaussian modulus w0 translated to their physical midpoint, multiplied by a unit phase with linear real frequency of magnitude 2d in the z plane. Under the normalized Gaussian w0 the projected coordinate has variance 1/4, so this phase has variance d², with arbitrary constant shift accounting also for coefficient phases. Pair each cross term with its complex conjugate BEFORE the modulus. The absolute Fourier expansion
 |cos theta|=2/pi + (4/pi) sum_{n>=1} (-1)^(n+1) cos(2n theta)/(4n²-1)
has absolute coefficient sum 2/pi since sum_{n>=1}(4n²-1)^(-1)=1/2 by telescoping. Gaussian averaging of the nth harmonic gives exp(-2n² d²), independently bounded of all constant phases. This proves (2), after triangle across distinct unordered pairs. It uses the actual purity cross pairing, not generic independent-window triangle. Infinite sums pass by absolute coefficient summability and cross Wigner norm continuity.

An exact magnitude-only coherent-amplitude lower bound is
  H/L >= 1 - 2 sum_{i<j} I_ij,
  I_ij = p_i Phi(-d_ij/2 - log(p_i/p_j)/d_ij)
       + p_j Phi(-d_ij/2 + log(p_i/p_j)/d_ij),                   (3)
where Phi is the standard normal distribution function. To prove it, at each z write amplitudes a_j=p_j exp(-|z-alpha_j|²/2), use sum a_j - |sum a_j e^(i phases)| <=2 sum_{i<j} min(a_i,a_j) (compare to largest amplitude), and integrate. The normalized d²z/(2pi) Gaussian amplitude has projected variance 1, and the two differently weighted Gaussian envelopes intersect on the line x=d/2+log(p_i/p_j)/d in their relative axial coordinate. Integrating the smaller envelope on the two half-planes gives exactly I_ij. Thus whenever the right side of (3) is positive, its square can be compared directly with (2) to certify real F19 for that full coefficient system independent of all phases. This is a sufficient certificate, not an identity for J or H.

For configurations with minimum separation d>0 a simpler stronger-in-many-cases bound, uniform in the number of points, is
  H/L >= 1-2 exp(-d²/8).                                      (4)
Use mutually disjoint ordinary disks of radius d/2 about each center, whose own Gaussian-amplitude mass is 1-exp(-d²/8). Integrating triangle in each disk loses from every other envelope only its mass OUTSIDE its OWN disk, at most exp(-d²/8), when summed over all other disks. Divide by L. Tonelli applies to the nonnegative bounds even countably; pointwise absolute convergence follows from |<z|alpha>|<=1 and the l1 coefficients. Formula (4) requires neither packing cardinality nor an area bounding all centers. For distributed coefficients at d around 5–6, (2)+(4) gives a considerably less conservative practical sufficient test than the worst-case threshold below.

## 3. Uniform all-cardinality sharp bound at one sparse spacing

Let delta=sqrt(eta0)/4, and choose any d satisfying
    d >= d_* = sqrt(8 log(20/delta)) = sqrt(8[log 80+1310720 log 2]).
This is very conservative, not a proposed practical physical threshold. Then EVERY such nonzero f with pair separation at least d satisfies J<=H², strictly unless coherent.

If rho<=1-delta, beta(d)<=.7 (certainly for d>=2), and J/L²<=1-.3delta. By d_* choice exp(-d²/8)<=delta/20, so H²/L² >=(1-2delta/20)^2 >=1-delta/5 >1-.3delta, proving strictness.

If rho>1-delta, choose a largest p_i, which exists by l1 summability; p_max>=rho. Write f=c_0 G_0+h at that coherent center. The tail has ordinary Hilbert norm <=sum_{j!=0}|c_j|, so r=||h||/|c_0|<=delta/(1-delta). The normalized pure f's infidelity at G_0 is the squared norm of its component orthogonal to G_0, at most
   ||h||²/(|c_0|-||h||)^2 <= [delta/(1-2delta)]² < eta0.
Apply the explicit trace-cap theorem. This also ensures strictness unless the resulting state is coherent. No efficiency assumption on the number of sites, their overall radius, or the magnitude of coefficients. It proves sharp F19 on ANY sufficiently sparse coherent lattice, including any coarse sublattice of the critical lattice finite-array reformulation, and any fixed-width or arbitrarily increasing-depth phase word whose resulting coherent expansion only occupies such sites.

Why direct comparison of (2) with (3) alone does NOT avoid the small trace-cap fallback: for two fixed distinct centers at finite d and p_tail=e->0, p_main=1-e, I_main,tail/e ->1. In (3) the first Gaussian probability with log weight ratio has tail superpolynomially small in e, and the second tends to one. Its squared H lower is then 1-4e+o(e), whereas the J upper (2) is 1-2(1-beta(d))e+o(e), strictly larger. Thus even the exact weighted-overlap magnitude estimate loses the first-order phase cancellation of the actual pure input. This is a limitation of the certificate, not a physical counterexample. No moderate uniform spacing is obtained by simply sharpening these two phase-free estimates.

## 4. Complete compact-profile cluster closure theorem

Let K be ANY compact subset of the H-unit sphere, all pure profiles, such that J(g)<=1 for every g in K, with equality ONLY if g is coherent. Then there exists D_K<infinity such that every nonzero f of the form
    f=sum_j c_j D(alpha_j)g_j,  g_j in K, sum_j|c_j|<infinity,
with |alpha_i-alpha_j|>=D_K for all i!=j, satisfies the sharp F19 inequality strictly unless f is coherent. The number of profiles is arbitrary finite or countable. Individual coherent center positions within each profile need not be separated at all; the cluster may involve coalescence and destructive cancellation. Compactness and strict certified profile safety, not linear independence of local coefficients, are the assumptions. This is a closure theorem on whole physically translated profiles, not merely a fixed finite cluster asymptotic.

### A. Uniform coherent-amplitude mass and physical real-cross averaging

The coherent amplitude map from H to L1(d²z/(2pi)) is norm-continuous. The image of K is compact, so
 a_K(D)=sup_{g in K} int_{|z|>D/2}|<z|g>|d²z/(2pi) ->0
by a finite epsilon-net and tail convergence of finitely many integrable functions. For disjoint disks around the cluster centers exactly the proof of (4) yields H(f)/L>=1-2 a_K(D), where L=sum |c_j|. The envelope covariance under displacement changes only phases.

The complex cross family W(g,h), g,h in K is L1-compact by polarization continuity. Cross-displacement covariance reads, up to a constant phase, a translate of W(g,h) to the midpoint times the plane wave exp(2i Im((alpha-beta) conjugate(z))) in coherent coordinates. It follows by direct substitution into the wavefunction Wigner integral, or by polarized displaced-parity covariance; translating the envelope preserves its L1 norm. The coefficient argument is also just a constant phase. For each n>=1 the map w->[|w|exp(2in i arg w)], taking value 0 at w=0, is globally Lipschitz on C with constant at most 1+2n, as seen by its radial and angular derivatives (or by integrating along segments). It maps the cross family into another compact L1 family. Riemann-Lebesgue holds uniformly on an L1-compact family: use a finite epsilon-net for the norm to transfer the decaying Fourier transforms of individual net members.

Using the above absolute |cos| series, the real cross integral for any g,h, any coefficient phase, any |alpha-beta|>=D therefore obeys
 ||Re W(D(alpha)g,D(beta)h)||_1 <= (2/pi)||W(g,h)||_1+r_K(D)
                              <= kappa0+r_K(D),
 kappa0=2sqrt(2)/pi<1,
where
 r_K(D)=(4/pi) sum_{n>=1} (4n²-1)^(-1)
     sup_{g,h in K, |xi|>=4nD} | Fourier[ |W(g,h)| exp(2in i arg W(g,h)) ](xi) |.
Fourier convention here is exp(i xi dot z), and the 4nD comes from twice the n-harmonic of the carrier frequency 2D. This r_K(D)->0 by dominated convergence in the absolutely summable harmonic coefficients, since each cross L1 norm<=sqrt(2). Constant phases are harmless by bounding the absolute Fourier coefficient uniformly, no choice of phases or profile count affects the estimate.

Choose kappa=(1+kappa0)/2<1. For D large with r_K(D)<=kappa-kappa0 the pairwise real bound becomes <=kappa. With p_j=|c_j|/L and rho=sum p_j², J(f)/L²<=rho+kappa(1-rho) by certified diagonal safety and pairing complex conjugates. Cross terms require no separation of their midpoints: triangle across pair classes is an upper bound even when there are collisions. This is genuinely physical real interference, and why sqrt(2) for generic complex cross does not obstruct this closure.

### B. Uniform strict H-safe profile neighborhood, including equality points

Write m_*=min_{g in K}||g||_2>0 (compactness plus H-unit nonzero). Let coherent infidelity of nonzero g mean 1-max_z|<z|g>|²/||g||². This is continuous on K, since Hilbert convergence controls the supremum of coherent amplitudes uniformly. Put
 gamma=min_{g in K with infidelity>=eta0/16}(1-J(g)),
 with gamma=1 if this compact set is empty.
Then gamma>0, by the strict-safety assumption outside coherent states. Define
 e0=min(1/4, m_* sqrt(eta0)/8, gamma/16)>0.
Every nonzero v with H(v-g)<=e0 for some g in K satisfies sharp F19 strictly unless coherent. Indeed if g's infidelity <eta0/16, its normalized Hilbert distance to a suitably phased coherent is <=sqrt(2eta0/16). The normalized v and g differ by at most 2||v-g||/||g|| <=2e0/m_* <=sqrt(eta0)/4 by the triangle for normalization. Their total distance to that coherent is <sqrt(eta0), so v satisfies the same trace cap. If instead g lies in the gap set, J(v)<=1-gamma+sqrt(2)(2e0+e0²) by expanding the cross polarization and H distance, while H(v)²>=(1-e0)². The choice e0<=gamma/16 and e0<=1/4 makes this strict. No additional assumption about absence of noncoherent local maxima is used.

### C. Full decomposition conclusion and a quantitative profile-dependent separation

Set delta_K=e0/4. Choose D_K large enough that a_K(D_K)<=(1-kappa)delta_K/8 and r_K(D_K)<=kappa-kappa0. If rho<=1-delta_K, then
 H(f)^2/L² >= (1-2a_K)^2 >=1-4a_K >1-(1-kappa)delta_K >=J(f)/L².
If rho>1-delta_K, a dominant profile has p_max>=rho, so after dividing out its coefficient and undoing its Weyl displacement, the resulting state is within H-distance delta_K/(1-delta_K)<=e0 of that profile. Section B handles it strictly unless coherent. Both cases hold for countable l1 sums by the same uniform estimates. A hypothetical maximizing state with J/H²>1 cannot admit any such decomposition with profiles in this certified compact set and separation at least D_K.

If additionally the following explicit profile quantities are finite,
 A1=max_{g in K} int |z| |<z|g>|d²z/(2pi),
 B1=sup_{g,h in K} ||grad W(g,h)||_1 (ordinary real-coordinate gradient),
then there is a simple numerical formula for D_K in terms of certified profile bounds. Markov gives a_K(D)<=2A1/D. The W^{1,1} chain rule for the above Lipschitz phase-harmonic map and a directional integration by parts yield |Fourier(...) (xi)|<=(1+2n)B1/|xi|. Since |xi|>=4nD, this is <=3B1/(4D). Summing the harmonic coefficients gives r_K(D)<=3 B1/(2pi D). Thus it suffices to choose
 D_K >= max{ 16 A1/[(1-kappa)delta_K],
              3 B1/[2pi(kappa-kappa0)] }.
Choose any positive D above this if the displayed values vanish; strictness in the dispersed branch is already from the extra factor of two slack in the tail choice. In practice tighter known Gaussian tail envelopes or cross Fourier moduli replace these conservative moment estimates. This is quantitative based on profile shape/certified gap, not a separation scale depending on the number of profiles or their physical constellation diameter.

For example K may be a compact finite-family closure of profiles with a previously established strict local-family theorem (including coalescing bounded groups if their closure has that property). Its actual H compactness and strictness must be verified, not inferred merely from the number of packet centers, since coefficients can diverge during coalescence. Section 1 gives the singleton vacuum case unconditionally subject to the established trace cap. More generally any compact profile class with the specified certified properties, including a finite list of strict known pure states and coherent rays on their normalization/centering, is allowed. No general compact class of arbitrary unknown profiles is presumed to satisfy F19.

## Remaining global gap

This gives a sharp all-cardinality closure region for sparse arrays and clustered constellations under rigorously stated profile hypotheses. It does not handle an arbitrary critically dense/highly overlapping lattice array, or a decomposition whose individual profiles might themselves violate F19. Grouping into clusters may lose the necessary coherent-amplitude separation, and decomposing arbitrary arrays into residue classes of sparse sublattices is not by itself a proof because their H amplitudes can cancel. The unresolved step in the exact full critical-lattice formulation remains the integrated pure rank-one comparison for overlapping profiles. No numerical search or actual F19 violation is asserted here.

### Why an arbitrary tiny center cluster is NOT a substitute for compact K

For any fixed r>0, the finite coherent span with all centers in the single real segment [0,r] is already dense in H. In Bargmann coordinates and for each fixed n, the polynomial z^n is the H-limit as epsilon->0 of epsilon^(-n)(exp(epsilon z)-1)^n. This is a finite linear combination of coherent symbols exp(j epsilon z) at centers j epsilon, 0<=j<=n, with their Gaussian normalization absorbed into the coefficients. Choose n epsilon<=r. The uniform bound by |z|^n exp(r|z|) is integrable against the H Gaussian, giving H convergence by dominated convergence. Finite linear combinations then approximate all polynomials and hence all H states. Thus any unconditional all-rank theorem based solely on an arbitrarily tiny geometric diameter of a center cluster would already be the full F19 conjecture. Diverging local coefficients and cancellation can encode arbitrary Fock excitations inside that diameter. The certified shape compactness/gap condition in Section 4 is essential.

## Audited sharpening: replace the old trace cap by 2^(-810)

The independent PASS of SHARPER_EFFECTIVE_COHERENT_LOCAL_RADIUS_380_810.md (SHA-256 2F25A2E806DFB9E1D818545DFF97FDC21DDF8B5384ACF9DF23E39737CEA5B45F) supplies the substantially improved rank-free trace-safe radius eta0=2^(-810). All arguments above use the trace cap only through its stated hypothesis and strict equality classification, so this replacement is valid throughout without any further inequality changes. In particular delta=sqrt(eta0)/4=2^(-407) in Section 3, and the spacing threshold becomes

  d_* = sqrt(8[log 20 + 407 log 2]) < 48.

The last strict inequality follows even from elementary upper bounds log 20<3, log 2<0.7: 3+407(0.7)=287.9<288. Thus a minimum center separation of 48 in coherent coordinates (48 sqrt(2) in physical dimensionless q,p coordinates) rigorously suffices for sharp F19 for ANY absolutely summable coherent constellation, of arbitrary size, with all coefficient phases. The weighted overlap/real interference certificates often give better array-specific spacings. The previously huge universal threshold is superseded. In Section 4 take the refreshed e0=min(1/4,m_* 2^(-408), gamma/16), delta_K=e0/4, where gamma is the certified K-gap on coherent infidelity>=2^(-814) (or gamma=1 if this set is empty). This uses sqrt(eta0)/8=2^(-408) and eta0/16=2^(-814). All profile-tail and Fourier-carrier formulas remain unchanged. The compact K-safe assumptions and unresolved dense/overlapping-array regime also remain unchanged.

## Final audited local-cap update: uniform separation 33

The final independently audited Appendix 6B–C of SHARPER_EFFECTIVE_COHERENT_LOCAL_RADIUS_380_810.md (SHA-256 4713313C9907C21E9C1C61AB869A1B940303F3BCDEC90C1DDDAEAB5C82A9C32A) proves the stronger direct cap 2^(-157) and rank-free trace cap eta0=2^(-364), with the same strict equality classification. This supersedes the preceding numerical-cap updates. Thus in Section 3 use delta=sqrt(eta0)/4=2^(-184), giving

  d_* = sqrt(8[log 20 + 184 log 2]) < 33

(even log 20<3 and log 2<0.7 give d_*²<1054.4<1089). Consequently a minimum coherent-coordinate separation of 33 (physical dimensionless quadrature separation 33 sqrt(2)) suffices uniformly for the entire absolutely summable coherent constellation class. For Section 4 use e0=min(1/4,m_* 2^(-185), gamma/16), gamma computed on coherent infidelity>=2^(-368), delta_K=e0/4. All profile proof identities and the original unresolved dense/overlapping class are unchanged. No claim is made that 33 is optimal or that further local constant tuning resolves the global problem.
