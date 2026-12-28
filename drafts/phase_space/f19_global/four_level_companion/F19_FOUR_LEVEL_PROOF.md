# F19: two additional Fock blocks and a partially dephased four-level class

Working note, 23 December 2026. A finite, outward-rounded certificate; not a proof for all four-level states. No external submission, proof-assistant certification, or independent human review is asserted.

## Claim and conventions

Set ℏ=1, α=(x+ip)/√2, W₀=π⁻¹ exp(−x²−p²), Qρ=(2π)⁻¹⟨α|ρ|α⟩, N(ρ)=∫|Wρ| dx dp−1, D(ρ)=(∫√Qρ dx dp)²/(8π)−1. For **every**, pure or mixed, state supported on span{|1⟩,|3⟩}, or on span{|2⟩,|3⟩}, N < (9/10)D. The constant is certified, not asserted sharp. Taking the first three-level estimate in [issue 188](https://github.com/jpbruneton/open_quantum_problems/issues/188) as input gives N ≤ (9/10)D for every parity-invariant state on levels 0,1,2,3, with equality only for vacuum. With the additional independent input [Kim's two-level result, Theorem 2 in issue 165](https://github.com/jpbruneton/open_quantum_problems/issues/165), N ≤ D also holds for the partially Fock-dephased states in §5 below. The latter corollary is conditional on the cited results; we do not reprove or independently certify Kim's theorem. See [the original problem F19](https://openquantumproblems.com/p/F19).

## 1. Normalize once

For m=1 or 2 write a pure state as φ/√K, where φ=√(m!)a|m⟩+√6 b|3⟩ and K=m!a²+6b². Overall phase and a phase-space rotation multiplying |n⟩ by exp(inθ) remove the relative phase; Wigner L¹ and the Husimi integral are unchanged. Rescale so a=1−v, b=v, 0≤v≤1. This includes both endpoints.

Put t=x²+p² for the Wigner integral, and let Eθ denote the average over a full circle. For the unnormalized φ, set
U₀=∫₀^∞ e⁻ᵗ Eθ|d(t)+ab g(t)cos((3−m)θ)| dt.
Then N+1=U₀/K. Here d=a² f_m+b² f₃, with
- f₁=2t−1; f₂=2−8t+4t²; f₃=−6+36t−36t²+8t³.
- g₁₃=8t²−12t; g₂₃=4√(2t)(3−6t+2t²).

For verification: in the stated vacuum convention the kernel for |n⟩⟨m|, n≥m, divided by e⁻ᵗ/π, is (−1)^m √(m!/n!)(√(2t)e^{iθ})^{n−m} L_m^{(n−m)}(2t), up to conjugation of the common angle. Multiplying by the amplitudes and adding the conjugate gives coefficient 2m!(−1)^m(√(2t))^{3−m}L_m^{(3−m)}(2t)ab. The diagonal kernels are m!(−1)^m L_m(2t) and 6(−1)³L₃(2t). The radial Jacobian dx dp=dt dθ/2 cancels π against the angular average.

Use a **different radial variable** t=|α|²/2=(x²+p²)/4 for the Husimi integral. Now dx dp=2 dt dθ and
H=∫₀^∞ e⁻ᵗ (√(2t))^m Eθ|a+b(√(2t))^{3−m}e^{i(3−m)θ}| dt.
Indeed ∫√Q dx dp=√(8π/K)H. Thus D+1=H²/K, and the target strict inequality is exactly
c H²+(1−c)K−U₀>0, c=9/10.
The square root in Q and its outward Jacobian are both essential here.

## 2. Bounds on angular averages

For any real diagonal d and real interference amplitude A, invariance under integer coverings of the circle and (|x+y|+|x−y|)/2=max(|x|,|y|) give
Eθ|d+A cos((3−m)θ)|=(2/π)∫₀^{π/2}max(|d|,|A|cos θ)dθ.
A decreasing eight-cell upper sum bounds this by (1/8)∑_{k=0}⁷ max(|d|,|A|C_k/1000), with C=(1000,981,924,832,708,556,383,196). The script verifies the rational bound at x=k·333/(16·106) using 1−x²/2!+x⁴/4!−x⁶/6!+x⁸/8!. Since 333/106<π and cos decreases on this arc, these are upper bounds at kπ/16. The Taylor upper bound follows from the alternating remainder on this interval.

For u,w≥0 let M=max(u,w), m₀=min(u,w). The Husimi angular average Eθ|u+w exp(iθ)| is at least G(u,w)=M+m₀²/(4M), with G(0,0)=0. For r=m₀/M<1 the uniformly absolutely convergent binomial series for (1+rz)^{1/2}, times its complex conjugate, has angular mean ∑_{j≥0} binom(1/2,j)² r^{2j}; retaining the first two terms proves the bound. Let r increase to 1 by bounded convergence. G is nondecreasing in each argument: derivative with respect to the smaller argument is ≥0 and that with respect to the larger is ≥3/4, and G is continuous across u=w. No monotonicity assumption on the exact Wigner integrand is needed.

## 3. Why the integer subdivisions cover the continuum

Use P=256 subdivisions in v, radial step 1/B=1/128 on [0,24], and fixed-point scale F=10¹⁴. Python integers have arbitrary precision; comparisons of final margins use fractions, not floating-point arithmetic. On k/P≤v≤(k+1)/P, l=P−k−1, u=l+1, so a∈[l/P,u/P] and b∈[k/P,(k+1)/P]. The lower-bound normalization is K_lo=(m!l²+6k²)/P².

On j/B≤t≤i/B, i=j+1, bound each signed monomial of f_m,f₃ and the polynomial part of g separately by endpoint powers. This produces t1,T1,t3,T3 after scaling by B³. Multiply negative lower coefficients by the higher bound on amplitude², positive ones by the lower; reverse for the upper bound. This encloses d in [dlo,dhi]/(P² B³). For m=1 bound |g| by the larger magnitude of the two signed monomial enclosures. For m=2 first enclose 3−6t+2t², with its absolute upper represented by poly/B²; then B³|g|≤√(32 i B poly²), rounded **up** by integer square root. The upper bound on ab is u(k+1)/P². The eight-cell angular maximum is consequently bounded by w/(8000 P² B³) on each full parameter rectangle (w is the sum in the executable).

Put h=1/B, q=1−h+h²/2−h³/6. Then q≤e⁻ʰ≤q+h⁴/24 by Taylor's theorem. Start d=e=F at t=0 and repeatedly multiply by floor(Fq) or ceil(F(q+h⁴/24)), rounding down or up at each step. As used by the checker, eup/F bounds e⁻ᵗ from above and edn/F from below *everywhere on the cell*. Therefore the upper Wigner sum is ∑w eup/(8000 P² B⁴ F) before adding the tail.

For the Husimi integral let s=isqrt(floor(2j F²/B))/F≤√(2t). On a cell the lower factors including the angular mean are:
- m=1: s G(l/P, (2j/B)(k/P)).
- m=2: (2j/B) G(l/P, (k/P)s).
These bounds follow from monotonicity of G and its nonnegative prefactors; they are not center samples. Multiplying by F and truncating gives precisely H0 in the script, so L=∑H0 edn/(B F²)≤H. Dropping the nonnegative Husimi tail cannot invalidate the lower bound.

For t≥R=24 the unweighted Wigner integrand is at most |d|+ab|g|, with a,b≤1. Summing absolute polynomial coefficients gives
- m=1: 7+50t+44t²+8t³.
- m=2: 20+80t+72t²+16t³, using √(2t)≤1+t.
Integrate these against e⁻ᵗ using the polynomials 1, R+1, R²+2R+2, R³+3R²+6R+6 multiplied by e⁻ᴿ. The final e/F is an outward bound for e⁻ᴿ (it need not be a tight one). Adding that tail gives U≥U₀. Every computed residual cL²+(1−c)K_lo−U is therefore a rigorous **lower bound** on the unsimplified homogeneous residual in its cell; denominators never vanish. The limiting cells include v=0 and v=1.

## 4. Reproduction

Checker: certify_blocks.py (SHA-256 08998efbffe2a03d4ee01fb475eea8943b76cefb959caa043b8e97be0ceae362); standard-library Python. The older certify.py is not required. Run with assertions enabled:

    python -I -B certify_blocks.py 256 128 9/10 13
    python -I -B certify_blocks.py 256 128 9/10 23

Independent Windows replay: 256/256 positive cells in each run. Both exact minimum fractions share denominator 16384000000000000000000000000000000000000000000000000000000000. The numerators are respectively
392229497776360290626216344645969973084223252179595642738081
and
486833048021476685735660940268838422260336823423183781570249.
Minimum indices 38 and 74 (zero based), giving 0.02393978868 and 0.02971393115; the W tail bounds were 0.00000592498029 and 0.00001144669188. These are **unnormalized certificate margins**, not measured physical gaps or optimal constants. A rejection control (48,128,7/10,13) failed with nonzero process status; failure alone would not disprove a proposed bound. No simulation or sampling is used to infer positivity between cells.

## 5. Mixed states and the partial four-level result

N is convex by the triangle inequality. D is concave: write (∫√Q)²=∬√(Q(r)Q(s))dr ds; the nonnegative geometric mean is jointly concave (Cauchy–Schwarz), and the Husimi density depends linearly on ρ. Thus each pure strict bound on one of the two blocks extends to every mixed state in that block by spectral decomposition. Moreover N≥0 by W normalization, so D≥0 on each block for which a positive-constant estimate is known.

If ρ commutes with Fock parity and uses only levels 0–3, its even and odd sectors are a convex mixture on spans {0,2} and {1,3}. The former satisfies the 3/4 bound by [#188](https://github.com/jpbruneton/open_quantum_problems/issues/188); the latter satisfies the strict 9/10 bound above. Convexity/concavity gives N≤(9/10)D. Any nonvacuum term makes the inequality strict; vacuum gives N=D=0.

For an arbitrary input σ on levels 0–3 define Tλ(σ)=λσ+(1−λ)diagσ, where diag is taken in the Fock basis. For 0≤λ≤(√13−1)/6, let diagonal filters be
- A=√λ diag(1,1,1,0);
- B_i=√(1−λ)|i⟩⟨i|+[λ/√(1−λ)]|3⟩⟨3| for i=0,1,2;
- C=√(1−3λ²/(1−λ))|3⟩⟨3|.

The radicand is nonnegative precisely over the stated physical interval. On a diagonal element i<3 the squared coefficients sum to λ+(1−λ)=1; on 3 they sum to 3λ²/(1−λ)+1−3λ²/(1−λ)=1. For off-diagonal elements i,j<3 the common A supplies λ; for i,3 only B_i supplies λ. Thus summing KσK† over these filters is exactly Tλ, not an approximation. The positive summands divided by their traces give a convex ensemble. A lives on the previously treated first three levels, B₀ on the {0,3} block of [#165](https://github.com/jpbruneton/open_quantum_problems/issues/165), B₁,B₂ on the newly certified blocks, C on |3⟩. Use N≤D separately and the preceding mixture inequalities. All nonvacuum summands have strict N<D, so equality occurs only for vacuum. No 9/10 statement is inferred for the B₀ block. The threshold is a sufficient condition for this construction, not a necessary one for F19. Parity-preserving states may have full coherence within each parity sector; the uniform-dephasing corollary is a different class that allows cross-parity coherences as well. General coherent four-level inputs are still unresolved.
