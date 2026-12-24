# Full F19 as one fixed critical-lattice signed discrete convolution norm

Private research result. This is a global equivalence, not a new bound or proof of the sharp endpoint. It requires neither a variable lattice nor a rational-flux limit. Independent variational audit: PASS on the density, sign formula, and normalization. Independent direct integration check described below. This removes a genuine density restriction from the earlier phase-only word route.

## 1. Exactly dense enough: a single critical rectangular lattice

Use physical Q,P and normalized Gaussian G(t)=pi^(-1/4)exp(-t^2/2). Fix positive l,k satisfying lk=2pi. Let M_{mk}g(t)=e^(imkt)g(t), T_{nl}g(t)=g(t-nl). Consider the union of all finite complex linear combinations of M_{mk}T_{nl}G, m,n integers. The phases are the ordered modulation/translation gauge, not the symmetric Weyl gauge. Every Schwartz function f can be approximated in H after a single f-dependent Weyl displacement by elements of this fixed countable comb span, despite the critical Gabor system's usual failure to be an M1 frame. Displacement leaves J/H^2 invariant. Thus the supremum on this span is the exact all-pure-state F19 supremum.

### A. Mandatory Zak zero and the unique Gaussian zero

Z_l f(x,theta)=sum_{j in Z} f(x+jl)e^(-ij theta). It is unitary from L2 into the strip bundle with measure dx dtheta/(2pi), 0<=x<l. A Schwartz f gives smooth Z_l f, with periodic theta and x-shift law F(x+l,theta)=e^(i theta)F(x,theta). If this continuous section never vanished, its winding as a loop in theta would be independent of x, by homotopy along x. Yet the endpoint relation increases that winding by one. Hence there is a zero. Under a Weyl displacement D(a,b), the Zak function is a nowhere-zero phase times F(x-a,theta-bl). We can therefore align some zero with (x0,theta0)=(l/2,pi), an interior point of the cell. No simple-zero assumption is made for this target F.

ZG=c exp(-x^2/2)Theta(x+i theta/l), Theta(z)=sum_j exp(-j^2 l^2/2-j l z). The entire Theta has periods/theta-quasi-periods
 Theta(z+2pi i/l)=Theta(z), Theta(z+l)=exp(lz+l^2/2)Theta(z).
Integrate Theta'/Theta on a generic fundamental rectangle's boundary avoiding zeros. The horizontal edges cancel by imaginary periodicity; right minus left vertical edges give l times the vertical side length 2pi i/l. Thus the argument principle gives exactly one zero counting multiplicity per rectangle. At z=l/2+i pi/l the terms for j and -j-1 cancel, since their Gaussian factors are equal and their parity signs opposite. Therefore this is precisely the unique, simple zero on the cell torus. One can use any translated fundamental rectangle avoiding its zero on the boundary. The section ZG is smooth, nonzero away from this one point.

### B. Exact H-small removal of the target zero

Work on the aligned f, denote its smooth Zak F. Choose a compactly supported smooth two-real-variable cutoff chi=1 near 0, support in a fixed unit disk. Put chi_e(x,theta)=chi((x-x0,theta-theta0)/e), extended periodically; e small enough that its support is in the interior of the chosen cell. F_e=(1-chi_e)F obeys the same section transition law and is zero near the sole ZG zero. The removed piece, when periodically extended by zero outside its compact support, satisfies
 chi_e F = e times a rescaled compactly supported function with uniformly bounded derivatives of every FIXED order.
Indeed F(z0)=0 and the ordinary fundamental theorem along a segment gives F(z0+e v)/e = int_0^1 grad F(z0+t e v) dot v dt; all derivatives are bounded on the fixed support. No analytic structure of F or order of its vanishing is required.

The Fourier coefficients of the removed piece on the rectangular 2D torus therefore obey, for every fixed N,
 |c_{mn}| <= C_N e^3 (1+e sqrt(m^2+n^2))^(-N)
by change of variables and integration by parts in the rescaled compact support. Fixed l,2pi coordinate rescalings alter constants only. Summing for N>2 using shells or integral comparison gives sum |c_{mn}|=O_f(e). This is the needed absolute Fourier bound, not just pointwise or L2 error.

For a fixed smooth b(x) compactly supported in (0,l) and equal to 1 on the cutoff support's x projection for all small e, extend b to a Schwartz function on R by zero. Its Zak on that cell is b(x). A periodic Fourier character exp(imkx-in theta) times Zb is exactly the Zak of M_{mk}T_{nl}b (since lk=2pi; check translation sign by reindexing). Therefore the inverse Zak of chi_e F equals the H-convergent sum of these lattice shifts of b with the displayed coefficients. Every shift has the same H(b), so
 H(f-f_e) <= H(b) sum |c_{mn}| = O_f(e).
No dangerous inversion of the Gaussian at its zero was performed.

### C. Finite Gaussian Fourier approximation and completion

F_e/ZG is smooth and periodic in both coordinates: the transition factors cancel, and the ratio is extended as zero on the removed neighborhood. Its Fourier coefficients are absolutely summable (integrate by parts four times), and their tails tend to zero in l1. Multiplying by ZG and taking inverse Zak maps each character to M_{mk}T_{nl}G, all with H=1. Thus finite truncations converge in H to f_e. Sending e to zero proves density up to displacement for every Schwartz target. For an arbitrary f of finite H, first use Schwartz density in the Feichtinger norm H (e.g. polynomial Fejer means of the Bargmann coefficients as in the earlier F19 notes). For each distinct approximant its aligning displacement may differ; this is harmless for the supremum because both J and H are exactly displacement invariant. H convergence controls J by the established polarized Wigner-H bound, and the ratio at a nonzero target is continuous. Thus
 sup over arbitrary pure f J/H^2 = sup over finite arrays on ANY ONE fixed critical lattice.
No all-state approximation is claimed within the unimodular phase-only orbit. The Gaussian lattice span is not asserted to be dense in H WITHOUT the f-dependent displacement; the joint Zak zero is a real restriction.

## 2. Exact coefficient kernels for arbitrary arrays, including all complex phases

Let e_{mn} be any finite complex array, not necessarily separable or from a unitary. Set f=sum e_{mn} M_{mk}T_{nl}G. In the half-cell gauge s=(q0,p0), 0<=q0<l,0<=p0<k, define
 C_s(m,n)=e_{mn}exp(i(mk q0 - nl p0)/2),
 K_s(r,u)=(-1)^(ru) exp(-[(p0+rk)^2+(q0+ul)^2]/4).
Discrete convolutions below are ordinary convolutions in the two ADDITIVE labels (m,n). In particular overline(C_s) is a coefficientwise conjugate, NOT its reflected version.

Use A_f(q,p)=<D(q,p)G,f>, D(q,p)g(t)=exp(ip(t-q/2))g(t-q), B_f(q,p)=<D(q,p)Pi f,f>=pi W_f(q/2,p/2), Pi f(t)=f(-t). For every lattice sample q=q0+jl,p=p0+hk the exact identities are
 A_f(q,p)=(-1)^(jh)(K_s*C_s)(h,j),
 B_f(q,p)=(-1)^(jh)(K_s*C_s*overline(C_s))(h,j).
For A, the Gaussian overlap of D(q,p)G with M_{mk}T_{nl}G evaluates to
 exp(i(mk q - nl p + mnkl)/2) exp(-[(q-nl)^2+(p-mk)^2]/4).
At the sample location its sign factor is (-1)^(mj-nh+mn)=(-1)^(jh+(h-m)(j-n)), using integer parity. The remaining phase belongs exactly to C_s.

For B insert ordered lattice packets indexed (m,n),(m',n') into the integral
 B_f(q,p)=int f(q/2+y) conjugate(f(q/2-y)) exp(-ipy)dy.
The product of the two real Gaussian envelopes is the vacuum normalization times exp(-(q-(n+n')l)^2/4) exp(-(y-(n-n')l/2)^2). Perform its Fourier integral at p-(m+m')k. The result is the Gaussian envelope at sum indices (M,N)=(m+m',n+n'), with phase
 exp(i[(m-m')k q-(n-n')l p +(m+m')(n-n')kl]/2).
Since lk=2pi, its lattice sign equals (-1)^(jM-hN+MN)=(-1)^(jh+(h-M)(j-N)). The residual phase is C_s(m,n)conjugate(C_s(m',n')), which is precisely the coefficient of ordinary C_s*conjugate(C_s) at sum indices. This also verifies reality of B: the conjugate of that convolution is itself by commutativity and K_s is real.

Normalized cell measure dmu=dq0 dp0/(2pi) has total mass one. Positivity and periodization show
 2H = int_cell ||K_s*C_s||_l1 dmu = X(e),
 2J = int_cell ||K_s*C_s*overline(C_s)||_l1 dmu = Y(e).
For the second identity, B=pi W(q/2,p/2), so its area factor is exactly four. Therefore the full F19 endpoint is EQUIVALENT to the single discrete norm problem
               sup_{e finite, e!=0} 2Y(e)/X(e)^2 = 1.
In particular the missing inequality is Y(e)<=X(e)^2/2 in this *integrated, coupled* expression. This formula subsumes the commuting axial word case: there e_{mn} factorizes as the two Fourier coefficient sequences (up to the ordered translation's index reversal), both unimodular Fourier symbols. General finite e need not obey either constraint.

## 3. Exact finite-dimensional optimization with controllable kernel tails

For finite support e, the Gaussian kernel is known explicitly. For a box of input indices |m|,|n|<=R, one may optimize over the compact coefficient sphere sum |e|^2=1. The corresponding finite set of Gaussian coherent vectors is linearly independent (their Bargmann factors are distinct complex exponentials; restrict to a generic line or use Vandermonde derivatives). Its exact Gram matrix has positive smallest eigenvalue lambda_R. In particular X(e)>=2 sqrt(lambda_R)>0 by the coherent minimal H bound. Hence 2Y/X^2 is continuous on this compact sphere and attains its maximum S_R. The sequence is nondecreasing, and lim_R S_R=the full S by the density theorem.

There is no hidden infinite numerical integral in a fixed finite problem. Convolution output tails outside a large rectangle are bounded by sum |e| times the absolute Gaussian lattice tails outside that rectangle enlarged by R, or (sum|e|)^2 and 2R for Y. These bounds are uniform for s in the compact cell. Each finite sum is a polynomial in the real and imaginary parts of e with analytic known coefficients, followed by an absolute value. Derivatives in s are uniformly summable Gaussian times polynomials for fixed R, e on its unit sphere. Triangle bounds give an explicit uniform quadrature Lipschitz error. Combined with finite coefficient nets (X,Y are Lipschitz on the sphere) this yields rigorous finite-support optimization in principle. It does NOT give a uniformly bounded size R or an efficient certificate extending to all R. No finite collection of test arrays solves the origin problem.

As a sanity check, VERIFY_FIXED_LATTICE_CONVOLUTION_FORMULAS.py independently evaluates the two one-dimensional physical inner products by direct fine-grid integration in the original coordinate, comparing to the exact signed discrete convolution sample on an independent phase-space grid (k=l=sqrt(2pi), cell grid 8 points per axis, 14 cells per axis for tails). Altogether three fixed cases, not a random search: one displaced coherent, a complex two-coherent cat, and a four-term complex array. Maximum |A_direct-A_conv|=2.361e-14, |B_direct-B_conv|=3.109e-14, maximum residual imaginary B below 3.60e-17. Ratios on the coarse integral grid respectively 1.0000000000, .9040453548, .8135388508. Raw output VERIFY_FIXED_LATTICE_CONVOLUTION_FORMULAS_RESULT.txt. These are numerical normalization tests only, no certified supremum.

## 4. Why ordinary coefficient Young or same-cell square cannot supply the sharp proof

Young applies for every cell s to B=K_s*C_s*conjugate(C_s), giving Y<=X||e||_1. To turn it into Y<=X^2/2 one might hope for a uniform extraction estimate ||e||_1<=H(f) (or even some fixed multiple of H). This is false by an arbitrarily large factor, even in exactly this dense single-lattice formulation.

At the Gaussian's sole Zak zero take chi_e as above, now consider f_e with Z f_e=chi_e ZG (no target shift required). The preceding local cutoff proof applies to the smooth vanishing ZG, giving H(f_e)=O(e). Its periodic multiplier chi_e has absolute Fourier coefficient sum bounded below by sup|chi_e|=1, and bounded above by a fixed constant (same scale estimate without vanishing factor). Smooth Fourier truncations can approximate this multiplier in l1 and simultaneously leave the associated state arbitrarily small in H. Choose tail <=e^2. Thus finite e-arrays exist with ||e||_1>=1-o(1) and H(f_e)=O(e), disproving any uniform coefficient-l1-from-H inequality. Normalization of f cannot change this homogeneous divergence. This obstruction is the true critical Zak zero, not numerical ill-conditioning. It prevents simply dropping one Gaussian kernel via Young. The previous RATIONAL_FLUX_ZAK_TORUS_LOCAL_SQUARE_GAIN_COUNTEREXAMPLE.md also shows failure of the alternative same-cell vacuum-relative square gain *even on actual unimodular phase orbit inputs*. Both are only obstructions to proof methods, not original F19 counterexamples.

A completion must retain the coupled s-dependence of both factors C_s and conjugate(C_s), or use as-yet-unproved cross-cell cancellation. The all-state reduction here is exact and has only one fixed lattice, but no integrated inequality with sharp coefficient 1/2 was obtained. A PSD relaxation of the quadratic form without its rank-one coefficient relation remains false by the Bell positive-cone examples.
