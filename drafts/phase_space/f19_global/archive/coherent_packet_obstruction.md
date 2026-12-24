# F19: a bounded-family obstruction to one-mode coherent-packet counterexamples
**Analytic working note, 2026-12-23. Not a proof for all one-mode states.**
In coherent-amplitude coordinates z=(x+ip)/sqrt(2), Wigner densities are integrated in d²z, the vacuum density is W0=(2/pi)exp(-2|z|²), and A(f)=(2pi)^-1 ∫ |<z|f>| d²z. For normalized f, F19 asks whether ||W_f||_1 ≤ A(f)^2. The following results concern ordinary, unsqueezed coherent packets; the squeezed scan is exploratory only.

## Proposition
Fix an integer M≥1 and R<∞. Let f be any normalized linear combination of at most M coherent states whose centers are in some disk of radius R (the disk's center is arbitrary). Set t²=1−max_z |<z|f>|². Uniformly throughout this family as t ↓ 0,
1. ||W_f||_1−1 = o(t^j) for every fixed j>0;
2. A(f)^2 ≥ 1+t²−O_(M,R)(t³).
Consequently the sharp F19 inequality holds strictly in a uniform neighborhood of the coherent orbit in this family, except at the coherent states themselves.

## Proof
A common displacement and rotation of phase preserve both functionals and t. Start with packet centers β_j in |β|≤R. For a normalized h in their span, write s_n=√(n!) <n|h>=Σ d_j β_j^n, absorbing exp(−|β_j|²/2) into d_j. The characteristic polynomial ∏(X−β_j) yields for all n≥m the linear recurrence with coefficients bounded by binom(m,k) R^k for lag k. The values up to n<m satisfy |s_n|≤√(n!). Thus all |s_n|≤K D^n, where K=√((M−1)!) and D=2M max(1,R): induction uses (1+R/D)^m−1<1. This holds without bounds on the coefficients d_j or on center separation, crucial in destructive superpositions.

Write F_h(w)=Σ s_n w^n/n!. Then |F_h(w)|≤K exp(D|w|). Since |<z|h>|=exp(−|z|²/2)|F_h(conj z)|, whenever the maximum is ≥1/2 it is attained with |z|≤S for some S=S(M,R). Recenter at one such maximizer. Write f=a|0>+t h with a=√(1−t²) positive; h is normalized if t>0. Orthogonality gives h_0=0. The vanishing two real derivatives of exp(−|z|²)|F_f(conj z)|² at z=0 give h_1=0. This new h is a combination of at most M+1 coherent packets in |z|≤R+S (the subtracted vacuum counts as one packet), so the preceding bounds hold with new uniform constants K,D.

The displaced-parity coherent kernel or direct Gaussian integration gives the exact series
W_hh(z)/W0(z) = Σ_{p,q,k≥0} (-1)^k s_(p+k) conj(s_(q+k)) (2 conj z)^p (2z)^q / (p!q!k!).
Indeed insert the exponential sums into exp(2 conj(z)β+2z conj(γ)−β conj(γ)). Absolute convergence follows from the bounds on the s's. Therefore |W_hh|/W0≤K²exp(D²+4D|z|), and |W_h0|/W0≤K exp(2D|z|). On |z|≤B√log(1/t), for any fixed B, W_f/W0 ≥ a²−2at Kexp(2D|z|)−t²K²exp(D²+4D|z|)>0 once t is small enough. The signed density integrates to 1. The exterior absolute integral is O(exp(−2B²log(1/t)+O_(B,M,R)(√log(1/t)+loglog(1/t)))). Thus ||W_f||_1−1=2∫(−W_f)_+ is smaller than any fixed power of t, uniformly.

To bound A, let Z have circular density exp(−|z|²/2)/(2pi). With H=F_h(Z), E H=E H²=0 (analytic power series, no constant term); E|H|²=Σ 2^n|h_n|² by angular orthogonality. The bound on F_h gives uniform E|H|³. The identity |1+w|=1+Re w+(Im w)²/2+O(|w|³) holds globally (Taylor at |w|≤1/2, trivial polynomial bound elsewhere). Apply this to w=(t/a)H and square the expectation:
A(f)^2=a²+(t²/2)Σ 2^n |h_n|²+O_(M,R)(t³).
All h coefficients begin at n=2, so the sum is ≥4. This proves the claim.

## Consequence: two or three coalescing coherent packets
There exists r_3>0 such that all normalized superpositions of at most three coherent packets in a disk of radius r_3 satisfy sharp F19; equality only if the state itself is coherent. This statement gives no numerical value for r_3.
Otherwise translate a violating/noncoherent-equality sequence into disks of radii r→0. Pass to a subsequence with fixed number m≤3. For every fixed n≥m, the recurrence gives |s_n|≤Σ binom(m,k)r^k √((n−k)!)→0. For all n there is the preceding fixed exponential majorant (e.g. R=1). The first three Fock coefficients have a convergent subsequence; the majorant makes the states converge in Hilbert norm to a *normalized* state in span{|0>,|1>,|2>}. The same bounds give convergence of A and of the Wigner L¹ norm (pointwise kernel series by domination, then Gaussian envelopes). If the limit is nonvacuum the strict three-level theorem from OQM #188 gives a positive margin, a contradiction. If it is the vacuum, then t→0 and the proposition applies, also a contradiction. The reliance on the external three-level result is explicit; it is a public computer-assisted theorem, not re-certified by this note. For at most two packets one can use Kim’s vacuum-plus-one-photon bound instead.

## Why a fixed packet count matters
For any Fock polynomial Σ_(k<m) f_k|k> and r>0, put m packet centers at the vertices r e^(2pi i j/m). Choose the m coefficients d_j by inverse DFT so that Σ_j d_j e^(2pi i jk/m)=√(k!) f_k/r^k. This realizes exactly the first m Fock coefficients. The tail coefficients are f_(k+ℓm)=f_k r^(ℓm)√(k!/(k+ℓm)!) for ℓ≥1. Hence the tail tends to zero in the coherent-amplitude integral as r→0; e.g. A(|n>)=2^(n/2)Γ(1+n/2)/√(n!) and the weighted coefficient series converges absolutely and shrinks to zero for each fixed m. Wigner-L¹ convergence follows from the cross-Wigner continuity inequality of Nistal or from Gaussian domination for the exactly bounded s_n. Thus an arbitrary-rank tiny polygon could transport any strict finite-Fock counterexample. A small physical radius alone is not a globally simplifying assumption.

## Context and reproduction
- OQM F19 https://openquantumproblems.com/p/F19 ; original conjecture https://arxiv.org/abs/2611.30969
- Three-level strictness https://github.com/jpbruneton/open_quantum_problems/issues/188 ; two-packet large-separation range https://github.com/jpbruneton/open_quantum_problems/issues/165 .
- Previous all-states local working draft, not accepted by OQM pending review: https://github.com/jpbruneton/open_quantum_problems/issues/183 . This note supplies an elementary bounded-rank argument and a stronger rate for that class, not a priority claim for general local maximality.
- The accompanying JS/JSON files contain exploratory square-grid quadrature, not intervals or a formal counterexample search. No public submission; intermediate separations (and arbitrary rank/state) remain open.
