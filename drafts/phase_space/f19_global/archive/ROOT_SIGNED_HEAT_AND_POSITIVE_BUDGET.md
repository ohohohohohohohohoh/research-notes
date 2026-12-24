# Exact root localization, terminal signed heat mass, and positive pair score
For a single-mode normalized Bargmann polynomial F, dγ=e^(−|z|²/2) d²z/(2π), H=∫|F|dγ, T=H². These are exact identities and partial structural facts, not an inequality comparing the two final integrals yet.

## Signed heat and its final approach to Husimi
Put d=1+4t, s=(2−d)/d on 0≤t≤1/4, ζ=√2(r_x+i r_y)/d and
P_s(ζ)=Σ_{k=0}^n (−s)^k |F^(k)(ζ)|²/k!.
The smoothed signed Wigner is W_t(r)=(πd)^−1 exp(−|r|²/d) P_s(ζ). This follows by the Gaussian characteristic function on coherent generators and polarization, or direct differentiation. Its actual negative mass N_t=∫(−W_t)_+ equals
 N_t = d/(2π)∫e^(−d|ζ|²/2) (−P_s(ζ))_+ d²ζ.
For every time t<1/4 the complexified polynomial is square-free, by the Laguerre-root splitting in SQUARE_FREE_WIGNER_NODAL_HEAT.md (s>0 just rescales v there). For the signed heat flow d∥W_t∥_1/dt=−2∫_{regular zeros}|∇W_t| dℓ for a.e. t: differentiate under the integral, integrate over positive/negative sign domains, gaussian infinity bounds and finitely many algebraic singular points contributing zero boundary flux. Uniform Gaussian x polynomial domination holds on the time interval. Consequently N_0=∫₀^(1/4)∫_{regular zeros of W_t}|∇W_t|dℓ dt, since W_(1/4) is nonnegative.

Let Z be the Bargmann roots with multiplicities. For distance D=dist(ζ,Z)>0,
 |F^(k)(ζ)/(k!F(ζ))|= |e_k((ζ−b_i)^−1)|≤binom(n,k)/D^k.
⇒ sum_{k≥1} s^k |F^(k)(ζ)|²/(k!|F(ζ)|²) ≤ exp(n²s/D²)−1.
In particular the negative set of P_s is inside the union of the disks |ζ−b|≤n sqrt(s/log 2), uniformly in root separations. For simple and multiple roots alike these are shrinking disks as s↓0 (at fixed F); no global degree-uniform bound is claimed.

For a root b of multiplicity m, write c_b=F^(m)(b)/m!. Uniformly on compact v,
 s^(−m)P_s(b+sqrt(s)v) → |c_b|² (−1)^m m! L_m(|v|²).
Indeed all terms k≤m have the displayed leading scaled derivatives; k>m contribute o(1). The negative sets lie in a fixed compact v-disk, and distinct root clusters are disjoint eventually. Thus if m0=min multiplicities of all roots,
 N_t ~ s^(m0+1) C_{m0} ∑_{b:mult=m0} exp(−|b|²)|c_b|²,
 C_m=∫₀^∞ [−(−1)^m m! L_m(x)]_+ dx >0.
The factor π from angular integration cancels d/(2π)→1/π. For simple roots C₁=1/2. This gives conditioned finite-root asymptotics, not the initial negativity N₀ from only the small-s term.

## Husimi deficit as the positive two-point energy of the SAME roots
Let ν(dz)=|F(z)|γ(dz)/H, L(z)=F'(z)/F(z), x=|z−y|²/4 and E₁(x)=∫_x^∞ e^(−u)du/u. Then exactly
  (T−1)/T = (1/4) E_{ν⊗ν}[e^x E₁(x)|L(z)−L(y)|²]
          = E_{ν⊗ν}[x e^x E₁(x)|Σ_b m_b/((z−b)(y−b))|²].
For proof use B_a(w)=F((a+w)/√2)F((a−w)/√2). Unitary change of variables under γ⊗γ and normalized Fock mass give
 T−1=∫γ(da)[∫|B_a(w)|γ(dw)−|B_a(0)|].
Distributionally ∆|B|=|B'|²/|B| for nonzero holomorphic B, with locally integrable singularity at a simple zero and no point mass (integrate over small circles). In two real dimensions convolution of ∆|B| over heat time 0≤t≤1/2 gives the radial Green weight E₁(|w|²/2)/(4π). Relative to γ(dw) that is ½ e^x E₁(x). Since B_a'/B_a=(L(z)−L(y))/√2, the formula follows by Tonelli and rotation. For the root formula note L(z)−L(y)=(y−z)Σm_b/((z−b)(y−b)). The apparent singularities are integrable with respect to ν⊗ν. The squared sum is essential; deleting cross terms is not valid. A coherent linear exponential factor cancels in the logarithmic-derivative difference after the accompanying displacement of Gaussian weights.

Full F19 reduces here to twice the first, nodal integral being at most the explicit two-point root energy times T, at t=0 physical state and all roots together. This final comparison is not proved herein.