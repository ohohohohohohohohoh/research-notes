# Direct centered rank-two test for equally weighted coherent packets

Side calculation, 2026-12-24. This is a Gaussian-ensemble average, not a pointwise theorem for all superpositions. For a pointwise squeezed-packet result see OPPOSITE_STRONG_SQUEEZE_TWO_PACKET_ALL_VECTORS_F19.md.

Let h_1,h_2 be the coherent packets centered at (+a,0),(-a,0) in canonical q,p. Let the two complex coefficients be independent CN(0,1), x=a^2, t=e^-x, and U=2aX with X~N(0,1/2). The (pi-scaled) parity compression equals e^(-q^2-p^2) times a Hermitian matrix with diagonals e^(-x +/- 2aq), off-diagonal e^(+/-2iap), and determinant -(1-t^2) before the overall Gaussian. Writing s=t cosh U and D=1-t^2, use the exact centered rank-two formula to get
    E J = E[(2s^2+D)/sqrt(s^2+D)]
        = 2 + E[(sqrt(s^2+D)-s)^2/sqrt(s^2+D)].
Indeed E 2s=2. With Delta=sqrt(s^2+D), one has 1<=Delta<=cosh U and
    1+t <= Delta+s <= (1+t)cosh U.
The last gain is D^2/[Delta(Delta+s)^2]. Hence
    (1-t)^2 E sech(U)^3 <= E J-2 <= (1-t)^2.                    (1)
Since sech(u)^3>=exp(-3u^2/2), the low bound includes the factor (1+6x)^(-1/2). In particular E J=2+x^2+O(x^3) as x decreases to zero.

For the exact centered coherent-pair kernel K(gamma) in MULTIDIRECTION_NONCENTRAL_GAUSSIAN_WIGNER_MATRIX_GATE.md use its lower tangent at gamma=1. The hypergeometric series has nonnegative coefficients, so K is convex; K(1)=1 and K'(1-)=(pi/16) 2F1(1/2,1/2;2;1)=1/4 from the Euler beta integral. Thus K(gamma)>=3/4+gamma/4. Integrating gives E H^2 >= (3/4)M^2+(1/4)tr(Rcal^2). Here put
    A=e^(-x/4) E sqrt(cosh U),   B=e^(-5x/4) E (cosh U)^(-1/2).
One Gaussian integration over p gives M=sqrt(2)A and the two Rcal diagonals M/2, off-diagonal B/sqrt(2) (the relative coherent-amplitude phase is ap). Consequently
    E H^2 >= (7 A^2+B^2)/4.                                    (2)
Gaussian Taylor moments EU^2=2x, EU^4=12x^2 give A=1+x/4-7x^2/32+O(x^3), B=1-7x/4+73x^2/32+O(x^3). To justify the expansion, both real cosh powers have sixth derivatives bounded by C exp(|u|/2) (differentiate using sech and tanh), so the integrated Taylor remainder is O(x^3) uniformly for small x. Thus the RHS in (2) is 2+5x^2/4+O(x^3). In particular for all sufficiently small but nonzero distances the rank-two Gaussian average lies strictly on the nonviolating side, with margin at least x^2/4+O(x^3).

For a>=2 there is another exact exclusion for this averaged test. Write the standard complex two-dimensional Gaussian as Rv, v Haar on the unit sphere, E R^2=2. For any complex unit vector c, |<c,v>|^2 is uniform on [0,1], so E|<c,v>|=2/3. Jensen in v gives E H^2>=8 M^2/9. Since the pointwise Euclidean length of the two coherent amplitudes is >= their maximum, M>=1+erf(a/2): integrate the larger of the two normalized Gaussians of q variance 2 on each side of the q=0 midpoint. At a=2 the alternating Taylor bound gives erf(1)>(2/sqrt(pi))(1-1/3+1/10-1/42)>(141/125)(26/35); the latter factor for the prefactor follows from pi<22/7. By rational squaring, (8/9)[1+(141/125)(26/35)]^2>3, whereas (1) gives E J<3 for any finite a. Thus no averaged witness occurs in this large-spacing regime either. Intermediate separations are not rigorously covered by this note, and an ensemble average has no per-vector exclusion implication.
