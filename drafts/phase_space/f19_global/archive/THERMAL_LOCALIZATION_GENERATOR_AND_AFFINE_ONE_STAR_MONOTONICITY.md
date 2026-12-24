# Generator criterion for thermal localization and the complete affine one-star case

Private F19 working addendum, 24 Dec 2026. Companion to ALL_RANK_THERMAL_GAUSSIAN_LOCALIZATION_AND_SIMPLE_STAR_LOG_DEFICIT.md. Symbols and measure are exactly those of that proof. This note gives a sufficient all-state route, not a solution of that route. No change to the global F19 bound follows.

## 1. A single fixed-scale generator suffices

For 0<a<1 let L_{a,x}=D(x)a^{N/2}D(−x). The Gaussian window of the companion proof satisfies, more generally,
    (1−a)∫E_t(L_{a,x}f)dμ(x) = E_{at}(f),     0<t≤1.                        (1)
Indeed with r=√a and s′=rs+(1−r)√2x, the relative slice of the windowed state equals a center-dependent scalar times r^Nη_{f;s′}; its scalar modulus is exp[−(a⁻¹−1)|s′−√2x|²/2]. This follows either from the explicit Bargmann formula Lf(z)=exp[(1−r)(conj(x)z−|x|²)]F(rz+(1−r)x), or by substituting it in the two-copy holomorphic product. The center change has area multiplier a⁻¹; integration over x supplies a/(1−a). Ratios B(t/2)/√B(t) are homogeneous of degree one in the conditional slice, giving (1). Phase and displacement cannot change E_t.

For finite polynomial input f of degree d, the endpoint derivative exists:
    2 E′_1(f) = ∫ [ 2Σ n2⁻ⁿ|a_n|² /m − e Σ n|a_n|² /m³ ]dμ(s),           (2)
where m²=Σ|a_n|² and e=Σ2⁻ⁿ|a_n|². The sum terminates at n=2d. The slice is never identically zero if f≠0. Differentiation near 1 is dominated by C d m, integrable in this polynomial case. For fixed 0<a<1, L_{a,x}f has relative degree at most 2d despite its center exponential; equivalently after a displacement it is a polynomial of degree at most d. Thus sup-degree bounds remain uniform in x, and its integrated m is finite after averaging x by the same kernel transformation and (2) in the companion note. Differentiating (1) at the left endpoint approach t↗1 gives
    a E′_a(f)=(1−a)∫ E′_1(L_{a,x}f)dμ(x).
Consequently, the claim that E_t is nonincreasing on all finite polynomial inputs is equivalent to just E′_1(f)≤0 for all finite polynomial inputs. Such a fixed-scale inequality, if proved, would imply E_1(f)≤E_0(f)=2M for all Hilbert vectors. This is a stronger sufficient condition; a positive generator would refute scale monotonicity but need not refute the target E_1≤2M.

The density extension in the last assertion does not assume finite H: if f_j→f in Hilbert norm, each η_{f_j;s}→η_{f;s} in Hilbert norm by bounded coherent partial evaluation of the splitter. The nonnegative E_1 integrand is bounded by H(2⁻ᴺη_{f;s}), where H is the vacuum-normalized Bargmann L¹ functional. These majorants for f_j converge in L¹(dμs) to the corresponding one for f; apply triangle, the bilinear estimate (2) from the companion note (its proof bounds integrated H itself), and f_j⊗f_j−f⊗f = (f_j−f)⊗f_j + f⊗(f_j−f). The moving-majorant dominated convergence theorem now proves E_1(f_j)→E_1(f). The same calculation applies at fixed 0<t<1 using H((√t/2)^Nη) as majorant. By density, a strict thermal violation would imply a finite polynomial with E_1>2M; then the mean value theorem and (1) force some finite polynomial with the explicit derivative (2) strictly positive. Again, the reverse implication has not been proved.

## 2. Strict monotonicity on all affine Bargmann states and their displacements

Up to a nonzero scalar and displacement take F(z)=z+c. For η_s=e^{−|s|²/2}[(s/√2+c)²−w²/2], set u=|s/√2+c|². The ratio integrand is e^{−|s|²/2}(u²+t²/8)/√(u²+t²/2). Its derivative equals e^{−|s|²/2}t(t²−4u²)/(16(u²+t²/2)^{3/2}). After shifting the radial variable, the angular Gaussian average contributes the positive increasing function I₀(2|c|√u) times exp(−u−|c|²); I₀ increases by its nonnegative-coefficient Taylor series. Substitution u=t x shows that E′_t has the sign of
    ∫₀∞ e^{−x} k(x) [exp((1−t)x) I₀(2|c|√(tx))] dx,
    k(x)=(1−4x²)/(x²+1/2)^{3/2}.                                         (3)
The bracket is positive and nondecreasing in x for 0<t≤1. As k switches from positive to negative only at x=1/2, the integral is at most the value of the bracket at that point times ∫e^{-x}k(x)dx. The latter is strictly negative; a clean finite rational proof is below. It follows E′_t<0 for every affine nonconstant f, every displacement, all 0<t≤1. A general single-star squeezed polynomial is NOT covered by this affine theorem. All zero-free pure Gaussians F=e^{λz²/2+bz+c}, |λ|<1, separately have E_t/(2M)=(1-h)^{1/4}/√(1−h/4), h=|λ|²t², directly from the even squeezed-vacuum relative spectrum; this is strictly decreasing for λ≠0.

Here is a complete no-dependency certificate for the one scalar sign; self-contained Python, exact integers/rationals, no float or transcendental evaluation. Use N=32 equal bins per unit on [0,8]. k′=x(4x²−7)/(x²+1/2)^{5/2} has one interior minimum and no interior maximum. The omitted tail after 8 is negative. The exact exponential weight of each bin is the common positive factor (1−e⁻¹⁄ᴺ) times e⁻ⁱ⁄ᴺ. Therefore only the sign of the following outward upper sum matters.

~~~python
from fractions import Fraction as F
from math import isqrt
N=32; D=10**12
def upper_k(i):
    b=i*i+N*N//2
    n=N*(N*N-4*i*i)
    L=isqrt(b*D*D)
    return F(n*D,b*(L if n>=0 else L+1))
t=F(1,N)
p=1-t+t*t/2-t**3/6      # lower exp(-1/N)
P=p+t**4/24              # upper exp(-1/N)
l=h=D; S=F(0)
for i in range(8*N):
    k=max(upper_k(i),upper_k(i+1))
    S+=(h if k>=0 else l)*k/D
    l=(l*p).__floor__()
    h=(h*P).__ceil__()
assert S < F(-3,2)
~~~
The computed upper sum is approximately −1.52447, i.e. before multiplying by the omitted positive bin factor. This fixes the sign with margin, independent of exploratory quadrature.

Diagnostic only: direct Gaussian/Laguerre or adaptive integration of the new endpoint derivative on selected actual number states up to n=50 and two-coefficient inputs in degrees 2–4 found no positive derivative. This is NOT an exhaustive search or evidence of monotonicity for arbitrary input. At centers with absent vacuum the generator integrand can be positive; a successful all-state proof must control its integrated sign.
