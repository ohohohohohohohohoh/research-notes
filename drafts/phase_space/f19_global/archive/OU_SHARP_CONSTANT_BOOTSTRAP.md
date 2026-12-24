# The sharp-constant bootstrap for F19 (private; not a solution)

Write H(f)=int |F| dGamma_2, T=H^2, M=||f||_2^2, J=||W_f||_1 and S=sup J/T. Gamma_c is centered circular complex normal of variance c. Set D=T Var_nu(F'/F), where dnu=|F|dGamma_2/H. Put N=-(1/4)int sign(W_f) Delta W_f, the regular signed-Laplacian nodal-flux form. Let P_{a,s}(z)=P(a+sqrt(s) z), a drawn from Gamma_{1-s}.

## Exact criterion using the *unknown* S instead of 1

For every finite Bargmann polynomial P the two identities proved in NODAL_SCORE_OU_DEFECT_IDENTITY.md are
    T(P)-M(P)=(1/2) int_0^1 E_a D(P_{a,s}) ds/s,
    J(P)-M(P)=(1/2) int_0^1 E_a N(P_{a,s}) ds/s.
Consequently, suppose that N(g)<=S D(g) for all finite polynomial inputs (or just that the integrated inequality holds on all the corresponding descendants). Then
    J(P)<=S T(P)-(S-1) M(P).
Finite polynomials are dense in M^1 in its coherent-amplitude norm, and J,T,M are continuous there by the bilinear bound. Thus the same inequality holds at an actual global optimizer f != 0, supplied by the separate concentration-compactness theorem. At f, J(f)=S T(f), so (S-1)M(f)<=0. The coherent state gives S>=1. Hence S=1. No differentiation or OU regularity of a nonpolynomial optimizer is needed.

Conversely, if S>1 and the optimizer is approximated in M^1 by finite polynomials P, then for every sufficiently accurate approximation J(P)-M(P)>S(T(P)-M(P)). The exact integral identity forces N(P_{a,s})>S D(P_{a,s}) on a set of positive measure in earlier times 0<s<1 and shifts a. D=0 only for coherent functions, which have N=0. The ratio is therefore strictly above S somewhere. A proof of sup(N/D)<=sup(J/T) even with no explicit constant would solve the sharp-constant problem.

This puts no standalone ordering between the two suprema on record: precisely that comparison is missing. If a fixed-rank class is closed under the OU filters and its maximum is attained, the same reasoning applies with its class supremum, provided the two exact identities are known on the class (in particular, the polynomial identities hold without additional analytic assumptions).

## Independent check: a finite-jet transfer is not enough

The two opposite, separated squeezed vacua in NODAL_TRANSFER_FIXED_JET_FACTOR_TWO_OBSTRUCTION.md refute comparing N/D just to the maximum R=J/T of co-located tangent states. Simple check not needing the absolute-cosine averaging constant: for fixed k, all normalized vectors in S_{+/-s} span{|0>,...,|k>} have H>=c_k e^{s/2} by the rescaled bounded wavefunction (or Fourier rotation), coherent L^1 overlap bound, and int |A|^2=1. J<=C_k by symplectic covariance and finite-dimensional compactness. For two separated vectors u,v from the two packets, H(u+v)=(1+o_L(1))(H(u)+H(v)) uniformly at fixed s. The universal cross-Wigner bound and the triangle inequality give
    J(u+v)<=O_k(e^{-s})(H(u)^2+H(v)^2)+2sqrt(2)H(u)H(v).
Thus every vector in that joint packet subspace has limiting ratio at most 1/sqrt(2), whereas lim_s lim_L N(f_{s,L})/D(f_{s,L})=2sqrt(2)/pi>1/sqrt(2). The other note improves the former constant to sqrt(2)/pi. This only rules out the restricted transfer. The example does not violate N<=D or F19.
