# Number-state verification of the stronger endpoint flux criterion

This note proves N(f) < D(f) for every |n> with n >= 1, equality for vacuum. The claim is about the N,D of NODAL_SCORE_OU_DEFECT_IDENTITY.md, not a new proof of the open sharp constant for all states. Displacements preserve N and D. The number-state calculation alone does not address arbitrary superpositions, nor reduce the interpolating average to number states.

## Definitions
Physical coordinates r=(q,p) with vacuum W_0(r)=exp(-|r|^2)/pi, Bargmann F(z)=sum c_n z^n/sqrt(n!), H=integral |F| dGamma_2, T=H^2, J=integral |W| d^2r. Gamma_c has density exp(-|z|^2/c)/(pi c). nu=|F|dGamma_2/H, D=T Var_nu(F'/F). N=-(1/4) integral sgn(W) Delta W. For a regular nodal set, N is half the integral of |grad W| along that set; equivalently N=integral Gamma_2(z) delta(S(z)) |grad S(z)|^2 d^2z, with W(r)=exp(-|r|^2) S(sqrt(2)(q+ip))/pi. In this formula Gamma_2(z) denotes its density.

## All integer n
Put x=|r|^2, P_n(x)=(-1)^n L_n(2x), w_n=exp(-x)P_n(x). Then J_n=integral_0^infty |w_n(x)| dx. Direct gamma integration with F=z^n/sqrt(n!) gives T_n=2^n Gamma(1+n/2)^2/n! and D_n=nT_n: nu is radial, mean F'/F is zero, and E_nu[n^2/|z|^2]=n for n>0. N_0=D_0=0.

The oscillator identity below gives N_n=integral_0^infty (2n+1-x)|w_n(x)| dx. Set L=2n+1; dropping the negative tail and applying Cauchy--Schwarz and standard Laguerre orthogonality (integral exp(-2x)L_n(2x)^2 dx=1/2) yields N_n <= L^(3/2)/sqrt(6). For n>=6 this is strictly smaller than nT_n. Indeed T_{n+2}/T_n=(n+2)/(n+1). For n=6,7, verify using T_6=16/5,T_7=35pi/32. The ratio L^(3/2)/(sqrt(6)nT_n) decreases at each step of two: (2n+1)^3(n+2)^4-(2n+5)^3n^2(n+1)^2 = 16 n^5 + 108 n^4 + 264 n^3 + 283 n^2 + 128n + 16 > 0.

For n=1,...,5 use the exact nodal formula, over the simple positive zeros x_j of P_n:
    N_n=2 sum_j x_j |P'_n(x_j)| exp(-x_j).
The substitution is x=|z|^2/2, so |grad_z S|^2=2x P'_n(x)^2; Gamma_2 becomes exp(-x)dx under radial averaging. The accompanying package-free Python verifier isolates n distinct sign-changing roots with dyadic rational endpoints; degree n then proves no other roots. Derivative intervals use the mean value theorem and an absolute-coefficient polynomial majorant. The exponential bound exp(-l) <= 1/sum_{k=0}^{32} l^k/k! and pi>3.14159 suffice. Certified rounded brackets (six fractional digits):
    n    N upper       nT lower
    1    1.213062      1.570795
    2    2.987929      4.000000
    3    5.184753      7.068577
    4    7.734828     10.666666
    5   10.596596     14.726203

## Oscillator identity and optimizer consequences
For a finite polynomial state and absolutely integrable extensions, let b=sgn(W_f), n_op=(Q^2+P^2-I)/2, W(f,g) the cross Wigner normalized by W(f,f)=W_f. The Bopp operator rules for multiplication from left/right give
    W_{n_op rho+rho n_op}=(|r|^2-1)W_f - (1/4)Delta W_f.
For example sum of left and right q^2 symbols is 2 q^2 W - (1/2) partial_p^2 W; likewise exchange q,p. Therefore, for ANY scalar v,
    N(f)=integral (2v+1-|r|^2)|W_f| + 2Re integral b W(f,(n_op-v)f).
This yields the above exact number-state integral and extends to sufficiently localized maximizers by approximation.

In a displacement frame with E_nu(F'/F)=0, integration by parts gives E_nu |F'/F|^2 = Re E_nu [z F'/F] (use Delta|F|=|F||F'/F|^2 and the Gaussian log derivative). The first variation at a maximizer of J/T yields Re integral b W(f,n_op f)=S D(f). The existing necessary condition N>=S D therefore yields E_mu |r|^2<=1+D/T, mu=|W|/J. If ||f||_2=1, purity gives integral W^2=1/(2pi); Cauchy bounds L J - integral |r|^2 |W| <= L^(3/2)/sqrt(6), L>0, and L=(8/3)J^2 optimizes, yielding
    J^2 <= (9/8)(1+D/T).
This necessary condition, and the covariance/Laplace order obtainable by nonunitary displacement filters, do not by themselves prove S=1. For an arbitrary centered, normalized f, the bilinear estimate ||W(f,g)||_1 <= sqrt(2)H(f)H(g) and the same Bopp identity instead give the useful sufficient criterion
    N-D <= (2v+1)^(3/2)/sqrt(6) - vT + (2sqrt(2)+1) H(f)H((n_op-v)f)
for v>=-1/2, whenever the stated moments exist.

Sources/definitions: https://openquantumproblems.com/p/F19 and the adjacent local OU defect note. Wigner entropy nodal-flux precursor: https://arxiv.org/abs/2310.19296 . No public submission.
