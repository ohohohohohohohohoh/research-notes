# Eight fixed bounded quadrature gratings suffice to witness any strict F19 counterexample

Private mathematical work. This is an exact nonperturbative reduction of the pure-state problem to a concrete, countable optical control family. It is not a proof that the supremum is 1, a finite-depth certification algorithm, or a workable uniform time bound.

**Theorem.** Let $v$ be oscillator vacuum, $[Q,P]=i$, and $H(f)=(4\pi)^{-1}\int|\langle q,p|f\rangle|\,dq\,dp$. Consider all finite words in $\exp(itB)$ with $t$ rational (of either sign) and the **eight fixed bounded Hermitian generators**
$$
 B\in\{\cos Q,\sin Q,\cos(\sqrt2 Q),\sin(\sqrt2 Q),
       \cos P,\sin P,\cos(\sqrt2 P),\sin(\sqrt2 P)\}.
$$
The vacuum orbit of these words is dense, up to an irrelevant scalar phase, in the $L^2$-unit sphere of the states with finite $H$, in the **$H$ norm**. Consequently the F19 assertion $J(f)=\int|W_f|\le H(f)^2$ for every pure state of finite $H$ is equivalent to its validity on this countable orbit. Every strictly positive gap $J-H^2>0$ is preserved by some finite word. No conclusion about *all* inputs follows from checking any fixed number of words or layers.

### 1. Topology in which this statement matters

The finite-$H$ space is the Feichtinger algebra $M^1$ in its Gaussian short-time Fourier norm. Absolute coherent synthesis gives $f=(2\pi)^{-1}\int\langle q,p|f\rangle|q,p\rangle\,dq\,dp$ with convergence in this norm: coherent states have constant $H=1$ and the same integral reproduces $f$ in $L^2$. Weyl shifts act isometrically and strongly continuously in $H$; finite sums of shifted Gaussians (hence Schwartz vectors) are dense by quadrature/truncation of this integral. Completeness can equally be seen from the closed reproducing subspace of integrable coherent amplitudes. The physical cross Wigner of any two coherent states has $L^1$ norm 1 (a translated Gaussian times a phase), so polarized coherent synthesis gives
$$
 \|W(f,g)\|_1\le4H(f)H(g).
$$
In particular $J$ is continuous in $H$. These facts are the reason strong $L^2$ universality alone would not be sufficient.

### 2. Lie generation with only two quadrature axes

Write $D_u=e^{i(aQ+bP)}$, $u=(a,b)$, $C_u=(D_u+D_{-u})/2$, $S_u=(D_u-D_{-u})/(2i)$. They act boundedly on $M^1$. The Weyl relation gives
$$
 [D_u,D_v]=-2i\sin(\det(u,v)/2)\,D_{u+v}.
$$
Taking the real and imaginary trigonometric combinations gives both $i C_{u+v}$ and $i S_{u+v}$ in the real Lie algebra of $i C_u,i S_u,i C_v,i S_v$ if the sine is nonzero. Explicitly use $[C_u,C_v]-[S_u,S_v]$ and $[C_u,S_v]+[S_u,C_v]$, respectively. The sign of $S_{-u}$ and equality $C_{-u}=C_u$ provide negative labels.

In $\Lambda=(\mathbb Z+\sqrt2\mathbb Z)^2$, every nonzero determinant is algebraic and cannot be a nonzero integer multiple of $2\pi$ (transcendence of $\pi$). Thus every sum of two nonparallel generated labels is generated. For nonzero parallel $u,v$ with $u+v\ne0$, select one of the original axial generators $w$ not parallel to $u$; the three sums $u+w$, $u+w+v$, $(u+w+v)-w$ all involve nonparallel summands. Omitting zero sums or canceling inverses proves that all nonzero elements of the additive subgroup $\Lambda$ are generated. It is dense in $\mathbb R^2$ since $\sqrt2$ is irrational. Approximation of the zero label is harmless; a scalar identity generator only contributes global phase.

For bounded operators on the Banach space $M^1$, the Lie product formula and the four-pulse commutator formula give the flow of any fixed Lie polynomial as an **operator-norm limit** of words. For example $(e^{\tau X}e^{\tau Y}e^{-\tau X}e^{-\tau Y})^m\to e^{s[X,Y]}$ with $\tau=\sqrt{s/m}$ for $s\ge0$, reversing the order for negative $s$. Rational times are dense since each basic generator is bounded in $M^1$. For arbitrary real labels the Weyl map $u\mapsto D_u$ is strongly, not operator-norm, continuous. Uniform boundedness of $D_u$ then ensures convergence of the flows of fixed linear combinations of the corresponding $C_u,S_u$ in the strong $M^1$ topology by their power series. Equivalently, use only labels from the dense subgroup in the quadrature sums of the next step.

### 3. A rotation attaining any prescribed Schwartz target

For unit Schwartz $\psi$, rotate its scalar phase so that $\langle v,\psi\rangle=\cos\beta\ge0$. If $\psi$ is not the same ray as $v$, set $h=(\psi-\cos\beta\,v)/\sin\beta$ and $K=|h\rangle\langle v|-|v\rangle\langle h|$. Then $h$ is Schwartz, $K$ is skew-adjoint, and $e^{\beta K}v=\psi$. The Schwartz integral kernel of $K$ admits the Weyl expansion $K=\int k(a,b)D_{(a,b)}\,da\,db$ with $k$ Schwartz. For example, if $K$ has kernel $K(x,y)$ then, in the convention $(D_{(a,b)}f)(x)=e^{ia(x+b/2)}f(x+b)$,
$$
 k(a,b)=\frac1{2\pi}\int K(s-b/2,s+b/2)e^{-ias}\,ds.
$$
Fourier inversion verifies the formula; skew-adjointness gives $k(-u)=-\bar k(u)$. The integral converges strongly in $M^1$: $D_u$ is a strongly continuous isometry and $k\in L^1$. Truncate to symmetric squares and approximate by symmetric Riemann sums chosen with labels in $\Lambda\setminus\{0\}$. Alternatively integrate $k$ on each cell before sampling its Weyl factor at such a label, preserving both symmetry and the uniform bound $\sum|\text{weights}|\le\|k\|_1$. This gives skew-adjoint $K_j$ in the real span of $iC_u,iS_u$, with $\|K_j\|_{M^1\to M^1}\le\|k\|_1$ and $K_jx\to Kx$ for every $x\in M^1$. The power series and uniform bound imply $e^{\beta K_j}v\to e^{\beta K}v$ in $M^1$. Section 2 realizes each fixed $e^{\beta K_j}$ to arbitrary accuracy by the eight gates. Finally approximate an arbitrary finite-$H$ unit state by normalized Schwartz states, using $H$-continuity of the embedding into $L^2$. All approximating words are genuinely unitary on $L^2$.

### 4. What this does and does not remove

With coefficients and times fixed to a countable alphabet this is a witness-preserving reduction rather than an appeal to density of highly nonstationary inputs. For a single quadrature, the same statement would be false: position moduli are exactly preserved by position-only plates. Even the union of all single-quadrature infinitesimal tests can miss an actual positive Hessian mode; see the companion ONE_PHOTON_ADAPTIVE_TWO_PLATES_AND_MASK_GRAM.md. Conversely strong controllability does **not** assert that a small number of local tests will expose every failed global inequality, that a maximizer is unreachable, or that the supremum is 1. No novelty claim about optical controllability or Lie generation is made.