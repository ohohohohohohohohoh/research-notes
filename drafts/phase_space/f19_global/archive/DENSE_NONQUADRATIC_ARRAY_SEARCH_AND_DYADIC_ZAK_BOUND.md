# Dense nonquadratic critical arrays: exploratory search and rigorous multi-peak Zak obstruction

Private F19 research record. The finite search found no counterexample, and the asymptotic theorem below excludes a genuine all-cardinality nonlinear-profile class. Neither is an arbitrary-array bound or a solution of F19.

## 1. Exact physical convention and bounded numerical exploration

Use the critical square lattice \(\ell=k=\sqrt{2\pi}\) and normalized Gaussian \(G(x)=\pi^{-1/4}e^{-x^2/2}\). An array of arbitrary complex coefficients defines
\(f=\sum e_{mn}e^{imkx}G(x-n\ell)\).
With cell center \(s=(q,p)\), define
\[
 C_s(m,n)=e_{mn}e^{i(mkq-n\ell p)/2},\qquad
 K_s(r,u)=(-1)^{ru}e^{-[(p+rk)^2+(q+u\ell)^2]/4}.
\]
The proven fixed-critical-lattice formulas are
\(X=\mathbb E_s\|K_s*C_s\|_1=2H,\quad
Y=\mathbb E_s\|K_s*C_s*\bar C_s\|_1=2J\);
conjugation is entrywise, not reflection. Ratio \(R=J/H^2=2Y/X^2\). The Gram matrix of physical ordered lattice states is
\(G_{ij}=(-1)^{(m_i-m_j)(n_i+n_j)}
e^{-\pi[(m_i-m_j)^2+(n_i-n_j)^2]/2}\), so \(M=e^*Ge=\|f\|_2^2\). Write area \(A=H^2/M\).

Saved \`dense_nonquadratic_array_search.py\` implements the exact sampled convolution using zero-padded FFT, truncating kernel labels at \([-5,5]^2\) with centered cell. Each omitted kernel absolute tail is bounded by Gaussian products; for one-axis \(|r|\ge6\), the first omitted term is at most \(e^{-\pi(5.5)^2/2}\), followed by a geometric ratio at most \(e^{-6\pi}\), so the l1 kernel tail is <\(10^{-19}\) uniformly per cell (before multiplication by coefficient l1 or its square). Padding period is at least \(4R_{\rm idx}+11\), hence there is no circular aliasing in retained finite convolutions.

Analytic real gradients use the adjoints of Gaussian convolution:
\(dX=\Re\langle\operatorname{sgn} A_s,K_s*\delta C_s\rangle\),
\(dY=2\Re\langle\operatorname{sgn} B_s,K_s*\overline C_s*\delta C_s\rangle\),
since \(B_s\) is real, followed by phase pullback and cell mean. The six deterministic directional gradient checks at random starting points had error below \(2\times10^{-10}\). The homogeneous objective is
\[
 R-8(1.15-A)_+^2.
\]
This penalty is exploratory: it discourages collapse to a coherent state, but is not a hard constraint, nor part of F19. Six broad nonquadratic starts (cubic phase, trigonometric phase, random phase, near-Zak carrier with cubic modulation, irregular amplitude, multiharmonic) on 5x5, 7x7 and 9x9 supports were optimized over ALL complex coefficients, not only over phase parameters. First pass 48 L-BFGS iterations with 6x6 midpoint grid and independent 12x12,24x24 cell grids. Then same six arrays, 160 iterations with 12x12 grid, and independent 24x24,48x48 grids. Single computation thread, no GPU. The latter stage stopped at iteration limits rather than asserting optimization convergence.

All final independent 48x48 ratios:

| Support | Start | Ratio | H²/M | J/M |
|---|---:|---:|---:|---:|
|5x5|0|0.9568704872|1.1337215815|1.0848247221|
|5x5|1|0.9603564826|1.1333345681|1.0884051994|
|5x5|2|0.9574388323|1.1348633930|1.0865622819|
|7x7|3|0.7520806002|2.9609424333|2.2268673623|
|7x7|4|0.8110133695|2.1750585369|1.7640015528|
|9x9|5|0.7430331978|3.2710043779|2.4304648431|

Largest final difference between medium (24²) and fine (48²) ratios <.00224. None close enough to exceed 1. These are **not certified spatial quadrature bounds** or a bound on other arrays; coarse-grid optimizer can exploit small alias of the absolute-value integration. Native files DENSE_NONQUADRATIC_ARRAY_SEARCH_RESULTS.json and DENSE_NONQUADRATIC_ARRAY_REFINEMENT.json contain exact saved coefficient doubles, validation grid outputs and metadata per run. To reproduce refinement, import the saved search module in this folder, read first JSON, for each row set \(z=e\) from coefficients, call Eval(R,12).objective as cost with its analytic gradient with scipy.optimize.minimize(method="L-BFGS-B", maxiter=160, ftol=1e-11, gtol=1e-6,maxls=20), normalize z in Euclidean norm, evaluate Eval(R,24) and Eval(R,48). No strict candidate was found, so no interval proof about a purported violation is implied.

## 2. Rigorous new obstruction: many narrow Zak patches

Use the same fixed critical lattice. The Zak section has quasi-periodic chart transition factors and one Gaussian reference section ZG with simple zero. Its fiber formulas and chart estimates are proved in CRITICAL_LATTICE_ARRAY_AUDIT_AND_ZAK_LOCALIZATION_BOUND.md: for a section F supported on a disk of radius \(\epsilon\) in the torus, local absolute Fourier norm \(L=\|F\|_{\mathcal A}\) satisfies \(H(f)\ge cL\). Constants are uniform in the disk center and sufficiently small epsilon, since the shifts of ZG bounded away from its isolated zero occupy a uniformly positive cell fraction and a fixed local reciprocal multiplier works there.

Here is the extension with pair centers, different radii and cancellations. Let \(F_i=Zf_i\) be supported in disks \(U_i\) of radii \(r_i\), with local Wiener norms \(L_i\) (finite). The exact B cross-fiber is Fourier of \(F_i\,\overline{Z D(s)\Pi f_j}\), having support only when the shifted reflected disk \(s-U_j\) intersects \(U_i\), equivalently \(s\in U_i+U_j\). Its normalized cell area is at most \(C(r_i+r_j)^2\). On those shifts the local Wiener product norm is at most \(C L_i L_j\). The constant is uniform in center and shift: translate the local lifts to any of finitely many fixed charts; multiplication by smooth bounded transition and Weyl phases on fixed cutoffs has uniform Wiener norm, and translations/reflections preserve that norm. This does not extend section representatives discontinuously across a torus seam. The exact Wigner half-cell factor only changes the fixed constant. Thus
\[
 \|W(f_i,f_j)\|_1\le C(r_i+r_j)^2 L_i L_j.\tag{1}
\]
No phase or profile smoothness is needed beyond finite local Wiener norms. If radii are not tiny but bounded above, the estimate extends by fixed finite chart partitions and area at most 1.

In particular suppose F is supported in K disks of equal radius \(\epsilon\), centers separated by \(>4\epsilon\). A smooth periodic cutoff \(b_i\), equal to 1 on \(U_i\), zero outside the radius \(2\epsilon\) disk, has uniformly bounded Fourier absolute coefficient sum. Indeed fixed compactly supported smooth cutoff scaling gives coefficients \(O(\epsilon^2(1+\epsilon|j|)^{-4})\), whose absolute sum is bounded. Multiplication by \(b_i\) in Zak is a physical sum of lattice shifts, preserving H up to that Fourier norm because each displacement preserves H. Consequently \(H(f_i)\le C_0 H(f)\) for \(Zf_i=b_iF\), exactly isolating the patches. The single-disk lower bound yields \(L_i\le C H(f)\). Sum (1) over i,j and use Wigner bilinearity:
\[
 \boxed{\quad J(f)/H(f)^2\le C_1(K\epsilon)^2.\quad}\tag{2}
\]
Uniform even when K grows and the patches have arbitrary complex relative signs and internal oscillations, provided \(K\epsilon\to0\). This is a genuine improvement from a single-disk obstruction and covers pair interference via the sumset support rather than a triangle on physical coherent coefficients.

## 3. Rigorous \(O(N^{-2})\) ratio for broad slowly varying nonlinear-phase arrays

Use normalized angular torus coordinates \(\theta\in(\mathbb R/2\pi\mathbb Z)^2\) dual to the ordered integer lattice labels (the physical Zak coordinates differ by a fixed scaling and one sign). Fix finitely many distinct centers \(\theta_a\) and smooth complex Schwartz profiles \(\phi_a\), omitting any zero profile. In particular one may take \(\phi=e^{-Q(x)}\eta(x)e^{i\psi(x)}\) with a smooth compactly supported taper eta and **arbitrary smooth nonlinear phase psi**. No positivity or quadratic assumption. Define the arrays
\[
 e_j^{(N)}=\sum_a e^{-ij\cdot\theta_a}\phi_a(j/N),
 \qquad j\in\mathbb Z^2.
\]
These are finite for compact profiles, and absolutely summable otherwise. Zak multiplication gives \(F_N=ZG\,Q_N\), and Poisson summation (plus-sign transform \(\widehat\phi(y)=\int \phi(x)e^{iy\cdot x}dx\)) gives exactly
\[
 Q_N(\theta)=N^2\sum_{a,k\in\mathbb Z^2}
  \widehat\phi_a(N(\theta-\theta_a+2\pi k)).
\]
In this notation a ranges over the fixed finite profile list and k over the lattice. The terms and all derivatives converge absolutely. For each a select a fixed small ball around theta_a mutually disjoint and in a smooth lifted chart. Dyadically partition that ball into core radius \(1/N\) and annular cutoffs at \(r_j=2^j/N\) up to this fixed ball radius; choose the cutoffs as differences of fixed smooth radial dilates, with an outer fixed cutoff. The supports of annular pieces are contained in disks of radius \(C r_j\); the derivative-scaled cutoffs have uniformly bounded finite-order derivatives. Outside all these balls, the periodic multiplier \(Q_N\) and any fixed number of derivatives are \(O_L(N^{-L})\) for every L, by Schwartz decay. Multiplying by a fixed smooth outer cutoff therefore has Fourier l1 norm \(O_L(N^{-L})\) (4 or more derivatives suffice); synthesize against ZG to obtain H-small remainder.

Let \(s=2\) if any of the centers has ZG nonzero, or \(s=1\) if the sole distinct center is the common Gaussian Zak zero. For any B>0 each local Zak piece above has
\[
 L_{a,j} \le C_B N^s(1+2^j)^{-B}.\tag{3}
\]
Proof: on scaled angular chart \(\theta=\theta_a+r_j v\), the Poisson term at this center is \(N^2\widehat\phi_a(2^j v)\). On annuli v is bounded away from zero; any derivative of fixed order ≤4 in v costs only a power \(2^j\), absorbed by Schwartz decay with a larger exponent. The core j=0 needs only a uniform smooth bound. Far centers and periodic images have all fixed derivatives negligible to arbitrary powers of N, hence to the required powers of \(2^j\le CN\). ZG has bounded scaled derivatives. In the zero-center case, the simple zero and derivative chain rule make those scaled derivatives \(O(r_j)\); the cost \(N^2r_j=N2^j\) is absorbed by one more decay power. All cutoff products have fixed compact support in the scaled chart. A smooth scaled piece of amplitude B0 with four derivatives uniformly bounded has Fourier coefficients \(O(B_0 r_j^2(1+r_j|k|)^{-4})\), and so has Wiener norm \(O(B_0)\). This proves (3), including the finite last annulus.

For the lower \(H(f_N)\ge cN^s\), use the coherent resolution \(f=\int A_f(z)D(z)G\,d\mu_z\) with \(\int|A_f|=2H\). The reference ZG is uniformly pointwise bounded under all displacements (translations on the Zak torus and modulus-one gauge), giving \(\|Zf\|_\infty\le C H(f)\) for finite-H states by uniform integrability. At a nonzero-center choose fixed y with \(\widehat\phi_a(y)\ne0\). Evaluation at \(\theta_a+y/N\) gives modulus asymptotic \(N^2 |ZG(\theta_a)\widehat\phi_a(y)|\). Other distinct centers contribute superpolynomially small. In the sole-zero case choose nonzero y with \(\widehat\phi_a(y)\ne0\), possible as transform smooth nonzero. The simple complex Zak Gaussian zero has invertible real first derivative in these fixed angular coordinates, so \(N\, ZG(\theta_a+y/N)\) tends to a nonzero value, giving modulus asymptotic \(c N\). This proves the asserted H lower with constants depending on fixed profiles and centers.

Now sum (1) and (3), taking B>3:
\[
 \begin{aligned}
 J(f_N)&\le C\sum_{a,b,j,k}(r_j+r_k)^2 L_{a,j} L_{b,k}+o(N^{2s-2})\\
 &\le C' N^{2s-2}\sum_{j,k\ge0}
       (2^j+2^k)^2(1+2^j)^{-B}(1+2^k)^{-B}\\
 &=O(N^{2s-2}).
 \end{aligned}
\]
The omitted H-small remainder is controlled by the known polarized bound on Wigner H products; \(\sum L_{a,j}=O(N^s)\) gives H(f_N)=O(N^s) by the upper chart norm estimates and remainder. Thus
\[
 \boxed{J(f_N)/H(f_N)^2=O_{\phi,\theta}(N^{-2})}.
\]
For Schwartz rather than compact profiles, finite truncation of \(|j|\le N^2\) has l1 coefficient error \(O_L(N^{-L})\), making the exact finite-array statement unchanged by H continuity. A fixed finite carrier count and fixed scaled profiles are essential to (3). This covers nonlinear smooth phase and multi-carrier interference, including the near-null synthesis centered on the mandatory Zak zero. It does NOT cover sample-dependent high-curvature phases \(\psi_N(j/N)\), whose scaled derivatives can blow up, arbitrary fast/random arrays, or the unbounded-carrier case where \(K\epsilon\) fails to shrink. The remaining dense counterexample route must retain appreciable Zak phase-space extent or rapidly varying fine-scale coefficient structure; simply taking larger broad smoothly modulated arrays cannot work. No claim of literature priority or global F19 proof.
