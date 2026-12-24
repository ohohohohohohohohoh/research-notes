# Exact infinite-separation thermal replication law and failure of compactness for maximizing sequences

Private F19 thermal auxiliary, 24 Dec 2026, continuation of the 06:05 cycle. Throughout E=E_1, M=||f||^2, all slices are from true identical copies. The previous fixed-Gaussian-envelope profile result is strengthened to arbitrary oscillator Hilbert inputs and equality when cross midpoints avoid diagonal centers; in particular thermal large-ratio sequences can lose all local mass. This concerns E, not attainment of original S.

## 1. Hilbert-bilinear tight envelopes for diagonal terms; all cross thermal masses vanish

For nonzero fixed Hilbert profiles g_i write a_i(z)=|<z|g_i>| in L2(dmu). Let b_i=b_i(B) be displacements, with |b_i-b_j|->infinity whenever i!=j. Absorb any fixed coefficient into g_i. Write f_B=sum_i D(b_i)g_i with finitely many terms. Splitting the identical product produces relative slices eta_{ij;s} from each ordered pair (i,j); the actual slice is their complex sum (all phases retained). Their pointwise coherent modulus is

    |<w|eta_{ij;s}>| = a_i((s+w)/sqrt(2)-b_i) a_j((s-w)/sqrt(2)-b_j).

As in the companion continuum note, ||2^(-N/2)eta_{ij;s}|| <= the integral of this product times K(w)=exp(-|w|^2/4). For each fixed w the integral in s of the product is twice the real-amplitude cross correlation of a_i,a_j at displacement b_i-b_j-sqrt(2)w up to sign. It is <=2||g_i||||g_j|| and tends to zero for i!=j (translations of L2 functions are weakly zero at infinity, proven by compact-support approximation). Dominated convergence in w gives

    integral ||2^(-N/2)eta_{ij;s}|| dmu(s) -> 0       (i!=j).        (A)

For i=j the same bound is a translate by sqrt(2)b_i of a fixed L1 function B_i(s). Since the actual E integrand is bounded by ||2^(-N/2)eta_{f_B;s}||, the total outside radius-R neighborhoods of the diagonal centers is at most sum_i integral_{|s|>R} B_i(s)+o(1). This is a uniform tightness statement for the nonlinear E integrands relative to their separated centers; no assumption that g_i has integrable coherent modulus (finite H) or Gaussian tails.

## 2. General limsup, including midpoint coincidences

At a fixed centered s=sqrt(2)b_i+z, displacement covariance of a balanced splitter and coherent-center evaluation gives eta_{kl;s}, up to scalar phase of modulus one, as

    D((b_k-b_l)/sqrt(2)) eta^0_{kl; z+sqrt(2)b_i-(b_k+b_l)/sqrt(2)},

where eta^0 refers to unshifted profiles. The norm squared of eta^0_{kl;x} is 2(p_k*p_l)(sqrt(2)x), p_k=a_k^2. This convolution is continuous and vanishes at infinity: p_i are bounded continuous and vanish at infinity (coherent transform by finite Fock approximation), and in L1; convolving with L1 preserves C_0. The conditional Hilbert-vector map is norm-continuous in x by continuity of coherent center vectors and bounded partial evaluation.

When k=l=i the relative displacement vanishes, and removing the scalar center phase identifies this term with eta^0_{ii;z}. For k=l!=i the norm tends to zero. For k!=l the terms converge weakly to zero: on any subsequence their center offset either escapes, giving small norm, or a further subsequence has a finite offset limit. In the latter case the unshifted conditional vector converges in Hilbert norm, and its Weyl displacement tends to infinity, hence tends weakly to zero. The latter follows by density of finite linear combinations of coherent vectors and explicit coherent overlaps. Moduli-one phases do not affect weak convergence to zero.

Consequently after removing the diagonal scalar phase the total slice converges weakly to eta^0_{ii;z}, and the full conditional norm denominator has liminf >=||eta^0_{ii;z}||. This limit is positive at every z for nonzero g_i: the physical holomorphic slice is the product of two nonzero entire functions with invertible affine arguments. Since the thermal contraction 2^(-N/2) is compact on one-mode Hilbert space, the damped slice converges strongly, so the numerator e_j=||2^(-N/2)eta||^2 converges to the true diagonal numerator. It follows at each fixed z that limsup of the actual E integrand is at most the single-profile E integrand at z. Distinct off-diagonal slices may themselves cancel; weak lower semicontinuity guarantees this cannot cancel the fixed diagonal contribution to the limiting denominator. On any finite disk the actual integrand is bounded by ||f_B||^2 <= (sum_i||g_i||)^2, since sum-mode coherent evaluation is a contraction. Reverse Fatou on the disks, then the tail bound from (A), proves

    limsup_{B->infty} E(f_B) <= sum_i E(g_i).                         (B)

## 3. Equality without diagonal-midpoint collisions and failure of inverse concentration

If additionally |2b_i-b_k-b_l|->infinity whenever (k,l)!=(i,i), every nondominant slice on diagonal chart i now tends to zero IN NORM by the ordinary convolution bound. The pointwise ratio therefore converges to the exact single-profile integrand. Integrating on arbitrary disjoint fixed-radius disks and using positivity gives the reverse liminf to (B), i.e. equality. Also M(f_B)->sum_i M(g_i) by Weyl weak convergence. No assumption on offdiagonal-offdiagonal midpoint collisions is needed.

In particular let a fixed normalized g have k copies with g_i=k^-1/2 g, b_i=B 3^i on the real axis. No distinct powers of three average to a member of this set by uniqueness of base-three digits, so E(f_B)/M(f_B)->E(g). The maximum coherent amplitude is also <=2/sqrt(k) once B is large for this fixed g,k: |<z|g>|<=1 and tends to zero at infinity, so choose R with amplitude <=1/k outside radius R. In disjoint shifted R-disks at most one summand exceeds 1/k; outside all disks the bound is smaller. The norm tends to one and can be divided out.

For the finite quantity C*=sup_{||g||=1} E(g) (known <=8/3), choose normalized g_k with E(g_k)>C*-1/k and B_k sufficiently large for this profile and number of copies. The normalized f_k then satisfy

    E(f_k)->C*,          sup_z |<z|f_k>|^2 -> 0.                     (C)

Thus all fixed-radius balls have vanishing Husimi mass and every displacement sequence D(c_k)f_k tends weakly to zero (density of coherent vectors). Optional: since finite Fock polynomials are Hilbert-dense and E is Hilbert-continuous as proved in THERMAL_LOCALIZATION_GENERATOR_AND_AFFINE_ONE_STAR_MONOTONICITY.md, a second approximation per k preserves both assertions, because coherent amplitudes change uniformly by at most the Hilbert error.

The earlier quantitative Gaussian-window truncation gives actual good representative states at each fixed tolerance, with a moment budget worsening as tolerance goes to zero. It does NOT give compactness uniformly at zero tolerance; (C) shows that a blanket positive coherent peak or ordinary concentration/compactness theorem for every maximizing sequence would be false even if C*>2. This obstruction does not prove nonattainment: there could be one good maximizer, or a specially selected compact maximizing sequence. It also does not refute either E<=2 or S=1. In conjunction with the companion continuum theorem the distinction is precise: diffuse smooth continuum escape is ruled out for E, whereas arbitrarily many dilute coherent-Hilbert replicas genuinely preserve the best possible ratio. No public upload or Codex.
