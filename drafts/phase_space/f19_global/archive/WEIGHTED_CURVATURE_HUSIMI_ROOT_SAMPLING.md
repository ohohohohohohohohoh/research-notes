# A conditional curvature identity at a global F19 extremizer

Working reduction. This is not a proof of J≤H².

Use dμ(z)=d²z/π and normalize the pure input f. Its Husimi density is p(u)=exp(−|u|²)|F(u)|², where F is its analytic Bargmann function; ∫p dμ=1. Let A=∫√p dμ=2H(f), and let the probability law ν have density √p/A with respect to μ. Let s=(u+v)/√2, d=(u−v)/√2. Split two copies onto a balanced beam splitter; η_s is the unnormalized state on the relative mode upon projecting the center on coherent state s. Write m_s=||η_s|| and C_s(d)=|⟨d|η_s/m_s⟩| when m_s>0, zero otherwise.

The balanced splitter sends coherent products to coherent products. Therefore p(u)p(v)=m_s² C_s(d)², with m_s²=∫p((s+d)/√2)p((s−d)/√2)dμ(d). The orthogonal Jacobian is one. For any nonnegative measurable K, with zero integrand when m_s=0, one has exactly

∫∫ p(u)p(v) K/m_s dμ(u)dμ(v) = A² E_{ν⊗ν}[C_s(d) K].

This is a useful expression of the physical weight. In the Carleman-curvature remainder one takes ℓ(u)=(log F)″(u), and K(u,v)=∫_{|w|≤|u−v|} G(|w|²|ℓ(u)+ℓ(v)|/4) dγ(w); G(x)=x²/4 for x≤2 and x−1 for x≥2; γ is the standard two-real-dimensional Gaussian. Zeros form null sets. In particular, retaining 1/m_s does not amount to taking IID expectations under p. A well-separated satellite whose Husimi p mass is order ε² has order ε mass under the root-Husimi ν (for a fixed translated shape). Conditional amplitude C_s cannot be replaced by a universal positive lower bound.

At a full squeeze-stationary extremizer satisfying the integrability hypotheses in OPTIMIZER_SQUEEZE_SCORE_ISOTROPY.md, score isotropy gives Eν[(F′/F−z̄)²]=0. Integrating the complex derivative of √p (F′/F−z̄) by parts gives Eν ℓ=−½ Eν[(F′/F−z̄)²]=0. For a zero of order m≥1, √p=O(rᵐ), F′/F−z̄=O(1/r), ℓ=O(1/r²); the singular terms are integrable against √p, and the circle boundary is O(rᵐ). The cited cutoff argument handles infinity. Consequently, for independent U,V∼ν and c≥0, conditional Jensen for the convex radial map z↦G(c|z|) gives E G(c|ℓ(U)+ℓ(V)|)≥E G(c|ℓ(U)|). This last inequality is unweighted: the actual C_s(d) and separation cutoff in K depend jointly on U,V, so Jensen does not prove the desired global estimate.

Sources for problem and conventions: https://openquantumproblems.com/p/F19 and https://arxiv.org/abs/2611.30969 .