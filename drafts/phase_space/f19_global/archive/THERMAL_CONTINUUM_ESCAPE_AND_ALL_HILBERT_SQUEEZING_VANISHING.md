# Complete thermal-ratio vanishing for continuum escape, including every strongly squeezed input orbit

Private F19 auxiliary research, 24 Dec 2026 (06:05 cycle). This is an unconditional theorem about E, not a proof of E<=2 or of F19. No external service, Codex, or submission.

## Theorem and scope

Use dmu(z)=dx dy/pi, oscillator Hilbert mass one, normalized coherent vector |w>, natural complex phase space identified with R^2. Let f_j be ANY pure single-mode inputs and p_j(z)=|<z|f_j>|^2 their Husimi densities. Suppose real invertible two-by-two D_j have largest singular value tending to infinity and smallest bounded below by a fixed positive constant. Suppose after allowed centering displacements the densities

    P_j(X)=|det D_j| p_j(D_j X)

converge strongly in L1(dmu) to an ordinary probability density P. Then the exact complete physical conditional thermal ratio satisfies

    E_1(f_j) -> 0.                                             (1)

In particular, for arbitrary fixed oscillator Hilbert f (no finite energy, moment, or H assumed), E_1(S_r f)/M(f) -> 0 as |r|->infinity, where S_r is pure one-mode squeezing. This remains true when the unsqueezed normalized f_j range over a strongly precompact Hilbert family and squeeze axes vary; displacements are immaterial. In contrast E_1(coherent)/M=2. The conclusion concerns the value of the full nonlinear thermal functional, not the sign of its scale derivative at every finite squeeze. It does not bound a sequence whose density retains unresolved fringes/spikes or does not converge strongly after any such scaling.

## Proof of (1)

Write s,w for splitter sum and difference modes. Physical identical-copy input has the exact joint coherent probability

    Pjoint_j(s,w)=p_j((s+w)/sqrt(2)) p_j((s-w)/sqrt(2)).

Equivalently the relative partial coherent vector eta_{j,s} has |<w|eta>|^2=Pjoint. Set q_j(s)=integral Pjoint_j(s,w) dmu(w)=||eta||^2, and e_j(s)=<eta,2^-N eta>=2 integral exp(-|w|^2) Pjoint_j(s,w) dmu(w), using the coherent radial Gaussian integral. All relative occupations are kept. E_1 is integral e_j/sqrt(q_j), and 0<=e_j<=q_j. Define h_j(s)=sqrt(e_j/q_j), taken zero at q_j=0.

Let J_j=|det D_j|, qtilde_j(S)=J_j q_j(D_j S), etilde_j analogously. The change of variables w=D_j W gives

    qtilde_j(S)=integral P_j((S+W)/sqrt(2)) P_j((S-W)/sqrt(2)) dmu(W)
    etilde_j(S)=2 integral exp(-|D_j W|^2) P_j((S+W)/sqrt(2)) P_j((S-W)/sqrt(2)) dmu(W).

Since P_j tensor P_j converges in L1 to P tensor P, qtilde_j -> Q in L1, Q given by the first line with P. On any subsequence, pass to a further subsequence so D_j^-1 -> L (boundedness from below) and a longest right singular unit vector tends to v. For a.e. W, v dot W != 0, so |D_j W|->infinity. Dominated convergence on fixed integrable physical product P tensor P after the unit-Jacobian splitter change, plus L1 approximation, yields etilde_j ->0 in L1. Passing further to a subsequence, qtilde_j -> Q and etilde_j -> 0 a.e. Therefore h_j(D_j S)->0 on {Q>0}. What follows controls both the spatial weight and the possibly substantial set {Q=0}; small integrated thermal occupation alone would NOT prove (1).

Use coherent resolution of the identity and ||2^(-N/2)|w>||=exp(-|w|^2/4) to bound

    sqrt(e_j(s))=||2^(-N/2) eta_{j,s}||
        <= integral K(w) sqrt(Pjoint_j(s,w)) dmu(w),   K(w)=exp(-|w|^2/4).

Resolution is weakly valid for Hilbert vectors and the indicated majorant finite (Cauchy-Schwarz since K in L2); one can truncate before integrating and then take the norm limit. Rescaling s but here NOT w gives J_j sqrt(e_j(D_j S)) <= b_j(S), where, for U_j=sqrt(P_j),

    b_j(S)=integral K(w) U_j((S+D_j^-1 w)/sqrt(2)) U_j((S-D_j^-1 w)/sqrt(2)) dmu(w).

Since U_j -> U=sqrt(P) in L2, b_j -> b in L1, with b given by replacing U_j,D_j^-1 by U,L. For fixed w the translated factors converge in L2 by translation continuity; their products in L1 by Cauchy. The product L1 norm in S is <=2||U_j||_2^2=2, and K is integrable, justifying the integration.

Support detail: b=0 a.e. on Z={Q=0}. Indeed on this set the product U((S+V)/sqrt(2))U((S-V)/sqrt(2)) vanishes for a.e. relative coordinate V by the defining formula for Q. Define b_d by replacing Lw by Lw+d in both signed arguments of b (plus in the first, minus in the second). Tonelli applied to S,w,d, and translation d -> V=Lw+d, gives integral_Z b_d=0 for a.e. d in R^2. As d -> 0, b_d -> b in L1 by the same product Cauchy and translation estimate. Taking d down a sequence of full-measure good offsets proves the assertion, even if L is singular or zero.

Finally

    E_1(f_j) <= integral b_j(S) h_j(D_j S) dmu(S).

Here h_j<=1, the envelopes converge in L1, the ratios tend to zero on {Q>0}, and b=0 a.e. on its complement. Dominated convergence for the fixed b gives (1) along the extracted subsequence. Every subsequence admitted such a further subsequence, so the original sequence tends to zero. The entire proof retains the true rank-one two-copy structure IN THE HUSIMI MODULUS (which fully determines E); it does not use arbitrary two-copy purifications or discard the spatial denominator.

## Physical strong squeezing satisfies the hypothesis even for rough Hilbert states

In the position representation choose f_R(t)=R^-1/2 f(t/R), R=e^r -> infinity. With s=x+iy, the standard coherent window is pi^-1/4 exp(-(t-sqrt(2)x)^2/2) times a linear phase. Removing an irrelevant phase, the rescaled coherent amplitude on S=x+iy equals

    sqrt(R) <R x+iy|f_R> (unit phase)
        = pi^-1/4 integral exp(-v^2/2-i sqrt(2) y v) f(sqrt(2)x+v/R) dv.

Plancherel in y and translation continuity in x show convergence in L2(dx dy/pi) to sqrt(2) pi^1/4 exp(-y^2) f(sqrt(2)x): the squared L2 error is a fixed multiple of integral exp(-v^2)||f(.+v/R)-f||_2^2 dv, which tends to zero by dominated convergence. Thus the squared moduli converge in L1 to 2 sqrt(pi) exp(-2 y^2)|f(sqrt(2)x)|^2, a unit-mass probability density. Take D=diag(R,1) in (1). The metaplectic rotations are compact and strongly continuous; f_j -> f suffices because unitary squeezing and the coherent transform preserve the L2 distance for every R. Centering displacements merely translate the sum mode, leaving E invariant. This proves all stated physical corollaries (inverse squeezing via a quarter-turn).

## What was and was not resolved

This rules out fixed or strongly precompact profiles escaping by arbitrary squeezing as possible thermal maximizers; it also rules out a wider class of macroscopic continuum limits not assumed to come from a squeezed fixed state. Previously a Gaussian vacuum calculation or fixed separated Gaussian-envelope packet argument did not control arbitrary Hilbert shapes under diverging squeeze. Generic vanishing of sup_z p_j(z), or weak rather than strong convergence of rescaled densities, is not asserted sufficient. No improved numerical global F19 bound, no universal thermal sign, and no physical counterexample are claimed.
