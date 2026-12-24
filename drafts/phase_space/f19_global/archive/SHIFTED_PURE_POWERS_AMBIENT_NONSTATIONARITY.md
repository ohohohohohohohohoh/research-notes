# Shifted pure powers are nonstationary for the ambient single-mode F19 quotient

**Statement.** In the Bargmann gauge with no exponential tilt, let P(z)=(z-c)^n, n>=1. If c is nonzero this state, and hence each of its physical phase-space translates and rotations, is not even an ambient stationary point of J/H². The conclusion does not assert a strict inequality J<H² for every individual shifted pure power. It excludes all off-center multiple-root states of this type from the search for a global maximizer. A genuine Weyl translate of a number state contains the exponential tilt and is not being called off-center here. Centered number states c=0 are a separate case. No numerics, no energy cutoff.

**Conventions.** dγ(z)=exp(-|z|²/2)d²z/(2π). H(P)=∫|P|dγ. In Wigner coordinates z=√2(x+ip), the cross-Wigner density with respect to γ for a finite polynomial first slot P and an entire test h is
\[
 {\cal B}(P,h)(z)=\sum_{j=0}^n\frac{(-1)^j}{j!}\overline{P^{(j)}(z)}h^{(j)}(z).
\]
For instance this follows directly by differentiating the coherent generating kernel: B(exp(az),exp(bz))=exp(\bar a\bar z+bz-\bar a b). J(P)=∫|B(P,P)|dγ and ∫B(P,h)dγ=〈P,h〉 in the usual Bargmann Hilbert space. For fixed complex k, take h=e^{kz}P: its Gaussian weighted integrals and Gâteaux derivatives all exist. Zero loci of nontrivial polynomial W and P have area zero, so ordinary first variations under real t and also ih give the complex stationarity condition for S=J(P)/H(P)^2,
\[
 \langle P,h\rangle-2\int_{\Omega}{\cal B}(P,h)d\gamma
   = S H(P)\int e^{kz}|P(z)|d\gamma,
 \quad\Omega=\{{\cal B}(P,P)<0\}.                                      \tag{1}
\]
The Hilbert term is a polynomial in k of degree at most n by projection to Taylor orders 0,...,n. We shall disprove (1) using k=(1+i)L, L→∞. Rotation allows c>0 real.

**Sign domain.** Write y=z-c=r e^{iθ}. Then B(P,P)=(-1)^n n! L_n(r²), where L_n is ordinary Laguerre. Its n zeros are positive and simple, and the leading coefficient of B is positive. Thus Ω is a finite union of negative radial intervals. It contains some final collar (ρ_*−ε,ρ_*), where ρ_*>0 is the square root of the largest Laguerre zero; no radius exceeding ρ_* belongs to Ω. The n=1 inner endpoint zero creates no endpoint difficulty.

**RHS of (1).** Put A=k−c/2, B=−c/2. The shifted Gaussian/exponential prefactor is exp(kc−c²/2) times exp(−r²/2+Ay+B\bar y). Expand the angular integral in an absolutely integrable double power series to obtain, by radial Gaussian moments and Kummer transformation,
\[
 \int e^{kz}|P|d\gamma
  =e^{kc-c²/2}2^{n/2}\Gamma(1+n/2)M(1+n/2,1,2AB)
  =2^{n/2}\Gamma(1+n/2)M(-n/2,1,ck-c²/2).
\]
M is confluent hypergeometric 1F1. For n even this is a polynomial. For n odd its size is O_n((1+L)^{C_n}e^{c L}) along the ray: fixed-parameter asymptotics DLMF 13.7.2 apply away from the Stokes boundaries for arg(ck-c²/2)→π/4. Only this generous bound is required.

**Angular asymptotics on the negative collar.** Set λ=2√(AB) with positive real part, d=2B/λ. Then |λ|~const√L and Re λ≥const|λ|, since argλ→−3π/8. In particular |kd|~const√L. Angular averaging of e^{Ay+B\bar y} e^{imθ} equals d^m I_m(rλ) for m>=0, by the Laurent generating function. On removing exp(kz), a term indexed by j and ℓ derivatives of P inside (∂+k)^j P carries k^{j-ℓ}y^{n-ℓ}\bar y^{n-j}. Thus after integration Ω, and outside the common factor exp(kc−c²/2), the expression is the sum
\[
 \sum_{j=0}^n\sum_{\ell=0}^j
 \frac{(-1)^j}{j!}(n)_j(n)_\ell {j\choose\ell}(kd)^{j-\ell}
 \int_{r\in\Omega} e^{-r²/2}\,r^{2n-j-\ell+1} I_{j-\ell}(r\lambda)\,dr,
\]
where (n)_j is the falling factorial and r∈Ω denotes the union of the radial intervals. The power m=j−ℓ is uniquely largest (n) at (j,ℓ)=(n,0), with coefficient (-1)^n.

For any fixed m, integer b≥1, the radial integral R_{m,b} above satisfies
\[
 R_{m,b}=\frac{e^{\rho_*\lambda}}{\sqrt{2\pi}\lambda^{3/2}}\,
  e^{-\rho_*²/2}\rho_*^{b-1/2}(1+O(|\lambda|^{-1})).
\]
Indeed |I_m(rλ)|≤exp(r Re λ) by its integer-order angular representation. All regions below the fixed last collar are then exponentially negligible. On that collar I_m(rλ)=e^{rλ}(2πrλ)^{-1/2}(1+O(|λ|^{-1})) uniformly by DLMF 10.40.1; one integration by parts of the smooth leading radial weight gives the endpoint term. The asymptotic remainder integrated over the collar has absolute size O(exp(ρ_*Re λ)|λ|^{-5/2}) because Re λ is a fixed positive fraction of |λ|. Complex oscillations have therefore not been replaced by an unjustified positive Laplace estimate.

Substitution of b=n+1 for the unique leading term yields
\[
 \int_{\Omega}{\cal B}(P,h)d\gamma \sim
 e^{kc-c²/2}(-kd)^n
 \frac{e^{\rho_*\lambda}}{\sqrt{2\pi}\lambda^{3/2}}\,
 e^{-\rho_*²/2}\rho_*^{n+1/2}.
\]
Its modulus grows faster than e^{cL} times every fixed power of L, owing to the extra exp(ρ_* Re λ). This contradicts (1). For every sufficiently large L at least one of the real variations ±h or ±ih improves the quotient to first order. The argument concerns only the ambient local maximum problem; it does not compare the value of the quotient at an arbitrary P directly with one.

**References for standard special-function facts:** [NIST DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1), [13.2.39](https://dlmf.nist.gov/13.2.E39), [13.7.2](https://dlmf.nist.gov/13.7.E2), [18.2(vi)](https://dlmf.nist.gov/18.2.vi). The estimates above concern fixed n; no uniform large-n assertion is needed.
