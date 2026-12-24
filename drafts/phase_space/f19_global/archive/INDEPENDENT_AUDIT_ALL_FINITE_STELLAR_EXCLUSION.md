# Independent analytic audit: no unsqueezed finite nonmonomial is an ambient stationary point
23 December 2026. Private working note for the F19 project. This audits the file ALL_NONMONOMIAL_POLYNOMIALS_AMBIENT_NONSTATIONARITY.md and quotes the necessary facts explicitly. This is not a proof of the F19 conjecture.

## Convention and comparison target

Write gamma=exp(-|z|^2/2) dA/(2 pi), P(z)=sum a_i z^i, n=deg P, s=ord_0 P. The complexified variation of J/H^2 in every polynomial direction p yields
  L_M(p)-2L_-(p)=(J/H) L_phase(p),
where L_M(p)=<P,p> in the unit-variance Fock space, L_- integrates the cross symbol S_(p,P) on the negative region, and L_phase integrates p times conjugate(P)/|P| against gamma. The factor 2 on the left is essential; the zero set of the finite, nonzero, real polynomial symbol has measure zero.

## Right side

The compact moment carrier is rigorous: write the phase as conjugate(P) times a mixture of reciprocal moduli based on Gamma-integral Gaussians at each distinct root. Bound each Gaussian Stein coefficient tau^j P^(j)(c) by E[|Z-c|^j |P(Z)|], and integrate; uniformly bounded centers combined with Tonelli justify the resulting finite signed jet measures. This also handles repeated roots and roots enclosing the origin.

Integration by parts against F^alpha (F#)^beta gamma with alpha=-1/2, beta=1/2 gives A=2d/dz-P'/P; the initial bar derivative contributes 2(1+beta), the commutator passing z through P#(A) removes 2, and formal transposition restores a (-2)commutator. Thus the scalar gauged adjoint is exactly z P#(-2d)-3 (P#)'(-2d). Clearing n powers of each *distinct* root eliminates every potential test pole; classical density derivatives are local O(1/r), no delta masses. The ungauged indicial exponents at zero are j-s/2 for j=0,...,n-2 and -1-(n+s)/2. The inhomogeneous Euler-system forcing is at worst z^-1; augment by this component, or use Frobenius directly. Therefore EVERY continued germ of L_phase has z^(n+1) C_phase(z) tending to zero on a fixed ray whenever s<n.

## Left side

Use the entire antiderivative B_j(z,w)=integral from 0 to w of (P#)^(j)(u) exp(-zu/2)du. Cauchy-Green yields coefficient 1/(4 pi i) with the positive real-domain orientation. Work with entire polynomial tests until the boundary chains have been deformed and then resume their common exterior Cauchy germ. The sign regions are compact semialgebraic, so finite arcs suffice. Singular *real* endpoints project to finite lifts w=conjugate(z); ramification at 0 on such finite lifts causes no divergent primitive. In a punctured-base graph spine, keep all nonzero puncture loops outside the terminal neighborhood and off the slit, including their connectors. For a finite sheet loop through 0, shrinking the small circle gives zero on polynomial tests; surviving radial connectors end with bounded primitives, no atom. On a different (terminal) approach ray the two distances satisfy |zeta-z| >= const(|zeta|+|z|). Thus for each derivative kernel j<=n, zeta^(n+1) times those finite-sheet leg integrals tends to zero by dominated convergence. This handles zero lying on the physical boundary and intersections of several nodal components.

The only exceptions are the s pole sheets based at 0, each unramified, w=v_l(z)/z. In fact z^(n-s) S(z,v/z) tends to a_s conjugate(a_n)(-1)^s s! v^(n-s) L_s^(n-s)(v). All nonzero roots v_l are distinct, positive, algebraic and simple; the other n-s sheets remain bounded by fixed-radius Rouche at S(0,w). For a puncture generator on a pole sheet the incoming and outgoing connectors cancel exactly (same lift), leaving an integer winding times its local residue. This is not an assumption that arbitrary projected cycles bound disks. It follows by lifting signed words in puncture loops; for cycles with finite relative endpoints at 0 retain their bounded incoming legs. No open path ending at a pole over 0 is introduced.

Test p=z^n to get the coefficient of its top jet. Substitution x=z u into B_j leaves only the top conjugate(a_n) monomial in the residue. The j sum is (-1)^n n! L_n(x), with factor 1/2 from 2 pi i times the Green prefactor. On each pole sheet normalizing by conjugate(a_n)n! gives 1-Q_n(v_l)exp(-v_l/2), where Q_n-2Q_n'=(-1)^n L_n, Q_n(0)=1 by the Laplace transform of L_n at 1/2. For p of degree >n there is no pole residue from that monomial; lower derivatives at the origin do not affect the top coefficient of the Cauchy germ. Combining the Hilbert n-jet gives for the same terminal branch
  lim zeta^(n+1)(C_M-2C_-)/(conjugate(a_n)n!) =
  1-2 sum m_l + 2 sum m_l Q_n(v_l)exp(-v_l/2).
The nonexponential coefficient is an ODD integer. All other coefficients and exponential parameters are algebraic, the parameters pairwise distinct and nonzero. Lindemann-Weierstrass prevents this finite sum from vanishing; no algebraicity of P's coefficients is required. Thus the left and right top-jet limits contradict stationarity.

## Conclusion and limit

Audit decision: PASS for all polynomials with s<n, including multiple/odd stars, ramified finite sheets, or singular real boundaries. Modulo Weyl displacements/rotations, combine with the nonzero-squeeze finite-stellar exclusion and the separate number-state estimates to conclude: a supercritical attained all-state maximum, if it exists, must have infinitely many stellar zeros. This does NOT imply J<=H^2 pointwise on the dense polynomial family. A polynomial witness J>H^2 is logically consistent with nonstationarity and with an infinite-stellar maximizer. The project has neither a proof for arbitrary single-mode states nor a physical strict counterexample.
