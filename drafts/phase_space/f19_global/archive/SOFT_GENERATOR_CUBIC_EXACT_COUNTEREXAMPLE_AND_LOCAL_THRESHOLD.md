# Strict physical obstruction to the c=1/4 soft chi-square origin generator

Private F19 research note, 24 Dec 2026. The proposed integrated generator (G) in SOFT_CHISQUARE_ALL_SCALE_THERMAL_IDENTITY_AND_GENERATOR_GATE.md is **false even for finite physical Fock polynomials**. This is a counterexample to that sufficient localization-monotonicity route, **not** to the auxiliary inequality \(I\le M/3+(T-M)/4\) and emphatically not to original F19. No new unconditional global decimal bound.

Use \(F_\epsilon(z)=1+\epsilon z^3/\sqrt{6}\), real ε. This is the genuine unnormalized pure vector \(|0\rangle+\epsilon|3\rangle\); all its polynomial and exponential moments exist. For general c define \(\Phi_c(f)=c T(f)+(1/3-c)M(f)-I(f)\). Let \(\mathcal\Phi_{c,a}\) be the average of \(\Phi_c(D(x)r^N D(-x)f)\) against \((1-r^2)d\mu(x)\), with \(a=r^{-2}-1\ge0\) (a=0 by the exact formula/continuity). Then
\[
 \boxed{\quad
 \partial_a\mathcal\Phi_{c,a}(F_\epsilon)|_{a=0+}
       = 3(14/27-2c)\epsilon^2+o(\epsilon^2).
 \quad}                                                        \tag{1}
\]
In particular for c=1/4 the derivative is \(+\epsilon^2/18+o(\epsilon^2)>0\) for all sufficiently small nonzero real ε. But (G) is exactly the assertion \(\partial_a\mathcal\Phi_{1/4,a}|_0\le0\). Thus the physical polynomial family above is a strict analytic refutation; no grid or machine tolerance is used. The expansion with strictly positive coefficient is an existence certificate of a whole open punctured interval of counterexamples, not a claim that a particular numerical ε was interval-verified. More generally a uniform origin generator sign of this same form with any coefficient c requires \(c\ge7/27\).

## 1. Exact finite-direction quadratic deficit at coherent vacuum

The previously derived fixed-level expansion (SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md, and independently audited UNIFORM_COHERENT_CHISQUARE_BOUNDARY_AND_AUXILIARY_ATTAINMENT.md) uses genuine \(w=e^{-2|m|^2}S_F(2m)\), \(K=e^{-|m|^2}E_{\Gamma_1}|F(m+b)F(m-b)|\). In the direction \(z^k/\sqrt{k!}\), k≥1,
\[
 M=1+\epsilon^2,\quad T=1+2^{k-1}\epsilon^2+o(\epsilon^2),\quad
 I=1/3+i_k\epsilon^2+o(\epsilon^2),\quad
 i_k=\frac{2(2^k-1)^2+2-(4^k+(-2)^k)/2}{3^{k+1}}.
\]
For constant directions all three quantities scale together and \(\Phi_c\equiv0\). Rotational invariance diagonalizes the quadratic expansion in arbitrarily chosen complex polynomial coefficients (and the constant and coherent linear tangent have coefficient zero). Thus for any fixed degree-n polynomial \(q(z)=\sum q_k z^k/\sqrt{k!}\),
\[
 \Phi_c(1+\epsilon q)=\epsilon^2\sum_{k=2}^n A_k |q_k|^2+o(\epsilon^2),
 \qquad A_k=c(2^{k-1}-1)-(i_k-1/3),\quad A_0=A_1=0.          \tag{2}
\]
To justify diagonalization without an unproved Fréchet theorem: all expansions are finite algebraic Taylor polynomials in the coefficient variables under Gaussian integrals, with the same quadratic Taylor remainder control on compact directions as detailed in §3. Rotating \(z\mapsto e^{i\theta}z\) preserves I,T,M; the quadratic real forms are invariant and therefore contain no off-diagonal frequency products. Terms in \(q_k q_l\) have positive frequency unless both constant, and constant-cross terms vanish by rotation or exact scalar homogeneity. The linear coefficients vanish by rotation and Φ's exact coherent equality. k=1 also gives \(i_1=1/3\), T and M second coefficients equal, so \(A_1=0\).

In particular \(i_2=10/27\), \(i_3=8/9\), hence
\[
                   A_2=c-1/27,\qquad A_3=3c-5/9 .            \tag{3}
\]

## 2. Gaussian localization exactly binomial-thins the quadratic Fock directions

One may derive the coefficient for arbitrary n. In holomorphic chart \(D(x)F(z)=e^{\bar xz-|x|^2/2}F(z-x)\), \(r^NF(z)=F(rz)\). Let \(\alpha=1-r\), \(g_x=D(x)r^ND(-x)F_\epsilon\). Recenter by the coherent output displacement \(D(-\alpha x)\). For input \(F_\epsilon=1+\epsilon z^n/\sqrt{n!}\), direct composition gives the exact recentered symbol
\[
 e^{-(1-r^2)|x|^2/2}\left[
       1+\epsilon\frac{(r z+(1-r^2)x)^n}{\sqrt{n!}}\right].
\]
No approximation or displacement covariance assumption on the perturbative part here: the constant scalar follows from \(-\alpha|x|^2+\alpha^2|x|^2/2=-(1-r^2)|x|^2/2\), and the actual affine argument is \(r(z+\alpha x)+\alpha x=r z+(1-r^2)x\). All quantities I,T,M and Φ are displacement invariant and homogeneous of degree two in the state amplitude.

Set \(b_r=1-r^2>0\). In the polynomial inside the bracket the normalized Fock coefficient of ε at level k is
\[
 q_k(x)=\sqrt{\frac{\binom nk}{(n-k)!}}\,r^k b_r^{n-k}x^{n-k}.
\]
The weighted x distribution from scalar homogeneity and the prefactor b_r in \(\mathcal\Phi\) is exactly \(b_r e^{-b_r|x|^2}d\mu(x)\). This centered complex Gaussian has \(E|x|^{2(n-k)}=(n-k)!/b_r^{n-k}\), so (2) gives for each fixed a>0
\[
 \mathcal\Phi_{c,a}(F_\epsilon)
 =\epsilon^2 \sum_{k=2}^n A_k \binom nk r^{2k}(1-r^2)^{n-k}
       +o_a(\epsilon^2).                                    \tag{4}
\]
The remainder is integrated, not just pointwise: at a fixed r, the x Gaussian is nondegenerate, and all q_k(x) are bounded by fixed polynomials in |x|. Truncate |x|, |m|, and |b| at ε^{-κ} with κ sufficiently small depending only on n. All polynomial perturbation factors in the local modulus expansions are then uniformly o(1), and the pointwise weighted Taylor remainder through order two is \(O(\epsilon^3)\) times fixed polynomial weights in x,m,b. Gaussian moments integrate these uniformly. Outside x cutoff, the universal chi-square upper I≤T/2 and the triangle bound \(H(1+\epsilon q_x)\le1+|\epsilon|H(q_x)\) bound Φ by a fixed polynomial in |x| under the strictly positive x Gaussian, so its tail and all retained coefficient tails are smaller than every power ε. Outside m,b cutoffs the usual positive Gaussian-polynomial bounds for w,K and their expansions (made explicit in §3) suffice. Thus (4) rigorously holds with integrated o(ε²) error for each fixed a>0.

For n=3 it simplifies to
\[
 \mathcal\Phi_{c,a}(F_\epsilon)
       =\epsilon^2\frac{A_3+3A_2 a}{(1+a)^3}+o_a(\epsilon^2),   \tag{5}
\]
using \(r^2=1/(1+a)\). This fixed-a expansion alone does **not** justify differentiating in a at zero. The next section supplies the required independent uniform derivative control using the exact all-scale N_a/K_a formula, avoiding a degenerating x Gaussian as a↓0.

## 3. Uniform differentiated Taylor expansion at the actual origin generator

For fixed n, use the exact notation \(P_m(b)=e^{-|m|^2-|b|^2+2i\operatorname{Im}(m\bar b)} F_\epsilon(m+b)\overline{F_\epsilon(m-b)}\). Then
\[
 K_a(m)=\int e^{-a|b|^2}|P_m(b)|d\mu(b),\quad
 N_a(m)=\iint e^{-a(|b|^2+|b'|^2+|b-b'|^2)}
                   P_m(b)\overline{P_m(b')}d\mu(b)d\mu(b').
\]
The Gaussian localization theorem proves
\(\mathcal I_a=(1+a)\int N_a/K_a\), \(\mathcal T_a=(1+a)\int K_a\), and \(\mathcal M_a=M\).
We show that the ε-expansion through order two of \(\mathcal\Phi_{c,a}\) and of its **a derivative** is uniform on a fixed compact [0,a₀], a₀>0.

(a) The numerator \(N_a\) is exactly a real degree-four polynomial in ε after integration. Its coefficients and their a derivatives are bounded by \(C e^{-2|m|^2}(1+|m|)^P\) uniformly on that interval, for finite constants C,P depending only on n,a₀: each product F is polynomial and the derivative of the extra Gaussian weight inserts the polynomial \(|b|^2+|b'|^2+|b-b'|^2\). Drop the a-factor Gaussian to dominate all b,b′ integrals by fixed Gaussian polynomial moments.

(b) Set \(R_\epsilon=|\epsilon|^{-\kappa}\) with κ>0 chosen small enough depending only on n and the fixed polynomial bounds below. On |m|,|b|≤R_ε the two factors \(1+\epsilon p(m\pm b)\) differ uniformly from one by o(1), where \(p(z)=z^n/\sqrt{n!}\). Write their product \(1+\epsilon U+\epsilon^2 V\). The analytic real-variable modulus Taylor
\[
 |1+\epsilon U+\epsilon^2 V|=
 1+\epsilon\operatorname{Re} U+
 \epsilon^2\left[\operatorname{Re}V+(\operatorname{Im}U)^2/2\right]
   +O(|\epsilon|^3(1+|m|+|b|)^P)
\]
is uniform throughout that region because the perturbation stays inside a fixed disk of radius <1/2 about 1, and the cubic Taylor coefficients are bounded there. For K_a include \(e^{-|m|^2-(1+a)|b|^2}\); for its a-derivative include the same weight times \(-|b|^2\). Integrating yields expansions
\[
 e^{|m|^2}K_a(m)=k_0(a)+\epsilon k_1(a,m)+\epsilon^2 k_2(a,m)
     +O(|\epsilon|^3(1+|m|)^P)
\]
and the corresponding coefficient-derivative expansion for \(e^{|m|^2}\partial_a K_a\), with the same kind of Gaussian moment polynomial bound, uniformly |m|≤R_ε and a∈[0,a₀]. The terms from |b|>R_ε discarded in Taylor are bounded by C(1+|m|)^P times a polynomial Gaussian tail \(e^{-R_\epsilon^2/2}\), and are absorbed into the remainder. The coefficients \(k_j\) are continuously differentiable in a, by the explicit integrals of their Gaussian polynomial coefficients. Here \(k_0=1/(1+a)\), bounded away from zero.

For completeness the relative denominator itself is bounded below uniformly in this core: submean for the analytic product gives
\(K_a(m)\ge e^{-|m|^2}|F_\epsilon(m)|^2/(1+a)\), with \(|F_\epsilon(m)|\ge1/2\) for |m|≤R_ε and all sufficiently small ε. Equivalently the above relative corrections are uniformly small by choosing κ even smaller than the reciprocal of their finitely many polynomial powers. Thus reciprocal and squared-reciprocal Taylor operations, including their a derivatives, are valid on the whole core with \(O(|\epsilon|^3)\) times a fixed polynomial weight. Combining with part (a) proves expansions of \(N_a/K_a\) and
\[
 \partial_a(N_a/K_a)=N'_a/K_a-N_a K'_a/K_a^2
\]
through order two, with a remainder bounded by \(C|\epsilon|^3 e^{-|m|^2}(1+|m|)^P\) there. The Gaussian factor is exact from the e^-2m² numerator and e^-m² denominator normalization.

(c) On |m|>R_ε, use the **actual** independent domination \(|N_a/K_a|\le K_0\) and \(|\partial_a(N_a/K_a)|\le7 B_0\), \(B_0=\int|b|^2|P_m|d\mu\), from the all-scale thermal theorem (not a formal quotient bound near stars). For all |ε|≤1, both K_0 and B_0 are uniformly bounded by \(C e^{-|m|^2}(1+|m|)^P\); the retained coefficients and their a derivatives have the same bound. Their omitted integrals are \(o(|\epsilon|^k)\) for every fixed k by the chosen cutoff. The estimates for K_a and ∂_a K_a themselves follow identically. Therefore
\(\mathcal\Phi_{c,a}(F_\epsilon)=\epsilon^2 Q(a)+o(\epsilon^2)\) and
\(\partial_a\mathcal\Phi_{c,a}(F_\epsilon)=\epsilon^2 Q'(a)+o(\epsilon^2)\)
uniformly a∈[0,a₀]. The coefficient Q is continuously differentiable from the explicit Gaussian integrals; constant and linear coefficients vanish for a>0 by (4), hence also at a=0 by continuity. All m integrals and derivative limits in this argument were justified on the physical finite polynomial, with no uniform inverse-K bound at its remote roots. This proves the required origin generator control without any exchange of limits in the degenerating center filter average.

By uniqueness of Taylor coefficients, (4) gives \(Q(a)=\sum_{k\ge2}A_k\binom nk a^{n-k}/(1+a)^n\) for every a>0; continuity at zero and the just-proved derivative regularity imply
\[
 \boxed{\partial_a\mathcal\Phi_{c,a}(F_\epsilon)|_{0+}
        = n(A_{n-1}-A_n)\epsilon^2+o(\epsilon^2).}            \tag{6}
\]
For n=3 substitute (3): \(3(A_2-A_3)=3(14/27-2c)\), proving (1). Both the outer positive domination and Gaussian polynomial local expansion hold for all sufficiently small ε of either real sign.

## 4. Sharp necessary generator coefficient at the quadratic level

For n≥2, (6) demands \(A_n\ge A_{n-1}\) if a generator of this same form is to be nonpositive universally. Therefore
\[
 c\ge \frac{i_n-i_{n-1}}{2^{n-2}},
\]
also valid for n=2 by i₁=1/3. Direct simplification gives
\[
 \frac{i_n-i_{n-1}}{2^{n-2}}
 =\frac{2^{n-1}}{3^n}
  +\frac{8+5(-1)^{n-1}-2^{5-n}}{3^{n+1}}.
\]
n=2 gives 1/27, n=3 gives 7/27, and n≥4 is bounded by \(8/81+13/243<7/27\). Thus 7/27 is the sharp necessary coefficient at **quadratic level in every finite coherent-vacuum perturbation direction**, because rotation diagonalizes the expansion (and localization (4) preserves this decomposition). This is not proof that \(G_c\) holds for c=7/27 or any c larger than it; the cubic direction is then marginal, higher-order terms and genuinely nonlocal states still need analysis.

Consequence for the ongoing proof strategy: the attractive all-state auxiliary coefficient c=1/4 might still be true, but it cannot be deduced from the globally monotone Gaussian-localization generator (G) in its present exact form. One can either prove a weaker monotone coefficient at least 7/27 (which would still materially improve the original global upper below 1.117420 if small enough), or use the full-scale inequality at actual auxiliary maximizers without insisting that arbitrary states monotonically improve. No change to the proved global original F19 bounds and no publication.
