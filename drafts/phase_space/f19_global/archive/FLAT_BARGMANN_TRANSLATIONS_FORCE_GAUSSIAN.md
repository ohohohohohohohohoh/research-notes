# Rigidity of a flat Bargmann-translation orbit; terminal strictness in the full one-mode space

Private verified lemma, 2026-12-23. This is a new obstruction, not an all-state proof of F19. A Bargmann translation F(z)->F(z+b) is a nonunitary transformation on physical states; this note does not concern the unitary Weyl displacement, under which J/H^2 is always invariant.

## Flat-orbit theorem
Let f be a nonzero single-mode pure state with a finite exponential moment of its coherent-amplitude density in a neighborhood of the origin. This holds in particular for F_s(z)=F(sqrt(s) z) for any square-integrable Bargmann input F and any 0<s<1. If R(F(.+b))=J/H^2 is constant on a neighborhood of b=0 in the complex plane, then W_f is nonnegative, and R(f)=M(f)/H(f)^2<=1. By Hudson's theorem f is a pure Gaussian. Conversely all pure Gaussians have constant R on their Bargmann-translation orbit, since this operation merely changes their displacement and scale.

**Physical normalization.** Use r=(x,p), dmu=dr/(2pi), A_f(r)=exp(-|r|^2/4)F((x-ip)/sqrt(2)). Normalize H(f)=(1/2)int|A_f|dmu=1. Write nu=|A_f|dr/(4pi), mu=|W_f|dr/J, both probabilities. For the translation by b put u=sqrt(2)(Re b,-Im b). Directly
    H(F(.+b))/H(F) = exp(-|u|^2/4) M_nu(u/2),
    J(F(.+b))/J(F) = exp(-|u|^2/4) M_mu(u).
Here M_rho(u)=int exp(u.r)drho. For H change variables r->r+u. For J use the exact Wigner translation identity
    W_{F(.+b)}(r)=exp(|b|^2/2+u.r) W_f(r+u/2);
the proof by normal ordering is in TERMINAL_OU_CENTRAL_WITNESS_AND_WEIGHTED_SUBLEVEL.md. Thus flatness yields
    M_mu(u) = exp(-u.u/4) M_nu(u/2)^2 .
For complex u, u.u denotes the bilinear dot product. Both sides are holomorphic in a connected tube about the imaginary axes because the coherent-amplitude exponential moment also gives a Wigner exponential moment. One proof: coherent synthesis twice bounds |W_f(r)| by a Gaussian about (y+z)/2 integrated against |A_f(y)A_f(z)|dmu(y)dmu(z). The identity on an open real neighborhood continues to the tube by the identity theorem applied successively in the two complex coordinates. For Gaussian-attenuated input all these transforms are entire: |A_{F_s}(r)|<=||f|| exp(-(1-s)|r|^2/4).

At u=ik this gives
    muhat(k)=exp(|k|^2/4) nuhat(k/2)^2 ,
where hat uses exp(-ik.r), equivalently replace k by -k. Since |muhat|<=1, |nuhat(k)|<=exp(-|k|^2/2). Fourier inversion makes nu a real analytic density. The positive Gaussian multiplier relating nu to |F| is analytic and nonzero. At a zero z0 of F of order d, divide |F| by the nonvanishing real-analytic modulus of the remaining holomorphic factor. The function |z-z0|^d must be real analytic on the plane; on a straight line this forces d even. The even divisor on the simply connected plane gives an entire square root, up to an overall sign. Write
    F(z)=G(z/sqrt(2))^2 .
Since H(F)=int |F| dGamma_2=1, changing variable shows ||G||_Fock^2=int |G|^2 dGamma_1=1. Consequently nu is precisely the law of sqrt(2) U for U distributed by the ordinary Husimi probability Q_g=|A_g|^2 dr/(2pi).

In these physical units Qhat_g(k)=exp(-|k|^2/4) What_g(k). The Gaussian cancels in the previous identity and
    muhat(k)=What_g(k/sqrt(2))^2 .
This is a square, not an absolute square. Its inverse transform is the reduced center-port Wigner of a balanced splitter with identical pure inputs:
    2 int W_g(y) W_g(sqrt(2)r-y)dy = pi W_g(r/sqrt(2))^2 .
For a direct proof, take x=r/sqrt(2). Reflection about x conjugates the density matrix by displaced parity Pi_x. The pure-state overlap Tr(rho Pi_x rho Pi_x)=|<g|Pi_x|g>|^2=pi^2 W_g(x)^2, while Moyal gives the same trace as 2pi int W_g(y)W_g(2x-y)dy. Thus |W_f(r)|/J=pi W_g(r/sqrt(2))^2.

Both Wigner functions are real analytic. In the attenuated case the pointwise bound on F_s implies |G(z)|<=C exp(s|z|^2/2), a strictly sub-Fock Gaussian growth. In the exponential-tail version, |A_g(y)|^2=|A_f(sqrt(2)y)|; Cauchy--Schwarz with a slightly smaller exponential weight gives a finite exponential moment for |A_g|. The analytic tube for Wigner follows by complexifying the coherent cross-Gaussian formula: imaginary translation of r in a sufficiently narrow strip costs at most exp(C|Im r|(|y|+|z|)+C|Im r|^2), integrable against the two coherent amplitudes. The real-analytic functions W_f and |W_f| coincide on a nonempty open set because int W_f=M>0. By analytic continuation they coincide everywhere, so W_f is nonnegative and J=M. H(f)>=||f|| is the one-mode coherent-amplitude inequality. Alternatively Gaussianity then gives R<=1 immediately by the direct Gaussian formula. No inequality on *general* perfect-square Bargmann states has been assumed. All three independent team audits confirmed the attenuated case and physical factors.

## Consequence for the terminal OU obstruction
Assume S=sup J/T>1 and let f attain S. For fixed 0<s<1 define
    B(s)=E_{a~Gamma_(1-s)} [ S T(F(a+sqrt(s).))-J(F(a+sqrt(s).)) ] .
The integrand is nonnegative and continuous. If B(s)=0, every Bargmann translation F_s(.+b) has the same ratio S, with b=a/sqrt(s). The theorem gives R(F_s)<=1, a contradiction. Hence B(s)>0 at every 0<s<1 for an arbitrary, not necessarily finite-rank, maximizer. With the established finite moments this extends to the whole space the positivity step in TERMINAL_OU_GAIN_TO_GAP_BOOTSTRAP.md. Likewise the actual unattenuated optimizer, which enjoys an exponential moment, cannot have an identically zero analytic two-real-parameter tilt deficit on any neighborhood. Its first nonzero homogeneous Taylor term is of finite even degree and nonnegative. This does not specify that degree or preclude a nonflat contact with S>1.
