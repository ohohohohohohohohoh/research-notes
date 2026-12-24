# Matched-copy Bell measurement, exact positive-cone norm, and strict near-pure obstructions

Local analytic F19 working note, 24 December 2026. This does NOT prove or refute one-mode F19. It proves a sharp relaxation norm and exact directional obstruction to a positivity shortcut. No external priority claim.

## 1. Exact Bell versus heterodyne restriction

Use V_g f(x,p)=int f(t) conjugate(g(t-x)) exp(-2 pi i p t)dt, G(t)=2^(1/4)exp(-pi t^2), G2=G tensor G. For an operator A with Hilbert-Schmidt kernel K, make the balanced orthogonal change and one Fourier rotation
    w_A(q,p) = int exp(-2 pi i p s) K((q+s)/sqrt(2),(q-s)/sqrt(2)) ds.
This is a unitary map from Hilbert-Schmidt kernels to L2(R^2). In the unit-integral time-frequency convention W_A(x,xi)=int K(x+t/2,x-t/2)exp(-2 pi i t xi)dt it gives w_A(q,p)=W_A(q/sqrt(2),p/sqrt(2))/sqrt(2), so ||w_A||_1=sqrt(2) J(A). It is a balanced two-copy measurement on f and conjugate(f) when A=|f><f|; using f and f without conjugation generically gives a different quantity.

Let |z> be the usual coherent vectors, z=sqrt(pi)(x+i xi), dmu(z)=d^2z/pi=dx dxi, with any consistent Weyl gauge. Since the coordinate rotation and the partial Fourier preserve G2 and symplectic volume, covariance of the Gaussian STFT gives
    ||V_G2 w_A||_1 = int int |<z|A|y>| dmu(z)dmu(y) = 4 L(A).
Direct check: before the two rotations the STFT of K with G2 equals <pi(x,p)G|A|pi(y,-q)G> up to normalization-one phases; (-q) is from conjugation of the second kernel variable. For rank one this absolute value factorizes; L(|f><f|)=H(f)^2 where H=int |<z|f>|dmu/2. Thus F19 is equivalent to
    ||w_A||_1 <= ||V_G2 w_A||_1/(2 sqrt(2)),  A>=0 and rank A=1,                 (*)
or J(A)<=L(A) on that nonconvex cone. The exact rank condition is Kcoh(z,y)Kcoh(z',y')=Kcoh(z,y')Kcoh(z',y) for all coherent labels (with harmless phase factors cancelling). Passive rotations here are on the two-copy wavefunction, not on any auxiliary Gaussian probability distribution. General mixed F19 instead has denominator (1/4)(int sqrt(<z|A|z>)dmu)^2, at least L(A) by positive Schwarz. Counterexamples to the stronger lift are not counterexamples to mixed F19.

## 2. Sharp norm when positivity is retained but rank is dropped

Fourier inversion at the window center gives |w(q)|G2(0)<=int |V_G2 w(q,p)|dp for a.e. q (apply inversion to w(t)G2(t-q); alternatively first smooth approximate and use the modulation space reconstruction). G2(0)=sqrt(2). Hence J(A)<=2L(A) even before positivity. For fully elementary normalization at low regularity, Gaussian Fourier cutoff gives averages of w near q and the bounded continuous window, then converges at Lebesgue points whenever the right side is finite. Let A_s=(1-s) sum_{n>=0} s^n |n><n|, 0<=s<1. Its Wigner is nonnegative, J(A_s)=Tr A_s=1 (e.g. coherent Gaussian mixture or Laguerre generating function). The normalized coherent double integral is
    L(A_s)=(1-s) E exp(s Re(conjugate(Z)Y))=1/(1+s),
where Re and Im parts of both independent variables Z,Y are independent standard normal random variables. This proves constant 2 optimal already on positive trace-one Gaussian states. Compare the *different* relaxation retaining rank one but allowing independent inputs; there the previous note gives sqrt(2) in J/H(f)H(g), while F19 asks 1 on their common restriction.

## 3. All positive transverse directions at a coherent state fail at first order

Let P0=|0><0| and B be integrable in both norms with finite trace. For self-adjoint B, dominated convergence since W0>0 at every finite point gives
    J'(P0;B)=int W_B=Tr B.
Similarly <z|P0|y> is strictly positive real in the canonical gauge, and the absolute-value difference quotient for L is dominated by |<z|B|y>|. The derivative equals
    L'(P0;B)=(1/4)Re int int <z|B|y>dmu(z)dmu(y)=<0|B|0>.
For the last step, integrate on product disks and use int_disk |z>dmu=2(1-exp(-R^2/2))|0> from the angular Fock expansion. In particular the derivative of J-L is exactly Tr B-<0|B|0>, strictly POSITIVE for every positive B not supported on the vacuum. This transports to any coherent projector by displacement. In contrast the derivative vanishes on every ordinary rank-one tangent B=|h><0|+|0><h| in this domain. Thus even infinitesimal extrapolation from rank one to a positive cone loses the desired inequality. This alone does not ensure any Wigner negativity; the next example does.

## 4. Strict rank-two counterexample with Wigner negativity, arbitrarily near a pure state

For real t>0 form A=|psi><psi|+d|1><1|, psi=|0>+t|1>, d=k t^4, and fix 1/2<k<1. Normalize by trace if desired; both sides are homogeneous in A. In coherent integral coordinates,
    L(A)=E |(1+t conjugate(Z))(1+tY)+d conjugate(Z)Y|.
For the unperturbed expectation it is h(t)^2, h(t)=E|1+tZ|=1+t^2/2+t^4/8+O(t^6). Proof: for t|Z|<=1/2, the angular average expansion is sum_m binom(1/2,m)^2(t|Z|)^(2m); truncate after m=2 with uniform O(t^6|Z|^6), then use E|Z|^2=2 and E|Z|^4=8. The complement is exponentially small with all polynomial factors. For d>0 the ratio of perturbed minus unperturbed norm integrands divided by d tends pointwise to Re(conj(Z)Y) as t tends to zero and is bounded by |ZY|. Its mean therefore tends to zero. Hence
    L(A)=1+t^2+t^4/2+o(t^4) < 1+t^2+k t^4=Tr A <= J(A)
for sufficiently small t. To check Wigner sign, in a canonical coordinate u=2 alpha its polynomial relative to the vacuum Gaussian is
    1-(t^2+d)+(t^2+d)|u|^2+2t Re u.
The minimum is d/(t^2+d)-(t^2+d)=(k-1)t^2+O(t^4)<0. Thus there is a genuine negative open disk, not a thermal example with absent interference. The normalized purity is 1-2d/(1+t^2+d)^2 -> 1 and the density matrix converges in trace norm to P0. This rules out threshold-purity repairs of (*) even with genuine auto-Wigner negativity, rank at most two, and smooth finite Fock input. It does not rule out stability estimates with an explicit rank defect correction.

## Remaining question

Is the dimension-one Bell/heterodyne gain exactly two on the positive-semidefinite *rank-one* coherent kernel (all its 2x2 minors identically vanish)? Hermitian symmetry, positivity, Wigner negativity and even high but nonunit purity are jointly insufficient. The inversion above discards the phases in a single real output fiber. Recovering the extra factor using coupled rank-one fibers is still unproved. No new original F19 lower/upper bound follows from the obstructions here.
