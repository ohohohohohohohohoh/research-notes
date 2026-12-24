# Direct peak-centered coefficient budget for dense arrays, including isotropic positive disks

Private positive F19 theorem. This supersedes the anisotropy restriction in the earlier DIRECT_DENSE_POSITIVE_ARRAYS_CUBIC_SIGN_BLOCK_AND_COVARIANCE.md for a smaller disk. It gives a direct sharp criterion in actual analytic coefficients, not center variance, for arbitrary dense arrays of bounded coherent synthesis. No previously known trace/projective small cap, sparse separation, numerical search or general sharp F19 is invoked.

## 1. Exact peak-centered normalization

Displace a nonzero pure state to a maximum of its coherent modulus, make that modulus real positive and divide by it. Bargmann symbol is then F=1+h, h(0)=h'(0)=0 (differentiate the two real directions at the peak). Let h=sum_{n>=2} a_n z^n/sqrt(n!), and define S_t=sum_{n>=2} t^n |a_n|². Assume a compactly supported absolutely summable coherent synthesis in this peak-centered frame so all S_t used are finite and the exact derivative Wigner series below converges absolutely. More generally the same arguments apply whenever the needed integrability and series identities are justified. No bound on number of sites and no assumption on coefficient phases. Physical coherent coordinate w=(q+ip)/sqrt(2), vacuum W density w0(w)=2 exp(-2|w|²)/pi in d²w. Write Gamma_t proper complex Gaussian density exp(-|z|²/t)/(pi t). Hence 2w under w0 has law Gamma_2.

The elementary residual inequality from the preceding positive-array proof, now c=1, gives
 Delta:=H(F)^2-M(F) >= S_2/2-||h||_2²-E_{Gamma_2}|h|³
                    >= S_2/4-E_{Gamma_2}|h|³,
since n>=2 ensures ||h||²<=S_2/4. This lower bound concerns the actual H norm: |1+h|-1-Re h >=(Im h)²/2-|h|³/2, average analytic h and h² vanish, then square the H expectation. It is not a guessed expansion. If S_2=0 the state is coherent.

## 2. Elementary weighted coefficient inequalities (no hypercontractivity assumption)

Cauchy-Schwarz in the Fock series gives |h(z)|² <= S_T exp(|z|²/T) for any T with S_T finite. Taking T=4 for one of the three factors in the cubic moment gives
 E_{Gamma_2}|h|³ <= sqrt(S_4) E_{Gamma_2}[|h|² exp(|z|²/8)]
                 = (4/3) sqrt(S_4) S_(8/3)
                 <= (4/3) S_2 sqrt(S_8).                         (2)
For the equality use direct Gaussian variance rescaling: exp(-r²/2+r²/8)=exp(-3r²/8), and radial monomials are orthogonal. For the last inequality log-convexity S_(t0^u t1^(1-u))<=S_t0^u S_t1^(1-u) follows from ordinary discrete Holder in the sum. Between 2 and 8, S_4^1/2 has S_2 exponent 1/4 and S_(8/3) has exponent log3/log4>3/4 (3^4>4^3). Their product has total S_2 exponent >1; use S_2<=S_8 to retain exactly S_2 sqrt(S_8). Therefore
 Delta >= S_2 (1/4 - (4/3) sqrt(S_8)).                             (3)

Similarly for the sixth moment with Gamma_3, using T=16 for four factors,
 E_{Gamma_3}|h|^6 <= S_16² E_{Gamma_3}[|h|² exp(|z|²/8)]
                   = (8/5) S_16² S_(24/5)
                   <= (8/5) S_2 S_32².                           (4)
Now interpolate S_16 between 2 and 32 (S_2 exponent 1/4) and S_8 between 2 and 32 (exponent 1/2), using monotonicity S_(24/5)<=S_8. The exponents in the product S_16² S_8 are exactly 1 on S_2 and 2 on S_32. These are explicit coefficient inequalities, not quoted asymptotic estimates.

## 3. Direct actual sign blocking in terms of h (works even if all low moments cancel)

For the compact coherent synthesis F, the exact polarized coherent kernel yields the convergent identity
 W_F(w)/w0(w)=sum_{k>=0} (-1)^k |F^(k)(2 conjugate(w))|²/k!.
Check first on coherent pairs exp(-|A|²/2+A z) and exp(-|B|²/2+B z); the sum over k gives exp(-A conjugate(B)), exactly the displaced parity cross formula. Integrate both coefficients. Bounded total variation and bounded centers imply absolute convergence, since derivatives grow at most as constant*(radius)^k*exp(radius |z|). This avoids relying on a formal infinite Fock expansion.

Define Q_h(z)=sum_{k>=1}|h^(k)(z)|²/k!, and E(z)=2|h(z)|+Q_h(z). Since F=1+h, the exact Wigner above is >=1-E(2 conjugate(w)) after division by w0. The scalar cubic hinge (t-1)_+ <=4t³/27 for t>=0 gives, using the variance of 2w and N=J-M=2 int (-W)_+,
 N<= (8/27) E_{Gamma_2} E(z)^3
  <= (32/27)[8 E_{Gamma_2}|h|³ + E_{Gamma_2}Q_h³].
The second inequality is (u+v)^3<=4(u³+v³).
Taylor expansion at each z and orthogonality on the circular complex Gaussian Gamma_1 give the exact positive series
 sum_{k>=0}|h^(k)(z)|²/k! = E_{xi~Gamma_1} |h(z+xi)|².
Thus Jensen followed by independent Gaussian convolution Delta parameters 2+1=3 gives
 E_{Gamma_2} Q_h³ <= E_{Gamma_2} E_{Gamma_1}|h(z+xi)|^6
                  = E_{Gamma_3}|h|^6.
All are finite under the compact synthesis envelope. We obtain the DIRECT sign estimate
 N <= S_2 * (32/27)[ (32/3) sqrt(S_8) + (8/5) S_32² ].             (5)

Combining (3),(5), the following simple peak-centered sufficient condition guarantees the original sharp inequality STRICTLY unless coherent:
     sqrt(S_8)<=.013,    S_32<=.003.                              (6)
Indeed the bracket lower in (3) exceeds .232, while the factor in (5) is below .165. This remains effective when S_2 tends to zero through arbitrarily high-order cancellations; no ratio S_2 to center variance is needed, and no use of a tiny fidelity theorem or of any unspecified higher-order asymptotic. More generally the explicit inequality that the RHS factor of (5) is <= the bracket of (3) gives a sharp certificate with arbitrary finite S_8,S_32. It is a condition on the actual pure analytic state, not an independent-pair relaxation.

## 4. All positive dense disk arrays in explicit radius 1/64, no anisotropy assumption

Take any positive probability measure mu on coherent disk |A|<=R=1/64 in ordinary coherent gauge, f=int|A>dmu(A), finite or countable coefficients or a compact measure; its common Weyl images and overall nonzero scalings are allowed. No centering mean, covariance anisotropy, symmetry, spacing or coefficient lower bound is required. Positivity implies t=max_z |<z|f>| >=<0|f>=E exp(-|A|²/2)>=exp(-R²/2). For |z|>2R, gaussian overlap bounds
 |<z|f>| <= E exp(-|z-A|²/2) <= exp(-(|z|-R)²/2) < exp(-R²/2).
Therefore every actual maximizing label z* lies within |z*|<=2R; such a maximum exists by continuity and decay of the amplitude. Undo the displacement z*, divide by t, and adjust global phase to F(0)=1. Individual weights may acquire arbitrary phases under this recentering, but their total variation is at most exp(R²/2), and their centers lie within radius r0=3R about the new origin. Hence regardless of cancellation,
 |a_n|<=exp(R²/2) r0^n/sqrt(n!),
 S_T <= exp(R²) [exp(T r0²)-1-T r0²].
This uses only positive-measure amplitude at the original center; no positivity is required of the new peak-centered weights.

Use exp(v)-1-v <=v² exp(v)/2. For R=1/64, T=8 gives v=9/512<.018, and
 sqrt(S_8)<= v exp((R²+v)/2)/sqrt(2)<.013
(using (R²+v)/2<.01, exp(.01)<1.011, sqrt(2)>1.4). For T=32, v=9/128<.071,
 S_32<= v² exp(R²+v)/2<.003
(e.g. R²+v<.072, exp(.072)<1.075). Thus (6) proves strict F19 for every noncoherent vector in this entire positive disk class, including fully isotropic angular arrangements and arbitrarily many centers. Inequality is exact, no numerical fit. This is a smaller disk than the earlier direct anisotropic result, which remains independently useful; the two proofs rely on different structures. The present theorem explicitly overcomes the roots-of-unity variance-only lower obstruction by preserving actual high-order holomorphic coefficients h.

## 5. Arbitrary complex coefficient arrays with bounded peak-centered synthesis cost

The same proof applies to ANY compactly supported complex coherent coefficient measure, not just positive coefficients, if in the maximum-centered, peak-unit frame its total variation L and center radius r0 satisfy
 L sqrt(exp(8r0²)-1-8r0²)<=.013,
 L² (exp(32r0²)-1-32r0²)<=.003.
Indeed h0=h1=0 and the same coefficient envelope holds. These are explicit sufficient constraints on synthesis cost AND radius, not cardinality or signs. If given an original measure of total variation L_original, supported about any chosen origin in radius R, and one knows t=max coherent overlap of f, then any maximizing label lies in radius R+sqrt(2 log(L_original/t)) by Gaussian overlap. Thus after recentering one may take r0=2R+sqrt(2 log(L_original/t)), L=L_original/t; if the displayed bounds follow, the arbitrary-phase array is certified. A tighter actual maximizing-center radius can improve this. One cannot discard the TV/peak ratio control: an arbitrarily small center cluster with arbitrary unbounded cancellation already spans a dense set of all states, as proved in the sparse/cluster note. Nothing here claims full sharp F19 for arbitrary finite arrays.

The earlier moment certificate for larger positive collinear or anisotropic disks and the exact Poisson Gaussian array closure are distinct. This result is direct analytic sign blocking with the *true* coefficient deficit; it does not depend on the 2^-157 / 2^-364 local caps or tune them. It leaves the arbitrary overlapping/large synthesis-cost critical lattice open.

## 6. Exact finite-array spectral test and polynomial-density completion

The explicit spectral criterion (6) is not restricted to compact coherent synthesis if the actual S_32 is finite: for any Bargmann F=1+h with h(0)=h'(0)=0, truncate h in the Fock basis at degree N. The derivative Wigner identity is exact for every such polynomial, and all S_t with t<=32 decrease under truncation. The H norm of the difference is <=sqrt(sum_{n>N}2^n |a_n|²) by Gaussian Schwarz, tending to zero. Polarized continuity therefore transfers the same bounds and the strict gap of at least (.232-.165) S_2 to the full F. These coefficient inequalities use only the zero constant and linear terms of h and unit constant of F; a global coherent maximum at origin is sufficient but NOT necessary. Any coherent label where the amplitude is nonzero and both real derivative components of its modulus vanish, after displacement and division by that amplitude, gives the same zero-linear normalization. There is no extra maximum assumption on the truncated polynomials.

For a finite coherent comb in this frame with actual complex coefficients c_j (including all displacement phases) and centers alpha_j, its exact spectral moments can be tested directly by the Gaussian Gram expression
 S_T = sum_{i,j} c_i conjugate(c_j) exp( -(|alpha_i|²+|alpha_j|²)/2 + T alpha_i conjugate(alpha_j) ) - 1.
The double sum is real, since it equals the squared coefficient weighted norm including the normalized constant 1; no linear subtraction is needed only when a_1=0 as required. This exact identity follows by expanding the exponential of T alpha_i conjugate(alpha_j), and can exploit actual destructive phase cancellation which the upper bound by total variation in Section 5 deliberately ignored. Thus (6) is an explicit state-sensitive sufficient inequality for an arbitrary finite dense complex array at any such stationary nonzero coherent label. It is not claimed that every array has such a budget or that the numerical test is well-conditioned at very high T. No unsupported extension beyond the stated coefficient inequalities is made.
