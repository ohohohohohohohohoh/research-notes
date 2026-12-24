# Transported ambient Euler rows: a fourth-order radius upper bound and the exact terminal Schur obstruction

Continuation of SIGNED_TERMINAL_QUARTIC_RADIUS_SCORE_AND_CREATION_WARD.md. This is an optimizer-only result in the zero-trace branch X=N−SD=0, with the same physical and Bargmann conventions. It is not a global sharp proof. In particular the sign of h₄−6u+4−|c|² below is NOT assumed negative. The principal advance is the exact coupling to fourth-order tilt slack Q₄ and the mixed residual of the dilation row. In the end ordinary PSD constraints give the *opposite* inequality to that which a frozen fourth-order contradiction would require.

## 1. Legitimate translated support and second Euler residual

Let f be centered and attain S=J/T, with the proven linear exponential localization. Use ordinary Bargmann translations F_a(z)=F(z+a) on a small complex neighborhood; G_a(z)=G(z+a). Let ℓ(G)=∫G conj(F)/|F| γ₂, M(G,F)=∫σ S_{G,F} γ₂ (equivalently ∫σ W(g,f) physically). Set
  h_a=e^{−|a|²/2} ∫e^{Re(conj(a)z)} |F|γ₂,
  l_a(G)=e^{−|a|²/2} ∫e^{Re(conj(a)z)} G conj(F)/|F| γ₂,
  m_a(G)=e^{−|a|²/2} ∫e^{Re(conj(a)z)} σ S_{G,F} γ₂,
  r_a(G)=S h_a l_a(G)−m_a(G).
Here S_{G,F} is the lab Gaussian-divided Wigner symbol in variable z. These integrals are exact for translated waveforms. The translated sign transports because the Gaussian inverse-heat polynomial/entire symbol is translation covariant and the overall Gaussian is positive. For the actual translated defect e(a)=S H(F_a)^2−J(F_a), the Laplace tilt equality at second order gives e(a)=O(|a|⁴). All these scalar transforms are real analytic locally by the coherent-amplitude exponential tails of the optimizing state. Polynomial derivatives and finite fractional derivative weights are paid by a smaller linear exponential tail. In particular G=nF=zF′ and G′=F′+zF″ are legitimate even at multiple Bargmann zeros. Zero-trace fractional transport proves r_0=∇_a r_0=0 and M(Q,F′)=0 for all the tests used here, including G′ and zG.

The following exact algebraic identity follows by two Bopp steps, no integration by parts on the sign:
  z S_{G,F}=S_{zG,F}+S_{G,F′},
  |z|² S_{G,F}=S_{zG,zF}+S_{G,F}+S_{nG,F}+S_{G,nF}+S_{G′,F′}.      (1)
The Leibniz derivative of zG supplies the extra S_{G,F} in the second line; dropping this term changes the weighted-radius constant. The coherent counterpart, by Gaussian holomorphic integration by parts off the isolated Bargmann zeros, is
  ℓ(|z|²G)=2ℓ(G)+2ℓ(nG)−ℓ(zξ G).                               (2)
Zeros are handled by the locally integrable derivative and vanishing boundary term, as in OPTIMIZER_SQUEEZE_SCORE_ISOTROPY.md. For G=nF the last term is absolutely integrable by the weighted first-score Fisher identity, and the needed derivative integrals have exponential weights.

Differentiate the three displayed Laplace transforms twice in the two real coordinates of a, use centering ℓ(F′)=0 and Eνz=0, Euler and the first signed null row. From (1)–(2) obtain
  Δ_a r_0(G)=SH[(u−1)ℓ(G)+ℓ(nG)−ℓ(zξ G)]−M(zG,zF)−M(G,nF).     (3)
For completeness the pure holomorphic second derivative is particularly clean:
  ∂_{conj(a)}² r_0(G)=[SH c ℓ(G)−M(G,F″)]/4.                    (4)
The factor 1/4 follows from Re(conj(a)z)=(conj(a)z+a conj(z))/2, and the derivative of the common Gaussian contributes no pure second complex derivative at zero. In (4) use z²S_{G,F}=S_{z²G,F}+2S_{zG,F′}+S_{G,F″}. Formula (4) is a control on the second signed annihilation row in terms of quartic translation stability; it does not assert that row is identically zero.

## 2. Exact trace residual of the dilation row

Now G=nF. Continue notation B=M(nF,nF), A=Re M(n²F,F)=J E L_r², u=h₂, L_r=Re(zξ), L_i=Im(zξ). Write A₁=M(nF,F)=J(u−2), E_c=Re M(z nF,zF). The previous signed fourth identity uses physical Λ₂=∫Γ |r|²g ds and R_j=∫|√2r|^j |w|. Direct Gaussian multiplication in physical coordinates (or Bopp n_left and n_right) gives
   Δw=(2|z|²−4)w−8 Re[γ₂ S_{nF,F}]
in lab z=√2r with the Gaussian density matched to the same Lebesgue measure; equivalently integrate the symbols against γ₂. Multiply by |z|² and use the weighted Kato measure:
   ∫σ |z|²Δw=8J−4Λ₂
             =2R₄−4R₂−8(E_c+A+A₁+B).
The sum E_c+A+A₁+B is exactly the integral from (1), with M((nF)′,F′)=0. Thus
   E_c+B=R₄/4−R₂/2−J−A−A₁+Λ₂/2.
Insert into the real part of (3). Because E L_r²−Re E(zξ)²=E L_i² and the weighted Fisher integration gives E|zξ|²=h₄−6u+4, we obtain first
   R_mix:=Re Δ_a r_0(nF)=J(h₄+u²−7u+4)−R₄/4−Λ₂/2.
At zero trace R₂=2J(u−1) and Q₄=2h₄+4u²+2|c|²−R₄/J−8R₂/J−8≥0. Therefore
   R_mix = [ J(h₄−6u+4−|c|²+Q₄/2)−Λ₂ ]/2.                    (5)
The h₄−6u+4 (NOT h₄−8u+8) constant retains the extra n row in (1). Vacuum check: u=2,h₄=8,c=0,Λ₂=Q₄=0, so R_mix=0.

## 3. A true upper bound on the radius-squared flux from quartic contact

The real dilation direction G=nF has frozen local Hessian coefficient
   C=J[(u−2)²+E L_i²]−B ≥0.
Let L_node=∫Γ(Δw)²/g and C_mov=C−L_node/16≥0, the (possibly only compact-exhaustion lower correction) bound from REGULAR_NODAL_HEAT_MOTION_BUDGET_AND_FRACTIONAL_AUDIT.md. We will use C_mov, not assume a global Taylor expansion through all remote nodes.

For a unit direction e in the real a-plane let a=t e, and perturb by the legitimate real direction τG_a with τ=v₀ t² for any fixed real v₀. Because the Gaussian coherent norm is twice differentiable along this direction with continuous second coefficient under translation, its real frozen defect expansion has quadratic coefficient C in τ, linear coefficient 2 Re r_a, and constant e(a). To justify the joint small-a small-τ expansion, change variables back to F,G; the pointwise norm remainder is bounded by constant times τ² |G|²/|F|, which is integrable with a small linear exponential margin. The pointwise second expansion holds away from the isolated zeros, and weighted dominated convergence proves the assertion, including mixed a→0. The squared H remainder is controlled by its first directional norm bound. The frozen Wigner support is exactly quadratic in τ with the same transported sign; the cross integrals have the necessary moments. 

On any compact regular Wigner crossing chart, F_a has the original node manifold mapped by an ordinary translation, with a smooth positive prefactor varying smoothly in a. The localized moving-sign gain over frozen support, divided by τ², converges to the corresponding chart integral of (2 Re W(nf,f))²/g. This follows by the regular normal-coordinate calculation of the preceding nodal heat note, uniformly for small a on each fixed compact chart. The perturbation quadratic in τ does not change this limit. By nonnegativity of the moving-sign gain and Fatou over exhausting compact chart covers, its full liminf is at least L_node/16 since 2 Re W(nf,f)=−Δw/4 on the nodes. Thus C_mov is the correct upper quadratic remainder in the gap for these scaled perturbations. We have not asserted that distant nodal defects contribute exactly this much.

Write e₄(e)=lim e(te)/t⁴, nonnegative. It equals J times the directional fourth-moment deficit in the Laplace comparison divided by 24, since lower moments agree. Local nonnegativity of the actual perturbed gap then gives for all v₀ in R
   0≤ e₄(e)+v₀ Re ∂_e² r_0(G)+C_mov v₀².
If C_mov=0 the mixed coefficient must vanish; otherwise minimizing yields the same discriminant bound
   (Re ∂_e² r_0(G))² ≤4 C_mov e₄(e).
Uniform angular averages give E_e e₄(e)=J Q₄/64 and E_e Re ∂_e²r=R_mix/2, using E_e(e·x)^4=3|x|⁴/8 and E_e e e^T=I/2 in 2D. Cauchy gives
   |R_mix|≤(1/2) sqrt(C_mov J Q₄).
Together with (5) this is the promised *two-sided* actual radius-weighted comparison:
   |Λ₂−J(h₄−6u+4−|c|²+Q₄/2)| ≤ sqrt(C_mov J Q₄).               (6)
This is not just a bound in terms of low optical moments. Both Q₄ and C_mov arise from the same optimizer's signed translated/dilated supports.

## 4. The exact nonclosing Schur sum

The companion exact identity was
   K₂=J P+(Λ₂+2Λ_t)/8−JQ₄/32,
   P=3/2−7u/4+h₄/8+u²/4+|c|²/8−(1/2) E L_r².
Now C=J[2u−v+2E L_i²]+Λ_t with v=h₄−u², because B=A−Λ_t. Inserting (5) and collecting all terms gives the unusually simple exact identity
   K₂=C/4+J Q₄/32−R_mix/4.                                     (7)
In particular
   K₂−L_node/64 = C_mov/4+JQ₄/32−R_mix/4
       ≥ [8C_mov+JQ₄−4 sqrt(C_mov JQ₄)]/32
       = [4 C_mov+(2 sqrt(C_mov)−sqrt(JQ₄))²]/32 ≥0.             (8)
One needs the OPPOSITE strict inequality for a contradiction to local terminal gap positivity. Inequality (8) is not itself an asymptotic formula for the actual OU gap (additional remote nodal motions can contribute), and does not preclude a new argument exploiting such motions. It says that for the currently identified, compactly exhausted local correction, full translated Euler plus the real-dilation moving-sign PSD already force positive terminal slack, strictly unless C_mov=Q₄=0. Simply bounding Λ₂ by C_mov and Q₄ cannot turn this sign around. Nor can the earlier amplitude-bracket nonpositivity P≤0 by itself: exact cancellation into (7) retains this positive Schur sum.

Why the factors are meaningful: terminal OU descendants use a=√t times a circular complex Gaussian of variance one and a deterministic log dilation −t/2 at leading order. The averaged fourth translation coefficient is JQ₄/32 since E|Y|⁴=2, the real second-order dilation cost contributes C/4, and the mixed residual's average contributes −R_mix/4 (each real Gaussian coordinate has variance 1/2). There is no numerical coincidence; these are precisely the averaged coefficients of the legitimate nonnegative two-parameter gap. The same reasoning leaves the strict first-trace branch completely open.

Consequently a terminal proof needs more than second-order ambient positivity and a fourth translation contact. It might force *both* exact fourth tilt flatness and exact moving-dilation flatness, or quantify additional nonlocal/moving-sign gain not covered by compact L_node, or avoid terminal Taylor subtraction entirely. The bounded-variance P result in the companion note remains valid, but neither note proves any violation or correction of the established global F19 bound.