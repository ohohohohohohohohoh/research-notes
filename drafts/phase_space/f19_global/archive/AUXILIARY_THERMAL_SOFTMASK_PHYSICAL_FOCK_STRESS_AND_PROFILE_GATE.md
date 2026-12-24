# Independent physical stress test of conditional thermal and soft-mask chi-square conjectures

Private F19 research note (24 Dec 2026). The targets tested are the **auxiliary** inequalities
\(E_f\le2M\) and \(I\le M/3+(T-M)/4\) from PHYSICAL_CONDITIONAL_THERMAL_RATIO_AND_FRACTIONAL_ROOT_OBSTRUCTION.md and SOFT_COMMON_MASK_CONDITIONAL_CHISQUARE_AND_GAUSSIAN_PROFILE_GATE.md. No violation was found. This does not prove either conjecture or the original F19 sharp endpoint. New exact separated-profile obstruction below.

## 1. Independent exact integrands for genuine Fock states

Take a normalized finite Fock vector \(c=(c_0,\ldots,c_d)\). Its holomorphic Bargmann F gives \(a(z)=e^{-|z|^2/2}|F(z)|\), \(H=\frac12\int a\,d\mu\), \(T=H^2\), \(d\mu=d^2z/\pi\). The true Wigner in the coherent chart (with z conjugated if the opposite coherent label convention is used consistently) is
\[
 w(z)=e^{-2|z|^2}\sum_{n,m}c_n\bar c_m\,\mathcal L_{nm}(z),\quad
 \mathcal L_{nm}=(-1)^m\sqrt{m!/n!}(2z)^{n-m}L_m^{(n-m)}(4|z|^2)
 \quad(n\ge m),
\]
and conjugate-transpose for n<m. Then \(K=a*a(2z)\) with convolution relative to dμ, \(I=\int w^2/K\,d\mu\). The computational grid is centered Cartesian; discrete ordinary convolution at even output labels samples 2z. Wigner uses the exact analytic Laguerre fields, not a noisy reconstructed Hilbert trajectory. The M, W trace, W purity, K mass checks in JSON verify quadrature normalizations. \(K\le10^{-12}\) nodes were omitted (not rigorous tail control); recorded omitted \(\int |w|\) was tiny. Since |w|≤K analytically, the true integrand on such nodes is bounded by |w|, but numerical K near machine roundoff does not give exact interval certification. No candidate requiring a strict violation certificate emerged.

For the independent thermal functional, balanced splitter coefficients are
\[
 B_{j,k}=\sum_{n+m=j+k}
 c_n c_m 2^{-(n+m)/2}\sqrt{j!k!/(n!m!)}
 \sum_v(-1)^v{n\choose k-v}{m\choose v}.
\]
The inner sum was computed in exact integer arithmetic; normalization uses ordinary log-factorials. Odd relative coefficients vanish. For coherent outcome s, \(\beta_k(s)=\sum_j B_{j,k}s^j/\sqrt{j!}\). Exact integrand
\[
 E_f=\int e^{-|s|^2/2}\frac{\sum_k2^{-k}|\beta_k(s)|^2}
 {\sqrt{\sum_k|\beta_k(s)|^2}}d\mu(s).
\]
Gauss-Laguerre in \(|s|^2/2\) and uniform angular nodes evaluate this directly, independent of any approximate p*p FFT or division by tiny convolution tails. The splitter output has \(\sum|B_{jk}|^2=1\) verified for every initial scan. For number n=1, direct ordinary radial integrand is \(e^{-t/2}(t^2/4+1/8)/\sqrt{t^2/4+1/2}\).

## 2. Frozen numerical results and scope

Saved source files auxiliary_thermal_softmask_fock_scan.py and auxiliary_thermal_softmask_optimization.py, and result JSON AUXILIARY_THERMAL_SOFTMASK_FOCK_SCAN.json and AUXILIARY_THERMAL_SOFTMASK_OPTIMIZATION.json. The initial scan uses 75 physical cases: number states n=1..10,16,24,40; |0>+t|n>, n=1,2,3,5,8,12,20, amplitudes .18,.5,1.3,3; |n>+t|n+3>, n=1,2,4,8,16,32, amplitudes .4,1,2.5; dense cubic, multiharmonic and random complex Fock coefficients with d=4,8,12,20. All normed to one. No unphysical fractional roots or independently chosen fake p densities. Initial 64 radial ×96 angular E, h=.115 I. Largest E≈1.99973715 at near-coherent |0>+.18|1> (T≈1.000526636). Among cases with T>1.02 largest c=(I−M/3)/(T−M)≈.1633743 at |3>.

Then eight analytic-gradient refinements independently target the auxiliaries, d=4,6,8,10, all complex Fock coefficients free except c1=0 (coherent displacement gauge sufficient to include all peak-centered finite polynomials, but not a density claim at fixed degree). For E maximize \((E-2M)/(M-|c_0|²+.0001M)\) (trivial vacuum guard in code); for I maximize \((I-M/3)/(T-M+.002M)\). Both homogeneous contrasts only to make nontrivial search stable. Actual unregularized metrics re-evaluated. L-BFGS up to 100 iterations, no claim global maximization. E derivative wrt β is exactly weight×β(2·2^-k/sqrt m2−e/m2^(3/2)), with beam-splitter product pullback. I derivative uses frozen soft mask \(s=w/K\), \(\delta I=\int(2s\,\delta w-s²\delta K)\); pullback of the even-sampled positive convolution is ordinary convolution with reversed amplitude (upsample s² on the full sum-index grid). All eight exact directional check errors <3e−10 on the computational grids. Single thread, no GPU.

Independent final E quadrature112 radial ×192 angular, I grid h=.0575 give:

| Goal | d | E/M | c chi-square | T/M |
|---|---:|---:|---:|---:|
| E |4|1.9003970096|.1441545473|1.6569246968|
| E |6|1.9280762197|.1492766966|1.5283319069|
| E |8|1.9371621585|.1454686294|1.3663128544|
| E |10|1.9499460831|.1278276780|1.2063166605|
| I |4|1.8458975305|.1628324332|1.9030584801|
| I |6|1.7601592445|.1639529413|2.0802363285|
| I |8|1.7524685381|.1642543546|1.9725368233|
| I |10|1.7471147453|.1655259889|2.0216492520|

The strongest c was still far below .22 and .25; the highest E in nontrivial refined cases is below 2 by >.050. No near-threshold candidate means interval-tail certification is unwarranted. Actual parameters and grid checks are retained, not merely the maxima. These are exploratory data only, not uniform inequalities. High-photon scans and bounded-degree optimization do not exclude general states.

## 3. Exact large-separation E obstruction for fixed non-Gaussian profiles

There is a new rigorously controlled construction restriction instead of further dense coefficient searches. Fix finitely many nonzero finite-H pure profiles g_i with coherent modulus bounded by \(a_i(z)\le C_i e^{-c_i|z|²}\), \(c_i>0\). This includes arbitrary finite Fock polynomials or squeezed Fock polynomials with all fixed complex parameters. Translate them by b_i with pairwise separations→∞, arbitrary fixed complex amplitudes absorbed into g_i. Let f_B be their physical pure superposition. Then
\[
 \boxed{\limsup_{B\to\infty} E_{f_B}\le\sum_i E_{g_i}.}\tag{1}
\]
Thus whenever all profiles obey E_i≤2M_i and at least one has a strict deficit, widely separated superpositions of these profiles cannot generate a violation. This is for the thermal conjecture, and does not assume Wigner cross-function phase averaging or collision-free midpoints.

Proof: displacement shifts the coherent modulus by b_i and only changes its phase. Write g_i's shifted moduli \(a_{i,B}\), \(a_B=|A_{f_B}|\), and \(\tilde a_B=(\sum_i a_{i,B}²)^{1/2}\). At any z select an index j with largest a_j. Both \(||\sum A_i|-a_j|\) and \(|\sqrt{\sum a_i²}-a_j|\) are ≤\(\sum_{i\ne j}a_i\), so
\[
 |a_B-\tilde a_B|\le 2\sum_{i<j}\min(a_{i,B},a_{j,B}).
\]
With common sufficiently small c>0 and C, each min is ≤\(C\exp(-c|b_i-b_j|²/4)\exp(-c|z-(b_i+b_j)/2|²)\), by min≤geometric mean. Hence difference has a sum of vanishing prefactors times fixed-width translated Gaussian envelopes. Both a_B and tilde a_B are bounded by Σ a_i.

For any nonnegative amplitude a put \(R_a(s,w)=a((s+w)/\sqrt2)a((s-w)/\sqrt2)\) and \(\mathcal L(r)=2\langle r,e^{-|w|²}r\rangle/\|r\|_2\) on conditional L²(dμ(w)), zero at zero. This functional is globally Lipschitz, \(|\mathcal L(r)-\mathcal L(t)|\le6\|r-t\|_2\): compare larger norm denominator first, using operator norm≤1 and two quadratic terms; coefficient 2 included. The exact thermal ratio is \(\int \mathcal L(R_a(s,\cdot))d\mu(s)\). Product differences are bounded by the vanishing Gaussian envelopes above times sums of the fixed shifted envelopes. For each Gaussian pair
\(\exp[-c|u-u_0|²-c|v-v_0|²]\), the orthogonal splitter maps that product to \(\exp[-c|s-s_0|²-c|w-w_0|²]\), so its integrated conditional L² norm is independent of shifts and finite. Consequently \(E(a_B)-E(\tilde a_B)=o(1)\). This avoids relying on mere p-L1 continuity, which does not directly control the square-root conditional denominator.

Now \(\tilde a_B²=\sum_i p_i\), hence \(q(s)=\sum_{i,j}q_{ij}(s)\), \(e(s)=\sum_{i,j} e_{ij}(s)\) for positive shifted squared-amplitude products, with \(e_{ij}=2\int e^{-|w|²}p_i(u)p_j(v)d\mu(w)\). Diagonal contributions obey pointwise \(e_{ii}/\sqrt{q}\le e_{ii}/\sqrt{q_{ii}}\), whose s-integral is E_i by displacement covariance. Cross contributions obey \(e_{ij}/\sqrt q\le e_{ij}/\sqrt{q_{ij}}\le\sqrt{2e_{ij}}\), because \(e_{ij}\le2q_{ij}\). Their integrals tend to zero: after orthogonal splitting the product is bounded by a fixed Gaussian in s times a Gaussian in w centered at \((b_i-b_j)/\sqrt2\). Integration against \(e^{-|w|²}\) costs \(\exp[-c'|b_i-b_j|²]\) by elementary completion of square, then the square root and s-integral are finite with vanishing prefactor. This proves (1). Norm convergence \(M(f_B)\to\sum_iM_i\) follows from ordinary displacement weak convergence (or fixed Gaussian/Fock overlap bounds). Strict deficit therefore remains eventually strict. No reliance on Gaussian shapes for the profiles themselves, only their fixed Gaussian envelope, nor on distinct pair midpoints. The conclusion leaves overlapping non-Gaussian superpositions and sequences with varying profiles unresolved. No globally sharper F19 constant claimed.
