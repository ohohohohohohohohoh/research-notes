# Exact radius-weighted terminal quartic identities at Wigner–Husimi contact

Status: one new exact identity for the frozen terminal coefficient K₂, a necessary pointwise moment constraint, and an optimizer-specific exclusion of one scalar bracket's positive sign at natural amplitude second moment ≥32. They do not close F19. Unlike an estimate by low optical moments, all formulas retain the radius-squared nodal flux and its directional part. No public submission.

## 1. Conventions and domains

Use physical r=(q,p), [Q,P]=i, vacuum physical W_0=π^{-1}exp(−|r|²), and write w=W_f, σ=sign w, J=∫|w|. Use natural Bargmann coordinate z=(q+ip)/√2 for the coherent amplitude F; γ₂(dz)=exp(−|z|²/2)d²z/(2π), H=∫|F|γ₂, T=H², ν=|F|γ₂/H. Let f be a hypothetical full ambient quotient maximizer, physically displaced so Eν z=0, and write S=J/T. Let h₂=Eν |z|², h₄=Eν |z|⁴, c=Eν z², ξ=F'/F outside its zeros, L_r=Re(zξ). Set R_j=∫|√2 r|^j |w(r)|dr (this uses the *Wigner* lab coordinate √2r, not the natural coherent label). The node flux is λ=g ds on the regular crossing set Γ, g=|∇w|. At these nodes n=∇w/g, t the normal rotated by +π/2, κ from ∂_s t=κ n and b=∂_s log g. Define
  N=(1/2)∫Γ g ds, Λ₂=∫Γ |r|² g ds, Λ_t=∫Γ (r·t)²g ds,
  Λ_n=Λ₂−Λ_t, C_rad=∫Γ(r·n)Δw ds, L_node=∫Γ(Δw)²/g ds.
All previously obtained localization, regular crossing and isolated definite-zero properties of a hypothetical optimizer are assumed. Its polynomially weighted Wigner derivatives are integrable. The known phase-averaged Hessian tests for nf and (a†)²f (n=a†a) give finite L_node and ∫g(κ²+b²), as proved in the companion spin note. The resulting polynomially weighted Kato identity and Cauchy inequalities justify every boundary integration below by smooth cutoff exhaustion; isolated definite contacts have no boundary mass. In particular Λ₂,C_rad are finite. We do not assume any quadratic-exponential coherent decay.

## 2. Exact coarea conversion of a signed fourth derivative

Use Mσ(u,v)=∫σ W(u,v), B=Mσ(nf,nf), A=Re Mσ(n²f,f). The left and right Bopp symbols of n are (L+i C)/2 and (L−i C)/2, where
  L=|r|²−1−Δ/4,   C=∂θ,
which commute; the sign of C can be reversed by convention without changing the following identities. Thus W_nf=(L²+C²)w/4 and Re W(n²f,f)=(L²−C²)w/4. This is an operator composition, not pointwise multiplication by a symbol. Expanding and integrating the noncommuting r² and Δ terms, with
  ∫σΔw=−4N, ∫σ|r|²Δw=4J−2Λ₂,
  ∫σ(r·∇w)=−2J, ∫σ C²w=−2Λ_t,
gives exactly
  4B=R₄/4−R₂−2N+Λ₂−2Λ_t+ (1/16)∫σΔ²w,
  A−B=Λ_t.                                                      (1)
For example L²w=(|r|²−1)²w−(|r|²−1)Δw/2−r·∇w−w+Δ²w/16. These identities need no stationarity. The full ambient Euler row gives A=SH Re∫(n²F)conj(F)/|F| γ₂. On the legitimate rotation orbit F(e^{iθ}z), H is constant. Differentiating it twice (the norm remainder for this perturbation is finite because ∫|zF′|²/|F| γ₂<∞) gives
  A=J Eν L_r².                                                  (2)
This equality includes the signed quadratic term of the actual state and is not an optical-moment estimate.

For independent U,V~ν, let d=|U−V|²/4. Independence and centering yield Ed=h₂/2 and Ed²=(2h₄+4h₂²+2|c|²)/16. The terminal frozen support coefficient is by definition
  K₂=J[1−2Ed+Ed²/2]+N/4−(1/128)∫σΔ²w.
Substitution of (1)–(2) gives at any centered ambient stationary state
  K₂/J = 1−h₂+h₄/16+h₂²/8+|c|²/16
           −(1/2)E L_r² +R₄/(32J)−R₂/(8J)+(Λ₂+2Λ_t)/(8J).      (3)

Now impose the zero-trace branch X=N−SD=0. The full second covariance equality of the exponential-tilt Laplace order implies R₂/J=2(h₂−1). The directional fourth comparison in that same Laplace order is valid because second moments then agree exactly, lower odd moments agree (otherwise positivity fails upon reversing the tilt), and all needed moments exist. Average the fourth comparison over all directions in the real plane. If Ω has the probability of absolute Wigner in lab √2r coordinates and G is standard two-dimensional normal independent of Ω, then
   E|Ω+G|⁴=R₄/J+8R₂/J+8 ≤ E|U+V|⁴=2h₄+4h₂²+2|c|².
Define the nonnegative exact fourth tilt slack
  Q₄=2h₄+4h₂²+2|c|²−R₄/J−8R₂/J−8.
We obtain the exact identity (not merely an upper bound)
  K₂=J P+(Λ₂+2Λ_t)/8−J Q₄/32,                                 (4)
  P=3/2−7h₂/4+h₄/8+h₂²/4+|c|²/8−(1/2)E L_r².
The earlier independent compactness audit passed all factors through (4)'s inequality without writing Q₄ separately. A radius-free slope deficit cannot replace (Λ₂+2Λ_t)/8 in (4). The moving-mask correction is at least L_node/64, so contradiction at zero trace would follow from proving a strictly negative total K₂−L_node/64 (or achieving a higher-order zero and a corresponding independent terminal gain test). None is yet established.

## 3. A genuine class where the amplitude bracket P is nonpositive

Let 𝒮=∇log ν be the real two-dimensional probability score, so L_r=|z|²+z·𝒮. Gaussian integration by parts uses the density ν, not an independent Hilbert moment. Write u=h₂ and v=h₄−u²>0. Then E L_r=u−2 and Cov(L_r,|z|²)=v−2u. Consequently
  E L_r²≥(u−2)²+(v−2u)²/v,
  8P≤−4+18u−u²+|c|²−3v−16u²/v
     ≤−4+(18−8√3)u−u²+|c|².                                   (5)
So isotropic amplitude covariance gives P≤0 whenever u exceeds the larger root of the indicated quadratic (~2.61); a more general sufficient test is 4 det Covν≥(18−8√3)u−4.

The strongly anisotropic regime is constrained further at a squeeze-optimized state. E𝒮𝒮ᵀ=I by the independent full squeeze Ward identity and Covν≥I. Rotate coordinates so c is real nonnegative, a=E x²≥b₀=E y²≥1. (The letter b₀ here is a second moment, not the tangential log-slope.) Thus u=a+b₀, c=a−b₀. Put X=x²+y²,Y=x²−y², Σ=Cov(X,Y) as a 2×2 covariance matrix, k=Cov(X,Y) its off-diagonal element, v=Var X and w_Y=Var Y, and let m=(u,c), m′=(c,u). The continuous, nonzero almost everywhere density means all nonconstant quadratic tests are nondegenerate in covariance; in particular Σ is positive definite. Then
  C_xy=E x²y²=ab₀+(v−w_Y)/4>0.
By integration against the four score products M_ij=z_i𝒮_j, trace of their covariance equals 2u+2: the local identity Δν=ν(|𝒮|²−2) holds distributionally, with no atom at a Bargmann zero since ν vanishes there, so E|z|²|𝒮|²=2u+4 and E M_ij=−δ_ij. Covariances with X,Y follow from integration by parts; for the diagonal sum M11+M22 they are −2m, and for the difference M11−M22 they are −2m′. For the off-diagonal products, covariance with 2xy is −2a,−2b₀ up to exchange and Var(2xy)=4C_xy. Projection/Cauchy gives the two exact scalar constraints
  2[m Σ⁻¹ mᵀ+m′ Σ⁻¹ (m′)ᵀ]+(a²+b₀²)/C_xy≤2u+2,
  E(z·𝒮)²≥4+4 m Σ⁻¹ mᵀ.
Also E L_r²=h₄−8u+E(z·𝒮)² by radial integration. Hence
  8P≤−4+18u−4ab₀−3v−16m Σ⁻¹ mᵀ.                              (6)
These are legitimate physical constraints, not independent moments freely assigned to ν. Their moderate-u sufficiency remains open.

They do exclude P>0 for every u≥32. Suppose P>0. From (5), (6), ab₀≥u−1 and 3v+16u²/v≥8√3u, necessarily 2u<v<8u/3 and ab₀/u<(18−8√3)/4−1/u<1.036−1/u. Retaining the −1/u gives c/u>sqrt(1−4.144/u+4/u²)>.935 for u≥32. Let δ=w_Y−k²/v>0, p=c−ku/v. Then m Σ⁻¹mᵀ=u²/v+p²/δ. Still by (6) and ab₀≥u−1,
  16p²/δ<(14−8√3)u<.144u.
Since C_xy>0, δ≤w_Y<v+4ab₀<6.811u. This gives |p|/u<.248, k/v>.687, and
  C_xy/u <1.036+(2/3)(1−.687²)<1.389.
On the other hand, the first score trace inequality above, even after dropping the extra positive conditional covariance terms in the two Σ⁻¹ forms, requires
  2u+2 ≥ 2(u²+c²)/v+(a²+b₀²)/C_xy
        > 1.5u−3.108+.719(u−2.072)>2u+2,
where the last numerical inequality holds already at u=32 and strengthens with u. All decimal constants are rounded in weakening directions. This contradiction proves P≤0 in that range. The middle range 2<u<32 and the positive radius contribution in (4) both remain.

## 4. The full phase-averaged creation-square Hessian does not give the needed upper bound on Λ₂

This exact consequence is included to record the sign of the missing comparison. Write K_c=Mσ((a†)²f,(a†)²f), L_c=∫Γ |W((a†)²f,f)|²/g ds. Let M₂=R₂/2, M₄=R₄/4, physical Wigner moments. Applying the ordinary creation-both-sides Bopp operator
  L_+=(|r|²−1−r·∇+Δ/4)/2
twice to w yields W_((a†)²f). Expansion, using ∫σ(r·∇)²w=4J−2Λ_n and ∫σ r·∇Δw=8N−2C_rad, gives
  4K_c=M₄+4M₂+2J−2Λ_n−Λ₂+C_rad+(1/16)∫σΔ²w.
Use (1) to remove the last derivative term:
  K_c=B+3M₂/2+J/2+N/2−Λ_n+C_rad/4.                           (7)
For vacuum this is K_c=2, as it must be (creation² gives √2|2〉). All terms in (7) are invariant under rotation of the common chart; this formula does not require zero trace.

The complex spin-two identity from GLOBAL_NODAL_SPIN_TWO_CURVATURE_BUDGET.md gives
  4L_c=L_node/16 + E_spin/4 +(1/4)∫Γ κΔw −C_rad/2 ,
  E_spin=∫Γ g[(κ−2r_n)²+(b−2r_t)²]
        =∫Γ g(κ²+b²+4|r|²+4).
Combining (7), (2), (1) and this last identity cancels the signed mixed term C_rad exactly. At X=0, where M₂=J(u−1) and N=J(u−2), the result is
  2K_c+4L_c = J[2E L_r²+6u−8]−Λ₂+ G_spin/16,
  G_spin=∫Γ g[(Δw/g+2κ)²+4b²].                               (8)
This exact sign is important. The full phase-averaged ambient Hessian for the legitimate direction (a†)²f gives (2K_c+4L_c≤J(h₄+|c|²)). Accordingly it implies
  Λ₂ ≥ J[2E L_r²+6u−8−h₄−|c|²]+G_spin/16.                   (9)
It is a **lower** bound for the radius-weighted flux. Thus simply bounding the created-state diagonal by the full Hessian cannot supply the opposite inequality needed to cancel the positive term in (4). The squeeze, rotation, pure-state tetra-moment constraints and fourth Laplace slack must be used jointly with sign-changing nodal geometry or a genuinely new Euler row.

At actual contact (4) concerns the frozen sign; the moving sign gives at least L_node/64, so even the P≤0 result does not control the remaining +Λ₂/8+Λ_t/4 against these two compensations. This is the exact residual problem and prevents treating the present result as S=1.