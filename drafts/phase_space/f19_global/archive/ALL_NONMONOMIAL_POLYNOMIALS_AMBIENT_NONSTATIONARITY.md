# All unsqueezed finite non-monomials are nonstationary for the ambient one-mode F19 quotient

Working proof, December 23, 2026. This is **a stationary-point exclusion, not a proof of J ≤ H²** for every state (or even an independent pointwise bound for each polynomial). The argument is exact and contains no Fock cutoff, grid, or floating-point evidence. Sources for the ODE and period parts include independent parallel work. No priority claim.

**Claim.** Let P be any complex polynomial of degree n≥1 with leading coefficient a_n, and let s=ord_0(P). If s<n, the all-state ratio J/H² is not stationary at P, even against ordinary holomorphic polynomial tests. In particular such a P cannot be a maximizer of the ambient quotient. We do not assert monotonicity along every chosen family. Ordinary monomials are excluded from this statement by construction: rotational symmetry permits stationarity, and their direct estimates are separate.

## 1. Three analytic functionals

Use γ(dz)=exp(−|z|²/2)d²z/(2π); the Hilbert Fock norm has monomial square norms k!. Write P#(w)=conj(P(conj w)). Set
\[
 S(z,w)=\sum_{j=0}^n {(-1)^j\over j!}P^{(j)}(z)(P^\#)^{(j)}(w),
 \qquad \Omega=\{z:S(z,\bar z)<0\}.
\]
Ω is bounded semialgebraic (its leading radial term is positive). The cross symbol with variation p is the same sum with p^{(j)} in place of P^{(j)} in the first factor. For every polynomial p define
\[
 L_M(p)=\langle P,p\rangle,\quad L_-(p)=\int_\Omega S_{p,P}(z,\bar z)d\gamma,\quad
 L_H(p)=\int p(z){\overline{P(z)}\over |P(z)|}d\gamma .
\]
Values of the phase at the finitely many P zeros are immaterial. By directional differentiation and complexification (test p and ip), stationarity at S_*=J/H² would imply
\[
 L_M(p)-2L_-(p)= S_* H(P)\, L_H(p) \qquad\text{for every polynomial }p. \tag{1}
\]
Nodal sets of nonzero real polynomials have zero plane area; no smoothness of the real level set is required. L_M is a jet functional supported at 0, with value n!conj(a_n) on z^n and zero on all higher monomials. For any of the three functionals its Cauchy transform means the exterior germ L(1/(ζ-z)) obtained by summing its moments for |ζ| large. We compare continuations of these germs to 0.

## 2. Husimi phase carrier and differential equation

A finite-jet, compact carrier of L_H exists. Write P=a∏(z-b_j)^{m_j}. Use the positive Laplace integrals (one per distinct root)
\[
 |z-b_j|^{-m_j}={1\over\Gamma(m_j/2)}
    \int_0^\infty t^{m_j/2-1} e^{-t|z-b_j|²}dt .
\]
The resulting integral for bar P/|P| is absolutely convergent against any fixed polynomial after integrating z (Tonelli with |P| in the numerator). Complete squares: the normalized Gaussian measure has center c=(Σt_j b_j)/(1/2+Σt_j) in the compact hull of 0 and the roots and complex variance τ=1/(1/2+Σt_j). Its integral of bar P(z)p(z) is the sum, for 0≤j≤n, of τ^j conjugate(P^{(j)}(c)) p^{(j)}(c)/j!. After undoing the outer mixture, each coefficient has finite total variation: the magnitude of τ^j conjugate(P^{(j)}(c)) is at most E[|Z-c|^j |P(Z)|] in that Gaussian, by testing the reproducing moment (Z-c)^j. The centers are bounded; the integrated absolute moment is therefore at most a constant times ∫(1+|z|)^j dγ. Thus the compact carrier and exterior Cauchy germ are justified, regardless of whether 0 lies inside the stellar hull.

Write μ=(bar P/|P|)γ and R=∏(z-b_j) (no multiplicities). Let A=2∂_z−P′/P on rational functions. For every polynomial q the following ordinary differential operator annihilates L_H:
\[
 L_H({\cal D}q)=0,\qquad {\cal D}
    =[zP^\#(A)-(P^\#)'(A)]\circ (R^n\cdot).
 \tag{2}
\]
Indeed ∂_z μ=−(P′/P+\bar z)μ/2 away from the roots. Integration by parts replaces multiplication by \bar z with A acting on the holomorphic test. These formulas hold distributionally: μ is bounded near a root (times a smooth Gaussian), its classical first derivatives are O(1/distance), and excising circles leaves vanishing first-order boundary errors. R^n ensures that the first n applications on R^nq encounter no unremoved pole: after j applications each root has vanishing order ≥n−j. Gaussian tails dispose of infinity. Integrating ∂_{\bar z} of P#(\bar z)R^nq μ gives the starting identity for zP#(\bar z)−3(P#)'(\bar z). Finally [P#(A),z]=2(P#)'(A) gives (2). The composition D has polynomial coefficients, since after moving derivatives past R^n every local pole is removable.

For C=C_H the formal holomorphic differential adjoint satisfies D* C=polynomial. This follows termwise at infinity: putting p=(ζ-z)^{-1}, the Cauchy transform of multiplication by a polynomial b(z) is b(ζ)C−polynomial; that of taking j test derivatives is (−∂_ζ)^j. The compact carrier justifies passage from polynomials to the exterior kernel after applying D. Hence one obtains the classical order-n ODE
\[
 P^\#(A^*)(\zeta C)-(P^\#)'(A^*) C={\text{polynomial}\over R(\zeta)^n},\qquad
 A^*=-2\partial_\zeta-P'/P .
 \tag{3}
\]
Continue C along any path avoiding {0} and the roots. At ζ=0, A*=−2∂−s/ζ+holomorphic. The left side is regular singular with leading coefficient (−2)^n bar(a_n)ζ. Its indicial polynomial, after multiplication by ζ^{n−1} and division by the common nonzero constant, factors as
\[
 \prod_{j=0}^{n-2}[-2(\rho-j)-s] \;[-2(\rho+1)-s-n].
\]
The product preceding the bracket is 1 for n=1. To verify it, the top contribution of P#(A*) to ζC and of (P#)'(A*) to C on ζ^ρ has degree ρ+1−n; regular terms in A* and lower terms in P# are higher order. The forcing after the same multiplication is O(ζ^{-1}), since R (squarefree) has at worst a simple zero at 0. Thus the Frobenius powers are bounded below by
\[
 \rho_{\min}=-1-(n+s)/2.
\]
For clarity on inhomogeneous resonance: write the scalar equation in Euler operator θ=ζ∂, with analytic coefficients and analytic nonzero top θ^n coefficient. The associated first-order Euler system for (C,θC,...,θ^{n−1}C) has forcing analytic times ζ^{-1}; adjoining the component ζ^{-1} with θζ^{-1}=−ζ^{-1} gives an analytic regular singular homogeneous system whose indicial exponents are the roots above plus −1. Standard convergent Frobenius solutions (possibly logarithms) show that along a fixed ray on **every** continued branch, C=O(|ζ|^{ρ_min}(1+|log|ζ||)^N) for some N. In particular, for s<n,
\[
 \zeta^{n+1} C_H(\zeta)\longrightarrow 0 . \tag{4}
\]
This argument does not require the origin to lie on the boundary of any convex hull.

## 3. Area-to-boundary period, including singular physical nodes

For each j define the entire primitive
\[
 B_j(z,w)=\int_0^w e^{-zu/2}(P^\#)^{(j)}(u)du .
\]
Then Cauchy–Green gives the identity for polynomial p
\[
 L_-(p)={1\over4\pi i}\sum_{j=0}^n {(-1)^j\over j!}
           \int_{\partial\Omega} p^{(j)}(z) B_j(z,\bar z)\,dz. \tag{5}
\]
The cycles carry the usual positive planar orientation (clockwise on holes); internal real interfaces shared with opposite orientations cancel. Formula (5) holds by splitting semialgebraic boundaries into finitely many algebraic arcs and ignoring their finitely many vertices, or excising shrinking disks at those vertices. A zero at which the sign does not change gives no spurious boundary term. The factor 1/(4π i) is from dbar z∧dz=2i d²z and dγ. Regard these curves as closed or relative paths on the normalization of the reduced algebraic curve S(z,w)=0, endpoints at singular points if necessary. On the finite-w part, p^{(j)}(z)B_j(z,w)dz is a holomorphic differential, even across ramification on that normalization. A curve could have vertical components only if S(z0,w) vanished identically; this does not happen: the first nonzero P^{(j)}(z0) multiplies the unique highest nonzero w-degree term. Use the finite covering over the z-plane minus a finite bad set B of roots, branch/singular values (for the reduced curve) and 0.

**Continuation construction.** The following details keep track of the branch of the Cauchy transform, and of possible winds at infinity over z=0. Initially deform (5) only for *polynomial* p; introduce a Cauchy kernel after the deformation so no moving test pole is ever crossed. Choose coordinates for a terminal slit along a fixed straight ray from a small disk about 0 out to infinity, bent away from the rest of B if needed. Choose a second ray from 0 pointing in a different direction for incoming integration paths to the origin. Remove small disjoint disks about the members of B. On the finite unramified cover of the complement, projected closed walks are represented by words in small puncture loops and connecting paths; these generators can be chosen off the slit except for the shrinking circle about its endpoint 0. Relative paths whose endpoints project to B are treated by keeping their local incoming segments, and decomposing their middles into such words. This follows from the usual punctured-plane graph spine (or choice of paths from a basepoint to each puncture), followed by unique path lifting. Physical endpoints over 0, if present, have finite w. Local incoming segments may be chosen radial in their projections, with limiting branch selected on the normalization; changes are absorbed in the puncture loops. Nonzero punctures, endpoints and connecting paths can be kept a positive distance from a sufficiently small disk about 0 and from the open chosen slit.

Shrink the puncture loops about 0. At a **finite-w** branch the portions on the shrinking circle give zero in the limit for each polynomial p (B_j bounded, circle length O(radius)), even for a nontrivial finite permutation of sheets. If incoming and outgoing sheets differ, their two radial paths remain, ending at 0, with bounded coefficients B_j; if the same they cancel. The retained fixed paths therefore define finite jet measures along the chosen radial legs with no atom at 0. Their Cauchy kernels are holomorphic off the legs. Approaching along the terminal slit, |ζ-z|≥c(|ζ|+|z|) on those radial legs locally, with c>0. By dominated convergence, every such contribution to ζ^{n+1}C_-(ζ) tends to zero; none of the lower jets j<n can yield a top pole. Paths outside the disk give bounded germs at 0.

On a **diverging** sheet above 0, the next section proves w=v(z)/z with v analytic near 0 and v(0)>0. Each such sheet is unramified, so the incoming and outgoing legs of a generator cancel exactly. The integral around it is the residue of a meromorphic differential (for polynomial p), counted with an integer multiplicity m_l from oriented puncture loops. There can be no noncancelling open radial leg to a pole point: the original physical endpoints over 0 have finite w and the diverging sheet is fixed by local monodromy. Each integral of a closed generator around a pole is independent of the basepoint legs. Thus the common exterior moment germ has a continuation along the slit represented by an integer sum of local residue jet functionals plus the finite paths above. Substituting p=(ζ−z)^{-1} into that representation near infinity and then continuing along the open slit gives the asserted common branch. This local calculation permits simultaneous interior nodal crossings, ramification, regions with several holes, and nested loops.

## 4. Pole sheets above the origin and the transcendental top coefficient

For s=0 there are no diverging sheets. For s>0, put w=v/z. Uniformly on bounded v,
\[
 z^{n-s} S(z,v/z)\longrightarrow
      a_s\bar a_n\,v^{n-s}(-1)^s s! L_s^{(n-s)}(v).
\]
Taylor expansion proves the formula: the terms j≤s give the falling factorials (s)_j(n)_j, while j>s vanish. The s roots v_l of the associated Laguerre factor are distinct, positive real algebraic numbers (orthogonality and rational coefficients). They extend to holomorphic v_l(z) by the implicit function theorem. Since S(0,w) has degree n−s, there are precisely n−s finite roots with multiplicity, by Rouché on a large fixed circle. This accounts for **all** diverging sheets.

On sheet l, the change x=zu in B_j yields a Laurent expansion with pole order at most n−j+1, because the integrals of x^k e^{-x/2} up to v_l(z) are analytic near 0. Hence each residue functional from (5) has jet order ≤n. Evaluate it on the monomial p=z^n to determine its top coefficient (corresponding to [z^n]p). Only the top w^n term of P# survives in the residue: each lower power w^k acquires a factor z^{n-k-1}, analytic when k<n. The top-degree factorial sum gives the ordinary Laguerre polynomial,
\[
 R_l(z^n)=\tfrac12\bar a_n(-1)^n n!
       \int_0^{v_l} L_n(x)e^{-x/2}dx
     =\bar a_n n! [1-Q_n(v_l)e^{-v_l/2}].                 \tag{6}
\]
Here Q_n is the rational-coefficient polynomial solving Q_n−2Q_n'=(-1)^n L_n; its value at 0 is 1 by the elementary Laguerre Laplace integral ∫₀^∞ L_n(x)e^{-x/2} dx=2(-1)^n (or integrate the Laguerre generating function). The factor 1/2 comes from 2πi times the prefactor in (5). In particular, oriented signs need not be known. The preceding representation proves on the arc into zero
\[
 \lim_{\zeta\to0}{\zeta^{n+1} \,[C_M(\zeta)-2C_-(\zeta)]\over \bar a_n n!}
   =1-2\sum_l m_l+2\sum_l m_l Q_n(v_l)e^{-v_l/2}.          \tag{7}
\]
The constant term is **an odd integer**, including when the sum is empty. Each other coefficient is algebraic and the v_l are distinct nonzero algebraic numbers. By Lindemann–Weierstrass, the exponentials of the distinct algebraic numbers 0,−v_1/2,...,−v_s/2 are linearly independent over the algebraic numbers. Therefore (7) is nonzero, even if some Q_n(v_l) happen to vanish. No requirement of integral/rational/real coefficients of P: its only occurrence in the leading coefficient is the common, nonzero \bar a_n.

## 5. Consequence and limitation

Identity (1) would identify the exterior germs and their continuations on the same slit. Equations (4) and (7) give different top coefficients, a contradiction. Since equality of all polynomial moments would imply the impossible identity, some ordinary polynomial perturbation (either sign and real or imaginary quadrature) increases J/H² to first order. The algebraic/transcendence argument does not give a useful universal gap or a practical low-degree destabilizing direction.

Thus, combined with the separate exclusion of a nonzero squeeze in finite stellar rank, the number-state estimates, and invariance under displacement/rotation, no finite stellar-rank state can *attain* a hypothetical S>1. Given the separate attainment theorem, a violation, if any, must have an infinite-stellar maximizer; approximating finite polynomials are **not ruled out as witnesses with ratio >1**. No inference that all finite-polynomial ratios ≤1, or that an infinite-dimensional extremum does not exist, is justified by this stationarity argument.

Sources for standard facts: [NIST DLMF, classical Laguerre polynomials](https://dlmf.nist.gov/18.5); [NIST, regular singular points and logarithmic solutions](https://dlmf.nist.gov/2.7); [formalization of Hermite–Lindemann–Weierstraß](https://isa-afp.org/entries/Hermite_Lindemann.html). Related local notes: BOUNDED_NEGATIVITY_FINITE_STELLAR_AND_COMPLEX_NODAL_CARRIERS.md; SQUEEZED_FINITE_STELLAR_NONSTATIONARITY.md; REGULAR_NODAL_QUADRATURE_CARRIER.md.
