# Universal physical terminal law: all simple stars, no stellar-rank restriction

Private working theorem, 24 Dec 2026. Retain PHYSICAL_TERMINAL_FOURIER_CURVATURE_AND_SOFT_RATIO_1_27.md, PHYSICAL_SOFT_TERMINAL_SIMPLE_STAR_LOG_AND_RATIO_1_27.md and ORIGINAL_WIGNER_EXCESS_TERMINAL_RATIO_ZERO.md conventions. For any nonzero pure Bargmann state with finite H=0.5 int p dmu, p(z)=exp(-|z|²/2)|F(z)|, dmu=d²z/pi:

* If F has no simple zeros, p belongs to H²; the previous curvature terminal theorem applies.
* If F has at least one simple zero, including infinitely many arbitrarily clustered or escaping simple zeros, the sum C=sum over simple stars z_i of exp(-|z_i|²)|F'(z_i)|² satisfies 0<C<infinity, and
      A_r(T-M) ~ C r⁴ log(1/r),
      A_r(I-M/3)/A_r(T-M) -> 1/27,
      A_r(J-M)/A_r(T-M) -> 0.
Thus the physical terminal ratios hold for every finite-H noncoherent pure state. No all-scale monotonicity or global F19 solution follows.

## 1. A uniform local holomorphic modulus bound

Choose a shifted unit-square tiling with no root on a tile boundary (a countable forbidden shift in each coordinate). Centers x have disjoint tiles contained in |z-x|<=1. Write local holomorphic G_x(v)=exp(-|x|²/2-conj(x)v) F(x+v); p(x+v)=exp(-|v|²/2)|G_x(v)|. Let M_x=sup_|v|<=4 |G_x(v)|. The ordinary Bargmann reproducing kernel and absolute integration give p(w) <= int exp(-|w-y|²/2) p(y) dmu(y), since F is in the Fock Hilbert space. Consequently
   M_x <= e^8 int exp(-((|x-y|-4)_+)²/2) p(y)dmu(y).
The sum over translated unit-lattice x of the Gaussian envelope is uniformly bounded for all y; hence sum_x M_x < infinity by positive Tonelli. This assumption is available on the full finite-H space, without optimizer localization.

In disk radius 4 divide G_x by disk Blaschke factors b_a(v)=4(v-a)/(16-conj(a)v) for all n zeros a in open radius 2, counted with multiplicity. The quotient g is holomorphic in radius 4 and has |g|<=M_x there, by maximum modulus on the boundary (factors have modulus one). It is nonzero in radius 2. On |v|<=1, log(M_x/|g|) is nonnegative harmonic. Interior positive harmonic gradient estimate |grad log(M_x/|g|)|<=C log(M_x/|g|) follows directly from the Poisson kernel on a fixed-radius disk centered at v. Therefore |grad |g||+Delta|g| <= C M_x: Delta|g|=|g'|²/|g| and e^-u u² and e^-u u bounded for u>=0. Also |g|<=M_x.

For each factor, on |v|<=1, |a|<2, have |b_a|<=q=6/7, |b_a|>= (2/9)|v-a|, |grad |b_a||<=C, and Delta|b_a|=|b_a'|²/|b_a|<=C/|v-a|. The constants are numerical, independent of the zero or tile. At its zero the distributional formula has no Dirac atom, because the boundary flux on a small circle is O(radius); it is locally integrable. Product differentiation of |g| prod |b_a|, and the smooth Gaussian, now gives on the tile
   |Delta p(x+v)| <= C M_x [1 + q^(n-1) sum_{j=1}^n 1/|v-a_j|],       (1)
interpreting the empty sum as zero. Indeed terms not containing a single-factor Laplacian are bounded by constants times q^n + n q^(n-1) + n(n-1)q^(n-2), uniformly bounded. Local gradients are bounded by C M_x by the same first-order formula. The inequality holds a.e. and for the locally integrable distributional Laplacian, with no atoms even at multiple zeros (p is locally Lipschitz, small-circle derivative bounded).

If there are no simple zeros, group factors by root multiplicity m>=2. Then Delta |b_a|^m = m² |b_a|^(m-2)|b_a'|² <= C m² q^(m-2), since the holomorphic power has that modulus. The first-derivative bound similarly C m q^(m-1). Each product Laplacian term is bounded by C M_x times q^(n-2) times a sum of at most n², and derivatives of g and the Gaussian are harmless. Thus |Delta p|<=C M_x on every tile in this case. Since sum M_x<infinity, Delta p in L²; p in L² already and the Fourier characterization yields H². This proves the first claim including infinite multiple roots.

## 2. A universal logarithmic heat bound and summable star strength

Write h_x=1_tile Delta p as a function on the whole plane. For 0<tau<=1/2, Gaussian P_tau and the local singularity estimate used in the finite-simple-star theorem give, uniformly for a at distance <=2 from tile center,
   ||P_tau(1_tile/|.| shifted to x+a)||₂ <= C sqrt(1+log(1/tau)).
For clarity, truncate 1/|w| to |w|<=3 since tile-vs-root distance<=3; it is dominated by a fixed smooth compactly supported radial cutoff times 1/|w| equal 1 on radius 3. Positivity of heat and prior radial estimate prove the uniform claim after translation. The nonsingular part bounded by C M_x on each tile has L² norm <=C M_x. From (1), triangle inequality and uniformly bounded n q^(n-1),
   ||P_tau h_x||₂ <= C M_x sqrt(1+log(1/tau)).                       (2)
Also ||h_x||₁<=C M_x by integrability of truncated 1/|w|. It follows that Delta p=sum h_x in L¹ and P_tau Delta p=sum P_tau h_x in L² by convolution and (2).

At a simple root a in its assigned tile, c_i=e^(-|a|²/2)|G'_x(a)| <= C M_x q^(n-1): use the derivative of its own factor and bounds on all other factors, since |a|<=1. Thus the sum of c_i² in one tile is at most C M_x² n q^(2n-2)<=C M_x². Globally C_star=sum c_i² <= C sum M_x² < infinity; if simple root exists, C_star>0.

## 3. Exact asymptotic, not just an upper estimate

Let K be the union of any growing finite centered box of tiles and h_K=1_K Delta p. Its boundary contains no zeros by grid choice. Thus only finitely many zeros meet closure of K. At simple roots inside K, local Delta p=c_i/|z-z_i|+bounded function from analytic factorization; at multiple roots, Delta p bounded. Away from these roots in compact K the function is bounded. Hence h_K is a sum of finitely many disjoint smooth cutoff simple-star singularities and an L² remainder. The previous radial heat computation implies
   ||P_tau h_K||₂ / sqrt(log(1/tau)) -> sqrt(sum_{i:z_i in K} c_i²).
For the complementary tail, (2) gives normalized L² norm at most C' sum_{x outside K} M_x eventually, with absolute numerical C'. Apply the reverse and ordinary triangle inequalities, send tau->0 for fixed K, then K exhausting all tiles. The summability of M_x and c_i² yields
   ||Delta P_tau p||₂² / log(1/tau) -> C_star.
The same uniform majorant (2) gives ||Delta P_tau p||₂² <= C_f [1+log(1/tau)], including all infinitely many simple stars.

Use the exact spectral remainder
   A_r D / t² = (1+t) int_0^1 (1-v)||Delta P_(vt/2)p||₂² dv - M,
   D=T-M, t=r²/(1-r²).
Divide by log(1/t). The uniform bound supplies integrable majorant C_f(1+log(1/v)); dominated convergence gives limit C_star/2. Since t²/r⁴->1 and log(1/t)/log(1/r)->2, conclude A_rD/(r⁴ log(1/r))->C_star (when simple star exists).

## 4. Close both actual physical ratios by finite-annulus capture

For arbitrary finite K and alpha in (0,1), take disjoint simple-star annuli r^alpha<=|x-z_i|<=delta_i for roots in K, avoiding other zeros. The earlier local uniform analytic jet argument is unchanged: it used just isolated fixed roots and the global Fock growth bound, not a globally finite number of roots. Their instrument-weighted D integral, divided by r⁴ log(1/r), tends to alpha sum_{i in K} c_i². On each such annulus the actual original (J-M)/D tends uniformly to zero by the strong centered quadratic jet and the original shape lemma; actual soft X/D tends uniformly to 1/27. The global established |X|<=K0 D and 0<=J-M<=K1 D bound the complements by a constant times their actual D mass. First send r->0, then K exhausting and alpha increasing to 1. The normalized residual D fraction approaches zero, proving both limits for arbitrary simple-root sets. In the no-simple-root class H² was proved, and the previous exact pointwise curvature/Scheffe theorem applies unless F is coherent (zero D, Y, X). All steps concern the genuine physical filter.

This advances the localization endpoint for the very infinite rank states left by prior optimizer classification. It does not rule out an interior maximum or prove the required generator sign. No external posting.
