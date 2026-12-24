# Conditional thermal ratio: exact Gaussian-mixture theorem and physical four-copy obstruction

Private F19 mathematical note, 24 December 2026. Companion to PHYSICAL_CONDITIONAL_THERMAL_RATIO_AND_FRACTIONAL_ROOT_OBSTRUCTION.md. This note does not prove the all-state coupled thermal inequality or improve the verified 1.117981 global F19 bound.

## 1. Complete pointwise result for broad Gaussian mixtures

Let dμ=d²u/π. For an ordinary normalized probability density p define

  P_s(w)=p((s+w)/sqrt(2))p((s-w)/sqrt(2)),
  Q(s)=∫P_s(w)dμ(w), m(s)=sqrt(Q(s)),
  e(s)=2∫exp(-|w|²)P_s(w)dμ(w),
  v(s)=p(s/sqrt(2)).
  
The proposed physical thermal ratio inequality is ∫e/m≤2. Every positive mixture of unit coherent Husimi Gaussians p_a(u)=exp(-|u-a|²) satisfies the much stronger POINTWISE comparison:
  
  e(s) ≤ sqrt(Q(s)) v(s).                                                 (1)

In fact for iid a,b drawn from the mixing probability ν, define Q_ab and e_ab by replacing the two factors in P_s by p_a and p_b. Let c=(a+b)/sqrt(2), d=a-b. Completing the square gives

  Q_ab(s)=exp(-|s-c|²),
  e_ab(s)=Q_ab(s) exp(-|d|²/4)
         =sqrt(Q_ab(s)) sqrt(p_a(s/sqrt(2))p_b(s/sqrt(2))).

The last equality uses exactly the same Gaussian width as the coherent amplitude. Integrating against ν⊗ν and applying Cauchy–Schwarz proves (1), since the two quadratic factors integrate to Q(s) and p(s/sqrt(2))². Since ∫v=2, the desired integrated thermal bound holds with coherent equality. No phase sign assumption or finite support of ν is required.

The same proof extends to any mixture of common covariance with precision A a positive-definite real 2×2 matrix satisfying 0<A≤I. Here p_a(u)=sqrt(det A) exp(-(u-a)^T A(u-a)). With c,d as above one has

  Q_ab(s)=sqrt(det A) exp(-(s-c)^T A(s-c)),
  e_ab/Q_ab = 2 sqrt(det A/det(I+A)) exp(-d^T A(I+A)^(-1)d/2),
  e_ab/(sqrt(Q_ab)sqrt(p_a(s/sqrt(2))p_b(s/sqrt(2))))
       = [2 (det A)^(1/4)/sqrt(det(I+A))]
           exp(d^T A(A-I)(I+A)^(-1)d/4) ≤ 1.

The prefactor inequality is the scalar AM–GM inequality for each eigenvalue, and the exponent is nonpositive for A≤I. This proves (1) unchanged. For arbitrary positive A the actual single Gaussian, not general mixtures, has

    E(p)/2 = 2(det A)^(1/4)/sqrt(det(I+A)) ≤ 1                           (2)

by integrating e_ab/m for a=b. In particular every pure squeezed coherent state is covered, with A eigenvalues 1±t, t=tanh(r), so E/2=2(1−t²)^(1/4)/sqrt(4−t²). Equality holds only without squeezing. The thermal ratio is homogeneous in the total Hilbert mass for an actual f⊗f slice; the normalization above fixes it to one.

Important limitation: positive Gaussian mixtures of any fixed positive precision are strictly positive everywhere. A genuine noncoherent non-Gaussian pure Bargmann state has zeros (otherwise Hadamard factorization at order ≤2 gives a Gaussian exponential), and so is not a unit-coherent positive mixture. No extension of (1) to every pure state is claimed. In fact f=|1〉 fails (1) at its center root.

## 2. Actual coherent-superposition slice: entrywise thermal Cauchy

A different pointwise sufficient condition works for the actual relative slice, without taking a classical mixture of input densities. Suppose η=∑ b_i |β_i〉 with β_i real collinear coherent labels, and all b_i having a common phase, so they may be made nonnegative by a single scalar. Put m=||η||, v=|〈0|η〉|, e=〈η,2^{-N}η〉. Then e≤mv.

Indeed standard normalized coherent Gram entries are G_ij=exp(-(β_i-β_j)²/2) and t_i=exp(-β_i²/2). The exact thermal entries at q=1/2 are

  〈β_i|2^{-N}|β_j〉
       =exp(-(β_i²+β_j²)/2+β_iβ_j/2)
       = sqrt(G_ij) sqrt(t_i t_j).

Apply Cauchy–Schwarz to the nonnegative array with weights b_i b_j. The quadratic factors are m²=∑b_i b_j G_ij and v²=∑b_i b_j t_i t_j. No assumption on the magnitudes or spacing of the real labels.

For example, if an actual input f is a positive collinear superposition of coherent states with real labels, the relative conditional states η_s of two identical copies have nonnegative coefficients for real center s. This theorem handles those particular real-center slices whatever their occupation distributions. At general complex s, the coefficients acquire phases depending on the pair sums, not just a common phase. A direct global extension of the matrix Cauchy through arbitrary complex b is impossible: already a vector orthogonal to vacuum has v=0 but e>0. Thus actual interference across centers must be controlled, rather than simply applying the real-center proof everywhere.

## 3. A genuine four-copy reformulation, and why center-sector PSD fails

In the native physical two-copy notation a_k(s), m(s), v(s), e(s), let

  Δ(s)=m(s)² v(s)² − e(s)².

An integrated proof may try to understand this determinant or its exact weighted version:

  ∫(v(s)−e(s)/m(s)) dμ(s)
      = ∫ Δ(s) / [m(s)(m(s)v(s)+e(s))] dμ(s).                           (3)

The unweighted integral has an exact four-copy quantum interpretation. First apply two identical balanced splitters to pairs (1,2),(3,4), with relative outputs a,b and sum outputs u,v. Then apply a balanced splitter to u,v, producing center c and relative d. The same coherent label s on both u and v maps to coherent label sqrt(2)s on c and vacuum on d. Conditional on s, the a,b state is η_s⊗η_s. Resolution of identity on c introduces the factor 1/2 because dμ(s)=dμ(sqrt(2)s)/2. Therefore, with Ψ₄ the actual four-copy output of f⊗4,

    2∫Δ(s)dμ(s)
       = 〈Ψ₄, P_d0 [ P_b0 − 2^{-(N_a+N_b)} ] Ψ₄〉.                     (4)

All unspecified modes carry the identity. Thus (4) concerns the very same input f, not arbitrary even slices. The thermal term attenuates both relative a,b, whereas the positive comparator projects b onto vacuum.

However the comparison FAILS if imposed separately on each center occupation block, even for an actual finite Fock input. Set f=|1〉. In orthonormal Hadamard coordinates x=d,y,z,c the four-copy Bargmann polynomial is

  Ψ₄(c,x,y,z)
    = (c+x+y+z)(c+x−y−z)(c−x+y−z)(c−x−y+z)/16.

These coordinates are related to the pair relative coordinates by a=(y+z)/sqrt(2), b=(y−z)/sqrt(2). Project to center c vacuum, i.e. evaluate at c=0. The relative polynomial becomes

  [x⁴+y⁴+z⁴−2(x²y²+y²z²+z²x²)]/16,

which is invariant under signed coordinate permutations arising from the S₄ permutation symmetry. Project further to d=x vacuum; one obtains (y²−z²)²/16 = a²b²/4. Its P_b0 projection is zero, whereas the thermal expectation 2^{-(N_a+N_b)} in this nonzero vector is strictly positive. In normalized Bargmann |2,2〉 convention its amplitude is 1/2, so on this center c vacuum sector the difference in (4) is −(1/16)(1/4)=−1/64. Consequently even genuine four-copy rank-one states disprove a blockwise center-sector PSD inequality, and a proof based on permutation symmetry alone fails.

This obstruction does NOT show that the full unweighted comparison fails, since other center photons can compensate. In fact the same f=|1〉 directly gives a positive full unweighted difference: setting t=|s|²/2,
  m²=e^{-2t}(t²+1/2), v²=e^{-2t}t², e=e^{-2t}(t²+1/8).
Thus Δ=e^{-4t}(t²/4−1/64) and ∫Δ=2[(1/4)(2/4³)−(1/64)(1/4)]=1/128>0.
Moreover, even a full unweighted inequality, if proved, cannot be substituted into (3) without controlling its nonconstant denominator. Arbitrarily strong Gaussian center weights near the root would emphasize a negative region of Δ. We do not infer either of these weighted claims.

## 4. Precise status

The new classical mixture Cauchy theorem and the exact actual coherent relative-slice Gram identity genuinely establish the thermal comparison in those domains, and the squeezed Gaussian formula includes the pure zero-free class. The center-sector obstruction identifies a concrete failure of trying to prove (3) by independent four-copy photon blocks. The missing link remains the actual complex-center interference / cross-sector weighted compensation. No new all-state numerical upper bound or F19 strict counterexample is claimed.

All calculations are analytic; primary heat and sharp parity constants are referenced in the companion proof, and no claim of publication priority is made.

