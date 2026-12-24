# Why the infinite-upper-density alternative cannot be upgraded just from all-direction tilt bounds

Private addendum to LINEAR_STELLAR_COUNT_IFF_FINITE_INDICATOR_AT_MAXIMUM.md and DENSE_ALL_ANGLE_SUPER_VACUUM_WITH_ARBITRARILY_SLOW_INFINITE_TYPE.md. No stationarity or violation is claimed.

For any nondecreasing \(\omega(R)\uparrow\infty\), there are physical Bargmann entire functions of order exactly one, with
\[
 \liminf_{R\to\infty}\frac{n(R)}R=0,\quad
 \limsup_{R\to\infty}\frac{n(R)}R=\infty,\quad
 n(R)=O(R\omega(R)).
\]
Nevertheless their uniform, all-direction finite-MGF vacuum excess divided by tilt tends to infinity. They also have all oscillator analytic-vector times, no nonzero magnetic remote tangent, and arbitrarily small upper excess beyond linear of the figures described below. This precludes a stronger lower-density assertion *from those particular hypotheses alone*, not from the full signed Euler equation.

Take a sufficiently large radius \(r_1\) and \(\ell(r)=\max(3,\min(\sqrt{\log r},\omega(\sqrt r)))\). Define \(m_j=\lceil r_j\ell(r_j)\rceil\) and \(r_{j+1}=m_j\sqrt{\log(m_j/r_j)}\). These radii escape with consecutive ratios tending to infinity; \(m_{j+1}/m_j\to\infty\) as \(\ell\) is nondecreasing. Form the locally normally convergent product
\[
 H_0(z)=\prod_{j\ge1}\left(1-(z/r_j)^{m_j}\right).
\]
Its stars, with no hidden ones, are exactly the \(m_j\) equally spaced simple zeros on each circle of radius \(r_j\). For large \(j\), \(\sum_{i\le j}m_i\le2m_j\). Therefore \(n(r_j)/r_j\ge\ell(r_j)\to\infty\), whereas \(n(r_{j+1}/2)/(r_{j+1}/2)\le4/\sqrt{\log(m_j/r_j)}\to0\). Uniformly, \(n(R)\le C R\ell(R)\), and in fixed dilates \(n(CR)=O_C(R\omega(R))\) because of the square root within \(\omega\).

The radial envelope \(\Phi(r)=\sum_j m_j\log_+(r/r_j)\) has derivative \(n(r)/r\) off the discrete shell radii, and \(\Phi(r)\le C r\ell(r)\). Globally \(\log|H_0(z)|\le\Phi(|z|)+C\): after subtraction the per-shell upper error is \(\log(1+[\min(r/r_j,r_j/r)]^{m_j})\). For all sufficiently large \(r\) at most one shell lies between \(r/2\) and \(2r\); all others have a summable error bounded by \(2^{-m_j}\). When \(r\) is distance at least one from every shell, the corresponding lower bound \(\log|H_0(z)|\ge\Phi(r)-C\) holds uniformly in angle by the same argument and \(\log(1-t)\ge-2t\) for small \(t\). For a single comparable large shell its relative error is \(O(e^{-c\ell(r_j)})\) since \(|r-r_j|\ge1\); the finitely many earlier radii cause no difficulty at infinity. Every radius-\(4\) disk centered at a sufficiently large point contains such a radius, by a radial shift of at most three.

In fact \(\Phi(r)/r\to\infty\), including immediately before the stellar density drops to zero along its subsequence. At \(r=r_j\) the preceding shell alone contributes \((m_{j-1}/r_j)\log(r_j/r_{j-1})\ge\sqrt{\log(m_{j-1}/r_{j-1})}\to\infty\). This lower bound halves at most on \([r_j,2r_j]\). On \(r/r_j=t\in[2,r_{j+1}/r_j]\), use \((m_j/r_j)\log(t)/t\). This function's minimum is at one of the endpoints, giving a lower bound tending to infinity at both. These prove order one and infinite type.

As the fixed-disk envelope deficit is \(O(1+\ell(r+4))=o(r)\), submean on a unit disk gives a uniform superlinear log lower for the fixed-width Gaussian smoothing of \(|H_0|^2\). Equivalently \((L_e(h)-h^2/4)/h\to+\infty\) in every direction uniformly. The Gaussian upper bound is \(O(h\omega(h))\) for this excess, by splitting at displacement \(h\) as in the companion. Since \(\Phi\) changes by only \(o(r)\) across fixed distances, a recentered limit \(c_j e^{-\bar a_j w}H_0(a_j+w)\to G\ne0\) is impossible: on the radius-four disk displaced inward from a nonvanishing evaluation point by eight, boundedness of the magnetic profiles forces an \(e^{-4|a_j|}\) drop relative to that point, at odds with the fixed-disk lower/upper. The negative-area extension for subquadratic growth in the companion note gives \(O(R\omega(R))\).

The same conclusions hold after adding an arbitrary fixed polynomial \(P\). The fixed-disk lower dominates all polynomial growth, and upper bounds are unchanged. The limsup and liminf counts follow from Rouché on circles a fixed distance off shells, using the uniform lower there (e.g. \(r_j+2\) and \(r_{j+1}/2\)), and Jensen gives the upper bound through fixed dilates. This family is again \(H\)-dense by polynomial density.