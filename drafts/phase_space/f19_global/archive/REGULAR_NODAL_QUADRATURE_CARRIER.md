# Regular nodal loops: the analytic quadrature carrier of the score variation

Scope: a necessary condition at a **finite Bargmann polynomial** local maximizer of C=N/D among arbitrary finite-polynomial perturbations, D>0. This complements the separate Morse bifurcation exclusion. It is not an all-state F19 proof.

## 1. Exact score carrier

Let F(z)=a product_j(z-b_j)^{m_j}. Use the laboratory Gaussian gamma(dz)=exp(-|z|^2/2) d^2z/(2pi); H=int |F| gamma, nu=|F|gamma/H. Let v=int z dnu, V=int|z-v|^2dnu, D=H^2(V-2). Along F_t=F(1+tp), p holomorphic polynomial, t real,

  D'[F p] = H int [|z-v|^2+V-4] |F| Re(p) gamma.

This follows by differentiating H U-|int z |F| gamma|^2-2H^2. Define K=conv({0} union {b_j : m_j is odd}). Set d=1+sum_j ceil(m_j/2). There is C_F<infinity such that for every p

  |D'[F p]| <= C_F max_{c in K, 0<=ell<=d} |p^(ell)(c)|.                    (1)

More precisely the complexified derivative is an actual finite sum of mixtures of these derivative evaluations with absolutely integrable coefficient measures on K. For proof write |F|=|a| product |z-b_j|^{2 floor(m_j/2)} times the product of |z-b_j| over the odd multiplicities. For each latter factor implement

  r = (1/(2 sqrt(pi))) int_0^infty (1-exp(-t r^2)) t^(-3/2) dt.

First use absolute Fubini with |p| and the polynomial Gaussian. Split t<=1 and t>1 in all variables. On t<=1 write 1-exp(-tu)=t u int_0^1 exp(-v t u)dv, u=|z-b|^2. On t>1 expand into two terms. Each term is a polynomial Q(z,zbar)p(z) times a Gaussian factor exp(-|z|^2/2-sum s_j|z-b_j|^2), s_j>=0. Its normalized Gaussian has center c=(sum s_j b_j)/(1/2+sum s_j) in K and variance tau=1/(1/2+sum s_j)<=2. Completion of squares gives a nonnegative mass factor at most one relative to gamma (also directly clear). The mixed polynomial has antiholomorphic degree <=d. Circular Gaussian integration gives, for the monomial z^i zbar^k,

 int z^i zbar^k p(z) Gamma_tau(z-c)
  = sum_{ell=0}^k binom(k,ell) bar(c)^(k-ell) tau^ell (z^i p(z))^(ell)|_{z=c}.

The coefficients are bounded on compact K and 0<tau<=2. The remaining scalar integration is finite since the small t_j contribute t_j^(-1/2) and the large t_j contribute t_j^(-3/2). This also proves (1) for K of empty interior, notably K={0} for F an exact polynomial square up to scalar. In that case all p with a zero of order d+1 at zero *exactly* annihilate D'.

## 2. Consequence for physical nodal diagrams

Assume the Wigner zero set is regular. Because its polynomial factor has positive radial leading part, the zero set is compact and consists of finitely many disjoint smooth Jordan curves. The nodal flux N=-(1/4) int sgn(W) Delta W is positive on each, with N=(1/2) int_{W=0}|grad W| ds. For a real first variation v=2 Re W(F,F p),

   N'[F p]= (1/2) int_{W=0} [partial_n v-(Delta W/|grad W|)v] ds,         (2)

where n is the normal from W<0 toward W>0 and physical Euclidean coordinates are used (the lab chart is a fixed dilation). Indeed differentiate sgn(W) distributionally and integrate the sgn term by parts on the bounded negative set. Polynomial perturbations may produce remote new loops, but their contributions are smaller than every power of t by uniform Gaussian tails: split |z| at |t|^(-a) as in the Morse note. Formula (2) uses only finitely many jets of p along the exact lab zero curves; the cross symbol sum stops at deg(F), and differentiation adds one. If p is locally the real constant 1 around some loops then v=2W there and their contribution to (2) is 2 times their positive nodal flux; if p is locally zero their contribution vanishes.

At any local maximizer N'=C D'. Thus the complexified analytic boundary functional (2) must have carrier K by (1); its Cauchy transform, initially defined by testing (zeta-z)^(-1) at large |zeta|, must analytically continue throughout the complement of K via the finite jet mixture. This gives a route to falsify candidate stationary states using explicit regular-loop integrals, without having to estimate unknown C.

Let D_i be the filled closed Jordan disks bounded by the outermost Wigner curves (thus any nested loops belong to the disk of their outermost loop). A group of such disks cannot be a separate connected component of the polynomially convex filled hull of K union all D_i that does not meet K. Otherwise choose a holomorphic function locally equal to 1 on that component and 0 on all remaining components. Approximate these constants by polynomials with all needed derivatives uniformly on the original sets: enlarge the finitely many separated filled components by small neighborhoods, filling any holes while keeping the components apart, and use Runge/Mergelyan on their union; Cauchy's estimates on the interiors give jet convergence. In (1) D' then tends to zero. In (2) N' instead tends to twice the sum of strictly positive nodal fluxes in the isolated component. This is impossible. Equivalently, the filled hull of K plus all outer nodal disks must be connected (K itself is connected). One must use the **filled hull**: in general disjoint nonconvex disks attached to K can form holes enclosing other disks. No claim that each individual loop is hit by a line segment or must contain a Bargmann root.

**Particularly sharp for squares.** If F=G^2, K={0}. The outermost filled nodal disks are pairwise disjoint and each has no holes. Adding a point cannot generate an additional bounded complementary component. Hence a nonconstant finite square with regular Wigner zeros at a C-max could have **only one outermost Wigner loop, and its closed interior must contain 0**. Multiple nested regular loops are not excluded. The coordinates here are those in which F is literally polynomial, not polynomial times a nontrivial exponential. A number state is a sanity check for concentric loops in this special chart.

This eliminates even wholly regular diagrams with separate nodal islands under the carrier condition. The main obstruction is one connected nodal hull; neither this criterion nor the positive tilt covariance identity proves C<=1, rules out infinite-rank contacts, or changes the proven global S upper bound.
