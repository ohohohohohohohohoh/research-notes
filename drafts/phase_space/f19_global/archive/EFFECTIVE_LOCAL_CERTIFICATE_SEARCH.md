# An explicit local safe set and a two-sided certificate search for F19
Working note 2026-12-23. This is an effective algorithm and local reduction, NOT an executed global certificate. Dependencies include the value-plane inequality of the working manuscript [supplement_parts/coherent.tex](https://github.com/ohohohohohohohohoh/research-notes/blob/main/drafts/phase_space/publication/supplement_parts/coherent.tex), which needs independent mathematical review. The global compact enclosure uses the separately stated Nistal bilinear input. This note does not claim the sharp answer or exclude noncoherent equality.

## A fully explicit local criterion
For a nonzero pure state (homogeneous normalization), let H=(1/2) integral |A_f(z)|dmu, J=||W_f||_1, M=||f||_2², and t=sup_z |A_f(z)|. Taking
\[
 a=(H/t)^2-1,\qquad a_0=2^{-655360},
\]
we obtain: if a<a_0, then J−M <=.72(H²−M). In particular J<H² unless the state is coherent, when equality holds. It suffices to exhibit ANY z with |A_f(z)|²(1+a_0)>H² to certify this region; finding the actual maximum is not required for the test. This is a sufficient neighborhood, not an estimate of its maximal size. The threshold is extremely small; its value is to make the local test effective. No quantitative stability constant from generalized Wehrl is needed.

Details: displace the maximum (it exists for nonzero f in M¹) to the origin, adjust phase and divide by its value. In the Bargmann notation of the linked supplementary note, represent by 1+h, h(0)=h'(0)=0. Put d=H(1+h)^2−m(1+h), y=m(h), x=H(1+h)−1, where m is the squared Hilbert norm; a=2x+x²=d+y. The ordinary generalized Wehrl inequality gives d>=0; in particular y<=a, x<=a/2. These replace the previous stability estimate y<=d/kappa_1. Denote by rho planar standard normal, A_L(h)=integral_{|z|>L}|h|rho and A=A_0. The subharmonic inequality of the source gives O=integral (sqrt(1+|h|²)−1) rho <=2sqrt2 x<=sqrt2 a. Then
\[
 A_L(h)\le O+\sqrt{2O}\exp(-L^2/4)\le1.5a+1.8\sqrt a\,e^{-L^2/4},\quad
 \int\min(|h|,|h|^2)\rho\le(1+\sqrt2)\sqrt2\,a .
\]
Here the first inequality is the Cauchy-Schwarz Orlicz estimate together with the exact one-mode radial Gaussian tail. In particular A(h)<=3.3sqrt(a).

Fix the radius s=256. Since log 2>3/5, a<=exp(−6 s²). The reproducing kernel estimate gives |h|<=sqrt(a)exp(2s²)<=exp(−s²)<.001 on |z|<=2s. The unnormalized parity bound |W_h|<=y/(2pi) makes both W_{1+h} and its linearization rho(1+2Re h) positive on |z|<=s. The difference between their integrated negative parts, in the convention N=2 integral W^-, is at most
\[
 8 A(h)A_{s/2}(h)
 \le8(3.3)(1.5\sqrt a+1.8e^{-s^2/16})\,a<.001a.
\]
The inner-energy estimate E_s(h)>=m(h;|z|<=s/sqrt2) gives E_s>=y−.001a because the missing mass is at most 2sqrt(y)A_{s/sqrt2}(h). These estimates use the normalized Bargmann volume and polar coordinates of the cited source, not the physical quadrature radius of the other note.

It remains to retain the sharp local factor rather than discard the negative interference. Apply the cited value-plane circle lemma, whose explicit error constant BEFORE its factor of 4 in N is 373/s² times the above min-integral. The outer linearized negative part is bounded by
\[
 (4/\pi)\big(x-E_s(h)/(1+.001)\big)
   +(4\cdot373)(1+\sqrt2)\sqrt2\,a/s^2.
\]
This is the manuscript's Jensen identity and circle comparison with its actual coefficient, NOT an assumption of the whole F19 theorem or its near-coherent conclusion. The comparison applies because Re h>−1/2 throughout the doubled ball; the cutoff function equals one on the support of the negative linearized part. More exactly its product with the potential equals the original potential on the support of the distributional hinge Laplacian. The inner-energy term is retained to prevent dependence on a/d. The error coefficient is <.078. Combining the estimates,
\[
 N\le [2/\pi+.001+.078+.001(4/\pi)]\,a
          -[4/(\pi\cdot1.001)]y
 \le .72d ,
\]
since the first coefficient is <.72, the magnitude of the subtracted coefficient is >.72, and a=d+y. Polynomial approximation by common-phase Fejer means, preserving the vanishing of the constant/linear terms of h, gives the same conclusion for M¹ as in the supplement. In the strict open neighborhood a<a_0 approximants eventually satisfy the condition; coherent states are covered directly.

## Consequence for the global exact decision problem
From EFFECTIVE_FINITE_CUTOFF.md, every optimizer has, after translation and H=1,
integral exp(b|z|)dnu <= A=10 exp(b*51,000,220) with b=.002. Define A' any computable upper rational bound for A (arbitrarily oversized bounds work). Coherent synthesis gives, for all m>=1,
\[
 |c_m|\le 2 A'\max\{e^{-b\sqrt m},(e/4)^{m/4}\}.
\]
Indeed on |z|<=sqrt(m), the maximal coherent overlap is e^{-m/4}(m/2)^{m/2}/sqrt(m!) <= (sqrt(e)/2)^{m/2}=(e/4)^{m/4}; outside use the exponential mass. Include |c_0|<=2. The product of these explicit coefficient boxes is an effectively compact superset K in the H norm: an explicit uniform H-tail is bounded by summing these envelopes times H_m<=2(m+1)^{1/4}; a finite-coordinate polydisk has standard rational meshes. The sum's convergence modulus follows by comparing the stretched exponential tail to an elementary incomplete gamma integral. There is no need to recognize whether a member of K is itself an optimizer.

Here is a rigorous promise-decision procedure that can in principle certify the exact sharp inequality. Search in parallel.
1. Enumerate normalized finite polynomials with rational Gaussian-rational coefficients (normalization is optional by homogeneity); verify by interval arithmetic whether J>H². Strict counterexamples, if they exist, are found by density and continuous dependence.
2. Enumerate successively finer effective covers of K by H-balls, for kernels with H=1. Certify every ball by at least one of the following strict tests: H<1 or H>1 throughout (or skip balls disjoint from [1−tau,1+tau]); J<H² throughout; or a rational phase-space z witnesses (1+a_0)|A_f(z)|²>H² throughout. Each predicate is effectively open: approximation on finite polynomials is by elementary Gaussian integration and explicit tails; for interpolation use the bilinear inequality for J, triangle inequality for H, and |A_{f-g}(z)|<=||f-g||_2<=H(f-g). Enumerate rational z and mesh refinement by dovetailing. If all balls in a finite cover pass, output the interval constants, mesh, and witness list as a checkable certificate. If the conjecture were false, an optimizer with J>H² and H=1 lies in K after displacement, so step 2 cannot certify a false result.

If S=1 and all equality cases are coherent, every point of K fulfills at least one strict test: H is not 1; or J<H²; or a rational z witnesses the local predicate (the true coherent peak exceeds the threshold strictly). Compactness gives a finite subcover with positive margins. Effective meshes and searches therefore eventually halt with a positive certificate. If S>1, step 1 eventually halts. If S=1 but a noncoherent equality state exists outside the local neighborhood, there is no termination promise; a separate equality classification would then be needed. This is stronger than computing the real S to any precision, which by itself never proves equality. It is nevertheless not an already produced global certificate, and no feasibility for a large-scale computation is asserted. The enormous constants make this a structural, not a practical, algorithm.
