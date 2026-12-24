# Magnetic-dilation threshold for exponential escape at an F19 maximizer

23 Dec 2026. Conditional on f being an actual pure maximizer of S=sup J/H². This is a theorem on all such maximizers, not an exclusion of their infinite stellar rank and not an F19 endpoint proof. Uniform improves earlier cutoff exponent, but does not give an explicit controlled finite-dimensional optimum.

Lab Bargmann coordinate z=x+iy; write a(z)=|F(z)|exp(-|z|²/2), H(F)=int a d²z/(2pi), phase phi=arg F, and ell_F(h)=int h(z)e^(-i phi(z))exp(-|z|²/2)d²z/(2pi). Normalize H(F)=1. Use the previously proved real-cross escape lemma: for H(g_j)=1 and g_j weakly ->0 in Fock L², limsup ||Re W(f,g_j)||_1 <= c0 H(f), c0=2sqrt(2)/pi. First variation at the maximizer gives S Re ell_F(h)=integral sign(W_f) Re W(f,h). Ordinary differentiation is justified by the previously established exponential tail and real analyticity (alternatively use its known Euler equation).

### Claim

For every unit direction e, int a(z)exp(t e.z) d²z is finite whenever
    t^2 < 3(1 - c0/S).
The same is true with e.z replaced by |z| at each strictly smaller t, by a finite directional cover with a slightly larger t. Since S>=1, this gives every radial moment rate below sqrt(3(1-2sqrt(2)/pi)) in this *lab coordinate*, about 0.547 (not the physical q,p chart). On a compact centered maximizer class with H=1 the same expectations are uniformly bounded by a nonexplicit constant. No condition that the mgf diverges exactly at its abscissa is needed.

### 1. A legal localized tilt

Rotate so e points to positive x. Suppose int a exp(tx) = infinity. For 0<s<1 near 1 set
    eps=(s^(-2)-1)/2,  R=t/(2eps), delta=(1-s)R,
    h_s(z)=exp(delta z) F(s z + delta).
This is an entire element of the integrable coherent-amplitude class. Under w=s z+delta, its normalized coherent-amplitude measure becomes
    nu(dw) = Z^(-1) a(w) exp(t Re w - eps|w|²) d²w/(2pi).
The exact H is s^(-2) exp[-delta²/(2s²)-delta²/s] times Z. As s tends to 1, the scalar stays bounded and bounded away from zero while Z tends to infinity by monotone convergence. At every fixed coherent point h_s is bounded, since delta tends to t/2. Thus h_s/H(h_s) converges weakly to zero: its Fock norms are bounded by its H norm and coherent vectors are total.

### 2. Magnetic angular and amplitude costs

Let b_eps=grad log nu, X=(x-R,y), Psi=nu^(1/2)exp(i phi) (as normalized with respect to flat area). Use the unitary group of dilations about (R,0)
    U_v Psi(z) = v exp(i(1-v) R y) Psi(v z+(1-v)R).
Here R is fixed for the group for each s; v ranges from 1 to s. U_v U_w=U_(vw). The absolute value is the corresponding ordinary dilation of |Psi|. For v=e^(-l) the infinitesimal generator is
    L Psi = (-1-X.grad+i R y)Psi.
Cauchy-Riemann gives grad phi = J(grad log a+z) with counterclockwise J(x,y)=(-y,x). Since grad log a=b_eps+2eps X and X.J z=R y,
    A=||L0 |Psi|||² = E_nu (1+X.b_eps/2)^2,
    B=E_nu (X.J b_eps)^2,   ||L Psi||²=A+B.
Zeros of F cause no topological choice of a logarithm: e^(i phi) is its actual unit phase; at a root of multiplicity m>=1 the local weak gradient of sqrt(a) exp(i phi) is O(r^(m/2-1)), in L². Gaussian truncation controls all higher moment tails. The generator formula extends by smooth cutoffs around roots and at infinity, or the weak first-order domain.

The distributional identity Delta nu=nu(|b_eps|²-2-4eps) has no point masses at roots. Integrate against |X|²; integrate div(X nu) as well. This yields
    E X.b_eps=-2, E |X|²|b_eps|²=4+(2+4eps)E|X|²,
    4A+B=(2+4eps)E|X|² =: K.
These identities also prove generator-domain integrability. Gaussian-weighted moments of nu are finite at fixed eps and integration against cutoff versions of |X|², using nonnegativity of the Fisher density, supplies the weak integration-by-parts justification.

The actual phase mismatch between h_s and F is the relative phase between U_s Psi and Psi. Its weight is |U_s Psi|²:
    2[1-Re ell_F(h_s)/H(h_s)]=int |U_s Psi|² |exp(i(arg U_s Psi-arg Psi))-1|².
By the triangle inequality the square root of the RHS is at most
    ||U_s Psi-Psi||_2 + || |U_s Psi|-|Psi| ||_2
      <= |log s| (sqrt(A+B)+sqrt(A)).
For fixed K=4A+B, (sqrt(K-3A)+sqrt(A))²<=4K/3; the maximum is attained at A=K/12. We have therefore proved the all-state finite-filter estimate
    1-Re ell_F(h_s)/H(h_s) <= (2/3)(log s)² (2+4eps) E_nu |w-R|².   (*)

### 3. Tail contradiction

Square completion tx-eps|w|²=(t²/4-|eps(w-R)|²)/eps implies
    limsup_(eps->0) eps² E_nu |w-R|² <= t²/4.
Indeed for |eps(w-R)|>=t/2+eta, the polynomial factor |eps(w-R)|² times the indicated exponential is uniformly O(exp(-c_eta/eps)); integrate against a, and Z is bounded below (in fact diverges). On the complementary region the square is bounded by (t/2+eta)², then eta->0. Since |log s|/eps->1, (*) implies liminf Re ell_F(h_s)/H(h_s)>=1-t²/3. Stationarity and weak escape give S(1-t²/3)<=c0, the contradiction. A finite disk-direction net using t<t'<sqrt(3(1-c0/S)) gives the radial claim. For uniformity on centered maximizers, argue by contradiction with a strongly converging sequence f_j and normalized tilted probes with Z_j→∞ and eps_j→0; coherent compact-set bounds are uniform and strong convergence lets one apply the same real-cross escape lemma to the limiting maximizer. This proves existence, not an effective value, of a common prefactor.

### Exact example for the local tail norm

For the nonintegrable boundary Gaussian G(z)=exp(z²/2+a z), a real, its *phase* functional nevertheless defines a bounded dual on H. Gaussian integration first in x gives for all complex b,
    ell_G(exp(bz))=2^(-1/2)exp(b²/2-a²/4).
Thus ell_G=exp(-a²/4)ell_(a=0) by coherent-atom density. Its H-dual norm is exp(-a²/4), since ell_0 has norm one (take increasingly broad normalized squeezed Gaussians tending to exp(z²/2) in the flat direction; their linear phase mismatch vanishes on the mass scale). If the separate translated-profile necessary inequality S |ell_G(h)| <=c0 H(h) holds, it requires |a|>=2sqrt(log(S/c0)). This is an example of a non-Folner amplitude; no claim that all far tangents have this Gaussian form or that the all-state moment rate is optimal.