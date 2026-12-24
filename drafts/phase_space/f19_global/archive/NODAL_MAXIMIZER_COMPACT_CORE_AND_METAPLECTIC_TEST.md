# Compactness of the nodal-derivative quotient above one

This addresses the pure-state auxiliary variational problem C=sup N(f)/D(f), **not** the assertion C≤1 or the sharp F19 inequality. The domain is nonzero single-mode pure states of finite absolute second Husimi moment with D>0. Wigner and Husimi coordinates follow NODAL_SCORE_OU_DEFECT_IDENTITY.md; write H(f)=∫|F|γ, T=H², γ=e^{−|z|²/2}d²z/(2π), U(f)=∫|z|²|F|γ, M=||f||². N=−¼∫sgn(W)ΔW in physical phase coordinates; D=T Varν(F′/F)=H U−|∫z|F|γ|²−2H². All ratios are invariant under phase, nonzero scalar, and displacement.

## 1. Escape of variance over an arbitrary fixed background

Let f be nonzero of finite U, f_j=f+h_j with L_j=H(h_j)→0 and finite U_j=U(h_j). With ρ=2√2/π<1:

    D(f_j)=D(f)+H(f)U_j+o(1+U_j);
    N(f_j)≤N(f)+ρH(f)U_j+o(1+U_j).

Indeed A_g=exp(−|z|²/2)|F_g|. The triangle defect |A_{f_j}−A_f−A_h|≤2min(A_f,A_h) tends to zero in L¹ with weight 1+|z|² by dominated convergence. The first moment of A_h is at most √(L_j U_j), giving the D expansion.

For N, insert σ_j=sgn W_{f_j} in the signed Laplacian of self and cross terms. W_{f_j}→W_f uniformly by the displaced parity inequality and ||h_j||₂≤H(h_j). For finite U, W_f has integrable second derivatives: the coherent-pair insertion bounds them by products of absolute coherent amplitudes times polynomials of degree at most two. One can also extend from polynomials by angular Fejér approximation in the second-moment weighted norm. Both first and second weak derivatives of W_f vanish almost everywhere on {W_f=0} by the Sobolev zero-level property applied to W_f and then its first derivatives. Thus the signed f-only term tends to N(f), including when the zero set has positive measure. The h-only term in absolute value is ≤2L_j U_j+2L_j² by the signed pair-distance formula.

By the oscillator double commutator (or the Weyl symbol of [Q,[Q,X]]+[P,[P,X]]), with n̂=a†a:

    −ΔW(f,h)/4 = [W(n̂f,h)+W(f,n̂h)+W(f,h)−W(af,ah)−W(a†f,a†h)]/2.

The mixed term includes 2Re. The Gaussian score identity ∫ |ξ−conjugate(z)|² |F_h|γ=2L_j yields
     
    H(a†h)≤√(L_j U_j),            H(ah)≤√(L_j U_j)+√2 L_j,
    H(n̂h)≤ U_j+√(2 L_j U_j).

The same estimates hold with the fixed f. The only cross term that can contribute at order 1+U_j is Re W(f,n̂h). If H(n̂h)→0 its norm tends to zero. Otherwise take a subsequence with H(n̂h) bounded below; its normalized coherent amplitude vanishes locally, since h_j and all its Bargmann derivatives tend locally uniformly to zero. Normalized n̂h is therefore weakly escaping in the physical Hilbert space. The fixed-background real-cross escape bound from EXTREMIZER_TAILS_INDEPENDENT_AUDIT.md is limsup ∥Re W(f,g_j)∥₁≤ρ H(f) when H(g_j)=1 and g_j escapes weakly. Combining with the n̂h bound proves the claim. In particular for any α>ρ, N−αD is upper semicontinuous in the unweighted H topology on this domain; near any f with N<D the strict derivative inequality remains valid regardless of rank or far-out contamination.

## 2. Attainment above one in the strong weighted topology

Normalize H=1 and translate to ∫z|F|γ=0. Then U=D+2. Use two distinct published-in-this-folder inputs: EXACT_GAUSSIAN_MARKER_NODAL_THRESHOLD.md gives N<D whenever D≥1050; SHARP_NODAL_DERIVATIVE_COHERENT_BOUNDARY.md gives limsup N/D≤2/π whenever H²/M→1. Neither treats the noncoherent intermediate region on its own.

If C>1, a maximizing sequence may be chosen with D<1050, hence is uniformly tight for the bare H norm by the second-moment bound. Local Montel compactness (bounded Hilbert norms) upgrades to H convergence by tightness. Fatou gives U(f)<∞; limiting H is one. First moments converge by uniform integrability. If D tends to zero along a subsequence, D(f)=0 by lower semicontinuity, hence f is coherent by the zero score variance characterization. The projective boundary theorem then contradicts C>1. Finiteness of C follows as well: once D is bounded below on the maximizing subsequence, |N|≤(2U+2)H bounds all its numerators. A coherent limit with nonvanishing D is likewise excluded by H²/M→1.

At a noncoherent limit with D(f)>0 take a subsequence so D_j→D(f)+d, 0≤d≤1050. The escape lemma gives

    C(D(f)+d) ≤ N(f)+ρ d ≤ C D(f)+ρ d.

Since C>1>ρ, d=0, N(f)=C D(f) and U(f_j−f)→0. Thus a genuine finite-moment maximizer exists; after normalization/centering every maximizing sequence is precompact even for the *second-moment weighted* H norm. If S=sup J/T>1 then C>S: otherwise N≤S D everywhere in the domain, and integrating the OU defect at an attained S-maximizer gives ST−M≤S(T−M), contradicting M>0. Exponential localization of S-maximizers justifies applying the identity (or use the weighted approximation in the OU note). Do not identify the two optimizing states.

## 3. A finite-variation necessary condition, free from nodal coarea assumptions

Let G_ij=−¼∫ sgn(W_f)∂ij W_f. It is positive semidefinite: test any directional second derivative, integrate smooth convex absolute-value regularizations, and pass to the limit by the integrable derivatives (cutoffs justify IBP). Its trace is N(f). For every linear symplectic K, metaplectic covariance gives the exact identity

    N(U_K f)=tr(K⁻¹K⁻ᵀ G).

Metaplectic transforms preserve finite second absolute coherent moments; equivalently, changing to a fixed squeezed Schwartz window gives a Gaussian short-time Fourier overlap and its weighted convolution bound. For a C-maximizer f with C>1, N(f)>0 and consequently

    D(U_K f)/D(f) ≥ tr(K⁻¹K⁻ᵀG)/tr G.

In particular in *any* chosen axes, if U_{±s} denote the mutually inverse squeezes with singular values exp(±s),

    D(U_s f)+D(U_−s f) ≥ 2 cosh(2s) D(f).

The last statement is valid at finite s with weak derivatives and does not require shape differentiation of singular nodal sets or a fourth moment. These are constraints on the conditional maximizer, not a contradiction. The remaining question is whether such a noncoherent intermediate maximizer can have C>1.