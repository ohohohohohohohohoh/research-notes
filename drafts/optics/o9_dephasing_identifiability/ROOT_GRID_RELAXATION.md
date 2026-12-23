# Offset intervals from four equally spaced reads: what the support SDP does and does not identify

Wenrui Ma · AI-assisted working note. O9 special case; not peer-reviewed and no priority claim. The companion checker uses exact integer fractions, not hardware or experimental data. This note proves an analytic certificate; it does not time a conic solver or establish computational optimality.

## Model and question

After known visibility normalization, suppose the stationary, reset model gives moments \(m_0=1,m_j=F(j\tau)=\int x^j\,d\mu(x)\), \(1\le j\le4\), where \(\mu=b\delta_1+\nu\) is a probability measure, \(0\le b\le1\), and \(\nu\) has **at most two** support points in \(I=[a,r]\), \(0\le a<r<1\). We allow zero weights and coincident nodes. The upper endpoint \(r\) is a known support gap from 1 (for \(x=e^{-\lambda\tau}\), \(r=e^{-h\tau}\)). \(a=0\) gives a **closed modeling limit**; a finite positive rate gives \(x>0\). Each measured \(m_j\) may range over a given closed interval. A known transverse contrast lower bound \(1-b\ge\alpha\) is discussed below. The exact identified set is conditional on these assumptions. If simultaneous calibrated uncertainty boxes cover the true moments with probability \(1-\delta\), the resulting enclosing intervals inherit that coverage. Coverage does not verify the two-mode assumption.

## A classical SDP with a nonclassical pitfall

For \(s_j=m_j-c\), set \(M_2(s)_{ij}=s_{i+j}\), \(0\le i,j\le2\), and \(G(s)_{ij}=(a+r)s_{i+j+1}-s_{i+j+2}-ar\,s_{i+j}\), \(0\le i,j\le1\). In the compact interval model, \(M_2(s)\succeq0,\ G(s)\succeq0\) are necessary and sufficient for the existence of a nonnegative residual measure on \(I\). This is the even-order truncated Hausdorff theorem (Curto & Fialkow, Prop. 3.9 and its proof). It does **not** impose two atoms. If fixed \(m,c\) pass these LMIs, they admit at most two residual atoms **iff** \(\operatorname{rank} M_2(s)\le2\): the forward direction is the atomic Gram factorization. In the other direction the nonzero kernel polynomial of degree at most two must vanish residual-almost-everywhere (its squared integral is zero). The zero-mass case is immediate. Adding a rank bound is not a standard convex SDP.

In particular, for exact physical moments with two distinct mobile nodes \(u,v\) of positive weights, let \(p(x)=(x-u)(x-v)/[(1-u)(1-v)]\). Then \(L_m(p^2)=b\), where \(L_m(x^j)=m_j\). Every residual-positive representation implies \(c\le L_m(p^2)\), hence \(c\le b\). At \(c=b\) the original two-node measure works; for \(c<b\) the residual Hankel becomes the sum of three positive-weight rank-one Grams at distinct nodes \(u,v,1\), hence has rank three. No at-most-two residual measure can give that \(c\). (This rank argument is for two genuine nodes; the variational formula below covers all degeneracies.)

## A strict failure at zero measurement error

Take \(\tau=1\), \(r=3/4\), and \(\mu=(\delta_{1/4}+\delta_{1/2}+\delta_1)/3\). Its moments through degree four are
\[
(1,\;7/12,\;7/16,\;73/192,\;91/256).
\]
The exact two-mode offset is \(1/3\), and the one-unit mobile coherence \(T=(m_1-b)/(1-b)=3/8\).

Write \(d=b-c\). At \(c=b\), \(G_0=\sum_{x=1/4,1/2}\omega_x (1,x)^T(1,x)\), with \(\omega_x=(x-a)(r-x)/3>0\) when \(0\le a<1/4\). Changing \(c\) to \(b-d\) adds \(d(1,1,1)^T(1,1,1)\) to the original Hankel and subtracts \(d(1-a)(1-r)ee^T\) from \(G_0\), \(e=(1,1)^T\). Thus the Hankel accepts every \(d\ge0\), and the interval localizer is positive exactly when
\[
d\le d_{\max}=[(1-a)(1-r)\, e^TG_0^{-1}e]^{-1}.
\]
The two Lagrange weights extrapolating degree one from \(1/4,1/2\) to \(1\) are \((-2,3)\), so \(e^TG_0^{-1}e=4/\omega_{1/4}+9/\omega_{1/2}\). Accounting also for \(c\ge0\) gives \(0\le d\le\min(b,d_{\max})\). This mechanism gives a spurious nonzero interval for every strict-interior two-node configuration with positive weights and \(b>0\).

* Closed support \([0,3/4]\): \(d_{\max}=1/78\). The support-only SDP returns exactly \(c\in[25/78,1/3]\), not a singleton, and thus \(T\in[3/8,41/106]\), a false width \(5/424\). The endpoints are certified without a solver. For the lower one, a residual representing measure has nodes \(0,7/20,3/4\) and weights \(1/42,625/1092,1/12\); for the upper one use the original measure. All moments \(0\) through \(4\) coincide. The displayed lower witness uses \(x=0\), not a finite decay. It is in fact forced on this boundary: the singular localizer confines the residual to the zeros of \(x(3/4-x)(x-7/20)^2\) and all three are needed by rank three.
* Strict finite-rate witness without any zero node: add the known support floor \(a=1/8\), keeping the very same true moments. Now \(d_{\max}=1/105\). A residual with nodes \(1/8,3/8,3/4\), weights \(8/105,8/15,1/15\), and \(c=34/105\) exactly reproduces them. The exact support-only range is now \(c\in[34/105,1/3]\); \(T\) ranges from \(3/8\) to \(109/284\), a false width \(5/568\). This example is also an admissible spurious point when the original analyst merely requires \(0<x\le3/4\). Thus excluding infinite rates does not cure the failure. If the interval is \((0,3/4]\) without a known positive support floor, the example's exact relaxed range is \((25/78,1/3]\): the excluded lower endpoint requires zero, whereas every smaller downward shift \(d<1/78\) is feasible for some \(a>0\) by continuity of \(d_{\max}(a)\) at zero. The whole family of relaxed values between each pair of attained endpoints is feasible by mixing their measures. Only \(b=1/3\) belongs to the two-mode family for these exact moments.

## Sharp endpoint range over boxes and a certified root-grid approximation

Temporarily do not impose the upper bound \(1-\alpha\) on the **physical** \(b\). Define \(K\) as the projection onto \(m\) of the moment box, \(m_0=1\), \(0\le c\le1\), and the two support LMIs above. \(K\) is convex and compact; if it is empty the model is inconsistent with the boxes. Surprisingly, projecting out the unspecified \(c\) loses **no attainable moment vectors** for the model with up to two mobile points. The trouble is in retaining \(c\) and treating it as the physically correct minimum, not in this projection.

Proof: take any representing measure \(\rho\) of such an \(m\) and form \(\gamma=(1-x)\rho\), supported on \(I\). If \(\gamma\) has at most two support points there is nothing to compress. Otherwise its two-point Gaussian rule on \(I\) has positive weights \(g_i\) and nodes \(u_i\in I\), exact through degree three. For a polynomial \(f\) of degree at most four,
\[
L_m(f)= f(1)+\int [(f(x)-f(1))/(1-x)]\,d\gamma
      = b_* f(1)+\sum_i w_i f(u_i),\quad
w_i=g_i/(1-u_i),\quad b_*=1-\sum_i w_i.
\]
Taking \(f=p^2\), \(p(1)=1\), with all mobile nodes roots of \(p\), proves \(b_*=L_m(p^2)\ge0\). Such a polynomial can always be chosen with two factors from \(I\): pad missing roots arbitrarily. If \(\gamma=0\), use weight one at 1. The one-root case uses the exact single-node rule. This is the endpoint Gauss–Radau construction, not a new quadrature method. It also gives the equality
\[
B(m)=\min_{u,v\in I}L_m(p_{uv}^2),\qquad
p_{uv}(x)=\frac{(x-u)(x-v)}{(1-u)(1-v)}.
\]
Indeed, every \(p_{uv}^2\) integrates to at least the endpoint mass \(b_*\), and the root pair of the constructed rule attains equality. Applying the identical argument to **any** at-most-two mobile representation shows its offset equals \(B(m)\). Arbitrary representations have \(c\le B(m)\), with equality attained. Thus \(\max_{m\in K}B(m)\) is one ordinary SDP maximizing the auxiliary \(c\). The lower endpoint is **not** in general the SDP minimizing \(c\).

Since \(B(m)\) is the minimum of continuous linear functions of \(m\) over compact \(I^2\), their coefficients uniformly bounded (\(r<1\)), it is continuous as well as concave. Thus \(B(K)\) is precisely the closed interval \([L,U]\), not just two extreme bounds. A required \(b\le1-\alpha\) can be imposed by intersecting this scalar range with \([0,1-\alpha]\); the intersection may be empty. Do not instead constrain the artificial variable \(c\) and report its minimum. This clipping statement concerns the scalar offset, not the full joint feasible set of two derived quantities.

**Separation-free lower-end root grid.** Cover \(I\) with a finite grid of maximum distance to the closest grid point \(\Delta\). Compute
\[
 L_g=\min_{u,v\text{ on grid}}\ \min_{m\in K}L_m(p_{uv}^2),\qquad
 L_g-\frac{\Delta^2(r-a)^2}{(1-r)^4}\ \le L\le L_g.
\]
Every inner problem is a linear objective over the same small spectrahedral lift. To prove the bound, for each \(m\) choose nearest approximants to each of its two canonical roots (pad a missing root). At a real mobile root, one numerator factor is at most \(\Delta\), the other at most \(r-a\). The denominator is at least \((1-r)^2\) and \(p_{uv}(1)=1\) exactly; the total positive mobile mass is at most one. Squaring and minimizing gives the result with no node-separation assumption. If \(I\) is divided into \(N\) equal subintervals including endpoints, there are \((N+1)(N+2)/2\) unordered root-pair subproblems and \(\Delta=(r-a)/(2N)\). This bound can be numerically conservative when \(r\) is near one. A solver's own objective error must be enclosed or certified separately; the companion code uses a zero-width moment box and **does not test an SDP implementation**.

**Contrast with differenced moments.** Let \(y_j=m_j-m_{j+1}\), \(W=(y_{i+j})_{0\le i,j\le1}\), \(V=(y_{i+j+1})_{0\le i,j\le1}\), \(z=(y_0,y_1)^T\), \(D=W-V\). For a feasible moment vector, the degree-3 Gaussian rule for \((1-x)\rho\) also gives
\[
1-B(m)=z^TD^\dagger z=\max_{\theta\in\mathbb R^2}(2z^T\theta-\theta^TD\theta).
\]
For the canonical atoms, \(D\) is the Gram of \((1,x)\) under \((1-x)^2\nu\). Linear least squares for \(1/(1-x)\) is exact on at most two distinct nodes, and \(z\) is in the range of \(D\); this proves the expression, including the one-node case. The Hausdorff odd-order conditions \(aW\preceq V\preceq rW\) and \(\begin{pmatrix}1&z^T\\ z&D\end{pmatrix}\succeq0\) provide a second convex description of \(K\) for nonempty \(I\). To see sufficiency, on the range of \(W\), diagonalize \(W^{-1/2}VW^{-1/2}\) with spectrum in \(I\) (use pseudoinverses on the range). The spectral measure with test vector \(W^{1/2}e_0\) reproduces \(y_0,\dots,y_3\), because \(Ve_0=We_1\), as follows from the moment Hankel structure. The all-zero case is separate. Near-coincident atoms need not be inverted when the quadratic variational form is used. The root grid above is a different bounded search, indexed by the *mobile roots*, while the variational form uses coefficients of a linear predictor. Both retain the exact envelope, not the incorrect support-only lower endpoint for the artificial mass.

**Finite rates without a known upper rate.** If \(\lambda\) is restricted to be finite rather than permitting the limiting zero node, the interval is \(I=(0,r]\). An exact feasibility interpretation is the nested union over \(a>0\) of the closed-\([a,r]\) two-mode feasible sets: each specific finite two-point model has a positive minimum occupied mobile node. An extremum at \(a=0\) is not automatically attainable. In fact, simply solving the closed-box problem and discarding the endpoint witness need not decide even nonemptiness for a zero-width or boundary-touching box. Use a verified positive \(a\), an actual positive-node witness, or explicitly state closure-only bounds. If the known contrast \(\alpha>0\) excludes the all-endpoint measure, this reasoning is unchanged for the remaining models.

## Sources and scope

1. R. E. Curto & L. A. Fialkow, *An analogue of the Riesz–Haviland theorem for the truncated moment problem*, J. Funct. Anal. 255 (2008), 2709–2731, [Proposition 3.9, p. 2725](https://cs.newpaltz.edu/~fialkowl/files/rhpub.pdf#page=18). The proof states the Hankel and localizer criteria and credits Krein–Nudelman Theorem II.2.3. For general flat extensions and finite-atomic representations see also the authors' [Truncated K-Moment Problems in Several Variables](https://arxiv.org/abs/math/0507067), Theorem 1.1. Flatness is an extra condition; unconstrained PSD feasibility alone is not a proof of a chosen support size.
2. W. Gautschi, *Orthogonal polynomials and quadrature*, ETNA 9 (1999), 65–76, [§2.2 and Theorem 3.2](https://etna.ricam.oeaw.ac.at/vol.9.1999/pp65-76.dir/pp65-76.pdf). This gives the modified-measure orthogonality and endpoint Gauss–Radau rule (reflect the interval for a prescribed right endpoint).
3. [Open Quantum Problems O9](https://openquantumproblems.com/p/O9) asks for matching experimental and computational guarantees for specified models, access and error metrics. These analytic scalar moment results assume a stationary matched dephasing mixture and calibrated visibility; they do not solve O9, show a hardware effect, infer the number of modes from arbitrary measurements, or prove publication novelty.
