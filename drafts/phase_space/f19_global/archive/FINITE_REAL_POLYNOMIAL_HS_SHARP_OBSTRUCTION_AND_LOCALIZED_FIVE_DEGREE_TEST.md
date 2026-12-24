# Finite real-polynomial HS witnesses: sharp all-state obstruction and a finite localized degree-five example

These are genuine pure-state, actual-sign countermodels to a proposed *finite-polynomial necessary lower bound*, NOT counterexamples to F19. The full HS norm of the signed kernel remains one. The finite-degree compressions can be far smaller than the vacuum calibration even when the physical ratio is near one. The second example meets both previously established optimizer numerical localization caps. It does not obey the full ambient Euler/Hessian hypotheses. The correct next use of polynomial compressions must retain those hypotheses, not assume a universal finite-degree lower bound merely from positivity of the Husimi measure and the signed-window algebra.

## 1. Exact sharp infimum for every fixed polynomial degree

In natural coherent coordinates z, set \(\gamma_2=d^2z\,e^{-|z|^2/2}/(2\pi)\) and \(\nu=|F|\gamma_2/H\), \(R=J/H^2\). Use the actual unit-modulus signed magnetic kernel K from EXACT_ALTERNATING_LANDAU_WINDOW_SIGNED_KERNEL.md. Let \(E_d\) be the span in \(L^2(\nu)\) of all polynomials in the two real coordinates of total degree ≤d, and \(K_d\) its orthogonal compression. We have trivially \(\|K_d\|_{\rm HS}^2\ge |K[1,1]|^2=R^2/4\). In fact
\[
\boxed{\inf_{\text{physical pure }f\ne0}\frac{\|K_d\|_{\rm HS}^2}{R(f)^2}=\frac14}
\]
for every frozen finite d, even with the actual mask \(\sigma=\operatorname{sign}W_f\).

Choose positive t_i=3^i for i=1,...,N, and coherent labels \(a_i=t_i+i t_i^{d+1}\) (here the second i denotes the imaginary unit). Take \(N>d(d+1)\), and normalized H component weights \(p_i=1/N\). The real parts ensure distinct unordered midpoint sums, including diagonals, by base-three arithmetic. The site evaluations are unisolvent on total-degree≤d real polynomials: restrict a polynomial to the curve t↦(t,t^(d+1)); its monomials have distinct powers \(a+(d+1)b\) of degree at most \(d(d+1)\), so N distinct zeros force all coefficients zero. For a scaling parameter L→∞, form \(f_L=\sum_i p_i|L a_i\rangle\). All finite states are legitimate, and H→1 by separated amplitude Gaussian envelopes.

The actual amplitude measure converges in translated local coordinates to the mixture of fixed unit Gaussian packets: near site i write \(u=L a_i+x\) with local x distributed as \(\gamma_2\), and similarly \(v=L a_j+y\). This follows by Gaussian overlap bounds on compact local windows and Gaussian domination of moment tails. All moments of the scaled coordinates u/L converge to the discrete site law. Consequently the Gram of real-polynomial monomials in u/L converges to a positive definite matrix (unisolvence just proved).

The sign-kernel local weak limit must retain the magnetic phase. At the ith packet the coherent phase is asymptotic to \(\exp(i\Im(\overline{L a_i}x))\); combine it with the v phase and the magnetic factor. The exact phase decomposes into
\[
\theta_{ij,L}(x,y)+\Im(\bar x y),\qquad
\theta_{ij,L}=\Im(\overline{L a_i} L a_j)+\Im(\overline{L(a_i-a_j)}(x+y)).
\]
In the phase-space lab symbol at the midpoint this \(\theta_{ij,L}\) is exactly the Wigner cross fringe phase of the unique unordered coherent pair (i,j). Other pair envelopes are exponentially small on fixed local compact windows because their midpoints differ. If i=j, the diagonal is positive. If i≠j, the mask differs from \(\operatorname{sign}\cos\theta\) only on sets where this cosine is exponentially small; their local integrals tend to zero by bounded periodic measure estimates, and the full tails are Gaussian dominated. Rapid carrier averaging via the periodic bounded function \(\operatorname{sign}(\cos\theta)e^{i\theta}\) gives the mean \(2/\pi\), uniformly in the constant phase offset. This averaging follows from finite Fourier approximation in L1 on the circle plus the Riemann–Lebesgue lemma, or directly against the smooth Gaussian test. Thus the weak local kernel is
\[
c_{ij}e^{i\Im(\bar x y)},\qquad c_{ii}=1,\quad c_{ij}=c=2/\pi\ (i\ne j).
\]
Both scaled real coordinates in fixed-degree polynomial tests lose their local fluctuations as L→∞; tests depend only on a_i,a_j. Integrating the remaining independent standard planar Gaussian x,y gives \(E e^{i\Im(\bar x y)}=1/2\). Therefore every polynomial matrix entry converges to that of the effective discrete kernel \(C_{ij}=c_{ij}/2\) on the uniform N-site probability. Since the Gram limit is strictly positive, the normalized compression matrix converges as well.

The full discrete HS norm squared is \(\frac14[c^2+(1-c^2)/N]\). The actual separated Wigner norm divided by H² tends to \(c+(1-c)/N<1\) (diagonal mass sum 1/N and real cross averaging factor 2/π), also obtained directly by the constant pair entry. Therefore
\[
\limsup_{L\to\infty}\frac{\|K_d\|_{\rm HS}^2}{R(f_L)^2}
\le\frac{c^2+(1-c^2)/N}{4[c+(1-c)/N]^2}.
\]
Let N grow at each fixed d. The right side tends to 1/4, proving the asserted infimum. These are actual pure states and actual Wigner sign masks. This sequence does not meet the uniform optimizer variance bound, and not its Euler conditions; it is a precise obstruction to a universal fixed-degree HS lower bound, not a reason to discard the all-degree method at an actual extremizer.

## 2. Vacuum calibration (exact rational)

For the vacuum, \(K(x+iy,u+iv)=e^{i(xv-yu)}\) on independent standard real Gaussian coordinates. Let \(\operatorname{He}_n/\sqrt{n!}\) be normalized probabilists' Hermites. The 1D cross matrix follows from the generating integral
\[
E e^{tX-t^2/2+sY-s^2/2+iXY}
=2^{-1/2}\exp[-(t^2+s^2)/4+i ts/2].
\]
Thus \(m_{nm}=\sqrt{n!m!}/\sqrt2\ [t^n s^m]\exp[-(t^2+s^2)/4+i ts/2]\). The 2D matrix on Hermites indexed by (i,j),(k,l) is \(m_{i l}\overline{m_{j k}}\). Squaring and summing over i+j,k+l≤d gives exact values for d=0,...,12:
\[
1/4,\ 3/8,\ 17/32,\ 43/64,\ 395/512,\ 861/1024,\ 3649/4096,\
7587/8192,\ 124535/131072,\ 253321/262144,\ 1024855/1048576,\
2065373/2097152,\ 16607047/16777216.
\]
For example d=5 already has 0.8408203 of the full HS mass, but §1 shows that this number is not a universal coefficient relative to R² at arbitrary pure states. Each finite vacuum compression is strictly less than one; degree truncation misses real nonanalytic kernel mass even at the equality state.

## 3. Fixed finite coherent satellite construction within both optimizer localization caps

Let \(\epsilon=10^{-4}\), \(L=500\). Let \(s_i\), \(w_i>0\), i=1,...,6, be the nodes and probability weights of the six-point Gauss–Legendre quadrature on [-1,1]. Nodes are the roots of \(P_6(s)=(231 s^6-315s^4+105s^2-5)/16\), with positive roots in (.238,.239),(.661,.662),(.932,.933) by rational sign tests and degree count. Exactness through degree11 follows by dividing any polynomial by P6, using degree≤5 orthogonality and Lagrange weights of remainder; positivity of weights follows by applying this exactness to squares of the Lagrange cardinal polynomials. In particular the tensor quadrature sums squares of degree≤5 polynomials exactly to the uniform square L2 probability norm.

Take the finite pure vector
\[
f=(1-\epsilon)|0\rangle+\epsilon\sum_{i,j=1}^6 w_iw_j |L(s_i+i s_j)\rangle,
\]
where again the second i in a complex label means imaginary unit. We retain this H-mass-normalization (Hilbert-normalization changes neither ratio nor score law). The 36 satellites are separated from each other by >135 in natural coherent coordinates, and from origin by >168. Their radii are <660.

Let \(\mu=(1-\epsilon)\gamma_2+\epsilon\sum w_iw_j\gamma_{2,\,L(s_i+i s_j)}\) be the ordinary Gaussian amplitude envelope mixture. Triangle and overlap estimates give H=1+o_\mathrm{tiny}(1) and actual \(\nu\) differs from μ by negligible weighted variation. The following explicit margin suffices:
\[
\sup_{\|P\|_{\mathrm{unif}}\le1,\deg P\le5}\int|P(z/L)|^2\,|d\nu-d\mu|<10^{-30},\qquad \|\nu-\mu\|_{\rm TV}<10^{-30}.
\]
For verification: pairwise minimum of two amplitudes is bounded by tails beyond radius≥67.5 about either center, whose Gaussian probabilities are below exp(-2278). The absolute amplitude deficit of a sum is at most twice the sum of pairwise minima. There are fewer than 700 pairs. The normalized Legendre tensor polynomial coefficient sums are bounded (see below), giving pointwise square bound \(21\cdot64^2(1+|z|/L)^{10}\) for the unit square-L² polynomial. Cauchy–Schwarz against the tail probabilities pays its polynomial twentieth moment under a translated Gaussian; since center radius/L<1.32 and L=500, even a 10^20 moment factor leaves exponentially overwhelming margin. Normalization by H is equally negligible. The same argument controls all degree≤10 moments used below.

Actual physical score mean is negligible by symmetry and mixture error. The natural centered amplitude variance is \(u=2+\epsilon L^2(2/3)\) up to negligible error, because uniform square quadrature has second-moment trace 2/3. Thus \(D/T=u-2<17<1050\). Physical radius of any satellite center is below 933, so the physical centered moment \(E_\nu e^{|r|/200}<2\), using the pointwise amplitude mixture upper bound and the folded normal fluctuation estimate \(E e^{\sqrt2|Z|/200}<1.05\) for Z∼γ2. These are strict margins under both previously established numerical localization caps.

The actual R is subcritical but very close to one: \(0.99979<R<1\). Lower bound follows from \(J\ge \|f\|^2>(1-\epsilon)^2-10^{-20}\), since all coherent overlaps are exponentially tiny. For upper bound, each coherent vacuum-to-satellite cross is a displaced Gaussian envelope of L1 norm one times a cosine of frequency corresponding to separation≥168. Its real cross L1 norm is <.7 (Gaussian Fourier expansion of |cos|, constant term \(2/\pi<.637\) and exponentially small remainder). Triangle inequality on pure Wigner components gives \(J\le(1-\epsilon)^2+\epsilon^2+1.4(1-\epsilon)\epsilon<1-.59\epsilon\). Divide by H², which differs from one by less than 10^-30. No F19 inequality is used in verifying this subcritical ratio.

## 4. Rigorous bound on the actual degree-five HS compression of this single state

Let the polynomial test space be total degree≤5, dimension21, with actual \(\nu\) norm. Express p(z)=P(z/L) in rescaled coordinates \(P(x,y)\). Let \(L_i=\sqrt{2i+1}P_i\) be normalized Legendre polynomials for the uniform interval probability. Tensor \(L_i(x)L_j(y),\ i+j≤5\), is an orthonormal uniform-square basis. The absolute sum of ordinary monomial coefficients of each basis vector is <64 (check \(P_0=1,P_1=x,P_2=(3x²-1)/2,P_3=(5x³-3x)/2,P_4=(35x⁴-30x²+3)/8,P_5=(63x⁵-70x³+15x)/8\), with the normalization factors). Thus on this finite space \(\|\Delta\|_\mathrm{op}<6000\) by the HS bound on the degree-two derivative columns (each coefficient absolute sum multiplied by ≤20). Under a satellite Gaussian fluctuation, Jensen gives
\[
\|p\|_{\mu_{\rm sat}}^2
=E_{a,Z}|P(a+Z/L)|^2
\ge E_a |e^{\Delta/(2L^2)}P(a)|^2
=\|e^{\Delta/(2L^2)}P\|_{\mathrm{unif}}^2
>.96\|P\|_{\mathrm{unif}}^2 .
\]
Indeed the operator differs from I by at most \(e^{6000/(2L^2)}-1<.013\); quadrature is exact for the squared polynomial. Combined with the true Gram deviation above, \(\|P\|_{\mathrm{unif}}\le (0.95\epsilon)^{-1/2}\|p\|_\nu\), and the restriction \(R_0:p\mapsto p\) into core \(L^2(\gamma_2)\) has operator norm at most \((1-\epsilon)^{-1/2}<1.0001\). The identity inclusion \(J_0\) of the polynomial space into \(L^2(\mu)\) has norm \(<1+10^{-20}\).

The high-order Taylor restriction to the core has tiny HS norm: let \(U:P\mapsto P(z/L)-P(0)-(\nabla P)(0)\cdot z/L\). In the normalized tensor basis, expanding the five explicit Legendre polynomials and using Gaussian moments \(E X^{2k}=(2k-1)!!,\ E X^{2k+1}=0\), gives the exact rational
\[
\|U\|_{\rm HS}^2=\frac{52148276365686489813}{3125000000000000000000000000}
<1.8\cdot10^{-8}.
\]
(The square root is approximately 0.00012918.) This rational value is reproducible from the displayed polynomials and finite Gaussian moments; no quadrature approximation is needed. Thus decomposing \(R_0=L_0+H_0\) by the orthogonal total-degree≤1 Gaussian subspace, its high component has \(\|H_0\|_{\rm HS}\le \|U\|_{\rm HS}(0.95\epsilon)^{-1/2}<.014\); \(\|L_0\|_\mathrm{op}\le1.0001\).

Compare the actual signed kernel on this polynomial space to its vacuum kernel in the core. First use μ rather than ν: the signed kernel matrix entries change negligibly, since for normalized polys the weighted total-variation square estimate is <10^-26 (normalized P coefficient bound above); Cauchy against TV bounds absolute entries by 10^-25, and dimension21 makes the HS error negligible. The kernel on the mixture is realized on the disjoint core/satellite-labelled measure space. Deleting the core-core block leaves kernel HS norm ≤sqrt(1-(1-\epsilon)^2)<.0142 by pointwise modulus ≤1. Its polynomial compression via \(J_0\) cannot increase this norm by more than a factor \(1+10^{-19}\).

For the core-core block, the actual coherent phase differs negligibly from vacuum on |u|,|v|≤10, since even nearest satellite radius>168 and its relative amplitude is bounded by \(\epsilon(1-\epsilon)^{-1}\exp(-168^2/2+1680)\). Its Wigner sign is positive when \(|m|=|(u+v)/2|\le2.9\): the vacuum diagonal there is at least \((1-\epsilon)^2 e^{-2(2.9)^2}/\pi>4.9\cdot10^{-8}/\pi\), the entire satellite-satellite contribution has pointwise magnitude ≤ε²/π=10^-8/π, and each core-satellite midpoint lies at radius>84 so its envelope is exponentially smaller still. For independent core U,V∼γ2, the probability |m|>2.9 is exp(-8.41); also |U|>10 or |V|>10 costs at most 2e^-50. Hence full core-kernel HS difference from vacuum is <.030, including all phase errors. The core restriction norm is ≤1.0001, so the resulting compression error is <.0301.

Finally the vacuum core operator \(K_0\) has total HS norm one, and its degree≤1 compression has HS norm \(\sqrt{3/8}\) by §2. Therefore
\[
\|R_0^* K_0 R_0\|_{\rm HS}
\le (1.0001)^2\sqrt{3/8}
+2(1.0001)(.014)+(.014)^2<.6411.
\]
This is the two low/high cross estimates in operator/HS ideal norms, not pointwise phase approximation. The actual core-block prefactor \((1-\epsilon)^2\) can only reduce this upper bound. Adding the mixture replacement, deleted satellite blocks and phase/sign error, the actual degree-five compression satisfies
\[
\boxed{\|K_5\|_{\rm HS}<.686,\qquad
\|K_5\|_{\rm HS}^2/R^2<.48.}
\]
This is drastically below the degree-five vacuum coefficient \(861/1024\approx.841\), and below the .798-level needed to improve the current global bound by that homogeneous finite-degree comparison.

The model meets the prior numerical localization caps, actual pure-state Wigner and phase mask, and is very close to a coherent state in trace. It does not meet the ambient optimizer Euler/Hessian rows, and the local coherent theorem excludes it as a strict F19 violator. Thus numerical moment caps alone do not salvage a universal finite-polynomial lower bound. We have not used or claimed a failure of the *full* signed moment hierarchy on actual supercritical maximizers.