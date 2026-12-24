# Fixed critical lattice: conditioned Gram bound, effective maximizing cutoff and finite spectral certificates

Companion to FULL_F19_FIXED_CRITICAL_LATTICE_DISCRETE_CONVOLUTION_EQUIVALENCE.md. We use the true same-input finite-array state and its coherent/parity amplitudes; no pointwise fiber square gain, ordinary coefficient Young inequality or convexified Bell lift is assumed. This makes the exact finite-section spectral problem explicit and conditions its errors, but does NOT prove that the matrices are positive with constant one.

## 1. A uniform lower Gram constant of order dimension inverse

Fix the square critical lattice of spacing $L=\sqrt{2\pi}$ in both quadratures and normalized vacuum $G(x)=\pi^{-1/4}e^{-x^2/2}$. Write $e_j$ for the coefficients on the integer square $I_N=[-N,N]^2\cap\mathbb Z^2$ and $f_e=\sum_{(m,n)\in I_N}e_{mn}e^{imLQ}G(\cdot-nL)$. The Weyl gauge only contributes coefficient unit phases. Let $d=(2N+1)^2$.

Use Zak convention $ZG(x,\theta)=\sum_jG(x+jL)e^{-ij\theta}$ with measure $dx\,d\theta/(2\pi)$, $0\le x<L$. Under the critical translations/modulations the Zak transform is $ZG$ times the corresponding two-variable trigonometric polynomial $C(\phi,\theta)$ in $\phi=Lx$. Thus $\|f_e\|_2^2=\int_{\mathbb T^2} L|ZG|^2|C|^2\,dm$ for normalized Haar $dm=d\phi\,d\theta/(2\pi)^2$, and $\|C\|_{L^2(m)}^2=\|e\|_{\ell^2}^2$.

Here is a direct explicit lower on the Gaussian Zak weight. Put $q=e^{-\pi},\ w=e^{-Lx-i\theta}$. Then
\[
 ZG(x,\theta)=\pi^{-1/4}e^{-x^2/2}\sum_{j\in\mathbb Z}q^{j^2}w^j.
\]
Jacobi triple product ([NIST DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9)) has factors $(1-q^{2j})(1+q^{2j-1}w)(1+q^{2j-1}/w)$ for $j\ge1$. On the fundamental rectangle $q^2\le |w|\le1$, exactly one factor can vanish: $1+q/w$ at $x=L/2,\theta=\pi$. All others have product magnitude at least
\[
 P_0=1-\frac{q^2+2q}{1-q^2}>0
\]
by $|1+v|\ge1-|v|$ and the product lower bound $1-\sum |v|$ (the two odd-factor geometric sums account for both sets after removing the exceptional factor). In the centered coordinates $u=\phi-\pi,v=\theta-\pi$ with $|u|,|v|\le\pi$,
\[
 |1-e^{u+iv}|^2=(e^u-1)^2+2e^u(1-\cos v)
 \ge c_0(u^2+v^2),\quad
 c_0=\min\{e^{-2\pi},4e^{-\pi}/\pi^2\}.
\]
For the first term use the mean-value theorem, and for the second use $\sin(|v|/2)\ge |v|/\pi$. Also $e^{-x^2/2}\ge e^{-\pi}$. Therefore
\[
 L|ZG|^2\ge \kappa r^2,\qquad
 \kappa=\sqrt2 e^{-2\pi}P_0^2 c_0>0,
\]
where $r$ is the torus distance to the unique zero in these angular coordinates. This is an explicit conservative linear-zero estimate.

Parseval and finite support give $\|C\|_\infty^2\le d\|e\|^2$. The Haar measure of the centered disk of radius $\sqrt{2\pi/d}<\pi$ is $1/(2d)$, so at least half the polynomial's squared L2 mass lies outside that disk. We obtain
\[
             \|f_e\|_2^2\ge \frac{\kappa\pi}{d}\|e\|^2 .
\]
The known pure coherent Wehrl bound $H(f_e)\ge\|f_e\|_2$ therefore yields a uniform lower
\[
       X(e)=2H(f_e)\ge x_N\|e\|,\qquad x_N=2\sqrt{\kappa\pi/d}.     \tag{1}
\]
This controls the small denominator in each finite section without falsely presuming a uniform critical Gabor frame bound as $N\to\infty$.

## 2. A sharper effective cutoff for the ACTUAL maximizing class

We can also avoid using the vanishing Gram estimate on a maximizing sequence. Suppose $S>1$ and take an actual attained extremizer $f$ centered and normalized by $H=1$. Existing uniform exponential coherent-amplitude moment gives uniform bounds on every fixed order exponentially weighted position derivative of $f(x)$: insert the coherent synthesis formula, differentiate the translated modulated Gaussian, use $e^{b|x|}\le e^{b|q|}e^{b|x-q|}$ and absorb every fixed polynomial in momentum into a smaller exponential moment. For instance any $b$ smaller than half the established moment rate suffices. Hence the Zak section $Zf$ and every fixed derivative in $(\phi,\theta)$ have uniform bounds by the exponentially convergent sums over integer translates, including the polynomial factors from $\theta$ differentiation.

The continuous nonzero quasiperiodic section must have a zero: if nowhere zero, its winding number in $\theta$ would be constant in $x$, while $Zf(x+L,\theta)=e^{i\theta}Zf(x,\theta)$ increases that winding number by one. A physical displacement bounded by one critical cell moves this zero to the Gaussian Zak zero. Uniform derivative bounds persist, and $H,J$ are unchanged. The quotient $a=Zf/ZG$, off the common zero, is periodic in both torus angles. Since $|Zf|\le C r$ near that point and $|ZG|\ge c r$, we have $|a|\le C$ globally. For each fixed derivative order $j$, quotient differentiation gives $|D^j a|\le C_j r^{-j}$ near the zero. All these constants can be bounded using the above uniform moment and the explicit Gaussian triple product.

Take a smooth periodic cutoff $\chi_\epsilon$ vanishing for $r\le\epsilon$ and equal to one for $r\ge2\epsilon$, with derivatives of order $j$ bounded by $C_j\epsilon^{-j}$. The smooth periodic quotient $C_\epsilon=\chi_\epsilon a$ has uniformly bounded L2 norm, so **its array of Fourier coefficients has a uniform l2 bound** independent of $\epsilon,N$. For integer $k\ge1$,
\[
       \|\Delta^k C_\epsilon\|_2\le C_k\epsilon^{1-2k}
\]
by integrating the squared $r^{-2k}$ derivative estimate over the punctured two-dimensional disk and its cutoff collar. The l1 of the Fourier tail outside $I_N$ is at most
\[
 \left(\sum_{m\notin I_N}|m|^{-4k}\right)^{1/2}
      \|\Delta^k C_\epsilon\|_2\le C_k (N\epsilon)^{1-2k}.         \tag{2}
\]
Synthesis of the omitted coherent lattice shifts costs at most their l1 coefficient norm in $H$.

For the deleted small disk, use another fixed displaced vacuum $G'$ whose Zak zero is outside a fixed neighborhood of the original one. Its Zak section is nonzero on this support. The quotient
$b_\epsilon=(1-\chi_\epsilon)Zf/ZG'$ is smooth periodic, supported within $2\epsilon$, with $\|b_\epsilon\|_2=O(\epsilon^2)$ and $\|\Delta b_\epsilon\|_2=O(1)$ (amplitude $O(\epsilon)$ and second derivative $O(\epsilon^{-1})$ in an area $O(\epsilon^2)$). Scaled Fourier Cauchy gives
\[
 \|\widehat b_\epsilon\|_{\ell^1}
 \le\left(\sum_m(1+\epsilon^2|m|^2)^{-2}\right)^{1/2}
       \left(\|b_\epsilon\|_2+\epsilon^2\|\Delta b_\epsilon\|_2\right)
 = O(\epsilon).
\]
The corresponding small omitted state is thus synthesized in H against lattice translates of the coherent $G'$ with norm loss $O(\epsilon)$.

Combining this with (2) and choosing $\epsilon=N^{-1+1/(2k)}$ constructs a finite array on $I_N$ at uniform error
\[
 \|f-f_{e^{(N)}}\|_H\le C_k N^{-1+1/(2k)},\qquad
             \|e^{(N)}\|_2\le C,                                 \tag{3}
\]
in the aligned displacement frame. The constants in this statement derive from the fixed moment bound, the Gaussian cell and finite-order cutoff derivative bounds; they are conservative, not presented as small numerical constants. Every fixed integer $k$ is allowed. Bilinear continuity of $J$ in H and $H(f)=1$ convert (3) to an effective optimizer cutoff
\[
                   0\le S-S_N\le C'_k N^{-1+1/(2k)}
\]
for sufficiently large $N$, where $S_N=\sup_{e\in I_N}J(f_e)/H(f_e)^2$. If $S=1$, the coherent array already gives $S_N=1$. This gives a quantitative bounded-l2 optimizing array family despite the critical near-null direction of arbitrary coefficient arrays.

## 3. Uniform finite-grid errors without sampling unknown sign boundaries

Work in the physical plane of the ambiguity samples $A_e(r)=\langle D(r)G,f_e\rangle$ and $B_e(r)=\langle D(r)\Pi f_e,f_e\rangle$. With $d\mu=dr/(2\pi)$ the exact normalizations are
\[
        X=\int |A_e|d\mu=2H,\quad Y=\int|B_e|d\mu=2J,\quad R=2Y/X^2 .
\]
This is equivalently the finite-array signed convolution from the main lattice note after summing the cells. Each coherent matrix element in $A_e$ has modulus $e^{-|r-r_m|^2/4}$ for coherent lattice center $r_m$. Each polarized entry in $B_e$ has modulus $e^{-|r-r_m-r_n|^2/4}$. The affine phases have gradient bounded in Euclidean norm by $|r_m|/2$ and $(|r_m|+|r_n|)/2$, respectively, by Weyl composition. Constant lattice gauge phases do not affect these bounds.

Put $M=\sqrt2 LN$, truncate the physical square to $[-R_0,R_0]^2$ with $R_0\ge2M+T_0$, and partition into square cells $Q_i$ of side $h$ (choose an integral subdivision). Denote by $a_i$ the integrated coherent coefficient vector on cell $Q_i$, oriented so $a_i^*e=\int_{Q_i} A_e\,d\mu$. Denote by $B_i$ the integrated Hermitian parity matrix, $e^*B_i e=\int_{Q_i} B_e\,d\mu$. Define
\[
       X_g(e)=\sum_i|a_i^*e|,\quad Y_g(e)=\sum_i|e^*B_i e|.
\]
These are cell **integrals**, not a cusp-sensitive pointwise quadrature sign selection. Jensen gives the two lower inequalities. The elementary square Poincare inequality $\int_Q|v-v_Q|\le h\int_Q(|\partial_qv|+|\partial_p v|)$ follows by averaging the differences along the two separate coordinate segments, and holds for real or complex $v$. A single translated Gaussian ambiguity factor integrates to 2 against $\mu$; the l1 gradient norm of its envelope integrates to $4/\sqrt\pi$, with the above phase contributing at most $4LN$ even for the polarized pair. The tails outside the square are bounded by $2e^{-T_0^2/4}$ for each entry, because every pair center has norm at most $2M$. Triangle, $\|e\|_1\le\sqrt d\|e\|$, and the cell averaging inequality give the **uniform** enclosures
\[
\begin{split}
 X_g&\le X\le X_g+\varepsilon_A\|e\|,&
 \varepsilon_A&=\sqrt d\,[2e^{-T_0^2/4}+h(4+4LN)],\\
 Y_g&\le Y\le Y_g+\varepsilon_B\|e\|^2,&
 \varepsilon_B&=d\,[2e^{-T_0^2/4}+h(4+4LN)].                      \tag{4}
\end{split}
\]
All cell matrices are ordinary two-dimensional integrals of explicit Gaussian envelopes times linear phase functions, computable with certified rational interval enclosures (or error-function formulas). The estimates remain independent of the unknown coefficient phases or nodal sets.

Choose $\varepsilon_A<x_N$, put $\gamma_N=x_N-\varepsilon_A>0$, and let $S_g=\sup 2Y_g/X_g^2$ over nonzero arrays. Equations (1) and (4) give the rigorous two-sided relation
\[
    (1+\varepsilon_A/\gamma_N)^{-2} S_g
        \ \le S_N\le S_g+2\varepsilon_B/\gamma_N^2.                \tag{5}
\]
This supplies controlled finite approximations, not assertions of positivity.

## 4. Exact PSD finite-section certificates, including the boundary of the auxiliary simplex

Let $m$ be the number of cells, $p=(p_i)_{i=1}^m$ strictly positive probabilities. Weighted Cauchy, with its limiting minimizer at zero entries, gives
\[
  X_g(e)^2=\inf_p e^*\mathsf A(p)e,\quad
    \mathsf A(p)=\sum_i a_i a_i^*/p_i,\qquad
  Y_g(e)=\max_{\sigma\in\{\pm1\}^m}e^*\mathsf B_\sigma e,\quad
    \mathsf B_\sigma=\sum_i\sigma_iB_i .
\]
No rank-one information was dropped: these equalities hold for each actual same-input vector, and passing the quadratic PSD tests is equivalent to the corresponding inequality for every such vector.

For a desired upper $U>0$ on $S_N$ it is sufficient to require
\[
        U\mathsf A(p)-2\mathsf B_\sigma-2\varepsilon_B I\succeq0   \tag{6}
\]
for all $p,\sigma$. Then take the infimum in $p$, maximum over signs and use (4). Conversely the exact grid upper bound $S_g\le U_g$ is EQUIVALENT to $U_g\mathsf A(p)-2\mathsf B_\sigma\succeq0$ for all $p,\sigma$. The true continuum condition $S_N\le U_0$ certainly implies this latter grid test at $U_g=U_0(1+\varepsilon_A/\gamma_N)^2$ by (5)'s pointwise comparison.

We can make (6) a finite rational net test without silently omitting near-zero probabilities. Fix rational $\eta>0$, regularize $p^\eta=(p+\eta/m)/(1+\eta)$ so $p_i^\eta\ge b=\eta/(m(1+\eta))$ and
$\mathsf A(p)\succeq\mathsf A(p^\eta)/(1+\eta)$. For probabilities with all entries at least $b$, the map is operator-Lipschitz in sup norm with constant
\[
             D_b=b^{-2}\sum_i \|a_i\|^2 .
\]
Take any finite rational $\delta$-net in this compact truncated simplex (if necessary use a slightly smaller rational lower bound than $b$, with that bound also in $D_b$). It suffices to check, at every net vertex and every sign vector,
\[
 \frac{U}{1+\eta}\mathsf A(\hat p)-2\mathsf B_\sigma
    -\left(2\varepsilon_B+\frac{U D_b\delta}{1+\eta}\right)I
                                      \succeq0.                  \tag{7}
\]
Indeed such margins imply (6) by Lipschitz continuity, regularization, and Weyl order. Extra explicit margins may be added for outer approximation of the integrals defining $a_i,B_i$; finite strict positivity of these rationally approximated matrices is then verifiable by exact rational LDL/Cholesky leading-minor arithmetic. One may use all signs (finite, potentially astronomically many) rather than accidentally removing a realizable sign pattern.

Finally, because $\mathsf A(p)\succeq\gamma_N^2 I$ uniformly by (1), (4) and weighted Cauchy, if the sought $S=1$ holds then for each fixed $N$ and each rational $U>1$ sufficiently fine truncation, averaging grid, $\eta$, $\delta$ and integral precision give strictly positive tests (7): the fixed margin $U-1$ beats all stated errors. Conversely if such finite certificates exist for every $N$ and every rational $U>1$, then $S_N\le1$ for all $N$ and the fixed-critical-lattice density theorem yields $S=1$. Thus this is an exact conditioned finite **spectral** equivalent of the sharp global claim, with an effective optimizer cutoff (3), not an unqualified coefficient Young inequality or an uncertified floating-point search.

No general verification of (7) for every section has been supplied. The main open challenge remains a single structure-dependent uniform PSD argument (or a strict physical violating array), not merely performing the finitely many tests at some chosen $N$.
