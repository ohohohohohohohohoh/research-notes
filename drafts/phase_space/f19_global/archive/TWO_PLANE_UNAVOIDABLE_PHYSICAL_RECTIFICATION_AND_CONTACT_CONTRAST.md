# Exact unavoidable two-plane Wigner rectification and a coherent-cost deficit

**F19 physical finite-amplitude gate, 2026-12-24.** No scalar sharp-endpoint proof or violation is claimed. The theorem supplies a uniform STRICT constraint on the two-dimensional randomized trial-state mechanism, for arbitrary physical nonGaussian columns without a Fock cutoff. In particular it applies to the *actual* parity-reflection partner at any Wigner zero of a hypothetical localized maximizer.

Use [Q,P]=i, w_f(r)=pi W_f(r)=<f,R_r f>, R_r displaced parity, J(f)=int |w_f| dr/pi. Set A_f(r)=<r|f>, H(f)=int |A_f| dr/(4pi), T=H^2, as in MULTIDIRECTION_NONCENTRAL_GAUSSIAN_WIGNER_MATRIX_GATE.md. Work with finite-H columns.

## 1. Unavoidable true Wigner gain: a universal exact lower bound

Take any two Hilbert-orthonormal physical columns f,g, L=(f,g), B(r)=L* R_r L, and Z proper CN(0,I2). Thus psi=L Z is a genuine pure vector, and E J(psi)=int F(B) dr/pi with F(B) the exact scalar quadratic-form expectation in the preceding note. Set
    Lpar = sup_r ||B(r)||op  <= 1,
    a=tr B, e=det B, d=(-e)_+, u=tr(B^2).
Both eigenvalues lie in [-Lpar,Lpar]. For e<0 write their magnitudes x>=y>0 and t=y/x. The exact expectation above the rectified trace is
    G=F(B)-|a|=2 y^2/(x+y)
             = (u/x) [2t^2/((1+t)(1+t^2))].
When e>=0, G=d=0. On u>0 write k=d/u, so k=t/(1+t^2) on the indefinite region, zero elsewhere. Define h(k)=2t(k)^2/((1+t(k))(1+t(k)^2)), t(k)=2k/[1+sqrt(1-4k^2)], 0<=k<=1/2. Set h(0)=0. Then
    G >= u h(k)/Lpar.                                             (1)
The function h is increasing and convex on [0,1/2], **without a numerical approximation**: in 0<t<1,
    dh/dk=2t(2+t-t^3)/[(1+t)^3(1-t)].
Its derivative with respect to t has positive numerator after removing the factor (1+t)^2, namely
    4[(1-t)+t^2(2-t+t^2)].
Also dk/dt>0 and h is continuous at the endpoints.

The physical Hilbert-space geometry is essential. Exact Moyal identities give, with measure dr/pi,
    int |<f,R_r g>|^2 dr/pi = ||f||^2 ||g||^2/2,
    int w_f w_g dr/pi = |<f,g>|^2/2.
They imply int u=2 and int e=-1/2, hence int d>=1/2. (These formulas are valid for arbitrary Hilbert vectors by the L2 Wigner isometry.) Jensen with the probability measure u dr/(2pi) in (1) now yields
    E J(psi) - int|tr B| dr/pi >= 2 h(1/4)/Lpar
                               = (3-sqrt(3))/(6 Lpar).          (2)
The last equality uses t(1/4)=2-sqrt(3), and 2h(1/4)=t/(1+t). In particular Lpar<=1 gives the universal gap >0.21132. All integrals are finite because the columns have finite H and the known finite cross-Wigner norm bound. Sharpness of this new gap constant is **not** claimed.

A rank-two positive mixed state rho with two equal nonzero eigenvalues is rho=(|f><f|+|g><g|)/2. Write eta uniformly Haar on the normalized pure sphere in its support. The independent radial part of Z has squared mean 2, hence homogeneity gives
    E_Haar J(eta) >= J(rho)+(3-sqrt(3))/(12 Lpar).                 (3)
Here the integral of |tr B| is precisely 2 J(rho). The mechanism is actual unavoidable negative determinant mass and rectification, not an unsigned cross estimate, spurious nonphysical relaxation or individual mean Wigner proxy.

## 2. A simultaneously unavoidable coherent amplitude penalty

At each z let m=sqrt(|A_f|^2+|A_g|^2), M=int m dmu_H (dmu_H=dr/(4pi)), c=conj((A_f,A_g))/m, Rcal=int m c c* dmu_H. Put s=sup_z m(z)<=1 by Bessel, the coherent-state peak of the actual two-plane. The positive operator inequality
    Rcal >= I/(2s)
is immediate from 1/m>=1/s and the coherent-state resolution int|A_i><A_j| dmu_H=delta_ij/2 (complex conjugation of the Gram is immaterial). On common zeros take the integrand zero. In particular M>=1/s and, since both eigenvalues are at least 1/(2s),
    det Rcal >= (M-1/(2s))/(2s).                                 (4)
Apply the exact centered proper complex Gaussian two-point kernel linear upper chord from the earlier note:
    E H(psi)^2 <= (pi/4)M^2+(1-pi/4)tr Rcal^2
                = M^2-(2-pi/2)det Rcal.                         (5)
Writing kappa=2-pi/2 and using T(rho)=M^2/2 (the square root of the mixed coherent intensity is m/sqrt(2)), (4) and Haar homogeneity reduce (5) to
    E_Haar T(eta) <= T(rho)-kappa (M-1/(2s))/(4s).              (6)

Combine (3) and (6). To prove a TRUE physical F19 violation it is sufficient to present one physical two-plane with
    T(rho)-J(rho) < (3-sqrt(3))/(12 Lpar)
                      + kappa (sqrt(2T(rho))-1/(2s))/(4s).      (7)
The condition entails positive average excess J-T on its actual unit pure sphere, hence a true violating pure input in its span. No need to calculate the full rank-two determinant expectation or exact coherent-pair double integral in this sufficient test, though both can make it stronger. Conversely, at the sharp global S, any such rho NECESSARILY obeys
    S T(rho)-J(rho) >= (3-sqrt(3))/(12 Lpar)
                       + S kappa (M-1/(2s))/(4s).
This is strictly stronger than merely applying the scalar all-state bound to rho. It is uniform even for intermediate, overlapping, infinite-stellar and arbitrarily nonGaussian physical columns.

## 3. New necessary separation test on symmetry-related actual optimizers

Suppose f and g are unit Hilbert-orthogonal actual maximizers with the same H (e.g. g=R_r0 f at *any* actual Wigner zero r0 of f; parity is a unitary involution and a Gaussian affine symmetry of both J and H). Define amplitudes p=|A_f|, q=|A_g| and their contrast
    D0=int (p-q)^2/(p+q) dmu_H.
Also set
    C=int 1_{w_f w_g<0} min(|w_f|,|w_g|) dr/pi.
Then int|tr B|=2 S H^2-2 C. Since Lpar=1 at the addressed zero for the parity pair (the compressed parity exchanges the two columns exactly), (2),(5) imply
    M^2-2H^2+2 C/S >= kappa det Rcal + (3-sqrt(3))/(6 S).        (8)
Moreover
    M-sqrt(2)H
     =int[(p-q)^2/2]/[sqrt(p^2+q^2)+(p+q)/sqrt(2)] dmu_H
     <= D0/(2sqrt(2)).
Thus (using s<=1 and M>=sqrt(2)H, dropping the extra peak information)
    H D0 + D0^2/8 + 2C/S >= kappa(H/sqrt(2)-1/4)
                              +(3-sqrt(3))/(6 S).              (9)
This concrete restriction forbids every pair of symmetry-related actual nodal-reflection optimizers which is simultaneously too similar in coherent intensity modulus and too consistent in the sign of Wigner. In normalized Hilbert units H>=1 (the sharp p=1 coherent norm lower bound, equivalently in this project H^2>=||f||^2), and if S<1.117420 the universal right side of (9) already exceeds 0.38. If one prefers avoid the sharp coherent-norm input, (8) and (4) hold without it. A proof forcing some nodal reflection of every potential supercritical optimizer to violate (9) would settle F19; no such selection theorem is presently proved. The contrast and sign-conflict quantities are separately measurable on the original f and its exact reflected phase-space fields.

## 4. General two columns: overlap-aware form

For unit f,g with c0=|<f,g>|<1, still int u=2, but int e=-(1-c0^2)/2, ||B||<=1+c0 and m<=sqrt(1+c0). Therefore exactly the same argument gives the Wigner gain
    E J(LZ)-int|tr B| >= 2 h((1-c0^2)/4)/sup_r ||B(r)||.
The coherent Rcal is at least conj(L*L)/(2s). This lets one use arbitrarily overlapping physical translations of a putative optimizer rather than require a precisely attained parity node. The lower gain vanishes correctly when the two columns become proportional. It is not a substitute for the exact finite/amplitude gate and does not make any claim for arbitrary unrelated Hermitian matrices.

All comparisons above are closed form. They are independent of truncation, angular sampling, random scan or a fitted negative-region surrogate. No public posting, no claimed strict physical counterexample or lower uniform global upper.
