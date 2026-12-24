# Complete Gram row tests: dual involution and the conditional null-row projection

Private F19 mathematical addendum; not an endpoint result. Uses the independently checked parity-corrected row identity and ordinary polynomial pair matrix in UNIT_SIGN_ADAPTIVE_ROW_AND_POLE_FREE_POLYNOMIAL_GRAM.md.

Normalize $H(f)=1$ and use the same conjugated coherent displacement labels. Put $\chi=(1/2)\int e^{i\arg A_f(u)}D(u)|0\rangle\,d\mu(u)$ weakly, so the actual Euler equation is $A_\sigma f=S\chi$. For general finite-H window $m$ and state $g$, the ratio $p_{g,m}(u)=\langle D(u)m,g\rangle/A_f(u)$ has the exact row action
$$
 (\mathcal K p_{g,m})(v)=e^{-i\arg A_f(v)}\langle D(v)\Pi m,A_\sigma g\rangle .
$$
Here $\Pi$ denotes ordinary parity, and the signed form interpretation is used when necessary. If the ratio is in L2 of the weight, the pointwise unit row norm gives the exact upper on this functional. The formula follows for general finite-H windows by the same fixed-midpoint reflection, using synthesis and integrability of both-window STFT; no assumption of bounded Weyl operator on all Hilbert vectors is required.

A tempting approach to use the complete Gram is to freely vary $g$ while choosing $m_v=\Pi D(v)^* f$, so the target of the signed row is exactly $f$ and therefore known by Euler. This is in fact just the earlier adaptive f-window comparison in a dual notation. To see this put $m'=\Pi D(v)^*g$. Weyl covariance and parity give, in modulus for every u,
$$
 |\langle D(u)m_v,g\rangle|
 =|\langle D(u)\Pi f,D(v)^*g\rangle|
 =|\langle D(-u)f,m'\rangle|
 =|\langle D(u)m',f\rangle|.
$$
Thus the weighted denominator is *exactly* $B_f[m']=\int|\langle D(u)m',f\rangle|^2/|A_f(u)|\,d\mu(u)/2$. Also $\langle\chi,g\rangle=\langle\chi,D(v)\Pi m'\rangle$. Applying the unit row cap recovers the parity-corrected adaptive inverse-form test, with neither a larger domain nor a stronger constant. One cannot repair its true-sign one-photon stationary countermodel simply by interchanging the unknown state and the adaptive window.

**A genuinely independent possible enhancement needs distinct known signed rows.** For each fixed v the kernel row is a unit vector in $L^2(\nu)$ (complex conjugate orientation immaterial). In the strict zero-trace branch $X=N-SD=0$, the previously established fractional null-row results give $M_\sigma(h,af)=0$ for a specified class of admissible actual wavefunctions h. Do not assume this for arbitrary h unless a separate density or full signed null theorem applies. Let
$$
 {\cal N}_v = \overline{\operatorname{span}}\left\{
     p_{h,\Pi D(v)^*af}:\ h\text{ in the established signed-null test domain and the ratio in }L^2(\nu)
                             \right\}.
$$
By the exact row identity and continuity, the unit row annihilates this subspace. Therefore
$$
     S^2|\ell_f(g)|^2\le
        \operatorname{dist}_{L^2(\nu)}(p_{g,\Pi D(v)^*f},{\cal N}_v)^2
$$
whenever the left test is admitted, where $\ell_f(g)=\langle\chi,g\rangle$. One can use a finite basis of null tests and its exact weighted Gram inverse to compute the right side before the closure. This is stronger than the original one-window upper if actual null spans correlate with the f-window test. No assertion of a dense null space or a sufficiently small distance has been proved. The projection uses first-order Euler and additional null-row information available only in the zero-trace branch; it is not an inequality across all actual maxima. It distinguishes a real nonlocal extension of the complete Gram from merely reparameterizing the previously disproved simple lower-bound strategy.
