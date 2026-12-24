# Stellar rank one under every Gaussian unitary: N/D < 0.80

Private assisted proof and reproducible computer certificate, 2026-12-23. Endpoint quantities are the nodal derivative N=−∫sgn(W)∆W/4 and Husimi-score variance D=H² Var_ν(F'/F), not the ordinary Wigner excess and Husimi defect. For every pure state of exact stellar rank one, allowing arbitrary squeezing, displacement, and relative orientation,

    N(f) < (4/5) D(f).

The unsqueezed |1> gives 4/(π√e)≈0.77226, so 0.80 is a rigorous envelope, not a claimed sharp constant. For rank-zero displaced squeezed Gaussians N=0; D=0 only on the coherent states. No inference that rank two or unrestricted states satisfy this derivative bound. Integrating the established Ornstein–Uhlenbeck derivative identities also yields J−M ≤ .8(T−M) throughout this rank-one orbit: Gaussian affine restrictions in that evolution have stellar rank ≤1. No numerical optimization is an input to the proof.

## 1. Exact three-scalar reduction

Use physical r=(x,p), vacuum W=e^{−|r|²}/π and Bargmann z=√2(x+ip), γ=e^{−|z|²/2}d²z/(2π). Additive displacement, rotation, global phase and scalar normalization leave N/D unchanged. A degree-one Gaussian-polynomial Bargmann state (a z+b)e^{λz²/2+μz}, |λ|<1, is therefore equivalent to U_s(|1>−b|0>) with b complex and s≥0. In fact remove the Gaussian linear term by displacement; rotate λ to q=tanh s≥0. Put c=cosh s. The squeezed vacuum Bargmann function is c^{−1/2}e^{qz²/2}, and the squeezed |1> is c^{−3/2}z e^{qz²/2}. Thus the representative is F=c^{−3/2}(z−cb)e^{qz²/2}. Three compact coordinates below: r=|b| (not physical radial coordinate), v=cos²arg b∈[0,1], u=2v−1, x=r². When b=0 orientation irrelevant.

For the unsqueezed representative the zero set of W is the unit circle about b in z and W=e^{−|z|²/2}(|z−b|²−1)/π. Under the physical symplectic squeeze (e^s,e^{−s}) the nodal tensor transforms as described in NODAL_QUOTIENT_SQUEEZE_AND_SADDLE_EXCLUSION.md. Integrating the normal dyadic of that circle against e^{−|b+e^{iθ}|²/2} yields, with modified Bessel functions of the first kind,
 N = C_b [I₀(r) cosh(2s) − u I₂(r) sinh(2s)],   C_b=2e^{−(1+x)/2}.       (1)
Signs follow from stretching the real quadrature: for real b the larger normal component is reduced.

For every candidate β, H² Var_ν ξ = H inf_β ∫ |F'−βF|²/|F| γ. Weighted Cauchy and the generalized Wehrl inequality H(G)≥||g||₂ imply D≥inf_β ||(a_op−β)f||₂². For the input |1>−b|0>, with M=1+x, normalized central occupation is 1/M² and normalized anomalous moment is −conj(b)²/M². Use U_s† a_op U_s = c a_op +sinh(s)a_op†. This gives
 D ≥ L=(1+x)sinh²s+[cosh(2s)−x u sinh(2s)]/(1+x).                      (2)

For the exact D, take Z=(X,Y) a centered real Gaussian with Σ=diag(S,T), S=1/(1−q), T=1/(1+q), and real 2-vector a=cb. Write h=E|Z−a|, g=∇_a h, G=Hess_a h. Then H=c^{−1/2}h. Two Gaussian integrations by parts under the probability proportional to |Z−a| times that Gaussian give Cov_ν(Z)=Σ+Σ(G/h−g gᵀ/h²)Σ. Since D=H²(tr Cov_ν−2),
 c D = h²(S+T−2)+h(S²G11+T²G22)−S²g1²−T²g2².                         (3)

## 2. Certified large r and large s tails

Write p_j=(5/4) C_b I_j(r) and M=1+x. Always B=x/M−p₂≥0: I₂(r)≤(x/8)exp(x/12) by the positive series (k+2)!≥2·3^k, and (2.5/(8√e))(1+x)e^{−5x/12}<1. The latter function peaks at x=7/5 and its maximum is below .26. For r≥6, put A=M/2+1/M, B₀=x/M. Equation (2) minus 5N/4 is
 (A−p₀)cosh(2s)−(B₀−p₂)u sinh(2s)−M/2.
Now A²−B₀²−M²/4=2/M and A M p₀ <1 throughout this tail. Indeed p₀≤(5/2)e^{−(r−1)²/2} and (M²/2+1)(5/2)e^{−(r−1)²/2}<.007 at r=6 and decreases since its logarithmic derivative is ≤4/r−(r−1)<0. Also A−p₀>0. Therefore (A−p₀)²−(B₀−p₂)²>(M/2)². Minimizing the hyperbolic combination over all s,u shows L>5N/4.

To bound all r for sufficiently large s, first observe that tilting any scalar standard Gaussian Y by |Y−d| gives variance ≥.30. By symmetry d≥0, h₁=E|Y−d|, j=h₁'=2Φ(d)−1. Gaussian integration by parts gives Var=1+2φ(d)/h₁−j²/h₁². If h₁≥√1.5 use j≤1 to get Var≥1/3. Else d≤h₁ by Jensen, and j≤h₁: h₁=dj+2φ(d); for d≥1 immediate, and for 0≤d≤1 use (1−d)j≤sqrt(2/π)d(1−d)<.20<2φ(1). Thus Var≥2φ(√1.5)/√1.5>.30. In two dimensions R=|Z−a| is a positive angular integral of |ω·(Z−a)|. Under each individually normalized tilt, condition the real coordinate X on U=ω·Z: its independent Gaussian residual is unchanged while the variance of the conditional linear mean is at least .30 times its original value. Mixture covariance only adds the between-means variance. Therefore Var_ν X≥.30 S.

Also ER≥E|X−a_x|≥sqrt(2S/π), so H²≥(2/π)e^s, using S/c=e^s. I₀(r)+I₂(r)≤e^{x/2}: coefficientwise their sum at order x^k is (1+k/(k+1))/(4^k(k!)²), bounded by 1/(2^k k!). Thus N≤(2/√e) cosh(2s). Put w=e^s and S=(1+w²)/2. For q≥501/512 one has w>9.5; hence
 D ≥ (2/π)w(.15 w²−1.85) > (5/(4√e))(w²+w^{−2}) ≥ 5N/4.
Middle strict inequality follows on dividing by w²: its left bound increases from >.78 at w=9.5 while its right decreases from <.760. This leaves no unbounded r or squeeze edge for the interval calculation.

## 3. Exact positive one-dimensional integral formulas for the compact region

Let θ∈[0,π/2], t=sin²θ, l=cos²θ, A₁=l+2t S, A₂=l+2t T. Put a₁²=ac·v, a₂²=ac·(1−v), ac=x/(1−q²). Define
 dω=(2/√π) exp[−t(a₁²/A₁+a₂²/A₂)] dθ / sqrt(A₁A₂).
Then four nonnegative real integrals determine (3):
 h=∫dω l [S/A₁+T/A₂+l(a₁²/A₁²+a₂²/A₂²)],
 h_s= S²G11+T²G22 = 2∫dω t [S²T/A₂+T²S/A₁+l(S² a₂²/A₂²+T² a₁²/A₁²)],
 i_S=∫dω l/A₁, i_T=∫dω l/A₂;  g1=a₁ i_S, g2=a₂ i_T.
These follow by inserting 1/R=π^{−1/2}∫_0∞ exp(−yR²)y^{−1/2}dy and 1/R³=2π^{−1/2}∫ exp(−yR²)y^{1/2}dy in E R=E[R²/R], E[(a_i−Z_i)/R], and Gii=E[(Z_j−a_j)²/R³] (j≠i). The Gaussian tilt by exp(−yR²) gives covariance Σ_i/(1+2yΣ_i) and conditional mean displacement (a_i−Z_i) of a_i/(1+2yΣ_i). Set y=tan²θ. Formula (3) multiplied by (1−q²) has overall prefactor (1−q²)^{3/2} on the bracket, and S+T−2=2q²/(1−q²).

## 4. How the compact region was proved, not sampled

Full independently executable verifier: verify_squeezed_rank_one_nodal_080.js. It recursively covers [0,1]×[0,6]×[0,1] in (q,r,v) by closed dyadic boxes. No optimization or training. Three sufficient tests on an entire box:
* use the analytic q≥501/512 bound;
* or lower-bound (1−q²)(L−5N/4) from (1),(2) by minimizing the enclosing real quadratic a+(M+a)q²−2cq: a lower-bounds 1/M−p₀, c upper-bounds u B. Positive Bessel series and p₀'s monotonicity (I₁(r)≤r I₀(r)/2) give interval endpoints;
* or evaluate (1−q²)(D−5N/4) by (1),(3) and the four positive integrals in §3, with analytic quadrature error plus outward parameter intervals. If the lower bound is not positive, subdivide instead of accepting the box. To avoid an unnecessary v dependency, extrema of each convex combination v A+(1−v)B over a v interval are computed at its endpoints.

Quadrature certification detail. Each scalar integrand, including its normalization relative to the uniform probability on [0,π/2], is analytic, π-periodic and even in θ, and symmetric about π/2. A K-point equally spaced midpoint mean on [0,π/2] is the same as a 2K-point shifted periodic trapezoid mean on the whole period. If |integrand|≤M_* in |Im θ|≤d, Fourier contour shift gives absolute error ≤2M_*/(exp(4Kd)−1). This proof is applicable to the midpoint shift as well since its Fourier phase has modulus one. Square roots use separately the branches of A₁ and A₂ positive on the real axis.

For 0≤q≤.75 take d=1/8, K=48. For complex θ in this strip, |sin²θ|,|cos²θ|≤1.016 and Re(sin²θ)≥−.016. All A_j=1+(2Σ_j−1)t have real part ≥.888, |A_j^{-1}|<1.13. Further Re(t/A_j)≥−.016/.888 (for t=x+iy and k=2Σ_j−1≥0, Re[t/(1+kt)]≥x/(1+kx) whenever 1+kx>0). ac<83, S≤4,T≤1, so the √π-normalized common ω factor is <10 in modulus. Substituting these positive upper bounds in §3 bounds EACH normalized integrand by 10^5 (the largest is h_s, <4×10^4). Therefore the full absolute quadrature error is below .0001. For .75≤q≤.98 take d=.05, K=192. Now |sin²θ|,|cos²θ|≤1.003, Re t≥−.00251, Re A_j>.75, |A_j^{-1}|<1.34, Re(t/A_j)≥−.00251/.75, ac<910,S≤50,T≤1, Gaussian factor with normalization <52. The same formulas give M_*<10^9 for each integral, and 2×10^9/(exp(38.4)−1)<.0001. The verifier subtracts/adds .0001 to every integral before testing signs.

Additional implementation validation: arithmetic interval endpoints use elementary IEEE-754 operations with explicit outward padding, including all quadrature sums. Square roots are verified by squaring their outward brackets. exp(−y), y≥0 uses monotone dyadic lookup at step 1/4096 with outward recurrence, anchored by rational 3rd/4th-order alternating Taylor bounds for exp(−1/4096); above 40 use [0,exp(−40)_upper]. Trig nodes use a rational enclosure of π, the alternating sine series to degree 29 and the following term as error. Positive Bessel series stop at k=40, with an added 10^{−39} absolute tail bound: r²/4≤9, successive ratios ≤9/41² at that point and the first omitted positive term is below 10^{−54}. Branch decisions dividing the dyadic domains only pick subdivisions, not mathematical conclusions.

Verified run on the user's Windows (single CPU allocation) of the final script:
 {"result":"PASS strict 5N/4 < D on all compact boxes","tested":175817,"hilbert":1688,"rice":69140,"largeSqueeze":17081,"maxdepth":26}
The numbers of terminal leaves sum to (175817+1)/2; the console emits PASS only when the entire stack is empty. SHA256 of verifier: 7CD58C3629DE1EB904610B0AA0219D46D56BA5E940E4D0921E4C097A06F74D36. To recheck run node verify_squeezed_rank_one_nodal_080.js in this folder. No data dependency, no GPU, no online submission or external messages.

By the separately audited all-background escaping-tail estimate, the strict rank-one derivative exclusion persists in sufficiently small H neighborhoods of any fixed such state with D>0, without truncating its competitors' higher moments; this is not a uniform quantitative neighborhood estimate. It leaves higher-rank compact cores unresolved.