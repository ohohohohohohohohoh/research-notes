# Fixed-width high-energy spectral clusters in single-mode F19
Working proof, 2026-12-23. This is a subclass result, not a proof or counterexample for unrestricted single-mode states. No claim of priority; independently review before any public submission.

## Statement
Use the normalization of [OQM F19](https://openquantumproblems.com/p/F19): r=(x,p), alpha=(x+ip)/sqrt(2), W_vac(r)=exp(-|r|^2)/pi and Q=(2pi)^(-1)<alpha|rho|alpha>. Set B(rho)=(integral sqrt(Q))^2/(8pi), R(rho)=||W||_1/B(rho). For fixed J>=0, define E[n,J]=span{|n>,...,|n+J>}. Then
\[
\lim_{n\to\infty}\sup_{\rho:\operatorname{supp}\rho\subseteq E[n,J]} R(\rho)=
\frac{4 B_{\rm Euler}(3/4,3/4)}{\pi^2}
=0.686725060388818\ldots .
\]
Consequently for each fixed bandwidth J there exists N(J) such that every pure or mixed state on every one of these bands n>=N(J) obeys F19 strictly. No effective N(J), cutoff-independence, bound for J growing at a specified rate, or result for low-lying arbitrary coefficients is claimed. Displacing all states preserves both sides.

More precisely, write a unit vector on E[n,J] as sum c_j|n+j>, define F(theta)=sum c_j exp(i j theta), f=|F|, angular mean <g>=(2pi)^(-1) integral g, mu=<f>, C(delta)=<f(theta)f(theta+delta)>. Then, uniformly in the unit sphere of c,
\[
R(\psi_{n,c})=
\frac{2\sqrt2}{\pi}\,
  \frac{\langle |\sin\delta|^{1/2} C(\delta)\rangle_\delta}{\mu^2}
+o_J(1).
\]
In particular coefficients, phases and mixtures are allowed to vary with n for each fixed J.

## 1. Husimi denominator
Set v=|r|^2/4. The exact polar integral for H=sqrt(B) is
\[
H(\psi_{n,c})=
\int_0^\infty \frac{e^{-v}(2v)^{n/2}}{\sqrt{n!}}
\left\langle\left|\sum_{j=0}^J c_j e^{ij\theta}(2v)^{j/2}
\sqrt{\frac{n!}{(n+j)!}}\right|\right\rangle_\theta\,dv .
\]
Reflection of theta changes nothing. Dividing by H(|n>) turns this into an expectation with V~Gamma(n/2+1,1). For each fixed j, S_j=(2V)^(j/2)sqrt(n!/(n+j)!) -> 1 in L2, by concentration and the explicit gamma moments (including E S_j -> 1 and E S_j^2 ->1). By | |a|-|b| | <= |a-b|, this convergence is uniform for all unit c. Thus H/H_n=mu+o_J(1), and B_n=(2^n Gamma(n/2+1)^2)/n! ~ sqrt(pi*n/2). Finally mu>=1/sqrt(J+1) by ||F||_2=1 and ||F||_infty<=sqrt(J+1).

## 2. Exact cross-Wigner matrix and interior asymptotic
Take u=2|r|^2. For l>=0 introduce
\[
\phi_m^l(u)=e^{-u/2}u^{l/2}\sqrt{m!/(m+l)!} L_m^{(l)}(u),
\qquad \int_0^\infty|\phi_m^l|^2du=1.
\]
In pi W, the kernel for the pair (m,m+l) is (-1)^m exp(i*l*theta) phi_m^l(u), up to reflecting theta; the opposite matrix entry is its conjugate. The exact Wigner norm is (1/2) integral du <|pi W|>.

Write u=4n cos^2(gamma), 0<gamma<pi/2, and restrict u/n to any compact subinterval of (0,4). Let
\[
\nu_{m,l}=4m+2l+2,\quad
\xi(x)=\tfrac12(\sqrt{x(1-x)}+\arcsin\sqrt{x}),\quad
S_n(u)=(4n+2)\xi(u/(4n+2))-\pi/4.
\]
The uniform Laguerre interior expansion [Frenzen & Wong, SIAM J. Math. Anal. 19 (1988), DOI 10.1137/0519087](https://doi.org/10.1137/0519087), see [DLMF 18.15.17-19](https://dlmf.nist.gov/18.15.E19), combined with the fixed-order leading Bessel expansion, gives
\[
\phi_{n+j}^{\,l}(u)=
\sqrt{2/\pi}[u(4n-u)]^{-1/4}
\cos\big(\nu_{n+j,l}\xi(u/\nu_{n+j,l})-l\pi/2-\pi/4\big)+o_J(n^{-1/2}).
\]
Errors are uniform on that compact interval; only finitely many j,l occur. Since d[nu xi(u/nu)]/dnu=(1/2)arcsin(sqrt(u/nu)), the phase relative to S_n equals
\[
j\pi-(2j+l)\gamma+O_J(1/n).
\]
With k=j+l, the sign (-1)^(n+j) cancels the extra j*pi. Adding both orders of all matrix entries makes the interior integrand, up to (-1)^n and up to reflecting theta,
\[
\pi W=\sqrt{2/\pi}\,[u(4n-u)]^{-1/4}\,
\operatorname{Re}\{e^{iS_n(u)} F(\theta-\gamma)\overline{F(\theta+\gamma)}\}
+o_J(n^{-1/2}).
\]
Indeed the phase for entry (j,k) is proportional to exp(i(j-k)theta-i(j+k)gamma); Hermitian conjugates supply the two terms of its cosine.

For clarity on averaging the absolute value: the phase S_n(4n x) is n times a smooth real phase with derivative bounded away from zero on each such compact, and the remaining factor A(x,theta)=F(theta-gamma) conjugate(F(theta+gamma)) is continuous. Partition x into short intervals and freeze A and the smooth real weight there; use the absolutely convergent Fourier series of |cos| (mean 2/pi) and nonstationary phase for each nonconstant term; then refine the partition. This remains valid at zeros of A by | |Re z|-|Re z'| |<=|z-z'|. Bounded J and unit c give uniform continuity/bounds, or use compactness and Lipschitz dependence on c. Thus the limit inside the bulk has <|Re(...)|> replaced by (2/pi)<f(theta-gamma) f(theta+gamma)>=(2/pi)C(2gamma).

## 3. Uniform removal of small, turning, and forbidden regions
The Wigner integral is a finite sum of kernels modulo an absolute value. For any one of the fixed offsets, Cauchy-Schwarz and normalization of phi bound its L1 integral on an interval of length epsilon*n by sqrt(epsilon*n). This controls [0,epsilon*n] and [(4-epsilon)*n,(4+epsilon)*n] uniformly, including the Airy turning region, at O_J(sqrt(epsilon)) after division by sqrt(n).

For R>4 and each integer k>=1, Cauchy-Schwarz with weight (u/n)^k gives
\[
n^{-1/2}\int_{Rn}^\infty |\phi_m^l(u)|du
\le \sqrt{R^{1-2k}/(2k-1)}\;\|(u/n)^k\phi_m^l\|_2.
\]
Multiplication by u is tridiagonal on the normalized Laguerre basis of a fixed l, with diagonal 2m+l+1 and off-diagonals of absolute value sqrt(m(m+l)) and sqrt((m+1)(m+l+1)). For m=n+j, k applications visit only indices m−k,...,m+k. Their maximum row/column absolute sum is <=4n+O(J+k+1). Thus for fixed J,k, limsup ||(u/n)^k phi||_2 <=4^k (e.g. apply the operator norm bound on the finite enlarged block). Taking n->infty, then k->infty for R=4+epsilon shows zero residual forbidden-region coefficient. Finally send epsilon->0. The limiting integrand is integrable at both endpoints. No interchange of an Airy approximation with an integral is needed.

## 4. Limiting functional, its maximum, and mixed states
Putting the bulk limit and tail bounds together, the radial substitution u=4n cos^2 gamma gives
\[
\frac{\|W\|_1}{\sqrt n}\longrightarrow
\frac{4}{\pi^{3/2}}\int_0^{\pi/2}\sqrt{\sin(2\gamma)} C(2\gamma)\,d\gamma .
\]
C is even and 2pi-periodic. Divide by sqrt(pi/2) mu^2 from section 1 to obtain the stated ratio functional.

K(delta)=|sin delta|^(1/2)=2^(-1/4)(1−cos(2delta))^(1/4) has nonpositive nonconstant Fourier coefficients. Indeed (1−t)^(1/4)=1−sum_{m>=1} a_m t^m, with a_m>0 and sum a_m=1, uniformly convergent on [-1,1]. Every power cos(2delta)^m has nonnegative Fourier coefficients (via the binomial theorem). C has Fourier coefficients |f_hat(k)|^2, nonnegative and summable by Parseval. Hence <K C><=<K>*mu^2. The constant is
\[
\frac{2\sqrt2}{\pi}\langle K\rangle=
\frac{2\sqrt2}{\pi}\frac{\Gamma(3/4)}{\sqrt\pi\Gamma(5/4)}
=\frac{4 B_{\rm Euler}(3/4,3/4)}{\pi^2}.
\]
F=1 (pure Fock) gives equality in this limiting inequality. Finite-n numbers need not lie below this asymptotic constant; for example the pure n=200 ratio is about 0.707.

For mixtures on the fixed band, ||W||1 is convex, and B is concave in rho: for each pair r,s, sqrt(Q(r)Q(s)) is the concave geometric mean of two positive linear functionals, and integrate over r,s. Thus a uniform pure-state bound on R extends to mixtures. The pure Fock lower bound shows the limiting supremum is exact, not merely an upper estimate.

## Numeric cross-check, not a proof
The accompanying dependency-free JavaScript evaluates exact, normalized three-term Laguerre recurrences followed by polar midpoint quadrature. The script separately evaluates the autocorrelation limit via angular quadrature. Norms, cutoff, radial step and angular mesh are floating point, not a counterexample certificate. Exact input c is specified up to normalization.
- c=(1,0.25+0.2i,2,0.13−0.2i,1): n=8,32,80,180 gives R≈0.72174,0.68334,0.66703,0.65647; predicted limit ≈0.6294.
- c=(1,i,−0.7,0.4+0.6i): n=5,20,50,100,200 gives 0.77150,0.74288,0.72688,0.71661,0.70837; predicted limit ≈0.6858.
- Pure Fock n=200 gives ≈0.70727. Independent Fock check: [OQM evidence](https://openquantumproblems.com/p/F19) reports about 0.707.
Useful independent audit: signs in the matrix factorization, endpoint norm bound, nonstationary phase, extension uniform in coefficients. No effective uniformity in J or unrestricted global F19 claim.
## Addendum: a sufficient condition allowing a genuinely infinite packet profile
Let c=(c_j)_{j>=0} be fixed, unit norm and sum (j+1)^2 |c_j|^2 finite. The same limiting functional and its kappa upper bound hold for psi_n=sum c_j |n+j>, with the infinite Fourier series F in L² of the circle. For h_{n,J}=sum_{j>J} c_j |n+j>, angular Parseval and weighted Cauchy-Schwarz in a=|alpha|² with weight w=1+(a−n)^2/(n+1) give
\[
\frac{H(h_{n,J})}{(n+1)^{1/4}}\le
\frac{\sqrt\pi}{2}\left(\sum_{j>J}|c_j|^2
 [1+(n+j+1+(j+1)^2)/(n+1)]\right)^{1/2}.
\]
Indeed integral of w^{-1} is at most pi sqrt(n+1) and the normalized squared radial profile of |n+j> is Gamma(n+j+1,scale 1). Thus the limsup of the left side tends to zero as J goes to infinity. The same estimate on the entire profile gives H(psi_n)=O(n^1/4). For the Wigner tail no general bilinear theorem is required. For a cross kernel G=pi W(g,h) the matrix kernels from section 2 form an orthonormal family in L²(du dtheta/(2pi)): different diagonals have distinct angular harmonics, and within a diagonal use Laguerre orthogonality. Thus ||G||_2=||g||_2||h||_2. Multiplication by u preserves each diagonal. Its tridiagonal recurrence and the triangle inequality give
\[
\|uG\|_2\le 2\left(\sum_{i,j}(i+j+2)^2 |g_i|^2|h_j|^2\right)^{1/2},
\]
since the diagonal coefficient has magnitude i+j+1 and each of the two shifted terms has magnitude at most (i+j+2)/2. This first holds on finite sums and extends by the finite second moments. Weighted Cauchy-Schwarz yields
\[
\|W(g,h)\|_1\le\tfrac12\sqrt{n+1}\|(1+u/(n+1))G\|_2
\]
by integrating (1+u/(n+1))^{-2}. In particular, for two fixed coefficient profiles b,d shifted up n and with finite second moments the limsup of ||W(g,h)||_1/sqrt(n) is bounded by (5/2)||b||_2||d||_2, since (i+j+2)/(n+1)=2+(i-n+j-n)/(n+1) tends to 2 in squared weighted expectation. Use b or d equal to the coefficient tail and expand the difference between the full and truncated pure-state Wigner functions into two cross terms. Its scaled limsup therefore tends to zero as J increases. Angular modulus f_J tends to f in L2, so mu_J and all autocorrelations converge uniformly in their lag (Cauchy-Schwarz). Truncate, take n->infty then J->infty. Arbitrary changing profile is not asserted by this extension.

Independent published check for the single-number-state limit only: [Aptekarev & Tulyakov (2015), Theorem 1(b)](https://doi.org/10.1070/RM2015v070n05ABEH004968) at alpha=beta=0,p=1/2 gives the asymptotic L1 norm of the Laguerre function. The angular autocorrelation calculation above concerns multi-level superpositions rather than a novelty claim about that single-state norm.