# Good initial curvature for every fixed polynomial, and a genuine interior saddle obstruction

For the A(s), B(s), M of NODAL_SCORE_OU_DEFECT_IDENTITY.md, every fixed nonconstant finite polynomial P obeys
    (B(s)-M)/(A(s)-M) -> 0,   B'(s)/A'(s) -> 0, as s decreases to zero.
Also B''(s)/A''(s) -> 0 initially (or a.e. via the nonnegative A'' measure), but no bound B''<=C A'' for a finite universal C holds on the interval: P=z²+1/4 already violates such curvature domination around s=1/2. None of these statements settles J<=T or the global first-derivative comparison.

## 1. Negative disks at the OU starting endpoint
S_s(z)=sum_{k=0}^{deg(P)}(-s)^k |P^(k)(z)|²/k!, B(s)=integral Gamma_(1+s) |S_s|, and integral Gamma_(1+s) S_s=M, by heat inversion. If d(z) is distance to the nearest zero of P, the product formula for P gives |P^(k)/P|<=k! binom(deg(P),k) d(z)^(-k). Thus S_s>=0 away from disjoint C_P sqrt(s)-disks around the finitely many zeros, for all small s. At b a zero of multiplicity m with P(b+w)=c w^m+O(w^(m+1)), putting z=b+sqrt(s)u gives, uniformly with derivatives on bounded u,
    s^(-m) S_s(b+sqrt(s)u) -> |c|² (-1)^m m! L_m(|u|²).
Indeed the defining finite sum gives this identity coefficientwise, including terms k>m, which disappear. The rescaled function extends smoothly (polynomially in sqrt(s)) to s=0. The limiting Laguerre zeros in squared radius are positive and simple; no negative component appears outside the fixed disk. By the radial implicit function theorem on each compact regular circle, its zero boundaries are disjoint smooth radial graphs in theta and sqrt(s), uniformly on small s. Thus
    B(s)-M = 2 sum_b s^(m_b+1) I_b(sqrt(s)),
with I_b smooth near zero by integration with those smooth boundaries. For a simple zero, I_b(0)=Gamma_1(b)|c|² pi/2, from the negative unit disk for |u|²-1. With m_0 the smallest multiplicity, B-M=O(s^(m_0+1)), B'=O(s^m_0), B''=O(s^(m_0-1)). Particularly when simple zeros exist, lim (B-M)/s²=pi sum_{simple b} Gamma_1(b)|P'(b)|².

## 2. Positive-budget growth
Write P(r+w)P(r-w)=g_r(w²). At r not a zero, g_r(t)=P(r)^2+[P(r)P''(r)-P'(r)^2]t+O(t²). At t=0 its angular absolute mean has second-order coefficient |P(r)P''(r)-P'(r)^2|²/(4|P(r)|²), by a local square-root power series and angular orthogonality. Its increments over t=0 are nonnegative by subharmonicity. In A(s) the angular radius is t=s|Z|², Z~Gamma_1 and E|Z|^4=2. Fatou therefore gives
    liminf (A-M)/s² >= (1/2) integral Gamma_1(r) |P P''-(P')²|²/|P|² .
This is infinite at any simple zero (local 1/|r-b|² singularity) and positive for a nonconstant polynomial even with only multiple zeros, since P P''=(P')² identically would make its logarithmic derivative constant. Combining with the preceding estimates proves the value claim. Convexity in OU_POSITIVE_EXCESS_CONVEXITY.md yields A'(s)>=(A(s)-M)/s and proves the slope claim.

For the curvature version, on a compact set of midpoints avoiding the zeros and with bounded |Z|, the ordinary angular second derivative gives a continuous limit twice the local coefficient above. For every remaining midpoint and |Z|, ordinary angular mean is convex as proved in the companion note; hence discarding the complement does not lower-bound A'' with the wrong sign. Distributionally A'' dominates the smoothly differentiated truncated test, and A''(s) itself is smooth on s>0 by differentiating the full Gaussian kernel Gamma_s. Exhaust the compact sets at s->0. This gives liminf A''(s) at least the same integral without its factor 1/2; combine with B'' estimate. No uniform neighborhood in degree, root positions or coefficient conditioning is asserted.

## 3. Interior failure for degree two
Let a=1/4, P(z)=z²+a. In polar coordinates z=r exp(i theta),
    S_s=r^4+(2a cos 2theta-4s)r² +a²+2s².
At s*=2a=1/2 and z=+sqrt(3a) or -sqrt(3a), we have S=0, grad_z S=0, radial Hessian entry 8r²>0, angular Hessian entry -8a r²<0 (polar second derivative), mixed one zero, partial_s S=-4a nonzero. Thus these are nondegenerate moving saddle zeros. The two parameterized critical points near s* are at z=+/-sqrt(2s-a) with critical value m(s)=2s(2a-s), crossing zero linearly. No other critical level zero occurs simultaneously (origin and imaginary-axis roots checked directly from the displayed polynomial).

Distributionally differentiating integral Gamma_(1+s)|S_s| twice produces the positive term
    2 integral Gamma_(1+s) delta(S_s) (partial_s S_s)^2,
and additional integrals of |S_s| or sgn(S_s) times bounded-moment Gaussian-polynomial expressions, uniformly bounded for s near s*. On a fixed neighborhood of either saddle the gradient of the critical value in s remains bounded away from zero. The parametric Morse coordinates turn S_s into m(s)+x y up to nonsingular linear scale, with smoothly bounded positive change-of-variable determinant. For m(s) nonzero and small the integral of delta(m(s)+xy) on a small square is of order log(1/|m(s)|): integrate over y or x for |m(s)|/c<|x|<c. Consequently B''(s) diverges to +infinity as s->s* through regular parameters. A''(s) is bounded near s* because |P(r±w)| has fixed polynomial growth and Gamma_s has uniformly integrable second derivatives there. The obstruction is to a uniform curvature inequality, not to integrated or first-derivative bounds.
