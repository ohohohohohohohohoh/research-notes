# Critical Fock spikes: a derivative bound via an excess transference limit

Working proof 2026-12-23. Applies to an infinite asymptotic class (arbitrary finite profiles), not every pure state. No computational search. N below is nodal derivative, not ordinary Wigner negative mass. The one-spike constants and domination have been independently checked.

Conventions as in COHERENT_LIMIT_NODAL_DERIVATIVE.md: z=√2(r_x+i r_y), γ=e^{−|z|²/2}d²z/(2π), H=∫|F|γ, T=H², M=||f||², J=∫|W|. N=−(1/4)∫sgn(W)∆_r W=(1/2)∫_{W<0}∆_r W. For rotationally centered states D=H∫|F'|²/|F|γ (score mean zero).

## Arbitrary fixed profiles within a critical octave

Let P(w)=Σ_{k=m}^K c_k w^k be nonzero, m≥1 and K<2m; fix K<t<2m. Use F_n(z)=1+P((z/√(nt))^n), n integer≥2. Each is Hilbert-close to vacuum and H→1. Single spike P(w)=w is just |0>+sqrt(n!)(nt)^{−n/2}|n>. In general its |kn> coefficient is c_k sqrt((kn)!)(nt)^{−kn/2}, hence for h_n=F_n−1, ||h_n||² exp(nt/2) is exponentially small up to a polynomial factor. Indeed t/k∈(1,2) and 1+log(t/k)−t/(2k)>0. The normalized states have the same ratios.

Let w=e^{u+iψ}=(z/√(nt))^n, ψ=n arg z, and Eψ uniform angle. Radial Gaussian area is t exp(2u/n) exp(−(nt/2)e^{2u/n}) du. The limit H→1 follows either by the polynomial growth of H(|kn>) or the excess calculation below. n-fold symmetry gives mean score zero. Differentiating the holomorphic F and cancelling its Jacobian exactly gives

D/(n e^{−nt/2}) → B = ∫_R Eψ[e^{−tu} |wP'(w)|²/|1+P(w)|]du > 0.

Domination: exp[−(nt/2)(e^{2u/n}−1)]≤exp(−tu). The remaining integral has negative/positive-tail powers e^{(2m−t)u}, e^{(K−t)u}. On compact annuli zeros of 1+P of order j give local density O(|w−w0|^{j−2}), integrable. This also allows multiple roots; pointwise angular boundedness at an exceptional radius is not required.

The main Wigner term w_lin=πW_lin=exp(−|z|²/2)q, q=1+2Re P(w). The remainder W_h satisfies ||W_h||∞≤||h||²/π. Both its L¹ norm and ||∆W_h||₁ are a polynomial in n times ||h||² at most. For the second bound use the displaced-parity pair insertion with |b|≤1 testing ∫b∆W_h: bound by 4(2 H(h)U_h+2H(h)²), U_h=∫|z|²|h|γ. For each Fock component H(|l>)=2^{l/2}Γ(1+l/2)/√(l!)=O((1+l)^{1/4}) and U_l=(l+2)H_l; triangle and finite K suffice. For ordinary L¹ use the same pair bound without the multiplier, or the established bilinear Wigner estimate. Thus the diagonal remainder is negligible even relative to e^{−nt/2}. This controls its own differential integral, but further work is needed for a changing sign.

N uses the bulk identity, not an assumption of continuity of the zero set. Choose C so q≥1/2 for u<−C. There e^{−|z|²/2}≥e^{−nt/2}, so W_{F_n} and W_lin are positive for all sufficiently large n. On compact u≥−C the two sign indicators for W<0 converge a.e. to 1_{q<0}; the nonconstant harmonic level q=0 has area zero and the scaled remainder tends to 0. The harmonicity of q(z) gives the exact main Laplacian:
∆_r w_lin=2e^{−|z|²/2}[(|z|²−2)q−4n Re(wP'(w))].
After scaling by n e^{−nt/2} and combining the radial Jacobian, the positive-u tail in the bulk expression is bounded by C_t(1+e^{Ku})exp(−tu+4u/n), integrable uniformly for n≥8/(t−K). This proves replacing the sign and W itself by those of W_lin changes the scaled N by o(1); no root stability assumption.

For W_lin, N=∫γ δ(q)|∇_z q|²=4∫γ δ(q)|dP(w(z))/dz|² in the level-measure sense. This follows by integration by parts using smooth convex approximants to q_-; critical points of harmonic q carry no atoms (locally q comparable to a real part of (w−a)^j). The cutoff-tails remain uniformly bounded as above. One rigorous evaluation avoiding δ-tail passage altogether: integrate the exact bulk limit from the preceding paragraph on {q<0}; integration by parts in u,ψ uses the harmonics of q and fixed exponential weight. Equivalently use ∆(−q)_+=4δ(q)|P'|² in the w-plane. This gives the limiting numerator

N/(n e^{−nt/2}) → A = (1/(2π))∫_C |w|^{−t} ∆(−1−2ReP)_+ d²w.

Here integration against the Laplacian denotes a distributional measure, with no additional area density for singular measures. To check constants directly from the bulk limit: it equals ∫_{q<0} (t²q−2t∂_u q)e^{−tu}du dψ/(2π), which by ∂_u(q 1_{q<0})=1_{q<0}∂_u q equals t²∫q_- e^{−tu}du dψ/(2π). The boundary term vanishes since K<t and q>0 for u sufficiently negative. This is exactly A by ∆|w|^{−t}=t²|w|^{−t−2}.

Set U(w)=(−1−2ReP(w))_+, V(w)=|1+P(w)|−1−ReP(w). Both nonnegative, V not identically zero. Since ∆V=|P'|²/|1+P|, and U vanishes, V=O(|w|^{2m}) near 0, both O(1+|w|^K) at infinity, two integrations by parts against smooth radial cutoffs give
A/B = ∫ |w|^{−t−2}U(w)d²w / ∫ |w|^{−t−2}V(w)d²w.
For cutoff radius R the error is O(R^{2m−t}) at zero, O(R^{K−t}) at infinity; distributional proof moves derivatives to the cutoff. These integrals are both positive.

For the ACTUAL physical states, J−M=2∫(W_{F_n})_- differs from 2∫U(w)γ by ≤2||W_h||₁=o(e^{−nt/2}). T−M=2∫V(w)γ+o(e^{−nt/2}), because ∫Re P(w)γ=0, H=1+∫Vγ and M−1=||h||²=o(e^{−nt/2}). Both integrals divided by t e^{−nt/2} tend to the corresponding integrals with radius weight e^{−tu}du dψ/(2π); use the same domination, near −∞ V=O(e^{2mu}) and at +∞ V+U=O(e^{Ku}). It follows that
lim N/D = lim (J−M)/(T−M) = A/B ≤ 2/π.
The inequality is a consequence of the existing near-coherent theorem in the author's supplement coherent.tex (see TRACE_BOUNDARY_OPTIMAL_ESCAPE.md). This is not differentiation of that inequality: the two ratios are only equal in this singular scaling limit. The proof handles interference among all coefficients of the same profile instead of using a triangle bound on harmonics. It does not cover arbitrary profiles with n-dependent coefficients or separated scales.

## Closed form for P(w)=w

Now K=m=1 and 1<t<2. Writing a=e^u gives
B=∫₀∞ a^{1−t} Eψ[1/|1+a exp(iψ)|] da
 = Γ(1−t/2)Γ((t−1)/2)/(2Γ(t/2)Γ((3−t)/2)).
For completeness express B as (1/(2π))∫ |w|^{−t}|1+w|^{−1}d²w. Insert both Gaussian Laplace integrals with powers t/2 and 1/2; Gaussian integration yields π/(s+v) exp(−sv/(s+v)). Write q=s+v, x=s/q; Tonelli and the gamma integral leave B((1/2),1−t/2), with the factors above. The angular δ density at q=0 is 1/(π sqrt(4a²−1)) for a>1/2 and zero otherwise. Thus A=4/π ∫_{1/2}∞ a^{1−t}/sqrt(4a²−1) da=(4/π)2^{t−3}B((t−1)/2,1/2). In particular
lim N/D = 2^t Γ((3−t)/2)/(sqrt(π) Γ(1−t/2)) < 2/π.
At t=1 the continuous right limit equals 2/π; the derivative of its logarithm vanishes there by digamma duplication. Its second derivative is negative: the trigamma is strictly decreasing on (0,∞). It decreases to 0 as t→2. This analytic critical layer can have a poor endpoint heat gain while retaining a good derivative ratio. No asserted counterexample to F19.