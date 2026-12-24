# Stronger F19 heat-generator bound on the complete vacuum/two-photon plane

Private single-mode working note, 24 December 2026; **no new bound on the global F19 constant**. The original sharp inequality on two-level sectors was already known; the target here is the *stronger direct heat generator* and an explicit quantitative simultaneous margin. Use physical J,T,N,D exactly as in NUMBER_STATE_NODAL_FISHER.md. No restriction on interpolation ratio or relative phase, no Taylor regime. This is not a claim about all stellar rank two: the unconstrained linear coefficient or arbitrary squeezing is not covered.

**Theorem.** For f=A|0>+b|2>,
[
             D-N ge |b|^2/40,qquad T-J ge |b|^2/40.
]
For any mixed positive rho supported on this subspace the second bound holds with rho_22/40, and transfers by phase-space displacements. D and N in this note refer to pure states only. The inequalities are deliberately conservative. In particular at b=0 both differences vanish. The result shows there is no *derivative* violation anywhere on this nontrivial even two-level projective line, not merely that its endpoint J<=T.

By rotation, phase and homogeneity it suffices to set F(z)=z²+c, c>=0, then rescale by |b|²/2, so the margin to prove is 1/20. Write z=X+iY under independent standard real normals. The variable u=|z|² has density e^{-u/2}/2; the variable theta=arg(z²) can by reflection be uniform on [0,pi]. Let y=cos(theta), h=2-cy, k=c²+2. The real signed Wigner polynomial is
[
 S=|F|²-|F'|²+|F''|²/2=u²-2hu+k,qquad M=c²+2 .
]
Its negative radial interval is empty unless h>sqrt(k); in that case d=sqrt(h²-k) and the endpoints are u_-=h-d=k/(h+d), u_+=h+d. At tangency the interval integral vanishes by continuity. NAD below is only shorthand for the negative mass, not the nodal flux.

## Exact angular integrands

Let e_+=exp(-u_+/2), e_-=exp(-u_-/2). For nonempty angular rays define
[
 v=(8+4d)e_+-(8-4d)e_-,qquad
 n=4d(u_+ e_+ +u_- e_-)+8cy(e_+-e_-).
]
Set both zero for empty rays. Then E_angle v is the negative mass E(-S)_+, J=M+2 E_angle v, and N=E_angle n. The first identity follows by integrating -S e^{-u/2}/2 exactly on its negative interval. For N, write L=z·grad-Delta in the two real z coordinates: L S=4[u²+(cy-6)u+4], noting that u cos(theta)=Re z². By Gaussian integration by parts and Kato (or simple nodal regularization), N=E delta(S)|grad S|²=E sgn(S)L S/2=-E 1_(S<0)L S. This holds also at the finitely many critical node rays by limits or Gaussian integration by parts; S has zero Gaussian measure at level zero. Integrating the displayed quadratic radially gives n. In particular **n(theta) itself need not be positive**, and the interval implementation includes 0 if the angular cell can switch sign topology.

## Positive budget and original H lower bounds

Even parity makes the score mean zero, so D=H E(4u/|u exp(i theta)+c|), H=E |u exp(i theta)+c|. Put G=max(c,u), g=min(c,u). The angle average of |u exp(i theta)+c| is at least G+g²/(4G). For g/G<1 this is the first two nonnegative terms in the radial Hardy square sum for (1+(g/G)z)^(1/2). The boundary follows by dominated convergence. Similarly the reciprocal modulus has angular mean at least 1/G by the submean inequality (at u=c the integral diverges, on a radial measure-zero point). Consequently
[
 Hge H_0=c+2e^{-c/2},quad
 Dge H_0,8(1-e^{-c/2})/c.
]
The last factor decreases in c and H_0 increases. Integrating the small positive second term in the H estimate gives explicitly
[
 H ge H_0 +{2over c}left[1-e^{-c/2}(1+c/2+c²/8)ight]
              +{c² e^{-c/2}over4(c+2)} .
]
The bracket is the normalized truncated second exponential moment and is increasing and nonnegative. For the tail term Jensen gives E[1/u | u>=c]>=1/(c+2). All expressions have continuous interpretations at zero; in the checker no division by 0 occurs.

## Entire compact interval, 0<=c<=40

Run the companion verify_centered_even_two_photon_direct.py under Python + NumPy. It does not use floating transcendental enclosures: its cos grid on 1024 equally spaced angle cells follows from exact outward integer half-angle recursion, the exponential table from an alternating rational Taylor bracket then directed integer powers, and *every* square root estimated in NumPy is verified by integer squaring on both sides. Remaining interval products/quotients use floor/ceil integer arithmetic, Q=2^20. Parameter cells are bisected until the **whole** product cell certificate passes the rational slack 1/20. Angle integration uses the upper enclosure on each cell divided by 1024 (upper Riemann sum); it is not point quadrature. For a potentially occupied cell impose h>=sqrt(k) only for the occupied case and union with zero if the absent case is possible. All values in the finite array operations are far below signed int64 overflow: |cy|<=41, h<=43, u_+<=87, k<1603, maximal scaled-square/rational-root product <2100 Q² and no pair multiplication exceeds 10000 Q²; Q²=2^40. The finer exponential recurrences use arbitrary-precision Python integers. Verified run:
```
Q=1048576 angle_cells=1024 certified_parameter_cells=1340 D_minus_N>=0.067580 T_minus_J>=0.051213 N_upper<=7.020522
```
Printed decimal formatting is illustrative; the integer branch test is the certificate for 1/20.

## Entire unbounded tail, c>=40

A negative ray requires (u-c)²<4u, hence u>c/2 (otherwise c²/4>=4u when c>=8). Its negative polynomial satisfies -S<=4u. Thus
[
 J-Mle8(c/2+2)e^{-c/4}.
]
From the signed-L formula above, dropping the negative term and absolute-majorizing gives
[
 Nle 4e^{-c/4}(3c²/4+7c+24).
]
These two elementary upper bounds decrease for c>=40 and are both <1/2 there (already e^10>20000 by a positive Taylor partial sum). H Cauchy-Schwarz gives D>= (E[2 sqrt(u)])²=2pi. The truncated second moment satisfies [1-e^-c/2(1+c/2+c²/8)]>=9/10 as c>=40; hence H>=c+9/(5c), so H²-M>=8/5. This gives both claimed margins also on the tail. Finally T(rho) is concave since its kernel is the geometric mean of two linear nonnegative Husimi densities; J is convex, and summing a pure-state ensemble gives the mixed-state margin. No extension of the generator to such ensembles by this argument is asserted.

**Limitation:** Gaussian measurement descendants of a general even quadratic typically acquire a linear term; do not treat this family as a semigroup-invariant class for D-N. The separate direct J certificate above does not need such an invariance.

