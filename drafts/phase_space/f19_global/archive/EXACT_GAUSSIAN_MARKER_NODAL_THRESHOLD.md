# Exact Gaussian filter marker: exclusion of all score variances at least 1050

Private proof. For every nonzero pure state with finite relevant absolute coherent moments, write n=D/T. If n>=1050 then N<D. Therefore any possible maximizer of J/T with J/T>=1 and N>0 obeys n<1050 and centered physical coherent-amplitude mean-square radius V=2n+4<2104. Previously the nonsharp cutoff V<9,000,000 was available. This does not prove the inequality in the remaining finite variance interval. No numerical sampling of states is used.

Physical coordinates r=(q0,p0), phase-space resolution measure dr/(2pi), oscillator Nhat=(Q^2+P^2-I)/2. W_vac=exp(-|r|^2)/pi. H(f)=(1/2)integral |<r|f>| dr/(2pi), J=||W_f||_1, T=H^2, N=-(1/4)integral sgn(W_f) Delta W_f, D=T Var_nu(F'/F) in complex Bargmann units. Center the coherent amplitude by displacement and set H=1 by homogeneity. Then nu_phys=|<r|f>| dr/(4pi); V=E_nu |r|^2=2n+4 by Gaussian integration by parts in the Bargmann plane. All variances and N/T are displacement invariant.

## 1. No derivative error in the Gaussian localization marker
Take 0<q<1 (thermal parameter, not a quadrature), and L_y=(1-q)D(y)q^Nhat D(-y), a trace-one thermal phase-space kernel. With dmu(y)=dy/(2pi), its first three operator moments are
    integral L_y=I,    integral y_i L_y=R_i,    integral |y|^2 L_y=Q^2+P^2+c I,  c=(1+q)/(1-q).
These follow by convolution of Wigner Weyl symbols, since the seed is centered and has second moment c (thermal oscillator occupation q/(1-q)); alternatively test coherent diagonal matrix elements using the Gaussian integral. Thus for rho=|f><f|,
    -Delta W_f=integral integral (|y-v|^2-2c) W(L_y f,L_v f) dmu(y)dmu(v).
Indeed the RHS is the Wigner symbol of sum_i [R_i,[R_i,rho]], since the added thermal constants cancel exactly. Take real parts and pair with sgn(W_f)/4 to get N. This identity and the bounds below hold first in Schwartz class; for finite second absolute coherent moment, coherent reconstruction with bounded-radius cuts approximates in the weighted L1 amplitude norm (Gaussian overlap bounds the remainder), so the terms converge in L1 including the Wigner Laplacian. The identity can also be interpreted weakly then identified in L1 using the marker.

Set h_y=D(-y)L_y f, p_y=H(h_y), m=2/(1+q). The joint density
    (1/(2m)) |<r|h_y>| dmu(r)dmu(y)
is a probability. Its variable U=y+qr has law nu_phys, and r is independent normal with covariance 2I/(1-q^2). This follows from
    |<r|h_y>|=(1-q) exp(-(1-q^2)|r|^2/4) |<y+qr|f>|.
In particular Y=U-qr has density p_y dmu(y)/m. With independent copies let k=|Y-Y'|, t=U-U', X=-q(r-r'). Conditional on t, K=Y-Y'=t+X with X~N(0,vI), v=4q^2/(1-q^2). Thus E k^2=2V+2v.

## 2. Second-order real-phase averaging
For any complex A on the line with two integrable derivatives (or integrate along parallel lines on the plane),
    integral |Re[e^(ikx)A(x)]| <= (2/pi)||A||_1 + C/k^2 ||A''||_1,  k!=0,
    C=(4/pi)(pi^2/24+log(2)-1/2) < .770.
Proof: use the Fourier series for |cos|, with nonconstant absolute coefficients (4/pi)/(m^2-1), m=2,4,.... The mth term involves Phi_m(A)=|A| exp(im arg A) and frequency mk. The real-plane derivative ||D Phi_m||<=m. Its Hessian on a vector b has modulus <=(m^2-1) D^2|z|[b,b], since only tangential velocity enters for a homogeneous degree-one angular harmonic. This domination also holds distributionally: the gradient is bounded and the complex-plane origin has zero flux in the small-radius limit. Convolve both functions in the target plane with the same positive mollifier. Integrating the second derivative of |.|_eps(A(x)) along x, its nonnegative tangential term is bounded by ||A''||_1 because the linear gradient term has modulus at most |A''|. Passing to the limit, the total variation of Phi_m(A)'' is at most (m+m^2-1)||A''||_1; cusp atoms at real simple crossings are covered. A constant mollification remainder at A=0 can be subtracted and compact cutoffs used first. Two integrations by parts, then summation of (4/pi)[1/m^2+1/(m(m^2-1))], give the claimed C. The two elementary sums are pi^2/24 and log(2)-1/2.

Undoing the wave-packet centers writes each cross Wigner ReW(L_yf,L_vf) as a midpoint shift times the real part of a linear-frequency modulation of G=W(h_y,h_v), frequency k in direction e=J_90(K)/|K|, with an immaterial constant phase. Nistal's bilinear inequality gives ||G||_1<=sqrt(2) p_y p_v. Thus on k^2>=2c, the averaged main term has factor a=2sqrt(2)/pi; on k^2<2c the unaveraged bound sqrt(2) is valid even though the marker has negative sign. Integrating gives
    N <= (m^2/4)[ a(E k^2-2c)+(a+sqrt(2)) E(2c-k^2)_+ ] + remainder,
    remainder <= (C/4) integral integral (1-2c/k^2)_+ ||partial_e^2 G||_1 dmu(y)dmu(v).
There is no unbounded 1/k^2 near the origin. Conditional on t, centered Gaussian translation maximizes E(2c-|t+X|^2)_+ by radial monotonicity (integral of indicators of disks). At t=0 its value is 2c-2v(1-exp(-c/v)), since |X|^2 is exponential with mean 2v.

## 3. Directional averaging of the derivative remainder
Reconstruct h_y,h_v into coherent packets at r,r'. The second directional derivative of their unit cross Wigner has norm <=4+omega^2, where omega=(r-r') dot Khat up to sign. Indeed its one-dimensional Gaussian factor is exp(-x^2) exp(i omega x), with derivative multiplier 4x^2-2-omega^2-4i omega x; its modulus is at most 4x^2+2+omega^2. Integrating x against exp(-x^2)/sqrt(pi) gives 4+omega^2. The two coherent reconstruction amplitudes carry the normalization factor (2m)^2. Therefore
    remainder <= C m^2 [4 + E (1-2c/|K|^2)_+ (X dot Khat)^2/q^2 ].
We claim the last expectation before division by q^2 is <=v, rather than 2v. Indeed c/v=(1+q)^2/(4q^2)>=1. By rescaling it suffices to show, for X~N(0,I2), arbitrary t, K=t+X and w(k)=(1-2/|k|^2)_+, that E w(K) (X dot Khat)^2<=1. Set F_ij(k)=w(k) khat_i khat_j. Two Gaussian integrations by parts give E X_i X_j F_ij = E tr F+E div div F (summed). In dimension 2 this Hessian contraction distribution is w''+2w'/r, equal to (2/sqrt(2))delta(r-sqrt(2))-4 r^(-4) 1_{r>sqrt(2)}. Gaussian approximation justifies both steps; there is no origin singularity since w vanishes on a neighborhood.
Put y=|t|^2/2 and x=r^2/2 and expand the positive Bessel kernel exp(-x-y)I0(2sqrt(xy)). In e^y[1-E w(K)(X dot Khat)^2], the coefficient of y^j/(j!)^2 equals
    integral_0^1 exp(-x)x^j dx + integral_1^infty exp(-x)(x^(j-1)+x^(j-2)) dx - 2/e.
For j>=2 this is nonnegative since both powers in the second integral are >=1. For j=1 this is 1-3/e+E1(1)>0, using E1(1)>= (exp(-1)-exp(-2))/2. For j=0 directly E w(X)|X|^2=2/e<1. All exchanges of the Bessel series with integrals are justified by positive or absolute terms. This proves the stated uniform directional estimate. In consequence
    remainder <= C m^2 [4+4/(1-q^2)].

## 4. Certificate
    N <= A n+B,  A=m^2 a,
    B=(m^2/4){a[8+2v-2c]+(a+sqrt(2))[2c-2v(1-exp(-c/v))]}
      +C m^2 [4+4/(1-q^2)].
Choose q=19/20. Rational intervals in verify_gaussian_marker_nodal_threshold.py give A<0.947079, B<55.532, and 1050(1-A)-B>0.03646. Thus every input n>=1050 has N<D, as claimed. The exact 1 cannot follow just by substituting n=0 into this affine upper: the additive bound is deliberately not sharp on coherent states. No public submission and no claim that a violating input with n<1050 actually exists. Source of bilinear input: https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex .
