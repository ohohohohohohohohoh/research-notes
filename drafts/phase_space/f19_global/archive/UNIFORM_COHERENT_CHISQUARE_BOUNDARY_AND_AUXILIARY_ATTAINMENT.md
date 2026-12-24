# Uniform coherent boundary for the soft-sign chi-square quotient

Private all-one-mode **auxiliary** theorem; not the global F19 endpoint. In natural coherent chart m, dμ=d²m/π, w_f=πW_f(sqrt2 m), K_f=∫|A_f(m+b)A_f(m−b)|dμ(b), I(f)=∫w_f²/K_f, T=H(f)², M=||f||², D=T−M. Coherent states have I=M/3.

**Theorem.** For any sequence with H(f_n)=1, D(f_n)>0 and M(f_n)→1,
\[
 \boxed{\limsup_n \frac{I(f_n)-M(f_n)/3}{T(f_n)-M(f_n)}\le\frac14.}
\]
Together with the universal polarized chi-square locality theorem in UNIVERSAL_CROSS_CHISQUARE_AND_AUXILIARY_COMPACTNESS.md, it follows that the auxiliary supremum \(C_*=\sup_{D>0}(I-M/3)/D\) is finite, and if \(C_*>1/4\), it is attained at a genuinely noncoherent state, compact modulo displacement along every maximizing sequence. No exclusion of this attained alternative is obtained here.

## 1. Peak reduction and Orlicz compactness at the correct scale

The companion compactness theorem already proved that H=1,M→1 implies strong H convergence modulo displacement to a coherent state, by H/M norm splitting and sharp Wehrl equality. Displace instead to a maximum coherent amplitude, divide by its nonzero value and adjust global phase. The resulting Bargmann symbol is \(F=1+h\), with \(h(0)=h'(0)=0\); its normalized peak is one. The peak tends to one by the strong H convergence and \(\sup|A_f|\le||f||\le H\). Thus
\[
 x=H(1+h)-1,\quad a=2x+x^2\to0,\quad y=||h||^2\le a,\quad
 D=a-y,\quad M=1+y .
\]
The quotient is invariant under the common scalar/displacement. All estimates below are for a sequence, suppressing n; select subsequences whenever needed to prove a limsup.

Put \(p_0(z)=e^{-|z|^2/2}\), \(p_h=p_0|h|\), and \(\psi(r)=\sqrt{1+r^2}-1\). The previously independently audited Orlicz subharmonic comparison (SHARPER_EFFECTIVE_COHERENT_LOCAL_RADIUS_380_810.md, §1) gives
\[
 \int \psi(|h|)\frac{p_0\,d\mu}{2}=O(a),\qquad
 \int\min(|h|^2,|h|)\frac{p_0\,d\mu}{2}=O(a).
\]
For clarity the first follows because \(|1+w|-(2/5)\psi(|w|)\) is subharmonic, applied to holomorphic h with h(0)=0 and Gaussian submean; \(|h|^2=\psi(\psi+2)\) gives the second. The pointwise submean on a fixed radius-1/8 disk gives
\[
 \psi(|h(z)|)\le C a\,e^{(|z|+1/8)^2/2}.                     \tag{1}
\]
In particular \(|h|\le\psi+\sqrt{2\psi}\) gives
\[
 H(h)\le C\sqrt a,\qquad
 \tfrac12\int_{|z|>R}p_h\,d\mu\le C a+C\sqrt a\,e^{-R^2/4}.
\]
Define \(g_n=h_n/\sqrt{a_n}\). The sequence is Hilbert-space bounded (y≤a) and amplitude-L1 tight by this last bound. Pass to a weak Hilbert-space limit g, so its coherent amplitudes converge locally uniformly. The tail estimate gives strong H convergence \(g_n\to g\), and hence Hilbert-space convergence. We use the unindexed entire g for its Bargmann symbol as well. It obeys g(0)=g′(0)=0, and \(y/a\to||g||^2\).

Write \(d_h=p_0(|1+h|-1-\operatorname{Re}h)\ge0\). Because h(0)=0 and Gaussian angular mean is zero for Re h,
\(x=\frac12\int d_h\,d\mu\), so \(\int d_h=O(a)\). On compact sets,
\[
 d_h/a\longrightarrow p_0(\operatorname{Im}g)^2/2.
\]
Fatou, \(x/a\to1/2\), and the circular mean of g²=0 give
\[
 E_2:=\int |g|^2\,d\Gamma_2\le2,\qquad
 \lim y/a=||g||^2\le E_2/4\le1/2,                         \tag{2}
\]
where \(d\Gamma_2=p_0d\mu/2\) and the first inequality uses \(\int(\operatorname{Im}g)^2d\Gamma_2=E_2/2\). The second is exact Fock orthogonality with no n=0,1 levels: \(E_2=\sum_{j\ge2}2^j|g_j|^2\). Thus the actual small denominator satisfies \(D/a\to1-||g||^2\ge1/2\).

## 2. The central adaptive square has the exact fixed-direction limit, uniformly over escaping high degrees

Use the notation z=2m when specifying a cross-Wigner center cutoff. Set \(R_a=\sqrt{(7/2)\log(1/a)}\) and inner domain \(|z|\le R_a\). Write
\[
 K_0=e^{-|m|^2},\quad w_0=e^{-2|m|^2},\quad s_0=w_0/K_0=e^{-|m|^2}.
\]
The exact completion of the square is
\[
 \frac{w_f^2}{K_f}=2s_0w_f-s_0^2K_f+
                      \frac{(w_f-s_0K_f)^2}{K_f}.             \tag{3}
\]
Let \(\ell=p_0\operatorname{Re}h\), and use ordinary convolution in lab dμ evaluated at 2m. Since \(p_f=p_0+\ell+d_h\),
\[
 K_f=K_0+K_1+K_2,\quad K_1=2K_0\operatorname{Re}h(m),\quad
 K_2=(\ell*\ell+2p_0*d_h+2\ell*d_h+d_h*d_h)(2m).
\]
The K1 identity is the holomorphic Gaussian mean in relative b, justified by absolute integrability. Uniformly, \(\|K_2\|_\infty=O(a)\): \(\|\ell\|_2^2\le y\), \(\|d_h\|_1=2x=O(a)\), \(\|p_0\|_\infty=1\), \(\|\ell\|_\infty\le\sqrt y\), and \(d_h\le2p_h\le2\sqrt y\). Further the last two terms in K2 have L1 norm o(a) because \(\|\ell\|_1=O(\sqrt a)\) and \(\|d_h\|_1=O(a)\).

The frozen part of (3), integrated over the full plane, has zero first-order term: \(w_f=w_0+2\operatorname{Re}w_{0h}+w_h\), \(w_{0h}=e^{-2|m|^2}h(2m)\) up to conjugation, and both linear contributions are multiplied by radial weights, so h0=0 kills them. Strong H convergence of g_n gives \(w_h/a\to w_g\) in L1, \(\ell/\sqrt a\to\ell_g=p_0\operatorname{Re}g\) in L1. For the d_h term its linear integrating weight is \(\frac12e^{-|v|^2/4}\):
\[
 2\int s_0(m)^2(p_0*d_h)(2m)d\mu(m)=\int \tfrac12 e^{-|v|^2/4}d_h(v)d\mu(v)
\]
by completing the Gaussian square. Since \(\|d_h/a\|_1=O(1)\) and it converges locally to \(d_g=p_0(\operatorname{Im}g)^2/2\), this weighted integral converges exactly. Thus the frozen quadratic coefficient is the same as for fixed g and ε→0.

The frozen part *outside* the inner domain contributes o(a). For the K term, \(\sup_{|z|>R_a}s_0^2=e^{-R_a^2/2}=a^{7/4}=o(a)\) and \(\int K_f=T=1+o(1)\). For the w terms, w0 has Gaussian tail o(a), \(\|w_h\|_1=O(a)\), and outer \(\int |w_{0h}|d\mu(m)=\frac14\int_{|z|>R_a}p_h(z)d\mu(z)=O(a)\) by the Orlicz tail above; multiplying by \(\sup s_0=a^{7/8}\) gives o(a). Hence the same frozen coefficient is valid on the inner domain, including baseline \(1/3\).

For the adaptive square in (3), submean of the analytic product \(F(m+b)F(m-b)\) yields
\(K_f(m)\ge K_0(m)|1+h(m)|^2\). By (1), uniformly on \(|m|\le R_a/2\), \(\psi(|h(m)|)\le a^{1-7/16-o(1)}\to0\), so \(K_f\ge(1-o(1))K_0\). Write
\[
 w_f-s_0 K_f=\delta_1+\delta_2,\quad
 \delta_1=2e^{-2|m|^2}\operatorname{Re}[h(2m)-h(m)],\quad
 \delta_2=w_h-s_0K_2.
\]
On the inner domain,
\[
 \int|\delta_2|^2/K_f
 \le O(a^2)\int_{|m|\le R_a/2} e^{|m|^2}d\mu+O(a^2)\int e^{-|m|^2}d\mu
 \le O(a^{2-7/8})=o(a).
\]
Here |w_h|≤y≤a by displaced parity, not a moment cutoff. For \(\delta_1\), locally \(K_f/K_0\to1\) and \(h/\sqrt a\to g\). To control the escaping part, on \(|z|\le R_a\) the weight for h(z)² is \(e^{-3|z|^2/4}\). Split by |h|≤1 and |h|>1. The first uses \(|h|^2\le C\psi\) and the extra factor \(e^{-|z|^2/4}\), so the normalized tail beyond any fixed R is ≤Ce^(-R²/4). For the second, \(|h|\le C\psi\) and (1) gives
\[
 \sup_{|z|\le R_a,\,|h|>1}|h(z)|e^{-|z|^2/4}
 \le C a\,e^{R_a^2/4+O(R_a)}=a^{1/8-o(1)}=o(1).
\]
The remaining factor \(a^{-1}\int p_0|h|1_{|h|>1}\) is bounded by the Orlicz budget. The h(m) term has strictly stronger Gaussian weight and the same argument. Thus the adaptive square divided by a is tight on the inner domain; Cauchy with the o(a) cost of δ2 gives the exact limit
\[
 \lim a^{-1}\int_{\rm inner}(w_f-s_0K_f)^2/K_f
 =\int e^{-3|m|^2}[2\operatorname{Re}(g(2m)-g(m))]^2d\mu(m).
\]

Combining these frozen and adaptive limits gives
\[
 I_{\rm inner}(f)=\frac13+a\,i(g)+o(a),\qquad
 i(g)=\sum_{j\ge2}i_j|g_j|^2,\quad
 i_j=\frac{2(2^j-1)^2+2-(4^j+(-2)^j)/2}{3^{j+1}}.          \tag{4}
\]
Here \(g_j\) are normalized Fock coefficients. The coefficient is exactly the independently derived fixed-level calculation in SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md §2: angular orthogonality diagonalizes the frozen quadratic and the adaptive square. It extends from finite polynomial g to the present g with finite E2, by Fock truncation in \(L^2(\Gamma_2)\): \(\ell_g\) L1, \(d_g\) L1, \(w_g\) L1 (established polarized continuity), and the displayed adaptive Gaussian quadratic form all converge by Cauchy–Schwarz/this norm. For the adaptive term at g(2m), change variable z=2m and use \(e^{-3|z|^2/4}\le e^{-|z|^2/2}\). Thus (4) does not claim an unjustified Taylor series uniform at stellar zeros of escaping high-Fock sequences.

## 3. Moderate Orlicz convolution tails and the escaping Jensen budget

We need two simple tail controls. Decompose \(p_h\le p_1+\sqrt2 p_2\), \(p_1=p_0\psi(|h|)\), \(p_2=p_0\sqrt{\psi(|h|)}\). Then \(\|p_1\|_1=O(a)\). Also for any R,
\[
 \int_{|z|>R}p_2\,d\mu\le C\sqrt a\,e^{-R^2/4}.
\]
For the ordinary convolution with p0, a better joint Gaussian tail than a crude radial split is essential:
\[
 \int_{|z|>R}(p_0*p_2)(z)d\mu(z)
 \le C_\epsilon\sqrt a\,e^{-(1/6-\epsilon)R^2}
 \quad\hbox{for every fixed }\epsilon>0.                    \tag{5}
\]
Proof: set B_R(v)=∫p0(u)1_{|u+v|>R}dμ(u). Apply Cauchy–Schwarz in v,
\(\int p_0(v)\sqrt{\psi(|h(v)|)}B_R(v)d\mu(v)\le
O(\sqrt a)\,[\int p_0(v)B_R(v)^2d\mu(v)]^{1/2}\).
Normalize the three p0 factors to iid CN(0,2) variables U1,U2,V. The last integral is eight times the probability of simultaneous |U1+V|,|U2+V|>R. Their complex Gaussian covariance has largest eigenvalue six (matrix [[4,2],[2,4]]). By exponential Markov applied to the sum of their squared magnitudes, any λ<1/6 bounds that probability by a finite constant times exp(−2λR²). Square root proves (5). For \(R^2=\gamma\log(1/a)\) with γ>3 choose ε small so (5) is o(a). The separate p2 tail is o(a) whenever γ>2.

Select a radius \(R_*\) in the interval
\[
 [\sqrt{3.1\log(1/a)},\sqrt{3.3\log(1/a)}]
\]
so that the coherent synthesis splitting \(h=h_{\rm in}+r\) over anchor labels inside/outside |v|=R_* has both amplitude leakages negligible:
\[
 \int_{|z|>R_*}|A_{h_{\rm in}}(z)|d\mu+
 \int_{|z|\le R_*}|A_r(z)|d\mu=o(a).                         \tag{6}
\]
For fixed cutoff these are bounded by the pair integral of \(p_h(v)p_0(z-v)\) over opposite sides. For p1, average the radius uniformly over the displayed interval; its width tends to infinity and the opposite-side probability is at most \(|z-v|\) divided by the width. This integrates to o(a) by the finite Gaussian moment and \(\|p_1\|_1=O(a)\). For p2 inside-to-outside simply use (5) beyond the smaller radius; outside-to-inside is bounded by twice the p2 tail there. Both are o(a). Hence some cutoff obeys (6), or take a near-minimizer.

On outside R_*, the coherent amplitudes of r and h differ in modulus by at most |A_hin|, and on inside R_* the r leak is o(a). Since \(\int_{outside} p_h=O(a)\), this proves
\[
 H(r)=\tfrac12\int_{|v|>R_*}p_h(v)d\mu(v)+o(a)
     =x_{\rm tail}+o(a),\quad
 x_{\rm tail}:=\tfrac12\int_{|v|>R_*}d_h(v)d\mu(v).          \tag{7}
\]
The second relation uses the triangle inequality \(||1+h|-|h||\le1\), zero angular mean of Re h on the radial outside domain, and p0 tail o(a) because \(R_*^2>3\log(1/a)\). Also \(r/a\) is H bounded and weakly converges to zero: its coherent synthesis anchor mass on outside R_* is O(a), hence A_r/a→0 uniformly on compacts by the Gaussian overlap, with uniform Hilbert norm and dense coherent span.

Since R_*→∞, local convergence of \(d_h/a\) and nonnegativity yield
\[
 \limsup x_{\rm tail}/a\le1/2-E_2/4 .                       \tag{8}
\]
Indeed for the inner complement Fatou gives \(x_{\rm in}/a\ge\frac14\int p_0(\operatorname{Im}g)^2d\mu=E_2/4\) in the limit, using the analytic circular mean, while x/a→1/2.

## 4. The adaptive outer chi-square costs at most one quarter of the escaping area

In the outer domain \(|z|>R_a\), \(\int |w_f-2\operatorname{Re}w_{0h}|\,d\mu(m)=o(a)\): w0 is Gaussian, and \(w_h/a\to w_g\) strongly L1 as above with R_a→∞.

We compare the actual K_f denominator to twice the coherent–residual K_{0h}. Fix L>0; for large n restrict the convolution endpoints u,z−u to |u|≤L or |z−u|≤L, disjoint on outer. The pointwise inequalities \(p_f(u)\ge(1-o(1))p_0(u)\) on this fixed core and \(p_f(v)\ge p_h(v)-p_0(v)\) give
\[
 K_f(z/2)\ge 2(1-o(1))\int_{|u|\le L}p_0(u)[p_h(z-u)-p_0(z-u)]d\mu(u).
\]
The integral outside \(|z|>R_a\) of the truncated vacuum term is o(a) (its other endpoint has |v|>R_a−L, and \(R_a^2=(7/2)\log(1/a)\)). The outside total K_{0h} is only O(a) by p1 bound and (5). Its removed |u|>L part costs at most O(a)e^(-L²/2)+o(a), again from the p1 mass O(a) and (5) for p2, with the Jacobian dμ(m)=dμ(z)/4. Consequently
\[
 \int_{\rm outer}(2K_{0h}-K_f)_+\,d\mu(m)\le O(a)e^{-L^2/2}+o(a).
\]
Let n→∞ first at fixed L, then L→∞. The one-sided chi-square Lipschitz inequality, valid on the cone |w|≤K and using monotonicity in K, now gives
\[
 I_{\rm outer}(f)\le 2\int_{\rm outer}
           (\operatorname{Re}w_{0h})^2/K_{0h}\,d\mu+o(a).    \tag{9}
\]
For explicit verification of this one-sided step: compare at denominator \(\max(K_f,2K_{0h})\) using the Lipschitz bound 2 in the numerator, and charge at most \((2K_{0h}-K_f)_+\) when increasing K_f. Both numerator/denominator pairs lie in the cone by the coherent-parity bound. No approximation near a denominator zero is required.

Next on outer, w_{0h} can be replaced by w_{0r} while the convolution denominator can be replaced by K_{0r}, with L1 errors o(a). For the numerator, \(|w_{0h_{\rm in}}(m)|=|A_{h_{\rm in}}(2m)|\), and (6) applies because R_a>R_*. For the denominator its difference is bounded by \(K_{0,h_{\rm in}}\). Split the other anchor v into outside R_* (leakage o(a)) and inside R_*. There \(|A_{h_{\rm in}}|\le p_h+|A_r|\); the latter inside leak is o(a). For p_h use p1+p2: p2 convolution tail beyond R_a is o(a) by (5), while p1 inside R_* requires the vacuum endpoint |u|>R_a−R_*→∞ on outer, so contributes o(a) by its O(a) mass times the Gaussian tail. This proves the claimed replacement. Apply the two-variable ratio Lipschitz (times two) to (9), then enlarge the nonnegative r integral to the full plane:
\[
 I_{\rm outer}(f)\le L(0,r)+o(a)\le\tfrac12 H(r)+o(a)
                   =\tfrac12 x_{\rm tail}+o(a).
\]
The middle inequality is the new uniform cross locality of UNIVERSAL_CROSS_CHISQUARE_AND_AUXILIARY_COMPACTNESS.md §3(ii), applied to the fixed coherent vacuum and the bounded-H weak-null sequence \(r/a\); homogeneity in the second argument gives the exact scale. If desired, formalize the \(+o(a)\) by taking any subsequence along which the normalized inequality could fail, making H(r/a) converge and using its limsup estimate. This is the factor 1/4 on the escaped *area* \(2 x_{\rm tail}\). It is not just a triangle or an absolute cross bound, and the construction does not assume the tail consists of separated coherent packets.

## 5. Concluding the uniform boundary coefficient

By (2), (4), (8) and §4,
\[
 \limsup\frac{I(f)-M/3}{a}
 \le \sum_{j\ge2}(i_j-1/3)|g_j|^2+\frac14-E_2/8.
\]
For j≥2,
\[
 i_j\le 2^j/8+1/12.
\]
The cases j=2,3 are immediate from the explicit formula (10/27, 8/9). For j≥4 use \(i_j\le(1/2)(4/3)^j\le2^j/8\); the last inequality is \(4(2/3)^j\le1\), valid from j=4 onward. Substituting \(E_2=\sum 2^j|g_j|^2\), the preceding limsup is bounded by \(\frac14(1-||g||^2)\). Since \(D/a\to1-||g||^2\ge1/2\), divide to obtain the boxed uniform boundary theorem. All subsequences used were arbitrary possible limsup subsequences, so the inequality holds for the entire class of sequences.

In conjunction with the independently audited new cross compactness theorem, every hypothetical auxiliary quotient above 1/4 has finite supremum and an attained noncoherent optimizer. The exact soft-sign Euler equation from SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md §6 is now legitimate at that optimizer. The ultimate remaining problem is to forbid that stationary optimizer; this theorem removes both spatial splitting and coherent-boundary escape, not the interior noncoherent maximum. No new unconditional decimal F19 bound or public submission is claimed.
