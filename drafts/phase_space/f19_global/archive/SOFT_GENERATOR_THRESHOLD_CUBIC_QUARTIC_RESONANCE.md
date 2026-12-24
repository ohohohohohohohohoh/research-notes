# Threshold c=7/27: strict negative quartic in the cubic tangent and its degree-six resonance

Private F19 auxiliary generator calculation. In SOFT_GENERATOR_CUBIC_EXACT_COUNTEREXAMPLE_AND_LOCAL_THRESHOLD.md, the origin generator sign was rigorously refuted for c=1/4 and requires c≥7/27. This note checks quartic order at the candidate threshold in the marginal cubic tangent, allowing its unique resonant second-order Fock component. It does NOT prove the threshold generator globally and does not change any original F19 bound.

For real ε,d take
\[
                   F_\epsilon(z)=1+\epsilon z^3+d\epsilon^2 z^6.
\]
This convention uses the bare monomials (the normalized level-three Fock coefficient is √6 ε). The exact origin derivative of the localization gap is
\[
 \begin{split}
 \mathcal \Phi'_{c,0}(F_\epsilon)
  =&\left(\frac{28}{3}-36c\right)\epsilon^2\\
   &+\left[-69120c d^2+34560 c d-4752c
          +\frac{252160 d^2+116480d-59504}{81}\right]\epsilon^4
     +o(\epsilon^4).
 \end{split}                                                     \tag{1}
\]
At c=7/27 the quadratic coefficient vanishes and the quartic coefficient is
\[
          Q(d)=\frac{-1199360d^2+842240d-159296}{81}.
\]
The strict maximum over real d is at \(d=329/937\), with \(Q_{\max}=-396736/2811<0\). For d=0 the coefficient is −159296/81. Thus all these fixed directions have a strictly negative quartic origin derivative for sufficiently small nonzero ε; the generator threshold is not refuted by this simple resonance. Complex d replaces d² with |d|² and d with Re d by rotational and conjugation invariance, and has the same maximum.

## Exact coefficient algorithm

The accompanying standalone verify_soft_generator_threshold_quartic.py uses only exact rational Gaussian-polynomial arithmetic (Sympy to expand formal polynomial terms; no floating integration). For clarity its identities are all given here.

Put t=z bar z, and distinguish finite polynomial factors \(w=e^{-2t}W\), \(K=e^{-t}\kappa\), \(B=e^{-t}\mathcal B\). The physical K and B from the thermal generator formula are obtained by expanding
\[
 |F(z+b)F(z-b)|=\sqrt{F(z+b)F(z-b)\overline{F(z+b)F(z-b)}}
\]
through degree four in ε as a formal binomial series. Integrating the coefficients against the relative CN(0,1) Gaussian gives κ; inserting |b|² gives \(\mathcal B\). Every relative monomial integral \(b^j\bar b^k\) is δ_jk·j!, or δ_jk·(j+1)! with the |b|² insertion. The Wigner factor is exactly \(W=\sum_j(-1)^j|F^{(j)}(2z)|^2/j!\), a finite sum now truncated in ε. Define
\[
 \mathscr D W=\partial_z\partial_{\bar z}W-2z\partial_zW-2\bar z\partial_{\bar z}W+(4t-2)W,\quad
 U_z=\partial_zW-2\bar z W,\quad U_{\bar z}=\partial_{\bar z}W-2zW.
\]
From the proved exact thermal derivative,
\[
 \Phi'_{c,0}
 =c\int e^{-t}(\kappa-\mathcal B)d\mu
   +\int e^{-3t}\left[
     W^2/\kappa-W^2\mathcal B/\kappa^2-W\mathscr DW/\kappa
                         -U_z U_{\bar z}/(2\kappa)
                  \right]d\mu.
\]
This formula is just \(\Phi'=c(T-B_{\rm tot})+I-\int s^2B-\frac14\int s\Delta w-\frac18\int|\nabla w|^2/K\), with \(\Delta=4\partial_z\partial_{\bar z}\). Use the formal inverse series of κ (its ε⁰ coefficient is 1) to order four. Each remaining radial monomial integral is
\(\int e^{-\lambda |z|^2}z^j\bar z^k d\mu=\delta_{jk} j!/\lambda^{j+1}\) with λ either 1 or 3. The script prints each of the five component integrals at each order and asserts exactly (1) and the displayed quadratic maximum. Odd coefficients vanish by rotation (ε→−ε rotates z³, leaving ε²z⁶ unchanged).

All formal expansions represent actual asymptotic Taylor coefficients of the generator, not a symbolic approximation with unproved interchange. The uniform-cutoff argument in the cubic counterexample §3 extends literally through order four: choose κ in Rε=|ε|^(-κ) small enough for the degree-six perturbation and the finitely many polynomial remainder bounds; on |m|,|b|≤Rε the relative complex product is within 1/2 of one, giving an order-five weighted Taylor remainder bounded by ε⁵ times a fixed polynomial. Both K and ∂a K Gaussian integrations have this remainder, the latter inserting |b|². Numerator Na and ∂a Na are finite polynomial Gaussian expressions; the relative denominator on core is at least |F(m)|²/(1+a) by submean and uniformly bounded below. Rational division therefore extends the expansion to order four. On the complement the genuine \(|N_a/K_a|\le K_0\), \(|\partial_a(N_a/K_a)|\le7B_0\) bounds, and fixed-degree Gaussian-polynomial domination give an omitted tail smaller than any power of ε. This justifies precisely (1) for fixed d and actual origin derivative.

Rotation identifies degree six as the second-order resonance of two cubic factors, which motivates the calculation above. The theorem here is only for the explicitly verified family (with arbitrary fixed real or complex degree-six coefficient), not an assertion covering arbitrary perturbation paths, changing Fock cutoffs, or other local regimes.

The candidate monotone coefficient 7/27 remains viable at this particular local threshold, but still needs a genuine all-state integrated generator proof. No such proof is claimed.
