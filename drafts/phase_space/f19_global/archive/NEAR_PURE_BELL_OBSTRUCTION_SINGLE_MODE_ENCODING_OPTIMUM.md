# Exact optimization of single-mode encodings of the rank-two Bell counterexample

Private F19 note. Use M(f)=||f||_2^2, H(f)=E|F(Z)| for independent N(0,1) real/imaginary parts of Z, T=H^2, J=||W_f||_1. Fix 1/2<k<1 and let t>0 tend to zero. The preceding MATCHED_COPY_BELL_POSITIVE_CONE_AND_NEAR_PURE_GAP.md proved that the positive mixed operator |psi><psi|+k t^4 |1><1|, psi=|0>+t|1>, strictly violates a rank-relaxed Bell comparison, not F19. Here we resolve what happens if one restores purity in one physical mode while retaining the dominant branch. Nothing in this note proves F19 for arbitrary states.

## Arbitrary orthogonal flag: optimum exactly one

The two orthogonally flagged branches of the genuine purification (psi, sqrt(k)t^2 |1>) can be embedded isometrically back into one mode retaining the first branch (up to a single common displacement/rotation) by selecting a unit vector g orthogonal to psi. This means preparation of a new pure state, not tracing out the flag or claiming that a pure state gives the same rank-two density operator. Every resulting vector is f=psi+sqrt(k)t^2 g. Even allowing nonorthogonal g or t-dependent g of unbounded energy leaves normalized f uniformly close in Hilbert norm to vacuum since ||f-|0>||<=t+sqrt(k)t^2. By the proved rank-free trace-neighborhood theorem (TRACE_BOUNDARY_OPTIMAL_ESCAPE.md), J/T<=1 uniformly for all these states at sufficiently small t. A state with infinite H cannot furnish a finite-target violation. This argument also covers arbitrary relative phases, arbitrarily many orthogonal flags of prescribed TOTAL squared norm k t^4, and flags with no energy cutoff. A common non-passive arbitrary unitary that changes the main branch as well is not included: such encodings map even a single vector to whatever target state one chooses, making their unrestricted optimization precisely the original F19 problem.

In fact the supremum over orthogonal unit flags is EXACTLY 1 for each sufficiently small fixed t. For a real parameter a take the unnormalized coherent vector E_a(z)=exp(az) and C=(1+t^2)/(1+ta). Then r=C E_a-psi is orthogonal to psi and
  ||r||^2=(1+t^2)^2 exp(a^2)/(1+ta)^2-(1+t^2).
At a=t this is exp(t^2)-1-t^2=t^4/2+O(t^6). At a=t+b t^2 it equals (1/2+b^2)t^4+o(t^4) for fixed real b: the order-t^2 residual has only Fock coefficients b at n=1 and 1/sqrt(2) at n=2. Choose b^2>k-1/2. Continuity gives a real a(t) with ||r||^2=k t^4. The unit admissible flag g=r/(sqrt(k)t^2) makes f EXACTLY coherent. This explains geometrically the mixed Bell threshold k>1/2: sufficient second-order Hilbert amplitude to restore the curved coherent manifold, not evidence that it can be exceeded. Exact convex decompositions of the original rank-two matrix, rather than isometric re-encodings, cannot involve higher Hermite levels at all (positive summands lie in its support); these vectors are already covered by the stellar-rank-one result.

## Canonical spatial/phase tagging is strictly worse, with an explicit quartic gap

Set f_{t,a,theta}=psi+sqrt(k)t^2 e^{i theta}D(a)|1>, allowing arbitrary complex a (both position and momentum separation), with no orthogonality assumed. Then the infimum of the *unnormalized* gap obeys
  lim_{t->0} inf_{a,theta} (T(f)-J(f))/t^4 = min_{a,theta} Q_k(a,theta) > 0.
Only fixed-shape displaced one-photon flags are in this formula. In particular no slowly growing, critically growing or very rapidly growing displacement can recycle the mixed rank-two violation. The original sharp locally proved estimate, not a global F19 assumption, is used below for escaping tags. For the normalized vector, the leading coefficient is unchanged since M(f)->1 uniformly.

For bounded a, remove the common displacement by D(-t); the untaged core becomes exp(-t^2/2-tz)[1+t(z+t)] = 1+t^2(1/2-z^2/2)+O(t^3). On compact tag parameter sets these expansions hold also in L2(dgamma_2), dgamma_2=e^{-|z|^2/2}d^2z/(2pi), by Gaussian domination of exponential-polynomial derivatives. If F_t=1+t^2 R_t, R_t->R in this space, direct expansion yields
  (H(F_t)^2-M(F_t))/t^4 -> sum_{n>=2}(2^{n-1}-1) |R_n|^2
where R_n are normalized Fock coefficients (R=sum R_n z^n/sqrt(n!)). To check even if R_t-R is not o(t^2), subtract 1+2t^2 Re E R_t exactly in both squares. The scalar |1+u|-1-Re u lies between 0 and |u|^2/2, using sqrt(1+x)<=1+x/2; after division by t^4 its mean tends to E(Im R)^2/2 by uniform integrability. Now E R_t=R_{t,0}, E R^2=R_0^2, and E|R|^2=sum 2^n |R_n|^2. Linear terms and the coefficient at n=0,1 vanish from the stated difference.

In the same bounded set of (a,theta), J-M=o(t^K) for every fixed K. Indeed W_f/W_0-1 is a finite sum of polynomials of bounded degree times exponentials of real-linear or imaginary-linear forms with bounded coefficients, times O(t); consequently it is bounded by Ct(1+|z|)^C exp(C|z|). Inside a disk c log(1/t) with c sufficiently small this is o(1), so W_f>0. The Gaussian tails of all those terms give o(t^K) on the complement. This proves the claimed quartic asymptotic on bounded tag sets.

Write g_n=sqrt(k)e^{i theta}<n|D(a)|1>. Then
  Q_k=sum_{n>=2}(2^{n-1}-1)|g_n-delta_{n2}/sqrt(2)|^2
   = 1/2 + k[(2+s)exp(s)/2-1+s exp(-s)/2]
       -2 sqrt(k)exp(-s/2)(1-s/2) Re(e^{i theta}a),     s=|a|^2.
The second identity follows from the Bargmann function (z-conjugate(a))exp(az-s/2): sum 2^n |g_n|^2=k(2+s)exp(s). The sum is strictly positive for each a: if a=0 the tag has no n=2, and if a!=0 it has infinitely many nonzero higher coefficients. The explicit expression goes to infinity as |a| grows. It is continuous and hence has positive attained minimum.

### Why a(t) tending to infinity also fails

Work in the D(-t) frame, absorb the Weyl phase in theta, and write a'=a-t. The transformed core F_core is the one displayed above, and the tag has Bargmann function G(z)=sqrt(k)e^{i theta'}(z-conjugate(a'))exp(a'z-|a'|^2/2). Put h_t=(F_t-1)/t^2. Its ordinary Hilbert norm is uniformly bounded. For t sufficiently small, the core remainder satisfies
  |(F_core(z)-1)/t^2| <= C(1+|z|)^3 exp(t|z|).
This follows either from Taylor with integral remainder or expanding the displayed exponential. On the tag patch z=conjugate(a')+v, 1<=|v|<=2, the raw magnitude |G|exp(-|z|^2/2)=sqrt(k)|v|exp(-|v|^2/2) is bounded above and below by constants. The raw core remainder times exp(-|z|^2/2) tends uniformly to zero there. A subset of the patch of area bounded below has |Im h_t|exp(-|z|^2/2)>=c>0, independent of theta': the phase of G is theta'+arg v+Im(a'v); the annulus mean of sin^2 of this phase tends to 1/2 uniformly in theta' by the Riemann-Lebesgue lemma applied to exp(2i arg v) times the annulus indicator. Also |h_t|exp(-|z|^2/2)<=C on the patch. Using the identity for the modulus residual (or inequality at its removable exceptional points),
  |1+t^2 h|-1-t^2 Re h >= t^4(Im h)^2/[2(1+t^2|h|)],
gives
 E[|1+t^2h_t|-1-t^2 Re h_t]/t^4 >= c/[exp(-(|a'|-2)^2/2)+t^2] -> infinity.
Any possible loss in subtracting M is bounded on this scale: H^2>=(1+2t^2 Re E h_t)+2 E[|1+t^2h_t|-1-t^2 Re h_t] since (H-1)^2>=0, and M=1+2t^2 Re E h_t+t^4||h_t||^2. Thus (T-M)/t^4 -> infinity for *every* escaping displacement schedule. Since H(f)->1 by the triangle norm and M(f)->1 uniformly, the local coherent theorem limsup (J-M)/(T-M)<=2/pi<1 applies after normalization, implying (T-J)/t^4 -> infinity. Finally any bounded-displacement sequence has a convergent parameter subsequence and the preceding compact Taylor proof; any unbounded escaping subsequence cannot minimize. Fixed minimizers of Q attain its limiting value.

Status: exact optimizer and nontrivial quartic obstruction for this specific near-pure strategy only, not a proof for arbitrary input states or general bounded-away-from-vacuum rank-two data.

Uniform elementary scale (optional): Q_k(a,theta)>1/100 for every k in [1/2,1]. For s<=1/6, |g_2|<=sqrt(2s)<=1/sqrt(3), so the n=2 term alone gives (1/sqrt(2)-1/sqrt(3))^2>1/100. For 1/6<=s<=1, |g_3|^2=k e^(-s) 6s^2(1/2-s/6)^2, so the n=3 weighted contribution 3|g_3|^2>=1/(36e)>1/100. For s>=1 the explicit formula and |g_2|<=1 give Q>=1/2+(3e/2-1)/2-sqrt(2)>1/100. This is a safe lower bound, not the sharp quartic coefficient.
