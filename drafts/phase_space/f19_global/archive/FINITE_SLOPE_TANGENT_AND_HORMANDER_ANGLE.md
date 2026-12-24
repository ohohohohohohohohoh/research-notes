# Every finite exponential-moment boundary produces a genuine tangent; a weighted d-bar angle bound

Independent F19 working note, December 23, 2026. Lab complex coordinate z = x+iy, dμ = d²z/(2π). For an entire F let a_F = |F| exp(−|z|²/2) and H(F)=∫a_F dμ. Let J be the Wigner L1 norm, S = sup J/H², κ=2√2/π. Assume F is an actual global optimizer. Constants below refer to the lab chart, not the physical (q,p) chart. These are necessary conditions, not a proof of the conjecture S=1.

## 1. A genuine boundary tangent (no Fock translation compactness assumed)

Put K = int{b in R² : ∫ a_F(z) exp(b·z) dμ < ∞}. It is convex; the existing optimizer-tail theorem places zero in its interior. Let b be any finite boundary point. Set β=b_x−i b_y and G=exp(β z) F. For every δ>0 one has ∫a_G exp(−δ|z|) dμ<∞: take (1−η)b inside K with η|b|≤δ. Consequently u=a_G satisfies u(z)≤Cδ exp(δ|z|) for every δ>0. Indeed the displaced holomorphic mean-value inequality gives a_F(z)≤C ∫_{|v|≤1}a_F(z+v)dμ(v), applicable to any entire F including G. Conversely there is no uniform estimate u(z)≤C exp(−δ|z|) at any δ>0; it would place b in the interior of the moment domain.

For j=1,2,… select x_j arbitrarily remote with u(x_j)≥exp(−|x_j|/(2j)), so remote that exp(|x_j|/(2j)−1)>sup_{|w|≤j}u(w). This is possible for each j by the preceding lack of exponential decay (use rate 1/(2j)). Maximize u(w) exp(−|w−x_j|/j) over w. The max exists by the subexponential bound, compares favorably with u(x_j), and its maximizer y_j has |y_j|>j. The triangle inequality gives u(y_j+v)/u(y_j)≤exp(|v|/j) on the entire plane. The functions magnetic-translated from G by D(−y_j) and scalar-normalized to take the value 1 at zero thus admit a locally uniformly convergent subsequence to an entire G₀ with G₀(0)=1 and a_G₀(v)≤1 on the plane. The same normalized (at zero) Weyl translates of the ORIGINAL F converge locally uniformly to h(v)=exp(−βv)G₀(v). Hence a_h(v)exp(b·v)≤1, with equality at v=0. In particular G₀′(0)=0 and h′(0)=−β. This works even when the moment exactly at b is finite; we do not require a pole of the mgf. Taking a further subsequence, any limit v of y_j/|y_j| supports K at b: log u(y_j)≥−|x_j|/(2j)+|x_j−y_j|/j≥−|y_j|/(2j), whereas for c∈K, a_F(y)exp(c·y) is bounded by the same submean argument. Thus (c−b)·v≤0 for all c∈K.

An immediate dichotomy: a state with 0 in K that has NO nonzero scalar-normalized remote Weyl/Bargmann tangent must have K=R², hence all linear exponential moments. The older cosh example with no such tangents has precisely this latter behavior.

## 2. An H-dual twist bound for any tempered entire field (no optimization here)

For nonzero h define ℓ_h(g)=∫ exp(−|z|²/2) conjugate(ph h(z)) g(z) dμ. Suppose h=exp(−βz)G₀, with G₀ nonzero entire and a_G₀ of subexponential radial growth (in particular bounded). Then
    ||ℓ_h||_{H*} ≥ cos(|β|/√2)   if |β|<π/√2.
Rotate so β=b≥0 is real. For 0<ε<1 introduce w=exp(−ε√(1+|z|²)) and Φ=|z|²/2+log|G₀|+log w. In complex-normalized derivatives ∂=(∂x−i∂y)/2, the distributional curvature ∂∂bar Φ≥c_ε=(1−ε)/2: log|G₀| is subharmonic and Δ√(1+|z|²)≤2. In X=L²(e^{-Φ}dμ) let E_λ be the closed subspace of distributional solutions of (∂bar−λ)v=0. The weighted d-bar minimum-distance estimate is
    dist_X(v,E_λ) ≤ ||(∂bar−λ)v||_X / √c_ε.
For λ=0 this is Hörmander's one-dimensional estimate; for λ≠0 conjugate by the unit-modulus multiplier exp(λ conjugate(z)−conjugate(λ)z). The singular weight is permitted by monotone smoothing: replace log|G₀| by (1/2)log(|G₀|²+η), keep the same lower curvature, use weak compactness in each less singular space, and then monotone convergence as η↓0. Distributional convergence follows from weighted local L² control. No global lower bound on |G₀| is needed.

Set v=w exp(−iby) G₀, Mε=∫w a_G₀ dμ, so ||v||_X²=Mε and ℓ_h(g)=<v,g>_X for entire g in E₀ (inner product conjugates the first slot). For every g∈E₀ weighted Cauchy-Schwarz gives H(g)≤√Mε ||g||_X, since ∫ exp(−|z|²+Φ)dμ=Mε. Such g is indeed in the finite-H class of physical wavefunctions: holomorphic and H finite implies bounded coherent envelope by local submean, hence finite Fock L². Taking g equal to the orthogonal projection of v to E₀ gives
    ||ℓ_h||_{H*} ≥ ||proj_{E₀}v||_X / ||v||_X.

Because ∂bar exp(−iby)=(b/2)exp(−iby) and |∂bar log w|≤ε/2, the angle between v and E_{b/2} is at most arcsin(ε/(2√c_ε)) (use ε sufficiently small). A unit element of E_λ makes angle at most arcsin(|λ−λ'|/√c_ε) with E_λ' when the argument is <1, by the same d-bar estimate. Subdivide the segment b/2→0 into N equal pieces, project and renormalize the vector at each step (choose the usual orthogonal projection phase, so each consecutive inner product is real positive). The triangle inequality for unit vectors in the underlying real Hilbert sphere bounds the final angle from v by
    arcsin(ε/(2√c_ε)) + N arcsin(b/(2N√c_ε)).
First N→∞, then ε↓0. For b<π/√2 this is eventually <π/2 and yields the claimed cosine lower bound. No closeness of the complex phase field to a single vacuum phase is assumed.

## 3. Optimizer implication and limitation

The remote Euler/tangent theorem already proved for actual maxima gives ||ℓ_h||_{H*}≤κ/S for every nonzero remote F-tangent. Apply it to the tangent from §1. Every finite boundary vector obeys
    |b| ≥ √2 arccos(κ/S).
Thus ∫a_F exp(t|z|) dμ is finite for every t<√2 arccos(κ/S), by taking a finite directional net of slightly larger exponent strictly inside K. Uniform over all S≥1, this covers t<0.6368211990141004 in the lab chart. This note proves finiteness at each actual optimizer, not a numerical uniform prefactor or endpoint integrability. The quantitative criterion uses only one-sided peak normalization, the full Euler identity and the sharp real-cross escape bound. It is sharper than 0.547 from magnetic-dilation alone, but cannot by itself make the tail Gaussian: the possible nonphysical local tangent G₀=exp(z²/2) has exact ||ℓ_{exp(−bz)G₀}||=exp(−b²/4) (see magnetic dilation note), already permitted at b≥0.6481021987602946 when S=1. No assertion that this tangent is realized by a maximizer.

Reference for the weighted estimate: L. Hörmander, “L² estimates and existence theorems for the ∂bar operator,” Acta Mathematica 113 (1965), 89–152. A precise singular-weight statement appears in Z. Błocki, https://gamma.im.uj.edu.pl/~blocki/publ/const.pdf, equation (3) and discussion. Shared prerequisites: REMOTE_BARGMANN_PHASE_TANGENTS_AT_GLOBAL_MAXIMA.md and MAGNETIC_DILATION_EXPONENTIAL_TAIL_THRESHOLD.md.