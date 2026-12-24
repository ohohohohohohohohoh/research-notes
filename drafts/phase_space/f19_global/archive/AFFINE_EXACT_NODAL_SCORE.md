# Sharp bound on the endpoint nodal-to-score ratio for affine Bargmann polynomials

For every nonconstant affine Bargmann symbol P, with the N,D,H,T,J,M conventions of NODAL_SCORE_OU_DEFECT_IDENTITY.md,
    N(P)/D(P) <= 4/(pi sqrt(e)) < 0.773.
Equality occurs for P(z)=cz, c nonzero (and its physical displacements in the enlarged orbit). Both N and D vanish for a constant. As P(a+sqrt(s) z) stays affine along the OU interpolation, integration gives
    J(P)-M(P) <= [4/(pi sqrt(e))] [T(P)-M(P)].
No such uniform bound is asserted outside the affine family. The coefficient is sharp for the *endpoint derivative* N/D, not necessarily for the integrated J-M ratio.

Proof: homogeneity and rotation put P(z)=z-a, a>=0 real. Write Z=(X,Y) with X,Y independent real unit normals, R=|Z-a|, t=a^2/4, c=sqrt(pi/2). The Rice formulas are
    H=E R=c exp(-t)[(1+2t) I0(t) + 2t I1(t)],
    V=E (1/R)=c exp(-t) I0(t),
    dH/da=c(a/2)exp(-t)[I0(t)+I1(t)].
For completeness the second equality follows by angular averaging the Gaussian translated by a: integral_0^infty exp(-r^2/2) I0(ar) dr = c exp(t) I0(t), by integrating I0's power series. The radial planar identity Delta_a H=V follows from Delta|z|=1/|z| distributionally in 2D. With H(0)=c and H'(0)=0 it gives the stated H,H' (differentiate and use I0'=I1 and (t I1)'=t I0). This derivation needs no Rice approximation. In D's variance, the first term is H V, and the squared length of the mean numerator is H'^2 by rotation and differentiation. Thus
    D=(pi/2)exp(-2t)[I0(t)^2+t(I0(t)^2-I1(t)^2)].
On the Wigner side S=|z-a|^2-1 has one nodal circle of radius 1 around a. Evaluating N=integral Gamma_2 delta(S)|grad S|^2 gives
    N=2 exp(-2t-1/2) I0(a)=2 exp(-2t-1/2) I0(2sqrt(t)).

It remains to compare the series coefficientwise. Let c_k=(2k)!/[4^k(k!)^4]. The coefficient of t^(2k) in I0^2 is c_k by Vandermonde. The corresponding coefficient in I1^2 is c_k k/(k+1), by the same binomial sum (zero at k=0). Thus the even and odd coefficients in the square bracket are c_k and c_k/(k+1). The target I0(2sqrt(t)) has coefficients 1/(j!)^2. For k>=1 the even coefficient dominates since c_k>=1/[4^k(k!)^2] and (2k)!>=2^k k!. The odd follows because (2k+1)^2>=k+1. At k=0 both inequalities are equal. The even comparison is strict at k=1, so for t>0 the whole bound is strict. At a=0 direct substitution gives equality.

For general polynomials a useful exact reformulation is h(a)=E |P(a+Z)| for Z~Gamma_2, and s(z)=sum_k(-1)^k |P^(k)(z)|^2/k!. Then D(P(a+.))=h(a) Delta h(a)-|grad h(a)|^2 and N(P(a+.))=(Gamma_2 * [delta(s)|grad s|^2])(a), with nodal measure understood by Kato for singular zeros. The score identity uses Delta|P|=|P'|^2/|P| and the first derivatives of h; the flux identity follows by translation of s. This general identity is not by itself an inequality.
