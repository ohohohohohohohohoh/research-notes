# Redundancy-two critical Zak synthesis: explicit weighted cutoff and physical spectral conditioning

This audits and improves the proposed two-window Gaussian lattice cutoff. It gives explicit reconstruction for every input with the stated exponential coherent-amplitude moment, including any still-hypothetical actual F19 maximizer. It is NOT a proof of the sharp inequality. The strong-moment scenario in §4 uses the independently audited magnetic-dilation moment result, with its lab-to-physical radius conversion; the old established moment is sufficient for a second explicit version.

## 1. Exact factorized two-window denominator and weighted inverse

Let $L=\sqrt{2\pi}$, $g_0=G=\pi^{-1/4}e^{-x^2/2}$, $g_1=T_{L/2}G$. Use the critical Zak transform with angular variables $\phi=Lx,\theta$ and normalized Haar $dm$ on the $2\pi$ torus. The Zak isometry is $\|f\|_2^2=L\int|Zf|^2dm$. The lattice atoms are $u_{j,mn}=e^{imLQ}T_{nL}g_j$, $j=0,1$ and $(m,n)\in\mathbb Z^2$, coherent of H norm one. Their Zak transforms are $e^{i(m\phi-n\theta)} Zg_j$.

Let $Q(\phi,\theta)=|Zg_0|^2+|Zg_1|^2$ on the real torus. Its exact Fourier denominator factorizes:
\[
 L Q=2 A(\phi)B(\theta),\quad
 A(\phi)=\sum_{k\in\mathbb Z}e^{-2\pi k^2}e^{2ik\phi},
 \qquad B(\theta)=\sum_{n\in\mathbb Z}e^{-\pi n^2/2}e^{in\theta}.    \tag{1}
\]
Indeed the Fourier coefficients of $L|ZG|^2$ are the Gaussian overlap coefficients $(-1)^{mn}e^{-\pi(m^2+n^2)/2}$, by expanding the Zak sum, integrating the angular exponential, and completing the ordinary Gaussian in the remaining integral. The half-cell translation shifts $\phi$ by $\pi$ and kills all odd $m$ upon adding the two windows. For the remaining even $m$, the parity twist is exactly 1. In particular there is no zero denominator: on the real torus each theta factor exceeds $1$ minus the sum of its nonconstant coefficient magnitudes. As a convenient conservative bound, $LQ_{\min}>2(0.99)(0.57)>1$.

Suppose $\nu=|A_f(r)|\,d\mu/(2H)$, $d\mu=dq\,dp/(2\pi)$, and $m_c=E_\nu e^{c|r|}<\infty$. Define $\lambda=c L$ and the submultiplicative absolute-coefficient norm
\[
    \|v\|_{1,\lambda}=\sum_{m,n}|v_{mn}|e^{\lambda\max(|m|,|n|)} .
\]
Let
\[
 r_A(\lambda)=2\sum_{k\ge1}e^{-2\pi k^2+2\lambda k},\qquad
 r_B(\lambda)=2\sum_{n\ge1}e^{-\pi n^2/2+\lambda n}.
\]
When both are below one, the Wiener-algebra Neumann series of each theta factor converges in this weighted coefficient norm, and
\[
 \|\tfrac12(A B)^{-1}\|_{1,\lambda}
          \le \frac{1}{2(1-r_A)(1-r_B)}.                         \tag{2}
\]
Here the periodic functions in (2) stand for their actual Fourier coefficient arrays; the pointwise inverse equals that coefficient convolution by the convergent norm series.

For each coset let $a_j(m,n)=\langle u_{j,mn},f\rangle$ be the raw coherent samples (an alternative Weyl gauge gives the same magnitudes). Then the periodic multiplier in the canonical two-window synthesis
\[
   C_j(\phi,\theta)=\frac{Zf\,\overline{Zg_j}}{Q}
\]
has coefficient array
\[
                c_j=\tfrac12 (A B)^{-1}*a_j.                    \tag{3}
\]
In fact the coefficient array of $Zf\,\overline{Zg_j}$ is $a_j/L$ by the Zak isometry; multiply by $1/Q$ using (1). Equations (1)–(3) prove the identity $f=\sum_{j,m,n}c_j(m,n)u_{j,mn}$ in L2 and, once the coefficient norm bound below is proved, absolutely in H. No complex Zak regularity of f or alignment of its zeros is required.

## 2. Weighted coherent samples: explicit prefactor from a disjoint-ball submean, not a strip supremum

Let $R_b=L/2$ in physical phase space, and let $\delta_j\in\{0,L/2\}$ be the time offset of coset $j$. In each critical coset the balls of radius $R_b$ about the lattice centers have pairwise disjoint interiors. The magnetic analytic submean in a Bargmann disk of radius $R_b/\sqrt2$ gives
\[
 |A_f(r_0)|\le\frac{2 e^{R_b^2/4}}{R_b^2}
             \int_{B(r_0,R_b)} |A_f(r)|\,d\mu(r).
\]
Indeed translate the coherent amplitude back by its analytic Weyl gauge (as in STRICT_TRACE_JET_COMPATIBILITY_AND_ALL_SCHATTEN_COMPRESSION.md); the magnetic-translated analytic modulus differs from the coherent amplitude by at most $e^{R_b^2/4}$ on that disk. The physical disk has $\mu$-mass $R_b^2/2$.

The index weight at the lattice center satisfies
$L\max(|m|,|n|)\le |r_0|+\delta_j\le |r|+R_b+\delta_j$ on its ball. Sum the submeans with that weight, using disjointness *separately for each coset*, to get
\[
 \|a_j\|_{1,\lambda}\le
        \frac{4H m_c}{R_b^2} \exp[R_b^2/4+c(R_b+\delta_j)] .
\]
By (2)–(3) and positive submultiplicativity,
\[
 \sum_j\|c_j\|_{1,\lambda}
 \le \frac{4H m_c e^{\pi/8+cL}}{R_b^2(1-r_A)(1-r_B)}
 =:H\,C_c.                                                     \tag{4}
\]
This is stated with a common outer bound for the two cosets; using their distinct offsets slightly reduces it. For the finite synthesis $f_N$ retaining both cosets on $[-N,N]^2$, the H norm of omitted coherent atoms is at most their l1 coefficient sum, giving
\[
                  H(f-f_N)\le H C_c e^{-cL(N+1)}.              \tag{5}
\]
For the already established $c=1/200,m_c\le25$ one has $\lambda<0.0126$, $r_A<0.004,r_B<0.43$ by Gaussian ratio bounds after the first term. The raw sample norm per coset is below $96H$ and the inverse factor in (2) is below $.9$. Thus one may take
\[
                   C_{1/200}=174
\]
in (5). In particular this explicit exponential cutoff is uniform over all H-normalized actual optimizers, with no stronger localization assumption.

The coefficients also satisfy an especially useful exact **ordinary l2** bound:
\[
 \sum_j\|c_j\|_2^2=\int\frac{|Zf|^2}{Q}\,dm
 \le \frac{\|f\|_2^2}{LQ_{\min}}\le H^2.
                                                                    \tag{6}
\]
Here $LQ_{\min}>1$ from (1). Hence every truncated actual optimizing array has coefficient norm at most one when $H=1$; no critical Gram lower bound is needed for constructing these arrays.

## 3. The redundant finite Gram is ill-conditioned; a physical spectral quotient avoids it

There is no favorable uniform coefficient coercivity for this doubled lattice. Indeed the periodic coefficient pair
$(Zg_1\,\overline{Zg_0},-Zg_0\,\overline{Zg_0})$
is a nonzero exact synthesis syzygy: multiplying its entries by $Zg_0,Zg_1$ and adding gives zero pointwise. Both coefficient arrays have Gaussian Fourier tails, because their Fourier coefficients are $1/L$ times overlaps of the coherent windows with the ordinary critical shifts (one is shifted by half a cell). The l1 tail after square truncation is $O(e^{-c_1 N^2})$ for some explicit $c_1>0$ and a fixed prefactor. The second array's constant coefficient is $-1/L$, so the truncated pair has l2 norm at least $1/L$. The physical H norm of its nonzero finite synthesis is at most the omitted tail, by the exact infinite cancellation. Thus the finite Gram's smallest eigenvalue can be bounded above by $O(e^{-2c_1N^2})$. (Finite distinct coherent atoms are linearly independent; the exact null concerns the infinite redundant system.) The critical estimate of order $N^{-2}$ from FIXED_CRITICAL_LATTICE_CONDITIONED_SPECTRAL_CERTIFICATES.md must **not** be carried over to this redundant coefficient space.

For the actual maximizing arrays (6), we instead use a finite **physical retained subspace**. Let $d=2(2N+1)^2$ and $\mathsf G_N$ the actual $d$ by $d$ coherent Gram. Let $\Pi_\tau$ project the coefficient Hilbert space onto the eigenvectors with eigenvalues at least $\tau>0$, and write $f_N^\tau$ for the corresponding retained synthesis. If $H=1$, (6) gives
\[
 \|f_N-f_N^\tau\|_2\le\sqrt{\tau},\qquad
 \|(I-\Pi_\tau)c\|_2\le1.
\]
All coherent centers of this finite synthesis lie inside the disk of radius $R_c=L\sqrt{(N+1/2)^2+N^2}$. Put $R=R_c+T_0$. Cauchy on the physical disk, using $\int|A_h|^2d\mu=\|h\|_2^2$, and the Gaussian tails of each coherent atom outside it, give
\[
    H(f_N-f_N^\tau)\le
        \frac{R}{2\sqrt2}\sqrt{\tau}+\sqrt d\,e^{-T_0^2/4}.       \tag{7}
\]
For a discard error budget $b_{\rm drop}$, one may take $T_0=2\sqrt{\log(2\sqrt d/b_{\rm drop})}$ and $\tau=2 b_{\rm drop}^2/R^2$ (decrease $\tau$ if desired). Unlike the raw redundant condition number, this retained threshold is only polynomially small in $N$ and the accuracy.

On this retained subspace use physical orthonormal coordinates $u$, with coefficient map $c=V_\tau\Lambda_\tau^{-1/2}u$ (eigenvectors and diagonal retained eigenvalues). Then $\|f_c\|_2=\|u\|_2$, $X\ge2\|u\|_2$ and $\|c\|_2\le\tau^{-1/2}\|u\|_2$. For any fixed grid of the preceding spectral-certificate note, transform each vector and matrix by this coefficient map. Its explicit cell averaging/coherent tails control the grid errors by $\varepsilon_A/\sqrt\tau$ and $\varepsilon_B/\tau$ in physical coordinates (using center radius $R_c$ and the doubled lattice pair radius for the constants). The same auxiliary-probability regularization, rational net and PSD signs test now applies with physical denominator floor 2, not a vanishing irrelevant coefficient floor. For a certified numerical implementation, choose retained spectral intervals with a strict threshold margin (one may lower $\tau$ slightly to avoid an eigenvalue exactly at the cutoff); approximate the resulting finite subspace and Gram with certified errors and an explicit physical lower bound, before any PSD claim. No unverified tiny Gram eigenvalue is being inverted.

By bilinear continuity, if the combined H error in (5) and (7) is at most $b\le.1$ and a hypothetical actual maximizer has $H=1$, then the true ratio is at most the retained finite-space supremum plus $6b$ (using the existing global bound $S<1.119172014$ and $\|W(f)-W(g)\|_1\le\sqrt2(H(f)+H(g))H(f-g)$). More explicitly,
\[
 S\le (1+b)^2 S^\tau_N+\sqrt2(2+b)b\le S^\tau_N+6b .
\]
This is a controlled physical quotient reduction for sharp upper certification to any positive tolerance. To conclude exact 1 would still require $S^\tau_N$ certificates arbitrarily close to one.

## 4. Size estimates and the audited stronger moment

Even (5)'s improved constants do not automatically make finite PSD certification practical. For a desired upper gap $10^{-3}$, take total H error budget $10^{-3}/12$ split equally between reconstruction and discard. With the already proved $c=.005,m_c\le25$ and $C_c\le174$, the exponential reconstruction condition needs approximately $N=1220$ (choose greater if rounding), so $d\approx1.2\times10^7$. Gram row sums for the union lattice satisfy
\[
 \|\mathsf G_N\|_{\rm op}\le
       \Big(\sum_k e^{-\pi k^2/8}\Big)\Big(\sum_n e^{-\pi n^2/2}\Big)<5
\]
by absolute coherent Gaussian overlaps. Since the trace is $d$, the retained dimension is at least $d(1-\tau)/5$, here over two million; even a dense retained Hermitian complex array is far beyond this workstation's RAM. The exact sign choices and probability net are additional, combinatorial burdens.

**Independently audited stronger moment.** The separate proof EXPLICIT_MAGNETIC_TAIL_UPGRADE_AND_REDUNDANCY_TWO_EXPONENTIAL_CUTOFF.md gives the effective directional lab-Bargmann rate .3 and, by a 16-direction cover, the radial LAB rate .29. Physical coherent radius is $\sqrt2$ times lab radius, so the correct physical rate in the present notation is
\[
 c=.29/\sqrt2,\qquad m_c\le16000e^{107}.
\]
Independent audit: normalization of the magnetic tilt gives $\delta(1+s)/s^2=2\epsilon R=t$; the core cutoff $|w|<354$ gives $e^{107}$; the square-completed tail maximum $.0256e^{-3.1}<.0012$ gives phase bound $1-(2/3)(2.004)(.0268)=.9641952>.964$. The existing marker law applies to the actual normalized physical tilted state (not only synthesized outer slices): at $q=.99$, its cutoff probability is $.0511731<.0513$, second-derivative coefficient $1263.11<1265$, and real-cross upper $.961534<.962$. Euler and $S\ge1$ contradict these two bounds. Thus the stronger moment is available under the independently established optimizer assumptions.

At the corrected $c=.29/\sqrt2$ one has $\lambda=.29\sqrt{\pi}\approx.5140116$, $r_A<.011,r_B<.71$, again checked by first terms and geometric bounds. The inverse norm factor (2) is below 1.75 and the sample bound per coset below $6.4H m_c$. Thus $C_c\le23m_c<e^{120}$. The rigorous explicit reconstruction bound is now
\[
 H(f-f_N)\le\exp[120-.29\sqrt{\pi}(N+1)].
\]
Taking $N=253$ suffices for reconstruction error at most $10^{-3}/24$, with the uniform coefficient bound (6) unchanged. Then $d=2\cdot507^2=514098$, $R_c\approx899$, $R=R_c+8.4\approx907$, and $\tau\approx4.2\cdot10^{-15}$ suffice for the separate discard allowance by (7). The retained dimension lower bound exceeds 102819: a single dense complex128 matrix would require about 169 GB before eigensolver/workspace/certificate arrays. Even a more carefully structured representation would still face the uniform sign/probability conditions. This markedly improves the cutoff, while the exact rank-sensitive positivity condition remains unresolved.

*Revision note: the strong radial rate is .29 in Bargmann (lab) coordinates, not physical quadrature coordinates. All displayed improved cutoff and size estimates here use the corrected division by $\sqrt2$; the old physical-rate .005 theorem was unaffected.*

A structured FFT/sparse physical-space argument could avoid forming such matrices, but this would require a new proof handling *all* sign and amplitude-weight tests, not just evaluating one state. Neither the explicit frame synthesis nor the physical spectral cutoff establishes the exact sharp constant by itself.
