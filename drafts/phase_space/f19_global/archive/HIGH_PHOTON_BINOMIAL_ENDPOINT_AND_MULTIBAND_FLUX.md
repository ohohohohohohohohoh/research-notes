# High photon count, arbitrary coherence amplitude; and a low-mode obstruction for the flux problem

Private F19 working proof. The first theorem concerns the original sharp J<=T. The second, distinct theorem concerns N/D with arbitrary interacting high modes. Neither is an all-state proof.

## I. Every vacuum / fixed n subspace with n>=80
For every integer n>=80 and every pure or mixed state supported on span{|0>,|n>}, J<=T (strict except vacuum). This numerical cutoff is chosen for elementary bounds and is not optimized. Earlier primary work covers n=1,2,3,4,5: https://research.shunyaekam.com/papers/sparse-fock-coherence/ and https://research.shunyaekam.com/papers/single-rail-wigner/ . No priority claim or conclusion about intermediate n is intended.

Scale the vacuum amplitude to one, rotate the phase, and write F=1+e z^n/sqrt(n!), e>=0. The pure |n> endpoint follows from the estimate below. For X~Exp(1), put B(X)=(2X)^(n/2)/sqrt(n!), H_n=E B, z=e H_n, U=B/H_n=X^s/Gamma(s+1), s=n/2. Write m(b)=average_theta |1+b exp(i theta)|, h=H(F)=E m(z U). The radial Wigner polynomial before absolute integration is
    1+2 e B(X)cos(n theta) + e^2 (-1)^n L_n(2X).
Consequently, with J_n=int exp(-x)|L_n(2x)|dx,
    J(F)<=1+(9/5)(h-1)+z^2 J_n/H_n^2.                            (1)

Here are precise angular details. K(b)=average |1+2b cos(theta)|-1 vanishes for b<=1/2 and is 2/pi times [sqrt(4b^2-1)-arccos(1/(2b))] otherwise. For 1/2<b<=1, write u=1/(2b). Then K/b^2=(8/pi)(u sqrt(1-u^2)-u^2 arccos u), nonincreasing as a function of u>=1/2: its derivative has the sign of sqrt(1-u^2)-2u arccos u<=0. Thus K<=K(1)b^2 with K(1)=2sqrt(3)/pi-2/3<.45. For b<=1 the binomial angular expansion m(b)=sum_{k>=0} binom(1/2,k)^2 b^(2k)>=1+b^2/4, including b=1 by continuity. For b>=1, m(b)=b m(1/b)>=b+1/(4b), and K'(b)=(4/pi)sqrt(1-1/(4b^2))<=4/pi<1.35 <= (9/5)(b+1/(4b)-1)'. Combining across one proves K<=(9/5)(m-1). Also m(b)>=sqrt(1+b^2/2) for all b, by squaring the same two binomial lower bounds.

**Diagonal uniform margin.** In normalized Laguerre L^2 the multiplication operator x for argument 2x has diagonal j+1/2 and off-diagonals (j+1)/2, j/2 up to signs. The polynomial degree increases by at most one per application. For w_n(x)=exp(-x)(-1)^n L_n(2x), ||w_n||_2=1/sqrt(2), so ||x^k w_n||_2<=[2(n+k)+1]^k/sqrt(2) by restricting to j<=n+k and bounding the symmetric Jacobi operator by its maximum absolute row sum. Splitting at L>0 and Cauchy-Schwarz separately on [0,L] and [L,infty) gives
    J_n<=sqrt(L/2) [1+( (2(n+k)+1)/L)^k /sqrt(2k-1)] .
For k=8 choose L=(2(n+8)+1)15^(1/16). Log-convexity and duplication of Gamma give H_n^2=sqrt(pi) Gamma(1+n/2)/Gamma((n+1)/2)>=sqrt(pi n/2). Hence for n>=80,
    J_n/H_n^2 <= sqrt((2/pi)(1+8.5/n)) 15^(1/32) (16/15) < .98 .
The rounding follows, e.g., from pi>3.14 and 15^(1/32)<1.089 (raise to the 32nd power).

**Husimi amplitude uniformly for all z.** The size-biased distribution U dPr of X is Gamma(s+1,rate=1). Separating ordinary mass X<=8 from size-biased mass X>8 gives, by m(b)>=max(1,b),
    h>=1-exp(-8)+z[1-exp(8)2^(-(s+1))].
The bound on the lower gamma tail follows from Markov applied to exp(-X) under the size-biased law. For s>=40 the exponential error is <2e-9. Thus for z>=1/20, h-1>=.993 z and h-.8>=.999 z, so (h-1)(h-.8)>.98 z^2.

For 0<z<=1/20, m(b)>=sqrt(1+b^2/2) yields
    (h-1)/z^2 >= E_size [ U / (2(sqrt(1+z^2 U^2/2)+1)) ] .
The integrand increases with U and decreases with z. On X>=s/2, U>100 for every s=n/2>=40: at s=40 this is 20^40/40!>100, and the quantity (s/2)^s/Gamma(s+1) increases with half-integer steps since Gamma(s+3/2)/Gamma(s+1)<=sqrt(s+1) and (1+1/(2s))^s>=1.5. The lower bound on the ratio is therefore at least 1.5 sqrt((s+1/2)/(2s+2))>1. Size-biased mass of X<s/2 is at most exp(s/2)2^(-(s+1))<.001. It follows the last expectation exceeds .999*100/[2(sqrt(13.5)+1)]>10. As h-.8>=.2, (h-1)(h-.8)>.98 z^2 here too. Substitution in (1) gives J(F)<h^2. For mixtures, J is convex and T(rho)>=sum p_i T(f_i) by the vector-valued triangle inequality applied to the componentwise square roots of their weighted Husimi densities.

## II. Arbitrarily many interacting high bands cannot by themselves maximize the nodal derivative
Define rho=2sqrt(2)/pi<1. For every sequence of pure states centered by their own coherent-amplitude mean, scaled to H=1, with finite D>0 and every fixed nonvacuum Fock coefficient tending to zero, 
    limsup N(f_j)/D(f_j)<=rho.
Indeed on any subsequence with D/T->infty this is the all-sequence high-variance theorem (alternatively send q to 1 after n to infinity in the exact Gaussian marker bound). On a subsequence of bounded D/T, the centered second absolute Husimi moment is bounded, hence amplitudes are uniformly tight. Bounded Fock norm and local Montel compactness give a subsequence converging in H by tightness. Since each fixed nonvacuum coefficient tends to zero, its limit must be vacuum up to a scalar of modulus one, and H^2/M->1. The all-rank SHARP_NODAL_DERIVATIVE_COHERENT_BOUNDARY.md gives the stronger limsup 2/pi in this case. The two alternatives cover every subsequential limsup.

In particular there exist a finite k and epsilon>0 such that every centered H=1 candidate with N>=D>0 has sum_{j=1}^k |f_j|^2>=epsilon: otherwise a diagonal sequence contradicts the preceding bound. This applies with no restriction on the number or phases of off-diagonal high bands; for an exactly gapped state with any high-order parity symmetry the mean-centering is automatic. Mean-centering matters. No explicit k or epsilon is supplied here. On the larger sequential condition of vanishing fixed coefficients (not literal exact zeros), rho is sharp via the two well-separated opposite-squeeze packets and diagonal limits described in NODAL_TRANSFER_FIXED_JET_FACTOR_TWO_OBSTRUCTION.md: first send separation to infinity at fixed squeeze, then squeeze to infinity. Equal coherent-amplitude weights and opposite centers leave a vanishing coherent mean by Gaussian overlap at each fixed squeeze; center by the corresponding vanishing displacement. This proves sharpness without requiring the packets to be exactly gapped.
