# F19: Wigner–Husimi inequality for all single-mode states

**Wenrui Ma (University of Chinese Academy of Sciences, UCAS) · 24 December 2026.** AI-assisted mathematical research, stage-one working record. No peer-reviewed publication or independently externally certified global sharp proof is claimed.

## Problem and status

We use the physical units `[x,p]=i`, with phase-space measure `dx dp`, normalized Wigner density `Wρ` and Husimi density `Qρ(r)=〈r|ρ|r〉/(2π)`. Define

```
J(ρ) = ∫ |Wρ(r)| dr
T(ρ) = (∫ √Qρ(r) dr)^2/(8π)
S = supρ J(ρ)/T(ρ)
```

The supremum is over single-mode density operators with finite T. [Open Quantum Problems F19](https://openquantumproblems.com/p/F19) asks whether S=1 with coherent states as the only equality cases. The coherent vacuum has J=T=1; displacement invariance gives every coherent state as an equality example. The conjecture is stated in [Gagatsos, arXiv:2611.30969](https://arxiv.org/abs/2611.30969). The OQM catalogue records [Nistal's bilinear estimate](https://github.com/n1stal/conjecture-lab/blob/9c7da374c9c38715e5515e878fde47b40592238a/research/f19-wigner-husimi/paper/paper.tex), which gives S≤√2.

Our latest internally cross-checked working bound is **1 ≤ S < 1.117420** for all single-mode pure and mixed states. The sharp endpoint is unresolved: no rigorous physical counterexample with J>T was found. The 1.117420 bound is a reported working result, not yet a self-contained public certificate in this commit. We include an earlier complete analytic argument giving S≤√(229/128)≈1.3375584 below, and preserve the exact names and hashes of the stronger proof and computational certificate for subsequent transfer.

- [Research process, mathematical branches, and negative results](RESEARCH_PROCESS.md)
- [Analytic intermediate global bound and proof](INTEGRATED_PARITY_BOUND.md)

## Main progress

1. An all-state uniform upper bound, obtained by combining equal-input beam-splitter parity, a heat-flow inequality, radial phase dual test functions, and a finite rational certificate. The last certificate covers 5,050 continuum parameter cells and 17,857 outward-enclosed vertices. It establishes a squared upper envelope 1.248625999946 < (1.117420)^2. The certificate and accompanying proof require publication before an external reader can independently verify the stronger constant.
2. Existence of a maximizer and compactness modulo Weyl displacement, with finite exponential localization and an effective Fock truncation estimate. This reduces the search for a strict violation to a genuinely physical, localized extremizing state; it does not classify maximizers.
3. The sharp bound on several restricted state families and large effective Husimi area (T≥4700), and exact strong-localization asymptotics for arbitrary finite-Husimi-norm noncoherent pure states, including infinitely many Bargmann zeros. These results control an endpoint of a localization flow but not its entire intermediate scale.
4. A collection of explicit obstructions showing why certain relaxed purity constraints, pointwise estimates, fixed-generator sign estimates, and finite families of stationary conditions are insufficient. None is a counterexample to F19 itself.

## Pure states suffice for the non-strict inequality

For a countable spectral mixture ρ=∑ p_j |ψ_j〉〈ψ_j|, Wigner linearity and the triangle inequality give J(ρ)≤∑p_j J(ψ_j). The geometric mean of two nonnegative numbers is concave: for each pair r,s,

```
√[(∑p_j Q_j(r))(∑p_j Q_j(s))] ≥ ∑p_j √[Q_j(r)Q_j(s)].
```

Integration of the nonnegative integrands yields T(ρ)≥∑p_j T(ψ_j). Consequently any uniform pure-state bound J≤C T extends to all mixtures with finite T, without an energy cutoff. Equality requires separate analysis.

## Outstanding mathematical question

The next decisive step would be a genuinely rank-one, phase-sensitive intermediate-scale inequality for the actual signed Wigner geometry, or a rigorously verified state with J>T. Numerically small improvements to a non-sharp constant do not establish S=1. In particular an auxiliary-generator failure or a relaxed two-mode vector outside the physical equal-copy constraint is not an F19 counterexample.

**Archive status:** this initial public record includes the stage summary, the process log and an independently reviewed intermediate analytic proof. The full subsequent mathematical proofs and verification scripts have been preserved separately; they are not yet included in this public directory. See the evidence manifest in the process log. No claim of novelty or priority beyond the cited literature is made before review.
