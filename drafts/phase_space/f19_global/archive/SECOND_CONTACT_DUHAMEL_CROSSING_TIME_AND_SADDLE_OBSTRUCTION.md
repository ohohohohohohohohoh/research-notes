# Second-contact heat identity and exact crossing-time measure
Private F19 working proof. This gives an exact alternative to a spatial nodal-curvature expansion. It does not prove the first-contact determinant inequality at negative minima.

## 1. Notation and the second caloric source

Let P be any nonzero holomorphic polynomial. Use Δ in its complex argument, T_t=exp(tΔ/2), L=∂_t−Δ_u/2,
$$
 S_{jk,t}=e^{-t\Delta/4}\left[P^{(j)}\overline{P^{(k)}}\right]
         =\sum_{\ell\ge0}\frac{(-t)^\ell}{\ell!}
             P^{(j+\ell)}\overline{P^{(k+\ell)}} .
$$
In particular S=S₀₀,t, $\partial_t S=-S_{11,t}$ and $\partial_t^2S=S_{22,t}$. Define
$$
 h=T_t|P|,\quad J=T_t|S|,\quad V=h^2-J,\quad
 M_{jk}=T_t[\operatorname{sgn}(S)S_{jk,t}],\quad G=M_{11}-|\nabla h|^2.
$$
By the earlier heat identities $LV=G$. Differentiating once more yields the exact second-source equation
$$
 L^2 V=L G =\|D^2 h\|_{\rm F}^2-M_{22}
                   -2T_t[\delta(S)(\partial_t S)^2].               \tag{1}
$$
The last term is a nonnegative measure before its minus sign. Derivation: $L h^2=-|\nabla h|^2$, $L|\nabla h|^2=-\|D^2 h\|_{\rm F}^2$ because h is caloric. Also $LJ=T_t[\partial_t|S|]=-M_{11}$ and $L^2J=T_t[\operatorname{sgn}(S) \partial_t^2S+2\delta(S)(\partial_t S)^2]$.

The delta notation in (1) has an unconditional distributional meaning in time and z, not a claim of a regular spatial nodal curve at every time. For each fixed z, $s\mapsto S_s(z)$ is a real polynomial of finite degree, with nonzero constant term outside the finite zero set of P. Its absolute value has second distributional derivative equal to $\operatorname{sgn}(S)S''$ plus atoms of mass $2|S'(s_i)|$ at its simple real crossing roots $s_i$. Higher-order sign crossings have zero derivative at the root and give no such atoms. A root touching zero from one side also gives none. This follows by ordinary one-dimensional differentiation on sign intervals and the jump of the first derivative of the absolute value. The atom measure is locally finite jointly with z: the number of jumps is at most the degree, and S′ is uniformly bounded on each compact time-space cylinder. On bounded time intervals it has polynomial spatial domination, so Gaussian convolution in u is legitimate. Thus (1) remains valid even at degeneracies where its pointwise fixed-time coarea density is infinite.

## 2. Exact global identity involving finitely many scalar crossing times

Initially $V(0)=0$ and $G(0)=0$ as locally integrable functions/distributions, since away from the zeros of P, $|\nabla|P||^2=|P'|^2$. The Gaussian-smoothed values converge to these limits by local domination; polynomial envelopes allow convolution. The positive caloric Hessian reserve is time-integrable down to zero: the usual heat carré-du-champ identity gives
$$
 \int_0^t T_{t-s}\|D^2 h_s\|_{\rm F}^2\,ds
       = T_t|\nabla |P||^2-|\nabla h_t|^2<\infty .
$$
This follows by differentiating $T_{t-s}|\nabla h_s|^2$ for s>0 and taking the lower limit to zero; the weak gradient of |P| is bounded by a polynomial. This is valid even for simple zeros (whose unsmoothed Hessian alone has a logarithmically divergent local squared integral). The M22 terms are bounded on finite time intervals by polynomial Gaussian moments, and the crossing-time measure is integrable with the same Gaussian envelope. Thus the two initial traces and Duhamel's formula for (1) yield
$$
\begin{aligned}
 V(t,u)
 &= \int_0^t(t-s)\, T_{t-s}\|D^2 h_s\|_{\rm F}^2(u)\,ds \\
 &\ - T_t\!\left[\int_0^t(t-s)\,
                \operatorname{sgn}(S_s)S_{22,s}\,ds
                   +2\sum_{\substack{0<s_i<t\\ S_{s_i}=0,\;\partial_s S_{s_i}\ne0}}
                           (t-s_i)|\partial_s S_{s_i}|
          \right]\!(u).                                             \tag{2}
\end{aligned}
$$
The sum inside the Gaussian convolution is a function of the scalar polynomial in s at a fixed spatial z. Time t0 exactly equal to a crossing causes no ambiguity because its weight t−s_i is then zero. The identity holds for every polynomial, with no restriction on its roots or Wigner critical nodes, and every positive t.

The finite sum records *all* actual temporal sign crossings, not an assumed positive nodal flow. It replaces the moving signed spatial boundary cost by a one-real-variable root polynomial, while retaining the signed lower-degree term M22 and the positive Hessian reserve of the full original polynomial. To prove F19 by this route one must bound the complete second line by the first, or show a suitable proportional deficit allowance near an actual negative spatial minimum. Dropping M22's sign or separately replacing each derivative by its absolute Wigner norm can lose essential cancellation.

For example at points where the relevant polynomial has two positive crossing times, both absolute slopes enter the sum; cancellation in the signed quadratic coefficients alone cannot delete either. The second line can also be recognized pointwise as $|S_t|-|P|^2+t|P'|^2$ by scalar absolute-value Taylor with impulses. Hence (2) is an exact reduction, not an unsolicited new inequality.

## 3. Exact failure of a generic caloric source propagation bound

Take the perfectly physical, fixed polynomial $P(z)=z^2+a$ with a=1/4. In polar coordinates
$$
  S_t(r,\theta)=r^4+(2a\cos2\theta-4t)r^2+a^2+2t^2.
$$
At t*=2a=1/2 the points z=±sqrt(3a) are critical zeros. Direct differentiation gives radial second derivative $8r^2>0$, polar angular second derivative $-8a r^2<0$, cross derivative zero, and $\partial_t S=-4a\ne0$. Thus these are ordinary moving Morse saddles. Along the two neighboring critical points z=±sqrt(2t−a), the critical value is $m(t)=2t(2a-t)$, with nonzero derivative at t*.

On a small neighborhood of either saddle, smooth parametric Morse coordinates give $S_t=m(t)+xy$ up to a nonsingular fixed scaling, with bounded positive coordinate Jacobian. The time derivative stays separated from zero on a sufficiently small neighborhood, uniformly near t*. Gaussian T_t at u=0 has a uniformly positive lower density there. Hence
$$
 T_t[\delta(S_t) (\partial_tS_t)^2](0)\ \gtrsim\
       \log(1/|t-t_*|)
$$
as t→t* through nearby regular levels: integrate delta(m+xy) over a fixed square using y=−m/x and the factor 1/|x|. Other contributions of this measure are nonnegative. The caloric Hessian norm and M22 remain bounded because t is bounded away from zero, P has fixed polynomial growth, and Gaussian derivatives are integrable. Therefore $L G(t,0)\to-\infty$ despite bounded V(t,0), G(t,0), and spatial derivatives of these two functions. The latter boundedness follows from Gaussian differentiation of $T_t|S|$ and $T_t[\operatorname{sgn}S\,S_{11}]$ with bounded-moment polynomial envelopes.

This obstruction survives the previously proposed normalized first-contact margin $W_q=t^{-\alpha} h^{-q}V$ for any fixed finite q,α. Indeed h is positive and smooth near (t*,0). In $L^2W_q$ the coefficient of $L^2V$ is the positive smooth $t^{-\alpha}h^{-q}$; every other product term uses bounded spatial derivatives of V,G and bounded time/spatial derivatives of h and t powers, or G itself. Hence $L^2W_q(t,0)\to-\infty$ while $W_q,LW_q$ remain bounded. No finite generic bound $L(LW_q)\ge-C(1+|W_q|+|LW_q|)$ on such a positive-time neighborhood can follow merely from those two scalar margins. This is a **source-propagation** obstruction in the exact polynomial system, not a counterexample to F19 or to a comparison imposed only at negative minima.

## 4. What the next conditional comparison would need

For a hypothetical negative spatial or space-time minimum of $t^{-\alpha}V/h^q$, the earlier exact signed-2×2 determinant criterion remains a sufficient sharp route. Identity (2) additionally gives a history-based version: bound the true temporal crossing costs plus the signed M22 integrals at that point by the accumulated caloric Hessian reserve (or an admissible proportional slack), using the actual negative-minimum stationarity. The degree-reducing M22 alone is insufficient: even if the original F19 inequality is known for P'', its unsigned bound does not estimate either the parent sign or the crossing velocities. The saddle example rules out the easier unconditional second-source propagation, so a useful proof must retain the first-contact restriction or this full history. No such conditional estimate has been established here.
