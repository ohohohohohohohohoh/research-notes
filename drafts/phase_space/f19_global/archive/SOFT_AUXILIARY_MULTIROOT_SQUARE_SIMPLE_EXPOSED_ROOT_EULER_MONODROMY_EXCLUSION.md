# Genuine multiroot soft-Euler exclusion by algebraic tail-pole monodromy
Private F19 progress, 24 December 2026. **Auxiliary ambient-stationarity exclusion, not an original J/H² endpoint theorem.** This extends the earlier radial even translated-power proof to polynomials of actual multiple distinct roots and does not assume K is radial. No numerical estimates or conjectured upper bound on c are used.

**Theorem.** Let F(z)=P(z)² with a nonconstant monic complex polynomial P of degree d, N=2d. Suppose P has a simple root r≠0 such that 2r is not a root of P. More specifically it suffices that a maximal-modulus root of P is simple. Then F, and its physical Weyl displacement orbit, cannot be stationary for the actual auxiliary functional Phi_c=cT+(1/3−c)M−I for ANY finite c. Thus all unsqueezed polynomial squares with squarefree P, and many with mixed multiplicities, are excluded as actual noncoherent auxiliary maximizers. The proof does NOT treat arbitrary odd-multiplicity roots, arbitrary quadratic Gaussian factors, or every multiple-root pattern.

## 1. Exact Euler rational kernels

Use precisely the conventions of SOFT_AUXILIARY_EVEN_TRANSLATED_POWER_EULER_EXPONENTIAL_TYPE_EXCLUSION.md. The measure dμ=d²m/π and K(m)=∫p(m+b)p(m−b)dμ(b), p=e^{−|z|²/2}|F(z)|; M=||f||², H=∫p/2, T=H², w is physical Wigner in midpoint coordinates and I=∫w²/K. At stationarity, for every entire finite-H test h,
 M_s(h,f)+(c−1/3)<h,f> = (cH/2) ∫ (bar F/|F|)A_h + (1/4) ∬ p(v) s((u+v)/2)² (bar F/|F|)(u) A_h(u),
with M_s(h,f)=2∫s w_hf, s=w/K, in these dμ measures. Test h=P q for any holomorphic polynomial q. The phase cancels exactly: (bar F/|F|)A_h=e^{−|u|²/2} overline{P(u)} q(u) off the finitely many roots. Thus the M and first H terms are finite jet functionals at zero.

Let P#(w)=overline{P(bar w)}. Introduce polynomials
 P(m+b)P(m−b)=sum_{j=0}^d c_{2j}(m)b^{2j},
 R(m,w)=sum_{j=0}^d (2j)! c_{2j}(m)c_{2j}#(w),
 S(z,w)=sum_{l=0}^N (−1)^l/l! F^{(l)}(z)F#^{(l)}(w).
Then K=e^{−|m|²}R(m,bar m), by exact Gaussian b moments, and Wigner w=e^{−2|m|²}S(2m,2bar m). In particular R(m,bar m)>0 on the entire physical plane since c_{2d}=(−1)^d. Define
 B_j(m,w)=sum_{k=j}^N (−1)^k/k! binom(k,j) P^{(k−j)}(2m) F#^{(k)}(2w).
The left L(q)=M_s(Pq,f) is
 L(q)=2∫e^{−3|m|²} [S(2m,2bar m)/R(m,bar m)] sum_{j=0}^N B_j(m,bar m) q^{(j)}(2m)dμ(m).                   (1)
The second right term E(q), after (u,v)=(m+b,m−b) with Jacobian 4, is
 E(q)=∫e^{−3|m|²} [S(2m,2bar m)/R(m,bar m)]² sum_{j=0}^N D_j(m,bar m) q^{(j)}(m)dμ(m),                         (2)
where D_j are some fixed polynomials. To verify that its jet order is ≤N, use the Gaussian b integral of
 P(m−b) P#(bar m−bar b) P#(bar m+bar b) q(m+b).
The polynomial in bar b has degree ≤N and a Gaussian holomorphic moment pairs exactly with at most N derivatives of the entire holomorphic product (then Leibniz). This proves (2) with no assumptions on q except polynomial. The only structural differences essential here are R versus R² and evaluation at 2m versus m. The mass and first H contributions need not be computed explicitly.

## 2. Holomorphic moment carriers and their continuation

Put x=|m|². The polar decomposition in these measures replaces each m integral with
 ∫_0^∞ e^{−3x} dx (1/(2πi)) ∮_{|z|=√x} rational_kernel(z,x/z) test(z) dz/z.                                (3)
For (1) test means the displayed q_j(2z), for (2) q_j(z). For each positive x there are no poles on this circle. All its inside poles lie at zero or among the roots of R(z,x/z). Their projected paths in z as x varies are algebraic; this statement permits repeated factors, ramification and coincidence at finitely many exceptional x. The contour residues of finite order are polynomial jets of q with algebraic coefficients of x, since all rational coefficients are polynomial in x,z.

Here are the compactness and analytic continuation details needed later.
* Near x=0 retain the original integral over the circles of radius √x. Its moment carrier is entirely in an arbitrarily small disk (or twice that disk for (1)) and its Cauchy transform is holomorphic outside it: for |ζ| sufficiently large replace polynomial q by 1/(ζ−z) in the test. Local holomorphy and the convergent moment series follow from bounded denominator in the original physical integral.
* For x large, all nonzero inside poles are in fixed small disks around the roots of P. Indeed c_0(z)=F(z), deg c_{2j}=N−2j, leading coefficient (−1)^j binom(d,j). Outside a sufficiently large fixed disk in z and for |z|≤√x, one has |w|=|x/z|≥√x, and R=c_0(z)c_0#(w)[1+O(x^{-2})] uniformly. Inside any fixed disk away from z=0, R(z,x/z)/(x/z)^N tends locally uniformly to F(z). Near zero, if zero is not a root, the same uniform estimate on punctured small disks excludes poles, because |w|≥x/const and F(z) is bounded away from zero. This proves the assertion, including the possibility of root zero. Algebraic branches and their jet coefficients have only power growth in x as x→∞, by convergent Puiseux expansions at infinity. Thus their e^{−3x} tails define finite jet measures on bounded carriers. Origin residues are also algebraic in x and have the same decay after the e^{−3x} factor.
* On a compact interval ε≤x≤X, factor the polynomial R(z,x/z) over C(x) and take its squarefree part in z, excluding any factors independent of z. Its exceptional leading-coefficient, zero-collision and discriminant values of x form a finite set (a factor independent of z cannot vanish at physical x). If two or more inside poles coalesce at x0>0, the sum of their residues on a fixed enclosing group contour is holomorphic in x near x0 for polynomial q; equivalently the original physical contour can be held fixed in a small complex neighborhood of x0 because its denominator is nonvanishing there. Integrating this holomorphic angular integral in x permits small complex detours around exceptional values without changing the polynomial moments, with poles continued along the detours. Poles can also be stationary constants in z; these terms give fixed finite jets with coefficients integrated in x. Nonconstant algebraic branch paths may, after further finitely many such detours in x, be assumed regular under projection to z on each compact subarc. Their critical x-values are finite because a nonconstant algebraic derivative has finitely many zeros, and contours near a regular x can be similarly deformed. At bounded x, after these deformations the pole trajectories and all algebraic coefficient functions stay away from their singularities along the chosen integration paths.
Thus each moment functional has an exterior Cauchy germ L((ζ−·)^{−1}) or E((ζ−·)^{−1}), defined *after* these residue deformations, not by inserting a singular test into the original 2D plane integral. It is holomorphic for |ζ| above a finite radius and its convergent power series is the polynomial moments; finite jets are included by differentiating the Cauchy kernel in its second variable. In particular the Euler identity forces equality of these exterior germs including the rational mass and H germs.

On any regular projected branch with test variable t=2z for L or t=z for E, change to that variable and integrate by parts finitely many times. This turns the integral into an ordinary Cauchy transform along a path in t of a holomorphic density f(t), plus fixed rational endpoint jets. Each density is a finite sum of an algebraic function in t multiplied by exp(−3x(t)), where x(t) is the algebraic inverse branch; all t derivatives retain this form on the branch. On an infinite-x tail terminating at a root, the integration-by-parts boundary terms at infinity in x vanish for polynomial tests, since the test derivatives are bounded on the compact t carrier, all algebraic derivatives grow at most polynomially in x, and e^{−3x} dominates. For a constant t branch keep its rational jets. For small x keep the original holomorphic-off-disk term.

We will use only the following elementary facts about continuation. Across an interior regular arc, the Cauchy germ can be analytically continued by deforming the arc past its kernel pole; the two local expressions differ by ±2πi f(ζ), by the residue theorem. This permits continuation from the exterior to a point in any chosen sector away from the finitely many exceptional values and endpoints: the paths are piecewise algebraic (hence can be crossed transversally a finite number of times; overlapping arcs are handled by their sum). For a small loop about a specified endpoint t0 avoiding all other exceptional points, the change consists of the sums of these crossing densities on their continuing sheets. After finitely many whole laps every algebraic branch returns to its sheet. A branch for which x(t) stays finite near t0 has density at worst power growth, since an algebraic function has a convergent finite-ramification Laurent expansion and exp(−3x(t)) stays bounded. An inverse branch that diverges meromorphically (unramified) at t0 may have essential exponential growth, but the density on that branch is *single-valued* locally. Previously added density terms during continuation from the exterior have zero change after sufficient laps (including such unramified essential terms); this is why no global choice of slits enclosing particular projected paths is required. Compact arcs from bounded x can, in a sufficiently small disk about t0, lie only on finite-x branches, as the diverging and finite branches separate there. This makes their local monodromy at most power-bounded. These facts use the standard local Cauchy residue identity, not an assertion that the Cauchy integral converges on its carrier.

## 3. At the simple root, two genuine divergent inverse branches

Take a simple root r≠0 with 2r not a root. Let A=P'(r)≠0. The center/relative coefficients obey c_0(r+δ)=A²δ²+O(δ³), c_2(r)=−A². Also c_0#(w)=w^N+O(w^{N−1}) and c_2#(w)=−d w^{N−2}+O(w^{N−3}). Write m=r+v/w. Uniformly on compact v,
 R(r+v/w,w)/w^{N−2} = A²(v²+2d)+O(1/w).
All higher c_{2j} terms are lower orders. The two limiting simple roots λ_±=±i√N produce convergent analytic branches m=r+λ_±/w+O(w^{-2}) via the implicit function theorem. They describe ALL w→∞ branches over m near r, since degenerate c_0 has exactly two roots there counted with multiplicity (uniform R/w^N→F and Rouché). Along x=mw→+∞ these give inside poles
 m_±(x)=r+r λ_±/x+O(x^{-2}),   w_±(x)=x/m_±(x).
Equivalently with t=2m, t0=2r, the two unramified inverse branches have
 x_±(t)=2r λ_±/(t−t0)+O(1),  w_±(t)=2λ_±/(t−t0)+O(1).
The existence of the analytic inverse in 1/x and the displayed meromorphic inverses follows from r λ_± nonzero. Holding x fixed while differentiating the denominator,
 R_z^(x)(m)=R_m(m,w)−(w/m)R_w(m,w)
           =2A² λ_± w^{N−1}(1+O(1/w)).
For the first term this follows by differentiating c_0 near r; c_2 and higher terms are lower. For the second, w R_w=O(w^{N−2}) on these branches, since c_0(m)=O(w^{-2}), and m→r≠0. Thus each tail pole is simple for all sufficiently large positive x.

## 4. The L tail densities are nonzero essential functions

The simple-pole residue of (1),(3) on one of these branches is
 ∫_X^∞ e^{−3x} a(x) sum_{j=0}^N B_j(m,w) q^{(j)}(2m) dx,
 a(x)= 2 S(2m,2w)/(m R_z^(x)(m)).
Since F(2r)=P(2r)²≠0, S(2m,2w)=F(2r)(2w)^N(1+O(1/w)), hence a(x)=a_0 w(1+O(1/w)) with a_0≠0. Similarly from the explicit B_j formula,
 B_j(m,w)=(−1)^j binom(N,j) P(2r)(2w)^{N−j}(1+O(1/w)).
The highest w power is uniquely from k=j in that sum; all leading constants are nonzero. Change to t=2m. Then x'(t) is asymptotic to a *nonzero* constant times w², since x(t) has a simple pole and w(t) a simple pole. For j=0,…,N the raw coefficient of q^{(j)} in dt is
 e^{−3x(t)} a(t) B_j(t) x'(t)
   =e^{−3x(t)} (nonzero constant) w^{N−j+3}(1+O(1/w)).
The algebraic parts are meromorphic at t0. Each transfer derivative from q to the density acts, to leading order, on e^{−3x(t)}, multiplying by −3x'(t) of order w², which dominates the derivative of a meromorphic pole (increases its order by only 1). Hence after j integrations by parts the j-th contribution to the sign-adjusted Cauchy density has order e^{−3x(t)} w^{N+j+3}. The unique largest power occurs at j=N, with nonzero leading coefficient. The full density on this tail therefore is
 f_±(t)= e^{−3x_±(t)} U_±(t),
where U_± are meromorphic near t0 with a pole of *exact order 2N+3*, nonzero principal coefficient, and no branching.
The algebraic factors, orientations, and transfer signs cannot cancel this unique leading term on a branch. The two branches themselves have distinct exponential pole parts in their exponents, of opposite sign.

## 5. Contradict the Euler Cauchy-germ monodromy

Choose a sufficiently small disk about t0=2r containing no root of P (other than the corresponding r in the L variable, which is not in the E variable). The only divergent x branches of the L density near t0 are the two in §3. All divergent x branches of E occur at its *undoubled* stellar roots; none can occur here by §2. Thus every E crossing density in the disk is power-bounded on its finite-ramified local sheet. All other L crossing densities likewise are power-bounded. The mass and first H germs are rational jets at zero and are analytic near t0 (r≠0).

The two L tail arcs approach t0 from distinct tangent rays because m_±(x)=r+r λ_±/x+O(x^{-2}). For a sufficiently small circular loop around t0 each arc crosses that circle exactly once and transversally, oriented into t0 as the real x increases. Additional bounded-x arcs can be treated by smaller generic loop radius. Continuing the equal Euler germs to this loop and around it a positive finite number of laps returning all algebraic sheets, the full change of L contains exactly
 ± 2πi k [ f_+(ζ)+f_−(ζ) ]
for the two tail terms, where k is the positive number of laps; the common sign depends on the contour crossing convention but is immaterial. Their winding signs are the same since both are oriented toward t0. All contributions of bounded-x branches and fixed endpoint jets are at most power-bounded. Any density terms introduced during the initial continuation have zero change after these laps by §2: the two infinite branches here are unramified, and any finite branch returns to its sheet. For E the whole change is power-bounded.

Consequently equality would force f_+(ζ)+f_−(ζ) power-bounded as ζ→t0 along every fixed generic ray. This is impossible. Put δ=ζ−t0 and choose a ray where Re(−6r λ_+/δ)>0 increasing as const/|δ|. Along this ray e^{−3x_+} grows exponentially in 1/|δ|, while e^{−3x_−} decays at the opposite rate. Multiplying by U_±, whose nonzero Laurent principal coefficients were proved above, does not change this essential growth disparity. Therefore the sum violates every power bound. Equality of the Euler germs is contradicted for any finite c.

This proves the theorem, in particular covering arbitrary configurations of several distinct double roots, without invoking an unproved upper bound on C. For example P=(z−a)(z−b) with a,b distinct and at least one nonzero always has a simple root r of largest modulus, and satisfies the result. The apparent singularity at a physical stellar point is not used; K has no physical zero. The essential behavior occurs only after analytic continuation of the holomorphic moment carrier.

**Scope:** The single-root even translated monomial case was already handled independently by the previous radial proof (and d=1 is a special case here). Several distinct roots with *no* suitable simple extremal root, odd multiplicities, squeezed finite polynomials, and infinite rank remain. This does not eliminate every interior optimizer or establish S=1. No external posting.
