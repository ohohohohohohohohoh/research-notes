# Pointwise conditional quartic feedback discriminant and exact nodal cubic Ward at F19 contact

Working addendum to READOUT_ADAPTIVE_METAPLECTIC_FEEDBACK_AND_UNCONDITIONAL_CUBIC_FISHER_WARD.md. No extra Fock cutoff. The unconditional new signed third-moment identity and the finite-curvature pointwise quartic discriminant are stronger than the integrated feedback inequalities. These do not by themselves prove S=1.

Use the conventions and outcome-dependent quadrature filter of the preceding note. Center ν and assume actual maximizer J=ST, zero trace X=0. In a fixed measured physical Q direction write \(m=E_\nu x²\), \(m_j=E_\nu x^j\) (natural coherent label \(x=q_{\rm coherent}/\sqrt2\)); \(M_j=J^{-1}\int q^j|w(q,p)|dqdp\) for the physical Wigner lab coordinate. Define signed flux moments
\[
N_{p,q^j}=\frac12\int_\Gamma q^j n_p² g\,ds,\quad
I_{p4}=\int\sigma \partial_p⁴ w,\quad L_p=\int_\Gamma(\partial_p²w)^2/g\,ds.
\]
Write N_p=N_{p,q^0}. All integrals finite at the actual optimizer by prior localization, nodal-chart and weighted Kato estimates. In zero trace, directional equality N_p/J=m−1. The absolute-Wigner tilt equality at orders 1–3 follows from centered nonnegative tilt gap and vanishing full quadratic term (odd cubic homogeneous nonnegative gap must vanish): \(M_1=0,\ M_2=m-1/2,\ M_3=m_3/\sqrt2\). For example lab tilt Ω=√2 q plus an independent standard normal has the first three moments of sum of two iid x's, giving exactly these constants.

Set ε=√t and Y=ε a as in previous measurement. After the lawful baseline output Gaussian choice k=1−t,b=0, the right side of (1) in that note is an **individual** bound, not just a Gaussian integral. Dividing out e^{-Y²}, for each fixed Y,
\[
 C_H(t,Y)=(1-t)^{-3/2}\exp[-tY²/(1-t)]
 \left(E_\nu e^{\sqrt{2t}Yx/(1-t)-tx²/(1-t)}\right)^2
 \ \ge \ 
 C_J(t,Y)=J^{-1}\int e^{2\sqrt tYq-tq²}|e^{t\partial_p²/4}w| .
\tag{1}
\]
For all fixed Y, the Taylor remainder of the coherent expectation through order ε⁴ is o(ε⁴) due exponential coherent moments. The real Wigner heat admits expansion in polynomially weighted L1; multiplication by the readout weight is uniformly bounded by e^{Y²} for fixed Y. Its ε derivatives are bounded by polynomial confining weights times a Y-dependent constant (complete the square); thus every frozen-sign expansion below is justified by dominated weighted integrals. We use only a lower bound on actual moving-sign gain, from compact regular nodal charts with positive readout weight converging uniformly to one on each compact chart; exhausting all charts gives t² L_p/16 lower liminf.

The frozen-sign right side has ε² coefficient \((2Y²-1)M_2-N_p/J\) and ε³ coefficient
\((4Y³/3-2Y)M_3-2Y N_{p,q}/J\).
Indeed Kato gives \(\int \sigma q^j \partial_p²w=-4N_{p,q^j}\), since q is constant under ∂p; weighted integration by parts (also for sign-changing linear q) follows by smooth cutoff exhaustion. The ε² Husimi coefficient is \(3/2-Y²+2(Y²-1)m\), agreeing exactly with Wigner under zero trace. The ε³ Husimi coefficient is \(2\sqrt2(Y³/3-Y)m_3\) (centering removes order ε). Since the order ε³ coefficient of the difference between the left and *frozen* right must be nonnegative for both ±Y, and has equal Y³ term using M_3=m_3/√2, the remaining Y term must vanish. We obtain the unconditional exact signed nodal Ward
\[
\boxed{\frac{N_{p,q}}{J}=\frac{E_\nu x³}{\sqrt2}\quad\text{for every quadrature axis at }X=0.}\tag{2}
\]
No existence of an actual third derivative of the absolute heat norm is used. The frozen sign gives sufficient upper support for the nonnegative gap. This identity complements the independently audited mixed Fisher third-moment Ward.

For the ε⁴ Husimi coefficient, put v=Y². Expanding the two elementary factors of (1) gives respectively
\[
1+t(3/2-v)+t²(15/8-5v/2+v²/2)+O(t³),
\]
and the inner expectation (before squaring) has order-t coefficient (v−1)m, order-t² coefficient (2v−1)m+(v²/6−v+1/2)m_4, and the odd order ε³ as above divided by two. Squaring and multiplying gives
\[
c_H(v)=15/8-5v/2+v²/2+
2(3/2-v)(v-1)m+2(2v-1)m+
2(v²/6-v+1/2)m_4+(v-1)^2 m².
\]
The order ε⁴ frozen Wigner coefficient is
\[
(2v²/3-2v+1/2)M_4-(2v-1)N_{p,q²}/J+I_{p4}/(32J).
\]
Add the compact-chart moving-sign lower coefficient \(L_p/(16J)\). Their difference is the explicit polynomial
\[
P(v)=a v²+b v+c,\qquad
a=1/2-2m+m_4/3+m²-2M_4/3,
\]
\[
b=-5/2+9m-2m_4-2m²+2M_4+2N_{p,q²}/J,\qquad
c=15/8-5m+m_4+m²-M_4/2-N_{p,q²}/J
-(I_{p4}/32+L_p/16)/J.
\tag{3}
\]
At actual contact P(v)≥0 for all v≥0. This is a pointwise result from (1) with canceled lower orders, not a condition only on its Gaussian average. All symbol moments are of actual W, no unsigned proxy for nodal flux.

If the finite genuine metaplectic Hessian K exists, apply the quadratic feedback θ=t h with any fixed real vector h for the paired two readouts ±Y. (Use the mean of the two inequalities (1); this symmetrization is essential to avoid assuming a second derivative of the centroid.) In spin-local unnormalized coordinates the same expansion and readout difference as preceding note adds \(h^TKh-g(Y)\cdot h\) to c_H. Here \(g(Y)=\ell-2(v-1/2)(\ell-e_1)=(2\ell-e_1)-2v(\ell-e_1)\). All other terms stay unchanged by the Gaussian output unitaries. The higher even exponential remainders in the difference are O(t²|θ|) by Lipschitz variation of weighted Husimi measures, as in the previous proof. Therefore minimization in h at each fixed v gives
\[
\boxed{P(v)\ge\frac14[(2\ell-e_1)-2v(\ell-e_1)]^T
 K^+ [(2\ell-e_1)-2v(\ell-e_1)]\quad\text{for all }v\ge0.}
\tag{4}
\]
As before ℓ and e₁ lie in Ran K; alternatively test arbitrarily large h in a null direction for each fixed v to derive that condition. Positivity over all v means the residual quadratic coefficients \(\tilde a,\tilde b,\tilde c\) after subtracting the feedback polynomial obey the exact test: \(\tilde a\ge0,\tilde c\ge0,\tilde b+2\sqrt{\tilde a\tilde c}\ge0\). This includes \(\tilde a=0\), where \(\tilde b\ge0\) is mandatory. This is strictly more information than one integrated inequality.

The directional fourth tilt slack is \(q_4(n)=2m_4+6m²-E[(\sqrt2q+G)^4]=2m_4+6m²-4M_4-12m+3\), using G standard real Gaussian and M_2=m−1/2. Thus a=q_4(n)/6 exactly, and the leading coefficient of (4) gives
\[
q_4(n)\ge 6(\ell-e_1)^T K^+(\ell-e_1).
\tag{5}
\]
In fixed spin coordinates L,A_0,d_0 of previous note, average using \(E_\theta q_4(n)=3Q_4/8\) and \(\ell(n)-v_n=(A_0-I)v_n+d_0\), where v_n=(cos2θ,sin2θ). In particular
\[
\boxed{Q_4\ge16\left[d_0^T L^{-1}d_0+
\tfrac12\operatorname{tr}(L^{-1}(A_0-I)(A_0-I)^T)\right] .}
\tag{6}
\]
For Q_4=0 (not known actual), this forces \(d_0=0,A_0=I\). Hence \(E[|z|²\mathcal W(b)]=0\) and \(E[\mathcal W(b)\mathcal W(z)^T]=4I\) in that conditional branch. In particular \(E x²b_x²-E x²b_y²=E y²b_y²-E y²b_x²=2,\ E xy b_x b_y=1\). Combining with trace \(E|z|²|b|²=2u+4\) then gives exactly \(E(z\cdot b)^2=u+6,\ E(z_1 b_2-z_2 b_1)^2=u-2\). These fourth mixed-score equalities are conditional on Q₄=0 and finite metaplectic curvature, and do not alone imply coherent.

As check at the vacuum m=1,m4=3,M4=3/4, all nodal and derivative-signed factors vanish. Formula (3) gives a=b=0,c=1/2. With local ℓ=e₁ and spin Hessian L=I/2, local K=diag(1/2,1/8), right side of (4) is identically 1/2, reproducing exact vacuum feedback equality. Averaging (4) over γ(Y) recovers exactly the preceding note's (11): E v=1/2, E v²=3/4 gives the baseline coefficient, and feedback average is \(\ell^TK^+\ell/4+(\ell-e_1)^TK^+(\ell-e_1)/2\).

Remaining obstacle: (3)–(6) constrain the directional nodal radius moment and fourth amplitude covariance together. The earlier signed-radius Ward expresses their angular average but does not supply an upper sufficient to contradict the new lower bounds. In particular (6) is a LOWER constraint on Q₄, not a deduction Q₄=0. All statements remain necessary conditions only; no full extremizer exclusion.