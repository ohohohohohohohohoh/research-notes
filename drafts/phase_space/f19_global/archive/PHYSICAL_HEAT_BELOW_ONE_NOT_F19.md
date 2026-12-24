# A physical counterexample to the Gaussian-sized heat increment, not to F19

Private, 23 December 2026. The test state is exactly f=(|0⟩+ε|8⟩)/√d, ε=1/100, d=1+ε². With J=∫|W_f|, m=M_Q/(2√π) for the equal-input sum output, and T=H(f)², rational outward bounds establish
1.0048645 < J < 1.005654 < 1.0067149 < T,
m²−J² < 0.998682 < 1.
Thus the proposed universal improvement m²−J²≥1, attained by the vacuum, is false. The original F19 inequality holds strictly for this same state. Finite-time failure is compatible with an infinite initial entropy derivative due to Wigner zeros, and with positive second variation at ε=0 for any fixed direction.

## Exact lower bound on J
In radial variable x=|r|², angularly averaged physical Wigner L¹ is
J=d⁻¹∫₀∞ e^{-x} avg_θ |A(x)+B(x)cos(8θ)|dx,
A=1+ε²L₈(2x), B=2ε(2x)⁴/√8!. Break 8θ into six arcs by periodicity, centered at the six equally spaced phases. Jensen on each arc uses mean cos values ±3/π and ±3/(2π) twice. Pair positive/negative means via (|a+b|+|a−b|)/2=max(|a|,|b|). Since 3/π>21/22=:K and √8!<201, write b=2ε(2x)⁴/201. A valid lower bound on the angular average is A+[(Kb−A)_++2(Kb/2−A)_+]/3. The signed base integrates to d. Bound the two positive-part integrals from below by their signed integrals on [5,15] and [6,14], respectively, without needing to locate their zeros. The exact Gaussian-weighted polynomial antiderivative is e^{-a}Σ p_j j!Σ_{l≤j}a^l/l! at the lower endpoint a, minus its value at the upper endpoint. Alternating Taylor brackets for e^{-1} give the stated J lower bound.

## Exact upper bound on m²
The unnormalized splitter Bargmann polynomial is
1 + ε[((z+w)/√2)^8+((z−w)/√2)^8]/√8! + ε² (z²−w²)^8/(2^8·8!).
Use dγ(z)=e^{−|z|²/2}d²z/(2π), x=|z|²/2, and normalized relative Fock coefficient √k![w^k]. At fixed k the three input-total-degree terms (0,8,16) have different sum-angle harmonics, so there are no cross terms in the angle-averaged squared relative norm. After angular Jensen,
m≤ √2/d ∫e^{-x} √(1+S(x))dx,
where S is a nonnegative-coefficient polynomial with the following additions:
for k=0,2,4,6,8, add 4 ε² (8 choose k)² k! (2x)^{8−k}/(2⁸8!);
for j=0,…,8, add ε⁴(8 choose j)²(2j)! (2x)^{16−2j}/(2¹⁶(8!)²).
On each interval [0,2],…,[38,40],[40,∞), weighted Cauchy–Schwarz gives square-root bound √[(∫e^{-x})(∫e^{-x}(1+S))]. No tail is discarded. Exact exponential enclosures and upward integer square roots give m²<2.008434. The direct exact rational combined bound in the verifier is below 0.9986812.

## Exact separation from the original F19 conjecture
Write v(x)=ε(2x)⁴/√8!. The H angular mean of |1+v e^{i8θ}| is at least 1 and at least v by coefficient projection. It is also at least 1+v²/4 when 0≤v≤1: integrate |(1+v e^{iθ})^{1/2}|² and retain the first two binomial coefficients. Use that extra on [0,5], and use v rather than 1 for x≥6, lower bounding v by kx⁴, k=16/20100. This yields the certified T lower bound in the statement.

For an upper bound on J, check A≥0 on [0,16] by the Bernstein basis on intervals of width 1/16, and thereafter by nonnegative Taylor coefficients around 16. Average |A+B cos| equals avg max(A,B|cos|). Bound the convex function of c=|cos| by its secant interpolant between c=0,1/2,1. Integration of those secants gives A+w₁(B−A)_++w_half(B/2−A)_+, with w₁=2√3/π−2/3<.44 and w_half=4/π−2w₁<.41. Replace B by the upper 2ε(2x)⁴/200; polynomial Bernstein coefficient bounds on each radial cell distinguish sign-fixed from crossing. Integrate sign-fixed polynomials exactly as before and bound crossing cells from above by their Bernstein upper times the interval probability. Both positive parts vanish beyond 16 by the Taylor-coefficient signs about 16. This gives J<1.005654, strictly less than T.

### Reproduction
- verify_physical_heat_below_one.py: standalone exact short verifier, Python standard library only. SHA256 C23DBAD05EB7BC0E0AAA3B7ED41D4390E51A993793D76B248BCCB8C490346C98.
- verify_physical_heat_and_F19_separation.py: full exact certificate including J upper and T lower, same first pass. SHA256 9E0F4357C1E0B6160DEBF0EDAA16FB5D9FBE0BE2E1623ACFF1B69568061B38DA.
- physical_heat_margin_scan.py and .json: exploratory, noncertified search that motivated the example. The proofs above do not rely on this scan.
