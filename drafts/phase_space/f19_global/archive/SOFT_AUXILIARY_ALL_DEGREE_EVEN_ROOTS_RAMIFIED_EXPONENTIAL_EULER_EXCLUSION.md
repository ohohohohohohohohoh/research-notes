# All-degree unsqueezed even-root soft-Euler exclusion: a square-root obstruction and ramified exponential monodromy

24 December 2026. Private F19 research, continuation of SOFT_AUXILIARY_MULTIROOT_SQUARE_SIMPLE_EXPOSED_ROOT_EULER_MONODROMY_EXCLUSION.md and SOFT_AUXILIARY_ALL_EVEN_ROOTS_THROUGH_DEGREE_240_AND_ALGEBRAIC_GATE.md. **This removes the earlier finite-degree restriction on the actual auxiliary stationary problem for polynomial squares. It is not a proof of S=1 or the unrestricted auxiliary inequality.** No computer root computation is needed.

**Theorem.** For every nonconstant complex polynomial P with at least one nonzero root, and F=P², the actual auxiliary Euler equation for Phi_c=cT+(1/3−c)M−I cannot hold for any finite c. Scalar multiples and physical Weyl displacements are included by invariance. Thus no unsqueezed polynomial square other than monomials can be an auxiliary maximizer, of ANY finite degree or ANY even-root multiplicity pattern. Polynomial squares here are exactly the Bargmann polynomials with all roots of even multiplicity, up to scalar. Monomials, mixed odd multiplicities, quadratic Gaussian factors, and infinite rank are not included.

## 1. At least one simple root of Q at every pair of indices

Let d≥k≥1 and
 Q(u)=Q_{k,d}(u)=sum_{j=0}^k (2j)! binom(k,j)binom(d,j) u^{k−j}.
We need only ONE simple root, not the conjectured stronger statement that all roots are simple. Q(0)=(2k)! binom(d,k)>0, so all roots are nonzero.

Put y(v)=sum_{j=0}^k [(-k)_j(-d)_j(1/2)_j/j!] v^j, where the parentheses denote the rising factorial. Then Q(u)=u^k y(4/u), since (2j)!=4^j j!(1/2)_j. Writing theta_v=v∂_v, the defining consecutive-coefficient ratio proves the exact differential equation
 theta_v y = v (theta_v−k)(theta_v−d)(theta_v+1/2)y.
There is no remainder at termination because the factor theta_v−k kills the degree-k term. Under the reversal u^k y(4/u) this becomes, with theta=u∂_u,
 u(k−theta)Q = −4 theta (k−d−theta)(k+1/2−theta) Q.                    (1)
The leading ordinary third-derivative coefficient is nonzero at each u≠0. Therefore no nonzero root can have multiplicity at least three: the zero initial conditions Q=Q'=Q''=0 at an ordinary point would give the identically zero ODE solution by uniqueness.

Suppose Q had no simple root. Its roots are then all double, so Q=V² with V monic, square-free, of positive degree m=k/2. At every root a of V, setting Q=Q'=0 in (1) gives
 a Q'''(a) = (2k−d−5/2) Q''(a).
Indeed theta²Q=a²Q'' and theta³Q=a³Q'''+3a²Q'' there. From Q''(a)=2V'(a)² and Q'''(a)=6V'(a)V''(a), and V'(a)≠0, we get
 3a V''(a) − (2k−d−5/2)V'(a)=0.
The polynomial 3uV''−(2k−d−5/2)V' has degree at most m−1 and vanishes at all m distinct roots of V, so it must vanish identically. Its leading coefficient is m[3(m−1)−(2k−d−5/2)], which is nonzero: 3(m−1) is an integer and 2k−d−5/2 a strict half-integer. Contradiction. Hence Q_{k,d} always has at least one simple, nonzero root. This does NOT assert square-freeness of the whole polynomial.

## 2. Actual inverse branches at a root of arbitrary multiplicity

Normalize P monic with d=deg P≥1 and N=2d. Choose r a nonzero root of greatest modulus, of multiplicity k. Then 2r is not a root. Use the exact rational Euler kernels of the earlier monodromy note:
 P(m+b)P(m−b)=sum c_{2j}(m)b^{2j},
 R(m,w)=sum (2j)!c_{2j}(m)c_{2j}#(w),
 S(z,w)=sum_{l=0}^N (-1)^l/l! F^{(l)}(z)F#^{(l)}(w),
 B_j(m,w)=sum_{l=j}^N (-1)^l/l! binom(l,j)P^{(l−j)}(2m)F#^{(l)}(2w).
For h=Pq, the L term is the midpoint integral with e^{−3|m|²}2S(2m,2bar m)/R(m,bar m) times sum B_j q^{(j)}(2m). The E term has e^{−3|m|²}S(2m,2bar m)²/R(m,bar m)² times a fixed polynomial jet of q at m. The other Euler terms are finite jets at zero. Refer to §§1–2 of the audited companion note for these exact formulas and polar-angle residue/Cauchy transforms on bounded carriers.

Write P(z)=(z−r)^k P_*(z), A=P_*(r)≠0. As w→infinity, uniformly for bounded v,
 R(r+v/w,w)/(A² w^{N−2k}) → Q_{k,d}(v²).
This is the coefficient expansion proved in the degree-240 note. Equivalently, with delta=m−r and v=delta w, the polynomial in v obtained from delta^{N−2k} R(r+delta,v/delta) tends to A² v^{N−2k}Q(v²). Here N−2k≥0, so the expression is a polynomial after the indicated multiplication: the coefficient of w^{N−2j} carries the needed delta^{2(k−j)} zero order for j≤k. Its nonzero roots lambda of Q(v²) describe exactly 2k branches of w over m near r tending to infinity. To verify the count, the polynomial R(r,w) has degree exactly N−2k: c_{2j}(r)=0 for j<k and c_{2k}(r)=(−1)^k A², leading term nonzero. Uniform convergence in v around each nonzero lambda and Rouché, together with the degree N and this degree N−2k at delta=0, exhaust all diverging roots. Thus every divergent branch satisfies v→lambda≠0; branches at repeated lambda may be algebraic Puiseux rather than single-valued in delta. The squarefree factors of R and their multiplicities permit algebraic residues of arbitrary finite order. The physical angle coordinate x=mw tends to infinity on the divergent branches, so conversely all 2k roots near r for x→+infinity are counted, and lie inside the polar circle. For this last assertion use m=r+v/w and w=x/m, hence m=r+O(1/x); or write the polynomial in v=(m−r)x/m near bounded v and use the same limiting expansion and Rouché. Coincident branches are counted with multiplicities.

By §1, at least one lambda is simple in Q(v²). Fix it, with lambda≠0. The associated tail is a single unramified *simple* polar pole and all other branches tend to different lambda. As in the earlier proof in t=2m its inverse has x(t)=2r lambda/(t−2r)+O(1), w(t)=2lambda/(t−2r)+O(1). At fixed x the denominator derivative is asymptotic to
 A² w^{N−2k+1} 2lambda Q'(lambda²) ≠0.
Its full L Cauchy density after integrating q derivatives by parts equals
 f_lambda(t)=exp(−3x(t)) U_lambda(t),
where U_lambda is meromorphic with a pole of exact order 2N+2k+1 and nonzero leading coefficient. For completeness the simple-pole multiplier a=2S/(m R_z^(x)) has order w^{2k−1}, B_j order w^{N−j} (leading coefficient nonzero because F(2r),P(2r)≠0), and dt/dx inverse contributes x' of order w². Each transfer derivative on exp(−3x) increases the pole order by 2, whereas transfer onto meromorphic coefficients increases order only by 1. The unique highest order is attained by the j=N term, yielding the claimed nonzero coefficient.

## 3. Ramified tails and noncancellation even when other roots are multiple

We explain why no square-freeness assumption on the other lambda is necessary. Take the compact holomorphic moment carriers of the companion note, built by x-angle residues. On each physical tail x≥X, no new discriminant/zero-collision values arise beyond sufficiently large X (use squarefree parts over the rational-function field in x). A pole that remains multiply repeated along a branch has finite-order residue, obtained by derivatives of its rational numerator and of the test; hence its contribution still has the form of a finite jet of q evaluated at t=2m(x) (or t=m(x) for E), with algebraic coefficients in x. A repeated lambda can have several branches separating by Puiseux terms. Each regular projected tail is an algebraic path with only finitely many projection critical points unless t is constant. A divergent tail at the chosen nonzero r cannot be constant, since R(r,w) is nonzero polynomial with leading coefficient from c_{2k}(r). Increase X to avoid all critical points. After changing variables to t, the derivatives of q can be transferred to the density by finitely many integrations by parts as before, with boundary terms at x=+infinity zero by Gaussian e^{−3x} versus algebraic growth. Each density, including higher-order and Puiseux tails, thus has form
 exp(−3x_j(t)) U_j(t),
where x_j and U_j are meromorphic on a finite ramified local coordinate cover about t0=2r, allowing U_j identically zero. All these claims follow directly from algebraic residue formulas and the algebraic inverse branch t↦x, since no differential equation for the actual nonrational soft mask is assumed. No assumption of simple poles on these *other* branches is made.

Let t−t0=z^ell be a common ramified coordinate, choosing sufficient positive integer ell for all finitely many local algebraic branches in the moment carriers of BOTH sides, including any densities generated while continuing from the exterior. Their Laurent expansions in z converge with a finite principal part. Thus every exponential density on this cover can be grouped as
 exp(B_j(z^{-1})) A_j(z),
where B_j is a polynomial in z^{-1} with zero constant term, and A_j is meromorphic near z=0: absorb the exponential of the analytic part into A_j.

**Elementary noncancellation lemma.** For pairwise distinct polynomials B_j of this kind, the functions exp(B_j(z^{-1})) are linearly independent over the field of meromorphic germs at z=0. The statement includes B_j=0. To prove, suppose a finite relation with at least one nonzero meromorphic coefficient. Choose a ray z=ρe^{iθ} that avoids the finitely many angles where the real part of the leading term of any difference B_i−B_j vanishes. Along this ray and for all sufficiently small ρ, the real parts of the finitely many polynomials are strictly ordered, with unique largest among the nonzero coefficients. For every other term, the ratio of its exponential to that largest decays faster than any power of ρ, because the real difference has strict negative leading power. The ratio of two nonzero meromorphic germs has only finite-order growth or decay. Divide the relation by the unique largest term, take ρ→0, and get 1=0. This proof also allows cancellation/grouping among terms with identical principal parts before applying the lemma. In particular a finite sum with one nonzero singleton coefficient belonging to a nonzero principal part cannot be meromorphic. No claim about arbitrary holomorphic/essential coefficients is needed.

## 4. Use monodromy, not absolute bounds on a chosen branch

The Euler equality of holomorphic polynomial moments gives equality of exterior Cauchy germs, including the finite jets at zero, as before. Continue both to a small loop about t0=2r using the local residue crossing formula of §2 of the companion monodromy note. Choose loop transverse to the algebraic arcs and avoiding other critical values/endpoints. Each actual L tail at r is oriented into t0 for increasing positive x; sufficiently near t0 it crosses each small circle once, since t(x)=t0+const/x+o(1/x) with nonzero const and differentiable algebraic expansion at infinity. If some paths overlap, use the sum of their local densities. Interior crossings change the continued Cauchy germ by ±2πi times the corresponding density, with a common sign for all inward tails. Iterate enough laps (ell suffices after enlarged if necessary) that all algebraic branches in the local sheets return. The value changes from any previously added densities on the exterior-to-loop path now cancel exactly, even when essential: they are meromorphic times an exponential of a meromorphic function on this cover and therefore single-valued after the returning laps. Fixed endpoint jets are rational and have no change. The remaining monodromy is a finite sum of crossing densities on the returning sheets.

Every E crossing density near t0 is meromorphic on this cover: its physical test is at t=m, and the coefficient of the highest w^N in R(t,w) is F(t). Because F(t0)≠0, it cannot have any divergent x inverse branch there. The L contributions at bounded x likewise have meromorphic densities; in a sufficiently small disk they lie on finite-x sheets. Small original x discs and the mass/H jets at zero have no singularity there.

Among all diverging L sheets the selected simple lambda has its own singleton principal part
 B_lambda(z^{-1}) = −6r lambda z^{-ell},
with nonzero A_lambda from §2. There can be no identical principal part from another root lambda'≠lambda, as their coefficient at z^{-ell} differs. The selected tail is unramified in t, so its winding contribution is exactly the nonzero common-sign integer multiple of f_lambda, with no permutation. Other possibly ramified tails may supply several different principal parts or cancel within their own groups, but none can cancel this singleton: their limiting scaled values lambda' differ, are preserved under local sheet continuation, and Q(v²)'s selected root is simple. Single-valued terms previously introduced on the approach have zero net change, as just explained.

Equality of the Euler Cauchy germs would therefore force the finite sum of grouped essential monodromy densities to be meromorphic on the common local cover. This contradicts the elementary noncancellation lemma due to the selected nonzero singleton. The desired actual Euler nonstationarity holds for every c and every polynomial square with a nonzero root, with no degree or multiplicity restriction. This is the all-degree extension of the earlier modular-certificate theorem.

**Remaining:** no exclusion of nonmonomial unsqueezed polynomials with at least one odd root by this rational-denominator argument, no general quadratic Gaussian factor or infinite stellar rank, and no solution of the original full-state S=1. The stronger arithmetic assertion that Q is square-free for every pair remains unproved and is no longer required for this actual auxiliary exclusion.
