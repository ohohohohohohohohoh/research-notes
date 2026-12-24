# A pure-state nodal slope, curvature and fourth-moment budget

Working note. This is an all-rank necessary geometric condition, not a proof of F19. The weighted deficit is strictly positive (with an explicit state-dependent lower bound) at a hypothetical supercritical optimizer. We do not identify it with the signed variational quartic slack. No publication.

## 1. Compressions of the physical reflection, including a second-order PDE

Normalize the state f in Hilbert norm. Physical [Q,P]=i, D(q,p)=exp i(pQ−qP), R_r=D(r) parity D(r)^*, w(r)=〈f,R_r f〉=π W_f(r), inner products conjugate-linear in their first argument. Let μ be the mean of (Q,P), V its symmetrized covariance. Assume the indicated moments exist; Schwartz suffices, as for the localized optimizing class. Translate to μ=0 and make a unit determinant canonical change of variables to V=ν I. This is only a change of physical coordinates for the Wigner estimates; we do NOT claim H is squeezing invariant. Write m=ν−1/2, d=m(m+1)=det V−1/4. The m=0 state is a displaced squeezed vacuum without a crossing. Hereafter m>0. The three vectors f,Qf,Pf have Gram matrix diag(1,G) where G=[[ν,i/2],[-i/2,ν]].

At a regular zero write g=|∇w|, n=∇w/g, t the positively rotated n. Rotate axes to n,t, denote x=r−μ and x_n=x·n. The columns 〈(Q,P)f,R_rf〉 have values (0,ig/2) in these axes: {Q,R_r}=2q R_r and {P,R_r}=2p R_r determine their real parts; displacement differentiation gives w_q=2 Im〈Pf,R_r f〉 and w_p=−2 Im〈Qf,R_r f〉. The squared norm of the orthogonal projection of R_r f on K=span{f,Qf,Pf} is thus
  s=νg²/(4d) ≤ 1.
In lab coordinates s=(∇w)^T V ∇w/(4det V−1), including the factor π in w.

Second-order matrix at the same zero is
  B=(〈R_i f,R_r R_j f〉)_{i,j=n,t}
   =¼ [[w_tt,−w_nt−2i x_n g],[−w_nt+2i x_n g,w_nn]].
For instance q⋆w⋆p=qpw+(i/2)(w+q w_q+p w_p)−w_qp/4, which is the lower off-diagonal entry; q⋆w⋆q=q²w+w_pp/4. Shifts of the original mean can be made before applying these identities. The 3×3 compressions of I±R_r are positive. Their range-K Gram matrices in the indicated basis yield both
  (ν±w_tt/4)(ν−g²/4±w_nn/4) ≥ w_nt²/16 + (1∓x_n g)²/4
as well as positivity of each diagonal factor. Add them:
  (∇w)^T V∇w+(x·∇w)²−det(Hess w)/4 ≤ 4det V−1.         (1)
The last formula is invariant under a determinant-one linear canonical change, by the gradient and Hessian change of variables. With κ defined by ∂_s t=κ n, b=∂_s log g, we have w_tt=−κg,w_nt=bg,w_nn=Δw+κg. Thus the Hessian determinant in (1) is −κgΔw−(κ²+b²)g² in Williamson axes. This is pointwise, with no implied positive lower bound on the nodal slope.

For a decaying smooth Wigner density with regular crossings (isolated definite contacts do not contribute), there is a signed two-copy fourth-derivative identity
  ∫ sign(w) det(Hess w) dr = ∫_Γ κg² ds.
Indeed div(cof(Hess w)∇w)=2 det(Hess w); the jump in sign contributes twice the positive normal. Use compact exhaustion with bounded cutoffs; at a hypothetical optimizer the known polynomially weighted nodal flux and finite spin-two curvature control absolute integrability of κg² by Cauchy. This identity is not the single-pair fourth-separation moment, and κ can have either sign.

## 2. Optical quartic cost forced by the full commutator

In this centered frame a=(Q+iP)/√2 has zero mean and 〈a²〉=0. The vectors f, af/√m, a†f/√(m+1) form an orthonormal basis of K. Write P_perp for orthogonal projection onto its complement and N=a†a. Define
  U=||P_perp a² f||², V2=||P_perp (a†)² f||², Z=||P_perp N f||².
Then
  V2/(m+1)+Z/d−U/m=3.                                    (2)
Proof: sum ||a†e||²−||ae||²=1 over the three displayed vectors e. After replacing each norm by the exterior-projected norm nothing changes, since the sum of commutator traces in K is zero. The f summand then vanishes. In the other two terms use P_perp aa† f=P_perp N f. All arguments concern the indicated core of finite moments only.

Define a canonical, angle-dependent annihilator
  bθ=((m+1)e^{-iθ}a−m e^{iθ}a†)/√(2m+1);
  [bθ,bθ†]=1, ||bθ f||²=d.
The projection of R_r f on K is A f with A=√(s/d) bθ, θ the direction of its gradient in Williamson axes. Indeed the coefficient vector is G^{-1}(0,ig/2)^T=(g/(4d))(1,i 2ν)^T in the rotated axes. Set uθ=P_perp bθ² f, Qθ=||uθ||². Expansion in three harmonics e^{-2iθ},1,e^{2iθ} yields the DIRECT averaged identity and commutator lower bound
  Qbar=(1/2π)∫ Qθ dθ = [(m+1)^4 U+m^4 V2+4d² Z]/(2m+1)^2
       ≥ 3m⁴(m+1)/(2m+1)^2 .                              (3)
Substitute (2) to verify positivity: the residual coefficients of U and Z are nonnegative (the Z coefficient before division is 4d²−m³>0).

## 3. Twice-reflection and a genuine gradient-weighted inequality

Let A^r=R_r A R_r, so A^r=2A(x)−A in centered quadratures, with A(x) the same linear Weyl symbol evaluated at x. If e=R_r f−A f, then ||e||²=1−s and
  f−A^r A f=R_r e + A^r e .
The projection of the left member onto K-perp equals (s/d)uθ. Testing against uθ gives
  (1−s)(||uθ||+||(A^r)†uθ||)^2 ≥ (s/d)^2 Qθ².            (4)
The test uses only up to third-order jets of f, not any operator norm bound on A^r.

Take any compact regular arc A0 on which the normal sweeps an angular interval I of positive length, in Williamson physical coordinates. Write s0=min_A0 s>0, C0=max_A0 (||uθ||+||(A^r)†uθ||), and B_I the 3×3 Gram matrix for the functions e^{-2iθ},1,e^{2iθ} in L²(I,dθ). Its smallest eigenvalue λ>0. It is directly evaluable as ∫_I exp[i(j−k)θ]dθ for j,k∈{−2,0,2}. With full circle it is 2π I_3. The vector-valued three-harmonic expansion implies ∫_I Qθ dθ≥λ Qbar. Angular change of variables, counting multiplicities, gives ∫_A0 |κ|Qθ ds ≥∫_I Qθ dθ. We conclude from (4) and Cauchy, without equating unweighted and weighted normal measures,
  ∫_Γ g(1−s) ds ≥ s0² λ² Qbar² / [d² C0² ∫_A0 κ²/g ds] > 0.             (5)
If desired sum these lower bounds over disjoint arcs. Every denominator in (5) is finite, and a varying normal makes it positive. This is computable given one genuine regular arc and the third moments of f; it is not an f-independent numerical gap.

At a sign-changing state with J>1, all sign-changing nodes regular, isolated definite contacts and no other singularities, such an arc must exist. Otherwise the normals are locally constant along every component, hence the components are straight lines. Components cannot end at isolated definite contacts (these have a punctured same-sign neighborhood), nor at a regular zero (a single manifold chart extends them); a closed straight component in the plane has to be a full line. Distinct full lines cannot intersect, so are parallel. The sign then depends almost everywhere only on one quadrature. Nonnegative quadrature marginal implies ∫ W sign W ≤∫ of that marginal=1, contrary to J>1. Thus the hypothesis is met in particular for any still-hypothetical supercritical maximizer.

## 4. Saturation check and precise remaining obstacle

If a single regular zero has s=1, then R_rf=A f exactly, so [A²−2A(x)A+1]f=0. Since A is a nonzero multiple of a Gaussian-unitarily conjugate annihilation operator, after transformation and displacement its Bargmann function solves a constant-coefficient ODE of order two. The only possibilities are a superposition of two coherent exponential functions, or (α+βz)e^{γz} for a repeated characteristic root, transformed back by the same Gaussian unitary. Equality really can occur: f=(|0>+|1>)/√2 at r=0 has w=e^{-|r|²}(|r|²+√2 q), V=diag(1/2,1), s=1. There are also coherent superpositions with opposite displacements and phases tuned for zero parity in the midpoint, where the reflection swaps the packets and lies in their annihilation jet. This is not a sharp F19 example.

For clarity, (2) and (3) are positive rank-one fourth-order constraints. At any optimizer J=SH², the signed fourth-separation quantities entering the OU second-order comparison depend on the two independent *coherent-amplitude-weighted* samples and the sign of the midpoint. They are not Hilbert-pure quartic moments U,V2,Z. The signed determinant identity in §1 is a separate two-copy moment, not that missing comparison. Inequality (5) controls the true g ds measure but does not bound those signed phase quantities by this cost. Hence this does not discharge the global stationarity contradiction or settle F19.