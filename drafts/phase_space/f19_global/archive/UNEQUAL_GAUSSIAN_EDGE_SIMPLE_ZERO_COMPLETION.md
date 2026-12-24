# A simple zero of the marked quadrature cannot hide the unequal-Gaussian Wigner edge

Companion to UNEQUAL_GAUSSIAN_COVARIANCE_SIGNED_EDGE_NONSTATIONARITY.md (read first for conventions). **Together the two notes exclude every pure superposition of two Gaussians of unequal covariance, with arbitrary displacements and nonzero complex weights, as an ambient local maximizer of the one-mode J/H^2.** This is a nonstationarity theorem for a class which includes broad, infinite-stellar-rank states, NOT a proof that its pointwise ratio never exceeds one and NOT a solution for arbitrary states. Equal covariances are not part of this proof.

## Uniformly high-order averaging at an actual sign edge

Use rotated canonical coordinates with affine asymptote normal value c; midpoint (R,c); offsets (u,v); lambda0=2R, here written L. In the moving box |u|,|v|<=K sqrt(log L), the ratio of the active diagonal to the cross magnitude is EXACTLY
  C exp(-k zeta'),   zeta' = L v [1 + 2(u+d0)/L + 2 d1 v/L],   k!=0 ,
for real constants d0,d1 independent of R. This is the factorization of the actual quadratic comparison about its affine asymptote. The coefficient of u/R is precisely +1: the nonzero other affine factor grows proportionally to the tangent coordinate R+u. Use w=zeta'/L for the normal variable on the box; v=w+O(|w|(1+|u|+|w|)/L) and d_u v=O(|w|/L). For fixed w the arcsine threshold is thus INDEPENDENT of u. The remaining small diagonal changes the true sign on a set of exponentially small measure: at fixed w the phase variable is monotone with derivative of size R; a circle level strip |cos(phi)+t|<eps has angular measure at most C sqrt(eps) uniformly in t, and incomplete periods obey the same bound. Here eps=O(exp(-c0 R^2)).

Expand sign(C exp(-k L w)+cos(phi)) at fixed w in its angular Fourier series. Its mean is m(Lw) as in the companion note, while the nonconstant coefficients are O(1/|j|) uniformly in w: each angular function is a sign of one interval and its complement. Against the Gaussian-Schwartz cross window b(u,v), the remaining factor exp(-iL(v-w)) and the Jacobian have fixed-order u derivatives bounded by polylog(L) in the growing box; no derivative hits the Fourier coefficients. At fixed w, |d_u phi| remains comparable to R and higher derivatives are at most polylog(L). Integrating in u by parts any prescribed number of times bounds the resulting jth oscillatory integral by C_k polylog(L)/(|j|R)^k; a Poisson damping followed by dominated convergence justifies Fourier expansion. Choose the cutoff K per required order so its Gaussian tails also have negligible size. This proves that, to any fixed algebraic order, the actual sign may be replaced by m(zeta') in the integral. Symplectic shifts and displacements have already been included in c,d0,d1 and the chirp's lower-order affine phase.

## First two coefficients

Write b(u,v)=exp(2icu)W(g,f)(u,v) with fixed Gaussian g, and let the tempered Fourier transform be mhat(q) at the nonzero scalar frequency q. Set
   K0=mhat(1), K1=i mhat'(1), Kd=int exp(-i zeta) zeta m'(zeta)d zeta .
The last integral is absolutely convergent; Kd=-K0+iK1 by distributional integration by parts (normal transforms are always at q=1, not the step's delta at zero). Then the native signed integral has expansion, up to the fixed phase convention,
   I_R = K0 A/L + [ K1 B + 2 Kd int (u+d0)b(u,0)du ]/L^2 +o(L^-2),
   A=int b(u,0)du, B=int d_v b(u,0)du .
Indeed with zeta=Lv, the expansion of the window contributes zeta times its normal derivative; zeta'-zeta=2(u+d0)zeta/L+O(zeta^2/L^2). No smoothness of m at its onset is needed. A formal distribution expansion is made rigorous by splitting m into a limiting half-step and an exponentially decaying integrable remainder (choose either orientation). The map zeta->zeta' preserves the sign on the box, so the pure half-step term follows by ordinary endpoint integration by parts. In the remainder use zeta' as integration variable and Taylor-expand the smooth Jacobian, phase and window, not m. All absolute polynomial moments of the integrable remainder are finite and Gaussian u tails bound the error by o(L^-2). This gives the stated coefficient, equivalently by one integration by parts in the transformed remainder.

The exact Fourier-slice identity is
   int exp(i mu u)W(g,f)(u,v)du = const * ghat(v-mu/2) conjugate(fhat(v+mu/2)).
Thus when fhat(c)=0 but fhat'(c)!=0, A=0, B=const*ghat(-c)conjugate(fhat'(c))!=0 and int u b(u,0)du=B/(2i). The coefficient of L^-2 is
    (K1 -i Kd) B=(2K1+iK0)B .
This coefficient CANNOT vanish. With P(q)=int m'(zeta)exp(-iq zeta)d zeta, we have mhat(q)=P(q)/(iq) near q=1. The modulus of P from the arcsine-beta formula is
    |P(q)|^2 = tanh(pi q/(2|k|))/(pi q/(2|k|)),    q>0 .
In particular P(1)!=0 and its modulus is strictly decreasing at q=1. The imaginary part of (2K1+iK0)/K0 is 2 Re[P'(1)/P(1)]-1, strictly less than -1. This is independent of the shift C, which only changes the phase of P. It applies unchanged to a reversed threshold. Hence a marked simple quadrature zero still yields a strictly nonzero Wigner-side term of order R^-2. In a cone of strict single-packet Husimi dominance the Euler right side is O(exp(-cR^2)), just as for the leading edge coefficient.

## Completion of the remaining selection case

The companion proof already covers centered pairs and all pairs when the lab vacuum covariance is neither constituent covariance. If it equals one constituent, BOTH W transition lines of the other group are strict Husimi-dominance directions. If both position and momentum shifts vanish the centered proof applies. Otherwise, at least one of this group's two marked quadrature amplitudes is either nonzero or a simple zero.

For example on an a-edge of slope tau a, write the non-unit normal coordinate as d=p-tau a x, so its quadrature transform has phase kernel exp(-i d x-i tau a x^2/2). The unshifted packet transform is proportional to (a+i tau a)^(-1/2) exp[-d^2/(2(a+i tau a))]; the moved b packet's transform is proportional to
   (b+i tau a)^(-1/2) exp[-i(d-P/2)X-i tau a X^2/2] exp[-(d-P+tau aX)^2/(2(b+i tau a))] .
A zero of their sum is a double zero only if the logarithmic derivatives agree. At the marked intercept d=-a(tau bX+P)/(b-a), this difference, after multiplication by (a+i tau a)(b+i tau a), has real part (a-b)d-aP-tau abX=0 and imaginary part abX-tau aP. Thus a double cancellation requires P=tau bX. For the b group, swap the roles and opposite center shift, giving P=tau aX. Both signs cannot satisfy the required relation when (X,P)!=(0,0). Scaling the normal coordinate to unit length does not affect zero multiplicity. This argument also treats the countable accidental relative phases for which the leading edge amplitudes on both sides vanished. Choose the marked edge which is not double; its order R^-1 or R^-2 coefficient contradicts Euler.

Logical limit: having one or several isolated Gaussian-dominance edges at infinity is not forced for a general entire Bargmann function. No universal-optimum inference is made.