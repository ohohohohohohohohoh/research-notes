---
title: "The area of Wigner negativity at fixed stellar rank"
subtitle: "A uniform one-mode bound and its sharp order of growth"
date: "December 2026 • Private working manuscript prepared for Wenrui Ma"
geometry: margin=0.9in
fontsize: 11pt
---

**Abstract.** How large can the part of phase space with negative Wigner function be, if a pure optical state has only $n$ stellar zeros? We bound its ordinary Lebesgue area by $C\hbar n$, uniformly over zero positions and multiplicities, coefficients, displacement and squeezing. Number states show that linear growth is necessary: their negative area is $\pi\hbar n+O(\hbar n^{1/3})$. The proof reconstructs Wigner sign from a Gaussian integral of the Bargmann function. The zeros control the exceptional centers through a maximal counting function and a maximal *signed* singular integral. A globally invertible change of coordinates transfers positivity on the remaining centers to the Wigner plane. We also prove a local version for functions of finite exponential type. We do not determine the optimal prefactor, and the result concerns neither integrated Wigner negativity nor the sharp constant in the Wigner–Husimi norm inequality.

## 1. Area, rank, and normalization

Set $\hbar=1$ until the end. For a unit vector $f\in L^2(\mathbb R)$, write
$$
W_f(q,p)=\pi^{-1}\int_{\mathbb R} f(q+y)\overline{f(q-y)}e^{-2ipy}\,dy,
\qquad A_-(f)=\int_{\{W_f<0\}}dq\,dp .
$$
The vacuum has $W_0=\pi^{-1}e^{-q^2-p^2}$. In the number basis let $F(z)=\sum_{k\ge0}c_k z^k/\sqrt{k!}$ be the Bargmann function of $f$. Its *stellar rank* is the number of complex zeros of $F$, counted with multiplicities [1]. The dimensionless complex coordinate used below is $z=\sqrt2(q-ip)=2\bar\alpha$, where $\alpha=(q+ip)/\sqrt2$ is the coherent amplitude. Thus $d^2z=2\,dq\,dp=4\,d^2\alpha$. Restoring physical units multiplies every $dq\,dp$ area quoted here by $\hbar$.

**Theorem 1 (uniform area).** There is a numerical $C<\infty$ such that $A_-(f)\le Cn$ for every pure one-mode state of finite stellar rank $n$, with $A_-(f)=0$ if $n=0$. For number states,
$$
 A_-(|n\rangle)=\pi n+O(n^{1/3}).
$$
In particular no $o(n)$ upper bound can be uniform in the state. The constant in our proof is not close to the number-state coefficient; whether number states maximize the leading coefficient is not settled here.

**Theorem 2 (local form).** Suppose the Bargmann function in the chosen coordinates has finite exponential type, i.e. $|F(z)|\le K e^{K|z|}$ for some $K$. Writing $\Omega$ for its nonpositive Wigner set in the $z$-plane, one has $|\Omega\cap D_R|=O_F(1+R)$, $D_R=\{|z|\le R\}$. This allows infinite stellar rank and does not assert finite total area. A more local comparison with the zero measure is given in §6.

Area and mass are different observables. A shallow negative island counts fully toward $A_-$ but contributes very little to $\int_{W<0}|W|$, the quantity studied, for example, in [2]. At rank one Lee and Nha [3, Eq. (2)] give a negative disk of area $\pi/4$ in the coherent-amplitude plane, or $\pi/2$ in physical units. At rank two the number-state annulus has physical area $\pi\sqrt2$ [4]. The qualitative classification of bounded Wigner nodal sets by Abreu and collaborators [5] concerns a state-dependent location of zeros; it does not provide a uniform measure bound at fixed rank.

## 2. Reduction to a complex Gaussian integral

Let $d\gamma(w)=e^{-|w|^2}d^2w/\pi$. For a polynomial or entire $F$ of finite exponential type put
$$
 S_F(z)=\int_{\mathbb C}F(z+w)\overline{F(z-w)}\,d\gamma(w).
$$
Then $W_f(q,p)=\pi^{-1}e^{-q^2-p^2} S_F(z)$. To verify the constants, take Bargmann functions $e^{uz}$ and $e^{vz}$ on the two sides of the polarized identity. The Gaussian moment is $e^{uz+\bar v\bar z-u\bar v}$, which is the cross-Wigner symbol obtained from the oscillator generating function. Differentiation at $u=v=0$ proves the identity for polynomial pairs. For finite exponential type, Taylor truncation converges in Bargmann norm and in these Gaussian integrals: Cauchy's coefficient bound for $|F(w)|\le Ke^{K|w|}$ gives an exponential majorant for the absolute Taylor series. Equivalently,
$$
 S_F(z)=\sum_{k\ge0}\frac{(-1)^k}{k!}|F^{(k)}(z)|^2 .
$$

It suffices for Theorem 1 to establish the estimate on degree-$n$ polynomials. A finite-rank Bargmann function is a degree-$n$ polynomial times a normalizable Gaussian exponential [1]. In ket language it is $P(a^\dagger)U|0\rangle$ up to normalization, for a Gaussian unitary $U$. Conjugating $a^\dagger$ by $U$ gives a linear combination of $a^\dagger,a,1$ with nonzero creation coefficient. Normal ordering therefore leaves a polynomial core of degree exactly $n$. The affine symplectic coordinate change of its Wigner function preserves $dq\,dp$. In particular, the reduction does not assume that the original lab Bargmann function has finite exponential type: a squeezed core may have a quadratic exponential.

## 3. The exceptional centers

Let $\mu=\sum_\zeta\delta_\zeta$ count the zeros of the finite-exponential-type $F$. Jensen's formula yields $\mu(D_R)=O_F(1+R)$ (factor off a zero at the origin first), so $\sum_{|\zeta|>1}|\zeta|^{-2}<\infty$. Define
$$
 U(s)=\sup_{r>0}\frac{\mu(\overline D(s,r))}{r^2},
 \qquad V(s)=\sup_{r>0}\left|\sum_{|s-\zeta|>r}(s-\zeta)^{-2}\right|.
$$
Fix $\epsilon=10^{-5}$ and set $G=\{U\le\epsilon,\ V\le\epsilon\}$. For finite $\mu$ of mass $n$,
$$
 |G^c|\le (C_M+C_B)n/\epsilon. \tag{1}
$$
Here $C_M,C_B$ are any weak-$(1,1)$ constants for these *exactly normalized* maximal operators, from finite positive atomic measures to planar Lebesgue measure: $|\{T\mu>t\}|\le C_T\|\mu\|/t$. For $U$ this is the maximal disk theorem; for $V$ it is the maximal-truncation theorem for the Beurling singular integral [6]. The kernel $1/z^2$ has mean zero on circles and defines an $L^2$-bounded Calderón–Zygmund operator. Replacing it by $1/|z|^2$ would invalidate this argument. To use a version of the theorem stated for $L^1$ data, mollify the finite atomic measure. Each fixed rational truncation converges off its cutoff circles; a countable supremum and Fatou's lemma give the strict-level estimate. Rational radii suffice for a finite atomic measure.

For possibly infinite $\mu$ and $s\in D_R$, zeros outside $D_{4R}$ contribute $O_F(1/R)$ to both maximal quantities, uniformly in the truncation. For $U$ a reaching disk must have radius $r\ge3R$ and its count is $O_F(r)$. For $V$ the absolute tail is $O(\sum_{|\zeta|>4R}|\zeta|^{-2})=O_F(1/R)$. Apply (1) with threshold $\epsilon/2$ to the interior zeros. For all sufficiently large $R$,
$$
 |D_R\setminus G|\le 2(C_M+C_B)\mu(D_{4R})/\epsilon=O_F(R). \tag{2}
$$
In particular $G$ is nonempty.

## 4. A change of coordinates which preserves positivity

For $s\in G$ put $m(s)=F'(s)/F(s)$. With $d_\zeta=|s-\zeta|$, integration of the bound $\mu(\overline D(s,r))\le\epsilon r^2$ gives
$$
 \sum_{d_\zeta\le L}d_\zeta^{-1}\le 2\epsilon L,\qquad
 \sum_{d_\zeta>L}d_\zeta^{-3}\le3\epsilon/L,\qquad
 d_\zeta\ge\epsilon^{-1/2}. \tag{3}
$$
The genus-one factorization (Hadamard) gives
$$
 m(s)-m(t)=\sum_\zeta\big[(s-\zeta)^{-1}-(t-\zeta)^{-1}\big].
$$
For $s,t\in G$, put $d=|s-t|>0$. From zeros within $2d$ of $s$, the absolute contributions of the two first-order kernels are at most $4\epsilon d$ and $6\epsilon d$ by (3). Outside this disk, expansion about $s$ gives a term of magnitude at most $d V(s)\le\epsilon d$ and a remainder at most $2d^2\sum_{d_\zeta>2d}d_\zeta^{-3}\le3\epsilon d$. Hence $m|_G$ has Lipschitz constant at most $c=14\epsilon$.

By the Euclidean Kirszbraun extension theorem extend $m|_G$ to a map $\widetilde m:\mathbb C\to\mathbb C$ with the same Lipschitz constant. Put $L(s)=s+\overline{\widetilde m(s)}$. Its two distance bounds are $1-c$ and $1+c$; it is onto since $s\mapsto z-\overline{\widetilde m(s)}$ is a contraction for every $z$. In particular $|L(E)|\le(1+c)^2|E|$ and $L^{-1}(D_R)\subset D_{(R+|L(0)|)/(1-c)}$.

It remains to establish the key inclusion $\Omega\subset L(G^c)$. For $s\in G$, remove the value and the linear exponential of $F$:
$$
 P_s(w)=\frac{F(s+w)}{F(s)e^{m(s)w}}
       =\prod_\zeta E_1\!\left(\frac{w}{\zeta-s}\right),
 \qquad E_1(u)=(1-u)e^u .
$$
The canonical product has the right divisor and is normalized to $P_s(0)=1$, $P_s'(0)=0$; the constant and linear parts in Hadamard's formula have therefore been removed. For $b=|w|$, the zeros with $d_\zeta\le2b$ contribute at most $\sum 2b/d_\zeta\le8\epsilon b^2$ to the log modulus. For the remaining zeros, $\log E_1(u)=-u^2/2+R(u)$ with $|R(u)|\le2|u|^3/3$ for $|u|\le1/2$. The complex quadratic sum has modulus at most $\epsilon b^2/2$ by $V(s)$; the absolute cubic sum is at most $\epsilon b^2$ by (3). It follows that
$$
 |P_s(w)|\le e^{10\epsilon b^2},\qquad
 |P_s(w)-1|\le18\epsilon b^2 e^{10\epsilon b^2}. \tag{4}
$$
Indeed for $b\le 1/(3\sqrt\epsilon)$ there are no near zeros, so the full complex logarithm has magnitude at most $3\epsilon b^2/2$. For larger $b$ use $1+|P_s(w)|$.

At the *shifted* point $L(s)=s+\overline{m(s)}$, the exact Gaussian identity is
$$
 S_F(L(s))=|F(s)|^2e^{|m(s)|^2}
                 \int P_s(w)\overline{P_s(-w)}\,d\gamma(w). \tag{5}
$$
For clarity about the sign, integrating $e^{mw-\bar m\bar w}A(w)\overline{B(w)}$ against $\gamma$ translates the two arguments to $A(w-\bar m)$ and $\overline{B(w+\bar m)}$ and supplies the factor $e^{-|m|^2}$. This follows by the complex Gaussian moment formula on exponentials and then Taylor expansion using exponential-type majorants. After the initial factor $e^{2|m|^2}$ the net factor is that of (5). Its integral is real by $w\mapsto-w$. From (4) its distance from 1 is at most
$$
 36\epsilon\int |w|^2 e^{20\epsilon|w|^2}d\gamma(w)
 =\frac{36\epsilon}{(1-20\epsilon)^2}<1 .
$$
Thus $S_F>0$ throughout $L(G)$, as asserted. Combining (1) with area distortion and the factor $1/2$ from $z$ to physical area proves Theorem 1's upper bound with
$$
 C=\frac{(1+14\epsilon)^2(C_M+C_B)}{2\epsilon}.
$$
Equation (2) and the inverse-disk estimate prove Theorem 2.

## 5. Sharp order: two different geometries

**Separated stars.** Fix $n\ge1$ and $P_T(z)=\prod_{j=1}^n(z-jT)$. As $T\to\infty$, $P_T(jT+w)/P'_T(jT)$ converges coefficientwise to $w$ for each $j$. Its symbol converges locally uniformly to $|w|^2-1$. Thus for any $\rho<1$, all $n$ disjoint disks of radius $\rho$ about the stars are negative for large $T$, though many carry very little Wigner mass. Letting $\rho\uparrow1$ proves $\sup_{\mathrm{rank}=n}A_-\ge\pi n/2$ for every $n$.

**Number states.** In this case $x=2(q^2+p^2)=|z|^2$ and the sign is that of $(-1)^nL_n(x)$, with $L_n$ the ordinary Laguerre polynomial. Write $0<x_1<\cdots<x_n$ for its zeros and $b_n$ for the length of the negative subset of $[0,\infty)$ in $x$. The sign alternates and is positive after $x_n$. Between strictly positive roots, the consecutive gaps increase: $u=\sqrt{x}\,e^{-x/2}L_n(x)$ satisfies $u''+[(n+1/2)/x+1/(4x^2)-1/4]u=0$ and the bracket decreases. Translating a later interval back to the preceding left zero and applying Sturm comparison proves the assertion. Hence for $n\ge2$ the alternating sum of the interzero gaps has magnitude at most the last gap, giving
$$
 |2b_n-x_n|\le x_1+x_n-x_{n-1}.
$$
The coefficient identity $\sum_j1/x_j=n$ implies $x_1\le1$. The three-term recurrence identifies the zeros as eigenvalues of the tridiagonal Jacobi matrix indexed by $j=0,\ldots,n-1$ with diagonal $2j+1$ and off-diagonal $j+1$ between $j$ and $j+1$. Row sums bound $x_n\le4n$. For sufficiently large $n$, to bound $x_{n-1}$ from below take $m=\lfloor n^{1/3}\rfloor$ and, in the final $2m+1$ indices, two disjoint length-$m$ blocks separated by one skipped index. Use their unit first Dirichlet sine vectors. Cross terms vanish, neighbor products sum to $\cos(\pi/(m+1))$ on each block, and each Rayleigh quotient is at least
$$
 2n-4m-1+2(n-2m)\cos(\pi/(m+1))
 \ge 4n-8m-1-\pi^2n/(m+1)^2.
$$
Min-max on their span gives $x_{n-1}\ge4n-O(n^{1/3})$. Consequently $b_n=2n+O(n^{1/3})$. The physical annulus area element is $(\pi/2)dx$, proving Theorem 1's second assertion. At $n=1$, $L_1(x)=1-x$ gives $A_-=\pi/2$ exactly, consistent with [3]. These examples give $C_{\rm best}\ge\pi$, not an upper bound of $\pi$.

## 6. A localized statement at infinity

In the same $z$-plane let $\mu_R(E)=\mu(RE)/R$ and $\lambda_R(E)=|\Omega\cap RE|/R$. Along any sequence $R\to\infty$ on which these measures converge vaguely to $\nu$ and $\lambda$, respectively, one has **$\lambda\le C_0\nu$ as measures**, with $C_0$ numerical. In particular, scaled negative area cannot persist with positive limiting mass where there are no stellar zeros in the limiting measure. This does not imply pointwise Wigner positivity on a region that only has zero limiting density of stars.

Here are the additional details. On $G\cap D_R$ the logarithmic derivative has the representation of §4 with the genus-one counterterms $1/\zeta$ and a constant. The part from $|\zeta|>4R$ is $O_F(R\sum_{|\zeta|>4R}|\zeta|^{-2})=O_F(1)$; the interior counterterms away from zero have absolute sum $O_F(1+\log(2+R))$. For the remaining first-order kernels split at distance $\sqrt R$ from $s$ and use (3); their absolute sum is $O_F(\sqrt R)$. A zero at the origin is included with its multiplicity and no counterterm. By (2) every point of $D_R$ lies within $O_F(\sqrt R)$ of a good point in $D_{2R}$. Thus $L$ moves any point in $D_R$ by $o_F(R)$, and its inverse does likewise on bounded rescaled disks.

For bounded $K$ and $\delta>0$ let $K_\delta$ denote its open $\delta$-neighborhood. For centers in $R K_{\delta/2}$ the atoms outside $R K_\delta$ are at least $\delta R/2$ away; their contributions to $U,V$ are $O_{F,K,\delta}(1/R)$ by counting in an $O(R)$-disk and then summing the distant tail as in §3. Hence for large $R$ the two maximal inequalities applied to the atoms in $R K_\delta$, followed by lens distortion, give $|\Omega\cap RK|\le C_0\mu(RK_\delta)$ with $C_0=2(1+c)^2(C_M+C_B)/\epsilon$. To pass to the limit for a compact $K'$, first use its open $\eta$-neighborhood in place of $K$ and $\delta=\eta$, bounding the right side on the closed $2\eta$-neighborhood. The open and closed Portmanteau inequalities give $\lambda(K')\le C_0\nu(\overline{K'_{2\eta}})$. Let $\eta\downarrow0$ and use Radon regularity. This proof uses no optimizer assumption.

## References and scope

1. U. Chabaud, D. Markham and F. Grosshans, [“Stellar Representation of Non-Gaussian Quantum States”](https://arxiv.org/abs/1907.11009), *Physical Review Letters* **124**, 063605 (2020). Stellar rank and polynomial cores.
2. A. Kenfack and K. Życzkowski, [“Negativity of the Wigner function as an indicator of non-classicality”](https://arxiv.org/abs/quant-ph/0406015), *Journal of Optics B* **6**, 396 (2004). Integrated negative volume.
3. S.-Y. Lee and H. Nha, [“Quantum state engineering by a coherent superposition of photon subtraction and addition”](https://arxiv.org/abs/1009.2390), *Physical Review A* **82**, 053812 (2010). Explicit negative disk for a rank-one family.
4. W. F. Braasch Jr., O. D. Friedman, A. J. Rimberg and M. P. Blencowe, [“The Wigner current for open quantum systems”](https://arxiv.org/abs/1703.04844), *Physical Review A* **100**, 012124 (2019). Number-state negative annulus.
5. L. D. Abreu, U. Chabaud, N. Costa Dias and J. N. Prata, [“Inverse problems for the zeros of the Wigner function”](https://arxiv.org/abs/2504.20324v2), arXiv:2504.20324v2. Qualitative characterization of bounded Wigner nodal sets.
6. F. Nazarov, S. Treil and A. Volberg, [“Weak type estimates and Cotlar inequalities for Calderón–Zygmund operators in nonhomogeneous spaces”](https://arxiv.org/abs/math/9711210). Maximal-truncation weak estimates; only the classical planar case is used here.

**Working status.** Prepared with AI assistance for independent mathematical review. A targeted literature comparison identified the precedents above; it does not certify priority. This document is not a submission. Nothing in Theorems 1 or 2 proves the all-state Wigner–Husimi sharp norm conjecture.