# A three-by-three certificate for two-mode dephasing, and a half-wait check for a missed mode

**Wenrui Ma · AI-assisted working note · 23 December 2026.** Mathematical analysis and synthetic CPU simulation; no device measurements or external peer review. This is a restricted measurement model, **not a solution of Open Quantum Problems O9**.

**What changed:** When the target time is accessible, a small linear solve can replace the continuous search over candidate curves in the [earlier horizon-dependent theorem](TWO_MODE_SHORT_MINIMAX.md). This does not improve its worst-case statistical rate. In a finite simulation the resulting conservative point estimate often performed *worse* than simple alternatives. If three moving modes are physically possible, even exact data on the standard five-point grid can hide a different target. The explicit example below can be separated by adding a half-step **inside** the original window.

[Reproducibility script](RADAU_RIDGE_ESTIMATOR.py) · [Aggregate results](RADAU_RIDGE_ESTIMATOR.json)

## 1. Model, target, and scope

Every shot independently resets a hidden flag and draws one positive decay rate from a stationary distribution on at most two unknown rates. The selected rate persists during that wait. The known dephasing axis is fixed; preparation and readout share an unknown fixed axis with longitudinal fraction $b$. The signed binary outcome $X(t)$ has expectation $\eta F(t)$, where

$$
F(t)=b+A\sum_{i=1}^k w_i e^{-\lambda_i t},\quad A=1-b\ge\alpha,\quad k\le2,\quad \lambda_i\ge h,\quad \sum_i w_i=1,\quad w_i>0.
$$

The target is $T(1)=(F(1)-b)/A$, **not** the measured contrast $F(1)$. The contrast bound $\alpha$, rate floor $h$, and visibility $\eta$ are known. There are no mid-wait interventions or extra measurement axes. Each shot costs $d+vt$, where $d,v\ge0$ are not both zero; the resource is **summed serial cost**, not parallel elapsed time.

For the comparison with the known lower bound we assume **fixed** $0<\alpha\le1/2$, $0<\eta\le1/2$, $0<h\le1/8$, $0<\varepsilon\le1/1536$, $0<\delta\le1/4$, and $1\le H\le\infty$. The wait can be any finite $t\le H$. Write $U=\min(H,1/h)$ and $R=\max(h,\varepsilon)$. In particular $U\ge1$ and the target time is observable. We do not claim a matching lower bound for arbitrary parameters: for example $\alpha=1$ makes $b=0$ known. We do not treat $H<1$, unknown visibility, drifting axes, or correlated shots here.

## 2. Endpoint mass without fitting decay rates

Let $\tau=U/4$. Measure at $\tau,2\tau,3\tau,4\tau$ and at $1$, reusing the samples at any duplicate time. There are $J\le5$ distinct positive settings and $m_0=F(0)=1$ is known exactly. At each setting divide the mean of $n$ independent signed outcomes by $\eta$. For $n\ge\lceil2\log(2J/\delta)/(\eta^2\ell^2)\rceil$, Hoeffding's inequality and a union bound imply with probability at least $1-\delta$ that every normalized mean is within $\ell$ of its true value. Below, estimates with hats denote these means.

Let $m_j=F(j\tau)$, $G=(m_{i+j})_{0\le i,j\le2}$, and $s=(1,1,1)^\top$. In the node coordinate $x=e^{-\tau\lambda}$ the normalized moment measure is $\mu=b\delta_1+A\sum_i w_i\delta_{x_i}$. Set $B=\widehat G+4\ell I$. On the simultaneous-error event, $\|\widehat G-G\|_{op}\le3\ell$ by the row and column sum bound, so

$$G+\ell I\preceq B\preceq G+7\ell I.$$

For a defined output on *all* samples, if the smallest eigenvalue of $B$ is less than $\ell$, shift the entire matrix by $(\ell-\lambda_{\min}(B))I$. This fallback does nothing on the good event in exact arithmetic. Compute

$$
u=(s^\top B^{-1}s)^{-1},\qquad \widehat b=\operatorname{clip}_{[0,1-\alpha]}(u).
$$

Use a linear solve, not an explicit inverse. In the variational expression $u=\min_{s^\top p=1}p^\top Bp$, $p$ is the vector of quadratic monomial coefficients and $s^\top p=p(1)$. Since $p^\top Gp=\int p(x)^2d\mu\ge b$ for every such polynomial, $\widehat b\ge b$ on the good event. With nodes $x_1,x_2$ (duplicate the node for a single mobile mode), choose the comparison polynomial

$$p_*(x)=\frac{(x-x_1)(x-x_2)}{(1-x_1)(1-x_2)}.$$

Then $\int p_*^2d\mu=b$. The squared coefficient norm of the numerator is at most $1+2^2+1=6$. Consequently

$$0\le\widehat b-b\le\min\left(1,\frac{42\ell}{(1-x_1)^2(1-x_2)^2}\right).$$

No denominator involves $|x_1-x_2|$. The sufficient statistics are streaming means; once they are known the solve has fixed dimension. This does **not** mean fixed bit precision as $\ell\to0$: the lower eigenvalue guarantee is only $\ell$.

## 3. From the one-sided certificate to the target rate

Write $y=1-F(1)$, $q=1-e^{-h\tau}$, and $c=(1-e^{-1})/4$. Both mobile node gaps are at least $q$. The faster rate is at least $y$, since $y=A\sum_i w_i(1-e^{-\lambda_i})\le\lambda_{\max}$. Thus the faster node has gap at least $c\min(1,Uy)$. Report

$$\widehat T=\operatorname{clip}_{[0,1]}\left(1-\frac{1-\widehat F(1)}{1-\widehat b}\right).$$

Both denominators in the target comparison are at least $\alpha$, so on the good event,

$$|\widehat T-T(1)|\le\ell/\alpha+\frac{y}{\alpha^2}\min\left(1,\frac{42\ell}{q^2c^2\min(1,Uy)^2}\right).$$

Set $k_\alpha=c^2\alpha^4/336$ and $\ell=k_\alpha\varepsilon q^2\min(1,U^2R)$. The first term is at most $\varepsilon/4$. To bound the second, there are two cases:

1. If $y\le\alpha^2\varepsilon/4$, use the trivial cap of 1. The second term is at most $\varepsilon/4$.
2. Otherwise $y>\alpha^2\varepsilon/4$ and $y\ge\alpha(1-e^{-h})\ge\alpha h/2$. Together these give $y\ge\alpha^2 R/4$. Because $y\le1$,
   $$\frac{y}{\min(1,Uy)^2}\le\max\left(1,\frac{4}{\alpha^2 U^2R}\right)\le\frac4{\alpha^2}\max(1,(U^2R)^{-1}).$$
   Substitution bounds the second term by $168k_\alpha\varepsilon/(c^2\alpha^4)=\varepsilon/2$.

Since $hU\le1$, the factor $q$ is within constant multiples of $hU$. At most $5n$ shots cost at most $d+vU$ each. In the declared parameter range the resulting upper bound matches the worst-case serial-cost order in the [earlier theorem](TWO_MODE_SHORT_MINIMAX.md):

$$\Theta_\alpha\!\left(\frac{(d+vU)\log(1/\delta)}{\eta^2\varepsilon^2(hU)^4}\max\left(1,\frac1{R^2U^4}\right)\right).$$

The lower bound is from the earlier work, not newly proved here. The constants of this constructive upper bound are deliberately conservative.

## 4. What two-mode fitting cannot test on the integer grid

Take $H=4$, $\tau=1$. World A has $b=0$ and equal masses on three mobile nodes $1/5,1/2,4/5$. Let its moments be $m_j=\frac13\sum_i x_i^j$. Construct world B by three-node Gauss–Radau quadrature with fixed endpoint 1. Define

$$Q(x)=x^2-\tfrac{35}{38}x+\tfrac4{25}.$$

On the three original points $Q$ takes the values $3/190,-24/475,6/95$; $Q(1)=227/950$. Direct substitution yields $\int(1-x)Q(x)d\mu_A=\int x(1-x)Q(x)d\mu_A=0$. Opposite signs in both intervening intervals locate its two distinct roots $r_1,r_2$ strictly between $1/5$ and $4/5$.

Take the nodes $r_1,r_2,1$ and their interpolatory quadrature weights. They match all moments through degree four: divide any polynomial of degree at most four by $(x-1)Q(x)$; the quotient has degree at most one, so orthogonality handles it, and quadratic interpolation handles the remainder. Each weight equals the integral under A of the square of its quadratic Lagrange basis polynomial and is strictly positive. The endpoint mass is $b_B=\int Qd\mu_A/Q(1)=9/227$. All mobile nodes correspond to real positive rates $-\log x_i$; both worlds can be implemented by independently reset hidden flags and physical matched-axis measurements.

**Same measured means at $t=0,1,2,3,4$, different target:** $T_A(1)=1/2$, $T_B(1)=209/436$; the gap is $9/436$. No estimator on this fixed menu can attain absolute error strictly below $9/872$ with probability greater than $1/2$ in both worlds. This is a failure of *certifying model order from the menu*, not a contradiction of the two-mode theorem: A deliberately contains three moving modes.

**One in-window diagnostic for this pair.** The monic degree-five polynomial $W(x)=(x-1)Q(x)^2$ vanishes at all B nodes. Its integral under A is $-9/11875$, also the difference $F_A(5)-F_B(5)$ since the lower four degrees match. But $t=5$ would exceed this window. Instead measure at $t=1/2$. For $f(x)=\sqrt{x}$, let the degree-at-most-four Hermite polynomial agree with the value and derivative at each $r_i$ and the value at 1. Its quadrature is exact. On the three original A nodes the remainder is $f^{(5)}(\xi_x)W(x)/5!$, with $\xi_x\in[1/5,1]$. Here $W(x)<0$ and $f^{(5)}(\xi_x)/5!=(7/256)\xi_x^{-9/2}\ge7/256$. Therefore

$$F_A(1/2)-F_B(1/2)\le -(7/256)(9/11875)=-63/3040000<0.$$

Direct numerical evaluation gives approximately $-0.0004549483$ for the **normalized** mean difference; the signed readout-mean gap has a further factor $\eta$. This certifies distinction for this pair, not that it is easy with modest shot counts, or that this wait certifies every possible third mode.

## 5. CPU pilot: certificate versus point estimate

Methods, baselines, sample sizes and repeats were set before the pilot; the eight exact fixtures and seed were not individually preregistered. The script specifies eight fixed one- or two-mode fixtures, two budgets (2,000 or 20,000 independent binary shots per distinct positive wait), 300 repetitions per cell, seed 122307, $\alpha=0.25,\ \eta=0.5,\ \delta=0.05$. These are synthetic measurements. On a CPU with Python 3.12.7 and NumPy 1.26.4 the companion produced identical JSON on two runs. To reproduce: install NumPy in a Python environment and run `python RADAU_RIDGE_ESTIMATOR.py`. Small floating-point differences are possible on other BLAS builds.

* In 4,785 of 4,800 trials all measured means fell within their simultaneous error budget. The one-sided mass certificate failed in none of those 4,785. An independent deterministic check of 384 perturbation corners (8 fixtures × 3 error scales × 16 four-moment sign choices) found no violation of either side of the mass-error bound. These are diagnostics, not the proof. At duplicate times the corner check concerns the mass bound only.
* Judged by mean absolute **target** error, the ridge estimator beat ignoring the offset in **1 of 16** fixed cells. It beat the last-wait-as-offset baseline in **0 of 16**, with six ties at the reported precision. For the balanced fast/long fixture at 20,000 shots per setting, MAE was **0.153883** (ridge), **0.255798** (ignore offset) and **0.023314** (last wait). For the mixed slow/fast short fixture it was **0.535793, 0.153182, 0.535793**, respectively.
* Neither baseline is a certified estimate. In particular the last-wait estimator is biased when the slow mode has not decayed, and at $H=1$ it reuses the same reading as the numerator. These fixed fixtures do not establish superiority of any point estimator across the model. The conservative mass estimator is best regarded as a **certificate**, not a recommendation to replace a working numerical fit.

## Sources and limits of novelty

* [Simon, *The Christoffel–Darboux Kernel*, Theorem 9.2](https://arxiv.org/abs/0806.1528) states the classical Christoffel variational principle. [Pauwels, Bach & Vert, NeurIPS 2018, §2](https://proceedings.neurips.cc/paper_files/paper/2018/file/aff1621254f7c1be92f64550478c56e6-Paper.pdf) give a regularized variational formulation. Neither the endpoint variational identity nor ridge regularization is claimed as new.
* [Wu & Yang, *Optimal estimation of Gaussian mixtures via denoised method of moments*](https://arxiv.org/abs/1807.07237) derive a feasible moment-projection estimator and finite-support moment comparisons for a different observation model and target. Here we use controlled-time binary observations and an unknown-offset target ratio.
* [Gautschi, *Gauss–Radau formulae for Jacobi and Laguerre weight functions*, §1](https://www.cs.purdue.edu/homes/wxg/selected_works/section_08/164.pdf) states degree-$2n$ exactness for $n$ interior nodes plus one endpoint and constructs the interior nodes through a modified orthogonal polynomial. The example is a specialization of classical quadrature theory, not a discovery of moment aliasing.

No claim of first discovery, experimental validation on a quantum device, or general process-tomography guarantee.
