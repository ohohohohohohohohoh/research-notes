# Exact phase-twist lower bound for square and finite-odd-divisor boundary tangents

Local F19 research, 23 December 2026. This is a necessary tail condition for a hypothetical optimizer, not a proof or refutation of the global sharp inequality.

## Statement

Use the lab Bargmann coordinate (z=x+iy) (plain formulas below); (dγ=e^{-|z|²/2}dxdy/(2π)), (H(f)=∫|f|dγ). For any nonzero entire G define its phase functional
```
   L_G(f)=∫ f(z) e^{-i arg G(z)}dγ(z)
```
on the entire H-space (the value of the phase at isolated zeros is immaterial). Write (a_G=e^{-|z|²/2}|G|). If (a_G) is bounded and G has only finitely many zeros of odd multiplicity, then for every complex β,
```
   ||L_{e^{-βz}G}||_{H^*}≥e^{-|β|²/4}.
```
There is no restriction on the total multiplicity or number of the even zeros. This is sharp: for G=exp(z²/2) and β real, direct Gaussian integration yields equality. If H(exp(−βz)G)<∞, the dual norm equals 1 by taking the function itself as test.

## 1. Exact ordinary Fock projection on a square

First let G=A², A entire. Rotation reduces β to t≥0 real. The bound on a_G says that (e^{-|z|²/4}|A(z)|) is bounded; no unweighted integral for A is required. For f=AB the two relevant expressions are
```
   L_{e^{-tz}G}(AB)=⟨B,e^{-ity}A⟩_{γ},   H(AB)=∫|A||B|dγ .
```
We use scalar product linear in its first variable. The ordinary orthogonal Fock projection P on L²(γ) has kernel exp(z bar(w)/2). Its normalized kernel modulus in Lebesgue coordinates is (2π)⁻¹exp(−|z−w|²/4). Direct reproduction of the entire function exp(−tw/2)A(w) gives
```
 P(e^{-ity}A)(z)=e^{-t(z+t)/2}A(z+t)=e^{-t²/4}U(z),
    U(z)=e^{-tz/2-t²/4}A(z+t).
```
The translated U has the same bounded normalized amplitude as A. Reproduction for this non-L² input follows from the Gaussian kernel, e.g. radial dilations and dominated convergence on compact sets, or ordinary Fock reproduction at a tighter Gaussian weight followed by the same limit. The kernel integral is absolutely convergent at every fixed output z.

For ε>0 let w(z)=exp(−ε sqrt(1+|z|²)), B=P(wU). By the self-adjoint kernel formula and absolute Fubini (bounded normalized A,U, exponentially integrable w, Gaussian off-diagonal),
```
 L_{e^{-tz}G}(AB)=e^{-t²/4}∫ w |U|² dγ.
```
Set M_A=∫w|A|²dγ and M_U=∫w|U|²dγ. They are finite, positive and within factors exp(±εt) by translation and the Lipschitz bound on log(w). Cauchy–Schwarz gives H(AB)≤sqrt(M_A) ||B||_{γ/w}. In this last space the operator P has norm at most 1+O(ε), uniformly for 0<ε≤1: conjugate by w^(−1/2), subtract the original norm-one P, and bound the new difference kernel by
```
 (2π)^{-1}e^{-|z-u|²/4}(e^{ε|z-u|/2}-1).
```
The two Schur integrals are O(ε). Hence ||B||_{γ/w}≤(1+O(ε))sqrt(M_U). The resulting ratio is at least e^(−t²/4)e^(−εt/2)/(1+O(ε)). Let ε vanish. This proves the assertion for every square, including nonintegrable tangents. A nonzero entire function with only even zeros has an entire square root, e.g. by analytic continuation away from its divisor and removability.

## 2. Finite odd divisor via a secondary critical tangent

Suppose h=e^(−βz)G is not H-integrable; otherwise test h itself. Define
```
 ρ(s)=limsup_{|z|→∞}|z|^{-1}log[a_G(z)e^{-sRe(βz)}],   0≤s≤1.
```
Because a_G is bounded, ρ(0)≤0. Nonintegrability implies ρ(1)≥0. Differences under changing s are at most |β|·|s−s'|, so ρ is finite Lipschitz on [0,1] (the exceptional case identically −∞ is incompatible with nonintegrability). Take s* with ρ(s*)=0. Put G*=e^(−s*βz)G. Its amplitude has subexponential upper growth, but has no uniform exponential upper decay. Thus there are escaping x_j chosen so far out that a_G*(x_j)≥exp(−|x_j|/(4j)), and |x_j|/j exceeds the local logarithmic bounds on a_G* in the disk of radius j by arbitrarily large factors. More explicitly require (3|x_j|)/(4j) > 1+log sup_{|u|≤j} a_G*(u)+j, which can always be met.

Maximize a_G*(u)exp(−|u−x_j|/j) over the plane. The maximum is achieved by subexponential upper growth; by the previous inequality it cannot be in |u|≤j. At the maximizer y_j one has a_G*(y_j)>0 and
```
 a_G*(y_j+z) / a_G*(y_j)≤e^{|z|/j}.
```
Normalize its magnetic translations to V_j(0)=1. In this chart (V_j(z)=e^{-conj(y_j)z}G*(z+y_j)/G*(y_j)). The normalized amplitudes satisfy the previous display. Montel yields locally uniform convergence along a subsequence to V with V(0)=1 and a_V≤1. Since y_j escapes and the original G had finitely many odd zeros, no V_j has odd zeros in any fixed disk for all large j. For each isolated zero of V, apply the argument principle on a small circle on which V does not vanish: the limiting multiplicity is even. Thus V is a square.

The corresponding normalized magnetic translations of h converge locally uniformly to e^(−(1−s*)βz)V. Phase-functional dual norms are invariant under magnetic translations and multiplication by a nonzero constant (phase change immaterial); for every fixed H-integrable test, locally uniform convergence of the functions implies convergence of the phase integrals by dominated convergence, their exceptional discrete zero sets being negligible. Therefore the dual norm of h is at least that of this translated limit, and hence at least exp(−(1−s*)²|β|²/4) by §1. This proves the general claim.

## 3. Consequence and limitation

Put c₀=2sqrt(2)/π. When the separate escaped-probe stationarity condition S||L_h||≤c₀ applies, a boundary tangent with finite odd divisor must obey |β|≥2sqrt(log(S/c₀)). The lower bound is attainable as a phase-dual statement for large-barrier flat Gaussian tangents, so it cannot by itself exclude every finite moment boundary. A counterexample to the universal extension of the sharp phase-dual estimate, if one exists, must have infinitely many odd-multiplicity zeros, surviving along at least one critical escaping sequence. This does not prove that a physical extremizer has such a tangent.
