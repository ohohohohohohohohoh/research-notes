# Adaptive Gaussian readout of a pair: the off-diagonal ratio can always be recovered

This is a conditional-state statement for a *single Gaussian pair*, not a proof of a full score budget or of F19. It complements SQUEEZED_PAIR_SCORE_TRANSFER_OBSTRUCTION.md. Write a pure normalized Gaussian in Bargmann form as a displaced exp(γz²/2) with |γ|<1. Its one-mode ratio R=J/H² equals √(1−|γ|²) irrespective of displacement. For widely separated packets with parameters γ₁,γ₂ the corresponding nodal-to-score interference ratio is (2/π)√|1−γ₁ conjugate(γ₂)|.

At a balanced splitter, project the *relative* mode onto a displaced squeezed Gaussian with parameter t, |t|<1. Let G=(γ₁+γ₂)/2 and C=(γ₁−γ₂)/2. At fixed outcome, the center mode remains a pure Gaussian with parameter

    γ_out = G + C² conjugate(t)/(1−G conjugate(t)).

Indeed the two-variable Bargmann exponent is G(z²+w²)/2+Czw plus linear terms; completing the Gaussian overlap in w changes the quadratic z coefficient as stated. Input displacements and the measured outcome change only the linear coefficient and scalar. Thus the maximal R over Gaussian seeds is √(1−m²), where m is the distance from the origin to the closed image disk:

    m=[ |G+conjugate(G) C²/(1−|G|²)| − |C|²/(1−|G|²) ]₊.

Boundary points may require the limiting homodyne measurement; all strict inequalities below are reachable at finite squeeze.

**Universal estimate.** One has 1−m² ≥ ½ |1−γ₁ conjugate(γ₂)|, with sharp uniform constant 1/2. To see this, rotate so G is real nonnegative and put h=1−G², x=|C|²/h≤1, y=(Im C)²/h. For m>0:

    m+x=G√((1+x)²−4y),
    |1−γ₁ conjugate(γ₂)|²=h[(1+x)²−(m+x)²].

Furthermore m≤G(1+x)−x, hence 1−m≥(1+x)(1−G). It follows that

    (1−m²)²/|1−γ₁ conjugate(γ₂)|²
      =(1−m)(1+m)²/[h(1+m+2x)]
      ≥(1+x)(1+m)²/[(1+G)(1+m+2x)] ≥ 1/3.

The last estimate uses m≥0, G≤1 and x≤1. For m=0 simply use |1−γ₁ conjugate(γ₂)|≤2. The pair γ₁=−γ₂ approaching the unit circle attains the limiting ratio 1/2. Since 1/√2>2/π, every fixed physical pair has a finite Gaussian measurement seed whose outgoing center-mode R exceeds its nodal-interference ratio. For γ₁=.95+.30i and γ₂=.95−.30i the ordinary (t=0) choice fails; an adaptive seed repairs that ratio.

**Boundary of this result.** It does not prove that a coherent-amplitude score budget established for ordinary heterodyne readout survives a squeezed or outcome-adaptive readout. Nor does it allow selecting different global instruments on overlapping superpositions without cost. These two questions, and interference of non-Gaussian packets, remain open.