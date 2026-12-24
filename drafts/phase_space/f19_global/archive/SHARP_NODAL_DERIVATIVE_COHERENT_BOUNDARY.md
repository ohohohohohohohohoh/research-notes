# All-rank nodal derivative at the coherent boundary

Private mathematical working proof, 2026-12-23. **Endpoint result:** among noncoherent single-mode finite-moment inputs with H²/M→1, the optimal limiting upper nodal derivative ratio N/D is exactly 2/π. Here N is a Laplacian flux, not ordinary Wigner negative mass. This does NOT prove F19 for all states, nor claim N/D≤2/π away from that boundary. It excludes approaching this projective boundary as a way of violating N≤S D, where S=sup J/H²≥1.

## Definitions and inputs

Let F be the holomorphic Bargmann representation, γ=e^{−|z|²/2}d²z/(2π), M=||f||², H=∫|F|γ, T=H². Physical Wigner has ∫W_f=M and vacuum W_0(r)=exp(−|r|²)/π. Write z=√2(r_x+i r_y), reflected if needed; no real signs change. Define J=∫|W_f|, N=−(1/4)∫sgn(W_f)∆_r W_f=(1/2)∫_{W_f<0}∆_r W_f, and D=T Var_ν (F'/F)=T(Var_ν z−2), where ν=|F|γ/H. The latter equality is two Gaussian integrations by parts. Both N,D homogeneous of degree 2 and displacement invariant. We prove for polynomials first; the finite-moment extension is in §7.

We use two separately identified inputs:
1. The coherent-stability estimate of the author's coherent.tex, Lemma on centering (based on generalized Wehrl stability, Frank–Nicola–Tilli): H²−M≥κ(M−max_z |⟨z|f⟩|²), hence H²/M→1 forces trace convergence to a coherent state after displacement. The upper derivative result below need not use this input if H→1 and trace convergence to vacuum is separately known.
2. The author's value-plane circle comparison proof, not the full F19 conjecture. We spell out the needed weighted version in §5. Source: https://github.com/ohohohohohohohohoh/research-notes/blob/main/drafts/phase_space/publication/supplement_parts/coherent.tex . The absolute constant 45 therein is inessential here.

Center at maximal coherent overlap, fix phase and divide by that amplitude: F=1+h, h(0)=h'(0)=0. Then ||h||₂→0 and H→1. h→0 locally uniformly and W_F→W_0 locally uniformly, by the Bargmann and displaced-parity operator norm bounds. Define
D0=∫ |h'|²/|1+h| γ.
Zeros are harmless: at a zero of multiplicity k the density is O(ρ^{k−2}). The centered score correction obeys
|∫h' (conj(F)/|F|)γ|² ≤ D0 ∫|F| |conj(F)/|F|−1|²γ = 2(H−1)D0 .
Indeed ∫h'γ=h'(0)=0, ∫Re Fγ=1. Thus (2−H)D0≤D≤H D0 and D/D0→1. If liminf D>0, COHERENT_LIMIT_NODAL_DERIVATIVE.md proves limsup N/D≤2/π without a rank or likelihood condition. It suffices to prove the complementary regime D0→0. All constants below are absolute and independent of h in such a sequence, once |h|≤1/2 on |z|≤2.

## 1. Second-moment Orlicz control from the *same* score budget

Put ψ(s)=sqrt(1+s²)−1. For w∈C, ∆ψ(|w|)=(2+|w|²)/(1+|w|²)^{3/2}≤C/|1+w|, so ∆ψ(|h|)≤C|h'|²/|1+h|. Then
X:=∫(1+|z|²)ψ(|h|)γ ≤ C D0.                                      (1)
Details: radial Gaussian Jensen gives ∫ψ(|h|)γ=∫G(z)∆ψ(|h|)d²z since h(0)=0, with G=(4π)^{-1}∫_{r²/2}^∞ e^{-u}du/u. For r≥1, G≤C e^{−r²/2}/(2π). For r≤1, G∈L¹ and ∆ψ≤2|h'|²; the disk submean inequality for the holomorphic h' bounds sup_{|z|≤1}|h'|²≤C∫_{|z|≤2}|h'|² d²z≤CD0 (|1+h|≤3/2 and γ bounded below there). Therefore ∫ψγ≤CD0. Finally ∫ (r²−2)ψγ=∫∆ψ γ≤CD0 gives (1). No bound on degree was used.

For wgt=1+r² let Γ_R=∫_{r>R} wgt γ and B_R=∫_{r>R} wgt |h|γ. Since s≤ψ(s)+sqrt(2ψ(s)), Cauchy-Schwarz gives
B_R ≤ C D0 + C sqrt(D0 Γ_R).                                             (2)
In particular B_0=O(√D0) as D0→0, and for ANY R→∞,
B_0 B_{R/2}=o(D0).

## 2. Both the quadratic Wigner remainder and its Laplacian are small on the relevant region

q=1+2Re h(z). Write W_F=W_lin+W_h, W_lin=e^{−|z|²/2} q/π. Then, with d²r understood on the left,
∫_{|√2r|>R} [(1+|√2r|²)|W_h|+|∆_r W_h|] ≤ C B_0 B_{R/2}=o(D0).     (3)
This localizes the *quadratic* term including Laplacian, not derivatives of |W_h|. The exact coherent-pair formula uses iid Bargmann samples x,y with density proportional to |h|γ, midpoint α=(x+y)/2, physical r=√2α, so the tested z=√2r=x+y. W pairs have an absolute kernel bounded by twice that positive pair product; −∆_r W/4 inserts (|x−y|²/2−1) before taking signs (see NODAL_FLUX_PAIR_SEPARATION_COVARIANCE.md). Thus by testing the two functionals against arbitrary signs supported in |z|>R, the integrals are bounded by a constant times the pair integral of (1+|x|²)(1+|y|²) with |x+y|>R. At least one of |x|,|y| exceeds R/2. Formula (2) proves (3).

Choose a sequence R→∞ slowly enough that W_lin and W_F are both strictly positive on |z|≤2R, and |h|<1/4 there. This follows by diagonal selection from local uniform convergence to the strictly positive vacuum; bounds on Gaussian tails do not require an explicit R(n). Every sign discrepancy and every negative set is outside R.

## 3. Uniform score anti-concentration at the linear sign boundary

For 0<η≤1/32 put E_η={|1+2Re h|≤η(1+|h|)}. Then
∫_{E_η} |h'|²/|1+h| γ ≤ Cη D0.                                        (4)
Proof: if b∈[−3/4,−1/4] and θ arbitrary, the single-line energy
L(θ,b)=∫ γ δ(Re(e^{−iθ}h)−b)|h'|²
      =∫(r²−2)[b−Re(e^{−iθ}h)]_+ γ ≤ C D0.
This is distributional ∆ of a harmonic hinge and Gaussian integration by parts. Its potential is ≤Cψ(|h|), because its support has |h|≥1/4. Critical levels cause no atoms for a nonconstant polynomial; alternatively use coarea for a.e. line and extend via the right-hand formula. The derivative is the complex derivative h', so |∇Re(e^{-iθ}h)|=|h'|.

Split the h-value plane at |h|=2. In the bounded part of the strip, b=Re h lies in an interval of length ≤3η about −1/2, and |1+h|≥1/3. Integrating L(0,b) in b proves (4) there. In the unbounded part put v=h+1/2; |v|≥3/2, |1+h|≥(2/3)|v|, and |Re v|≤Cη|v|. Hence there is a θ_0∈[−C'η,C'η] with Re(e^{−iθ_0}v)=0. Its absolute angular derivative is |v|. More explicitly for |h|≥2, |Re v|/|v|≤η (1+|h|)/(2(|h|−.5))≤η, so one can take |θ_0|≤2η. Therefore
1_{strip,|h|>2}/|1+h| ≤ C ∫_{−2η}^{2η} δ(Re(e^{−iθ}(h+1/2))) dθ .
Use Fubini/coarea (or nonnegative smooth line mollifiers) and L(θ,−cosθ/2)≤CD0 to finish. This is a line-fan estimate, not any assumed phase equidistribution. Also, everywhere on E_η one has |h|≥1/4, so ∫_{E_η}(1+r²)(1+|h|)γ≤CD0 by (1).

## 4. True flux and linearized flux differ by o(D0)

Let E be the set where W_F<0 and W_lin≥0 or vice versa. There |e^{−r²/2}q|≤π |W_h| (here r denotes |z| in scalar expressions). Split it into E_bad, where
π|W_h| > η e^{−r²/2}(1+|h|),
and E_good (contained in E_η). By (3),
∫_{E_bad}(1+r²)(1+|h|)γ = o(D0)/η.
On E_good this integral is ≤CD0. The scalar upper bound |q|≤η(1+|h|) applies to E_good, while |q|≤2(1+|h|) always. Consequently the Gaussian integral of (r²+2)|q| over E is O(η D0)+o(D0)/η. For the derivative term use Cauchy-Schwarz:
∫_B r|h'|γ ≤ [∫_B |h'|²/|1+h|γ]^{1/2} [∫_B r² |1+h|γ]^{1/2}.
On E_good use (4) in the first factor, on E_bad bound it by sqrt(D0). Therefore ∫_E r|h'|γ≤C√η D0+o(D0)/√η (for fixed η). The exact ∆_r W_lin=2 e^{−|z|²/2}[(|z|²−2)q−4Re(zh')]/π now shows ∫_E |∆_r W_lin|=o(D0), by taking limsup along the sequence first and η↓0 second. By (3) the absolute integral of ∆_r W_h over W_F<0 is o(D0). Thus
N(F)=N_lin+o(D0),   N_lin=(1/2)∫_{W_lin<0} ∆_r W_lin = ∫γ ∆_z(−q)_+.  (5)
The last identity is coarea at q=0 (or ∫ on negative set followed by weighted IBP). The error bound does not assume stability in length or multiplicity of the perturbed nodal sets.

## 5. Linearized endpoint flux, with a Gaussian curvature error of lower order

For b≠0 write l_b(w)=(Re(conj(b)w)/|b|−|b|)_+, J_k(b)=∫ k ∆_z(l_b∘h) d²z. Let b0=−1/2 and bθ=−(1+e^{2iθ})/2. For any positive test weight,
∫_0^π J_k(bθ)dθ=∫ k |h'|²/|1+h| d²z
by the real-projection identity in the author's supplement (the exceptional b=0 has zero angular measure). Write g=e^{−|z|²/2}/(2π), and take k=g χ(r/R)², where χ=0 up to R, χ=1 beyond 2R, with fixed smooth transition. Since ∆log g=−2 and −χ²∆log χ² is uniformly bounded by C/R², k satisfies −k∆ log k ≤ C g 1_{r>R}. There is NO factor R^{-2} here; the needed smallness instead comes from the second moment (1).

The value-plane submean proof with this k gives
J_k(b0) ≤ (1/π) ∫_0^π J_k(bθ)dθ + C∫_{r>R} min(|h|²,|h|)γ.                (6)
Precisely: with v_s=h/(1+is), the twisted pushforward |b|Σ_{v_s(z)=b}k(z) integrates in s to J_k. Away from b=0, logarithmic differentiation and the area formula bound its distributional Laplacian below by the negative pushforward of |v_s| C g 1_out; the square of the logarithmic gradient is nonnegative. Apply the disk Green formula to circles centered at −1/2 and radii tending to 1/2, integrate in s and use the source's scalar kernel bound
|w|∫ (1+s²)^{−1/2}[log(|1+is|/|1+is+2w|)]_+ ds ≤45 min(|w|²,|w|).
All boundary limits carry over: J_k≥0, J_k(b)=∫(∆k)(l_b∘h); |l_b∘h|≤|h|, ∫|∆k||h| finite for every polynomial, so J_k bounded uniformly in b and continuous off 0. Gaussian tails permit cutoffs. No assumption about nodal derivative already proved enters (6).

Because q>0 on |z|≤2R, (5) is exactly N_lin=2J_k(b0); also J_k(bθ)≤J_g(bθ) by positivity. Finally min(s²,s)≤C ψ(s), so the last term is ≤CD0/R² by (1). Therefore
N_lin ≤ (2/π)D0+o(D0).
Combining with (5), D/D0→1 proves limsup N/D≤2/π when D→0. Any remaining subsequence contains either a D→0 subsequence or a further subsequence with D bounded below, which is covered by the previously audited nonvanishing-variance result.

## 6. Sharp lower boundary and implication

The explicit states F_n=1+(z/√(nt))^n for fixed 1<t<2 have D→0 and lim N/D=2^t Γ((3−t)/2)/(sqrt(π)Γ(1−t/2)). Sending t↓1, then taking n large diagonally, attains limiting 2/π (CRITICAL_FOCK_DERIVATIVE_EXCESS_TRANSFERENCE.md). Hence the derivative supremum at the projective coherent boundary is exactly 2/π, not just <1. In particular some non-explicit uniform neighborhood of that boundary satisfies N<D for noncoherent states in this domain. This is a local-in-state-space statement; it does not establish the derivative inequality at ordinary finite-area noncoherent states.

## 7. Finite-moment extension and limiting hypotheses

For general F with ∫(1+|z|²)|F|γ finite, use the angular Fejér polynomials F_j. Weighted L¹ convergence follows from strong continuity of rotations in the radial-weighted L¹ space and approximate-identity convergence. This controls the Hilbert norm by the generalized Wehrl inequality ||f||₂≤H(f); hence Wigner convergence uniformly by displaced parity. The polarized coherent-pair insertion and its Laplacian multiplier 2|β|²−1 give W_{F_j}→W_F and ∆W_{F_j}→∆W_F in L¹ by bilinearity and the weighted norm. The full second weak derivatives have the same property: the ∂_α,∂_{conj α} integration-by-parts multipliers are linear in β,conj β, and differentiating once more gives quadratic polynomials. Thus W_F is W^{2,1} locally. On its zero level, its first derivatives vanish almost everywhere by the Sobolev zero-level property, as do its second derivatives there by applying the same property to the first derivatives. In particular ∆W_F=0 a.e. on W_F=0. Dominated convergence for ∫sgn(W_{F_j})∆W_F and L¹ convergence of Laplacians now give N(F_j)→N(F). D computed from the variance of z is continuous in weighted L¹. Since any state with finite D, finite H has finite second Husimi moment when that variance is defined, this is exactly the requisite domain for the endpoint ratio. For each sequence with D>0 approximate sufficiently closely to make errors o(D); F_j preserves h(0)=h'(0)=0 and local convergence to the vacuum. Equivalently center each polynomial independently using stability, if necessary allow gaussian-linear displacements then reapproximate. The direct approximation preserves the centered hypotheses so no such extra step is needed. This extension does not assign a value to ∞/∞, or to N/D for an individual coherent state (0/0).

No external submission. Source inputs, peer checks of individual steps, and a small-case family are not a solution of the middle-regime maximizer problem.