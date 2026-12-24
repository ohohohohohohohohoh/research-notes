# Gaussian dual: strict all-rank contraction on the vacuum-orthogonal sector
Private research, 2026-12-23. This proves a necessary Gaussian-weight comparison on all states without a vacuum component, not F19 for arbitrary states or variational weights.

Write E₂(f)=Σ_{n≥0} 2^n|c_n|² and J(f)=∫|W_f|. For fixed reference vacuum,
  c₀=0 implies J(f) ≤ κ E₂(f),  κ=1252435890848345571307873171633 / 1267650600228229401496703205376 < 0.989.
The cutoff is on neither the state nor the occupation number. If E₂=∞ the inequality is vacuous; otherwise begin with polynomials and pass to the weighted norm limit.

## Tail with at least two zeros in Fock coefficients
If h only has n≥2, put q=E₂(h), d_n=2^{n/2}c_n/√q. Under the standard normalization H=(1/2)∫|⟨z|h⟩|d²z/π, angular Cauchy gives H/√q≤∫₀∞e^{-t}√M(t)dt, M(t)=Σ_{n≥2}|d_n|²t^n/n!. The tangent of sqrt at t²/2 gives integral ≤1/(2√2)+(1/√2)Σ|d_n|²/n ≤1/√2. By the published working general weak constant √2 (Nistal proposition cited by OQM), J(h)≤√2 H(h)²≤q/√2. No unpublished improvement of the weak constant is required. Source: https://openquantumproblems.com/p/F19 (progress section, Nistal); original conjecture https://arxiv.org/abs/2611.30969 .

## Angular bound over every possible high component
Normalize E₂(f)=1 and write f=a|1⟩+h, |a|²=(1−q)/2=:A. With w=2z a complex random variable of independent standard real/imag parts under the vacuum Wigner measure, t=|w|²/2 has exponential density. The Wigner symbol for |1⟩ divided by W₀ is 2t−1. The cross symbol of |n⟩⟨1| is w^{n−1}(|w|²−n)/√(n!), or its complex conjugate according to convention. For n≥2 these have distinct strictly positive angular frequencies (or all strictly negative). Their weighted sum B has angular mean zero, and average (Re B)²=half the average |B|². Triangle handles W_h; angular Cauchy handles the sum of the diagonal |1⟩ term with its cross terms. Therefore
   J(f)≤q/√2 +∫₀∞e^{-t}√{ A²(2t−1)²+A q m(t)} dt,
   m(t)=sup_{n≥2} t^{n−1}(2t−n)²/n!.
There is no assumption about high-mode phases. The inequality follows by using the weights |d_n|² to upper bound the angular square by the supremum over n.

## Integer certificate
verify_gaussian_weight_vac_orth.js is standalone Node, no packages/network/I/O. SHA-256: 0F04BC215932FB51CCE5198058B3B5372582885E17C5CB7B77213520825A0433. All arithmetic used for inequalities is BigInt with outward upper rounding at scale 2^100. It divides q∈[0,1] into 100 bins and t∈[0,32] into 4096 bins of width 1/128. For each t cell and n=2,…,128 use the upper endpoint for t^{n−1} and the larger endpoint value of the convex (2t−n)². The ratio of true successive terms at n≥128 and t≤32 is t/(n+1)·((n+1−2t)/(n−2t))²≤(32/129)(65/64)²<1, so there can be no larger term past 128. For q bin [l,u], use (1−l)/2 and u. The exponential at a left endpoint is upper bounded by repeated interval multiplication by its degree-four upper Taylor polynomial for e^{-1/128}. In all cells square roots are upper integer square roots.

For t≥32, m(t)≤Σ_{n≥2} t^{n−1}(2t−n)²/n!=(1+t)e^t−4t²−1≤(1+t)e^t. Thus uniform tail ≤33e^(−32)+70e^(−16)/√33<10⁻⁵, using A≤1/2, √(Aq)≤1, 2t−1≤2t and √(1+t)≤(1+t)/√33 there. The code adds 10⁻⁵ to every final upper. Worst q bin [.68,.69] reproduces the displayed κ, strictly less than 0.989. A deliberately tightened acceptance threshold .98 is not certified by this procedure (it is not a counterexample to .98). Confirmed in separate native Windows and hosted runs.

## Consequence for general f and sign σ=1−2·1_E
In 2^{-N/2} compressed coordinates, every real |σ|≤1 has upper compression on the vacuum orthogonal subspace ≤κ I. The earlier Gaussian-weight Schur inequality and E|F_h|²=E₂(h) show full p₀ sign dominance if 2∥P_nonconstant 1_E∥²/p ≤1−κ, where p is the Gaussian mass of E, P_nonconstant the holomorphic nonconstant orthogonal projection. Because 1_E is real, its holomorphic and antiholomorphic nonconstant projections have equal norm and are orthogonal, so 2∥P_nonconstant 1_E∥² ≤p(1−p). In particular p≥κ suffices without restrictions on f, as do radial E where that projection vanishes. The separately proved small-p lemma covers p sufficiently tiny; the intervening p range and arbitrary non-Gaussian variational weights remain unsolved. The all-rank vacuum-orthogonal estimate alone does not imply J≤H².