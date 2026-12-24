# F19: all-orders occupancy expansion, coarea, and a rigorous failure of the isoperimetric-only strengthening

Private note, 23 December 2026. None of the failed stronger statements below is a failure of F19. Uses normalized f, u(α)=|<α|f>|², dν=d²α/π, T=H² with H=(1/2)∫√u.

## Positive integer-copy expansion, and why necessary copy number can diverge

Let a_k=binom(2k,k)/(4^k(2k−1)). All a_k are positive, sum to one, and √u=Σ_{k≥1}a_k[1−(1−u)^k] for 0≤u≤1. By generalized Wehrl majorization each
 D_k(f)=∫[1−(1−u)^k]dν−Σ_{j=1}^k 1/j
is nonnegative: the rightmost number is the coherent integral, and 1−(1−u)^k is concave. Monotone convergence yields the exact identity 2(H−1)=Σ_{k≥2}a_kD_k. The moment ∫u^j=P_j/j, where P_j is the probability of joint vacuum of the j−1 relative modes after a passive unitary collects j identical coherent labels into a single center mode. This follows by the resolution of identity in that center mode. Consequently each D_k is a finite alternating combination of the P_j,j≤k. No truncation of this series at dimension-independent finite order can uniformly retain the entire deficit.

For f_n=(|0>+t_n|n>)/sqrt(1+t_n²), t_n=c/H_n, fixed c>0, previous note proves H→1+c. H_n²∼√(πn/2). Its Husimi density differs from the vacuum in L¹ by at most 2t_n²+2t_n·2^{-n/2}H_n: the cross integral of Husimi amplitudes is exactly Γ(1+n/2)/√n!=2^{-n/2}H_n. By k-Lipschitzness of the occupancy function, for any sequence m_n=o(n) the partial deficit Σ_{k≤m_n}a_kD_k is O(√(m_n/n))→0. Thus a nonzero limiting 2c deficit comes from order comparable to n or greater. This example still obeys F19.

## Coarea/level geometry

For normalized pure finite polynomial times Gaussian it suffices to restrict to regular t∈(0,M), M=max u. Define μ(t)=area{u>t}/π. The distribution of U=u(Z) under u(z)dν is p(t)=−t μ'(t). In regular component Ω of {u>t}, log u has ∆log u=−4 (no zero inside); the zero boundary-value function log(u/t) solves the torsion Poisson equation there. Thus ∫_{∂Ω}|∇log u|ds=4 area Ω. Coarea and Cauchy give
 p(t)=(1/π)ΣΩ ∫∂Ω ds/|∇log u| ≥ I(t):=ΣΩ per(Ω)²/[4π area Ω] ≥ number of components ≥1.
For this finite class no nontrivial constant regions occur by real analyticity, and the critical thresholds do not change the level integrations. More generally the standard one-mode coherent-state distribution theorem yields the same comparison under the usual regularity/approximation conventions. Direct consequences: U is stochastically smaller than uniform[0,1], ∫u(1−u)^k≥1/(k+1) for every nonnegative integer k, and H≥(√M+1/√M)/2. For the latter write p=1+g on (0,M), g≥0, ∫g=1−M, and use H=(1/2)∫₀ᴹ p(t)t^{-1/2}dt. No novelty claimed for the coarea method (cf. Nicola/Tilli; Frank/Nicola/Tilli).

## Quantified counterexample to dropping the level-boundary slope variance

Set Hgeom=(1/2)∫₀ᴹ I(t)t^{-1/2}dt. One plausible strategy is the strictly stronger claim J≤Hgeom², leaving only the isoperimetric deficit of the level sets to fund Wigner negativity. It is false even for a squeezed one-photon state, a state for which sharp F19 is already proved by the stellar-one theorem.

Take b=tanh(s)=1/10, and u(r,θ)=(1−b²)^{3/2}r² exp[−c(θ)r²], c(θ)=1−b cos 2θ. M=(1−b²)^{3/2}/[e(1−b)]. J=4e^{-1/2}−1 by Gaussian covariance. The standard one-photon Husimi formula plus Jensen over angular direction gives H≤√[(π/2)cosh(s)]<1.25646716. The accompanying verifier squeezed_photon_coarea_cert.py encloses H−Hgeom>0.06709886 by interval integration, yielding Hgeom²<1.414597<1.42612263<J.

Technical certificate details: put v=√(threshold/M), C=2b/(1−b), P=min(1,√(1/v²−1)/√C), sinθ=P sinφ, φ∈[0,π/2]. At a fixed angle there are two roots r²=w/c, c=(1−b)(1+C P²sin²φ), where w_-≤1≤w_+ solve w exp(1−w)=v²(1+C P²sin²φ). In the two-lobe case the right side is equivalently 1−(1−v²)cos²φ. Set k=dθ/dφ=P cosφ/√(1−P²sin²φ), which equals 1 in the annular case. Whole superlevel area and perimeter are
 A=2∫(r_+²−r_-²)k dφ,
 L=4∫Σ_{w_±} r sqrt[k²+(w C P²sinφ cosφ/((1−w)(1+C P²sin²φ)))²]dφ.
When there are two components, they are congruent, so I=L²/(4πA) applies to the total area and perimeter. The endpoint angular singularity for P<1 is removable for the arc upper bound: w−1−log w≥1−w exp(1−w)=(1−v²)cos²φ, while Taylor's theorem gives w−1−log w≤(w−1)²/[2min(w,1)²]. Therefore |cosφ|w/|1−w|≤max(1,w)/√[2(1−v²)].

On each retained regular band l≤v≤h the exact integral ∫(p−I)dv equals
 [l A(l)−h A(h)]/(2π)+∫[A/(2π)−L²/(4πA)]dv.
This follows from p=−v A'(v)/(2π). Multiply by √M. Outside the retained bands p−I≥0 by level-curve Cauchy, so ignoring them is conservative. The verifier uses 256 angular cells per quadrant and level grid spacing 1/2048 on [16/1024,918/1024] and [936/1024,1018/1024]. All area bounds, perimeter upper bounds and summations are outward rounded; the root estimates suggested by SciPy are *independently enclosed* by monotone branch bracketing and rigorous Taylor enclosures of the exponential. Assumes IEEE-754 correctly rounded basic arithmetic and square root; the displayed π enclosure is a classical rational enclosure. Re-run: python squeezed_photon_coarea_cert.py (numpy/scipy). This proves the integrated gradient variance term cannot be discarded. It does not identify how to charge actual J−1 to the combined perimeter and flux terms.

## Replicas of matched dimension and a local Mellin check

In the dimension-aligned comparison v_f(α)=|π W_f(α/√2)|² and u₀=e^{−|α|²}, ∫∫√(v_f⊗u₀)=4J, ∫∫√(u_f⊗u_f)=4T. The probability density of X=v_f(Z)u₀(Z') under size-biased v_f⊗u₀, on (0,1), is precisely the superlevel area μ_v(t). The density of Y=u_f(Z)u_f(Z') under u_f⊗u_f is the multiplicative convolution ∫_t^1 p_u(s)p_u(t/s)ds/s. A high-threshold cut or an all-k comparison is not necessary and can fail: the eighth-Fock perturbation of the vacuum violates the second inverse-Bernstein moment condition. This does not contradict F19. For every fixed p∈(0,1), fε=(|0>+ε|n>)/√(1+ε²), n≥2, direct Gaussian expansion gives
 (p∫u^p)²−p∫v^p = 2 p^{1−n}[(1−p)−(1−p)^n] ε²+o(ε²)>0
to leading order. Here ∫u^p·p=1+[p^{2−n}−p] ε²+o(ε²), ∫v^p·p=1+2p[((1−p)/p)^n−1+(2p−1)p^−n]ε²+o(ε²). Polynomial-times-Gaussian tails outside |α|≈|ε|^{-1/n} are beyond any fixed order, allowing expansion for fixed n,p by truncation. Thus the local Hessian for every power in the target strip is compatible with exact F19 although the stronger inverse-Bernstein hierarchy fails. No assertion about all f or general p is made.

Sources for primary context: https://arxiv.org/abs/2611.30969 ; https://arxiv.org/abs/2307.14089 . No public upload.
