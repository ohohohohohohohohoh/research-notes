# Regular Wigner nodes, their heat-motion cost, and the missing terminal bound

Status: independent verification of the fractional-score exclusion plus a necessary global nodal-energy inequality at an attained one-mode F19 maximizer. These are NOT a proof of F19 or a new global sharp constant.

## 1. Independent check of the no-critical-crossing theorem

I checked FRACTIONAL_SCORE_ELIMINATES_ALL_SINGULAR_SIGN_CHANGING_NODES.md against the earlier unrestricted two-sided Hessian test and polarized Wigner convention. All steps pass. Specifically, normalize a holomorphic F bounded on the disk of radius 2 by its supremum. Extract its N zeros of modulus <1.5, including multiplicities, into Blaschke factors. On the unit disk a factor B_a(z)=2(z-a)/(4-conj(a)z) has modulus bounded above by 10/11<1 and below by c|z-a|. For the selected m distinct differentiated factors in one term of F^(k), the fractional score integrand pays at most the inverse product of |z-a_j|^q, not a power proportional to derivative multiplicity. The unhit factors carry their original positive power one. The zero-free residual G obeys |G^(j)| <= C_j |G|(1-log|G|)^j by the positive-real-part estimate for -log G on a disk of fixed radius. Thus Holder and mq<=kq<2 bound each integral uniformly; (N+1)^(k(1+q)) (10/11)^(N-m) is uniformly bounded. The claimed local inequality involves no root separation or multiplicity assumption.

Rescaling on r(a) comparable to 1/(1+|a|) and applying the enlarged-disk submean costs only (1+|a|)^(k(1+q)); gaussian weights are comparable on all disks involved. The exponential Husimi moment pays this and every polynomial test factor. If the local polarized Wigner symbol vanishes to exact holomorphic order s>=2 at a whole complex fiber, reflection gives W=O(|z-z0|^(2s)). Choose 1/s<q<min(1,2/s). The norm budget for a genuine direction h=pF^(s) has symmetric increment O(t^(1+q)+t^2), whereas a nonzero cross symbol at z0 would give the strictly larger gain at least c t^(1+1/s)-O(t^2) on a shrinking disk. Thus every such cross vanishes; the identities with p=z^j inductively force the full s-th holomorphic derivative along the fiber to vanish, contradicting exact order. Along with the earlier initial double-divisor argument, this completely excludes nondefinite critical Wigner zeros at an ambient optimizer. Definite critical zeros remain as isolated nondegenerate, non-sign-changing extrema.

## 2. The nodal heat-motion integral

In physical quadratures let w=W_f, sigma=sign(w), and let Gamma be the regular part of {w=0}. Define
    L_node = int_Gamma (Delta w)^2 / |grad w| dS .
Its absolute units are those of the physical x,p plane (not the sqrt(2)-scaled Bargmann coordinates). For heat time u>0 let w_u=exp(u Delta)w. On every compact regular chart with a compactly supported nonnegative cutoff phi,
    lim_(u down 0) u^(-2) int phi (|w_u|-sigma w_u) =
        int_Gamma phi (Delta w)^2 / |grad w| dS.
Proof: use w itself as the normal coordinate. Uniformly on the chart w_u=w+u Delta w+O(u^2); the integrand vanishes unless |w|=O(u). After writing w=u y, the scalar integral on each normal fiber is
    int_R (|y+d|-sign(y)(y+d))dy=d^2,   d=Delta w at the crossing.
Compact submersion gives uniform domination and the normal coarea factor 1/|grad w|. The integrand is nonnegative globally, so by exhaustion we obtain *at least* L_node in the full-space lower limit. Any definite zero contributes no local discrepancy for small positive u: w has one sign nearby, and Delta w(0) has that sign strictly. We make no unproved dominated-convergence appeal at infinity.

## 3. Two upper budgets for node motion

At any contact S=J/T that is a true ambient maximum, set H=int |F| d gamma, T=H^2, and choose the legitimate direction h=zF' (number operator). Write
    A=int Re[h conj(F)/|F|] d gamma ,
    B=int (Im[h conj(F)/|F|])^2 / |F| d gamma .
The score bound in Section 1 with k=q=1 gives B finite, and H(F+t h)=H+t A+t^2 B/2+o(t^2). The Bopp identity in physical units is
    v=2 Re W(h,f)=(|r|^2-1)w-(Delta w)/4 .
Wigner expansion has w_(f+th)=w+t v+t^2 W_h. Apply the same compact normal-coordinate limit to the two signs +/-t and subtract their frozen-sign supports before exhausting. Nonnegativity elsewhere and J<=S T yield
    L_node <= 16 [ S(A^2+HB) - int sigma W_h ] .                 (1)
This is valid regardless of whether the instantaneous flux excess X=N-SD vanishes.

There is an additional budget in the X=0 branch. Use FROZEN_SIGN_UNCONDITIONAL_OU_TERMINAL_EXPONENT_TWO.md and its K2, t=1-s, u=t/8+O(t^2). Since the genuine mean descendant gap is positive,
    0 <= limsup_(t down 0) B_OU(1-t)/t^2 <= K2-L_node/64 .       (2)
The inequality follows by subtracting the nonnegative moving-sign defect from the exact frozen-sign support and taking a liminf on that defect. In particular L_node<=64K2. There is no claim of equality or that K2=0.

Computable signed-volume-only witnesses for (2): for each finite family of compact smooth real test vector fields v_i in the physical plane define
    b_i = -1/2 int sigma div(v_i Delta w) ,
    G_ij = -1/2 int sigma div(v_i (v_j dot grad w)) .
Distributional integration by parts at the regular boundary shows G is the Gram matrix of v_i dot grad w in L2(Gamma,dS/|grad w|), and b is its pairing with Delta w. Definite isolated contacts carry no boundary measure. Hence
    b^T G^+ b <= L_node <= 64K2
where + is the Moore-Penrose inverse. This involves no tracing of a continuous nodal curve if the signed volume integrals are certified. Taking the supremum over compact smooth fields recovers L_node: on each compact regular patch extend (Delta w) grad w / |grad w|^2 off the curve and apply a cutoff, then exhaust; this follows even in the extended-valued case.

Remaining barrier: finite, possibly small normal velocities are consistent with smooth regular remote sign changes. Neither the endpoint pair-separation law, the new node regularity, nor (1)/(2) implies a strict upper bound below 2 for the normalized terminal gain. An actual contradiction requires an additional physical estimate relating L_node or the off-contact sign to the fourth-order pair-separation slack. The X>0 branch still requires separate exclusion.